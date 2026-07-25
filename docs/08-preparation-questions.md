# Préparation aux questions — soutenance du cadrage IA Fashion-Insta

> Fiche de préparation : chaque question probable du jury avec une réponse prête,
> ancrée dans les documents du projet (`docs/01` à `05`, `calculs/`). Complète le
> catalogue d'objections de [06-soutenance.md](06-soutenance.md).
> Format volontairement oral : des réponses courtes à dire, pas des paragraphes à lire.

---

## 1. Contexte métier et valeur

**Quelle est la problématique métier que vous adressez et pour quel utilisateur final ?**
Fashion-Insta (mode, 10,4 M€ de CA répartis à parts égales entre 11 magasins et
l'e-commerce) veut augmenter ses ventes en ligne et en magasin grâce à une application
mobile : l'utilisateur photographie sa garde-robe et reçoit des recommandations
d'articles du catalogue dans le même style, affichées sur sa photo (essayage virtuel).
L'utilisateur final est le client Fashion-Insta — cible de 400 000 utilisateurs/an,
dont quelques dizaines de milliers très actifs.

**Quel bénéfice concret attendez-vous (KPIs métier) si le projet réussit ?**
Les estimations Marketing : **+14 % de CA web** (~728 k€) et **+4 % de CA magasin**
(~208 k€) sur 24 mois, soit **≈ 936 k€ de gains cumulés** — en lecture conservatrice
(seuls les pourcentages viennent du Marketing ; les montants en euros sont notre calcul).

**Quels sont les indicateurs de succès prioritaires pour le business ?**
Dans l'ordre : (1) la **pertinence perçue des recommandations** (feedback utilisateur
in-app, héritier du critère 7/10 du POC), (2) la **conversion app → site e-commerce**
(c'est le mécanisme des +14 %), (3) le **volume d'utilisateurs actifs** vs la cible de
400 k/an, (4) le **coût unitaire par recommandation et par rendu généré** — l'indicateur
qui garantit que les gains ne sont pas mangés par la facture cloud.

**Quels stakeholders avez-vous impliqués et pourquoi ?**
- **Alicia / le Marketing** : porte les besoins métier (atelier) et les estimations de
  gains — c'est sa synthèse qui fonde le périmètre et le ROI.
- **Le COMEX** (sponsor) : décideur du go/no-go — la présentation lui demande une
  décision unique et bornée (27 k€, 6 semaines).
- **Le DPO** : présent au COMEX ; ses exigences (pas d'entraînement sur les photos,
  pas d'API publique) ont façonné l'architecture, pas seulement le volet conformité.
- **Les experts métier** (stylistes/acheteurs) : ils définissent la « pertinence »
  (annotation du jeu de test, panel d'évaluation) — sans eux, pas de critère de succès.
- **Le CDO et l'équipe Data** : faisabilité, staffing, cohérence avec la plateforme.
- **L'équipe software** : l'app mobile et le tunnel d'achat sont chez elle (acquis).

## 2. Objectifs du PoC (Partie 1)

**Quel périmètre avez-vous retenu pour le PoC et pourquoi ?**
Uniquement la **brique cœur IA** — photo → compréhension du style → recommandation
d'articles — sur **3 catégories** (pantalons & jeans, chemises & blouses, vestes &
manteaux) : **61 % du CA avec seulement 275 références sur 875**. On maximise la
représentativité business en minimisant les données à centraliser. Tout le reste
(essayage virtuel, préférences, compte, app mobile, RGPD outillé) est reporté au MVP :
périmètre fermé, durée fixe, critère binaire — l'anti « POC infini ».

**Quelle fonctionnalité IA/ML est au cœur du PoC ?**
La **recommandation visuelle par similarité de style** : à partir de photos d'une
personne portant ses vêtements, retrouver dans le catalogue les articles du même style.
Sans cette brique, aucune autre fonctionnalité de l'application n'a de sens.

**Quels critères métier et techniques définissent la réussite du PoC ?**
- **Critère métier (décisif)** : ≥ 7 recommandations sur 10 dans le top-3 jugées
  pertinentes (même style) par un panel de 2-3 experts métier, sur ~100 cas de test
  annotés avec les 5 styles maison.
- **Critères techniques** : Precision@3 ≥ 70 % contre le référentiel annoté ;
  latence < 3 s (viabilité mobile) ; coût unitaire projeté à 400 k utilisateurs.
- **Critère de faisabilité data** : centralisation effective des 3 catégories —
  elle valide la capacité à industrialiser ensuite.

**Quelles hypothèses majeures avez-vous formulées pour le PoC ?**
(1) Les datasets publics (DeepFashion, DeepFashion2) simulent correctement les photos
des futurs utilisateurs ; (2) la centralisation du catalogue des 3 catégories tient en
2 semaines (provisionnées sur la base du précédent : 3 j-h pour une simple extraction
de chiffres) ; (3) le panel métier est disponible en S1–S2 pour annoter ; (4) un modèle
pré-entraîné en zero-shot (Fashion-CLIP) suffit pour une première itération, sans
entraînement lourd. Chacune a sa parade au registre des risques du volet 1.

## 3. Données et qualité des données

**Quelles sources de données allez-vous utiliser et comment les avez-vous évaluées ?**
Deux familles : le **catalogue interne** (par référence : plusieurs images portées/non
portées, description, prix, tags de style — mais non centralisé, réparti sur plusieurs
SI) et des **datasets publics** simulant les utilisateurs : **DeepFashion** (~800 k
images, benchmark « consumer-to-shop » = exactement notre cas d'usage), **DeepFashion2**
(491 k images, 873 k paires photo consommateur ↔ photo commerciale, masques de
segmentation) et **Fashion Product Images** (Kaggle, ~44 k images produit) en secours du
catalogue. Évaluation sur trois axes : adéquation au cas d'usage, volumétrie, licence.

**Quels problèmes de qualité (manquants, bruit, biais) avez-vous identifiés ?**
Le catalogue est **non centralisé** (le nettoyage/croisement des SI est une tâche à part
entière du POC) avec des descriptions sommaires et des tags de style à fiabiliser. Les
photos simulées **n'ont pas de tags de style Fashion-Insta** — d'où l'annotation
préalable des ~100 cas de test par le panel métier, sinon aucune métrique n'est
calculable. Biais possible : les datasets publics peuvent différer de nos vrais clients
(morphologies, qualité photo, cadrage) — mitigé par des photos de volontaires internes,
puis revalidé en bêta sur photos réelles.

**Comment comptez-vous collecter/mettre à jour les données en production ?**
Catalogue : ingestion **Azure Data Factory** multi-SI vers le Data Lake puis Azure SQL,
avec **réencodage batch des embeddings à chaque nouvelle collection** (pipeline Azure ML
planifié). Photos utilisateurs : collectées dans l'app avec **consentement opt-in par
finalité**, d'abord auprès des 500–1 000 bêta-testeurs (M7), anonymisées à l'ingestion
(floutage + suppression des EXIF). Feedback : flux Event Hubs → Data Lake, carburant de
l'amélioration continue.

**Y a-t-il des contraintes de licence ou de disponibilité à anticiper ?**
Oui, et c'est acté dès le cadrage : DeepFashion et DeepFashion2 sont sous licence
**recherche / non commerciale** → usage strictement limité au POC interne, aucune mise
en production. Conséquence assumée : le **MVP collecte ses propres photos** (bêta
opt-in), ce qui rejoint les exigences RGPD. Côté disponibilité interne : la
centralisation du catalogue dépend des SI sources — 2 semaines provisionnées et un
fallback Kaggle pour ne pas bloquer les Data Scientists.

## 4. Approche technique et alternatives

**Quelle solution technique (algorithme / pipeline) avez-vous choisie et pourquoi ?**
**Approche A — embeddings visuels** : segmentation des vêtements sur la photo
(modèle type SegFormer), encodage en vecteurs par **Fashion-CLIP** (pré-entraîné,
zero-shot), catalogue encodé une fois, recherche des k plus proches voisins (similarité
cosinus) dans un index vectoriel → top-K articles. Pourquoi : pas d'entraînement lourd,
coût d'inférence **faible, prévisible et linéaire**, latence compatible mobile, et
surtout **les photos restent dans notre infrastructure** — l'argument décisif pour le
DPO. Le passage à l'échelle est trivial (index de 875 références).

**Quelles alternatives techniques avez-vous envisagées et quelles en sont les limites ?**
**Approche B — LLM multimodal** (GPT-4o via Azure OpenAI) : la photo est analysée par le
LLM qui produit un profil de style structuré, croisé avec les tags catalogue. Atouts :
prototypage très rapide, compréhension sémantique riche, recommandations **explicables
en langage naturel**. Limites : coût par appel élevé à 400 k utilisateurs, latence,
dépendance fournisseur, et **envoi des photos à une API externe** — le point de
vigilance majeur du DPO. Le POC teste **les deux sur le même jeu de test** (un DS
chacune) et tranche sur trois axes : pertinence, coût unitaire, compatibilité RGPD.
Écarté aussi : un modèle maison entraîné from scratch (délai et coût sans commune mesure
avec le zero-shot) et les API génératives publiques pour l'essayage (photos chez un
tiers, coût imprévisible).

**Quelles dépendances technologiques cruciales impactent le projet ?**
**Azure est imposé** (partenariat) — tout le design est en briques Azure managées.
Dépendances clés : disponibilité de GPU Azure ML pour la génération d'images (le poste
critique), Azure AI Search pour le vectoriel, les modèles open source pré-entraînés
(Fashion-CLIP, SegFormer, Stable Diffusion) — auto-hébergés donc sans dépendance d'API
tierce, et l'équipe software pour l'app mobile (intégration à coordonner).

**Comment avez-vous estimé la complexité technique et les livrables ?**
Par découpage en briques du System Design, chacune avec un responsable, une charge et
une phase de livraison, en s'appuyant sur un **précédent interne** (3 j-h pour une
simple extraction de chiffres → 2 semaines pour centraliser 3 catégories). La consigne
« surestimer plutôt que sous-estimer » est appliquée partout : 20 jours ouvrés/mois,
jamais de staffing à 100 %, marges dans les coûts cloud, et un DS en réserve.

## 5. Architecture / System Design (Partie 2)

**Pouvez-vous décrire l'architecture cible (schéma, composants) ?**
Une architecture Azure end-to-end organisée en **chaînes fonctionnelles**, chaque besoin
métier de l'atelier ayant sa chaîne : exposition & compte (API Management, Entra
External ID, Key Vault, réseau privé) ; **recommandation visuelle** (Blob Storage →
Function d'anonymisation → segmentation → embeddings Fashion-CLIP sur endpoints
Azure ML → index vectoriel Azure AI Search → service de ranking) ; **essayage virtuel**
(file Service Bus → Stable Diffusion inpainting auto-hébergé sur GPU → cache de
rendus) ; préférences & tendances (Cosmos DB, Data Factory) ; feedback (Event Hubs →
Data Lake) ; catalogue (Data Factory → Data Lake Gen2 → Azure SQL → encodage batch) ;
socle MLOps & gouvernance (registre de modèles, CI/CD, Azure Monitor, Functions de
purge RGPD). Schéma : `assets/system-design.png`.

**Comment sont définis les flux de données entre composants ?**
Deux régimes découplés : le **temps réel en lecture** (photo → anonymisation →
segmentation → embedding → recherche vectorielle → ranking → app, < 3 s) et le
**batch en écriture** (ingestion catalogue, encodage des embeddings, exploitation du
feedback) — ils ne partagent aucune ressource critique. La génération d'images est
**asynchrone** via une file (l'app affiche « génération en cours »), ce qui lisse les
pics. Le ranking est le point de fusion : similarité visuelle + préférences +
tendances + stock + feedback.

**Quelles contraintes de performance, latence et scalabilité avez-vous prises en compte ?**
Hypothèse de charge posée : 400 k utilisateurs × ~4 sessions/an ≈ **1,6 M sessions/an**,
~5 M inférences légères et ~5 M générations d'images/an, trafic très irrégulier →
**dimensionnement au pic**, pas à la moyenne. Latence de reco < 3 s. Le poste qui scale
mal est la **génération GPU** ; trois parades : file d'attente, cache de rendus (même
photo × même article × même couleur = pas de régénération), autoscaling 0→N avec
scale-to-zero la nuit. Les embeddings sont légers et linéaires ; l'index vectoriel
(875 références) est minuscule — la charge vient des requêtes, absorbée par le tier
Azure AI Search.

**Quels outils/infrastructures recommandez-vous (cloud vs on-prem, bases, serveurs) ?**
**Cloud Azure, 100 % région UE** (France Central / West Europe) — imposé par le
partenariat, et cohérent : services managés (pas d'infra à opérer), autoscaling (coûts
au prorata du trafic), conformité RGPD native. Le choix structurant est
l'**auto-hébergement des modèles** sur nos endpoints Azure ML en réseau privé plutôt
que des API publiques : coût linéaire et aucune photo qui sort de l'infrastructure.
Bases : Azure SQL (catalogue, source de vérité), Cosmos DB (profils), AI Search
(vectoriel), Data Lake Gen2 (brut), Blob (photos et rendus).

## 6. Rôles, gouvernance et organisation

**Qui sont les rôles-clés du projet et leurs responsabilités ?**
Équipe interne : **3 Data Scientists** (modèles : reco, génératif, qualité),
**2 Data Engineers** (donnée : catalogue, pipelines, purge), **1 Tech Lead Data**
(arbitrages d'architecture, cohérence, transverse), **1 ML Ops Engineer** (production :
endpoints, CI/CD, monitoring, coûts GPU), plus l'**expert métier** (définition de la
pertinence, annotation, recette) et le **chef de projet IA** (pilotage, coordination
métier/software/DPO). Lecture d'ensemble : les DE portent la donnée, les DS les
modèles, le ML Ops la production, le Tech Lead la cohérence — et **aucune brique sans
responsable de run**, c'est ce qui évite le « POC qui pourrit en prod ».

**Quel mode de gouvernance proposez-vous (routines, comités, livrables) ?**
**Coproj hebdomadaire** (opérationnel : blocages, arbitrages courants) ; **Copil
mensuel** (sponsor COMEX, CDO, Marketing, DPO systématique dès le MVP : trajectoire,
budget, risques) ; **4 jalons de décision** : go/no-go POC (M1,5), go bêta (M7),
go lancement public (M10), revue de fin de palier 2 (M13). Chaque phase a ses
livrables explicites (rapport de POC, socle MLOps, bêta, lancement).

**Comment gérez-vous la collaboration entre data scientists, ingénieurs et métier ?**
Par la structure même du projet : le métier n'est pas consulté, il **produit** — il
tient la définition de la pertinence (annotation du référentiel d'évaluation, panel du
POC, recette MVP, comité de lecture du feedback en croisière). Le tableau rôles ×
briques du System Design donne un binôme dev/run par brique (ex. génération d'image :
DS pour le modèle, ML Ops pour GPU/file/cache). Le chef de projet IA fait l'interface
avec l'équipe software (app acquise) et le DPO.

**Quel plan de montée en compétences / transfert de connaissance avez-vous prévu ?**
Prévu dans les ~20 % de « pérennisation » de chaque phase : documentation et **runbook
d'exploitation** livrés au MVP, revues du Tech Lead qui diffusent les choix techniques,
binômes dev/run par brique (le run monte en compétence pendant le dev), et le passage
de témoin progressif vers la croisière où l'équipe réduite (~210 k€/an de RH) exploite
ce que l'équipe projet a construit et documenté.

## 7. Planning et phasage de livraison

**Quel est le planning global et les jalons principaux ?**
**POC** M0 → M1,5 (6 semaines, go/no-go COMEX) → **MVP** M2 → M7 (chaîne visuelle en
prod, compte + consentement, feedback, catalogue 9 catégories, socle MLOps, purge
RGPD → **bêta fermée** 500–1 000 volontaires) → **Run palier 1** M7 → M10 (essayage
virtuel, tests de charge → **lancement public M10**) → **Run palier 2** M10 → M13
(préférences & tendances → 100 % des besoins couverts) → **croisière** (amélioration
continue, revues trimestrielles).

**Quelles livraisons intermédiaires livrerez-vous pour réduire le risque ?**
Le rapport de POC à M1,5 (décision à 27 k€ au lieu de 400 k€ engagés), puis la **bêta
fermée à M7** — le choix structurant : elle **ne contient pas l'essayage virtuel** et
valide la pertinence sur photos réelles pendant que la brique générative (la plus
risquée et la plus coûteuse) se construit en parallèle. Le lancement public attend
l'app complète : c'est lui qui déclenche l'horloge des gains marketing. À chaque jalon,
un critère de passage explicite (ex. bêta : pertinence mesurée par le feedback
≥ niveau POC sur photos réelles).

**Quels sont les prérequis avant chaque phase ?**
POC : accès aux SI sources du catalogue + créneaux d'annotation du panel métier
réservés dès le kick-off. MVP : go COMEX, contractualisation Azure, staffing (ML Ops
notamment), résultats du POC pour figer l'approche. Palier 1 : socle MLOps
opérationnel et critère de pertinence bêta atteint. Lancement M10 : tests de charge au
trafic cible passés, AIPD réalisée, essayage validé en bêta.

**Comment gérez-vous les dépendances externes (DSI, fournisseurs) ?**
Les trois dépendances identifiées : **SI sources** du catalogue (2 semaines
provisionnées + fallback Kaggle), **équipe software** pour l'app (briques acquises,
coordination par le chef de projet, pic à 50 % au MVP), **Microsoft/Azure**
(contractualisation pendant la fenêtre M1,5 → M2, DPA vérifié avec le DPO, quotas GPU
anticipés). Le DS #3 non staffé est la marge de manœuvre si une dépendance dérape.

## 8. Estimation économique et ROI

**Comment avez-vous estimé les coûts (CAPEX / OPEX) du projet ?**
Coûts **RH** bottom-up depuis la timeline : taux de staffing par profil × jours ouvrés
× grille interne (DS 350 €/j, DE 370 €/j, TL 400 €/j, ML Ops 360 €/j, hypothèses
valorisées pour l'expert métier et le chef de projet). Coûts **technos** depuis le
System Design, brique par brique, au pricing Azure (`calculs/couts-technos-prod.md`),
facturés au prorata du trafic (autoscaling). Toutes les hypothèses sont conservatrices
et le modèle est **exécutable** (`calculs/roi_model.py`) : chaque chiffre est traçable
et rejouable.

**Quels postes représentent les coûts récurrents vs investissements initiaux ?**
**One-shot ≈ 202 k€** : POC (26,4 k€) + MVP (163 k€) + cloud de construction (~13 k€),
hors an 1 de run. **Récurrent en croisière ≈ 290 k€/an** : 210 k€ de RH (maintenance et
évolution) + ~80 k€ de cloud. Dans le cloud : **Compute ≈ 92 % / Storage ≈ 8 %** — le
sujet économique est l'inférence, génération d'images en tête, pas le stockage.

**Quel ROI attendriez-vous et sur quel horizon temporel ?**
Point d'équilibre **≈ M31** (un peu plus de 2 ans et demi après le go), avec **+157 k€
nets à fin d'année 3**, puis un rythme de croisière très favorable : ~52 k€ de gains
mensuels contre ~24 k€ de coûts. Hypothèses volontairement basses : lancement M10,
montée en charge linéaire sur 12 mois, gains en lecture conservatrice (936 k€ sur
24 mois au total).

**Quels scénarios (pessimiste / réaliste / optimiste) avez-vous modélisés ?**
**Base ≈ M31** (lecture basse des gains, coûts avec marges) ; **best case ≈ M24–26**
(lecture « +X % de CA annuel durable », ≈ ×1,8 sur les gains) ; **worst case ≈ M40**
(gains −30 % **et** coûts +20 % cumulés). Même au worst case, le projet reste rentable
— le vrai risque n'est pas le scénario défavorable, c'est le **no-go tardif**, et c'est
exactement ce que le POC à 27 k€ évite en tranchant à M1,5 au lieu de M12.

## 9. Risques et plans de mitigation (Partie 3)

**Quels sont les risques majeurs identifiés (technique, data, règlementaire, adoption) ?**
- **Technique** : pertinence sous le critère (no-go) ; coûts GPU de la génération.
- **Data** : centralisation du catalogue plus longue que prévu ; datasets publics trop
  éloignés des vraies photos ; licences recherche des datasets.
- **Réglementaire** : fuite d'une base de photos personnelles ; photos utilisées pour
  entraîner un modèle tiers ; conformité traitée trop tard.
- **Adoption** : gains marketing surestimés ; montée en charge plus lente.

**Quelles mesures de mitigation proposez-vous pour chacun ?**
Pertinence → c'est le rôle du POC, et deux approches testées réduisent le risque.
GPU → file + cache + scale-to-zero + feature flag. Catalogue → 2 semaines
provisionnées + fallback Kaggle. Datasets → photos de volontaires internes, puis bêta
sur photos réelles. Licences → usage limité au POC, acté dès le cadrage. Fuite →
anonymisation à l'ingestion, chiffrement, réseau privé, RBAC. Entraînement tiers →
auto-hébergement, inférence seule, traçabilité au registre. Conformité → privacy by
design, DPO au Copil dès le MVP, AIPD avant lancement. Adoption → worst case chiffré,
coût par reco monitoré dès le MVP, périmètre modulable.

**Quel risque présente le plus fort impact et quelle est votre stratégie de réponse ?**
La **fuite d'une base de photos personnelles** : sanction CNIL jusqu'à 4 % du CA et
surtout destruction de la confiance dans la marque. Stratégie : réduire la surface
d'attaque **par construction** — floutage des visages et suppression des EXIF dès
l'ingestion (une photo volée sans visage ni géolocalisation vaut beaucoup moins),
purge à 24 mois qui borne le stock exposé, endpoints privés, chiffrement, moindre
privilège. Côté business, le risque n°1 est la pertinence — traité par le POC lui-même.

**Comment suivez-vous et mettez-à-jour le registre des risques ?**
Le registre est revu au **Copil mensuel** (rubrique risques systématique) et à chaque
**jalon** ; les risques opérationnels remontent du Coproj hebdo. Chaque risque a un
propriétaire et une parade ; les nouveaux risques entrent au registre à chaque nouvelle
brique (même mécanique que le registre des traitements RGPD).

## 10. Protection des données et conformité GDPR

**Quels traitements de données personnelles prévoyez-vous et quels fondements juridiques retenez-vous ?**
Registre complet — pas que les photos : identité du compte (Entra), **photos de la
personne + EXIF dont géolocalisation** (sensibilité élevée), **rendus générés** (ce
sont aussi des images de la personne), préférences (goûts, marques, influenceurs
suivis), feedback, logs techniques. Fondement principal : le **consentement explicite,
opt-in et par finalité** à l'inscription (reco photo / préférences / communication),
collecté via Entra External ID ; l'exécution du contrat couvre la gestion du compte,
l'intérêt légitime les logs de sécurité.

**Quelles mesures techniques et organisationnelles pour assurer la conformité (minimisation, pseudonymisation, DPIA) ?**
**Minimisation** : floutage des visages + suppression des EXIF dès l'ingestion — la
reco n'a besoin que des vêtements. **Pseudonymisation** des identifiants dans le Data
Lake et le feedback. **Aucun entraînement sur les données utilisateurs** : modèles en
inférence seule, politique écrite, entraînements tracés au registre Azure ML
(auditable, pas déclaratif). **AIPD planifiée au MVP** avec le DPO (photos à grande
échelle + techno innovante = critères CNIL réunis). Purge automatique à 24 mois
d'inactivité (rappel à 22 mois). Organisationnel : DPO au Copil mensuel dès le MVP,
registre des traitements tenu à jour, test du droit à l'effacement en recette.

**Comment gérez-vous les droits des personnes (accès, suppression, portabilité) ?**
**Self-service dans l'app** — indispensable à 400 k utilisateurs, une réponse manuelle
sous 30 jours serait intenable : désinscription immédiate, suppression de compte =
effacement propagé (photos, rendus, embeddings dans l'index, profils, feedback
nominatif) sous 30 jours, export des données (portabilité), suppression d'une photo =
retrait immédiat de l'index vectoriel. La recette MVP inclut la **démonstration** de
l'effacement complet.

**Avez-vous identifié des sous-traitants et comment contrôlez-vous leur conformité ?**
Un seul sous-traitant : **Microsoft Azure** (DPA vérifié, hébergement 100 % UE —
France Central / West Europe). L'auto-hébergement des modèles évite précisément de
multiplier les sous-traitants IA. Si l'option « LLM pour l'explicabilité » était un
jour activée : Azure OpenAI uniquement, avec engagement contractuel de
non-utilisation pour l'entraînement, à valider avec le DPO.

## 11. Tests, validation et mesures de performance

**Quels tests et jeux de validation comptez-vous utiliser (A/B, test en prod, monitoring) ?**
En escalier : évaluation POC sur les ~100 cas annotés (référentiel métier) → **bêta
fermée M7** sur photos réelles avec critère de passage chiffré (pertinence ≥ niveau
POC) → **tests de charge** avant M10 au trafic cible → **canary au lancement**
(5 % → 25 % → 100 % du trafic). En prod, la boucle de feedback in-app fournit un
A/B naturel pour comparer des versions de ranking (blue-green sur les modèles).

**Quels metrics modèles et métier suivez-vous en production ?**
Modèles : Precision@3 rejouée sur le référentiel, latence, taux d'erreur, qualité
visuelle des rendus. Métier : **pertinence mesurée par le feedback utilisateur**
(l'héritier du 7/10), conversion app → site, utilisateurs actifs. Économique : **coût
par recommandation et par rendu généré** — suivis dès le MVP, c'est l'alerte avant
tout dérapage de facture.

**Comment détecterez-vous et gèrerez-vous le drift modèle ou data ?**
Azure Monitor + monitoring Azure ML avec **alerte si la pertinence mesurée par le
feedback décroche** ; surveillance de la dérive des distributions d'entrée (nouvelles
collections, saisons, évolution des photos). Réponses : **réencodage batch du
catalogue à chaque collection** (planifié), réentraînement/fine-tuning sur images
**catalogue uniquement** (jamais utilisateurs) si dérive confirmée, rollback immédiat
sinon.

**Quel plan de rollback ou d'intervention en cas de régression avez-vous prévu ?**
**Blue-green sur les modèles** via le registre Azure ML : nouvelle version déployée à
côté de l'ancienne, bascule instantanée, rollback en un clic. **Canary + feature
flags** sur l'app : l'essayage virtuel peut être dégradé (qualité standard) ou
**coupé sans redéploiement** si les coûts GPU ou la qualité déraillent. Trois
environnements (dev/staging/prod) dès le MVP.

## 12. Sécurité, fiabilité et exploitation

**Quelles mesures de sécurité (authentification, chiffrement, logs) appliquez-vous ?**
Authentification **Entra External ID** ; **API Management** en point d'entrée unique
(quotas, throttling — protège les endpoints IA coûteux contre les abus) ; chiffrement
au repos et en transit ; secrets en **Key Vault** ; **VNet/Private Endpoints** (aucun
endpoint de modèle exposé publiquement) ; **RBAC au moindre privilège** ; logs et
traçabilité via Azure Monitor / Application Insights.

**Comment garantir la résilience et la continuité de service ?**
Services managés Azure avec autoscaling et redondance intra-région ; **découplage** :
la file Service Bus absorbe les pics et les pannes transitoires du génératif sans
impacter la reco ; le cache de rendus sert même si la génération est indisponible ;
feature flags pour dégrader gracieusement (app utilisable sans essayage). Le batch
(catalogue, feedback) et le temps réel ne partagent aucune ressource critique.

**Quelle stratégie de sauvegarde et de reprise en cas d'incident ?**
Sauvegardes natives des services managés (Azure SQL, Cosmos DB), redondance du
stockage Blob/Data Lake, **registre de modèles versionné** (tout modèle est
redéployable), infrastructure et pipelines **reconstruisibles par le CI/CD** — les
embeddings du catalogue se recalculent par batch, ce ne sont pas des données à
sauvegarder. Les photos utilisateurs sont le seul actif irremplaçable : stockage
redondant + cycle de vie contrôlé.

**Quel niveau de SLA proposez-vous et pourquoi ?**
Différencié par criticité, aligné sur les SLA des services managés Azure (~99,9 %) :
**la recommandation vise une haute disponibilité** (< 3 s, c'est le cœur de l'app) ;
**l'essayage virtuel est asynchrone et best-effort** — une génération retardée est
acceptable (file d'attente, état « en cours »), c'est un choix de conception qui évite
de payer de la haute disponibilité GPU. Ce n'est pas un service vital : viser plus de
« 9 » se paierait en multi-région sans bénéfice métier.

## 13. Éthique, biais et explicabilité

**Avez-vous évalué les risques de biais et quelles actions correctives proposez-vous ?**
Oui, à deux niveaux. **Biais d'évaluation** : les datasets publics peuvent mal
représenter nos clients réels (morphologies, teints de peau, âges, qualité photo) —
mitigé par des photos de volontaires internes au POC, puis revalidation en bêta sur
photos réelles. **Biais des modèles** : segmentation et génération (Stable Diffusion)
peuvent être moins performantes selon les morphologies ou carnations — surveillance
par le feedback segmenté, recette métier de la qualité visuelle, recrutement d'un
panel de bêta-testeurs diversifié. Le référentiel d'évaluation annoté par le panel
métier limite aussi le biais « un seul annotateur ».

**Quelle importance accordez-vous à l'explicabilité pour les utilisateurs / régulateurs ?**
Réelle mais proportionnée : c'est une recommandation de style, pas une décision à
effet juridique (pas d'article 22 RGPD). Pour l'utilisateur, la similarité visuelle
est intuitive (« ressemble à ce que vous portez ») ; l'**approche B reste en option
exactement pour ça** — des explications en langage naturel (« ce blazer complète
votre style professionnel moderne »). Pour le régulateur : transparence de la
politique de traitement, traçabilité des modèles au registre, AIPD documentée.

**Comment communiqueriez-vous sur les limites du modèle auprès des utilisateurs ?**
En transparence dans l'app : les recommandations sont des **suggestions** de style,
l'essayage virtuel est un **rendu indicatif** (pas un rendu fidèle taille/coupe), et
le bouton de feedback invite explicitement à signaler les propositions non
pertinentes — la limite du modèle devient un signal d'amélioration. Les CGU et la
politique de confidentialité documentent le fonctionnement sans jargon.

**Avez-vous envisagé un comité éthique ou une revue externe ?**
Pas de comité éthique dédié — disproportionné pour ce cas d'usage — mais des
équivalents fonctionnels : **DPO au Copil mensuel** (revue conformité et éthique des
données), **AIPD** qui est de fait une revue structurée des risques pour les
personnes, et le **comité de lecture du feedback** avec les experts métier qui
détecterait des biais de pertinence. Si l'usage évoluait (données plus sensibles,
profilage poussé), une revue externe serait déclenchée.

## 14. Déploiement et montée en production

**Quel est votre processus de déploiement et de mise en production ?**
Trois environnements (dev/staging/prod) dès le MVP. **Modèles : blue-green** via le
registre Azure ML (bascule instantanée, rollback en un clic). **App et
fonctionnalités : lancement progressif** — bêta fermée (M7) → élargissement par
vagues → canary au lancement public (5 % → 25 % → 100 %) avec feature flags. Tests de
charge au trafic cible avant M10.

**Comment assurez-vous la reproductibilité des environnements (CI/CD, infra as code) ?**
**CI/CD GitHub Actions / Azure DevOps** pour les modèles et services, registre de
modèles MLflow (chaque version tracée avec ses artefacts), pipelines Azure ML
déclaratifs pour l'encodage batch, configuration des trois environnements gérée par
le socle MLOps (le pic ML Ops à 90 % au MVP, c'est précisément la construction de ce
socle).

**Comment organisez-vous le support post-déploiement et les évolutions ?**
La croisière (M13+) est staffée en continu (~210 k€/an RH) avec un responsable de run
par brique ; runbook d'exploitation livré au MVP ; le **backlog est alimenté par le
feedback utilisateur** (comité de lecture avec le métier) ; réencodage à chaque
collection, réentraînements sur dérive, optimisation continue des coûts GPU ; revues
trimestrielles.

**Quels KPI opérationnels surveillerez-vous après mise en prod ?**
Latence de reco (< 3 s), taux d'erreur, disponibilité des endpoints, profondeur de la
file de génération et temps d'attente d'un rendu, taux de hit du cache, **coût par
recommandation et par rendu**, pertinence mesurée par le feedback, dérive des données,
et l'exécution effective des purges RGPD.

## 15. Questions pièges / de synthèse

**Si le budget était réduit de 30 %, que couperiez-vous en priorité ?**
Dans l'ordre, en protégeant le cœur (chaîne visuelle + socle MLOps + RGPD, qui sont
non négociables) : (1) **reporter le palier 2** (préférences & tendances — de la
valeur incrémentale, pas de la faisabilité) ; (2) **dégrader l'essayage virtuel**
(qualité standard seule, quotas de rendus — le feature flag est déjà prévu pour ça) ;
(3) réduire le périmètre catalogue au lancement (6 catégories au lieu de 9). Le POC,
lui, ne se coupe pas : c'est lui qui sécurise tout le reste pour 27 k€. À noter que
le budget a déjà des marges intégrées (staffing jamais à 100 %, DS #3 en réserve,
coûts surestimés par consigne).

**Quelle hypothèse, si elle se révèle fausse, invaliderait le projet ?**
« **Un modèle visuel peut retrouver dans notre catalogue des articles jugés du même
style par nos experts métier.** » Si c'est faux, rien d'autre n'a de sens — et c'est
exactement l'hypothèse que le POC teste pour 27 k€ en 6 semaines, avec un critère
binaire décidé à l'avance. Deuxième hypothèse critique : les gains marketing (+14 %/
+4 %) — traitée différemment, car invérifiable avant le lancement : worst case chiffré
(−30 % de gains → rentabilité M40, toujours atteinte) et coût par reco monitoré pour
ajuster la voilure.

**Quelle est la première action concrète que vous lanceriez demain pour avancer ?**
Deux actions le même jour, car elles sont sur le chemin critique du POC :
(1) **réserver les créneaux d'annotation du panel métier** (S1–S2 — sans référentiel
annoté, aucune métrique n'est calculable, tout le POC est bloqué) ; (2) lancer le
Data Engineer sur la **centralisation du catalogue des 3 catégories** (l'inconnue
data, 2 semaines provisionnées). En parallèle : télécharger les datasets publics et
poser le squelette des deux pipelines.

**Quels livrables montrez-vous pour convaincre un dirigeant en 3 minutes ?**
Trois visuels : (1) le **graphique gains vs coûts cumulés** (`assets/
graphique-rentabilite.png`) — rentabilité ≈ M31, rentable même au worst case ;
(2) le **schéma du System Design** — la preuve que la cible est pensée end-to-end,
RGPD compris ; (3) la **slide de décision** : un critère de succès lisible sans
connaître le ML (7 recommandations sur 10 jugées pertinentes par vos propres experts)
et une demande unique et bornée — **27 k€ et 6 semaines pour dérisquer un programme à
936 k€ de gains estimés, verdict à M1,5 au lieu de M12**.

---

## Rappels transverses pour la discussion

- **La demande finale est unique et bornée** : un go pour le POC (27 k€, 6 semaines) —
  pas un engagement sur le programme complet.
- Chaque chiffre a sa source dans `docs/` ou `calculs/` ; le tableau ROI sort de
  `calculs/roi_model.py` (rejouable).
- Le fil rouge à replacer dès que possible : l'**auto-hébergement** sert à la fois le
  DPO (aucune photo ne sort, aucun entraînement tiers) et le COMEX (coût linéaire) ;
  la **purge RGPD** est à la fois une obligation légale, une brique d'architecture et
  un levier économique.
- Les objections déjà scénarisées (avec réponses mot à mot) sont dans
  [06-soutenance.md](06-soutenance.md) §2.
