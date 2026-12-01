# Analyse des avis des meilleures apps SOPK / SMOP

**Date d'extraction :** 1er décembre 2026.
**Corpus :** **605 avis écrits** sur l'App Store, en France et aux États-Unis, répartis entre **9 apps** du créneau.
**Données brutes :** `data/avis_apps_sopk_2026-12-01.csv` (sans les pseudonymes des auteurs).
**Script de codage des thèmes :** `data/codage_themes_avis.py`.

---

## 1. Le corpus

| App | Pays | Avis écrits | Note moyenne des avis écrits | Part d'avis négatifs (1-2 ★) | Profil |
|---|---|---|---|---|---|
| **Cysterhood** | États-Unis | 221 | **4,29** | 15 % | App d'une créatrice : recettes, sport, communauté, appels en direct |
| PCOS Tracker App | États-Unis | 135 | **1,06** | **99 %** | Modèle à ne pas suivre (facturation) |
| PCOS Pal | États-Unis | 100 | 3,20 | 44 % | Scanner, recettes ; support humain très présent |
| **Solaia** | France | 59 | 3,27 | 36 % | **Leader français**, n° 48 du Top Grossing |
| PCOS Polly | États-Unis | 31 | 3,23 | 42 % | Chat IA, scanner, recettes |
| EndoCare | France | 30 | 4,73 | 3 % | Endométriose, sujet voisin du SOPK |
| Briom PCOS | États-Unis | 15 | 1,93 | 80 % | Bugs et paiement obligatoire |
| Selena | France | 8 | 4,75 | 0 % | Scanner, suivi du cycle |
| Niki Coach SOPK SMOP | France | 6 | 5,00 | 0 % | **Coaching humain en visio** |

**Limites :**
- **Le flux public d'Apple** ne fournit que les avis récents (500 au maximum par app et par pays), et seulement les avis **écrits**. Ceux-ci sont plus négatifs que les notes seules : Solaia est notée 4,6 sur l'App Store, mais 3,27 en moyenne dans ses avis écrits.
- **Les thèmes ont été codés par mots-clés**, en français et en anglais. C'est une estimation : un avis peut relever de plusieurs thèmes.
- **Avis possiblement sollicités :** Cysterhood présente des **pics de 5 étoiles le même jour**. Il y en a 14 le 10/11/2023, puis 26 entre le 25 et le 27/08/2024. Ce sont probablement des campagnes de demande d'avis auprès de sa communauté. Sa note est sans doute flatteuse.

---

## 2. Ce qui fait fuir : la monétisation, loin devant tout le reste

**Sur 258 avis négatifs, 214 (83 %) parlent d'argent :** prix, absence d'essai, prélèvements ou publicité trompeuse. **Seulement 41 (16 %) parlent de bugs.**

| Thème | Part des avis négatifs qui en parlent |
|---|---|
| Facturation, remboursement, prélèvement | **38 %** |
| Publicité trompeuse, sentiment d'arnaque | **33 %** |
| Prix jugé trop cher | **32 %** |
| Paiement obligatoire, sans essai ni version gratuite | **31 %** |
| Bugs, problèmes techniques | 16 % |
| Recettes jugées insuffisantes | 13 % |
| Contenu générique, « trouvable sur internet » | 7 % |

**Ce que disent les utilisatrices :**
- *« L'application est censée être "gratuite" mais une fois arrivée dessus on nous demande de souscrire à un abonnement cher payé, sans même connaître a minima l'application ! »* (Solaia, 1 ★)
- *« Passée par de la pub sponsorisée Instagram, qui promet un diagnostic gratuit… pour le recevoir il faut payer »* (Solaia, 1 ★)
- *« J'ai été prélevée 34,99 € alors que ça devait être 2,92 € par mois »* (Solaia, 1 ★). C'est une incompréhension du prix annuel affiché en équivalent mensuel.
- *« Another app exploiting women's health issues for money »* (PCOS Polly)
- PCOS Tracker App : **131 avis à 1 étoile sur 135**, qui parlent de prélèvements après résiliation et de 99,99 $ débités sans accord.

**Cas Solaia :** **20 de ses 21 avis négatifs** portent sur la monétisation. Les utilisatrices ne reprochent presque rien au produit : elles reprochent de devoir payer avant de le voir.

---

## 3. Ce qui fait aimer : la nourriture, l'humain, comprendre son corps

| Thème | Part des avis positifs qui en parlent |
|---|---|
| **Recettes, plan de repas** | **40 %** |
| **Humain : créatrice, coach, support** | **31 %** |
| Exercices, sport | 30 % |
| Éducation, comprendre son corps | 28 % |
| Suivi du cycle et des symptômes | 24 % |
| Communauté | 18 % |
| Objectif de perte de poids | 18 % |
| Personnalisation, inclusion | 11 % |
| Scanner de repas | 7 % (mais très cité en France : 10 avis positifs) |

**Les enseignements par app :**

- **Cysterhood, la mieux notée :** son succès repose sur une **personne** (sa créatrice, avec son compte Instagram et son podcast), une **communauté** et des **appels en direct**, plus des recettes et des séances de sport. L'app prolonge une audience déjà existante.
  > *« I have followed the Cysterhood instagram page for over a year… The community is fabulous »*
- **PCOS Pal :** un quart de ses avis positifs citent **« Sarah »**, du support. Elle offre l'accès gratuit aux étudiantes qui n'ont pas les moyens. **Un geste humain transforme une critique sur le prix en avis 5 étoiles.**
  > *« I reached out to Sarah because I'm a college student and can't afford the subscription… she offered a free year »*
- **Niki Coach :** des avis tous à 5 étoiles qui insistent sur l'humain.
  > *« Ce n'est pas de l'IA, c'est une expérience humaine et vraie »* ; *« les sessions en visio… sans culpabilité »*
- **Solaia, en France :** ce qui plaît, c'est le **suivi du cycle avec des conseils adaptés à chaque phase**, l'**alimentation anti-inflammatoire** et le **scanner de repas**.
  > *« Enfin une application pour nous ! … les conseils nutrition s'adaptent à la phase de mon cycle »*
- **EndoCare :** le **bilan PDF des symptômes à apporter en consultation** et le **partage avec le conjoint** sont très appréciés.

---

## 4. Les manques à combler : ce que les utilisatrices demandent

Ce sont des demandes explicites, surtout dans les avis de Solaia, le concurrent direct.

### Saisie et suivi
- **Pouvoir corriger un repas** après l'avoir noté : modifier les quantités et les grammages, ajouter des ingrédients invisibles sur la photo (Solaia, Briom).
- **Préciser le type de repas** au moment du scan : petit-déjeuner, déjeuner, collation, dîner (Solaia).
- **Noter l'eau au fil de la journée, les pas et les séances de sport personnelles,** et **connecter sa montre** (Solaia, 4 avis).
- **Une saisie manuelle des repas** en plus du scan (EndoCare).

### Personnalisation et inclusion
- **Un SOPK sans objectif de perte de poids.** Une utilisatrice de 55 kg pour 1,72 m s'est vu imposer un objectif à 53 kg (Solaia) : *« Un seul type de SOPK est pris en compte »*.
- **Pouvoir cocher plusieurs situations,** par exemple endométriose et perte de poids (Solaia).
- **Des portions adaptées :** après une chirurgie de l'obésité (sleeve), ou pour cuisiner pour plusieurs personnes (Solaia).
- **Plus d'options de contraception :** stérilet au cuivre, aucune contraception (Solaia).
- **L'allaitement et le post-partum** pris en compte (Briom, EndoCare).
- **Les cuisines du monde respectées :** *« it can identify Indian food… I don't feel like I have to abandon my cultural foods »* (PCOS Polly, 5 ★).
- **Les moins de 18 ans,** aujourd'hui exclues (Solaia : âge minimum 18 ans ; Briom : utilisatrice de 16 ans).

### Contenu
- **Plus de recettes, plus variées** : *« on a vite fait le tour »*, *« recettes trouvables sur internet »* (Solaia).
- **De courtes séances de sport** de 5 minutes (Solaia).
- **Une interface plus simple,** avec moins d'informations et de boutons sur l'écran d'accueil (Solaia, 3 ★ : *« complet mais compliqué »*).

---

## 5. Ce que ça change pour votre app (mise à jour du plan)

| Constat | Décision produit |
|---|---|
| 83 % des avis négatifs parlent d'argent | **Le modèle économique est votre premier argument de vente :** version gratuite utile, prix affiché tôt, essai de 7 jours avec rappel. Afficher le prix annuel en clair (« 44,99 € par an, prélevés en une fois ») pour éviter la confusion « 2,92 € par mois ». |
| Le geste humain de « Sarah » convertit des détractrices | **Une politique d'accès solidaire :** étudiantes et petits budgets écrivent au support et obtiennent un tarif réduit ou gratuit. Le support est assuré par une vraie personne, nommée. |
| Cysterhood et Niki Coach gagnent grâce à l'humain | **Mettre une personne en avant :** la diététicienne partenaire et vous. Plus tard, proposer une formule premium avec des sessions de groupe en visio. |
| Les recettes représentent 40 % des avis positifs | **La bibliothèque de recettes est le cœur de l'offre payante :** variée, filtrable (végétarien, halal, sans gluten, cuisines du monde), avec des portions ajustables. |
| Le suivi du cycle par phase plaît, en France surtout | Suivi des symptômes avec **des conseils adaptés à la phase du cycle,** y compris pour les cycles irréguliers. |
| L'objectif imposé de perte de poids fait fuir | **Objectif au choix :** énergie, peau, cycle, bien-être, poids. Aucun objectif de poids par défaut. |
| Les corrections de repas sont impossibles chez Solaia | **Un journal alimentaire modifiable :** quantités, ingrédients, type de repas, saisie manuelle en plus du scan. |
| Le bilan PDF est apprécié chez EndoCare | **Un bilan exportable pour la consultation,** dès la première version. |
| 16 % des avis négatifs parlent de bugs | Une première version courte mais stable. Mieux vaut moins de fonctions que des fonctions qui plantent. |

---

## 6. À retenir

1. **Le marché ne reproche pas aux apps d'être payantes. Il leur reproche de faire payer avant d'avoir montré quoi que ce soit, et de manière opaque.** Les apps bien notées font payer aussi, mais elles ont d'abord créé de la confiance : par une personne, une communauté ou un support humain.
2. **Solaia est vulnérable sur sa monétisation,** pas sur son produit. Une alternative française transparente, avec une vraie version gratuite, a une ouverture nette.
3. **Les trois fonctions qui créent de l'attachement :**
   - les recettes et le plan repas ;
   - le suivi du cycle avec des conseils par phase ;
   - l'accompagnement humain, en complément de l'IA.
