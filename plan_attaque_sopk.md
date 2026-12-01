# Plan d'attaque : app SOPK / SMOP (France d'abord)

**Date :** 1er décembre 2026.
**S'appuie sur :** `validation_verticales_hyrox_sopk_menopause.md` et le scan des mots-clés de l'App Store français du 1er décembre 2026.

---

## 0. Ce qu'il faut savoir avant de commencer

**Le créneau SOPK attire déjà beaucoup de monde.** Sur l'App Store français, **54 apps** répondent aux recherches SOPK, SMOP, PCOS ou équilibre hormonal, et **une quarantaine sont sorties en 2026**. Presque toutes n'ont **aucun avis**. Ce sont des clones produits en série, souvent par des studios étrangers.

| App | Sortie | Avis en France | Ce qu'il faut en retenir |
|---|---|---|---|
| **Solaia** : équilibre hormonal | Janvier 2026 | **2 512** | **Le vrai leader, n° 48 du Top Grossing Santé et forme.** Positionnement large « hormones », scanner d'assiette par IA, recettes, conseils selon le cycle. Prix : 8,99 à 24,99 € par mois, 35 à 80 € par an. |
| Selena (SOPK) | Novembre 2025 | 162 | Française. Reproche dans les avis : « pas assez complet vu le prix ». |
| Niki Coach SOPK SMOP | Mars 2025 | 61 | Française, coach |
| Une quarantaine d'autres | 2026 | 0 à 17 | Éclore, Pea, Ciora, Sage, Cassia, Luneva, Ovelle, Cyli, Nyra, Omelia… |

**Ce que ça implique :**
1. **Être présent sur le mot-clé ne suffit pas.** Il y a déjà 40 apps dessus et aucune ne décolle. La différence se fera sur la **confiance**, la **qualité** et la **distribution** : contenu, partenaires, puis publicité.
2. **Solaia prouve que le marché paie.** Elle a été lancée en janvier 2026 et figure déjà dans le top 50 des ventes. Votre concurrent à battre est Solaia, pas les clones.
3. **Les mots-clés de niche restent peu disputés.** Les 10 premiers résultats ont une médiane d'avis inférieure à 15 sur presque tous les termes (voir la section 5). Une app de qualité, avec des avis réels, peut les dominer en quelques semaines.

---

## 1. Positionnement : « l'app SOPK en laquelle on peut avoir confiance »

Les avis négatifs du marché américain (221 analysés) et du marché français posent tous le même problème : la **défiance**. Paiement exigé avant tout essai, publicités « gratuites » trompeuses, prélèvements après résiliation, faux médecins générés par IA, contenu générique.

**Les quatre piliers de différenciation :**

| Pilier | Concrètement | Ce que ça corrige |
|---|---|---|
| **1. Honnêteté du modèle** | Suivi **gratuit pour toujours**. Prix affiché **avant** le questionnaire. Essai de 7 jours avec rappel avant la fin. Désabonnement expliqué dans l'app. Pas d'abonnement à la semaine. | « Paywall sans essai », « prélevée après résiliation », « dit gratuit mais payant » |
| **2. Crédibilité réelle** | Contenu co-construit avec une **diététicienne nutritionniste diplômée**, nommée et photographiée. Sources citées : recommandations internationales sur le SOPK, nouvelle dénomination SMOP. Pas de faux experts. | « Faux médecins IA », « contenu générique trouvable partout » |
| **3. Personnalisation véritable** | Un plan qui dépend de l'objectif : énergie, peau, cycle, poids ou fertilité. Il s'ajuste chaque semaine selon les symptômes notés. | « Pas assez complet », « trop simple pour le prix » |
| **4. Inclusion** | Tous les poids, tous les objectifs, sans culpabilisation. Le SOPK n'est pas réduit à la perte de poids ou à la fertilité. | Une app qui refuse les poids supérieurs à 158 kg ; ton culpabilisant |

**Promesse en une phrase (proposition) :** *« Comprendre ton SOPK/SMOP et manger pour te sentir mieux, avec une diététicienne, sans piège à l'abonnement. »*

---

## 2. Périmètre de la première version (4 à 6 semaines de développement)

**Une seule boucle principale :** *noter, comprendre, ajuster.*

### Gratuit, pour toujours
- **Journal des symptômes en un geste :** cycle et règles, acné, pilosité, chute de cheveux, fatigue, fringales, humeur, sommeil.
- **Calendrier du cycle,** y compris pour les cycles irréguliers. C'est le cas général avec le SOPK, alors que les apps de règles classiques supposent des cycles réguliers.
- **Bilan hebdomadaire** simple.
- **Fiches d'éducation** validées par la diététicienne : SOPK/SMOP, index glycémique, résistance à l'insuline, mythes.

### Premium (l'abonnement)
- **Plan repas de la semaine** à index glycémique bas, adapté aux goûts, au budget et aux régimes (végétarien, halal, sans lactose…), avec **liste de courses**.
- **Photo de l'assiette :** retour pédagogique sur l'équilibre du repas (protéines, fibres, sucres rapides). Volume limité par jour pour maîtriser le coût de l'IA.
- **Liens entre alimentation, sommeil, activité et symptômes,** visibles au bout de quelques semaines.
- **Résumé à exporter pour la consultation :** vos notes des 3 derniers mois, en PDF, à montrer à votre médecin. Le résumé compile, il n'interprète pas.

### À ne pas faire dans la première version
Communauté ou forum, montres connectées, module fertilité ou ovulation, téléconsultation. Ces fonctions viendront après avoir prouvé que les utilisatrices restent.

### Technique (suggestion)
- **Application :** Flutter ou React Native (Expo), pour iOS et Android avec un seul code.
- **Abonnements :** **RevenueCat**, gratuit jusqu'à un certain volume. C'est aussi ce qui permet d'afficher des revenus vérifiés sur TrustMRR.
- **Serveur :** Supabase ou Firebase.
- **IA :** une API de modèle de langage pour le plan et la photo, avec un plafond par utilisatrice et des réponses mises en cache.

---

## 3. Prix (proposition)

| Formule | Prix | Repère |
|---|---|---|
| Gratuit | 0 € | Suivi, calendrier et fiches d'éducation |
| Premium mensuel | **8,99 €** | Selena : 9,99 € · Solaia : 8,99 à 24,99 € |
| Premium annuel | **44,99 €** (soit environ 3,75 € par mois), mise en avant | Selena : 39,99 € · Solaia : 35 à 80 € |
| Essai | 7 jours, avec rappel 24 h avant la fin | Répond à « pas d'essai gratuit » |

Évitez l'abonnement à la semaine : il est perçu comme prédateur dans les avis. Évitez aussi les promotions trompeuses du type « offre de rétention » qui se termine en prélèvement plein tarif, reprochées à PCOS Pal et à Lila.

---

## 4. Cadre légal et réglementaire (⚠️ à valider avec un juriste spécialisé en santé numérique)

1. **Rester une app « bien-être et éducation » :**
   - pas de diagnostic, pas de conseil sur les médicaments, pas de promesse de « traiter » ou de « guérir » ;
   - même avertissement que Solaia : *« Application éducative d'auto-amélioration ; aucun usage clinique ni diagnostic. »*

   Au-delà, l'app risque d'être qualifiée de **dispositif médical** au sens du règlement européen, avec une certification obligatoire.
2. **Données de santé, catégorie sensible du RGPD :**
   - consentement explicite ;
   - minimisation des données ;
   - hébergement adapté. En France, vérifier si un **hébergeur certifié données de santé (HDS)** est nécessaire, ou si les données peuvent rester stockées sur le téléphone.
3. **Respect des règles de l'App Store** sur les apps de santé : affirmations prudentes et politique de confidentialité claire.
4. **Contrat écrit avec la diététicienne :** validation du contenu, droit d'utiliser son nom et sa photo, rémunération.

---

## 5. Acquisition sans budget publicitaire

### 5.1 Référencement sur l'App Store : la base

**Concurrence par mot-clé (scan du 1er décembre 2026, France) :**

| Mot-clé | Médiane des avis, top 10 | Leader actuel |
|---|---|---|
| sopk | 5 | Éclore (10 avis), Selena (162) |
| **smop** | 15 | Éclore (10), Selena (162), Solence (14) |
| ovaires polykystiques | 0 | Éclore (10) |
| sopk alimentation | 0 | Cassia (0), Selena (162) |
| sopk recette | 7 | Selena (162) |
| sopk régime | 3 | Pea (5) |
| sopk fertilité | 2 | Life (5 933, app de règles généraliste) |
| sopk cycle | 10 | Selena (162) |
| hirsutisme | 0 | PCOS Journey (9) |
| acné hormonale | 0 | — |
| règles irrégulières | 2 | Cycles (9 219) |
| index glycémique | 1 | IG Indice (2 782) |
| équilibre hormonal | 1 | **Solaia (2 512)** |
| santé hormonale | 4 | **Solaia (2 512)** |

**Recommandations pour la fiche App Store :**
- **Titre** (30 caractères maximum) : `[Nom] : SOPK & SMOP`.
- **Sous-titre** (30 caractères maximum) : par exemple `Alimentation, cycle, symptômes`.
- **Champ mots-clés** (100 caractères) : ovaires, polykystiques, hormonal, insuline, glycémique, hirsutisme, acné, règles, irrégulières, recettes, diététicienne…
- **Captures d'écran :** montrer le prix et la version gratuite. Faire de la transparence un argument visible.
- **Avis :** demander une note **après un moment positif** (premier bilan hebdomadaire), jamais pour débloquer l'app. Cette pratique est très mal vue dans les avis Hyrox et SOPK.

### 5.2 Contenu (principal moteur de croissance sans budget)
- **TikTok et Instagram, un format par jour :**
  - « 3 petits-déjeuners SOPK à index glycémique bas » ;
  - « Mythe ou réalité » ;
  - « Le SOPK s'appelle maintenant SMOP : ce qui change » ;
  - une vidéo de la diététicienne chaque semaine.
- **Un site de recettes SOPK** optimisé pour Google (« recette SOPK », « petit-déjeuner SOPK », « SOPK que manger »), avec un lien vers l'app.
- **Le fondateur visible :** raconter la construction de l'app en public renforce la confiance face aux clones anonymes.

### 5.3 Partenariats
- **Diététiciennes, sages-femmes et endocrinologues** : donner l'accès Premium gratuit à leurs patientes. L'app devient l'outil de suivi qu'elles recommandent.
- **Micro-créatrices atteintes de SOPK** (5 000 à 100 000 abonnés), rémunérées à la commission : 30 à 50 % de la première année d'abonnement.
- **Associations de patientes :** contenu gratuit, présence lors des journées de sensibilisation.

### 5.4 Publicité payante, seulement ensuite
Lancer Meta Ads seulement quand le **revenu par abonnée sur 12 mois** dépasse nettement le **coût d'acquisition d'une abonnée**, mesuré sur un premier test de 300 à 500 €.

---

## 6. Calendrier sur 90 jours

| Semaines | Objectif | Livrables | Seuil pour continuer |
|---|---|---|---|
| **S1-S2** | Valider avant de coder | 5 à 10 entretiens. Rejoindre 5 groupes Facebook ou Instagram SOPK. Page d'attente. 10 vidéos test. Diététicienne partenaire trouvée. | ≥ 300 inscrites sur la page d'attente, **et** ≥ 1 vidéo à plus de 10 000 vues |
| **S3-S8** | Première version | Fonctions de la section 2, écran d'abonnement RevenueCat, fiche App Store optimisée, avertissement légal, mentions RGPD | App acceptée sur l'App Store ; bêta test avec les inscrites |
| **S9-S10** | Lancement | Envoi à la liste d'attente, contenu quotidien, 3 premières créatrices partenaires | ≥ 1 000 téléchargements ; ≥ 30 avis réels |
| **S11-S13** | Mesurer et ajuster | Tableau de bord : conversion de l'essai en payant, rétention à 7 et 30 jours, désabonnements | Conversion essai vers payant ≥ 20 %, rétention à 30 jours ≥ 20 % (objectifs indicatifs) |

---

## 7. Chemin vers 100 000 € de MRR

- **L'équation :** avec la formule annuelle majoritaire (environ 3,75 € par mois et par abonnée, avant la commission d'Apple), il faut **environ 25 000 à 30 000 abonnées payantes**.
- **La France seule** donne un premier palier, de l'ordre de quelques dizaines de milliers d'euros de MRR (estimation à confirmer avec les données réelles).
- **Les leviers d'expansion, dans l'ordre :**
  1. **Élargir à la santé hormonale :** endométriose, périménopause, puis ménopause. Ce sont 17,3 millions de femmes concernées en France, et le marché est vide. C'est exactement le terrain de Solaia.
  2. **Traduire** en espagnol, italien et allemand, des marchés moins disputés que l'anglais.
  3. **Publicité payante** une fois la rentabilité par abonnée prouvée.

---

## 8. Risques principaux

| Risque | Parade |
|---|---|
| Solaia ajoute un module SOPK | Être plus spécialisée et plus crédible sur le SOPK, avec la diététicienne, avant d'élargir |
| Les clones copient vos fonctions | La confiance, la marque et la communauté ne se copient pas |
| Coût de l'IA par utilisatrice | Volume limité par jour, cache, plans hebdomadaires générés une seule fois |
| Requalification en dispositif médical | Périmètre « éducation et bien-être » strict, revu par un juriste |
| Peu de téléchargements à l'arrivée | Le seuil de validation S1-S2 évite de coder pour rien |
