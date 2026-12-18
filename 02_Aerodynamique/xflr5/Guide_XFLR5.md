# Guide d'utilisation XFLR5 pour ORION-120

> XFLR5 est extrait et disponible ici :
> `C:\Users\edgar\OneDrive\Bureau\xflr5_v6.62_win64\xflr5_v6.62_win64\xflr5.exe`

---

## 1. Importer les profils aérodynamiques
Tous les profils au format `.dat` nécessaires sont dans `02_Aerodynamique/profils/` :
- **Aile :** `clarky.dat`, `sd7037.dat`, `e387.dat`, `mh32.dat`, `s7012.dat`
- **Empennage en V :** `naca0009.dat` (profil symétrique fin)

**Procédure dans XFLR5 :**
1. Lancer `xflr5.exe`.
2. Menu **File** → **Direct Foil Design** (ou raccourci `F6`).
3. Menu **Foil** → **Open...** et sélectionner tous les fichiers `.dat` du dossier `02_Aerodynamique/profils/`.
4. Sauvegarder le projet sous `02_Aerodynamique/xflr5/ORION120_aero.xfl`.

---

## 2. Analyse 2D (Module XFoil / Direct Foil Analysis - F8)

### Paramètres de calcul
Pour chaque profil (notamment SD7037, Clark Y, E387, MH32, S7012) :
1. Menu **Analysis** → **Define an Analysis** (raccourci `F8`).
2. Type d'analyse : **Type 1 (Fixed Speed / Reynolds)**.
3. Paramètres :
   - N<sub>crit</sub> = 9 (turbulence atmosphérique standard).
   - Nombres de Reynolds Re à balayer :
     - Re = 80 000 (saumon à vitesse de décrochage V<sub>s</sub> ≈ 9 m/s).
     - Re = 100 000.
     - Re = 140 000 (croisière à 12 m/s).
     - Re = 180 000.
     - Re = 230 000 (vitesse maximale ≈ 20 m/s).
4. Plage d'incidence : de α = -4° à +14° avec un pas de 0.5°.
5. Cliquer sur **Analyze**.

### Grandeurs à extraire et comparer
- **Finesse max :** pic de C<sub>L</sub> / C<sub>D</sub>.
- **Indicateur d'endurance :** pic de C<sub>L</sub><sup>1.5</sup> / C<sub>D</sub> (croisière à consommation minimale).
- **Stabilité de tangage :** valeur de C<sub>m0</sub> (doit rester modérée pour ne pas surcharger l'empennage).
- **Tolérance au décrochage :** progressivité de l'arrondi de C<sub>L</sub>(α) au-delà de C<sub>L,max</sub>.

---

## 3. Analyse 3D de l'Aile et de l'Avion Complet (Wing and Plane Design - F7)

1. Menu **Wing** → **New Wing**.
2. Renseigner la géométrie d'après `parametres.py` :
   - Envergure totale b = 1.20 m (demi-envergure y = 0.60 m).
   - Corde d'emplanture c<sub>r</sub> = 0.200 m.
   - Corde de saumon c<sub>t</sub> = 0.130 m.
   - Flèche bord d'attaque : ajustée (`+17,5 mm` au saumon) pour avoir l'axe du longeron/clés rectiligne au quart avant (25 % de la corde).
   - Profil retenu issu de la phase 2D (ex: SD7037).
3. Ajouter l'empennage en V :
   - Surface totale : 525 cm² (262,5 cm² par panneau : corde 130 → 80 mm sur 250 mm développés le long du panneau). Le calcul Purser & Campbell (`empennage_v.py`) donne 423 cm² comme minimum requis.
   - Dièdre Γ = 36.7° par rapport à l'horizontale.
   - Bras de levier l<sub>t</sub> = 0.55 m.
   - Profil : `NACA 0009`.
4. Masse et inertie :
   - Définir la masse totale à 1.10 kg et positionner les masses ponctuelles (batterie à l'avant, servos, moteur à l'arrière).
5. Lancer l'analyse VLM2 pour vérifier :
   - La position du point neutre X<sub>np</sub>.
   - Le centrage X<sub>cg</sub> offrant une marge statique comprise entre 8 % et 15 % de la CMA (cible optimale **12 %**, soit **X<sub>CG</sub> = 80 mm** pour X<sub>NP</sub> = 100,3 mm).
