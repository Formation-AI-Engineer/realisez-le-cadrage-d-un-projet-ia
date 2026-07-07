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

| Dataset | Contenu | Usage dans le POC |
|---|---|---|
| **DeepFashion / DeepFashion2** | ~800k images, vêtements portés en conditions réelles, annotations catégorie + attributs, paires « photo consommateur ↔ photo boutique » | Simuler les photos utilisateur ; le benchmark « consumer-to-shop » est exactement notre cas d'usage |
| **Fashion Product Images (Kaggle)** | ~44k images produit avec catégorie, couleur, genre, usage | Compléter/simuler le catalogue si les données internes tardent |

*(À vérifier au lancement : licences d'utilisation de ces datasets pour un usage commercial.)*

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
| Métrique technique | Precision@K sur la concordance des tags de style catalogue |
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
| Métrique technique | Precision@K identique à l'approche A (comparaison à conditions égales) |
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

## 5. Critères de succès

### Critère métier (décisif pour le go/no-go)

> **Sur un panel de test, au moins 7 recommandations sur 10 dans le top-3 sont jugées
> « pertinentes » (même style) par les experts métier Fashion-Insta.**

Formulation volontairement business : le COMEX doit pouvoir juger sans connaître le ML.
Le jugement est fait par un panel de 2-3 experts métier (stylistes / acheteurs) sur ~100
cas de test.

### Critères techniques (instrumentation)

- Precision@3 ≥ 70 % sur la concordance des tags de style.
- Temps de réponse d'une recommandation < 3 secondes (viabilité d'une app mobile).
- Coût unitaire par recommandation estimé et projeté à 400k utilisateurs/an.

### Critère de faisabilité data

- Centralisation des données des 3 catégories réalisée : elle valide (ou non) la
  capacité à industrialiser ensuite le pipeline sur tout le catalogue.

## 6. Déroulé et durée : 6 semaines

| Semaines | Activités | Livrable |
|---|---|---|
| S1 | Cadrage technique, collecte et centralisation des données catalogue (3 catégories), récupération des datasets publics | Jeu de données consolidé |
| S2–S3 | Implémentation approche A (segmentation + embeddings + index kNN) | Pipeline A fonctionnel |
| S3–S4 | Implémentation approche B (LLM multimodal + matching) | Pipeline B fonctionnel |
| S5 | Constitution du jeu de test, évaluation comparative, panel métier | Résultats chiffrés A vs B |
| S6 | Analyse, projection des coûts à l'échelle, préparation de la restitution | Rapport de POC + reco go/no-go |

6 semaines : assez court pour rassurer le COMEX, assez long pour expérimenter
sérieusement deux solutions.

## 7. Équipe et charge (jours-hommes)

Base : 6 semaines = 30 jours ouvrés.

| Profil | Staffing | Jours | Coût/j | Coût | Rôle dans le POC |
|---|---|---|---|---|---|
| Data Scientist | 100 % | 30 j | 350 € | 10 500 € | Implémentation et évaluation des deux approches |
| Data Engineer | 50 % | 15 j | 370 € | 5 550 € | Centralisation des données catalogue, pipeline data |
| Tech Lead Data | 20 % | 6 j | 400 € | 2 400 € | Choix techniques, revue, cohérence avec la cible prod |
| Expert métier (styliste/acheteur) | ~10 % | 3 j | — (interne) | — | Panel d'évaluation, définition de la « pertinence » |
| Chef de projet IA (moi) | 30 % | 9 j | — (interne) | — | Pilotage, coordination métier, restitution COMEX |

**Coût RH externe-équivalent : ≈ 18 450 €** + coûts cloud du POC estimés < 1 000 €
(inférence ponctuelle, stockage limité à 275 références).

> **Ordre de grandeur pour le COMEX : ~20 k€ pour dérisquer un projet à ~936 k€ de gains
> estimés sur 24 mois.**

## 8. Risques du POC et parades

| Risque | Impact | Parade |
|---|---|---|
| Données catalogue plus longues à centraliser que prévu | Retard S1 | Fallback : dataset Kaggle en substitut du catalogue pour ne pas bloquer le DS |
| Pertinence < critère de succès | No-go | C'est précisément le rôle du POC ; les 2 approches réduisent ce risque |
| Datasets publics trop éloignés des vraies photos utilisateurs | Biais d'évaluation | Compléter par des photos prises en interne par des volontaires |
| Licences des datasets publics incompatibles avec un usage commercial | Juridique | Vérification licence en S1 ; usage limité à l'expérimentation interne |

## 9. Mini-contrôle (points de vigilance de la consigne)

- [x] Le POC ne traite **pas** tous les besoins métiers (périmètre fermé, section 2)
- [x] Pas de code attendu : approche technique formalisée avec algorithme, données, métrique, cible
- [x] Le critère de succès fait sens d'un point de vue **métier** (jugement du panel, pas une métrique ML brute)
- [x] Durée courte mais suffisante pour expérimenter **deux** solutions (6 semaines)
- [x] Les profils ne sont pas que techniques (expert métier + chef de projet)
- [x] Les chiffres d'Alicia servent à réduire le périmètre (3 catégories = 61 % du CA)
- [x] Datasets publics identifiés pour simuler les comportements utilisateurs
