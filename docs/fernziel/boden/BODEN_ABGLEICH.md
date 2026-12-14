# BODEN-ABGLEICH: eigene Untergrenzen gegen ca-tools (`docs/fernziel/boden/BODEN_ABGLEICH.md`)

**Stand:** 08.12.2026, Claude Code (Cloud), ein Durchgang nach [`AUFTRAG_BODEN_ABGLEICH.md`](../auftraege/AUFTRAG_BODEN_ABGLEICH.md). Rechnung und Abgleich, **keine neuen Beweise**, keine Meldung nach außen.

## Ergebnis

- Vergleichsstand: `chrispbsmolen/ca-tools`, `main` am Commit `ea7b0e22fb7759b5b4db332caa19c1cf6cdd4f96` (Commit-Zeit 08.12.2026 10:26 UTC), frisch geklont am 08.12.2026. `table/lower_bounds.csv` ist byte-gleich mit dem Stand von [`R1_TABELLE`](../R1_TABELLE.md) (`f3628a35`).
- **18 direkte Verbesserungen** (Tabelle unten): 10 aus R1 Theorem D (`t = 3`, `v = 7 … 25`), 6 aus B2 (`k = t + 2`, `t ≥ q`), 2 aus R2-K (`t = q − 1`).
- **37 abgeleitete Verbesserungen**: 30 über die ca-tools-Regel R2 aus R1 Theorem D (`t = 4, 5, 6`, `k = v + t − 1`), 7 über Monotonie in `k` aus B2 bzw. R2-K.
- D2, D9b und K3D-fin liegen an einzelnen Zellen über dem Boden (D9b/K3D-fin an 6 Zellen, D2 an 1 Zelle), aber überall unter B2. Maßgeblich sind sie nirgends.
- Gegenkontrolle: alle Sollwerte getroffen. Einziger Unterschied: Bei `CAN(6, 8, 4)` steht im Vorab-Abgleich ([IDEEN_R1_EXPONENT_UND_BODEN](../IDEEN_R1_EXPONENT_UND_BODEN_2026-12-08.md) §1) 4520 (D2). D2 allein gibt hier ebenfalls 4520. Die exakte B2-Form bei `t = 6` gibt 4524 (wie [R3_DIAGONALE](../R3_DIAGONALE.md) D3: `x = 428`), also Maximum 4524. Nichts angepasst.
- **Vor einem Issue erneut rechnen.** Der Abgleich gilt nur für den Commit `ea7b0e2`. Am Tag eines Issues ist er gegen den dann aktuellen Stand von `table/lower_bounds.csv` zu wiederholen (ein Befehl, siehe Reproduktion).

## Direkte Verbesserungen

`Δ = eigener Wert − ca-tools-Boden`. Regel: Regel des Bodens in `lower_bounds.csv`.

| `t` | `k` | `v` | eigener Wert | Boden (Regel) | Differenz | Satz | Status |
|---:|---:|---:|---:|---:|---:|---|---|
| 3 | 9 | 7 | 357 | 354 (R15) | 3 | R1 Theorem D, Bemerkung „Order seven“ (`Δ₇ ≥ 14`) | B |
| 3 | 11 | 9 | 746 | 740 (R15) | 6 | R1 Theorem D | B |
| 3 | 13 | 11 | 1348 | 1343 (R15) | 5 | R1 Theorem D | B |
| 3 | 15 | 13 | 2220 | 2209 (R15) | 11 | R1 Theorem D | B |
| 3 | 17 | 15 | 3398 | 3387 (R15) | 11 | R1 Theorem D | B |
| 3 | 19 | 17 | 4942 | 4925 (R15) | 17 | R1 Theorem D | B |
| 3 | 21 | 19 | 6888 | 6871 (R15) | 17 | R1 Theorem D | B |
| 3 | 23 | 21 | 9303 | 9273 (R15) | 30 | R1 Theorem D, Zusatz ohne Ebene (`2q`, Bruck–Ryser) | B |
| 3 | 25 | 23 | 12202 | 12179 (R15) | 23 | R1 Theorem D | B |
| 3 | 27 | 25 | 15666 | 15637 (R15) | 29 | R1 Theorem D | B |
| 4 | 6 | 4 | 278 | 257 (R13) | 21 | B2 (`t = q`) | A |
| 4 | 7 | 5 | 640 | 626 (R14) | 14 | R2-K | B |
| 5 | 7 | 4 | 1128 | 1028 (R2) | 100 | B2 | A |
| 5 | 7 | 5 | 3295 | 3126 (R13) | 169 | B2 (`t = q`) | A |
| 6 | 8 | 4 | 4524 | 4112 (R2) | 412 | B2 | A |
| 6 | 8 | 5 | 16800 | 15630 (R2) | 1170 | B2 | A |
| 6 | 8 | 6 | 48501 | 47952 (R2) | 549 | B2 (`t = q`, `q = 6` ohne Körper) | A |
| 6 | 9 | 7 | 119214 | 117649 (R0) | 1565 | R2-K | B |

Jeder Wert gilt nach Monotonie auch für größere `k`, bis der ca-tools-Boden ihn einholt.

Abgeleitet (Liste in der CSV, Spalte `direkt_oder_abgeleitet` mit Ausgangszelle):
- R2 aus Theorem D: je `v ∈ {7, 9, …, 25}` die Zellen `(4, v+3, v)`, `(5, v+4, v)`, `(6, v+5, v)`; 30 Zeilen, Differenz `v^{t−3}` mal der Differenz bei `t = 3` (z. B. `CAN(6, 30, 25) ≥ 244 781 250`, Boden 244 328 125).
- Monotonie in `k`: `(4, 7, 4)`, `(5, 8, 4)`, `(5, 8, 5)`, `(6, 9, 4)`, `(6, 9, 5)` aus B2; `(6, 10, 7)`, `(6, 11, 7)` aus R2-K.

## Quellen und Auswertung

Nur Status A oder B gehen ein. Alle Entscheidungen exakt mit ganzen Zahlen oder `fractions.Fraction`; jede Schranke ist der kleinste ganzzahlige Treffer einer in `x` monotonen Ungleichung (Bisektion, Vorgänger geprüft).

| Kürzel | Aussage | Bereich hier | Status | Fundstelle |
|---|---|---|---|---|
| R1-D | `Δ_q ≥ min{2q, ⌈q²(q−1)L/(C(q+1,3) − L)⌉}`, `L = ⌈q/4⌉`; ohne projektive Ebene `Δ_q ≥ 2q`; `q = 7`: `Δ₇ ≥ 14` | `t = 3`, `k ≥ q+2`, `q` ungerade `3 … 25` | B | R1-Manuskript Theorem D und Bemerkung „Order seven“; [R1_TABELLE](../R1_TABELLE.md) S1/S2 |
| R2-K | `(V + kq⁴)x − kq²(q+1)π_q(x) ≥ q^t(q³ − V)`, `V = q²+q−1` | `t = q−1`, `k ≥ q+2`, `q = 3, 5, 7` | B | [R2_R3_KOPPLUNG](../R2_R3_KOPPLUNG.md) (R2-K) |
| B2 | `t x + (qJ − ns) y − J π_q(y) ≥ q^{t−1} s (n − q)`, `n = t+1`, `s = q−1`, `J = C(n,2)`, `y = ⌊x/q⌋` | `k ≥ t+2`, `t ≥ q`, `q ≥ 2` | A (Lean `b2_bound`) | [R2_R3_KOPPLUNG](../R2_R3_KOPPLUNG.md) (B2-e), [R3_DIAGONALE](../R3_DIAGONALE.md) D2/D3 |
| D2 | `d_t ≥ ⌈q^t(q−1)/(2q²−q+1)⌉` | `t ≥ 2q−2` | B (A für `q = s+1`, Lean #64) | [R3_DIAGONALE](../R3_DIAGONALE.md) D1/D2 |
| D9 | (D9b) Kreuzungsschranke | alle `(t, v)`, `k ≥ t+2` | B | [R3_DIAGONALE](../R3_DIAGONALE.md) D9 |
| K3D | (K3D-fin) | `q ≥ 3`, `k ≥ t+2` | B | [K3D_KOPPLUNG](../K3D_KOPPLUNG.md) §4.2 |

Fortpflanzung: `neu(t,k,v) = max(Boden, eigen direkt, v · neu(t−1,k−1,v), neu(t,k−1,v))` über alle 4 546 302 Zellen von `lower_bounds.csv` (124 Paare `(t, v)`: `t = 2 … 6`, `v ≤ 25`; `v = 2` bis `t = 10`). Als „abgeleitet“ gilt jede Zelle, deren Gewinn nicht aus einer dort direkt formulierten Schranke kommt.

C-Werte, unklare und nicht anwendbare Fälle: [`BODEN_ABGLEICH_C_UNKLAR.csv`](BODEN_ABGLEICH_C_UNKLAR.csv) (16 Zeilen). Kurz:
- **C:** R1 S6, R2-Paritätsschritt (Bespalov quantitativ), TB-SDP. Keiner liegt über dem eigenen A/B-Wert bzw. dem Boden.
- **Unklar, nicht geraten:** B3 (Formel nicht in diesem Repo ausgeschrieben, Lean liegt in `open-conjecture-targets`; an den Stützstellen 15 und 203 nicht über R2-K); K1/K2 (nur mit `o(1)`).
- **Außerhalb des Bereichs:** Theorem A (K4, `q ≥ 101`), Korollar B (`q ≥ 81`), `t = q` über B2 (`q ≥ 1000`), R2-K ab `q = 9`. Korollar B ist im Bereich durch die R2-Fortpflanzung von Theorem D abgedeckt (dieselbe Faserreduktion).
- **Keine CAN-Schranke:** flache Arrays (bedingt), Grenzwertaussagen zu `γ(q)`, Modell- und Klassenschranken.

## Gegenkontrolle

| Zelle / Größe | Soll (Quelle) | Ist | Befund |
|---|---|---|---|
| `CAN(3, 11, 9)` | 746 (Auftrag) | 746 | gleich |
| `CAN(4, 7, 5)` | 640 (Auftrag) | 640 | gleich |
| `CAN(4, 6, 4)` | 278 (Auftrag) | 278 | gleich |
| `CAN(5, 7, 5)` | 3295 (B2 bei `t = q`) | 3295 | gleich |
| `CAN(6, 9, 7)` | 119214 (R2-K) | 119214 | gleich |
| `CAN(6, 8, 4)`, D2 allein | 4520 (IDEEN-Vorabgleich) | 4520 | gleich; Maximum dort B2 = 4524 |
| `CAN(6, 8, 4)`, B2 | 4524 (R3_DIAGONALE D3) | 4524 | gleich |
| `CAN(3, 9, 7)` | 357 (Bemerkung „Order seven“) | 357 | gleich |
| `CAN(3, 23, 21)`, `(3, 27, 25)`, `(3, 15, 13)` | 9303, 15666, 2220 (R1_TABELLE) | gleich | gleich |
| B2 bei `t = q`, `q = 4, 5, 7` | 22, 170, 25095 | gleich | gleich |
| B2 `q = 3, t = 3`; `q = 5, t = 8`; `q = 7, t = 12` | 5; 33975; 902692644 (D3) | gleich | gleich |
| R2-K `q = 5, 7` | 15, 1565 | gleich | gleich |
| D9 `q = 2`, `t = 2 … 10` | 1 1 2 4 7 14 27 57 114 (K3D §5.3) | gleich | gleich |
| D9 / K3D `q = 3`, `t = 3 … 6`; `t = 12` | 2 7 22 65; 61916 / 62226 | gleich | gleich |
| Theorem D `q = 9, 13, 25` | 17, 23, 41 | gleich | gleich |
| OA-Probe: keine Schranke `> q^t`, wo ein OA vom Index 1 existiert | — | 0 Verstöße | bestanden |
| Obergrenze: kein direkter Wert über `ca_frame.csv` (`k' ≥ k`) | — | 0 Verstöße | bestanden |
| Zweitprüfung [`pruefe_abgleich.py`](../../../scripts/fernziel/boden/pruefe_abgleich.py) (eigene Formelauswertung, Abgeschlossenheit) | 0 Fehler | 0 Fehler | bestanden |
| Negativkontrolle: Zeile `(4,12,9)` entfernt bzw. `(4,6,4)` auf 279 gesetzt | Fehler | 2 bzw. 3 Fehler, Exit 1 | bestanden |
| Wiederholung Hauptlauf | byte-gleich | byte-gleich | bestanden |

## Lauf (Pflichtfelder `AGENTS.md` §2)

- **Datum/Phase:** 08.12.2026, Fernziel, Vorbereitung R3/R4-Manuskript. **Lauf-ID** `BODEN-ABGLEICH`.
- **Zielzellen:** alle `CA(N; t, k, v)` in `ca-tools/table/lower_bounds.csv` (`t = 2 … 6`, `v ≤ 25`; `v = 2`: `t ≤ 10`), 4 546 302 Zellen.
- **Modus:** exakte Auswertung bekannter Formeln und Fortpflanzung (R2, Monotonie in `k`); keine Suche, kein Zufall, kein Seed.
- **Hardware:** Cloud-Container, Intel Xeon 2,30 GHz, 4 Threads (genutzt 1), Python 3.13.
- **Laufzeit:** Hauptlauf rund 1 s (dreimal), Zweitprüfung unter 0,1 s; Klonen von ca-tools rund 3 min. Gesamt (mit Lesen und Dokumentation) unter 2 h. Durchsatz: entfällt.
- **Bestwert:** größte direkte Differenz `CAN(6, 9, 7) ≥ 119214` (+1565, R2-K); größte relative: `CAN(4, 6, 4) ≥ 278` (+21 gegen 257).
- **Belegart:** Rechnung exakt, zweifach geprüft; die Schranken tragen die Belegart ihrer Quelle (Spalte `status`).

## Reproduktion

```bash
git clone https://github.com/chrispbsmolen/ca-tools && git -C ca-tools checkout ea7b0e22fb7759b5b4db332caa19c1cf6cdd4f96
python3 scripts/fernziel/boden/boden_abgleich.py ca-tools
python3 scripts/fernziel/boden/pruefe_abgleich.py ca-tools docs/fernziel/boden/BODEN_ABGLEICH.csv
```

| Datei | SHA-256 |
|---|---|
| `table/lower_bounds.csv` (ca-tools `ea7b0e2`) | `412b4c29c8ed58531242693e6724a898abd963b67828a5d2c75d5bd665d236ca` |
| `table/ca_frame.csv` (ca-tools `ea7b0e2`) | `52b415beca5d905c4523c2aa5af0ca5b43c1e8edfd55d66c68f9e339839212f6` |
| `scripts/fernziel/boden/boden_abgleich.py` | `f229a3572a64bfdace2e74d319690014c89ebdebba7573d1a4aaf1cf5351f241` |
| `scripts/fernziel/boden/pruefe_abgleich.py` | `ac3e5fc00725a5e96590a2222456a30bd112e3f5d16638a399b732f9fa68e7c0` |
| [`BODEN_ABGLEICH.csv`](BODEN_ABGLEICH.csv) | `08321f7a778ef76d76fe1f0ccff527d211b1396b86ad8e7a14304edba83ed58c` |
| [`lauf.txt`](lauf.txt) | `704964ac93f067de24ad7872ec7edeec5b88505f30723d3c0a6da4ce5e388487` |

## Hinweise

- `ca-tools` rechnet R2 selbst. Werden die direkten Zeilen übernommen, entstehen die abgeleiteten dort automatisch. Für ein Issue genügen also die 18 direkten Zellen (bzw. die Sätze dahinter).
- Die Zelle `(3, 9, 7)` hängt an Literatur (Hall 1953: jede Ebene der Ordnung 7 ist desarguessch; BBFT Thm. 6). Die Zelle `(3, 23, 21)` an Bruck–Ryser und Füredi.
- B2 gilt ohne Körper (`q = 6`: `CAN(6, 8, 6) ≥ 48501`).

## Nachtrag 08.12.2026: A3/M6 (Freigabe Justus)

Mit dem exakten `ρ_q = 1` aus A3 ([Abnahme](../R3_TQ_RHO_EXAKT_ABNAHME_CLAUDE.md)) gibt die M6-Formel größere Werte als B2 auf der Diagonale `t = q`, `k = q + 2`:

| `t` | `k` | `v` | bisher eigener Wert (B2) | neu (A3/M6) | ca-tools-Boden | Status |
|---:|---:|---:|---:|---:|---:|---|
| 4 | 6 | 4 | 278 | **285** (+7) | 257 (R13) | B (`ρ_4` unabhängig bestätigt) |
| 5 | 7 | 5 | 3295 | **3372** (+77) | 3126 (R13) | B (`ρ_5` unabhängig bestätigt) |
| 6 | 8 | 6 | 48501 | **49410** (+909) | 47952 (R2) | B− (`ρ_6` einfach gerechnet) |

Folgerungen über Monotonie in `k` (`k > q + 2`) und die R2-Fortpflanzung sind hier nicht neu gerechnet. Das geschieht beim nächsten Lauf von `boden_abgleich.py`, vor einem Issue ohnehin Pflicht; dafür wird A3/M6 als Quelle eingetragen.
