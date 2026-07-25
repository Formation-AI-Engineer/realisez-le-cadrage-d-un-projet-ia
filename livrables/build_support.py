"""Génère le support de soutenance du Projet 9 (livrables/Camara_Lamine_1_Support_072026.pptx).

Reprend le template visuel des soutenances P7/P8 :
marine #0F2F52, ambre #F59E0B, Calibri, barre latérale ambre, kicker de section,
carte grise de chiffres à droite, footer marine paginé, slides titre/fin sur fond marine.

Le contenu vient des documents validés docs/01..05 (méthode « fond avant forme »).
Usage : python3 livrables/build_support.py  (depuis la racine du dépôt)
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

NAVY = RGBColor(0x0F, 0x2F, 0x52)
AMBER = RGBColor(0xF5, 0x9E, 0x0B)
INK = RGBColor(0x1F, 0x29, 0x37)
GREY = RGBColor(0xF3, 0xF4, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"

OUT = "livrables/Camara_Lamine_1_Support_072026.pptx"
FOOTER = "Projet 9 — Cadrage IA Fashion-Insta  •  Lamine CAMARA"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def rect(slide, x, y, w, h, color, rounded=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def text(slide, x, y, w, h, paras, align=PP_ALIGN.LEFT, space_after=4):
    """paras : liste de paragraphes ; chaque paragraphe = liste de runs
    (texte, taille, gras, couleur)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        for (t, size, bold, color) in runs:
            r = p.add_run()
            r.text = t
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
    return tb


def bullets(slide, x, y, w, h, items, size=15, space_after=8):
    paras = [[("▸  ", size, True, AMBER), (t, size, False, INK)] for t in items]
    return text(slide, x, y, w, h, paras, space_after=space_after)


def stat_rows(slide, x, y, pairs, num_w=2.0, lab_w=3.0, step=0.85):
    for i, (num, lab) in enumerate(pairs):
        text(slide, x, y + i * step, num_w, 0.55, [[(num, 26, True, AMBER)]])
        text(slide, x + num_w - 0.1, y + i * step + 0.10, lab_w, 0.60,
             [[(lab, 12.5, False, INK)]])


def notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt


PAGES = []  # (slide, dark) pour numéroter à la fin


def content_slide(kicker, title, note=""):
    s = prs.slides.add_slide(BLANK)
    rect(s, 0, 0, 0.30, 7.5, AMBER)
    text(s, 0.70, 0.55, 12.0, 0.30, [[(kicker, 11, True, AMBER)]])
    text(s, 0.70, 0.90, 12.0, 0.70, [[(title, 32, True, NAVY)]])
    rect(s, 0.70, 1.70, 1.20, 0.04, AMBER)
    rect(s, 0, 7.15, 13.333, 0.35, NAVY)
    text(s, 0.40, 7.17, 9.0, 0.30, [[(FOOTER, 10, False, WHITE)]])
    if note:
        notes(s, note)
    PAGES.append(s)
    return s


def section_label(slide, x, y, label, w=5.8):
    text(slide, x, y, w, 0.40, [[(label, 16, True, NAVY)]])


# ============================================================ 1. TITRE
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0, 6.70, 13.333, 0.15, AMBER)
text(s, 0.80, 1.20, 11.5, 0.40,
     [[("PROJET 9  •  FORMATION AI ENGINEER  •  CADRAGE D'UN PROJET IA", 14, True, AMBER)]])
text(s, 0.80, 1.90, 11.7, 2.20,
     [[("Recommander la mode", 52, True, WHITE)], [("à partir d'une photo", 52, True, WHITE)]])
text(s, 0.80, 4.40, 11.0, 0.60,
     [[("Fashion-Insta — cadrage du projet d'application mobile de recommandation", 24, False, WHITE)]])
text(s, 0.80, 5.00, 11.5, 0.40,
     [[("POC  •  Architecture  •  Timeline  •  Coûts & ROI  •  Données personnelles", 16, False, AMBER)]])
text(s, 0.80, 6.00, 11.0, 1.00,
     [[("Lamine CAMARA", 14, False, WHITE)], [("Soutenance — 2026", 14, False, WHITE)]])
notes(s, "30 s — Qui je suis, l'objet : obtenir le feu vert du COMEX pour un POC IA.")
PAGES.append(s)

# ============================================================ 2. DÉROULÉ
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 0.30, 7.5, AMBER)
text(s, 0.70, 0.55, 12.0, 0.70, [[("Déroulé de la présentation", 32, True, NAVY)]])
rect(s, 0.70, 1.70, 1.20, 0.04, AMBER)
agenda = [
    ("01", "Contexte & besoins métiers"),
    ("02", "Cadrage du POC"),
    ("03", "Architecture cible (production)"),
    ("04", "Timeline de livraison : POC → MVP → Run"),
    ("05", "Dimensionnement économique & ROI"),
    ("06", "Données personnelles — RGPD"),
]
for i, (num, lab) in enumerate(agenda):
    y = 2.15 + i * 0.75
    text(s, 0.90, y, 0.80, 0.50, [[(num, 24, True, AMBER)]])
    text(s, 2.00, y + 0.05, 10.5, 0.50, [[(lab, 20, False, INK)]])
rect(s, 0, 7.15, 13.333, 0.35, NAVY)
text(s, 0.40, 7.17, 9.0, 0.30, [[(FOOTER, 10, False, WHITE)]])
notes(s, "30 s — 15 minutes : 5' contexte + POC, 9' design/planning/économie, 1' RGPD.")
PAGES.append(s)

# ============================================================ 3. CONTEXTE
s = content_slide("01  •  CONTEXTE", "Fashion-Insta & le projet",
                  "2 min pour 01 — chiffres : moitié web/magasins ; gains = estimation marketing.")
section_label(s, 0.90, 2.05, "La mission")
bullets(s, 0.90, 2.50, 6.1, 4.2, [
    "Fashion-Insta : mode, 11 magasins + e-commerce (50/50 du CA).",
    "Une app mobile : l'utilisateur se photographie avec ses vêtements, l'app recommande des articles du catalogue dans son style.",
    "Essayage virtuel : le vêtement recommandé s'affiche sur la photo (couleur et style modifiables).",
    "Cloud imposé : Microsoft Azure (partenariat existant).",
    "Objet du jour : le feu vert du COMEX pour un POC.",
])
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Quelques chiffres", 16, True, NAVY)]])
stat_rows(s, 7.70, 2.85, [
    ("10,4 M€", "CA 2024 — 50 % web, 50 % magasins"),
    ("950 k", "visiteurs uniques du site par an"),
    ("875", "références produits, 9 catégories"),
    ("936 k€", "gains estimés sur 24 mois (Marketing)"),
    ("400 k", "utilisateurs visés à terme"),
], step=0.82)

# ============================================================ 4. BESOINS
s = content_slide("01  •  CONTEXTE", "Les besoins exprimés par les métiers",
                  "1 min — l'atelier d'Alicia ; tout sera couvert en cible, mais UNE brique conditionne tout.")
section_label(s, 0.90, 2.05, "L'atelier métier — 5 besoins")
bullets(s, 0.90, 2.50, 6.1, 4.2, [
    "Compte nominatif obligatoire.",
    "Recommandation à partir de la garde-robe photographiée, affichée sur la photo de l'utilisateur.",
    "Recommandation par préférences (styles, marques, blogs, influenceurs) et tendances.",
    "Avis de l'utilisateur sur la pertinence des propositions.",
    "Gestion RGPD : désinscription, suppression, durée de conservation, purge automatique.",
])
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("La brique cœur", 16, True, NAVY)]])
text(s, 7.70, 2.80, 4.7, 1.0,
     [[("Recommander à partir de photos.", 20, True, NAVY)]])
bullets(s, 7.70, 3.70, 4.6, 2.9, [
    "Sans elle, aucune autre fonctionnalité n'a de sens.",
    "C'est cette brique, et elle seule, que le POC doit dérisquer.",
    "Le reste (essayage, préférences…) suit dans l'architecture cible et la timeline.",
], size=13.5, space_after=7)

# ============================================================ 5. POC PÉRIMÈTRE
s = content_slide("02  •  CADRAGE DU POC", "Périmètre du POC",
                  "1 min — la question, le périmètre réduit par les données de CA, l'anti-POC-infini.")
section_label(s, 0.90, 2.00, "La question à trancher")
text(s, 0.90, 2.42, 6.2, 1.0,
     [[("« Peut-on, à partir de photos d'une personne, recommander des articles du "
        "catalogue jugés pertinents par les métiers ? »", 15, True, NAVY)]])
section_label(s, 0.90, 3.55, "Inclus ✔")
bullets(s, 0.90, 3.95, 6.2, 1.5, [
    "La reco sur photos ; centralisation des données produit ; évaluation par panel métier.",
], size=14, space_after=6)
section_label(s, 0.90, 4.85, "Exclus (reportés au MVP / à la prod) ✘")
bullets(s, 0.90, 5.25, 6.2, 1.6, [
    "Essayage virtuel, préférences & tendances, compte, app mobile, 6 autres catégories.",
], size=14, space_after=6)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Le périmètre en chiffres", 16, True, NAVY)]])
stat_rows(s, 7.70, 2.85, [
    ("3", "catégories phares sur 9"),
    ("61 %", "du CA couvert"),
    ("275", "références sur 875"),
    ("6 sem.", "durée fixe, critère binaire"),
], step=0.82)
text(s, 7.70, 6.20, 4.7, 0.6,
     [[("Garde-fou contre le POC sans fin : périmètre fermé, durée fixe, go/no-go décidé à l'avance.",
        12, True, NAVY)]])

# ============================================================ 6. POC APPROCHES
s = content_slide("02  •  CADRAGE DU POC", "Deux approches, un même jeu de test",
                  "1 min — A favorite pour la prod (photos chez nous), B challenger explicable ; 1 DS chacune.")
rect(s, 0.90, 2.00, 5.75, 4.35, GREY)
text(s, 1.15, 2.15, 5.3, 0.55, [[("A — Embeddings visuels ", 17, True, NAVY),
                                 ("(recommandée)", 13, True, AMBER)]])
bullets(s, 1.15, 2.80, 5.3, 3.4, [
    "Fashion-CLIP : chaque vêtement devient un vecteur ; on recommande les articles les plus proches.",
    "Zero-shot : pas d'entraînement lourd, coût faible, réponse < 3 s.",
    "Les photos restent dans notre infrastructure (argument DPO).",
    "Contre : segmentation préalable, pas d'explication en langage naturel.",
], size=13.5, space_after=7)
rect(s, 6.90, 2.00, 5.75, 4.35, GREY)
text(s, 7.15, 2.15, 5.3, 0.55, [[("B — LLM multimodal ", 17, True, NAVY),
                                 ("(challenger)", 13, True, AMBER)]])
bullets(s, 7.15, 2.80, 5.3, 3.4, [
    "GPT-4o via Azure OpenAI : la photo devient un profil de style, croisé avec les tags du catalogue.",
    "Prototypage très rapide, recommandations explicables.",
    "Contre : coût par appel à l'échelle (400 k utilisateurs), latence.",
    "Contre : photos vers une API externe — point de vigilance majeur du DPO.",
], size=13.5, space_after=7)
text(s, 0.90, 6.50, 11.7, 0.5,
     [[("▸  ", 14, True, AMBER),
       ("Un Data Scientist par approche — arbitrage final sur trois axes : pertinence, "
        "coût unitaire, compatibilité RGPD.", 14, True, NAVY)]])

# ============================================================ 7. POC SUCCÈS
s = content_slide("02  •  CADRAGE DU POC", "Le critère de succès",
                  "1 min — référentiel d'évaluation annoté AVANT ; le COMEX peut juger sans connaître le ML.")
section_label(s, 0.90, 2.05, "D'abord, un référentiel d'évaluation")
bullets(s, 0.90, 2.50, 6.1, 1.7, [
    "Le panel métier annote ~100 cas de test avec les 5 styles maison (S1–S2).",
    "Base commune : la métrique technique et le jugement métier mesurent la même chose.",
], size=14, space_after=7)
section_label(s, 0.90, 4.15, "Le critère de go / no-go")
text(s, 0.90, 4.60, 6.2, 1.6,
     [[("« Au moins 7 recommandations sur 10 dans le top-3 sont jugées pertinentes "
        "par les experts métier Fashion-Insta. »", 16, True, NAVY)]])
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Instrumentation technique", 16, True, NAVY)]])
stat_rows(s, 7.70, 2.85, [
    ("≥ 70 %", "Precision@3 vs styles annotés"),
    ("< 3 s", "temps de réponse d'une reco"),
    ("~20 %", "le score d'un système aléatoire — notre plancher de référence"),
    ("100", "cas de test annotés"),
], step=0.82)

# ============================================================ 8. POC PLAN
s = content_slide("02  •  CADRAGE DU POC", "Déroulé, équipe et coût du POC",
                  "1 min — insister : profils pas que techniques ; 27 k€ pour dérisquer 936 k€.")
section_label(s, 0.90, 2.05, "Le déroulé")
bullets(s, 0.90, 2.50, 6.1, 2.4, [
    "S1–S2 : centralisation du catalogue (3 catégories) + référentiel métier annoté.",
    "S2–S4 : pipelines A et B construits en parallèle.",
    "S5 : évaluation comparative, panel métier.",
    "S6 : rapport, projection des coûts, recommandation go/no-go.",
], size=14, space_after=6)
section_label(s, 0.90, 5.05, "L'équipe")
bullets(s, 0.90, 5.50, 6.1, 1.4, [
    "2 Data Scientists, 1 Data Engineer, Tech Lead, expert métier (styliste), chef de projet IA.",
], size=14)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Le POC en chiffres", 16, True, NAVY)]])
stat_rows(s, 7.70, 2.85, [
    ("27 k€", "coût complet du POC (RH + cloud)"),
    ("6 sem.", "réponse au COMEX à M1,5"),
    ("936 k€", "gains estimés sur 24 mois — l'enjeu"),
    ("×35", "rapport entre l'enjeu et le coût du POC"),
], step=0.82)
text(s, 7.70, 6.25, 4.7, 0.6,
     [[("La décision demandée aujourd'hui : lancer ce POC.", 13, True, NAVY)]])

# ============================================================ 9. SYSTEM DESIGN SCHÉMA
s = content_slide("03  •  ARCHITECTURE CIBLE", "L'architecture cible, end-to-end",
                  "2 min — lire la chaîne 1→7 ; briques software acquises ; tout auto-hébergé région UE.")
s.shapes.add_picture("assets/system-design.png", Inches(2.44), Inches(1.82),
                     width=Inches(8.45))
text(s, 1.85, 6.85, 9.7, 0.30,
     [[("Briques software (compte, achat, frontend) acquises — ici, le périmètre Data & IA.",
        11, False, INK)]], align=PP_ALIGN.CENTER)

# ============================================================ 10. SD CHOIX
s = content_slide("03  •  ARCHITECTURE CIBLE", "Les choix d'architecture",
                  "1 min — auto-hébergement = RGPD + coûts ; génératif contenu ; scalabilité chiffrée.")
bullets(s, 0.90, 2.20, 6.2, 4.4, [
    "Auto-hébergement de tous les modèles : aucune photo ne sort de l'infrastructure — réponse au DPO et coûts prévisibles.",
    "Essayage génératif asynchrone : file d'attente + cache de rendus + scale-to-zero — le poste GPU est contenu.",
    "Dimensionné pour ~1,6 M sessions/an (400 k utilisateurs) — dimensionnement au pic, autoscaling.",
    "Scalabilité facile côté index : 875 références = index minuscule, la charge vient du trafic.",
], size=15, space_after=10)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Les responsabilités", 16, True, NAVY)]])
bullets(s, 7.70, 2.80, 4.6, 3.4, [
    "Data Engineers — la donnée (catalogue, pipelines, purge).",
    "Data Scientists — les modèles (reco, génération).",
    "ML Ops — la production (endpoints, CI/CD, monitoring).",
    "Tech Lead — la cohérence d'ensemble.",
], size=13.5, space_after=8)
text(s, 7.70, 6.10, 4.7, 0.6,
     [[("Chaque brique a son responsable en production.", 13, True, NAVY)]])

# ============================================================ 11. TIMELINE
s = content_slide("04  •  TIMELINE", "Timeline : POC → MVP → Run",
                  "2 min — bêta sans essayage (photos réelles opt-in) ; lancement M10 = app complète.")
phases = [
    (0.90, 1.05, "POC", "6 sem.", NAVY),
    (2.15, 3.10, "MVP — socle & reco", "5 mois", NAVY),
    (5.45, 1.85, "Run P1 — essayage", "3 mois", AMBER),
    (7.50, 1.85, "Run P2 — préférences", "3 mois", NAVY),
    (9.55, 2.90, "Croisière", "en continu", NAVY),
]
for (x, w, lab, dur, col) in phases:
    rect(s, x, 2.00, w, 0.75, col, rounded=True)
    text(s, x + 0.08, 2.06, w - 0.16, 0.45,
         [[(lab, 12 if w > 1.5 else 11, True, NAVY if col == AMBER else WHITE)]])
    text(s, x + 0.08, 2.41, w - 0.16, 0.3,
         [[(dur, 10, False, NAVY if col == AMBER else RGBColor(0xC7, 0xD2, 0xE4))]])
jalons = [
    (2.05, "M1,5 — go/no-go POC"),
    (5.35, "M7 — bêta fermée (opt-in)"),
    (7.40, "M10 — LANCEMENT PUBLIC"),
    (9.45, "M13 — 100 % des besoins couverts"),
]
for i, (x, lab) in enumerate(jalons):
    rect(s, x - 0.06, 2.90, 0.12, 0.12, AMBER)
    text(s, x - 1.05, 3.08 + (i % 2) * 0.30, 2.4, 0.40, [[(lab, 10, True, NAVY)]],
         align=PP_ALIGN.CENTER)
# grille de staffing : % par profil et par phase (source : docs/03-timeline.md §3)
section_label(s, 0.90, 3.85, "Staffing par profil (% du temps par phase)", w=6.4)
staffing = [
    ("Data Scientist #1", "80", "80", "60"),
    ("Data Scientist #2", "50", "40", "40"),
    ("Data Scientist #3 (renfort)", "0", "0", "0"),
    ("Data Engineer #1", "50", "80", "40"),
    ("Data Engineer #2", "0", "50", "20"),
    ("Tech Lead Data", "20", "40", "20"),
    ("ML Ops Engineer", "0", "90", "60"),
    ("Expert métier (styliste)", "13", "15", "10"),
    ("Chef de projet IA", "30", "50", "30"),
]
GREY_TXT = RGBColor(0x9C, 0xA3, 0xAF)
col_x = [3.60, 4.55, 5.50]
for cx, head in zip(col_x, ("POC", "MVP", "Run")):
    text(s, cx, 4.28, 0.85, 0.28, [[(head, 10.5, True, NAVY)]], align=PP_ALIGN.CENTER)
for i, (prof, *taux) in enumerate(staffing):
    y = 4.58 + i * 0.255
    text(s, 0.90, y, 2.75, 0.28, [[(prof, 10, False, INK)]])
    for cx, v in zip(col_x, taux):
        text(s, cx, y, 0.85, 0.28,
             [[(v + " %", 10, v != "0", GREY_TXT if v == "0" else NAVY)]],
             align=PP_ALIGN.CENTER)
# instances de réunions & déploiement
rect(s, 6.75, 3.85, 5.88, 3.05, GREY)
text(s, 7.00, 3.97, 5.4, 0.40, [[("Instances & déploiement", 14, True, NAVY)]])
bullets(s, 7.00, 4.42, 5.45, 2.4, [
    "Coproj hebdomadaire (équipe + expert métier) ; Copil mensuel — DPO systématique dès le MVP.",
    "4 jalons de décision : M1,5 · M7 · M10 · M13.",
    "Bêta M7 sans essayage : la reco validée sur de vraies photos (opt-in) ; lancement public M10 = app complète, départ des gains 24 mois.",
    "Déploiement : blue-green modèles · canary app 5 → 25 → 100 % · feature flag essayage.",
], size=11, space_after=5)

# ============================================================ 12. STAFFING
s = content_slide("04  •  TIMELINE", "Staffing et gouvernance",
                  "1 min — pourquoi pas 100 % ; DS3 = marge visible ; DPO au Copil dès le MVP.")
section_label(s, 0.90, 2.05, "Les choix de staffing")
bullets(s, 0.90, 2.50, 6.1, 3.9, [
    "DS n°1 à 80 %, jamais 100 % : on garde de la marge pour les revues et les aléas.",
    "ML Ops à 90 % au MVP : c'est lui qui construit tout le socle de production.",
    "DS n°3 volontairement à 0 % : un renfort mobilisable sans recrutement.",
    "Experts métier à chaque phase : annotation, recette, comité feedback.",
], size=14, space_after=9)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Gouvernance & coûts RH", 16, True, NAVY)]])
bullets(s, 7.70, 2.75, 4.6, 1.3, [
    "Coproj hebdo — Copil mensuel, DPO systématique dès le MVP.",
    "4 jalons de décision : M1,5 · M7 · M10 · M13.",
], size=12.5, space_after=5)
stat_rows(s, 7.70, 4.15, [
    ("26 k€", "POC (6 semaines)"),
    ("163 k€", "MVP (5 mois)"),
    ("244 k€", "Run année 1"),
], step=0.82)

# ============================================================ 13. COÛTS
s = content_slide("05  •  COÛTS & ROI", "La structure de coûts",
                  "1,5 min — one-shot vs récurrent ; Compute 92 % ; génératif 1/3, déjà contenu par le design.")
bullets(s, 0.90, 2.20, 6.2, 4.4, [
    "Construire : ≈ 202 k€ one-shot (POC + MVP + cloud de développement).",
    "Faire tourner : ≈ 290 k€/an en croisière — 210 k€ RH de maintenance + 80 k€ de cloud à pleine charge.",
    "Côté cloud, l'essentiel du coût vient de l'inférence ; le stockage est marginal.",
    "Le génératif pèse ~1/3 du Compute → cache, file d'attente, feature flag (volet design).",
    "Hypothèses conservatrices : arrondis hauts, marge ×2 sur le GPU, montée en charge au prorata du trafic.",
], size=15, space_after=9)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Les coûts récurrents", 16, True, NAVY)]])
stat_rows(s, 7.70, 2.85, [
    ("92 %", "du cloud = Compute (Storage : 8 %)"),
    ("80 k€/an", "cloud à pleine charge (400 k users)"),
    ("210 k€/an", "RH maintenance & évolutions"),
    ("1/3", "du Compute = essayage génératif"),
], step=0.82)

# ============================================================ 14. ROI
s = content_slide("05  •  COÛTS & ROI", "Gains vs coûts cumulés : rentable vers M31",
                  "1,5 min — lecture conservatrice des gains ; même au worst case le projet est rentable.")
s.shapes.add_picture("assets/graphique-rentabilite.png", Inches(0.70), Inches(1.95),
                     width=Inches(8.85))
rect(s, 9.85, 2.10, 2.80, 4.80, GREY)
text(s, 10.10, 2.25, 2.4, 0.50, [[("Trois scénarios", 16, True, NAVY)]])
bullets(s, 10.10, 2.80, 2.4, 2.9, [
    "Base : M31.",
    "Best case : M24–26.",
    "Worst case : ≈ M40 — rentable quand même.",
], size=13, space_after=8)
text(s, 10.10, 5.35, 2.4, 1.4,
     [[("Le POC donne la réponse dès M1,5, avant tout engagement lourd.", 13, True, NAVY)]])

# ============================================================ 15. RGPD RISQUES
s = content_slide("06  •  DONNÉES PERSONNELLES", "RGPD : les risques",
                  "30 s — les 2 risques IA : entraînement (irréversible) et génération (nouvelles photos).")
section_label(s, 0.90, 2.00, "Les grands principes du RGPD → les risques du projet", w=6.4)
principes = [
    ("Licéité & consentement",
     "consentement flou à l'inscription : photos utilisées au-delà de la finalité annoncée."),
    ("Finalité & minimisation",
     "les EXIF embarquent la géolocalisation du domicile — donnée inutile à la reco."),
    ("Conservation limitée",
     "400 k comptes qui s'accumulent : non-conformité et facture stockage."),
    ("Droits des personnes",
     "droits non outillés : le délai légal de 30 jours est intenable à l'échelle."),
    ("Sécurité & confidentialité",
     "une fuite de photos personnelles : le pire scénario (sanction CNIL, confiance détruite)."),
    ("Transferts & sous-traitants",
     "photos vers une API publique, entraînement des modèles d'un tiers — la ligne rouge du DPO."),
    ("Privacy by design",
     "traiter le RGPD après le MVP = re-architecture coûteuse, lancement bloqué."),
]
text(s, 0.90, 2.45, 6.2, 4.4,
     [[("▸  ", 12.5, True, AMBER), (p + " : ", 12.5, True, NAVY), (r, 12.5, False, INK)]
      for (p, r) in principes], space_after=8)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Le registre des données traitées", 16, True, NAVY)]])
bullets(s, 7.70, 2.80, 4.6, 3.9, [
    "Compte nominatif (identité, e-mail).",
    "Photos de la personne + EXIF.",
    "Rendus générés (essayage).",
    "Préférences : styles, marques, blogs.",
    "Avis / feedback.",
    "Logs techniques.",
], size=13, space_after=6)

# ============================================================ 16. RGPD SOLUTIONS
s = content_slide("06  •  DONNÉES PERSONNELLES", "RGPD : les solutions",
                  "30 s — chaque solution pointe une brique du schéma ; l'architecture EST la garantie.")
bullets(s, 0.90, 2.20, 6.2, 4.5, [
    "Floutage des visages + suppression des EXIF dès l'ingestion (brique 2 du schéma).",
    "Inférence seule : aucune donnée utilisateur n'entraîne de modèle — politique écrite, entraînements tracés.",
    "L'alternative aux APIs publiques, c'est l'architecture elle-même : tout est auto-hébergé.",
    "Purge automatique à 24 mois d'inactivité (rappel à 22) ; droits self-service ; effacement propagé sous 30 jours.",
], size=14.5, space_after=9)
rect(s, 7.40, 2.10, 5.20, 4.80, GREY)
text(s, 7.70, 2.25, 4.8, 0.50, [[("Gouvernance", 16, True, NAVY)]])
bullets(s, 7.70, 2.80, 4.6, 2.9, [
    "AIPD avant le MVP — photos à grande échelle : critères CNIL réunis.",
    "DPO au Copil mensuel dès le MVP.",
    "Droit à l'effacement testé en recette, démonstration à l'appui.",
], size=13, space_after=8)
text(s, 7.70, 5.75, 4.7, 1.0,
     [[("L'architecture choisie est la garantie RGPD.", 14, True, NAVY)]])

# ============================================================ 17. CONCLUSION
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0, 3.55, 13.333, 0.10, AMBER)
text(s, 0.80, 1.95, 11.8, 1.5, [[("Go pour le POC ?", 72, True, WHITE)]])
text(s, 0.80, 3.85, 11.5, 0.60,
     [[("6 semaines  •  ~27 k€  •  réponse chiffrée à M1,5", 28, False, AMBER)]])
text(s, 0.80, 4.65, 11.5, 0.90,
     [[("Pour dérisquer un projet à ~936 k€ de gains estimés sur 24 mois — "
        "rentabilité vers M31.", 18, False, WHITE)]])
text(s, 0.80, 5.90, 11.0, 0.50, [[("Merci — questions & discussion", 20, False, AMBER)]])
text(s, 0.80, 6.60, 11.0, 0.40,
     [[("Lamine CAMARA  •  Projet 9 — Formation AI Engineer  •  2026", 14, False, WHITE)]])
notes(s, "30 s — la demande est unique et bornée : un go POC, pas un engagement sur tout le programme.")
PAGES.append(s)

# ============================================================ pagination
total = len(PAGES)
for i, s in enumerate(PAGES, start=1):
    if i in (1, total):          # titre et conclusion : pas de numéro
        continue
    text(s, 12.13, 7.17, 1.0, 0.30, [[(f"{i} / {total}", 10, False, WHITE)]])

prs.save(OUT)
print(f"Support écrit : {OUT} ({total} slides)")
