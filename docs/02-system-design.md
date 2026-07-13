# Volet 2 — System Design end-to-end (production)

> Objectif : décrire **toutes les briques techniques** de la solution en production —
> de la photo prise par l'utilisateur jusqu'à la donnée brute — avec un **équivalent
> Azure** par brique, la prise en compte de la **scalabilité** (400k utilisateurs/an)
> et les **rôles & responsabilités** par brique.
>
> Parti pris hérité du volet 1 : l'**approche A (embeddings + recherche vectorielle)**
> est l'architecture cible ; les modèles tournent **dans notre infrastructure Azure**
> (pas d'API publique externe) — c'est l'argument central pour le DPO.
> Les briques purement software (app mobile, tunnel d'achat, frontend web) sont
> considérées **acquises** par la consigne : elles apparaissent pour la complétude mais
> ne sont pas dimensionnées ici.

---

## 1. Vue d'ensemble : les 5 chaînes fonctionnelles

Chaque besoin métier de l'atelier d'Alicia se rattache à une chaîne technique :

| # | Besoin métier (atelier) | Chaîne technique |
|---|---|---|
| 1 | Compte nominatif | Authentification & profil |
| 2 | Recommandation à partir de la garde-robe (photos) | Chaîne de recommandation visuelle (cœur IA) |
| 2b | Affichage du vêtement sur la photo + changement couleur/style | Chaîne générative (essayage virtuel) |
| 3 | Recommandation par préférences (styles, marques, blogs) et tendances | Chaîne de recommandation par préférences |
| 4 | Avis sur la pertinence des propositions | Boucle de feedback |
| 5 | RGPD : désinscription, suppression, conservation, purge auto | Chaîne de gouvernance des données |

En coulisses, deux chaînes non visibles de l'utilisateur alimentent le tout :
la **centralisation du catalogue produits** (démarrée au POC) et le **socle MLOps**
(déploiement, monitoring, réentraînement).

## 2. Schéma d'architecture

*(Version de travail — le visuel pour la slide sera produit dans `assets/`.)*

```mermaid
flowchart TB
    subgraph Client
        APP[App mobile - acquise]
    end

    subgraph "Exposition & sécurité"
        APIM[API Management]
        AUTH[Entra External ID - compte nominatif]
    end

    subgraph "Chaîne de recommandation visuelle (cœur IA)"
        BLOB_U[Blob Storage - photos utilisateurs]
        ANON[Fonction d'anonymisation - floutage visages]
        SEG[Endpoint segmentation vêtements]
        EMB[Endpoint embeddings Fashion-CLIP]
        VDB[Azure AI Search - index vectoriel]
        RANK[Service de ranking / recommandation]
    end

    subgraph "Chaîne générative (essayage virtuel)"
        QUEUE[File de génération - Service Bus]
        GEN[Endpoint GPU Stable Diffusion - inpainting]
    end

    subgraph "Préférences & feedback"
        PROFILE[Cosmos DB - profils, préférences, marques, blogs]
        FEEDBACK[Event Hubs - avis utilisateurs]
    end

    subgraph "Données & catalogue"
        ADF[Data Factory - ingestion multi-SI]
        LAKE[Data Lake Gen2 - données brutes]
        CATALOG[Base catalogue - Azure SQL]
        BATCH[Pipelines Azure ML - encodage catalogue]
    end

    subgraph "Socle MLOps & gouvernance"
        REG[Registre de modèles Azure ML]
        MON[Azure Monitor / App Insights]
        PURGE[Azure Functions - purge RGPD planifiée]
        KV[Key Vault + réseau privé]
    end

    APP --> APIM --> AUTH
    APIM --> BLOB_U --> ANON --> SEG --> EMB --> VDB --> RANK --> APP
    PROFILE --> RANK
    RANK --> QUEUE --> GEN --> APP
    APP --> FEEDBACK --> LAKE
    ADF --> LAKE --> CATALOG --> BATCH --> VDB
    REG -.-> SEG & EMB & GEN
    MON -.-> SEG & EMB & GEN & RANK
    PURGE -.-> BLOB_U & PROFILE
```

## 3. Les briques une à une

### 3.1 Exposition, compte et sécurité

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| App mobile | Prise de photo, affichage des recos, gestion de la collection | — (acquise, équipe software) | Renvoie vers le site web pour l'achat (hypothèse marketing des +14 % CA web) |
| Passerelle API | Point d'entrée unique, quotas, throttling, versioning | **Azure API Management** | Protège les endpoints IA coûteux contre les abus |
| Authentification / compte nominatif | Besoin métier n°1 ; identité, consentement RGPD à l'inscription | **Microsoft Entra External ID** (ex-AD B2C) | Le consentement explicite collecté ici alimente le volet RGPD |
| Secrets & réseau | Chiffrement, secrets, isolation réseau | **Key Vault** + **VNet / Private Endpoints** | Aucun endpoint de modèle exposé publiquement |

### 3.2 Chaîne de recommandation visuelle (le cœur IA, issu du POC)

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| Stockage photos utilisateurs | Collection de photos de la garde-robe | **Blob Storage** (tier Hot, région UE) | Cycle de vie automatisé (lien purge RGPD) |
| Anonymisation | **Floutage/détection des visages dès l'ingestion** — les modèles n'ont besoin que des vêtements | **Azure Function** + modèle de détection de visages auto-hébergé | **C'est ici que se situe l'anonymisation** annoncée au volet RGPD |
| Segmentation vêtements | Isoler chaque vêtement sur la photo | **Azure ML managed endpoint** (GPU, modèle type SegFormer) | Modèle open source auto-hébergé : les photos ne sortent pas |
| Encodage embeddings | Projeter vêtements et articles dans l'espace vectoriel | **Azure ML managed endpoint** (Fashion-CLIP) | Même modèle pour photos utilisateurs (temps réel) et catalogue (batch) |
| Index vectoriel | Recherche des k plus proches voisins | **Azure AI Search** (vector search) | ~875 références encodées : index minuscule, la volumétrie vient du trafic requêtes |
| Service de ranking | Croiser similarité visuelle, préférences, tendances, stock, feedback | **App Service** ou **AKS** | C'est ici que les chaînes 2 et 3 fusionnent en une reco unique |

### 3.3 Chaîne générative (essayage virtuel — besoin 2b)

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| File de génération | Découpler la demande (clic) de la génération (secondes) | **Service Bus** | L'app affiche un état « génération en cours » ; lissage des pics |
| Génération d'image | Afficher le vêtement recommandé **sur la photo de l'utilisateur** ; variantes de couleur/style | **Azure ML endpoint GPU** — **Stable Diffusion inpainting** (+ ControlNet pour la pose) auto-hébergé | Brique la plus coûteuse du système (GPU) — voir scalabilité §4. Auto-hébergement = photos jamais envoyées à une API publique (exigence DPO) |
| Cache de rendus | Ne pas régénérer un rendu déjà produit (même photo × même article × même couleur) | **Blob Storage** + clé de hash | Réduit directement la facture GPU |

> Pourquoi pas une API générative publique (DALL·E, Midjourney…) ? Deux raisons :
> photos personnelles envoyées à un tiers (rédhibitoire pour le DPO) et coût à
> l'appel imprévisible à 400k utilisateurs. L'alternative auto-hébergée est la
> réponse à l'exigence « alternative aux APIs publiques » du volet RGPD.

### 3.4 Chaîne de recommandation par préférences et tendances (besoin 3)

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| Profils & préférences | Styles préférés, marques référencées, blogs/influenceurs suivis | **Cosmos DB** | Données personnelles → dans le périmètre purge RGPD |
| Ingestion tendances | Récupérer les contenus des sources référencées (blogs, sites) | **Data Factory** (crawl planifié) + **Functions** | Enrichit le ranking d'un signal « tendance du moment » |
| Scoring préférences | Traduire préférences + tendances en filtres/boosts sur le catalogue | Intégré au **service de ranking** (§3.2) | Pas de brique séparée : un seul point de décision |

### 3.5 Boucle de feedback (besoin 4)

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| Collecte des avis | Notation de la pertinence de chaque proposition | **Event Hubs** → **Data Lake Gen2** | Flux append-only, horodaté, pseudonymisé |
| Exploitation | Tableaux de bord pertinence ; futur fine-tuning du ranking | **Azure ML** (jobs batch) + **Power BI** | Le feedback est le carburant de l'amélioration continue post-MVP |

### 3.6 Centralisation du catalogue (héritée du POC, étendue aux 9 catégories)

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| Ingestion multi-SI | Croiser les SI sources (images, descriptions, prix, tags) | **Azure Data Factory** | Industrialisation du travail manuel fait au POC (3 catégories → 9) |
| Données brutes | Zone d'atterrissage de toutes les données (catalogue, feedback, logs) | **Data Lake Storage Gen2** | « Jusqu'à la donnée brute » : c'est le fond de la chaîne |
| Base catalogue | Référentiel produit propre : références, stocks, prix, tags | **Azure SQL Database** | Source de vérité du ranking et de l'affichage |
| Encodage batch du catalogue | Recalculer les embeddings à chaque nouvelle collection | **Azure ML Pipelines** (planifié) | Déclenché par l'arrivée de nouvelles références |

### 3.7 Socle MLOps et gouvernance

| Brique | Rôle | Service Azure | Notes |
|---|---|---|---|
| Registre de modèles | Versionner segmentation, embeddings, génération | **Azure ML Model Registry** (MLflow) | Rollback rapide si dérive |
| CI/CD | Déploiement automatisé des modèles et services | **GitHub Actions** / **Azure DevOps** | Environnements dev / staging / prod |
| Monitoring | Latence, taux d'erreur, coût par requête, dérive des données | **Azure Monitor + Application Insights** + monitoring Azure ML | Alerte si la pertinence mesurée par le feedback décroche |
| Purge RGPD | Suppression automatique après inactivité ; droit à l'effacement | **Azure Functions** (planifiées) + politiques de cycle de vie Blob | Couvre photos, profils, feedbacks — détaillé au volet 5 |

## 4. Scalabilité et impact coûts (hypothèses de trafic)

Base marketing : **400k utilisateurs/an** utilisant l'app au moins une fois, dont
« quelques dizaines de milliers » très actifs.

**Hypothèse de charge posée par nous** (à consolider au volet 4) :

- 400k utilisateurs × ~4 sessions/an en moyenne (la masse vient 1–2 fois, les
  ~30k actifs viennent ~20 fois) ≈ **1,6 M sessions/an** ;
- 1 session ≈ 1–2 photos analysées + 3–5 rendus d'essayage → ordre de grandeur
  **~5 M inférences légères** (segmentation + embedding) et **~5 M générations
  d'images/an** ;
- trafic très irrégulier (soirées, week-ends, lancements de collection) : le
  dimensionnement se fait sur le **pic**, pas sur la moyenne.

Réponses d'architecture, par ordre d'impact :

1. **La génération d'image est LE poste qui scale mal** (GPU, secondes par image).
   Parades : file d'attente (Service Bus) qui lisse les pics, **cache de rendus**,
   autoscaling 0→N des endpoints GPU (scale-to-zero la nuit), génération en
   qualité standard par défaut (haute qualité sur demande).
2. **Embeddings et segmentation** : modèles légers, autoscaling CPU/GPU sur
   Azure ML ; coût marginal faible et linéaire avec le trafic.
3. **Index vectoriel** : ~875 références = index minuscule ; Azure AI Search absorbe
   la montée en requêtes par simple changement de tier — pas un point dur.
4. **Stockage photos** : croissance linéaire (~400k users × quelques Mo) ; tiers
   Hot/Cool + purge d'inactivité RGPD qui, en plus d'être une obligation, **contient
   la facture stockage**.
5. **Découplage lecture/écriture** : la reco (lecture, temps réel) et les pipelines
   catalogue/feedback (écriture, batch) ne partagent aucune ressource critique.

> Message pour le COMEX : les coûts récurrents sont **pilotés par l'usage génératif**.
> Le cache, la file d'attente et le scale-to-zero sont les trois mécanismes qui
> transforment un coût potentiellement explosif en coût maîtrisé et proportionnel.

## 5. Rôles et responsabilités par brique (dev + maintenance)

Équipe Data interne : 3 Data Scientists, 2 Data Engineers, 1 Tech Lead Data, 1 ML Ops
Engineer (grille de coûts au volet 1). Les briques « acquises » restent à l'équipe
software.

| Brique | Développement | Maintenance / run |
|---|---|---|
| App mobile, tunnel d'achat, frontend | Équipe software (acquise) | Équipe software |
| API Management, auth, réseau, Key Vault | ML Ops Engineer (+ équipe software pour l'intégration app) | ML Ops Engineer |
| Anonymisation (floutage) | Data Scientist | ML Ops (opération), DS (qualité du modèle) |
| Segmentation + embeddings | Data Scientists (modèles) + ML Ops (endpoints) | ML Ops (dispo/latence), DS (dérive, réentraînement) |
| Index vectoriel & ranking | Data Scientist (logique de reco) + Data Engineer (alimentation) | DS (pertinence) + DE (fraîcheur des données) |
| Génération d'image (essayage) | Data Scientist (modèle, prompts, ControlNet) + ML Ops (GPU, file, cache) | ML Ops (coûts/perf GPU), DS (qualité visuelle) |
| Profils, préférences, tendances | Data Engineer (ingestion) + DS (scoring) | DE |
| Boucle de feedback | Data Engineer | DE (flux), DS (exploitation) |
| Catalogue : ingestion, lake, base produit, encodage batch | Data Engineers | DE |
| Registre, CI/CD, monitoring | ML Ops Engineer | ML Ops Engineer |
| Purge RGPD & cycle de vie | Data Engineer + ML Ops | DE (exécution), DPO (contrôle) |
| Arbitrages d'architecture, revues, cohérence | Tech Lead Data (transverse) | Tech Lead Data |

Lecture d'ensemble : les **DE portent la donnée**, les **DS portent les modèles**,
le **ML Ops porte la production**, le **Tech Lead porte la cohérence**. Aucune brique
sans responsable de run — c'est ce qui évite le « POC qui pourrit en prod ».

## 6. Ce que ce design prépare pour les volets suivants

- **Volet 3 (timeline)** : l'ordre de construction découle des dépendances —
  catalogue + chaîne visuelle + collecte du feedback (MVP) → générative (run palier 1)
  → préférences/tendances et exploitation du feedback (run palier 2).
- **Volet 4 (coûts)** : les postes récurrents sont identifiés — Compute (endpoints
  GPU génératif en tête, puis embeddings/segmentation) vs Storage (Blob photos,
  Data Lake, index) ; les one-shot sont les développements RH par brique.
- **Volet 5 (RGPD)** : les points d'ancrage sont posés — anonymisation à l'ingestion
  (§3.2), auto-hébergement des modèles (aucune photo vers une API publique, aucun
  entraînement de LLM sur les photos), purge automatisée (§3.7), consentement à
  l'inscription (§3.1).

## 7. Mini-contrôle (points de vigilance de la consigne)

- [x] Toutes les briques end-to-end, de la photo utilisateur à la donnée brute (Data Lake)
- [x] Chaque brique décrite sommairement avec ses interactions (schéma + tableaux)
- [x] Un équivalent Azure par brique
- [x] Besoin d'affichage sur photo traité (Stable Diffusion inpainting auto-hébergé, changement couleur/style inclus)
- [x] Scalabilité traitée avec hypothèse de trafic chiffrée et parades (cache, file, scale-to-zero)
- [x] Rôles & responsabilités par brique, dev **et** maintenance
- [x] Aucun besoin métier laissé de côté (tableau de correspondance §1 : besoins 1 à 5 tous couverts)
- [x] Pas uniquement la partie ML/IA : auth, API, stockage, gouvernance, monitoring, CI/CD inclus
