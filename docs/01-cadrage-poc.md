# Volet 1 — Cadrage du POC

> Objectif : formaliser le Proof of Concept à présenter au COMEX pour obtenir le feu vert.
> Le POC porte sur **la brique cœur IA/ML** : recommander des articles du catalogue
> Fashion-Insta à partir des photos de l'utilisateur, dans le même style vestimentaire.

---

## 1. Objectif du POC

**Question à laquelle le POC doit répondre :**
« Est-il techniquement faisable, à partir de photos d'une personne portant ses vêtements,
de recommander automatiquement des articles du catalogue Fashion-Insta jugés pertinents
(même style) par les équipes métier ? »

Le POC valide la faisabilité de la chaîne : **photo utilisateur → compréhension du style →
recommandation d'articles du catalogue**. Sans cette brique, aucune des autres
fonctionnalités de l'application n'a de sens.

## 2. Périmètre

### Inclus ✅

- Recommandation d'articles à partir de photos (la brique IA cœur).
- **3 catégories de produits** : pantalons & jeans, chemises & blouses, vestes & manteaux
  → **61 % du CA** avec seulement **275 références** sur 875. On maximise la
  représentativité business tout en réduisant le volume de données à centraliser.
- Centralisation des données produit de ces 3 catégories (images, tags de style,
  descriptions) — prérequis à tout entraînement/évaluation.
- Évaluation de la pertinence par un panel métier.

### Exclus ❌ (reporté au MVP / à la version de production)

- Affichage du vêtement sur la photo de l'utilisateur (essayage virtuel, génération d'image).
- Changement de couleur / style du vêtement recommandé.
- Recommandation par préférences déclarées (styles, marques, blogs, influenceurs).
- Compte utilisateur, application mobile, fonctionnalités RGPD (purge, désinscription…).
- Les 6 autres catégories de produits.

> Anti-« POC infini » : périmètre fermé, durée fixe, critère de succès binaire décidé à l'avance.

## 3. Données

### Données internes (catalogue)

Pour chaque référence : plusieurs images (portées ou non, plusieurs angles), description
sommaire, prix, tags de style. **Non centralisées** : l'extraction pour les 3 catégories
retenues est une tâche à part entière du POC (précédent : 3 j-h de Data Engineer pour une
simple extraction de chiffres).

### Données simulant les utilisateurs finaux (datasets publics)

Nous n'avons pas encore de photos d'utilisateurs réels. Pour le POC, on simule ce
comportement avec des datasets publics de photos de personnes portant des vêtements :

| Dataset | Source | Contenu | Usage dans le POC |
|---|---|---|---|
| **DeepFashion** (CUHK MMLab) | [mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion.html) | ~800k images, 4 benchmarks dont « Consumer-to-shop Clothes Retrieval » | Le benchmark consumer-to-shop est exactement notre cas d'usage (photo portée → article boutique) |
| **DeepFashion2** | [github.com/switchablenorms/DeepFashion2](https://github.com/switchablenorms/DeepFashion2) | 491k images, 13 catégories, 873k paires « photo consommateur ↔ photo commerciale », masques par pixel | Simuler les photos utilisateur ; annotations de segmentation utiles pour l'approche A |
| **Fashion Product Images (Kaggle)** | [kaggle.com/datasets/paramaggarwal/fashion-product-images-dataset](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-dataset) | ~44k images produit haute résolution avec catégorie, couleur, genre, usage | Compléter/simuler le catalogue si les données internes tardent |

> ⚠️ **Licences** : DeepFashion et DeepFashion2 sont distribués sous licence
> **recherche / non commerciale**. Leur usage est donc acté comme **limité au POC interne**
> (expérimentation, pas de mise en production). Conséquence assumée dès maintenant :
> le **MVP devra collecter ses propres photos utilisateurs** (bêta-testeurs volontaires,
> consentement explicite opt-in) — ce qui rejoint directement les exigences du volet RGPD.

## 4. Approches ML/IA envisagées

### Approche A — Embeddings visuels + recherche par similarité (recommandée)

**Principe** : un modèle vision de type **CLIP** (ou sa variante spécialisée
**Fashion-CLIP**) projette chaque image dans un espace vectoriel où la proximité
géométrique traduit la similarité visuelle et stylistique.

1. Détection/recadrage des vêtements sur la photo utilisateur (segmentation).
2. Encodage du vêtement en vecteur (embedding).
3. Encodage préalable de toutes les images du catalogue (une fois).
4. Recherche des k plus proches voisins (similarité cosinus) → top-K articles recommandés.

| Élément | Détail |
|---|---|
| Algorithme | CLIP / Fashion-CLIP (pré-entraîné, utilisable en zero-shot) + index vectoriel kNN |
| Données d'entrée | Photos utilisateur (datasets publics) + images catalogue des 3 catégories |
| Métrique technique | Precision@3 contre le **référentiel d'évaluation annoté** (voir section 5) |
| Cible | Pas d'entraînement nécessaire en première itération ; fine-tuning possible ensuite |

**Pour** : pas d'entraînement lourd (zero-shot), coût d'inférence faible et prévisible,
faible latence, **les photos restent dans notre infrastructure** (argument fort pour le
DPO), passage à l'échelle simple (index vectoriel).
**Contre** : nécessite une étape de segmentation en amont, compréhension « style » moins
fine qu'un LLM, pas d'explication en langage naturel.

### Approche B — LLM multimodal (comparateur / challenger)

**Principe** : un LLM capable de traiter des images (via **Azure OpenAI**, pour rester
chez notre partenaire cloud) analyse les photos de l'utilisateur et produit un **profil
de style structuré** (catégories, couleurs, styles parmi les 5 de Fashion-Insta), que
l'on croise ensuite avec les tags et descriptions du catalogue.

| Élément | Détail |
|---|---|
| Algorithme | LLM multimodal (ex. GPT-4o via Azure OpenAI) + matching sur les tags catalogue |
| Données d'entrée | Photos utilisateur + tags/descriptions du catalogue |
| Métrique technique | Precision@3 identique à l'approche A, même référentiel d'évaluation (comparaison à conditions égales) |
| Cible | Pas d'entraînement ; prompt engineering + schéma de sortie structuré |

**Pour** : prototypage très rapide, compréhension sémantique riche du style,
recommandations explicables en langage naturel (« ce blazer complète votre style
professionnel moderne »).
**Contre** : coût par appel API élevé à l'échelle (400k utilisateurs), latence,
**envoi des photos utilisateur à une API externe** → point de vigilance majeur du DPO
(mitigé par Azure OpenAI : données non utilisées pour l'entraînement, hébergement UE —
à contractualiser), dépendance fournisseur.

### Stratégie du POC : tester les deux

La durée du POC est calibrée pour évaluer **les deux approches sur le même jeu de test**
et retenir la meilleure sur trois axes : pertinence (métrique), coût unitaire par
recommandation, compatibilité RGPD. L'approche A part favorite pour la production ;
l'approche B sert de challenger et pourrait rester en option pour l'explicabilité.

Chaque approche est portée par un **Data Scientist dédié** (2 des 3 DS internes) :
les deux pipelines avancent en parallèle sans goulot d'étranglement, et la comparaison
A vs B est plus indépendante (pas de biais d'un même développeur défendant « son »
implémentation favorite).

## 5. Critères de succès

### Référentiel d'évaluation : l'annotation préalable du jeu de test

Les photos utilisateur simulées (datasets publics) **n'ont pas de tags de style
Fashion-Insta** — sans annotation, aucune métrique n'est calculable. En début de POC,
le panel métier annote donc les **~100 cas de test** avec les **5 styles maison**
(Essentiel urbain, Casual chic, Professionnel moderne, Streetwear, Bohème féminin).
Cette annotation constitue le **référentiel d'évaluation unique** utilisé à la fois par la
métrique technique (concordance des styles) et par le jugement métier final — les deux
critères mesurent la même chose, à deux niveaux de lecture.

### Critère métier (décisif pour le go/no-go)

> **Sur un panel de test, au moins 7 recommandations sur 10 dans le top-3 sont jugées
> « pertinentes » (même style) par les experts métier Fashion-Insta.**

Formulation volontairement business : le COMEX doit pouvoir juger sans connaître le ML.
Le jugement est fait par un panel de 2-3 experts métier (stylistes / acheteurs) sur les
~100 cas de test annotés.

### Critères techniques (instrumentation)

- Precision@3 ≥ 70 % : concordance entre les styles annotés du cas de test et les tags
  de style des articles recommandés.
- Temps de réponse d'une recommandation < 3 secondes (viabilité d'une app mobile).
- Coût unitaire par recommandation estimé et projeté à 400k utilisateurs/an.

### Critère de faisabilité data

- Centralisation des données des 3 catégories réalisée : elle valide (ou non) la
  capacité à industrialiser ensuite le pipeline sur tout le catalogue.

## 6. Déroulé et durée : 6 semaines

| Semaines | Activités | Livrable |
|---|---|---|
| S1–S2 | Cadrage technique ; **centralisation des données catalogue** (3 catégories, plusieurs SI à croiser — le précédent de 3 j-h pour une simple extraction de chiffres justifie 2 semaines) ; récupération des datasets publics ; **constitution et annotation du jeu de test (~100 cas) par le panel métier** avec les 5 styles maison | Jeu de données consolidé + référentiel métier annoté |
| S2–S4 | Implémentation **en parallèle** : approche A (DS #1 — segmentation + embeddings + index kNN) et approche B (DS #2 — LLM multimodal + matching) | Pipelines A et B fonctionnels |
| S5 | Évaluation comparative sur le jeu de test annoté, revue par le panel métier | Résultats chiffrés A vs B |
| S6 | Analyse, projection des coûts à l'échelle, préparation de la restitution | Rapport de POC + reco go/no-go |

6 semaines : assez court pour rassurer le COMEX, assez long pour expérimenter
sérieusement deux solutions. L'annotation du jeu de test dès S1–S2 sécurise le chemin
critique : les deux DS disposent du jeu de référence avant la fin de leurs pipelines.

## 7. Équipe et charge (jours-hommes)

Base : 6 semaines = 30 jours ouvrés.

| Profil | Staffing | Jours | Coût/j | Coût | Rôle dans le POC |
|---|---|---|---|---|---|
| Data Scientist #1 | 80 % | 24 j | 350 € | 8 400 € | Implémentation et évaluation de l'approche A |
| Data Scientist #2 | 50 % | 15 j | 350 € | 5 250 € | Implémentation et évaluation de l'approche B |
| Data Engineer | 50 % | 15 j | 370 € | 5 550 € | Centralisation des données catalogue, pipeline data |
| Tech Lead Data | 20 % | 6 j | 400 € | 2 400 € | Choix techniques, revue, cohérence avec la cible prod |
| Expert métier (styliste/acheteur) | ~13 % | 4 j | 300 €* | 1 200 € | Annotation du jeu de test (S1–S2), panel d'évaluation (S5) |
| Chef de projet IA (moi) | 30 % | 9 j | 400 €* | 3 600 € | Pilotage, coordination métier, restitution COMEX |

\* Hypothèses internes : seuls les profils Data ont un coût journalier officiel (grille
intranet). Pour ne pas minorer le coût réel du POC, l'expert métier est valorisé à
300 €/j (hypothèse) et le chef de projet IA à 400 €/j (aligné sur le Tech Lead). Tous
les profils sont internes : il s'agit d'un coût complet, pas d'un décaissement.

**Coût RH : ≈ 21 600 € (profils Data) — ≈ 26 400 € tout compris** + coûts cloud du POC
estimés < 1 000 € (inférence ponctuelle, stockage limité à 275 références — hypothèses
détaillées dans [`calculs/hypotheses-couts-cloud-poc.md`](../calculs/hypotheses-couts-cloud-poc.md),
à consolider avec le pricing Azure au volet 4).

> **Ordre de grandeur pour le COMEX : ~27 k€ tout compris pour dérisquer un projet à
> ~936 k€ de gains estimés sur 24 mois.**

## 8. Risques du POC et parades

| Risque | Impact | Parade |
|---|---|---|
| Données catalogue plus longues à centraliser que prévu | Retard S1–S2 | 2 semaines déjà provisionnées (précédent : 3 j-h pour une simple extraction) ; fallback : dataset Kaggle en substitut du catalogue pour ne pas bloquer les DS |
| Pertinence < critère de succès | No-go | C'est précisément le rôle du POC ; les 2 approches réduisent ce risque |
| Datasets publics trop éloignés des vraies photos utilisateurs | Biais d'évaluation | Compléter par des photos prises en interne par des volontaires |
| Licences DeepFashion recherche/non commerciale | Juridique | **Acté dès le cadrage** : usage strictement limité au POC interne ; le MVP collectera ses propres photos (bêta-testeurs volontaires, opt-in RGPD) — voir section 3 |
| Indisponibilité du panel métier en S1–S2 pour l'annotation | Référentiel d'évaluation retardé → évaluation bloquée | Créneaux d'annotation réservés dès le kick-off ; annotation par lots (les DS peuvent démarrer avec les premiers lots) |

## 9. Mini-contrôle (points de vigilance de la consigne)

- [x] Le POC ne traite **pas** tous les besoins métiers (périmètre fermé, section 2)
- [x] Pas de code attendu : approche technique formalisée avec algorithme, données, métrique, cible
- [x] Le critère de succès fait sens d'un point de vue **métier** (jugement du panel, pas une métrique ML brute)
- [x] Durée courte mais suffisante pour expérimenter **deux** solutions (6 semaines, un DS par approche)
- [x] Les profils ne sont pas que techniques (expert métier + chef de projet, tous valorisés)
- [x] Les chiffres d'Alicia servent à réduire le périmètre (3 catégories = 61 % du CA)
- [x] Datasets publics identifiés pour simuler les comportements utilisateurs (licences vérifiées : POC interne uniquement)
- [x] La métrique est calculable : référentiel d'évaluation créé par annotation du jeu de test (section 5)
