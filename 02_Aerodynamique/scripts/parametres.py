"""
ORION-120 - Paramètres de conception (source unique de vérité).

Toute valeur utilisée dans les calculs DOIT venir de ce fichier.
Quand une hypothèse change, on la modifie ici, on relance `run_all.py`
et on trace le changement dans 00_Gestion_Projet/Journal_de_bord.md.
"""
import math

# --- Constantes physiques (atmosphère standard, niveau de la mer) -------------
G = 9.81            # m/s²
RHO = 1.225         # kg/m³
NU = 1.46e-5        # m²/s, viscosité cinématique de l'air à 15 °C

# --- Masse --------------------------------------------------------------------
MTOW_KG = 1.10      # masse max au décollage visée (exigence EX-03)

# --- Aile (trapézoïdale simple, profil SD7037, vrillage -1,5° au saumon) ------
ENVERGURE = 1.20          # m (exigence EX-01)
CORDE_EMPLANTURE = 0.200  # m, limitée par un plateau d'impression de 220 x 220 mm
CORDE_SAUMON = 0.130      # m
VRILLAGE_SAUMON_DEG = -1.5
CL_MAX = 1.10             # CL max avion à bas Reynolds (SD7037 2D = 1,26 ; prudent 3D = 1,10)

# --- Polaire de traînée et centrage (cohérents avec XFLR5 + trainee_parasite) -
CD0 = 0.035         # traînée parasite vérifiée par décomposition analytique (~0,034)
OSWALD = 0.80       # facteur d'Oswald avion (Raymer : 0,83 ; VLM2 inviscide : 1,02)
X_NP_M = 0.1003     # point neutre mesuré sous XFLR5 VLM2 (dCm/dCL = -0,211)
X_CG_M = 0.0800     # centrage visé pour 12,1 % de marge statique (EX-11 : 8 à 15 %)
CALAGE_EMPENNAGE_DEG = -2.2  # calage négatif estimé pour équilibrer Cm = 0 en croisière

# --- Empennage en V (NACA 0009) -----------------------------------------------
BRAS_LEVIER_EMPENNAGE = 0.55  # m, entre le quart avant de l'aile et la base du V
VH = 0.45                     # coefficient de volume de la profondeur (0,35 à 0,50)
VV = 0.035                    # coefficient de volume de la dérive (0,02 à 0,04)

# --- Propulsion / énergie / avionique -----------------------------------------
RENDEMENT_HELICE = 0.60
RENDEMENT_MOTEUR = 0.80
RENDEMENT_CONTROLEUR = 0.95
PUISSANCE_AVIONIQUE_W = 10.0  # FC + ELRS + GPS + 4 servos + caméra/VTX (~9,8 W, Architecture_Avionique.md)
ENERGIE_BATTERIE_WH = 33.3    # Li-ion 3S1P 3000 mAh (référence) ; 46,6 Wh en 3S1P 4200 mAh P42A
DECHARGE_UTILE = 0.80         # on ne vide jamais une batterie Li-ion à 100 %
POUSSEE_SUR_POIDS = 0.60      # minimum pour un lancer à la main sûr

# --- Structure : tubes/clés d'ailes imprimés en 3D (sans tube carbone) --------
FACTEUR_CHARGE_LIMITE = 4.0
COEF_SECURITE = 1.5           # charge extrême = 1,5 x charge limite (6 g)

# Tube principal imprimé à plat en PLA+ (à 25-30 % de corde, étagé selon les 3 tronçons)
LONGERON_D_EXT_MM = 14.0      # tronçon emplanture (y = 0)
LONGERON_D_INT_MM = 6.0
LONGERON_MID_D_EXT_MM = 12.0  # jonction y = 200 mm
LONGERON_MID_D_INT_MM = 5.0
LONGERON_TIP_D_EXT_MM = 8.0   # jonction y = 400 mm (plein)
LONGERON_TIP_D_INT_MM = 0.0
LONGERON_TUBE_ARRIERE_D_MM = 8.0  # 2e tube anti-rotation à 55-60 % de corde

CONTRAINTE_ADM_LONGERON_MPA = 45.0   # PLA+ imprimé à plat (couches alignées en envergure)
MODULE_YOUNG_LONGERON_MPA = 3500.0   # module d'élasticité E du PLA+
RHO_PLA_KG_M3 = 1240.0


# --- Grandeurs dérivées -------------------------------------------------------
def geometrie_aile():
    b, cr, ct = ENVERGURE, CORDE_EMPLANTURE, CORDE_SAUMON
    lam = ct / cr
    S = b * (cr + ct) / 2
    AR = b**2 / S
    cma = (2 / 3) * cr * (1 + lam + lam**2) / (1 + lam)
    y_cma = (b / 6) * (1 + 2 * lam) / (1 + lam)
    return {"S": S, "AR": AR, "effilement": lam, "CMA": cma, "y_CMA": y_cma}


def poids_N():
    return MTOW_KG * G


def k_induit():
    return 1 / (math.pi * OSWALD * geometrie_aile()["AR"])


def inertie_tube(d_ext_mm: float, d_int_mm: float = 0.0) -> float:
    return math.pi * (d_ext_mm**4 - d_int_mm**4) / 64.0
