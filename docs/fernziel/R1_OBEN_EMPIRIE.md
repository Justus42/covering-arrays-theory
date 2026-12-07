# R1-OBEN-EMPIRIE: Wie wächst `Δ(3, q+2, q)`? (`docs/fernziel/R1_OBEN_EMPIRIE.md`)

**Stand:** 07.12.2026, Claude Code (Cloud). Auftrag [`AUFTRAG_R1_OBEN_EMPIRIE.md`](AUFTRAG_R1_OBEN_EMPIRIE.md). **Stufe 1 abgeschlossen, Stufe 2 wartet auf OK.** Keine Meldung nach außen. Belegart der Einschätzung: C (empirisch). Kein neues Array.

## Ergebnis Stufe 1

- Kein bekannter Wert für ungerades `q ≤ 31` deutet auf `Θ(q^{3/2})`. `Δ/q^{3/2}` wächst in jeder Bauart-Familie; das Minimum über alle `q` liegt bei `q = 7` (6,86), danach nie unter 8.
- Jede Bauart hat ihren eigenen, glatten Exponenten: Fusion aus `Q = q+1` (`q = 2^h−1`) `≈ 3q²`, Fusion aus `Q = q+2` `≈ 6,45q²` (flach über `q = 17…29`), Coset-Lift Baer (`q` Quadrat) `≈ q^{5/2}`, Coset-Lift Primzahl (Phase 8) `≈ 0,41q³`.
- Der globale log-log-Exponent (2,47 über `q = 7…31`, 2,73 über die Tabelle `q = 7…25`) misst nur, wie weit die nächste Primzahlpotenz entfernt ist, kein Wachstumsgesetz. Mit festem Exponenten passt `3` besser als `2`, `2` besser als `3/2` (RSS 0,70 / 1,44 / 3,00 über die Tabelle).
- Postop-Gewinn gegen reine Fusion: 24 % bei `q = 7`, sonst 1–4 %. Die Nachoptimierung ändert den Vorfaktor wenig und nimmt mit `q` ab.
- Untergrenzen `d(q)` wachsen in diesem Bereich mit lokalem Exponenten 0,90 (S1 `≈ 2q` maßgeblich bis `q = 25`). Lücke `Δ/d`: 9 (`q = 7`) bis 115 (`q = 29`).
- Daten bis `q = 31` können `q^{3/2}` gegen `q²` asymptotisch nicht entscheiden (`√q ≤ 5,6`). Sie sagen nur: Ein Bau mit `o(q²)` müsste schon bei kleinem `q` einen Vorfaktor unter dem der Fusion haben (bei `q = 7` also `Δ < 127`); keine bekannte Bauart zeigt dahin.

## Vergleichsstand

`chrispbsmolen/ca-tools`, `main` am Commit `7da246145d16b5cbfcfa046b3e66d2cd015484ce` (Commit-Zeit 07.12.2026 05:17 UTC), geholt am 07.12.2026 per Sparse-Checkout von `table/`.

| Datei | SHA-256 |
|---|---|
| `table/ca_frame.csv` | `a9f47a48d98d4bc6666c278bc2e8cc15286aef31b837a32f22e6e2a45735bed5` (byte-gleich zum Stand von [R1_TABELLE](R1_TABELLE.md), `f3628a3`) |
| `table/derived.csv` | `063f31ccea4b70bee68deb19fdb99ee34281555e722c78f15da10346b37196ab` |
| `table/ca_table.csv` | `8c3b90ac383e11974a030097151a0c6e255538fc519bdaeac1753fd02468e5c7` |
| `table/lower_bounds.csv` | `412b4c29c8ed58531242693e6724a898abd963b67828a5d2c75d5bd665d236ca` |

Regel: kleinstes `N` mit `t = 3`, `v = q`, `k ≥ q + 2` in `ca_frame.csv`, `derived.csv`, `EXTERNAL.csv` (CAN monoton in `k`). `derived.csv` und `EXTERNAL.csv` haben für diese `q` nur Zeilen mit sehr großem `k` und nie ein kleineres `N`. `t = 3` endet in ca-tools bei `v = 25`.

## Tabelle

`Δ = N − q³`. `d(q)`: [`data/r1_untergrenzen.csv`](../../data/r1_untergrenzen.csv), Spalte `max`; bei `q = 7` gilt `d = 14` nach der Bemerkung „Order seven“ im Manuskript (Hall + BBFT, Commit `1985305`; die CSV hat noch 11).

| q | N | k | Δ | Quelle | Bauart | Δ/q² | Δ/q^{3/2} | d(q) | Δ/d |
|---:|---:|---:|---:|---|---|---:|---:|---:|---:|
| 7 | 470 | 9 | 127 | ca-tools `t3-v7-k9-3` | Tabu-Zeilenstreichung (Dwyer-Array 472) | 2,59 | 6,86 | 14 | 9,1 |
| 9 | 945 | 11 | 216 | ca-tools `t3-v9-k11-6` | Coset-Lift Baer (LIN-2D, eigene Bauart) | 2,67 | 8,00 | 17 | 12,7 |
| 11 | 1870 | 13 | 539 | ca-tools `t3-v11-k13-4` | Coset-Lift Primzahl (Phase 8) | 4,45 | 14,77 | 17 | 31,7 |
| 13 | 3094 | 15 | 897 | ca-tools `t3-v13-k15-4` | Coset-Lift Primzahl (Phase 8) | 5,31 | 19,14 | 23 | 39,0 |
| 15 | 4087 | 18 | 712 | ca-tools `t3-v15-k18-1` | Fusion `Q = 16` + postop (NCK) | 3,16 | 12,26 | 23 | 31,0 |
| 17 | 6778 | 19 | 1865 | ca-tools `t3-v17-k19-1` | Fusion `Q = 19` + postop (NCK) | 6,45 | 26,61 | 29 | 64,3 |
| 19 | 9747 | 21 | 2888 | ca-tools `t3-v19-k21-4` | Coset-Lift Primzahl (Phase 8) | 8,00 | 34,87 | 29 | 99,6 |
| 21 | 12117 | 23 | 2856 | ca-tools `t3-v21-k23-1` | Fusion `Q = 23` + postop (NCK) | 6,48 | 29,68 | 42 | 68,0 |
| 23 | 15584 | 26 | 3417 | ca-tools `t3-v23-k26-2` | Symbol-Erasure auf Zutat (`≈` Fusion `Q = 25`) | 6,46 | 30,98 | 35 | 97,6 |
| 25 | 18625 | 27 | 3000 | ca-tools `t3-v25-k27-1` | Coset-Lift Baer (LIN-2D, eigene Bauart) | 4,80 | 24,00 | 41 | 73,2 |
| 27 | 24387 | 29 | 4704 | diese Auswertung | Fusion `Q = 29` (Zeilen gezählt, kein Array geprüft) | 6,45 | 33,53 | 42 | 112,0 |
| 29 | 29789 | 31 | 5400 | diese Auswertung | Fusion `Q = 31` (Zeilen gezählt, kein Array geprüft) | 6,42 | 34,58 | 47 | 114,9 |
| 31 | 32767 | 33 | 2976 | eigen, [R1_OBEN](R1_OBEN.md) §2.1 | Fusion `Q = 32`, Hyperoval | 3,10 | 17,24 | 53 | 56,2 |

`q = 27, 29`: Bush-OA über `GF(Q)` (`Q = q + 2` prim), `q + 2` der `Q + 1` Spalten behalten, zwei Symbolpaare fusioniert (CKRS 2010, Lemma 3.1), Duplikate gestrichen; die Zeilenzahl ist ausgezählt (2 Duplikate je Fall), das Array wurde nicht ausgerollt und nicht verifiziert (Belegart C: Lemma + Zählung). `q = 31`: R1_OBEN, dort mit zwei eigenen Prüfern, nicht mit `verifiers/`.

**Eigene Bauten (Δ)**, zum Vergleich: `q = 7`: 252 (Ansatz A, `results/`), 168 (Fusion `Q = 8`); `q = 9`: 216 (LIN-2D), 288 (Phase 8); `q = 11`: 539; `q = 13`: 897; `q = 17`: 2091; `q = 19`: 2888; `q = 23`: 4991 (alle Phase 8); `q = 25`: 3000 (LIN-2D); `q = 29`: 10121 (Phase 8, `m = 1190`); `q = 31`: 2976 (Fusion), 12245 (Phase 8, `m = 1356`). Phase-8-Werte `N = m·q` aus [`PHASE8_UEBERSICHT`](../PHASE8_UEBERSICHT.md) §2 (c).

## Familien

| Familie | Punkte (q: Δ) | Exponent (log-log) | Vorfaktor |
|---|---|---:|---|
| Fusion `Q = q+1`, Tabelle/postop | 7: 127, 15: 712, 31: 2976 | 2,12 ± 0,08 | `Δ/q²` 2,59 / 3,16 / 3,10 |
| Fusion `Q = q+1`, ohne postop (`Q³ − 1 − q³`) | 7: 168, 15: 720, 31: 2976 | 1,93 ± 0,01 | `3q² + 3q` (R1_OBEN U2a) |
| Fusion `Q = q+2` | 17: 1865, 21: 2856, 23: 3417, 27: 4704, 29: 5400 | 1,99 ± 0,01 | `Δ/q²` 6,42–6,48 |
| Coset-Lift Baer (`q` Quadrat) | 9: 216, 25: 3000 | 2,58 (2 Punkte) | `Δ/q^{5/2}` 0,89 / 0,96 |
| Coset-Lift Primzahl (Phase 8) | 11, 13, 17, 19, 23, 29, 31 | 3,01 ± 0,02 | `Δ/q³` 0,405–0,426 |

Postop-Gewinn `(Fusion − Tabelle)/(Fusion − q³)`: `q = 7`: 41/168 = 0,244; `q = 15`: 8/720 = 0,011; `q = 17`: 79/1944 = 0,041; `q = 21`: 48/2904 = 0,017; `q = 23`: 39/3456 = 0,011 (Fusionszeilen `Q³ − 2` für ungerades `Q` angesetzt, gezählt bei `Q = 29, 31`).

## Anpassung `log Δ = log C + α log q`

| Punktmenge | n | α (± Std.-Fehler) | C | RSS | RSS fest `3/2` | RSS fest `2` | RSS fest `3` |
|---|---:|---|---:|---:|---:|---:|---:|
| Tabelle `q = 7…25` | 10 | 2,73 ± 0,22 | 0,65 | 0,585 | 3,00 | 1,44 | 0,70 |
| alle `q = 7…31` | 13 | 2,47 ± 0,21 | 1,27 | 1,24 | 3,68 | 1,81 | 1,99 |
| ohne Fusion/Erasure (7, 9, 11, 13, 19, 25) | 6 | 2,71 ± 0,29 | 0,71 | 0,37 | 2,00 | 0,93 | 0,46 |
| nur Fusion/Erasure (15, 17, 21, 23, 27, 29, 31) | 7 | 2,13 ± 0,58 | 3,53 | 0,74 | 0,92 | 0,75 | 1,08 |
| Untergrenzen `d(q)` | 13 | 0,90 ± 0,06 | 2,22 | 0,095 | 1,03 | 3,25 | 11,6 |

Lesart: Die Streuung kommt aus dem Wechsel der Bauart von `q` zu `q`. Innerhalb einer Familie ist der Exponent scharf bestimmt (2, 2, 5/2, 3); keine Familie liegt unter 2. Die Mischfits sind kein Wachstumsgesetz.

## Einschätzung (C)

1. Alle bekannten guten Werte stammen aus einem fast vollständigen OA-Kern (Fusion eines Bush-OA, Coset-Lift über Bush); das ist genau die Klasse, für die R1-OBEN (U5) und R1-OBEN-Q2 (U5′) `Δ ≥ Ω(q²)` bzw. `Ω(q^{7/3})` beweisen (B). Die Daten enthalten also keine Bauart außerhalb dieser Klasse, an der man `q^{3/2}` prüfen könnte. Ausnahme ist nur `q = 7` (Tabu-Nachoptimierung, 24 % unter der Fusion).
2. Für allgemeines ungerades `q` gibt es empirisch kein `O(q²)`: der Vorfaktor hängt am Abstand zur nächsten Primzahlpotenz (`Q = q+1`: 3, `Q = q+2`: 6,45; Phase 8 bei Primzahlen `Θ(q³)`). Das passt zu R1-OBEN-Q2 (offen).
3. Eine Konstruktion mit `o(q²)` ist in diesen Daten nicht in Sicht. Ob eine solche existiert, sagen die Daten nicht.

## Hinweise für Stufe 2 (Entscheidung Justus)

- **Solver:** `solvers/ca3_search` gibt es im Repo nicht und gab es nie (`git log --all`). Vorhanden ist [`solvers/r1_bauplan/ca3sa.c`](../../solvers/r1_bauplan/ca3sa.c) (C, std, Tabu/SA mit Strukturbias, `MAXK = MAXV = 16`, `MAXN = 4096`; reicht für `q = 7, 9, 11`). Vorschlag: diesen verwenden; Rust-Neubau nur auf Wunsch.
- **Vorgänger:** [R1_BAUPLAN_TEST](R1_BAUPLAN_TEST.md) (04.12.) hat bei `q = 7` die fraktionale Struktur schon ganzzahlig versucht: bestes Δ = 252; die Positivkontrolle aus Zufallsstart erreichte die Tabelle 470 nicht (bestes 689); aus dem Tabellen-Array heraus 469 mit 5 Lücken. Stufe 2 bräuchte also eine andere Startstruktur (Zwei-Halbklassen-Wörter, kein RS-Kern), sonst wiederholt sie diesen Lauf.
- **Vorab-Prüfregel** (`RULES.md` §4): Es gibt keine rechnerische Vorhersage unter der Tabelle. Stufe 2 ist ein Strukturtest (C), kein Bauauftrag; das sollte die Freigabe ausdrücklich sagen. Abbruchschwelle analog R1-BAUPLAN vorgeschlagen: Δ ≤ 0,9 · Tabelle, sonst „Heuristische Suche erfolglos“ mit Ursache.

## Lauf (Pflichtfelder `AGENTS.md` §2)

- Datum/Phase: 07.12.2026, Fernziel R1, R1-OBEN-EMPIRIE Stufe 1. Lauf-ID `R1-OBEN-EMP-S1`.
- Ziel: `Δ(3, q+2, q)`, `CA(N; 3, q+2, q)`, ungerades `q = 7 … 31` (13 Zellen), von oben (Bestandsaufnahme).
- Modus: Tabellenauswertung + Zeilenzählung der Fusion bei `q = 27, 29` (Python, std); keine Suche. Kein Zufall, kein Seed.
- Befehl: `python3 scripts/r1_oben_empirie/stufe1.py <ca-tools>/table --write`. Protokoll: [`r1_oben_empirie_stufe1_lauf.txt`](r1_oben_empirie_stufe1_lauf.txt); Daten: [`data/r1_oben_empirie_stufe1.csv`](../../data/r1_oben_empirie_stufe1.csv).
- SHA-256: Skript `fa943796f92d85b37b580e43dfaa04eaf687247f113307b27066fe9c6fc0a540`, CSV `09bd2f426706a7debff2faafd14dbd5a36f8f793a1e6b6816d5f98dba2359ca6`, Protokoll `71be1b47e1fb1b38d9a436a0afdc122105ea238d274fbc5117fa9aa90b357566`.
- Hardware: Cloud-Container, Intel Xeon @ 2,10 GHz, 4 Threads (genutzt 1), Python 3.13.
- Laufzeit: 13 s je Lauf, zweimal (CSV und Protokoll byte-gleich). Durchsatz: entfällt (keine Züge).
- Bestwert: entfällt (keine Suche). Belegart: Tabellenauswertung (Werte A aus ca-tools, `q = 27, 29` C), Einschätzung C.
- Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer, `python3 verifiers/test_verifiers.py` 23/23 (Binary lokal aus `ca_verify.c` gebaut).
