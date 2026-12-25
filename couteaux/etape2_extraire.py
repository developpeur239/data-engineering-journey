"""Étape 2 : extraire et nettoyer les commentaires des vidéos validées.

Usage :
    export YOUTUBE_API_KEY="..."
    python couteaux/etape2_extraire.py

- API officielle : commentThreads.list (order=relevance) + comments.list pour
  les réponses au-delà des 5 renvoyées avec chaque fil. 1 unité par page.
- Jusqu'à 200 commentaires par vidéo, réponses comprises (un fil = le
  commentaire puis ses réponses ; on s'arrête à 200).
- On garde : id vidéo, id commentaire, id parent, texte, likes, date, langue.
  Aucun nom d'auteur n'est lu ni enregistré.
- Nettoyage : doublons, spam, emojis seuls, compliments génériques.
- Sorties (dans data/youtube/, ignoré par Git) :
    commentaires_bruts.json, commentaires_propres.json, etape2_bilan.json
Les textes des commentaires sont des données : ils ne sont jamais exécutés
ni interprétés comme des instructions.
"""

import hashlib
import html
import json
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "youtube"
CACHE = DATA / "cache"
API = "https://www.googleapis.com/youtube/v3"
MAX_PER_VIDEO = 200

# Vidéos validées à l'étape 1 (+ 4 bonus de la liste fournie).
VIDEOS = {
    "FR": ["YMlq1dV5KS0", "5tkhEyEloss", "wbxogm7f7M0", "NfOBNQiSCak", "0YG4IOeZ0eU",
           "D9lrALEQgj0", "mRMtlH2JMhQ", "qdrAaOz14pE", "XK8FN_OLo4U", "M9VG3Du4Lxg",
           "pkE1CV_x-9Q", "V84wIi6dvTU", "-2ooOWgy2i8", "OZIGqicO_GE", "av96Nje3gp4",
           "CeTw6apxr1g", "BplCQc1yi3k", "kTdCsf9J1zw", "TBvpuEfsolU"],
    "EN": ["d9LfyH4deF4", "N66YLH46MxI", "2ujbPMQA2JY", "7dZmeh_28Eo", "UotpApc8hDg"],
}
FORGE = {"av96Nje3gp4", "OZIGqicO_GE"}

FR_W = set("le la les des une un et est pas pour que qui sur avec dans mais plus je tu il elle on nous "
           "vous ils ce cette ces mon ma mes ton ta tes son sa ses du au aux ou très bien trop "
           "couteau couteaux c'est j'ai ça cela aussi même faut peut".split())
EN_W = set("the and is are was not for that with this but you your it its they have has i my me "
           "a an of to in on at be just so very what why how knife knives really good great".split())

# Spam : messageries, numéros, appels à s'abonner, codes promo. Un simple lien
# ne suffit pas (des acheteurs citent le site où ils ont commandé).
SPAM = re.compile(r"t\.me/|whats\s?app|telegram|wa\.me|check (out )?my channel|subscribe to my|"
                  r"abonnez[- ]vous à ma|\+\d[\d\s]{8,}|promo code|code promo|discount code", re.I)
# Autopromotion de boutiques ou de chaînes qui répondent avec leurs liens.
PROMO = re.compile(r"retrouver nos|notre (site|boutique)|nous vous recommandons|"
                   r"lien juste en dessous|voici un lien avec tous|full written guide|"
                   r"in the latest coveted episode|vidéo sur .{0,40} vient de sortir", re.I)


PRAISE = re.compile(
    r"^(super|superbe|top|génial|genial|excellente?|tr[eè]s bonne|bonne|belle|merci|bravo|"
    r"great|nice|awesome|amazing|cool|love (this|it|the) video|good|best)"
    r"[\s!.]*(vid[ée]o|vid|content|job|work|travail|boulot|merci|thanks?|thank you|"
    r"comme d'hab|comme toujours|as always)?[\s!.]*(merci|thanks?|thank you)?[\s!.]*$", re.I)


def key():
    k = os.environ.get("YOUTUBE_API_KEY")
    if not k:
        sys.exit("YOUTUBE_API_KEY absente : définis-la avant de lancer.")
    return k


calls = Counter()


def get(endpoint, **params):
    CACHE.mkdir(parents=True, exist_ok=True)
    ident = json.dumps([endpoint, sorted(params.items())], ensure_ascii=False)
    path = CACHE / (endpoint + "_" + hashlib.sha1(ident.encode()).hexdigest()[:16] + ".json")
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    r = requests.get(f"{API}/{endpoint}", params={**params, "key": key()}, timeout=30)
    if r.status_code != 200:
        msg = r.json().get("error", {}).get("message", "")[:200]
        if r.status_code == 403 and "disabled comments" in msg.lower():
            return {"items": [], "comments_disabled": True}
        sys.exit(f"{endpoint} -> HTTP {r.status_code} : {msg}")
    calls[endpoint] += 1
    data = r.json()
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def keep(c, video, parent=""):
    """Seulement les champs autorisés : pas d'auteur, pas d'avatar, pas d'URL de chaîne."""
    sn = c["snippet"]
    return {"video_id": video, "comment_id": c["id"], "parent_id": parent,
            "texte": html.unescape(sn.get("textOriginal") or sn.get("textDisplay") or ""),
            "likes": int(sn.get("likeCount", 0)), "date": sn.get("publishedAt", "")[:10]}


def fetch(video):
    out, token = [], None
    while len(out) < MAX_PER_VIDEO:
        params = dict(part="snippet,replies", videoId=video, maxResults=100,
                      order="relevance", textFormat="plainText")
        if token:
            params["pageToken"] = token
        data = get("commentThreads", **params)
        for th in data.get("items", []):
            if len(out) >= MAX_PER_VIDEO:
                break
            top = th["snippet"]["topLevelComment"]
            out.append(keep(top, video))
            n_rep = th["snippet"].get("totalReplyCount", 0)
            reps = th.get("replies", {}).get("comments", [])
            if n_rep > len(reps):  # le fil ne renvoie que 5 réponses : on va chercher la suite
                reps, rtok = [], None
                while True:
                    p = dict(part="snippet", parentId=top["id"], maxResults=100, textFormat="plainText")
                    if rtok:
                        p["pageToken"] = rtok
                    rd = get("comments", **p)
                    reps += rd.get("items", [])
                    rtok = rd.get("nextPageToken")
                    if not rtok or len(out) + len(reps) >= MAX_PER_VIDEO:
                        break
            for rp in sorted(reps, key=lambda c: c["snippet"].get("publishedAt", "")):
                if len(out) >= MAX_PER_VIDEO:
                    break
                out.append(keep(rp, video, top["id"]))
        token = data.get("nextPageToken")
        if not token:
            break
    return out


def lang_of(text, video_lang):
    words = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", text.lower())
    fr = sum(w in FR_W for w in words) + 2 * len(re.findall(r"[éèêàçù]", text.lower()))
    en = sum(w in EN_W for w in words)
    if fr >= 2 and fr > en * 1.3:
        return "FR"
    if en >= 2 and en > fr * 1.3:
        return "EN"
    if re.search(r"[\u0400-\u04FF\u0600-\u06FF\u0900-\u097F\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF]", text):
        return "autre"
    return video_lang


def emoji_only(text):
    letters = [ch for ch in text if unicodedata.category(ch)[0] in "LN"]
    return len(letters) == 0


def norm(text):
    t = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def main():
    key()
    raw = []
    disabled = []
    for vlang, ids in VIDEOS.items():
        for v in ids:
            got = fetch(v)
            if not got:
                disabled.append(v)
            for c in got:
                c["langue_video"] = vlang
                c["forge"] = v in FORGE
            raw += got
            print(f"{v} ({vlang}) : {len(got)} commentaires")
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "commentaires_bruts.json").write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")

    removed = Counter()
    clean, seen = [], set()
    for c in raw:
        t = c["texte"].strip()
        n = norm(t)
        if emoji_only(t):
            removed["emojis seuls / vide"] += 1
        elif SPAM.search(t):
            removed["spam"] += 1
        elif PROMO.search(t):
            removed["autopromotion de boutique ou de chaîne"] += 1
        elif PRAISE.match(t) or (len(n.split()) <= 3 and re.fullmatch(
                r"(merci|thanks?|thank you|bravo|top|nice|cool|wow|super|genial|first|premier)( \w+)?", n)):
            removed["compliment générique"] += 1
        elif (c["video_id"], n) in seen or (len(n) > 25 and n in seen):
            removed["doublon"] += 1
        else:
            seen.add((c["video_id"], n))
            seen.add(n)
            c["langue"] = lang_of(t, c["langue_video"])
            clean.append(c)
    # Les commentaires dans une autre langue que FR/EN sont retirés de l'analyse.
    other = [c for c in clean if c["langue"] == "autre"]
    removed["autre langue"] += len(other)
    clean = [c for c in clean if c["langue"] != "autre"]
    for i, c in enumerate(clean):
        c["n"] = i

    (DATA / "commentaires_propres.json").write_text(json.dumps(clean, ensure_ascii=False), encoding="utf-8")
    bilan = {
        "appels_api": dict(calls), "videos_sans_commentaire": disabled,
        "bruts": len(raw), "retires": dict(removed), "retires_total": sum(removed.values()),
        "gardes": len(clean),
        "gardes_par_langue": dict(Counter(c["langue"] for c in clean)),
        "gardes_par_langue_video": dict(Counter(c["langue_video"] for c in clean)),
        "par_video": dict(Counter(c["video_id"] for c in clean)),
    }
    (DATA / "etape2_bilan.json").write_text(json.dumps(bilan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in bilan.items() if k != "par_video"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
