# Cahier de Modélisation SolidWorks — ORION-120 (Checklist CAO pour Edgar)

Ce document réunit **toutes les cotes exactes, tolérances d'impression 3D et encombrements de composants** pour modéliser les pièces sous SolidWorks sans avoir à chercher dans les autres dossiers.

---

## 1. Dimensions maîtresses de l'avion (figées)

| Paramètre | Valeur exacte | Remarque SolidWorks |
|---|---|---|
| **Envergure totale** | 1 200 mm (demi-aile : 600 mm) | Plateau imprimante : max 220 × 220 × 250 mm |
| **Profil d'aile** | `SD7037` ([`courbes_profils/`](courbes_profils/)) | Emplanture 200 mm, saumon 130 mm |
| **Flèche bord d'attaque** | Recul de **17,5 mm** au saumon | Aligne la ligne à **25 % de corde (X = 50,0 mm)** droite |
| **Vrillage négatif (*wash-out*)** | **-1,5°** au saumon | Pivote autour du point (X=50 mm, Y=0) (nez vers le bas) |
| **Découpage demi-aile** | 3 tronçons de **200 mm** | Plans de scission à y = 200 mm et y = 400 mm |
| **Profil empennage en V** | `NACA 0009` ([`courbes_profils/`](courbes_profils/)) | Base 130 mm, sommet 80 mm, **250 mm développés le long du panneau** (≈ 200 mm projetés ; 525 cm² au total) |
| **Dièdre et calage du V** | **Γ = 37,0°**, calage **-2,2°** | Angle entre panneaux 106° ; -2,2° nez vers le bas pour trim croisière |
| **Bras de levier du V** | 550 mm | Distance entre X=50 mm de l'aile et 25% de la base du V |
| **Centrage cible (X<sub>CG</sub>)** | **80,0 mm** derrière BA emplanture | Marge statique = **12,0 %** (X<sub>NP</sub> = 100,3 mm) ; prévoir 2 repères bosselés sous l'aile |

---

## 2. Tubes d'assemblage / clés d'ailes imprimés 3D (sans carbone)

> [!IMPORTANT]
> Les tubes d'assemblage sont imprimés **à plat en PLA+** avec un **méplat de 1,0 mm en bas** (empêche la rotation et supprime le besoin de supports). Prévoir un **jeu radial de +0,3 mm** sur le diamètre des logements dans l'aile (ex. Ø 14,3 mm pour un tube de Ø 14,0 mm).

| Pièce | Position (X depuis BA emplanture) | Dimensions du tube (PLA+) | Dimensions du logement dans l'aile | Longueur d'emboîtement |
|---|---|---|---|---|
| **Clé centrale emplanture** | **X = 52 mm** (≈ 26% corde, ép. max) | Ø<sub>ext</sub> = 14,0 mm, trou Ø 6,0 mm, méplat bas 1,0 mm | Ø 14,3 mm avec méplat, paroi de fourreau **1,2 mm** + 2 nervures | **280 mm** (traverse pod 60 mm + 110 mm/aile) |
| **Clés jonction y = 200 mm** | Axe droit à **X = 52 mm** | Ø<sub>ext</sub> = 12,0 mm, trou Ø 5,0 mm, méplat bas 1,0 mm | Ø 12,3 mm, paroi fourreau 1,0 mm | **160 mm** (80 mm dans T1 + 80 mm dans T2) |
| **Clés jonction y = 400 mm** | Axe droit à **X = 52 mm** | Ø<sub>ext</sub> = 8,0 mm plein, méplat bas 0,8 mm | Ø 8,3 mm, paroi fourreau 0,8 mm | **120 mm** (60 mm dans T2 + 60 mm dans T3) |
| **Tube/pions anti-rotation** | X = 115 mm (≈ 58% corde) | Ø 8,0 mm (emplanture) / Ø 6,0 mm (y=200/400) | Ø 8,3 mm / Ø 6,3 mm | 200 mm (centre) / 80 mm (jonctions) |

- **Verrouillage anti-écartement :** prévoir un perçage transversal Ø 3,2 mm (vis nylon M3 ou goupille) à y = 40 mm dans la zone d'emplanture, ou un crochet d'élastique interne.

---

## 3. Encombrements des composants à intégrer en CAO

| Composant | Dimensions (L × l × h, mm) | Emplacement & contraintes CAO |
|---|---|---|
| **Batterie Li-ion 3S1P / 4S1P (21700)** | 3S : faisceau **triangle ≈ 44 × 40 × 75** · 4S (option) : faisceau **carré 2 × 2 ≈ 44 × 44 × 75** (les packs à plat 75 × 66 × 23 / 75 × 88 × 23 sont abandonnés : ils ne rentrent pas dans le pod 60 × 65 mm) | Compartiment avant du pod sur rail coulissant (course ± 30 mm pour ajuster X<sub>CG</sub> = 80 mm + sangle velcro) |
| **Contrôleur Matek F405-WING-V2** | **54 × 36 × 13** (trous 30,5 × 30,5) | Platine centrale plane horizontale, flèche vers l'avant, accès USB-C sur le côté |
| **GPS + Boussole Matek M10Q-5883** | **20 × 20 × 12,4** | Logement affleurant sur le dessus du fuselage (ou dos d'emplanture) à ≥ 100 mm du moteur/ESC |
| **Récepteur ELRS RadioMaster RP1** | **13 × 11 × 3** (+ antenne T 65 mm) | Sur le côté interne du pod, sorties en V à 90° |
| **Caméra FPV + VTX** | Caméra : **19 × 19** (micro) ou **14 × 14** (nano) | Nez du pod incliné vers l'avant (+5° vers le haut) ; aération pour VTX |
| **Servos Empennage V (EMAX ES3352)** | **23,2 × 9,2 × 24,0** | Logement étroit dans l'arrière du pod ou directement à la base du V |
| **Servos Ailerons (EMAX ES3352)** | **23,2 × 9,2 × 24,0** | Logés dans le **Tronçon 3** (≈ y = 420–480 mm, vers 35–45 % de corde, là où le profil fait ≥ 11 mm d'épaisseur) ; câble en gaine Ø 8 mm qui traverse les jonctions y = 400 et y = 200 jusqu'à l'emplanture (prévoir un connecteur ou un passage à la jonction y = 400) |
| **Moteur propulsif (2212 ou 2814)** | Ø 28–35 mm, entr'axe croix **16 × 19 mm** (2212/2814) | Couple moteur arrière épaisseur **4 à 5 mm** (PLA+/PETG plein), dégagement hélice **9" (Ø 230 mm → R = 115 mm)** |
| **Poutre arrière** | Si imprimée 3D : **Ø 24/20 mm** (ou cône 28 → 18 mm) | Dégagement de l'hélice 9" : le moteur doit être placé au-dessus de la poutre (ou poutre décalée sous l'axe moteur, ou double poutre) |

> [!WARNING]
> **Géométrie critique hélice propulsive + poutre :** une hélice de **9 pouces** a un rayon de **115 mm**. Si le moteur est à l'arrière du pod dans l'axe de la poutre, l'hélice **heurterait la poutre** !
> **Solutions standard en CAO :**
> 1. **Moteur surélevé sur pylône** au-dessus du pod (l'axe moteur passe 120 mm au-dessus de la poutre, poussée légèrement vers le bas de 2° pour éviter le piqueur au gaz), **OU**
> 2. **Poutre basse décalée** passant 125 mm sous l'axe moteur (pod en forme de nacelles haute/basse, l'hélice tourne derrière la partie haute).
> Prévoir aussi un **creux de prise en main sous le pod** bien en avant du disque de l'hélice pour un lancer à la main sûr (AMDEC n° 2, EX-17).

---

## 4. Ordre de modélisation conseillé (SolidWorks)

1. **`ORION120_Cles_Ailes.SLDPRT` (15 min) :** modéliser d'abord les 3 tubes étagés avec leur méplat de 1 mm et vérifier l'impression test.
2. **`ORION120_Demi_Aile.SLDPRT` :** lissage SD7037 (200 → 130 mm, offset 17,5 mm, vrillage -1,5°), perçages des fourreaux, découpe aileron sur Tronçon 3 (y = 410 → 590 mm, une seule pièce, 25 % de corde ; le Tronçon 2 reste lisse), logement servo ES3352 dans T3 + gaine câble traversant y = 400 et y = 200, puis scission à y = 200 et 400 mm.
3. **`ORION120_Empennage_V.SLDPRT` :** lissage NACA 0009 (130 → 80 mm sur 250 mm développés le long du panneau), découpe gouverne 30 % corde, sabot de jonction à 106° et calage -2,2°.
4. **`ORION120_Fuselage_Pod.SLDPRT` :** pod profilé intégrant rail batterie, platine Matek, logement caméra FPV, pylône moteur 2814 (dégagement hélice 9"), emplanture aile (X<sub>CG</sub> à 80 mm) et manchon poutre.
5. **`ORION120_Assemblage_General.SLDASM` :** assembler avec masses réalistes (LW-PLA ≈ 0,55 g/cm³, PLA+ 1,24 g/cm³, composants en blocs de masse exacte) → vérifier dans *Évaluer > Propriétés de masse* que **X<sub>CG</sub> = 80 ± 3 mm** et la masse totale ≤ 1 100–1 150 g.
