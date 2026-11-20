"""
ORION-120 - Dimensionnement mécanique et déformation des clés d'ailes imprimées en 3D.

Calcule sur toute la demi-envergure (0 à 600 mm) :
- l'effort tranchant V(y) et le moment fléchissant M(y) sous charge extrême 6 g ;
- les contraintes normales de flexion σ(y) pour une architecture à 3 tubes étagés en PLA+
  (imprimés à plat avec méplat anti-rotation) ;
- la flèche de bout d'aile δ(y) en croisière (1 g) et sous charge extrême (6 g) ;
- la masse totale des clés d'ailes imprimées ;
et génère le diagramme RDM `diagramme_longeron_rdm.png`.
"""
import math
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

SCRIPTS_AERO = Path(__file__).resolve().parent.parent / "02_Aerodynamique" / "scripts"
sys.path.insert(0, str(SCRIPTS_AERO))
import parametres as p  # noqa: E402

OUT_DIR = Path(__file__).resolve().parent


def profil_inertie_et_diametre(y_mm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Retourne (I en mm⁴, D_ext en mm) le long de la demi-envergure selon les 3 tronçons."""
    I_arr = np.zeros_like(y_mm, dtype=float)
    D_arr = np.zeros_like(y_mm, dtype=float)
    for i, yi in enumerate(y_mm):
        if yi < 200.0:
            D, d = p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM
        elif yi < 400.0:
            D, d = p.LONGERON_MID_D_EXT_MM, p.LONGERON_MID_D_INT_MM
        else:
            D, d = p.LONGERON_TIP_D_EXT_MM, p.LONGERON_TIP_D_INT_MM
        I_arr[i] = p.inertie_tube(D, d)
        D_arr[i] = D
    return I_arr, D_arr


def integrer_fleche(y_mm: np.ndarray, M_Nm: np.ndarray, I_mm4: np.ndarray, E_MPa: float) -> np.ndarray:
    """Intégration double d'Euler-Bernoulli : κ = M / (E·I) -> θ(y) -> δ(y) en mm."""
    kappa = (M_Nm * 1000.0) / (E_MPa * I_mm4)
    theta = np.zeros_like(y_mm, dtype=float)
    w_mm = np.zeros_like(y_mm, dtype=float)
    for i in range(1, len(y_mm)):
        dy = y_mm[i] - y_mm[i - 1]
        theta[i] = theta[i - 1] + 0.5 * (kappa[i] + kappa[i - 1]) * dy
        w_mm[i] = w_mm[i - 1] + 0.5 * (theta[i] + theta[i - 1]) * dy
    return w_mm


def main():
    W = p.poids_N()
    n_ext = p.FACTEUR_CHARGE_LIMITE * p.COEF_SECURITE
    s_m = p.ENVERGURE / 2.0
    y_m = np.linspace(0.0, s_m, 601)
    y_mm = y_m * 1000.0

    l_6g = (4 * (n_ext * W / 2.0) / (math.pi * s_m)) * np.sqrt(np.maximum(0.0, 1.0 - (y_m / s_m) ** 2))
    V_6g = np.array([np.trapezoid(l_6g[i:], y_m[i:]) if i < len(y_m) - 1 else 0.0 for i in range(len(y_m))])
    M_6g = np.array([np.trapezoid(l_6g[i:] * (y_m[i:] - y_m[i]), y_m[i:]) if i < len(y_m) - 1 else 0.0 for i in range(len(y_m))])
    M_1g = M_6g / n_ext

    I_arr, D_arr = profil_inertie_et_diametre(y_mm)
    sigma_6g = (M_6g * 1000.0) * (D_arr / 2.0) / I_arr

    # Ajout du 2e tube anti-rotation Ø8 mm (0 -> 450 mm) sur la raideur globale
    I_twin = I_arr.copy()
    I_twin[y_mm <= 450.0] += p.inertie_tube(p.LONGERON_TUBE_ARRIERE_D_MM, 0.0)

    w_1g = integrer_fleche(y_mm, M_1g, I_twin, p.MODULE_YOUNG_LONGERON_MPA)
    w_6g = integrer_fleche(y_mm, M_6g, I_twin, p.MODULE_YOUNG_LONGERON_MPA)

    # Bilan de masse des clés imprimées (2 demi-ailes, emboîtements localisés)
    rho_g_mm3 = p.RHO_PLA_KG_M3 * 1e-6
    m_centre = math.pi / 4 * (14**2 - 6**2) * 280 * rho_g_mm3       # traverse pod (60 mm) + 110 mm / aile
    m_mid = math.pi / 4 * (12**2 - 5**2) * (2 * 160) * rho_g_mm3    # 2 x 160 mm à y = 200 mm
    m_tip = math.pi / 4 * (8**2) * (2 * 120) * rho_g_mm3            # 2 x 120 mm à y = 400 mm
    m_arr = (math.pi / 4 * 8**2 * 200 + math.pi / 4 * 6**2 * 320) * rho_g_mm3
    m_tot = m_centre + m_mid + m_tip + m_arr

    print("\n=== ORION-120 : RDM des tubes d'aile imprimés 3D (PLA+ à plat, E = 3,5 GPa) ===")
    print(f"  Contrainte max à 6 g (y = 0 mm)    : {sigma_6g[0]:.1f} MPa (adm. {p.CONTRAINTE_ADM_LONGERON_MPA:.0f} MPa)")
    print(f"  Contrainte jonction y = 200 mm     : {sigma_6g[200]:.1f} MPa (tube Ø12/5)")
    print(f"  Contrainte jonction y = 400 mm     : {sigma_6g[400]:.1f} MPa (tube Ø8)")
    print(f"  Flèche bout d'aile (tubes seuls)   : {w_1g[-1]:.1f} mm à 1 g | {w_6g[-1]:.1f} mm à 6 g")
    print(f"  Masse totale des clés (2 ailes)    : {m_tot:.1f} g (centrale {m_centre:.0f} g + jonctions {m_mid+m_tip:.0f} g + anti-rot. {m_arr:.0f} g)")

    # Figure RDM 2x2
    fig, ax = plt.subplots(2, 2, figsize=(11.5, 7.5))
    ax[0, 0].plot(y_mm, V_6g, lw=2, c="#1f77b4")
    ax[0, 0].set(xlabel="Demi-envergure y (mm)", ylabel="Effort tranchant V (N)", title="Effort tranchant à 6 g")

    ax[0, 1].plot(y_mm, M_6g, lw=2, c="#d62728")
    ax[0, 1].set(xlabel="Demi-envergure y (mm)", ylabel="Moment M (N·m)", title="Moment fléchissant à 6 g")

    ax[1, 0].plot(y_mm, sigma_6g, lw=2, c="#ff7f0e", label="Contrainte σ(y) à 6 g")
    ax[1, 0].axhline(p.CONTRAINTE_ADM_LONGERON_MPA, ls="--", c="r", label=f"Admissible PLA+ à plat ({p.CONTRAINTE_ADM_LONGERON_MPA:.0f} MPa)")
    ax[1, 0].axhline(18.0, ls=":", c="purple", label="Admissible inter-couches si imprimé debout (~18 MPa)")
    ax[1, 0].set(xlabel="Demi-envergure y (mm)", ylabel="Contrainte σ (MPa)", title="Contrainte normale (tubes Ø14/6 -> Ø12/5 -> Ø8)")
    ax[1, 0].legend(fontsize=8)

    ax[1, 1].plot(y_mm, w_1g, lw=2, c="#2ca02c", label=f"Croisière 1 g (saumon {w_1g[-1]:.1f} mm)")
    ax[1, 1].plot(y_mm, w_6g, lw=2, ls="--", c="#9467bd", label=f"Extrême 6 g (saumon {w_6g[-1]:.1f} mm)")
    ax[1, 1].set(xlabel="Demi-envergure y (mm)", ylabel="Flèche verticale δ (mm)", title="Déformée (raideur des tubes seuls, sans peau)")
    ax[1, 1].legend(fontsize=8)

    for a in ax.flat:
        a.axvline(200, ls=":", c="gray", alpha=0.6)
        a.axvline(400, ls=":", c="gray", alpha=0.6)
        a.grid(True, alpha=0.35)

    fig.suptitle("ORION-120 — Dimensionnement RDM des tubes d'ailes imprimés 3D (MTOW 1,10 kg)", fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "diagramme_longeron_rdm.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
