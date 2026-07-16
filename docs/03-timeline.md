# Volet 3 — Timeline de livraison progressive (POC → MVP → Run)

> Objectif : découper le projet en phases avec durées, tâches, livrables, **taux de
> staffing justifié par profil et par phase**, instances de gouvernance (Copil/Coproj)
> et stratégie de déploiement. Structure conforme au template de timeline fourni par
> l'équipe Data Science.
>
> Convention de calcul : **20 jours ouvrés par mois** (arrondi conservateur, cohérent
> avec la consigne « surestimer plutôt que sous-estimer »). Les coûts RH calculés ici
> sont **consommés tels quels par le volet 4**.

---

## 1. Vue d'ensemble

```
M0        M1,5      M2                    M7        M10           M13
│  POC    │ décision │        MVP          │ Run P1  │   Run P2    │  Croisière →
│ 6 sem.  │  COMEX   │       5 mois        │ 3 mois  │   3 mois    │  continu
│         │          │                     │         │             │
│ go/no-go│          │ bêta fermée ────────► essayage │ préférences │ amélioration
│         │          │ (reco visuelle)     │ virtuel  │ & tendances │ continue
│         │          │                     │ LANCEMENT│             │
│         │          │                     │ PUBLIC M10             │
```

| Phase | Période | Objectif | Jalon de sortie |
|---|---|---|---|
| **POC** | M0 → M1,5 (6 sem.) | Prouver la faisabilité de la reco visuelle (volet 1) | **Go / no-go COMEX** sur résultats chiffrés |
| *Décision* | M1,5 → M2 | Instruction du go, contractualisation Azure, staffing | Feu vert MVP |
| **MVP** | M2 → M7 (5 mois) | Chaîne visuelle en production réelle + socle complet (compte, RGPD, feedback, catalogue 9 catégories) | **Bêta fermée** (~500–1 000 volontaires opt-in) |
| **Run — palier 1** | M7 → M10 (3 mois) | Essayage virtuel génératif + durcissement prod | **Lancement public M10** (app complète) |
| **Run — palier 2** | M10 → M13 (3 mois) | Recommandation par préférences & tendances, exploitation du feedback | App couvrant 100 % des besoins de l'atelier |
| **Run — croisière** | M13 → … | Amélioration continue, nouvelles collections, optimisation des coûts | Revues trimestrielles |

> Choix structurant : la **bêta fermée ne contient pas l'essayage virtuel** — elle valide
> la pertinence de la recommandation avec de vrais utilisateurs (et remplace les datasets
> publics du POC, dont la licence interdit tout usage commercial). L'essayage génératif,
> brique la plus risquée et la plus coûteuse, est construit pendant que la bêta tourne,
> et le **lancement public attend l'app complète** : c'est lui qui déclenche l'horloge
> des gains marketing (+14 % / +4 % sur 24 mois → repère pour le graphique du volet 4).

## 2. Tâches et livrables par phase

### POC (M0 → M1,5) — détaillé au volet 1

Centralisation 3 catégories, référentiel métier annoté, pipelines A et B, évaluation
comparative, rapport go/no-go. **Livrable : rapport de POC + reco.**

### MVP (M2 → M7)

| Axe | Tâches | Livrables |
|---|---|---|
| Nouvelles fonctionnalités (~50 %) | Industrialisation de la chaîne visuelle retenue (segmentation → embeddings → index → ranking) ; compte nominatif + consentement ; collecte et gestion de la collection de photos ; feedback utilisateur | Chaîne de reco en prod, app bêta intégrée |
| Briques MLOps (~30 %) | Environnements dev/staging/prod ; CI/CD ; registre de modèles ; monitoring (latence, coût/requête, dérive) ; anonymisation à l'ingestion | Socle MLOps opérationnel |
| Pérennisation (~20 %) | Catalogue étendu aux **9 catégories** (Data Factory) ; purge RGPD automatisée ; documentation ; runbook d'exploitation | Catalogue complet, conformité RGPD au lancement |

**Jalon de sortie : bêta fermée** — 500–1 000 volontaires recrutés parmi les clients
(opt-in explicite, photos réelles) ; critère de passage au palier suivant : pertinence
mesurée par le feedback ≥ niveau POC (70 %) sur photos réelles.

### Run — palier 1 (M7 → M10)

| Axe | Tâches | Livrables |
|---|---|---|
| Nouvelles fonctionnalités (~50 %) | Essayage virtuel (Stable Diffusion inpainting auto-hébergé), changement couleur/style, cache de rendus | Essayage en bêta puis en prod |
| Briques MLOps (~30 %) | File de génération, autoscaling GPU 0→N, tests de charge au trafic cible | Plateforme prête pour le pic de lancement |
| Pérennisation (~20 %) | Corrections issues de la bêta, optimisation des coûts d'inférence | **Lancement public M10** |

### Run — palier 2 (M10 → M13) puis croisière

Palier 2 : préférences déclarées (styles, marques), ingestion blogs/influenceurs,
enrichissement du ranking, tableaux de bord feedback. Croisière : réencodage à chaque
collection, réentraînements sur dérive, optimisation continue des coûts GPU, backlog
alimenté par le feedback. **À partir de M13, 100 % des besoins de l'atelier d'Alicia
sont couverts.**

## 3. Staffing par profil et par phase (et sa justification)

Taux appliqués aux jours ouvrés de la phase (POC 30 j · MVP 100 j · Run 240 j/an).
Grille : DS 350 €/j, DE 370 €/j, TL 400 €/j, ML Ops 360 €/j ; hypothèses internes
(volet 1) : expert métier 300 €/j, chef de projet IA 400 €/j.

| Profil | POC | MVP | Run (an 1, moyenne) | Justification des taux |
|---|---|---|---|---|
| Data Scientist #1 | 80 % | 80 % | 60 % | Sur le chemin critique (chaîne visuelle, puis essayage au palier 1). Pas 100 % : ~20 % incompressibles de revues, réunions, aléas — un plan à 100 % est un plan sans marge |
| Data Scientist #2 | 50 % | 40 % | 40 % | POC : approche B. MVP : R&D générative en tâche de fond pour **dérisquer le palier 1 pendant que la bêta tourne**. Run : préférences/tendances (palier 2) |
| Data Scientist #3 | 0 % | 0 % | 0 % | Volontairement non staffé : disponible pour les autres projets data et en renfort si un risque se matérialise (marge de manœuvre affichée au COMEX) |
| Data Engineer #1 | 50 % | 80 % | 40 % | POC : centralisation 3 catégories. MVP : son pic — industrialisation du catalogue 9 catégories. Run : fraîcheur des données, pipelines |
| Data Engineer #2 | 0 % | 50 % | 20 % | Entre au MVP : pipeline feedback, purge RGPD, collecte photos bêta. Run : support et évolutions |
| Tech Lead Data | 20 % | 40 % | 20 % | Transverse par nature — jamais 100 % sur un seul projet. Pic au MVP (choix d'architecture qui engagent la prod) |
| ML Ops Engineer | 0 % | 90 % | 60 % | Inutile au POC (pas de mise en prod). MVP : son pic absolu — il construit tout le socle (endpoints, CI/CD, monitoring). Run : exploitation, coûts GPU, montées de version |
| Expert métier | ~13 % | 15 % | 10 % | Annotation (POC), recette et définition de la pertinence (MVP), comité feedback (Run). Jamais plus : ce sont des opérationnels métier |
| Chef de projet IA | 30 % | 50 % | 30 % | Pic au MVP : coordination équipe software (app mobile acquise) × équipe data × métier × DPO |

### Coûts RH par phase (consommés par le volet 4)

| Phase | Jours-homme profils Data | Coût profils Data | Coût tout compris* |
|---|---|---|---|
| POC (6 sem.) | 60 j | 21 600 € | 26 400 € |
| MVP (5 mois) | 380 j | 138 500 € | 163 000 € |
| Run an 1 (12 mois) | 576 j | 208 320 € | 244 320 € |
| **Cumul à M19** (fin an 1 de run) | **1 016 j** | **≈ 368 k€** | **≈ 434 k€** |

\* Inclut expert métier et chef de projet aux taux d'hypothèse du volet 1.
Détail : MVP = DS#1 80 j + DS#2 40 j + DE#1 80 j + DE#2 50 j + TL 40 j + MLOps 90 j
(+ expert 15 j + CdP 50 j) ; Run = DS#1 144 j + DS#2 96 j + DE#1 96 j + DE#2 48 j +
TL 48 j + MLOps 144 j (+ expert 24 j + CdP 72 j). La croisière (an 2+) est attendue
en dessous de l'an 1 (~150–180 k€/an profils Data) — à affiner au volet 4.

## 4. Gouvernance : Copil / Coproj

| Instance | Fréquence | Participants | Rôle |
|---|---|---|---|
| **Coproj** | Hebdomadaire | Chef de projet IA, Tech Lead, DS/DE/MLOps concernés, expert métier selon l'ordre du jour | Suivi opérationnel, levée des blocages, arbitrages courants |
| **Copil** | Mensuel | Sponsor (COMEX), CDO, Marketing, DPO (systématique dès le MVP), chef de projet IA | Trajectoire, budget, risques, décisions de périmètre |
| **Jalons exceptionnels** | 4 dates | Copil élargi | Go/no-go POC (M1,5) · Go bêta (M7) · Go lancement public (M10) · Revue de fin de palier 2 (M13) |

Les experts métiers ne sont pas que des invités : ils tiennent la définition de la
« pertinence » (héritage du POC) et le comité de lecture du feedback en croisière.

## 5. Stratégie de déploiement

- **Trois environnements** (dev / staging / prod) dès le MVP — c'est le socle MLOps.
- **Modèles : blue-green** via le registre Azure ML — la nouvelle version d'un modèle
  (embeddings, génération) est déployée à côté de l'ancienne, bascule instantanée,
  rollback en un clic si dérive.
- **App et fonctionnalités : lancement progressif** — bêta fermée (M7) → élargissement
  par vagues → canary au lancement public (5 % → 25 % → 100 % du trafic) avec
  **feature flags** (l'essayage virtuel peut être désactivé sans redéploiement si les
  coûts GPU ou la qualité déraillent).
- **Tests de charge avant M10** au trafic cible du volet 2 (~1,6 M sessions/an,
  dimensionnement au pic).

## 6. Mini-contrôle (points de vigilance de la consigne)

- [x] Phases POC → MVP → Run avec durées (structure du template Data Science)
- [x] Tâches et livrables clés par phase, jalons de sortie explicites
- [x] Taux de staffing 0–100 % par profil et par phase, chacun justifié (y compris pourquoi pas 100 %)
- [x] Copil / Coproj réguliers avec les experts métiers + jalons de décision
- [x] Type de déploiement soigné (blue-green modèles, canary app, feature flags)
- [x] Équilibre nouvelles fonctionnalités / MLOps / pérennisation affiché par phase (~50/30/20)
- [x] Coûts RH par phase prêts à être consommés par le volet 4
