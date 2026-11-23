# Note de Synthèse Aérodynamique — Résultats XFLR5 v6.62

**Projet :** ORION-120 · **Auteur :** Edgar Ferat · **Date de mise à jour :** 20/11/2026  
**Fichiers sources :**  
- Projet XFLR5 : [`ORION120_aero.xfl`](xflr5/ORION120_aero.xfl)  
- Point d'export 3,5° : [`OpPoint_3.5deg.txt`](xflr5/OpPoint_3.5deg.txt)  
- Script d'extraction et de vérification : [`extraire_xflr5.py`](scripts/extraire_xflr5.py) (exports CSV dans [`resultats/`](resultats/))

---

## 1. Analyse 2D des Profils (XFoil, Re = 140 000, Ncrit = 9)

Les données ci-dessous sont **extraites directement des polaires calculées dans `ORION120_aero.xfl`** :

| Profil (Re = 140k) | C<sub>L,max</sub> | Finesse max (C<sub>l</sub>/C<sub>d</sub>)<sub>max</sub> | Critère d'endurance max (C<sub>l</sub><sup>1,5</sup>/C<sub>d</sub>) | En croisière (C<sub>l</sub> ≈ 0,62) | C<sub>m</sub> en croisière |
|---|---|---|---|---|---|
| **SD7037-092-88** | **1,260** (à 10,0°, décrochage doux jusqu'à 12°) | **64,5** (à C<sub>l</sub> = 0,89) | **63,7** | C<sub>d</sub> = 0,01159, **C<sub>l</sub>/C<sub>d</sub> = 55,4** | -0,0776 |
| **MH 32 (8,7 %)** | 1,144 (à 10,0°) | 63,2 (à C<sub>l</sub> = 0,82) | 58,7 | C<sub>d</sub> = 0,01147, C<sub>l</sub>/C<sub>d</sub> = 54,4 | -0,0618 |
| **CLARK Y** | 1,311 (à 10,0°) | 62,6 (à C<sub>l</sub> = 0,97) | 66,3 | C<sub>d</sub> = 0,01323, C<sub>l</sub>/C<sub>d</sub> = 47,8 | -0,0895 |
| **E387** | 1,240 (à 10,0°) | 72,1 (à C<sub>l</sub> = 1,13) | 76,6 | C<sub>d</sub> = 0,01438, C<sub>l</sub>/C<sub>d</sub> = 43,0 | -0,0851 |

![Comparaison des profils 2D sous XFLR5](resultats/comparaison_profils_2d_Re140k.png)

### Justification du choix : **SD7037** (Aile) et **NACA 0009** (Empennage en V)
- **Pourquoi le SD7037 bat l'E387 en croisière :** l'E387 n'atteint sa finesse maximale qu'à très forte portance (C<sub>l</sub> = 1,13, vol très lent de planeur). Au régime de croisière d'ORION-120 (C<sub>l</sub> ≈ 0,62 à 12 m/s), l'E387 souffre d'un bulbe de décollement laminaire qui fait grimper sa traînée (C<sub>d</sub> = 0,01438, finesse 43). Le **SD7037** évite ce bulbe à C<sub>l</sub> = 0,62 (**20 % de traînée en moins**, finesse 55,4).
- **Pourquoi le SD7037 bat le MH 32 et le Clark Y :** par rapport au MH 32, le SD7037 offre une marge de portance nettement supérieure (C<sub>L,max</sub> = 1,260 contre 1,144) avec un plateau de décrochage très progressif entre 9,5° et 12°. Par rapport au Clark Y, il gagne +16 % de finesse en croisière et réduit le moment piqueur (C<sub>m</sub> = -0,078 contre -0,090).
- **Épaisseur disponible pour les clés imprimées 3D :** le profil `sd7037.dat` mesure **9,20 %** d'épaisseur max à 30% de corde, soit **18,4 mm** à l'emplanture (c = 200 mm), **16,2 mm** à y = 200 mm et **14,1 mm** à y = 400 mm — suffisant pour loger nos tubes d'assemblage imprimés (Ø 14 → 12 → 8 mm).
- **Empennage en V (`NACA 0009`) :** analysé à Re = 80 000 et 100 000 dans `ORION120_aero.xfl` (C<sub>L,max</sub> ≈ 0,80 à 8°, symétrique, traînée faible).

---

## 2. Analyse 3D de l'Avion Complet (VLM2 à V = 12,0 m/s)

> [!IMPORTANT]
> **Précision méthodologique (calcul inviscide VLM2) :** la polaire `T1-12.0 m/s-VLM2` a été calculée en écoulement non visqueux (`PCd = 0`). Elle fournit avec précision la portance 3D, la répartition en envergure, la traînée induite C<sub>Di</sub>, le point neutre X<sub>NP</sub> et le moment de tangage C<sub>m</sub>, tandis que la traînée parasite totale (C<sub>D0</sub> = 0,035) est apportée par notre bilan visqueux [`trainee_parasite.py`](scripts/trainee_parasite.py).

![Analyse 3D XFLR5 VLM2 — Portance, Stabilité, Répartition envergure](resultats/analyse_3d_stabilite_trim.png)

### A. Point de croisière réel à 12,0 m/s (M = 1,10 kg)
- La portance nécessaire pour équilibrer W = 1,10 × 9,81 = 10,79 N à 12,0 m/s (S = 0,198 m²) vaut :

  > **C<sub>L,crois</sub> = 2W / (ρ · S · V²) = 0,618**

- Dans la polaire 3D VLM2 de `ORION120_aero.xfl`, ce C<sub>L</sub> = 0,618 est atteint à une **incidence de α = 4,74°** (avec C<sub>Di</sub> ≈ 0,0163).
- *(Note : à α = 3,5° dans `OpPoint_3.5deg.txt`, on a C<sub>L</sub> = 0,508 et C<sub>Di</sub> = 0,01097, ce qui correspond soit à 0,90 kg à 12 m/s, soit à 1,10 kg à 13,2 m/s).*

### B. Point neutre exact, correction du centrage (X<sub>CG</sub>) et équilibre (trim)
En dérivant la courbe C<sub>m</sub>(C<sub>L</sub>) calculée autour du centrage de test X<sub>CG,test</sub> = 65,0 mm :

> **dC<sub>m</sub> / dC<sub>L</sub> = −0,2110  ⇒  X<sub>NP</sub> = X<sub>CG,test</sub> − c̄ · (dC<sub>m</sub> / dC<sub>L</sub>) = 65,0 − 167,5 × (−0,2110) = 100,3 mm**


*(Attention à ne pas confondre le centre de poussée `XCP = 92,5 mm` à α = 3,5° avec le point neutre `XNP = 100,3 mm` : `XCP` varie avec l'incidence alors que `XNP` est fixe).*

| Centrage X<sub>CG</sub> (depuis BA emplanture) | Marge statique (X<sub>NP</sub> − X<sub>CG</sub>) / c̄ | C<sub>m</sub> en croisière (C<sub>L</sub> = 0,618) | Verdict EX-11 (8 % à 15 %) |
|---|---|---|---|
| 65,0 mm *(test initial XFLR5)* | **21,1 %** | -0,107 (trop piqueur) | ❌ Trop centré avant (nez lourd) |
| **80,2 mm (≈ 80 mm, recommandé)** | **12,0 %** | **-0,051** | ✅ **Optimal (cœur de plage)** |
| Plage autorisée [75,2 mm ; 86,9 mm] | 8 % à 15 % | -0,069 à -0,027 | ✅ Conforme EX-11 |

- **Conséquence pour la CAO (SolidWorks) et le réglage de vol :**
  1. Le repère de centrage sous l'aile doit être placé à **X<sub>CG</sub> = 80 mm** du bord d'attaque d'emplanture (et non 65 mm).
  2. À X<sub>CG</sub> = 80 mm et avec un empennage en V calé à 0°, l'avion présente un léger moment piqueur en croisière (C<sub>m</sub> = -0,051). Un **calage négatif de l'empennage d'environ -2° à -2,5°** (ou un léger trim à cabrer des *ruddervators* en vol) annulera C<sub>m</sub> au point de croisière sans perte de finesse notable.

### C. Validation du vrillage négatif (-1,5°) et rendement de forme
- La courbe de répartition en envergure issue de `OpPoint_3.5deg.txt` montre que le C<sub>l</sub> local atteint son maximum à y = ± 123 mm (C<sub>l</sub> = 0,541, dans le tronçon d'emplanture) puis décroît régulièrement vers le saumon (C<sub>l</sub> = 0,32 à y = 560 mm).
- L'emplanture décrochera donc avant les ailerons et les bouts d'ailes : l'avion reste sain et manœuvrable au roulis à l'approche du décrochage.
- Le facteur d'Oswald inviscide de la voilure complète (aile + empennage en V dièdre 37°) ressort à **e<sub>VLM2</sub> = 1,02** ; en incluant la traînée visqueuse dépendante du C<sub>L</sub> et le fuselage, l'hypothèse **e = 0,80** de `parametres.py` est réaliste et prudente.

---

## 3. Travaux XFLR5 restant à finaliser (optionnels avant FRR)
1. Compléter les 2 polaires 2D manquantes (`SD7037` à Re = 180 000 et `NACA 0009` à Re = 60 000) pour exécuter une analyse 3D visqueuse sans avertissement d'interpolation.
2. Lancer une **analyse de stabilité dynamique (Type 7)** dans XFLR5 avec le centrage mis à jour à X<sub>CG</sub> = 80 mm et les inerties estimées de l'assemblage SolidWorks, pour vérifier l'amortissement des modes longitudinaux (oscillation d'incidence, phugoïde) et latéraux (roulis hollandais, mode spiral).
