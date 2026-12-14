# KORANG4-SUCHE: kleinstes `δ₄` periodischer Mengen vom Korang 4 (`docs/fernziel/messung/KORANG4_SUCHE.md`)

## Zweiter Durchgang (Nachtrag, 09.12.2026)

> **Befund:** Kein Treffer an einer Rekordschwelle, keine Verletzung von K4, kein Array erzeugt.
> - **B (F0, `q = 5`):** Warmstart mit dem bekannten `W` (34) und 60 min ergibt den besten Wert **34** und die untere Schranke **28**. Die Lücke ist jetzt 28–34; die LP-Relaxation allein gibt 26.
> - **Suche:** Kleinstes gefundenes `|W|` je `q`: 11 / 22 / 35 (34 aus B) / 74 / 94 / 588 bei `q = 3 / 4 / 5 / 7 / 8 / 9`. Nur `q = 3` ist optimal gelöst, alle anderen enden an der Zeitgrenze mit Gap.

- **Datum / Phase:** 09.12.2026, R3/R4, Korang-Leiter. Nachtrag: [`AUFTRAG_KORANG4_SUCHE_NACHTRAG.md`](../auftraege/AUFTRAG_KORANG4_SUCHE_NACHTRAG.md); Grundlage: [`AUFTRAG_KORANG4_SUCHE.md`](../auftraege/AUFTRAG_KORANG4_SUCHE.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/korang4-suche-run-elouqs`, Basis `main @ 7dc1880`.
- **Lauf-ID:** `KORANG4-SUCHE-2`. **Zielzellen:** `CA(q^{q−2}·|W|; q, q+2, q)`, `q = 3, 4, 5, 7, 8, 9`.
- **Modus / Algorithmus:**
  - Modell unverändert: dieselben Funktionen in `korang4_suche.py`, `korang4_gf.py` und `korang4_pruef.py`, ohne Diff seit `df5ad63` (#315).
  - B: [`korang4_warmstart.py`](../../../scripts/fernziel/messung/korang4_warmstart.py), `highspy` direkt (`setSolution` mit dem bekannten `W`), `time_limit = 3600`, `mip_rel_gap = 0`, `random_seed = 0`, `threads = 1`.
  - D: [`korang4_lauf.py`](../../../scripts/fernziel/messung/korang4_lauf.py) mit `scipy.optimize.milp`. Je ILP ein Prozess, 4 Prozesse parallel (3, solange B lief). Zeitgrenzen wie im Auftrag: 900 s für `q ≤ 5`, 1 800 s für `q ≥ 7`.
- **Versionen:** scipy **1.18.1** (gebündeltes HiGHS 1.12.0), **highspy 1.16.1** (HiGHS 1.16.1), numpy 2.5.3, Python 3.13.18.
- **Seed / Threads:**
  - Seeds: Kandidaten FD mit `random.Random(1000·q + i)`. HiGHS-Seed in D: Voreinstellung (`random_seed = 0`; scipy gibt keinen anderen weiter), in B gesetzt auf 0.
  - Threads: je ILP 1 (CPU ≈ Wandzeit, siehe CSV `cpu_s`).
  - Mit Zeitgrenze ist HiGHS nicht deterministisch.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne, 15 GiB.
- **Zeit:**
  - Rechnung 14:05:53–17:07:15 UTC, also 3 h 01 min Wandzeit.
  - CPU-Summe: B 3 579 s, D 38 782 s; zusammen etwa 11,8 h.
  - Reproduktion: entfällt (kein Array).
  - `moves/sec` entfällt.
- **Bestwert:** `q = 5`: `|W| = 34` (`N = 4250`, Start-`W`, nicht verbessert). Neu gefunden: siehe Tabelle.
- **Belegart:** Heuristische Suche, erfolglos (kein `|W|` an einer Schwelle). Ursache: Bis auf `q = 3` endet jedes ILP an der Zeitgrenze mit Gap. Alle 59 Lösungen (58 ILPs und B) erfüllen das Kriterium nach Programm A und nach Programm B ([`korang4_pruef.txt`](../../../scripts/fernziel/messung/out/korang4_2/korang4_pruef.txt)) sowie die K4-Ungleichung.

### B — F0 mit Warmstart, Lücke bei `q = 5`

Ausgabe: [`korang4_B.json`](../../../scripts/fernziel/messung/out/korang4_2/korang4_B.json), HiGHS-Log [`korang4_B_highs.log`](../../../scripts/fernziel/messung/out/korang4_2/korang4_B_highs.log).

| Größe | Wert |
|---|---|
| Startlösung | bekanntes `W` (34 Punkte, P4), `setSolution` → `kOk`, vom Löser als zulässig angenommen |
| bester Wert nach 3 600 s | **34** (das Start-`W`, unverändert) |
| untere Schranke am Ende | **28** (duale Schranke 28,000; Gap 17,6 %) |
| Knoten, Laufzeit | 55 808; 3 600,0 s Wand-, 3 578,7 s CPU-Zeit |
| LP-Relaxation (`x_0 = 1`, eigene Rechnung, [`korang4_mcheck.txt`](../../../scripts/fernziel/messung/out/korang4_2/korang4_mcheck.txt)) | 25,444, also `|W| ≥ 26`; ohne `x_0 = 1` 25,000 |
| Symmetriebrechung | nur `x_0 = 1`. HiGHS meldet selbst gefundene Symmetrien („Found 10 generator(s)“) |

- Gemessen wurde der beste Wert und die untere Schranke des Lösers nach 60 min.
- Die Schranke 28 liegt 2 über der LP-Schranke 26 und 1 über der Schranke 27 nach 20 s (Probelauf, nicht gewertet). Der Wert 28 nach 900 s ohne Warmstart (#315) ist gleich.
- **FA bei `q = 5`** ist nicht gesondert gerechnet.
  - `M = [[0,1,0,0],[1,4,0,0],[0,0,1,0],[0,0,0,1]]` aus der Abnahme #317 bildet die Spalten von FA genau auf die von F0 ab (nachgerechnet: `M` invertierbar, `M·λ_i^FA` sind die sieben Spalten von F0).
  - Ebenso tut es `g = diag([[1,1],[0,4]], I₂)`, mit Spaltenskalierung (in `korang4_B.json`, auch gleiche `U`-Mengen).
  - Deshalb sind die ILPs von FA und F0 gleich bis auf `w ↦ Mw`.

### Gate 0

- Nach Änderung A gilt Gate 0 mit dem Lauf in #315 als bestanden (erster Durchgang unten).
- Der F0-Punkt lautet jetzt: Das bekannte `W` erfüllt alle 300 Bedingungen. Das war in #315 gezeigt (`korang4_diagnose.txt`).
- Der Gate-0-Code ist unverändert, daher nicht neu gerechnet.

### Suche (D)

Rohzahlen: [`korang4_ilp_2.csv`](korang4_ilp_2.csv), mit Punktlisten und `Λ`. Die F0-Zeile stammt aus #315 (gleicher Code, 900 s, kein Warmstart). Spalte „K4“ ist das kleinste `δ₄`, das die K4-Ungleichung erlaubt. Laufzeit in Sekunden Wandzeit.

| `q` | Kandidat | `L(Λ)` | bester `|W|` | untere Schranke | Status | `δ₄` | `N` | K4: `δ₄ ≥` | Laufzeit (s) |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| 3 | FA | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.78 |
| 3 | FB1 | 10 | 11 | 11 | optimal | 2 | 33 | 1 | 0.32 |
| 3 | FD00 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.78 |
| 3 | FD01 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.97 |
| 3 | FD02 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.79 |
| 3 | FD03 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 1.34 |
| 3 | FD04 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.71 |
| 3 | FD05 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.4 |
| 3 | FD06 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.52 |
| 3 | FD07 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.49 |
| 3 | FD08 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.7 |
| 3 | FD09 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.6 |
| 3 | FD10 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.39 |
| 3 | FD11 | 10 | 11 | 11 | optimal | 2 | 33 | 1 | 0.27 |
| 3 | FD12 | 10 | 11 | 11 | optimal | 2 | 33 | 1 | 0.2 |
| 3 | FD13 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 1.15 |
| 3 | FD14 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.43 |
| 3 | FD15 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.7 |
| 3 | FD16 | 10 | 12 | 12 | optimal | 3 | 36 | 1 | 0.82 |
| 3 | FD17 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.46 |
| 3 | FD18 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.51 |
| 3 | FD19 | 8 | 12 | 12 | optimal | 3 | 36 | 1 | 0.52 |
| 4 | FA | 10 | 22 | 20 | Gap | 6 | 352 | 2 | 900.04 |
| 4 | FB1 | 13 | 22 | 19 | Gap | 6 | 352 | 2 | 900.08 |
| 4 | FB2_3_3 | 11 | 22 | 19 | Gap | 6 | 352 | 2 | 900.03 |
| 4 | FC | 15 | 23 | 18 | Gap | 7 | 368 | 2 | 900.01 |
| 4 | FD00 | 15 | 22 | 19 | Gap | 6 | 352 | 2 | 900.03 |
| 4 | FD01 | 11 | 22 | 19 | Gap | 6 | 352 | 2 | 900.06 |
| 4 | FD02 | 13 | 24 | 20 | Gap | 8 | 384 | 2 | 900.05 |
| 4 | FD03 | 13 | 22 | 19 | Gap | 6 | 352 | 2 | 900.03 |
| 4 | FD04 | 13 | 22 | 18 | Gap | 6 | 352 | 2 | 900.02 |
| 4 | FD05 | 15 | 22 | 19 | Gap | 6 | 352 | 2 | 900.02 |
| 4 | FD06 | 15 | 22 | 19 | Gap | 6 | 352 | 2 | 900.04 |
| 4 | FD07 | 13 | 22 | 19 | Gap | 6 | 352 | 2 | 900.02 |
| 4 | FD08 | 13 | 24 | 20 | Gap | 8 | 384 | 2 | 900.04 |
| 4 | FD09 | 15 | 22 | 19 | Gap | 6 | 352 | 2 | 900.04 |
| 5 | F0 | 12 | 35 | 28 | Gap | 10 | 4375 | 2 | 900.01 |
| 5 | FB1 | 16 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.02 |
| 5 | FB2_3_4 | 14 | 36 | 27 | Gap | 11 | 4500 | 2 | 900.02 |
| 5 | FC | 21 | 41 | 26 | Gap | 16 | 5125 | 2 | 900.02 |
| 5 | FD00 | 19 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.04 |
| 5 | FD01 | 21 | 40 | 26 | Gap | 15 | 5000 | 2 | 900.01 |
| 5 | FD02 | 21 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.02 |
| 5 | FD03 | 19 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.09 |
| 5 | FD04 | 21 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.01 |
| 5 | FD05 | 16 | 38 | 26 | Gap | 13 | 4750 | 2 | 900.01 |
| 5 | FD06 | 17 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.01 |
| 5 | FD07 | 19 | 37 | 26 | Gap | 12 | 4625 | 2 | 900.01 |
| 5 | FD08 | 16 | 38 | 26 | Gap | 13 | 4750 | 2 | 900.01 |
| 7 | FA | 16 | 74 | 51 | Gap | 25 | 1243718 | 3 | 1800.03 |
| 7 | FB1 | 22 | 82 | 50 | Gap | 33 | 1378174 | 3 | 1800.02 |
| 7 | FB2_3_6 | 20 | 84 | 50 | Gap | 35 | 1411788 | 3 | 1800.02 |
| 7 | FB2_4_5 | 22 | 83 | 50 | Gap | 34 | 1394981 | 3 | 1800.04 |
| 7 | FC | 36 | 77 | 50 | Gap | 28 | 1294139 | 3 | 1800.03 |
| 8 | FA | 18 | 94 | 66 | Gap | 30 | 24641536 | 3 | 1800.04 |
| 8 | FC | 45 | 322 | 64 | Gap | 258 | 84410368 | 3 | 1800.51 |
| 9 | FA | 20 | 588 | 82 | Gap | 507 | 2812385772 | 3 | 1800.07 |
| 9 | FC | 55 | 1021 | 1 | Gap | 940 | 4883411349 | 3 | 1800.83 |

- Gemessen wurde je Kandidat das beste `|W|` und die untere Schranke des Lösers an der Zeitgrenze.
- `q9 FC`: Die Löserschranke ist 1, also kleiner als die triviale Schranke `q² = 81` (jedes `U` hat `q²` Nebenklassen). HiGHS hat dort keine brauchbare Schranke geliefert.
- Für `q ≥ 7` liegt die K4-Schranke (`q² + 3`: 52 / 67 / 84) über oder nahe der Löserschranke (50–51 / 64–66 / 82).

**Kleinstes gefundenes `δ₄` je `q`:**

| `q` | min `|W|` | `δ₄` | `N` | bei | untere Schranke (bester Kandidat) | Punktliste |
|---:|---:|---:|---:|---|---:|---|
| 3 | 11 | 2 | 33 | FB1, FD11, FD12 (optimal) | 11 | `0000 2010 0110 1220 2201 2111 2021 1102 0212 1022 2122` (FB1) |
| 4 | 22 | 6 | 352 | FA, FB1, FB2 `3+3`, FD00, 01, 03–07, 09 | 20 (FA) | `0000 0210 0320 0130 1101 2311 3021 3121 3321 1231 1331 1002 2012 2212 2322 2132 1203 1303 2113 3223 1033 1133` (FA) |
| 5 | 34 (B) / 35 (D) | 9 / 10 | 4 250 / 4 375 | F0 | 28 | B: das bekannte `W` (P4); D: siehe erster Durchgang |
| 7 | 74 | 25 | 1 243 718 | FA | 51 | in der CSV (`q7_FA`) |
| 8 | 94 | 30 | 24 641 536 | FA | 66 | in der CSV (`q8_FA`) |
| 9 | 588 | 507 | 2 812 385 772 | FA | 82 | in der CSV (`q9_FA`) |

Koordinaten `x_1x_2x_3x_4` (bei `F_4`, `F_8`, `F_9` die Kodierung aus `korang4_gf.py`).

**Nicht gelaufen (Frist 17:10 UTC, Kürzung bei FD):**
- `q = 4`: FD10–FD19;
- `q = 5`: FD09–FD19;
- `q = 7`: FD00–FD04.

Alle FA, FB und FC sind gerechnet.

### Vergleichswerte und Rekordregel

- **`q = 4`:** Tabelle **328**, `chrispbsmolen/ca-tools` @ `e788002d0b92ca36e9792ab21d0722150b58fbea`, Datei `table/ca_frame.csv` (Zeile `4,4,6,328`, VERIFIED) und `table/derived.csv` (`floor(1312/4)`). Schwelle neu `|W| ≤ 20` (`N ≤ 320`). Nicht erreicht: bestes `|W|` 22, beste Schranke 20.
- **`q = 5`:** Tabelle 4250, Schwelle `|W| ≤ 33`. Nicht erreicht.
- **`q = 7`:** Tabellenwert unbekannt; `ca-tools` @ `e788002` hat keine Zeile mit `t = v = 7`. Kein Ausrollen.
- **`q = 8, 9`:** Kein Rekordanspruch. Die Kandidaten FA/FC sind von beiden Programmen bestätigt (A im Lauf, B in `korang4_pruef.txt`).
- Für einen Treffer lag [`korang4_treffer.sh`](../../../scripts/fernziel/messung/korang4_treffer.sh) bereit (Ausrollen, beide Verifier, Negativkontrolle). Am Testfall `q3_FA` (`CA(36;3,5,3)`) ergab es Exit 0/0 und für die Negativkontrolle 1/1; die Ausgabe ist nicht abgelegt.

### Reproduktion (zweiter Durchgang)

```bash
pip install scipy==1.18.1 highspy==1.16.1
cd scripts/fernziel/messung
python3 korang4_suche.py liste out/korang4_2 && mkdir -p out/korang4_2/ilp && cp out/korang4/ilp/q5_F0.json out/korang4_2/ilp/
python3 korang4_warmstart.py out/korang4_2 3600 &
python3 korang4_lauf.py out/korang4_2 3 --plus1 out/korang4_2/korang4_B.json --frist <unix-zeit> --reihenfolge <Liste aus korang4_lauf.log>
python3 korang4_pruef.py out/korang4_2/korang4_B.json out/korang4_2/ilp/*.json
python3 korang4_bericht.py out/korang4_2 out/korang4_2/korang4_ilp.csv
```

- Prüfsummen: [`out/KORANG4_2_SHA256SUMS`](../../../scripts/fernziel/messung/out/KORANG4_2_SHA256SUMS).
- Ablauf mit Zeiten: [`korang4_lauf.log`](../../../scripts/fernziel/messung/out/korang4_2/korang4_lauf.log).
- Die Zahlen können abweichen (Zeitgrenze, nicht deterministisch).

### Abweichungen (zweiter Durchgang)

- **Reihenfolge:** `q = 3` und `q = 4` (FA, FB1, FB2) liefen in Auftragsreihenfolge.
  - Danach habe ich die Warteschlange umgestellt (14:17 UTC): erst FC, FB von `q = 4, 5`, dann FA, FC von `q = 7, 8, 9`, dann FB von `q = 7`, dann FD abwechselnd `q = 4` / `q = 5`, dann FD `q = 7`.
  - Grund: Die `q = 4`-ILPs liefen an die Zeitgrenze. In Auftragsreihenfolge hätte FD die Zeit vor FA/FC von `q ≥ 7` verbraucht. Der Nachtrag sagt: zuerst bei FD und FB kürzen.
  - FD abwechselnd wegen der Rekordchance bei `q = 5`.
- **Überbuchung:**
  - 14:17:30–14:17:42 UTC liefen 6 ILPs parallel. Die drei neu gestarteten (`q4_FC`, `q5_FC`, `q5_FB1`) habe ich nach etwa 10 s ohne Ergebnis abgebrochen und ab 14:21 neu gerechnet.
  - 14:43–14:50 UTC lief die LP-Rechnung `korang4_mcheck.py` als fünfter Prozess. `q5_FB2_3_4` hat deshalb nur 750 s CPU in 900 s Wandzeit; auch `q7_FA`, `q7_FC` und B waren betroffen. Die LP-Werte für `q8_FC`, `q9_FA`, `q9_FC` habe ich deshalb abgebrochen; sie fehlen.
- **Rechenzeit:** Ich lese „Rechenzeit unter 4 h“ als Wandzeit der Rechnung (3 h 01 min). Die CPU-Summe ist etwa 11,8 h.
- **Symmetriebrechung** über `x_0 = 1` hinaus: nicht eingebaut.
- **Nicht gelaufen:** 26 FD-Kandidaten (siehe oben).
- **`verifiers/`:** `sha256sum -c` 3/3 OK, `git diff main -- verifiers/` leer, `test_verifiers.py` 23/23.

## Erster Durchgang (PR #315)

> **Befund: Gate 0 nicht bestanden, die Suche ist nicht gestartet (Abbruchregel).**
> - Der Punkt „Das ILP auf F0 liefert einen Wert ≤ 34“ scheitert.
> - HiGHS findet in 15 min `|W| = 35` (`δ₄ = 10`, `N = 4375`). Die untere Schranke des Lösers ist 28. Status: Zeitgrenze, Gap.
> - Das Modell selbst ist richtig: Das bekannte `W` mit 34 Punkten ist im ILP von F0 zulässig (alle 300 Nebenklassen-Bedingungen ≥ 1, `x_0 = 1`).
> - Alle übrigen 41 Prüfungen von Gate 0 sind bestanden.
> - Kein Rekordtreffer, kein Array erzeugt.

- **Datum / Phase:** 09.12.2026, R3/R4 (`t = q`, `k = q + 2`), Korang-Leiter nach Satz K4 ([Abnahme](../R3_TQ_SPEKTRAL_KORANG_ABNAHME_CLAUDE.md)). Auftrag: [`AUFTRAG_KORANG4_SUCHE.md`](../auftraege/AUFTRAG_KORANG4_SUCHE.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/korang4-suche-run-elouqs`, Basis `main @ 4a06d65`.
- **Lauf-ID:** `KORANG4-SUCHE`. **Zielzellen:** `CA(q^{q−2}·|W|; q, q+2, q)` für `q = 3, 4, 5, 7, 8, 9`. Gerechnet wurde nur Gate 0, mit `q = 3` und `q = 5` (F0).
- **Modus / Algorithmus:**
  - 0/1-ILP: eine Variable `x_w` je `w ∈ F_q^4`; je verschiedenem `U = ⟨λ_i, λ_j⟩` und je Nebenklasse `c + U` die Bedingung `Σ_{w ∈ c+U} x_w ≥ 1`; dazu `x_0 = 1`; minimiert wird `Σ x_w`.
  - Löser: `scipy.optimize.milp` (HiGHS) mit `mip_rel_gap = 0` und `time_limit = 900 s`, sonst Voreinstellungen.
  - **Versionen:** scipy **1.18.1** (HiGHS 1.12.0, aus scipy gebündelt), numpy 2.5.3, Python 3.13.18. scipy ist für diesen Lauf freigegeben; der übrige Code nutzt nur die Standardbibliothek.
- **Seeds:** G0a: `Λ` aus `random.Random(900 + i)` (`i = 0, …, 19`), zufällige `W` aus `random.Random(30303)`. Die FD-Seeds `1000·q + i` sind vorbereitet, aber nicht gerechnet.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne (genutzt 1), 15 GiB.
- **Zeit:**
  - Gate 0 gesamt 15 min 15 s Wandzeit (13:35:10–13:50:25 UTC). Davon G0a mit 10 ILPs (`q = 3`, je ≤ 60 s) 14 s und das ILP F0 900,0 s Wand- bzw. 906,9 s CPU-Zeit.
  - Suche: 0 s (nicht gestartet).
  - Ein Durchgang. HiGHS mit Zeitgrenze ist nicht deterministisch; das F0-ILP lief einmal.
  - `moves/sec` entfällt.
- **Bestwert:** F0, `|W| = 35`, `δ₄ = 10`, `N = 4375`, untere Schranke 28 (`δ₄ ≥ 3`).
- **Belegart:** Gate 0 nicht bestanden, Suche nicht gestartet. Ursache: Der Löser erreicht das bekannte zulässige `|W| = 34` in der Zeitgrenze nicht; das Modell ist nachweislich richtig (siehe Befund).

### Code

Unter `scripts/fernziel/messung/`:

| Datei | Inhalt |
|---|---|
| [`korang4_gf.py`](../../../scripts/fernziel/messung/korang4_gf.py) | Programm A, Körper und Vektoren: Tabellen für `F_q`; Selbstprüfung assoziativ, distributiv, kommutativ, Inverse |
| [`korang4_suche.py`](../../../scripts/fernziel/messung/korang4_suche.py) | Programm A, Rest: Kandidaten, Kriterium über Nebenklassen, ILP, Ausrollen `Λ^{-1}(W)`, direkte Abdeckungsprüfung, Gate 0 |
| [`korang4_pruef.py`](../../../scripts/fernziel/messung/korang4_pruef.py) | Programm B, getrennt geschrieben: Arithmetik ohne Tabellen (jedes Produkt als Polynomprodukt modulo `f`); Kriterium über Annullatoren `a, b` von `U` und Bild `w ↦ (a·w, b·w)` |
| [`korang4_diagnose.py`](../../../scripts/fernziel/messung/korang4_diagnose.py) | Befund: Zulässigkeit des bekannten `W` im ILP-Modell, ohne zu lösen |
| [`korang4_lauf.py`](../../../scripts/fernziel/messung/korang4_lauf.py) | Suchlauf (4 ILPs parallel, Rekord- und K4-Abbruch). **Nicht ausgeführt.** |
| [`korang4_bericht.py`](../../../scripts/fernziel/messung/korang4_bericht.py) | CSV und Tabelle aus den ILP-Ergebnissen |
| [`run_korang4.sh`](../../../scripts/fernziel/messung/run_korang4.sh) | Gesamtablauf |

**Körper** (Elemente `0, …, q−1`; bei `q = p^m` Koeffizienten `Σ c_i p^i` eines Polynoms vom Grad `< m`):
- `F_3`, `F_5`, `F_7`: `Z/q`.
- `F_4 = F_2[x]/(x² + x + 1)`, `F_8 = F_2[x]/(x³ + x + 1)`, `F_9 = F_3[x]/(x² + 1)`.

### Gate 0

Ausgabe: [`out/korang4/korang4_gate0.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_gate0.txt). **Ergebnis: GATE0 FAILED** (42 Prüfungen, 1 Fehler).

| Prüfung | Vorhersage | Messung | |
|---|---|---|---|
| Körper `F_3, F_4, F_5, F_7, F_8, F_9`: assoziativ, distributiv, kommutativ, jedes `a ≠ 0` invertierbar | 0 Fehler | 0 Fehler je Körper | OK |
| Tabellen A gleich Arithmetik B, je Körper | gleich | gleich | OK |
| Negativkontrolle `F_2[x]/(x²+1)`, `F_3[x]/(x²+2)` (reduzibel) | Prüfung schlägt an | 1 bzw. 4 Fehler | OK |
| **G0a**: `q = 3`, 20 Paare `(Λ, W)`: Kriterium A, Kriterium B, direkte Prüfung von `Λ^{-1}(W)` als `CA(·; 3, 5, 3)` | alle drei gleich; beide Fälle vorhanden | 20/20 gleich; 6 abdeckend, 14 nicht; `|Λ^{-1}(W)| = 3·|W|` in allen 20 | OK |
| **G0b**: die 34 Punkte aus P4 erfüllen das Kriterium | ja (A und B) | A: 0 fehlende Nebenklassen; B: ja | OK |
| **G0b**: `Λ^{-1}(W)` gleich `CA_4250_5_7_5.txt` als Zeilenmenge | gleich | 4250 = 4250, Schnitt 4250 | OK |
| **G0b**: ILP auf F0 liefert Wert ≤ 34 | ≤ 34 | **35** (untere Schranke 28, Gap, 900 s) | **FAIL** |
| **G0c**: Satz K4, `q = 5`: `δ₄ = 9` zulässig, kleinstes zulässiges `δ₄` = 2, `δ₄ = 1` verletzt (Negativkontrolle) | so | so | OK |
| G0c: gefundene `δ₄` (G0a `q = 3`: 2 und 3; F0: 10) erfüllen K4 (`q = 3`: `δ₄ ≥ 1`; `q = 5`: `δ₄ ≥ 2`) | ja | ja | OK |

- G0a-Paare: `i ≡ 0 (mod 4)` ILP-Lösung (≤ 60 s), `i ≡ 1` dieselbe ohne ihren letzten Punkt, sonst zufälliges `W` mit `10 ≤ |W| ≤ 40`. Rohzahlen: [`korang4_gate0a.csv`](korang4_gate0a.csv).
- Die ILP-Lösungen in G0a haben `|W| = 11` oder 12, also `|Λ^{-1}(W)| = 33` oder 36. Ihr Status wurde in G0a nicht protokolliert; sie dienen dort nur als abdeckende Beispiele.

### Befund zum gescheiterten Punkt

Ausgaben: [`korang4_diagnose.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_diagnose.txt), [`korang4_pruef_F0.txt`](../../../scripts/fernziel/messung/out/korang4/korang4_pruef_F0.txt), [`ilp/q5_F0.json`](../../../scripts/fernziel/messung/out/korang4/ilp/q5_F0.json).

| Größe | Wert |
|---|---|
| ILP F0: `L(Λ)`, Bedingungen, Variablen, Nichtnulleinträge | 12, 300, 625, 7 500 |
| bekanntes `W` (34 Punkte, P4) im Modell | zulässig: `x_0 = 1`, kleinste Zeilensumme 1, 0 verletzte Bedingungen |
| Überdeckungszahlen je Bedingung, bekanntes `W` | 1: 211, 2: 72, 3: 15, 4: 2 |
| ILP-Lösung | `|W| = 35`, `x_0 = 1`, Kriterium A und B erfüllt, K4 erfüllt |
| Überdeckungszahlen je Bedingung, ILP-Lösung | 1: 199, 2: 85, 3: 13, 4: 3 |
| HiGHS | Status 13 „Time limit reached“, bester Wert 35, duale Schranke → 28 |

- Gemessen wurde nur die Zulässigkeit des bekannten `W` und die Güte der ILP-Lösung.
- Daraus folgt: Das Modell ist richtig, der Löser hat den bekannten Wert 34 in 900 s nicht erreicht.
- Ob 34 für F0 minimal ist, ist offen (Schranke 28).

**Beste Lösung F0** (`|W| = 35`, Koordinaten `x_1x_2x_3x_4`): `0000 4100 3200 2110 1020 4220 4430 4340 3440 3101 0411 4021 3321 2231 1341 2102 4412 0122 3032 1232 0332 1142 2303 1403 4113 0023 3233 0243 4404 3014 1214 0314 2424 2134 2044`.

### Ergebnistabelle

Nur F0 ist gerechnet (in Gate 0). Rohzahlen: [`korang4_ilp.csv`](korang4_ilp.csv).

| `q` | Kandidat | `L(Λ)` | bester `|W|` | untere Schranke | Status | `δ₄` | `N` | K4: `δ₄ ≥` | Laufzeit |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|
| 5 | F0 | 12 | 35 | 28 | Gap (Zeitgrenze) | 10 | 4 375 | 2 | 900 s |

**Nicht gelaufen** (vorbereitet in [`korang4_kandidaten.json`](../../../scripts/fernziel/messung/out/korang4/korang4_kandidaten.json), mit `L(Λ)`):

| `q` | Kandidaten (`L`) |
|---:|---|
| 3 | FA (8), FB1 (10), FD00–FD19 (8 oder 10) |
| 4 | FA (10), FB1 (13), FB2 `3+3` (11), FC (15), FD00–FD19 (11–15) |
| 5 | FA (12), FB1 (16), FB2 `3+4` (14), FC (21), FD00–FD19 (16–21) |
| 7 | FA (16), FB1 (22), FB2 `3+6` (20), FB2 `4+5` (22), FC (36), FD00–FD04 (30–36) |
| 8 | FA (18), FC (45) |
| 9 | FA (20), FC (55) |

Je `q`: kleinstes gefundenes `δ₄` nur bei `q = 5`: `δ₄ = 10` (F0, Punktliste oben). Der bekannte Wert `δ₄ = 9` stammt aus P4, nicht aus diesem Lauf.

### Lesarten (für einen Folgelauf)

- **FB1:** `q − 1` Punkte `(1,t,0,0)`, `t ≠ 1`, dazu `e₃`, `e₄`, `(1,1,1,1)`.
- **FB2:** erste `a` bzw. `b` Punkte von `PG(1,q)` in der Reihenfolge `(1,0), (0,1), (1,1), (1,t), …` auf `⟨e₁,e₂⟩` bzw. `⟨e₃,e₄⟩`.
- **Nicht eigens angesetzt:** FB2 mit `a = 2` und FB „`q` Punkte plus zwei Punkte in allgemeiner Lage“. Beide sind FA.
  - Die Verbindungsgerade der zwei Punkte muss zu `ℓ` windschief sein, sonst hat `Λ` Rang 3.
  - Die Gruppe, die zwei windschiefe Geraden festhält, wirkt auf jeder 3-fach transitiv.
  - Das ist ein Argument, keine Rechnung.
- **FC:** Normkurve `(1,t,t²,t³)`, `(0,0,0,1)`, dazu `(0,1,0,0)`.
- **F0 und FA bei `q = 5`:** Die Geradenpunkte von F0 sind normiert `(1,3), (1,1), (1,2), (1,0), (0,1)`, also `PG(1,5)` ohne `(1,4)`. F0 hat damit dasselbe Muster wie FA (`L = 12` bei beiden). Gleichwertig unter `GL(4,5)` nach demselben Argument wie oben.

### Vergleichswerte (Rekordregel)

Quelle: `chrispbsmolen/ca-tools` @ `e788002d0b92ca36e9792ab21d0722150b58fbea` (08.12.2026), `table/ca_table.csv`, `table/ca_frame.csv`, `table/derived.csv`, abgerufen 09.12.2026, nur gelesen.

| Zelle | Tabelle | Schwelle laut Auftrag | Bemerkung |
|---|---|---|---|
| `CA(N; 4, 6, 4)` | **328** (`ca_frame.csv`, VERIFIED, aus `CA_5332_6_8_4.txt` abgeleitet; `derived.csv` `floor(1312/4)`); `ca_table.csv` 340 | `|W| ≤ 21` (`N ≤ 336`) | `N = 336` läge über 328. Unter der Tabelle erst ab `|W| ≤ 20` (`N = 320`). |
| `CA(N; 5, 7, 5)` | 4250 | `|W| ≤ 33` (`N ≤ 4125`) | unverändert |
| `CA(N; 7, 9, 7)` | unbekannt (keine Zeile mit `t = v = 7` in den drei Dateien) | – | – |

### Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table/arrays
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
pip install scipy==1.18.1
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_korang4.sh
```

- `CA_4250_5_7_5.txt` hat SHA-256 `0fb696c8…505ec` (wie `SPEKTRAL_MESSUNG.md`).
- Prüfsummen der Ausgaben und Skripte: [`out/KORANG4_SHA256SUMS`](../../../scripts/fernziel/messung/out/KORANG4_SHA256SUMS).
- Der F0-Wert kann bei einem neuen Lauf abweichen (Zeitgrenze, nicht deterministisch).

### Abweichungen

- **Suche nicht gestartet** (Abbruchregel, Gate 0 G0b ILP). Damit fehlen alle Zeilen außer F0, die Kandidaten FA–FD und die Rekord-, `q = 7`- und `q = 8, 9`-Prüfungen.
- **Rekordschwelle `q = 4`:** Die Tabelle steht inzwischen bei 328, nicht 340 (siehe oben). Die Schwelle des Auftrags (`|W| ≤ 21`) läge darüber. Nicht angewandt, da keine Suche.
- **Budget:** Gate 0 15 min 15 s, Suche 0, Reproduktion 0 (kein Array).
- **`verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `test_verifiers.py` 23/23 (Binary lokal in `verifiers/` kompiliert, von `.gitignore` erfasst, danach gelöscht).
- `korang4_lauf.py` liegt im Repo, ist aber nicht ausgeführt.
