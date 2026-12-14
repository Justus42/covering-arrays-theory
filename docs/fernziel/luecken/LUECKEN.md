# LUECKEN: Zellen mit kleinem Abstand zwischen Boden und bester Obergrenze (`docs/fernziel/luecken/LUECKEN.md`)

**Stand:** 08.12.2026, Claude Code (Cloud), ein Durchgang nach [`AUFTRAG_LUECKEN.md`](../auftraege/AUFTRAG_LUECKEN.md). Rechnung, Abgleich und Einordnung. Keine Suchläufe, keine SAT-Läufe, keine neuen Beweise, keine Meldung nach außen.

## Ergebnis

- Vergleichsstand: `chrispbsmolen/ca-tools`, `main` am Commit `5882e8fe47b0fb4e4a9657c3219351caa497cb7c` (Commit-Zeit 08.12.2026 17:54 UTC), frisch geklont. `table/lower_bounds.csv` ist byte-gleich mit dem Stand von [BODEN_ABGLEICH](../boden/BODEN_ABGLEICH.md) (`ea7b0e2`). Die abgeleiteten eigenen Werte von dort gelten also unverändert.
- **Obergrenze:** `table/ca_frame.csv`. Laut ca-tools-Doku (`table/README.md`: „The current best at any point is the stair-step (`ca_frame.csv` and the page)“; `table/CONVENTIONS.md` §4 und §7) ist die Treppe der Frame-Datei die maßgebliche Bestgröße. Bestgröße für `k` ist das kleinste `N` einer Stufe mit `k' ≥ k`. Die Frame-Regel zählt CITED- und VERIFIED-Zeilen und bewiesene abgeleitete Größen, aber keine SCREENED-Zeilen. Die Abbruchregel greift nicht.
- **Boden:** Maximum aus ca-tools `lower_bounds.csv`, [`BODEN_ABGLEICH.csv`](../boden/BODEN_ABGLEICH.csv) (55 Zellen) und Nachtrag A3/M6 (`(4,6,4)` 285, `(5,7,5)` 3372, `(6,8,6)` 49410). Eigene Werte wurden genau so übernommen, wie sie dort stehen.
- **4 546 302 Zellen** (`t = 2 … 6`, `v ≤ 25`; `v = 2` bis `t = 10`; `k` bis 100 000), jede mit Obergrenze. Kein Konflikt (Boden > Obergrenze).
- **Gelöst** (Boden = Obergrenze): **100 777** Zellen. Davon OA mit Index 1: 717, `t = 2`: 100 019, `v = 2`: 36, sonstige: **5** (alle `t = 3`, `v = 3`: `k = 5, 6, 12, 13, 14`). Die Arten wurden in dieser Reihenfolge vergeben: OA mit Index 1 vor `t = 2` vor `v = 2`. Die binären Zellen mit `t = 2` (Kleitman–Spencer, Katona) zählen daher unter `t = 2`.
- **Ungelöst:** 4 445 525 Zellen. [`LUECKEN.csv`](LUECKEN.csv) enthält die 204 Zellen, die in mindestens einer Familie unter den 50 kleinsten Abständen liegen.
- **Kleinste Abstände:** Abstand 1 kommt nur bei `t = 2` und bei `v = 2` vor. Für `t ≥ 3` und `v ≥ 3` ist der kleinste Abstand **2**, bei `CAN(3,7,3) ∈ {37, 38, 39}`. Auf der Diagonale `k = t + 2` ist der kleinste Abstand 12, bei `CAN(4,6,3) ∈ [99, 111]`.
- **Empfehlung (1–3 Kandidaten, §Kandidaten):** 1. `CAN(3,7,3)`, 2. `CAN(4,6,3)` (nur ein Teilziel ist erreichbar), 3. `CAN(2,8,4)` als Eichfall. `CAN(4,6,4)` hätte für die Theorie den größten Wert, ist für einen Exaktlauf aber zu groß.
- **Gegenkontrolle:** `CAN(3,5,3)` ist gelöst, `(5,7,5)` hat 3372/4250 wie gefordert. **Abweichung bei `(4,6,4)`:** Boden 285 wie gefordert, Obergrenze aber **328** statt 340. 328 ist eine abgeleitete Frame-Stufe (VERIFIED, eingetragen am 06.12.2026: Spalte 0 eines `CA(5332; 6, 8, 4)` fixiert und gestrichen, Tabu-Reparatur). Nach der Colbourn-Regel, also nur mit Zeilen von `ca_table.csv`, steht dort 340. Nichts angepasst. Der Abstand bei `(4,6,4)` ist 43 (mit 340 wären es 55).

## Tabellen je Familie (10 kleinste Abstände)

`abstand = ob − boden`, `rel = abstand / (boden − v^t)`. Sortiert nach `(abstand, rel, t, v, k)`. Gleich große Abstände an der Grenze sind nach dieser Ordnung abgeschnitten. Die Listen sind treppenlastig: Mehrere `k` derselben Stufe erscheinen einzeln. Die verdichtete Fassung der 50 Zeilen je Familie lässt sich aus `LUECKEN.csv` ablesen. Quelle des Bodens ist überall ca-tools (`R5` = veröffentlichter Rechenwert, `R2` = `v·CAN(t−1,k−1,v)`, `R0` = `v^t`), außer wo „eigen“ steht.

**`t = 2`** (966 175 ungelöst; 50. Abstand 5)

| `t` | `k` | `v` | Boden | Ob | Abstand | rel | Boden-Quelle |
|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 21 | 3 | 15 | 16 | 1 | 0,167 | R5 (Kokkala et al.) |
| 2 | 8 | 4 | 21 | 22 | 1 | 0,200 | R5 (Kokkala et al.) |
| 2 | 9 | 4 | 21 | 22 | 1 | 0,200 | R5 |
| 2 | 7 | 6 | 41 | 42 | 1 | 0,200 | R5 |
| 2 | 8 | 6 | 41 | 42 | 1 | 0,200 | R5 |
| 2 | 22 … 26 | 3 | 15 | 17 | 2 | 0,333 | R5 (5 Zellen, Stufe bis `k = 29`) |

**`t = 3`** (2 219 749 ungelöst; 50. Abstand 10)

| `t` | `k` | `v` | Boden | Ob | Abstand | rel | Boden-Quelle |
|---:|---:|---:|---:|---:|---:|---:|---|
| 3 | 21, 22 | 2 | 18 | 19 | 1 | 0,100 | R5 |
| 3 | 23 … 28 | 2 | 18 | 20 | 2 | 0,200 | R5 (6 Zellen) |
| 3 | 7 | 3 | 37 | 39 | 2 | 0,200 | R5 (Izquierdo-Marquez, Torres-Jimenez 2019) |
| 3 | 11 | 3 | 42 | 45 | 3 | 0,200 | R2 (`3·CAN(2,10,3) ≥ 3·14`) |

Unter den 50: außerdem `(3,8,4)` 84/88 (Abstand 4, R2 aus `CAN(2,7,4) = 21`), `(3,8,3)` 37/42 und `(3,9…10,3)` 40/45 (je 5), `(3,15…16,3)` 45/51 (6), sonst binär.

**Diagonale `k = t + 2`** (nur 43 ungelöst)

| `t` | `k` | `v` | Boden | Ob | Abstand | rel | Boden-Quelle |
|---:|---:|---:|---:|---:|---:|---:|---|
| 4 | 6 | 3 | 99 | 111 | 12 | 0,667 | R2 (`3·CAN(3,5,3)`) |
| 3 | 5 | 6 | 222 | 240 | 18 | 3,000 | R2 |
| 4 | 6 | 4 | 285 | 328 | 43 | 1,483 | **eigen A3/M6** |
| 3 | 5 | 10 | 1000 | 1050 | 50 | ∞ | R0 |
| 5 | 7 | 3 | 297 | 351 | 54 | 1,000 | R2 |
| 3 | 5 | 14 | 2744 | 2842 | 98 | ∞ | R0 |
| 3 | 5 | 18 | 5832 | 5994 | 162 | ∞ | R0 |
| 5 | 7 | 4 | 1128 | 1312 | 184 | 1,769 | **eigen B2** |
| 6 | 8 | 3 | 891 | 1107 | 216 | 1,333 | R2 |
| 3 | 5 | 22 | 10648 | 10890 | 242 | ∞ | R0 |

Danach unter anderem `(6,8,4)` 4524/5332 (808, eigen B2), `(5,7,5)` 3372/4250 (878, eigen A3/M6), `(6,8,6)` 49410/70761 (21 351, eigen A3/M6).

**`t = v − 1`** (151 261 ungelöst; 50. Abstand 6)

| `t` | `k` | `v` | Boden | Ob | Abstand | rel | Boden-Quelle |
|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | 21 | 3 | 15 | 16 | 1 | 0,167 | R5 |
| 2 | 22 … 29 | 3 | 15 | 17 | 2 | 0,333 | R5 (8 Zellen) |
| 2 | 30 | 3 | 15 | 18 | 3 | 0,500 | R5 |

Unter den 50 ist nur eine Zelle nicht `(2, k, 3)`: `(3,8,4)` 84/88 (Abstand 4). Die R2-K-Zellen `(4,7,5)` (640/825) und `(6,9,7)` (119214/163268) liegen weit außerhalb.

**Übrige** (1 229 584 ungelöst; 50. Abstand 28)

| `t` | `k` | `v` | Boden | Ob | Abstand | rel | Boden-Quelle |
|---:|---:|---:|---:|---:|---:|---:|---|
| 6 | 9 | 2 | 107 | 108 | 1 | 0,023 | R5 (IM-TJ 2019) |
| 5 | 10 | 2 | 55 | 56 | 1 | 0,043 | R5 (IM-TJ 2019) |
| 4 | 16, 17 | 2 | 34 | 35 | 1 | 0,056 | R2 |
| 4 | 14, 15 | 2 | 33 | 35 | 2 | 0,118 | R5 |
| 4 | 19, 20 | 2 | 36 | 39 | 3 | 0,150 | R2 |
| 7 | 10 | 2 | 214 | 220 | 6 | 0,070 | R2 |
| 4 | 21 | 2 | 36 | 42 | 6 | 0,300 | R2 |

Erste nicht binäre Zelle: `(4,8,3)` 111/127 (Abstand 16).

## Kandidaten und Einordnung

### Größe und Symmetrie (Schätzung, nichts gerechnet)

Maßstab: Eine exakte Bestimmung braucht einen Zeugen bei `N = CAN` und eine Unmöglichkeit bei `N = CAN − 1`. Die schwerste Teilaufgabe ist die Unmöglichkeit. One-hot-Variablen `N·k·v`, Abdeckbedingungen `C(k,t)·v^t`, Symmetrie `k!·(v!)^k` (ohne Zeilen). Spalte „Scheiben“: Die Zeilen mit festem Symbol in einer Spalte bilden ein `CA(N_s; t−1, k−1, v)` mit `N_s ≥ CAN(t−1, k−1, v)`. Das zerlegt die Suche.

| Zelle | offene Werte | `N` (oben) | Variablen | Abdeckbed. | Symmetrie | Scheiben | Einschätzung |
|---|---|---:|---:|---:|---:|---|---|
| `CAN(3,5,3) = 33` (Referenz, gelöst) | – | 32 | 480 | 270 | 9,3·10⁵ | `CA(≥9; 2,4,3)` | Literatur (CCK 1999; balca `CAK(32;3,3) = 4`) |
| `M3-Q3-M42-REST` (Referenz) | 42 oder 43 | – | 729 (binär) | – | `|G|` = 5 832, dazu `S_3^3 ⋊ S_3` | Ebenenschnitt, 2-Ebenen-Zerlegung | 4 h, 22 136 DRAT-Beweise; 7 Teilfälle offen, je über 1 200 s |
| **`CAN(3,7,3)`** | 37, 38, 39 | 38 | 798 | 945 | 1,4·10⁹ | `CA(≥12; 2,6,3)`: `N = 38` heißt je Spalte (12,13,13) oder (12,12,14) | **erreichbar, Risiko mittel.** Variablenzahl wie M42, Scheiben fast optimal. IM-TJ 2019 kamen bis 36 (Grenze eines veröffentlichten Verfahrens) |
| **`CAN(4,6,3)`** | 99 … 111 | 110 | 1 980 | 1 215 | 3,4·10⁷ | `CA(≥33; 3,5,3)`: `N = 99` heißt, alle 18 Scheiben sind optimale `CA(33;3,5,3)` | **Teilziel erreichbar** (`N = 99` ausschließen über die Klassen der `CA(33;3,5,3)`). Der Exaktwert in einem Lauf ist unwahrscheinlich (12 Werte, 2,7-mal so viele Variablen wie M42) |
| **`CAN(2,8,4)`** | 21, 22 | 21 | 672 | 448 | 4,4·10¹⁵ | nur Stärke 1 | **erreichbar, Risiko unklar.** Größe wie `CAN(3,5,3)` (168 gegen 160 Einträge). Weg: Klassen der `CA(21;2,7,4)` um eine Spalte erweitern; deren Zahl ist hier nicht geprüft |
| `CAN(4,6,4)` (nicht gewählt) | 285 … 328 | 327 | 7 848 | 3 840 | 1,4·10¹¹ | `CA(≥64; 3,5,4)` | nicht erreichbar (43 Werte, rund 11-mal so viele Variablen wie M42) |
| `CAN(3,8,4)` (nicht gewählt) | 84 … 88 | 87 | 2 784 | 3 584 | 4,4·10¹⁵ | `CA(≥21; 2,7,4)`: `N = 84` heißt, alle 32 Scheiben sind optimal | Teilziel `N = 84` wie bei `(4,6,3)`. Bezug zur Theorie schwächer (gerades `q`, R1/R2-K nur für ungerade `q`) |
| `CAN(6,9,2)` u. a. binär (nicht gewählt) | 107, 108 | 107 | 1 926 | 5 376 | 1,9·10⁸ | `CA(≥52; 5,8,2)` | Grenze von IM-TJ 2019. Keine eigene Methode bei `v = 2` außerhalb von `k = t + 2`, und dort ist alles gelöst |

Diese Einschätzungen sind Argument, keine Rechnung. Keine Instanz wurde aufgestellt oder gelöst.

### K1: `CAN(3,7,3) ∈ {37, 38, 39}` (Abstand 2)

- **Methoden scharf?** R1 (Theorem D) gibt bei `q = 3` für alle `k ≥ 5` nur `Δ ≥ 6`, also 33. Das ist bei `k = 5, 6` scharf, bei `k = 7` aber schon durch IM-TJ 2019 (37) überholt. Der exakte Wert misst also den Zuwachs `Δ(3,7,3) ∈ {10, 11, 12}` gegenüber `k = q + 2`, den weder R1 noch B2 oder A3/M6 erfassen. B2 und A3/M6 gelten nur bei `k = t + 2`.
- **Strukturdaten:** Je 5 Spalten eines optimalen Arrays bilden ein Diagonal-Array `CA(N; 3, 5, 3)` (`t = q = 3`, `k = q + 2`) mit Überschuss 10–12. Die 21 Teilarrays überlappen sich und müssen gemeinsam realisierbar sein. Ihre 3-Schnitte (leere Geraden, Flächenprofile) wären echte Kopplungsdaten für M3P/M4 bei `q = 3`, allerdings bei Überschuss über dem Minimum 6.

### K2: `CAN(4,6,3) ∈ [99, 111]` (Abstand 12; Diagonale, `t = q + 1`)

- **Methoden scharf?** Auf der Diagonale `k = t + 2` mit `t = q + 1` gibt B2 nur 93 (`Δ ≥ 12`), K3D/D9 88, ca-tools R2 99 (`Δ ≥ 18`). Der exakte Wert zeigt, ob die Fixierung aus 3 Kopien `CAN(3,5,3)` scharf ist und wie weit B2 bei `t > q` vom wahren Wert liegt. Das ist ein Prüfstein für Frage 4 der [Übergabe](../../UEBERGABE_R3R4_2026-12-08.md) („Übertrag auf `t > q`“).
- **Strukturdaten:** Es wäre das erste exakt optimale Diagonal-Array mit `t > q`, mit 3- und 4-Schnitt-Profilen jenseits von `t = q` und Scheiben, die selbst Diagonal-Arrays bei `q = 3` sind. Ob das Optimum aus optimalen Scheiben besteht (`N = 99`), ist schon allein eine Strukturaussage.

### K3: `CAN(2,8,4) ∈ {21, 22}` (Abstand 1; Eichfall)

- **Methoden scharf?** Bei `t = 2`, `k = q + 4` hat keine eigene Methode (R1, B2, A3/M6, R2-K) eine Aussage. Der Wert 22 hebt aber über die ca-tools-Regel R2 die Böden `CAN(3,9,4) ≥ 88` (statt 84; Ob 100) und `CAN(4,10,4) ≥ 352` (statt 336).
- **Strukturdaten:** Für M3P/M4 gibt es keine (bei `t = 2` gibt es keine 3-Schnitte im Sinn der Diagonale). Der Fall dient als Positivkontrolle für die Exakt-Kette: gleiche Größe wie `CAN(3,5,3)`, an der Grenze von Kokkala et al., vor K1 und K2.

### Nicht gewählt, aber für die Theorie am wertvollsten: `CAN(4,6,4) ∈ [285, 328]`

Diese Zelle ist der Kern von A3/M6 und M3P/M4 (`t = q = 4`, `k = q + 2`). Ein exakter Wert würde zeigen, ob A3/M6 (285) scharf ist, und Profile aller 3- und 4-Schnitte eines optimalen Arrays liefern. 43 offene Werte bei rund 7 800 Variablen sind aber weit über dem M42-Maßstab. Erreichbar ist nur eine Suche nach oben, die die Lücke verkleinert (ab 328). Das wäre ein Suchlauf und kein Exaktlauf.

## Gegenkontrolle

| Prüfung | Soll | Ist | Befund |
|---|---|---|---|
| `CAN(3,5,3)` gelöst | gelöst | gelöst (33/33, Art „sonstige“) | gleich |
| `(4,6,4)` Boden / Ob | 285 / 340 | 285 / **328** | **Abweichung Ob.** 328 = abgeleitete Frame-Stufe (VERIFIED, 06.12.); Colbourn-Regel 340. Nicht angepasst |
| `(5,7,5)` Boden / Ob | 3372 / 4250 | 3372 / 4250 | gleich |
| Konflikte Boden > Ob | 0 | 0 | bestanden |
| Zellen ohne Obergrenze | – | 0 | – |
| Zweitprüfung [`pruefe_luecken.py`](../../../scripts/fernziel/luecken/pruefe_luecken.py): getrennt geschriebene Bereichssuche und Suffix-Minima, Auswahl der 50 je Familie neu per Heap | 0 Fehler | 0 Fehler, Auswahl gleich (204 Zeilen) | bestanden |
| Colbourn-Regel (`ca_table.csv`, CITED/VERIFIED) gegen Frame an allen 204 Zeilen | – | gleich bis auf `(4,6,4)` (328 gegen 340) | – |
| Negativkontrolle: Zeile `(3,7,3)` gestrichen bzw. Boden `(4,6,4)` auf 286 | Fehler | je 1 Fehler, Exit 1 | bestanden |
| Wiederholung Hauptlauf | byte-gleich | `LUECKEN.csv` und `lauf.txt` byte-gleich | bestanden |

## Lauf (Pflichtfelder `AGENTS.md` §2)

- **Datum/Phase:** 08.12.2026, Fernziel (Auswahl eines Exaktlaufs). **Lauf-ID** `LUECKEN`.
- **Zielzellen:** alle `CA(N; t, k, v)` in ca-tools `lower_bounds.csv` (4 546 302 Zellen); Ergebnis je Familie.
- **Modus:** exakte Auswertung (ganze Zahlen, `Fraction`): Boden, Obergrenze, Abstand, Auswahl. Keine Suche, kein Zufall, kein Seed.
- **Hardware:** Cloud-Container, Intel Xeon 2,10 GHz, 4 Threads (genutzt 1), Python 3.13.
- **Laufzeit:** Hauptlauf 32 s (zweimal), Zweitprüfung 11 s (dreimal mit Negativkontrollen). Klonen von ca-tools rund 25 min (Repo rund 4 GB). Sitzung gesamt unter 2 h. Durchsatz: entfällt.
- **Bestwert:** kleinster Abstand für `t ≥ 3` und `v ≥ 3`: `CAN(3,7,3)` 37/39; auf der Diagonale `CAN(4,6,3)` 99/111.
- **Belegart:** Rechnung exakt, zweifach geprüft (Tabellenabgleich). Die Einschätzung der Erreichbarkeit und die Einordnung sind Argument.

## Reproduktion

```bash
git clone https://github.com/chrispbsmolen/ca-tools && git -C ca-tools checkout 5882e8fe47b0fb4e4a9657c3219351caa497cb7c
python3 scripts/fernziel/luecken/luecken.py ca-tools
python3 scripts/fernziel/luecken/pruefe_luecken.py ca-tools docs/fernziel/luecken/LUECKEN.csv
```

| Datei | SHA-256 |
|---|---|
| `table/lower_bounds.csv` (ca-tools `5882e8f`) | `412b4c29c8ed58531242693e6724a898abd963b67828a5d2c75d5bd665d236ca` |
| `table/ca_frame.csv` (ca-tools `5882e8f`) | `e1f52a787f60d923d891093d9c2c21d7cf187ccd2f7da74423b5d14eeb1e4a65` |
| `table/ca_table.csv` (ca-tools `5882e8f`) | `509825aa27367021f60c32855fe7438951b96351f1382ac27463221473c2b851` |
| [`BODEN_ABGLEICH.csv`](../boden/BODEN_ABGLEICH.csv) | `08321f7a778ef76d76fe1f0ccff527d211b1396b86ad8e7a14304edba83ed58c` |
| `scripts/fernziel/luecken/luecken.py` | `66130b29c876c0d012d4e0adff3e9438d3e12c95b9e6c397775818f757fd00b8` |
| `scripts/fernziel/luecken/pruefe_luecken.py` | `29d8fd0800d064aca27e4835cea43370b9b0e5707f0152341b5f3486fa8777e4` |
| [`LUECKEN.csv`](LUECKEN.csv) | `01c054ad09756c1b207a82204603ec28dc3cebdd9c4e381dc30f9ed6b01c2de0` |
| [`lauf.txt`](lauf.txt) | `4fbecf9f9d3be87b149c5872f64846e8b29ee27b576ebcc95bfb13c724c26419` |

## Hinweise

- **A3/M6 ist nicht fortgepflanzt** (laut Nachtrag erst beim nächsten Boden-Lauf). Mit R2 und Monotonie in `k` würden folgende Böden steigen:
  - `(4,7,4) ≥ 285`, `(5,8,5) ≥ 3372`, `(6,9,6) ≥ 49410`;
  - `(5,7,4) ≥ 4·285 = 1140` (statt 1128);
  - `(6,8,4) ≥ 4·1140 = 4560` (statt 4524);
  - `(6,8,5) ≥ 5·3372 = 16860` (statt 16800).

  In der Diagonal-Liste sinken die Abstände auf 172, 772 und 6945. Die Reihenfolge der zehn kleinsten bleibt gleich.
- Die Zuordnung `t = v − 1` gilt für jedes `v`, nicht nur für Primzahlpotenzen. Der Abstand-1-Fall `(2, 8, 6)` liegt bei `v = 6`.
- Die kleinen Abstände bei `t = 2` und `v = 2` stammen aus Rechenwerten der Literatur (Kokkala et al.; Izquierdo-Marquez, Torres-Jimenez 2019). Sie liegen also an der Grenze dort eingesetzter Verfahren. Vor einem Exaktlauf ist zu prüfen, ob neuere Arbeiten diese Zellen schon schließen (Literaturprüfung nicht Teil dieses Auftrags).
