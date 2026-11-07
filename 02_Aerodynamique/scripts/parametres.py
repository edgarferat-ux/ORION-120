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

# --- Aile (trapézoïdale simple, sans flèche au bord de fuite) -----------------
ENVERGURE = 1.20    # m (exigence EX-01)
CORDE_EMPLANTURE = 0.200  # m, limitée par un plateau d'impression de 220 x 220 mm
CORDE_SAUMON = 0.130      # m
CL_MAX = 1.10             # CL max avion à bas Reynolds, sans volets (hypothèse prudente)

# --- Polaire de traînée (hypothèses à affiner avec XFLR5 puis en essais) -----
CD0 = 0.035         # traînée parasite : avion imprimé avec pod, poutre, empennage en V
OSWALD = 0.80       # facteur d'Oswald e

# --- Empennage en V -----------------------------------------------------------
BRAS_LEVIER_EMPENNAGE = 0.55  # m, entre le foyer de l'aile (25 % de la CMA) et celui de l'empennage
VH = 0.45                     # coefficient de volume de la profondeur (valeurs usuelles : 0,35 à 0,50)
VV = 0.035                    # coefficient de volume de la dérive (valeurs usuelles : 0,02 à 0,04)

# --- Propulsion / énergie -----------------------------------------------------
RENDEMENT_HELICE = 0.60
RENDEMENT_MOTEUR = 0.80
RENDEMENT_CONTROLEUR = 0.95
PUISSANCE_AVIONIQUE_W = 5.0   # contrôleur de vol, GPS, caméra et émetteur vidéo FPV, récepteur
ENERGIE_BATTERIE_WH = 33.3    # Li-ion 3S1P 3000 mAh (option de référence)
DECHARGE_UTILE = 0.80         # on ne vide jamais la batterie à 100 %
POUSSEE_SUR_POIDS = 0.60      # minimum pour un lancer à la main sûr

# --- Structure ----------------------------------------------------------------
FACTEUR_CHARGE_LIMITE = 4.0
COEF_SECURITE = 1.5           # charge extrême = 1,5 x charge limite
LONGERON_D_EXT_MM = 8.0       # tube carbone pultrudé
LONGERON_D_INT_MM = 6.0
CONTRAINTE_ADM_CARBONE_MPA = 600.0  # valeur prudente (rupture typique supérieure à 1000 MPa)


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
