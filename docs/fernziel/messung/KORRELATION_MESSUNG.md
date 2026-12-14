# KORRELATION-MESSUNG: wertvolle Flächen und Überschusszellen an den besten Arrays (`docs/fernziel/messung/KORRELATION_MESSUNG.md`)

- **Datum / Phase:** 09.12.2026, R3/R4 (`t = q`, `k = q + 2`), Ordnungsfrage `Δ = ω(q^{q−2})` nach Lemma Z ([Fable, Satz E](../claude/R3_TQ_SATZ_E_FABLE.md), [Abnahme](../R3_TQ_SATZ_E_ABNAHME_CLAUDE.md)). Auftrag: [`AUFTRAG_KORRELATION_MESSUNG.md`](../auftraege/AUFTRAG_KORRELATION_MESSUNG.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/korrelation-messung-1209`, Basis `main @ 3f86fa7`.
- **Lauf-ID:** `KORRELATION-MESSUNG`. **Zielzellen:** `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)`; Kontrollfall `CA(33; 3, 5, 3)` wie in [`ORDNUNG_MESSUNG.md`](ORDNUNG_MESSUNG.md).
- **Modus:** Messung an vorhandenen Arrays, keine Suche, keine Beweise. Werkzeug: [`korrelation_messung.py`](../../../scripts/fernziel/messung/korrelation_messung.py) (eigener Code, nur Standardbibliothek; nutzt `build_faces`, `fix_of` aus [`ordnung_messung.py`](../../../scripts/fernziel/messung/ordnung_messung.py) und `read_array`, `ca_missing`, `fs` aus [`satz_t_messung.py`](../../../scripts/fernziel/messung/satz_t_messung.py)), Lauf über [`run_korrelation.sh`](../../../scripts/fernziel/messung/run_korrelation.sh). Parameter: `q`, `ε ∈ {1/4, 1/3, 1/2}`. Alle Größen als exakte Brüche. Kein Seed (nichts zufällig).
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne (genutzt 1); Python 3.13.18.
- **Zeit:** Gesamtlauf 9,3 s (Gate 0 4,5 s). Zwei Gesamtläufe, alle CSV-Dateien und `korrelation_gate0.txt` byte-gleich. `moves/sec` entfällt.
- **Bestwert:** entfällt (Messung, kein Array erzeugt).
- **Belegart:** Rechnung exakt, vollständig gezählt. **Abbruchregel greift nicht:** K2 bei `q = 5` lief über alle 73 875 Zellen `x ∉ S`, ohne Stichprobe.

## Arrays

Quelle wie in [`ORDNUNG_MESSUNG.md`](ORDNUNG_MESSUNG.md): `chrispbsmolen/ca-tools` @ `0030f9bd97c2692e8de8254beb92e18f6b20a644`, Sparse-Clone von `table/arrays`, nur gelesen, kein Code aus ca-tools ausgeführt.

| Zelle | Datei | SHA-256 (= `MANIFEST.csv`) |
|---|---|---|
| `(4, 6, 4)` | `CA_340_4_6_4.txt` | `dd10b6b7…de20b` |
| `(5, 7, 5)` | `CA_4250_5_7_5.txt` | `0fb696c8…505ec` |
| `(3, 5, 3)` | `CA_33_3_6_3.txt` ohne eine Spalte | `cd9d6a68…5f297` |

- Vor der Messung mit eigenem Code (`ca_missing`) als `CA(N; q, q+2, q)` geprüft: 0 fehlende Tupel, keine doppelten Zeilen.
- Zusätzlich beide Verifier, aus dem Repo nur gelesen, `ca_verify` nach außerhalb des Repos kompiliert: Exit 0 / 0; Negativkontrolle (letzte Zeile gestrichen) Exit 1 / 1, für beide Arrays.
- `(3, 5, 3)`: alle 6 Varianten (je eine Spalte gestrichen) gerechnet, ihre CSV-Dateien sind byte-gleich.

## Begriffe und Lesarten

Wie im Auftrag und bei Fable §1, §4. Zusätzlich:
- **Gitter, Außenzone:** `G_F = A × B′`, `V(F) = ([q]∖A) × ([q]∖B′)` in der Ebene von `F`. `x ∈ V(F)` heißt: `F` ist die Fläche der Orientierung `{i, j}` durch `x`, und `x_i ∉ A`, `x_j ∉ B′`.
- **Hochtyp:** `t(x) ≥ q/2`, also `t ≥ 2` bei `q = 4` und `t ≥ 3` bei `q = 5`.
- **K2 (a):** `Σ_{t(x)≥2} (t(x)−1)·c(x) / Σ_{t(x)≥2} (t(x)−1)`. **(b):** `Σ_{x∉S} c(x) / #{x ∉ S}`.
- **K4, Anteil:** `Σ_F #{x ∈ G_F∖S : t(x) ≥ q/2} / Σ_F |G_F∖S|` über die ε-wertvollen `F`, Zellen mit Vielfachheit.

## Gate 0

Ausgabe: [`out/korrelation_gate0.txt`](../../../scripts/fernziel/messung/out/korrelation_gate0.txt). **Ergebnis: GATE0 PASSED** (39 Prüfungen, 0 Fehler).

Vorhersage für die K2-Menge (`Σ x_i ≡ 0 mod q`), von Hand:
- Jede Fläche hat `m = a = b = q`, also `|G_F∖S| = q² − q` und `V(F) = ∅`.
- Jede Gerade trifft `S` genau einmal, also `t(x) = q + 2` für alle `x ∉ S`, `n₀ = 0`, `nd − P₁ = 0`.
- `v(F)/(m − 1) = 2q/(q+2)`; `F` ist ε-wertvoll genau dann, wenn `ε ≤ 2/(q+2)`.
  - `q = 3` (`2/5`): bei `ε = 1/4, 1/3` alle 270 Flächen, bei `ε = 1/2` keine.
  - `q = 4` (`1/3`): bei `ε = 1/4` und `ε = 1/3` (Gleichheit) alle 3 840, bei `ε = 1/2` keine.

| Prüfung | Vorhersage | Messung |
|---|---|---|
| K2 `q = 3`: `v̄`, `v/(m−1)` | `6/5`, alle `6/5` | gleich |
| K2 `q = 4`: `v̄`, `v/(m−1)` | `4/3`, alle `4/3` | gleich |
| K2 `q = 3` / `4`: wertvolle Flächen bei `ε = 1/4, 1/3, 1/2` | 270, 270, 0 / 3 840, 3 840, 0; `η` 1, 1, 0 | gleich |
| K2: `c_ε`, `c_H`, `Σ D_F`, `nd − P₁` | alle 0 | gleich |
| K2: `P₁`, `n₀`, (I) | `q = 3`: 270, 0, `648 = 648`; `q = 4`: 4 608, 0, `15 360 = 15 360` | gleich |
| K2: Hochtyp-Zellen, K4-Anteil | `q = 3`: 162, `q = 4`: 3 072; Anteil 1 (bei `ε = 1/2` leer) | gleich |
| (I) an `CA(340; 4, 6, 4)` | exakt | `2 310 = 768 − 420 + 6 + 4·489` |
| (I) an `CA(4250; 5, 7, 5)` | exakt | `45 125 = 12 500 − 6 750 + 0 + 5·7 875` |
| (I) an `CA(33; 3, 5, 3)` | exakt | `120 = 54 − 24 + 0 + 3·30` |
| Negativkontrolle (I): `d + 1` statt `d` (K2 `q = 3`) | schlägt an | `648 ≠ 644` |
| Beschädigte Arrays (letzte Zeile gestrichen) | nicht abdeckend | fehlend 10 / 10 / 7 Tupel (`q = 3` / `4` / `5`) |

Eingebaute Kontrollen bei jeder Messung, alle ohne Abweichung:
- `Σ_F (m_F − 1) = Jd`; `Σ_F v(F) = Σ_{x∉S}(t − 1)_+` (zwei Rechenwege für `v̄`).
- `Σ_{x∉S} c(x) = Σ_F (q − a_F)(q − b_F)` über dieselben Flächen (K2, zweiter Rechenweg).
- `nd − P₁ = Σ_{belegte Geraden} (r − 1)` (K3-Budget, zweiter Rechenweg).
- Abgleich mit früheren Messungen: `Σ D_F` schwer 4 / 0 wie M3 in `ORDNUNG_MESSUNG.md`; Verteilung von `c_H` auf Überschusszellen (`q = 4`: 84 × 1; `q = 5`: 9 875 × 1, 375 × 2, 500 × 10) wie dort die Vielfachheit; `Σ v` schwerer Flächen `2221/6 ≈ 370,2` und `71300/3 ≈ 23 766,7` wie Fable §7; `n₀`, `qP₁` wie Fable §7.

## Kennzahlen

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| `|S|`, `d`, `Jd` | 33, 6, 60 | 340, 84, 1 260 | 4 250, 1 125, 23 625 |
| `x ∉ S` / davon Überschusszellen (`t ≥ 2`) | 210 / 120 | 3 756 / 2 116 | 73 875 / 33 250 |
| `t`-Verteilung `x ∉ S` (`t = 0, 1, 2, 3, 4, 5`) | 0, 90, 120 | 6, 1 634, 1 941, 156, 19 | 0, 40 625, 23 500, 7 750, 1 875, 125 |
| `Σ(t−1)_+` | 120 | 2 310 | 45 125 |
| `L`, `P₁`, `n₀` | 165, 30, 0 | 2 025, 489, 6 | 29 750, 7 875, 0 |
| Flächen mit `m = 2` / `m ≥ 3` | 60 / 0 | 1 059 / 100 | 12 375 / 5 500 |

## K1 — Wertverteilung

Gemessen wurde `v(F)/(m_F − 1)` für jede Fläche mit `m_F ≥ 2`, getrennt nach `m_F = 2` und `m_F ≥ 3`, dazu `η_ε` und `v̄`.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| **`v̄`** (Kontrolle) | `2` | **`11/6 ≈ 1,833`** (Soll `11/6`) | **`361/189 ≈ 1,910`** (Soll `361/189`) |
| `m = 2`: Quotient der Summen | `2` | `11639/6354 ≈ 1,832` | `233/135 ≈ 1,726` |
| `m = 2`: min / Median / max | 2 / 2 / 2 | 0 / 2 / 2 | `7/6` / `5/3` / 2 |
| `m ≥ 3`: Quotient der Summen | – | `2221/1206 ≈ 1,842` | `1426/675 ≈ 2,113` |
| `m ≥ 3`: Mittel der Quotienten | – | `6613/3600 ≈ 1,837` | `3313/1584 ≈ 2,092` |
| `m ≥ 3`: min / Median / max | – | 1 / `3/2` / `25/9 ≈ 2,78` | `7/4` / `23/12` / `55/18 ≈ 3,06` |

Verteilung in Klassen von `v/(m−1)`, Anzahl Flächen (in Klammern `Σ(m_F − 1)`):

| Klasse | `q = 4`, `m = 2` | `q = 4`, `m ≥ 3` | `q = 5`, `m = 2` | `q = 5`, `m ≥ 3` |
|---|---:|---:|---:|---:|
| `[0, q/4)` | 24 | 0 | 250 | 0 |
| `[q/4, q/3)` | 14 | 33 (66) | 3 750 | 0 |
| `[q/3, q/2)` | 305 | 18 (36) | 8 375 | 4 250 (8 500) |
| `[q/2, 3q/4)` | 716 | 49 (99) | 0 | 1 250 (2 750) |
| `[3q/4, q]` | 0 | 0 | 0 | 0 |

Exakte Werte (Wert = Anzahl Flächen):
- `q = 4`, `m = 2`: 0 = 24, 1 = 1, `7/6` = 13, `4/3` = 35, `3/2` = 30, `5/3` = 240, 2 = 716.
- `q = 4`, `m ≥ 3`: 1 = 1, `13/12` = 14, `7/6` = 4, `5/4` = 14, `4/3` = 6, `3/2` = 12, 2 = 1, `25/12` = 1, `13/6` = 2, `9/4` = 4, `7/3` = 4, `29/12` = 18, `5/2` = 9, `31/12` = 2, `8/3` = 7, `25/9` = 1.
- `q = 5`, `m = 2`: `7/6` = 250, `4/3` = 125, `7/5` = 375, `3/2` = 3 250, `5/3` = 3 750, 2 = 4 625.
- `q = 5`, `m ≥ 3`: `7/4` = 250, `107/60` = 250, `11/6` = 1 375, `28/15` = 125, `23/12` = 1 500, 2 = 250, `127/60` = 125, `13/6` = 125, `7/3` = 125, `49/20` = 125, `5/2` = 500, `38/15` = 125, `31/12` = 125, `8/3` = 125, 3 = 125, `136/45` = 125, `55/18` = 125.
- `q = 3`: alle 60 Flächen `m = 2`, Wert 2.

ε-wertvolle Flächen und `η_ε`:

| | `q = 4`, `ε = 1/4` | `1/3` | `1/2` | `q = 5`, `ε = 1/4` | `1/3` | `1/2` |
|---|---:|---:|---:|---:|---:|---:|
| wertvolle Flächen (davon `m = 2` / `m ≥ 3`) | 1 135 (1 035 / 100) | 1 088 (1 021 / 67) | 765 (716 / 49) | 17 625 (12 125 / 5 500) | 13 875 (8 375 / 5 500) | 1 250 (0 / 1 250) |
| `Σ(m_F − 1)` auf wertvollen Flächen | 1 236 | 1 156 | 815 | 23 375 | 19 625 | 2 750 |
| **`η_ε`** | `103/105 ≈ 0,981` | `289/315 ≈ 0,917` | `163/252 ≈ 0,647` | `187/189 ≈ 0,989` | `157/189 ≈ 0,831` | `22/189 ≈ 0,116` |

`q = 3`: alle 60 Flächen bei allen drei `ε` wertvoll, `η_ε = 1`.

## K2 — Außenzonen

Gemessen wurde für jede Zelle `x ∉ S` die Zahl `c_ε(x)` der ε-wertvollen und `c_H(x)` der schweren Flächen, in deren Außenzone `x` liegt, über alle Zellen ohne Stichprobe.

| | `q = 4`, `ε = 1/4` | `1/3` | `1/2` | H | `q = 5`, `ε = 1/4` | `1/3` | `1/2` | H |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Σ_F |V(F)|` | 4 290 | 4 168 | 2 912 | 150 | 130 375 | 96 625 | 4 250 | 21 250 |
| **(a)** gewichtet, Überschusszellen | `2797/2310 ≈ 1,211` | `1363/1155 ≈ 1,180` | `287/330 ≈ 0,870` | `46/1155 ≈ 0,040` | `803/361 ≈ 2,224` | `708/361 ≈ 1,961` | `22/361 ≈ 0,061` | `204/361 ≈ 0,565` |
| **(b)** ungewichtet, alle `x ∉ S` | `715/626 ≈ 1,142` | `1042/939 ≈ 1,110` | `728/939 ≈ 0,775` | `25/626 ≈ 0,040` | `1043/591 ≈ 1,765` | `773/591 ≈ 1,308` | `34/591 ≈ 0,058` | `170/591 ≈ 0,288` |
| **(c)** = (a)/(b) | **`≈ 1,060`** | **`≈ 1,063`** | **`≈ 1,122`** | **`≈ 0,997`** | **`≈ 1,260`** | **`≈ 1,499`** | **`≈ 1,059`** | **`≈ 1,965`** |
| max `c` über alle `x ∉ S` | 5 | 5 | 4 | 1 | 11 | 10 | 1 | 10 |

Exakte Quotienten (c): `q = 4`: `875461/825825`, `426619/401170`, `12833/11440`, `28796/28875`; `q = 5`: `474573/376523`, `418428/279053`, `6501/6137`, `3546/1805`.

Verteilung von `c` über die Überschusszellen (Wert: Zellen; in Klammern mit Gewicht `t − 1`):
- `q = 4`, `ε = 1/4`: 0: 399 (502), 1: 954 (1 024), 2: 579 (600), 3: 165, 4: 17, 5: 2.
- `q = 4`, `ε = 1/3`: 0: 411 (517), 1: 981 (1 048), 2: 553 (574), 3: 155, 4: 15, 5: 1.
- `q = 4`, `ε = 1/2`: 0: 674 (805), 1: 1 003 (1 063), 2: 379 (382), 3: 58, 4: 2.
- `q = 4`, H: 0: 2 032 (2 218), 1: 84 (92).
- `q = 5`, `ε = 1/4`: 0: 6 000 (6 500), 1: 10 250 (13 250), 2: 5 875 (10 000), 3: 3 375 (6 000), 4: 3 375 (4 625), 5: 2 625 (3 000), 6: 375, 7: 125, 10: 1 250.
- `q = 5`, `ε = 1/3`: 0: 9 125 (9 625), 1: 9 750 (13 125), 2: 4 125 (8 750), 3: 3 500 (5 500), 4: 4 000 (5 250), 5: 1 375 (1 500), 6: 125, 9: 375, 10: 875.
- `q = 5`, `ε = 1/2`: 0: 30 875 (42 375), 1: 2 375 (2 750).
- `q = 5`, H: 0: 22 500 (24 875), 1: 9 875 (19 000), 2: 375 (750), 10: 500.
- Ohne Klammer: Gewicht gleich Zellenzahl (alle Zellen mit `t = 2`). Verteilung über alle `x ∉ S` in den CSV-Dateien.

`q = 3` (Kontrolle): (a) `1/2`, (b) `2/7`, (c) `7/4` bei allen drei `ε`; keine schwere Fläche.

## K3 — Wiederholte Geraden

Gemessen wurde `Σ_F D_F` über die ε-wertvollen und die schweren Flächen und das Budget `nd − P₁` (Summe von `r − 1` über die belegten Geraden).

| | `q = 4` | `q = 5` |
|---|---:|---:|
| **Budget `nd − P₁`** | `6·84 − 489 = 15` | `7·1 125 − 7 875 = 0` |
| `Σ D_F`, `ε = 1/4` (Flächen mit `D_F > 0`) | 28 (28) | 0 |
| `Σ D_F`, `ε = 1/3` | 28 (28) | 0 |
| `Σ D_F`, `ε = 1/2` | 10 (10) | 0 |
| `Σ D_F`, schwer | 4 (4) | 0 |
| `Σ D_F` / Budget, `ε = 1/4, 1/3, 1/2`, schwer | `28/15`, `28/15`, `2/3`, `4/15` | entfällt (Budget 0) |

`D_F` zählt eine wiederholte Gerade einmal je Fläche, in deren Außenzone ein Punkt dieser Geraden liegt; die Summe über `F` kann das Budget daher übersteigen. `q = 3`: Budget 0, alle `D_F = 0`.

## K4 — Hochtyp-Punkte

Gemessen wurde die Zahl der `x ∉ S` mit `t(x) ≥ q/2` und der Anteil solcher Zellen an den Gitterzellen `Σ |G_F∖S|` der ε-wertvollen Flächen.

| | `q = 4` (`t ≥ 2`) | `q = 5` (`t ≥ 3`) |
|---|---:|---:|
| **Hochtyp-Zellen** | 2 116 (= alle Überschusszellen) | 9 750 |
| `ε = 1/4`: Hochtyp / Gitterzellen | 2 523 / 2 523 = **1** | 35 250 / 58 750 = **`3/5`** |
| `ε = 1/3` | 2 396 / 2 396 = **1** | 31 375 / 51 250 = **`251/410 ≈ 0,612`** |
| `ε = 1/2` | 1 732 / 1 732 = **1** | 3 500 / 9 000 = **`7/18 ≈ 0,389`** |

Bei `q = 4` ist `t ≥ q/2` dasselbe wie `t ≥ 2`; jede Gitterzelle außerhalb von `S` hat `t ≥ 2`, der Anteil ist dort 1 nach Definition. `q = 3` (`t ≥ 2`): 120 Hochtyp-Zellen, Anteil 1.

## Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table/arrays
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_korrelation.sh
```

Prüfsummen: [`out/KORRELATION_SHA256SUMS`](../../../scripts/fernziel/messung/out/KORRELATION_SHA256SUMS). Die JSON-Dateien enthalten eine Laufzeitzeile und sind nicht byte-stabil; CSV und Gate-Ausgabe sind es. CSV in diesem Ordner:
- [`korrelation_340_4_6_4.csv`](korrelation_340_4_6_4.csv) `7463a7aa…`;
- [`korrelation_4250_5_7_5.csv`](korrelation_4250_5_7_5.csv) `ffe20ba1…`;
- [`korrelation_33_3_5_3.csv`](korrelation_33_3_5_3.csv) `dc2584f7…` (Variante ohne Spalte 0; alle 6 Varianten gleich).

Skripte: `korrelation_messung.py` `50db90bd…`, `run_korrelation.sh` `915c5e4b…`.

## Abweichungen

- `(3, 5, 3)`: keine Datei für `k = 5`; gemessen `CA_33_3_6_3.txt` mit gestrichener Spalte, alle 6 Varianten gleich (wie in `ORDNUNG_MESSUNG.md`). Der Auftrag nennt nur die beiden Arrays; `q = 3` ist Kontrollfall.
- Zusätzlich zum Auftrag: Negativkontrolle für die (I)-Prüfung, zweite Rechenwege für `v̄`, K2 und das K3-Budget, Abgleich mit `ORDNUNG_MESSUNG.md` und Fable §7, Lauf beider Verifier außerhalb von `verifiers/`.
- `verifiers/`: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `test_verifiers.py` lief nicht, weil es das Binary in `verifiers/` braucht.
- Es wird kein Array erzeugt oder gemeldet.
