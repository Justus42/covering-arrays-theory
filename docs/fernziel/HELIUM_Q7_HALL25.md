Außerhalb der Stufen, ungeprüft, kein Status.

# Helium: $M/c_T$ bei $q = 7$ und nicht vererbte Bögen in `Hall(25)`

Datum: 25.12.2026  
Branch: `helium/q7-hall25` (von `main` @ `7ff6b39`, nach Merge von `#770`)  
Hardware: 4 vCPU (`Intel(R) Xeon(R) CPU @ 2.00GHz`), 15 GiB RAM, Ubuntu 24.04  
Werkzeuge: `gcc 13.3.0` (`-O3 -Wall -Wextra -lm`), Python `3.12.16` (**nur Standardbibliothek**, keine externen Pakete)  
Verifier-Integrität: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer.  
*(Ausdrückliche Vorgabe: keine bestehenden Dateien geändert.)*

---

## Kurzfassung

1. **Teil 1 — $M(T)/c_T$ bei $q = 7$ im Fenster $7 \le c_T \le 28$ (Fortsetzung von [`HELIUM_M_L1.md`](HELIUM_M_L1.md), Nr. 398):**
   - **Bezug-OA:** Gemessen gegen den linearen Reed–Solomon-Code $C_{\mathrm{RS}} = OA(7^5; 5, 7, 7)$ (`|C_RS| = 16 807`). Exakter $L^1$-Abstand über alle markierten Kopien von $C_{\mathrm{RS}}$ ist bei $q = 7$ rechnerisch nicht machbar; daher wird $D_{\mathrm{RS}}(T) := |T \triangle C_{\mathrm{RS}}| = c_T + 2|R|$ angegeben und gegen alle 147 Einzelkoordinaten-Transpositionen geprüft (`D_swap_ub == D_RS` bei allen 30 Zeugen). Nicht gruppenaffine $OA(7^5; 5, 7, 7)$ sind gemäß dem Literaturzitat in [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4.1 (Kokkala–Krotov–Östergård für $q = 7$, dort aus Nr. 305 zitiert, hier nicht primär nachgelesen) nicht vorhanden; `C*` tritt erst bei $q = p^2 \ge 9$ auf.
   - **Spitzenwert im Fenster $7 \le c_T \le 28$:** Mit einer hier gefundenen **Schattenkugel-Konstruktion** (`shball_s4`: $R = \{r_0\} \cup \{\mathrm{sh}_{i,j}(e_0)\}$, $|R| = 7$, $|E| = 29$) ergibt sich exakt **$c_T = 22$, $D_{\mathrm{RS}} = 36$, $M(T) = 29$, $M/c_T = \mathbf{1{,}31818}$** (erreicht exakt die Obergrenze $M = |E| = (c_T + D_{\mathrm{RS}})/2$). Alle geschlossenen Vorläufer aus `GEGENLESE_REF_DOT.md` (`glue_4`: `1,25000`, `chain_1`: `1,20000`, `bridge_2`: `1,13333`, `bridge_3`: `1,12000`, `stars_2..5`: `1,20000`) sowie unser SA-Sweep (`max M/c_T = 1,28571` bei $c_T = 28$) werden damit übertroffen. Im direkten Kontext über dem Fenster steigt die Schattenkugel-Familie leicht weiter: **`shball_s5`** ($c_T = 32, D_{\mathrm{RS}} = 54, M = 43, M/c_T = \mathbf{1{,}34375}$) und **`shball_s6`** ($c_T = 45, D_{\mathrm{RS}} = 77, M = 60, M/c_T = \mathbf{1{,}33333}$, `ub = 1,35556`).
   - **Wächst $M/c_T$ mit $q$ im Fenster $q \le c_T \le 4q$?** Die bisher gefundenen **unteren Schranken** fallen von $q = 4$ (`2,50000`) und $q = 5$ (`2,60000`) stark auf $q = 7$ (**`1,31818`**) ab. Ein struktureller Grund (keine Unmöglichkeitsaussage!): $4q$ beträgt $4{,}00\times$ einer vollen 1-Scheibe $q^{q-3}$ bei $q = 4$, $0{,}80\times$ bei $q = 5$, aber nur **$0{,}0117\times$** bei $q = 7$. Um $M/c_T > 2$ zu erreichen, müsste die mittlere eindeutige Lochüberdeckung je Wort in $E$ mindestens $\binom{q}{2}/2 = 10{,}5$ von $21$ Flächen betragen (gegen $3{,}0$ bei $q = 4$ und $5{,}0$ bei $q = 5$).
2. **Teil 2 — Nicht vererbte 24-Bögen in `Hall(25)` (Fortsetzung von [`STAERKE5_R_HALL_NEON.md`](STAERKE5_R_HALL_NEON.md), Nachtrag 269):**
   - **Exakte erschöpfende Suche ohne Knotenlimit (`0` abgebrochen)** unter vollständiger Symmetriereduktion des ererbten Lagenstabilisators (`|Stab_G(IIb)| = 600`, `|Stab_G(Ib)| = 7 200`):
     - **Typ IIb `(625, {0, 1})`:** **15 Tasks**, **8 530** kanonische 3-Sekanten-Tripel, **`903 942 642` Knoten** $\Rightarrow$ **`0` nicht vererbte 24-Bögen**.
     - **Typ Ib `(625, {0, 650})`:** **1 Task**, **41** kanonische 3-Sekanten-Tripel, **`95 539 919` Knoten** $\Rightarrow$ **`0` nicht vererbte 24-Bögen**.
     - **Gesamt:** **8 571** kanonische Tripel, **`999 482 561` Knoten**, **`0` abgebrochen**, **`0` Lösungen**.
   - **Folgerung (mit `STAERKE5_R_HALL_NEON.md` Teil (b)):** In `Hall(25)` sind damit **unbedingt** alle Bögen der Form in Typ IIb `(625, {0, 1})` und Typ Ib `(625, {0, 650})` **vererbt**:
     - Typ IIb: **unbedingtes globales Hindernis** (`0` Bögen an allen 24 Punkten von $\ell_\infty \setminus \{625, 642\}$) **und unbedingte strenge lokale Reinheit** (an $u = \sigma_D(625) = 642$ existieren genau die 600 vererbten Kegelschnitte mit `0` gemischten 25-Büscheln).
     - Typ Ib: jeder Bogen der Form ergänzt sich am einzigen Punkt $E = \sigma_D(625) = 642$ $\Rightarrow$ kein 25-Büschel, keine Schicht.
     - `Hall(9)` mit seinen 360 nicht vererbten Ovalen und 288 gemischten Büscheln bleibt damit eine $q = 3$-Ausnahme in diesen beiden Lagentypen.

---

## Teil 1: $M(T)/c_T$ gegen $D_{\mathrm{RS}}$ bei $q = 7$

### 1.1 Bezug-OA, Abstandsbegriff und Prüfmethodik

- **Bezug-OA:** $C_{\mathrm{RS}} = \{x \in \mathbb{F}_7^7 : \sum_{i=0}^6 x_i \equiv 0,\; \sum_{i=0}^6 i x_i \equiv 0 \pmod 7\}$, $|C_{\mathrm{RS}}| = 7^5 = 16\,807$, $|[7]^7| = 7^7 = 823\,543$, $\binom{7}{2} = 21$ Flächenprojektionen.
- **Nicht gruppenaffine OAs:** In [`LEMMA_Z_ST1Q_KLEIN_OPUS.md`](LEMMA_Z_ST1Q_KLEIN_OPUS.md) §4.1 wird für Primzahl $q = 7$ die Klassifikation von Kokkala–Krotov–Östergård zitiert (dort aus Nr. 305 übernommen, hier nicht primär nachgelesen), nach der jedes exakte $OA(7^3; 3, 5, 7)$ gruppenaffin ist; der bekannte nicht gruppenaffine Code `C*` existiert erst für $q = p^2 \ge 9$.
- **Grenze des $L^1$-Abstands:** Die exakte Minimierung über alle markierten Kopien von $C_{\mathrm{RS}}$ (Isotopieklasse der Größe $\sim 10^{22}$) ist bei $q = 7$ nicht machbar. Wir messen deshalb
  $$D_{\mathrm{RS}}(T) := |T \triangle C_{\mathrm{RS}}| = c_T + 2|R| \qquad (R = C_{\mathrm{RS}} \setminus T,\; E = T \setminus C_{\mathrm{RS}})$$
  und prüfen zusätzlich alle $7 \cdot \binom{7}{2} = 147$ Einzelkoordinaten-Transpositionen (`swap_{x_j: a \leftrightarrow b}(C_RS)`): bei allen 30 abgelegten Zeugen gilt `D_swap_ub == D_RS`.
- **Beweisbare Exaktheit für $D_{\mathrm{RS}} < 16$:** Nach Lemma N0 (`LEMMA_Z_ST1Q_KLEIN_OPUS.md` §3) unterscheiden sich zwei verschiedene exakte $OA(7^5; 5, 7, 7)$ in mindestens $2^{7-2} = 32$ Wörtern ($|C_0 \triangle C_1| \ge 32$). Für alle Zeugen mit $|T \triangle C_{\mathrm{RS}}| < 16$ — hier `star_c5` ($D = 7$), `star_c6` ($D = 8$), `shball_s2` ($D = 12$), `chain_1` ($D = 14$) und `stars_2` ($D = 14$) — ist $C_{\mathrm{RS}}$ daher **beweisbar** das eindeutig nächste exakte OA ($D(T) = D_{\mathrm{RS}}(T)$).
- **Delta-Format & volle Verifikation:** Jeder Zeuge wird kompakt als $(R, E)$ abgelegt und durch **zwei unabhängige Programme** — `check_q7.c` (C) und `verify_all_q7.py` (Python) — auf der **vollen** Schicht $T = (C_{\mathrm{RS}} \setminus R) \cup E$ geprüft:
  1. $R \subseteq C_{\mathrm{RS}}$, $E \cap C_{\mathrm{RS}} = \emptyset$, keine Duplikate, Alphabet $\{0,\dots,6\}$.
  2. Geradeneinfach ($d_{\min}(T) \ge 2$): paarweise $d_H(E, E) \ge 2$, und für jedes $e \in E$ per exaktem Syndrom $(s_0, s_1)$, dass sein eindeutiger Abstand-1-Nachbar in $C_{\mathrm{RS}}$ (falls $s_0 \ne 0$) in $R$ liegt.
  3. Blockierend (`holes == 0`): alle 21 Projektionen auf sämtlichen $16\,807$ Flächen sind abgedeckt.
  4. Exaktes Matching $M(T) = \nu(G_2(T))$ auf allen nicht-isolierten Knoten von $G_2(T)$ (unabhängiges spärliches Edmonds-Blossom in C und Python; `blossom_sparse.h` zusätzlich gegen `helium_m_l1/blossom.h` auf `300/300` Zufallsgraphen exakt abgeglichen; alle 30 Zeugen zeigen `M_c == M_py`).

### 1.2 Übertragung der $q = 5$-Ideen und die neue Schattenkugel-Familie

- **Warum direkte 1-/2-Scheiben-Füllungen bei $c_T \le 28$ scheitern:** In `q = 5` hatten die Spitzenzeugen (`q5_c15_D067_M39`: $|R| = 26, |E| = 41, M = 39$) eine Dichte von $\sim 52\%$ in zwei parallelen Scheiben (`50` Wörter), wodurch jedes Wort in $E$ im Mittel `6,34 / 10` Flächen von $R$ abdeckte (`flip(R)` deckte 25/26). Bei $q = 7$ umfasst schon eine einzige Scheibe $7^4 = 2\,401$ Wörter; $c_T \le 28$ lässt dort weder einen vollen Scheiben-Trade noch die nötige Überdeckungsdichte $\binom{7}{2}/2 = 10{,}5$ von $21$ Flächen je Wort in $E$ zu. Die `q = 7`-Instanzen der `GEGENLESE_REF_DOT.md`-Familien `glue_1` ($c = 2\,401$) und `glue_2` ($c = 686$) liegen weit außerhalb des Fensters; nur `glue_4` ($c = 28, |R| = 7, M = 35, M/c = 1{,}25000$), `chain_1` ($c = 10, |R| = 2, M = 12, M/c = 1{,}20000$) und `bridge_2/3` ($c = 15, 25$, $M/c = 1{,}13333, 1{,}12000$) fallen hinein.
- **Neue Schattenkugel-Konstruktion (`construct_shball_q7.c`):** Aus der Struktur des SA-Treibers `q7_plane_c25_R007_D039_M032` extrahierten wir ein allgemeines Bauprinzip: Wähle $e_0 \notin C_{\mathrm{RS}}$ mit Abstand-1-Nachbar $r_0 \in C_{\mathrm{RS}}$ (z. B. $r_0 = 0$, $e_0 = (1, 0, 0, 0, 0, 0, 0)$) und eine Koordinatenmenge $S \subseteq \{1,\dots,6\}$ der Größe $s$:
  $$R := \{r_0\} \cup \{\mathrm{sh}_{\{i, j\}}(e_0) : i < j \in S\}, \qquad |R| = 1 + \binom{s}{2}.$$
  Dann deckt **ein einziges Wort $e_0 \in E$** gleichzeitig alle $6$ Flächen von $r_0$ durch Koordinate $0$ sowie alle $\binom{s}{2}$ Flächen $\{i, j\}$ von $r_0$ und von sämtlichen Schatten $\mathrm{sh}_{\{i, j\}}(e_0)$ ab (für $s = 6$ sogar alle $21$ Flächen von $r_0$!). Analog liefert ein $e_p$ mit $s_0 = 0, s_1 \ne 0$ (ohne Abstand-1-Nachbar in $C_{\mathrm{RS}}$, z. B. $e_p = (1, 6, 0, 0, 0, 0, 0)$) die reine Schattenmenge `shpure_s` mit $|R| = \binom{s}{2}$.
- Eine konfliktfreie Set-Cover-Optimierung für $E$ (`construct_shball_q7.c`, $400$ Läufe + Lösch- und 1-für-2-Reduktion) liefert folgende vollständig verifizierte Werte:

| Familie | $s$ | $\|R\|$ | $\|E\|$ | $c_T$ | $D_{\mathrm{RS}}$ | $M(T)$ | $M/c_T$ | $M_{\mathrm{ub}}/c_T$ | löschbar in $E$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `shball_s2` | 2 | 2 | 10 | 8 | 12 | 10 | 1,25000 | 1,25000 | 0 |
| `shpure_s3` | 3 | 3 | 15 | 12 | 18 | 15 | 1,25000 | 1,25000 | 0 |
| `shball_s3` | 3 | 4 | 18 | 14 | 22 | 18 | **1,28571** | 1,28571 | 0 |
| `shpure_s4` | 4 | 6 | 27 | 21 | 33 | 27 | **1,28571** | 1,28571 | 0 |
| **`shball_s4`** | **4** | **7** | **29** | **22** | **36** | **29** | **1,31818** | **1,31818** | **0** |
| `shball_p8` | 4+1 | 8 | 34 | 26 | 42 | 34 | 1,30769 | 1,30769 | 0 |
| *`shpure_s5` (Kontext)* | *5* | *10* | *41* | *31* | *51* | *41* | *1,32258* | *1,32258* | *0* |
| *`shball_s5` (Kontext)* | *5* | *11* | *43* | *32* | *54* | *43* | *1,34375* | *1,34375* | *0* |
| *`shball_s6` (Kontext)* | *6* | *16* | *61* | *45* | *77* | *60* | *1,33333* | *1,35556* | *0* |

### 1.3 Ergebnisübersicht $q = 7$ ($7 \le c_T \le 28$)

Vier parallele 60-s-Läufe von `search_q7_minc.c` (`plane`, `box2`, `2slice`, `free`, zusammen $\approx 29{,}8$ Mio. Schritte, plus $4 \times 10$ s für $c_T = 7\dots 15$ und `search_q7_fixed.c`) kombiniert mit `construct_q7.py` und `construct_shball_q7.c` ergeben die besten unabhängig verifizierten Zeugen je $c_T$ (für $c_T \in \{7, 9, 11\}$ kein streng kleiner-`|R|` Minimalzeuge in den Läufen gefunden):

| $c_T$ | $\|R\|$ | $\|E\|$ | $D_{\mathrm{RS}}$ | `D_swap_ub` | $M(T)$ | $M/c_T$ | $M_{\mathrm{ub}}/c_T$ | Zeuge (`witnesses/`) |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| *5 (Kontext)* | *1* | *6* | *7* | *7* | *6* | *1,20000* | *1,20000* | `q7_cf_star_ctx_c05_R001.txt` |
| *6 (Kontext)* | *1* | *7* | *8* | *8* | *7* | *1,16667* | *1,16667* | `q7_cf_star_ctx_c06_R001.txt` |
| 8 | 2 | 10 | 12 | 12 | 10 | 1,25000 | 1,25000 | `q7_shball_s2_c08_R002_D012_M010.txt` |
| 10 | 2 | 12 | 14 | 14 | 12 | 1,20000 | 1,20000 | `q7_cf_chain1_c10_R002.txt` |
| 12 | 3 | 15 | 18 | 18 | 15 | 1,25000 | 1,25000 | `q7_shpure_s3_c12_R003_D018_M015.txt` |
| 13 | 3 | 16 | 19 | 19 | 16 | 1,23077 | 1,23077 | `q7_box2_c13_R003_D019_M016.txt` |
| 14 | 4 | 18 | 22 | 22 | 18 | 1,28571 | 1,28571 | `q7_shball_s3_c14_R004_D022_M018.txt` |
| 15 | 4 | 19 | 23 | 23 | 19 | 1,26667 | 1,26667 | `q7_free_c15_R004_D023_M019.txt` |
| 16 | 4 | 20 | 24 | 24 | 20 | 1,25000 | 1,25000 | `q7_2slice_c16_R004_D024_M020.txt` |
| 17 | 4 | 21 | 25 | 25 | 21 | 1,23529 | 1,23529 | `q7_2slice_c17_R004_D025_M021.txt` |
| 18 | 4 | 22 | 26 | 26 | 22 | 1,22222 | 1,22222 | `q7_box2_c18_R004_D026_M022.txt` |
| 19 | 5 | 24 | 29 | 29 | 24 | 1,26316 | 1,26316 | `q7_2slice_c19_R005_D029_M024.txt` |
| 20 | 5 | 25 | 30 | 30 | 25 | 1,25000 | 1,25000 | `q7_2slice_c20_R005_D030_M025.txt` |
| 21 | 6 | 27 | 33 | 33 | 27 | 1,28571 | 1,28571 | `q7_shpure_s4_c21_R006_D033_M027.txt` |
| **22** | **7** | **29** | **36** | **36** | **29** | **1,31818** | **1,31818** | `q7_shball_s4_c22_R007_D036_M029.txt` |
| 23 | 6 | 29 | 35 | 35 | 29 | 1,26087 | 1,26087 | `q7_2slice_c23_R006_D035_M029.txt` |
| 24 | 6 | 30 | 36 | 36 | 30 | 1,25000 | 1,25000 | `q7_2slice_c24_R006_D036_M030.txt` |
| 25 | 7 | 32 | 39 | 39 | 32 | 1,28000 | 1,28000 | `q7_sh2ball_s3_c25_R007_D039_M032.txt` |
| 26 | 8 | 34 | 42 | 42 | 34 | 1,30769 | 1,30769 | `q7_shball_p8_c26_R008_D042_M034.txt` |
| 27 | 7 | 34 | 41 | 41 | 34 | 1,25926 | 1,25926 | `q7_2slice_c27_R007_D041_M034.txt` |
| 28 | 8 | 36 | 44 | 44 | 36 | 1,28571 | 1,28571 | `q7_box2_c28_R008_D044_M036.txt` |

### 1.4 Globale Kurve $\max_{7 \le c_T \le 28,\, D_{\mathrm{RS}} \ge D} M/c_T$ und Vergleich mit $q = 4, 5$

| Nebenbedingung ($q = 7$) | bestes $M/c_T$ | $M$ | $c_T$ | $D_{\mathrm{RS}}$ | Zeuge |
|---|---:|---:|---:|---:|---|
| $D_{\mathrm{RS}} \ge 12$ (bis $36$) | **1,31818** | 29 | 22 | 36 | `q7_shball_s4_c22_R007_D036_M029.txt` |
| $D_{\mathrm{RS}} \ge 42$ | 1,30769 | 34 | 26 | 42 | `q7_shball_p8_c26_R008_D042_M034.txt` |
| $D_{\mathrm{RS}} \ge 44$ | 1,28571 | 36 | 28 | 44 | `q7_box2_c28_R008_D044_M036.txt` |

**Direkter Vergleich im Fenster $q \le c_T \le 4q$:**

| $q$ | $Q = q^{q-2}$ | Fenster $c_T$ | 1-Scheibe $q^{q-3}$ | $4q / q^{q-3}$ | gef. $\max D$ | gef. $\max M/c_T$ | Abstandsbegriff |
|---:|---:|---|---:|---:|---:|---:|---|
| 4 | 16 | $4 \dots 16$ | 4 | 4,00 | 36 | **2,50000** ($c=4, D=18$) | exakt (alle 6 912 OAs) |
| 5 | 125 | $5 \dots 20$ | 25 | 0,80 | 80 | **2,60000** ($c=15, D=67$) | exakt (alle 298 598 400 OAs) |
| 7 | 16 807 | $7 \dots 28$ | 2 401 | 0,0117 | 44 | **1,31818** ($c=22, D_{\mathrm{RS}}=36$) | $D_{\mathrm{RS}}$ (exakt für $D_{\mathrm{RS}} < 16$) |

**Einordnung & Abgrenzung:** Im angefragten Fenster wächst unsere untere Schranke für $\max M/c_T$ von $q = 5$ auf $q = 7$ **nicht**, sondern fällt von `2,60` auf `1,32` (Belegart: heuristische Suche + geschlossene/konstruktive Familien — **kein** Beweis einer oberen Schranke für $q = 7$). Alle `q = 7`-Zeugen innerhalb des Fensters liegen exakt auf $M = |E| = (c_T + D_{\mathrm{RS}})/2$. Die Schattenkugeln deuten zudem auf ein langsames Ansteigen mit $|R|$ hin (`1,250 -> 1,286 -> 1,318 -> 1,344` für $s = 2..5$), bleiben aber bei $c_T \le 28$ weit unter `2,0`.

---

## Teil 2: Nicht vererbte 24-Bögen in `Hall(25)` (Typ IIb und Typ Ib)

### 2.1 Exakte Symmetriereduktion (`prep_hall25.py` & `verify_hall25_symmetry.py`)

Grundlage ist exakt die Konstruktion von `Hall(25)` ($q = 5, Q = 25, n = 651$) aus [`verify_hall25_and_lemmas.py`](../../scripts/fernziel/staerke5_r_hall_neon/verify_hall25_and_lemmas.py) (reine Derivation von $PG(2, 25)$ an $D = \mathbb{F}_5 \cup \{\infty\}$, mit $V = 625 = (m_0)$, $m_0 = 5$, $\sigma_D(V) = 642 = (m_0^5)$, `a = Linie 0`, `b = Linie 1` bzw. `b = Linie 650`).

Ein Bogen der Form $K$ ist genau dann **nicht vererbt**, wenn sein affiner Teil $K_{\mathrm{aff}}$ mindestens 3 verschiedene Punkte auf einer $PG(2, 25)$-Geraden $\ell$ durch eine Richtung $d \in D$ besitzt. Da $d \in D \implies d \ne m_0$, trifft $\ell$ jede sichtbare affine Gerade durch $V$ in genau einem Punkt (`23` in Typ IIb, `24` in Typ Ib).

Die ererbte Kollineationsgruppe $G$ (Ordnung $3\,600\,000$) liefert folgende Lagenstabilisatoren (jede Untergruppe von $\mathrm{Aut}(\mathcal{H}(25))$ liefert eine **vollständige** Repräsentantenmenge):
- **Typ IIb `(625, {0, 1})`:** $|\mathrm{Stab}_G(625, \{0, 1\})| = 24 \times 25 = \mathbf{600}$.
  - Die 25 Punkte $u \in \ell_\infty \setminus \{625\}$ zerfallen in **5 Bahnen**:
    - `u = 642` ($\sigma_D(V)$, Länge 1, $|\mathrm{Stab}_{\mathrm{lin}}(u)| = 24$): alle 6 Richtungen von $D$ bilden **1 Bahn**.
    - `u = 645` ($D^*$, Länge 6, $|\mathrm{Stab}_{\mathrm{lin}}(u)| = 4$): **4 $D$-Bahnen** (`0 [2], 1 [1], 3 [2], inf [1]`).
    - `u = 626` (geerbt, Länge 6, $|\mathrm{Stab}_{\mathrm{lin}}(u)| = 4$): **3 $D$-Bahnen** (`0 [2], 2 [2], 4 [2]`).
    - `u = 627` (geerbt, Länge 6, $|\mathrm{Stab}_{\mathrm{lin}}(u)| = 4$): **4 $D$-Bahnen** (`0 [1], 1 [2], 2 [2], 4 [1]`).
    - `u = 630` (geerbt, Länge 6, $|\mathrm{Stab}_{\mathrm{lin}}(u)| = 4$): **3 $D$-Bahnen** (`0 [2], 1 [2], 2 [2]`).
  - Die 25 $V$-Translationen $(x, y) \mapsto (x + r, y + m_0 r)$ fixieren $V, a, b, u, d$ und operieren transitiv auf den 25 parallelen Geraden der Richtung $d$ $\Rightarrow$ o. B. d. A. $\ell = \ell_0(d)$ durch $(0, 0)$.
  - Reduktion der gültigen nicht-kollinearen Tripel auf $\ell_0(d)$ unter dem vollen Stabilisator von $(V, \{a, b\}, u, \ell_0(d))$ (inkl. passender $V$-Translationen): insgesamt **8 530** kanonische Tripel über 15 Tasks.
- **Typ Ib `(625, {0, 650})`:** $|\mathrm{Stab}_G(625, \{0, 650\})| = 288 \times 25 = \mathbf{7\,200}$.
  - Alle 6 Richtungen von $D$ bilden **1 Bahn** $\Rightarrow$ o. B. d. A. $d = \infty$, $\ell_0 = \{x = 0\}$ (24 sichtbare Punkte, $t \in \mathbb{F}_{25}^*$).
  - Der Geradenstabilisator (Ordnung 48) reduziert alle `1 760` gültigen nicht-kollinearen Tripel auf exakt **41** kanonische Tripel (1 Task).

`verify_hall25_symmetry.py` bestätigt unabhängig die **100%-Abdeckung** aller 25 Punkte $u \in \ell_\infty \setminus \{625\}$, aller 6 Richtungen in $D$, sowie die exakten Bahnsummen sämtlicher `8 530 + 41 = 8 571` kanonischen Tripel (alle Punkte strikt auf sichtbaren Geraden).

### 2.2 Vollständige Ergebnisse der exakten Suche (`search_hall25.c`)

`search_hall25.c` repräsentiert jede sichtbare affine Gerade als 25-Bit-Maske (`uint32_t dom[K]`, $K = 23$ für IIb, $K = 24$ für Ib), führt bei jeder Zuweisung exaktes Vorwärtsprüfen über die Inzidenzmatrix `J[651][651]` aus (`dom[k] &= ~line_mask[J[p][q]][k]`) und verzweigt nach MRV. **Ohne Knotenlimit** (`max_nodes = 0`, `0` abgebrochen; vollständiges Log in [`hall25_full_log.txt`](../../scripts/fernziel/helium_q7_hall25/hall25_full_log.txt)):

| Task | Typ | $u$ | `|u_orb|` | $d \in D$ | `|d_orb|` | Reps (erledigt) | Abbrüche | Funde | Knoten | CPU-Zeit (s) |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | IIb | 626 (geerbt) | 6 | 0 | 2 | 770 | 0 | **0** | 81 674 535 | 85,80 |
| 1 | IIb | 626 (geerbt) | 6 | 2 | 2 | 770 | 0 | **0** | 81 632 605 | 78,06 |
| 2 | IIb | 626 (geerbt) | 6 | 4 | 2 | 770 | 0 | **0** | 81 455 549 | 76,04 |
| 3 | IIb | 627 (geerbt) | 6 | 0 | 1 | 400 | 0 | **0** | 42 387 113 | 37,91 |
| 4 | IIb | 627 (geerbt) | 6 | 1 | 2 | 770 | 0 | **0** | 81 522 280 | 84,52 |
| 5 | IIb | 627 (geerbt) | 6 | 2 | 2 | 770 | 0 | **0** | 81 619 961 | 79,43 |
| 6 | IIb | 627 (geerbt) | 6 | 4 | 1 | 400 | 0 | **0** | 42 361 741 | 42,38 |
| 7 | IIb | 630 (geerbt) | 6 | 0 | 2 | 770 | 0 | **0** | 81 576 080 | 73,13 |
| 8 | IIb | 630 (geerbt) | 6 | 1 | 2 | 770 | 0 | **0** | 81 610 547 | 86,38 |
| 9 | IIb | 630 (geerbt) | 6 | 2 | 2 | 770 | 0 | **0** | 81 695 807 | 76,80 |
| **10** | **IIb** | **642 ($\sigma_D(V)$)** | **1** | **0** | **6** | **400** | **0** | **0** | **42 356 358** | **35,06** |
| 11 | IIb | 645 ($D^*$) | 6 | 0 | 2 | 386 | 0 | **0** | 40 921 989 | 40,18 |
| 12 | IIb | 645 ($D^*$) | 6 | 1 | 1 | 202 | 0 | **0** | 21 418 180 | 22,57 |
| 13 | IIb | 645 ($D^*$) | 6 | 3 | 2 | 386 | 0 | **0** | 40 935 252 | 41,60 |
| 14 | IIb | 645 ($D^*$) | 6 | `inf` | 1 | 196 | 0 | **0** | 20 774 645 | 22,88 |
| **15** | **Ib** | **— (affin)** | **1** | **`inf`** | **6** | **41** | **0** | **0** | **95 539 919** | **111,25** |
| **Σ** | | | | | | **8 571** | **0** | **0** | **999 482 561** | **993,99** |

Warum endet jeder einzelne Repräsentant bei Typ IIb in exakt $\sim 106\,000$ Knoten (und bei Typ Ib in $\sim 2{,}33$ Mio. Knoten)? Nach Platzieren von $\{u, p_1, p_2, p_3\}$ bleiben 20 sichtbare Geraden mit Domänengröße `19`–`21`; jedes weitere platzierte Wort fügt $d$ neue Sekanten hinzu (`d=4: 19 → d=5: 15 → d=6: 10 → d=7: 6 → d=8: 3 → d=9: 0`). Ohne die globale algebraische Inzidenzstruktur eines Kegelschnitts bricht nahezu jeder Zweig bereits in Tiefe 9 (IIb) bzw. Tiefe 10–11 (Ib) ab.

### 2.3 Positivkontrollen und unabhängige Gegenprüfungen

1. **Positivkontrolle Typ IIb (`10/10` bestanden):** `10` bekannte vererbte Kegelschnitt-24-Bögen an $u = 642$ (`5` Typ $a$, `5` Typ $b$), jeweils auf 3 ihrer Punkte fixiert, wurden von `search_hall25.c` exakt wiedergefunden (`10` Lösungen in `1 059 895` Knoten, `0,97 s`).
2. **Positivkontrolle Typ Ib (`5/5` bestanden):** `5` bekannte vererbte Kegelschnitt-24-Bögen in `(625, {0, 650})`, jeweils auf 3 ihrer Punkte fixiert, wurden exakt wiedergefunden (`5` Lösungen in `11 663 877` Knoten, `15,80 s`).
3. **Unabhängiger Python-MRV-Abgleich:** Auf der IIb-Positivkontrolle `(428, 137, 226)` stimmt die Knotenzahl exakt überein: C `(1, 101007)` = Python `(1, 101007)`. Ebenso bestätigt Python `(0, 106514)` / `(0, 106491)` für Task 0 (`rep 0, 1`), `(0, 103951)` / `(0, 106665)` für Task 10 (`rep 0, 1`) und `(0, 105812)` / `(0, 106368)` für Task 14 (`rep 0, 1`).
4. **Zweiter C-Löser (`search_hall25_ib.c`, `probe=4`):** Bestätigt Task 15 `rep 0` unabhängig mit `0` Lösungen (`1 009 037` Knoten durch Failed-Literal-Probing und Common-Conflict-Elimination).

### 2.4 Folgerungen für `Hall(25)` und Abgrenzung

Da **0 nicht vererbte Bögen** existieren, entfallen die Folgefragen (Typverteilung, gemischte Büschel aus nicht vererbten Bögen, Fortsetzung zur Schicht). Zusammen mit [`STAERKE5_R_HALL_NEON.md`](STAERKE5_R_HALL_NEON.md) Teil (b) folgt **unbedingt** für `Hall(25)`:
- **Typ IIb `(625, {0, 1})`:** Alle 24 Punkte von $\ell_\infty \setminus \{625, 642\}$ tragen `0` Bögen der Form; an $u = 642$ existieren genau die 600 vererbten Kegelschnitt-Bögen (`300` Typ $a$, `300` Typ $b$) mit `0` gemischten 25-Büscheln (nur 12 rein-$a$ und 12 rein-$b$).
- **Typ Ib `(625, {0, 650})`:** Jeder Bogen der Form ist vererbt und ergänzt sich im eindeutigen Punkt $E = \sigma_D(625) = 642$; damit gibt es kein 25-Büschel und keine Schicht.

**Offen / Abgrenzung:** Die Erschöpfung ist eine exakte C-/Python-Aufzählung ohne formales DRAT- oder Lean-Zertifikat. Sie deckt **Typ IIb** und **Typ Ib** in `Hall(25)` ($q = 5$) vollständig ab; die übrigen Lagentypen von `Hall(25)` (Ia, IIa, IIIa–IIIc) sowie größere Hall-Ebenen ($q \ge 7$) bleiben offen.

---

## Reproduktion & Ablage

Alle Dateien liegen unter [`scripts/fernziel/helium_q7_hall25/`](../../scripts/fernziel/helium_q7_hall25/):
- **C-Quellen (nur Standardbibliothek):** `blossom_sparse.h`, `check_q7.c`, `search_q7.c`, `search_q7_fixed.c`, `search_q7_minc.c`, `construct_shball_q7.c`, `search_hall25.c`, `search_hall25_ib.c`, `sa_hall25_ib.c`.
- **Python-Skripte (nur Standardbibliothek; `prep_hall25.py` importiert `ebenen9.py` read-only):** `construct_q7.py`, `verify_all_q7.py`, `collect_q7_curve.py`, `prep_hall25.py`, `verify_hall25_symmetry.py`.
- **Zeugen & Protokolle:** `witnesses/` (30 verifizierte `q = 7`-Delta-Dateien), `hall25_full_log.txt`, `output.txt`, `laufzeit.txt`, `run_all.sh`, `SHA256SUMS`.

```bash
./scripts/fernziel/helium_q7_hall25/run_all.sh                  # Verifikation aller 30 q=7-Zeugen, Symmetrie, PosCtrl, IIb u=642 & Ib
FULL_HALL25=1 ./scripts/fernziel/helium_q7_hall25/run_all.sh    # inkl. aller 15 IIb-Tasks (8 530 Reps, ~4 min auf 4 vCPU)
RUN_SEARCH=1 ./scripts/fernziel/helium_q7_hall25/run_all.sh     # inkl. q=7-Konstruktionen & SA-Laeufen
(cd scripts/fernziel/helium_q7_hall25 && sha256sum -c SHA256SUMS)
```

---

## HANDOVER

```text
branch: helium/q7-hall25
base: main (7ff6b39, nach #770)
target: Teil 1 q=7 M/c_T vs D_RS (7<=c_T<=28); Teil 2 nicht vererbte Boegen Hall(25) Typ IIb & Ib
files: neu (HELIUM_Q7_HALL25.md + scripts/fernziel/helium_q7_hall25/* inkl. 30 Zeugen) / 0 geaendert / geschuetzte Pfade: leer
gate_status: verifiers SHA256 3/3 OK; git diff main -- verifiers/ leer; helium_q7_hall25 SHA256 OK
deviations: exakter L1-Abstand bei q=7 nicht machbar (gemessen gegen C_RS, plus 147 Einzelkoordinaten-Swaps; exakt fuer D_RS<16 per Lemma N0)
unverified: q=7 nur untere Schranken (keine Obergrenze); Hall(25) ohne DRAT/Lean; Typen Ia, IIa, IIIa-IIIc und q>=7 offen; Fremdgegenlese offen
repro: ./scripts/fernziel/helium_q7_hall25/run_all.sh (Details siehe laufzeit.txt und SHA256SUMS)
decision_question: Fremdgegenlese; ggf. Hall(25) Typ IIIa-IIIc/Ia/IIa oder q=7 oberhalb c_T=28 (z. B. shball_s6 / 2-Scheiben)
```
