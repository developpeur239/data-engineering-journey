# Bar Pilote

Une app très simple pour gérer un bar de quartier au Cameroun comme un pro.
Elle marche **sans internet**, en français, avec de gros boutons et des images.

## Ce que fait l'app

| Écran | À quoi ça sert |
|---|---|
| **Vendre** | Touche les boissons, choisis la table, encaisse : Cash (l'app calcule la monnaie à rendre), Mobile Money (OM / MoMo) ou Ardoise (crédit). |
| **Stock** | Voit ce qui reste. **+ Livraison** quand le dépôt livre. **Compter** une fois par semaine : l'app dit s'il manque des bouteilles. |
| **À acheter** | La liste de courses : quel produit, combien de casiers, avant quel jour, et combien d'argent prévoir. Elle tient compte du weekend. Bouton pour copier la liste dans WhatsApp. Elle dit aussi quels produits **ne pas racheter** (ils dorment) et lesquels rapportent le plus. |
| **Bénéfice** | Ce que tu as vraiment gagné (ventes − prix d'achat − dépenses − manquants), aujourd'hui / 7 jours / 30 jours. Cash, Mobile Money, ardoise. Bénéfice par activité : boissons, nourriture, habits, bureautique… Qui te doit de l'argent. Dépenses (loyer, ENEO, glace, salaire). |
| **Réglages** | Nom du bar, produits et prix, tous les combien de jours tu achètes, nombre de tables, sauvegarde. |

## Comment l'app calcule ce qu'il faut acheter

1. Elle regarde tes ventes des 4 dernières semaines, **jour par jour** (le samedi n'est pas le mardi).
2. Elle prévoit ce que tu vas vendre jusqu'à tes prochains achats (7 jours par défaut) + le temps de livraison.
3. Elle ajoute 15 % de sécurité, enlève ce que tu as déjà, et arrondit en casiers / packs / cartons.
4. Elle te dit le jour où tu tomberas en rupture : **Aujourd'hui** (rouge), **Avant tel jour** (orange), ou **Prochains achats**.

## Installer sur un téléphone

1. Mets le dossier `bar-pilote` sur un hébergement gratuit (GitHub Pages, Netlify…).
2. Ouvre le lien dans Chrome sur le téléphone Android.
3. Menu ⋮ → **Ajouter à l'écran d'accueil**. L'app s'ouvre comme une vraie app, même sans connexion.

Les données restent dans le téléphone. Dans **Réglages → Copier la sauvegarde**, envoie-toi la sauvegarde sur WhatsApp chaque semaine pour ne rien perdre.

## Au départ

L'app s'ouvre avec des **ventes d'exemple** pour montrer comment elle marche.
Touche **Commencer avec mon bar** : les exemples sont effacés, tu gardes la liste des produits, puis tu comptes ton vrai stock.

## Fichiers

- `index.html` : toute l'app (HTML + CSS + JavaScript, aucune dépendance)
- `sw.js` : fait marcher l'app sans internet
- `manifest.webmanifest`, `icon.svg` : pour l'installer sur l'écran d'accueil
