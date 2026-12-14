# SDP-RESTMENGE-2: exakte Zertifikate, Messpunkte `q = 8, 9`, Duale (`docs/fernziel/messung/SDP_RESTMENGE_2.md`)

> **Befund.**
> - **Teil 1, exakt rational:** Alle Schranken aus SDP-RESTMENGE halten der exakten Nachrechnung stand: `q = 5` FC, FD, zufällig je **`M ≤ 11`**, `q = 7` FC **`M ≤ 23`** (exakte Schranke `457079897286119320486590184197/19807040628566084398385987584 = 23,0766375…`). Dazu exakt: `q = 4` FC `M ≤ 8` (= wahres `M`), `q = 9` FC `M ≤ 27` (= wahres `M`), `q = 8` FC **`M ≤ 32`** (statt LP 48).
> - **Teil 2:** `q = 9` FC: LP 27,000000, SDP **27,000000** = Prüfwert, bestanden. `q = 8` FC: LP 48,551724, SDP **32,429726** (`0,507 q²`), bester Fund 16. `q = 11` FC: nicht gelaufen (Speicher; untere Schätzung ≥ 1,1·10¹⁰ Nichtnullen, ≥ 755 GiB).
> - **SDP/`q²`:** 0,50 (`q = 4`), 0,46 (`q = 5`), 0,47 (`q = 7`), 0,51 (`q = 8`), 0,33 (`q = 9`). Bei `q = 4` und `q = 9` ist die SDP scharf (= `M`).
> - **Teil 3:** Duale (`λ` je linearer Bedingung, `Y` je `G`-Bahn mit Invarianten) für `q = 4, 5, 7` FC als CSV.
> - Kein Array, kein Treffer, nichts eingereicht.

- **Datum / Phase:** 10.12.2026, R3/R4, Korang-Leiter (`TQ-KORANG`). Auftrag: [`AUFTRAG_SDP_RESTMENGE_2.md`](../auftraege/AUFTRAG_SDP_RESTMENGE_2.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/great-thompson-7z4fpj`, Basis `main @ 7f47e0f`.
- **Lauf-ID:** `SDP-RESTMENGE-2`.
- **Zielzelle:** keine Array-Zelle. Gegenstand wie in [`SDP_RESTMENGE.md`](SDP_RESTMENGE.md): `M(Λ)` = größtes `#R ⊆ F_q^4` mit `(R − R) ∩ K ⊆ {0}`.
- **Modus / Algorithmus:** Drei-Punkt-SDP aus SDP-RESTMENGE (Stufe „LP + M3“, M4 am Optimum geprüft), blockreduziert; Löser Clarabel 0.11.1 bzw. SCS 3.3.2; danach exakt rationales duales Zertifikat (§1).
- **Version:** Python 3.13, numpy 2.5.3, scipy 1.18.1, Clarabel 0.11.1, SCS 3.3.2 (`pip install clarabel==0.11.1 scs==3.3.2`).
- **Parameter / Seed:** wie SDP-RESTMENGE (Clarabel `1e-9`, bei `q = 5` FC mit M4 `1e-8`; SCS `cpu_dense`, `q = 5` zufällig `1e-7`, `q = 7, 8` `1e-6` mit Zeitgrenze 3000 s, `q = 9` `1e-7`). Seeds nur in der Blockdiagonalisierung (1, Prüfmatrix 7) und der Stichprobe im exakten Prüfer (11). `λ`-Raster `2^{-40}`.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 Kerne, 15,7 GiB, ohne Swap. Bis zu drei Prozesse gleichzeitig (§5).
- **Zeit:** Beginn 08:54 UTC, Ende 09:51 UTC (Wandzeit rund 57 min von höchstens 4 h). Teil 1 08:54–09:46 UTC.
- **Durchsatz:** `moves/sec` entfällt (keine lokale Suche).
- **Bestwert:** Tabelle §3; `unc`/Orbits entfallen.
- **Belegart:** exakte Zertifikate (Schranken `M ≤ …`): **Rechnung, exakt rational** (Prüfung ohne Gleitkomma, §1). SDP- und LP-Werte: **numerisch** (Löserausgabe). Die Dual-CSV (Teil 3): numerische Löserausgabe.

## 1. Exaktes Zertifikat (Teil 1)

[`zertifikat_exakt.py`](../../../scripts/fernziel/sdp_restmenge/zertifikat_exakt.py). Ungleichung wie [`SDP_RESTMENGE.md`](SDP_RESTMENGE.md) §5: Für jede Packung `R` ist `x` = `G`-Mittel von `(g, T)` zulässig mit `0 ≤ x ≤ 1`, `Gx ≤ h` und `M3(x) ⪰ 0` (ggf. `M4(x) ⪰ 0`). Für `λ ≥ 0`, `Y ⪰ 0`:

`m ≤ 1 + λᵀh + ⟨Y, C⟩ + Σ_v max(r_v, 0)`, `r_v = w_v − (Gᵀλ)_v + ⟨Y, E_v⟩`.

Exakte Fassung:
- `λ_i = max(0, round(2^40 λ_i^num)) / 2^40`.
- `L = V·diag(√max(ev, 0))` aus der numerischen Dualmatrix (zurückgerechnet aus den Blöcken), `L_int = round(2^s L)` mit `s` so, dass `|L_int| < 2^52` (`s = 49` bei `q = 5`, `s = 52` bei `q = 9`; je Fall in `laeufe2.jsonl`). `Y = L_int L_intᵀ / 4^s` ist eine Gram-Matrix, also exakt PSD.
- Zeilen von `G` exakt: Schranken- und Ordnungszeilen haben Einträge `±1`, die Fourier-Zeilen (projektive Hyperebenen `H_u`) werden als Brüche neu berechnet (`−#(Bahn ∩ H_u) + #(Bahn ∖ H_u)/(q−1)`) und gegen die Gleitkommazeilen des Lösers abgeglichen (gleiche Reihenfolge). `E_v`, `C` sind 0/1-Matrizen mit ganzzahligen Koeffizienten (geprüft).
- `L_int L_intᵀ` exakt: Zerlegung `L_int = Σ_k D_k 2^{wk}` mit balancierten Ziffern `|D_k| ≤ 2^{w−1}`; `D_i D_jᵀ` in `float64` ist exakt, weil jedes Produkt und jede Teilsumme eine ganze Zahl vom Betrag `≤ r·2^{2w−2} ≤ 2^53` ist (`r` = Spaltenzahl von `L`, `w = ⌊(55 − ⌈log₂ r⌉)/2⌋`, vorab per `assert` geprüft; `w = 23` bei `r ≤ 512`, sonst 22). Summen je Label in `int64`, getrennt nach oberen und unteren 32 Bit (Termzahl `< 2^31`, kein Überlauf), Zusammensetzen mit Python-Integern. `Gᵀλ`, `λᵀh` und die Schlussrechnung mit `fractions.Fraction`.
- Kontrollen: 300 zufällige Einträge und die ganze Zeile 0 von `L_int L_intᵀ` mit Python-Integern nachgerechnet (Feld `stichprobe`); Abweichung zur Gleitkommarechnung (Feld `abw_float`, nur zur Plausibilität, `≤ 7·10⁻¹³`).
- Ergebnis je Fall als Bruch (`bound_num/bound_den` in [`sdp_restmenge_2/laeufe2.jsonl`](sdp_restmenge_2/laeufe2.jsonl)), dazu das Abrunden. Eine Schranke gilt nur, wenn diese Rechnung sie bestätigt.

| Fall | Matrizen | Löser | exakte Schranke (gerundet) | `M ≤` | Prüfzeit | Gleitkomma-Zertifikat (RESTMENGE bzw. hier) |
|---|---|---|---:|---:|---:|---:|
| `q = 4` FC | M3 | Clarabel | 8,000003 | **8** | 0,0 s | – (neu; = wahres `M`) |
| `q = 5` FC | M3 | Clarabel | 11,466022 | **11** | 0,1 s | 11,466022 (hier); RESTMENGE 11,46583 (mit M4) |
| `q = 5` FC | M3 + M4 | Clarabel | 11,465829 | **11** | 0,3 s | 11,465829 |
| `q = 5` FD | M3 | Clarabel | 11,314463 | **11** | 0,1 s | 11,314463; RESTMENGE 11,31442 |
| `q = 5` zufällig | M3 | SCS | 11,790334 | **11** | 0,1 s | 11,790334; RESTMENGE 11,79032 |
| `q = 7` FC | M3 | SCS | 23,076638 | **23** | 7,5 s | 23,076638; RESTMENGE 23,07963 |
| `q = 8` FC | M3 (Frobenius) | SCS | 32,434690 | **32** | 2,0 s | 32,434690 |
| `q = 9` FC | M3 (Frobenius) | SCS | 27,000562 | **27** | 7,5 s | 27,000562 |

Exakte Brüche: `q = 7` FC `457079897286119320486590184197 / 19807040628566084398385987584`, `q = 8` FC `160608806556717703183395131537 / 4951760157141521099596496896 = 32,434690182860…` (aus den abgelegten Daten); alle übrigen in `laeufe2.jsonl` (`bound_num`, `bound_den`). Die Eigenzerlegung von `Y` ist bei anderer Threadzahl nicht bitgleich; die getrennte Rechnung gibt dann ein anderes, ebenso gültiges `L_int` (`q = 8`: im Lauf 32,434690182862596, aus den Daten 32,43469018286047; `q = 9`: zweimal 27,00056…). Maßgeblich ist der Bruch, den `pruefe_zertifikat.py` aus den abgelegten Daten rechnet; für `q = 4, 5, 7` ist er gleich dem im Lauf. Prüfzeit = exakte Rechnung allein (ohne Modellbau). Für `q = 7` lief der Lauf (SCS) ohne `--zertifikat-exakt`; die exakte Rechnung danach getrennt aus der `npz`-Datei (`zertifikat_exakt.py`), das Ergebnis ist im `q = 7`-Eintrag von `laeufe2.jsonl` nachgetragen (Feld `quelle`). Die `q = 7`-Zahlen stammen aus einem neuen SCS-Lauf (dieser endete `solved` nach 2491 s, SDP 23,075616), nicht aus dem RESTMENGE-Lauf (dessen Dualvektoren fehlten).

**Kontrollen des Prüfers.** Löserfreie Nachrechnung aus den abgelegten Daten (`pruefe_zertifikat.py`, Endstand des Codes) gibt für `q = 4, 5, 7, 8` jeweils `M ≤ 8, 11, 11, 11, 23, 32` mit den genannten Brüchen. `zertifikat_exakt.py` wurde während der Sitzung einmal umgebaut (Prüfteil als `certify_data` abgetrennt, Rechnung unverändert); alle Fälle sind mit dem Endstand nachgerechnet. Negativkontrolle `q = 5` FC: mit `λ = 0`, `Y = 0` liefert der Prüfer die triviale Schranke `#A = 285`, nur mit `λ` (ohne `Y`) 576,7, nur mit `Y` (`λ = 0`) 11,4659.

Die exakten Schranken stimmen mit den Gleitkomma-Zertifikaten mit Rundungsschranke (gleiche `(λ, Y)`) auf 10⁻⁹ überein; die Rundung von `λ` und `L` kostet nichts Sichtbares. Die Differenz zum SDP-Wert ist der Restterm `Σ max(r_v, 0)` (Ungenauigkeit des Lösers): `q = 5` ≤ 2·10⁻⁴, `q = 7` 1,0·10⁻³, `q = 8` 5,0·10⁻³, `q = 9` 6·10⁻⁴.

**Daten der Zertifikate.** Die gerundeten Daten (`λ`-Zähler, `L_int`, `s`) für `q = 4` und `q = 5` liegen in [`sdp_restmenge_2/zertifikate/`](sdp_restmenge_2/zertifikate/) (zusammen 1,0 MB); Prüfung ohne Löser: `python3 pruefe_zertifikat.py <zert.npz> --q 5 --lage FC`. Ebenso `q = 7` FC (2,6 MB) und `q = 8` FC (7,9 MB, mit `--frobenius` prüfen). Für `q = 9` sind sie zu groß für das Repo (`q = 9`: `L_int` 3241 × 1629, über 30 MB); der SHA-256 der Daten steht im Lauf (`sha256_daten`), die Rechnung ist mit dem Lauf reproduzierbar (§6), nicht bitgleich (SCS). Der Wert `M ≤ 27` ist dort ohnehin bekannt (`M = 27`).

## 2. Messpunkte (Teil 2)

**Speicher vorab geschätzt** ([`schaetzung.py`](../../../scripts/fernziel/sdp_restmenge/schaetzung.py), `--nur-schaetzung`): Die Kegelmatrix ist in den PSD-Zeilen praktisch dicht, `nnz ≈ nv · Σ s(s+1)/2`; SCS braucht etwa 75 Byte je Nichtnull (`q = 7`: 1,0·10⁸, 7,5 GB).

| `q` | Lage | `#A` | `|G|` | `nv` | Orbitale `A×A` | nnz | Schätzung SCS | gelaufen |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 9 | FC, linear | 3241 | 576 | 1521 | 18271 | 2,5·10⁷ | 1,9 GiB | nur Bau (Vergleich) |
| 9 | FC, + Frobenius | 3241 | 1152 | 784 | 9157 | 5,6·10⁶ | 0,4 GiB (gemessen 4,5 GB, Spitze im Modellbau) | ja (SCS; Clarabel OOM, §5) |
| 8 | FC, linear | 1968 | 49 | 6287 | 79050 | 2,6·10⁸ | 17,8 GiB | nein: passt nicht |
| 8 | FC, + Frobenius | 1968 | 147 | 2125 | 26374 | 5,6·10⁷ | 4,2 GiB | ja |
| 11 | FC | 7161 | 100 | ≥ 41 564 | ≥ 512 799 | ≥ 1,1·10¹⁰ | ≥ 755 GiB | **nicht gelaufen (Speicher)** |

**Frobenius (Änderung am Modell, nur Symmetrie).** Bei `q = 8` passt die Rechnung mit dem linearen Stabilisator nicht in den Speicher. Der Frobenius `σ: c ↦ c^p` (koordinatenweise) erhält bei `q = 4, 8, 9` FC die Spaltenmenge (geprüft im Code, `geom.frobenius_perms`). `σ` ist additiv und bildet `F_q`-Unterräume auf Unterräume ab, erhält also `K`, die Hyperebenen und die Packungen; mit `g_{σR}(σa) = g_R(a)`, `T_{σR}(σa, σb) = T_R(a, b)` ist das Mittel über die semilineare Gruppe `G ⋊ ⟨σ⟩` einer zulässigen Lösung zulässig. Die Relaxation bleibt also gültig und hat denselben Wert; nur die Zahl der Variablen sinkt (`q = 8`: 6287 → 2125). Kontrolle: `q = 4` FC mit und ohne Frobenius 8,000000; `q = 9` FC 27,000000 (Prüfwert); der `q = 9`-Zeuge (27 Punkte) ist im Frobenius-Modell zulässig (Ziel 27, lineare Verletzung 0, kleinster Blockeigenwert −6·10⁻¹², roh M3 −7·10⁻¹⁵, M4 −3·10⁻¹⁴). Ebenso der `q = 8`-Zeuge (16 Punkte, RESTMENGE): Ziel 16, lineare Verletzung 0, kleinster Blockeigenwert −1,5·10⁻¹³, roh M3 −1,7·10⁻¹⁵, M4 −1,1·10⁻¹⁴ ([Ausgabe](sdp_restmenge_2/q8_fc_frob_zeuge_ausgabe.txt)).

| `q` | Lage | LP | SDP | exakte Schranke | `M` | SDP/`q²` | LP/`q²` | Laufzeit | Speicher |
|---:|---|---:|---:|---|---|---:|---:|---:|---:|
| 9 | FC | 27,000000 | **27,000000** (SCS, `solved`; Dual 27,000000) | 27,000562 ⇒ `M ≤ 27` | 27 (exakt) | 0,333 | 0,333 | 127 s (Löser 19 s) | 4,5 GB |
| 8 | FC | 48,551724 (`1408/29`) | **32,429726** (SCS, `solved`; Dual 32,429694) | 32,434690 ⇒ **`M ≤ 32`** | `≥ 16` (bester Fund) | 0,507 | 0,759 | 1409 s (Löser 1382 s) | 4,5 GB |
| 11 | FC | – | nicht gelaufen (Speicher) | – | `≥ 16` (bester Fund) | – | – | – | Schätzung ≥ 755 GiB |

`q = 9`: Prüfwert bestanden (SDP = 27 = LP = `M`). M4 am M3-Optimum: `q = 8` strikt positiv definit (kleinster Eigenwert 0,030), also gleicher Wert für die volle SDP; `q = 9` kleinster Eigenwert −1,5·10⁻¹⁰ (numerisch 0), dort ohne Belang, weil SDP = LP = `M`.

CSV: [`sdp_restmenge_2.csv`](sdp_restmenge_2.csv) (alle Fälle, auch `q = 4, 5, 7`).

**Lesart (ohne Deutung über die Zahlen hinaus).** Bei `q = 9` FC fallen LP, SDP und `M` zusammen (27); bei `q = 4` FC SDP und `M` (8). Bei `q = 8` FC senkt die SDP die LP-Schranke von 48,55 auf 32,43 (exakt `M ≤ 32`, bisher `M ≤ 48`); der beste Fund ist 16, die Lücke bleibt Faktor 2. Die FC-Lage bei `q = 8` hat höchstens vier Spalten je Hyperebene (gerechnet), Satz H (`q + 1` komplanare Spalten ⇒ `M ≤ q²/2 = 32`) greift dort also nicht; die Übereinstimmung mit `q²/2` ist nur zahlenmäßig. Für die Ordnungsfrage `M(Λ) ≤ (1 − c) q²` liegen die Messpunkte `q = 4, 5, 7, 8, 9` alle unter `0,51 q²`; SDP/`q²` ist nicht monoton (0,50; 0,46; 0,47; 0,51; 0,33), ein Trend folgt daraus nicht.

## 3. Alle Fälle

| `q` | Lage | LP | SDP | exakt `M ≤` | `M` | SDP/`q²` |
|---:|---|---:|---:|---:|---|---:|
| 4 | FC | 9,142857 | 8,000000 | 8 | 8 (exakt) | 0,500 |
| 5 | FC | 15,909091 | 11,465819 | 11 | 9 (exakt) | 0,459 |
| 5 | FD | 15,909091 | 11,314414 | 11 | 9 (exakt) | 0,453 |
| 5 | zufällig | 16,803279 | 11,790257 | 11 | 9 (exakt) | 0,472 |
| 7 | FC | 34,428571 | 23,075616 | 23 | `≥ 13` | 0,471 |
| 8 | FC | 48,551724 | 32,429726 | 32 | `≥ 16` | 0,507 |
| 9 | FC | 27,000000 | 27,000000 | 27 | 27 (exakt) | 0,333 |
| 11 | FC | – | nicht gelaufen (Speicher) | – | `≥ 16` | – |

Laufzeiten und Spitzenspeicher je Lauf in der CSV (`q = 5` FC 3 s / 0,2 GB, FD 7 s / 0,3 GB, zufällig 946 s / 2,7 GB, `q = 7` 2538 s / 7,5 GB). LP-Werte neu gerechnet (Clarabel), gleich RESTMENGE.

## 4. Duale für die Analyse (Teil 3)

[`dual_export.py`](../../../scripts/fernziel/sdp_restmenge/dual_export.py); Dateien [`sdp_restmenge_2/dual_q4_FC.csv`](sdp_restmenge_2/dual_q4_FC.csv), [`dual_q5_FC.csv`](sdp_restmenge_2/dual_q5_FC.csv), [`dual_q7_FC.csv`](sdp_restmenge_2/dual_q7_FC.csv). Je Fall eine Datei, Spalte `art`:

- `art = lambda`: eine Zeile je linearer Bedingung (Zeilennummer im Modell, `bedeutung` z. B. `T_12 <= g_3 (g von a,b)` oder `Fourier H_u … ; Spalten in H_u: 3`, Vertreter `a`, `b` bzw. Normale `u`, Bahngröße der Variablen, `wert` = `λ`).
- `art = Y`: eine Zeile je `G`-Bahn von Paaren `(a, b) ∈ A × A` (simultane Wirkung; Bahn und transponierte Bahn zusammengefasst), Vertreter, `bahngroesse` (Zahl der geordneten Paare), `wert` = `Y_ab`, `var` = Eintrag von M3 auf der Bahn (`1`, `g_c`, `T_c`, `-` = 0), Invarianten des Vertreters: `hyp_a`, `hyp_b`, `hyp_amb` (Zahl der Spalten-Hyperebenen, d. h. Hyperebenen mit mindestens drei Spalten, durch `a`, `b`, `a − b`), `gem_sek` (eine Sekantenebene enthält `a` und `b`; für `a, b ∈ A'` stets 0, nur mit dem Nullvektor 1), `rang_ab`, `sp_in_ab` (Spalten in `⟨a, b⟩`), `rang_mit_spalte` (Häufigkeiten von `rang⟨a, b, λ_i⟩`), `rang_mit_spaltenpaar` (Häufigkeiten von `rang⟨a, b, λ_i, λ_j⟩`).
- Normierung: Ziel `max Σ_c |c| g_c = m − 1`; am Optimum `SDP − 1 ≈ λᵀh + Y_{00}`. `Y` ist innerhalb jeder Bahn konstant bis auf die Abweichung in der Tabelle.

| Fall | Lauf | Zeilen `λ` | Bahnen `A×A` (Zeilen) | `λᵀh` | `Y_00` | `1 + λᵀh + Y_00` | Abw. vom Bahnmittel | Spalten-Hyperebenen |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `q = 4` FC | Clarabel, M3 | 146 (87 mit `λ > 10⁻⁹`) | 246 (130) | 1,195210 | 5,804790 | 8,000000 | 2,9·10⁻¹⁴ | 17 |
| `q = 5` FC | Clarabel, M3 | 929 (929) | 2737 (1423) | 0,000002 | 10,465817 | 11,465819 | 2,2·10⁻¹³ | 29 |
| `q = 7` FC | SCS, M3 | 11479 (381) | 36187 (18158) | 0,000000 | 22,075600 | 23,075600 | 9,3·10⁻¹³ | 69 |

Bei `q = 5` und `q = 7` trägt `λᵀh` praktisch nichts bei; die Schranke steckt in `Y_00` (die rechte Seite der LP-Zeilen ist 1, alle anderen 0). Bei `q = 4` ist `λᵀh = 1,195`.

Hinweis zur Eindeutigkeit: Die Duale sind Löserausgaben; ist die optimale duale Lösung nicht eindeutig, liefert ein Innere-Punkte-Löser (Clarabel, `q = 4, 5`) einen Punkt im relativen Inneren der Optimalmenge, SCS (`q = 7`) einen beliebigen. Bei `q = 5` FC sind alle 929 `λ` größer als 10⁻⁹ (Innere-Punkte-Lösung), zusammen `λᵀh = 2·10⁻⁶`.

## 5. Abweichungen und Grenzen

- **Stufe.** Alle exakten Zertifikate außer `q = 5` FC (dort zusätzlich mit M4) sind für die Stufe „LP + M3“ gerechnet. Sie ist eine gültige Relaxation, also ist jede ihrer Schranken gültig; in RESTMENGE waren FC und FD mit M4 zertifiziert. Ergebnis gleich (`M ≤ 11`).
- **`q = 7` zweimal gestartet.** Der erste Lauf (08:56–09:02) wurde vom Speicherwächter beendet, weil ich parallel die `q = 8`-Schätzung mit linearer Gruppe gestartet hatte (`Model` mit allen 49 Permutationen). Neustart 09:02, ohne Ergebnis aus dem ersten Lauf. Danach laufende Prozesse geschützt, neue Läufe mit `oom_score_adj = 1000`.
- **`q = 9` erst mit Clarabel, dann SCS.** Der Clarabel-Lauf mit Zeugenprüfung (roh M4 über 6560 × 6560) wurde vom Speicherwächter beendet (bis 13,5 GB belegt neben `q = 7`); die Zeugenprüfung war schon ausgegeben ([Ausgabe](sdp_restmenge_2/q9_fc_frob_clarabel_ausgabe_oom.txt)). Wert aus dem SCS-Lauf ohne Zeugenprüfung.
- **Kein zweiter Löser** bei `q = 7, 8, 9` (Clarabel braucht bei diesen Größen mehr Speicher als frei). Für die Schranken ohne Belang: Das exakte Zertifikat gilt für jedes `(λ, Y)`.
- **Frobenius bei `q = 8, 9`** (§2): Änderung der Symmetriegruppe, nicht des Modells. Ohne sie passt `q = 8` nicht (17,8 GiB geschätzt). Dass die Erweiterung gültig ist und den Wert nicht ändert, folgt aus dem Argument in §2 (Argument, nicht gegengelesen) und ist an `q = 4` (8,000000 beide) geprüft; einen Vergleichsfall mit `M < SDP < LP` und nichttrivialem Frobenius gibt es hier nicht.
- **`q = 11` nicht gelaufen (Speicher):** untere Schätzung `nT ≥ 41 564`, Orbitale ≥ 512 799, nnz ≥ 1,1·10¹⁰ (≥ 755 GiB für SCS, ≥ 80 GiB allein für die dichten Blockmatrizen); `F_11` hat keinen Frobenius. Modell nicht gebaut.
- **Teil 3:** Duale der Stufe „LP + M3“ (kein Dual zu M4, das am Optimum nicht aktiv ist); `Y`-Bahnen unter der linearen Gruppe `G` (bei `q = 4` ohne Frobenius). „Liegen `a, b` in einer gemeinsamen Sekantenebene“ ist für `a, b ∈ A'` nach Definition von `A` stets falsch (Spalte `gem_sek` steht trotzdem da). „Rang von `⟨a, b⟩` mit den Spalten“ als zwei Häufigkeitsspalten umgesetzt (`rang_mit_spalte`, `rang_mit_spaltenpaar`); das ist meine Lesart des Auftrags.
- **Parallelbetrieb:** bis zu drei Prozesse gleichzeitig (`q = 7` mit `q = 5` zufällig, `q = 9`, `q = 8`); Laufzeiten daher nicht mit RESTMENGE vergleichbar.
- **Budget:** Wandzeit 08:54 bis 09:51 UTC (57 min) von höchstens 4 h; Teil 1 bis 09:46 (52 min, Grenze 1,5 h). Rechenzeit im längsten Strang: `q = 7` 6 min (abgebrochen) + 42 min. Reproduktion: die exakte Prüfung lief zweimal je Fall (im Lauf bzw. getrennt und löserfrei aus den Daten), sonst keine Wiederholungsläufe.

## 6. Reproduktion

```bash
pip install clarabel==0.11.1 scs==3.3.2 numpy scipy
cd scripts/fernziel/sdp_restmenge
# Teil 1
python3 sdp_restmenge.py --q 5 --lage FC --stufe sdp --nur-m3 --solver clarabel --zertifikat --zertifikat-exakt --npz q5fc.npz
python3 sdp_restmenge.py --q 5 --lage FC --stufe sdp --solver clarabel --eps 1e-8 --zertifikat --zertifikat-exakt   # mit M4
python3 sdp_restmenge.py --q 5 --lage FD --stufe sdp --nur-m3 --solver clarabel --zertifikat --zertifikat-exakt
python3 sdp_restmenge.py --q 5 --lage random --stufe sdp --nur-m3 --solver scs --scs-ls cpu_dense --time-limit 2400 \
        --zertifikat --zertifikat-exakt                                                         # ~16 min, 2,7 GB
python3 sdp_restmenge.py --q 7 --lage FC --stufe sdp --nur-m3 --solver scs --scs-ls cpu_dense --eps 1e-6 \
        --time-limit 3000 --verbose --zertifikat --npz q7fc.npz                                 # ~42 min, 7,5 GB
python3 zertifikat_exakt.py q7fc.npz                                                            # exakt, ~1 min
# Teil 2
python3 sdp_restmenge.py --q 9 --lage FC --stufe lp --solver clarabel
python3 sdp_restmenge.py --q 9 --lage FC --stufe sdp --nur-m3 --frobenius --solver scs --scs-ls cpu_dense \
        --time-limit 1800 --zertifikat --zertifikat-exakt                                       # ~2 min, 4,5 GB
python3 sdp_restmenge.py --q 8 --lage FC --stufe lp --frobenius --solver clarabel
python3 sdp_restmenge.py --q 8 --lage FC --stufe sdp --nur-m3 --frobenius --solver scs --scs-ls cpu_dense --eps 1e-6 \
        --time-limit 3000 --verbose --zertifikat --zertifikat-exakt --npz q8fc.npz              # ~24 min, 4,5 GB
python3 schaetzung.py --q 11 --lage FC                                                          # Speicherschätzung
# Teil 3
python3 sdp_restmenge.py --q 4 --lage FC --stufe sdp --nur-m3 --solver clarabel --npz q4fc.npz
python3 dual_export.py q4fc.npz dual_q4_FC.csv   # ebenso q5fc.npz, q7fc.npz
python3 tabelle2.py ../../../docs/fernziel/messung/sdp_restmenge_2/laeufe2.jsonl ../../../docs/fernziel/messung/sdp_restmenge_2.csv
```

Code-Änderungen gegenüber SDP-RESTMENGE: `sdp_restmenge.py` (Flags `--zertifikat-exakt`, `--frobenius`, `--nur-schaetzung`, `--nur-zeuge`; `--npz` speichert zusätzlich die vollen Dualmatrizen; Spitzenspeicher im Log), `geom.py` (Lagen und Zeugen `q = 4, 8, 11` FC; Primkörper `q = 11`; `frobenius_perms`); neu `zertifikat_exakt.py`, `pruefe_zertifikat.py`, `dual_export.py`, `schaetzung.py`, `tabelle2.py`. Modell, Blockreduktion und Löseraufruf unverändert. Prüfsummen (vom Repo-Wurzelverzeichnis aus, `sha256sum -c`; ohne den Bericht selbst, der danach noch ergänzt wurde): [`sdp_restmenge_2/SHA256SUMS`](sdp_restmenge_2/SHA256SUMS).

## 7. Folgerung für die Korang-Leiter

- **Teil 1:** Die Schranken aus SDP-RESTMENGE sind jetzt **exakt rational** belegt: `M ≤ 11` (`q = 5`, drei Lagen), `M ≤ 23` (`q = 7` FC). Neu exakt: `M ≤ 32` (`q = 8` FC, statt 48), `M ≤ 8` (`q = 4` FC) und `M ≤ 27` (`q = 9` FC), die letzten beiden gleich dem wahren `M`.
- **Messpunkte:** SDP/`q²` = 0,50 / 0,46 / 0,47 / 0,51 / 0,33 bei `q = 4, 5, 7, 8, 9` (FC bzw. Mittel der Lagen bei `q = 5`). Die LP liegt bei 0,57 / 0,64 / 0,70 / 0,76 / 0,33. Für eine Ordnungsaussage `M(Λ) ≤ (1 − c) q²` liegen alle gerechneten SDP-Werte unter `0,51 q²`; mehr sagen fünf Körperordnungen nicht. `q = 11` ist mit diesem Code und 15 GiB nicht erreichbar.
- **Teil 3** liefert die Vorlage für die Suche nach einer expliziten dualen Lösung; Auffälligkeit ohne Deutung: bei `q = 5, 7` liegt die Schranke fast ganz in `Y_00`, die linearen Bedingungen tragen nichts (`λᵀh ≈ 0`).
- Vorschlag (Entscheidung Justus): Abnahme der exakten Zertifikate durch Nachrechnen mit `pruefe_zertifikat.py` (Daten im Repo, Sekunden je Fall) oder eigenem Prüfer; Belegart dann **B**. Für größere `q` bräuchte es eine Formulierung ohne dichte Blockmatrizen (z. B. weitere Symmetrie oder ein analytischer Dual).
