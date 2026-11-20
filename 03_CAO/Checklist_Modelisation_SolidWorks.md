# Cahier de Modélisation SolidWorks — ORION-120 (Checklist CAO pour Edgar)

Ce document réunit **toutes les cotes exactes, tolérances d'impression 3D et encombrements de composants** pour modéliser les pièces sous SolidWorks sans avoir à chercher dans les autres dossiers.

---

## 1. Dimensions maîtresses de l'avion (figées)

| Paramètre | Valeur exacte | Remarque SolidWorks |
|---|---|---|
| **Envergure totale** | $1\,200\text{ mm}$ (demi-aile : $600\text{ mm}$) | Plateau imprimante : max $220 \times 220 \times 250\text{ mm}$ |
| **Profil d'aile** | `SD7037` ([`courbes_profils/`](courbes_profils/)) | Emplanture $200\text{ mm}$, saumon $130\text{ mm}$ |
| **Flèche bord d'attaque** | Recul de **$17,5\text{ mm}$** au saumon | Aligne la ligne à **25 % de corde ($X = 50,0\text{ mm}$)** droite |
| **Vrillage négatif (*wash-out*)** | **$-1,5^\circ$** au saumon | Pivote autour du point $(X=50\text{ mm}, Y=0)$ (nez vers le bas) |
| **Découpage demi-aile** | 3 tronçons de **$200\text{ mm}$** | Plans de scission à $y = 200\text{ mm}$ et $y = 400\text{ mm}$ |
| **Profil empennage en V** | `NACA 0009` ([`courbes_profils/`](courbes_profils/)) | Base $130\text{ mm}$, sommet $80\text{ mm}$, portée latérale $250\text{ mm}$ |
| **Dièdre et calage du V** | **$\Gamma = 37,0^\circ$**, calage **$-2,2^\circ$** | Angle entre panneaux $106^\circ$ ; $-2,2^\circ$ nez vers le bas pour trim croisière |
| **Bras de levier du V** | $550\text{ mm}$ | Distance entre $X=50\text{ mm}$ de l'aile et $25\%$ de la base du V |
| **Centrage cible ($X_{CG}$)** | **$80,0\text{ mm}$** derrière BA emplanture | Marge statique = **12,0 %** ($X_{NP} = 100,3\text{ mm}$) ; prévoir 2 repères bosselés sous l'aile |

---

## 2. Tubes d'assemblage / clés d'ailes imprimés 3D (sans carbone)

> [!IMPORTANT]
> Les tubes d'assemblage sont imprimés **à plat en PLA+** avec un **méplat de 1,0 mm en bas** (empêche la rotation et supprime le besoin de supports). Prévoir un **jeu radial de $+0,3\text{ mm}$** sur le diamètre des logements dans l'aile (ex. $\varnothing 14,3\text{ mm}$ pour un tube de $\varnothing 14,0\text{ mm}$).

| Pièce | Position ($X$ depuis BA emplanture) | Dimensions du tube (PLA+) | Dimensions du logement dans l'aile | Longueur d'emboîtement |
|---|---|---|---|---|
| **Clé centrale emplanture** | **$X = 52\text{ mm}$** ($\approx 26\%$ corde, ép. max) | $\varnothing_{\text{ext}} = \mathbf{14,0\text{ mm}}$, trou $\varnothing 6,0\text{ mm}$, méplat bas $1,0\text{ mm}$ | $\varnothing \mathbf{14,3\text{ mm}}$ avec méplat, paroi de fourreau **$1,2\text{ mm}$** + 2 nervures | **$280\text{ mm}$** (traverse pod $60\text{ mm}$ + $110\text{ mm}$/aile) |
| **Clés jonction $y = 200\text{ mm}$** | Axe droit à **$X = 52\text{ mm}$** | $\varnothing_{\text{ext}} = \mathbf{12,0\text{ mm}}$, trou $\varnothing 5,0\text{ mm}$, méplat bas $1,0\text{ mm}$ | $\varnothing \mathbf{12,3\text{ mm}}$, paroi fourreau $1,0\text{ mm}$ | **$160\text{ mm}$** ($80\text{ mm}$ dans T1 + $80\text{ mm}$ dans T2) |
| **Clés jonction $y = 400\text{ mm}$** | Axe droit à **$X = 52\text{ mm}$** | $\varnothing_{\text{ext}} = \mathbf{8,0\text{ mm}}$ plein, méplat bas $0,8\text{ mm}$ | $\varnothing \mathbf{8,3\text{ mm}}$, paroi fourreau $0,8\text{ mm}$ | **$120\text{ mm}$** ($60\text{ mm}$ dans T2 + $60\text{ mm}$ dans T3) |
| **Tube/pions anti-rotation** | $X = 115\text{ mm}$ ($\approx 58\%$ corde) | $\varnothing 8,0\text{ mm}$ (emplanture) / $\varnothing 6,0\text{ mm}$ (y=200/400) | $\varnothing 8,3\text{ mm}$ / $\varnothing 6,3\text{ mm}$ | $200\text{ mm}$ (centre) / $80\text{ mm}$ (jonctions) |

- **Verrouillage anti-écartement :** prévoir un perçage transversal $\varnothing 3,2\text{ mm}$ (vis nylon M3 ou goupille) à $y = 40\text{ mm}$ dans la zone d'emplanture, ou un crochet d'élastique interne.

---

## 3. Encombrements des composants à intégrer en CAO

| Composant | Dimensions (L × l × h, mm) | Emplacement & contraintes CAO |
|---|---|---|
| **Batterie Li-ion 3S1P / 4S1P (21700)** | 3S : **$75 \times 66 \times 23$** (ou triangulaire $\approx 44\times 44$) · 4S : **$75 \times 88 \times 23$** | Compartiment avant du pod sur rail coulissant (course $\pm 30\text{ mm}$ pour ajuster $X_{CG} = 80\text{ mm}$ + sangle velcro) |
| **Contrôleur Matek F405-WING-V2** | **$54 \times 36 \times 13$** (trous $30,5 \times 30,5$) | Platine centrale plane horizontale, flèche vers l'avant, accès USB-C sur le côté |
| **GPS + Boussole Matek M10Q-5883** | **$20 \times 20 \times 12,4$** | Logement affleurant sur le dessus du fuselage (ou dos d'emplanture) à $\ge 100\text{ mm}$ du moteur/ESC |
| **Récepteur ELRS RadioMaster RP1** | **$13 \times 11 \times 3$** (+ antenne T 65 mm) | Sur le côté interne du pod, sorties en V à 90° |
| **Caméra FPV + VTX** | Caméra : **$19 \times 19$** (micro) ou **$14 \times 14$** (nano) | Nez du pod incliné vers l'avant ($+5^\circ$ vers le haut) ; aération pour VTX |
| **Servos Empennage V (EMAX ES3352)** | **$23,2 \times 9,2 \times 24,0$** | Logement étroit dans l'arrière du pod ou directement à la base du V |
| **Servos Ailerons (9g ou ES3352)** | **$22,8 \times 12,2 \times 28,5$** (ou $23,2\times 9,2\times 24$) | Logés dans le **Tronçon 2** ($y = 240\text{–}300\text{ mm}$), passage de câble $\varnothing 8\text{ mm}$ vers l'emplanture |
| **Moteur propulsif (2212 ou 2814)** | $\varnothing 28\text{–}35\text{ mm}$, entr'axe croix **$16 \times 19\text{ mm}$** (2212/2814) | Couple moteur arrière épaisseur **$4\text{ à }5\text{ mm}$** (PLA+/PETG plein), dégagement hélice **9" ($\varnothing 230\text{ mm}$ $\rightarrow R = 115\text{ mm}$)** |
| **Poutre arrière** | Si imprimée 3D : **$\varnothing 24/20\text{ mm}$** (ou cône $28 \to 18\text{ mm}$) | Dégagement de l'hélice 9" : le moteur doit être placé au-dessus de la poutre (ou poutre décalée sous l'axe moteur, ou double poutre) |

> [!WARNING]
> **Géométrie critique hélice propulsive + poutre :** une hélice de **9 pouces** a un rayon de **$115\text{ mm}$**. Si le moteur est à l'arrière du pod dans l'axe de la poutre, l'hélice **heurterait la poutre** !
> **Solutions standard en CAO :**
> 1. **Moteur surélevé sur pylône** au-dessus du pod (l'axe moteur passe $120\text{ mm}$ au-dessus de la poutre, poussée légèrement vers le bas de $2^\circ$ pour éviter le piqueur au gaz), **OU**
> 2. **Poutre basse décalée** passant $125\text{ mm}$ sous l'axe moteur (pod en forme de nacelles haute/basse, l'hélice tourne derrière la partie haute).
> Prévoir aussi un **creux de prise en main sous le pod** bien en avant du disque de l'hélice pour un lancer à la main sûr (AMDEC n° 2, EX-17).

---

## 4. Ordre de modélisation conseillé (SolidWorks)

1. **`ORION120_Cles_Ailes.SLDPRT` (15 min) :** modéliser d'abord les 3 tubes étagés avec leur méplat de 1 mm et vérifier l'impression test.
2. **`ORION120_Demi_Aile.SLDPRT` :** lissage SD7037 ($200 \to 130\text{ mm}$, offset $17,5\text{ mm}$, vrillage $-1,5^\circ$), perçages des fourreaux, découpe aileron sur Tronçon 2 ($y = 210 \to 460\text{ mm}$, 25 % de corde), logement servo + gaine câble, puis scission à $y = 200$ et $400\text{ mm}$.
3. **`ORION120_Empennage_V.SLDPRT` :** lissage NACA 0009 ($130 \to 80\text{ mm}$ sur $250\text{ mm}$), découpe gouverne 30 % corde, sabot de jonction à $106^\circ$ et calage $-2,2^\circ$.
4. **`ORION120_Fuselage_Pod.SLDPRT` :** pod profilé intégrant rail batterie, platine Matek, logement caméra FPV, pylône moteur 2814 (dégagement hélice 9"), emplanture aile ($X_{CG}$ à $80\text{ mm}$) et manchon poutre.
5. **`ORION120_Assemblage_General.SLDASM` :** assembler avec masses réalistes (LW-PLA $\approx 0,55\text{ g/cm}^3$, PLA+ $1,24\text{ g/cm}^3$, composants en blocs de masse exacte) → vérifier dans *Évaluer > Propriétés de masse* que **$X_{CG} = 80 \pm 3\text{ mm}$** et la masse totale $\le 1\,100\text{–}1\,150\text{ g}$.
