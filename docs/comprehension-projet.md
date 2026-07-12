# Compréhension du Projet 9 — Cadrage d'un projet IA (Fashion-Insta)

> Projet 9 du parcours AI Engineer OpenClassrooms : « Réalisez le cadrage d'un projet IA » (45 h).

> **Objectif :** produire un **document de cadrage complet au format .pptx**.

---

## 1. Le scénario métier

Vous êtes **AI Engineer / chef de projet IA chez Fashion-Insta**, une entreprise de mode.

### Chiffres clés (2024)

| Indicateur | Valeur |
|---|---|
| Chiffre d'affaires global | 10,4 M€ |
| CA magasins physiques (11 magasins) | 5,2 M€ |
| CA e-commerce | 5,2 M€ |
| Visiteurs uniques du site e-commerce / an | 950 000 |
| CA moyen par magasin | ~472 000 € / an |
| Nombre total de références produits | ~875 |

### Répartition du CA par catégorie

| Catégorie | CA annuel | Part du CA | Références |
|---|---|---|---|
| Pantalons & jeans | 2 800 000 € | 27 % | 120 |
| Chemises & blouses | 2 000 000 € | 19 % | 65 |
| Vestes & manteaux | 1 600 000 € | 15 % | 90 |
| T-shirts & tops | 1 100 000 € | 10,5 % | 200 |
| Robes & jupes | 900 000 € | 8,5 % | 75 |
| Costumes & tailleurs | 700 000 € | 6,5 % | 40 |
| Accessoires | 600 000 € | 5,8 % | 150 |
| Chaussures | 400 000 € | 3,8 % | 100 |
| Lingerie | 300 000 € | 3,9 % | 35 |

> 💡 Les 3 premières catégories concentrent **61 % du CA** avec seulement 275 références —
> un levier naturel pour réduire le périmètre du POC.

### Styles proposés

Essentiel urbain · Casual chic · Professionnel moderne · Streetwear · Bohème féminin

### Le projet

Une **application mobile de recommandation de vêtements basée sur des photos** :
l'utilisateur se prend en photo avec ses habits favoris et reçoit des recommandations
d'articles du même style, **affichées sur sa photo** (essayage virtuel), avec possibilité
de changer la couleur ou le style du vêtement recommandé.

- Cloud imposé : **Microsoft Azure** (partenaire de Fashion-Insta).
- Dans 3 semaines : **COMEX décisif** → obtenir le feu vert pour un **POC IA**.

### Enjeux business (estimations Marketing)

- **+14 % de CA web** sur 24 mois (l'app renvoie vers le site pour les achats) → ~728 k€
- **+4 % de CA magasin** sur 24 mois (effet publicité) → ~208 k€
- Soit environ **936 k€ de gains cumulés sur 2 ans**
- Cible : **400 000 utilisateurs/an** à terme, dont quelques dizaines de milliers très actifs

> ⚠️ Seuls les pourcentages viennent du Marketing. Les montants en € sont **notre calcul** :
> 5,2 M€ × 14 % = 728 k€ et 5,2 M€ × 4 % = 208 k€, en interprétant « +X % sur 24 mois »
> comme un gain total sur la période (lecture conservatrice). Une lecture « +X % de CA
> annuel durable » donnerait presque le double sur 2 ans. Hypothèse à affiner au volet 4
> (modèle de montée en charge progressive).

### Données disponibles

Pour chaque référence : plusieurs images (portées ou non, plusieurs angles), description
sommaire, prix, tags de style. **Mais non centralisées** dans un seul SI — l'extraction des
chiffres ci-dessus a coûté 3 jours-homme de Data Engineer.

---

## 2. Besoins métiers exprimés (atelier d'Alicia)

1. **Compte nominatif** obligatoire pour utiliser l'outil.
2. **Recommandation basée sur la garde-robe** :
   - se prendre en photo, constituer et gérer une collection de photos ;
   - l'algorithme propose des vêtements correspondant aux goûts à partir des photos ;
   - affichage du vêtement proposé **sur la photo de l'utilisateur** ;
   - modification de la couleur / du style du vêtement recommandé.
3. **Recommandation basée sur les préférences et tendances** :
   - définir ses styles préférés ; référencer ses marques préférées ;
   - référencer blogs / sites / influenceurs de tendances ;
   - propositions à partir de ces préférences.
4. **Feedback** : l'utilisateur peut noter la pertinence des propositions.
5. **RGPD** : désinscription, modification/suppression des données, durée de conservation,
   **purge automatique** après un délai d'inactivité.

---

## 3. Le livrable : une présentation .pptx en 6 volets

### Volet 1 — Rappel du contexte métier (bref)

### Volet 2 — Cadrage du POC (Mission partie 1)
- Se concentrer sur la **brique cœur IA/ML** : la recommandation à partir de photos
  (sans elle, rien d'autre n'est faisable).
- Proposer **1 à 2 approches ML/IA** avec pour/contre : algorithme, données d'entrée,
  métrique d'évaluation, cible. Envisager les **LLMs capables de traiter des images**.
- **Critère de succès qui fait sens métier** (pas seulement technique).
- Durée courte mais réaliste (rassurer le COMEX tout en permettant d'expérimenter).
- Profils nécessaires — **pas uniquement techniques**.
- Utiliser les chiffres d'Alicia pour **réduire le périmètre** (ex. catégories phares).
- Chercher des **datasets publics** proches (Google Dataset Search — ex. DeepFashion…).

### Volet 3 — System Design end-to-end (Mission partie 2, étape 1)
- Toutes les briques techniques de la solution **en production**, de la photo utilisateur
  jusqu'à la donnée brute, avec description sommaire de chaque étape.
- Un **équivalent Azure** pour chaque brique.
- Explorer les modèles génératifs type **Stable Diffusion** (affichage du vêtement sur la
  photo / changement de couleur).
- Les briques purement software (compte, achat, frontend) sont considérées acquises.
- Penser **scalabilité** et hausse des coûts avec le trafic estimé.
- Slide complémentaire : **rôles & responsabilités par brique** (dev + maintenance).

**Équipe Data interne :**

| Profil | Effectif | Coût journalier |
|---|---|---|
| Data Scientist | 3 | 350 €/j |
| Data Engineer | 2 | 370 €/j |
| Tech Lead Data | 1 | 400 €/j |
| ML Ops Engineer | 1 | 360 €/j |

### Volet 4 — Timeline de livraison progressive (Mission partie 2, étape 2)
- Phases **POC → MVP → Run** (structure du template de timeline fourni par l'équipe Data Science).
- Durées, tâches et livrables clés par phase.
- **Taux de staffing par profil et par phase** (0–100 %, à justifier : pourquoi 100 % et pas 50 %).
- Instances **Copil / Coproj** régulières avec les experts métiers.
- Équilibrer les tâches : nouvelles fonctionnalités, briques MLOps, pérennisation.

### Volet 5 — Dimensionnement économique & ROI (Mission partie 2, étape 3)
- Coûts **RH** (depuis la timeline) + coûts **technos** (depuis le System Design).
- Distinguer coûts **one-shot** vs **récurrents** ; dans les récurrents, séparer
  **Compute** vs **Storage**.
- Hypothèses **conservatrices** (LLMs chers) ; possibilité best case / worst case.
- Inclure **maintenance long-terme** et **hausse du trafic**.
- **Graphique gains vs coûts cumulés** année après année → date de rentabilité.
- Périmètre : **Data & IA uniquement** (pas le développement de l'app mobile elle-même).
- Outils : pricing OpenAI (ou autre provider), calculateur de pricing Azure.

### Volet 6 — Politique de traitement des données personnelles (Mission partie 3)
- Slide 1 : **grands principes du RGPD** → traduction en **risques** dans le projet
  (photos personnelles, comptes nominatifs, préférences…).
- Slide 2 : **solutions de prévention** :
  - localiser l'**anonymisation** dans le System Design ;
  - garantir que les photos utilisateurs **n'entraînent pas de LLMs** (exigence du DPO) ;
  - alternative aux **APIs publiques** pour la Data Privacy ;
  - purge automatique, droit à l'effacement, durée de conservation.
- Le **DPO sera présent au COMEX**.

---

## 4. Points de vigilance (issus des consignes)

- Ne pas traiter tous les besoins métiers dans le POC — éviter le « **POC infini** ».
- Il n'est **pas attendu de coder** le POC, seulement de formaliser l'approche technique.
- Le critère de succès doit être **métier**.
- **Surestimer** plutôt que sous-estimer les coûts.
- Ne laisser de côté aucun besoin métier dans le System Design (dont les gains marketing).
- Ne pas se limiter à la partie ML/IA pure dans le System Design.

## 5. Soutenance & dépôt

- **15 min de présentation ± 5** (refus possible < 10 min ou > 20 min) :
  - contexte métier + cadrage POC : 5 min
  - System Design + timeline + économie : 9 min
  - données personnelles : 1 min
  - puis 10 min de discussion (challenge sur POC, System Design/scalabilité, timeline, RGPD)
  - et 5 min de débrief.
- Dépôt : zip `Titre_du_projet_nom_prenom`, fichier `Nom_Prenom_1_Support_mmaaaa`.

## 6. Sources d'information

- Les consignes de la mission (parties 1 à 3, livrables et soutenance) proviennent des pages du projet sur la plateforme OpenClassrooms.
- Le contexte métier s'appuie sur la synthèse d'Alicia : chiffres clés Fashion-Insta, besoins métiers issus de l'atelier, estimations marketing.
- Les profils Data internes et leurs coûts journaliers proviennent de l'intranet Fashion-Insta.
- Un template de slide timeline (POC / MVP / Run, Copil/Coproj) est fourni par l'équipe Data Science.
