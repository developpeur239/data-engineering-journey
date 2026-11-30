"""Nouvelle-Aquitaine (hors 33 déjà traité) : collecte API, filtrage métier, recherche des sites."""
import json, re, sys, time, concurrent.futures as cf
sys.path.insert(0, "../prospection")
from preuve_habeo import api, describe
import find_sites as F
from audit_sites import fetch, text, norm

DEPTS = {"16": "charente", "17": "charente-maritime|la rochelle|rochefort|royan|saintes|oleron|re\\b", "19": "correze|brive|tulle",
         "23": "creuse|gueret", "24": "dordogne|perigueux|bergerac|sarlat", "40": "landes|mont-de-marsan|dax|biscarrosse|hossegor|capbreton",
         "47": "lot-et-garonne|agen|marmande|villeneuve-sur-lot", "64": "pyrenees-atlantiques|pau|bayonne|biarritz|anglet|pays basque|bearn",
         "79": "deux-sevres|niort|bressuire", "86": "vienne|poitiers|chatellerault", "87": "haute-vienne|limoges"}
QUERIES = ["piscine", "piscines", "pisciniste", "pool", "spa piscine"]
NAME = re.compile(r"piscin|pool|\bspa\b|aqua|bassin", re.I)
NAF_OK = re.compile(r"^(4[123]\.|42\.99|46\.|47\.52|47\.64|47\.59|47\.99|33\.|45\.[2-4]|52\.4|71\.1|28\.)")
TR = {"00": "0", "01": "1-2", "02": "3-5", "03": "6-9", "11": "10-19", "12": "20-49", "21": "50-99", "22": "100-199", "31": "200-249"}

raw = {}
for dep in DEPTS:
    for q in QUERIES:
        page = 1
        while True:
            d = api({"q": q, "departement": dep, "etat_administratif": "A", "per_page": 25, "page": page})
            for r in d.get("results", []):
                names = " ".join([r.get("nom_complet") or ""] + (r["siege"].get("liste_enseignes") or []))
                if NAME.search(names) and r["siren"] not in raw:
                    r["_dep"] = dep; raw[r["siren"]] = r
            if page >= min(d.get("total_pages", 1), 15):
                break
            page += 1; time.sleep(0.15)
    print(dep, len(raw), flush=True)
json.dump(list(raw.values()), open("raw_na.json", "w"), ensure_ascii=False)

rows = []
for r in raw.values():
    if not NAF_OK.match(r.get("activite_principale") or "") or r.get("tranche_effectif_salarie") in {"32", "41", "42", "51", "52", "53"}:
        continue
    d = describe(r, r["_dep"])
    rows.append({"nom": r["nom_complet"], "siren": r["siren"], "naf": r.get("activite_principale"), "departement": r["_dep"],
                 "effectif": TR.get(r.get("tranche_effectif_salarie"), "non renseigné"), "date_creation": r.get("date_creation"),
                 "ville": d["ville_etab"], "dirigeants": " ; ".join(x for x in d["dirigeants"] if "ommissaire" not in x),
                 "enseignes": " / ".join(sorted(set(r["siege"].get("liste_enseignes") or [])))})
json.dump(rows, open("rows_na.json", "w"), ensure_ascii=False, indent=1)
print("retenues :", len(rows), flush=True)

def find(row):
    F.GIRONDE = re.compile(DEPTS[row["departement"]] + r"|\b" + row["departement"] + r"\d{3}\b", re.I)
    return row["siren"], F.find(row, raw[row["siren"]])
# F.GIRONDE est global : on traite séquentiellement par département pour éviter les mélanges entre threads
sites = {}
for dep in DEPTS:
    sub = [r for r in rows if r["departement"] == dep]
    F.GIRONDE = re.compile(DEPTS[dep] + r"|\b" + dep + r"\d{3}\b", re.I)
    with cf.ThreadPoolExecutor(20) as ex:
        sites.update(dict(ex.map(lambda x: (x["siren"], F.find(x, raw[x["siren"]])), sub)))
    print(dep, "sites :", sum(1 for r in sub if sites.get(r["siren"])), "/", len(sub), flush=True)
# un domaine partagé par plusieurs entreprises : on ne le garde pour personne (ambigu)
from collections import Counter
c = Counter(v for v in sites.values() if v)
sites = {k: v for k, v in sites.items() if v and c[v] == 1}
json.dump(sites, open("sites_na.json", "w"), indent=1)
print("TOTAL sites :", len(sites), flush=True)
