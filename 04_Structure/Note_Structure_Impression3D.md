# Note de Structure, RDM & Fabrication Additive — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 20/11/2026 | Edgar Ferat | Dimensionnement RDM 100 % imprimé 3D (sans tubes carbone d'aile) |

Cette note formalise le choix de concevoir **des tubes d'assemblage / longerons entièrement imprimés en 3D** (sans tube carbone du commerce dans les ailes), vérifie la tenue mécanique au facteur de charge extrême de **6 g** (EX-12), analyse la déformée élastique et fixe les règles de fabrication additive (DfAM).

---

## 1. Choix de conception : Tubes d'ailes imprimés 3D vs Carbone

Pour maximiser la reproductibilité et l'autonomie de fabrication (EX-04), l'assemblage des 3 tronçons de chaque demi-aile ($0 \to 200 \to 400 \to 600\text{ mm}$) repose sur des **clés/tubes de jonction imprimés en 3D en PLA+** (ou PETG haute rigidité), et non sur des tubes carbone.

### Conséquences physiques prises en compte dans le dimensionnement
1. **Résistance inférieure au carbone :** un PLA+ imprimé dans le sens des couches tient environ $\sigma_{adm} \approx 45\text{ MPa}$ en flexion (contre $\approx 600\text{ MPa}$ pour du carbone pultrudé). Un tube de $\varnothing 8\text{ mm}$ en PLA casserait immédiatement ($164\text{ MPa}$ à $6\,g$). Il faut donc **augmenter le diamètre** pour accroître le moment quadratique $I \propto D^4$.
2. **Anisotropie critique de l'impression FDM :**
   - Imprimé **debout** (verticalement), les efforts de flexion tirent perpendiculairement aux couches : délaminage dès **$\approx 15\text{–}20\text{ MPa}$** → **INTERDIT**.
   - Imprimé **à plat** (horizontalement sur le plateau), les cordons de filament sont continus dans le sens de l'envergure → tenue de **45 à 55 MPa** garantie.
3. **Souplesse ($E_{PLA+} \approx 3,5\text{ GPa}$ vs $120\text{ GPa}$) :** la flèche en vol et sous charge extrême doit être calculée explicitement pour éviter un fléchissement excessif ou un flottement aéroélastique.

---

## 2. Vérification d'encombrement dans le profil SD7037

Épaisseurs exactes extraites de [`sd7037.dat`](../02_Aerodynamique/profils/sd7037.dat) le long de la demi-envergure :

| Position envergure $y$ | Corde $c(y)$ | Épaisseur max profil ($x/c = 30\%$, $9,20\%$) | Épaisseur à $25\%$ ($x/c = 0,25$) | Épaisseur à $60\%$ ($x/c = 0,60$) | Tube principal retenu (logé à 25–30 %) | Tube anti-rotation (à 55–60 %) |
|---|---|---|---|---|---|---|
| **0 mm** (Emplanture) | 200,0 mm | **18,4 mm** | 18,3 mm | 13,3 mm | **$\varnothing 14 / 6\text{ mm}$** (reste 4,3 mm pour peau/fourreau) | **$\varnothing 8\text{ mm}$ plein** |
| **200 mm** (Jonction 1–2) | 176,7 mm | **16,2 mm** | 16,2 mm | 11,7 mm | **$\varnothing 12 / 5\text{ mm}$** (reste 4,2 mm) | **$\varnothing 6\text{ mm}$ pion** |
| **400 mm** (Jonction 2–3) | 153,3 mm | **14,1 mm** | 14,1 mm | 10,2 mm | **$\varnothing 8\text{ mm}$ plein** (reste 6,1 mm) | **$\varnothing 6\text{ mm}$ pion** |
| **600 mm** (Saumon) | 130,0 mm | 12,0 mm | 11,9 mm | 8,6 mm | *(pas de tube au bout)* | — |

---

## 3. Calculs RDM à 6 g extrême (portance elliptique, MTOW = 1,10 kg)

Résultats produits par [`calcul_tube_imprime.py`](calcul_tube_imprime.py) et [`longeron.py`](../02_Aerodynamique/scripts/longeron.py) (hypothèse prudente : les tubes portent 100 % du moment sans contribution de la peau LW-PLA) :

![Diagramme RDM des tubes d'aile imprimés 3D](diagramme_longeron_rdm.png)

| Station | Effort tranchant $V$ | Moment $M$ | Géométrie (PLA+ à plat) | Inertie $I$ | Contrainte $\sigma_{\max}$ | Marge ($\sigma_{adm}=45\text{ MPa}$) |
|---|---|---|---|---|---|---|
| **Emplanture ($y = 0$)** | 32,4 N | 8,24 N·m | Tube $\varnothing 14/6\text{ mm}$ *(avec méplat 1 mm)* | $1\,822\text{ mm}^4$ | **31,7 MPa** | **+42 %** ✅ |
| *(Option carrée $y=0$)* | 32,4 N | 8,24 N·m | *Tube carré $14\times 14 / 7\times 7\text{ mm}$* | *$3\,001\text{ mm}^4$* | ***19,2 MPa*** | ***+134 %*** ✅ |
| **Jonction $y = 200\text{ mm}$** | 18,9 N | 3,13 N·m | Tube $\varnothing 12/5\text{ mm}$ | $987\text{ mm}^4$ | **19,0 MPa** | **+137 %** ✅ |
| **Jonction $y = 400\text{ mm}$** | 7,1 N | 0,58 N·m | Tube $\varnothing 8\text{ mm}$ plein | $201\text{ mm}^4$ | **11,5 MPa** | **+292 %** ✅ |

- **Vérification jusqu'à $M = 1,20\text{ kg}$ (augmentation batterie) :** à $1,20\text{ kg}$ sous $6\,g$, la contrainte à l'emplanture avec $\varnothing 14/6$ passe à $34,5\text{ MPa}$ (marge **+30 %**, toujours conforme ; avec option carrée $14\times 14$, $21,0\text{ MPa}$, marge **+115 %**).
- **Déformée élastique (flèche en bout d'aile, tubes seuls sans peau) :**
  - En croisière ($1\,g$) : **18,4 mm** (soit ~3 % de la demi-envergure, ce qui crée un léger dièdre dynamique naturel favorable à la stabilité en roulis).
  - Sous $6\,g$ extrême : **110,2 mm** avec les tubes seuls (en réalité sensiblement moins grâce au caisson fermé en LW-PLA de la voilure).
  - **Pourquoi le PLA+ est préféré au PETG pour les tubes :** le PETG ($E \approx 2,1\text{ GPa}$) donnerait une flèche quasi doublée ($\sim 180\text{ mm}$ à $6\,g$, risquant du flottement).
- **Masse totale de la visserie/clés imprimées (2 demi-ailes) :** **119 g** (clé centrale traversante $280\text{ mm}$ : 44 g ; 2 clés $y=200$ de $160\text{ mm}$ : 37 g ; 2 clés $y=400$ de $120\text{ mm}$ : 15 g ; tubes/pions anti-rotation arrière : 24 g).

### Règles CAO indispensables pour éviter l'écrasement du LW-PLA (pression de matage)
Au niveau des emboîtements ($L_{emboitement} = 80\text{ à }110\text{ mm}$ de chaque côté d'un joint), l'effort de réaction à $6\,g$ atteint $\approx 100\text{ N}$ sur la clé centrale :
1. Prévoir un **fourreau interne plein de 1,2 mm d'épaisseur** tout le long du passage de clé, relié à au moins **2 nervures internes de reprise** par tronçon.
2. Imprimer un **méplat de 1 mm** sous les tubes ronds : cela supprime le besoin de supports sur le plateau, aligne parfaitement les fibres horizontales, et bloque mécaniquement toute rotation.
3. Ajouter une **vis nylon M3** ou un clip traversant à l'emplanture pour verrouiller les deux demi-ailes contre le fuselage et empêcher qu'elles ne s'écartent en vol.

---

## 4. Poutre arrière (liaison fuselage $\to$ empennage en V)

Contrairement aux ailes, une poutre arrière de $500\text{ mm}$ travaille en flexion combinée avec de la **torsion** (dérive asymétrique en lacet) et encaisse les chocs à l'atterrissage sur le ventre :
- **Si 100 % imprimée en 3D :** elle doit avoir un **diamètre minimal de $\varnothing 24/20\text{ mm}$** (voire conique $28\text{ mm} \to 18\text{ mm}$ intégré au fuselage) imprimée en PLA+ à 2–3 périmètres (masse $\approx 60\text{ à }75\text{ g}$, contrainte de flexion $< 6\text{ MPa}$). Un petit tube imprimé de $\varnothing 10\text{ mm}$ casserait net au premier atterrissage.
- **Si tube carbone réservé uniquement à la poutre :** tube $\varnothing 10/8\text{ mm}$ (20 g) — à trancher par Edgar selon qu'il souhaite 0 % ou un minimum de carbone hors voilure.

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
1. **3 barreaux de flexion** ($\varnothing 14/6\text{ mm}$, $L = 200\text{ mm}$) imprimés à plat vs **1 barreau imprimé debout** pour démontrer expérimentalement dans le rapport l'écart de résistance dû à l'anisotropie !
2. **1 mini-tronçon test en LW-PLA (50 mm de large)** pour ajuster le débit (50 % vs 55 %), la masse volumique obtenue et vérifier le jeu exact de glissement ($+0,3\text{ mm}$ nominal) de la clé imprimée dans son fourreau.
