# Hypothèses — coûts cloud du POC (< 1 000 €)

> Statut : **ordres de grandeur posés par nous**, non issus des documents du projet.
> À consolider au volet 4 avec le calculateur de pricing Azure et les grilles tarifaires
> LLM à jour. Hypothèses volontairement larges (arrondies au-dessus).

## Périmètre de calcul

POC de 6 semaines, 3 catégories de produits (275 références), ~100 cas de test,
deux approches évaluées (embeddings + LLM multimodal).

## Décomposition

| Poste | Hypothèse | Estimation |
|---|---|---|
| **Stockage** (Azure Blob) | 275 réf. × ~5 images + datasets publics ≈ 50–100 Go pendant 2 mois | ~5–20 € |
| **Compute approche A** (VM GPU) | Encodage catalogue + photos test + itérations : ~50–100 h de VM GPU entrée de gamme à 1–3 €/h | ~100–300 € |
| **Compute approche B** (LLM vision) | Dév. + évaluation : ~2 000–5 000 appels vision à quelques centimes/appel | ~50–200 € |
| **Divers** (registry, réseau, index vectoriel léger) | Services managés au minimum pendant le POC | ~50–100 € |
| **Marge de sécurité** | Itérations supplémentaires, essais de modèles | reste de l'enveloppe |

**Enveloppe retenue : < 1 000 €** — négligeable devant le coût RH du POC
(≈ 21 600 € pour les profils Data, ≈ 26 400 € tout compris).

## Ce que ce chiffre n'inclut pas

- Les coûts de production (à l'échelle de 400k utilisateurs/an) → volet 4.
- Tout coût de licence éventuel sur les datasets publics.
- Le développement de l'application mobile (hors périmètre Data & IA).
