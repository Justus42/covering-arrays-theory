# Nichtlineare MDS-Vermutung für `q = 9`: die Fälle `t = 5, 6, 7` bei `k = 11`

21.12.2026 · Opus · Branch `claude/mds-q9-rest` · Code: [`scripts/fernziel/mds_q9_rest/`](../../scripts/fernziel/mds_q9_rest/) (mit `SHA256SUMS`, `output.txt`). Fortsetzung von [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) (Nr. 317, `t = 4`).

## Ergebnis in Kürze

| `t` | Frage | Ergebnis | Belegart |
|---|---|---|---|
| 5 | `(11, 9⁵, 7)_9` | **existiert nicht** | B-r |
| 6 | `(11, 9⁶, 6)_9` | **existiert nicht** | B-r (stützt sich auf die Daten von Egan–Wanless, s. §6) |
| 7 | `(11, 9⁷, 5)_9` | offen; Machbarkeitsschätzung in §5 | – |

Folgerungen (unmittelbar, B):
- `CAN(5, 11, 9) ≥ 59050` und `CAN(6, 11, 9) ≥ 531442`.
- Mit `t = 2` (MOLS), `t = 3` (Bush), `t = 4` (Nr. 317) und `t = 8` (Bespalov 2022) ist die nichtlineare MDS-Vermutung für `q = 9` damit **auf den einen Fall `(11, 9⁷, 5)_9` zurückgeführt**:
  - Längere Codes derselben Stärke punktiert man auf Länge 11.
  - Für `t ≥ 9` gilt Bush.
- Für die Länge 11 gilt das auch in Stärke 7: Ein `(12, 9⁷, 6)_9`-Code ließe sich auf einen `(11, 9⁷, 5)_9`-Code punktieren.

Nebenbefunde (B-r): Es gibt **nichtlineare** MDS-Codes `(8, 9³, 6)_9` (3 von 5 Klassen), `(9, 9⁴, 6)_9` (1 von 3) und `(10, 9⁵, 6)_9` (1 von 3). Der letzte hat die Länge `q + 1`. Ob er additiv ist und ob er bekannt ist, habe ich nicht geprüft (C).

Rechenzeit:
- Gesamtlauf `run_all.sh` mit allen Kontrollen und der Messung für `t = 7`: **1917 s (≈ 32 min)**.
- Insgesamt mit Erkundung, Fehlversuchen und abgebrochenen Läufen: etwa 2,5 CPU-Stunden.

Keine Meldung nach außen. Neuheit nicht geprüft (C).

## 1. Methode

Die Methode ist dieselbe wie bei Nr. 317, ausführlich in [`MDS_4_11_9_OPUS.md`](MDS_4_11_9_OPUS.md) §1. Kurz:

- Ein Code `(11, 9^t, 12−t)_9`, `(t−2)`-mal verkürzt, ergibt ein Netz mit `11 − (t−2) = 13 − t` Parallelklassen. Das sind `(11−t)`-MOLS(9) mit Defizienz `m = t − 3`.
- Die **Kette** startet bei allen Spezies dieser Netze (Stufe 2). Der **Schichtschritt** führt dann von Stufe `s−1` zu Stufe `s`, bis `s = t`. Jeder Schritt hat drei Teile:
  1. Kandidaten (`cand.c`): Wörter mit höchstens `s−1` Übereinstimmungen zu jedem Schichtwort.
  2. Vereinigung `U`: exakte Überdeckung der fehlenden `s`-Muster (`dlx.c`).
  3. Zerlegung von `U \ X` in 8 Schichten.
- Jede Stufe wird **vollständig klassifiziert**: Klassen über die kanonische Form, mit Gruppenordnung und Linearität.
- Ein Code der Länge 11 hätte eine Verkürzungskette durch die Klassenlisten. Leere Kandidatenmenge auf der letzten Stufe heißt also Nichtexistenz.

Neu gegenüber Nr. 317:

- **Netzspezies mit Defizienz `m`** (`nets.py`): Bahnen von `Aut(Π)` auf Paaren aus der Ferngeraden `ℓ∞` und einer `m`-Menge fehlender Richtungen, über die vier Ebenen. Doppelte werden über die kanonische Form entfernt.
- **Nicht einbettbare (maximale) Netze** stammen aus den Daten von Egan–Wanless (`ew_mols.py`, s. §6).
- **Schichtzerlegung per Färbung** (`color.c`) statt DLX:
  - Konfliktgraph: Zwei Wörter dürfen nicht in dieselbe Schicht, wenn sie in mindestens `s − 1` Koordinaten übereinstimmen.
  - Gezählt werden alle Zerlegungen in 8 gleich große Farbklassen, per DSATUR mit Symmetriebrechung.
  - Ab Stufe 4 war die DLX-Aufzählung der Teilschichten zu teuer.
  - Abgleich: Bei `t = 5` liefern DLX und Färbung bei `q = 7, 8, 9` dieselben Zerlegungen (`output.txt`).
- **Kanonische Form per Traces** statt nauty. nauty brauchte bei Codes mit 59 049 Wörtern über 12 Minuten, Traces Sekunden. Alle Ergebnisse von `t = 5` sind mit beiden identisch, einschließlich der Gruppenordnungen.
- **DLX:** Abbruch der Spaltensuche bei Spaltengröße 1. Ohne ihn war die erzwungene Überdeckung mit 6,6 Mio. Spalten quadratisch teuer.
- **Linearität** (`linear_arcs.py`, `linear_check.py`):
  - Alle linearen `[k, s, k−s+1]_9`-Codes werden bis auf Äquivalenz aufgezählt. Das sind `k`-Bögen in `PG(s−1, 9)`, die den Standardrahmen enthalten.
  - Ihre kanonischen Formen werden mit den Klassen verglichen.
  - Nebenbei ergibt sich eine Vollständigkeitsprobe: Jede lineare Klasse muss in der Kette vorkommen.

## 2. `t = 5`: kein `(11, 9⁵, 7)_9`-Code

Die Kette ist `(8, 9², 7) → (9, 9³, 7) → (10, 9⁴, 7) → (11, 9⁵, 7)`, also `m = 2`.

| Stufe | Klassen | linear | `|Aut|` |
|---|---|---|---|
| 2: 6-MOLS(9) | 15 (EW: 15, keine maximal) | 1 (desarguessch) | 62208 … 12 (15 Werte, `output.txt`) |
| 3: `(9, 9³, 7)_9` | **1** | ja: Kegelschnitt ohne einen Punkt (von 1 linearen Klasse; 42 Bögen) | 839 808 = 144·8·729 |
| 4: `(10, 9⁴, 7)_9` | **1** | ja: Normkurve in `PG(3, 9)` (1 lineare Klasse; 42 Bögen) | 75 582 720 = 1440·8·6561 |
| 5: `(11, 9⁵, 7)_9` | **0** | – | – |

Stufe 2 → 3:
- Kandidaten je Spezies: desarguessch 1296, die übrigen 0–1080 (benötigt 648).
- Die desarguessche Spezies hat 2 Überdeckungen mit je genau einer Zerlegung.
- Bei dual Hall `81:0-90` (1080 Kandidaten) bleiben 4608 Tripelmuster ohne Kandidat, also gibt es keine Überdeckung.
- Alle anderen Spezies haben weniger als 648 Kandidaten.

Stufe 3 → 4: genau 5832 Kandidaten, die Vereinigung ist erzwungen, genau eine Zerlegung.

Stufe 4 → 5: **0 Kandidaten**. Kein Wort aus `9¹⁰` stimmt mit jedem Wort des Normkurven-Codes in höchstens 4 Koordinaten überein; der Überdeckungsradius ist 5. Suchbaum 584 749 Knoten.

**Vollständigkeit der Stufe 2.** Die 15 Spezies stammen aus den vier Ebenen. Dafür gibt es zwei unabhängige Begründungen:
- Brucks Einbettungssatz (s. §6) zusammen mit Lam–Kolesova–Thiel 1991 (vier Ebenen);
- Egan–Wanless 2016, Tab. 5/6: 15 Spezies von 6-MOLS(9), keine maximal. Unsere 15 sind paarweise verschieden.

## 3. `t = 6`: kein `(11, 9⁶, 6)_9`-Code

Die Kette ist `(7, 9², 6) → (8, 9³, 6) → (9, 9⁴, 6) → (10, 9⁵, 6) → (11, 9⁶, 6)`, also `m = 3`.

**Stufe 2:** 56 Spezies von 5-MOLS(9).
- 20 sind einbettbar und stammen aus den Ebenen (Bahnen mit 3 fehlenden Richtungen).
- 36 sind maximal und stammen aus `maxMOLS9.5.txt` von Egan–Wanless.
- Alle 56 sind paarweise verschieden. Das ist genau die Zahl in EW Tab. 6 (56 = 20 nicht maximal + 36 maximal).

| Stufe | Klasse | `|Aut|` | linear | Schicht (letzte Spalte, Symbol 0) |
|---|---|---|---|---|
| 3: `(8, 9³, 6)_9` | t3c0 | 93 312 | ja | desarguessch |
| | t3c1 | 186 624 | ja | desarguessch |
| | t3c2 | 20 736 | **nein** | dual Hall `81:0-1-2` |
| | t3c3 | 15 552 | **nein** | dual Hall `81:0-1-3` |
| | t3c4 | 279 936 | **nein** | maximal, EWmax5:6 |
| 4: `(9, 9⁴, 6)_9` | t4c0 | 3 779 136 | ja | t3c0 |
| | t4c1 | 7 558 272 | ja | t3c1 |
| | t4c2 | 839 808 | **nein** | t3c2 |
| 5: `(10, 9⁵, 6)_9` | t5c0 | 340 122 240 | ja | t4c0 |
| | t5c1 | 680 244 480 | ja | t4c1 |
| | t5c2 | 75 582 720 | **nein** | t4c2 |
| 6: `(11, 9⁶, 6)_9` | – | – | – | **0 Klassen** |

Zahl der linearen Klassen insgesamt (Bögen mit Standardrahmen):
- `[8,3,6]_9`: 2 (315 Bögen);
- `[9,4,6]_9`: 2 (630 Bögen);
- `[10,5,6]_9`: 2 (630 Bögen). Die zweite Klasse neben der Normkurve dürfte Glynns 10-Bogen in `PG(4, 9)` sein (nicht geprüft).

Jede lineare Klasse kommt in der Kette vor.

Stufe 2 → 3:
- Kandidaten je Spezies: 4536–10584 (benötigt 648).
- Überdeckungen gibt es nur bei vier Spezies: desarguessch (9 markierte Codes), dual Hall `81:0-1-2` (9), dual Hall `81:0-1-3` (2) und **die maximale Spezies EWmax5:6 (3)**.
- Daraus entstehen 5 Klassen. Die Klasse aus EWmax5:6 hat als alle 72 Verkürzungen dieses maximale Netz und lässt sich nicht weiter erweitern (0 Kandidaten).

Stufe 3 → 4 und 4 → 5:
- jeweils erzwungene Vereinigungen (11 664 Kandidaten mit 2 Überdeckungen bzw. 52 488 erzwungen);
- je genau eine Zerlegung;
- 3 bzw. 3 Klassen.

Stufe 5 → 6: **0 Kandidaten** für alle drei `(10, 9⁵, 6)_9`-Klassen, darunter die nichtlineare. Suchbäume mit 1,96, 3,37 und 2,06 Mio. Knoten, zusammen 240 s.

## 4. Kontrollen

| Kontrolle | Ergebnis |
|---|---|
| Positivkontrolle `t = 5`-Kette (`m = 2`), `q = 8` | 1, 2, 1, 0 Klassen für `(7,8²,6)`, `(8,8³,6)`, `(9,8⁴,6)`, `(10,8⁵,6)`: wie KKÖ 2015 / KÖ 2016 Tab. 4. Alle linear (KKÖ: `d ≥ 5` linear). |
| Positivkontrolle `t = 6`-Kette (`m = 3`), `q = 8` | 1, 2, 1, 1, 0 für `(6,8²,5)` … `(10,8⁶,5)`: wie KKÖ/KÖ. Alle Netze sind einbettbar (EW: keine maximalen 4-MOLS(8)). |
| Positivkontrolle `q = 7` (`m = 2` und `m = 3`) | 1, 1, 1, 0 bzw. 1, 3, 1, 1, 0. Alle Klassen sind linear, und jede lineare Klasse kommt vor. Das passt zu KKÖ (über `F_7` alle MDS-Codes mit `t ≥ 3` linear). Klassenzahlen für `q = 7` hatte ich nicht zum Vergleich. |
| Bahnformel `L_X = Σ_C m_C(X)·|Aut(X)|/|Aut(C)|` | Bestanden auf jeder Stufe beider Ketten für `q = 7, 8, 9`. Die linke Seite kommt aus dlx/Färbung, die rechte aus Traces. |
| Zweitprogramm `indep_rest.py` (`t = 5`) | Eigene `GF(9)`-Arithmetik: (a) 15 geometrische Kandidatenzahlen gleich; (b) Kegelschnitt-ohne-Punkt und Normkurve neu gebaut, gleich den Klassen der Stufen 3/4; (c) 0 Wörter über Paritätsrelationen (531 441 geprüft), Gegenprobe 8·729 = 5832 auf Stufe 3; (d) eigene Exact-Cover-Suche (Algorithm X mit dicts): 2 Vereinigungen, 2 markierte Codes, und 4608 Muster ohne Kandidat bei dual Hall. |
| Zweitprogramm `indep_final.py` (`t = 5, 6`) | Vektorisierte Breitensuche mit Projektionstabellen statt Zählern: Endstufe 0 Wörter für alle Klassen; Positivprobe auf der Stufe davor (5832 bzw. 52 488). Kandidatenzahlen für alle 56 Spezies von `t = 6` gleich (geometrisch bzw. per Breitensuche). |
| Linearität mit Vollständigkeitsprobe | Bei `q = 9` kommt jede lineare Klasse in der Kette vor („nicht in der Kette: 0“) auf allen Stufen. |
| DLX gegen Färbung | Gleiche Zerlegungszahlen bei `t = 5`, `q = 7, 8, 9`. |
| Spezieszahlen gegen EW | 6-MOLS: 15; 5-MOLS: 20 + 36 = 56; 4-MOLS: 74 + 22 = 96. Alle wie EW Tab. 5/6. |
| Gates | `sha256sum -c verifiers/SHA256SUMS` 3/3; `git diff main -- verifiers/` leer. Kein Code gefunden, daher kein Array und kein Verifierlauf. |

## 5. `t = 7`: Machbarkeit

Die Kette ist `(6, 9², 5) → (7, 9³, 5) → … → (11, 9⁷, 5)`, also `m = 4`.
- Stufe 2 hat **96 Spezies** von 4-MOLS(9). Sie setzen sich zusammen aus den 22 maximalen (EW `maxMOLS9.4.txt`) und allen Spaltenstreichungen der 56 Spezies von 5-MOLS(9) (74 nicht maximale). 27 davon sind einbettbar. Die Zahlen stimmen mit EW überein.
- Engpass ist die **Stufe 2 → 3**:
  - Je Spezies gibt es 17 010–23 328 Kandidaten bei 648 benötigten. Die Vereinigung ist nicht mehr erzwungen, und die Überdeckung hat viele Lösungen.
  - Gemessen, vollständig: desarguessche Spezies 28 Überdeckungen, 2,69 Mio. Knoten, ≈ 200 s. Maximale Spezies EWmax4:6: 0 Überdeckungen, 1,92 Mio. Knoten, ≈ 150 s.
  - Der Knuth-Schätzer (300 Pfade) gab 2,2·10⁶ Knoten und passt damit zur Messung.
- **Schätzung:**
  - Stufe 2 → 3 für alle 96 Spezies: ≈ 4–6 CPU-Stunden mit dem jetzigen DLX.
  - Die späteren Stufen wachsen bis 531 441 Wörter je Code. Exact Cover und Färbung brauchen dort einige GB, die Zeit liegt bei geschätzt 1–3 CPU-Stunden, wenn die Klassenzahlen so klein bleiben wie bei `t = 5, 6`.
  - **Zusammen 5–9 CPU-Stunden**, mit 4 Threads 2–3 Stunden Wanduhr. Das liegt über dem Budget, deshalb nicht gerechnet.
- **Was den Engpass senkt:**
  1. DLX-Spaltenwahl über Größen-Buckets statt linearer Suche. Die Knotenrate liegt jetzt bei ≈ 13 000/s, weil jede Wahl alle offenen Spalten durchläuft; erwarteter Gewinn etwa Faktor 5–10.
  2. Symmetrie: nur eine Überdeckung je Bahn unter dem Stabilisator `Aut(X)` (Ordnungen 6–11 664), etwa durch kanonische Augmentation.
  3. Parallelisierung über die 96 Spezies.
- Mit 1 und 3 sollte `t = 7` in einem eigenen Lauf von etwa 1–2 Stunden möglich sein.

## 6. Abhängigkeiten und Belege

- **Lam–Kolesova–Thiel 1991:** Es gibt genau vier projektive Ebenen der Ordnung 9. Gebraucht für die einbettbaren Netze. Für `t = 5` und `t = 6` werden die Spezieszahlen zusätzlich durch Egan–Wanless gedeckt.
- **Bruck 1963** („Finite nets II“, Pacific J. Math. 13): Ein Netz der Ordnung `n` mit Defizienz `d` und `n > p(d−1)`, `p(x) = ½x⁴ + x³ + x² + 3x/2`, ist in eine affine Ebene einbettbar.
  - Für `d = 2` ist `p(1) = 4 < 9`.
  - Das Zitat stammt aus dem Auftrag und meiner Erinnerung; das Original habe ich nicht gelesen.
  - Für `t = 5` ist Bruck entbehrlich: Nach EW gibt es keine maximalen 6-MOLS(9), und die Spezieszahl 15 stimmt.
- **Egan–Wanless 2016** (Math. Comp. 85; arXiv:1406.3681, gelesen Tab. 5 und 6):
  - Spezieszahlen von `k`-MOLS(9) und `k`-maxMOLS(9). Speziell 6-MOLS: 15, davon 0 maximal; 5-MOLS: 56, davon 36 maximal; 4-MOLS: 96, davon 22 maximal. Die GDR-Angaben (20 / 15 / 11) bestätigen sich als Zahlen der nicht maximalen Spezies.
  - **Daten:** `users.monash.edu.au/~iwanless/data/MOLS/maxMOLS9.5.txt` und `maxMOLS9.4.txt`, abgerufen am 21.12.2026, Kopien unter `data/` mit SHA-256 im Kopf von `output.txt`.
  - `ew_mols.py` prüft jede Menge auf lateinisch und paarweise orthogonal.
  - Für `t = 6` stützt sich die Vollständigkeit der Stufe 2 auf die Vollständigkeit dieser Liste (EW, rechnergestützt, laut EW §7 doppelt gerechnet).
- **Werkzeuge:**
  - nauty/Traces 2.8.8 für kanonische Formen und Gruppenordnungen; gestützt durch die Bahnformel und die bekannten Gruppenordnungen der linearen Codes;
  - `cand.c` und `dlx.c` durch die Zweitprogramme;
  - `color.c` durch den DLX-Abgleich.

## 7. Laufzeiten und Hardware

Intel Xeon @ 2,1–2,3 GHz, 4 Threads (meist 1 genutzt), 15 GiB RAM, gcc -O2, Python 3 mit numpy, nauty/Traces 2.8.8.

| Schritt | Dauer |
|---|---|
| `t = 5`-Kette `q = 9` | ≈ 4 s |
| `t = 6`-Kette `q = 9` (56 Spezies) | ≈ 5 min, davon 240 s Endschritt |
| Bahnformel `t = 6` | ≈ 35 s |
| Linearität (`PG(4, 9)`) | ≈ 10 min |
| Zweitprogramme | ≈ 3 min |
| Messung `t = 7` | ≈ 6 min |
| Gesamtlauf `run_all.sh` | 1917 s (≈ 32 min) |

## 8. Nächste Schritte

1. Gegenlese durch ein anderes Modell, mit eigener Kette und eigenen Ebenen. Besonders zu prüfen:
   - die Vollständigkeit über die EW-Daten;
   - die Färbungszerlegung.
2. Literaturwache:
   - Sind `t = 5, 6` bei `q = 9` oder die nichtlinearen `(10, 9⁵, 6)_9`-Codes bekannt?
   - Ist der nichtlineare `(10, 9⁵, 6)_9`-Code additiv? Laut GDR haben additive nichtlineare MDS-Codes über `F_9` höchstens Länge 8 (Ball–Gamboa–Lavrauw). Additiv dürfte er also nicht sein; geprüft ist das nicht.
   - Bruck 1963 im Original.
3. `t = 7` als eigener Lauf mit beschleunigtem DLX (§5). Danach wäre die nichtlineare MDS-Vermutung für `q = 9` vollständig entschieden.
4. Keine Meldung nach außen ohne Gegenlese und Freigabe.

## HANDOVER

- **Ergebnis:**
  - kein `(11, 9⁵, 7)_9`-Code (B-r);
  - kein `(11, 9⁶, 6)_9`-Code (B-r, auf EW-Daten);
  - also `CAN(5, 11, 9) ≥ 59050` und `CAN(6, 11, 9) ≥ 531442`;
  - die Vermutung für `q = 9` ist auf `(11, 9⁷, 5)_9` reduziert.
- **Klassifikationen nebenbei:**
  - `(9, 9³, 7)_9` und `(10, 9⁴, 7)_9`: je 1 Klasse, linear;
  - `(8, 9³, 6)_9`: 5 Klassen, davon 2 linear;
  - `(9, 9⁴, 6)_9`: 3 Klassen, davon 2 linear;
  - `(10, 9⁵, 6)_9`: 3 Klassen, davon 2 linear.
- **`t = 7`:** Schätzung 5–9 CPU-Stunden; Engpass ist die DLX-Spaltenwahl auf Stufe 2 → 3.
- **Geändert:** nur dieses Dokument und `scripts/fernziel/mds_q9_rest/`. `THEOREMS.md`, `RUN_LOG.md` und `STATUS.md` sind unverändert.
- **Netz:** Der Host `users.monash.edu.au` wurde für diese Umgebung freigegeben (Freigabe durch Justus über die Umgebungseinstellung).
