# Note de dimensionnement préliminaire — ORION-120

| Version | Date | Statut |
|---|---|---|
| 0.1 | 07/11/2026 | Hypothèses initiales |
| 0.2 | 20/11/2026 | Recalibrée : avionique à 10 W, bilan CD0 analytique, clés d'ailes imprimées 3D, centrage XFLR5 |

Résultats produits par [`run_all.py`](scripts/run_all.py) à partir des hypothèses centralisées dans [`parametres.py`](scripts/parametres.py).

## 1. Hypothèses

| Paramètre | Valeur | Source / justification |
|---|---|---|
| Masse max au décollage (EX-03) | 1,10 kg | Cible initiale ; voir § 5 pour l'impact batterie 4200 mAh / clés imprimées |
| CL max avion | 1,10 | SD7037 donne 1,26 en 2D à Re=140k ; 1,10 est prudent en 3D sans volets |
| CD0 | 0,035 | Vérifié par [`trainee_parasite.py`](scripts/trainee_parasite.py) : somme analytique = 0,0326 |
| Facteur d'Oswald e | 0,80 | Raymer : 0,83 (aile + empennage V donne e = 1,02 en inviscide VLM2) |
| Rendement de propulsion | 0,456 | Hélice 0,60 × moteur 0,80 × contrôleur moteur 0,95 |
| Puissance avionique moyenne | 10,0 W | Cohérent avec le bilan électrique de [`Architecture_Avionique.md`](../05_Avionique/Architecture_Avionique.md) (~9,8 W) |

## 2. Géométrie de l'aile (SD7037, vrillage −1,5° au saumon)

Aile trapézoïdale : corde de 200 mm à l'emplanture (contrainte du plateau d'impression de 220 mm, exigence EX-06) et de 130 mm au saumon, recul de 17,5 mm au saumon pour garder l'axe du longeron à 25 % de corde strictement rectiligne.

| Grandeur | Formule | Valeur |
|---|---|---|
| Surface S | $S = b\,(c_r + c_t)/2$ | 0,198 m² |
| Allongement | $AR = b^2/S$ | 7,27 |
| Effilement | $\lambda = c_t/c_r$ | 0,65 |
| Corde moyenne aéro (CMA) | $\bar c = \tfrac{2}{3} c_r \tfrac{1+\lambda+\lambda^2}{1+\lambda}$ | 167,5 mm (à 279 mm de l'axe) |
| Charge alaire (à 1,10 kg) | $m/S$ | 55,6 g/dm² |

## 3. Performances (à M = 1,10 kg, avionique 10 W)

| Grandeur | Valeur | Exigence |
|---|---|---|
| Vitesse de décrochage $V_s=\sqrt{2W/(\rho S C_{L,max})}$ | **8,99 m/s** (32 km/h) | EX-08 ≤ 10 m/s ✅ |
| Finesse max $\tfrac{1}{2\sqrt{C_{D0}k}}$ | **11,4** à 10,5 m/s (CL = 0,80) | — |
| Croisière à 12 m/s | CL = 0,62 ; CD = 0,056 ; puissance aéro 11,7 W (élec. totale ≈ 35,7 W) | EX-09 ✅ |
| Autonomie théorique max (V ≥ 1,3 Vs) avec pack 3S 3000 mAh (33,3 Wh) | **≈ 46 min** à 11,7 m/s | EX-05 ≥ 30 min ✅ |
| Autonomie théorique à 12 m/s avec pack 3S 4200 mAh (46,6 Wh) | **≈ 62 min** | EX-05 ✅ |
| Poussée statique minimale | 660 g | EX-10 |

![Performances et autonomie](resultats/performances.png)

## 4. Décomposition analytique de la traînée parasite (V = 12 m/s)

Calculée dans [`trainee_parasite.py`](scripts/trainee_parasite.py) à partir des polaires XFLR5 2D et de la méthode de Raymer :

| Poste | Contribution CD0 | Part |
|---|---|---|
| Aile (SD7037 + majoration +20 % stries/joints 3D) | 0,0156 | 47,9 % |
| Fuselage pod (frottement turbulent + forme + caméra FPV) | 0,0074 | 22,8 % |
| Interférences, guignols, antennes, moteur/hélice repliée | 0,0055 | 16,9 % |
| Empennage en V (NACA 0009, $S_V = 423\text{ cm}^2$) | 0,0031 | 9,4 % |
| Poutre arrière | 0,0010 | 3,0 % |
| **Total CD0 estimé** | **0,0326** | **100 %** |

→ La valeur `CD0 = 0,035` retenue dans `parametres.py` inclut une petite marge conservatrice (+7 %).

## 5. Nombres de Reynolds

| Endroit | à Vs (9 m/s) | à 12 m/s | à 20 m/s |
|---|---|---|---|
| CMA (167,5 mm) | 103 000 | 138 000 | 229 000 |
| Saumon (130 mm) | 80 000 | 107 000 | 178 000 |

## 6. Bilan de masse prévisionnel actualisé (sans tubes carbone d'aile)

| Sous-ensemble | Config. Réf. (3S 3000 mAh) | Config. P42A (3S 4200 mAh) |
|---|---|---|
| Aile LW-PLA (230 g) + clés d'ailes imprimées PLA+ (119 g) | 349 g | 349 g |
| Fuselage pod + poutre arrière (PLA/LW-PLA) | 225 g | 225 g |
| Empennage en V (LW-PLA + guignols) | 50 g | 50 g |
| Moteur + ESC 40 A + hélice repliable | 105 g | 105 g |
| Servos (2× EMAX ES3352 + 2× 9 g) | 45 g | 45 g |
| Contrôleur de vol Matek F405 + GPS M10Q + RP1 | 36 g | 36 g |
| Caméra + émetteur vidéo FPV (analogique / Walksnail) | 30 g | 30 g |
| Câblage, visserie, colle, divers | 60 g | 60 g |
| Batterie | 160 g (3S 3000) | 215 g (3S 4200 P42A) |
| **Total estimé** | **1 060 g** ✅ (marge 40 g) | **1 115 g** *(+15 g sur EX-03)* |

> [!NOTE]
> Si l'on choisit la batterie **3S1P 4200 mAh** (1 115 g) ou **4S1P 4200 mAh** (1 205 g avec moteur 2814), il faudra relever EX-03 à **1 200 g** ou **1 250 g** lors de la revue CDR. La vitesse de décrochage reste ≤ 9,4 m/s (EX-08 respectée jusqu'à 1 360 g).

## 7. Empennage en V (Purser & Campbell) et Structure (tubes imprimés 3D)

- **Empennage en V (bras de levier 0,55 m) :** $S_h = 271\text{ cm}^2$, $S_v = 151\text{ cm}^2$, **$S_V = 423\text{ cm}^2$** (2 × 211 cm²), dièdre **$\Gamma = 36,7^\circ$** (107° d'ouverture).
- **Clés d'ailes imprimées en 3D (sans carbone) :** tubes en **PLA+ imprimés à plat** (couches alignées dans l'envergure), étagés sur les 3 tronçons :
  - Emplanture ($y = 0$) : $\varnothing 14/6\text{ mm}$ → $M = 8,24\text{ N}\cdot\text{m}$ → $\sigma = 31,7\text{ MPa}$ pour 45 MPa admissibles (**marge +42 %**).
  - Jonction $y = 200\text{ mm}$ : $\varnothing 12/5\text{ mm}$ → $\sigma = 19,0\text{ MPa}$ (**marge +137 %**).
  - Jonction $y = 400\text{ mm}$ : $\varnothing 8\text{ mm}$ plein → $\sigma = 11,5\text{ MPa}$ (**marge +292 %**).
  - Détails complets (déformée, méplat anti-rotation, renfort de peau) : [`Note_Structure_Impression3D.md`](../04_Structure/Note_Structure_Impression3D.md).
