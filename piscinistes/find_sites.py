"""Recherche du site web des piscinistes : variantes de domaines construites à partir du nom légal et des enseignes,
validées par 3 critères (mot « piscine/spa », nom de l'entreprise, ancrage Gironde ou ville) pour écarter les homonymes."""
import json, re, sys, concurrent.futures as cf
sys.path.insert(0, "../prospection")
from audit_sites import fetch, text, norm

STOP = {"sarl", "sas", "sasu", "eurl", "sa", "sci", "et", "de", "des", "du", "la", "le", "les", "l", "d", "and", "fils",
        "entreprise", "ets", "societe", "france", "groupe", "group"}
GIRONDE = re.compile(r"gironde|bordeaux|\b33\d{3}\b|arcachon|libourne|merignac|pessac|blaye|langon|medoc|bassin d.arcachon", re.I)


def brands(row, raw):
    names = [e for e in (raw["siege"].get("liste_enseignes") or [])]
    names += [e.get("nom_commercial") for e in raw.get("matching_etablissements", []) if e.get("nom_commercial")]
    names += re.findall(r"\(([^)]+)\)", row["nom"]) + [re.sub(r"\(.*?\)", "", row["nom"])]
    out = []
    for n in names:
        w = [x for x in re.split(r"[^a-z0-9]+", norm(n)) if x and x not in STOP]
        if w and len("".join(w)) >= 4 and w not in out:
            out.append(w)
    return out


def slugs(w):
    s = {"".join(w), "-".join(w)}
    core = [x for x in w if x not in ("piscine", "piscines", "spa", "spas", "pool", "pools")]
    if core and core != w:
        for p in ("piscines", "piscine"):
            s |= {p + "-" + "-".join(core), p + "".join(core), "-".join(core) + "-" + p, "".join(core) + p}
        s |= {"".join(core), "-".join(core)}
    return [x for x in s if 4 <= len(x) <= 40]


def find(row, raw):
    ville = norm(row.get("ville") or "")
    for w in brands(row, raw):
        core = [x for x in w if x not in ("piscine", "piscines", "spa", "spas", "pool", "pools")] or w
        for s in slugs(w):
            for tld in ("fr", "com"):
                for pre in ("https://www.", "https://"):
                    u, h, _ = fetch(f"{pre}{s}.{tld}/", timeout=10)
                    if not h:
                        continue
                    t = norm(text(h)[:300000])
                    if re.search(r"piscin|\bspa\b|bassin", t) and all(c in t for c in core[:2]) and \
                            (GIRONDE.search(t) or (ville and ville in t)):
                        return u
                    break
    return None


if __name__ == "__main__":
    rows = json.load(open("rows.json"))
    raw = {r["siren"]: r for r in json.load(open("raw_piscinistes.json"))}
    with cf.ThreadPoolExecutor(20) as ex:
        res = dict(ex.map(lambda x: (x["siren"], find(x, raw[x["siren"]])), rows))
    json.dump(res, open("sites_found.json", "w"), indent=1)
    print("sites trouvés :", sum(1 for v in res.values() if v), "/", len(rows))
