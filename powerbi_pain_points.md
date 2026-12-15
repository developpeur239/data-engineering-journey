# Power BI en équipe : problèmes récurrents de collaboration

*Recherche documentaire réalisée le 15/12/2026. Les sources sont paraphrasées. Les citations font moins de 15 mots, avec au plus une citation par source. Le détail de chaque source se trouve dans `sources.csv`.*

---

## a. Résumé exécutif

1. Le problème le plus souvent cité est **l'impossibilité d'éditer un même .pbix à plusieurs**. Celui qui enregistre en dernier écrase le travail des autres. Plus de 25 fils de la communauté Fabric et au moins 7 idées en traitent, sur une période de 2017 à 2026.
2. Microsoft ne propose toujours aucun verrou ni indicateur « X est en train d'éditer » dans Desktop. Les idées qui le demandent sont encore au statut « Needs Votes ».
3. La réponse officielle, PBIP + Git + pipelines, est **trop technique** pour les équipes de 2-3 analystes métier. Même les utilisateurs de Git signalent des conflits de fusion sur les fichiers JSON et TMDL.
4. Le deuxième point de douleur est **l'absence de trace « qui a changé quoi »**. Le journal d'audit enregistre les actions (publication, suppression, actualisation), mais pas le contenu des changements (mesures, visuels).
5. Les **licences et le partage** forment le thème le plus volumineux. La hausse de prix d'avril 2025 a fait passer Pro de 10 à 14 $ et PPU de 20 à 24 $. Ce problème relève toutefois de la tarification Microsoft : un outil tiers ne peut pas le résoudre.
6. La **cohérence des mesures** entre rapports est un problème de grandes organisations. La solution reconnue est un modèle sémantique partagé et certifié, c'est-à-dire de la gouvernance plutôt que de la coédition.
7. Les **contributeurs non techniques** n'ont aucun circuit natif pour proposer ou valider un changement. Ils passent par des e-mails, des visuels de feedback tiers ou Power Apps.
8. Le **départ du propriétaire unique** d'un rapport (le « bus factor ») est une douleur sous-estimée mais grave : les actualisations cassent et le .pbix source est introuvable.
9. Conclusion : le besoin d'un **outil léger de coordination** est réel et fréquent pour les petites équipes. Il couvre la réservation du fichier, l'historique lisible, les notes de changement et les demandes de modification. La **coédition temps réel** serait en revanche très coûteuse à construire sur un format binaire.
10. **Limite principale** : Reddit, Stack Overflow, Gartner Peer Community et Medium étaient inaccessibles à nos outils, et les pages du forum Fabric n'ont pu être lues qu'à travers des extraits de recherche. Les fréquences ci-dessous sont donc des ordres de grandeur.

---

## b. Tableau des thèmes (triés par fréquence puis gravité)

| # | Thème | Fréquence observée (fils / idées / articles repérés) | Gravité ressentie | Solution native existante | Potentiel pour un outil léger |
|---|---|---|---|---|---|
| 1 | Écrasement et conflits sur un même .pbix (édition simultanée impossible) | **Très élevée** : environ 25 fils, 7 idées Fabric, 4 fils sur une publication qui écrase un autre rapport | **Bloquant à gênant** (perte de travail) | Aucune dans Desktop. Partiel : modèle sémantique partagé, PBIP + Git, édition web | **Fort**, surtout pour 2-3 personnes |
| 2 | Licences, partage et droits (Pro/PPU, rôles d'espace de travail) | **Très élevée** : environ 15 fils, plus la presse sur la hausse de prix | Bloquant (coût), gênant (rôles) | Capacité Premium/Fabric F64+, publication web (publique) | **Faible** : hors de portée d'un outil tiers |
| 3 | Git/PBIP trop complexe ou conflits de fusion | **Élevée** : environ 12 fils et 7 articles de blog | Gênant | PBIP, TMDL, PBIR, intégration Git Fabric | Moyen : l'outil peut **masquer** Git, pas le remplacer |
| 4 | Absence de trace « qui a changé quoi » et d'historique lisible | **Élevée** : environ 10 fils | Gênant, parfois bloquant (pas de retour arrière sur Report Server) | Journal d'audit (actions seulement), historique de versions OneDrive/SharePoint | **Fort** pour toutes tailles d'équipe |
| 5 | Contributeurs non techniques : proposer et valider un changement | **Moyenne** : environ 8 fils et 2 idées | Gênant | Commentaires, Power Apps, visuels de feedback tiers | **Fort**, surtout pour 2-10 personnes |
| 6 | Déploiement et environnements (dev/test/prod) | **Moyenne** : environ 7 fils et articles | Gênant (équipes structurées) | Pipelines de déploiement (Premium/PPU), fabric-cicd | Faible pour 2-3 personnes, moyen pour les grandes équipes |
| 7 | Cohérence des mesures et prolifération des rapports | **Moyenne** : environ 3 fils et 7 articles de blog (souvent d'éditeurs) | Gênant à grave (confiance dans les chiffres) | Modèles sémantiques partagés et certifiés | Moyen : un catalogue ou dictionnaire léger de mesures |
| 8 | Départ du propriétaire unique (« bus factor ») | **Faible à moyenne** : environ 6 fils, mais idée Fabric avec au moins 7 pages de commentaires | **Bloquant** quand cela arrive | Reprise de propriété (« Take over »), scripts PowerShell | Moyen : inventaire, emplacement du .pbix source, documentation |
| 9 | Performances et taille des fichiers partagés | Moyenne (souvent hors collaboration) | Gênant | PBIT, réduction des données, DirectQuery | Faible |

---

## c. Détail par thème

### 1. Écrasement de modifications et conflits sur un même fichier .pbix

**Problème.** Deux personnes ne peuvent pas travailler en parallèle sur un même .pbix. Si elles ouvrent chacune une copie, celle qui enregistre ou publie en dernier écrase silencieusement l'autre. Desktop n'affiche aucun avertissement quand le fichier est déjà ouvert ailleurs. Une variante fréquente : une publication remplace par erreur un autre rapport, à cause du nom ou de l'identifiant interne, ou bien crée un doublon.

**Contexte.** Il s'agit surtout de petites équipes de 2 à 4 développeurs, avec des licences Pro. Les fichiers sont partagés sur OneDrive, SharePoint ou un dossier réseau. On trouve aussi des équipes plus larges qui cherchent un « workflow ».

**Solutions proposées dans les fils :**
- Séparer le modèle et les rapports : un .pbix porte le modèle sémantique publié, et chaque auteur construit un rapport « fin » qui s'y connecte. C'est la réponse la plus fréquente.
- Découper la propriété par domaine ou par page, avec un responsable unique par rapport.
- Faire des réservations et dépôts (check-out/check-in) dans une bibliothèque SharePoint avec versionnage, ce qui oblige à travailler l'un après l'autre.
- Passer au format PBIP avec Git. Un témoignage indique qu'on se marche encore dessus quand deux personnes éditent la même page.
- Éditer dans le service web. La coédition y est décrite comme fonctionnelle, sauf si deux personnes modifient le même visuel.

**Statut.** Le problème n'est **toujours pas résolu nativement dans Desktop**. Les idées Fabric demandant une ouverture en lecture seule, un indicateur « en cours d'édition » ou un verrouillage automatique datent de 2025-2026 et étaient encore au statut « Needs Votes ». L'édition de modèles sémantiques dans le navigateur permet la collaboration simultanée, mais elle est encore en préversion, enregistre automatiquement et n'offre pas d'annulation. Les récapitulatifs de fonctionnalités de septembre et novembre 2026 n'ont pas pu être lus en entier. Les extraits disponibles évoquent un ruban de rapport sur le web et l'intégration OneDrive/SharePoint, sans coédition temps réel des rapports dans Desktop.

**Sources :**
- [Best way to manage multiple developers on a single PBIX](https://community.fabric.microsoft.com/t5/Desktop/Best-way-to-manage-multiple-developers-on-a-single-PBIX-file/td-p/3169319)
- [Multiple Users at the same time](https://community.fabric.microsoft.com/t5/Desktop/Multiple-Users-at-the-same-time/td-p/3348971) : un testeur confirme que deux utilisateurs ne peuvent pas ouvrir le même .pbix en même temps.
- [Multiple users modify a Power BI file at the same time](https://community.fabric.microsoft.com/t5/Desktop/Multiple-users-modify-a-power-BI-file-at-the-same-time/td-p/2275183) : réponse « c'est voulu », avec la piste SharePoint en réservation et dépôt.
- [co-edit on power bi reports](https://community.fabric.microsoft.com/t5/Service/co-edit-on-power-bi-reports/m-p/932564) : « The latter modification will overwrite the former. »
- [How to lock a PBI file so only one person is editing](https://community.fabric.microsoft.com/t5/Desktop/How-to-lock-a-PBI-file-so-only-one-person-is-editing/td-p/2496294) : « you can not lock power bi desktop file »
- [Two people working on same PBI report simultaneously](https://community.fabric.microsoft.com/t5/Desktop/Two-people-working-on-same-PBI-report-simultaneously/td-p/3553950)
- [Multiple users working on same pbix file](https://community.fabric.microsoft.com/t5/Desktop/Multiple-users-working-on-same-pbix-file/m-p/428567)
- [multiple developers same data model](https://community.fabric.microsoft.com/t5/Desktop/multiple-developers-same-data-model/m-p/3730464)
- [Collaborative develop POWER BI](https://community.fabric.microsoft.com/t5/Desktop/Collaborative-develop-POWER-BI/td-p/652898)
- [Multiple users using PowerBI desktop in parallel](https://community.fabric.microsoft.com/t5/Desktop/Multiple-users-using-PowerBI-desktop-in-parallel/m-p/1136631)
- [Alert that anyone is opening the file](https://community.fabric.microsoft.com/t5/Desktop/Alert-that-anyone-is-opening-the-file/m-p/1233667)
- [Editing report in the same time – is notification possible?](https://community.fabric.microsoft.com/t5/Service/Editing-report-in-the-same-time-is-notification-possible/m-p/3165185)
- Idées Fabric : [Open PBI Desktop as read-only if another person is in the file](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Open-Power-BI-Desktop-as-Read-only-if-another-person-is-in-the/idi-p/4680697), [Add a "User is Editing" indicator](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Add-a-User-is-Editing-Indicator-to-Prevent-PBIX-File-Overwrites/idi-p/4943907), [allow multiple users to collaborate on reports](https://community.fabric.microsoft.com/t5/Fabric-Ideas/allow-multiple-users-to-collaborate-on-reports/idc-p/4554377), [Multiple users within a pbix file](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Multiple-users-within-a-pbix-file/idi-p/4767023), [Report merger / version control](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Power-Bi-report-Merger-version-control/idi-p/4736388), [Automatic update visibility for collaborative reports](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Automatic-Update-Visibility-for-Collaborative-Power-BI-Reports/idi-p/4888610), [Multi-user collaboration on Dataflow Gen2 with edit locking](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Enable-Multi-User-Collaboration-on-Dataflow-Gen2-with-Edit/idi-p/4903424)
- Publication qui écrase un autre rapport : [PowerBI Desktop updates wrong report on publish](https://community.fabric.microsoft.com/t5/Desktop/PowerBI-Desktop-Updates-Wrong-Report-on-Publish/td-p/3305048), [Service overwrote a report with a different report](https://community.fabric.microsoft.com/t5/Service/PowerBI-Service-Overwrote-a-report-with-a-different-report/m-p/938367/highlight/true), [Copy of thin report overwriting original](https://community.fabric.microsoft.com/t5/Service/Copy-of-Thin-Report-Overwriting-Original-When-Publishing-Changes/td-p/3998568)
- [Gartner Peer Community](https://www.gartner.com/peer-community/post/companies-primarily-using-power-bi-analytics-reporting-how-handle-collaboration-lack-thereof-deal-large-dashboards-person-x7sc) : seul l'extrait de recherche était disponible. On y recommande de découper la propriété par domaine et de nommer un propriétaire par tableau de bord.
- [Microsoft Learn – Edit data models in the Power BI service (preview)](https://learn.microsoft.com/power-bi/transform-model/service-edit-data-models)

### 2. Licences, partage et droits

**Problème.** Pour partager hors capacité Premium ou Fabric F64+, l'auteur **et** chaque lecteur doivent avoir une licence Pro ou PPU. De petites équipes découvrent que leurs collègues ne peuvent pas voir le rapport. Elles jugent la capacité Premium hors de prix pour quelques lecteurs. L'intégration dans Teams ou SharePoint ne contourne pas la licence. Les rôles d'espace de travail (Admin, Member, Contributor, Viewer) sont mal compris : un Member peut ajouter des personnes mais pas changer leur rôle, et pour modifier un rôle il faut retirer puis réajouter la personne.

**Contexte.** Les PME et les équipes métier avec quelques auteurs et de nombreux lecteurs occasionnels sont les plus touchées. La hausse de prix d'avril 2025 a été la première en 10 ans.

**Solutions existantes.** Licences Pro pour tous, capacité F64+, « publier sur le web » (public, donc inadapté aux données internes), export PDF ou PowerPoint.

**Pertinence.** Cette douleur est fréquente et bloquante, mais elle est **structurelle**. Un outil de coordination ne la résout pas, et il ne doit pas promettre de contourner les licences. Il ne doit pas non plus ajouter une licence de plus.

**Sources :** [Pro needed to view reports](https://community.fabric.microsoft.com/t5/Service/Pro-needed-to-view-reports/m-p/550137) · [Power BI Pro user trying to share with non-pro team members](https://community.fabric.microsoft.com/t5/Service/Power-BI-Pro-user-trying-to-share-with-nonpro-team-members/m-p/1717548) · [Sharing reports](https://community.fabric.microsoft.com/t5/Service/Sharing-reports/td-p/2966334) · [Licensing](https://community.fabric.microsoft.com/t5/Service/Licensing/m-p/2305434) · [Report viewing problem for my teammates](https://community.fabric.microsoft.com/t5/Report-Server/Report-Viewing-Problem-for-my-teammates/m-p/2246274) · [The Register – hausse Power BI](https://www.theregister.com/2025/04/02/microsoft_power_bi_hikes/) · [CIO – buyers jump ship?](https://www.cio.com/article/3845524/microsoft-is-set-to-hike-its-power-bi-prices-will-buyers-jump-ship-or-just-take-the-hit.html) · [Le Monde Informatique](https://www.lemondeinformatique.fr/actualites/lire-la-hausse-des-prix-de-power-bi-un-pari-risque-pour-microsoft-96321.html) · [Microsoft Learn – Roles in workspaces](https://learn.microsoft.com/power-bi/collaborate-share/service-roles-new-workspaces) · [Difference among admin, member and contributor](https://community.fabric.microsoft.com/t5/Service/difference-among-admin-member-and-contributor/td-p/547253) · [Only Admin can update workspace permissions](https://community.fabric.microsoft.com/t5/Service/Only-Admin-can-update-workspace-permissions-Members-have-to/m-p/2001473) · [Microsoft Learn – Team BI](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-usage-scenario-team-bi) · [DataCamp (FR) – types de licences](https://www.datacamp.com/fr/blog/power-bi-license-types)

### 3. Git / PBIP : la réponse officielle est trop technique et génère ses propres conflits

**Problème.** Microsoft oriente le travail à plusieurs vers PBIP (dossiers JSON et TMDL), Git et l'intégration Git de Fabric. Les fils montrent trois difficultés :
- la courbe d'apprentissage (branches, fusions, Azure DevOps) ;
- des conflits fréquents : deux mesures ajoutées sur deux branches touchent les mêmes lignes de `model.bim`, et une fusion PBIR a mélangé le JSON de deux rapports ;
- dans Fabric, la résolution des conflits ne se fait que partiellement dans l'interface.

Sur les licences limitées (P1 sans Fabric), on renvoie à Azure DevOps, ou à des modèles PBIT dans OneDrive comme versionnage « du pauvre ».

**Solutions.** Le format TMDL (un fichier par objet) réduit les conflits. Tabular Editor propose « Save to Folder ». ALM Toolkit permet de comparer et fusionner. Certains utilisent Git LFS avec verrouillage de fichiers, c'est-à-dire qu'ils reviennent au verrou.

**Constat.** Ce thème confirme que **le besoin de coordination existe même chez les profils techniques**. Pour les analystes métier, Git est perçu comme une barrière.

**Sources :** [Git and PBIR mixes everything](https://community.fabric.microsoft.com/discussions/developer/git-and-pbir-mixes-everything/4708729) · [PBIP merge conflict issues](https://community.fabric.microsoft.com/t5/Developer/Power-BI-developer-mode-pbip-merge-conflict-issues/m-p/3459670) · [Power BI & Version Control with git](https://community.fabric.microsoft.com/t5/Developer/Power-BI-amp-amp-Version-Control-with-git/m-p/4864818) · [Organizing version control for PBI projects](https://community.fabric.microsoft.com/t5/Service/Organizing-Version-Control-for-Power-BI-Projects/td-p/4906527) · [Share your thoughts on PBIP and Fabric Git](https://community.fabric.microsoft.com/t5/Developer/Share-your-thoughts-on-Power-BI-Project-files-PBIP-and-Fabric/m-p/4023572) · [simultaneous work on Power BI dataset problem](https://community.fabric.microsoft.com/t5/Desktop/simultaneous-work-on-Power-BI-dataset-problem/td-p/1609199) · [Microsoft Learn – Git conflict resolution](https://learn.microsoft.com/fabric/cicd/git-integration/conflict-resolution) · [Microsoft Learn – Power BI projects](https://learn.microsoft.com/en-gb/training/modules/manage-semantic-model-lifecycle/3-power-bi-projects) · [Tabular Editor – parallel development](https://docs.tabulareditor.com/onboarding/parallel-development.html) · [SQLServerCentral – Power BI and Git (S. Jones, 2023)](https://www.sqlservercentral.com/editorials/power-bi-and-git) : PBIX « wasn't well suited for version control » · [Red-Gate Simple Talk](https://www.red-gate.com/simple-talk/databases/sql-server/bi-sql-server/source-control-with-git-power-bi-and-microsoft-fabric/) · [Medium – PBIP, Git and team collaboration](https://medium.com/@sam.campitiello/power-bi-projects-git-and-team-collaboration-97d9e6a64d81) (non lu, 403) · [Announcing TMDL preview](https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Announcing-public-preview-of-the-Tabular-Model-Definition/ba-p/5174801)

### 4. Absence de trace « qui a changé quoi »

**Problème.** Les équipes veulent savoir qui a publié la dernière version, quelle mesure a changé et comment revenir en arrière. Le journal d'activité ou d'audit enregistre les **actions**, avec utilisateur et horodatage : publication, suppression, actualisation, export. Il n'enregistre ni le **contenu** des changements ni la différence entre deux versions. La conservation est limitée (30 ou 90 jours selon les sources), et l'accès est souvent réservé aux administrateurs. Sur Power BI Report Server, seule la dernière version est conservée : un rapport écrasé est perdu. L'historique OneDrive/SharePoint existe, mais il n'est pas visible dans Desktop et ne montre pas les différences, puisque le fichier est binaire.

**Solutions.** Exports réguliers du journal d'activité, PBIP + Git pour obtenir un diff, ALM Toolkit pour comparer deux modèles, et des journaux de modifications manuels (tableur, page « changelog » dans le rapport).

**Statut.** Le problème n'est pas résolu pour les profils non techniques.

**Sources :** [Power BI Logs](https://community.fabric.microsoft.com/t5/Service/Power-BI-Logs/td-p/3808419) · [Who triggered dataset refresh](https://community.fabric.microsoft.com/t5/Service/Who-triggered-Dataset-refresh/m-p/1169022) · [Audit history on workspace](https://community.fabric.microsoft.com/t5/Service/Audit-history-on-workspace/m-p/2347467/highlight/true) · [History uploaded reports by users](https://community.fabric.microsoft.com/t5/Service/History-uploaded-reports-by-users-in-work-area/m-p/206202) · [Need to find publish date of a report](https://community.fabric.microsoft.com/t5/Service/Need-to-find-publish-date-of-a-report/m-p/98727/highlight/true) · [I overwrite my report, can I get previous version back?](https://community.fabric.microsoft.com/t5/Report-Server/I-overwrite-my-report-can-I-get-previous-version-back/m-p/397374) · [Compare two versions of a pbix to identify DAX measure changes](https://community.fabric.microsoft.com/t5/Desktop/Compare-two-versions-of-a-pbix-to-identify-DAX-measure-changes/td-p/3174517) · [How to track any changes done in the report](https://community.fabric.microsoft.com/t5/Desktop/How-to-track-any-changes-done-in-the-report-ex-any-DAX-code/m-p/3083494/highlight/true) · [PBIRS audit log](https://community.fabric.microsoft.com/t5/Report-Server/Power-BI-Report-Server-Audit-Log/m-p/2743486) · [Microsoft Learn – tenant-level auditing](https://learn.microsoft.com/power-bi/guidance/powerbi-implementation-planning-auditing-monitoring-tenant-level-auditing) · [Microsoft Learn – OneDrive/SharePoint integration](https://learn.microsoft.com/power-bi/create-reports/desktop-sharepoint-save-share)

### 5. Contributeurs non techniques : proposer et valider des changements

**Problème.** Les utilisateurs métier veulent signaler une erreur, demander une modification ou commenter un chiffre, sans éditer le rapport. Aucun circuit natif de type demande, validation et suivi n'existe. Les retours passent par e-mail, par des visuels de feedback tiers, ou par des formulaires Power Apps qui écrivent dans une liste SharePoint. Ces formulaires ne sont pas reflétés immédiatement dans le jeu de données. À l'inverse, l'édition dans le service enregistre automatiquement, sans bouton « valider » ni « annuler ». Des utilisateurs ont demandé une étape d'enregistrement explicite et un historique. Microsoft a répondu travailler sur l'expérience d'enregistrement.

**Sources :** [Users feedback](https://community.fabric.microsoft.com/t5/Service/Users-feedback/td-p/3025798) · [How end users can make an edit in a report](https://community.fabric.microsoft.com/t5/Service/How-end-users-can-make-an-edit-in-a-report/m-p/3039021) · [Allow users to provide feedback on data reported](https://community.fabric.microsoft.com/t5/Desktop/Allow-users-to-provide-feedback-on-data-reported/td-p/428906) · [Adding comments by user in Power BI report](https://community.fabric.microsoft.com/t5/Desktop/Adding-comments-by-user-in-Power-BI-Report/td-p/2138633) · [Enabling text commentary by non-editors](https://community.fabric.microsoft.com/t5/Service/Enabling-text-commentary-on-a-report-in-the-service-by-non/m-p/3505486) · [Idea – feedback or questions on dashboard](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Ability-to-add-Feedback-or-Questions-on-Dashboard/idi-p/4465771) · [Change Management](https://community.fabric.microsoft.com/t5/Service/Change-Management/td-p/448580) · [Share your thoughts on data model editing in the service](https://community.fabric.microsoft.com/t5/Service/Share-your-thoughts-on-the-new-data-model-editing-in-the-Power/m-p/3436629)

### 6. Déploiement et environnements (dev / test / prod)

**Problème.** Les pipelines de déploiement exigent Premium, PPU ou Fabric. Les plaintes portent sur plusieurs points :
- le déploiement arrière (de prod vers test) est fragile, et il n'existe pas de retour arrière ;
- les règles d'environnement sont peu ergonomiques et doivent être définies après un premier déploiement ;
- il n'y a ni étape d'approbation ni crochet après déploiement ;
- un espace de travail ne peut appartenir qu'à un seul pipeline ;
- les autres limites sont le plafond d'éléments par déploiement et les échecs de liaison automatique.

Une idée Fabric demande que les éléments de production ne soient modifiables que via pipeline, Git ou API, ce qui montre que des modifications directes en prod surviennent.

**Pertinence.** Ce sont des équipes structurées, de 5 personnes ou plus et souvent avec une équipe BI centrale. Le sujet est peu présent pour les binômes ou trinômes.

**Sources :** [SQLServerCentral – 10 things I hate about Fabric deployment pipelines (M. Longoria, 2026)](https://www.sqlservercentral.com/blogs/10-things-i-hate-about-fabric-deployment-pipelines-and-some-alternatives) : « Deployment rules require a deployment before you can set them. » · [Senturus – deployment pipelines evaluated](https://pt.slideshare.net/senturus/power-bi-deployment-pipelines-evaluated) · [Microsoft Learn – troubleshoot CI/CD](https://learn.microsoft.com/en-us/fabric/cicd/troubleshoot-cicd) · [Microsoft Learn – deployment process](https://learn.microsoft.com/power-bi/create-reports/deployment-pipelines-process) · [Deployment Pipeline broken](https://community.fabric.microsoft.com/t5/Service/Deployment-Pipeline-broken/td-p/3755388) · [Error during backward deployment](https://community.fabric.microsoft.com/t5/Fabric-platform/Error-During-Backward-Implementation-in-Power-BI-Deploy-Pipeline/td-p/4782967) · [ADO build pipelines problems](https://community.fabric.microsoft.com/t5/Service/Build-and-deployment-pipelines-for-Azure-Devops-problems-with/m-p/2858633/highlight/true) · [Idea – production items read-only](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Make-production-workspace-items-read-only-editable-only-via/idi-p/4778671)

### 7. Cohérence des définitions et des mesures entre rapports

**Problème.** Une même mesure donne des chiffres différents selon le rapport. Les causes citées sont des copies divergentes de la logique DAX, un modèle local comparé à un modèle partagé, ou des contextes de filtre différents. À l'échelle de l'organisation, les articles décrivent une prolifération de jeux de données qui répondent à la même question sans version certifiée. Un éditeur estime qu'une organisation de 5 000 utilisateurs peut produire 8 000 à 15 000 rapports en deux ans. Cette estimation n'est pas indépendante.

**Solution reconnue.** Des modèles sémantiques partagés et certifiés, un centre d'excellence (CoE) et un catalogue de données. Un article met en garde : trop d'approbations recrée l'arriéré que le libre-service devait supprimer.

**Pertinence.** Ce thème concerne surtout les grandes équipes. Pour 2-3 personnes, un simple **dictionnaire partagé des mesures** (définition, propriétaire, date de dernière modification) suffit souvent.

**Sources :** [Same measure displays different results in two reports](https://community.fabric.microsoft.com/t5/Desktop/same-measure-displays-different-results-in-two-reports-based-on/td-p/3153129) · [Shared semantic model vs local model – different results](https://community.fabric.microsoft.com/t5/Desktop/Shared-semantic-model-vs-local-model-different-results-for-same/m-p/4673696) · [Desktop vs Service values](https://community.fabric.microsoft.com/t5/Desktop/Unexplainable-behaviour-between-Desktop-and-Service-values/m-p/4163284) · [Dataversity – similar BI reports](https://www.dataversity.net/articles/similar-bi-reports-the-silent-killer-of-analytics/) · [EPC Group – report sprawl](https://www.epcgroup.net/blog/power-bi-report-sprawl-intelligence-governance) · [HackerNoon – hidden cost of BI sprawl](https://hackernoon.com/just-add-a-dashboard-is-never-free-the-hidden-cost-of-bi-sprawl) · [DEV – Power BI governance](https://dev.to/dipti_moryani_08e62702314/power-bi-governance-from-optional-control-to-enterprise-necessity-3hoi) · [Dataedo – Power BI data governance](https://dataedo.com/blog/power-bi-data-governance-from-chaos-to-trusted-insights-practical-guide) · [LatentView – BI estate audit](https://www.latentview.com/blog/viziq-bi-estate-audit-consolidation-governance/)

### 8. Douleurs inattendues

**a) Le propriétaire unique (« bus factor »).** La propriété d'un jeu de données est liée à une personne. Quand son compte est désactivé, les actualisations échouent. Un témoignage rapporte qu'il a fallu supprimer puis republier les rapports, avec perte des liens et de l'historique d'usage. Le .pbix source est parfois introuvable. Microsoft n'a pas annoncé d'alternative au modèle à propriétaire unique. Une idée Fabric sur le transfert de propriété compte au moins 7 pages de commentaires, ce qui signale une forte demande. **Sources :** [Ownership / Refresh](https://community.fabric.microsoft.com/t5/Service/Ownership-Refresh/m-p/4608816) · [Takeover datasets](https://community.fabric.microsoft.com/t5/Service/Takeover-datasets/m-p/3744655) · [Best practice when changing report owner](https://community.fabric.microsoft.com/t5/Service/Best-Practice-when-Changing-Report-Owner/td-p/426897) · [PBI developer left – where do I start?](https://community.fabric.microsoft.com/t5/Report-Server/PBI-Developer-Left-Where-do-I-start/m-p/989161) · [Transferring ownership of pbix file](https://community.fabric.microsoft.com/t5/Desktop/transferring-ownership-of-pbix-file/td-p/3270322) · [Idea – transfer of ownership](https://community.fabric.microsoft.com/t5/Fabric-Ideas/Transfer-of-ownership-of-created-dashboards/idi-p/4521233/page/7) · [Buralog – dépendance à une personne](https://buralog.jp/en/powerquery-powerbi-governance-en/)

**b) Taille et performances des fichiers partagés.** Les gros .pbix sont lents à ouvrir depuis SharePoint, et le cache local peut ouvrir une version périmée. Les contournements sont le modèle PBIT sans données et la réduction de cardinalité. C'est un problème secondaire pour la collaboration, mais il rend les copies multiples coûteuses. **Sources :** [Power BI desktop file taking hours to open](https://community.fabric.microsoft.com/t5/Service/Power-BI-desktop-file-taking-hours-to-open/m-p/3566868) · [pbix excessively large for 5k rows](https://community.fabric.microsoft.com/t5/Desktop/pbix-excessively-large-for-5k-row-dataset/m-p/2729249) · [Idea – save a pbix without data](https://community.fabric.microsoft.com/idea/fbc_ideas/save-a-pbix-file-without-data/4513242) · [Issues with PBIX files stored in SharePoint](https://community.fabric.microsoft.com/t5/Desktop/Issues-with-PBIX-files-stored-in-SharePoint-Online/m-p/4114322)

---

## d. Pertinence pour un outil léger (sans Git, non technique)

### Équipes de 2-3 personnes : besoin **réel et mal couvert**

| Besoin | Douleur couverte | Faisabilité | Commentaire |
|---|---|---|---|
| **Réservation et verrou visible** (« Marie édite le rapport Ventes depuis 10h ») avec notification de libération | Thème 1 | Élevée : ne touche pas au .pbix | C'est exactement ce que demandent les idées Fabric 4680697 et 4943907, toujours non livrées. **Meilleur rapport valeur/effort.** |
| **Journal de changements lisible** (qui, quand, quoi, pourquoi), lié à chaque publication | Thème 4 | Élevée (saisie) à moyenne (diff automatique via PBIP/TMDL en arrière-plan) | Le diff automatique des mesures DAX, sans exposer Git, a une forte valeur différenciante. |
| **Snapshots et retour arrière en un clic** | Thèmes 1 et 4 | Moyenne | L'historique OneDrive le fait déjà en partie, mais il est invisible et sans différences. |
| **Demandes de changement des métiers** (formulaire, statut, validation) | Thème 5 | Élevée | Remplace le circuit e-mail et Power Apps. |
| **Fiche propriétaire et emplacement du .pbix source** | Thème 8 | Élevée | Un faible effort pour un risque bloquant. |
| Coédition temps réel dans Desktop | Thème 1 | **Très faible** : format binaire, pas d'API d'édition concurrente | À éviter. Microsoft avance de son côté sur le web (modèle sémantique dans le navigateur, en préversion). |

### Grandes équipes (5 personnes et plus, CoE, plusieurs espaces de travail)

- La douleur dominante se déplace vers la **gouvernance** (thème 7), le **déploiement** (thème 6) et les **droits** (thème 2). Ces sujets sont couverts nativement (pipelines, certification, Purview) ou par des outils experts (Tabular Editor, fabric-cicd, ALM Toolkit).
- Un outil léger y garde une place comme **couche de coordination et de demandes** : catalogue de mesures, registre des propriétaires, flux de demandes et d'approbations. Ce n'est pas un concurrent de Git ou des pipelines.
- Risque de positionnement : ces équipes ont souvent déjà Git ou DevOps, et attendent des intégrations (Teams, Azure DevOps, Jira) plutôt qu'un outil de plus.

### Ce qu'un outil léger ne peut pas résoudre

- Le coût des licences Pro/PPU et la capacité requise pour les lecteurs (thème 2).
- Les performances et la conception du modèle de données (thème 8b).

**Verdict.** Le besoin de **coordination légère** (verrou, historique lisible, demandes, propriété) est fréquent, documenté depuis 2017 et toujours non couvert nativement dans Desktop. La **coédition temps réel**, elle, est une demande forte mais techniquement hors de portée d'un outil tiers, et Microsoft la traite progressivement côté web.

---

## e. Limites de l'étude

- **Sources inaccessibles.** Ces blocages n'ont pas été contournés.
  - **Reddit** (r/PowerBI, r/MicrosoftFabric, r/dataanalysis, r/excel, r/datascience) : domaine refusé par l'outil de recherche.
  - **Stack Overflow / Stack Exchange** : domaine refusé.
  - **community.fabric.microsoft.com, Gartner Peer Community, Medium** : erreur 403 à la lecture automatique. Les fils de la communauté Fabric ont donc été analysés **à partir des extraits renvoyés par le moteur de recherche**, sans lecture complète.
  - LinkedIn n'a pas été exploré.
- **Comptages approximatifs.** Les votes, vues et nombres de réponses n'ont pas pu être relevés à cause du 403. La « fréquence » correspond au nombre de fils distincts repérés au cours d'environ 25 requêtes en anglais et en français. C'est un indicateur relatif, pas une mesure de prévalence.
- **Biais de sélection.** Les forums d'entraide surreprésentent les problèmes bloquants et les utilisateurs débutants. Les blogs de gouvernance sont souvent écrits par des éditeurs ou consultants qui vendent une solution. Reddit, absent ici, aurait probablement ajouté des témoignages plus francs sur le coût des licences et sur Git.
- **Ancienneté.** Une partie des fils date de 2017 à 2022. Certaines réponses sont dépassées : modes de travail anciens, PBIP en préversion à l'époque. Le contenu complet des récapitulatifs Power BI de septembre et novembre 2026 n'a pas pu être lu. Une évolution récente vers la coédition sur le web n'est donc pas exclue et doit être vérifiée.
- **Périmètre.** L'étude couvre Power BI Desktop, le service et Report Server, avec un aperçu de Fabric. Elle exclut les questions purement DAX ou visuelles. Il n'y a pas eu d'entretiens utilisateurs : une validation qualitative auprès de 5 à 10 équipes de 2-3 personnes est recommandée avant tout développement.
