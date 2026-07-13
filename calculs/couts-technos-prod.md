# Hypothèses — coûts technos de production (Azure)

> Statut : **ordres de grandeur posés par nous** à partir des grilles publiques Azure
> (calculateur de pricing), volontairement **conservateurs** (arrondis au-dessus,
> marges incluses). À l'échelle : trafic cible du volet 2 = **1,6 M sessions/an**
> (~5 M inférences légères, ~5 M générations d'images par an), atteint à M22
> après une montée en charge de 12 mois post-lancement (M10).

## 1. Coûts récurrents à pleine charge — COMPUTE

| Poste (brique du System Design) | Hypothèse de calcul | €/an |
|---|---|---|
| **Génération d'images** (essayage virtuel, GPU) | 5 M rendus/an ÷ ~600 rendus/h/GPU ≈ 8 300 h GPU × ~1,50 €/h (A10), **× 2 de marge** (pics, instances chaudes, itérations) | **25 000 €** |
| Segmentation + embeddings | 2 endpoints toujours chauds (latence) + autoscale : ~2 × 8 760 h × ~0,60 €/h (T4/CPU) | 11 000 € |
| Service de ranking (App Service/AKS) | 2-3 nœuds standard, ~500 €/mois | 6 000 € |
| Azure AI Search (index vectoriel) | Tier S1, ~250 €/mois (index de 875 réf. : minuscule, on paie la charge de requêtes) | 3 000 € |
| Cosmos DB (profils, préférences) | ~400 €/mois (400k profils, lectures dominantes) | 5 000 € |
| Azure SQL (catalogue) | ~150 €/mois | 2 000 € |
| API Management | Tier Standard, ~600 €/mois | 7 000 € |
| Service Bus + Event Hubs + Functions (file, feedback, purge) | ~200 €/mois | 2 500 € |
| Monitoring (App Insights, Log Analytics) | ~300 €/mois | 3 500 € |
| Entra External ID | Gratuit < 50k MAU, marge au-delà | 2 000 € |
| **Sous-total Compute** | | **≈ 67 000 €** |

## 2. Coûts récurrents à pleine charge — STORAGE

| Poste | Hypothèse de calcul | €/an |
|---|---|---|
| Photos utilisateurs (Blob, région UE) | 400k users × ~10 photos × 3 Mo ≈ 12 To, tier Hot ~18 €/To/mois — **contenu par la purge RGPD d'inactivité** | 3 000 € |
| Cache de rendus générés | ~1 To conservé (rendus récents) | 300 € |
| Data Lake (brut : feedback, logs, catalogue images) | ~5 To | 1 500 € |
| Redondance / sauvegardes | ×1,3 sur l'ensemble | 1 200 € |
| **Sous-total Storage** | | **≈ 6 000 €** |

## 3. Synthèse récurrente

**≈ 73 k€/an à pleine charge, arrondi à 80 k€/an** (marge conservatrice supplémentaire).

- Lecture clé : **Compute ≈ 92 % de la facture, Storage ≈ 8 %** — et dans le Compute,
  la génération d'images pèse à elle seule ~1/3. C'est bien le poste identifié au
  volet 2 (d'où cache, file d'attente, scale-to-zero).
- Le coût suit le trafic : en montée en charge, on paie ~proportionnellement
  (autoscaling) → modélisé à 15 % (M10) → 100 % (M22) dans le volet 4.
- Pourquoi pas de coût LLM externe ? L'architecture retenue (volet 2) auto-héberge
  les modèles : pas de facturation à l'appel type Azure OpenAI en production
  (l'approche B du POC, si retenue en option explicabilité, ajouterait un poste
  à l'usage — chiffrable séparément).

## 4. Coûts one-shot technos

| Poste | Hypothèse | € |
|---|---|---|
| Cloud POC | Enveloppe volet 1 | < 1 000 € |
| Cloud de développement (MVP + Run palier 1, M2 → M10) | Environnements dev/staging, expérimentations GPU : ~1 200 €/mois × 8 mois | ≈ 10 000 € |
| Tests de charge avant lancement | Campagne ponctuelle au trafic cible | ≈ 2 000 € |
| **Total one-shot technos** | | **≈ 13 000 €** |

## 5. Ce que ces chiffres n'incluent pas

- Le développement et le run de l'app mobile elle-même (hors périmètre Data & IA).
- Les licences éventuelles d'outils tiers (BI, design).
- L'option « approche B en production » (explicabilité par LLM) — décision post-POC.
