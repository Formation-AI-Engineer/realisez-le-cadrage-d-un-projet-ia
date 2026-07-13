"""Modèle ROI mensuel du projet Fashion-Insta (volet 4).

Source unique des chiffres du tableau annuel de docs/04-couts-roi.md et du
graphique assets/graphique-rentabilite.png. Hypothèses tracées :
- RH par phase : volet 3 (POC 26,4 k€ / MVP 163 k€ / run an 1 244 k€ / croisière 210 k€/an)
- Cloud : calculs/couts-technos-prod.md (80 k€/an à pleine charge, prorata trafic)
- Gains : 936 k€ sur les 24 mois post-lancement (lecture conservatrice, volet 1),
  montée en charge linéaire M10 -> M22 puis rythme plein.

Usage : python3 calculs/roi_model.py  (depuis la racine du dépôt)
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HORIZON = 37  # mois M0..M36 inclus

# --- Coûts RH mensuels (k€) — volet 3 ---
def rh_mensuel(m):
    if m < 1.5:                      # POC : 26,4 k€ sur 6 semaines
        return 26.4 / 1.5
    if m < 2:                        # instruction de la décision COMEX
        return 0.0
    if m < 7:                        # MVP : 163 k€ sur 5 mois
        return 163 / 5
    if m < 19:                       # run an 1 : 244 k€ sur 12 mois
        return 244 / 12
    return 210 / 12                  # croisière : 210 k€/an

# --- Coûts cloud mensuels (k€) — calculs/couts-technos-prod.md ---
CLOUD_PLEINE_CHARGE = 80 / 12        # 80 k€/an à pleine charge

def trafic(m):
    """Part du trafic cible : 15 % au lancement (M10), 100 % à M22, linéaire."""
    if m < 10:
        return 0.0
    return min(1.0, 0.15 + 0.85 * (m - 10) / 12)

def cloud_mensuel(m):
    if m < 1.5:                      # cloud POC : ~1 k€ sur la durée du POC
        return 1.0 / 1.5
    if m < 2:
        return 0.0
    couts = 0.0
    if m < 10:                       # environnements de dev : 10 k€ sur M2->M10
        couts += 10 / 8
    if 9 <= m < 10:                  # tests de charge avant lancement
        couts += 2.0
    couts += CLOUD_PLEINE_CHARGE * trafic(m)
    return couts

# --- Gains mensuels (k€) — 936 k€ sur M10->M34 (volet 1, lecture basse) ---
# Rythme plein r tel que : rampe 12 mois (moyenne r/2) + 12 mois pleins = 936
# => 6r + 12r = 18r = 936 => r = 52 k€/mois
RYTHME_PLEIN = 936 / 18

def gains_mensuel(m):
    if m < 10:
        return 0.0
    return RYTHME_PLEIN * min(1.0, (m - 10) / 12)

# --- Séries cumulées : intégration au quart de mois (les bornes M1,5 / M10 /
# --- M22 ne tombent pas sur des mois entiers, un pas mensuel perd de la masse)
DT = 0.25
mois = list(range(HORIZON))
couts_cum, gains_cum = [], []
cc = gc = 0.0
t = 0.0
for m in mois:
    couts_cum.append(cc)
    gains_cum.append(gc)
    while t < m + 1 - 1e-9:
        milieu = t + DT / 2          # point milieu : exact pour paliers et rampes linéaires
        cc += (rh_mensuel(milieu) + cloud_mensuel(milieu)) * DT
        gc += gains_mensuel(milieu) * DT
        t += DT

def cumul(serie, m):
    return serie[m] if m < HORIZON else serie[-1]

# --- Tableau annuel + point d'équilibre ---
print(f"{'Année':<14}{'Coûts an':>10}{'Coûts cum':>11}{'Gains an':>10}{'Gains cum':>11}{'Solde':>9}")
for a, fin in enumerate([12, 24, 36], start=1):
    debut = fin - 12
    ca = cumul(couts_cum, fin) - cumul(couts_cum, debut)
    ga = cumul(gains_cum, fin) - cumul(gains_cum, debut)
    print(f"A{a} (M{debut}-M{fin})".ljust(14)
          + f"{ca:>9.0f}k{cumul(couts_cum, fin):>10.0f}k{ga:>9.0f}k"
          + f"{cumul(gains_cum, fin):>10.0f}k{cumul(gains_cum, fin) - cumul(couts_cum, fin):>8.0f}k")

equilibre = next(m for m in mois if gains_cum[m] >= couts_cum[m] and m > 0)
print(f"\nPoint d'équilibre : M{equilibre}")
print(f"Contrôle gains cumulés à M34 (24 mois post-lancement) : "
      f"{cumul(gains_cum, 34):.0f} k€ (attendu 936)")

# --- Graphique (palette validée : gains #1baf7a, coûts #e34948) ---
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e7e6e2"
C_GAINS, C_COUTS = "#1baf7a", "#e34948"

fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)

ax.plot(mois, couts_cum, color=C_COUTS, linewidth=2, label="Coûts cumulés (RH + cloud)")
ax.plot(mois, gains_cum, color=C_GAINS, linewidth=2, label="Gains cumulés (marketing)")

# étiquettes directes en fin de courbe (règle de relief du validateur)
ax.annotate(f"Coûts : {couts_cum[-1]:.0f} k€", (mois[-1], couts_cum[-1]),
            xytext=(8, -4), textcoords="offset points", color=C_COUTS,
            fontsize=10, fontweight="bold", va="center")
ax.annotate(f"Gains : {gains_cum[-1]:.0f} k€", (mois[-1], gains_cum[-1]),
            xytext=(8, 4), textcoords="offset points", color=C_GAINS,
            fontsize=10, fontweight="bold", va="center")

# jalons : lancement public et point d'équilibre
ax.axvline(10, color=INK2, linewidth=1, linestyle=(0, (4, 4)), alpha=0.6)
ax.annotate("Lancement public\nM10", (10, ax.get_ylim()[1] * 0.02), xytext=(6, 130),
            textcoords="offset points", color=INK2, fontsize=9)
ax.plot([equilibre], [gains_cum[equilibre]], marker="o", markersize=9,
        color=INK, markerfacecolor=SURFACE, markeredgewidth=2, zorder=5)
ax.annotate(f"Rentabilité ≈ M{equilibre}", (equilibre, gains_cum[equilibre]),
            xytext=(-10, 26), textcoords="offset points", color=INK,
            fontsize=11, fontweight="bold", ha="right")

ax.set_title(f"Projet reco visuelle — rentable vers M{equilibre}, "
             f"≈ +{gains_cum[-1] - couts_cum[-1]:.0f} k€ nets à 3 ans",
             color=INK, fontsize=13, fontweight="bold", loc="left", pad=14)
ax.set_xlabel("Mois depuis le go COMEX", color=INK2, fontsize=10)
ax.set_ylabel("k€ cumulés", color=INK2, fontsize=10)
ax.set_xticks(range(0, HORIZON, 6))
ax.set_xticklabels([f"M{m}" for m in range(0, HORIZON, 6)])
ax.tick_params(colors=INK2, labelsize=9)
ax.grid(axis="y", color=GRID, linewidth=0.8)
for spine in ("top", "right", "left"):
    ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.set_xlim(0, HORIZON + 5)
ax.set_ylim(0, 1150)
ax.legend(loc="upper left", frameon=False, fontsize=10, labelcolor=INK)

fig.tight_layout()
fig.savefig("assets/graphique-rentabilite.png", facecolor=SURFACE, bbox_inches="tight")
print("\nGraphique écrit : assets/graphique-rentabilite.png")
