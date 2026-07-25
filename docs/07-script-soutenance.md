# Script oral de la soutenance — slide par slide

> Texte à prononcer pour commenter le support
> [`livrables/Camara_Lamine_1_Support_072026.pptx`](../livrables/Camara_Lamine_1_Support_072026.pptx)
> (17 slides). Cible : **15 minutes** (consigne : 15 ± 5). Les durées par slide
> reprennent le déroulé minuté du [volet 6](06-soutenance.md).
>
> Conseils de répétition : lire à voix haute une fois chronomètre en main ; si le
> bloc central (slides 9–14) dépasse 8 min, dire la slide 10 directement sur le
> schéma de la 9 et alléger la slide 13 (le graphique de la 14 porte l'essentiel).

| Bloc | Slides | Temps cible |
|---|---|---|
| Contexte + cadrage du POC | 1–8 | ~5,5 min |
| Architecture + timeline + économie | 9–14 | ~8 min |
| Données personnelles | 15–16 | ~1 min |
| Conclusion | 17 | ~0,5 min |

---

## Slide 1 — Titre *(30 s)*

Bonjour. Je suis Lamine Camara, AI Engineer chez Fashion-Insta. Je viens vous
présenter le cadrage de notre projet d'application mobile de recommandation de
vêtements à partir de photos. Mon objectif en quinze minutes : vous donner tous les
éléments — faisabilité, architecture, planning, coûts et conformité — pour prendre
une décision unique et bornée : **le feu vert pour un POC**.

## Slide 2 — Déroulé *(30 s)*

Le déroulé suit la vie du projet. D'abord le contexte et les besoins métiers, puis
le cadrage du POC — c'est la décision que je vous demande aujourd'hui. Ensuite, pour
vous projeter : l'architecture cible en production, la timeline de livraison, le
dimensionnement économique jusqu'à la date de rentabilité, et enfin le traitement
des données personnelles — où je répondrai aux exigences de notre DPO.

## Slide 3 — Fashion-Insta & le projet *(1 min)*

Fashion-Insta réalise 10,4 millions d'euros de chiffre d'affaires, répartis à parts
égales entre nos onze magasins et notre site e-commerce, qui reçoit 950 000 visiteurs
uniques par an. Le projet : une application mobile où l'utilisateur se photographie
avec ses vêtements favoris et reçoit des recommandations d'articles de notre
catalogue, dans son style — avec, à terme, l'essayage virtuel : le vêtement
recommandé s'affiche directement sur sa photo, dans la couleur de son choix. Le
Marketing estime les gains à environ 936 000 euros sur vingt-quatre mois, pour une
cible de 400 000 utilisateurs par an. Le cloud est imposé : Microsoft Azure, notre
partenaire.

## Slide 4 — Les besoins métiers *(30 s)*

L'atelier métier a fait émerger cinq besoins : le compte nominatif, la
recommandation à partir de la garde-robe photographiée — affichée sur la photo —,
la recommandation par préférences et tendances, le feedback utilisateur, et la
gestion RGPD avec purge automatique. Tous seront couverts dans la cible. Mais une
seule brique conditionne tout le reste : **recommander à partir de photos**. Si elle
ne fonctionne pas, rien d'autre n'a de sens. C'est elle, et elle seule, que le POC
doit dérisquer.

## Slide 5 — Périmètre du POC *(45 s)*

La question que le POC doit trancher tient en une phrase : peut-on, à partir de
photos d'une personne, recommander des articles du catalogue jugés pertinents par
les métiers ? Pour y répondre vite, le périmètre est défini par nos propres
chiffres de vente : trois catégories phares — pantalons, chemises, vestes — qui concentrent
61 % du chiffre d'affaires avec seulement 275 références sur 875. Tout le reste —
essayage virtuel, préférences, compte, application mobile — est volontairement
reporté. Périmètre fermé, durée fixe de six semaines, critère de décision fixé à
l'avance : c'est notre garde-fou contre le POC sans fin.

## Slide 6 — Deux approches, un même jeu de test *(1 min)*

Nous testerons deux approches sur le même jeu de test. L'approche A, notre
favorite : des embeddings visuels avec Fashion-CLIP — chaque vêtement devient un
vecteur, et on recommande les articles du catalogue les plus proches. Pas
d'entraînement lourd, un coût faible et prévisible, et surtout : les photos restent
dans notre infrastructure. L'approche B, le challenger : un LLM multimodal via
Azure OpenAI, qui traduit la photo en profil de style croisé avec les tags du
catalogue. Très rapide à prototyper et capable d'expliquer ses recommandations,
mais plus coûteuse à l'échelle — et les photos partent vers une API externe, un
point de vigilance majeur pour le DPO. Un Data Scientist par approche, et un
arbitrage final sur trois axes : pertinence, coût unitaire, compatibilité RGPD.

## Slide 7 — Le critère de succès *(45 s)*

Comment jugerons-nous le succès ? D'abord, nous nous donnons un référentiel
d'évaluation : en début de POC, le panel métier annote une centaine de cas de test
avec nos cinq styles maison. Ensuite, le critère de go/no-go est volontairement formulé en
langage métier : **au moins sept recommandations sur dix dans le top 3 jugées
pertinentes par nos experts**. Vous pourrez juger le résultat sans connaître le
machine learning. Pour situer : un système aléatoire tournerait autour de 20 %.
En instrumentation technique : une précision au top 3 d'au moins 70 % et moins de
trois secondes de réponse — la viabilité d'une app mobile.

## Slide 8 — Déroulé, équipe et coût du POC *(45 s)*

Le déroulé : deux semaines pour centraliser les données catalogue et construire le
référentiel métier annoté, deux semaines de construction des deux pipelines en
parallèle, une semaine d'évaluation comparative, une semaine de restitution.
L'équipe n'est pas que technique : deux Data Scientists, un Data Engineer, notre
Tech Lead, un expert métier styliste, et moi-même au pilotage. Coût complet :
environ 27 000 euros, cloud compris. **27 000 euros pour dérisquer un pari à
936 000 euros** — un rapport de un à trente-cinq — avec une réponse chiffrée à un
mois et demi. C'est la décision que je vous demande aujourd'hui.

## Slide 9 — L'architecture end-to-end *(2 min)*

Projetons-nous maintenant en production. Lisez le schéma dans l'ordre des numéros,
de la photo de l'utilisateur jusqu'à la donnée brute. La photo entre par la
passerelle API, après authentification — le compte nominatif, avec le consentement
recueilli à l'inscription. Première brique de traitement : **l'anonymisation** —
floutage des visages et suppression des métadonnées dès l'ingestion, avant tout
traitement d'IA ; la recommandation n'a besoin que des vêtements. Ensuite la chaîne
de recommandation : segmentation des vêtements, encodage en vecteurs par
Fashion-CLIP, recherche des plus proches voisins dans l'index vectoriel Azure AI
Search, et le service de ranking qui croise similarité visuelle, préférences,
tendances et stock. L'essayage virtuel est traité en asynchrone : une file
d'attente, un endpoint GPU Stable Diffusion **auto-hébergé**, et un cache de rendus
pour ne jamais générer deux fois la même image. En dessous, tout ce qui alimente le
système : l'ingestion multi-SI du catalogue par Data Factory, le Data Lake, la base
produit, l'encodage batch à chaque nouvelle collection. Et le socle transverse :
registre de modèles, CI/CD, monitoring, et les fonctions de purge RGPD. Les briques
purement software — l'app, le tunnel d'achat — sont portées par l'équipe software ;
ce que vous voyez ici est le périmètre Data et IA, hébergé intégralement en région
Union européenne.

## Slide 10 — Les choix d'architecture *(1 min)*

Trois choix structurent cette architecture. Un : l'**auto-hébergement de tous les
modèles** — aucune photo ne sort de notre infrastructure ; c'est à la fois la
réponse au DPO et des coûts prévisibles, linéaires avec le trafic. Deux : le
génératif — le poste qui coûte — est contenu par construction : file d'attente qui
lisse les pics, cache de rendus, autoscaling jusqu'à zéro la nuit. Trois : le
dimensionnement est fait pour environ 1,6 million de sessions par an, calculé au
pic et non à la moyenne. Côté responsabilités : les Data Engineers portent la
donnée, les Data Scientists les modèles, le ML Ops la production, le Tech Lead la
cohérence. Chaque brique a son responsable de run — c'est ce qui évite le prototype
qui se dégrade en production.

## Slide 11 — Timeline POC → MVP → Run *(2 min)*

La livraison est progressive. Après le go, cinq mois de MVP : la chaîne de
recommandation en production réelle, le compte et le consentement, le feedback, le
catalogue étendu aux neuf catégories, et tout le socle MLOps. Jalon de sortie : une
**bêta fermée à M7**, cinq cents à mille volontaires en opt-in explicite. Un choix
assumé : la bêta ne contient pas l'essayage virtuel. Elle valide la pertinence sur
de vraies photos d'utilisateurs — ce qui règle au passage la licence recherche des
datasets publics utilisés au POC — pendant que nous construisons la brique
générative, la plus risquée et la plus coûteuse. Le **lancement public, à M10**,
attend l'application complète, essayage inclus : c'est lui qui déclenche l'horloge
des gains marketing sur vingt-quatre mois. Puis un second palier — préférences,
marques, tendances — et à M13, cent pour cent des besoins de l'atelier sont
couverts. Côté déploiement : du blue-green sur les modèles avec bascule et retour
arrière instantanés, un lancement canary sur l'app — cinq, vingt-cinq, puis cent
pour cent du trafic — et un feature flag sur l'essayage : on peut le dégrader ou le
couper sans redéploiement si les coûts GPU dérapent. Sous la frise, vous avez le
taux de staffing de chaque profil, phase par phase, et nos instances de pilotage —
je vous en donne la logique sur la slide suivante.

## Slide 12 — Staffing & gouvernance *(1 min)*

Le staffing est justifié taux par taux. Le Data Scientist principal est à 80 %,
jamais à 100 % : on garde de la marge pour les revues et les aléas. Le ML Ops
Engineer monte à 90 % au MVP : c'est lui qui construit tout le socle de production.
Et le troisième Data Scientist est volontairement à zéro : c'est un renfort
mobilisable sans recrutement si un palier dérape. La gouvernance : un Coproj hebdomadaire, un
Copil mensuel où le DPO siège systématiquement dès le MVP, et quatre jalons de
décision — le go/no-go du POC, la bêta, le lancement public, la fin du palier 2.
En coûts RH : 26 000 euros pour le POC, 163 000 pour le MVP, 244 000 pour la
première année de run.

## Slide 13 — Structure de coûts *(1 min)*

L'économie du projet, sur le périmètre Data et IA uniquement. Construire : environ
202 000 euros en one-shot. Faire tourner : environ 290 000 euros par an en régime de
croisière — dont 210 000 de ressources humaines internes et 80 000 de cloud à pleine
charge. Dans la facture cloud, le sujet n'est pas le stockage — huit pour cent —
mais le calcul : quatre-vingt-douze pour cent, tiré d'abord par la génération
d'images, environ un tiers du poste. C'est précisément ce que l'architecture
contient : le cache, la file d'attente, le feature flag. Toutes les hypothèses sont
conservatrices — arrondis hauts, marge doublée sur le GPU — conformément à la règle
que nous nous sommes fixée : surestimer plutôt que sous-estimer.

## Slide 14 — Rentabilité *(1 min)*

Ce graphique croise gains et coûts cumulés, année après année. Avec une lecture
volontairement basse des estimations marketing, le point d'équilibre est atteint
**vers M31**, un peu plus de deux ans et demi après le go ; à la fin de l'année
trois, le projet a dégagé environ 157 000 euros nets, et l'écart se creuse ensuite —
52 000 euros de gains mensuels contre 24 000 de coûts. En best case, la rentabilité
remonte vers M24 ; en worst case — gains moins trente pour cent et coûts plus vingt
pour cent — elle glisse vers M40, mais le projet reste rentable dans tous les
scénarios. Le vrai risque n'est pas le scénario défavorable : c'est de décider
tard. Le POC répond à un mois et demi.

## Slide 15 — RGPD : les risques *(30 s)*

Les données personnelles, maintenant. La slide part des grands principes du RGPD —
licéité et consentement, minimisation, conservation limitée, droits des personnes,
sécurité, transferts, privacy by design — et traduit chacun en risque concret pour
ce projet. Et pas seulement sur les photos : notre registre couvre aussi les rendus
d'essayage, qui sont eux aussi des images de la personne, l'identité, les
préférences, le feedback et les logs. Trois risques dominent : une fuite de photos
personnelles serait le pire scénario du projet ; les métadonnées EXIF embarquent la
géolocalisation du domicile — une donnée inutile à la recommandation ; et la ligne
rouge du DPO : des photos envoyées à une API publique, avec le risque qu'elles
entraînent les modèles d'un tiers.

## Slide 16 — RGPD : les solutions *(30 s)*

Chaque risque a sa réponse, localisée dans l'architecture : floutage des visages et
suppression des EXIF dès l'ingestion ; inférence seule — aucune donnée utilisateur
n'entraîne de modèle, la politique est écrite et les entraînements sont tracés ;
l'alternative aux APIs publiques, c'est l'auto-hébergement lui-même ; purge
automatique à vingt-quatre mois d'inactivité, droits en self-service, effacement
propagé sous trente jours et testé en recette. L'analyse d'impact est planifiée au
MVP, avec le DPO. En un mot : **l'architecture choisie est la garantie RGPD** —
privacy by design au sens propre.

## Slide 17 — Conclusion *(30 s)*

Je récapitule la demande, unique et bornée : un go pour un POC de six semaines,
environ 27 000 euros, avec une réponse chiffrée à un mois et demi sur un critère
métier fixé à l'avance — pour dérisquer un projet estimé à 936 000 euros de gains
sur vingt-quatre mois, et rentable vers M31. Merci de votre attention — je suis à
votre disposition pour la discussion.

---

*Pour les objections probables pendant les 10 minutes de discussion, voir le
[volet 6, section 2](06-soutenance.md#2-objections-probables--réponses-10-min-de-discussion).*
