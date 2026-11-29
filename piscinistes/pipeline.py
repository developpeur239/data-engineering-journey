"""Étapes 2-4 : filtrage métier, recherche du site, audit, score de priorité."""
import csv, json, re, sys, concurrent.futures as cf
from collections import Counter
sys.path.insert(0, "../prospection")
from guess_domains import check as guess_site
from preuve_habeo import describe
from audit_sites import audit

TR = {"00": "0", "01": "1-2", "02": "3-5", "03": "6-9", "11": "10-19", "12": "20-49", "21": "50-99", "22": "100-199",
      "31": "200-249", "32": "250-499", "NN": "non renseigné", None: "non renseigné"}
# construction / installation / magasins de piscines (nomenclatures actuelle et ancienne)
NAF_OK = re.compile(r"^(4[123]\.|42\.99|46\.|47\.52|47\.64|47\.59|47\.99|33\.|45\.[2-4]|52\.4|71\.1|28\.)")
GRANDS = {"32", "41", "42", "51", "52", "53"}

raw = json.load(open("raw_piscinistes.json"))
rows, excl = [], Counter()
for r in raw:
    naf = r.get("activite_principale") or ""
    if not NAF_OK.match(naf):
        excl[f"activité hors cible ({naf[:2]})"] += 1; continue
    if r.get("tranche_effectif_salarie") in GRANDS:
        excl["> 250 salariés"] += 1; continue
    d = describe(r, "33")
    enseignes = sorted({e for e in (r["siege"].get("liste_enseignes") or [])})
    rows.append({"nom": r["nom_complet"], "siren": r["siren"], "naf": naf, "effectif": TR.get(r.get("tranche_effectif_salarie"), "?"),
                 "_tranche": r.get("tranche_effectif_salarie"), "date_creation": r.get("date_creation"),
                 "ville": d["ville_etab"], "dirigeants": " ; ".join(x for x in d["dirigeants"] if "ommissaire" not in x),
                 "enseignes": " / ".join(enseignes)})
print(len(rows), "retenues ; exclues :", dict(excl))

with cf.ThreadPoolExecutor(16) as ex:
    sites = dict(ex.map(lambda x: guess_site({"siren": x["siren"], "nom": x["nom"] + (" (" + x["enseignes"] + ")" if x["enseignes"] else "")}), rows))
json.dump(sites, open("sites_guess.json", "w"))
print("sites trouvés :", sum(1 for v in sites.values() if v))
with cf.ThreadPoolExecutor(10) as ex:
    audits = dict(ex.map(lambda kv: (kv[0], audit(kv[1]) if kv[1] else {"site_ok": False}), sites.items()))
json.dump(audits, open("audits.json", "w"), ensure_ascii=False, indent=1)
print("sites audités :", sum(1 for a in audits.values() if a.get("site_ok")))
