"""
ORION-120 - Extraction et analyse des résultats réels de XFLR5 (ORION120_aero.xfl).

Lit directement les polaires 2D (XFoil) et la polaire 3D (VLM2) enregistrées dans
02_Aerodynamique/xflr5/ORION120_aero.xfl, exporte des fichiers CSV propres dans
02_Aerodynamique/resultats/, calcule le point neutre exact X_NP, la marge statique
et le calage d'équilibrage (trim), puis génère les figures comparatives.
"""
import math
import struct
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import parametres as p

AERO_DIR = Path(__file__).resolve().parent.parent
XFL_PATH = AERO_DIR / "xflr5" / "ORION120_aero.xfl"
OP_PATH = AERO_DIR / "xflr5" / "OpPoint_3.5deg.txt"
RESULTATS = AERO_DIR / "resultats"
RESULTATS.mkdir(exist_ok=True)


def extraire_polaires_2d(data: bytes) -> dict:
    """Extrait les 7 polaires 2D stockées dans ORION120_aero.xfl (format Qt QDataStream BE)."""
    specs = [
        ("CLARK Y", 140000.0, 819157, 821637),
        ("E387", 140000.0, 821637, 824023),
        ("MH 32", 140000.0, 824023, 826423),
        ("NACA 0009 (80k)", 80000.0, 826423, 829083),
        ("NACA 0009 (100k)", 100000.0, 829083, 831743),
        ("SD7037 (80k)", 80000.0, 831743, 834323),
        ("SD7037 (140k)", 140000.0, 834323, 837699),
    ]
    resultats = {}
    for nom, re_cible, debut, fin in specs:
        hits = [
            off for off in range(debut, fin - 8)
            if abs(struct.unpack(">d", data[off:off + 8])[0] - re_cible) < 1.0
        ]
        arr_re = next((h for h in hits if (h + 88) in hits), None)
        if arr_re is None:
            continue
        pos = arr_re - 72
        lignes = []
        while pos + 88 <= fin:
            alpha, cd, cdp, cl, cm, top_xtr, bot_xtr, _, _, re_v, xcp = struct.unpack(
                ">11d", data[pos:pos + 88]
            )
            if abs(re_v - re_cible) > 1.0 or not (-20 <= alpha <= 30):
                break
            lignes.append((alpha, cl, cd, cdp, cm, top_xtr, bot_xtr, xcp))
            pos += 88
        resultats[nom] = np.array(
            lignes,
            dtype=[
                ("alpha", float), ("CL", float), ("CD", float), ("CDp", float),
                ("Cm", float), ("TopXtr", float), ("BotXtr", float), ("XCp", float),
            ],
        )
    return resultats


def extraire_polaire_3d(data: bytes) -> np.ndarray:
    """Extrait les 21 points de la polaire VLM2 (0° à 10° par pas de 0,5°)."""
    start0 = 7423 - 7 * 288
    lignes = []
    for i in range(21):
        b = start0 + i * 288
        alpha = struct.unpack(">d", data[b:b + 8])[0]
        qinf = struct.unpack(">d", data[b + 16:b + 24])[0]
        cl = struct.unpack(">d", data[b + 32:b + 40])[0]
        cdi = struct.unpack(">d", data[b + 48:b + 56])[0]
        cm = struct.unpack(">d", data[b + 64:b + 72])[0]
        xcp = struct.unpack(">d", data[b + 120:b + 128])[0]
        bend = struct.unpack(">d", data[b + 144:b + 152])[0]
        lignes.append((alpha, qinf, cl, cdi, cm, xcp, bend))
    return np.array(
        lignes,
        dtype=[
            ("alpha", float), ("V", float), ("CL", float), ("CDi", float),
            ("Cm", float), ("XCP", float), ("Bend", float),
        ],
    )


def extraire_distribution_envergure(op_path: Path) -> np.ndarray:
    """Lit la répartition en envergure de l'aile dans OpPoint_3.5deg.txt."""
    lignes = []
    dans_aile = False
    for line in op_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if line.strip() == "Main Wing":
            dans_aile = True
            continue
        if dans_aile:
            if line.strip().startswith("Elevator"):
                break
            parts = line.split()
            if len(parts) >= 12:
                try:
                    lignes.append((float(parts[0]), float(parts[1]), float(parts[3]), float(parts[11])))
                except ValueError:
                    pass
    return np.array(lignes, dtype=[("y", float), ("chord", float), ("Cl", float), ("BM", float)])


def exporter_csv(polaires_2d: dict, polaire_3d: np.ndarray) -> None:
    for nom, arr in polaires_2d.items():
        safe = nom.replace(" ", "_").replace("(", "").replace(")", "")
        header = "alpha_deg,CL,CD,CDp,Cm,TopXtr,BotXtr,XCp"
        np.savetxt(RESULTATS / f"xflr5_2D_{safe}.csv", arr, delimiter=",", header=header, comments="", fmt="%.6f")

    header_3d = "alpha_deg,V_ms,CL,CDi,Cm_XCG65mm,XCP_m,Bending_Nm"
    np.savetxt(RESULTATS / "xflr5_3D_VLM2_12ms.csv", polaire_3d, delimiter=",", header=header_3d, comments="", fmt="%.6f")


def tracer_comparaison_2d(polaires_2d: dict) -> None:
    candidats = ["SD7037 (140k)", "MH 32", "CLARK Y", "E387"]
    couleurs = {"SD7037 (140k)": "#1f77b4", "MH 32": "#17becf", "CLARK Y": "#8c564b", "E387": "#2ca02c"}

    fig, axes = plt.subplots(2, 2, figsize=(12, 8.5))
    for nom in candidats:
        arr = polaires_2d[nom]
        c = couleurs[nom]
        lw = 2.4 if "SD7037" in nom else 1.6
        ld = arr["CL"] / arr["CD"]
        endur = (np.maximum(arr["CL"], 0) ** 1.5) / arr["CD"]

        axes[0, 0].plot(arr["CD"], arr["CL"], label=nom, color=c, lw=lw)
        axes[0, 1].plot(arr["alpha"], arr["CL"], label=nom, color=c, lw=lw)
        axes[1, 0].plot(arr["CL"], ld, label=nom, color=c, lw=lw)
        axes[1, 1].plot(arr["CL"], endur, label=nom, color=c, lw=lw)

    axes[0, 0].axhline(0.62, ls=":", c="gray", label="CL croisière (~0,62)")
    axes[0, 0].set(xlabel="CD", ylabel="CL", title="Polaire de traînée (Re = 140 000)")
    axes[0, 1].set(xlabel="Incidence α (°)", ylabel="CL", title="Courbe de portance CL(α)")
    axes[1, 0].axvline(0.62, ls=":", c="gray", label="CL croisière (~0,62)")
    axes[1, 0].set(xlabel="CL", ylabel="Finesse Cl / Cd", title="Finesse 2D en fonction de CL")
    axes[1, 1].axvline(0.62, ls=":", c="gray", label="CL croisière (~0,62)")
    axes[1, 1].set(xlabel="CL", ylabel="Cl^1,5 / Cd", title="Critère d'endurance (autonomie)")

    for ax in axes.flat:
        ax.grid(True, alpha=0.35)
        ax.legend(fontsize=8)

    fig.suptitle("ORION-120 — Comparaison des profils sous XFLR5 / XFoil (Re = 140 000, Ncrit = 9)", fontsize=12)
    fig.tight_layout()
    fig.savefig(RESULTATS / "comparaison_profils_2d_Re140k.png", dpi=200)
    plt.close(fig)


def tracer_analyse_3d(polaire_3d: np.ndarray, span_wing: np.ndarray) -> dict:
    geo = p.geometrie_aile()
    cma = geo["CMA"]
    S = geo["S"]
    AR = geo["AR"]
    W = p.poids_N()

    # Calcul exact du point neutre X_NP depuis la pente linéaire dCm/dCL (autour de X_CG_xfl = 0,065 m)
    x_cg_xfl = 0.065
    dCm_dCL, cm0_cl0 = np.polyfit(polaire_3d["CL"], polaire_3d["Cm"], 1)
    x_np = x_cg_xfl - cma * dCm_dCL
    ms_xfl = (x_np - x_cg_xfl) / cma * 100

    # Centrage recommandé pour respecter EX-11 (8 % <= MS <= 15 %, cible 12 %)
    x_cg_reco = x_np - 0.12 * cma
    ms_reco = (x_np - x_cg_reco) / cma * 100
    cm_reco = polaire_3d["Cm"] + polaire_3d["CL"] * (x_cg_reco - x_cg_xfl) / cma

    # Point de vol en palier à 12 m/s pour M = 1,10 kg
    cl_croisiere = 2 * W / (p.RHO * S * 12.0**2)
    alpha_croisiere = float(np.interp(cl_croisiere, polaire_3d["CL"], polaire_3d["alpha"]))
    cm_crois_reco = float(np.interp(cl_croisiere, polaire_3d["CL"], cm_reco))

    # Facteur d'Oswald inviscide VLM2 (aile + empennage V)
    k_vlm, _ = np.polyfit(polaire_3d["CL"] ** 2, polaire_3d["CDi"], 1)
    e_vlm = 1.0 / (math.pi * AR * k_vlm)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))

    # 1. Portance 3D CL(alpha)
    axes[0].plot(polaire_3d["alpha"], polaire_3d["CL"], "o-", ms=3.5, label="VLM2 (Orion-120)")
    axes[0].axhline(cl_croisiere, ls="--", c="r", label=f"Croisière 12 m/s (CL={cl_croisiere:.2f}, α={alpha_croisiere:.1f}°)")
    axes[0].set(xlabel="Incidence α (°)", ylabel="CL avion", title="Portance 3D (VLM2 à 12 m/s)")
    axes[0].grid(True, alpha=0.35); axes[0].legend(fontsize=8)

    # 2. Stabilité longitudinale Cm(CL)
    axes[1].plot(polaire_3d["CL"], polaire_3d["Cm"], label=f"X_CG = 65 mm (XFLR5) -> MS = {ms_xfl:.1f} %")
    axes[1].plot(polaire_3d["CL"], cm_reco, "--", lw=2, label=f"X_CG = {x_cg_reco*1000:.0f} mm (recommandé) -> MS = {ms_reco:.1f} %")
    axes[1].axhline(0, c="k", lw=0.8)
    axes[1].axvline(cl_croisiere, ls=":", c="r", label=f"CL croisière = {cl_croisiere:.2f}")
    axes[1].set(xlabel="CL avion", ylabel="Cm", title=f"Stabilité (X_NP = {x_np*1000:.1f} mm)")
    axes[1].grid(True, alpha=0.35); axes[1].legend(fontsize=8)

    # 3. Répartition en envergure à alpha = 3,5° (effet du vrillage -1,5°)
    y = span_wing["y"]
    cl_loc = span_wing["Cl"]
    # Elliptique idéale de même portance totale (aire Cl*c)
    portance_norm = np.trapezoid(cl_loc * span_wing["chord"], y)
    cl_ell = (4 * portance_norm / (math.pi * p.ENVERGURE)) * np.sqrt(np.maximum(0, 1 - (y / 0.6) ** 2)) / span_wing["chord"]
    axes[2].plot(y * 1000, cl_loc, "b-", lw=2, label="Cl local réel (vrillage -1,5°)")
    axes[2].plot(y * 1000, cl_ell, "g--", lw=1.4, label="Distribution elliptique équivalente")
    axes[2].set(xlabel="Envergure y (mm)", ylabel="Cl local", title="Répartition portance (α = 3,5°)")
    axes[2].grid(True, alpha=0.35); axes[2].legend(fontsize=8)

    fig.suptitle(f"ORION-120 — Analyse 3D XFLR5 VLM2 (MTOW {p.MTOW_KG} kg, e_VLM2 = {e_vlm:.2f})", fontsize=12)
    fig.tight_layout()
    fig.savefig(RESULTATS / "analyse_3d_stabilite_trim.png", dpi=200)
    plt.close(fig)

    return {
        "X_NP_mm": x_np * 1000,
        "MS_65mm_pct": ms_xfl,
        "X_CG_reco_mm": x_cg_reco * 1000,
        "MS_reco_pct": ms_reco,
        "CL_croisiere": cl_croisiere,
        "alpha_croisiere_deg": alpha_croisiere,
        "Cm_crois_65": float(np.interp(cl_croisiere, polaire_3d["CL"], polaire_3d["Cm"])),
        "Cm_crois_reco": cm_crois_reco,
        "e_VLM2": e_vlm,
    }


def main():
    data = XFL_PATH.read_bytes()
    polaires_2d = extraire_polaires_2d(data)
    polaire_3d = extraire_polaire_3d(data)
    span_wing = extraire_distribution_envergure(OP_PATH)

    exporter_csv(polaires_2d, polaire_3d)
    tracer_comparaison_2d(polaires_2d)
    stats = tracer_analyse_3d(polaire_3d, span_wing)

    print("\n=== XFLR5 2D (Re = 140 000, Ncrit = 9) ===")
    for nom in ["SD7037 (140k)", "MH 32", "CLARK Y", "E387"]:
        arr = polaires_2d[nom]
        ld = arr["CL"] / arr["CD"]
        end = (np.maximum(arr["CL"], 0) ** 1.5) / arr["CD"]
        i_ld = int(np.argmax(ld))
        i_cl = int(np.argmax(arr["CL"]))
        i_cr = int(np.argmin(np.abs(arr["CL"] - 0.62)))
        print(
            f"  {nom:<15} CLmax={arr['CL'][i_cl]:.3f}@{arr['alpha'][i_cl]:.1f}° | "
            f"(Cl/Cd)max={ld[i_ld]:.1f}@CL={arr['CL'][i_ld]:.2f} | "
            f"EndurMax={np.max(end):.1f} | "
            f"crois(CL={arr['CL'][i_cr]:.2f}): Cd={arr['CD'][i_cr]:.5f}, Cl/Cd={ld[i_cr]:.1f}, Cm={arr['Cm'][i_cr]:.4f}"
        )

    print("\n=== XFLR5 3D VLM2 (Orion-120, V = 12 m/s) ===")
    for k, v in stats.items():
        print(f"  {k:<22} {v:.3f}")


if __name__ == "__main__":
    main()
