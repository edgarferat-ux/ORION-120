# Tutoriel Débutant SolidWorks — Projet Aéronautique ORION-120

Ce tutoriel est conçu pour t'accompagner pas à pas dans **SolidWorks**, même si tu n'as jamais ouvert le logiciel. Il part des bases fondamentales (prise en main, navigation, logique d'esquisse) et t'amène directement jusqu'à la modélisation complète des pièces de notre drone **ORION-120** (lissage d'aile aérodynamique, perçage du longeron carbone, découpage en tronçons pour impression 3D, et pod fuselage).

---

## Sommaire
1. [Prise en main de l'interface & Navigation 3D](#1-prise-en-main-de-linterface--navigation-3d)
2. [La logique fondamentale de SolidWorks](#2-la-logique-fondamentale-de-solidworks)
3. [Tutoriel Pratique n°1 : Modéliser l'Aile Complète (Loft / Lissage)](#3-tutoriel-pratique-n1--modéliser-laile-complète-loft--lissage)
4. [Tutoriel Pratique n°2 : Intégrer les Clés d'Ailes Imprimées 3D (Sans Carbone)](#4-tutoriel-pratique-n2--intégrer-les-clés-dailes-imprimées-3d-sans-carbone)
5. [Tutoriel Pratique n°3 : Découper l'Aile en 3 Tronçons pour l'Impression 3D](#5-tutoriel-pratique-n3--découper-laile-en-3-tronçons-pour-limpression-3d)
6. [Tutoriel Pratique n°4 : Modéliser le Fuselage Pod (Cockpit + Support Moteur)](#6-tutoriel-pratique-n4--modéliser-le-fuselage-pod-cockpit--support-moteur)
7. [Tutoriel Pratique n°5 : L'Empennage en V](#7-tutoriel-pratique-n5--lempennage-en-v)
8. [Assemblage Général & Vérification du Centre de Gravité ($X_{CG}$)](#8-assemblage-général--vérification-du-centre-de-gravité-x_cg)
9. [Export pour Impression 3D (Fichiers STL / 3MF) & Règles pour le LW-PLA](#9-export-pour-impression-3d-fichiers-stl--3mf--règles-pour-le-lw-pla)
10. [Aide-mémoire : Les Raccourcis Indispensables](#10-aide-mémoire--les-raccourcis-indispensables)

---

## 1. Prise en main de l'interface & Navigation 3D

Lorsque tu lances SolidWorks :
1. Clique sur **Nouveau** (icône feuille blanche en haut à gauche ou `Ctrl + N`).
2. Choisis **Pièce** (`.SLDPRT`) et valide avec **OK**.

### L'écran de travail se divise en 4 zones clés :
- **L'Arbre de création FeatureManager (à gauche) :** C'est l'historique chronologique de ta pièce. Tout ce que tu crées (plans, esquisses, extrusions, congés) apparaît ici. Tu peux double-cliquer sur n'importe quel élément à tout moment pour modifier ses dimensions !
- **Le Ruban des fonctions (en haut) :** Contient les onglets *Esquisse*, *Fonctions*, *Surfaces*, *Évaluer*.
- **La Zone graphique 3D (au centre) :** L'espace où apparaît ton modèle.
- **La Barre d'affichage rapide (en haut de la zone 3D) :** Permet de changer la vue, zoomer, masquer/afficher les plans et origines (icône œil).

### Navigation avec la souris (à maîtriser dès le début) :
- **Tourner dans l'espace (Rotation 3D) :** Maintiens enfoncé le **bouton central (la molette)** et bouge la souris.
- **Zoom avant / arrière :** Fais rouler la **molette** vers l'avant ou l'arrière.
- **Déplacer la vue (Panoramique / Pan) :** Maintiens **`Ctrl` + clic molette** et bouge la souris.
- **Recentrer la vue :** Appuie sur la touche **`F`** (*Fit to screen*).
- **Vues standard (Face, Dessus, Droite, Isométrique) :** Appuie sur la **`Barre d'espace`** pour ouvrir le cube d'orientation, puis clique sur la face souhaitée.
- **Se mettre face à une esquisse (Normal à) :** Raccourci magique **`Ctrl + 8`**.

---

## 2. La logique fondamentale de SolidWorks

Dans SolidWorks, 99 % des formes 3D respectent cette règle immuable en deux temps :
$$\text{Choisir un plan} \longrightarrow \text{Tracer une esquisse 2D (fermée)} \longrightarrow \text{Appliquer une fonction 3D (Extrusion, Révolution, Lissage)}$$

### Les 3 règles d'or de l'esquisse :
1. **L'Origine $(0,0,0)$ est ton ancre :** Accroche toujours ton esquisse à l'Origine rouge au centre de l'écran. Ne dessine jamais une pièce "flottante" au milieu de nulle part.
2. **Entièrement contraint (En noir) :** 
   - Une ligne **bleue** = il manque des dimensions ou des contraintes géométriques (elle peut bouger).
   - Une ligne **noire** = entièrement définie et verrouillée (parfait, indispensable en conception pro).
   - Une ligne **rouge/jaune** = sur-contrainte ou conflit géométrique.
3. **L'outil Cotation intelligente (*Smart Dimension*) :** Touche de raccourci **`D`** ou clic dans le ruban Esquisse. Clique sur un trait pour donner sa longueur, ou sur deux traits pour donner un angle.

---

## 3. Tutoriel Pratique n°1 : Modéliser l'Aile Complète (Loft / Lissage)

Une aile d'avion est une surface aérodynamique évolutive (la corde passe de $200\text{ mm}$ à l'emplanture à $130\text{ mm}$ au saumon, avec un vrillage aéro). On utilise pour cela la fonction **Lissage (Loft)**.

### Étape 3.1 : Créer le plan du saumon (à $600\text{ mm}$ de l'emplanture)
1. Dans l'arbre à gauche, clique sur le **Plan de droite** (ou *Plan de dessus* selon ton orientation choisie).
2. Va dans l'onglet **Fonctions** → clique sur **Géométrie de référence** → **Plan**.
3. Règle la distance de décalage à **`600.00 mm`**.
4. Valide avec la coche verte ✔️. Tu as maintenant deux plans parallèles distants de 600 mm (notre demi-envergure).

### Étape 3.2 : Importer le profil d'emplanture ($c_r = 200\text{ mm}$)
1. Dans le menu du haut : **Insertion** → **Courbe** → **Courbe passant par des points XYZ...**
2. Clique sur **Parcourir** et sélectionne le fichier de notre dossier :
   `03_CAO/courbes_profils/SD7037_chord200mm_emplanture.txt`
3. Valide avec **OK**. Une belle courbe bleue 3D du profil SD7037 apparaît.
4. Maintenant, transforme cette courbe en esquisse 2D :
   - Clique sur le **Plan de droite** (ou celui d'origine à $Z=0$).
   - Clique sur **Esquisse** (icône crayon).
   - Appuie sur **`Ctrl + 8`** pour te mettre bien en face.
   - Clique sur l'outil **Convertir les entités** dans le ruban, puis clique sur la courbe 3D du profil et valide ✔️.
   - *Astuce pro bord de fuite :* Prends l'outil **Ligne** et trace un minuscule segment vertical reliant les deux extrémités du bord de fuite (environ $0.4\text{ mm}$) pour que ton esquisse soit un **contour fermé étanche**.
   - Quitte l'esquisse (clique sur l'icône bleue en haut à droite de la zone 3D).

### Étape 3.3 : Importer le profil de saumon ($c_t = 130\text{ mm}$, recul $17.5\text{ mm}$, vrillage $-1.5^\circ$)
1. Réitère **Insertion** → **Courbe** → **Courbe passant par des points XYZ...**
2. Sélectionne le fichier :
   `03_CAO/courbes_profils/SD7037_chord130mm_saumon.txt`
3. Crée une nouvelle esquisse sur le **Plan 1** (celui décalé à $600\text{ mm}$).
4. Utilise **Convertir les entités** pour projeter la courbe du profil sur ce plan.
5. **Appliquer l'alignement du longeron et le vrillage :**
   - Sélectionne toutes les entités du profil.
   - Utilise l'outil **Déplacer les entités** : décale le profil de **`17.5 mm`** vers l'arrière ($X$). Ainsi, le point à 25 % de la corde ($X = 50\text{ mm}$) est parfaitement aligné avec l'emplanture !
   - Utilise l'outil **Faire pivoter les entités** : choisis comme centre de rotation le point du longeron ($X = 50\text{ mm}$, $Y = 0$), et applique un angle de **`-1.5°`** (vrillage négatif / wash-out).
   - Ferme le bord de fuite avec une micro-ligne et quitte l'esquisse.

### Étape 3.4 : Générer le volume par Lissage (Loft)
1. Va dans l'onglet **Fonctions** → clique sur **Bossage/Base lissé** (*Loft*).
2. Dans le cadre rose **Profils**, clique sur le bord de l'esquisse 1 (emplanture), puis sur le bord de l'esquisse 2 (saumon).
   *(Attention : clique approximativement au même endroit sur les deux profils, par exemple sur le bord d'attaque, pour éviter que la surface ne vrille sur elle-même).*
3. Tu vois apparaître un aperçu vert parfait de la demi-aile complète !
4. Valide avec la coche verte ✔️.
5. Enregistre ton fichier : `03_CAO/ORION120_Demi_Aile_Brute.SLDPRT`.

---

## 4. Tutoriel Pratique n°2 : Intégrer les Clés d'Ailes Imprimées 3D (Sans Carbone)

Pour résister au facteur de charge extrême de $6\,g$ (EX-12) **sans tube carbone**, les tronçons sont reliés par des **tubes en PLA+ imprimés à plat** (couches orientées dans le sens de l'envergure pour éviter la rupture entre couches) :

- **Clé centrale d'emplanture ($y = 0$) :** $\varnothing_{\text{ext}} = 14,0\text{ mm}$ (trou interne $\varnothing 6\text{ mm}$, méplat de $1\text{ mm}$ dessous), longueur $280\text{ mm}$ (traverse le pod et pénètre de $110\text{ mm}$ dans chaque aile).
- **Clés jonction $y = 200\text{ mm}$ :** $\varnothing_{\text{ext}} = 12,0\text{ mm}$ (trou $\varnothing 5\text{ mm}$, méplat $1\text{ mm}$), longueur $160\text{ mm}$.
- **Clés jonction $y = 400\text{ mm}$ :** $\varnothing_{\text{ext}} = 8,0\text{ mm}$ plein, longueur $120\text{ mm}$.

### Comment modéliser les logements dans SolidWorks :
1. Sélectionne la face plane de l'emplanture de l'aile ($Z=0$).
2. Clique sur **Esquisse** et appuie sur **`Ctrl + 8`**.
3. Trace un cercle centré à **$X = 52,0\text{ mm}$** du bord d'attaque (zone d'épaisseur maximale du SD7037 : $18,4\text{ mm}$) et centré verticalement dans l'épaisseur.
4. Règle le diamètre à **`14.30 mm`** *(jeu de $+0,3\text{ mm}$ pour compenser le retrait d'impression FDM et laisser coulisser la clé sans forcer)*. Ajoute un petit méplat horizontal en bas de la section pour correspondre à la face plate d'impression de la clé (empêche toute rotation !).
5. Fonction **Enlèvement de matière extrudé** sur **`115 mm`** de profondeur.
6. Après la scission en 3 tronçons (étape suivante), répète la même opération aux jonctions :
   - sur les faces à $y = 200\text{ mm}$ : diamètre **`12.30 mm`** sur **`85 mm`** de profondeur de part et d'autre ;
   - sur les faces à $y = 400\text{ mm}$ : diamètre **`8.30 mm`** sur **`65 mm`** de profondeur.
7. Pense à ajouter une coque interne (fourreau) de $1,2\text{ mm}$ d'épaisseur autour des perçages pour que les efforts à $6\,g$ ne poinçonnent pas la mousse LW-PLA.

*(Voir [`Checklist_Modelisation_SolidWorks.md`](Checklist_Modelisation_SolidWorks.md) pour le tableau récapitulatif complet).*

---

## 5. Tutoriel Pratique n°3 : Découper l'Aile en 3 Tronçons pour l'Impression 3D

Une demi-aile fait $600\text{ mm}$. Ton plateau d'imprimante 3D standard fait $220 \times 220\text{ mm}$ (hauteur max $250\text{ mm}$). Il faut donc découper la demi-aile en **3 tronçons verticaux de $200\text{ mm}$ chacun**.

### La méthode professionnelle (Corps volumiques / Scission) :
1. Crée un plan de référence à **`200 mm`** de l'emplanture :
   - **Géométrie de référence** → **Plan** → Décalage de **200 mm** depuis le plan d'emplanture.
2. Crée un deuxième plan de référence à **`400 mm`** de l'emplanture.
3. Va dans le menu : **Insertion** → **Fonctions** → **Scinder** (*Split*).
4. Dans **Outils d'ajustement**, sélectionne les deux plans créés (Plan 200 mm et Plan 400 mm).
5. Clique sur **Couper la pièce**.
6. Dans le tableau qui apparaît en dessous, coche les **3 corps résultants** :
   - Corps 1 : Tronçon Emplanture ($0 \rightarrow 200\text{ mm}$)
   - Corps 2 : Tronçon Intermédiaire avec aileron ($200 \rightarrow 400\text{ mm}$)
   - Corps 3 : Tronçon Saumon ($400 \rightarrow 600\text{ mm}$)
7. Coche l'option pour enregistrer les corps scindés sous des fichiers distincts :
   - `ORION120_Aile_Troncon1.SLDPRT`
   - `ORION120_Aile_Troncon2.SLDPRT`
   - `ORION120_Aile_Troncon3.SLDPRT`
8. Valide ✔️. Tu as maintenant tes 3 pièces autonomes prêtes à être envoyées vers le slicer d'impression 3D !

### Pions de centrage anti-rotation :
Sur les faces de jonction entre les tronçons (à 200 mm et 400 mm), vers **$X = 115\text{ mm}$** (58 % de la corde) :
- Ajoute un perçage de **$\varnothing 6,3\text{ mm}$** profond de $45\text{ mm}$ de part et d'autre (pour un petit tube/pion imprimé en PLA+ de $\varnothing 6,0\text{ mm} \times 80\text{ mm}$) ; à l'emplanture ($y = 0$), prévois **$\varnothing 8,3\text{ mm}$** pour un pion arrière $\varnothing 8,0\text{ mm} \times 200\text{ mm}$. Cela verrouille parfaitement le calage angulaire entre tronçons.

---

## 6. Tutoriel Pratique n°4 : Modéliser le Fuselage Pod (Cockpit + Support Moteur)

Le fuselage d'ORION-120 est un "pod" profilé aérodynamique qui accueille :
- À l'avant : la caméra FPV inclinable et la batterie Li-ion 3S.
- Au centre : le contrôleur de vol INAV monté à plat avec flèche vers l'avant, le récepteur radio et le GPS sur le dessus.
- À l'arrière : le couple moteur pour hélice propulsive (surélevé sur pylône ou pod décalé pour dégager les $\varnothing 230\text{ mm}$ d'une hélice 9") et la fixation de la poutre vers l'empennage ($\varnothing 24/20\text{ mm}$ si imprimée en 3D, ou manchon $\varnothing 10,2\text{ mm}$ si tube carbone de queue).

### Les étapes de modélisation du Pod :
1. **Nouveau fichier Pièce** → `ORION120_Fuselage_Pod.SLDPRT`.
2. Sur le **Plan de face**, trace la silhouette latérale du fuselage :
   - Longueur totale : **`380 mm`**.
   - Hauteur max : **`65 mm`** (permet d'accueillir un pack Li-ion 3S ou LiPo 3S 2200 mAh).
   - Largeur : **`60 mm`**.
   - Forme profilée goutte d'eau (arrondie à l'avant, affinée vers l'arrière).
3. Utilise la fonction **Bossage extrudé** symétrique (**Plan milieu**) de **`60 mm`**, ou un lissage à 3 sections pour une forme très arrondie.
4. Applique des **Congés** (*Fillet*) de $10\text{ à }15\text{ mm}$ sur les arêtes pour adoucir les angles et réduire la traînée parasite ($C_{D0}$).
5. Évider l'intérieur pour l'impression 3D :
   - Utilise la fonction **Coque** (*Shell*) dans l'onglet Fonctions.
   - Sélectionne la face supérieure (qui servira de verrière / trappe d'accès).
   - Épaisseur de paroi : **`1.6 mm`** (soit 4 périmètres de buse 0.4 mm, très solide pour atterrissage sur le ventre).
   - Valide ✔️. L'intérieur de ton fuselage est creux et prêt à recevoir l'électronique !
6. À l'arrière du pod :
   - Trace un bossage circulaire de 4 à 5 mm d'épaisseur avec 4 trous entraxe $16 \times 19\text{ mm}$ (compatible moteur 2212 et 2814), dégagé d'au moins $120\text{ mm}$ au-dessus de l'axe de la poutre arrière pour laisser passer l'hélice 9".
   - Prévois le manchon de la poutre arrière (diamètre selon choix : $\varnothing 24,3\text{ mm}$ si poutre imprimée 3D, ou $\varnothing 10,2\text{ mm}$ si tube carbone arrière).

---

## 7. Tutoriel Pratique n°5 : L'Empennage en V

L'empennage en V se compose de deux dérives inclinées à **$37.0^\circ$** par rapport à l'horizontale.

1. **Nouveau fichier Pièce** → `ORION120_Empennage_V_Panneau.SLDPRT`.
2. Importer les deux sections avec **Insertion** → **Courbe XYZ** :
   - Emplanture de la dérive : `03_CAO/courbes_profils/NACA0009_chord130mm_baseV.txt`
   - Saumon de la dérive : `03_CAO/courbes_profils/NACA0009_chord80mm_saumonV.txt` (décalé sur un plan à $250\text{ mm}$).
3. Réaliser le **Lissage** entre les deux profils NACA 0009.
4. Créer la fente d'articulation de la gouverne :
   - À 70 % de la corde (soit les derniers 30 % arrières), réalise un enlèvement de matière biseauté à $45^\circ$ pour permettre un débattement de $\pm 20^\circ$ du ruddervator.
5. Support de fixation et calage :
   - Crée une pièce centrale en V à $106^\circ$ d'angle intérieur avec un calage négatif de **$-2,2^\circ$** (nez de l'empennage légèrement incliné vers le bas par rapport à l'aile pour équilibrer la croisière) et un manchon ajusté sur la poutre arrière.

---

## 8. Assemblage Général & Vérification du Centre de Gravité ($X_{CG}$)

C'est ici que toute la puissance de la démarche d'ingénieur prend son sens :

1. Clique sur **Nouveau** → **Assemblage** (`.SLDASM`).
2. Insère le **Fuselage Pod** (fixé sur l'origine).
3. Insère l'**Aile gauche** et l'**Aile droite** (par contrainte de symétrie ou assemblage des tronçons).
4. Insère les **Clés d'ailes imprimées 3D ($\varnothing 14/6$, $\varnothing 12/5$, $\varnothing 8$)** dans les fourreaux de l'aile (contrainte de concentricité + méplat).
5. Insère la **Poutre arrière** et l'**Empennage en V**.
6. **Assigner les matériaux réalistes pour calculer le poids et le centrage :**
   - Clic droit sur les pièces imprimées → **Matériau** → Attribuer une densité équivalente de **LW-PLA expansé** ($\approx 0,55\text{ g/cm}^3$) pour l'aile/empennage et **PLA+** ($1,24\text{ g/cm}^3$) pour les clés d'ailes et le fuselage.
   - Insère des blocs représentant la batterie ($160\text{ à }215\text{ g}$), le moteur ($75\text{ g}$), la Matek F405 ($25\text{ g}$) et les servos ($4 \times 10\text{–}12\text{ g}$).
7. Va dans l'onglet **Évaluer** → **Propriétés de masse** :
   - SolidWorks calcule automatiquement la **masse totale** exacte et la **position $X, Y, Z$ du centre de gravité**.
   - Vérifie que le centre de gravité se trouve bien à **$X = 80\text{ mm} \pm 3\text{ mm}$** en arrière du bord d'attaque d'emplanture (marge statique 12 %, conforme à notre étude XFLR5 !).
   - *Si le CG est trop arrière :* avance simplement le pack batterie vers le nez du pod jusqu'à obtenir l'alignement parfait.

---

## 9. Export pour Impression 3D (Fichiers STL / 3MF) & Règles pour le LW-PLA

Une fois les pièces modélisées :
1. Dans SolidWorks : **Fichier** → **Enregistrer sous**.
2. Choisis le type **STL (`*.stl`)** ou **3MF (`*.3mf`)**.
3. Clique sur le bouton **Options...** avant d'enregistrer :
   - Règle la déviation angulaire et linéaire sur **Fin / Personnalisé** (pour que le bord d'attaque de l'aile soit parfaitement lisse sans facettes visibles).
   - Unités : sélectionne bien **Millimètres**.

### Réglages d'impression recommandés pour le LW-PLA (mousse allégée) :
- **Mode d'impression de l'aile :** Impression en **paroi unique (1 périmètre de 0.4 ou 0.5 mm)**, mode vase ou couture alignée au bord de fuite, avec remplissage interne gyroïde à 3 % ou cloisons d'allègement intégrées en CAO.
- **Température de buse :** $235^\circ\text{C} \text{ à } 245^\circ\text{C}$ (déclenche l'expansion du gaz moussant pour diviser la masse par deux).
- **Débit (Flow) :** $50\,\% \text{ à } 55\,\%$.
- **Plateau chauffant :** $55^\circ\text{C} \text{ à } 60^\circ\text{C}$ avec colle ou laque.

---

## 10. Aide-mémoire : Les Raccourcis Indispensables

| Raccourci Clavier | Action |
|---|---|
| **`Ctrl + N`** | Nouveau document (Pièce, Assemblage, Mise en plan) |
| **`Ctrl + S`** | Enregistrer |
| **`Ctrl + 8`** | Vue Normale à la face ou à l'esquisse active |
| **`Ctrl + Z`** | Annuler la dernière action |
| **`Barre d'espace`** | Sélecteur de vue & cube d'orientation 3D |
| **`F`** | Recadrer toute la pièce à l'écran (*Fit to screen*) |
| **`S`** | Ouvre la barre d'outils contextuelle ultra-rapide sous la souris |
| **Clic Molette enfoncé** | Faire pivoter la vue 3D |
| **`Ctrl` + Clic Molette** | Déplacer latéralement la vue (Pan) |
| **`Maj` + Clic Molette** | Zoom progressif |
| **`D`** | Outil Cotation intelligente (*Smart Dimension*) |
| **Touche Échap (`Esc`)** | Quitter l'outil en cours ou désélectionner |
