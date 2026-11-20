# Protocole d'essais au sol — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 20/11/2026 | Edgar Ferat | Protocoles prêts pour phases 4 et 5 (avant revue FRR) |

Tous ces essais doivent être validés **avant le premier vol** (Revue d'Aptitude au Vol — FRR) et documentés par photos et tableaux de mesures pour le rapport technique.

---

## Essai 1 — Caractérisation mécanique des éprouvettes imprimées (Phase 4)

**Objectif :** mesurer la résistance réelle en flexion du PLA+ imprimé à plat (vs imprimé debout) et calibrer la densité du LW-PLA.

1. **Éprouvettes :**
   - 3 tubes d'essai $\varnothing 14/6\text{ mm}$ ($L = 220\text{ mm}$) imprimés **à plat** sur le méplat (sens nominal).
   - 1 tube témoin $\varnothing 14/6\text{ mm}$ imprimé **debout** (pour illustrer l'anisotropie inter-couches).
2. **Montage (flexion 3 points ou porte-à-faux) :**
   - Poser sur deux appuis espacés de $L = 180\text{ mm}$ ; suspendre progressivement des masses connues au milieu (bouteilles d'eau pesées sur balance de cuisine, seau + sable) jusqu'à rupture ou grande déformation.
   - Relever la flèche au centre (réglet fixe) à chaque palier de charge ($+500\text{ g}$).
3. **Exploitation :**
   - Calculer la contrainte de rupture $\sigma_r = \frac{F_{max} L}{4} \cdot \frac{D/2}{I}$ et le module de Young expérimental $E = \frac{\Delta F \cdot L^3}{48\,I\,\Delta \delta}$.
   - **Critère d'acceptation :** $\sigma_r \ge 45\text{ MPa}$ à plat (valide le coefficient de sécurité de [`calcul_tube_imprime.py`](../04_Structure/calcul_tube_imprime.py)).

---

## Essai 2 — Essai de chargement statique de l'aile assemblée à 4 g et 6 g (EX-12)

**Objectif :** prouver que l'aile assemblée avec ses clés imprimées en 3D supporte 6 g sans rupture ni déboîtement.

1. **Montage :** retourner l'avion assemblé **sur le dos** (extrados vers le bas), caler le fuselage central solidement sur un berceau en mousse sur une table.
2. **Répartition de la charge (approximation de portance elliptique) :**
   - Pour $MTOW = 1,10\text{ kg}$, charge totale d'essai à **4 g (limite)** = $4 \times 1,10 = \mathbf{4,40\text{ kg}}$ ($2,20\text{ kg}$ par aile), et à **6 g (extrême)** = **6,60 kg** ($3,30\text{ kg}$ par aile).
   - Répartir par sacs de sable / riz sur chaque demi-aile (en intercalant du carton/mousse pour ne pas poinçonner le LW-PLA) :
     - 55 % de la demi-charge sur le tronçon 1 ($0 \to 200\text{ mm}$),
     - 35 % sur le tronçon 2 ($200 \to 400\text{ mm}$),
     - 10 % sur le tronçon 3 ($400 \to 600\text{ mm}$).
3. **Mesures :** mesurer la flèche en bout d'aile à 1 g, 2 g, 4 g (vérifier le retour à zéro après déchargement = domaine élastique), puis charger brièvement à 6 g.
4. **Critère d'acceptation :** aucune fissure, aucun décollement aux jonctions, flèche réversible après décharge à 4 g, tenue à 6 g sans rupture pendant 10 s.

---

## Essai 3 — Banc de poussée statique et consommation électrique (EX-10)

**Objectif :** vérifier que la poussée statique est $\ge 0,6 \times \text{poids}$ (soit $\ge 660\text{ g}$ à 1,10 kg, $\ge 720\text{ g}$ à 1,20 kg) et mesurer le courant maximal réel des cellules Li-ion.

1. **Montage :** fixer le moteur sur un support rigide en L posé sur une balance numérique tarée (poussée dirigée vers le bas pour appuyer sur le plateau, ou bascule à 90°). Brancher un wattmètre en série entre la batterie et l'ESC.
2. **Sécurité :** **aucune personne dans le plan de rotation de l'hélice** ; montage bridé solidement à l'établi.
3. **Relevés (à 25 %, 50 %, 75 %, 100 % des gaz) :** noter tension $U$ (V), courant $I$ (A), puissance $P_{elec}$ (W) et poussée $T$ (g). Tester 2 ou 3 hélices repliables (ex. 8×6, 9×5, 9×6).
4. **Critères d'acceptation :**
   - Poussée à 100 % $\ge 0,6 \times MTOW$ (objectif confortable $\ge 0,8\text{–}1,0 \times MTOW$).
   - Courant max inférieur au courant continu autorisé par le pack batterie et l'ESC.
   - Température moteur et ESC acceptable après 30 s à 75 % gaz.

---

## Essai 4 — Pesée, centrage réel et vérification des débattements

1. Peser l'avion complet prêt à voler (avec batterie et hélice) : comparer chaque sous-ensemble au bilan de masse prévisionnel de [`Note_dimensionnement.md`](../02_Aerodynamique/Note_dimensionnement.md).
2. Poser l'avion sur deux pointes d'équilibrage placées à **$X_{CG} = 80\text{ mm}$** en arrière du bord d'attaque d'emplanture. Ajuster la position longitudinale de la batterie jusqu'à obtenir une assiette horizontale ou très légèrement piquante ($1^\circ$ à $2^\circ$).
3. Mesurer au réglet/rapporteur les débattements de chaque gouverne (ailerons ±12–15°, V-tail ±15–18°) et vérifier la symétrie droite/gauche.

---

## Essai 5 — Test de portée radio (EX-15) et validation Failsafe (EX-14)

1. Activer le mode **Range Test** (puissance réduite) de l'émetteur ExpressLRS : vérifier la continuité du signal à au moins 50–100 m au sol (équivalent à > 1 km à pleine puissance).
2. **Hélice retirée :** armer sur établi, éteindre volontairement la radiocommande et vérifier que dans la seconde qui suit, INAV coupe le moteur (au sol) / passe en mode `RTH` et positionne les gouvernes correctement.
