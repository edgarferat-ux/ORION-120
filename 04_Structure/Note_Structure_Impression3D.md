# Note de Structure, RDM & Fabrication Additive — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 20/11/2026 | Edgar Ferat | Dimensionnement RDM 100 % imprimé 3D (sans tubes carbone d'aile) |

Cette note formalise le choix de concevoir **des tubes d'assemblage / longerons entièrement imprimés en 3D** (sans tube carbone du commerce dans les ailes), vérifie la tenue mécanique au facteur de charge extrême de **6 g** (EX-12), analyse la déformée élastique et fixe les règles de fabrication additive (DfAM).

---

## 1. Choix de conception : Tubes d'ailes imprimés 3D vs Carbone

Pour maximiser la reproductibilité et l'autonomie de fabrication (EX-04), l'assemblage des 3 tronçons de chaque demi-aile (0 → 200 → 400 → 600 mm) repose sur des **clés/tubes de jonction imprimés en 3D en PLA+** (ou PETG haute rigidité), et non sur des tubes carbone.

### Conséquences physiques prises en compte dans le dimensionnement
1. **Résistance inférieure au carbone :** un PLA+ imprimé dans le sens des couches tient environ σ<sub>adm</sub> ≈ 45 MPa en flexion (contre ≈ 600 MPa pour du carbone pultrudé). Un tube de Ø 8 mm en PLA casserait immédiatement (164 MPa à 6 g). Il faut donc **augmenter le diamètre** pour accroître le moment quadratique I ∝ D⁴.
2. **Anisotropie critique de l'impression FDM :**
   - Imprimé **debout** (verticalement), les efforts de flexion tirent perpendiculairement aux couches : délaminage dès **≈ 15–20 MPa** → **INTERDIT**.
   - Imprimé **à plat** (horizontalement sur le plateau), les cordons de filament sont continus dans le sens de l'envergure → tenue de **45 à 55 MPa** garantie.
3. **Souplesse (E<sub>PLA+</sub> ≈ 3,5 GPa vs 120 GPa) :** la flèche en vol et sous charge extrême doit être calculée explicitement pour éviter un fléchissement excessif ou un flottement aéroélastique.

---

## 2. Vérification d'encombrement dans le profil SD7037

Épaisseurs exactes extraites de [`sd7037.dat`](../02_Aerodynamique/profils/sd7037.dat) le long de la demi-envergure :

| Position envergure y | Corde c(y) | Épaisseur max profil (x/c = 30%, 9,20%) | Épaisseur à 25% (x/c = 0,25) | Épaisseur à 60% (x/c = 0,60) | Tube principal retenu (logé à 25–30 %) | Tube anti-rotation (à 55–60 %) |
|---|---|---|---|---|---|---|
| **0 mm** (Emplanture) | 200,0 mm | **18,4 mm** | 18,3 mm | 13,3 mm | **Ø 14 / 6 mm** (reste 4,3 mm pour peau/fourreau) | **Ø 8 mm plein** |
| **200 mm** (Jonction 1–2) | 176,7 mm | **16,2 mm** | 16,2 mm | 11,7 mm | **Ø 12 / 5 mm** (reste 4,2 mm) | **Ø 6 mm pion** |
| **400 mm** (Jonction 2–3) | 153,3 mm | **14,1 mm** | 14,1 mm | 10,2 mm | **Ø 8 mm plein** (reste 6,1 mm) | **Ø 6 mm pion** |
| **600 mm** (Saumon) | 130,0 mm | 12,0 mm | 11,9 mm | 8,6 mm | *(pas de tube au bout)* | — |

---

## 3. Calculs RDM à 6 g extrême (portance elliptique, MTOW = 1,10 kg)

Résultats produits par [`calcul_tube_imprime.py`](calcul_tube_imprime.py) et [`longeron.py`](../02_Aerodynamique/scripts/longeron.py) (hypothèse prudente : les tubes portent 100 % du moment sans contribution de la peau LW-PLA) :

![Diagramme RDM des tubes d'aile imprimés 3D](diagramme_longeron_rdm.png)

| Station | Effort tranchant V | Moment M | Géométrie (PLA+ à plat) | Inertie I | Contrainte σ<sub>max</sub> | Marge (σ<sub>adm</sub>=45 MPa) |
|---|---|---|---|---|---|---|
| **Emplanture (y = 0)** | 32,4 N | 8,24 N·m | Tube Ø 14/6 mm *(avec méplat 1 mm)* | 1 822 mm⁴ | **31,7 MPa** | **+42 %** ✅ |
| *(Option carrée y=0)* | 32,4 N | 8,24 N·m | *Tube carré 14×14 / 7×7 mm* | *3 001 mm⁴* | ***19,2 MPa*** | ***+134 %*** ✅ |
| **Jonction y = 200 mm** | 18,9 N | 3,13 N·m | Tube Ø 12/5 mm | 987 mm⁴ | **19,0 MPa** | **+137 %** ✅ |
| **Jonction y = 400 mm** | 7,1 N | 0,58 N·m | Tube Ø 8 mm plein | 201 mm⁴ | **11,5 MPa** | **+292 %** ✅ |

- **Vérification jusqu'à M = 1,20 kg (augmentation batterie) :** à 1,20 kg sous 6 g, la contrainte à l'emplanture avec Ø 14/6 passe à 34,5 MPa (marge **+30 %**, toujours conforme ; avec option carrée 14×14, 21,0 MPa, marge **+115 %**).
- **Déformée élastique (flèche en bout d'aile, tubes seuls sans peau) :**
  - En croisière (1 g) : **18,4 mm** (soit ~3 % de la demi-envergure, ce qui crée un léger dièdre dynamique naturel favorable à la stabilité en roulis).
  - Sous 6 g extrême : **110,2 mm** avec les tubes seuls (en réalité sensiblement moins grâce au caisson fermé en LW-PLA de la voilure).
  - **Pourquoi le PLA+ est préféré au PETG pour les tubes :** le PETG (E ≈ 2,1 GPa) donnerait une flèche quasi doublée (~ 180 mm à 6 g, risquant du flottement).
- **Masse totale de la visserie/clés imprimées (2 demi-ailes) :** **119 g** (clé centrale traversante 280 mm : 44 g ; 2 clés y=200 de 160 mm : 37 g ; 2 clés y=400 de 120 mm : 15 g ; tubes/pions anti-rotation arrière : 24 g).

### Règles CAO indispensables pour éviter l'écrasement du LW-PLA (pression de matage)
Au niveau des emboîtements (L<sub>emboitement</sub> = 80 à 110 mm de chaque côté d'un joint), l'effort de réaction à 6 g atteint ≈ 100 N sur la clé centrale :
1. Prévoir un **fourreau interne plein de 1,2 mm d'épaisseur** tout le long du passage de clé, relié à au moins **2 nervures internes de reprise** par tronçon.
2. Imprimer un **méplat de 1 mm** sous les tubes ronds : cela supprime le besoin de supports sur le plateau, aligne parfaitement les fibres horizontales, et bloque mécaniquement toute rotation.
3. Ajouter une **vis nylon M3** ou un clip traversant à l'emplanture pour verrouiller les deux demi-ailes contre le fuselage et empêcher qu'elles ne s'écartent en vol.

---

## 4. Poutre arrière (liaison fuselage → empennage en V)

Contrairement aux ailes, une poutre arrière de 500 mm travaille en flexion combinée avec de la **torsion** (dérive asymétrique en lacet) et encaisse les chocs à l'atterrissage sur le ventre :
- **Si 100 % imprimée en 3D :** elle doit avoir un **diamètre minimal de Ø 24/20 mm** (voire conique 28 mm → 18 mm intégré au fuselage) imprimée en PLA+ à 2–3 périmètres (masse ≈ 60 à 75 g, contrainte de flexion < 6 MPa). Un petit tube imprimé de Ø 10 mm casserait net au premier atterrissage.
- **Si tube carbone réservé uniquement à la poutre :** tube Ø 10/8 mm (20 g) — à trancher par Edgar selon qu'il souhaite 0 % ou un minimum de carbone hors voilure.

---

## 5. Paramètres d'impression recommandés

| Pièce | Matériau | Orientation plateau | Buse / Parois | Remplissage | Température buse / plateau |
|---|---|---|---|---|---|
| **Tronçons d'ailes & Empennage V** | **LW-PLA** (expansé actif) | Vertical (bord d'attaque en l'air ou vertical selon tranchage, sans supports) | 0,4 mm · **1 paroi** (0,45 mm) | 3 % gyroïde ou nervures intégrées CAO | 240 °C (débit **50–55 %**) / 60 °C |
| **Clés/tubes d'ailes & Pions** | **PLA+** (ou PLA standard neuf) | **À PLAT (horizontal)** sur le méplat | 0,4 mm · **6–8 parois** | **100 % lignes alignées** dans l'axe | 210–215 °C (débit 100 %) / 60 °C |
| **Fuselage Pod & Couple moteur** | PLA+ ou PETG (couple moteur) | À plat (fond sur plateau) | 0,4 mm · **3–4 parois** (1,6 mm) | 20–30 % gyroïde (50 % au support moteur) | 215 °C (PLA+) ou 240 °C (PETG) |

---

## 6. Validation expérimentale sur éprouvettes (avant impression de l'avion)

Avant d'imprimer toute la voilure, imprimer et casser au banc (voir [`Protocole_Essais_Sol.md`](../06_Essais/Protocole_Essais_Sol.md)) :
1. **3 barreaux de flexion** (Ø 14/6 mm, L = 200 mm) imprimés à plat vs **1 barreau imprimé debout** pour démontrer expérimentalement dans le rapport l'écart de résistance dû à l'anisotropie !
2. **1 mini-tronçon test en LW-PLA (50 mm de large)** pour ajuster le débit (50 % vs 55 %), la masse volumique obtenue et vérifier le jeu exact de glissement (+0,3 mm nominal) de la clé imprimée dans son fourreau.
