# R1-OBEN-EMPIRIE, Stufe 1: Bestandsaufnahme `Δ(3, q+2, q)`, ungerades `q ≤ 31` (`docs/fernziel/R1_OBEN_EMPIRIE.md`)

**Stand:** 07.12.2026, Claude Code (Cloud). Auftrag [`AUFTRAG_R1_OBEN_EMPIRIE.md`](auftraege/AUFTRAG_R1_OBEN_EMPIRIE.md), Abnahme Claude (Opus). Nur Stufe 1; Stufe 2 nach Entscheidung von Justus (07.12.) **nicht gestartet**, Ansatz geparkt (Abschnitt Abschluss). Keine Meldung nach außen. Belegart der Einordnung: C (Rechnung) bzw. D (Einschätzung), wie markiert.

## Ergebnis

- Für kein ungerades `q` von 7 bis 31 liegt der beste bekannte `Δ` unter `2,59 q²`. `Δ/q²` liegt zwischen 2,59 und 8,0; `Δ/q^{3/2}` steigt von 6,9 (`q = 7`) auf 17–35 (`q ≥ 17`). Rechnung, Belegart der Werte siehe Tabelle.
- Log-log-Anpassung `Δ ≈ C q^e` (kleinste Quadrate): alle `q = 7…31` `e = 2,47 ± 0,21`; ohne Fusion-Familie `e = 2,71 ± 0,29`; nur Fusion `e = 2,13 ± 0,58`; Teilfolge `q = 2^h − 1` (7, 15, 31) `e = 2,12`, lokal 2,26 (7→15) und 1,97 (15→31). Untergrenze `d(q)` daneben: `e = 0,99 ± 0,06`. (C)
- Der angepasste Exponent misst, **welche Bauart gewinnt**, nicht `CAN`. Jede Bauart in der Tabelle hat einen bekannten Exponenten ≥ 2: Fusion aus der nächsten Primzahlpotenz `Q > q` (`Δ ≤ Q³ − q³ ≈ 3(Q−q)q²`; die Tabelle liegt 0–4 % darunter), LIN-2D (`q^{5/2} − q^{3/2}`, nur Quadrate), Coset-Lift `M(R)` (`Δ/q³ ≈ 0,41`, eigene Listen `q = 11…31`, Anpassung `e = 2,91 ± 0,17`). Deutlich unter der Familienformel liegt nur `q = 7` (Tabu-Nachoptimierung: 127 statt 168, −25 %). (C)
- **Einschätzung (D):** Die Daten zeigen `Θ(q²)` als Stand der Bauten. Für `q^{3/2}` gibt es keinen empirischen Hinweis, aber auch keinen Gegenbeleg: Bei `q ≤ 31` ist `q^{1/2} ≤ 5,6`, und `17·q^{3/2}` träfe den Wert bei `q = 31`. Die Frage „`q^{3/2}` oder `q²`“ ist aus Tabellenwerten nicht entscheidbar; entscheidend wäre ein Bau, der an mehreren `q` unter `≈ 2,5 q²` kommt.
- Nebenprodukt: drei Standard-Fusionsarrays für die Zellen ohne Tabellenzeile, `CA(24387; 3, 29, 27)`, `CA(29789; 3, 31, 29)`, `CA(32767; 3, 33, 31)`, je beide Verifier Exit 0, Negativkontrolle Exit 1. Bekannte Bauart, kein Neuheitsanspruch, keine Meldung (ca-tools führt `t = 3` nur bis `v = 25`).

## Vergleichsstand

`chrispbsmolen/ca-tools`, `main` am Commit `79be6736658fe12270b505fba77d9ca97c8db5e0` (Commit-Zeit 07.12.2026 00:45 UTC), geholt 07.12.2026.

| Datei | SHA-256 |
|---|---|
| `table/ca_frame.csv` | `a9f47a48d98d4bc6666c278bc2e8cc15286aef31b837a32f22e6e2a45735bed5` (byte-gleich mit dem Stand von [`R1_TABELLE`](R1_TABELLE.md), `f3628a3`) |
| `table/derived.csv` | `063f31ccea4b70bee68deb19fdb99ee34281555e722c78f15da10346b37196ab` |
| `table/lower_bounds.csv` | `412b4c29c8ed58531242693e6724a898abd963b67828a5d2c75d5bd665d236ca` |

Regel: kleinstes `N` in `ca_frame.csv` oder `derived.csv` mit `t = 3`, `v = q`, `k ≥ q + 2` (CAN monoton in `k`). `derived.csv` hat für keine Zelle einen kleineren Wert. Für `q = 27, 29, 31` hat ca-tools keine Zeile; dort steht die Fusion aus diesem Lauf.

## Tabelle

`d(q)`: beste bewiesene Untergrenze aus [`data/r1_untergrenzen.csv`](../../data/r1_untergrenzen.csv) (Spalte `max`); `q = 3, 5`: ca-tools `lower_bounds.csv` (R5: 33; R15: 135). „eigene `M(R)`“: kleinste Liste in [`data/INDEX.csv`](../../data/INDEX.csv) ohne LIN-2D, `Δ = m·q − q³` (Formel, nicht in diesem Lauf ausgerollt).

| q | N | k (Quelle) | Δ | Bauart (Herkunft) | Beleg | Δ/q² | Δ/q^{3/2} | d(q) | Δ/d | eigene `M(R)`: Δ (Δ/q³) |
|---:|---:|---:|---:|---|---|---:|---:|---:|---:|---|
| 3 | 33 | 6 | 6 | NRB, Chateauneuf–Kreher | A (Tabelle); exakt | 0,67 | 1,15 | 6 | 1,0 | — |
| 5 | 165 | 8 | 40 | Spaltenerweiterung von Bais `CA(165; 3, 7, 5)` (Suche) | A (Tabelle) | 1,60 | 3,58 | 10 | 4,0 | 45 (0,36) |
| 7 | 470 | 9 | 127 | Tabu-Zeilenstreichung aus `CA(472; 3, 9, 7)` | A (Tabelle) | 2,59 | 6,86 | 11 | 11,5 | 133 (0,39) |
| 9 | 945 | 11 | 216 | LIN-2D (eigene, ca-tools `#150`) | A (Tabelle) | 2,67 | 8,00 | 17 | 12,7 | 243 (0,33) |
| 11 | 1870 | 13 | 539 | Coset-Lift `M(R)` (eigene, Phase 8) | A (Tabelle) | 4,45 | 14,77 | 17 | 31,7 | 539 (0,41) |
| 13 | 3094 | 15 | 897 | Coset-Lift `M(R)` (eigene, Phase 8) | A (Tabelle) | 5,31 | 19,14 | 23 | 39,0 | 897 (0,41) |
| 15 | 4087 | 18 | 712 | Fusion aus `Q = 16`, Nachoptimierung | A (Tabelle) | 3,16 | 12,26 | 23 | 31,0 | — |
| 17 | 6778 | 19 | 1865 | Fusion aus `Q = 19` (zweifach), Nachoptimierung | A (Tabelle) | 6,45 | 26,61 | 29 | 64,3 | 2091 (0,43) |
| 19 | 9747 | 21 | 2888 | Coset-Lift `M(R)` (eigene, Phase 8) | A (Tabelle) | 8,00 | 34,87 | 29 | 99,6 | 2888 (0,42) |
| 21 | 12117 | 23 | 2856 | Fusion aus `Q = 23` (zweifach), Nachoptimierung | A (Tabelle) | 6,48 | 29,68 | 42 | 68,0 | — |
| 23 | 15584 | 26 | 3417 | Symbol-Löschung an `OA(25³; 3, 26, 25)` | A (Tabelle) | 6,46 | 30,98 | 35 | 97,6 | 4991 (0,41) |
| 25 | 18625 | 27 | 3000 | LIN-2D (eigene, ca-tools `#150`) | A (Tabelle) | 4,80 | 24,00 | 41 | 73,2 | 4150 (0,27) |
| 27 | 24387 | 29 | 4704 | Fusion aus `Q = 29`, dieser Lauf | A (beide Verifier) | 6,45 | 33,53 | 42 | 112,0 | — |
| 29 | 29789 | 31 | 5400 | Fusion aus `Q = 31`, dieser Lauf | A (beide Verifier) | 6,42 | 34,58 | 47 | 114,9 | 10121 (0,42) |
| 31 | 32767 | 33 | 2976 | Fusion aus `Q = 32` (Hyperoval), dieser Lauf | A (beide Verifier) | 3,10 | 17,24 | 53 | 56,2 | 12245 (0,41) |

Maschinenlesbar: [`data/r1_oben_empirie.csv`](../../data/r1_oben_empirie.csv). Abweichung von älteren Angaben: [`R1_OBEN.md`](R1_OBEN.md) §1.2 führt bei `q = 23` noch 3445 (`k = 25`); seit ca-tools `t3-v23-k26-2` gilt 3417.

## Anpassung und Familien (Rechnung, C)

| Teilmenge | n | `e` | ± (Std.-Fehler) | `C` |
|---|---:|---:|---:|---:|
| alle `q = 7…31` | 13 | 2,465 | 0,207 | 1,27 |
| alle `q = 3…31` | 15 | 2,816 | 0,146 | 0,45 |
| ohne Fusion, `q = 7…31` (7, 9, 11, 13, 19, 25) | 6 | 2,709 | 0,287 | 0,71 |
| nur Fusion (15, 17, 21, 23, 27, 29, 31) | 7 | 2,127 | 0,575 | 3,53 |
| `q = 2^h − 1` (7, 15, 31; bei 7 Tabu-Wert) | 3 | 2,121 | 0,084 | 2,12 |
| nur Tabelle, `q = 7…25` | 10 | 2,733 | 0,215 | 0,65 |
| eigene `M(R)` ohne LIN-2D, `q = 11…31` | 8 | 2,905 | 0,168 | 0,52 |
| Untergrenze `d(q)`, `q = 7…31` | 13 | 0,987 | 0,056 | 1,72 |

Fusion gegen Formel `Q³ − q³`: `q = 7`: 0,75 (Tabu); 15: 0,988; 17: 0,958; 21: 0,983; 23: 0,988; 27, 29, 31: 1,000 (nur Dubletten gestrichen). Die Nachoptimierung der Tabelle holt aus Fusionsarrays also 1–4 %, außer bei `q = 7`.

Lesart:
- Die Streuung der Quotienten (`Δ/q²` springt zwischen 3,1 und 8,0) kommt vom Abstand `Q − q` zur nächsten passenden Primzahlpotenz: `Q = q + 1` (`q = 15, 31`) gibt `≈ 3q²`, `Q = q + 2` gibt `≈ 6q²`. Wo keine Fusion mit kleinem Abstand passt (`q = 11, 13, 19`), gewinnt der kubische Coset-Lift.
- Die Lücke zwischen oben und unten wächst mit `q` (Faktor 11 bei `q = 7`, 56–115 bei `q ≥ 27`); Untergrenze `Θ(q)` bis `q = 31` (K4 greift erst ab `q ≥ 81`).
- Kein Wert, keine Familie und keine Teilfolge zeigt einen Exponenten unter 2. Das ist ein Befund über die bekannten Bauten, keine Aussage über `CAN` (D).

## Arrays dieses Laufs

Erzeugt mit [`scripts/r1_oben_empirie/fusion.py`](../../scripts/r1_oben_empirie/fusion.py) (deterministisch, keine Suche): `OA(Q³; 3, Q+1, Q)` (Reed–Solomon, `Q` ungerade Primzahl) bzw. Hyperoval-`OA(32³; 3, 34, 32)`, erste `q + 2` Spalten, Symbole `s ≥ q` auf `s − q`, Dubletten gestrichen, Zeilen sortiert. Positivkontrolle des Generators: `q = 7` (`Q = 8`) gibt `N = 511`, `q = 15` (`Q = 16`) gibt `N = 4095`, wie [`R1_OBEN.md`](R1_OBEN.md) §3.1; beide Verifier Exit 0.

| Datei | SHA-256 (Klartext) | `ca_verify` | `verify_independent.py` | Negativkontrolle (letzte Zeile gestrichen) |
|---|---|---|---|---|
| `CA_24387_3_29_27.txt` | `587bb18ab03815002119e9a9ceead9de25369092046b02bfec8d779bf7b54e74` | 0 (0,04 s) | 0 (15,6 s) | 1 / 1 |
| `CA_29789_3_31_29.txt` | `63a3a320b3297512bfb598fcae0b0286971835fa3662b19772336d41fbe0ade8` | 0 (0,06 s) | 0 (25,7 s) | 1 / 1 |
| `CA_32767_3_33_31.txt` | `7f0869e97d00d564ce5d7afc6b3db504c5abc892da03ffb8a03c53d4316db7a3` | 0 (0,08 s) | 0 (38,3 s) | 1 / 1 |

Ablage: [`results/r1_oben_empirie/`](../../results/r1_oben_empirie/) gzip-komprimiert (`SHA256SUMS_plain` für den Klartext, `SHA256SUMS_gz` für die Archive), Log [`VERIFIKATION.log`](../../results/r1_oben_empirie/VERIFIKATION.log). Zweimal erzeugt, SHA-256 gleich.

## Gate

`sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `python3 verifiers/test_verifiers.py` 23/23; `git diff origin/main -- verifiers/` leer. `ca_verify` lokal mit `gcc -O3 -pthread -Wall` aus `verifiers/ca_verify.c` gebaut.

## Für Stufe 2 (vor dem OK zu klären)

1. **`solvers/ca3_search` gibt es im Repo nicht.** Vorhanden: [`solvers/r1_bauplan/ca3sa.c`](../../solvers/r1_bauplan/ca3sa.c) (C, std, Tabu/Metropolis, Checkpoint, `--freeze-rows`) und `solvers/tabu_reduce` (Rust). Vorschlag: `ca3sa.c` mit neuem Startgenerator (Einblock- und Zwei-Klassen-Wörter); Entscheidung bei Justus bzw. Auftraggeber.
2. **Vorarbeit:** [`R1_BAUPLAN_TEST`](R1_BAUPLAN_TEST.md) (04.12.) hat den gerundeten fraktionalen Zeugen bei `q = 7` schon versucht: bestes `Δ = 252` gegen Tabelle 127, Abbruch. Stufe 2 unterscheidet sich nur durch die Zwei-Klassen-Wörter und den Verzicht auf den RS-Kern.
3. **Vorab-Prüfregel (`RULES.md` §4):** Vorhersage aus dem fraktionalen Zeugen `d ≈ 4q^{3/2}`: 74 (`q = 7`), 108 (`q = 9`), 146 (`q = 11`); Tabelle 127, 216, 539. Formal ist ein Gewinn also möglich; die ganzzahlige Rundung hat bei `q = 7` aber 252 ergeben. Realistische Vorhersage (D): über der Tabelle bei `q = 7`, offen bei `q = 9, 11`.

## Lauf (Pflichtfelder `AGENTS.md` §2)

- Datum/Phase: 07.12.2026, Fernziel R1, Lauf-ID `R1-OBEN-EMPIRIE-S1`.
- Ziel: `Δ(3, q+2, q)` von oben, ungerades `q = 3…31`; Zellen `CA(N; 3, q+2, q)`.
- Modus: Tabellenauswertung, deterministische Fusion (keine Suche), Anpassung in log-log; kein Zufall, kein Seed.
- Hardware: Cloud-Container, Intel Xeon 2,30 GHz, 4 Threads.
- Laufzeit: Bau + Dual-Verifikation rund 2 min je Durchgang (zwei Durchgänge), Auswertung < 2 s; gesamt rund 4 min Rechnung. Durchsatz: entfällt.
- Bestwert: siehe Tabelle; neu im Repo `q = 27, 29, 31` (Fusion).
- Belegart: Werte A (Tabelle bzw. beide Verifier); Anpassung und Einordnung C/D.

## Reproduktion

```bash
git clone https://github.com/chrispbsmolen/ca-tools && git -C ca-tools checkout 79be6736658fe12270b505fba77d9ca97c8db5e0
gcc -O3 -pthread -Wall -o verifiers/ca_verify verifiers/ca_verify.c -lm
scripts/r1_oben_empirie/build_verify.sh /tmp/r1oe          # Arrays, beide Verifier, Negativkontrolle, Log
python3 scripts/r1_oben_empirie/bestand.py --table ca-tools/table --write
```

| Datei | SHA-256 |
|---|---|
| `scripts/r1_oben_empirie/fusion.py` | `e83f46cad697f934fc58756872a4c1bae5abd263711223c086e99920e34f795e` |
| `scripts/r1_oben_empirie/bestand.py` | `d0c10b0af69c2080e920cb4c058c37ba799bc19695c8534b1a70de28dbe05b2a` |
| `scripts/r1_oben_empirie/build_verify.sh` | `dc38fdd15e7097a6509053e5da1478502ee42551b6cd0b9d57aa75d556c78363` |
| `data/r1_oben_empirie.csv` | `902054aab836af8aa3fdab2e87c2f94af77a5fd1eedc27365a7b162284d0e342` |
| [`r1_oben_empirie/lauf_bestand.txt`](r1_oben_empirie/lauf_bestand.txt) | `db0d2f1180021adfb8fbe8255ce21498524f86a96235902a354eb06be2deec4a` |

## Abschluss (07.12.2026)

- **Entscheidung Justus: Option C.** Stufe 2 wird nicht gestartet; `R1-OBEN-EMPIRIE` ist im Register geparkt. Grund laut Entscheidung: keine belastbare Vorhersage unter der Tabelle; der Löser scheiterte am 04.12. an der Positivkontrolle.
- **Präzisierung zum Grund (aus [`R1_BAUPLAN_TEST`](R1_BAUPLAN_TEST.md) §3):** `ca3sa.c` bestand die kleinen Kontrollen (`CA(33; 3, 6, 3)`, `OA(64; 3, 6, 4)`), erreichte aber die Tabellenwerte nicht: `(3, 7, 5)` bestes 205 gegen 165, `(3, 9, 7)` bestes 689 gegen 470 aus Zufallsstart, ab dem Tabellen-Array 470 → 469 nicht (5 Lücken). Als Positivkontrolle für Stufe 2 („Tabellenwert reproduzieren“) gilt das als nicht bestanden.
- **gzip-Ablage** unter `results/r1_oben_empirie/` statt Klartext (`RULES.md` §3): von Justus akzeptiert (07.12.).
- Stufe-1-Stand gemergt mit PR `#223` (Merge `6d9f8e8`, Inhalt `ec8a341`).
- **Wiederaufnahme nur mit:** einer Bauidee, deren Vorhersage rechnerisch unter der Tabelle liegt (Vorab-Prüfregel `RULES.md` §4), und einem Löser, der `CA(470; 3, 9, 7)` reproduziert.
- Verbrauch Auftrag gesamt: rund 4 min Rechnung (Stufe 1), keine Subagenten, keine Fremdmodell-Anfragen.

**Schluss:** Der beste bekannte `Δ(3, q+2, q)` liegt für alle ungeraden `q` von 7 bis 31 bei mindestens `2,59 q²`, getragen von Bauarten mit Exponent ≥ 2; die Frage `q^{3/2}` gegen `q²` ist empirisch bei `q ≤ 31` nicht entscheidbar. Ansatz geparkt.
