"""Étape 3 : agrège le classement manuel des commentaires (lu commentaire par commentaire).

Entrées (non suivies par Git, dans data/youtube/) :
  - commentaires_propres.json : commentaires nettoyés (sans nom d'auteur)
  - classement/lot_*.txt      : une ligne par commentaire « n;THEMES;STATUT;étiquettes »
  - codes_videos.json         : id vidéo -> V01..V24
Sortie : data/youtube/analyse.json (chiffres agrégés uniquement) + affichage.

Codes thèmes : D déclic, E envie, P peur, C cadeau, R regret, F produit, $ prix, H hors sujet.
Statut : A possède déjà, V veut acheter, S commente seulement, I inconnu.
"""
import collections
import glob
import json
import os
import re

BASE = os.path.join(os.path.dirname(__file__), "..", "data", "youtube")
THEMES = {"D": "1. Déclic", "E": "2. Envie", "P": "3. Peur", "C": "4. Cadeau",
          "R": "5. Regret / déception", "F": "6. Produit", "$": "7. Prix", "H": "8. Hors sujet"}
STATUTS = {"A": "possède déjà", "V": "veut acheter", "S": "commente seulement", "I": "inconnu"}


def charger():
    com = {c["n"]: c for c in json.load(open(os.path.join(BASE, "commentaires_propres.json")))}
    cl = {}
    for f in sorted(glob.glob(os.path.join(BASE, "classement", "lot_*.txt"))):
        for ligne in open(f):
            if not ligne.strip():
                continue
            n, th, st, tg = ligne.strip().split(";")
            n = int(n)
            assert n not in cl, f"doublon de classement {n}"
            cl[n] = {"themes": list(th), "statut": st, "tags": [t for t in tg.split(",") if t]}
    assert set(cl) == set(com), "classement incomplet"
    return com, cl


def groupe(c):
    if c["forge"]:
        return "FORGE"
    return c["langue"]


def table(ns, com, cl):
    total = len(ns)
    out = {}
    for k, nom in THEMES.items():
        sel = [n for n in ns if k in cl[n]["themes"]]
        out[nom] = {"nombre": len(sel),
                    "pourcentage": round(100 * len(sel) / total, 1) if total else 0,
                    "likes": sum(com[n]["likes"] for n in sel),
                    "videos": len({com[n]["video_id"] for n in sel})}
    return out


def montants(texte):
    t = texte.replace("\u202f", " ").replace("\xa0", " ")
    res = []
    for m in re.finditer(r"(\d[\d .]{0,6}\d|\d)\s?(€|euros?\b|balles\b|eur\b)", t, re.I):
        res.append(("EUR", m.group(1).replace(" ", "").replace(".", "")))
    for m in re.finditer(r"\$\s?(\d[\d,]*)|(\d[\d,]*)\s?(\$|dollars?\b|bucks\b|usd\b)", t, re.I):
        v = m.group(1) or m.group(2)
        res.append(("USD", v.replace(",", "")))
    return res


STOP_FR = set("""le la les un une des de du d l à a au aux et ou en est c ce ça ca cette ces
que qui quoi dont pour par sur dans avec sans pas ne n plus moins très tres bien je j tu il elle
on nous vous ils elles me m te t se s mon ma mes ton ta tes son sa ses leur leurs y si mais donc car
comme tout tous toute toutes aussi alors être etre avoir ai as ont avez avons été fait faire suis
es sont était c'est j'ai qu peu même meme quand bon bonne super merci vidéo video""".split())


def expressions(textes, n=20):
    cpt = collections.Counter()
    for t in textes:
        mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ0-9']+", t.lower())
        mots = [m.strip("'") for m in mots]
        vus = set()
        for k in (2, 3):
            for i in range(len(mots) - k + 1):
                g = mots[i:i + k]
                if g[0] in STOP_FR or g[-1] in STOP_FR or len("".join(g)) < 7 or any(x.isdigit() for x in g):
                    continue
                vus.add(" ".join(g))
        cpt.update(vus)  # une seule fois par commentaire
    return cpt.most_common(n)


def main():
    com, cl = charger()
    codes = json.load(open(os.path.join(BASE, "codes_videos.json")))
    groupes = collections.defaultdict(list)
    for n, c in com.items():
        groupes[groupe(c)].append(n)

    res = {"total": len(com), "groupes": {}}
    for g, ns in sorted(groupes.items()):
        concours = [n for n in ns if "concours" in cl[n]["tags"]]
        hors_concours = [n for n in ns if n not in set(concours)]
        tags = collections.Counter(t for n in ns for t in cl[n]["tags"])
        statut = collections.Counter(cl[n]["statut"] for n in ns)
        par_video = collections.Counter(codes[com[n]["video_id"]] for n in ns)
        mts = collections.Counter()
        for n in ns:
            for dev, v in montants(com[n]["texte"]):
                mts[f"{v} {dev}"] += 1
        res["groupes"][g] = {
            "commentaires": len(ns),
            "videos": len({com[n]["video_id"] for n in ns}),
            "par_video": dict(sorted(par_video.items())),
            "themes": table(ns, com, cl),
            "themes_hors_concours": table(hors_concours, com, cl),
            "commentaires_concours": len(concours),
            "statuts": {STATUTS[k]: v for k, v in statut.items()},
            "etiquettes": dict(tags.most_common()),
            "montants_cites": dict(mts.most_common()),
        }
    # expressions : commentaires français dans le sujet (au moins un thème autre que « hors sujet »)
    fr = [com[n]["texte"] for n in groupes["FR"] if set(cl[n]["themes"]) - {"H"}]
    res["expressions_fr_dans_le_sujet"] = expressions(fr, 30)
    json.dump(res, open(os.path.join(BASE, "analyse.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
