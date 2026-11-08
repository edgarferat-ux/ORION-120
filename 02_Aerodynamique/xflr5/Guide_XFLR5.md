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
   - $N_{crit} = 9$ (turbulence atmosphérique standard).
   - Nombres de Reynolds $Re$ à balayer :
     - $Re = 80\,000$ (saumon à vitesse de décrochage $V_s \approx 9\text{ m/s}$).
     - $Re = 100\,000$.
     - $Re = 140\,000$ (croisière à $12\text{ m/s}$).
     - $Re = 180\,000$.
     - $Re = 230\,000$ (vitesse maximale $\approx 20\text{ m/s}$).
4. Plage d'incidence : de $\alpha = -4^\circ$ à $+14^\circ$ avec un pas de $0.5^\circ$.
5. Cliquer sur **Analyze**.

### Grandeurs à extraire et comparer
- **Finesse max :** pic de $C_L / C_D$.
- **Indicateur d'endurance :** pic de $C_L^{1.5} / C_D$ (croisière à consommation minimale).
- **Stabilité de tangage :** valeur de $C_{m0}$ (doit rester modérée pour ne pas surcharger l'empennage).
- **Tolérance au décrochage :** progressivité de l'arrondi de $C_L(\alpha)$ au-delà de $C_{L,max}$.

---

## 3. Analyse 3D de l'Aile et de l'Avion Complet (Wing and Plane Design - F7)

1. Menu **Wing** → **New Wing**.
2. Renseigner la géométrie d'après `parametres.py` :
   - Envergure totale $b = 1.20\text{ m}$ (demi-envergure $y = 0.60\text{ m}$).
   - Corde d'emplanture $c_r = 0.200\text{ m}$.
   - Corde de saumon $c_t = 0.130\text{ m}$.
   - Flèche bord d'attaque : ajustée pour avoir un longeron rectiligne au quart avant (25 % de la corde).
   - Profil retenu issu de la phase 2D (ex: SD7037).
3. Ajouter l'empennage en V :
   - Surface totale : $423\text{ cm}^2$ ($211\text{ cm}^2$ par panneau).
   - Dièdre $\Gamma = 36.7^\circ$ par rapport à l'horizontale.
   - Bras de levier $l_t = 0.55\text{ m}$.
   - Profil : `NACA 0009`.
4. Masse et inertie :
   - Définir la masse totale à $1.10\text{ kg}$ et positionner les masses ponctuelles (batterie à l'avant, servos, moteur à l'arrière).
5. Lancer l'analyse VLM2 pour vérifier :
   - La position du point neutre $X_{np}$.
   - Le centrage $X_{cg}$ offrant une marge statique de $10\text{ à }12\,\%$ de la CMA ($1.7\text{ à }2.0\text{ cm}$ en avant du point neutre).
