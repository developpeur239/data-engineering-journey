"""Étape 1 : piscinistes actifs en Gironde via l'API recherche-entreprises (requêtes par mots-clés)."""
import json, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, "../prospection")
from preuve_habeo import api

QUERIES = ["piscine", "piscines", "pisciniste", "pool", "spa piscine", "aquatique piscine", "bassin piscine"]
NAME = re.compile(r"piscin|pool|\bspa\b|aqua|bassin", re.I)
res = {}
for q in QUERIES:
    page = 1
    while True:
        d = api({"q": q, "departement": "33", "etat_administratif": "A", "per_page": 25, "page": page})
        for r in d.get("results", []):
            names = " ".join([r.get("nom_complet") or ""] + (r["siege"].get("liste_enseignes") or []) +
                             [e.get("nom_commercial") or "" for e in r.get("matching_etablissements", [])])
            if NAME.search(names):
                res.setdefault(r["siren"], r)
        if page >= min(d.get("total_pages", 1), 20):
            break
        page += 1
        time.sleep(0.2)
    print(q, "->", len(res))
json.dump(list(res.values()), open("raw_piscinistes.json", "w"), ensure_ascii=False)
from collections import Counter
print(Counter(r.get("activite_principale") for r in res.values()).most_common(25))
