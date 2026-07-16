# Synthèse du projet — Cadrage IA Fashion-Insta

> Document de synthèse des différents volets du cadrage. Chaque section renvoie au
> document détaillé correspondant dans `docs/`. Le support de soutenance généré à
> partir de ces documents se trouve dans `livrables/`.

---

## Le projet en une page

**Fashion-Insta** (mode, 10,4 M€ de CA réparti à parts égales entre 11 magasins et
l'e-commerce) veut lancer une **application mobile de recommandation de vêtements à
partir de photos** : l'utilisateur photographie sa garde-robe, l'application lui
recommande des articles du catalogue dans le même style et les affiche **sur sa photo**
(essayage virtuel, changement de couleur/style possible). Cloud imposé : **Microsoft
Azure**. Le Marketing estime les gains à **≈ 936 k€ sur 24 mois** (+14 % de CA web,
+4 % de CA magasin) pour une cible de **400 000 utilisateurs/an**.

**La décision demandée au COMEX : un go pour un POC de 6 semaines à ~27 k€, qui
dérisque un projet à ~936 k€ de gains estimés — verdict à M1,5 au lieu de M12.**

| Repère | Valeur |
|---|---|
| POC | 6 semaines, ~27 k€ tout compris, go/no-go sur critère métier 7/10 |
| Bêta fermée | M7 (500–1 000 volontaires opt-in) |
| Lancement public | M10 (app complète, essayage inclus) |
| Investissement one-shot | ≈ 202 k€ (hors an 1 de run) |
| Récurrent en croisière | ≈ 290 k€/an (210 k€ RH + 80 k€ cloud) |
| **Rentabilité** | **≈ M31** (base) · M24–26 (best) · M40 (worst — toujours rentable) |

---

## Volet 1 — Cadrage du POC ([docs/01-cadrage-poc.md](01-cadrage-poc.md))

**Question du POC** : peut-on, à partir de photos d'une personne portant ses vêtements,
recommander automatiquement des articles du catalogue jugés pertinents (même style) par
le métier ?

- **Périmètre fermé** (anti « POC infini ») : uniquement la brique cœur IA, sur
  **3 catégories de produits** (pantalons & jeans, chemises & blouses, vestes &
  manteaux) = **61 % du CA avec 275 références sur 875**. Essayage virtuel, préférences,
  compte, app mobile : reportés.
- **Deux approches testées en parallèle** (un Data Scientist chacune) sur le même jeu
  de test :
  - **A — Embeddings visuels** (Fashion-CLIP + index vectoriel kNN), favorite : zero-shot,
    coût faible et prévisible, les photos restent dans notre infrastructure ;
  - **B — LLM multimodal** (via Azure OpenAI), challenger : prototypage rapide et
    recommandations explicables, mais coût à l'échelle et photos envoyées à une API.
- **Données** : catalogue interne à centraliser (tâche à part entière, 2 semaines
  provisionnées) ; photos utilisateurs simulées par datasets publics (**DeepFashion,
  DeepFashion2, Kaggle**) — licences recherche uniquement, donc limités au POC ; le MVP
  collectera ses propres photos (opt-in).
- **Critère de succès métier** : *≥ 7 recommandations sur 10 dans le top-3 jugées
  pertinentes par un panel métier* sur ~100 cas de test annotés avec les 5 styles
  maison (référentiel d'évaluation construit en début de POC). Critères techniques :
  Precision@3 ≥ 70 %, latence < 3 s, coût unitaire projeté à 400k utilisateurs.
- **Coût : ≈ 26 400 € RH tout compris + < 1 000 € de cloud**, équipe mixte
  (2 DS, 1 DE, Tech Lead, expert métier, chef de projet — pas que des techniques).

## Volet 2 — System Design end-to-end ([docs/02-system-design.md](02-system-design.md))

Architecture de production complète sur Azure, de la photo utilisateur à la donnée
brute, chaque besoin métier de l'atelier étant couvert par une chaîne technique :

| Chaîne | Briques Azure principales |
|---|---|
| Exposition & compte nominatif | API Management, Entra External ID, Key Vault, réseau privé |
| **Recommandation visuelle (cœur IA)** | Blob Storage → **Function d'anonymisation (floutage)** → segmentation & embeddings Fashion-CLIP (endpoints Azure ML) → Azure AI Search (vectoriel) → service de ranking |
| Essayage virtuel (génératif) | Service Bus (file) → **Stable Diffusion inpainting auto-hébergé** (GPU) → cache de rendus |
| Préférences & tendances | Cosmos DB, Data Factory (crawl), scoring intégré au ranking |
| Feedback | Event Hubs → Data Lake, exploitation Azure ML + Power BI |
| Catalogue (9 catégories) | Data Factory → Data Lake Gen2 → Azure SQL → encodage batch Azure ML |
| Socle MLOps & gouvernance | Registre de modèles, CI/CD, Azure Monitor, Functions de purge RGPD |

**Partis pris structurants** : approche A en cible ; **auto-hébergement de tous les
modèles** (aucune photo ne sort de l'infrastructure — argument central pour le DPO et
coût linéaire). **Scalabilité** : ~1,6 M sessions/an, dimensionnement au pic ; le poste
critique est la génération d'images GPU, contenue par trois mécanismes — file
d'attente, cache de rendus, autoscaling 0→N. Chaque brique a un responsable de
développement **et** de run (DE = donnée, DS = modèles, ML Ops = production, Tech
Lead = cohérence).

## Volet 3 — Timeline POC → MVP → Run ([docs/03-timeline.md](03-timeline.md))

| Phase | Période | Contenu | Jalon |
|---|---|---|---|
| **POC** | M0 → M1,5 | Faisabilité de la reco visuelle | Go/no-go COMEX |
| **MVP** | M2 → M7 | Chaîne visuelle en prod, compte + consentement, feedback, catalogue 9 catégories, socle MLOps, purge RGPD | **Bêta fermée** (500–1 000 opt-in) |
| **Run palier 1** | M7 → M10 | Essayage virtuel génératif, tests de charge | **Lancement public M10** |
| **Run palier 2** | M10 → M13 | Préférences & tendances, exploitation du feedback | 100 % des besoins couverts |
| **Croisière** | M13 → … | Amélioration continue, optimisation des coûts | Revues trimestrielles |

- Choix structurant : la **bêta ne contient pas l'essayage virtuel** — elle valide la
  pertinence sur photos réelles pendant que la brique générative (la plus risquée) se
  construit ; le lancement public attend l'app complète et déclenche l'horloge des gains.
- **Staffing justifié par profil et par phase** (jamais 100 % : marge incluse) ; pics :
  ML Ops à 90 % au MVP (socle), DE #1 à 80 % (catalogue) ; **DS #3 volontairement non
  staffé** = réserve de renfort. Chaque tâche équilibrée ~50 % fonctionnalités /
  30 % MLOps / 20 % pérennisation.
- **Gouvernance** : Coproj hebdo, Copil mensuel (DPO systématique dès le MVP),
  4 jalons de décision. **Déploiement** : blue-green pour les modèles, canary + feature
  flags pour l'app (l'essayage peut être coupé sans redéploiement).
- Coûts RH : POC 26,4 k€ · MVP 163 k€ · Run an 1 244 k€ — consommés par le volet 4.

## Volet 4 — Coûts & ROI ([docs/04-couts-roi.md](04-couts-roi.md))

- **One-shot ≈ 202 k€** (POC + MVP + cloud de construction, hors an 1 de run).
- **Récurrent en croisière ≈ 290 k€/an** : 210 k€ RH + ~80 k€ cloud, dont
  **Compute ≈ 92 % / Storage ≈ 8 %** — le sujet économique est l'inférence (génération
  d'images en tête), pas le stockage.
- Hypothèses **conservatrices et traçables** (modèle exécutable
  [`calculs/roi_model.py`](../calculs/roi_model.py), graphique
  [`assets/graphique-rentabilite.png`](../assets/graphique-rentabilite.png)) :
  lancement M10, montée en charge linéaire sur 12 mois, gains lus en lecture basse
  (936 k€ au total sur 24 mois).
- **Point d'équilibre ≈ M31** ; à fin d'année 3 : **+157 k€ nets**, puis ~52 k€ de
  gains/mois contre ~24 k€ de coûts en croisière. Best case ≈ M24–26 ; worst case
  (gains −30 %, coûts +20 %) ≈ M40 — **rentable dans tous les scénarios**.
- Leviers de pilotage : coût unitaire par reco/rendu monitoré dès le MVP, feature flag
  sur l'essayage, purge RGPD (borne le stockage), DS #3 en réserve.

## Volet 5 — Données personnelles / RGPD ([docs/05-rgpd.md](05-rgpd.md))

- **Registre complet** des données personnelles : pas que les photos — rendus générés
  (ce sont aussi des images de la personne), identité, préférences, feedback, logs,
  et les **EXIF avec géolocalisation**.
- **Slide risques** : chaque principe RGPD traduit en risque concret (consentement flou,
  conservation illimitée, fuite d'une base de photos, photos envoyées à une API
  publique et utilisées pour entraîner un modèle tiers — la ligne rouge du DPO).
- **Slide solutions, chacune localisée dans le System Design** :
  - **anonymisation à l'ingestion** : floutage des visages + suppression des EXIF
    avant tout traitement ML ;
  - **aucun entraînement sur les données utilisateurs** : modèles en inférence seule,
    politique écrite, traçabilité des entraînements dans le registre Azure ML ;
  - **alternative aux APIs publiques** : auto-hébergement de tous les modèles en
    réseau privé, hébergement 100 % UE ;
  - **purge automatique à 24 mois d'inactivité** (rappel à 22 mois), droits self-service
    dans l'app (effacement propagé sous 30 jours, portabilité) ;
  - consentement **opt-in par finalité** à l'inscription ; AIPD planifiée au MVP avec
    le DPO ; test du droit à l'effacement en recette.
- Argument de synthèse : **l'architecture est nativement la réponse au RGPD**
  (privacy by design) — l'auto-hébergement sert à la fois la conformité et les coûts.

## Volet 6 — Soutenance ([docs/06-soutenance.md](06-soutenance.md))

Support de 17 slides généré par `livrables/build_support.py`, déroulé minuté sur
15 min (5 min contexte + POC · 8 min design/timeline/économie · 1 min RGPD · 0,5 min
conclusion), avec un catalogue d'objections probables et de réponses préparées
(COMEX, CDO, DPO) pour les 10 min de discussion.

---

## Le fil rouge entre les volets

1. Les **chiffres d'Alicia** (volet contexte) réduisent le périmètre du POC
   (3 catégories = 61 % du CA) — volet 1.
2. L'**approche A retenue au POC** devient l'architecture cible du System Design,
   et l'auto-hébergement choisi au volet 2 est simultanément la réponse au DPO
   (volet 5) et au pilotage des coûts (volet 4).
3. La **timeline** ordonne les briques du System Design selon leurs dépendances et
   ses coûts RH alimentent tels quels le modèle de ROI.
4. La **purge RGPD** est à la fois une obligation légale (volet 5), une brique
   d'architecture (volet 2) et un levier économique (volet 4).
