# Gegenmodell-Suche zur Packungs-Stabilität: `vc/e` über 2 in linearen Hüllen

**Auftrag:** [`AUFTRAG_CLAUDECODE_VC_GEGENMODELL.md`](auftraege/AUFTRAG_CLAUDECODE_VC_GEGENMODELL.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/vc-suche`. Code und unveränderte Rohausgaben: [`scripts/fernziel/vc_suche/`](../../scripts/fernziel/vc_suche/). Keine Bridge-Anfragen. Definitionen wie [Stufe 4](claude/R3_TQ_STUFE4_FABLE.md) §0: `L = {x ∈ F_q^r : Σx_i = 0}`, Überdeckung `S` trifft jede 2-Fläche, `e = |S| − q^{r−2}`, `vc(S) = |S| − α(S)`.

**Status:** Rechnungen (lokale Suche, CP-SAT, unabhängiger Prüfer) und zwei kurze Handbeweise. Nicht gegengelesen.

## Kernbefunde

- **`vc/e > 2` kommt vor.** In `q = 7`, `r = 4` hat die Suche Überdeckungen mit `vc/e` bis **`29/11 = 2,636`** gefunden (sieben Zeugen über 2; Tabelle §1). Damit ist die Messung „`vc/e ≤ 2` für `r ≥ 4`“ (Nr. 156) falsch. `α` ist in jedem Zeugen exakt (CP-SAT `OPTIMAL`) und von einem zweiten, unabhängig geschriebenen Programm ohne Löser nachgerechnet (Verzweigung, mit nachgeprüfter optimaler Packung).
- **Kein Wachstum mit `r` gefunden.** Für `r = 5` ist das Beste `vc/e = 1,5625` (`q = 7`, über einen Lift aus `r = 4`); direkte Suche in `r = 5` blieb bei `vc/e ≤ 1,10`. Für `q = 4, 5` war nichts über 2 zu finden. Ein mit `r` wachsender Quotient ist weder gefunden noch ausgeschlossen.
- **Zwei Hindernisse bewiesen (Handbeweis, C-Vorschlag):** (Z) Bei `e = 1` enthält keine Überdeckung eine volle Kugel `B(c)`; die naheliegende Konstruktion `vc = r − 1` bei `e = 1` ist also unmöglich. (L) Ein Lift `r → r + m` erhält `vc/e` nach unten; er verlangt aber eine starke Zusatzbedingung an `S`, die die guten Zeugen aus §1 nicht erfüllen.
- **Größenordnung bleibt klein.** Ein Gegenmodell zu Z-T braucht `vc/e ≳ r` (Stufe 4 §3.3). Gefunden ist ein konstanter Faktor 2,64 bei `r = 4`, also weniger als `r`; für die Folgerung 5.2 heißt das nur `C ≥ 2,64` statt `C ≥ 2`.

## 1. Ergebnistabelle

Status: **gefunden** heißt, das Paar `(e, vc)` ist für den genannten Zeugen exakt (`α` optimal, unabhängig nachgerechnet), aber nicht als Maximum über alle `S` bewiesen. **optimal** steht nur, wo das Maximum von `vc` bei diesem `e` bewiesen ist.

| `q` | `r` | `e` | `vc` | `vc/e` | Zeuge | Methode | Status |
|---|---|---|---|---|---|---|---|
| 4 | 4 | 8 | 16 | 2,000 | [`sa_q4_r4_e8_s1_zuf.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q4_r4_e8_s1_zuf.txt) | SA (zuf) | gefunden |
| 4 | 4 | 1, 2 | ≤ 2e | ≤ 2 | – | Schnittebenen (CP-SAT) | optimal: `vc ≤ 2e` |
| 5 | 4 | 8 | 16 | 2,000 | [`sa_q5_r4_e8_s2_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q5_r4_e8_s2_mds.txt) | SA (mds) | gefunden |
| 5 | 5 | 10 | 11 | 1,100 | – (`roh/sa_q5_r5_mds.txt`) | SA (mds) | gefunden |
| 5 | 5 | 60 | 64 | 1,067 | – (`roh/sa_q5_r5_zuf_gross.txt`) | SA (zuf) | gefunden |
| 7 | 4 | **11** | **29** | **2,636** | [`sa_q7_r4_e11_s2_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q7_r4_e11_s2_mds.txt) | SA (mds) | gefunden |
| 7 | 4 | 11 | 26 / 25 / 24 | 2,364 / 2,273 / 2,182 | `sa_q7_r4_e11_s{3,1,4}_mds.txt` | SA (mds) | gefunden |
| 7 | 4 | 13 | 30 | 2,308 | [`sa_q7_r4_e13_s1_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q7_r4_e13_s1_mds.txt) | SA (mds) | gefunden |
| 7 | 4 | 16 | 35 | 2,188 | [`sa_q7_r4_e16_s1_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q7_r4_e16_s1_mds.txt) | SA (mds) | gefunden |
| 7 | 4 | 12 | 26 | 2,167 | [`sa_q7_r4_e12_s2_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q7_r4_e12_s2_mds.txt) | SA (mds) | gefunden |
| 7 | 4 | 10 | 21 | 2,100 | [`sa_q7_r4_e10_s1_mds.txt`](../../scripts/fernziel/vc_suche/zeugen/sa_q7_r4_e10_s1_mds.txt) | SA (mds) | gefunden |
| 7 | 4 | 20 / 24 / 30 | 39 / 45 / 49 | 1,950 / 1,875 / 1,633 | – (`roh/sa_q7_r4_mds.txt`) | SA (mds) | gefunden |
| 7 | 5 | 112 | 175 | 1,5625 | [`lift_q7_e16_s2_r5.txt`](../../scripts/fernziel/vc_suche/zeugen/lift_q7_e16_s2_r5.txt) | Lift (Satz L) aus `r = 4`, `e = 16`, `vc = 25`, `t = (1,5,0,0)` | gefunden |
| 7 | 5 | 40 / 100 | 41 / 101 | 1,025 / 1,010 | – (`roh/sa_q7_r5_*.txt`) | SA (mds), direkt | gefunden |
| 7 | 6 | 784 | 931 | 1,1875 | [`lift_q7_e16_s1_r6.txt`](../../scripts/fernziel/vc_suche/zeugen/lift_q7_e16_s1_r6.txt) | Doppellift aus `r = 4`, `e = 16`, `vc = 19`, `t = (1,5,0,0), (2,4,0,0)` | gefunden |
| 5, 7, 8, 9 | 3 | 1 … ⌊q/5⌋ | 3e | 3,000 | `disjunkt_q*_r3_*.txt` | disjunkt-Modell (CP-SAT) | gefunden; Höchstwert `C(3,2)` |

**Lesart.**
- `q = 7`, `r = 4`: Der Quotient ist bei `e ≈ 0,2·q²` am größten (`e = 11`, `b = 49`). Bei `e ≥ 20` fällt er unter 2. Alle Zeugen über 2 haben einen Konfliktgraphen, der fast alle Punkte von `S` enthält, mit kleinem Grad (beim besten Zeugen: 60 Punkte, 67 Kanten, Grade 0–7, eine Hauptkomponente) und `α ≈ |S|/2`. Das ist das Gegenteil der Transversalklasse (dort ein großer isolierter Block plus Sterne).
- `q = 4, 5`, `r = 4`: Bestwert 2 (`e = 8`, `vc = 16`), mit Gleichheit wie in Stufe 4. Für `q = 4` ist `vc ≤ 2e` bei `e = 1, 2` bewiesen (Schnittebenenverfahren, §3.3); für größeres `e` blieb es offen.
- `r = 5`: Direkte Suche findet nur Mengen nahe einer Transversale (`vc ≈ e + 1`). Der Lift-Wert `1,5625` bei `q = 7` stammt aus einem liftbaren `S` in `r = 4` mit `vc/e = 25/16`.
- `r = 6`: nur `q = 7` liegt im Bereich `r ≤ q`. Bestwert `1,1875` über einen Doppellift (Satz L, `m = 2`); direkte Suche in `r = 6` nicht gelaufen.

## 2. Methoden

### 2.1 Lokale Suche über die Paarungszahl

[`sa.c`](../../scripts/fernziel/vc_suche/sa.c): simuliertes Abkühlen über Mengen fester Größe `q^{r−2} + e`, Zug = Tausch eines Punktes in `S` gegen einen außerhalb. Ziel ist eine gierige Paarung `ν_g` im Konfliktgraphen (je doppelte Fläche werden ungepaarte Punkte paarweise verbunden), minus `W = 4` je unbedeckte Fläche. Es gilt `ν_g ≤ ν ≤ vc`, also ist `ν_g` eine sichere untere Schranke. Gespeichert wird die beste Überdeckung. Danach `α` exakt mit CP-SAT ([`alpha.py`](../../scripts/fernziel/vc_suche/alpha.py)). Start „mds“ = Transversale `{Σx = 0, Σ i·x_i = 0}`, „zuf“ = zufällig. Treiber [`sa_lauf.py`](../../scripts/fernziel/vc_suche/sa_lauf.py).

Die Suche in Stufe 4 optimierte `σ_r/e` und fand höchstens `vc/e = 2`. Mit `ν_g` als Ziel fand dieselbe Art Suche bei `q = 7` sofort Werte über 2.

### 2.2 Strukturierte Modelle (CP-SAT)

- [`zentrum.py`](../../scripts/fernziel/vc_suche/zentrum.py): `e = 1` und `B(c) ⊆ S`. Wäre das lösbar, so wäre der Konfliktgraph `K_r` plus isolierte Punkte, also `vc = r − 1`. Unlösbar für `(q, r) = (4,4), (5,4), (7,4), (8,4), (9,4), (4,5), (5,5), (7,5)`, jeweils im Presolve. Grund: Satz Z unten.
- [`disjunkt.py`](../../scripts/fernziel/vc_suche/disjunkt.py): Für eine Typmenge `W` liegt jeder Punkt von `S` in höchstens einer doppelten `W`-Fläche. Dann ist der Konfliktgraph auf `W`-Kanten eine disjunkte Vereinigung von Cliquen, und `vc ≥ |W|·e`. Ergebnisse: `r = 3`, `W` = alle: lösbar mit `vc = 3e` für `(q, e) = (5,1), (7,1), (7,2), (8,1), (8,2), (9,1), (9,2), (9,3)`, unlösbar für `(4, 1..3)`, `(5, 2..3)`, `(7,3)`, `(8,3)`. Notwendig ist `2|W|·e ≤ |S|`, für `r = 3` also `e ≤ q/5`. `r = 4`: `W` = alle (`vc ≥ 6e`) unlösbar für `q = 5, 7`, `e = 1, 2, 3`; `W` = Dreieck `{12, 13, 23}` (`vc ≥ 3e`) unlösbar für `q = 5`, `e = 1, 2, 3`, für `q = 7` in 30 s unentschieden ([`roh/disjunkt_r4_test.txt`](../../scripts/fernziel/vc_suche/roh/disjunkt_r4_test.txt)).
- [`cegar.py`](../../scripts/fernziel/vc_suche/cegar.py): exakte Frage „gibt es `S` mit `e` und `vc ≥ V`?“ mit Schnitten `Σ_{p∈P} x_p ≤ |S| − V` für Packungen `P` von `L` (gültig, weil `P ∩ S` eine Packung in `S` ist). `q = 4`, `r = 4`: `V = 2e + 1` unlösbar für `e = 1` (21 s) und `e = 2` (80 s); `e = 3` nach 120 s offen. Für größere Fälle zu langsam.
- [`matching.py`](../../scripts/fernziel/vc_suche/matching.py): Maximierung der Paarungszahl mit CP-SAT. Für `q = 4`, `r = 4`, `e = 1` in 60 s nur `ν = 1` mit Schranke 8; nicht weiter verwendet.

### 2.3 Lift

[`struktur_lift.py`](../../scripts/fernziel/vc_suche/struktur_lift.py), [`lift_lauf.py`](../../scripts/fernziel/vc_suche/lift_lauf.py), [`lift.py`](../../scripts/fernziel/vc_suche/lift.py), [`lift_bauen.py`](../../scripts/fernziel/vc_suche/lift_bauen.py). Die Liftbarkeit (Satz L) wird als zusätzliche Bedeckungsblöcke in die lokale Suche gegeben.

## 3. Zwei Sätze

### 3.1 Satz Z (keine volle Kugel bei `e = 1`)

**Satz Z.** Sei `q ≥ 3`, `r ≥ 3`, `L` die lineare Hülle in `F_q^r` und `c ∉ L`. Keine Überdeckung `S` mit `e = 1` enthält `B(c)`.

*Beweis.* Sei `s = Σc_i ≠ 0` und `y_i = c − s·ε_i` (`ε_i` Einheitsvektor), also `B(c) = {y_1, …, y_r}`. `y_i` und `y_j` liegen in der Fläche vom Typ `{i, j}` durch `c`. Bei `e = 1` hat jeder Typ genau eine Fläche mit zwei Punkten, für die Typen `{1,2}, {1,3}, {2,3}` also die Flächen durch `y_1, y_2, y_3`. Sie liegen im 3-Flach `G = {x : x_k = c_k für k ≥ 4}`. Zählt man in `G` die Flächen vom Typ `{1,2}`, so folgt `|S ∩ G| = q + 1`. Die drei Punkte `y_1, y_2, y_3` treffen je Typ genau zwei Flächen von `G` (Typ `{1,2}`: `x_3 ∈ {c_3, c_3 − s}`, entsprechend für die anderen). Die übrigen `q − 2` Punkte `R = (S ∩ G)∖{y_1, y_2, y_3}` treffen also je Typ jede der restlichen `q − 2` Flächen genau einmal: Ihre Koordinaten `x_1` durchlaufen `F_q ∖ {c_1, c_1 − s}`, ebenso `x_2`, `x_3`. Weil die Summe aller Elemente von `F_q` für `q ≥ 3` null ist, folgt
`Σ_{x∈R} (x_1 + x_2 + x_3) = −(2c_1 − s) − (2c_2 − s) − (2c_3 − s) = −2(c_1 + c_2 + c_3) + 3s.`
Andererseits ist `x_1 + x_2 + x_3 = −γ` mit `γ = Σ_{k≥4} c_k` für jedes `x ∈ G`, also ist die Summe `−(q − 2)γ = 2γ`. Mit `c_1 + c_2 + c_3 = s − γ` ergibt das `s + 2γ = 2γ`, also `s = 0`. Widerspruch. □

Der Beweis benutzt nur, dass `L` die Summenhülle einer abelschen Gruppe mit Elementsumme 0 ist. CP-SAT bestätigt die Unlösbarkeit für alle gerechneten `(q, r)` im Presolve.

### 3.2 Satz L (Lift)

**Satz L.** Sei `S` eine Überdeckung in `L_r`, `t_1, …, t_m ∈ F_q^r` mit `Σt_k = −1` (Koordinatensumme), und

`S' = {(y + Σ_k c_k t_k, c_1, …, c_m) : y ∈ S, c ∈ F_q^m} ⊆ F_q^{r+m}.`

Dann gilt `S' ⊆ L_{r+m}`, `e(S') = q^m·e(S)` und `vc(S') ≥ q^m·vc(S)`. `S'` ist genau dann eine Überdeckung, wenn `S` zusätzlich (a) für jedes `k` und `i ≤ r` jede Gerade der Richtung `pr_{−i}(t_k)` in `F_q^{r−1}` mit `pr_{−i}(S)` trifft (`pr_{−i}` streicht Koordinate `i`) und (b) für `k < l` jede Gerade `y + F_q(t_k − t_l)`, `y ∈ L_r`, trifft.

*Beweis.* Die Koordinatensumme von `(y + Σc_k t_k, c)` ist `0 − Σc_k + Σc_k = 0`. Auf dem Flach `G_c = {x_{r+1..r+m} = c}` ist `S' ∩ G_c = S + Σc_k t_k`, eine Verschiebung; sie erhält die Flächen der Typen `{i, j} ⊆ [r]`, also ist `S' ∩ G_c` eine Überdeckung mit Überschuss `e(S)` und `vc(S + v) = vc(S)`. Eine Packung in `S'` schneidet jedes `G_c` in einer Packung, also `α(S') ≤ q^m·α(S)` und `vc(S') ≥ q^m·vc(S)`. Eine Fläche vom Typ `{i, r+k}` ist durch die übrigen Koordinaten festgelegt; sie wird genau dann getroffen, wenn `pr_{−i}(y) + c_k·pr_{−i}(t_k) = z` (mit festen übrigen `c_l`) eine Lösung hat, also wenn `pr_{−i}(S)` die Gerade `z' + F_q·pr_{−i}(t_k)` trifft. Eine Fläche vom Typ `{r+k, r+l}` legt `x_{1..r}` und `c_k + c_l` fest; Lösungen sind `y ∈ z'' + F_q(t_k − t_l)`. □

Für eine Transversale ist (a) generisch erfüllt (147 gültige `t` für `q = 7`, `r = 4`). Für die guten Zeugen aus §1 gibt es **kein** gültiges `t` (geprüft: `q = 7`, `e = 11` und `e = 16`; `q = 5`, `e = 8`; [`roh/lift_*.txt`](../../scripts/fernziel/vc_suche/roh/)). Mit der Liftbarkeit als Nebenbedingung fand die Suche bei `q = 7`, `t = (1,5,0,0)` (zwei Nicht-Null-Einträge; dann fallen die Bedingungen für `i = 1, 2` mit Flächen zusammen) als Bestes `vc/e = 25/16`. Der Lift hat genau `vc' = 7·25 = 175` (`α` optimal), die Schranke aus Satz L ist dort scharf.

### 3.3 Was bewiesen, was gemessen ist

| Aussage | Ergebnis | Belegart (Vorschlag) |
|---|---|---|
| „`vc/e ≤ 2` in allen `r`-Flachs mit `r ≥ 4`“ (Nr. 156, Messung) | **widerlegt**: `q = 7`, `r = 4`, `e = 11`, `vc = 29` | Messung, dual nachgerechnet |
| Satz Z: bei `e = 1` nie `B(c) ⊆ S` (lineare Hülle, `q ≥ 3`) | bewiesen | C |
| Satz L: Lift erhält `vc/e ≥`, mit Liftbarkeitsbedingung | bewiesen; am Zeugen `q = 7`, `r = 5` scharf | C + Messung |
| `r = 3`: `vc = 3e` (Höchstwert `C(3,2)`) für `e ≤ q/5` realisierbar (`q = 5, 7, 8, 9`) | gerechnet (CP-SAT, Struktur erzwingt `vc ≥ 3e`); Schranke `e ≤ q/5` für diese Struktur durch Abzählen | Messung |
| `q = 4`, `r = 4`: `vc ≤ 2e` für `e = 1, 2` | bewiesen (CP-SAT, Schnittebenen) | Messung |
| `vc/e` wächst mit `r` | nicht gefunden, nicht ausgeschlossen | offen |

## 4. Unabhängige Prüfung

[`pruefe_vc.py`](../../scripts/fernziel/vc_suche/pruefe_vc.py) teilt keinen Code mit den Suchskripten und verwendet keinen Löser:
1. Summe 0 jedes Punktes in `(F_q, +)` (eigene Addition: `Z_q` bzw. ziffernweise für `q = p^h`).
2. Überdeckung: für jedes Paar `{i, j}` ist die Projektion von `S` auf die übrigen Koordinaten surjektiv auf `F_q^{r−2}`.
3. Konfliktgraph über Hamming-Abstand 2; `vc` exakt durch Verzweigen je Komponente (Grad-1-Regel, Paarungsschranke). Ausgegeben wird eine Überdeckung des Graphen; ihr Komplement wird als Packung (paarweise Abstand ≥ 3) nachgeprüft. Damit ist `vc` von oben belegt, die Verzweigung belegt es von unten.

Kontrollen ([`kontrollen.sh`](../../scripts/fernziel/vc_suche/kontrollen.sh), [`roh/kontrollen.txt`](../../scripts/fernziel/vc_suche/roh/kontrollen.txt)): Zeuge mit `vc = 35` bestätigt (Exit 0); letzte Zeile gestrichen → „Fläche unbedeckt“ (Exit 1); falsches `vc = 36` behauptet → Exit 1; Punkt außerhalb von `L` → Exit 1; Transversale plus ein Punkt → `vc = 1` (Exit 0). Alle Zeugen in [`zeugen/`](../../scripts/fernziel/vc_suche/zeugen/) sind geprüft ([`roh/pruefe_alle.txt`](../../scripts/fernziel/vc_suche/roh/pruefe_alle.txt)), und für jeden stimmt `vc` mit CP-SAT überein. SHA-256 der Zeugen: [`zeugen/SHA256SUMS`](../../scripts/fernziel/vc_suche/zeugen/SHA256SUMS).

## 5. Einordnung

- Die Packungs-Stabilität „`vc ≤ C·e`“ mit absoluter Konstante bleibt möglich; gezeigt ist nur `C ≥ 29/11` für `r = 4` (statt `C ≥ 2`). Für Z-T über Folgerung 5.2 zählt, ob `C = o(r)` gilt; dazu sagen die Zahlen nichts Neues.
- Bei `q = 4, 5` war 2 nicht zu überbieten, bei `q = 7` sofort. Ob der Höchstwert für `r = 4` mit `q` wächst, ist offen; `q = 8, 9, 11` wurden aus Zeitgründen nicht gerechnet.
- `r = 5`: Die Suche bleibt nahe einer Transversale. Das kann an der Suche liegen (viel größerer Raum, Strafen für unbedeckte Flächen wachsen mit `C(r,2)`), nicht notwendig an der Sache.
- Nächster Schritt, falls gewünscht: lokale Suche mit exaktem oder LP-`vc` als Ziel für `q = 7, 8, 9`, `r = 4`, `e = 8…16`; für `r = 5` liftbare Startpunkte mit `vc/e > 2` (Satz L) gezielt suchen.

## 6. Rechnungen

| Feld | Wert |
|---|---|
| Datum / Phase | 14.12.2026, Fernziel Z-T, Gegenmodell zur Packungs-Stabilität |
| Lauf-ID | `VC-SUCHE` |
| Zielzelle | keine `CA(N; t, k, v)`; Überdeckungen in linearen Hüllen, `q ∈ {4, 5, 7}`, `r ∈ {3, 4, 5, 6}` |
| Modus / Algorithmus | simuliertes Abkühlen in C (`sa.c`, `gcc -O2`) mit Ziel `ν_g`; CP-SAT (OR-Tools 9.15, Python 3) für `α`, Strukturmodelle, Schnittebenen; unabhängiger Prüfer `pruefe_vc.py` (nur Standardbibliothek) |
| Parameter & Seed | `sa.c`: Temperatur 2 → 0,2 (Lift aus Zeugen 0,7 → 0,1), Strafe `W = 4`, Schritte 3–20 Mio. je Lauf, Seeds 1–4 (in den Kopfzeilen der Rohdateien). CP-SAT: 4 Arbeiter, `random_seed = 1`, Zeitlimits je Aufruf in den Rohdateien |
| Hardware | Cloud-Container, 4 Kerne |
| Laufzeit | etwa 2 h Wandzeit insgesamt (Abbruch nach Auftrag); Einzelläufe 3–60 s (`r = 4`), 1–10 min (`r = 5`) |
| Durchsatz | `sa.c`: etwa 0,7–2 Mio. Schritte/s bei `r = 4` (20 Mio. Schritte in etwa 27 s bei `q = 7`); bei `r = 5` und großem `e` deutlich weniger (Ziel wird je Schritt neu berechnet) |
| Bestwert | `q = 7`, `r = 4`: `e = 11`, `vc = 29`, `vc/e = 2,636` |
| Belegart | Messung (Zeugen dual nachgerechnet); Satz Z und Satz L: Handbeweis (Vorschlag C) |

**Abweichungen und Grenzen.**
- Status „optimal“ für das Maximum von `vc/e` gibt es nur in den kleinen Fällen aus §3.3; alle Tabellenwerte sind gefundene Werte.
- `r = 6` liegt nur für `q = 7` im Bereich `r ≤ q`; `q = 4` hat nur `r = 4`, `q = 5` nur `r = 4, 5`.
- Die Läufe mit Zufallsstart in `r = 5` und der erste Lift-Versuch (`t = 1230`) wurden wegen geringer Ausbeute abgebrochen; die Teilausgaben liegen als `*_abgebrochen.txt` in `roh/`.
- `STATUS.md`, `docs/ANSAETZE.md` und `docs/THEOREMS.md` sind nach Auftrag nicht geändert, obwohl Nr. 156 betroffen ist; das ist eine Aufgabe der Abnahme.
- `verifiers/` unverändert; kein Covering Array, daher keine Dual-Verifikation nach `RULES.md` §3.
