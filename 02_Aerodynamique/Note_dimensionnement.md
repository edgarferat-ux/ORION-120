# Note de dimensionnement préliminaire — ORION-120

| Version | Date | Statut |
|---|---|---|
| 0.1 | 07/11/2026 | Hypothèses initiales, à affiner avec XFLR5 (phase 2) |

Résultats produits par [`run_all.py`](scripts/run_all.py) à partir des hypothèses de [`parametres.py`](scripts/parametres.py).

## 1. Hypothèses

| Paramètre | Valeur | Source / justification |
|---|---|---|
| Masse max au décollage | 1,10 kg | Bilan de masse (§ 5) avec une marge |
| CL max avion | 1,10 | Profil à bas Reynolds sans volets, valeur prudente |
| CD0 | 0,035 | Ordre de grandeur pour un modèle avec pod, poutre et empennage, surfaces imprimées |
| Facteur d'Oswald e | 0,80 | Aile trapézoïdale, allongement modéré |
| Rendement de propulsion | 0,456 | Hélice 0,60 × moteur 0,80 × contrôleur moteur 0,95 |

## 2. Géométrie de l'aile

Aile trapézoïdale : corde de 200 mm à l'emplanture (contrainte du plateau d'impression de 220 mm, exigence EX-06) et de 130 mm au saumon.

| Grandeur | Formule | Valeur |
|---|---|---|
| Surface S | $S = b\,(c_r + c_t)/2$ | 0,198 m² |
| Allongement | $AR = b^2/S$ | 7,27 |
| Effilement | $\lambda = c_t/c_r$ | 0,65 |
| Corde moyenne aéro (CMA) | $\bar c = \tfrac{2}{3} c_r \tfrac{1+\lambda+\lambda^2}{1+\lambda}$ | 167,5 mm (à 279 mm de l'axe) |
| Charge alaire | $m/S$ | 55,6 g/dm² |

## 3. Performances

| Grandeur | Valeur | Exigence |
|---|---|---|
| Vitesse de décrochage $V_s=\sqrt{2W/(\rho S C_{L,max})}$ | **9,0 m/s** (32 km/h) | EX-08 ≤ 10 m/s ✅ |
| Finesse max $\tfrac{1}{2\sqrt{C_{D0}k}}$ | **11,4** à 10,5 m/s (CL = 0,80) | — |
| Croisière à 12 m/s | CL = 0,62 ; CD = 0,056 ; puissance aéro de 11,7 W | EX-09 ✅ |
| Autonomie à 12 m/s (Li-ion 33 Wh, 80 % utilisable, avionique 5 W) | **≈ 52 min** | EX-05 ≥ 30 min ✅ |
| Poussée statique minimale | 660 g | EX-10 |

> [!WARNING]
> L'autonomie est **optimiste** : CD0 et les rendements sont estimés. Un écart de +30 % sur CD0 fait perdre environ 8 min. C'est justement ce que les essais en vol (phase 6) devront mesurer, et ce sera l'un des points forts du rapport : comparer la théorie à la mesure.

## 4. Nombres de Reynolds

| Endroit | à Vs (9 m/s) | à 12 m/s | à 20 m/s |
|---|---|---|---|
| CMA (167 mm) | 103 000 | 138 000 | 229 000 |
| Saumon (130 mm) | 80 000 | 107 000 | 178 000 |

→ Le choix du profil doit se faire entre **Re = 80 000 et 230 000**. À ces nombres de Reynolds, des bulbes de décollement laminaire apparaissent, d'où l'intérêt de profils conçus pour ce régime (SD7037, E387…).

## 5. Bilan de masse prévisionnel

| Sous-ensemble | Masse (g) |
|---|---|
| Aile (LW-PLA + longeron carbone) | 320 |
| Pod + poutre carbone | 200 |
| Empennage en V | 50 |
| Moteur + contrôleur moteur + hélice | 100 |
| Servos (4) | 40 |
| Batterie Li-ion 3S 3000 mAh | 160 |
| Contrôleur de vol + GPS + récepteur | 50 |
| Caméra et émetteur vidéo FPV | 35 |
| Câblage, visserie, divers | 60 |
| **Total estimé** | **1 015** |
| **Marge jusqu'à 1 100 g** | **85 (≈ 8 %)** |

## 6. Empennage en V (coefficients de volume + méthode de Purser et Campbell)

Bras de levier de 0,55 m, coefficient de volume de profondeur de 0,45, coefficient de volume de dérive de 0,035 :

| Grandeur | Valeur |
|---|---|
| Surface de profondeur équivalente | 271 cm² |
| Surface de dérive équivalente | 151 cm² |
| **Surface totale du V** | **423 cm²** (2 × 211 cm²), soit 21 % de l'aile |
| **Angle des panneaux Γ** | **36,7°** par rapport à l'horizontale (≈ 107° entre les deux panneaux) |

## 7. Longeron

Charge extrême 6 g, portance elliptique, tube carbone de Ø8/6 mm :
moment à l'emplanture de 8,2 N·m → contrainte de **240 MPa** pour 600 MPa admissibles → marge de **+150 %** ✅.
L'essai de chargement de l'aile à 6 g (phase 5) confirmera ce résultat.

## 8. Suite (phase 2, XFLR5)

1. Polaires 2D des profils candidats entre Re = 80 000 et 230 000 → choix du profil.
2. Aile 3D (VLM) : répartition de la portance, vrillage pour un décrochage qui commence à l'emplanture et non au saumon.
3. Avion complet : point neutre, centrage pour 10–12 % de marge statique, angle de calage de l'empennage.
4. Stabilité dynamique : oscillation d'incidence, phugoïde, roulis hollandais, mode spiral.
5. Mise à jour de `parametres.py` avec les valeurs XFLR5 (CL max, CD0, e).
