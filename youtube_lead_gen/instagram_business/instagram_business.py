"""Chaînes YouTube qui enseignent à lancer un business / trouver des clients /
gagner de l'argent sur Instagram (FR + EN).

Usage :
    export YOUTUBE_API_KEY="..."
    python youtube_lead_gen/instagram_business/instagram_business.py

Sorties (à côté du script) :
    videos_instagram_business.csv   une ligne par vidéo pertinente (depuis 2025)
    chaines_instagram_business.csv  une ligne par chaîne avec ≥ 1 vidéo sur le
                                    sujet dans les 12 derniers mois
"""

import csv
import hashlib
import html
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

HERE = Path(__file__).parent
API = "https://www.googleapis.com/youtube/v3"
KEY = os.environ.get("YOUTUBE_API_KEY")
CACHE = HERE / ".cache"
SINCE = "2025-01-01T00:00:00Z"
RECENT = (datetime.now(timezone.utc) - timedelta(days=365)).strftime("%Y-%m-%d")

QUERIES = {
    "FR": ["trouver des clients sur instagram", "gagner de l'argent sur instagram",
           "lancer son business sur instagram", "business instagram de A à Z",
           "vendre sur instagram stratégie", "prospection instagram DM clients",
           "instagram clients en 7 jours", "monétiser son compte instagram",
           "setting instagram vendre ses offres", "instagram pour entrepreneur débutant"],
    "EN": ["how to get clients on instagram", "make money on instagram 2026",
           "start a business on instagram from scratch", "instagram business strategy step by step",
           "instagram dm strategy get clients", "get clients on instagram in 7 days",
           "monetize instagram small account", "instagram marketing for coaches clients"],
}
ORDERS = ["relevance", "viewCount"]

INSTA = re.compile(r"instagram|\binsta\b|\big\b", re.I)
BUSINESS = re.compile(
    r"clients?|argent|money|business|entrepreneur|vend|sell|sales|prospect|\bdms?\b|"
    r"monétis|monetiz|gagner|revenu|revenue|income|leads?|offres?|offer|chiffre d'affaires|"
    r"\$\d|\d\s?€|\d+k\b|coach|freelance|agence|agency|setting|closing|funnel|tunnel", re.I)
# Hors sujet fréquent : piratage, bots, faux abonnés, "acheter des followers".
EXCLUDE = re.compile(r"hack|piratage|fake followers|faux abonnés|acheter des abonnés|"
                     r"buy followers|bot\b|shadowban|password|mot de passe|"
                     # tutos de paramétrage, sans rapport avec trouver des clients
                     r"(create|switch|convert|change|créer|passer).{0,25}(business|professional|pro|professionnel) "
                     r"(account|compte)|edits app|facebook monetization|"
                     # vidéos en hindi / hinglish (fréquentes sur ces requêtes)
                     r"[\u0900-\u097F]|\b(kaise|kamaye|kamane|paise|paisa|kare|karein|nikale|se paise)\b", re.I)
FR_W = {"le", "la", "les", "des", "une", "un", "et", "pour", "sur", "ton", "tes", "votre", "vos", "comment",
        "avec", "sans", "clients", "gagner", "argent", "trouver", "mon", "ma", "mes", "en", "du", "de", "à", "j'ai"}
EN_W = {"the", "and", "for", "on", "your", "how", "to", "with", "without", "get", "make", "money", "my",
        "in", "this", "that", "of", "a", "you", "i", "clients", "strategy", "is"}


def title_lang(title):
    t = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", title.lower())
    fr = sum(w in FR_W for w in t) + 2 * bool(re.search(r"[éèêàçù]", title.lower()))
    en = sum(w in EN_W for w in t)
    return "FR" if fr > en else "EN" if en > fr else None


def get(endpoint, **params):
    CACHE.mkdir(exist_ok=True)
    ident = json.dumps([endpoint, sorted(params.items())], ensure_ascii=False)
    path = CACHE / (hashlib.sha1(ident.encode()).hexdigest() + ".json")
    if path.exists():
        return json.loads(path.read_text())
    r = requests.get(f"{API}/{endpoint}", params={**params, "key": KEY}, timeout=30)
    if r.status_code != 200:
        raise RuntimeError(f"{endpoint} -> {r.status_code}: {r.text[:300]}")
    data = r.json()
    path.write_text(json.dumps(data))
    return data


def iso_seconds(d):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    days, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return days * 86400 + h * 3600 + mi * 60 + s


def chunks(seq, n=50):
    seq = list(seq)
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def main():
    if not KEY:
        sys.exit("Définis la variable d'environnement YOUTUBE_API_KEY.")
    found = {}
    for lang, qs in QUERIES.items():
        for q in qs:
            for order in ORDERS:
                data = get("search", part="snippet", q=q, type="video", maxResults=50,
                           publishedAfter=SINCE, order=order, relevanceLanguage=lang.lower(),
                           **({"regionCode": "FR"} if lang == "FR" else {}))
                for it in data.get("items", []):
                    f = found.setdefault(it["id"]["videoId"], {"lang": lang, "queries": set()})
                    f["queries"].add(q)
            print(f"[{lang}] {q!r}")
    print(f"{len(found)} vidéos trouvées")

    videos = []
    for batch in chunks(found):
        data = get("videos", part="snippet,contentDetails,statistics", id=",".join(batch))
        for v in data.get("items", []):
            sn, st = v["snippet"], v.get("statistics", {})
            title = html.unescape(sn["title"])
            text = f"{title} {sn.get('description', '')[:600]}"
            # Instagram dans le titre, un angle business dans le titre ou la description.
            if not INSTA.search(title) or not BUSINESS.search(text) or EXCLUDE.search(title):
                continue
            audio = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
            lang = ("FR" if audio.startswith("fr") else "EN" if audio.startswith("en")
                    else None if audio else title_lang(title))
            if lang not in ("FR", "EN") or title_lang(title) not in (lang, None):
                continue  # langue inconnue, ou métadonnées qui contredisent le titre
            secs = iso_seconds(v["contentDetails"].get("duration"))
            videos.append({
                "titre": title, "chaine": sn["channelTitle"], "langue": lang,
                "date": sn["publishedAt"][:10], "vues": int(st.get("viewCount", 0)),
                "duree": f"{secs // 60}:{secs % 60:02d}", "format": "short" if secs <= 180 else "long",
                "lien": f"https://www.youtube.com/watch?v={v['id']}",
                "_cid": sn["channelId"],
            })
    print(f"{len(videos)} vidéos sur le sujet")

    by_ch = defaultdict(list)
    for v in videos:
        by_ch[v["_cid"]].append(v)
    channels = []
    for batch in chunks(by_ch):
        data = get("channels", part="snippet,statistics", id=",".join(batch))
        for ch in data.get("items", []):
            vids = by_ch[ch["id"]]
            last = max(v["date"] for v in vids)
            if last < RECENT:
                continue
            sn, st = ch["snippet"], ch.get("statistics", {})
            longs = [v for v in vids if v["format"] == "long"]
            best = max(vids, key=lambda v: v["vues"])
            custom = sn.get("customUrl")
            channels.append({
                "nom": sn["title"],
                "langue": Counter(v["langue"] for v in vids).most_common(1)[0][0],
                "abonnes": "" if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0)),
                "nb_videos_sujet": len(vids), "dont_formats_longs": len(longs),
                "vues_videos_sujet": sum(v["vues"] for v in vids),
                "derniere_video_sujet": last, "pays": sn.get("country", ""),
                "lien": f"https://www.youtube.com/{custom}" if custom
                        else f"https://www.youtube.com/channel/{ch['id']}",
                "video_phare": best["titre"], "video_phare_lien": best["lien"],
                "video_phare_vues": best["vues"],
                "description": re.sub(r"\s+", " ", sn.get("description", ""))[:300],
            })
    names = {c["nom"] for c in channels}
    videos = [v for v in videos if v["chaine"] in names]
    videos.sort(key=lambda v: (v["langue"], -v["vues"]))
    channels.sort(key=lambda c: (c["langue"], -c["vues_videos_sujet"]))
    for path, rows, fields in [
        (HERE / "videos_instagram_business.csv", videos,
         ["titre", "chaine", "langue", "date", "vues", "duree", "format", "lien"]),
        (HERE / "chaines_instagram_business.csv", channels,
         ["nom", "langue", "abonnes", "nb_videos_sujet", "dont_formats_longs", "vues_videos_sujet",
          "derniere_video_sujet", "pays", "lien", "video_phare", "video_phare_vues",
          "video_phare_lien", "description"])]:
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(channels)} chaînes actives, {len(videos)} vidéos")


if __name__ == "__main__":
    main()
