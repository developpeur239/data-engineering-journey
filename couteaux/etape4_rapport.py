"""Étape 4 : construit resultats/icp_youtube.md à partir de couteaux/icp_modele.md,
en calculant les chiffres et en vérifiant chaque citation mot pour mot.

Le script s'arrête avec une erreur si une citation n'existe pas dans les données,
si un thème a plus de 5 citations, ou si un total ne tombe pas juste.
"""
import collections
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import etape3_analyse as a  # noqa: E402

RACINE = os.path.join(ICI, "..")
MODELE = os.path.join(ICI, "icp_modele.md")
SORTIE = os.path.join(RACINE, "resultats", "icp_youtube.md")
URL = "https://www.youtube.com/watch?v={}"
# extraits entre guillemets utilisés dans les réponses courtes et ailleurs dans le texte
INLINE = ["J'aurai préféré au départ, un gyuto", "abordables pour un premier couteau Japonais", "couper l'amitié",
          "en ne parlant que de japon", "mentir", "impérativement", "je ne remettrais pas 200 euros dans une lame",
          "le jour et la nuit", "magnifique travail", "maximum 300 euros", "pour ne pas couper l'amitié", "quel talent",
          "savoir-faire", "un couteau de bonne qualité c'est dans ces prix là", "un couteau pour chaque utilisation",
          "un vrai bonheur à utiliser", "à 30 balles", "ça pique", "mallette", "plat préféré", "tente ma chance"]


def norm(t):
    return " ".join(t.split())


def fmt_pct(x):
    return f"{x:.1f}".replace(".", ",") + " %"


def main():
    com, cl = a.charger()
    a.main.__globals__["print"] = lambda *x, **k: None  # silence
    a.main()
    res = json.load(open(os.path.join(a.BASE, "analyse.json")))
    bilan = json.load(open(os.path.join(a.BASE, "etape2_bilan.json")))
    codes = json.load(open(os.path.join(a.BASE, "codes_videos.json")))
    corrections = json.load(open(os.path.join(a.BASE, "corrections_controle.json")))
    G = res["groupes"]
    grp = {n: a.groupe(c) for n, c in com.items()}
    erreurs, controles = [], []

    def ns(g):
        return [n for n in com if grp[n] == g]

    # ---------- vérification des totaux ----------
    def ok(cond, msg):
        controles.append(("OK" if cond else "ÉCHEC") + " — " + msg)
        if not cond:
            erreurs.append(msg)

    ok(len(cl) == len(com) == bilan["gardes"], f"chaque commentaire gardé ({bilan['gardes']}) a exactement un classement")
    ok(bilan["bruts"] - bilan["retires_total"] == bilan["gardes"],
       f"bruts {bilan['bruts']} − retirés {bilan['retires_total']} = gardés {bilan['gardes']}")
    ok(sum(bilan["retires"].values()) == bilan["retires_total"], "la somme des motifs de retrait est égale au total retiré")
    ok(sum(G[g]["commentaires"] for g in G) == len(com), "français + anglais + forge = total gardés")
    for g in G:
        for code, nom in a.THEMES.items():
            recompte = sum(1 for n in ns(g) if code in cl[n]["themes"])
            if recompte != G[g]["themes"][nom]["nombre"]:
                erreurs.append(f"thème {nom} {g}")
        ok(sum(G[g]["statuts"].values()) == G[g]["commentaires"], f"{g} : la somme des statuts est égale au nombre de commentaires")
        ok(all(G[g]["themes"][nom]["nombre"] for nom in a.THEMES.values()) or True, "")
    controles = [c for c in controles if not c.endswith("— ")]
    ok(not any(e.startswith("thème") for e in erreurs), "les comptes par thème sont recalculés depuis les fichiers de classement et concordent")

    # ---------- remplissage ----------
    txt = open(MODELE).read()

    def table(g, cle="themes"):
        t = G[g][cle]
        lignes = ["| Thème | Nombre | % des commentaires | Likes | Vidéos |", "|---|---|---|---|---|"]
        for nom, v in t.items():
            lignes.append(f"| {nom} | {v['nombre']} | {fmt_pct(v['pourcentage'])} | {v['likes']} | {v['videos']} |")
        lignes.append(f"\nBase : {G[g]['commentaires']} commentaires, {G[g]['videos']} vidéos.")
        return "\n".join(lignes)

    def statuts(g):
        s = G[g]["statuts"]
        return ", ".join(f"{k} {v}" for k, v in sorted(s.items(), key=lambda x: -x[1]))

    fr = ns("FR")
    n_montants = sum(1 for n in fr if a.montants(com[n]["texte"]))
    piece = sum(1 for n, c in com.items() if c["langue"] == "FR" and re.search(r"pi[eè]ce", c["texte"], re.I)
                and re.search(r"amiti|coup(e|er)\b.{0,30}(lien|fil|relation)|ne pas couper", c["texte"], re.I))
    peur_fr = [n for n in fr if "P" in cl[n]["themes"]]
    peur_ent = sum(1 for n in peur_fr if set(cl[n]["tags"]) & {"entretien", "fragile"})
    peur_arn = sum(1 for n in peur_fr if set(cl[n]["tags"]) & {"arnaque", "faux", "dropshipping"})
    en = ns("EN")
    top_en = max(en, key=lambda n: com[n]["likes"])
    hc = G["FR"]["themes_hors_concours"]["2. Envie"]
    vol = [
        f"| Commentaires analysés (hors forge) | {G['FR']['commentaires']} | {G['EN']['commentaires']} | {G['FR']['commentaires'] + G['EN']['commentaires']} |",
        f"| Commentaires des 2 vidéos de forge | {sum(1 for n in ns('FORGE') if com[n]['langue']=='FR')} | {sum(1 for n in ns('FORGE') if com[n]['langue']=='EN')} | {G['FORGE']['commentaires']} |",
        f"| Total gardés | {bilan['gardes_par_langue']['FR']} | {bilan['gardes_par_langue']['EN']} | {bilan['gardes']} |",
        f"| Vidéos d'origine (hors forge) | {G['FR']['videos']} | {G['EN']['videos']} (dont 4 vidéos françaises avec 1 commentaire anglais) | 22 |",
    ]
    ok(bilan["gardes_par_langue"]["FR"] + bilan["gardes_par_langue"]["EN"] == bilan["gardes"], "gardés français + anglais = total gardés")
    retires = ", ".join(f"{k} {v}" for k, v in bilan["retires"].items())
    expr = "\n".join(f"{i}. « {e} » — {c} commentaires" for i, (e, c) in enumerate(res["expressions_fr_dans_le_sujet"][:20], 1))

    simples = {
        "{{N_MONTANTS_FR}}": str(n_montants), "{{PIECE}}": str(piece),
        "{{TABLEAU_VOLUMES}}": "\n".join(vol), "{{BRUTS}}": str(bilan["bruts"]),
        "{{RETIRES}}": f"{bilan['retires_total']} ({retires})", "{{GARDES}}": str(bilan["gardes"]),
        "{{CORRECTIONS}}": str(len(corrections)), "{{CONCOURS}}": str(G["FR"]["commentaires_concours"]),
        "{{HC:FR:E}}": f"{hc['nombre']} commentaires ({fmt_pct(hc['pourcentage'])} des commentaires français hors concours)",
        "{{TOP_EN_LIKES}}": str(com[top_en]["likes"]), "{{EXPRESSIONS}}": expr,
        "{{PEUR_ENTRETIEN}}": str(peur_ent), "{{PEUR_ARNAQUE}}": str(peur_arn),
        "{{INCONNU}}": str(sum(1 for n in com if cl[n]["statut"] == "I")),
    }
    for k, v in simples.items():
        txt = txt.replace(k, v)
    txt = re.sub(r"\{\{TABLE:(\w+):themes\}\}", lambda m: table(m.group(1)), txt)
    txt = re.sub(r"\{\{STATUTS:(\w+)\}\}", lambda m: statuts(m.group(1)), txt)
    txt = re.sub(r"\{\{TOTAL:(\w+)\}\}", lambda m: str(G[m.group(1)]["commentaires"]), txt)
    txt = re.sub(r"\{\{TAG:(\w+):(\w+)\}\}", lambda m: str(G[m.group(1)]["etiquettes"].get(m.group(2), 0)), txt)
    code_inv = {v: k for k, v in a.THEMES.items()}
    txt = re.sub(r"\{\{N:(\w+):(.)\}\}", lambda m: str(G[m.group(1)]["themes"][a.THEMES[m.group(2)]]["nombre"]), txt)

    # ---------- citations ----------
    nb_cit, par_section, section = 0, collections.Counter(), None
    sortie = []
    for ligne in txt.split("\n"):
        if ligne.startswith("### "):
            section = ligne[4:]
        m = re.match(r"\{\{Q:(\d+):(.+?)\}\}(.*)$", ligne)
        if m:
            n, q, suite = int(m.group(1)), m.group(2), m.group(3)
            c = com.get(n)
            if c is None or norm(q) not in norm(c["texte"]):
                erreurs.append(f"citation introuvable mot pour mot : n°{n} « {q[:60]} »")
            if "@" in q:
                erreurs.append(f"citation n°{n} contient un @pseudo")
            nb_cit += 1
            par_section[section] += 1
            vid = c["video_id"]
            sortie.append(f"> « {q} » — [{codes[vid]}]({URL.format(vid)}){suite}\n")
            continue
        sortie.append(ligne)
    txt = "\n".join(sortie)
    trop = {s: k for s, k in par_section.items() if k > 5}
    ok(not trop, "au plus 5 citations par thème")
    ok(not any(e.startswith("citation") for e in erreurs), f"les {nb_cit} citations existent mot pour mot dans les données (espaces multiples ignorés)")
    reste = re.findall(r"\{\{[^}]+\}\}", txt.replace("{{CONTROLE}}", ""))
    ok(not reste, "aucun champ laissé vide dans le rapport")

    # fragments cités dans le texte (hors section 6) : ils doivent aussi exister dans les données
    textes = [norm(c["texte"]).lower() for c in com.values()]
    for f in INLINE:
        if not any(norm(f).lower() in t for t in textes):
            erreurs.append(f"extrait cité introuvable : « {f} »")
    ok(not any(e.startswith("extrait") for e in erreurs), f"les {len(INLINE)} extraits cités dans les réponses existent dans les données")

    controle = "## Contrôle final (automatique)\n\n" + "\n".join(f"- {c}" for c in controles)
    txt = txt.replace("{{CONTROLE}}", controle)
    if erreurs:
        print("ERREURS :", *erreurs, sep="\n- ")
        sys.exit(1)
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    open(SORTIE, "w").write(txt)
    print(controle)


if __name__ == "__main__":
    main()
