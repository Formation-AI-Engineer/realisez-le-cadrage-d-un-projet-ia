"""Schéma du System Design (volet 2) — assets/system-design.png.

Palette alignée sur le template des soutenances P7/P8 :
marine #0F2F52, ambre #F59E0B, gris #F3F4F6, texte #1F2937.
La chaîne cœur est numérotée 1→7 (lecture COMEX) ; flèches longues évitées.
Usage : python3 assets/system_design.py  (depuis la racine du dépôt)
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

NAVY, AMBER, GREY, INK, WHITE = "#0F2F52", "#F59E0B", "#F3F4F6", "#1F2937", "#FFFFFF"
MUTE = "#6B7280"

fig, ax = plt.subplots(figsize=(12.8, 7.4), dpi=200)
ax.set_xlim(0, 12.8); ax.set_ylim(0.7, 7.5)
ax.axis("off")
fig.patch.set_facecolor(WHITE)

def group(x, y, w, h, title):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=GREY, edgecolor="#D1D5DB", linewidth=0.8, zorder=1))
    ax.text(x + 0.14, y + h - 0.20, title, fontsize=8.5, fontweight="bold",
            color=AMBER, va="center", zorder=3)

def box(x, y, w, h, label, sub=None, accent=False, num=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                facecolor=AMBER if accent else NAVY, edgecolor="none", zorder=2))
    cy = y + h / 2 + (0.10 if sub else 0)
    ax.text(x + w / 2, cy, label, fontsize=8, fontweight="bold",
            color=NAVY if accent else WHITE, ha="center", va="center", zorder=3)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.15, sub, fontsize=6.8,
                color=NAVY if accent else "#C7D2E4", ha="center", va="center", zorder=3)
    if num:
        ax.add_patch(Circle((x, y + h), 0.14, facecolor=AMBER, edgecolor=WHITE,
                            linewidth=1.2, zorder=5))
        ax.text(x, y + h, num, fontsize=8, fontweight="bold", color=NAVY,
                ha="center", va="center", zorder=6)

def arrow(p1, p2, dashed=False, color=NAVY, rad=0.0, lw=1.6):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=11,
                                 linestyle=(0, (4, 3)) if dashed else "solid",
                                 color=color, linewidth=lw, zorder=4,
                                 connectionstyle=f"arc3,rad={rad}"))

def elbow(points, dashed=False, color=NAVY, lw=1.6):
    """Flèche orthogonale : polyligne à angles droits, pointe sur le dernier segment."""
    ls = (0, (4, 3)) if dashed else "solid"
    ax.plot([p[0] for p in points[:-1]], [p[1] for p in points[:-1]],
            color=color, lw=lw, linestyle=ls, solid_capstyle="round", zorder=4)
    arrow(points[-2], points[-1], dashed=dashed, color=color, lw=lw)

# ================= bande haute : temps réel =================
group(0.15, 4.95, 1.60, 2.40, "CLIENT")
box(0.30, 6.30, 1.30, 0.75, "App mobile", "(acquise)")  # centré sur API Management

group(2.15, 4.95, 2.30, 2.40, "EXPOSITION & SÉCU.")
box(2.30, 6.40, 2.00, 0.55, "API Management")
box(2.30, 5.72, 2.00, 0.55, "Entra External ID", "compte nominatif")
box(2.30, 5.10, 2.00, 0.50, "Key Vault • VNet privé")

group(4.85, 4.95, 5.00, 2.40, "CŒUR IA — RECO VISUELLE (auto-hébergé)")
bw, bh, y1, y2 = 1.50, 0.65, 6.25, 5.24
box(5.02, y1, bw, bh, "Photos utilisateur", "Blob Storage UE", num="1")
box(6.64, y1, bw, bh, "Anonymisation", "floutage + EXIF", num="2")
box(8.26, y1, bw, bh, "Segmentation", "Azure ML GPU", num="3")
box(5.02, y2, bw, bh, "Embeddings", "Fashion-CLIP", num="4")
box(6.64, y2, bw, bh, "Index vectoriel", "Azure AI Search", num="5")
box(8.26, y2, bw, bh, "Ranking & reco", "App Service", accent=True, num="6")

group(10.25, 4.95, 2.40, 2.40, "ESSAYAGE VIRTUEL")
box(10.40, 6.25, 2.10, 0.55, "File de génération", "Service Bus", num="7")
box(10.40, 5.58, 2.10, 0.55, "Stable Diffusion", "GPU auto-hébergé")
box(10.40, 5.02, 2.10, 0.48, "Cache de rendus")

# ================= bande médiane : données =================
group(2.15, 3.05, 7.70, 1.55, "DONNÉES & CATALOGUE (batch)")
bw2 = 1.72
box(2.32, 3.25, bw2, 0.75, "Data Factory", "ingestion multi-SI")
box(4.19, 3.25, bw2, 0.75, "Data Lake Gen2", "donnée brute")
box(6.06, 3.25, bw2, 0.75, "Azure SQL", "catalogue produits")
box(7.93, 3.25, bw2, 0.75, "Pipelines Azure ML", "encodage batch")

group(10.25, 3.05, 2.40, 1.55, "PRÉFÉRENCES & FEEDBACK")
box(10.40, 3.70, 2.10, 0.52, "Cosmos DB", "profils, préférences")
box(10.40, 3.10, 2.10, 0.52, "Event Hubs", "avis utilisateurs")

# ================= bande basse : socle =================
group(2.15, 1.10, 7.70, 1.55, "SOCLE MLOPS & GOUVERNANCE")
box(2.32, 1.30, bw2, 0.75, "Registre de modèles", "MLflow")
box(4.19, 1.30, bw2, 0.75, "CI/CD", "GitHub Actions")
box(6.06, 1.30, bw2, 0.75, "Monitoring", "coût, latence, dérive")
box(7.93, 1.30, bw2, 0.75, "Purge RGPD", "Functions planifiées")

# ================= flèches temps réel (orthogonales, ancrées bord à bord) =================
arrow((1.60, 6.675), (2.30, 6.675))                     # app (bord droit) -> APIM (bord gauche)
arrow((3.30, 6.40), (3.30, 6.29), lw=1.2)               # APIM (bas) -> auth (haut)
elbow([(4.30, 6.675), (4.66, 6.675), (4.66, 6.575), (5.02, 6.575)])  # APIM -> photos
arrow((6.52, 6.575), (6.64, 6.575))                     # 1 -> 2
arrow((8.14, 6.575), (8.26, 6.575))                     # 2 -> 3
elbow([(9.01, 6.25), (9.01, 6.07), (5.77, 6.07), (5.77, 5.91)])      # 3 -> 4, par l'inter-rang
arrow((6.52, 5.56), (6.64, 5.56))                       # 4 -> 5
arrow((8.14, 5.56), (8.26, 5.56))                       # 5 -> 6
elbow([(9.76, 5.56), (10.05, 5.56), (10.05, 6.52), (10.40, 6.52)])   # 6 -> 7 (essayage)
elbow([(10.40, 3.96), (10.05, 3.96), (10.05, 4.78), (9.30, 4.78), (9.30, 5.24)])  # cosmos (gauche) -> ranking, par l'interstice entre groupes

# ================= flèches batch / support (courtes) =================
arrow((4.04, 3.62), (4.19, 3.62)); arrow((5.91, 3.62), (6.06, 3.62)); arrow((7.78, 3.62), (7.93, 3.62))
elbow([(8.79, 4.00), (8.79, 4.78), (7.60, 4.78), (7.60, 5.24)],
      dashed=True, color=MUTE)                                         # pipelines (haut) -> index (bas)
arrow((11.45, 3.10), (11.45, 2.62), dashed=True, color=MUTE)           # event hubs (bas) -> data lake
ax.text(11.45, 2.44, "flux d'avis → Data Lake", fontsize=6.4, color=MUTE, ha="center", va="center")
arrow((8.79, 2.05), (8.79, 3.05), dashed=True, color=MUTE)             # purge (haut) -> bande données
ax.text(8.94, 2.80, "efface photos, profils, rendus", fontsize=6.4, color=MUTE, va="center")
arrow((3.18, 2.05), (3.18, 3.05), dashed=True, color=MUTE)             # registre (haut) -> endpoints
ax.text(3.33, 2.80, "déploie les modèles 2·3·4·7", fontsize=6.4, color=MUTE, va="center")

# ================= légende =================
ax.plot([0.35, 0.75], [2.30, 2.30], color=NAVY, lw=1.6)
ax.text(0.85, 2.30, "flux temps réel", fontsize=7.5, color=INK, va="center")
ax.plot([0.35, 0.75], [1.95, 1.95], color=MUTE, lw=1.6, linestyle=(0, (4, 3)))
ax.text(0.85, 1.95, "batch / support", fontsize=7.5, color=INK, va="center")
ax.text(0.35, 1.55, "100 % Azure, région UE.\nAucune photo ne sort\nde l'infrastructure.",
        fontsize=7.5, color=NAVY, va="top", fontweight="bold")

fig.savefig("assets/system-design.png", facecolor=WHITE, bbox_inches="tight")
print("Schéma écrit : assets/system-design.png")
