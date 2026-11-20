# Note de Synthèse Aérodynamique — Résultats XFLR5 v6.62

**Projet :** ORION-120 · **Auteur :** Edgar Ferat · **Date de mise à jour :** 20/11/2026  
**Fichiers sources :**  
- Projet XFLR5 : [`ORION120_aero.xfl`](xflr5/ORION120_aero.xfl)  
- Point d'export 3,5° : [`OpPoint_3.5deg.txt`](xflr5/OpPoint_3.5deg.txt)  
- Script d'extraction et de vérification : [`extraire_xflr5.py`](scripts/extraire_xflr5.py) (exports CSV dans [`resultats/`](resultats/))

---

## 1. Analyse 2D des Profils (XFoil, Re = 140 000, Ncrit = 9)

Les données ci-dessous sont **extraites directement des polaires calculées dans `ORION120_aero.xfl`** :

| Profil (Re = 140k) | $C_{L,\max}$ | Finesse max $(C_l/C_d)_{\max}$ | Critère d'endurance max $(C_l^{1,5}/C_d)$ | En croisière ($C_l \approx 0,62$) | $C_m$ en croisière |
|---|---|---|---|---|---|
| **SD7037-092-88** | **1,260** (à 10,0°, décrochage doux jusqu'à 12°) | **64,5** (à $C_l = 0,89$) | **63,7** | $C_d = 0,01159$, **$C_l/C_d = 55,4$** | $-0,0776$ |
| **MH 32 (8,7 %)** | 1,144 (à 10,0°) | 63,2 (à $C_l = 0,82$) | 58,7 | $C_d = 0,01147$, $C_l/C_d = 54,4$ | $-0,0618$ |
| **CLARK Y** | 1,311 (à 10,0°) | 62,6 (à $C_l = 0,97$) | 66,3 | $C_d = 0,01323$, $C_l/C_d = 47,8$ | $-0,0895$ |
| **E387** | 1,240 (à 10,0°) | 72,1 (à $C_l = 1,13$) | 76,6 | $C_d = 0,01438$, $C_l/C_d = 43,0$ | $-0,0851$ |

![Comparaison des profils 2D sous XFLR5](resultats/comparaison_profils_2d_Re140k.png)

### Justification du choix : **SD7037** (Aile) et **NACA 0009** (Empennage en V)
- **Pourquoi le SD7037 bat l'E387 en croisière :** l'E387 n'atteint sa finesse maximale qu'à très forte portance ($C_l = 1,13$, vol très lent de planeur). Au régime de croisière d'ORION-120 ($C_l \approx 0,62$ à $12\text{ m/s}$), l'E387 souffre d'un bulbe de décollement laminaire qui fait grimper sa traînée ($C_d = 0,01438$, finesse 43). Le **SD7037** évite ce bulbe à $C_l = 0,62$ (**20 % de traînée en moins**, finesse 55,4).
- **Pourquoi le SD7037 bat le MH 32 et le Clark Y :** par rapport au MH 32, le SD7037 offre une marge de portance nettement supérieure ($C_{L,\max} = 1,260$ contre $1,144$) avec un plateau de décrochage très progressif entre $9,5^\circ$ et $12^\circ$. Par rapport au Clark Y, il gagne +16 % de finesse en croisière et réduit le moment piqueur ($C_m = -0,078$ contre $-0,090$).
- **Épaisseur disponible pour les clés imprimées 3D :** le profil `sd7037.dat` mesure **9,20 %** d'épaisseur max à $30\%$ de corde, soit **18,4 mm** à l'emplanture ($c = 200\text{ mm}$), **16,2 mm** à $y = 200\text{ mm}$ et **14,1 mm** à $y = 400\text{ mm}$ — suffisant pour loger nos tubes d'assemblage imprimés ($\varnothing 14 \rightarrow 12 \rightarrow 8\text{ mm}$).
- **Empennage en V (`NACA 0009`) :** analysé à $Re = 80\,000$ et $100\,000$ dans `ORION120_aero.xfl` ($C_{L,\max} \approx 0,80$ à $8^\circ$, symétrique, traînée faible).

---

## 2. Analyse 3D de l'Avion Complet (VLM2 à V = 12,0 m/s)

> [!IMPORTANT]
> **Précision méthodologique (calcul inviscide VLM2) :** la polaire `T1-12.0 m/s-VLM2` a été calculée en écoulement non visqueux (`PCd = 0`). Elle fournit avec précision la portance 3D, la répartition en envergure, la traînée induite $C_{Di}$, le point neutre $X_{NP}$ et le moment de tangage $C_m$, tandis que la traînée parasite totale ($C_{D0} = 0,035$) est apportée par notre bilan visqueux [`trainee_parasite.py`](scripts/trainee_parasite.py).

![Analyse 3D XFLR5 VLM2 — Portance, Stabilité, Répartition envergure](resultats/analyse_3d_stabilite_trim.png)

### A. Point de croisière réel à 12,0 m/s (M = 1,10 kg)
- La portance nécessaire pour équilibrer $W = 1,10 \times 9,81 = 10,79\text{ N}$ à $12,0\text{ m/s}$ ($S = 0,198\text{ m}^2$) vaut :
  $$C_{L,\text{croisière}} = \frac{2W}{\rho S V^2} = \mathbf{0,618}$$
- Dans la polaire 3D VLM2 de `ORION120_aero.xfl`, ce $C_L = 0,618$ est atteint à une **incidence de $\alpha = 4,74^\circ$** (avec $C_{Di} \approx 0,0163$).
- *(Note : à $\alpha = 3,5^\circ$ dans `OpPoint_3.5deg.txt`, on a $C_L = 0,508$ et $C_{Di} = 0,01097$, ce qui correspond soit à $0,90\text{ kg}$ à $12\text{ m/s}$, soit à $1,10\text{ kg}$ à $13,2\text{ m/s}$).*

### B. Point neutre exact, correction du centrage ($X_{CG}$) et équilibre (trim)
En dérivant la courbe $C_m(C_L)$ calculée autour du centrage de test $X_{CG,\text{test}} = 65,0\text{ mm}$ :
$$\frac{dC_m}{dC_L} = -0,2110 \quad \Longrightarrow \quad X_{NP} = X_{CG,\text{test}} - \bar c\,\frac{dC_m}{dC_L} = 65,0 - 167,5 \times (-0,2110) = \mathbf{100,3\text{ mm}}$$

*(Attention à ne pas confondre le centre de poussée `XCP = 92,5 mm` à $\alpha = 3,5^\circ$ avec le point neutre `XNP = 100,3 mm` : `XCP` varie avec l'incidence alors que `XNP` est fixe).*

| Centrage $X_{CG}$ (depuis BA emplanture) | Marge statique $\frac{X_{NP} - X_{CG}}{\bar c}$ | $C_m$ en croisière ($C_L = 0,618$) | Verdict EX-11 (8 % à 15 %) |
|---|---|---|---|
| $65,0\text{ mm}$ *(test initial XFLR5)* | **21,1 %** | $-0,107$ (trop piqueur) | ❌ Trop centré avant (nez lourd) |
| **$80,2\text{ mm}$ ($\approx 80\text{ mm}$, recommandé)** | **12,0 %** | **$-0,051$** | ✅ **Optimal (cœur de plage)** |
| Plage autorisée $[75,2\text{ mm} ; 86,9\text{ mm}]$ | 8 % à 15 % | $-0,069$ à $-0,027$ | ✅ Conforme EX-11 |

- **Conséquence pour la CAO (SolidWorks) et le réglage de vol :**
  1. Le repère de centrage sous l'aile doit être placé à **$X_{CG} = 80\text{ mm}$** du bord d'attaque d'emplanture (et non 65 mm).
  2. À $X_{CG} = 80\text{ mm}$ et avec un empennage en V calé à $0^\circ$, l'avion présente un léger moment piqueur en croisière ($C_m = -0,051$). Un **calage négatif de l'empennage d'environ $-2^\circ$ à $-2,5^\circ$** (ou un léger trim à cabrer des *ruddervators* en vol) annulera $C_m$ au point de croisière sans perte de finesse notable.

### C. Validation du vrillage négatif ($-1,5^\circ$) et rendement de forme
- La courbe de répartition en envergure issue de `OpPoint_3.5deg.txt` montre que le $C_l$ local atteint son maximum à $y = \pm 123\text{ mm}$ ($C_l = 0,541$, dans le tronçon d'emplanture) puis décroît régulièrement vers le saumon ($C_l = 0,32$ à $y = 560\text{ mm}$).
- L'emplanture décrochera donc avant les ailerons et les bouts d'ailes : l'avion reste sain et manœuvrable au roulis à l'approche du décrochage.
- Le facteur d'Oswald inviscide de la voilure complète (aile + empennage en V dièdre $37^\circ$) ressort à **$e_{VLM2} = 1,02$** ; en incluant la traînée visqueuse dépendante du $C_L$ et le fuselage, l'hypothèse **$e = 0,80$** de `parametres.py` est réaliste et prudente.

---

## 3. Travaux XFLR5 restant à finaliser (optionnels avant FRR)
1. Compléter les 2 polaires 2D manquantes (`SD7037` à $Re = 180\,000$ et `NACA 0009` à $Re = 60\,000$) pour exécuter une analyse 3D visqueuse sans avertissement d'interpolation.
2. Lancer une **analyse de stabilité dynamique (Type 7)** dans XFLR5 avec le centrage mis à jour à $X_{CG} = 80\text{ mm}$ et les inerties estimées de l'assemblage SolidWorks, pour vérifier l'amortissement des modes longitudinaux (oscillation d'incidence, phugoïde) et latéraux (roulis hollandais, mode spiral).
