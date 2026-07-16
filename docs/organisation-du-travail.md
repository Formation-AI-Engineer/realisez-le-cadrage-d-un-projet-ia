# Organisation du travail — Projet 9 (Cadrage d'un projet IA)

## 1. Le principe directeur : le fond avant la forme

Le livrable final est un .pptx, mais on ne travaille pas directement dans PowerPoint.
Pour chaque volet :

1. rédiger d'abord un **document de travail en markdown** dans `docs/` (les choix, les chiffres, les justifications) ;
2. le **valider** ;
3. seulement ensuite le transformer en **slides**.

Cela évite de refaire la mise en forme à chaque changement d'avis, et les documents de
travail serviront de notes pour répondre aux questions pendant les 10 minutes de
discussion de la soutenance.

## 2. La structure du dossier

```
Projet9/
├── docs/                        # documents de travail (le fond)
│   ├── comprehension-projet.md  # ✅ fait
│   ├── organisation-du-travail.md
│   ├── 01-cadrage-poc.md        # ✅ fait
│   ├── 02-system-design.md      # ✅ fait (validé — reste le visuel du schéma pour la slide)
│   ├── 03-timeline.md           # ✅ fait (validé)
│   ├── 04-couts-roi.md          # ✅ fait (validé)
│   ├── 05-rgpd.md               # ✅ fait (validé)
│   └── 06-soutenance.md         # 🔄 déroulé minuté + objections + checklist dépôt
├── calculs/                     # hypothèses chiffrées : staffing, coûts Azure/LLM, ROI
├── assets/                      # schéma System Design, graphique ROI, icônes
└── livrables/                   # le .pptx final
```

## 3. L'ordre de travail (dicté par les dépendances)

Chaque étape alimente la suivante, donc l'ordre n'est pas négociable :

1. **Cadrage du POC** — le choix de l'approche ML conditionne tout le reste (architecture, profils, coûts). C'est aussi le volet le plus challengé en soutenance.
2. **System Design** — découle de l'approche retenue ; chaque brique reçoit son équivalent Azure et ses responsables.
3. **Timeline** — découle du System Design (qui construit quoi, dans quel ordre, à quel taux de staffing).
4. **Coûts & ROI** — croise la timeline (coûts RH) et le System Design (coûts technos).
5. **RGPD** — se plaque sur le System Design.
6. **Assemblage du .pptx + répétition** — montage des slides et préparation de la soutenance.

## 3 bis. Checklist détaillée par partie

### Volet 1 — Cadrage du POC (`docs/01-cadrage-poc.md`)

- [x] Délimiter le périmètre du POC (fonctionnalité cœur uniquement, catégories de produits retenues à partir des chiffres du CA)
- [x] Identifier des datasets publics proches du besoin (type DeepFashion, etc.)
- [x] Formaliser 1 à 2 approches ML/IA : algorithme, données d'entrée, métrique d'évaluation, cible
- [x] Peser le pour et le contre de chaque approche (dont LLMs multimodaux)
- [x] Définir un critère de succès qui fait sens **métier** (+ référentiel d'évaluation annoté qui le rend mesurable)
- [x] Estimer la durée du POC et les profils nécessaires (techniques **et** métier)
- [x] Mini-contrôle : pas de « POC infini », périmètre réduit, durée rassurante pour le COMEX

### Volet 2 — System Design (`docs/02-system-design.md`)

- [x] Lister toutes les briques techniques end-to-end (de la photo utilisateur à la donnée brute)
- [x] Décrire sommairement chaque brique et ses interactions
- [x] Associer un service **Azure** à chaque brique
- [x] Traiter le besoin d'affichage du vêtement sur la photo (modèles génératifs type Stable Diffusion)
- [x] Intégrer la scalabilité (400k utilisateurs/an, trafic estimé par le marketing)
- [x] Définir les rôles et responsabilités de chaque profil Data par brique (dev + maintenance)
- [x] Réaliser le schéma du System Design (→ `assets/system-design.png`, généré par `assets/system_design.py`)
- [x] Mini-contrôle : aucun besoin métier laissé de côté, pas uniquement la partie ML/IA pure

### Volet 3 — Timeline (`docs/03-timeline.md`)

- [x] Découper le projet en phases (POC → MVP → Run) avec leurs durées
- [x] Lister les tâches et livrables clés de chaque phase
- [x] Définir le taux de staffing de chaque profil par phase (0–100 %) et le justifier
- [x] Placer les instances Copil / Coproj régulières avec les experts métiers
- [x] Soigner le type de déploiement de la solution (blue-green modèles, canary app, feature flags)
- [x] Mini-contrôle : répartition équilibrée des tâches (nouvelles fonctionnalités, MLOps, pérennisation)

### Volet 4 — Coûts & ROI (`docs/04-couts-roi.md` + `calculs/`)

- [x] Chiffrer les coûts RH par phase à partir de la timeline (jours × coût journalier par profil)
- [x] Chiffrer les coûts technos à partir du System Design (pricing Azure — `calculs/couts-technos-prod.md`)
- [x] Séparer coûts one-shot vs récurrents ; dans les récurrents, séparer Compute vs Storage
- [x] Intégrer la maintenance long-terme et la hausse du trafic
- [x] Prendre des hypothèses conservatrices (option : best case / worst case)
- [x] Calculer les gains cumulés (+14 % CA web, +4 % CA magasin sur 24 mois) vs coûts cumulés (`calculs/roi_model.py`)
- [x] Produire le graphique de rentabilité année après année (→ `assets/graphique-rentabilite.png`)
- [x] Mini-contrôle : périmètre Data & IA uniquement (pas le dev de l'app mobile)

### Volet 5 — RGPD (`docs/05-rgpd.md`)

- [x] Rappeler les grands principes du RGPD et les traduire en risques concrets du projet
- [x] Recenser toutes les données personnelles traitées (photos, compte, préférences — pas que l'image)
- [x] Situer dans le System Design où implémenter l'anonymisation (floutage + EXIF à l'ingestion, §3.2 du volet 2)
- [x] Garantir que les données utilisateurs ne servent pas à entraîner des LLMs (inférence seule, traçabilité)
- [x] Proposer une alternative aux APIs publiques (auto-hébergement ; cadre Azure OpenAI si option B)
- [x] Couvrir : désinscription, modification/suppression, durée de conservation, purge automatique
- [x] Mini-contrôle : chaque risque identifié a une solution en face

### Volet 6 — Assemblage du .pptx + soutenance (`livrables/`)

- [x] Monter la présentation dans l'ordre des 6 volets attendus (`livrables/build_support.py` → 17 slides, template P7/P8)
- [x] Vérifier le timing : 5 min contexte + POC, 9 min System Design/timeline/économie, 1 min RGPD (déroulé minuté dans `06-soutenance.md`, notes par slide)
- [x] Préparer les réponses aux objections probables (`06-soutenance.md` §2 : COMEX, CDO, DPO)
- [ ] Compléter la fiche d'autoévaluation (manuel)
- [ ] Répéter la présentation (cible 15 min ± 5)
- [ ] Nommer et zipper les livrables selon la convention (commande prête dans `06-soutenance.md` §3 — vérifier le mois `mmaaaa`)

## 4. Deux règles de qualité qu'on s'impose

- **Chaque chiffre est traçable** : tout ce qui apparaît dans une slide (durée, coût,
  gain) doit avoir sa justification écrite dans `docs/` ou son calcul dans `calculs/`.
  C'est exactement ce que l'évaluateur va tester.
- **Chaque volet se termine par un mini-contrôle** : relire les points de vigilance de
  la consigne correspondante (POC infini, critère de succès métier, coûts
  conservateurs…) avant de passer au suivant.

## 5. Calage avec le parcours OpenClassrooms

Les 3 parties de la mission alternent avec 3 cours. Si le rythme du parcours est suivi :

- **Volet 1** (cadrage POC) → après le cours « Appréhendez les enjeux de l'apprentissage supervisé » ;
- **Volets 2 à 4** (System Design, timeline, coûts) → ensuite ;
- **Volet 5** (RGPD) → après le cours « Initiez-vous à la gouvernance des données ».

Les **sessions de mentorat** servent de jalons de validation — comme les revues
d'Alicia dans le scénario.
