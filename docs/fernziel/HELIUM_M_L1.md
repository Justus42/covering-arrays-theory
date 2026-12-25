Außerhalb der Stufen, ungeprüft, kein Status.

# Helium: großes Matching $M(T)$ bei großem $L^1$-Abstand? ($q = 4, 5$)

Datum: 25.12.2026  
Branch: `helium/m-l1-abstand` (von `main` @ `55f12ec`, nach Merge von `#766`)  
Hardware: 4 vCPU (`Intel(R) Xeon(R) CPU @ 2.00GHz`), 15 GiB RAM, Ubuntu 24.04  
Werkzeuge: `gcc 13.3.0` (`-O3 -Wall -Wextra -lm`), Python `3.12.16` (**nur Standardbibliothek**, keine externen Pakete)  
Verifiers: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer.  
*(Ausdrückliche Vorgabe: keine bestehenden Dateien geändert.)*

---

## 1. Fragestellung und Kurzantwort

**Frage** ([`GEGENLESE_REF_DOT.md`](GEGENLESE_REF_DOT.md) Teil 2 Punkt 2; Kontext [`THEOREMS.md`](../THEOREMS.md) Nr. 389, 393, 396):  
Gibt es geradeneinfache blockierende Schichten $T \subseteq [q]^q$ mit Überschuss $c_T = |T| - Q$ ($Q = q^{q-2}$, Fenster $q \le c_T \le 4q$), die **gleichzeitig** großes exaktes Matching $M(T) = \nu(G_2(T))$ **und** großen exakten $L^1$-Abstand
$$D(T) := \min_{C_0 \text{ exaktes } OA(Q;\,q-2,q,q)} |T \triangle C_0| = |T| + Q - 2 \max_{C_0} |T \cap C_0|$$
besitzen?

**Kurzantwort:**
1. **Ja.** Für beide geprüften Ordnungen $q = 4$ und $q = 5$ gibt es geradeneinfache blockierende Schichten mit **großem $L^1$-Abstand** und **großem $M(T)/c_T$**, die zudem fast exakt an der universellen Knotenüberdeckungsschranke
   $$M(T) \le \tau(G_2(T)) \le \min_{C_0} |T \setminus C_0| = \frac{c_T + D(T)}{2}$$
   liegen (oft mit exakter Gleichheit, Lücke $0$–$2$).
2. **Spitzenwerte im Fenster $q \le c_T \le 4q$:**
   - **$q = 4$ ($4 \le c_T \le 16$):** $\max M/c_T = \mathbf{2{,}5000}$ bei $c_T = 4$, $|T| = 20$, $D = 18$, $M = 10$ (erreicht die Graphen-Obergrenze $\lfloor |T|/2 \rfloor = 10$!). Größter gefundener Abstand: $D = 36$ ($c_T = 16$, $M = 16 = |T|/2$, $\max_{C_0}|T \cap C_0| = 6$).
   - **$q = 5$ ($5 \le c_T \le 20$):** $\max M/c_T = \mathbf{2{,}6000}$ bei $c_T = 15$, $|T| = 140$, $D = 67$, $M = 39$ (sowie $D = 63, 65$ mit ebenfalls $M = 39$; $M_{\mathrm{ub}} = 41$). Größter gefundener Abstand: $D = 80$ ($c_T = 20$, $|T| = 145$, $M = 49$, $M/c_T = 2{,}4500$, $M_{\mathrm{ub}} = 50$).
   - **Kontext außerhalb $q \le c_T \le 4q$:** Für $q = 4, c_T = 2$ hat der bekannte Zeuge `S_q4_c2_M6.txt` (Nr. 389, $M = 6$ optimal) $D = 14$, $M/c_T = 3{,}0000$; für $q = 4, c_T = 3$ fanden wir `q4_c03_D015_M08.txt` mit $D = 15$, $M = 8$, $M/c_T = 2{,}6667$.
3. **Wächst $M/c_T$ mit $q$?**
   - **Im angefragten Fenster $q \le c_T \le 4q$:** **Ja von $q = 4$ zu $q = 5$**: $2{,}5000 \to 2{,}6000$, und bei $q = 4, c_T = 4$ ist bereits die harte Deckelgrenze $\lfloor |T|/2 \rfloor / c_T = 2{,}5$ ausgeschöpft, während bei $q = 5, c_T = 15$ die Deckelgrenze $\lfloor 140/2 \rfloor / 15 = 4{,}6667$ noch weit entfernt ist.
   - **Bezieht man $c_T < q$ ein:** $q = 4, c_T = 2$ erreicht $3{,}0000$ (gegenüber dem hier gefundenen $q = 5$-Maximum $2{,}6000$).
   - **Asymptotik / Nr. 393 (`St_{1/q}`):** Aus zwei Datenpunkten $q \in \{4, 5\}$ folgt **kein** asymptotischer Trend für $q \to \infty$ (insbesondere kein Befund für oder gegen $M(T) = \Theta(q\,c_T)$). Die beobachteten Schichten liegen jedoch deutlich über $M \le 2c_T$ (Nr. 396).

---

## 2. Exakte Aufzählung der OAs und exakter $L^1$-Abstand

### 2.1 Vollständige Isotopieklassifikation (`enum_oas.c`)

Unter der vollen Gruppe $S_q \wr S_q$ (Spalten- und unabhängige Symbolpermutationen) wurden sämtliche exakten orthogonalen Arrays $OA(q^{q-2}; q-2, q, q)$ erschöpfend aufgezählt:

| $q$ | Parameter | reduzierte lat. Quadrate | normierte Paare | Isotopieklassen ($S_q \wr S_q$) | $|\mathrm{Aut}(C_0)|$ | markierte OAs gesamt |
|---:|---|---:|---:|---:|---:|---:|
| 4 | $OA(16;\,2,4,4)$ | 4 | 2 | **1** | 1 152 | **6 912** |
| 5 | Helper: $OA(25;\,2,4,5)$ | 56 | 18 | **1** | 800 | — |
| 5 | $OA(125;\,3,5,5)$ | — | 2 Roh-Erweiterungen (296 Knoten) | **1** | 10 000 | **298 598 400** |

Begründung der Vollständigkeit für $q = 5$: Jedes $OA(125; 3, 5, 5)$ liefert im Schnitt $x_0 = 0$ ein $OA(25; 2, 4, 5)$, das nach vollständiger Aufzählung aller reduzierten Paare von MOLS(5) isotop zum eindeutigen Repräsentanten $S_0$ ist. Nach Anwendung dieser Isotopie auf Koordinaten $\{1, 2, 3, 4\}$ normiert eine Symbolpermutation auf $x_0$ (mit $0 \mapsto 0$) noch $f(x, 0, 0) = x$. Das Backtracking über alle verbleibenden 100 Zellen liefert genau 2 Roh-Erweiterungen (entsprechend den zwei verbleibenden Steigungen in $PG(1,5)$), beide in derselben Isotopieklasse des linearen $[5, 3, 3]_5$-RS-Codes.

Unabhängige Python-Gegenprüfung (`verify_oas_and_l1.py`):
- Für $q = 4$ stimmt der BFS-Orbit von `oa4_class0.txt` unter den Erzeugenden von $S_4 \wr S_4$ exakt mit den 6 912 über $\mathbb{F}_4$ erzeugten Codes überein.
- Für $q = 5$ wird `oa5_class0.txt` als gültiges $OA(125; 3, 5, 5)$ bestätigt; die Automorphismusordnung $10\,000 = 5^3 \cdot 4 \cdot |\mathrm{AGL}(1,5)|$ stimmt exakt mit der Theorie des $[5,3,3]_5$-Codes überein.

### 2.2 Exakter $L^1$-Abstand (`l1_exact.h`)

Wegen der Eindeutigkeit bis auf Isotopie besitzt jedes markierte OA eine exakte Bijektion auf eine lineare Prüfmatrix $H_a \circ (\pi_0, \dots, \pi_{q-1})$ mit $\sum_i \pi_i(x_i) = 0$ und $\sum_i a_i \pi_i(x_i) = 0$:
- **$q = 4$ ($\mathbb{F}_4$):** $a = (0, 1, \omega, \omega^2)$ fest (Frobenius tauscht $\omega \leftrightarrow \omega^2$), $\pi_0(0)=0, \pi_0(1)=1$ (2), $\pi_1(0)=0$ (6), $\pi_2, \pi_3 \in S_4$ (je 24) $\Rightarrow 2 \cdot 6 \cdot 24 \cdot 24 = \mathbf{6\,912}$ exakte Treffer; Auswertung in ca. **0,6 ms**.
- **$q = 5$ ($\mathbb{F}_5$):** $(a_2, a_3, a_4) \in S(\{2,3,4\})$ mit $a_0=0, a_1=1$ (6 Cosets von $\mathrm{AGL}(1,5)$), $\pi_0(0)=0, \pi_0(1)=1$ (6), $\pi_1(0)=0$ (24), $\pi_2(0)=0$ (24), $\pi_3, \pi_4 \in S_5$ (je 120) $\Rightarrow 6 \cdot 6 \cdot 24 \cdot 24 \cdot 120 \cdot 120 = \mathbf{298\,598\,400}$ exakte Treffer. Die äußere Schleife hat nur $20\,736$ Iterationen; $\pi_3, \pi_4$ werden mit exakten oberen Schranken (`ub3`, `ub4`) und 5×5-Zuordnung über $S_5$ exakt maximiert; Auswertung in ca. **3 ms** (nah an OAs) bis ~85 ms (worst case `oa5_class0.txt`).

Prüfkontrollen in `verify_oas_and_l1.py` (alle bestanden):
- 5/5 zufällige $S_5 \wr S_5$-Bilder von `oa5_class0.txt` ergeben exakt `max_ov = 125, L1_D = 0`.
- 5/5 gestörte $OA(125; 3, 5, 5)$ (10 Wörter ersetzt) liefern exakt `max_ov = 115`.
- Alle 75 000 Stichproben der algebraischen Rücksubstitution für $s_3, s_4$ und die Verschiedenheit aller 6 $a$-Cosets sind exakt bestätigt.

---

## 3. Abgleich mit bekannten Zeugen (Nr. 389 und `GEGENLESE_REF_DOT.md`)

Alle exakten Matchings und $L^1$-Abstände (über **alle** 6 912 bzw. 298 598 400 markierten OAs):

| $q$ | Zeuge | $\|T\|$ | $c_T$ | $M(T)$ | $M/c_T$ | $\max_{C_0}\|T \cap C_0\|$ | $D(T)$ | $\|T \triangle C_1\|$ | $M_{\mathrm{ub}} = (c+D)/2$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | `S_q4_c2_M6.txt` (Nr. 389) | 18 | 2 | **6** | **3,0000** | 10 | **14** | — | 8 |
| 5 | `chain_1` (Satz 2) | 131 | 6 | 8 | 1,3333 | 123 | **10** | 10 | 8 |
| 5 | `bridge_2` (Satz 3) | 134 | 9 | 11 | 1,2222 | 123 | **13** | 13 | 11 |
| 5 | `bridge_3` (Satz 3) | 140 | 15 | 18 | 1,2000 | 122 | **21** | 21 | 18 |
| 5 | `bridge_4` (Satz 3) | 146 | 21 | 25 | 1,1905 | 121 | **29** | 29 | 25 |
| 5 | `glue_2` (Satz 1, $r=2$) | 135 | 10 | 15 | 1,5000 | 120 | **20** | 20 | 15 |
| 5 | `glue_1` (Satz 1, $r=1$) | 150 | 25 | 50 | 2,0000 | 100 | **75** | 75 | 50 |

Bei sämtlichen sechs $q = 5$-Zeugen aus `GEGENLESE_REF_DOT.md` stimmt der exakte $L^1$-Abstand über alle 298 598 400 OAs mit $|T \triangle C_1|$ überein, und es gilt scharfe Gleichheit $M = \tau = (c_T + D)/2$.

---

## 4. Geschlossene Konstruktionen für $q = 5$ (`build_constructions.py`)

Zusätzlich zu den in Nr. 396 untersuchten Familien lieferte die Analyse zwei einfache geschlossene Konstruktionen über $C_0 = OA(125; 3, 5, 5)$:

1. **$S$-Derangement (`sder_k`, $k \in \{2, 3, 4, 5\}$):**  
   Wähle $R = \{w \in C_0 : w_4 = 0,\, w_3 < k\}$ ($|R| = 5k$), ersetze $R$ durch $A_{\mathrm{in}} = \{(w_0,w_1,w_2,(w_3+1)\bmod k, 0)\}$ und $A_{\mathrm{out}} = \{(w_0,w_1,w_2,w_3,1)\}$.  
   Exakt verifiziert: `dmin = 2`, `holes = 0`, $c_T = 5k$, $D(T) = 15k = 3c_T$, $M(T) = 10k = 2c_T$ (**$M/c_T = 2{,}0000$**, exakt $M = M_{\mathrm{ub}}$):
   - `sder_2`: $c = 10, D = 30, M = 20$
   - `sder_3`: $c = 15, D = 45, M = 30$
   - `sder_4`: $c = 20, D = 60, M = 40$
   - `sder_5` (Kontext): $c = 25, D = 75, M = 50$
2. **Nullkosten-Kaskade (`cascade_c20`):**  
   Ausgehend von `sder_4` ersetze zusätzlich die 5-elementige Linie $R_1 = \{w \in C_0 : w_3 = 3,\, w_4 = 1\}$ durch $\{(w_0, w_1, w_2, 3, 2)\}$. Das ändert $|T|$ nicht ($c_T = 20$), hält `dmin = 2, holes = 0`, erhöht $|R|$ von 20 auf 25 und liefert exakt **$D = 70, M = 45$ ($M/c_T = 2{,}2500$, exakt $M = M_{\mathrm{ub}}$)**.

---

## 5. Ergebnisse: Kurven $\max M(T)/c_T$ gegen $D$

### 5.1 Übersicht je Überschuss $c_T$

#### $q = 4$ ($Q = 16$, Fenster $4 \le c_T \le 16$)

| $c_T$ | $\|T\|$ | $\max D$ | $\max M$ (bei $D$) | $\max M/c_T$ | Deckel $\lfloor \|T\|/2 \rfloor / c_T$ | Zeuge (`witnesses/`) |
|---:|---:|---:|---:|---:|---:|---|
| *2 (Kontext, Nr. 389)* | *18* | *14* | *6 (14)* | *3,0000* | *4,5000* | `lemma_z_st/witness/S_q4_c2_M6.txt` |
| *3 (Kontext)* | *19* | *15* | *8 (15)* | *2,6667* | *3,0000* | `q4_c03_D015_M08.txt` |
| **4** | **20** | **22** | **10 (18)** | **2,5000** | **2,5000** | `q4_c04_D018_M10.txt`, `q4_c04_D022_M09.txt` |
| 5 | 21 | 23 | 10 (23) | 2,0000 | 2,0000 | `q4_c05_D023_M10.txt` |
| 6 | 22 | 24 | 11 (24) | 1,8333 | 1,8333 | `q4_c06_D024_M11.txt` |
| 7 | 23 | 25 | 11 (25) | 1,5714 | 1,5714 | `q4_c07_D025_M11.txt` |
| 8 | 24 | 28 | 12 (28) | 1,5000 | 1,5000 | `q4_c08_D028_M12.txt` |
| 9 | 25 | 29 | 12 (29) | 1,3333 | 1,3333 | `q4_c09_D029_M12.txt` |
| 10 | 26 | 30 | 13 (30) | 1,3000 | 1,3000 | `q4_c10_D030_M13.txt` |
| 11 | 27 | 31 | 13 (31) | 1,1818 | 1,1818 | `q4_c11_D031_M13.txt` |
| 12 | 28 | 32 | 14 (32) | 1,1667 | 1,1667 | `q4_c12_D032_M14.txt` |
| 13 | 29 | 33 | 14 (33) | 1,0769 | 1,0769 | `q4_c13_D033_M14.txt` |
| 14 | 30 | 34 | 15 (34) | 1,0714 | 1,0714 | `q4_c14_D034_M15.txt` |
| 15 | 31 | 35 | 15 (35) | 1,0000 | 1,0000 | `q4_c15_D035_M15.txt` |
| 16 | 32 | 36 | 16 (36) | 1,0000 | 1,0000 | `q4_c16_D036_M16.txt` |

Für **jedes** $c_T \in \{4, \dots, 16\}$ wird bei $q = 4$ die harte Graphen-Obergrenze $\lfloor |T|/2 \rfloor$ bereits am (oder nahe beim) größten gefundenen $L^1$-Abstand angenommen.

#### $q = 5$ ($Q = 125$, Fenster $5 \le c_T \le 20$)

| $c_T$ | $\|T\|$ | $\max D$ | $\max M$ (bei $D$) | $\max M/c_T$ | $M_{\mathrm{ub}} = (c+D)/2$ | Deckel $\lfloor \|T\|/2 \rfloor / c_T$ | Zeuge (`witnesses/`) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 5 | 130 | 11 | 8 (11) | 1,6000 | 8 | 13,0000 | `q5_c05_D011_M08.txt` |
| 6 | 131 | 12 | 9 (12) | 1,5000 | 9 | 10,8333 | `q5_c06_D012_M09.txt` |
| 7 | 132 | 15 | 11 (15) | 1,5714 | 11 | 9,4286 | `q5_c07_D015_M11.txt` |
| 8 | 133 | 18 | 13 (18) | 1,6250 | 13 | 8,2500 | `q5_c08_D018_M13.txt` |
| 9 | 134 | 21 | 15 (21) | 1,6667 | 15 | 7,4444 | `q5_c09_D021_M15.txt` |
| 10 | 135 | 30 | 20 (30) | 2,0000 | 20 | 6,7000 | `q5_c10_D030_M20.txt` |
| 11 | 136 | 31 | 21 (31) | 1,9091 | 21 | 6,1818 | `q5_c11_D031_M21.txt` |
| 12 | 137 | 34 | 23 (34) | 1,9167 | 23 | 5,6667 | `q5_c12_D034_M23.txt` |
| 13 | 138 | 49 | 31 (49) | 2,3846 | 31 | 5,3077 | `q5_c13_D049_M31.txt` |
| 14 | 139 | 58 | 34 (58) | 2,4286 | 36 | 4,9286 | `q5_c14_D058_M34.txt` |
| **15** | **140** | **67** | **39 (67)** | **2,6000** | **41** | **4,6667** | `q5_c15_D067_M39.txt` |
| 16 | 141 | 70 | 41 (68) | 2,5625 | 42 | 4,3750 | `q5_c16_D068_M41.txt`, `q5_c16_D070_M40.txt` |
| 17 | 142 | 71 | 42 (71) | 2,4706 | 44 | 4,1765 | `q5_c17_D071_M42.txt` |
| 18 | 143 | 74 | 43 (74) | 2,3889 | 46 | 3,9444 | `q5_c18_D074_M43.txt` |
| 19 | 144 | 75 | 45 (73) | 2,3684 | 46 | 3,7895 | `q5_c19_D073_M45.txt`, `q5_c19_D075_M43.txt` |
| **20** | **145** | **80** | **49 (80)** | **2,4500** | **50** | **3,6000** | `q5_c20_D080_M49.txt` |

### 5.2 Globale Kurve $\max_{q \le c_T \le 4q,\, D(T) \ge D} M(T)/c_T$ gegen $D$ (untere Schranken aus verifizierten Zeugen)

**$q = 4$ ($4 \le c_T \le 16$):**

| Nebenbedingung | bestes $M/c_T$ | $M$ | $c_T$ | $D(T)$ | Zeuge |
|---|---:|---:|---:|---:|---|
| $D \ge 18$ | **2,50000** | 10 | 4 | 18 | `q4_c04_D018_M10.txt` |
| $D \ge 22$ | 2,25000 | 9 | 4 | 22 | `q4_c04_D022_M09.txt` |
| $D \ge 23$ | 2,00000 | 10 | 5 | 23 | `q4_c05_D023_M10.txt` |
| $D \ge 24$ | 1,83333 | 11 | 6 | 24 | `q4_c06_D024_M11.txt` |
| $D \ge 25$ | 1,57143 | 11 | 7 | 25 | `q4_c07_D025_M11.txt` |
| $D \ge 28$ | 1,50000 | 12 | 8 | 28 | `q4_c08_D028_M12.txt` |
| $D \ge 29$ | 1,33333 | 12 | 9 | 29 | `q4_c09_D029_M12.txt` |
| $D \ge 30$ | 1,30000 | 13 | 10 | 30 | `q4_c10_D030_M13.txt` |
| $D \ge 31$ | 1,18182 | 13 | 11 | 31 | `q4_c11_D031_M13.txt` |
| $D \ge 32$ | 1,16667 | 14 | 12 | 32 | `q4_c12_D032_M14.txt` |
| $D \ge 33$ | 1,07692 | 14 | 13 | 33 | `q4_c13_D033_M14.txt` |
| $D \ge 34$ | 1,07143 | 15 | 14 | 34 | `q4_c14_D034_M15.txt` |
| $D \ge 35$ | 1,00000 | 16 | 16 | 36 | `q4_c16_D036_M16.txt` |
| $D \ge 36$ | 1,00000 | 16 | 16 | 36 | `q4_c16_D036_M16.txt` |

**$q = 5$ ($5 \le c_T \le 20$):**

| Nebenbedingung | bestes $M/c_T$ | $M$ | $c_T$ | $D(T)$ | Zeuge |
|---|---:|---:|---:|---:|---|
| $D \ge 11$ (bis $D \ge 67$) | **2,60000** | 39 | 15 | 67 | `q5_c15_D067_M39.txt` |
| $D \ge 68$ | 2,56250 | 41 | 16 | 68 | `q5_c16_D068_M41.txt` |
| $D \ge 70$ | 2,50000 | 40 | 16 | 70 | `q5_c16_D070_M40.txt` |
| $D \ge 71$ | 2,47059 | 42 | 17 | 71 | `q5_c17_D071_M42.txt` |
| $D \ge 73$ (bis $D \ge 80$) | **2,45000** | 49 | 20 | 80 | `q5_c20_D080_M49.txt` |

### 5.3 Verlauf bei festem $c_T$ (aus den Suchläufen, alle Punkte exakt $L^1$- und Blossom-geprüft)

- **$q = 4, c_T = 4$:** $D = 4 \to M=4$, $6 \to 5$, $8 \to 6$, $10 \to 7$, $12 \to 8$, $14 \to 9$, $16 \to 9$, $18 \to 10$, $20 \to 9$, $22 \to 9$.
- **$q = 5, c_T = 15$:** $D = 15 \to M=15$, $23 \to 19$, $25 \to 20$, $27 \to 21$, $29 \to 22$, $31 \to 23$, $33 \to 24$, $35 \to 25$, $37 \to 26$, $39 \to 27$, $41 \to 28$, $43 \to 29$, $45 \to 30$, $51 \to 33$, $57 \to 36$, $61 \to 38$, $63 \to 39$, $65 \to 39$, $67 \to 39$.
- **$q = 5, c_T = 20$:** $D = 20 \to M=20$, $22 \to 21$, $24 \to 22$, $26 \to 23$, $38 \to 29$, $40 \to 30$, $\dots$ *(alle geraden $D$ mit $M = (20+D)/2$ exakt)* $\dots$, $60 \to 40$, $62 \to 41$, $64 \to 42$, $66 \to 43$, $68 \to 44$, $70 \to 45$, $72 \to 46$, $74 \to 46$, $76 \to 47$, $78 \to 48$, $80 \to 49$.

Beobachtung: Die Kurve folgt der oberen Schranke $M = (c_T + D)/2$ über weite Strecken **exakt** (Lücke 0) und flacht erst nahe am größten gefundenen $D$ leicht ab (Lücke 1–2). Das heißt, für große $L^1$-Abstände bricht $M(T)/c_T$ nicht ein, sondern **steigt** zusammen mit $D$.

---

## 6. Struktur der extremen Zeugen

- **2-Schichten-Mittelpunkt ($q = 5$):** Die stärksten gefundenen Zeugen leben nicht mehr in einer einzelnen Hyperebene $x_k = a$ (für eine einzelne Hyperebene gilt zwangsläufig $|A_{\mathrm{in}}| \ge |R|$, $|A_{\mathrm{out}}| \ge |R|$, also $M \le 2c_T$), sondern **exakt auf zwei parallelen Schichten**:
  - `q5_c15_D067_M39.txt` ($|R| = 26$, $|A| = 41$, $\max_{C_0}|T \cap C_0| = 99$): Alle 26 fehlenden OA-Wörter liegen in $x_2 \in \{2, 4\}$ (`12` in $x_2 = 2$, `14` in $x_2 = 4$). Das verwandte Vorläufer-Array `q5_c15_D065_M39.txt` liegt nahezu exakt in der Mitte zwischen $C_0$ ($|T \cap C_0| = 100$) und $C_1 = \mathrm{swap}_{x_2:2 \leftrightarrow 4}(C_0)$ ($|T \cap C_1| = 99$), mit 16 Zusatzwörtern außerhalb von $C_0 \cup C_1$.
  - `q5_c20_D080_M49.txt` ($|R| = 30$, $|A| = 50$, $\max_{C_0}|T \cap C_0| = 95$): Alle 30 fehlenden OA-Wörter liegen in $x_4 \in \{0, 1\}$ (`17` in $x_4 = 0$, `13` in $x_4 = 1$).
- **Inklusionsminimalität:** Alle geprüften Spitzenzeugen (`q4_c03_D015_M08`, `q4_c04_D018_M10`, `q4_c04_D022_M09`, `q5_c15_D063..067_M39`, `q5_c20_D070..080`) besitzen **0 einzeln löschbare Wörter**.
- **Zusammenhang in $G_2(T)$ ($q = 4$):** Alle 14 abgelegten $q = 4$-Zeugen im Fenster $c_T = 4..16$ haben eine einzige Zusammenhangskomponente der Größe $|T|$.

---

## 7. Abgrenzung, offene Punkte und Reproduktion

- **Heuristische Suche (Belegart):** Alle Aussagen über *untere* Schranken für $\max M(T)/c_T$ und $\max D$ sind **exakt verifiziert** (33/33 Zeugen unabhängig durch zwei getrennte Edmonds-Blossom-Implementierungen in C und Python geprüft; $q = 4$-Abstände zusätzlich unabhängig in Python über alle 6 912 OAs geprüft; $q = 5$-Abstände exakt über alle 298 598 400 OAs in `check_layer.c` mit 75 000 Stichproben- und Zufalls-OA-Tests). Es wurde **keine** Unmöglichkeitsaussage für größeres $D$ (z. B. $D > 80$ bei $q = 5, c_T \le 20$ oder $D > 36$ bei $q = 4, c_T \le 16$) oder größeres $M/c_T$ bewiesen.
- **Laufzeit / Daten:** Siehe [`scripts/fernziel/helium_m_l1/laufzeit.txt`](../../scripts/fernziel/helium_m_l1/laufzeit.txt) und [`output.txt`](../../scripts/fernziel/helium_m_l1/output.txt).
- **Reproduktion:**
  ```bash
  ./scripts/fernziel/helium_m_l1/run_all.sh                 # ~34 s (Verifikation aller 33 Zeugen)
  RUN_SEARCH=1 ./scripts/fernziel/helium_m_l1/run_all.sh    # inkl. reproduzierbarer C-Suchläufe
  (cd scripts/fernziel/helium_m_l1 && sha256sum -c SHA256SUMS)
  ```
- **Dateien:**
  - `scripts/fernziel/helium_m_l1/`: `enum_oas.c`, `blossom.h`, `l1_exact.h`, `check_layer.c`, `search_q4.c`, `search_q5.c`, `search_q5_far.c`, `search_q5_mid.c`, `search_q5_2slice.c`, `build_constructions.py`, `verify_oas_and_l1.py`, `verify_all_witnesses.py`, `summarize_curve.py`, `run_all.sh`, `output.txt`, `laufzeit.txt`, `SHA256SUMS`, `witnesses/` (33 Dateien).
  - `docs/fernziel/HELIUM_M_L1.md` (dieser Bericht).
  - Keine bestehenden Dateien geändert.
