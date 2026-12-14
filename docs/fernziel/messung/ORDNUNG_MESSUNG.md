# ORDNUNG-MESSUNG: erste Schritte der Ideenrunde an den besten Arrays (`docs/fernziel/messung/ORDNUNG_MESSUNG.md`)

- **Datum / Phase:** 09.12.2026, R3/R4 (`t = q`, `k = q + 2`), Ideenrunde Ordnung `Δ = ω(q^{q−2})` ([Sichtung](../R3_TQ_IDEEN_ORDNUNG_SICHTUNG_CLAUDE.md)). Auftrag: [`AUFTRAG_ORDNUNG_MESSUNG.md`](../auftraege/AUFTRAG_ORDNUNG_MESSUNG.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/ordnung-messung-1209`, Basis `main @ 8d55a45`.
- **Lauf-ID:** `ORDNUNG-MESSUNG`. **Zielzellen:** `CA(340; 4, 6, 4)`, `CA(4250; 5, 7, 5)`, Kontrollfall `CA(33; 3, 5, 3)`; dazu M4 an Behrend-Schnitten `q = 9, 11`.
- **Modus:** Messung an vorhandenen Arrays, keine Suche, keine Beweise. Werkzeug: [`ordnung_messung.py`](../../../scripts/fernziel/messung/ordnung_messung.py) (eigener Code, nur Standardbibliothek; nutzt `read_array`, `ca_missing`, `sec_feats` aus [`satz_t_messung.py`](../../../scripts/fernziel/messung/satz_t_messung.py)), Lauf über [`run_ordnung.sh`](../../../scripts/fernziel/messung/run_ordnung.sh). Parameter: `q`, `ε ∈ {1/4, 1/2}`. Kein Seed (nichts zufällig).
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne (genutzt 1), 15 GiB; Python 3.13.18.
- **Zeit:** Gesamtlauf 4,7 s (Gate 0 1,1 s, `q = 5` 2,5 s, Rest unter 1 s). Zwei Gesamtläufe, alle CSV-Dateien und `ordnung_gate0.txt` byte-gleich. `moves/sec` entfällt.
- **Bestwert:** entfällt (Messung, kein Array erzeugt).
- **Belegart:** Rechnung exakt. Alle Größen vollständig gezählt, ohne Stichprobe. Die Abbruchregel (Stichprobe für M3 bei `q = 5`) greift nicht.

## Arrays

Quelle wie in [`SATZ_T_MESSUNG.md`](SATZ_T_MESSUNG.md): `chrispbsmolen/ca-tools` @ `0030f9bd97c2692e8de8254beb92e18f6b20a644`, Sparse-Clone von `table/arrays`, nur gelesen, kein Code aus ca-tools ausgeführt.

| Zelle | Datei | SHA-256 (= `MANIFEST.csv`) |
|---|---|---|
| `(4, 6, 4)` | `CA_340_4_6_4.txt` | `dd10b6b7…de20b` |
| `(5, 7, 5)` | `CA_4250_5_7_5.txt` | `0fb696c8…505ec` |
| `(3, 5, 3)` | `CA_33_3_6_3.txt` ohne eine Spalte | `cd9d6a68…5f297` |

Jedes Array wurde vor der Messung mit eigenem Code (`ca_missing`) als `CA(N; q, q+2, q)` geprüft: 0 fehlende Tupel. Zusätzlich liefen beide Verifier, aus dem Repo nur gelesen, `ca_verify` nach außerhalb des Repos kompiliert: `ca_verify` Exit 0, `verify_independent.py` Exit 0, Negativkontrolle (letzte Zeile gestrichen) jeweils Exit 1. Keine doppelten Zeilen. Für `(3, 5, 3)` sind alle 6 Varianten (je eine Spalte gestrichen) gerechnet; ihre CSV-Dateien sind byte-gleich.

## Gate 0

Ausgabe: [`out/ordnung_gate0.txt`](../../../scripts/fernziel/messung/out/ordnung_gate0.txt). **Ergebnis: GATE0 PASSED** (33 Prüfungen, 0 Fehler).

| Prüfung | Vorhersage (von Hand) | Messung |
|---|---|---|
| K2 `q = 3` (`|S| = 81`, `d = 54`): M1 mit H und H′ | alle 270 Flächen `m = a = b = 3`, also kein Z, alle H; `(z_v, h_v) = (0, 4)` für alle 405 Paare; `Σ z h = 0`; `s* = 4` | gleich |
| K2 `q = 3`: M2, beide `ε` | jede Fläche effizient; 2 430 Tripel, alle E; `s_ε = 4`; Anteil 1 | gleich |
| K2 `q = 3`: M3 | `V = ∅`; `W_F = q²(q−1)` je Fläche, Summe 4 860; `D = 0`; rechts 1 620; keine Verletzung, keine Zellen | gleich |
| K2 `q = 4` (`|S| = 1024`, `d = 768`): M1 | 3 840 Flächen, alle H, kein Z; `(0, 5)` für alle 6 144 Paare; `s* = 5` | gleich |
| K2 `q = 4`: M2 | 61 440 Tripel, alle E; `s_ε = 5`; Anteil 1 | gleich |
| K2 `q = 4`: M3 | `ΣW = 184 320`, `D = 0`, rechts 46 080, keine Zellen | gleich |
| M4 `q = 8`, `A = {0, 1}` (`C_*`) | lochfrei, partielle Permutationen, `T = 0`, `ρ = 9/4` | gleich |
| M4 Negativkontrolle `q = 9`, `A = {0, 1, 2}` (enthält 3-AP) | `T > 0` | `T = 18` |
| Beschädigte Arrays (letzte Zeile gestrichen) | nicht abdeckend | fehlend 10 / 10 / 7 Tupel (`q = 3` / `4` / `5`) |

Eingebaute Kontrollen bei jeder Messung: `Σ_{p,v} z_v = 4·#Z`, `Σ_{p,v} h_v = 2·Σ_H m_F` (M1); Tripelzahl `= (n−2)·Σ_{m_F ≥ 3} m_F` (M2); für jede schwere Fläche `Σ_{F′ parallel} m_{F′} = W_F + D_F + Σ_{p∈V} t(p)` (M3, zweiter Rechenweg). Alle ohne Abweichung.

## Lesarten

- **Z** ist `m_F = 2` wie im Auftrag; das schließt Pins (`2/2/1`) ein (`q = 4`: 24 der 1 059).
- **H** ist `min(a_F, b_F) ≥ 3q/4` exakt: `q = 3, 4` heißt `≥ 3`, `q = 5` heißt `≥ 4`.
- **Effizient** heißt `m_F ≥ 2` und `a_F b_F − m_F ≥ εq(m_F − 1)`. Singletons erfüllen die Ungleichung trivial (`0 ≥ 0`); sie zählen nicht als effizient, sonst wäre jedes Tripel E.
- `s*`, `s_ε`: Maximum über `p ∈ S` und alle Achsen `v`.
- **3-AP in `Z_q`:** `x, x+δ, x+2δ ∈ A` (mod `q`) mit `δ ≠ 0`.

## M1 — Sternbilanz (Fable 1)

Gemessen wurde für jeden Punkt `p ∈ S` und jede Achse `v` die Zahl `z_v(p)` der Z-Flächen und `h_v(p)` der H- bzw. H′-Flächen durch `p` mit `v` in der Orientierung, über alle `N·n` Paare.

| | `q = 3` | `q = 4` | `q = 5` |
|---|---:|---:|---:|
| Paare `(p, v)` | 165 | 2 040 | 29 750 |
| `#Z` / `#H` / `#H′` (Flächen) | 60 / 0 / 0 | 1 059 / 49 / 100 | 12 375 / 250 / 5 500 |
| `Jd` | 60 | 1 260 | 23 625 |
| **H:** `Σ z_v h_v` | 0 | 506 | 2 875 |
| H: Anteil mit `h_v ≥ 3` | – | 12/506 = 2,4 % | 0 |
| **H: `s*`** | 0 | 3 | 2 |
| **H′:** `Σ z_v h_v` | 0 | 969 | 30 250 |
| H′: Anteil mit `h_v ≥ 3` | – | 192/969 = 19,8 % | 14 125/30 250 = 46,7 % |
| **H′: `s*`** | 0 | 4 | 6 |

Gemeinsame Verteilung `(z_v, h_v)`, Anzahl Paare (nur Einträge `> 0`):

- `q = 3` (H = H′): `(0,0)` 45, `(2,0)` 120.
- `q = 4`, H: `(0,0)` 176, `(0,1)` 22, `(0,2)` 2, `(0,3)` 2, `(1,0)` 262, `(1,1)` 61, `(1,2)` 13, `(2,0)` 639, `(2,1)` 102, `(2,2)` 7, `(2,3)` 2, `(3,0)` 580, `(3,1)` 39, `(3,2)` 3, `(4,0)` 106, `(4,1)` 10, `(5,0)` 14.
- `q = 4`, H′: `(0,0)` 153, `(0,1)` 43, `(0,2)` 2, `(0,3)` 4, `(1,0)` 213, `(1,1)` 74, `(1,2)` 28, `(1,4)` 21, `(2,0)` 544, `(2,1)` 185, `(2,2)` 3, `(2,3)` 18, `(3,0)` 572, `(3,1)` 29, `(3,2)` 21, `(4,0)` 103, `(4,1)` 13, `(5,0)` 14.
- `q = 5`, H: `(0,0)` 6 375, `(0,1)` 500, `(1,0)` 10 625, `(1,1)` 750, `(2,0)` 4 250, `(2,1)` 250, `(2,2)` 125, `(3,0)` 1 375, `(4,0)` 2 875, `(4,1)` 125, `(5,0)` 2 125, `(5,1)` 125, `(6,0)` 250.
- `q = 5`, H′: `(0,0)` 1 250, `(0,1)` 2 625, `(0,2)` 125, `(0,4)` 2 125, `(0,5)` 625, `(0,6)` 125, `(1,0)` 7 375, `(1,1)` 1 000, `(1,2)` 500, `(1,3)` 250, `(1,4)` 1 875, `(1,5)` 375, `(2,0)` 3 125, `(2,1)` 875, `(2,2)` 125, `(2,4)` 500, `(3,0)` 1 000, `(3,1)` 125, `(3,2)` 250, `(4,0)` 1 500, `(4,1)` 1 125, `(4,2)` 375, `(5,0)` 1 750, `(5,1)` 500, `(6,0)` 250.

## M2 — W/L/E-Tripel (Fable 3)

Gemessen wurden alle Tripel `(p, F, c)` mit `m_F ≥ 3`, `p ∈ S ∩ F`, `c` außerhalb der Orientierung, eingeteilt nach den Querflächen `F_ac(p)`, `F_bc(p)`. `q = 3` hat keine Fläche mit `m_F ≥ 3` (0 Tripel).

| | `q = 4`, `ε = 1/4` | `q = 4`, `ε = 1/2` | `q = 5`, `ε = 1/4` | `q = 5`, `ε = 1/2` |
|---|---:|---:|---:|---:|
| Tripel | 1 204 | 1 204 | 83 750 | 83 750 |
| W (Anteil) | 166 (13,8 %) | 166 (13,8 %) | 11 875 (14,2 %) | 11 875 (14,2 %) |
| L (Anteil) | 64 (5,3 %) | 263 (21,8 %) | 0 | 24 000 (28,7 %) |
| E (Anteil) | 974 (80,9 %) | 775 (64,4 %) | 71 875 (85,8 %) | 47 875 (57,2 %) |
| W / L / E, gewichtet mit `m_F − 1` | 332 / 128 / 1 964 | 332 / 527 / 1 565 | 25 000 / 0 / 147 500 | 25 000 / 49 625 / 97 875 |
| effiziente Flächen (davon `m_F ≥ 3`) | 1 135 (100) | 1 084 (49) | 17 875 (5 500) | 5 500 (5 500) |
| **`s_ε`** | 5 | 5 | 6 | 6 |
| **Anteil von `Σ(m_F − 1)` in effizienten Flächen** | 1 236/1 260 = 98,1 % | 1 134/1 260 = 90,0 % | 23 625/23 625 = 100 % | 11 250/23 625 = 47,6 % |

Verteilung von `e_v(p)` über die `N·n` Paare (Wert: Anzahl):
- `q = 4`, `ε = 1/4`: 0: 156, 1: 258, 2: 644, 3: 789, 4: 136, 5: 57. `ε = 1/2`: 0: 209, 1: 277, 2: 698, 3: 690, 4: 137, 5: 29.
- `q = 5`, `ε = 1/4`: 0: 1 250, 1: 10 000, 2: 4 250, 3: 2 375, 4: 4 125, 5: 5 625, 6: 2 125. `ε = 1/2`: 0: 16 250, 1: 6 250, 2: 1 375, 3: 250, 4: 4 500, 5: 1 000, 6: 125.
- `q = 3` (beide `ε`): 0: 45, 2: 120.

## M3 — Komplement schwerer Gitter (Astra 1)

Gemessen wurde für jede Fläche mit `m_F ≥ 3` die Ungleichung `W_F + D_F + Σ_{p∈V}(t(p)−1)_+ ≥ q(q−1) − (q−a)(q−b)` und, für Zellen `p ∈ V(F)` mit `t(p) ≥ 2`, die Zahl der beanspruchenden Flächen. `q = 3`: keine schwere Fläche.

| | `q = 4` | `q = 5` |
|---|---:|---:|
| schwere Flächen | 100 | 5 500 |
| **Verletzungen** | **0** | **0** |
| kleinster Spielraum (links − rechts) / Flächen mit Gleichheit | 0 / 29 | 0 / 625 |
| Spielraum: Verteilung | 0: 29, 1: 30, 2: 19, 3: 19, 4: 3 | 0: 625, 1: 250, 2: 250, 4: 375, 5: 250, 24: 1 250, 25: 2 500 |
| `Σ_F W_F` | 1 091 | 159 250 |
| `Σ_F D_F` | 4 | 0 |
| `Σ_F Σ_{p∈V}(t(p)−1)_+` (mit Vielfachheit) | 92 | 25 500 |
| `Σ_F` rechte Seite | 1 050 | 88 750 |
| Zellen in `V`: mit Vielfachheit / verschieden | 150 / 150 | 21 250 / 14 125 |
| Zellen mit `t ≥ 2` (verschieden) | 84 | 10 750 |
| **Vielfachheit** (beanspruchende Flächen: Zellen) | 1: 84 | 1: 9 875, 2: 375, 10: 500 |
| `Σ_p (t(p)−1)_+`, jede Zelle einmal | 92 | 20 250 |
| **Verhältnis `Σ_F` rechts / `Σ_p (t−1)_+`** | 1 050/92 = 525/46 ≈ 11,41 | 88 750/20 250 = 355/81 ≈ 4,38 |

Die Summen der rechten Seite (1 050, 88 750) stimmen mit Astras Kontrollrechnung überein.

## M4 — Behrend-Kontrolle (Fable 3, Kalibrierung)

Gemessen wurde für `q = 9, 11` die größte Menge `A ⊂ Z_q` ohne 3-AP (alle Teilmengen durchsucht) und für jede solche Menge der Schnitt `C = {(x, x+a, x+2a)}` mit `sec_feats` (Definitionen von `ρ`, `Z`, `T` wie in `SATZ_T_MESSUNG.md`). CSV: [`ordnung_behrend.csv`](ordnung_behrend.csv).

| `q` | `max |A|` | Mengen dieser Größe | Beispiel `A` | `|C|` | `k` | lochfrei | alle `3q` Ebenen partielle Permutationen der Größe `|A|` | `T` | `ρ` | `3 − 3|A|/q` |
|---:|---:|---:|---|---:|---:|---|---|---:|---|---|
| 9 | 4 | 27 | `{0,1,3,4}` | 36 | 27 | ja | ja | 0 | `5/3` | `5/3` |
| 11 | 4 | 55 | `{0,1,3,4}` | 44 | 33 | ja | ja | 0 | `21/11` | `21/11` |

Alle 27 bzw. 55 größten Mengen bestehen alle vier Prüfungen.

## Reproduktion

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/chrispbsmolen/ca-tools && git -C ca-tools sparse-checkout set table/arrays
git -C ca-tools fetch --depth 1 origin 0030f9bd97c2692e8de8254beb92e18f6b20a644 && git -C ca-tools checkout 0030f9bd97c2692e8de8254beb92e18f6b20a644
CA_TOOLS=$PWD/ca-tools scripts/fernziel/messung/run_ordnung.sh
```

Prüfsummen der Ausgaben: [`out/ORDNUNG_SHA256SUMS`](../../../scripts/fernziel/messung/out/ORDNUNG_SHA256SUMS). Die JSON-Dateien enthalten eine Laufzeitzeile und sind nicht byte-stabil; CSV und Gate-Ausgabe sind es. CSV in diesem Ordner:
- [`ordnung_340_4_6_4.csv`](ordnung_340_4_6_4.csv) `e3d07164…`;
- [`ordnung_4250_5_7_5.csv`](ordnung_4250_5_7_5.csv) `b9fff7df…`;
- [`ordnung_33_3_5_3.csv`](ordnung_33_3_5_3.csv) `5fcc1eac…` (Variante ohne Spalte 0);
- [`ordnung_behrend.csv`](ordnung_behrend.csv) `c9bb4da4…`.

Skripte: `ordnung_messung.py` `312ed9be…`, `run_ordnung.sh` `8dd57ce8…`.

## Abweichungen

- `(3, 5, 3)`: keine Datei für `k = 5`; gemessen `CA_33_3_6_3.txt` mit gestrichener Spalte, alle 6 Varianten gleich (wie in `SATZ_T_MESSUNG.md`).
- „Effizient“ nur für Nichtsingletons (siehe Lesarten); der Auftrag sagt das nicht ausdrücklich.
- Zusätzlich zum Auftrag: Negativkontrolle für M4 (`A` mit 3-AP), zweiter Rechenweg für M3, Lauf beider Verifier außerhalb von `verifiers/`.
- `verifiers/`: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `test_verifiers.py` lief nicht, weil es das Binary in `verifiers/` braucht.
- Es wird kein Array erzeugt oder gemeldet.
