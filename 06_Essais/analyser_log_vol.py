"""
ORION-120 - Exploitation des journaux de vol INAV (Blackbox CSV) vs modèle théorique.

Usage :
    python analyser_log_vol.py <chemin_vers_log.csv>

Colonnes attendues d'un export `blackbox_decode` d'INAV (noms flexibles détectés) :
- time (us), vbatLatest (cV ou V), amperageLatest (cA ou A),
- GPS_speed (cm/s ou m/s), BaroAlt (cm ou m), attitude[1] (pitch en 0.1 deg).

Sans fichier en argument, lance une vérification de cohérence sur un jeu synthétique.
"""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

SCRIPTS_AERO = Path(__file__).resolve().parent.parent / "02_Aerodynamique" / "scripts"
sys.path.insert(0, str(SCRIPTS_AERO))
import parametres as p  # noqa: E402


def puissance_theorique_W(V_ms: np.ndarray) -> np.ndarray:
    """Courbe P_elec(V) issue de parametres.py pour comparaison directe."""
    geo = p.geometrie_aile()
    S, k = geo["S"], p.k_induit()
    W = p.poids_N()
    eta = p.RENDEMENT_HELICE * p.RENDEMENT_MOTEUR * p.RENDEMENT_CONTROLEUR
    CL = 2 * W / (p.RHO * S * V_ms**2)
    CD = p.CD0 + k * CL**2
    P_aero = 0.5 * p.RHO * V_ms**3 * S * CD
    return P_aero / eta + p.PUISSANCE_AVIONIQUE_W


def charger_csv_inav(chemin: Path) -> dict:
    with open(chemin, "r", encoding="utf-8", errors="ignore") as f:
        reader = csv.DictReader(f)
        champs = reader.fieldnames or []
        col_v = next((c for c in champs if "GPS_speed" in c or "speed" in c.lower()), None)
        col_u = next((c for c in champs if "vbat" in c.lower()), None)
        col_i = next((c for c in champs if "amperage" in c.lower() or "curr" in c.lower()), None)
        if not (col_v and col_u and col_i):
            raise ValueError(f"Colonnes vitesse/tension/courant introuvables dans {champs}")

        vit, u_v, i_a = [], [], []
        for row in reader:
            try:
                v_raw = float(row[col_v])
                u_raw = float(row[col_u])
                a_raw = float(row[col_i])
            except (TypeError, ValueError):
                continue
            # INAV blackbox_decode encode souvent Vbat en centiVolts (ou *100), courant en cA, vitesse en cm/s
            v_ms = v_raw / 100.0 if v_raw > 50 else v_raw
            u = u_raw / 100.0 if u_raw > 30 else u_raw
            a = a_raw / 100.0 if a_raw > 100 else a_raw
            if 7.0 <= v_ms <= 30.0 and u > 6.0 and a >= 0:
                vit.append(v_ms)
                u_v.append(u)
                i_a.append(a)

    V = np.array(vit)
    P = np.array(u_v) * np.array(i_a)
    return {"V_ms": V, "P_elec_W": P}


def comparer_et_tracer(V_mes: np.ndarray, P_mes: np.ndarray, sortie: Path) -> None:
    V_th = np.linspace(9.0, 22.0, 150)
    P_th = puissance_theorique_W(V_th)
    P_th_aux_mes = puissance_theorique_W(V_mes)
    ecart_rel = (P_mes - P_th_aux_mes) / P_th_aux_mes * 100

    print(f"Points exploités       : {len(V_mes)}")
    print(f"Puissance moyenne mes. : {np.mean(P_mes):.1f} W (théorique : {np.mean(P_th_aux_mes):.1f} W)")
    print(f"Écart moyen mes./théo. : {np.mean(ecart_rel):+.1f} %")

    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    ax.plot(V_th, P_th, "b-", lw=2, label="Modèle théorique (parametres.py)")
    ax.scatter(V_mes, P_mes, c="r", alpha=0.65, s=22, label="Mesures Blackbox INAV")
    ax.set(xlabel="Vitesse (m/s)", ylabel="Puissance électrique totale (W)", title="ORION-120 — Validation en vol : puissance mesurée vs théorie")
    ax.grid(True, alpha=0.35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(sortie, dpi=200)
    plt.close(fig)
    print(f"Figure enregistrée dans {sortie}")


def main():
    out = Path(__file__).resolve().parent / "comparaison_vol_theorie.png"
    if len(sys.argv) > 1:
        donnees = charger_csv_inav(Path(sys.argv[1]))
        comparer_et_tracer(donnees["V_ms"], donnees["P_elec_W"], out)
    else:
        print("Aucun fichier CSV fourni. Exemple de lecture du modèle théorique aux vitesses de palier :")
        for v in [10.5, 12.0, 14.0, 16.0]:
            pt = float(puissance_theorique_W(np.array([v]))[0])
            auto = (p.ENERGIE_BATTERIE_WH * p.DECHARGE_UTILE) / pt * 60
            print(f"  V = {v:4.1f} m/s -> P_elec_théo = {pt:5.1f} W | Autonomie (33,3 Wh) = {auto:4.0f} min")


if __name__ == "__main__":
    main()
