"""Shortlist finale : piscinistes de Gironde qui PAIENT de la publicité Google (Centre de transparence des annonces),
avec les constats de l'audit visuel (captures relues une à une) et un e-mail fondé sur ces constats.
Sorties : ../piscinistes_shortlist_pub.md et colonnes annonces ajoutées à ../piscinistes_gironde_audit.csv"""
import csv, json, re

rows = {r["siren"]: r for r in json.load(open("rows.json"))}
vis = json.load(open("audit_visuel.json"))


def n(v):
    m = re.search(r"\d+", str(v or ""))
    return int(m.group()) if m else 0


# Constats de la relecture visuelle des captures (premier écran mobile et ordinateur)
CONSTATS = {
    "892004417": {
        "nom": "Marc Robin Piscines et Fils", "offre": "site mobile + relance devis",
        "vu": ["Sur ordinateur : téléphone, e-mail, « Demande de devis piscine en ligne » et note Google 4,9 bien visibles.",
               "Sur mobile, premier écran : bandeau photo, menu et grand titre « Accueil », sans téléphone ni bouton devis.",
               "Les boutons « Demandez votre devis piscine / spa en ligne » n'apparaissent qu'au 2e écran, après défilement (vérifié sur iPhone).",
               "Le numéro de téléphone n'est accessible que dans le menu (3 traits), tout en bas d'une longue liste (vérifié sur iPhone).",
               "Page d'accueil de 13 écrans de haut."],
        "email": ["sur téléphone, le premier écran n'affiche qu'une photo et le titre « Accueil » ; il faut faire défiler pour trouver le bouton de devis, et votre numéro n'apparaît qu'en ouvrant le menu, tout en bas de la liste, alors que tout est bien visible sur ordinateur",
                  "or la majorité des gens qui cliquent sur une annonce Google le font depuis leur téléphone"]},
    "794091561": {
        "nom": "Aquanov Piscines", "offre": "relance automatique des devis",
        "vu": ["Site bien construit : note 4,7/5 visible, bouton « Devis gratuit 48h », téléphone cliquable.",
               "Sur mobile, la fenêtre de cookies couvre presque tout le premier écran.",
               "Page d'accueil très longue (environ 20 écrans sur mobile)."],
        "email": ["votre site fait déjà le travail pour générer des demandes : note 4,7 visible, devis gratuit sous 48 h",
                  "avec le volume d'annonces que vous diffusez, l'enjeu se situe surtout après l'envoi du devis : combien sont relancés, et à quel moment ?"]},
    "897450987": {
        "nom": "MR Piscines Gujan (MRPG)", "offre": "site mobile + relance devis",
        "vu": ["Sur mobile : un bouton « Contactez-nous » en haut, mais ni numéro de téléphone ni mot « devis » au premier écran.",
               "Le reste de l'écran est occupé par le logo et une photo.", "Page d'accueil d'environ 5 écrans."],
        "email": ["sur téléphone, votre numéro n'apparaît pas en arrivant sur le site, et rien ne dit qu'on peut obtenir un devis",
                  "le visiteur venu d'une annonce doit chercher comment vous joindre"]},
    "453820896": {
        "nom": "Sun Piscines", "offre": "page d'arrivée",
        "vu": ["Ordinateur et mobile : la page d'accueil n'affiche que trois logos (Bleu Guyane Piscines, Sun Piscines, Atelier SAV).",
               "Aucun texte, aucun téléphone, aucun bouton devis. Sur mobile, le bas de l'écran est un bloc de couleur vide."],
        "email": ["la page sur laquelle arrivent vos visiteurs n'affiche que trois logos : aucun texte, aucun numéro, aucun bouton pour demander un devis",
                  "sur téléphone, la moitié de l'écran est vide"]},
    "850213943": {
        "nom": "Aquitaine Rénovation Piscine", "offre": "site mobile + relance devis",
        "vu": ["Sur mobile : un seul bouton « Nos services » et un bouton WhatsApp. Ni téléphone ni « devis » au premier écran.",
               "15 annonces Google au total, mais aucune sur les 30 derniers jours (campagne arrêtée ou saisonnière).",
               "Page d'accueil d'environ 7 écrans."],
        "email": ["sur téléphone, le seul bouton visible en arrivant est « Nos services » : pas de numéro, pas de demande de devis",
                  "vos annonces Google semblent arrêtées depuis un mois : c'est le bon moment pour préparer la saison avec une page qui convertit mieux"]},
    "899591424": {
        "nom": "ALM Piscine", "offre": "relance devis (site déjà géré par une agence)",
        "vu": ["Annonces diffusées par l'agence Linkeo : un prestataire web est déjà en place.",
               "Mobile : fenêtre de cookies qui couvre l'écran ; derrière, une barre « Menu / Contact / Devis » bien conçue."],
        "email": ["votre site est bien construit, avec un accès direct au devis sur mobile",
                  "la question devient : que se passe-t-il pour les devis envoyés qui ne sont pas signés tout de suite ?"]},
    "981556194": {
        "nom": "Filbleu Piscine", "offre": "site mobile",
        "vu": ["Mobile : logo et icônes (téléphone, Facebook, Instagram), puis un grand espace blanc.",
               "Le titre « Pisciniste à Marcheprime » n'apparaît qu'en bas de l'écran (image qui charge lentement ou mise en page ratée)."],
        "email": ["sur téléphone, en arrivant sur votre site, on voit surtout un grand espace blanc : votre activité n'apparaît qu'en bas de l'écran",
                  "un visiteur venu d'une annonce risque de repartir avant de comprendre ce que vous faites"]},
}
EXCLUS = {"843288911": "terrassement / démolition, pas un pisciniste",
          "334792751": "boutique en ligne de matériel (Zyke), pas un constructeur — annonces en partie via Idealo"}

items = []
for sid, v in vis.items():
    tot, j30 = n(v.get("annonces_google_total")), n(v.get("annonces_google_30j"))
    if not tot or sid in EXCLUS:
        continue
    r, c = rows[sid], CONSTATS.get(sid)
    items.append((sid, r, v, c, tot, j30))
items.sort(key=lambda x: (-x[5], -x[4]))

md = ["# Piscinistes de Gironde qui paient de la publicité Google", "",
      "Méthode : sites ouverts dans un vrai navigateur (ordinateur + iPhone), captures relues une à une, "
      "publicité vérifiée sur le Centre de transparence des annonces de Google (adstransparency.google.com).", "",
      f"Sur 54 sites audités, **{len(items) + len(EXCLUS)} diffusent des annonces Google** ; "
      f"{len(EXCLUS)} écartés ({'; '.join(EXCLUS.values())}).", "",
      "> Publicité Facebook / Instagram : non vérifiée automatiquement (la Bibliothèque publicitaire de Meta "
      "exige l'API officielle ou un compte connecté).", ""]
for i, (sid, r, v, c, tot, j30) in enumerate(items, 1):
    prenom = None
    m = re.match(r"([A-Za-zÀ-ÿ\-]+)", (r["dirigeants"] or ""))
    if m and not re.search(r"SAS|SARL|HOLDING", r["dirigeants"].split(" (")[0]):
        prenom = m.group(1).title()
    md += [f"## {i}. {c['nom']} — {(r['ville'] or '').title()}",
           f"- **Annonces Google** : {tot} au total, **{j30} sur les 30 derniers jours**",
           f"- **Effectif** : {r['effectif']} · **Site** : {v.get('final_url') or v['url']} · **Dirigeant(s)** : {r['dirigeants'] or 'n.c.'}",
           f"- **Offre à proposer** : {c['offre']}",
           "- **Ce que montrent les captures** :"] + [f"  - {x}" for x in c["vu"]] + [
           f"- **Captures** : `piscinistes/captures/{sid}_mobile_ecran1.jpg`, `{sid}_ordi_ecran1.jpg`, `{sid}_ordi_page.jpg`", "",
           "**E-mail (brouillon)**", "",
           f"> Objet : {c['nom']} – ce que voient vos visiteurs venus de Google", ">",
           f"> Bonjour{' ' + prenom if prenom else ''},", ">",
           f"> Je vois que {c['nom']} diffuse des annonces sur Google. J'ai ouvert votre site comme le ferait un client qui clique sur l'une d'elles : "
           f"{c['email'][0]}.", ">",
           f"> {c['email'][1][0].upper() + c['email'][1][1:]}.", ">",
           "> Je peux vous montrer en 15 minutes, captures à l'appui, ce que je corrigerais pour transformer plus de ces clics en demandes de devis, "
           "puis en devis signés grâce à une relance automatique.", ">",
           "> Seriez-vous disponible cette semaine ?", ">", "> [Prénom Nom] – [téléphone]", ""]
open("../piscinistes_shortlist_pub.md", "w", encoding="utf-8").write("\n".join(md))

# colonnes publicité dans le CSV complet
path = "../piscinistes_gironde_audit.csv"
data = list(csv.DictReader(open(path, encoding="utf-8-sig"), delimiter=";"))
for d in data:
    v = vis.get(d["siren"], {})
    d["annonces_google_total"] = n(v.get("annonces_google_total")) if v else ""
    d["annonces_google_30j"] = n(v.get("annonces_google_30j")) if v else ""
data.sort(key=lambda d: (-(d["annonces_google_30j"] or 0 if d["annonces_google_30j"] != "" else -1),
                         -(d["annonces_google_total"] or 0 if d["annonces_google_total"] != "" else -1),
                         -float(d["score_priorite"])))
cols = ["annonces_google_30j", "annonces_google_total"] + [k for k in data[0] if not k.startswith("annonces_google")]
with open(path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols, delimiter=";"); w.writeheader(); w.writerows(data)
for i, (sid, r, v, c, tot, j30) in enumerate(items, 1):
    print(i, c["nom"], "|", tot, "/", j30, "|", r["effectif"], "|", c["offre"])
