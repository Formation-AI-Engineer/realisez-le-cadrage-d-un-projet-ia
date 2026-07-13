# Volet 5 — Politique de traitement des données personnelles

> Objectif : deux slides — (1) les grands principes du RGPD traduits en **risques
> concrets** du projet, (2) les **solutions de prévention**, chacune localisée dans le
> System Design (volet 2). Le **DPO sera présent au COMEX** : ce volet est écrit pour
> répondre à ses exigences, pas seulement pour cocher la conformité.

---

## 0. Ce que le projet traite comme données personnelles (registre)

La consigne le rappelle : **pas que les photos**. Recensement complet :

| Donnée | Où (System Design) | Sensibilité |
|---|---|---|
| Identité du compte nominatif (nom, e-mail) | Entra External ID | Standard |
| **Photos de la personne** (garde-robe portée) + métadonnées (EXIF : date, **géolocalisation**) | Blob Storage photos | **Élevée** — image de la personne, chez elle |
| Rendus générés (essayage virtuel = photo de la personne + vêtement) | Cache de rendus | **Élevée** — c'est aussi une photo de la personne |
| Préférences : styles, marques, blogs/influenceurs suivis | Cosmos DB | Moyenne — révèle goûts et habitudes |
| Avis / feedback sur les recommandations | Event Hubs → Data Lake | Moyenne |
| Traces techniques (logs, device, horodatages) | Monitoring / Data Lake | Standard |

## 1. Slide 1 — Principes du RGPD → risques concrets du projet

| Principe RGPD | Risque concret chez Fashion-Insta |
|---|---|
| **Licéité & consentement** — base légale claire, consentement libre et éclairé | Consentement flou à l'inscription : photos utilisées au-delà de la finalité annoncée (marketing, entraînement de modèles) → traitement illicite |
| **Finalité & minimisation** — ne collecter que le nécessaire | Les EXIF embarquent la **géolocalisation du domicile** ; on stocke des données qui ne servent pas à la recommandation |
| **Durée de conservation limitée** | 400k comptes qui s'accumulent : photos conservées indéfiniment = non-conformité **et** facture stockage qui enfle (volet 4) |
| **Droits des personnes** (accès, rectification, effacement, portabilité, opposition) | Droits non outillés → réponse manuelle impossible à 400k utilisateurs, délai légal de 30 jours intenable |
| **Sécurité & confidentialité** | Fuite d'une base de **photos personnelles** : le pire scénario du projet — sanction CNIL (jusqu'à 4 % du CA) et surtout destruction de la confiance dans la marque |
| **Transferts & sous-traitants** | Photos envoyées à une **API publique** (LLM vision, génération d'images) : perte de contrôle, transfert hors UE possible, **risque d'utilisation pour l'entraînement des modèles du fournisseur** — la ligne rouge du DPO |
| **Protection dès la conception** (privacy by design) | Traiter le RGPD « après le MVP » = re-architecture coûteuse et lancement public bloqué |

Deux risques spécifiques à l'IA, à nommer explicitement devant le DPO :
1. **Entraînement** : que des photos d'utilisateurs finissent dans les poids d'un
   modèle (le nôtre ou celui d'un fournisseur) — irréversible.
2. **Génération** : l'essayage virtuel produit de **nouvelles** images de la personne,
   qui héritent du même régime de protection que les photos sources.

## 2. Slide 2 — Solutions de prévention, localisées dans le System Design

| Exigence | Solution | Où dans le System Design (volet 2) |
|---|---|---|
| **Anonymisation** | **Floutage des visages + suppression des EXIF dès l'ingestion**, avant tout traitement ML (la reco n'a besoin que des vêtements) ; pseudonymisation des identifiants dans le Data Lake et le feedback | Azure Function d'anonymisation, en tête de la chaîne visuelle (§3.2) |
| **Aucun entraînement sur les données utilisateurs** (exigence DPO) | Modèles utilisés en **inférence seule** : CLIP zero-shot, Stable Diffusion pré-entraîné — aucun pipeline de fine-tuning branché sur les photos ; politique écrite et opposable ; tout futur fine-tuning se ferait sur les **images catalogue uniquement** (propriété de l'entreprise) | Registre de modèles + pipelines Azure ML (§3.7) — le monitoring trace ce qui entre dans chaque entraînement |
| **Alternative aux APIs publiques** | **Auto-hébergement de tous les modèles** sur nos endpoints Azure ML en réseau privé : aucune photo ne sort de notre infrastructure. Si l'option « LLM explicabilité » (approche B du POC) était un jour retenue : Azure OpenAI **uniquement** — hébergement UE, engagement contractuel de non-utilisation pour l'entraînement, à contractualiser avec le DPO | Endpoints managés + VNet/Private Endpoints (§3.1–3.3) |
| **Purge automatique après inactivité** (besoin métier n°5) | Compte inactif : rappel à 22 mois, **purge complète à 24 mois** (photos, rendus, préférences, feedback nominatif) ; politiques de cycle de vie sur le stockage ; durée = paramètre validé avec le DPO — et levier économique (volet 4) | Azure Functions planifiées + lifecycle Blob (§3.7) |
| **Désinscription, modification, suppression, portabilité** | **Self-service dans l'app** : désinscription immédiate, suppression de compte = effacement propagé (photos, rendus, index, profils) sous 30 jours, export des données ; suppression d'une photo = retrait immédiat de l'index vectoriel | API + workflows sur toutes les bases (§3.2, 3.4, 3.5) |
| **Consentement** | Opt-in explicite et **par finalité** à l'inscription (reco photo / préférences / communication) ; consentement spécifique pour les bêta-testeurs dont les photos remplacent les datasets publics (volets 1 et 3) | Entra External ID (§3.1) |
| **Sécurité** | Chiffrement au repos et en transit, secrets en Key Vault, endpoints privés, RBAC au moindre privilège, **hébergement 100 % région UE** (Azure France Central / West Europe) | Socle sécurité (§3.1) |

### Gouvernance : les actions qui accompagnent l'architecture

- **AIPD (analyse d'impact)** avant le MVP : photos de personnes à grande échelle +
  technologie innovante = critères CNIL réunis, l'AIPD est requise — elle est
  planifiée dans la phase MVP, pilotée avec le DPO.
- **DPO au Copil mensuel dès le MVP** (déjà acté au volet 3) — pas de conformité
  « en fin de projet ».
- **Registre des traitements** mis à jour à chaque nouvelle brique ; clauses de
  sous-traitance (DPA Microsoft) vérifiées.
- **Test du droit à l'effacement en recette MVP** : on prouve, démonstration à
  l'appui, qu'une suppression de compte efface photos, rendus, embeddings et profils.

## 3. L'argument de synthèse pour le COMEX

La conformité n'est pas une contrainte ajoutée : **l'architecture retenue au volet 2
est nativement la réponse au RGPD**. L'auto-hébergement des modèles — choisi aussi
pour la maîtrise des coûts — garantit qu'aucune photo ne sort de l'infrastructure et
qu'aucune n'entraîne de modèle tiers ; la purge d'inactivité — obligation légale —
borne la facture stockage. Privacy by design, au sens propre.

## 4. Mini-contrôle (points de vigilance de la consigne)

- [x] Grands principes du RGPD rappelés et traduits en risques **concrets** du projet
- [x] Toutes les données personnelles recensées (photos, rendus générés, compte, préférences, feedback, logs — pas que l'image)
- [x] Anonymisation **localisée** dans le System Design (Function de floutage à l'ingestion, §3.2 du volet 2)
- [x] Garantie « les données utilisateurs n'entraînent pas de LLMs » : inférence seule, politique écrite, traçabilité des entraînements
- [x] Alternative aux APIs publiques : auto-hébergement (et cadre strict Azure OpenAI si option B)
- [x] Désinscription, modification/suppression, durée de conservation, purge automatique : couverts et outillés
- [x] Chaque risque de la slide 1 a une solution en face sur la slide 2
