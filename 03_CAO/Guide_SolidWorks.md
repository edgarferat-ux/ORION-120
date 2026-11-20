# Guide de Conception CAO SolidWorks — ORION-120

> **Logiciel :** Dassault Systèmes SolidWorks  
> **Dossier des courbes prêtes à l'import :** [`03_CAO/courbes_profils/`](courbes_profils/)  
> **Cahier de cotes et tolérances complet :** [`Checklist_Modelisation_SolidWorks.md`](Checklist_Modelisation_SolidWorks.md)  
> **Modèles de pièces à créer dans `03_CAO/` :**  
> 1. `ORION120_Aile_Emplanture.SLDPRT` · `ORION120_Aile_Intermediaire.SLDPRT` · `ORION120_Aile_Saumon.SLDPRT`  
> 2. `ORION120_Cles_Ailes.SLDPRT` *(tubes d'assemblage imprimés 3D à plat)*  
> 3. `ORION120_Fuselage_Pod.SLDPRT`  
> 4. `ORION120_Empennage_V.SLDPRT`  
> 5. `ORION120_Assemblage_General.SLDASM`  

---

## 1. Importer les profils exacts dans SolidWorks en 10 secondes

1. Ouvre SolidWorks → **Nouveau** → **Pièce** (`.SLDPRT`).
2. Menu **Insertion** → **Courbe** → **Courbe passant par des points XYZ...**
3. Sélectionne le fichier dans `03_CAO/courbes_profils/` :
   - Emplanture : `SD7037_chord200mm_emplanture.txt`
   - Saumon : `SD7037_chord130mm_saumon.txt`
4. Crée une nouvelle esquisse sur le plan de la courbe, clique sur **Convertir les entités** sur la courbe 3D, puis ferme le bord de fuite avec une micro-ligne (0,4 mm) pour obtenir un contour fermé.

---

## 2. Architecture de l'Aile & Clés d'Ailes Imprimées 3D (Sans Carbone)

### Lissage de l'Aile (Loft)
- **Plan 1 (Emplanture $Z = 0\,\text{mm}$) :** Profil SD7037 corde $200\,\text{mm}$.
- **Plan 2 (Saumon $Z = 600\,\text{mm}$) :** Profil SD7037 corde $130\,\text{mm}$, décalé vers l'arrière de **$17,5\,\text{mm}$** et tourné de **$-1,5^\circ$** autour du quart avant (vrillage négatif *wash-out*).
- **Fonction Lissage (Lofted Boss/Base) :** relier les deux sections.

### Intégration des tubes d'assemblage imprimés 3D (voir [`Note_Structure_Impression3D.md`](../04_Structure/Note_Structure_Impression3D.md))
L'axe principal se situe à **$X = 52,0\,\text{mm}$** en arrière du bord d'attaque d'emplanture (zone d'épaisseur maximale du SD7037 : 18,4 mm) :
- **Tronçon 1 ($0 \to 200\,\text{mm}$) :**
  - Logement central (sur $115\,\text{mm}$ depuis l'emplanture) : profil de clé **$\varnothing 14,3\,\text{mm}$** avec méplat inférieur, pour recevoir la clé centrale imprimée $\varnothing 14/6\,\text{mm}$.
  - Logement externe (sur $85\,\text{mm}$ avant $y = 200\,\text{mm}$) : **$\varnothing 12,3\,\text{mm}$** avec méplat.
- **Tronçon 2 ($200 \to 400\,\text{mm}$) :**
  - Logement interne ($85\,\text{mm}$) : **$\varnothing 12,3\,\text{mm}$** ; logement externe ($65\,\text{mm}$ avant $y = 400\,\text{mm}$) : **$\varnothing 8,3\,\text{mm}$**.
  - Logement du servo d'aileron (`23 × 12 × 28 mm`) et découpe de l'aileron ($y = 210 \to 460\,\text{mm}$).
- **Tronçon 3 ($400 \to 600\,\text{mm}$) :**
  - Logement interne ($65\,\text{mm}$) : **$\varnothing 8,3\,\text{mm}$**.
- **Tube/pions anti-rotation arrière :** à **$X = 115\,\text{mm}$** (58 % de corde), perçages $\varnothing 8,3\,\text{mm}$ (emplanture) et $\varnothing 6,3\,\text{mm}$ (jonctions) pour verrouiller le calage angulaire entre tronçons.
- **Renfort de fourreau :** modéliser une paroi de fourreau de **$1,2\,\text{mm}$** à l'emplanture reliée à 2 nervures internes pour éviter le matage du LW-PLA sous charge à $6\,g$.

---

## 3. Découpage, Empennage et Centrage ($X_{CG} = 80\,\text{mm}$)

- **Scission (Split) :** scinder la demi-aile aux plans $y = 200\,\text{mm}$ et $y = 400\,\text{mm}$ pour tenir sur un plateau $220 \times 220 \times 250\,\text{mm}$ (EX-06).
- **Empennage en V :** lissage `NACA 0009` ($130 \to 80\,\text{mm}$ sur $250\,\text{mm}$), dièdre **$37,0^\circ$**, calage **$-2,2^\circ$** par rapport à l'aile (équilibre en croisière).
- **Dégagement hélice propulsive :** prévoir $\ge 120\,\text{mm}$ de rayon libre autour du moteur (pylône moteur surélevé ou poutre décalée sous le disque hélice 9").
- **Vérification du centrage dans l'assemblage :** vérifier sous *Évaluer > Propriétés de masse* que **$X_{CG} = 80 \pm 3\,\text{mm}$** derrière le bord d'attaque d'emplanture (marge statique $12\,\%$ pour $X_{NP} = 100,3\,\text{mm}$).
