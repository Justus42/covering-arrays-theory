# Dreiteilnetze in Zweierschnitten von MDS-Codes: Daten `q = 7, 8, 9` und Evans/Pott-Netze `p = 7, 11, 13`

21.12.2026 · Opus · Branch `claude/dreiteilnetze-daten` · Code: [`scripts/fernziel/dreiteilnetze/`](../../scripts/fernziel/dreiteilnetze/) (mit `SHA256SUMS`, `output.txt`).

Grundlage:
- [`GEMINI_NETZE_PRIM_2026-12-21.pdf`](GEMINI_NETZE_PRIM_2026-12-21.pdf) §3 (Moorhouse-Kriterium);
- [`DOSSIER_NETZE_PRIM_OPUS.md`](DOSSIER_NETZE_PRIM_OPUS.md);
- Nachtrag 148 in [`R3_TQ_ABNAHME_2_CLAUDE.md`](R3_TQ_ABNAHME_2_CLAUDE.md);
- Klassenvertreter aus [`MDS_Q9_TABELLE_CA_OPUS.md`](MDS_Q9_TABELLE_CA_OPUS.md) (`gen_classes.py` unverändert neu gerechnet).

## Ergebnis in Kürze

- **Die Vermutung „hohe Stärke erzwingt gruppenartige 3-Teilnetze“ ist für `q = 9` in dieser Form falsch.**
  - Die nicht additive Dual-Hall-Familie hat bei `k = 3, 4, 5` in allen Zellen 48,6 % bzw. 51,4 % Nicht-Gruppen-Quadrate unter den 3-Teilnetzen ihrer Zweierschnitte. Das gilt bis `(10, 9⁵, 6)`.
  - Nur die Zelle `(10, 9⁶, 5)` ist ausnahmslos gruppenartig. Sie hat aber nur eine Klasse, und die ist linear.
- **Was die Daten tragen, ist schwächer und schärfer zugleich** (alles Rechnung, zwei unabhängige Prüfwege, B-r-Kandidat):
  1. In Codes mit `k ≥ 3` ist jedes gruppenisotope 3-Teilnetz isotop zu `Z_3²` = `(F_9, +)`, nie zu `Z_9`. Unter den Netzen (`k = 2`) haben dagegen 18 von 185 Spezies `Z_9`-Teilnetze.
  2. Alle 3-Teilnetze aller Zweierschnitte sind **genau bei den 38 additiven** von 215 Klassen gruppenisotop.
  3. Alle Nicht-Gruppen-Quadrate in Codes mit `k ≥ 3` liegen in **einer einzigen Hauptklasse** `a14a8601b8`.
  4. In keinem der 33,4 Mio. 4-Teilnetze aus allen 215 Klassen hat ein 4-Netz genau zwei `Z_3²`-Teilnetze. Das ist das Analogon zu Moorhouses `{0, 1, 3, 4}`.
- **Teil B:**
  - Aus quadratischen Orthomorphismen entstehen maximale nichtdesarguessche Netze mit 4, 6 bzw. 8 Klassen für `p = 7, 11, 13`, genau Evans' Klassenzahlen. Es sind 1, 4 bzw. 3 Isomorphieklassen. Keines hat eine einzige Transversale.
  - Jedes dieser Netze hat zyklische und nicht zyklische 3-Teilnetze gemischt; der Anteil zyklischer 3-Teilnetze liegt zwischen 43 % und 75 %.
  - Moorhouses Rangkriterium bestätigt sich in allen 4-Teilnetzen. In unserer Normierung (affine Inzidenzmatrix) liegt die Schranke bei **`4p − 6`**, nicht bei den im GDR genannten `4p − 3` (§4.3).
- **Drei Vermutungen** (§5). Die wichtigste Folgerung für Primzahlordnung: Die Forderung „alle 3-Teilnetze zyklisch“ ist bei Netzen schon gleichwertig zu „desarguessch“ (Lemma §4.4, unter Moorhouse). Bei Codes ist sie nach V2 gleichwertig zu „linear“. Das lokale Kriterium schwächt die MDS-Frage also nicht ab, es formuliert sie nur um.
- Rechenzeit: Gesamtlauf `run_all.sh` 814 s auf 4 Kernen (Zeiten in `output.txt`). Mit Erkundung und Erstläufen insgesamt rund 1,5 h Wanduhr. Keine Meldung nach außen.

## 1. Begriffe und Methode

**Zweierschnitt.** `C` sei ein `(n, q^k, n−k+1)_q`-MDS-Code, also ein OA der Stärke `k` mit Index 1.
- Wähle `k − 2` Spalten `S` und Werte `v`. Die Wörter mit `w_S = v`, eingeschränkt auf die übrigen `m = n − k + 2` Spalten, bilden ein Netz der Ordnung `q` mit `m` Klassen.
- Das ist ein `(m, q², m−1)`-Code, also eine Spezies der Zelle `(m, 2)`.
- Je Klasse gibt es `C(n, k−2) · q^{k−2}` Schnitte, darin je `C(m, 3)` 3-Teilnetze (Lateinische Quadrate) und `C(m, 4)` 4-Teilnetze.
- Gezählt wird mit Vielfachheit, also über alle Schnitte und alle Tripel bzw. Quadrupel.

Klassifikation:
- **3-Teilnetz:** isotop zu einer Gruppentafel, mit der Gruppe: `Z_7`; `Z_8`, `Z_4×Z_2`, `Z_2³`, `D_4`, `Q_8`; `Z_9`, `Z_3²`. Sonst die Hauptklasse (Hash der kanonischen Form), `|Autoparatopie|` und die Zahl der Interkalate.
- **4-Teilnetz:**
  - *desarguessch* heißt isomorph zu einem 4-Teilnetz von `AG(2, q)`.
  - *Translationsnetz* heißt isomorph zu einem Netz aus 4 Komponenten einer partiellen Spreizung von `F_p^{2e}`.
  - Gezählt wird außerdem, wie viele seiner vier 3-Teilnetze `Z_3²`-isotop bzw. überhaupt gruppenisotop sind.

**Prüfweg A** (`pfad_a.py`, kanonische Formen mit nauty/Traces):
- Die Verteilung der Schnitt-Spezies `D(C)` wird rekursiv über einfache Verkürzungen bestimmt: `D(C) = (k−2)^{-1} Σ_{i,a} D(C_{i,a})`. Jedes Paar `(S, v)` entsteht aus genau `k − 2` Wahlen der zuerst verkürzten Spalte.
- Jede Verkürzung wird per kanonischer Form einer Klasse der Tabelle zugeordnet; eine unbekannte Klasse bricht den Lauf ab.
- Danach wird jede der 185 Spezies einmal ausgewertet:
  - Tripel: Hash gegen die Cayleytafeln aller Gruppen der Ordnung `q`.
  - Quadrupel: Hash gegen alle 4-Teilnetze von `AG(2, q)` und alle Translations-4-Netze.

**Prüfweg B** (`pfad_b.c`, ohne nauty, direkte Auszählung über alle 41 Mio. Quadrate):
- **Gruppentest:** Die Hauptloop an einem Punkt muss assoziativ sein (Albert). Den Typ geben Kommutativität und Elementordnungen.
- **Desargues-Test:** Die Klassen `a, b, c` lassen sich auf die Richtungen `∞, 0, −1` normieren, denn `PGL(2, q)` ist scharf 3-transitiv. Danach ist eine Einbettung bis auf `Aut(G)` eindeutig, und die vierte Klasse muss die Form `Y = φ(X) + t` haben. Dabei ist `φ` ein Endomorphismus von `G = (F_q, +)`, und `F_p[φ]` ist ein Körper.
- Ohne die Körperbedingung bleibt der Test auf Translationsnetz.

**Abgleich** (`pfad_b_run.py`): Je Klasse müssen alle Zähler übereinstimmen: Schnitte, Quadrate, Gruppentypen, Interkalate der Nicht-Gruppen-Quadrate, 4-Netze, desarguessch, Translationsnetz, Verteilung der `Z_3²`- und der Gruppen-Teilnetze je 4-Netz. **Ergebnis: 215 + 12 + 5 Klassen, 0 Abweichungen** (`output.txt`).

**Kontrollen** (`kontrollen.py`, beide Wege):
- Zufällige Isotope der Cayleytafeln aller 5 Gruppen der Ordnung 8 und beider der Ordnung 9 werden richtig benannt.
- Ein gestörtes `Z_3²`-Quadrat wird als Nicht-Gruppe erkannt.
- Translations-4-Netze der Ordnung 9: `φ` = Jordanblock gibt „Translationsnetz, nicht desarguessch“. `φ` = Multiplikation mit `i` und `φ = I` geben „desarguessch“.
- `AG(2, q)` liefert 2, 1 bzw. 2 Isomorphieklassen von 4-Teilnetzen (`q = 7, 8, 9`), seine 3-Teilnetze sind `(F_q, +)`.

## 2. Teil A: `q = 9`

### 2.1 Alle Klassen mit `k ≥ 3`

Spalten: Anteil der 3-Teilnetze nach Typ; Anteil der desarguesschen bzw. Translations-4-Netze; Zahl der 4-Netze mit 0/1/2/3/4 `Z_3²`-isotopen 3-Teilnetzen. Linear und additiv nach [`MDS_Q9_TABELLE_CA_OPUS.md`](MDS_Q9_TABELLE_CA_OPUS.md) §2.3.

| Zelle | Klasse | Typ | 3-Teilnetze | `Z_3²` | `Z_9` | keine Gruppe | 4-Teilnetze | desarg. | Transl. | `#Z_3²` je 4-Netz (0/1/2/3/4) |
|---|---|---|---|---|---|---|---|---|---|---|
| (7, 9³, 5) | 3 Klassen | linear | je 1 260 | 100 % | 0 | 0 | je 945 | 100 % | 100 % | 0/0/0/0/945 |
| | `0f6fbdb114` | additiv, nichtlinear | 1 260 | 100 % | 0 | 0 | 945 | 51,4 % | 100 % | 0/0/0/0/945 |
| | `3ff6542536` | nicht additiv | 1 260 | 48,6 % | 0 | 51,4 % | 945 | 5,7 % | 5,7 % | 243/162/0/486/54 |
| | `b24fb89843` | nicht additiv | 1 260 | 51,4 % | 0 | 48,6 % | 945 | 8,6 % | 8,6 % | 162/243/0/459/81 |
| (8, 9³, 6) | 2 Klassen | linear | je 2 520 | 100 % | 0 | 0 | je 2 520 | 100 % | 100 % | 0/0/0/0/2520 |
| | `368be9f710` | additiv, nichtlinear | 2 520 | 100 % | 0 | 0 | 2 520 | 51,4 % | 100 % | 0/0/0/0/2520 |
| | `11f69bd2b7` | nicht additiv | 2 520 | 51,4 % | 0 | 48,6 % | 2 520 | 8,6 % | 8,6 % | 432/648/0/1224/216 |
| | `40ad0649db` | nicht additiv | 2 520 | 48,6 % | 0 | 51,4 % | 2 520 | 5,7 % | 5,7 % | 648/432/0/1296/144 |
| (9, 9³, 7), (10, 9³, 8) | je 1 Klasse | linear | 4 536 / 7 560 | 100 % | 0 | 0 | 5 670 / 11 340 | 100 % | 100 % | nur „4“ |
| **(8, 9⁴, 5)** | 5 Klassen | linear | je 45 360 | 100 % | 0 | 0 | je 34 020 | 100 % | 100 % | nur „4“ |
| | `ee4ce6bf15` | nicht additiv | 45 360 | 48,6 % | 0 | 51,4 % | 34 020 | 5,7 % | 5,7 % | 8748/5832/0/17496/1944 |
| **(9, 9⁴, 6)** | 2 Klassen | linear | je 102 060 | 100 % | 0 | 0 | je 102 060 | 100 % | 100 % | nur „4“ |
| | `d846aec1a6` | nicht additiv | 102 060 | 48,6 % | 0 | 51,4 % | 102 060 | 5,7 % | 5,7 % | 26244/17496/0/52488/5832 |
| (10, 9⁴, 7) | 1 Klasse | linear | 204 120 | 100 % | 0 | 0 | 255 150 | 100 % | 100 % | nur „4“ |
| **(9, 9⁵, 5)** | 2 Klassen | linear | je 1 224 720 | 100 % | 0 | 0 | je 918 540 | 100 % | 100 % | nur „4“ |
| | `94850ae1a9` | nicht additiv | 1 224 720 | 48,6 % | 0 | 51,4 % | 918 540 | 5,7 % | 5,7 % | 236196/157464/0/472392/52488 |
| **(10, 9⁵, 6)** | 2 Klassen (Normkurve, Glynn) | linear | je 3 061 800 | 100 % | 0 | 0 | je 3 061 800 | 100 % | 100 % | nur „4“ |
| | `4b8418d2a1` | nicht additiv | 3 061 800 | 48,6 % | 0 | 51,4 % | 3 061 800 | 5,7 % | 5,7 % | 787320/524880/0/1574640/174960 |
| (10, 9⁶, 5) | `1d2b903cac` | linear | 27 556 200 | 100 % | 0 | 0 | 20 667 150 | 100 % | 100 % | nur „4“ |

Zeile für Zeile mit allen Hashes: `output.txt`, Abschnitt `bericht.py`.

**Befunde zu `k ≥ 3`** (B-r-Kandidat, beide Prüfwege):
- **Kein einziges `Z_9`-Quadrat.** Das gilt für 30 Klassen, 41,2 Mio. 3-Teilnetze, darunter 38,9 Mio. gruppenisotope.
- **Alle Nicht-Gruppen-Quadrate liegen in einer Hauptklasse `a14a8601b8`.** Ihre Autoparatopiegruppe hat Ordnung 432, das Quadrat hat 72 Interkalate.
  - Keine ihrer 81 Hauptloops ist kommutativ, flexibel, Bol, Moufang oder hat die Inverseneigenschaft. Alle drei Kerne sind trivial. Nur 9 der 81 Loops erfüllen `(xx)x = x(xx)`.
  - Die Klasse kommt in 45 Spezies vor: Dual-Hall `81`, Hughes `0` sowie EW-maximal `EWmax4:20`, `EWmax5:0, 1, 20–24` und deren Verkürzungen.
- **Additiv nichtlinear** (`0f6f…`, `368b…`): Alle 3-Teilnetze sind `Z_3²`, alle 4-Teilnetze Translationsnetze. Desarguessch sind aber nur 51,4 % = 486/945 bzw. 1296/2520. Der Rest sind nicht desarguessche Translationsnetze.
- **Nicht additiv** (Dual-Hall-Familie):
  - Der Nicht-Gruppen-Anteil ist exakt 51,4 % (`= 18/35`) oder 48,6 % (`= 17/35`); die Familie hat nur zwei Profile.
  - Desarguessch und Translationsnetz fallen zusammen (5,7 % = `2/35` bzw. 8,6 % = `3/35`).
  - Die Zahl der `Z_3²`-Teilnetze je 4-Netz ist nie 2.
- **Schnitt-Spezies** der Klassen mit `k ≥ 3`: nur 14 der 185 Spezies (`output.txt`, Zusammenfassungen). Das sind desarguessche Netze, die Hall-Translationsnetze `hall:90:81-82-84/-1`, `EWmax5:6` und `EWmax5:6/-2` sowie die Dual-Hall-Netze `dualhall:81:0-1-2`, `0-1-3` mit Verkürzungen. Keine Hughes-Spezies und keine andere EW-Spezies steigt auf.

### 2.2 Netze (`k = 2`, Spezies), insbesondere die maximalen MOLS (EW)

| `n` | Spezies | nur Gruppen | mit `Z_9` | ohne jede Gruppe | 4-Netz mit 4 `Z_3²`-Teilnetzen, kein Translationsnetz | Schnitt-Spezies von `k ≥ 3` |
|---|---|---|---|---|---|---|
| 6 | 96 | 5 | 12 | 18 | 2 (`EWmax5:16/-3`, `EWmax5:22/-0`) | 8 |
| 7 | 56 | 4 | 6 | 7 | 2 (`EWmax5:16`, `EWmax5:22`) | 4 |
| 8 | 15 | 3 | 0 | 4 | 0 | 1 |
| 9 | 11 | 2 | 0 | 3 | 0 | 1 |
| 10 | 7 | 2 | 0 | 2 | 0 | 0 (`(11, 9³)` gibt es nicht) |

- **„Nur Gruppen“ heißt genau „additiv“.** Es sind 5 + 4 + 3 + 2 + 2 = 16 Spezies, genau die additiven Spezies in [`MDS_Q9_TABELLE_CA_OPUS.md`](MDS_Q9_TABELLE_CA_OPUS.md) §2.4.
- **`Z_9`-Teilnetze** gibt es nur in EW-maximalen Spezies und deren Verkürzungen:
  - `EWmax4:10, 13, 15, 16, 17`;
  - `EWmax5:9, 12, 29–32` und Verkürzungen.
  - Alle Netze aus den vier Ebenen der Ordnung 9 (Desargues, Hall, Dual-Hall, Hughes) sind frei von `Z_9`.
- **Maximale 4-MOLS(9)** (`EWmax4:*`, 22 Spezies):
  - Desarguessche 4-Teilnetze: höchstens 1 von 15.
  - `EWmax4:18–21` haben überhaupt kein gruppenisotopes 3-Teilnetz.
- **Maximale 5-MOLS(9)** (`EWmax5:*`, 36 Spezies):
  - `EWmax5:6` ist additiv (35/35 `Z_3²`, 18/35 desarguessch).
  - `EWmax5:2–5, 7` haben 20 `Z_3²` und 15 Nicht-Gruppen.
  - `EWmax5:0, 35` haben kein gruppenisotopes 3-Teilnetz.
  - Volle Liste in `output.txt` („Maximale MOLS-Spezies (EW): Kurzprofil“).
- **Gegenbeispiel zum `q = 9`-Analogon von „Moorhouse ⇒ Translationsnetz“:**
  - In `EWmax5:16` und `EWmax5:22` (und Verkürzungen) gibt es 4-Netze, deren vier 3-Teilnetze alle `Z_3²`-isotop sind, die aber **keine** Translationsnetze sind, also erst recht nicht desarguessch.
  - Beide Prüfwege stimmen überein: B per Endomorphismentest, A per Hash gegen alle Translations-4-Netze.
- **`{0, 1, 3, 4}`:**
  - Die Zahl der **`Z_3²`**-isotopen 3-Teilnetze eines 4-Netzes ist auch bei allen 185 Spezies nie 2.
  - Zählt man **alle** Gruppen, kommt 2 vor: 18-mal, nur in Spezies mit `Z_9`, z. B. `EWmax4:17` mit `5/8/2/0/0`.

### 2.3 Kontrollen `q = 7, 8`

Die Pipelines (`chain7.main`, Startstufe aus den Ebenen, `m ≤ q − 5`) liefern:
- `q = 7`: 5 Klassen, davon 3 mit `k ≥ 3`;
- `q = 8`: 12 Klassen, davon 9 mit `k ≥ 3`.

Alle ihre 3-Teilnetze sind `Z_7` bzw. `Z_2³`, und alle 4-Teilnetze sind desarguessch (`output.txt`, „Kontrollen q = 7, 8“).
- Das ist eine Positivkontrolle, aber kein Test der Vermutungen.
- Bei `q = 7, 8` gibt es nur die desarguessche Ebene, und die Startnetze dieser Ketten sind alle in sie eingebettet.
- Nicht in die Pipelines einbezogen sind die maximalen 2-MOLS(7) (EW, 5 Spezies) und Netze der Ordnung 8 mit Defizienz `≥ 4`. Diese Netze liegen ohnehin unter `d = 5`.

## 3. Was das für die Ausgangsvermutung heißt

- **„Hohe Stärke ⇒ alle 3-Teilnetze gruppenartig“ ist bei `q = 9` widerlegt.**
  - Gegenbeispiele sind `(8, 9⁴, 5)` `ee4c…`, `(9, 9⁴, 6)` `d846…`, `(9, 9⁵, 5)` `9485…` und `(10, 9⁵, 6)` `4b84…`, jeweils mit rund der Hälfte Nicht-Gruppen-Quadrate.
  - Mit wachsendem `k` sinkt der Anteil nicht. Er ist innerhalb der Familie konstant (17/35 oder 18/35).
  - Die einzige Klasse mit `k = 6` ist linear. Das ist eine Folge der Klassifikation, kein Schwelleneffekt.
- **„Hohe Stärke ⇒ gruppenartige 3-Teilnetze sind elementar abelsch“ trägt.** Ab `k = 3` verschwindet `Z_9` vollständig, bei `k = 2` kommt es vor. Für Primzahlordnung ist das leer, weil `Z_p` die einzige Gruppe ist.
- **Die Nicht-Gruppen-Seite ist bei `k ≥ 3` extrem eingeschränkt: eine Hauptklasse.** In den Spezies mit `n = 6` kommen dagegen 46 verschiedene Nicht-Gruppen-Hauptklassen vor, bei `n = 7` 32, bei `n = 8, 9, 10` je 10 (`output.txt`). Hohe Stärke wirkt hier als starker Filter, aber nicht bis zur Gruppe.

## 4. Teil B: Netze aus quadratischen Orthomorphismen, `p = 7, 11, 13`

### 4.1 Konstruktion

- `θ_{a,b}(x) = a x` auf Quadraten, `b x` auf Nichtquadraten, `θ(0) = 0`.
- Netz `N(S)`: Punkte `F_p²`, Klassen `x = c` und `y = f(x) + c` für `f ∈ S ∪ {0}`.
- Bedingung: `(a−c)(b−d)` ist ein Quadrat ungleich 0 für alle Paare. Ohne Einschränkung liegt 0 in `S`, denn Verschieben ist ein Isomorphismus.
- `evans.py` bestimmt alle inklusionsmaximalen Cliquen des Verträglichkeitsgraphen (Bron–Kerbosch) und wertet die nichtlinearen bis auf Netzisomorphie aus.
- Die Größe `p + 1` ist `AG(2, p)` in anderer Koordinatisierung (`S = {a·θ_{1,c}}`); das ist die Kontrolle.

| `p` | max. Cliquen | Klassenzahlen (nichtlinear) | Evans/Pott | Isomorphieklassen | Transversalen |
|---|---|---|---|---|---|
| 7 | 21 | 4 (18 Cliquen), 8 (= AG) | `(p+1)/2 = 4` | 1 | 0 |
| 11 | 805 | 6 (800), 12 (= AG) | `(p+1)/2 = 6` | 4 | 0 |
| 13 | 510 | 8 (504), 14 (= AG) | `(p+3)/2 = 8` | 3 | 0 |

Zwischen der Evans-Größe und `p + 1` gibt es keine inklusionsmaximale quadratische Clique. Kein Netz hat eine Transversale, also ist jedes als Netz maximal; erst recht ist keines in `AG(2, p)` einbettbar.

### 4.2 3- und 4-Teilnetze, `p`-Ränge

Ränge über `F_p` der affinen Inzidenzmatrix (Punkte × Geraden), zweifach berechnet (eigene Gauß-Elimination = sympy `DomainMatrix`). Die 3- und 4-Teilnetze sind mit beiden Prüfwegen klassifiziert, 0 Abweichungen.

| Netz | Klassen | `|Aut|` | 3-TN zyklisch / nicht | 4-TN desarg. | zykl. 3-TN je 4-TN | Rang 3-TN | Rang 4-TN | Rang ganz (desarg.) |
|---|---|---|---|---|---|---|---|---|
| `p7/a6ede93ba2` | 4 | 126 | 3 / 1 | 0/1 | {3: 1} | 18 (3), 19 (1) | 23 | 23 (22) |
| `p11/0cfc4df049` | 6 | 110 | 14 / 6 | 5/15 | {1: 4, 3: 6, 4: 5} | 30 (14), 31 (6) | 38 (5), 39 (6), 40 (4) | 54 (51) |
| `p11/2a8ddb0569` | 6 | 550 | 10 / 10 | 0/15 | {0: 5, 3: 10} | 30 (10), 31 (10) | 39 (10), 40 (5) | 55 (51) |
| `p11/5c9c50f161` | 6 | 110 | 12 / 8 | 2/15 | {0: 1, 1: 4, 3: 8, 4: 2} | 30 (12), 31 (8) | 38 (2), 39 (8), 40 (5) | 55 (51) |
| `p11/80e4ac2457` | 6 | 110 | 12 / 8 | 2/15 | wie `5c9c` | wie `5c9c` | wie `5c9c` | 55 (51) |
| `p13/1da2972d16` | 8 | 468 | 27 / 29 | 6/70 | {0: 11, 1: 24, 3: 29, 4: 6} | 36 (27), 37 (29) | 46 (6), 47 (31), 48 (33) | 82 (76) |
| `p13/3d2c6bd4ac` | 8 | 936 | 24 / 32 | 3/70 | {0: 23, 1: 12, 3: 32, 4: 3} | 36 (24), 37 (32) | 46 (3), 47 (34), 48 (33) | 82 (76) |
| `p13/7d76fcd864` | 8 | 312 | 32 / 24 | 16/70 | {0: 6, 1: 24, 3: 24, 4: 16} | 36 (32), 37 (24) | 46 (16), 47 (26), 48 (28) | 80 (76) |

Die Spalte „Rang ganz (desarg.)“ nennt in Klammern den Rang des desarguesschen Netzes mit gleich vielen Klassen. Er ist als Kontrolle mitgerechnet und gleich `Σ_{d<p} min(d+1, r)`.

Befunde (B-r-Kandidat):
- Jedes Evans/Pott-Netz hat **nicht zyklische** 3-Teilnetze, zwischen einem Viertel und gut der Hälfte (`p = 7`: 1/4; `p = 11`: 6/20 bis 10/20; `p = 13`: 24/56 bis 32/56). Zyklisch sind aber immer mindestens 43 %.
- Ein zyklisches 3-Teilnetz hat den Rang `3p − 3`, ein nicht zyklisches `3p − 2`. Das passt zu Moorhouses Formel `3n − 2 − e` mit `e = 1` genau im zyklischen Fall, ohne Ausnahme in allen 252 3-Teilnetzen der acht Netze.
- **Moorhouse 1.6 an allen 1 + 60 + 210 = 271 4-Teilnetzen der acht Netze bestätigt:**
  - Die Zahl zyklischer 3-Teilnetze liegt in `{0, 1, 3, 4}`.
  - Desarguessch genau bei 4.
  - Bei mindestens einem zyklischen 3-Teilnetz ist der Rang `≥ 4p − 6`, mit Gleichheit genau im desarguesschen Fall.
- Auch das ganze Netz hat stets höheren Rang als das desarguessche gleicher Klassenzahl (+1 bei `p = 7`, +3/+4 bei `p = 11`, +4/+6 bei `p = 13`).

### 4.3 Zur Normierung des Rangs

- Der GDR nennt „`p`-Rang `≥ 4p − 3`, Gleichheit genau desarguessch“.
- In unserer Normierung, der affinen Inzidenzmatrix `p² × 4p`, hat das desarguessche 4-Netz den Rang `4p − 6`:
  - Allgemein hat ein desarguessches `r`-Netz den Rang `Σ_{d=0}^{p−1} min(d+1, r)`, denn die Geradenfunktionen spannen die Summe der Potenzen von `r` Linearformen auf.
  - Für `r = 4` sind das `1 + 2 + 3 + 4(p−3) = 4p − 6`.
- Mit projektiver Vervollständigung (Richtungspunkte und Ferngerade) ergibt sich `4p − 5`; auch das ist nicht `4p − 3`.
- Die Aussage gilt also verschoben, als `≥ 4p − 6`. Ob der GDR falsch zitiert oder Moorhouse eine andere Matrix meint (etwa Geraden × Punkte des dualen Netzes oder einen Kocode), ist offen. Das Original ist nicht gelesen (C).

### 4.4 Lemma: Für Primzahlordnung ist „alle 3-Teilnetze zyklisch“ gleich „desarguessch“

**Lemma** (B, Handbeweis, nicht gegengelesen; stützt sich auf Moorhouse Thm. 1.6 laut GDR, C). Ein Netz der Primzahlordnung `p` mit `r ≥ 3` Klassen, dessen 3-Teilnetze alle zyklisch sind, ist desarguessch.

*Beweis.*
- Für `r = 3` ist das die Definition. Sei also `r ≥ 4`; nach Moorhouse ist jedes 4-Teilnetz desarguessch.
- Wähle die Klassen 1, 2, 3 und einen Punkt `O`. Die Isotopie des 3-Teilnetzes zur Tafel `x + y = c` mit `O ↦ (0, 0)` ist bis auf `(x, y) ↦ (αx, αy)` mit `α ∈ F_p^*` eindeutig, denn das sind genau die Autotopien von `(Z_p, +)`, die `(0, 0)` festlassen.
- Für jede weitere Klasse `i` bettet sich das 4-Teilnetz `{1, 2, 3, i}` in `AG(2, p)` ein. Nach Normierung (`PGL(2, p)` ist scharf 3-transitiv auf den Richtungen) liegen die Klassen 1, 2, 3 auf `∞, 0, −1`, und die Einbettung ist eine der obigen Isotopien.
- Klasse `i` besteht dann aus Geraden `y = m_i x + c`. Da `α` skalar ist, gilt das in **einem** gemeinsamen Koordinatensystem für alle `i`. Also ist das Netz ein Teilnetz von `AG(2, p)`. `□`

Bei `q = 9` scheitert das Lemma in zwei Stufen:
- Die Hall-Translationsnetze haben nur `Z_3²`-Teilnetze, sind aber nicht desarguessch. Grund: `Aut(Z_3²) = GL(2, 3)` ist nicht skalar.
- Die 4-Netze aus `EWmax5:16/22` (§2.2) sind nicht einmal Translationsnetze.

## 5. Vermutungen (Vermutungen, nicht bewiesen)

> **Korrektur (Abnahme Claude nach Hinweis Dot, 21.12.2026, [Nachtrag 154](R3_TQ_ABNAHME_2_CLAUDE.md)).** V1–V3 sind **in der allgemeinen Form unten widerlegt**, und zwar durch Gegenbeispiele bei `q = 49`:
> - **V1, V2:** Man wertet die Polynome vom Grad `≤ 2` über `ℤ/49ℤ` an `0, …, 6` aus. Alle Vandermonde-Differenzen sind Einheiten, also entsteht ein `(7, 49³, 5)`-MDS-Code. Alle 3-Teilnetze seiner Zweierschnitte sind gruppenisotop, aber zu `ℤ/49ℤ`, nicht zu `(F_49, +)`. Der Code ist nicht `F_7`-additiv.
> - **V3:** Man bildet das koordinatenweise Produkt zweier Kopien des 7er-4-Netzes aus §4.1. Beide haben je drei zyklische Tripel, aber das nichtzyklische Tripel liegt an verschiedenen Stellen. Im Produkt sind genau zwei 3-Teilnetze `≅ (F_7², +)`-isotop.
>
> Die Zählungen für `q = 9` (§2, Nr. 346) und Teil B (Nr. 347) sind davon nicht betroffen. V1/V2 bleiben als **gerechnete Aussagen für `q = 9`, `d ≥ 5`** stehen. Lemma §4.4 folgt direkt aus [Moorhouse, Satz 3.8](https://ericmoorhouse.org/pub/4nets.pdf#page=9).

**V1 (Gruppen-Teilnetze sind elementar abelsch).** Sei `C` ein `(n, q^k, n−k+1)_q`-MDS-Code mit `k ≥ 3` und `d ≥ 5`. Dann ist jedes gruppenisotope 3-Teilnetz jedes Zweierschnitts isotop zu `(F_q, +)`.
- *Datenbasis:*
  - `q = 9`: alle 30 Klassen mit `k ≥ 3`, 38,9 Mio. gruppenisotope Quadrate, kein `Z_9`.
  - `q = 8`: 9 Klassen, nur `Z_2³`. Schwache Basis, weil alle Schnitte desarguessch sind.
  - `q = 7`: leer, da nur `Z_7` möglich ist.
- *Gegenbeispiele:* keine mit `k ≥ 3`. Bei `k = 2` sind es 18 Spezies mit `Z_9`, darunter 11 maximale MOLS (`EWmax4:10, 13, 15, 16, 17`, `EWmax5:9, 12, 29–32`).
- Für `q = 9`, `d ≥ 5` ist V1 durch die vollständige Tabelle **gerechnet** (B-r-Kandidat). Offen ist die Aussage für andere `q` und für `d < 5`.

**V2 (Additivitäts-Dichotomie).** Sei `C` ein MDS-Code mit `k ≥ 2` und `d ≥ 5`. Dann sind alle 3-Teilnetze aller Zweierschnitte genau dann gruppenisotop, wenn `C` additiv (über `F_p`) ist.
- *Datenbasis:*
  - `q = 9`: 215 von 215 Klassen. Die 38 Klassen mit nur Gruppen sind genau die 38 additiven (16 Spezies, 22 Codes mit `k ≥ 3`). Die 177 übrigen haben mindestens 48,6 % (`k ≥ 3`) bzw. mindestens 1 Nicht-Gruppe (`k = 2`).
  - `q = 7, 8`: 17 von 17, aber trivial, denn alle sind linear.
- *Gegenbeispiel außerhalb der Bedingung* (`d = 3`, 4-Netze): das 4-Teilnetz aus `EWmax5:16` bzw. `EWmax5:22` mit vier `Z_3²`-Teilnetzen, das kein Translationsnetz ist. Die Bedingung `d ≥ 5` ist also nötig.
- *Für Primzahlordnung* folgt „⇒ desarguessch“ bei `k = 2` aus dem Lemma §4.4. Für `k ≥ 3` sagt V2 dann: Ein Code mit lauter zyklischen 3-Teilnetzen ist linear.
- Für `q = 9`, `d ≥ 5` ist V2 gerechnet (B-r-Kandidat). Die Vermutung ist die Übertragung auf andere `q`.

**V3 (Lücke bei zwei elementar abelschen Teilnetzen).** In jedem 4-Netz der Ordnung `q = p^e` ist die Zahl der zu `(F_q, +)` isotopen 3-Teilnetze in `{0, 1, 3, 4}`.
- *Datenbasis:*
  - `q = 9`: alle 33,4 Mio. 4-Teilnetze der 215 Klassen, darunter alle 4-Teilnetze aller 58 maximalen MOLS-Spezies; nie 2.
  - `p = 7, 11, 13`: alle 4-Teilnetze der Evans/Pott-Netze. Für Primzahlen ist das Moorhouses Satz 1.6.
- *Gegenbeispiele:* Mit „gruppenisotop“ statt „isotop zu `(F_q, +)`“ falsch: 18 Fälle mit genau zwei Gruppen-Teilnetzen, alle mit `Z_9` (z. B. `EWmax4:17`).
- Für `q = 9` ist V3 eine Aussage über **alle** 4-Netze. Die Daten decken nur die 4-Teilnetze der Netze mit mindestens 6 Klassen ab. Möglicherweise ist V3 allgemein bekannt oder mit Moorhouses Beweis übertragbar (C, nicht geprüft).

## 6. Laufprotokoll (Pflichtfelder)

- **Datum, Phase:** 21.12.2026, Fernziel (Netze Primzahlordnung, Datenauftrag zu Nachtrag 148).
- **Lauf-ID:** `DREITEILNETZE-DATEN`.
- **Zielobjekte:** alle Klassen `(n, 9^k, n−k+1)_9` mit `d ≥ 5` (215), Kontrollen `q = 7` (5) und `q = 8` (12). Dazu Netze aus quadratischen Orthomorphismen für `p = 7, 11, 13`. Kein Covering Array, keine Suche.
- **Modus:** vollständige Auszählung, zwei Prüfwege (A: nauty/Traces kanonische Formen und Verkürzungsrekursion; B: C-Programm, Assoziativität und Endomorphismentest). Ränge zweifach (Gauß, sympy).
- **Parameter, Seed:** keine Zufallsanteile in der Rechnung. Seed 1 nur für die Isotope in `kontrollen.py`.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Threads; nauty/Traces 2.8.8.
- **Laufzeit:** `run_all.sh` 814 s (Einzelzeiten in `output.txt`), zweimal gelaufen. Erkundung und Erstläufe zusätzlich rund 1 h.
- **Durchsatz:** Pfad B rund 41 Mio. Quadrate und 33 Mio. 4-Netze in rund 4 min auf 4 Kernen.
- **Belegart:** Zählungen mit zwei unabhängigen Prüfwegen und je Klasse 0 Abweichungen (B-r-Kandidat). Lemma §4.4: Handbeweis (B, ungegengelesen) unter Moorhouse 1.6 (C). V1–V3: Vermutungen.
- `docs/RUN_LOG.md`, `STATUS.md`, `THEOREMS.md`, `ANSAETZE.md`, `INDEX.md` und `FERNZIEL.md` sind laut Auftrag nicht geändert. Die Kurzzeile für das Laufprotokoll steht hier zur Übernahme:
  `2026-12-21 | DREITEILNETZE-DATEN | 3-/4-Teilnetze aller Zweierschnitte q=9 (+7, 8), Evans/Pott p=7,11,13 | k≥3: kein Z9, Nicht-Gruppen eine Hauptklasse, nur-Gruppen ⟺ additiv; Evans-Netze gemischt, Rang 4p−6 | B-r-Kandidat | DREITEILNETZE_DATEN_OPUS.md`

## HANDOVER

```
branch: claude/dreiteilnetze-daten
commit: siehe PR
target: 3-/4-Teilnetze aller Zweierschnitte der MDS-Klassen q=9 (d>=5), Kontrollen q=7,8; Evans/Pott-Netze p=7,11,13
ergebnis A: 215 Klassen, 41,2 Mio. 3-TN, 33,4 Mio. 4-TN, Pfad A = Pfad B; k>=3: kein Z9; Nicht-Gruppen nur Hauptklasse a14a8601b8;
  nur Gruppen <=> additiv (38/215); #Z3^2-TN je 4-Netz nie 2; Dual-Hall-Familie k=3..5 mit 48,6/51,4 % Nicht-Gruppen
ergebnis B: Evans-Größen 4/6/8 Klassen bestätigt (1/4/3 Isoklassen, 0 Transversalen); 3-TN gemischt zyklisch/nicht;
  Moorhouse 1.6 bestätigt mit Rang >= 4p-6 (affin), nicht 4p-3 wie im GDR
live_record: keiner
run_log (letzte 3, unverändert): GEGENLESE-336-339, DOSSIER-NETZE-PRIM, GDR-NETZE-PRIM (docs/RUN_LOG.md nicht geändert, Auftrag)
gate_status: verifiers SHA 3/3 OK, test_verifiers 23/23, diff leer; kein Array
files: neu docs/fernziel/DREITEILNETZE_DATEN_OPUS.md, scripts/fernziel/dreiteilnetze/ / geaendert keine / geschuetzte Pfade: leer
deviations: Kontrollen q=7,8 nur aus den Ketten (alle desarguessch), EW-max. 2-MOLS(7) nicht einbezogen;
  Moorhouse-Rang in anderer Normierung (4p-6); Budget 2 x 814 s Gesamtlauf + ca. 1 h Erkundung;
  THEOREMS/RUN_LOG/STATUS/FERNZIEL/ANSAETZE/INDEX nicht geändert (Auftrag)
unverified: Lemma 4.4 (Handbeweis, B, unter Moorhouse 1.6 laut GDR, C); V1-V3 Vermutungen;
  Vollständigkeit der Klassenliste = die der Ketten Nr. 317/324/325/330
repro: cd scripts/fernziel/dreiteilnetze && ./run_all.sh > output.txt 2>&1
  sha256(pa9.json) = 25b3ae692b31f70400890d9adfd7183ab615383940f39bacc28a82378c9e4b21; evans.json ccf3128d032f7692…
decision_question: (a) V2 bei p prim für k=3 angehen (Code mit lauter zyklischen 3-TN linear?) — Vorhersage: äquivalent zur
  MDS-Linearitätsfrage, kein Tabellenwert; (b) Moorhouse-Original lesen (Rangnormierung, Beweis von 1.6 für V3 bei q=p^e)
```
