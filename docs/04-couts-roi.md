# Volet 4 — Dimensionnement économique & ROI

> Objectif : croiser les coûts **RH** (volet 3) et **technos** (System Design, chiffré
> dans [`calculs/couts-technos-prod.md`](../calculs/couts-technos-prod.md)) avec les
> **gains marketing**, année après année, jusqu'à la **date de rentabilité**.
> Périmètre : **Data & IA uniquement** (le développement de l'app mobile est porté
> par l'équipe software, hors périmètre).
> Toutes les hypothèses sont **conservatrices** ; un best case et un worst case encadrent
> le scénario de base.

---

## 1. Structure des coûts : one-shot vs récurrents

### One-shot (construire)

| Poste | Source | Montant |
|---|---|---|
| RH — POC (6 sem.) | Volet 1/3 | 26 400 € |
| RH — MVP (5 mois) | Volet 3 | 163 000 € |
| RH — Run an 1, part construction (paliers 1 et 2 : essayage, préférences) | Volet 3 (dans les 244 k€ de l'an 1) | incluse ci-dessous |
| Technos — cloud POC + dev + tests de charge | `calculs/couts-technos-prod.md` §4 | ≈ 13 000 € |
| **Total one-shot (hors an 1 de run)** | | **≈ 202 k€** |

### Récurrents (faire tourner)

| Poste | Détail | Montant annuel |
|---|---|---|
| RH — maintenance & évolution (croisière, à partir de M19) | ~170 k€ profils Data + ~40 k€ expert métier & chef de projet (hypothèses volet 1) | ≈ 210 k€/an |
| Technos — **Compute** | Génération d'images (~1/3 du poste), inférence, ranking, index, bases, API | ≈ 67 k€/an à pleine charge |
| Technos — **Storage** | Photos utilisateurs, data lake, cache de rendus | ≈ 6 k€/an à pleine charge |
| **Total récurrent en croisière** | (cloud arrondi à 80 k€/an, marge incluse) | **≈ 290 k€/an** |

Deux lectures importantes pour le COMEX :

1. **Compute ≈ 92 % / Storage ≈ 8 %** de la facture cloud : le stockage n'est pas le
   sujet ; le sujet est l'inférence, et d'abord la génération d'images — que
   l'architecture contient par le cache, la file d'attente et le scale-to-zero (volet 2).
2. La **purge RGPD** (volet 5) n'est pas qu'une obligation : elle borne la croissance
   du stockage photos.

L'an 1 de run (M7 → M19, 244 k€ RH) est un **mixte** construction/maintenance :
les paliers 1 et 2 (essayage virtuel, préférences) sont de la construction, le reste
du run. Le modèle année par année ci-dessous l'intègre tel quel, sans double compte.

## 2. Montée en charge : coûts et gains dans le temps

### Hypothèses du modèle (traçables)

- **Lancement public à M10** (volet 3) ; montée en charge **linéaire sur 12 mois**
  (M10 → M22) jusqu'au trafic cible, cloud facturé au prorata du trafic (autoscaling).
- **Gains** : lecture **conservatrice** des estimations marketing (comme au volet 1) —
  **936 k€ au total sur les 24 mois** suivant le lancement (728 k€ web + 208 k€ magasin),
  distribués selon la même montée en charge : rythme plein ≈ **52 k€/mois** atteint à
  M22 (calibré pour que le cumul M10→M34 = 936 k€).
- RH : POC puis MVP puis run an 1 (244 k€) puis croisière (210 k€/an) — volet 3.

### Année par année (années projet, depuis le go COMEX à M0)

| Année | Coûts RH | Coûts cloud | **Coûts cumulés** | Gains de l'année | **Gains cumulés** | Solde cumulé |
|---|---|---|---|---|---|---|
| **A1** (M0–M12) | 291 k€ | 16 k€ | **307 k€** | 9 k€ | **9 k€** | −298 k€ |
| **A2** (M12–M24) | 230 k€ | 56 k€ | **593 k€** | 407 k€ | **416 k€** | −177 k€ |
| **A3** (M24–M36) | 210 k€ | 80 k€ | **883 k€** | 624 k€ | **1 040 k€** | **+157 k€** |

> ### 💰 Rentabilité : le point d'équilibre est atteint vers **M31**, soit **un peu plus de 2 ans et demi après le go** — courant d'année 3.
>
> À fin d'année 3, le projet a dégagé **≈ +157 k€ nets**, et le rythme de croisière
> (gains ~52 k€/mois vs coûts ~24 k€/mois) creuse l'écart positif ensuite.

Tous les chiffres de ce tableau sortent du modèle exécutable
[`calculs/roi_model.py`](../calculs/roi_model.py) (intégration mensuelle des
hypothèses ci-dessus — le script imprime le tableau et vérifie que le cumul des
gains à M34 retombe exactement sur les 936 k€). Graphique gains vs coûts cumulés :
[`assets/graphique-rentabilite.png`](../assets/graphique-rentabilite.png).

## 3. Best case / worst case

| Scénario | Hypothèses | Point d'équilibre |
|---|---|---|
| **Base (retenu)** | Gains « +X % = total sur 24 mois » (lecture basse) ; coûts avec marges | **≈ M31** |
| **Best case** | Lecture « +X % de CA annuel durable » (≈ ×1,8 sur les gains, cf. volet 1) ; coûts tenus | ≈ M24–M26 |
| **Worst case** | Gains −30 % (adoption plus lente) **et** coûts +20 % (dépassements RH/cloud) | ≈ M40 (courant année 4) |

Même au worst case, le projet reste rentable — plus tard. Le vrai risque n'est pas
le scénario défavorable mais le **no-go tardif** : c'est précisément ce que le POC à
~27 k€ (volet 1) permet d'éviter en décidant à M1,5 au lieu de M12.

## 4. Leviers de pilotage économique

1. **Coût unitaire par recommandation et par rendu généré** suivis dès le MVP
   (monitoring volet 2) — c'est l'indicateur d'alerte avant tout dérapage de facture.
2. **Feature flag sur l'essayage virtuel** (volet 3) : le poste cloud n°1 peut être
   dégradé (qualité standard) ou coupé sans redéploiement.
3. **Purge RGPD** : borne le stockage ; durée de rétention = paramètre économique
   autant que réglementaire.
4. **DS #3 non staffé** (volet 3) : marge de renfort sans recrutement si un palier dérape.

## 5. Mini-contrôle (points de vigilance de la consigne)

- [x] Coûts RH par phase issus de la timeline (volet 3, consommés tels quels)
- [x] Coûts technos issus du System Design, pricing Azure (détail dans `calculs/`)
- [x] One-shot vs récurrents séparés ; récurrents ventilés **Compute vs Storage**
- [x] Maintenance long-terme (croisière 210 k€/an) et hausse du trafic (prorata autoscaling) intégrées
- [x] Hypothèses conservatrices + best case / worst case
- [x] Gains cumulés vs coûts cumulés année après année → **date de rentabilité ≈ M31**
- [x] Graphique de rentabilité (→ `assets/graphique-rentabilite.png`)
- [x] Périmètre Data & IA uniquement (app mobile exclue)
