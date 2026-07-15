# Volet 6 — Support, soutenance & dépôt

> Le support est généré par [`livrables/build_support.py`](../livrables/build_support.py)
> (template visuel des projets 7/8 : marine/ambre, Calibri) à partir des documents
> validés `docs/01` à `05`. Pour le régénérer après une retouche :
> `python3 livrables/build_support.py`. Chaque slide embarque une note de
> présentation (mode présentateur) avec son minutage.

---

## 1. Déroulé minuté (cible 15 min ± 5)

| Bloc (consigne) | Slides | Temps |
|---|---|---|
| Contexte métier + cadrage du POC (5 min) | 1 Titre · 2 Déroulé · 3 Contexte · 4 Besoins · 5 Périmètre POC · 6 Approches · 7 Critères · 8 Plan & coût POC | ~5,5 min |
| System Design + timeline + économie (9 min) | 9 Schéma · 10 Choix d'archi · 11 Phases · 12 Staffing · 13 Coûts · 14 ROI | ~8 min |
| Données personnelles (1 min) | 15 Risques · 16 Solutions | ~1 min |
| Conclusion — la décision demandée | 17 Go pour le POC ? | ~0,5 min |

Repère de répétition : si le bloc central dépasse 8 min, couper d'abord dans la
slide 10 (les choix d'archi peuvent se dire sur le schéma) puis dans la slide 13
(le graphique de la 14 porte l'essentiel).

## 2. Objections probables & réponses (10 min de discussion)

### Sur le POC (COMEX / évaluateur)

- **« Pourquoi 6 semaines et pas 3 ? »** — On teste *deux* approches sur le même jeu
  de test, et la centralisation des données est une inconnue réelle (précédent : 3 j-h
  pour une simple extraction de chiffres). 3 semaines = une seule approche, sans
  centralisation : on déciderait sur une opinion.
- **« Pourquoi tester deux approches, ce n'est pas du luxe ? »** — Le surcoût est
  ~5 k€ (un 2ᵉ DS à 50 %) ; il achète une décision robuste sur les trois axes qui
  fâchent ensuite : pertinence, coût unitaire à 400 k users, RGPD.
- **« Votre critère 7/10, pourquoi pas 9/10 ? »** — 70 % au top-3 contre ~20 % pour
  le hasard : le signal est déjà massif ; 9/10 est un objectif de *produit mûr*
  nourri par le feedback, pas un critère de faisabilité.
- **« Que se passe-t-il si le POC échoue ? »** — C'est un résultat, pas un échec :
  on aura dépensé 27 k€ pour éviter d'en engager 400 k€ — et le verdict tombe à M1,5.
- **« Les datasets publics ressemblent-ils à nos utilisateurs ? »** — Risque identifié :
  complément par photos de volontaires internes, et la bêta (M7) revalide sur photos
  réelles opt-in avant tout lancement.

### Sur le System Design / la scalabilité (CDO)

- **« Pourquoi pas Azure OpenAI partout, c'est plus simple ? »** — Coût à l'appel
  imprévisible à l'échelle et photos chez un tiers ; l'auto-hébergement rend le coût
  linéaire et la conformité native. L'option LLM reste ouverte pour l'explicabilité.
- **« Le GPU génératif va exploser au premier pic ? »** — Non : file d'attente
  (l'utilisateur voit « génération en cours »), cache de rendus, autoscaling 0→N,
  et un feature flag pour dégrader/couper sans redéploiement.
- **« 400 k utilisateurs, l'index tiendra ? »** — L'index ne contient que les
  875 références (minuscule) ; la charge vient des requêtes, absorbée par le tier
  Azure AI Search. Le vrai poste de charge est la génération, traitée ci-dessus.
- **« Pourquoi Fashion-CLIP plutôt qu'un modèle maison ? »** — Zero-shot d'abord :
  time-to-value ; le fine-tuning sur nos images *catalogue* (jamais utilisateurs)
  est l'amélioration continue de la croisière.

### Sur la timeline / les coûts

- **« Pourquoi lancer publiquement à M10 seulement ? »** — Le lancement déclenche la
  promesse marketing : il attend l'app complète (essayage inclus). La bêta M7 valide
  la valeur avant, à petit risque.
- **« 290 k€/an de récurrent, c'est beaucoup. »** — Dont 210 k€ de RH déjà internes ;
  le cloud (80 k€) est à pleine charge, au prorata du trafic avant. En face : ~52 k€
  de gains/mois en rythme de croisière.
- **« Et si le marketing s'est trompé sur les +14 % ? »** — Worst case chiffré :
  gains −30 % et coûts +20 % → rentabilité repoussée vers M40, mais toujours
  atteinte. Et le coût par reco est monitoré dès le MVP : on voit venir.

### Sur le RGPD (DPO)

- **« Qui me garantit qu'aucune photo n'entraîne un modèle ? »** — Architecture en
  inférence seule, politique écrite, et le registre Azure ML trace ce qui entre dans
  chaque entraînement — auditable, pas déclaratif.
- **« Et les images générées ? »** — Traitées comme des photos de la personne :
  mêmes droits, même purge, même effacement propagé.
- **« L'AIPD ? »** — Planifiée pendant le MVP, avec vous : photos à grande échelle
  + techno innovante = critères CNIL réunis, on ne lance pas sans.

## 3. Checklist dépôt & répétition

- [x] Support monté dans l'ordre des 6 volets — `livrables/Camara_Lamine_1_Support_072026.pptx`
- [x] Timing structuré 5' + 9' + 1' (notes de présentateur par slide)
- [x] Objections anticipées (section 2)
- [ ] **Répéter** : 2 passages chrono (cible 15 min ± 5, refus < 10 ou > 20)
- [ ] **Fiche d'autoévaluation** OpenClassrooms à compléter (manuel)
- [ ] **Vérifier le mois** dans le nom du fichier (`mmaaaa` = mois de la soutenance —
  actuellement `072026`, renommer si la soutenance glisse)
- [ ] **Zipper** : dossier `Cadrage_projet_IA_Camara_Lamine` contenant le .pptx —
  `cd livrables && mkdir -p Cadrage_projet_IA_Camara_Lamine && cp Camara_Lamine_1_Support_072026.pptx Cadrage_projet_IA_Camara_Lamine/ && zip -r Cadrage_projet_IA_Camara_Lamine.zip Cadrage_projet_IA_Camara_Lamine`

## 4. Rappels pour le jour J

- La demande finale est **unique et bornée** : un go pour le POC (27 k€, 6 semaines) —
  pas un engagement sur les 890 k€ du programme complet.
- Chaque chiffre du support a sa source dans `docs/` ou `calculs/` — en cas de
  question pointue, les documents de travail sont l'aide-mémoire.
- Le graphique ROI et le tableau annuel sortent de `calculs/roi_model.py` : refaire
  tourner le script si une hypothèse change la veille.
