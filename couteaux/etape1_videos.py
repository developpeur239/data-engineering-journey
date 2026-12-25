"""Étape 1 : choisir les vidéos sur les couteaux japonais / damas.

Usage :
    export YOUTUBE_API_KEY="..."
    python couteaux/etape1_videos.py

- API officielle YouTube Data v3 uniquement (search.list + videos.list).
- Clé lue dans YOUTUBE_API_KEY, jamais affichée ni écrite.
- Réponses en cache dans data/youtube/cache/ (ignoré par Git) ; à supprimer
  sous 30 jours.
- Sortie : data/youtube/etape1_candidats.json (toutes les vidéos examinées,
  avec la sélection proposée).
"""

import hashlib
import json
import os
import re
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "youtube"
CACHE = DATA / "cache"
API = "https://www.googleapis.com/youtube/v3"

SEEDS = {
    "FR": ["qdrAaOz14pE", "V84wIi6dvTU", "CeTw6apxr1g", "OZIGqicO_GE", "BplCQc1yi3k",
           "kTdCsf9J1zw", "TBvpuEfsolU"],
    "EN": ["7dZmeh_28Eo", "UotpApc8hDg", "d9LfyH4deF4", "2ujbPMQA2JY", "N66YLH46MxI"],
}
SEARCHES = ["couteau japonais", "couteau damas", "quel couteau de cuisine choisir",
            "couteau japonais arnaque", "offrir couteau cuisine"]
MIN_COMMENTS = 30
TOPIC = re.compile(r"couteau|lame|damas|japonais|santoku|gyuto|knife|knives|damascus", re.I)


def key():
    k = os.environ.get("YOUTUBE_API_KEY")
    if not k:
        sys.exit("YOUTUBE_API_KEY absente : définis-la avant de lancer (voir le README du dossier).")
    return k


def get(endpoint, **params):
    """GET avec cache disque. La clé n'entre ni dans le nom du cache ni dans son contenu."""
    CACHE.mkdir(parents=True, exist_ok=True)
    ident = json.dumps([endpoint, sorted(params.items())], ensure_ascii=False)
    path = CACHE / (endpoint + "_" + hashlib.sha1(ident.encode()).hexdigest()[:16] + ".json")
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8")), 0
    r = requests.get(f"{API}/{endpoint}", params={**params, "key": key()}, timeout=30)
    if r.status_code != 200:
        # Le message d'erreur de Google ne contient pas la clé ; on n'affiche que lui.
        sys.exit(f"{endpoint} -> HTTP {r.status_code} : {r.json().get('error', {}).get('message', '')[:200]}")
    data = r.json()
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data, 1


def lang_of(sn, fallback):
    audio = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    if audio.startswith("fr"):
        return "FR"
    if audio.startswith("en"):
        return "EN"
    return fallback


def main():
    calls = {"search": 0, "videos": 0}
    origin = {}  # id -> (langue supposée, provenance)
    for lang, ids in SEEDS.items():
        for vid in ids:
            origin[vid] = (lang, "liste fournie")
    for q in SEARCHES:
        data, c = get("search", part="snippet", q=q, type="video", maxResults=25,
                      relevanceLanguage="fr", regionCode="FR", order="relevance")
        calls["search"] += c
        for it in data.get("items", []):
            origin.setdefault(it["id"]["videoId"], ("FR", f"recherche « {q} »"))

    rows, ids = [], list(origin)
    for i in range(0, len(ids), 50):
        data, c = get("videos", part="snippet,statistics", id=",".join(ids[i:i + 50]))
        calls["videos"] += c
        for v in data.get("items", []):
            sn, st = v["snippet"], v.get("statistics", {})
            guess, src = origin[v["id"]]
            rows.append({
                "id": v["id"], "titre": sn["title"], "chaine": sn["channelTitle"],
                "date": sn["publishedAt"][:10], "langue": lang_of(sn, guess),
                "vues": int(st.get("viewCount", 0)),
                "commentaires": int(st["commentCount"]) if "commentCount" in st else None,
                "provenance": src, "sur_le_sujet": bool(TOPIC.search(sn["title"])),
            })
    missing = [i for i in ids if i not in {r["id"] for r in rows}]

    # Proposition : sur le sujet, commentaires ouverts et ≥ 30 ; français d'abord,
    # puis par vues. On vise 15 à 20 vidéos, dont au plus 6 en anglais.
    ok = [r for r in rows if r["sur_le_sujet"] and (r["commentaires"] or 0) >= MIN_COMMENTS]
    fr = sorted([r for r in ok if r["langue"] == "FR"], key=lambda r: -r["vues"])
    en = sorted([r for r in ok if r["langue"] != "FR"], key=lambda r: -r["vues"])
    picked = fr[:14] + en[:6]
    picked = picked[:20]
    for r in rows:
        r["propose"] = r in picked

    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "etape1_candidats.json").write_text(
        json.dumps({"videos": rows, "introuvables": missing}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"Appels réels (hors cache) : {calls['search']} recherches, {calls['videos']} videos.list")
    print(f"{len(rows)} vidéos examinées, {len(ok)} sur le sujet avec ≥ {MIN_COMMENTS} commentaires, "
          f"{len(picked)} proposées. Introuvables : {missing or 'aucune'}")


if __name__ == "__main__":
    main()
