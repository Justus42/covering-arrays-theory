# Defektzentrum bei `e = 1`: der zweite Typ aus Lemma C existiert nicht (gerechnete `q`)

**Auftrag:** [`AUFTRAG_CLAUDECODE_E1_DEFEKT.md`](auftraege/AUFTRAG_CLAUDECODE_E1_DEFEKT.md), bearbeitet in Claude Code am 14.12.2026, Branch `claude/e1-defekt`. Code und unveränderte Rohausgaben: [`scripts/fernziel/e1_defekt/`](../../scripts/fernziel/e1_defekt/).

**Ergebnis.** In keinem der sieben Fälle `(5,4)`, `(7,4)`, `(7,5)`, `(8,4)`, `(9,4)`, `(7,6)`, `(8,5)` gibt es eine Überdeckung vom zweiten Typ. Jede Instanz ist UNSAT, und `drat-trim` hat jeden DRAT-Beweis mit `s VERIFIED` geprüft. Die Kontrollen verhalten sich wie verlangt: `q = 4` ist UNSAT, der erste Typ (`0 ∈ S`) ist in allen acht Kontrollfällen SAT, und jeder dieser Zeugen besteht die unabhängige Prüfung mit `vc = 1`. Einen Zeugen vom zweiten Typ gibt es nicht, also wurde auch kein `vc = C(r,2)` realisiert.

Zusätzlich gibt es zwei kurze Handargumente (§3). Sie stammen aus dieser Bearbeitung und sind nicht gegengelesen:
- **Hyperebenen-Reduktion:** Gibt es den zweiten Typ für `(q, r)`, dann auch für `(q, r−1)`. Daraus folgt: UNSAT für `r = 4` gibt UNSAT für alle `r ≥ 4` bei gleichem `q`.
- **Wertebedingung:** Der zweite Typ verlangt `q ≥ 2r − 1`. Das erledigt `(5,4)`, `(7,5)`, `(8,5)` und `(7,6)` schon von Hand und verschärft den Zusatz zu Lemma C (`q ≥ 5`) für `r = 4` auf `q ≥ 7`.

Zusammen mit der Rechnung für `r = 4` gilt dann: **Für `q ∈ {4, 5, 7, 8, 9}` gibt es den zweiten Typ für kein `r ≥ 4`.** Bei `e = 1` ist also in diesen linearen Hüllen (`4 ≤ r ≤ q`) stets `vc = 1` (Lemma C). Mit Symmetriebrechung gilt dasselbe auch für `q = 11` (DRAT geprüft, §2.3); `q = 13, 16` blieben nach 1 h `UNKNOWN`.

## 1. Tabelle

Alle Läufe: Kissat 4.0.4, Standardparameter, ohne Symmetriebrechung. Bei UNSAT wird der binäre DRAT-Beweis mit `drat-trim` geprüft und danach gelöscht. Er entsteht deterministisch neu; Größe und SHA-256 stehen in der Rohausgabe. Laufzeit = Wandzeit Kissat + `drat-trim`.

| `q` | `r` | Ergebnis | Laufzeit (Kissat / drat-trim) | Zertifikat bzw. Zeuge | Handargument (§3) |
|---|---|---|---|---|---|
| 5 | 4 | UNSAT | 0,01 s / 0,08 s | DRAT 5 475 B, `s VERIFIED` — `roh/typ2_q5_r4.txt` | Wertebedingung (`5 < 7`) |
| 7 | 4 | UNSAT | 0,05 s / 0,13 s | DRAT 59 576 B, `s VERIFIED` — `roh/typ2_q7_r4.txt` | — |
| 7 | 5 | UNSAT | 0,23 s / 0,46 s | DRAT 679 215 B, `s VERIFIED` — `roh/typ2_q7_r5.txt` | Wertebedingung; Reduktion von `(7,4)` |
| 8 | 4 | UNSAT | 0,09 s / 0,74 s | DRAT 156 622 B, `s VERIFIED` — `roh/typ2_q8_r4.txt` | — |
| 9 | 4 | UNSAT | 1,85 s / 3,77 s | DRAT 1 792 523 B, `s VERIFIED` — `roh/typ2_q9_r4.txt` | — |
| 7 | 6 | UNSAT | 6,75 s / 4,49 s | DRAT 9 029 315 B, `s VERIFIED` — `roh/typ2_q7_r6.txt` | Wertebedingung; Reduktion |
| 8 | 5 | UNSAT | 0,48 s / 0,59 s | DRAT 1 507 796 B, `s VERIFIED` — `roh/typ2_q8_r5.txt` | Wertebedingung; Reduktion |
| **Kontrolle** 4 | 4 | UNSAT (soll UNSAT) | 0,005 s / 0,06 s | DRAT 326 B, `s VERIFIED` — `roh/kontrolle_typ2_q4_r4.txt` | Wertebedingung, Zusatz Lemma C |
| **Positivkontrolle** Typ 1, `(q,r)` = (4,4), (5,4), (7,4), (8,4), (9,4), (7,5), (8,5), (7,6) | | SAT (soll SAT), 8/8 | je ≤ 0,4 s | Zeugen `zeugen/kontrolle_typ1_q*_r*.txt`, `pruefe_zeuge.py` 8/8 OK, je `vc = 1` | — |

Gegenprobe mit Symmetriebrechung (`--sb`, §2.1): alle sieben Fälle wieder UNSAT, jeder DRAT-Beweis `s VERIFIED` (`roh/typ2sb_*.txt`). Für das Ergebnis ist sie nicht nötig.

Für `q = 8, 9` geht nur die additive Gruppe ein (§2.1). Gerechnet ist also über `(F_8, +) = Z_2³` und `(F_9, +) = Z_3²`, nicht über `Z_8` bzw. `Z_9`.

## 2. Rechnungen

### 2.1 Kodierung (`defekt_cnf.py`)

- Variablen sind `s(x)` für alle `x ∈ L`, `|L| = q^{r−1}`. Ein Punkt wird über `x_1 … x_{r−1}` aufgezählt, `x_r = −Σ`.
- Eine 2-Fläche vom Typ `{i,j}` ist durch die Werte außerhalb von `{i,j}` bestimmt. Es gibt `q^{r−2}` Flächen je Typ mit je `q` Punkten. `F_ij(0)` ist die Fläche mit lauter Nullen außerhalb.
- Typ 2: `¬s(0)`. Auf `F_ij(0)` genau zwei Punkte, kodiert als „höchstens 2“ (alle Tripel) und „mindestens 2“ (je Punkt eine Klausel über die übrigen). Auf jeder anderen Fläche genau einen Punkt, kodiert paarweise plus eine Überdeckungsklausel. `|S| = q^{r−2} + 1` folgt daraus, weil die Flächen eines Typs `L` zerlegen.
- Typ 1 (Positivkontrolle): dasselbe, aber `s(0)`. Lösbar ist er z. B. durch `{0} ∪ T` mit `T = {x ∈ L : Σ α_i x_i = β}`, `α_i` paarweise verschieden, `β ≠ 0` (für `r ≤ q`).
- **Körper.** `L` und die Flächen hängen nur von der Addition ab. Die Elemente sind Zahlen `0 … q−1` mit Basis-`p`-Ziffern, addiert wird ziffernweise mod `p`. Für `q = 4, 8, 9` ist das `(F_q, +) = Z_p^k`. Multiplikation braucht man nur für die Begründung von `--sb`.
- `--sb` setzt `s(e_1 − e_2) = 1`. Begründung: `x ↦ a·x` (`a ∈ F_q^*`) erhält `L`, alle Flächen und `0`, und `F_q^*` wirkt transitiv auf die `q − 1` Punkte `a(e_1 − e_2)` von `F_12(0) ∖ {0}`. Eine Lösung hat dort genau zwei Punkte, also lässt sich einer davon auf `e_1 − e_2` abbilden.
- `--lokal m` ist nur zur Diagnose da (§2.4). Damit gelten nur die Bedingungen für Flächen, deren Werte außerhalb `{i,j}` mindestens `m` Nullen haben. Das ist eine Relaxierung.

Werkzeuge: Kissat 4.0.4 (`arminbiere/kissat` @ `8af8e56`), `drat-trim` (`marijnheule/drat-trim` @ `2e3b2dc`, `drat-trim.c` SHA-256 `d834b649…a1a0c2ee`), Python 3.13, nur Standardbibliothek. Die Werkzeuge sind dieselben wie bei [Stern q = 6](R3_TQ_STERN_Q6.md).

### 2.2 Unabhängige Prüfung der Zeugen (`pruefe_zeuge.py`)

Der Prüfer nutzt `defekt_cnf.py` nicht. Er hat eine eigene Arithmetik über Ziffernvektoren und prüft direkt an der Definition:
1. `S ⊆ L` und `|S| = q^{r−2} + 1`; `0 ∈ S` bzw. `0 ∉ S`.
2. Jede der `C(r,2)·q^{r−2}` Flächen ist belegt, `F_ij(0)` genau doppelt, jede andere genau einfach.
3. `vc = |S| − α`. Dabei ist `α` exakt bestimmt: vollständige Suche je Zusammenhangskomponente des Konfliktgraphen (Kante = Hamming-Abstand 2).

Ergebnisse:
- Positivkontrollen (Typ 1): 8/8 OK. Konfliktgraph = Stern mit `C(r,2)` Kanten um `0`, `vc = 1` (`roh/pruefe_kontrolle_typ1_*.txt`).
- Prüfpfad Typ 2: Die Zeugen von `diagnose_r3_q5/7/8/9` (das lokale Problem `r = 3`, §2.4) bestehen mit `vc = 3 = C(3,2)`, drei disjunkte Konfliktkanten (`roh/pruefe_diagnose_r3_*.txt`).
- Negativkontrollen (`negativ_pruefer.sh`, `roh/negativ_pruefer.txt`): Punkt gestrichen, Punkt in `L` verschoben, Duplikat statt `0`, Punkt außerhalb `L`, Typ-1-Zeuge als Typ 2 geprüft. Alle fünf geben Exit 1.

### 2.3 Erweiterung `r = 4`, `q = 11, 13, 16`

Wegen der Reduktion (§3.1) genügt `r = 4`. Gerechnet wurde mit `--sb`, Zeitlimit je 3 600 s (`roh/erw_sb_q*_r4.txt`).

| `q` | Ergebnis | Kissat | drat-trim | Rohausgabe |
|---|---|---|---|---|
| 11 | **UNSAT** | 2 283 s | DRAT 1 125 710 514 B (SHA-256 `ec6780f0…17f46e59`), `s VERIFIED` nach 3 776 s | `roh/erwsbP_q11_r4.txt` |
| 13 | `UNKNOWN` (Zeitlimit) | 3 600 s | — | `roh/erwsbP_q13_r4.txt` |
| 16 | `UNKNOWN` (Zeitlimit) | 3 600 s | — | `roh/erwsbP_q16_r4.txt` |

Ohne Symmetriebrechung blieb `q = 11` nach 1 800 s `UNKNOWN` (`roh/erw_q11_r4.txt`). Der Beleg für `q = 11` braucht also zusätzlich die Begründung von `--sb` (§2.1). Für `q = 13, 16` gibt es keinen Befund.

### 2.4 Diagnosen

| Instanz | Ergebnis | Bedeutung |
|---|---|---|
| `r = 3`, `q = 4` | UNSAT (DRAT `VERIFIED`) | — |
| `r = 3`, `q = 5, 7, 8, 9` | SAT, Zeugen geprüft (`vc = 3`) | Das Problem in einem einzelnen 3-Flach durch `c` ist lösbar. |
| `--lokal r−3`, `(5,4)`, `(7,5)`, `(8,5)`, `(7,6)` | UNSAT (DRAT `VERIFIED`) | Nur die 3-Flachs durch `0` widersprechen sich schon, wie von der Wertebedingung (§3.2) vorhergesagt (`q < 2r−1`). |
| `--lokal r−3`, `(7,4)`, `(8,4)`, `(9,4)`, `(9,5)` | SAT | Hier ist `q ≥ 2r − 1`; der Widerspruch braucht Flächen außerhalb der 3-Flachs durch `0`. |

Die Zeugen von `diagnose_lokal_*` erfüllen nur die Relaxierung. Sie sind keine Überdeckungen und bestehen `pruefe_zeuge.py` nicht. Sie liegen nur der Vollständigkeit halber unter `zeugen/`.

## 3. Handargumente (ungegengelesen)

Bezeichnungen wie im Auftrag: `c = 0`; `S` vom zweiten Typ heißt `0 ∉ S`, `|S ∩ F_ij(0)| = 2`, jede andere 2-Fläche genau ein Punkt.

### 3.1 Hyperebenen-Reduktion

**Behauptung.** Ist `S` vom zweiten Typ für `(q, r)` mit `r ≥ 4`, so ist `S′ = {x′ ∈ F_q^{r−1} : (x′, 0) ∈ S}` vom zweiten Typ für `(q, r−1)`.

**Beweis.** `H = {x ∈ L : x_r = 0}` ist kanonisch `L_{r−1}`. Eine 2-Fläche von `L_{r−1}` vom Typ `{i,j} ⊆ [r−1]` ist genau die 2-Fläche von `L` vom Typ `{i,j}`, deren Wert in Koordinate `r` null ist; sie liegt ganz in `H`. `F_ij(0)` entspricht dabei `F_ij(0)`. Die Belegungen (2 bzw. 1) und `0 ∉ S′` übertragen sich also wörtlich. □

Maschinelle Probe: `reduktion.py q r` bildet jede Klausel der CNF `(q, r−1)` mit `x′ ↦ (x′, 0)` ab und findet sie in der CNF `(q, r)`. Für `(5,5)`, `(7,5)`, `(8,5)`, `(9,5)`, `(7,6)` fehlt keine Klausel (`roh/reduktion.txt`). Die Probe prüft die Kodierung, nicht den Beweis.

**Folgerung.** UNSAT für `(q, 4)` ⇒ UNSAT für `(q, r)` für jedes `r ≥ 4`. Die Voraussetzung `r ≤ q` aus Lemma C wird dafür nicht gebraucht.

### 3.2 Wertebedingung `q ≥ 2r − 1`

**Behauptung.** Gibt es `S` vom zweiten Typ, so ist `q ≥ 2r − 1`.

**Beweis.** Fixiere `i`. Für `j ≠ i` liegen auf `F_ij(0)` genau zwei Punkte von `S`, beide `≠ 0`, also von der Form `a(e_i − e_j)` mit `a ∈ A_ij ⊆ F_q^*`, `|A_ij| = 2`. Seien `j ≠ k` beide `≠ i` und `a ∈ F_q^*`. Die 2-Fläche vom Typ `{j,k}` mit `x_i = a` und `x_m = 0` für alle übrigen `m` enthält `a(e_i − e_j)` und `a(e_i − e_k)`. Sie ist nicht `F_jk(0)`, weil `a ≠ 0`, trägt also genau einen Punkt von `S`. Daher sind die `A_ij` (`j ≠ i`) paarweise disjunkt. Das sind `2(r−1)` verschiedene Elemente von `F_q^*`, also `2(r − 1) ≤ q − 1`. □

Das verschärft den Zusatz zu Lemma C (dort `q ≥ 5`) für `r = 4` auf `q ≥ 7` und allgemein auf `r ≤ (q+1)/2`. Damit fallen `(4,4)`, `(5,4)`, `(7,5)`, `(8,5)`, `(7,6)` von Hand weg. Die Diagnose `--lokal` (§2.4) stimmt damit überein. Für `(7,4)`, `(8,4)`, `(9,4)` greift die Bedingung nicht; dort trägt nur die Rechnung.

### 3.3 Was offen bleibt

- Eine strukturelle Begründung für `r = 4`, `q ≥ 7` habe ich nicht. Die Relaxierung auf die 3-Flachs durch `0` ist dort lösbar (§2.4), der Widerspruch liegt also in den übrigen Flächen.
- Für `q`, die nicht gerechnet sind, ist der zweite Typ nicht ausgeschlossen; nach §3.1 genügt jeweils `r = 4`. Nach §3.2 kann er höchstens für `r ≤ (q+1)/2` auftreten.

## 4. Belegart (Vorschlag)

| Aussage | Belegart |
|---|---|
| Kein zweiter Typ für die sieben Auftragsfälle | **Rechnung mit geprüftem DRAT-Zertifikat** (Kodierung §2.1 als Handargument) |
| `q = 4` UNSAT; Typ 1 SAT in 8 Fällen, Zeugen mit `vc = 1` | Rechnung mit Zertifikat bzw. geprüftem Zeugen (Kontrollen) |
| Hyperebenen-Reduktion §3.1 | C (Argument, ungegengelesen) + Klausel-Probe |
| Wertebedingung `q ≥ 2r − 1` §3.2 | C (Argument, ungegengelesen) + Diagnose `--lokal` |
| Für `q ∈ {4, 5, 7, 8, 9}` kein zweiter Typ für jedes `r ≥ 4`, also `vc = 1` bei `e = 1` (Lemma C) | Rechnung mit Zertifikat (`r = 4`) + §3.1 |
| dasselbe für `q = 11` | Rechnung mit Zertifikat (`r = 4`, mit `--sb`) + §2.1 (`--sb`) + §3.1 |
| `q = 13, 16` | nicht gelaufen bis Ende (Zeitlimit), kein Befund |

**Lesart zu Nr. 157.** Für `q ∈ {4, 5, 7, 8, 9, 11}` ist bei `e = 1` stets `vc = 1`. Die Packungs-Stabilität wird von Lemma C dort also nicht widerlegt, und `vc/e = C(r,2)` wird bei `e = 1` nicht realisiert.

## 5. Budget und Hardware

- Cloud-Container, Intel Xeon 2,1 GHz, 4 Threads, bis zu vier Kissat-Läufe gleichzeitig. `moves/sec` entfällt (SAT, keine lokale Suche).
- `alle.sh` ohne Erweiterung (Kontrollen, 7 Hauptfälle, Gegenprobe `--sb`, Diagnosen, Reduktionsprobe): 42 s Wandzeit.
- Erweiterung §2.3: vier Kissat-Läufe parallel (`q = 11` ohne `--sb` 1 800 s; mit `--sb` 2 283 s, 3 600 s, 3 600 s), danach `drat-trim` 3 776 s.
- Wandzeit gesamt 14:55–16:44 UTC (etwa 1 h 50 min), also innerhalb von 2 h. Die Prozessorzeit lag wegen der parallelen Erweiterung bei etwa 4,2 h; die sieben Auftragsfälle selbst brauchten unter 1 min. Kein Seed nötig (Kissat ist deterministisch).

## 6. Reproduktion

```bash
cd scripts/fernziel/e1_defekt
# Kissat 4.0.4 (@ 8af8e56) und drat-trim (@ 2e3b2dc) bauen, Pfade setzen:
export KISSAT=/pfad/kissat DRATTRIM=/pfad/drat-trim
./alle.sh                 # Kontrollen, 7 Hauptfaelle, --sb, Diagnosen, Reduktionsprobe (~1 min)
ERW=1 ./alle.sh           # zusaetzlich r = 4 fuer q = 11, 13, 16 (je bis 1 h, q = 11 drat-trim ~1 h)
python3 pruefe_zeuge.py zeugen/kontrolle_typ1_q7_r6.txt 7 6 --typ 1
```

Die CNF-Dateien (`cnf/`) werden nicht versioniert. Sie entstehen deterministisch neu; ihre SHA-256 stehen in den Rohausgaben.
