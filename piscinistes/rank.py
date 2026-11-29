"""Classement des piscinistes de Gironde et brouillons d'e-mails pour le top 20.
Sorties : ../piscinistes_gironde_audit.csv (toutes les entreprises) et ../piscinistes_top20.md (pitchs)."""
import csv, json, re

rows = json.load(open("rows.json"))
sites = json.load(open("sites_found.json"))
audits = json.load(open("audits.json"))

SIZE = {"20-49": 3, "10-19": 3, "6-9": 2, "3-5": 1.5, "1-2": 1, "0": 0, "non renseigné": 0.5}
# Fuites prioritaires pour une offre « plus de devis signés » (ordre = force de l'argument)
ARG = {
    "Pas d'appel « devis » visible dès la page d'accueil": "aucun bouton « devis » visible en arrivant sur le site",
    "Numéro de téléphone pas visible en haut de la page d'accueil": "le numéro de téléphone n'apparaît pas en haut de la page",
    "Pas de numéro cliquable sur mobile (lien tel:)": "sur mobile, on ne peut pas appeler en un clic",
    "Aucun délai de réponse promis (ex. « réponse sous 24 h »)": "rien n'indique quand le client sera recontacté après sa demande",
    "Avis clients / note Google non affichés": "votre note Google n'est pas mise en avant alors que c'est le premier critère de confiance",
    "Pas de prise de rendez-vous en ligne (visite, étude, showroom)": "impossible de réserver une étude ou une visite en ligne",
    "Aucun moyen de récupérer les visiteurs pas encore prêts (guide, catalogue, newsletter)":
        "les visiteurs qui ne sont pas encore prêts à demander un devis repartent sans laisser leurs coordonnées",
    "Aucun prix ni fourchette de prix affiché": "aucune fourchette de prix, alors que c'est la première question des clients",
}


def first_name(dirigeants):
    for d in (dirigeants or "").split(" ; "):
        m = re.match(r"([A-ZÉÈÀa-zéèêëàâîïôûç\-]+)(?: [A-Za-zéèêëàâîïôûç\-]+)* ([A-ZÉÈÀÂÎÔÛÇ'\-]{2,}(?: [A-ZÉÈÀÂÎÔÛÇ'\-]{2,})*) \(", d)
        if m and not re.search(r"SAS|SARL|HOLDING|GROUPE|CONSEIL|AUDIT", d.split(" (")[0]):
            return m.group(1).title(), m.group(2).title()
    return None, None


out = []
for r in rows:
    a = audits.get(r["siren"], {}) if sites.get(r["siren"]) else {}
    construction = bool(re.match(r"4[123]\.|42\.99|45\.[2-4]", r["naf"]))
    score = SIZE.get(r["effectif"], 0.5) + (2 if construction else 0.5)
    if a.get("site_ok"):
        score += 0.4 * a["nb_fuites"] + (1.5 if (a["google_ads"] or a["meta_pixel"]) else 0) - (2 if a["franchise"] else 0)
    else:
        score -= 1  # sans site : plus difficile à pitcher par l'audit (mais le manque de site est en soi une fuite)
    prenom, nom = first_name(r["dirigeants"])
    out.append({**r, "site_web": a.get("url", ""), "telephone_site": " / ".join(
        t[:2] + " " + t[2:4] + " " + t[4:6] + " " + t[6:8] + " " + t[8:] for t in a.get("tel_trouves", []) if len(t) == 10),
        "type": "construction / installation" if construction else "magasin / distribution",
        "franchise": "oui" if a.get("franchise") else ("?" if not a else "non"),
        "pub_detectee": "Google Ads" * a.get("google_ads", False) + (" + Meta" if a.get("meta_pixel") else "") if a else "",
        "nb_fuites": a.get("nb_fuites", ""), "fuites": " | ".join(a.get("fuites", [])) if a else "pas de site trouvé",
        "score_priorite": round(score, 1), "_audit": a, "_prenom": prenom, "_nom": nom})
out.sort(key=lambda x: -x["score_priorite"])

cols = ["score_priorite", "nom", "enseignes", "siren", "type", "effectif", "ville", "dirigeants", "site_web", "telephone_site",
        "franchise", "pub_detectee", "nb_fuites", "fuites", "naf", "date_creation"]
with open("../piscinistes_gironde_audit.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols, delimiter=";", extrasaction="ignore")
    w.writeheader(); w.writerows(out)

HORS_TOP = re.compile(r"ENTRETIEN|NETTOYAGE|TERRASSEMENT|HIVERNAGE|DEPANNAGE", re.I)   # paniers trop faibles
top = [x for x in out if x["_audit"].get("site_ok") and x["franchise"] != "oui" and not HORS_TOP.search(x["nom"])][:20]
md = ["# Top 20 piscinistes de Gironde à démarcher", "",
      "Classement : taille de l'entreprise, activité de construction, nombre de fuites trouvées sur le site, "
      "publicité détectée. Franchises écartées (décisions marketing prises par le réseau).", "",
      "> Les e-mails sont des **brouillons** à relire : vérifie chaque point sur le site avant d'envoyer.", ""]
for i, x in enumerate(top, 1):
    a = x["_audit"]
    args = [ARG[f] for f in ARG if f in a["fuites"]][:3]
    nom_aff = re.sub(r"\s+", " ", re.sub(r"\s*\(.*?\)", "", x["nom"])).strip().title()
    hello = f"Bonjour {x['_prenom']}," if x["_prenom"] else "Bonjour,"
    md += [f"## {i}. {nom_aff} — {x['ville'].title() if x['ville'] else ''}",
           f"- **Effectif** : {x['effectif']} · **Site** : {x['site_web']} · **Tél.** : {x['telephone_site'] or 'non trouvé'}",
           f"- **Dirigeant(s)** : {x['dirigeants'] or 'non renseigné'}",
           f"- **Fuites ({x['nb_fuites']})** : " + "; ".join(a["fuites"]),
           f"- **Publicité détectée** : {x['pub_detectee'] or 'aucune visible (possible via Google Tag Manager)'}", "",
           "**Brouillon d'e-mail**", "",
           f"> Objet : {nom_aff} – {len(args)} point{'s' if len(args) > 1 else ''} qui font perdre des demandes de devis", ">",
           f"> {hello}", ">",
           f"> J'ai parcouru le site {('d' + chr(39)) if nom_aff[0] in 'AEIOUYH' else 'de '}{nom_aff} comme le ferait un particulier qui veut faire construire sa piscine. "
           f"{['Une chose risque', 'Deux choses risquent', 'Trois choses risquent'][len(args) - 1]} de vous faire perdre des demandes :", ">"]
    md += [f"> {j}. {s[0].upper() + s[1:]}{'.' if j == len(args) else ' ;'}" for j, s in enumerate(args, 1)]
    md += [">",
           "> Ce sont des corrections rapides, et elles ne demandent pas de dépenser plus en publicité. "
           "Je peux vous montrer en 15 minutes à quoi ressemblerait votre page de demande de devis corrigée, "
           "avec la relance automatique des devis qui n'ont pas encore été signés.", ">",
           "> Seriez-vous disponible cette semaine ?", ">", "> [Prénom Nom] – [téléphone]", ""]
open("../piscinistes_top20.md", "w", encoding="utf-8").write("\n".join(md))
for i, x in enumerate(top, 1):
    print(i, x["score_priorite"], "|", x["nom"][:38], "|", x["effectif"], "|", x["ville"], "|", x["nb_fuites"], "fuites |", x["pub_detectee"], "|", x["telephone_site"])
print("franchises écartées du top :", sum(1 for x in out if x["franchise"] == "oui"))
