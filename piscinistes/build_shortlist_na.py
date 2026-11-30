"""Shortlist Nouvelle-Aquitaine : piscinistes indépendants qui paient de la publicité Google, avec constats
de la relecture visuelle des captures. Reprend la Gironde (build_shortlist.py) et ajoute les autres départements.
Sortie : ../piscinistes_nouvelle_aquitaine_pub.md + ../piscinistes_nouvelle_aquitaine_pub.csv"""
import csv, json, re
import build_shortlist as G   # Gironde : constats et données déjà établis (exécute aussi la génération Gironde)

rows = {r["siren"]: r for r in json.load(open("rows_na.json"))}
vis = json.load(open("audit_visuel_na.json"))
n = lambda v: int(re.sub(r"\D", "", str(v or "")) or 0)
DEP = {"16": "Charente", "17": "Charente-Maritime", "19": "Corrèze", "24": "Dordogne", "33": "Gironde", "40": "Landes",
       "47": "Lot-et-Garonne", "64": "Pyrénées-Atlantiques", "79": "Deux-Sèvres", "86": "Vienne", "87": "Haute-Vienne"}

CONSTATS = {
    "904975117": {"nom": "Eder Piscine", "offre": "site mobile + relance devis",
                  "vu": ["Mobile : ni téléphone ni bouton devis au premier écran ; seulement le nom et un slogan sur photo.",
                         "La fenêtre de cookies couvre la moitié de l'écran."],
                  "email": ["sur téléphone, en arrivant sur votre site, on ne voit ni votre numéro ni comment demander un devis",
                            "le visiteur qui a cliqué sur votre annonce doit chercher par lui-même comment vous joindre"]},
    "392889556": {"nom": "Piscine Ambiances (Aqua Services)", "offre": "site mobile + relance devis",
                  "vu": ["Mobile : le logo ne s'affiche pas (carré gris), ni téléphone ni bouton devis au premier écran.",
                         "Fenêtre de cookies + page d'accueil d'environ 30 écrans de haut sur mobile."],
                  "email": ["sur téléphone, votre logo ne s'affiche pas et on ne voit ni votre numéro ni comment demander un devis",
                            "la page d'accueil fait une trentaine d'écrans : le visiteur venu d'une annonce risque de décrocher avant de vous contacter"]},
    "834941270": {"nom": "Piscine Plaisir", "offre": "relance automatique des devis",
                  "vu": ["Site bien conçu : barre fixe « Consultez nos tarifs » + téléphone toujours visible.",
                         "Ils génèrent donc des demandes : l'enjeu est la suite donnée aux devis."],
                  "email": ["votre site fait bien le travail : tarifs et téléphone sont accessibles en permanence",
                            "avec vos annonces actives, la question est surtout ce que deviennent les devis envoyés qui ne sont pas signés tout de suite"]},
    "794804781": {"nom": "Cap Piscines", "offre": "site mobile + relance devis",
                  "vu": ["Mobile : logo, slogan « Aussi idyllique que durable », mais ni téléphone ni bouton devis au premier écran.",
                         "Fenêtre de cookies + page d'environ 18 écrans."],
                  "email": ["sur téléphone, on voit un beau visuel mais ni votre numéro ni de bouton pour demander un devis",
                            "le visiteur venu d'une annonce doit chercher comment avancer sur son projet"]},
    "431492586": {"nom": "Bella Piscines", "offre": "relance devis",
                  "vu": ["Mobile : téléphone de l'agence bien visible en haut.",
                         "Fenêtre de cookies au centre de l'écran ; pas de bouton devis au premier écran."],
                  "email": ["votre numéro est bien visible sur téléphone, mais aucun bouton ne permet de demander un devis dès l'arrivée",
                            "et les devis envoyés mais pas encore signés méritent une relance systématique"]},
    "481257038": {"nom": "Hydropur Piscines (Morinaud & Fils)", "offre": "relance automatique des devis",
                  "vu": ["Site bien conçu : bouton « Demander un devis » et note 4,9/5 visibles.", "Pas de numéro de téléphone visible au premier écran."],
                  "email": ["votre site met bien en avant la demande de devis et votre note de 4,9",
                            "avec vos annonces actives, l'enjeu est la relance des devis envoyés qui ne sont pas encore signés"]},
    "400564043": {"nom": "Espace Loisir Piscine", "offre": "site mobile",
                  "vu": ["Mobile : nom et activité (Jarnac) bien affichés, mais ni téléphone ni bouton devis au premier écran.", "Bandeau cookies en bas."],
                  "email": ["sur téléphone, on comprend bien votre activité mais on ne voit ni votre numéro ni comment demander un devis",
                            "le visiteur venu d'une annonce doit chercher comment vous joindre"]},
    "483093118": {"nom": "Piscines Delmas", "offre": "site mobile",
                  "vu": ["Mobile : la fenêtre de cookies couvre presque tout l'écran ; ni téléphone ni bouton devis visibles."],
                  "email": ["sur téléphone, la fenêtre de cookies cache presque tout l'écran et on ne voit ni votre numéro ni de bouton devis",
                            "le visiteur venu d'une annonce n'a aucune piste pour vous contacter"]},
    "823569082": {"nom": "Select Piscines", "offre": "site mobile",
                  "vu": ["Mobile : seulement un bouton « Contactez-nous » ; ni téléphone ni mot « devis »."],
                  "email": ["sur téléphone, le seul moyen visible de vous joindre est un bouton « Contactez-nous » : pas de numéro, pas de demande de devis",
                            "un visiteur pressé venu d'une annonce préfère souvent appeler directement"]},
    "922714340": {"nom": "PM Piscine & Maçonnerie", "offre": "relance devis (site géré par Linkeo)",
                  "vu": ["Annonces diffusées par l'agence Linkeo.", "Mobile : la fenêtre de cookies couvre tout l'écran."],
                  "email": ["sur téléphone, la fenêtre de cookies couvre tout l'écran à l'arrivée",
                            "et les devis envoyés mais pas encore signés méritent une relance systématique"]},
    "910197284": {"nom": "Aqualand Piscine", "offre": "relance automatique des devis",
                  "vu": ["Site exemplaire sur mobile : « Devis gratuit », « Obtenir un devis » et téléphone au premier écran."],
                  "email": ["votre site est l'un des mieux faits que j'ai vus : devis et téléphone sont accessibles dès l'arrivée",
                            "la question devient ce que deviennent les devis envoyés qui ne sont pas signés tout de suite"]},
}
EXCLUS = {"883118481": "plouf.fr = boutique de maillots de sécurité (homonyme)", "922537592": "bypiscine.com = boutique en ligne de pompes à chaleur",
          "487679573": "site d'un homonyme dans le Var / Alpes-de-Haute-Provence"}

items = []
for sid, v in vis.items():
    if sid in EXCLUS or sid not in CONSTATS:
        continue
    items.append({"sid": sid, "r": rows[sid], "v": v, "c": CONSTATS[sid], "dep": rows[sid]["departement"],
                  "tot": n(v.get("annonces_google_total")), "j30": n(v.get("annonces_google_30j"))})
# Gironde (constats de build_shortlist.py)
rows33 = {r["siren"]: r for r in json.load(open("rows.json"))}
vis33 = json.load(open("audit_visuel.json"))
for sid, c in G.CONSTATS.items():
    v = vis33[sid]
    items.append({"sid": sid, "r": rows33[sid], "v": v, "c": c, "dep": "33",
                  "tot": n(v.get("annonces_google_total")), "j30": n(v.get("annonces_google_30j"))})
items.sort(key=lambda x: (-x["j30"], -x["tot"]))
inactifs = [(sid, rows[sid], v) for sid, v in vis.items() if sid not in CONSTATS and sid not in EXCLUS]


def prenom(d):
    m = re.match(r"([A-Za-zÀ-ÿ\-]+)", d or "")
    return m.group(1).title() if m and not re.search(r"SAS|SARL|HOLDING|GROUPE", (d or "").split(" (")[0]) else None


md = ["# Piscinistes de Nouvelle-Aquitaine qui paient de la publicité Google", "",
      "Méthode : 516 piscinistes hors Gironde + 270 en Gironde (API entreprises) → sites trouvés et validés → "
      "publicité vérifiée sur le Centre de transparence des annonces de Google → sites des annonceurs ouverts dans un vrai navigateur "
      "(ordinateur + iPhone) → captures relues une à une.", "",
      f"**{len(items)} piscinistes indépendants retenus**, classés par nombre d'annonces sur les 30 derniers jours. "
      "Exclus : réseaux nationaux (Cash Piscines, Hydro Sud, Solidpool), boutiques en ligne et homonymes.", "",
      "> Publicité Facebook / Instagram : en attente de l'API officielle de Meta.", "",
      "| # | Entreprise | Dép. | Annonces 30 j (total) | Offre |", "|---|---|---|---|---|"]
md += [f"| {i} | {x['c']['nom']} | {DEP[x['dep']]} | {x['j30']} ({x['tot']}) | {x['c']['offre']} |" for i, x in enumerate(items, 1)]
md += [""]
for i, x in enumerate(items, 1):
    r, v, c = x["r"], x["v"], x["c"]
    p = prenom(r["dirigeants"])
    md += [f"## {i}. {c['nom']} — {(r['ville'] or '').title()} ({DEP[x['dep']]})",
           f"- **Annonces Google** : {x['tot']} au total, **{x['j30']} sur les 30 derniers jours**",
           f"- **Effectif** : {r['effectif']} · **Site** : {v.get('final_url') or v['url']} · **Dirigeant(s)** : {r['dirigeants'] or 'n.c.'}",
           f"- **Offre à proposer** : {c['offre']}", "- **Ce que montrent les captures** :"] + [f"  - {y}" for y in c["vu"]] + [
           f"- **Captures** : `piscinistes/captures/{x['sid']}_mobile_ecran1.jpg` · `{x['sid']}_ordi_ecran1.jpg`", "",
           "**E-mail (brouillon)**", "",
           f"> Objet : {c['nom']} – ce que voient vos visiteurs venus de Google", ">",
           f"> Bonjour{' ' + p if p else ''},", ">",
           f"> Je vois que {c['nom']} diffuse des annonces sur Google. J'ai ouvert votre site comme le ferait un client qui clique sur l'une d'elles : {c['email'][0]}.", ">",
           f"> {c['email'][1][0].upper() + c['email'][1][1:]}.", ">",
           "> Je peux vous montrer en 15 minutes, captures à l'appui, ce que je ferais pour transformer plus de ces clics en demandes de devis, "
           "puis en devis signés grâce à une relance automatique.", ">", "> Seriez-vous disponible cette semaine ?", ">", "> [Prénom Nom] – [téléphone]", ""]
md += ["## À surveiller : annonceurs sans annonce sur les 30 derniers jours", ""]
md += [f"- {r['nom'].title()} ({DEP[r['departement']]}) – {n(v.get('annonces_google_total'))} annonce(s) au total – {v.get('final_url') or v['url']}" for sid, r, v in inactifs]
open("../piscinistes_nouvelle_aquitaine_pub.md", "w", encoding="utf-8").write("\n".join(md))

with open("../piscinistes_nouvelle_aquitaine_pub.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["rang", "entreprise", "departement", "ville", "effectif", "annonces_google_30j", "annonces_google_total", "site", "dirigeants",
                "offre", "constats_captures", "siren"])
    for i, x in enumerate(items, 1):
        w.writerow([i, x["c"]["nom"], DEP[x["dep"]], x["r"]["ville"], x["r"]["effectif"], x["j30"], x["tot"], x["v"].get("final_url") or x["v"]["url"],
                    x["r"]["dirigeants"], x["c"]["offre"], " | ".join(x["c"]["vu"]), x["sid"]])
for i, x in enumerate(items, 1):
    print(i, x["c"]["nom"], "|", DEP[x["dep"]], "|", x["j30"], "(", x["tot"], ")", "|", x["r"]["effectif"], "|", x["c"]["offre"])
print("à surveiller :", len(inactifs))
