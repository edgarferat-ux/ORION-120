# ORION-120 — Drone d'observation à voilure fixe imprimé en 3D

> Projet personnel d'ingénierie : conception, dimensionnement aérodynamique, fabrication et essais en vol d'un drone FPV d'endurance de 1,2 m d'envergure.

**Auteur :** Edgar Ferat · **Début :** novembre 2026 · **Statut :** Phases 0–2 validées (PDR) · Phase 3 (CAO SolidWorks) en cours · [`Plan d'action`](00_Gestion_Projet/Plan_Action_Projet.md)

---

## Objectif

Concevoir **de A à Z** un avion monoplan imprimé en 3D, capable de voler **au moins 30 min** en vol FPV (pilotage par retour vidéo), en suivant une démarche d'ingénieur : cahier des charges chiffré → choix de conception justifiés → étude aéro complète → fabrication → essais en vol qui confrontent la théorie à la mesure.

## Architecture retenue

| Élément | Choix | Justification |
|---|---|---|
| Configuration | Monoplan aile haute, cabine + poutre | Stabilité, champ de vision dégagé pour la caméra |
| Empennage | En V (NACA 0009, dièdre 37°, calage −2,2°) | 2 gouvernes au lieu de 3, moins de masse et de traînée |
| Propulsion | Électrique, hélice propulsive (à l'arrière) | Champ de vision de la caméra dégagé |
| Structure | LW-PLA + **clés d'ailes imprimées 3D en PLA+** (sans carbone) | Imprimable sur plateau 220 mm, réparable, validée en flexion à 6 g |
| Avionique | Matek F405-WING-V2 (INAV) + GPS/boussole M10Q-5883 + ELRS | Vol stabilisé, lancement sécurisé, retour au départ par GPS |

Détails : [Matrices de décision](01_Etude_Preliminaire/Matrice_decision.md) · [Composants et prix](00_Gestion_Projet/Composants_et_Prix.md)

## Résultats clés (Python + XFLR5 v6.62)

| Grandeur | Valeur |
|---|---|
| Envergure / surface alaire | 1,20 m / 19,8 dm² (allongement 7,27, CMA 167,5 mm) |
| Profil retenu (XFLR5 Re = 140k) | **SD7037** ($C_l/C_d = 55,4$ en croisière, max $64,5$, vrillage $-1,5^\circ$) |
| Vitesse de décrochage (à 1,10 kg) | 9,0 m/s (32 km/h) |
| Croisière à 12 m/s (1,10 kg) | $C_L = 0,618$ ($\alpha = 4,7^\circ$) · $C_{D0} = 0,033$ (retenu 0,035) · finesse max 11,4 |
| Stabilité & centrage (VLM2) | Point neutre $X_{NP} = 100,3\text{ mm}$ → centrage **$X_{CG} = 80\text{ mm}$** (marge statique **12,0 %**) |
| Autonomie théorique (avionique 10 W) | ≈ 46 min (3S 3000 mAh) / ≈ 62 min (3S 4200 mAh P42A, *à confirmer en vol*) |
| Structure ailes (PLA+ à plat, 6 g) | Tubes étagés $\varnothing 14/6 \to 12/5 \to 8\text{ mm}$, $\sigma_{\max} = 31,7\text{ MPa}$ (**marge +42 %**) |

Détails : [Note de dimensionnement](02_Aerodynamique/Note_dimensionnement.md) · [Synthèse XFLR5](02_Aerodynamique/Synthese_Aero_XFLR5.md) · [Note Structure](04_Structure/Note_Structure_Impression3D.md)

## Organisation du dépôt

```
ORION-120/
├── 00_Gestion_Projet/      Cahier des charges, planning, budget, composants, AMDEC, plan d'action
├── 01_Etude_Preliminaire/  Benchmark existant, matrices de décision
├── 02_Aerodynamique/       Scripts Python, XFLR5 (2D/3D), profils, figures et synthèses
├── 03_CAO/                 Courbes XYZ SolidWorks, checklist cotes, tutoriel et modèles 3D
├── 04_Structure/           Calculs RDM (tubes imprimés 3D), paramètres d'impression, éprouvettes
├── 05_Avionique/           Schéma de câblage Matek F405-WING, bilan puissance, guide INAV
├── 06_Essais/              Protocoles sol/vol et analyseur Python de logs Blackbox
├── 07_Rapport/             Plan et squelette LaTeX du rapport technique
└── 08_Communication/       Fiche de synthèse ingénierie (CV / portfolio)
```

## Relancer les calculs

```bash
pip install -r requirements.txt
cd 02_Aerodynamique/scripts
python run_all.py
python ../../04_Structure/calcul_tube_imprime.py
```

Toutes les hypothèses sont centralisées dans [`parametres.py`](02_Aerodynamique/scripts/parametres.py).

## Outils

Python (NumPy, Matplotlib) · XFLR5 (XFoil, VLM2) · Dassault Systèmes SolidWorks · Slicer 3D · INAV Configurator · LaTeX · Git / GitHub
