# Nichtlineare MDS-Vermutung für `q = 9`, letzter Fall: `(11, 9⁷, 5)_9`

21.12.2026 · Opus · Branch `claude/mds-q9-t7` · Code: [`scripts/fernziel/mds_q9_t7/`](../../scripts/fernziel/mds_q9_t7/) (mit `SHA256SUMS`, `output.txt`). Fortsetzung von [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) (Nr. 324/325, `t = 5, 6`, dort §5 Machbarkeit) und [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) (Nr. 317, `t = 4`). Literaturstand: Nachtrag 135 (Literaturwache zu Nr. 324/325, auf Branch `claude/literaturwache-324-325`, noch nicht in `main`).

## Ergebnis in Kürze

| Frage | Ergebnis | Belegart |
|---|---|---|
| `(11, 9⁷, 5)_9`, also `OA(9⁷; 7, 11, 9)` mit Index 1 | **existiert nicht** | B-r beantragt (stützt sich auf die Daten von Egan–Wanless, s. §5) |

Klassenzahlen der Kette `(6, 9², 5) → (7, 9³, 5) → … → (11, 9⁷, 5)`:

| Stufe | Code | Klassen | davon linear | lineare Klassen insgesamt (Probe) |
|---|---|---|---|---|
| 2 | `(6, 9², 5)_9` = 4-MOLS(9) | 96 (74 nicht maximal + 22 maximal, EW) | – | – |
| 3 | `(7, 9³, 5)_9` | 6 | 3 | 3, alle in der Kette |
| 4 | `(8, 9⁴, 5)_9` | 6 | 5 | 5, alle in der Kette |
| 5 | `(9, 9⁵, 5)_9` | 3 | 2 | 2, alle in der Kette |
| 6 | `(10, 9⁶, 5)_9` | 1 | 1 | 1 |
| 7 | `(11, 9⁷, 5)_9` | **0** | – | – |

Die einzige Klasse `(10, 9⁶, 5)_9` ist linear (`|Aut| = 6 122 200 320`, der Dualcode des Normkurven-Codes `[10, 4, 7]_9`). Kein Wort hat mit allen ihren Codewörtern höchstens 6 Übereinstimmungen (`cand2` und unabhängig die Breitensuche: 0). Also gibt es keine Fortsetzung zur Länge 11.

Folgerungen (unmittelbar, B, falls alles hält):
- `CAN(7, 11, 9) ≥ 9⁷ + 1 = 4 782 970`.
- Zusammen mit `t = 2` (MOLS), `t = 3` (Bush), `t = 4` (Nr. 317), `t = 5, 6` (Nr. 324/325) und `t = 8` (Bespalov 2022) ist die **nichtlineare MDS-Vermutung für `q = 9` entschieden**: Es gibt keinen MDS-Code der Länge `q + 2 = 11` über einem Alphabet der Größe 9 mit `2 ≤ t ≤ 8`. Längere Codes punktiert man auf Länge 11; für `t ≥ 9` gilt Bush.
- Dabei gelten die Vorbehalte aus Nachtrag 134/135 für `t = 4, 5, 6` weiter (Gegenlese, Steinke 2000).

Nebenbefunde: **nichtlineare** MDS-Codes `(7, 9³, 5)_9` (3 von 6 Klassen), `(8, 9⁴, 5)_9` (1 von 6) und `(9, 9⁵, 5)_9` (1 von 3, `|Aut| = 7 558 272`). Alle stammen aus Hall- bzw. dual-Hall-Spezies und einer Spaltenstreichung eines maximalen 5-MOLS(9) (EW). Ob sie additiv und bekannt sind, ist nicht geprüft (C). Keine der 22 maximalen 4-MOLS(9) setzt sich fort.

Rechenzeit: 
- Stufe 2 → 3 (96 Spezies, mit Wurzel-Symmetrie, 4 Prozesse): **4083 s Wanduhr**, 12 130 s CPU, 1,32·10⁸ DLX-Knoten. Die längste Spezies, `desarg:0:81-82-83/-6` mit `|Aut| = 31 104`, brauchte allein 4083 s und bestimmte die Wanduhr.
- Stufen 3 → 7: zusammen etwa 2,5 min. Kontrollen: etwa 10 min.
- Ganzer Auftrag mit Erkundung, Messungen und einem abgebrochenen Lauf ohne Symmetrie (11 Spezies, etwa 40 min auf 4 Kernen): etwa 2 h 20 min Wanduhr, rund 7 CPU-Stunden.


Keine Meldung nach außen. Neuheit nicht geprüft (C); nach Nachtrag 135 ist für beliebige (nichtlineare) Codes keine Fundstelle bekannt.

## 1. Methode

Dieselbe Schichtkette wie bei `t = 4, 5, 6` (ausführlich in [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1 und [`MDS_Q9_REST_OPUS.md`](MDS_Q9_REST_OPUS.md) §1):
- Ein `(k+1, 9^t, k−t+2)_9`-Code `C` zerfällt nach dem Symbol in der letzten Spalte in 9 Schichten; jede ist ein `(k, 9^{t−1}, k−t+2)_9`-Code. Eine Schicht `X` wird festgehalten (Klassenvertreter der Vorstufe).
- Schichtschritt:
  1. Kandidaten: Wörter mit höchstens `t−1` Übereinstimmungen mit jedem Wort von `X`;
  2. Vereinigung `U` der übrigen 8 Schichten: exakte Überdeckung aller `t`-Muster, die `X` nicht trifft;
  3. Zerlegung von `U` in 8 Schichten (Färbung).
- Klassen per kanonischer Form (Traces) des Codegraphen, Äquivalenz = Spaltenpermutation und Symbolpermutation je Spalte.
- Stufe 2 sind die **96 Spezies von 4-MOLS(9)** = `(6, 9², 5)_9`-Codes: alle Spaltenstreichungen der 56 Spezies von 5-MOLS(9) (20 aus den vier Ebenen, 36 maximale nach EW) ergeben 74 nicht maximale, dazu die 22 maximalen aus `maxMOLS9.4.txt` (EW). Die 27 einbettbaren (Ebenen) sind darunter. `96 = 74 + 22` stimmt mit EW Tab. 6 überein (`species4.py`).

## 2. Beschleunigung

Gemessen auf derselben Maschine (4 Threads), Stufe 2 → 3, Spezies `desarg:0:81-82-83/-0`:

| Maßnahme | Wirkung |
|---|---|
| `cand2.c`: Kandidaten über Projektionstabellen (zu jeder `(t−1)`-Menge `S` das eindeutige Codewort `c_S`; verboten wird `c_S[j]`) | gleiche Kandidaten wie `cand.c`; für große Stufen (bis 531 441 Wörter) ohne Zähler je Wort |
| `dlx2.c`: DLX liest Schicht und Kandidaten direkt (Spalten im C-Programm) | spart die Python-Spaltenaufbereitung (bei `t = 6` 40 Mio. Einträge) |
| DLX-Spaltenwahl über Größen-Buckets (wie in §5 des Vorberichts vorgeschlagen) | **kein Gewinn**: 10–12 000 Knoten/s mit und ohne. Die Kosten stecken in `cover`/`uncover` (≈ 20 Spalten × 28 Zeilen je Wahl), nicht in der Spaltensuche. Verworfen; ebenso Zähler je Größe (`dlx3.c` behält sie, weil sie Sackgassen sofort erkennen). |
| Kombinierte Überdeckung (Kandidat × Schicht als Zeile, Farbsymmetrie gebrochen, `joint.py`) | langsamer; verworfen |
| Vorfilter (Zeile streichen, wenn sie mit allen Zeilen einer Spalte kollidiert) | streicht an der Wurzel nichts |
| `color2.c`: Färbung über Gruppen gleicher `(t−1)`-Projektion (je Gruppe genau 8 Wörter, müssen bunt sein), Einheitspropagation | gleiche Zerlegungen wie `color.c`; skaliert auf 472 392 Wörter |
| **Wurzel-Symmetrie unter `Aut(X)`** (`sym.py`, `dlx3.c`) | **Faktor 3–8** weniger Knoten, s. u. |
| **Parallelisierung über die 96 Spezies** (4 Prozesse, teuerste zuerst nach Knuth-Schätzung) | Faktor ≈ 4 in der Wanduhr |

Wurzel-Symmetrie: `G = Aut(X)` (nauty-Erzeuger) wirkt auf Kandidaten und Muster. Jede Lösung `U` enthält genau eine Zeile `r` durch die Wurzelspalte `c₀`; für `g ∈ Stab_G(c₀)` ist `gU` wieder Lösung und gibt einen äquivalenten Code. Es genügt also je Bahn von `Stab_G(c₀)` auf den Zeilen durch `c₀` ein Vertreter; die markierte Zahl `L_X` ist die mit der Bahnlänge gewichtete Summe. Die Bahnen von `Stab_G(c₀)` auf Zeilen durch `c₀` werden als Bahnen von `G` auf den Einträgen (Zeile, `t`-Menge) bestimmt; `c₀` ist eine Spalte mit möglichst wenigen solchen Bahnen. Gegenprobe: für 11 Spezies, die auch ohne Symmetrie vollständig gerechnet wurden, stimmen `L_X` und Klassen überein (`compare_sym.py`), bei 3- bis 8-mal weniger Knoten.

Kontrolle der beschleunigten Programme (`chain7.py` gegen die Ketten aus `mds_q9_rest`, `compare_old.py`): `t = 5` (`m = 2`) und `t = 6` (`m = 3`) bei `q = 7, 8, 9`, alle Stufen: **gleiche Klassen (Traces-Hash) und gleiche `L_X`**, 6 × BESTANDEN. Die volle `t = 6`-Kette mit 56 Spezies braucht jetzt ≈ 30 s statt Minuten.

## 3. Ergebnisse je Stufe

Je Klasse aus `class_table7.py` (`|Aut|` per Traces, linear per Vergleich mit `lin7.json`); Herkunft auf Stufe 3: alle Spezies, aus denen die Klasse entsteht, sonst die Vorgängerklasse der Schicht.

**Stufe 2 → 3.** Kandidaten je Spezies: 17 010–23 328 bei 648 benötigten (Summe 1 770 378). 8 der 96 Spezies haben Vereinigungen; markierte Zahlen `L_X` (mit Bahngewichten):

| Spezies | `|Aut(X)|` | `L_X` |
|---|---|---|
| `desarg:0:81-82-83/-0` | 5 184 | 28 |
| `desarg:0:81-82-83/-6` | 31 104 | 36 |
| `hall:90:81-82-84/-1` | 3 888 | 3 |
| `dualhall:81:0-1-2/-0` | 432 | 15 |
| `dualhall:81:0-1-2/-6` | 2 592 | 9 |
| `dualhall:81:0-1-3/-1` | 576 | 8 |
| `dualhall:81:0-1-3/-6` | 432 | 2 |
| `EWmax5:6/-2` | 5 832 | 6 |

Die übrigen 88 Spezies (darunter alle 22 maximalen 4-MOLS(9)) haben keine Vereinigung.

**`(7, 9³, 5)_9`: 6 Klassen.**

| Klasse | `|Aut|` | linear | Herkunft | Kandidaten für Stufe 4 |
|---|---|---|---|---|
| `t3c4c2c6cb2c2` | 244 944 | ja | desarg/−6 | 46 656 |
| `t3c236078658c` | 69 984 | ja | desarg/−0, desarg/−6 | 29 160 |
| `t3c06a1b1c960` | 11 664 | ja | desarg/−0, desarg/−6 | 34 992 |
| `t3c0f6fbdb114` | 34 992 | nein | hall:90:81-82-84/−1, EWmax5:6/−2 | 0 |
| `t3c3ff6542536` | 2 592 | nein | dualhall:81:0-1-2/−0, /−6 | 13 608 |
| `t3cb24fb89843` | 1 944 | nein | dualhall:81:0-1-2/−0, dualhall:81:0-1-3/−1, /−6 | 6 480 (87 480 Muster ohne Kandidat) |

**`(8, 9⁴, 5)_9`: 6 Klassen.**

| Klasse | `|Aut|` | linear | Vorgänger | Kandidaten für Stufe 5 |
|---|---|---|---|---|
| `t4ce68ea12511` | 17 635 968 | ja | `t3c4c2c6cb2c2` | 0 |
| `t4cf1c48b3667` | 1 679 616 | ja | `t3c236078658c` | 104 976 |
| `t4c0cc8a0c61c` | 419 904 | ja | `t3c06a1b1c960` | 52 488 |
| `t4cc28013f45b` | 419 904 | ja | `t3c06a1b1c960` | 0 |
| `t4c67d405aab9` | 314 928 | ja | `t3c236078658c` | 0 |
| `t4cee4ce6bf15` | 93 312 | nein | `t3c3ff6542536` | 52 488 |

**`(9, 9⁵, 5)_9`: 3 Klassen.**

| Klasse | `|Aut|` | linear | Vorgänger | Kandidaten für Stufe 6 |
|---|---|---|---|---|
| `t5cce80e9a6f3` | 68 024 448 | ja | `t4cf1c48b3667` | 472 392 (genau benötigt) |
| `t5c78bca9ec02` | 34 012 224 | ja | `t4c0cc8a0c61c` | 0 |
| `t5c94850ae1a9` | 7 558 272 | nein | `t4cee4ce6bf15` | 0 |

**`(10, 9⁶, 5)_9`: 1 Klasse** `t6c1d2b903cac`, `|Aut| = 6 122 200 320`, linear, Vorgänger `t5cce80e9a6f3`; **0 Kandidaten**. **`(11, 9⁷, 5)_9`: keine Klasse.**

## 4. Kontrollen

Alle Kontrollen sind in `output.txt` protokolliert.
- **Beschleunigte Programme gegen die alten** (`compare_old.py`): `t = 5, 6` bei `q = 7, 8, 9` liefern auf jeder Stufe gleiche Klassen und gleiche `L_X`, 6 × BESTANDEN. Darin stecken die Positivkontrollen gegen KKÖ/KÖ bei `q = 7, 8` aus dem Vorbericht.
- **Spezieszahl gegen EW:** 96 = 74 nicht maximale + 22 maximale; davon 27 einbettbar (`species4.py`). `species4.json` wurde dabei neu erzeugt und ist byte-gleich mit dem Vorlauf.
- **Symmetriereduktion gegen die volle Suche** (`compare_sym.py`): 11 Spezies wurden ohne Symmetrie vollständig gerechnet, darunter 3 mit Vereinigungen. Markierte Zahl und Klassen sind gleich, BESTANDEN.
- **Bahnformel je Stufe** (`analyze_chain.py`): `L_X = Σ_C m_C(X)·|Aut(X)|/|Aut(C)|` hält für alle Vertreter auf allen Stufen 2→3 bis 6→7, gesamt BESTANDEN. Auf Stufe 2 → 3 prüft das zugleich die gewichteten Zahlen der Symmetriereduktion.
- **Zweitprogramm** (`indep_final.py`, `indep_dead.py`, vektorisierte Breitensuche ohne `cand2`):
  - Kandidatenzahlen aller 96 Spezies sind gleich (Summe 1 770 378).
  - Alle Klassen der Stufen 3–5 sind gleich, sowohl die mit Fortsetzung als auch die Sackgassen.
  - Positivprobe: `t5cce80e9a6f3` hat 472 392 Kandidaten, so wie von `cand2` gefunden.
  - **Endschritt:** `t6c1d2b903cac` hat 0 Wörter mit ≤ 6 Übereinstimmungen (264 s).
- **Vollständigkeitsprobe gegen die linearen Klassen** (`lin7.py`, `lincheck7.py`):
  - Lineare Klassen: `[7,3,5]_9`: 3, `[8,4,5]_9`: 5 (über Bögen), `[9,5,5]_9`: 2, `[10,6,5]_9`: 1 (als Dualcodes der Bögen in `PG(3, 9)`).
  - Alle liegen in der Kette, BESTANDEN.
  - Die Bögen wurden vorher nach Koordinatenpermutation und Frobenius reduziert. Das ist verlustfrei, weil äquivalente Bögen äquivalente Codes und Dualcodes geben.
- **Zerlegungen** (`color2.c` gegen `color.c`): gleiche Partitionen auf Proben; in den Kontrollketten gleiche `L_X`.
- **Verifier:** `sha256sum -c verifiers/SHA256SUMS` OK (3/3), `git diff origin/main -- verifiers/` leer. Es wurde kein Code gefunden, ein Verifier-Lauf ist nicht nötig.

## 5. Abhängigkeiten und Belege

- **Egan–Wanless 2016** (Math. Comp. 85; arXiv:1406.3681, Tab. 6): 96 Spezies von 4-MOLS(9), davon 22 maximal; 56 Spezies von 5-MOLS(9), davon 36 maximal. Daten `maxMOLS9.4.txt` und `maxMOLS9.5.txt` (Monash, abgerufen am 21.12.2026, SHA-256 in `output.txt`), dieselben Dateien wie in `mds_q9_rest`. **Die Vollständigkeit von Stufe 2 hängt an der Vollständigkeit dieser beiden Listen** (die nicht maximalen 4-MOLS entstehen aus 5-MOLS, auch aus maximalen 5-MOLS). Unsere Zahlen 74 + 22 = 96 und 20 + 36 = 56 stimmen mit EW überein.
- **Lam–Kolesova–Thiel 1991** (vier Ebenen der Ordnung 9): für die einbettbaren 5-MOLS-Spezies; durch EW (56) gedeckt.
- **Bruck 1963** wird für `t = 7` nicht gebraucht (Defizienz 4).
- **Werkzeuge:** nauty/Traces 2.8.8 (kanonische Formen, Gruppenordnungen, Automorphismen-Erzeuger für die Symmetrie); abgestützt durch Bahnformel, Symmetrie-Gegenprobe und die linearen Klassen. Eigene Programme `cand2.c`, `dlx2.c`, `dlx3.c`, `color2.c` gegen `cand.c`, `dlx.c`, `color.c` und gegen die alten Ketten geprüft; Endschritt unabhängig über `indep_final.py`.

## 6. Laufzeiten und Hardware

- Hardware: Intel Xeon @ 2.10 GHz, 4 Threads, 15 GB, Cloud-Container; nauty/Traces 2.8.8.
- Knotenrate der DLX: 10 000–13 000 Knoten/s je Kern auf Stufe 2 → 3.
- Knuth-Schätzung (1000 Pfade, `estimate.py`) für die volle Suche ohne Symmetrie: 3,6·10⁸ Knoten. Gemessen lag die volle Suche 1,4- bis 2,3-mal darüber. Das entspricht 4 bis 6 h Wanduhr auf 4 Kernen, mehr als das Budget.
- Mit Symmetrie: 1,32·10⁸ Knoten, 12 130 s CPU, 4083 s Wanduhr. Der Lauf endete mit desarg/−6: 8 Wurzelvertreter, zusammen 3,98·10⁷ Knoten, sequentiell in einem Prozess (Vertreter 15 allein 6,2·10⁶ Knoten, 637 s).
- Stufen 3 → 7 zusammen etwa 2,5 min, der größte Einzelschritt dauerte 103 s (472 392 Kandidaten, 39,7 Mio. Spalten). Analyse: Bahnformel 200 s, Breitensuche 277 s.
- Ganzer Auftrag etwa 2 h 20 min Wanduhr, rund 7 CPU-Stunden. Darin enthalten ist ein abgebrochener Lauf ohne Symmetrie; seine 11 Spezies dienen als Gegenprobe.

## 7. Offene Punkte

- Gegenlese durch ein anderes Modell mit eigener Kette, insbesondere der Stufe 2 → 3 (dort steckt fast die ganze Rechnung und die Symmetrie).
- Literaturwache für `t = 7` (Klassifikationen von `OA(9³; 3, 7, 9)` mit Index 1, „Kreisgeometrien höheren Rangs“).
- Die nichtlinearen Klassen der Zwischenstufen sind Neuheitskandidaten wie bei `t = 6` (Nachtrag 135, Punkt 4); Additivität ungeprüft.

## HANDOVER

```
branch: claude/mds-q9-t7
commit: siehe PR
target: (11, 9^7, 5)_9 = OA(9^7; 7, 11, 9) Index 1
ergebnis: existiert nicht (B-r, auf EW-Daten); CAN(7,11,9) >= 4782970; damit q = 9 vollständig (mit Nr. 317, 324, 325)
kette: 96 -> 6 -> 6 -> 3 -> 1 -> 0 Klassen; linear 3/5/2/1, alle linearen Klassen in der Kette
live_record: keiner
run_log (letzte 3, unverändert): LIT-320-321 | MDS-GEGENLESE-320-322 | MDS-Q9-REST
gate_status: verifiers SHA 3/3 OK, diff leer; kein Code gefunden
files: neu docs/fernziel/MDS_Q9_T7_OPUS.md, scripts/fernziel/mds_q9_t7/ / geaendert keine / geschuetzte Pfade: leer
deviations: Bucket-Spaltenwahl brachte nichts (gemessen), ersetzt durch Wurzel-Symmetrie; ein Lauf ohne Symmetrie
  nach 11 Spezies abgebrochen; output.txt aus Einzelprotokollen zusammengesetzt (kein durchgehender run_all.sh-Lauf);
  Budget ca. 2 h 20 min Wanduhr / 7 CPU-h; THEOREMS/RUN_LOG/STATUS nicht geändert (Auftrag)
unverified: Vollständigkeit der EW-Listen maxMOLS9.4/9.5 (B extern); Traces korrekt (durch Bahnformel gestützt);
  Neuheit und Additivität der nichtlinearen Zwischenklassen (C)
repro: cd scripts/fernziel/mds_q9_t7 && ./run_all.sh > output.txt 2>&1; sha256sum -c SHA256SUMS
decision_question: Gegenlese der Stufe 2 -> 3 durch ein anderes Modell (eigene Kette, ohne Symmetrie oder mit
  eigener), Vorhersage 96 -> 6 Klassen, L_X-Summe 107; danach Eintrag Nr. für t = 7 und Literaturwache
```
