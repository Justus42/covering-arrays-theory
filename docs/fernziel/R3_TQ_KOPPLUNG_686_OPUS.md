Außerhalb der Stufen, noch nicht gegengelesen.

# Gemeinsame Würfelbilanz für CAN(6,8,6): Untergrenze 49942

**Datum / Phase:** 15.12.2026, R3/R4 (`t = q`, `k = q + 2`). **Lauf-ID:** `KOPPLUNG-686`. **Ausführung:** Claude Code (Opus), Branch `claude/clever-turing-kx6du5`, Basis `main @ 8a2fa93`. **Zielzelle:** `CA(N; 6, 8, 6)`. **Vorlage:** Methode [KOPPLUNG_575](R3_TQ_KOPPLUNG_575_OPUS.md) §1–4, Gegenlese [GEGENLESE_KOPPLUNG_575](R3_TQ_GEGENLESE_KOPPLUNG_575_CHATGPT.md) §3.1 (Kostenzerlegung als Vollständigkeitsschranke) und §4 (Zählkonventionen), [Nachtrag 58/59](R3_TQ_ABNAHME_2_CLAUDE.md).

**Laufdaten (AGENTS §2).**
- **Modus:** exakte Aufzählung mit zwei unabhängig geschriebenen Programmen (A: `enum686.c`, C; B: `bf686.cpp`, C++17; beide nur Standardbibliothek) plus Handbeweis. Kein Zufall außer dem festen Seed 686 der Kontrollzeilen.
- **Parameter:** `q = 6`, `c = 6`, `α = 9/4`, `β = 12/7`, `k_C ≤ 9`.
- **Hardware:** Intel Xeon 2,1 GHz, 4 Kerne, gcc/g++ 13.3 `-O3 -march=native`, Python 3.
- **Laufzeit:** A-Hauptlauf (`c = 6`, `k ≤ 9`) unter 1 s; A-Minima 12 s; B-Hauptlauf 6 min 3 s; B-Minima `k ≤ 5` rund 10 min (`k ≥ 6` nach 35 min abgebrochen, §4.3); A ohne Identitätsschranke (P2) bei `c = 6`: `k ≤ 7` rund 3 min, `k = 8` 9,5 min, `k = 9` 37 min Wand auf 4 Kernen (2,39·10¹⁰ Blätter); Kontrollen je etwa 1 s. Wiederholung `run.sh` (ohne `--long`) rund 9 min, Ausgaben byte-gleich.
- **Sitzung:** unter 3 h (Abbruchregel eingehalten, nicht ausgelöst).
- **Bestwert:** `min (K6)-Slack = 0` (nur bei `k = 4`, `S_2`); `d ≥ 3286`.
- **Belegart:** Rechnung exakt (vollständige Aufzählung; zwei Programme für alle `k = 1…9`; zusätzlich A ohne die neue Schranke P2 für alle `k = 1…9`) plus Beweis. Status C bis zur Gegenlese.

## 0. Ergebnis

$$\boxed{\operatorname{CAN}(6,8,6)\ \ge\ 49942}$$

Bisher intern 49410, über M6 mit `ρ_6 = 1` ([THEOREMS](../THEOREMS.md), Zeile `ρ_q exakt (A3)`; diese Rechnung ist noch nicht abgenommen). Extern 47952. Eine Obergrenze aus einer Tabelle wird nicht vorausgesetzt. Ein explizites Array mit 114365 Zeilen liegt als Kontrolle vor (§7). Die Verbesserung beträgt **532 Zeilen** gegenüber 49410 und 1990 gegenüber 47952. Der Beweis gilt für beliebige Arrays. Er braucht keine Klasse (a), keine Geradeneinfachheit, keine Hülle und kein `ρ_6`. Damit wird die `ρ_6`-Rechnung für diese Zelle überflüssig.

1. **Lokale Ungleichung (K6).** Für jeden lochfreien Dreischnitt `C ⊆ [6]^3` mit `|C ∩ A| = 6 + k_C`:
   $$L_C := 28Z_C+63T_C-48r_C\ \ge\ 168\,k_C\qquad\Big(\Leftrightarrow\ Z_C+\tfrac94T_C-\tfrac{12}{7} r_C\ge 6k_C\Big).$$
   - Für `k_C = 0` und `k_C ≥ 10` folgt (K6) aus der exakten Identität (I₆) (§2).
   - Für `k_C = 1…9` folgt sie aus der vollständigen Aufzählung (§3, §4). Zwei unabhängig geschriebene Programme finden **keine** Verletzung. Programm A findet auch ohne die neue Identitätsschranke (P2) keine Verletzung, nur mit der Kostenschranke der Gegenlese §3.1 und Symmetrie (2,6·10¹⁰ Blätter).
   - Gleichheit tritt nur bei `k_C = 4` auf, an `S_2(6)`.
2. **Globale Bilanz.** Exakt gilt `127d = 233280 + Z + G − 6R + H_0` (§5). Summiert man (K6) über alle 435 456 Dreischnitte, ergibt sich mit den exakten Überlappungsvielfachheiten `Z + G − 6R ≥ 56d`. Daraus folgt `71d ≥ 233280`, also `d ≥ 3286` und `N ≥ 46656 + 3286 = 49942`.

**Grundlastfaktor.** `c = 6 = q` hält, und mehr geht nicht: `S_2(6)` hat `k = 4`, `Z = 24`, `r = T = 0`, also `L = 672 = 168·4`. Die Dot-Vorhersage aus §8 der q=5-Lieferung, `71d ≥ 233280` mit `CAN(6,8,6) ≥ 49942`, ist damit eingelöst. Die Abbruchregel („größten haltbaren Faktor liefern“) musste nicht greifen.

**Exakte Minima je `k_C`** (A für alle `k`, B bestätigt `k ≤ 5`; §4.3):

| `k_C` | 1 | 2 | 3 | **4** | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `min L_C` | 336 | 504 | 567 | **672** | 875 | 1200 | 1469 | 1682 | 1839 |
| Soll `168k` | 168 | 336 | 504 | 672 | 840 | 1008 | 1176 | 1344 | 1512 |
| Reserve | 168 | 168 | 63 | **0** | 35 | 192 | 293 | 338 | 327 |

**Optimalität innerhalb der Methode** (Argument wie Nr. 223, §6): Ein gebrochener Punkt mit `d* = 233280/71 ≈ 3285,63` erfüllt alle exakten globalen Identitäten. Er erfüllt auch die Summe jeder lokalen linearen Ungleichung, die an der Transversale und an `S_2(6)` gilt. Rein lokale lineare Kopplung plus Bilanz liefert also höchstens 49942.

## 1. Bezeichnungen und Koeffizienten

`A ⊆ [6]^8` ist die Menge verschiedener Zeilen eines CA der Stärke 6. Identische Zeilen werden gestrichen, das erhält die Stärke. Es gilt `N = |A| = 46656 + d` und `n = 8`.

- **2-Fläche** `F`: sechs Koordinaten fest, zwei frei. Es gibt `C(8,2) = 28` Orientierungen mit je `6^6` Flächen, und jede ist belegt. Es gilt `δ_F = 6(m_F − 1) − (a_F b_F − m_F) = 7m_F − 6 − a_F b_F ≥ 0` und `Z = Σ δ_F`.
- **Achsgerade** `ℓ`: eine Koordinate frei. `R = Σ_ℓ (|A ∩ ℓ| − 1)_+`.
- **Dreischnitt** `C`: drei Koordinaten frei, fünf fest. Es gibt `C(8,3) = 56` Orientierungen mit je `6^5 = 7776` Schnitten, zusammen 435 456. Jede Ebene eines Schnitts fixiert sechs Koordinaten und ist daher belegt, also ist jeder Schnitt lochfrei und `m_C = 6 + k_C` mit `k_C ≥ 0`. `Z_C`, `r_C` und `T_C = V_3(C)` sind wie bei `q = 5` erklärt. `V_j(C)` zählt die unbelegten Punkte mit genau `j` belegten Schnittgeraden.
- Für `w ∉ A` ist `t(w) ∈ [0, 8]` die Zahl der belegten Achsgeraden durch `w`. Es gilt `X = Σ C(t,2)`, `G = Σ_{t ≥ 1} C(t−1,2)` und `H_0 = #{t = 0}`.

**Vielfachheiten** (exakt, ohne Annahme an `A`):

| Größe | Wert | Grund |
|---|---|---|
| `Σ_C k_C` | `56 d` | jede der 56 Orientierungen zerlegt `A` in 7776 Schnitte, Grundlast je 6 |
| `Σ_C Z_C` | `6 Z` | eine 2-Fläche liegt in `n − 2 = 6` Dreischnitten |
| `Σ_C r_C` | `21 R` | eine Achsgerade liegt in `C(7,2) = 21` Dreischnitten |
| `Σ_C T_C` | `Σ_w C(t(w),3) ≤ (8/3) G` | `C(t,3) = (t/3)·C(t−1,2) ≤ (8/3)·C(t−1,2)` für `t ≤ 8` |

**Koeffizienten.** Mit `α = 3q/n = 9/4` und `β = 2q/(q+1) = 12/7` gilt `α·(8/3) = 6 = q` und `β·21 = 36 = q²`. Die Summe von `Z_C + αT_C − βr_C` über alle Schnitte ist also höchstens `6(Z + G − 6R)`. Beide Koeffizienten sind damit durch die Vielfachheiten bestimmt (Form (Kq), Nr. 224). Mit dem Faktor 28 wird alles ganzzahlig: `L_C = 28Z_C + 63T_C − 48r_C`.

## 2. Lokale Identität (I₆) und die Fälle `k_C = 0`, `k_C ≥ 10`

Die allgemeine Identität (I_q) aus der q=5-Lieferung §2 (von der Gegenlese §2.1 von Hand bestätigt) lautet für `q = 6`:

- (a) `V_1 + 2V_2 + 3T = 6(3m − r) − 3m = 15m − 6r`.
- (b) `V_2 + 3T = Σ_F (a_F b_F − m_F) = Σ_F (6(m_F − 1) − δ_F) = 18k − Z`, denn je Ebenenklasse gilt `Σ_F (m_F − 1) = k`.
- Aus (a) − 2(b) mit `m = 6 + k` folgt `2Z = 21k − 90 + 6r + V_1 − 3T`.

$$L_C-168k_C=126k_C-1260+36r_C+14V_1+21T_C.\tag{I'_6}$$

Alle Zusatzterme sind `≥ 0`. Für `k_C ≥ 10` gilt `126k_C ≥ 1260`, also (K6). Für `k_C = 0` hat jede Ebene genau einen Punkt, also `δ_F = 7 − 6 − 1 = 0` und `Z = r = 0`. Zwei belegte Geraden verschiedener Richtung durch einen freien Punkt bräuchten in ihrer gemeinsamen Ebene zwei Punkte, also ist `T = 0` und `L_C = 0`. Gleichbedeutend mit (K6) ist

$$14V_1+36r_C+21T_C\ \ge\ 126\,(10-k_C).\tag{K6'}$$

(I′₆) ist an jedem Blatt beider Programme per `assert` geprüft, ebenso an allen 435 456 Schnitten der drei Kontrollarrays (§7) und an allen Zeugen (`wit686.py`).

## 3. Endliche Restprüfung `k_C = 1…9`: Reduktionen (Beweise)

Bezeichnung: `S ⊆ [6]^3` lochfrei, `|S| = 6 + k`. `S_x` ist die `x`-Ebene als `6×6`-Matrix (Zeile `y`, Spalte `z`), mit `n_x` Punkten, `a_x` belegten Zeilen und `b_x` belegten Spalten. Gesucht ist jedes `S` mit `L ≤ M` für eine Schwelle `M`: im Hauptlauf `2L ≤ 336k − 1` (also `L < 168k`), im Minima-Modus `M = min L` aus der Tabelle in §0. Beide Programme arbeiten mit `2L` und `M_2 = 2M`.

### 3.1 Kostenzerlegung (P1), wie Gegenlese §3.1

Für eine Ebene `F` mit `n` Punkten setze `w(F) = 7δ_F − 6(2n − a − b)`. Die Wiederholungen der beiden Geradenrichtungen in `F` sind `n − a` und `n − b`. Jede Gerade liegt in genau zwei Ebenen des Schnitts, daher `Σ_F (2n − a − b) = 2r`. Mit `W_x, W_y, W_z` als Summe von `w` über die drei Klassen gilt

$$W_x+W_y+W_z=7Z-12r,\qquad 2L=8(W_x+W_y+W_z)+126\,T.$$

Bei festem `n` ändert sich `w` um `6 − 7b ≤ −1`, wenn `a` um 1 wächst; für `b` gilt dasselbe. Daher ist `w ≥ w_min(n)` mit `w_min(n) = 7(n−1)(6−n)` für `n ≤ 6` und `37(n − 6)` für `n > 6`. Insbesondere gilt `w ≥ 0`. Durch eine Achsenvertauschung wird `x` die Klasse mit kleinstem `W`. Wegen `T ≥ 0` gilt dann `2L ≥ 24 W_x`, und `L ≤ M` verlangt `W_x ≤ ⌊2M/24⌋`. Beide Programme schneiden ab, wenn die Kosten der gesetzten `x`-Ebenen plus `Σ w_min` der noch fehlenden dieses Budget übersteigen. Am Blatt wird `W_x ≤ W_y, W_z` gezählt (`pass`). Getroffen wird jedes Blatt, das `L ≤ M` erfüllt, unabhängig davon, ob es diesen Achsentest besteht. Gezählt werden in `under` nur die Blätter, die ihn bestehen.

Diese Schranke allein reicht bei `q = 6` nicht: Einzelpunktebenen kosten `w = 0`, und bei großem `k` explodieren ihre Kombinationen. Deshalb gibt es die zweite Schranke.

### 3.2 Identitätsschranke (P2), neu

**Lemma.** Die Ebenen `S_x` für `x ∈ I` seien gesetzt, die übrigen haben zusammen `j` Punkte. `U_I` sei die `yz`-Projektion von `∪_{x∈I} S_x`. Dann gilt für jede Fortsetzung `S`

$$2L\ \ge\ 588k-2520+72\,r_I+\sum_{c\in U_I}(28\,c_0(c)+42\,c_2(c))+\sum_{c\notin U_I}28\,c_1(c)-\mathrm{top}_j\{(28c_1-28c_0-42c_2)_+(c):c\notin U_I\}.$$

Dabei ist:
- `r_I` die Zahl der Wiederholungen in den gesetzten Ebenen (`Σ_{x∈I}(2n_x − a_x − b_x)`) plus `Σ_c (#{x∈I : c ∈ S_x} − 1)_+` für die `x`-Geraden;
- `c_ℓ(c)` die Zahl der `x ∈ I` mit `(x,c) ∉ S` und genau `ℓ` belegten Geraden durch `(x,c)` **innerhalb** der Ebene `x`;
- `top_j` die Summe der `j` größten Werte.

*Beweis.* Es gilt `2L = 588k − 2520 + 72r + 28V_1 + 42T` (I′₆), und alle Koeffizienten sind `≥ 0`.

- (i) Jede in `r_I` gezählte Wiederholung bleibt in jeder Fortsetzung erhalten, also `r ≥ r_I`.
- (ii) Ein freier Punkt `(x,c)`, `c = (y,z)`, mit `x ∈ I` hat drei Geraden. Die `z`-Gerade `{(x,y,·)}` und die `y`-Gerade `{(x,·,z)}` liegen in der Ebene `x`, ihr Zustand ist also schon endgültig. Die dritte ist die `x`-Gerade `{(·,y,z)}`; sie ist genau dann belegt, wenn `c` in der endgültigen Projektion `U` liegt. Für `c ∈ U` ist `(x,c)` bei `ℓ = 0` ein `V_1`-Punkt (Beitrag 28) und bei `ℓ = 2` ein `T`-Punkt (Beitrag 42). Für `c ∉ U` ist er bei `ℓ = 1` ein `V_1`-Punkt (Beitrag 28). Sonst trägt er nichts bei.
- (iii) Punkte in noch nicht gesetzten Ebenen tragen `≥ 0` bei.
- (iv) Es gilt `U ⊇ U_I` und `|U ∖ U_I| ≤ j`. Für `c ∉ U_I` ist der Beitrag `28c_1(c)`, falls `c ∉ U`, sonst `28c_0(c) + 42c_2(c)`. Der Verlust gegenüber `28c_1(c)` ist höchstens der positive Teil der Differenz, und höchstens `j` Zellen sind betroffen. ∎

Programm A schneidet einen Knoten ab, wenn diese Schranke `M_2` übersteigt. Programm B benutzt eine schwächere Form: Es lässt die Terme `c_0` und `c_2` weg (beide `≥ 0`) und zieht die `j` größten Werte `28c_1(c)` ab, `c ∉ U_I`. Am Blatt (`j = 0`) ist die Schranke von A exakt gleich `2L`. Das prüft A dort per `assert` gegen die direkt gezählten Größen.

**Ablation.** Wird (P2) abgeschaltet (`NOPRUNE686=1`), dann muss die Zahl `under` gleich bleiben. (P2) entfernt nur Knoten, deren sämtliche Fortsetzungen `L > M` haben.

| Lauf | mit (P2): `under` je `k` | ohne (P2): `under` je `k` | ohne (P2): `cand` gesamt |
|---|---|---|---:|
| `q = 5`, `c = 7`, `k = 1…7` | 0/8/280/1504/483/203/85 | **gleich** | 596 693 473 |
| `q = 6`, `c = 7`, `k = 1…6` | 0/0/3/9/39/0 | **gleich** | 115 447 449 |
| `q = 6`, `c = 20`, `k = 1, 2` | 591/11956 | **gleich** | 3 913 833 |
| **`q = 6`, `c = 6` (Hauptschwelle), `k = 1…9`** | 0 je `k` | **0 je `k`** | 26 478 309 263 |

Die letzte Zeile ist mehr als eine Ablation. Ohne (P2) benutzt A nur die Kostenschranke (P1), die die Gegenlese bei `q = 5` als Vollständigkeitsschranke bestätigt hat, sowie die Symmetrie aus §3.3. Damit ist (K6) für `k = 1…9` auch **unabhängig von (P2)** durch vollständige Aufzählung belegt. Die `cand`-Zahlen je `k` ohne (P2) sind 0 / 0 / 0 / 205 507 / 2 653 130 / 9 474 627 / 154 915 222 / 2 441 223 184 / 23 869 837 593. Der Lauf `k = 9` ist in vier Teile nach `P_1` geteilt (`out/long_abl_q6_c6_k9_p*.txt`). (P2) ist damit eine Beschleunigung, die A von 2,6·10¹⁰ auf 3 Blätter bringt, und Hauptwerkzeug von B.

### 3.3 Symmetrie

Benutzt werden die Wertpermutationen von `y` und `z`, die Vertauschung `y ↔ z` (Gruppe `H = (S_6 × S_6) ⋊ ⟨y↔z⟩`, Ordnung 1 036 800) und Permutationen der `x`-Werte. Alle Größen `Z, r, T, V_1, W_x, k` sind unter diesen Abbildungen invariant. Die Wahl von `x` (kleinstes `W`) ist eine Achsenvertauschung, die `L` und `k` erhält.

- **A (`enum686.c`):**
  - Die `x`-Ebenen sind nach Größe nicht steigend sortiert.
  - `P_1` ist der kanonische Vertreter seiner `H`-Bahn: Zeilen aufsteigend sortiert, und der Schlüssel (sortierte Zeilen) ist minimal über alle 720 Spaltenpermutationen und beide Transpositionszustände. Jede Bahn hat genau einen solchen Vertreter. Erzeugt werden nur zeilensortierte Matrizen; Anzahl der Bahnen für `n = 1…10`: 1, 2, 4, 10, 20, 50, 99, 227, 458, 934.
  - `Stab_H(P_1)` wird explizit aufgezählt. Für jedes `(t, σ)`, dessen sortiertes Bild gleich `P_1` ist, werden alle passenden Zeilenzuordnungen `ρ` erzeugt.
  - `P_2` ist minimal in seiner `Stab_H(P_1)`-Bahn. Ebenen ab Position 3, die so groß sind wie ihre Vorgängerin, sind nicht fallend sortiert (R3b; Begründung wie in der Gegenlese §3.2 Punkt 4: Unter allen Ebenen der Größe `sz_2` und allen `g ∈ Stab` wird das kleinste Bild an Position 2 gesetzt; jedes andere Bild ist dann `≥`).
- **B (`bf686.cpp`):** keine Bahnvertreter, kein Stabilisator, nur eine Normalform.
  - `P_1` ist eine größte Ebene. Erreicht wird die Normalform so: Transposition, damit der sortierte Zeilengradvektor lexikographisch `≥` dem Spaltengradvektor ist; dann Spaltenpermutation, damit die Spaltengrade nicht steigen; dann Zeilenpermutation, damit die Zeilenwerte nicht fallen. Der letzte Schritt ändert die Spaltengrade nicht.
  - Die übrigen Ebenen sind nach Größe sortiert, gleich große ab Position 3 nach Maske. `P_2` wird nicht mit `P_1` verglichen.
  - Anzahl der Normalformen für `n = 1…10`: 1, 2, 6, 21, 78, 328, 616, 1528, 3282, 8081.

Keine Liste extremer Mengen, kein Zufall, keine Fließkommazahlen.

### 3.4 Auswertung am Blatt

- **A:** Die drei Ebenenklassen werden aus den `x`-Ebenen und der `yz`-Projektion gezählt (`n, a, b` je Ebene, Wiederholungen `2n − a − b`). `T` und `V_1` kommen aus Bitmasken der drei Geradenzustände je `(x, y)`.
  - Geprüft wird (I₆), `2L = 8W + 126T` und `2L =` Identitätsform.
- **B:** Alles wird direkt aus dem Würfel `[6]^3` gezählt: Belegung aller 216 Punkte, Geradenzähler `lx, ly, lz`, alle 18 Ebenen einzeln, jeder freie Punkt einzeln.
  - Geprüft wird `2L =` Identitätsform.
- **`wit686.py`** zählt die ausgegebenen Zeugen ein drittes Mal in Python aus Punkten, Geraden und Ebenen nach, ohne Gewichtsformel.

## 4. Ergebnisse

### 4.1 Hauptlauf `c = 6` (Schwelle `L < 168k`, also `M_2 = 336k − 1`)

| `k` | Budget `W_x` | A: `cand` / `full` / `pass` / `under` | B: `cand` / `full` / `pass` / `under` |
|---:|---:|---|---|
| 1 | 13 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** |
| 2 | 27 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** |
| 3 | 41 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** |
| 4 | 55 | 3 / 0 / 0 / **0** | 496 121 / 176 215 / 176 215 / **0** |
| 5 | 69 | 0 / 0 / 0 / **0** | 4 943 772 / 2 874 266 / 2 857 478 / **0** |
| 6 | 83 | 0 / 0 / 0 / **0** | 2 339 365 / 2 295 315 / 2 274 025 / **0** |
| 7 | 97 | 0 / 0 / 0 / **0** | 9 370 / 9 370 / 7 810 / **0** |
| 8 | 111 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** |
| 9 | 125 | 0 / 0 / 0 / **0** | 0 / 0 / 0 / **0** |
| **Summe** | | 3 / 0 / 0 / **0** | 7 788 628 / 5 355 166 / 5 315 528 / **0** |

**Keine Menge verletzt (K6)**, und zwar in beiden Programmen.

**Zählkonvention** (Gegenlese §4):
- `cand` zählt Blätter (alle sechs `x`-Ebenen gesetzt) **vor** dem Lochfilter.
- `full` zählt die lochfreien Blätter.
- `pass` zählt die lochfreien Blätter mit `W_x ≤ W_y, W_z`.
- `under` zählt die Blätter in `pass` unter der Schwelle.
- Abgeschnittene Knoten werden nicht gezählt.

Keine dieser Zahlen ist eine Zahl von Isomorphieklassen. Die beiden Programme reduzieren verschieden stark, daher sind ihre `cand`-Spalten nicht vergleichbar; vergleichbar sind `under = 0` und die Minima. A ist so klein, weil (P2) mit `c_0, c_2` und Stabilisator fast alles vor dem Blatt abschneidet.

### 4.2 Gleichheit und Negativkontrollen der Aufzählung

- **Schwelle `c = 61/10`:** A findet nur bei `k = 4` Mengen, nämlich 9 Blätter mit `L = 672`, alle mit `Z = 24`, `r = T = 0`, `V_1 = 54` (`out/enum_q6_c61_10_dump.txt`). Alle neun sind vom Typ `S_2(6)`: In der Ebene `x = 0` liegen fünf Punkte auf einer partiellen Diagonale. Die fünf Einzelpunkte der übrigen `x`-Ebenen bilden eine zweite partielle Permutationsebene der Größe 5, entweder in der Ebene `y = 0` oder in der Ebene `z = 5` (§4.4). Gleichheit gibt es also nur bei `k = 4`, und nur an `S_2`.
- **Schwelle `c = 7`:** A findet bei `k = 3, 4, 5` Verletzungen von „`L ≥ 196k`“: 3, 9 bzw. 39 Blätter mit `L ≤ 196k − 1`, Minima 567, 672, 875. Das Programm erkennt Unterschreitungen also.

### 4.3 Exakte Minima, beide Programme

Für den Minima-Modus ist `M_k` gleich dem Tabellenwert aus §0 (Suche `L ≤ M_k`). Die Werte wurden zuerst mit A bei steigender Schwelle bestimmt (`c = 7, 8, 9, 20`) und dann im Minima-Modus bestätigt: Mindestens ein Zeuge hat `L = M_k`, und keine Menge hat `L < M_k`. A bestätigt das für alle `k`, B für `k ≤ 5`. B ohne Stabilisator war bei `k = 6` nach 35 min nicht fertig und wurde abgebrochen, damit der Lauf ohne (P2) Rechenzeit bekam (`out/long_bf_q6_minima_k1_5.txt`). Für den Beweis sind die Minima nicht nötig, nur `under = 0` im Hauptlauf (§4.1). Bei `q = 6`, `k = 1, 2` liegt das Minimum erst bei `c = 12` bzw. `9`.

| `k` | `M_k` | A `under` | B `under` | Zeuge (A: sechs `x`-Ebenen in Hex, Byte `y`, Bit `z`) | `Z` | `r` | `T` | `V_1` |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 1 | 336 | 543 | 1776 | `020100000000 000000000001 000000000004 000000000800 000000100000 000020000000` | 12 | 0 | 0 | 93 |
| 2 | 504 | 76 | 216 | `040201000000 000000000001 000000000008 000000000010 000000000100 000000200000` | 18 | 0 | 0 | 84 |
| 3 | 567 | 3 | 12 | `080402010000 000000000001 000000000100 000001000000 000010000000 000020000000` | 18 | 0 | 1 | 66 |
| 4 | 672 | 9 | 10 | `100804020100 000000000001 000000000002 000000000004 000000000008 000000000020` | 24 | 0 | 0 | 54 |
| 5 | 875 | 2 | 12 | `201008040201 000000000002 000000000004 000000000008 000000000010 000000000020` | 20 | 0 | 5 | 40 |
| 6 | 1200 | 2 | — | `300804020101 000000010000 000001000000 000100000000 010000000000 010000000000` | 39 | 3 | 4 | 36 |
| 7 | 1469 | 2 | — | `380402010101 000001000000 000100000000 010000000000 010000000000 010000000000` | 56 | 6 | 3 | 28 |
| 8 | 1682 | 2 | — | `3c0201010101 000100000000 010000000000 010000000000 010000000000 010000000000` | 71 | 9 | 2 | 16 |
| 9 | 1839 | 1 | — | `3e0101010101 010000000000 010000000000 010000000000 010000000000 010000000000` | 84 | 12 | 1 | 0 |

Die vollständigen Zeugen und Nachzählungen stehen in `out/enum_q6_minima.txt` und `out/witnesses.txt`. Für `k ≥ 6` sind die Minimierer wie bei `q = 5` eine große Ebene plus Einzelpunkte auf einer gemeinsamen `x`-Geraden; die negativen `r`-Terme werden durch `Z` mehr als ausgeglichen.

**Kontrollen gegen bekannte Werte:**
- `q = 5`: Minima 189 / 252 / 315 / 432 / 618 / 762 / 864, in A **und** B gleich der q=5-Lieferung und der Gegenlese.
- `q = 5`, `c = 5`: A findet keine Verletzung.
- `q = 4`: `2L`-Minima 180 / 240 / 360 / 546 / 672 = 6 · (30 / 40 / 60 / 91 / 112), in A und B gleich (J4).

### 4.4 Nachzählung `S_2(6)`

Für `k = 4`: `S = {(0,i+1,i) : i < 5} ∪ {(x,0,z_x) : x = 1…5}` *(korrigiert nach [Gegenlese](R3_TQ_GEGENLESE_KOPPLUNG_686_GEMINI.md): mit `(0,i,i)` bliebe die Ebene `y = 5` leer)* mit verschiedenen `z_x ∈ {0,1,2,3,5}`. Direkt gezählt (`wit686.py`): `Z = 24`, `r = T = 0`, `V_1 = 54`, `L = 672 = 168·4`. In (I′₆): `504 − 1260 + 756 = 0`.

## 5. Globale Bilanz für `q = 6` (Handrechnung)

- Belegte Achsgeraden: `8N − R`. Jede mit `s` Punkten hat `6 − s` freie Punkte, also `Σ_{w∉A} t(w) = 6(8N − R) − 8N = 40N − 6R`.
- Außenpunkte: `6^8 − N = 1679616 − N`, davon `H_0` mit `t = 0`. Wegen `C(t,2) − C(t−1,2) = t − 1` gilt `X − G = Σ_{t≥1}(t − 1) = 40N − 6R − (1679616 − N − H_0)`.
- Zwei belegte Geraden durch `w` liegen in genau einer 2-Fläche und bilden dort eine freie Kreuzung. Also `X = Σ_F (a_F b_F − m_F) = Σ_F (6(m_F − 1) − δ_F) = 6·28·d − Z = 168d − Z`.

Mit `N = 46656 + d` wird `168d − Z − G = 41(46656 + d) − 1679616 − 6R + H_0 = 233280 + 41d − 6R + H_0`, also

$$127\,d = 233280 + Z + G - 6R + H_0 .\tag{B_6}$$

Das ist die allgemeine Form `[qC(q+2,2) − (q²+q−1)]d = (q−1)q^q + Z + G − qR + H_0` (Nr. 224, Nachtrag 58) bei `q = 6`.

**Summation von (K6).** `Σ_C (Z_C + (9/4)T_C − (12/7)r_C) ≥ 6 Σ_C k_C` ergibt

$$6Z + \tfrac94\textstyle\sum_C T_C - 36R \ \ge\ 336\,d .$$

Der Koeffizient von `ΣT_C` ist positiv, also darf `ΣT_C ≤ (8/3)G` eingesetzt werden: `6Z + 6G − 36R ≥ 336d`, das heißt

$$Z + G - 6R \ \ge\ 56\,d .$$

In (B₆) mit `H_0 ≥ 0`: `127d ≥ 233280 + 56d`, also `71d ≥ 233280`. Wegen `71·3285 = 233235 < 233280 ≤ 233306 = 71·3286` folgt `d ≥ 3286` und **`N ≥ 49942`**. Alle Rundungsschritte sind exakt (`bilanz686.py`, `Fraction`). Arrays mit identischen Zeilen sind abgedeckt: Nach dem Streichen der Duplikate bleibt die Stärke erhalten, und die kleinere Zeilenzahl muss schon `≥ 49942` sein.

Zum Vergleich (`bilanz686.py`): `c = 5` gäbe `(241/3)d ≥ 233280`, also `N ≥ 49560`; `c = 11/2` gäbe `N ≥ 49739`.

## 6. Grundlastfaktor und Grenze der Methode

- **`c = 6` ist maximal.** `S_2(6)` (§4.4) hat `L = 168·4`. Für jedes `c > 6` verletzt es (Kq). Der Wiederholungspreis `β = 12/7` ist der kleinste, mit dem die globale Summe `−6R` deckt (`β·21 ≥ 36`). Andere Preise wurden bei `q = 6` nicht gerechnet; bei `q = 5` brachte ein größerer Preis nichts (KOPPLUNG_575 §5).
- **Optimalität innerhalb der Methode** (Argument; exakt geprüft in `bilanz686.py`). Setze `d* = 233280/71`, `R = H_0 = 0`, nur Außenpunkte mit `t ∈ {1, 2}`, `n_2 = 41N − 6^8 = 26127360/71`, `n_1 = 6^8 − N − n_2 ≥ 0` und `Z = 56d*`.
  - Dieser Punkt erfüllt `Σt = 40N`, `X = n_2 = 168d* − Z` und (B₆).
  - Jede lokale lineare Ungleichung `aZ_C + αT_C − βr_C + γ ≥ c′k_C`, die an der Transversale (`γ ≥ 0`) und an `S_2(6)` (`24a + γ ≥ 4c′`) gilt, summiert sich am Punkt zu `56d*(6a − c′) + 435456γ ≥ 0`. Für `c′ > 6a` ist das `≥ (c′ − 6a)(4·435456 − 56d*) > 0`.
  - Wie bei `q = 5` sind die Größen `V_j(C)` über (a), (b) linear in `Z_C, T_C, r_C, k_C, 1`.
  - Folgerung: Keine solche Ungleichung schließt `d < 3286` aus. **49942 ist das Maximum dieser Methode bei `q = 6`.**
- **Was darüber hinausginge:** wie bei `q = 5` nur nichtlineare oder nicht lokale Information, also `H_0 > 0`, Punkte mit `3 ≤ t < 8` (Verlust in `C(t,3) ≤ (8/3)C(t−1,2)`) oder Verträglichkeit mehrerer Schnitte. Am Kontrollarray (§7) ist `Z + G − 6R = 8 365 763` gegen das Soll `56d = 3 791 704`.

## 7. Kontrollen

### 7.1 Positivkontrolle an einem expliziten `CA(·; 6, 8, 6)`

Im Repo liegt kein `CA(·;6,8,6)`. Abgeleitet (`mkctrl686.py`, nur Standardbibliothek, deterministisch):

- **`CA_RS7`:** Reed-Solomon-Code über GF(7), Länge 8 (Stellen `0…6, ∞`), Dimension 6. Das ist `OA(7^6; 6, 8, 7)`, MDS. Symbol 6 wird in jeder Spalte auf 0 abgebildet, und jedes 6-Tupel über `{0…5}` bleibt erhalten. Nach Entfernen der Duplikate bleiben **114 365 Zeilen**, also `CA(114365; 6, 8, 6)`.
- **`CA_RS7_plus3`:** wie oben, mit drei Zusatzzeilen (Seed 686).
- **`CA_PAR`:** Paritätsarray `Σx_i ≡ 0 (mod 6)` mit `6^7` Zeilen. Es ist entartet: alle Schnitte haben `k = 30`, `Z = R = 0`.
- **Negativkontrolle `CA_RS7_minus1`:** Gestrichen wird die erste Zeile mit allen Einträgen in `1…5`. Nur sie überdeckt ihre eigenen 6-Projektionen.

Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Auf `CA_RS7` und `CA_RS7_plus3` geben `./verifiers/ca_verify … 6 6` und `verify_independent.py … 6 6 -k 8` jeweils `VERIFIED` mit Exit 0. Auf `CA_RS7_minus1` meldet `ca_verify` ein fehlendes Tupel (Exit 1).

`ctrl686.c` zählt vollständig: alle 28 Projektionen, 2-Flächen, Achsgeraden, alle `6^8` Punkte und alle 435 456 Schnitte (je Schnitt direkt im 216-Punkte-Würfel).

| Größe | `CA_RS7` (`N = 114365`) | `+3 Zeilen` | `CA_PAR` |
|---|---:|---:|---:|
| `d` | 67 709 | 67 712 | 233 280 |
| `Z / R / G / H_0` | 6 891 962 / 119 644 / 2 191 665 / 0 | 6 892 304 / 119 652 / 2 191 752 / 0 | 0 / 0 / 29 393 280 / 0 |
| `Σk_C / ΣZ_C / Σr_C / ΣT_C` | 3 791 704 / 41 351 772 / 2 512 524 / 3 813 705 | 3 791 872 / 41 353 824 / 2 512 692 / 3 813 833 | 13 063 680 / 0 / 0 / 78 382 080 |
| min lokaler Slack (K6) (alle / `k > 0`) | 0 / 168 | 0 / 168 | 6300 / 6300 |
| `Z + G − 6R` (Soll `≥ 56d`) | 8 365 763 (≥ 3 791 704) | 8 366 144 (≥ 3 791 872) | 29 393 280 (≥ 13 063 680) |
| `127d = 233280 + Z + G − 6R + H_0` | 8 599 043 = 8 599 043 | 8 599 424 = 8 599 424 | 29 626 560 = 29 626 560 |

Für alle drei Arrays sind alle zehn Prüfungen `OK`: `Σk = 56d`, `ΣZ_C = 6Z`, `Σr_C = 21R`, `ΣT_C = ΣC(t,3)`, `3ΣT_C ≤ 8G`, `X = 168d − Z`, (B₆), `Z + G − 6R ≥ 56d`, (I₆) auf allen Schnitten, (K6) auf allen Schnitten. Bei `CA_PAR` gilt `3ΣT_C = 8G` mit Gleichheit (`t = 8` überall). `CA_RS7` hat `R > 0` und Schnitte mit kleinem `k`. Die Negativkontrolle bricht mit `not a CA of strength 6` ab (Exit 3).

### 7.2 Kontrollen der Programme

- **Reproduktion bekannter Minima:** `q = 4` (J4) und `q = 5` (Lieferung, Gegenlese), in A und B (§4.3).
- **Ablation (P2):** `under` unverändert (§3.2).
- **Negativkontrollen:** Schwellen `61/10` und `7` (§4.2).
- **Zeugen:** direkt im Würfel nachgezählt (`out/witnesses.txt`).
- **Asserts an jedem Blatt:** (I₆), Kostenzerlegung, Identitätsform; in A zusätzlich die Gleichheit der Schranke mit `2L` am Blatt.

## 8. Reproduktion

```bash
cd scripts/fernziel/kopplung686 && ./run.sh          # alles nach out/, SHA-256 in out/SHA256SUMS
cc -O3 -march=native -o build/enum686 enum686.c && ./build/enum686 6 1 9 6 1     # Hauptlauf A (< 1 s)
g++ -O3 -march=native -std=c++17 -o build/bf686 bf686.cpp && ./build/bf686 6 1 9 6 1   # Hauptlauf B (6 min)
python3 bilanz686.py
NOPRUNE686=1 ./build/enum686 6 1 8 6 1                                          # A ohne (P2), k <= 8 (~13 min)
for p in 0 1 2 3; do NOPRUNE686=1 ./build/enum686 6 9 9 6 1 $p 4 & done; wait   # A ohne (P2), k = 9 (37 min, 4 Kerne)
```

`./run.sh --long` rechnet zusätzlich A ohne (P2) für `k = 7, 8, 9` und die B-Minima für `q = 6`; die Erstläufe dieser Teile liegen als `out/long_*`.

Die Kontrollarrays werden nicht eingecheckt, sondern deterministisch neu erzeugt (`out/ctrl_arrays.sha256`).

## 9. Offene Punkte

- **Gegenlese:** Die Identitätsschranke (P2) ist neu gegenüber `q = 5`. Sie ist für den Hauptsatz nicht mehr nötig, weil A ohne (P2) alle `k ≤ 9` durchrechnet (§3.2). Sie trägt aber B und die schnelle Wiederholung. Ihr Beweis (§3.2) gehört in die Gegenlese, ebenso die Normalform von B (§3.3) und R3b in A (wie bei `q = 5` bestätigt). Empirisch ist (P2) durch die Ablation bestätigt (`q = 5`, `k ≤ 7`; `q = 6`, alle `k`).
- **Unabhängigkeit:** Beide Programme stammen aus derselben Sitzung (Opus) und benutzen dieselbe Kostenschranke (P1) und dieselbe Idee (P2), aber getrennt geschriebenen Code, verschiedene Symmetriereduktionen und verschiedene Blattauswertungen. Eine Implementierung durch eine andere Modellfamilie steht aus (Gegenlese). B-Minima für `k = 6…9` sind nicht gerechnet.
- **Literatur:** Kein neuer Abgleich; extern 47952 ([Nachtrag 57](R3_TQ_ABNAHME_2_CLAUDE.md)).
- **THEOREMS.md** ist nicht geändert (Auftrag). Vorschlag für die Registerzeile: `CAN(6,8,6) ≥ 49942` (C, nach Gegenlese B), Formel `71d ≥ 233280`, ersetzt für diese Zelle die `ρ_6`-Folgerung 49410.

## HANDOVER

```
HANDOVER
run: KOPPLUNG-686 (15.12.2026)
branch: claude/clever-turing-kx6du5 (Basis main @ 8a2fa93)
commit: siehe PR (letzter Commit des Branches)
target: CAN(6,8,6) untere Schranke ueber (Kq), q = 6
live_record: intern >= 49410 (M6, rho_6 nicht abgenommen); extern 47952; Kontrollarray CA(114365;6,8,6) (RS7, abgeleitet)
result: (K6) 28Z+63T-48r >= 168k fuer alle lochfreien Dreischnitte; k<=9 Aufzaehlung (A, B und A ohne P2 je 0 Verletzungen), k>=10 und k=0 Identitaet; c = 6 maximal (S_2, k=4); 127d = 233280+Z+G-6R+H0, Z+G-6R >= 56d, 71d >= 233280, d >= 3286, CAN(6,8,6) >= 49942
minima: L_min(k=1..9) = 336/504/567/672/875/1200/1469/1682/1839 (A; B bestaetigt k<=5)
method_limit: 49942 Maximum jeder lokalen linearen Ungleichung + Bilanz (Punkt d* = 233280/71, bilanz686.py)
run_log (letzte 3): KOPPLUNG-575-ABNAHME | GEGENLESE-KOPPLUNG-575 | KOPPLUNG-686
gate_status: verifiers sha256sum -c 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; ca_verify + verify_independent auf CA_RS7 und CA_RS7_plus3 Exit 0, minus1 Exit 1
files: 56 neu (Bericht; scripts/fernziel/kopplung686/: 7 Quellen inkl. run.sh, 48 Ausgaben in out/) / 3 geaendert (STATUS.md, docs/ANSAETZE.md, docs/RUN_LOG.md) / geschuetzte Pfade: leer
deviations: THEOREMS.md nicht geaendert (Auftrag); beide Programme aus derselben Sitzung (gleiche Schranken, getrennter Code); B-Minima k=6..9 abgebrochen (35 min, Rechenzeit an A ohne P2); Kontrollarray abgeleitet (RS ueber GF(7)) statt aus dem Repo; kein Literaturabgleich. Budget: Erstlaeufe ~1,5 h CPU-Wand (davon A ohne P2 k=9 37 min auf 4 Kernen), Repro run.sh 9 min, Sitzung < 3 h
unverified: Symmetriereduktionen R3b (A) und Normalform (B) sowie Lemma P2 (Argument, §3; P2 fuer den Hauptsatz entbehrlich, A ohne P2 rechnet alle k); Optimalitaet der Methode §6 (Argument)
repro: cd scripts/fernziel/kopplung686 && ./run.sh [--long]  (Hauptlauf: ./build/enum686 6 1 9 6 1, ./build/bf686 6 1 9 6 1; enum686.c bc9e7701..., out/enum_q6_c6.txt adaae942..., bf686.cpp 8aca7f39..., out/bf_q6_c6.txt 8cf9ff7e...; volle Liste out/SHA256SUMS)
decision_question: (a) Gegenlese (ChatGPT) von §3.2 (P2) und §5, dann Registerzeile CAN(6,8,6) >= 49942 (Formel 71d >= 233280, bisher 49410, extern 47952); (b) Diagonale weiter q = 7: Formel 197d = 4941258+Z+G-7R+H0, bei c = 7 also 113d >= 4941258, Vorhersage d >= 43728, CAN(7,9,7) >= 867271 (Aufzaehlung k <= 12 noetig; nicht gerechnet)
```
