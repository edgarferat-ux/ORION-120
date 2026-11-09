# Guide de Conception CAO SolidWorks — ORION-120

> **Logiciel :** Dassault Systèmes SolidWorks  
> **Dossier des courbes prêtes à l'import :** [`03_CAO/courbes_profils/`](courbes_profils/)  
> **Modèles de pièces à créer dans `03_CAO/` :**  
> 1. `ORION120_Aile_Emplanture.SLDPRT`  
> 2. `ORION120_Aile_Intermediaire.SLDPRT`  
> 3. `ORION120_Aile_Saumon.SLDPRT`  
> 4. `ORION120_Fuselage_Pod.SLDPRT`  
> 5. `ORION120_Empennage_V.SLDPRT`  
> 6. `ORION120_Assemblage_General.SLDASM`  

---

## 1. Comment importer les profils exacts dans SolidWorks en 10 secondes

Dans SolidWorks, on n'a **pas besoin de redessiner le profil à la main** ni de tracer des splines approximatives :
1. Ouvre SolidWorks → **Nouveau** → **Pièce** (`.SLDPRT`).
2. Dans le menu du haut : **Insertion** → **Courbe** → **Courbe passant par des points XYZ...** (ou onglet *Fonctions* → *Courbes* → *Courbe XYZ*).
3. Clique sur **Parcourir** et sélectionne le fichier texte correspondant dans `03_CAO/courbes_profils/` :
   - Pour la racine : `SD7037_chord200mm_emplanture.txt`
   - Pour l'extrémité : `SD7037_chord130mm_saumon.txt`
4. Clique sur **OK**. La courbe aérodynamique lisse et continue 3D apparaît instantanément dans l'arbre de création !
5. Pour transformer cette courbe en esquisse utilisable :
   - Sélectionne le plan de la courbe → **Nouvelle esquisse**.
   - Outil **Convertir les entités** → clique sur la courbe 3D.
   - Ferme le petit bord de fuite par une micro-ligne verticale (0.4 mm) pour avoir un contour fermé prêt pour l'extrusion ou le lissage.

---

## 2. Architecture de l'Aile & Intégration du Longeron Carbone

### Lissage de l'Aile (Loft)
- **Plan 1 (Emplanture $Z = 0\,\text{mm}$) :** Profil SD7037 corde $200\,\text{mm}$.
- **Plan 2 (Saumon $Z = 600\,\text{mm}$) :** Profil SD7037 corde $130\,\text{mm}$, décalé vers l'arrière de $17.5\,\text{mm}$ (Offset) et tourné de $-1.5^\circ$ (Vrillage négatif).
- **Fonction Lissage (Lofted Boss/Base) :** relier les deux sections.

### Perçage du Longeron Carbone $\varnothing 8\,\text{mm}$
- L'axe du longeron est situé à **$X = 50.0\,\text{mm}$** en arrière du bord d'attaque sur toute l'envergure.
- Créer un enlèvement de matière extrudé circulaire :
  - Diamètre de passage du tube carbone : **$\varnothing 8.2\,\text{mm}$** (tolérance de jeu d'impression 0.2 mm pour un emboîtement coulissant sans forcer).
  - Fourreau d'épaisseur interne dans le modèle : paroi cylindrique de $0.8\,\text{mm}$ (2 périmètres d'impression).

---

## 3. Découpage en 3 Tronçons (Compatibilité Plateau $220 \times 220\,\text{mm}$)

La demi-aile de $600\,\text{mm}$ est scindée en 3 tronçons de $200\,\text{mm}$ :
1. **Tronçon 1 (Emplanture $0 \rightarrow 200\,\text{mm}$) :** fixation sur le pod fuselage + passage des câbles de servos.
2. **Tronçon 2 (Intermédiaire $200 \rightarrow 400\,\text{mm}$) :** logement du servo d'aileron 9g + trappe d'accès affleurante.
3. **Tronçon 3 (Saumon $400 \rightarrow 600\,\text{mm}$) :** vrillage aéro intégré + embout profilé.

### Système de centrage et verrouillage entre tronçons :
- Le tube carbone assure la résistance en flexion sur toute l'envergure.
- Pour empêcher toute rotation relative entre les tronçons :
  - Deux petits pions de centrage (tourillons imprimés ou tiges carbone $\varnothing 2\,\text{mm}$ de $20\,\text{mm}$ de long) situés vers 70 % de la corde.
