# EXAKT-KLEIN: `m₃(3)` abschließen, dann `CAN(2,8,4)` (`docs/fernziel/messung/EXAKT_KLEIN.md`)

> **Befund.**
> - **Teil A (`m₃(3)`):** Die Zeitgrenze ist erreicht, `m₃(3)` bleibt offen: weiter `42 ≤ m₃(3) ≤ 43`. Von den 8 Teilfällen, die nach dem Repo-Stand (§6.5.4) noch offen waren, sind 4 jetzt `UNSAT` mit `s VERIFIED` (1401/29, 1403/22, 1403/26, 1403/28). **Offen bleiben 3 nicht äquivalente Teilfälle (1401/30, 1401/34, 1403/31) und 1401/33 (≡ 1401/30).** Kein `SAT`.
> - **Teil B (`CAN(2,8,4)`):** Gate 0 ist bestanden. Der Wert ist in der Literatur nicht bekannt, und die Positivkontrolle `CAN(2,6,4) = 19` ist in 20 s reproduziert. Der Lauf `CA(21;2,8,4)?` erreicht die Zeitgrenze, **`CAN(2,8,4)` bleibt offen (`21` oder `22`).** 0 von 21 Fällen sind entschieden: alle 21 nach je 900 s `UNKNOWN`, 4 Fälle zusätzlich je 55–60 min ohne Ergebnis. Kein `SAT`, also kein Array. Die Kodierung beweist schon den bekannten Boden `CAN(2,7,4) ≥ 21` nicht in 1000 s je Fall.
> - Nichts eingereicht, keine Meldung nach außen.

- **Datum / Phase:** 10.12.2026, Fernziel (Exaktläufe), Auftrag [`AUFTRAG_EXAKT_KLEIN.md`](../AUFTRAG_EXAKT_KLEIN.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/practical-hopper-7b0nfd`, Basis `main @ 6820729`.
- **Lauf-IDs:** `EXAKT-KLEIN-A` (Teil A), `EXAKT-KLEIN-B` (Teil B).
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Kerne, 15 GiB, höchstens 4 Rechenprozesse gleichzeitig (drat-trim zusätzlich, siehe unten). Ein Container-Neustart um 06:05 UTC brach die laufenden Prozesse ab (§A.3).
- **Werkzeuge:** CaDiCaL **3.1.0** (Tag `rel-3.1.0`, `6b3d70b9`, aus den Quellen gebaut, `--seed=1`, dieselbe Version wie in M3-Q3-M42); `drat-trim` (`marijnheule/drat-trim` @ `2e3b2dc0`, Standardmodus); Python 3.13.18. `moves/sec` entfällt bei SAT.
- **Zeit:** Teil A 05:18–07:15 UTC (1 h 57 min, Grenze 2 h). Teil B 06:37–09:35 UTC Rechnung (2 h 58 min, Grenze 4 h), danach Bericht. Gesamt 05:18 bis etwa 10:00 UTC, also etwa 4 h 45 min Wandzeit (Grenze 6 h; A und B überlappen 06:37–07:15, siehe Abweichungen). Reproduktion separat: 0 s.

## Teil A: `m₃(3)` (`M = 42`, `full-bg3`)

### A.1 Ausgangslage und Abweichung vom Auftrag

Der Auftrag nennt **49 offene Teilfälle in 7 Bahnen** (Stand [M3_EXAKT_KLEIN](../../phase9/M3_EXAKT_KLEIN.md) §6.3). Das ist überholt. Nach dem Nachtrag §6.5 (`M3-Q3-M42-REST`) und der Nachweis-CSV [`q3_m42_drat.csv`](../../../data/phase9_m3/q3_m42_drat.csv) (SHA-256 `f3f7dc40…c7f2ae2`, unverändert) sind von den 49 schon 38 per DRAT und 3 per Äquivalenz erledigt. **Offen waren 8:**

- Bahn 1401: Teilfälle 29, 30, 34 (zuletzt `+Stab324`, je 1200 s `UNKNOWN`) und 33 (≡ 30 über `g_1401`).
- Bahn 1403: Teilfälle 22, 26, 28, 31 (nur mit 45 s ohne `Stab324` gerechnet).

Neu gerechnet habe ich nur diese 8. Die 41 erledigten habe ich nicht wiederholt.

**Kodierung unverändert:** Die Kodierung ist die zuletzt dokumentierte je Teilfall, nämlich [`prove_partb_rest.py`](../../../scripts/p9exakt/prove_partb_rest.py) (`build_split_with_stab324`, SHA-256 `2c6cd882…`) auf der Basis-CNF von [`prove_cubes_q3_m42.py`](../../../scripts/p9exakt/prove_cubes_q3_m42.py) (`c8dda32a…`). Der Treiber [`teil_a_fall.py`](../../../scripts/fernziel/exakt_klein/teil_a_fall.py) ruft diese Funktionen nur auf und schreibt die CNF in eine Datei, ihre SHA-256 steht in der CSV. Für die 1403-Fälle ist `Stab324` dieselbe Kodierung, die `prove_partb_rest.py` für sie vorsah („noch nicht mit `Stab324` gerechnet“, §6.5.4). Würfel: `enum_cubes_q3.cpp 42` (1404 Bahnen; Datei-SHA-256 `72c07f82…f2355472`).

**Kettenkontrolle:** 1403/17 (`+Stab324`) wurde neu gelöst. Der DRAT-Beweis ist **byte-gleich** zum Eintrag in `q3_m42_drat.csv` (SHA-256 `ba5d23ac…c9bc20d1`, 61 525 285 Byte; `s VERIFIED`; 19,4 s + 15,9 s gegen 37,9 s + 29,6 s damals). Damit ist belegt, dass CNF und Löser dieselben sind wie damals. Der Rechner ist etwa doppelt so schnell. CSV: [`exakt_klein_teil_a_kontrolle.csv`](exakt_klein_teil_a_kontrolle.csv).

### A.2 Ergebnis je Teilfall

CSV: [`exakt_klein_teil_a.csv`](exakt_klein_teil_a.csv) (Fall, Kodierung, CNF-SHA-256, Status, Laufzeiten, Beweis-SHA-256 und Größe). Die Beweise selbst habe ich nach der Prüfung gelöscht (1,1–1,7 GB).

| Bahn/Teilfall | Typ | Versuche (Zeitgrenze) | Ergebnis | Beweis-SHA-256 (Größe) |
|---|---|---|---|---|
| 1401/29 | `02_12_22+Stab324` | 2700 s | **`UNSAT`, `s VERIFIED`** (790 s + 945 s) | `f6627115…22e6416` (1,33 GB) |
| 1401/30 | `02_22_22+Stab324` | ~2640 s (Neustart) ; 1773 s | `UNKNOWN` | – |
| 1401/34 | `22_22_22+Stab324` | ~2640 s (Neustart) | `UNKNOWN` | – |
| 1401/33 | `12_22_22` (≡ 30) | nicht gestartet (Neustart) | offen, hängt an 30 | – |
| 1403/22 | `01_12_12+Stab324` | 900 s ; 1773 s | **`UNSAT`, `s VERIFIED`** (1163 s + 1356 s) | `96d8e3d7…b55945de5` (1,41 GB) |
| 1403/26 | `02_02_12+Stab324` | 900 s | **`UNSAT`, `s VERIFIED`** (37 s + 827 s*) | `e1f15109…e1547557` (0,11 GB) |
| 1403/28 | `02_12_12+Stab324` | 900 s ; 1773 s | **`UNSAT`, `s VERIFIED`** (1314 s + 2840 s*) | `771fcfb6…26ed77a05` (1,68 GB) |
| 1403/31 | `12_12_12+Stab324` | ~880 s (Neustart) ; 1773 s | `UNKNOWN` | – |

\* drat-trim lief über einen Wrapper (Sperre), der die Prüfungen nacheinander ausführte (Speicher) und `-t` auf die Teil-A-Frist setzte. Die angegebene Prüfzeit enthält deshalb die Wartezeit an der Sperre. Reine Prüfzeit bei 1403/28 etwa 1600 s.

**Stand der Bahnen danach:** 1403 hat 34/35 erledigt (offen nur 31). 1401 hat 30/35 erledigt (28 DRAT, 2 Äquivalenz); offen sind 30, 34 und 33 ≡ 30. Alle übrigen 1402 Bahnen sind unverändert erledigt. Von den 49 Teilfällen des Auftrags sind damit **45 erledigt (42 DRAT, 3 Äquivalenz) und 4 offen (3 nicht äquivalent)**.

### A.3 Ablauf, Budget, Neustart

- Welle 1 (05:21–06:05 UTC, 4 Prozesse): 1401/29, 30, 34 mit je 2700 s; 1403/22, 26, 28, 31 mit je 900 s, nacheinander auf dem vierten Kern.
- 06:05 UTC: Container-Neustart. Er beendete 1401/30 und 1401/34 nach etwa 2640 s, kurz vor ihrer Grenze, und 1403/31 nach etwa 880 s. Keiner dieser Läufe hatte bis dahin ein Ergebnis gemeldet. Die Zeilen fehlen in der CSV, weil der Treiber erst am Ende schreibt. 1401/33 war gerade gestartet.
- Welle 2 (06:06–07:15 UTC, [`teil_a_welle2.sh`](../../../scripts/fernziel/exakt_klein/teil_a_welle2.sh)): 1403/22, 28, 31 und 1401/30, je 1773 s (Restzeit / 2,4). 1401/34 und 33 habe ich nicht neu gestartet, weil 2640 s schon nicht reichten.
- Prüfzeit (Teil A): etwa 2 h 24 min CaDiCaL (Summe der CSV) und etwa 1 h 6 min drat-trim (geschätzt, Wartezeit an der Sperre abgezogen), dazu die verlorenen etwa 1 h 42 min der abgebrochenen Läufe.

### A.4 Belegart Teil A

- **Rechnung mit DRAT-Zertifikat:** Die 4 neuen `UNSAT` (CaDiCaL Exit 20, drat-trim Exit 0, `s VERIFIED`, SHA-256 je Beweis). Zusammen mit `q3_m42_drat.csv` sind 1403 Bahnen ohne die Fälle 1401/30, 1401/34 (und 33) und 1403/31 geschlossen.
- **Argument (noch nicht gegengelesen):** wie in [M3_EXAKT_KLEIN](../../phase9/M3_EXAKT_KLEIN.md) §2, §6.2, §6.5: die Reduktionen, die Äquivalenzen `g_1401`/`g_1402` und die `Stab_0(324)`-Symmetriebrechung, auf der jetzt auch 1401/29 und alle neuen 1403-Fälle beruhen. Die Vollständigkeit der Würfelaufzählung für `M = 42` hängt für Teil A der Würfel weiter an `enum_cubes_q3.cpp`; dieser Vorbehalt bleibt.
- **Offen:** 1401/30, 1401/34, 1403/31 (und 1401/33 ≡ 30). Damit gibt es keine Entscheidung zwischen `m₃(3) = 42` und `43`.

## Teil B: `CAN(2,8,4) ∈ {21, 22}`

### B.1 Gate 0, Punkt 1: Literatur (06:37–06:39 UTC)

| Quelle | Aussage zu `CAN(2,8,4)` |
|---|---|
| ca-tools `table/ca_frame.csv` @ `9a4b533` (10.12.2026, 05:11 UTC) | `k = 7`: 21 exakt (R5). `k = 8`: Boden 21 (R5, über `k = 7`), Obergrenze 22 (Zeile `k = 9`, „Fix 2 symbols (LCDST) postop TJ-SA“). **Nicht exakt.** `lower_bound_seeds.csv`: `(2,4,7) = 21`, Belege Kokkala et al. und SBA balca (`CAK(20;2,4) = 6`). |
| Kokkala, Meagher, Naserasr, Nurmela, Östergård, Stevens, JCD 28 (2020) 5–24, arXiv:1901.03594 | Tab. 2: `CAN(8,4) = 21–22`, offen. Tab. 1: `UCA(21;8,4)`: 0 Lösungen (2,9 s), also hat jedes `CA(21;2,8,4)` eine nicht gleichverteilte Spalte. Die volle Klassifikation von `CA(21;k,4)` war für `k = 3…8` nicht möglich („`CA(21;7,4)` etwa 130 Kernjahre“). Tab. 3: `UCAN(8,4) ≥ 22`. |
| Kampel, Hiess, Kotsireas, Simos, JCD 31 (2023) 205–261 (balca) | Über ca-tools nur `CAK(20;2,4) = 6` zitiert. Den Volltext habe ich nicht gelesen; eine Aussage zu `N = 21` habe ich nirgends zitiert gefunden. |
| Hiess, Kampel, arXiv:2510.17596 (Okt. 2025) | Fünf neue CAN-Werte, nur `v = 2` (`CAN(3,k,2) = 18` für `k = 17…20`, `CAN(4,18,2) = 36`). |
| Izquierdo-Marquez, Torres-Jimenez, AMC 353 (2019), arXiv:1711.10040 | Neue Werte nur für `v = 2, 3`. |
| Websuche „CA(21;2,8,4)“, „CAK(21;2,4)“ | kein Treffer mit Wert. |

**Ergebnis:** Der Wert ist nicht bekannt, also kein Stopp.

### B.2 Modell und Symmetriebrechung

[`ca2_sat.py`](../../../scripts/fernziel/exakt_klein/ca2_sat.py): Variablen `x[r][c][s]`, genau eins je Zelle; Abdeckung je Spaltenpaar und Symbolpaar über Hilfsvariablen `z` (`z → x[r][c1][a]`, `z → x[r][c2][b]`, Klausel `∨_r z`). Häufigkeiten über sequenzielle Zähler mit voller Äquivalenz (Unärdarstellung).

**Symmetriebrechung, Wahl:** Ein kanonisches Verfahren aus vier Schritten in fester Reihenfolge. Jedes CA lässt sich damit in eine Form bringen, die alle Bedingungen erfüllt.

1. **Spalten:** Jede Spalte hat ihren absteigend sortierten Häufigkeitsvektor. Spalte 0 hat einen lex-größten Vektor, die Spalten 1…k−1 sind lex nicht steigend. Das hängt nur an den Vektoren, die unter 2–4 gleich bleiben.
2. **Symbole von Spalte 0:** Häufigkeiten nicht steigend.
3. **Symbole von Spalte `c ≥ 1`:** lex nicht steigend nach dem Schlüssel (Gesamthäufigkeit, Anzahl im Block Spalte 0 = 0, = 1, = 2). Der Schlüssel hängt nur an der Zeilenmultimenge und an den schon festgelegten Namen in Spalte 0, nicht an der Zeilenreihenfolge.
4. **Zeilen:** lexikographisch nicht fallend. Mit 2 ist Spalte 0 damit `0^{n0} 1^{n1} 2^{n2} 3^{n3}` (Einheitsklauseln).

**Aufteilung:** Ein Fall ist das Paar (Vektor `V0` von Spalte 0, Vektor `V1` von Spalte 1) mit `V1 ≤lex V0`. Bei `N = 21` sind die möglichen Vektoren die 6 Partitionen von 21 in 4 Teile `≥ 4`: `9444, 8544, 7644, 7554, 6654, 6555`. Das ergibt **21 Fälle**. Der Fall `V0 = 6555` erzwingt, dass alle Spalten gleichverteilt sind, also `UCA(21;8,4)`.

Die Kodierung habe ich während Teil A geschrieben, gerechnet erst nach Teil A (§ Abweichungen).

### B.3 Gate 0, Punkt 2: Positivkontrolle (06:39–06:40 UTC, Grenze 20 min)

CSV: [`exakt_klein_teil_b_gate0.csv`](exakt_klein_teil_b_gate0.csv); Funktionstest vorab [`exakt_klein_teil_b_funktionstest.csv`](exakt_klein_teil_b_funktionstest.csv) (`CA(16;2,5,4)` SAT und von `ca_verify` bestätigt, `CA(16;2,6,4)` `UNSAT` in 0,8 s mit `s VERIFIED`).

- **`CAN(2,6,4) = 19` (Tabelle: 19, CITED) reproduziert, in 20 s:**
  - `N = 18`: alle 3 Fälle (`6444/6444`, `6444/5544`, `5544/5544`) `UNSAT`, `s VERIFIED` (je unter 4 s).
  - `N = 19`: 5 Fälle `UNSAT` (`s VERIFIED`); der gleichverteilte Fall `5554/5554` ist SAT. Das passt zu Kokkala et al. („jedes optimale `CA(19;6,4)` ist uniform“).
  - Array [`exakt_klein_CA_19_2_6_4.txt`](exakt_klein_CA_19_2_6_4.txt) (SHA-256 `f3f637e0…1caf1cd5`): `ca_verify … 2 4` Exit 0 „VERIFIED“, `verify_independent.py … 2 4 -n 19 -k 6` Exit 0 „VERIFIED“. Das ist ein bekannter Wert, kein Kandidat; deshalb liegt das Array nicht unter `results/`.
- **Zusatzmessung `CAN(2,7,4) = 21` (nicht verlangt):** `N = 20`, `k = 7`: die ersten beiden Fälle (`8444/8444`, `8444/7544`) bleiben nach je 1000 s `UNKNOWN`, danach Abbruch an der 20-min-Grenze. **Die Kodierung beweist den bekannten Boden `CAN(2,7,4) ≥ 21` in dieser Zeit nicht.** Das ist ein Warnsignal für `k = 8`, aber kein Abbruchgrund nach Auftrag.

### B.4 Lauf `CA(21; 2, 8, 4)`

- **Zielzelle:** Entscheidungsfrage „gibt es `CA(21; 2, 8, 4)`?“. Tabelle (ca-tools @ `9a4b533`): Boden 21, Obergrenze 22.
- **Algorithmus:** CaDiCaL 3.1.0 (`--seed=1`) je Fall mit DRAT-Ausgabe; drat-trim wäre bei `UNSAT` gelaufen. Worker-Pool [`teil_b_pool.sh`](../../../scripts/fernziel/exakt_klein/teil_b_pool.sh) mit Warteschlange und Frist 09:45 UTC; Fall-Treiber [`teil_b_fall.py`](../../../scripts/fernziel/exakt_klein/teil_b_fall.py).
- **Kodierungen:**
  - **v1:** wie §B.2. Größe je Fall etwa 18 400–18 600 Variablen und 56 000–57 000 Klauseln.
  - **v2:** v1 plus **implizierte Blockklauseln**. Im Block der Größe `n` von Spalte 0 muss jede andere Spalte alle 4 Symbole zeigen, also kommt jedes Symbol dort höchstens `n − 3`-mal vor; bei `n = 4` heißt das genau einmal. Jedes CA erfüllt diese Klauseln, die Lösungsmenge ändert sich also nicht. Ein `UNSAT` von v2 hätte deshalb dieselbe Aussage wie eines von v1 (Argument: Schubfach). v2 reproduziert die Kontrolle `k = 6` (18 `UNSAT`, 19 SAT nur `5554/5554`), war bei `k = 7, N = 20` in 600 s aber auch nicht entscheidend ([`exakt_klein_teil_b_v2test.csv`](exakt_klein_teil_b_v2test.csv)).
- **Durchgang 1** (06:58–09:15 UTC, v1, je 900 s, 3 und ab 07:15 4 Worker; ab 07:28 nur noch 2): **21/21 `UNKNOWN`**, 18 900 s CaDiCaL. CSV: [`exakt_klein_teil_b.csv`](exakt_klein_teil_b.csv). Die Zeilen vor 07:18 hatten noch keine Spalte `encoding`; dort ist `v1` nachgetragen.
- **Langläufe** (2 Kerne, [`exakt_klein_teil_b_lang.csv`](exakt_klein_teil_b_lang.csv)):
  - `6555/6555` (also `UCA(21;8,4)`) v2: 3600 s `UNKNOWN`; v1: 3300 s `UNKNOWN`.
  - `6654/6555` v2: 3600 s `UNKNOWN`.
  - `9444/9444` v2: 3300 s `UNKNOWN`.
- **Durchsatz:** `moves/sec` entfällt. **Bestwert:** kein Fall entschieden.

| `V0` \ `V1` | 9444 | 8544 | 7644 | 7554 | 6654 | 6555 |
|---|---|---|---|---|---|---|
| 9444 | U (900 s; v2 3300 s U) | U | U | U | U | U |
| 8544 | – | U | U | U | U | U |
| 7644 | – | – | U | U | U | U |
| 7554 | – | – | – | U | U | U |
| 6654 | – | – | – | – | U | U (v2 3600 s U) |
| 6555 | – | – | – | – | – | U (v2 3600 s U; v1 3300 s U) |

U = `UNKNOWN` (Zeitgrenze). Kein Fall `UNSAT`, kein Fall `SAT`.

**Fortschritt (gelöste Teilfälle): 0 / 21.**

### B.5 Belegart Teil B

- **Heuristische Suche erfolglos / Exaktlauf ohne Entscheidung (Zeitgrenze).** Ursache: Die SAT-Kodierung mit dieser Symmetriebrechung ist zu schwach. Sie entscheidet keinen der 21 Fälle in 900 s, und schon die Kontrolle `CA(20;2,7,4)` (bekannt unmöglich) bleibt nach 1000 s je Fall offen. Kokkala et al. schätzen die vollständige Klassifikation von `CA(21;7,4)` auf etwa 130 Kernjahre. Selbst den uniformen Fall, den ihr Verfahren in 2,9 s ausschließt, schafft die Kodierung in 1 h nicht.
- **Rechnung mit DRAT-Zertifikat:** nur Gate 0 (`CA(18;2,6,4)` und `CA(16;2,6,4)` unmöglich, je Fall `s VERIFIED`).
- **Argument (nicht gegengelesen):** Die Gültigkeit der Symmetriebrechung (§B.2) und der Fallaufteilung sowie die Implikation der v2-Klauseln. Für den Befund „offen“ ist keines davon tragend.
- **Folgen über R2** (`CAN(3,9,4) ≥ 88`, `CAN(4,10,4) ≥ 352`) treten **nicht** ein; nichts eingetragen.

## Abweichungen

- Teil A: 8 statt 49 Fälle gerechnet (41 waren schon erledigt, §A.1). Bei den 1403-Fällen habe ich die `Stab324`-Kodierung verwendet, die für diese Fälle vorgesehen war, nicht die Basis-Kodierung des 45-s-Versuchs. Zeitgrenzen 2700 s, 900 s und 1773 s statt einheitlich 15 min.
- Ein Container-Neustart (06:05 UTC) kostete 3 fast fertige Läufe (§A.3).
- drat-trim lief neben den 4 Löserprozessen als fünfter Prozess (nacheinander, über eine Sperre).
- Teil B: Die Kodierung habe ich geschrieben, während Teil A rechnete (ohne Rechnung). Gate 0 (nur Literatur, 06:37) und die Positivkontrolle (06:39, 2 Kerne) begannen, als in Teil A nur noch die DRAT-Prüfungen auf einem Kern liefen und kein Teil-A-Fall mehr lösbar war. Durchgang 1 lief bis 07:15 mit 3 statt 4 Prozessen.
- Teil B: Über den Auftrag hinaus habe ich v2 (implizierte Klauseln) gebaut und die Kontrolle bei `k = 7` gemessen. Durchgang 1 lief bis 07:28 auf 3–4, danach auf 2 Kernen; die 2 anderen rechneten die Langläufe.
- Teil B: Die Positivkontrolle bei `k = 7` (nicht verlangt) ist nicht bestanden (§B.3).

## Gates

- `sha256sum -c verifiers/SHA256SUMS`: 3/3 OK. `python3 verifiers/test_verifiers.py`: 23/23. `git diff origin/main -- verifiers/`: leer.
- Geschützte Pfade (`verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`) und `data/phase9_m3/`: ohne Diff.
- Kontroll-Array `CA(19;2,6,4)`: `ca_verify` Exit 0, `verify_independent.py` Exit 0; Negativkontrolle (letzte Zeile gestrichen) `ca_verify` Exit 1.
- Kein neues Array, nichts unter `results/`, nichts eingereicht.

## Reproduktion

```sh
# Werkzeuge
git clone --depth 1 --branch rel-3.1.0 https://github.com/arminbiere/cadical.git && (cd cadical && ./configure && make -j4)
git clone https://github.com/marijnheule/drat-trim.git && (cd drat-trim && git checkout 2e3b2dc0 && make)
g++ -O3 -std=c++17 -o enum_cubes_q3 scripts/p9exakt/enum_cubes_q3.cpp && ./enum_cubes_q3 42 cubes_42.txt   # SHA-256 72c07f82…
# Teil A, ein Teilfall (Beispiel 1403/26, Beweis-SHA-256 e1f15109…e1547557)
python3 scripts/fernziel/exakt_klein/teil_a_fall.py 1403 26 --encoding stab324 --cubes-file cubes_42.txt \
  --workdir work --timeout 900 --cadical cadical/build/cadical --drat-trim drat-trim/drat-trim
# Teil B, Gate 0 und ein Fall
python3 scripts/fernziel/exakt_klein/teil_b_fall.py 18 6 4 6-4-4-4 6-4-4-4 --workdir work --timeout 600 \
  --cadical cadical/build/cadical --drat-trim drat-trim/drat-trim
python3 scripts/fernziel/exakt_klein/teil_b_fall.py 21 8 4 6-5-5-5 6-5-5-5 [--implied] --workdir work --timeout 900 \
  --cadical cadical/build/cadical --drat-trim drat-trim/drat-trim
```

CaDiCaL läuft mit `--seed=1` deterministisch, der Beweis von 1403/17 war byte-gleich zum Stand vom 03.12. Die Zeitgrenzen sind Wandzeit; ein `UNKNOWN` kann auf einem schnelleren Rechner anders ausgehen.

## Entscheidungsfragen für Justus

1. **Rest `m₃(3)`** (1401/30, 1401/34, 1403/31; 33 ≡ 30).
   - (a) Weiterrechnen mit derselben Kodierung, je Fall mindestens 2 h CaDiCaL plus etwa 1,5-mal so viel drat-trim, 3 Kerne.
     - Vorhersage: offen. 1401/29 brauchte 790 s, 1401/30 und 34 reichten 2640 s nicht.
     - Vergleich: `42 ≤ m₃(3) ≤ 43`; die Lift-Tabelle ist nicht berührt, denn `m₃` ist eine Modellgröße und nicht `CAN(3,6,3) = 33`.
   - (b) Die 3 Fälle weiter zerlegen (z. B. nach dem Träger von `A_{u,2}` auf `H_0`). Das wäre eine neue Kodierung und braucht ein neues Argument.
2. **`CAN(2,8,4)`** (Tabelle 21–22).
   - (a) Ruhen lassen.
   - (b) Stärkeres Verfahren, nur mit Gate „`CA(20;2,7,4)` in ≤ 1 h als unmöglich bewiesen (DRAT)“. Kandidaten: Spaltenerweiterung mit Isomorphieverwerfung nach Kokkala et al., oder Cube-and-Conquer mit eigenem Cuber.
     - Vorhersage: ungewiss; Kokkala et al. schätzen schon `CA(21;7,4)` auf 130 Kernjahre.
     - Ertrag bei 22: R2 hebt `CAN(3,9,4) ≥ 88` (statt 84) und `CAN(4,10,4) ≥ 352` (statt 336).
