# Études XFLR5 — méthode

Logiciel gratuit : http://www.xflr5.tech

## Organisation des fichiers
- `profils/` : fichiers `.dat` des profils (source : base de données de l'UIUC)
- `xflr5/` : fichiers de projet `.xfl`
- `resultats/` : captures et exports de polaires (CSV)

## Protocole
1. **Analyse 2D des profils (XFoil)** : analyse « Type 1 » à Re = 80k, 100k, 140k, 180k, 230k ; Ncrit = 9 ; α de −4° à 14°. Comparer CL/CD, CL^1,5/CD et Cm.
2. **Analyse 3D de l'aile** : panneaux à la géométrie de `parametres.py`, analyse « Type 1 » (vitesse fixe, 12 m/s), méthode VLM2 puis panneaux 3D pour comparer.
3. **Avion complet** : aile + empennage en V + masses ponctuelles (bilan de masse), analyse « Type 2 » (portance = poids) → point neutre et marge statique.
4. **Stabilité** : analyse « Type 7 » → valeurs propres des modes longitudinaux et latéraux.

Chaque étude = une capture + un paragraphe d'interprétation dans le rapport.
