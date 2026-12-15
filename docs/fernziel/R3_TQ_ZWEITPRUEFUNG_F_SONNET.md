# Zweitprüfung F1, F3, F4-A (andere Modellfamilie, eigener Code)

Datum 15.12.2026. Prüfer: Claude (Anthropic) in Claude Code; Dateiname nach Auftrag. Eigener Code, keine Zeile aus den ChatGPT-Skripten übernommen. Skripte, Logs, Hashes: [`scripts/fernziel/zweitpruefung_f/`](../../scripts/fernziel/zweitpruefung_f/). Hardware: Intel Xeon @ 2,30 GHz, 4 Threads. Werkzeuge: gcc, Python 3 (nur Standardbibliothek), Kissat 4.0.5 (`arminbiere/kissat` @ `33c079a7`), drat-trim (`marijnheule/drat-trim` @ `2e3b2dc0`).

## Ergebnis

| Fall | Ergebnis | übereinstimmend | Zertifikat | Laufzeit |
|---|---|---|---|---|
| F1 | `k = 3`: kein Paar für `2 ≤ q ≤ 100 000`. `k = 4…8`: genau `(30,13)`; `(3,2)`, `(114,35)`; `(6,3)`, `(2280,822)`; `(140,42)`, `(7196,2100)`; `(3,2)`, `(9,5)`, `(15,5)` | ja, alle 10 Paare und alle `D₀` gleich | entfällt (Arithmetik); drei Verfahren | 29–51 s je `k` (6 Prozesse parallel) |
| F3, `q = 3` | `H′_min = 6`: SAT bei `H′ ≤ 6`, UNSAT bei `H′ ≤ 5` | ja | DRAT, drat-trim `VERIFIED` | < 0,1 s lösen, 0,06 s prüfen |
| F3, `q = 4` | `H′_min = 24`: SAT bei `H′ ≤ 24`, UNSAT bei `H′ ≤ 23` | ja | DRAT (38 MB), `VERIFIED` | 9,0 s lösen, 12,7 s prüfen |
| F4-A, `N = 33` | Klasse nichtleer; W1, W2, alle sechs ca-tools-Projektionen und ein eigener Zeuge haben das W2-Profil | ja | Zeugen direkt nachgezählt | < 1 s |
| F4-A, `N = 34` | UNSAT | ja | DRAT, `VERIFIED`; ohne jede Symmetriebrechung ebenfalls `VERIFIED` | 5,3 s / 26,9 s; ohne Symmetrie 19,8 s / 37,8 s |
| F4-A, `N = 35` | UNSAT | ja | DRAT, `VERIFIED`; ohne Symmetriebrechung ebenfalls | 4,6 s / 26,2 s; ohne Symmetrie 23,5 s / 43,3 s |
| F4-A, `N = 27…32` (Gate, zusätzlich) | UNSAT | ja (Quelle: Inzidenzbeweis) | DRAT, je `VERIFIED` | je 5–7 s / 25–29 s |

Keine Abweichung. Kein DRAT-Lauf kam in die Nähe der 30-Minuten-Grenze. Gesamtrechenzeit unter 15 Minuten.

## F1

**Definition (aus der Quelle übernommen).** Fable §3 F1, hergeleitet in der Gegenlese §4.1. Mit `J = (q+1)(q+2)/2` und `D₀ = Jm − k(m−1)` werden alle `m` gesucht mit:
- (W1) `m ≥ 2` und `k(m−1) > q−1`;
- (W2) `2m ≤ q+1` für `k ≥ 4` (C2), `2m ≤ q−1` für `k = 3` (D.4);
- (W3) `k(m−1)(Jm − q²) ≥ (q−1)Jm` (das ist `n₀ ≥ 0`);
- (W4) `D₀ | k·q^q`.

**Umsetzung.** [`f1_scan.c`](../../scripts/fernziel/zweitpruefung_f/f1_scan.c) läuft über jedes `m` des Fensters. ChatGPT zählt dagegen die Teiler von `k·q^q` auf und rekonstruiert `m` aus der Kongruenz. (W3) wird mit 128-Bit-Ganzzahlen geprüft. Für (W4) streicht das Programm aus `D₀` alle Primteiler von `q`, den Rest `r` prüft es auf `r | k`. Das ist für `q ≥ 64` exakt: `v_p(D₀) ≤ 63 < q ≤ q·v_p(q)`. Für `q < 64` rechnet es exakt `k·q^q mod D₀` per Modularpotenz. Für `q < 2000` laufen beide Tests nebeneinander, mit 0 Abweichungen. Dritte Rechnung: [`f1_crosscheck.py`](../../scripts/fernziel/zweitpruefung_f/f1_crosscheck.py) prüft für `q ≤ 400` mit Python-Großzahlen (`k*q**q % D₀`) und liefert dieselben Listen.

**Zahlen.** Vor der Teilbarkeit enthält das Fenster bei `k = 3` 833 066 693 Paare, bei `k = 8` 1 874 812 547. Die zehn Fensterwerte für `k = 3`, `q ≤ 25` (`(17,8)` bis `(25,12)`) und ihre Reste stimmen mit Fable §1.4 und der Python-Ausgabe der Gegenlese überein.

**Mehrdeutige Stellen.**
1. *Deckel bei `k = 3`.* Fable §3 nimmt `m ≤ (q−1)/2` aus D.4. Die Gegenlese bestätigt das (B). Ein Sensitivitätslauf mit dem schwächeren Deckel `2m ≤ q+1` ergibt für `k = 3` ebenfalls 0 Paare bis `10⁵` ([Log](../../scripts/fernziel/zweitpruefung_f/logs/f1_k3_relaxedcap.raw.txt)). Der Befund hängt also nicht an D.4.
2. *`n₀ ≥ 0` oder `n₀ > 0`.* Die Quelle verlangt `≥`. Alle zehn Kandidaten haben `n₀/N > 0` strikt. Die Wahl ändert nichts.
3. *Bereich von `q`.* Die Quelle meint alle ganzen `q`, nicht nur Primzahlpotenzen. Ich habe genauso gerechnet.
4. *Wortlaut Fable Z. 170.* „Bleibt die Liste leer …, so ist `𝔓₃` erledigt“ gilt nur bis `q = 10⁵`, wie die Gegenlese korrigiert. Meine Rechnung sagt ebenfalls nichts über `q > 10⁵`.
5. *Nicht nachgeprüft:* dass (W1)–(W4) notwendig sind (Satz P, C2, D.4, Bilanz). Das ist Beweisarbeit mit Belegart B aus der Gegenlese. Geprüft habe ich nur die Rechnung.

## F3

**Definition (Fable ROBUST §2.1, Lemma G.1–2; F3 §0).** Gesucht ist eine nichtleere Familie `𝓛` achsenparalleler Geraden in `Λ = [q]^{q+1}` mit:
- Q1: Jeder Punkt liegt auf 0 oder 2 Geraden.
- Q2: Zwei verschiedene parallele Geraden unterscheiden sich in mindestens 2 ihrer `q` festen Koordinaten.

`H′ = |𝓛_b|`.

**Umsetzung** ([`f3_gen.py`](../../scripts/fernziel/zweitpruefung_f/f3_gen.py)). Je Gerade eine Variable, 108 bzw. 1 280. Die Klauselform ist bewusst eine andere als bei ChatGPT:
- Q1 als „gerade Anzahl gewählter Geraden durch `p`“ (direkte Paritätsklauseln) plus „keine drei“. Zusammen ist das genau `{0, 2}`.
- Q2 als binäres Verbot jedes Paares paralleler Geraden mit Abstand 1. ChatGPT kodiert Gruppen mit höchstens einer Geraden.
- Obergrenze `|𝓛_0| ≤ cap` mit einem Sinz-Zähler, nur auf Richtung 0. Dadurch braucht die UNSAT-Aussage G.4 nicht: Jede Familie mit `H′ ≤ cap` erfüllt die Formel.
- Symmetriebrechung: nur die Einheitsklausel `x[0,(0,…,0)]`. Es gibt eine Gerade; per Koordinatenpermutation hat sie Richtung 0, per Symbolpermutation je Koordinate feste Werte 0. Das erzwingt auch die Nichtleere. ChatGPT fixiert zusätzlich die `q` Nachbargeraden.

Zeugen prüft [`f3_check.py`](../../scripts/fernziel/zweitpruefung_f/f3_check.py) ohne Solver: Punktgrade über ganz `Λ`, Q2 paarweise, `|𝓛_b|` je `b`.

**Befund.**
- `q = 3`: Der eigene Zeuge hat `H′ = 6` in allen vier Richtungen, Grade `{0: 45, 2: 36}`. Bei `cap = 5`: UNSAT mit DRAT.
- `q = 4`: Der eigene Zeuge hat `H′ = 24` in allen fünf Richtungen, Grade `{0: 784, 2: 240}`. Auch `cap = 63` liefert `H′ = 24`. Bei `cap = 23`: UNSAT mit DRAT.
- Die Gradverteilungen stimmen mit der Quelle überein. Die eigenen Zeugen sind andere Listen als die von ChatGPT; ob sie isomorph sind, habe ich nicht geprüft.
- Beide ChatGPT-Zeugen bestehen meinen Prüfer und sind, als Einheitsklauseln erzwungen, mit meiner CNF erfüllbar. Damit ist die Kodierung nicht zu streng.

**Mehrdeutige Stellen.**
1. *„nichtaffin“ im Titel.* Die SAT-Frage minimiert über alle Kerne, auch die affinen. Das ist dasselbe Minimum: Für `q = 3` gibt es keinen affinen Kern (Satz Aff verlangt gerades `q`), für `q = 4` hat er `H′ = 64 > 24`. Die Minimalzeugen sind nichtaffin, weil `|T_b| = qH′ = 18` bzw. `96` keine Potenz von `q` ist. Wie in der Quelle kodiere ich Nichtaffinität nicht.
2. *Dimension.* Der Kern lebt in `[q]^{q+1}` (eine Richtung `i` herausgenommen), nicht in `[q]^{q+2}`. Fable §2.1 und ChatGPT stimmen darin überein.
3. *Gleichheit der Richtungszahlen.* G.4 ist in der Kodierung nicht benutzt. Bei allen Zeugen beobachtet ist sie trotzdem.

## F4-A

**Definition (Fable KERN_BELEGUNG §3).** Gesucht ist `S ⊂ [3]^5` mit:
- (L) Jede Gerade enthält höchstens einen Punkt.
- (F) Jede 2-Fläche enthält mindestens einen Punkt.
- (Z) Zellregel: Für zwei Punkte `p, p′` einer Fläche, jede ihrer zwei Zellen `x` und jede dritte Richtung `c` ist die `c`-Gerade durch `x` leer.
- `|S| = N`.

**Umsetzung** ([`f4a_gen.py`](../../scripts/fernziel/zweitpruefung_f/f4a_gen.py)). 243 Punktvariablen.
- (L): Paarverbote je Gerade.
- (F): eine positive 9er-Klausel je Fläche.
- (Z) wörtlich: für jede Fläche, jedes Punktpaar mit verschiedenen Flächenkoordinaten, beide Zellen `x`, jedes `c ∉ {i,j}` und jedes `y` auf der `c`-Geraden durch `x` (auch `y = x`) die Klausel `(¬p ∨ ¬p′ ∨ ¬y)`. Das sind 29 160 Dreierklauseln. Davon sind 19 440 mit `y ≠ x`, genau die Zahl der Dreierklauseln bei ChatGPT. Die übrigen 9 720 folgen schon aus (L).
- `|S| = N` mit zwei Sinz-Zählern (`≤ N` auf `s`, `≤ 243−N` auf `¬s`).
- Symmetriebrechung: nur `00000 ∈ S`. Per Symbolpermutation je Koordinate lässt sich jeder Punkt auf `00000` bringen. Zusätzlich liefen `N = 34, 35` ganz ohne Symmetriebrechung, beide UNSAT mit DRAT. Die UNSAT-Aussage hängt also an keinem Symmetrieargument, auch nicht am Würfelbahnen-Argument der Quelle.

[`f4a_check.py`](../../scripts/fernziel/zweitpruefung_f/f4a_check.py) zählt (L), (F) und (Z) wörtlich nach. Außerdem bestimmt es:
- Flächengrößen, `H′` je Orientierung und die Typen leerer Punkte;
- die 3-Würfel; Kreuzwürfel mit `τ`, `o` und Größe;
- für jedes `i` den Kern in `[3]^4`, mit Q1 und Q2. Eine `b`-Gerade gehört zum Kern, wenn die `{i,b}`-Fläche darüber mindestens 2 Punkte hat.

**Befund `N = 33`.** Geprüft sind fünf Quellen:
- W1 und W2 aus der Gegenlese N0 §4.1;
- alle sechs Spaltenstreichungen von ca-tools `CA_33_3_6_3.txt` @ `0030f9bd`. Die Datei ist frisch geholt, ihr Git-Blob-Hash `5f5e497a…` ist der aus der Quelle, und sie stimmt mit der Abschrift in F4-A wörtlich überein;
- der eigene Kissat-Zeuge.

Alle bestehen (L), (F) und (Z) und haben genau das W2-Profil:

| Größe | Wert |
|---|---|
| Flächengrößen | `{1: 210, 2: 60}` |
| `H′` | 6 je Orientierung |
| `(n₀, n₁, n₂)` | `(0, 90, 120)` |
| 3-Würfel | 30 mit 3 Punkten, 60 mit 4 Punkten |
| Kreuzwürfel | 60, alle mit `τ = 0`, `o = 2` |
| Kerne | alle fünf mit `H′ = 6`, Grade `{0: 45, 2: 36}`, Q1 und Q2 erfüllt |

W1 ist identisch mit der Streichung von Spalte 0. Keine Projektion hat doppelte Zeilen.

**Befund `N = 34, 35` und Gate.** Beide UNSAT mit verifiziertem DRAT, mit und ohne Symmetriebrechung. `N = 27…32` sind ebenfalls UNSAT mit DRAT. Das bestätigt rechnerisch den Inzidenzbeweis der Quelle. Für `N < 27` ist (F) trivial verletzt.

**Mehrdeutige Stellen.**
1. *„je zwei Punkte einer Fläche“.* Paare auf einer gemeinsamen Geraden haben keine zwei Zellen. Ich lasse sie aus; sie sind durch (L) ohnehin verboten.
2. *„die `c`-Gerade durch `x` ist leer“.* Ich schließe `x` selbst ein. Das ist durch (L) impliziert und ändert nichts.
3. *Fable-Frage (b).* Sie nennt ein `CA(33; 3, 5, 3)` aus ca-tools „nach Entfernen doppelter Zeilen“. Am Stand `0030f9bd` gibt es nur `CA(33; 3, 6, 3)`. Wie ChatGPT habe ich alle sechs Projektionen geprüft. Welche Datei Fable meinte, bleibt offen.
4. *„Mitglieder mit `n₀ > 0` bei `N = 34, 35`“ (Fable) gegenüber „UNSAT“ (Register).* Gerechnet ist das stärkere Modell ohne `n₀`-Bedingung. Es ist leer, also gibt es erst recht keine Mitglieder mit `n₀ > 0`.
5. *Bezug zur Klasse unter (R).* Das F4-A-Modell enthält nur (L), (F) und (Z). Dass jedes Mitglied der robusten Klasse diese drei Regeln erfüllt, ist Fables Argument und hier nicht nachgeprüft. `m ≤ 2`, Typ `≤ 2` und D^rob habe ich nur an den Zeugen geprüft, wie die Quelle.

## Kontrollen

Alle Kontrollen stehen in [`logs/controls.raw.txt`](../../scripts/fernziel/zweitpruefung_f/logs/controls.raw.txt).

| Kontrolle | erwartet | Ergebnis |
|---|---|---|
| ChatGPT-Zeugen F3 (`q = 3, 4`) als Einheitsklauseln in eigener CNF | SAT | SAT |
| W1, W2 als Einheitsklauseln in eigener F4-A-CNF (`N = 33`, ohne Symmetrie) | SAT | SAT |
| F3-Zeuge ohne eine Gerade | Q1 verletzt | verletzt |
| W1/W2 mit einem zusätzlichen Punkt | (L), (Z) verletzt | verletzt |
| W1/W2 ohne einen Punkt | Löcher | 10 Löcher |
| DRAT-Beweis auf die Hälfte gekürzt | `NOT VERIFIED` | `NOT VERIFIED` |
| `q = 3`-Beweis gegen die erfüllbare CNF `cap = 6` | `NOT VERIFIED` | `NOT VERIFIED` |
| CNF-Erzeugung zweimal | gleiche SHA-256 | gleich |

## Zertifikate

DRAT ist im ASCII-Format (`--no-binary`). Die Beweise sind 19–137 MB groß und liegen nicht im Repo. Ihre SHA-256 und die der CNFs stehen in [`SHA256SUMS_cnf_drat.txt`](../../scripts/fernziel/zweitpruefung_f/SHA256SUMS_cnf_drat.txt). Abgelegt ist nur der kleine Beweis `F3 q = 3` als [`data/f3_q3_cap5.drat.gz`](../../scripts/fernziel/zweitpruefung_f/data/f3_q3_cap5.drat.gz). Die CNF-Erzeugung ist deterministisch. Neu erzeugen und prüfen: [`run_all.sh`](../../scripts/fernziel/zweitpruefung_f/run_all.sh) mit `KISSAT`, `DRATTRIM`, `WORK`. Ein Wiederholungslauf von F3 `q = 4` gab einen byte-gleichen Beweis. Mit einer anderen Kissat-Version können sich die Beweis-Hashes ändern. Maßgeblich ist dann das `VERIFIED` von drat-trim.

| Fall | CNF SHA-256 (Anfang) | DRAT SHA-256 (Anfang) | Größe |
|---|---|---|---|
| F3 `q = 3`, `cap = 5` | `fb533727aa37` | `f1f64e0aaef1` | 35 KB |
| F3 `q = 4`, `cap = 23` | `3e0856889eaa` | `2ff0d6c51f3f` | 38 MB |
| F4-A `N = 34` | `a5a3a879b776` | `38d0426459b9` | 69 MB |
| F4-A `N = 35` | `fea6bc5b0c6f` | `321aad7a829c` | 27 MB |
| F4-A `N = 34`, ohne Symmetrie | `5ffee4134828` | `5a56e7ecd789` | 137 MB |
| F4-A `N = 35`, ohne Symmetrie | `01e4f7b5864e` | `14c0f7c62a73` | 119 MB |

## Einordnung

Vorschlag an die Abnahme: F1, F3 und F4-A auf B heben. Die Rechnung ist von einer zweiten Modellfamilie mit eigener Kodierung wiederholt. Die UNSAT-Aussagen von F3 und F4-A sind durch DRAT-Zertifikate mit drat-trim belegt. Offen bleiben die Punkte unter „nicht nachgeprüft“ (F1 Nr. 5, F4-A Nr. 5): Sie sind Beweisarbeit, keine Rechnung. THEOREMS.md ist nicht geändert.
