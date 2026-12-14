# A3: exaktes lokales Minimum `ρ_q` für `q = 4, 5, 6` (`docs/fernziel/R3_TQ_RHO_EXAKT.md`)

- **Datum / Phase:** 08.12.2026, R3/R4 (`t = q`, `k = q + 2`). Auftrag: [`AUFTRAG_R3_TQ_RHO_EXAKT.md`](auftraege/AUFTRAG_R3_TQ_RHO_EXAKT.md). Ausführung: Claude Code (Cloud), eine Sitzung, Branch `claude/r3-tq-rho-exakt-a3`, Basis `main @ d22f0c5`, vor dem Push auf `3d620c1` gesetzt (nur Registerzeilen betroffen).
- **Lauf-ID:** `TQ-RHO-EXAKT`. **Zielzellen:** `CAN(4, 6, 4)`, `CAN(5, 7, 5)`, `CAN(6, 8, 6)` über die Formel M6.
- **Zeitbudget:** höchstens 3 h; verbraucht rund 80 min Sitzung. Rechenzeit: Erstläufe (Gate 0 242 s, `q = 6` 1 233 s Wand, MILP-Versuche `q = 4` 600 s + 800 s, Rest unter 2 min), Wiederholung `q = 6` 1 094 s Wand. Keine Fremdmodell-Anfragen, keine Subagenten.
- **Art:** Rechnung mit Zertifikat (vollständige Aufzählung mit begründeten Reduktionen). Keine neuen Beweise über die Reduktionen hinaus (§2; elementare Doppelzählung und Symmetrie).

## Ergebnis

| `q` | `ρ_q` | Belegart | Minimierer (Punktliste, Zeuge) | `k` | `T_S` | `r_S` | Struktur |
|---:|---:|---|---|---:|---:|---:|---|
| 4 | **1** | zertifiziert exakt | `S_2(4)` = (0,1,1) (0,2,2) (0,3,3) (1,0,2) (2,0,3) (3,0,0) | 2 | 0 | 0 | drei Bahnen: `S_2(4)` (20 736 Mengen), `S_2'` (13 824, Beispiel (0,0,0) (0,1,1) (0,2,2) (1,0,1) (2,0,3) (3,3,1), `T = 1`) bei `k = 2`; `S_3(4)` (6 912, `T = 3`) bei `k = 3`. Alle `S_2`-artig: zwei partielle Permutationsflächen der Größe `q − 1` bzw. `q` |
| 5 | **1** | zertifiziert exakt | `S_2(5)` = (0,1,1) (0,2,2) (0,3,3) (0,4,4) (1,0,2) (2,0,3) (3,0,4) (4,0,0) | 3 | 0 | 0 | `S_2` (keine Menge mit `ρ < 1`; Liste aller Minimierer nicht erhoben) |
| 6 | **1** | zertifiziert exakt | `S_2(6)` = (0,1,1) (0,2,2) (0,3,3) (0,4,4) (0,5,5) (1,0,2) (2,0,3) (3,0,4) (4,0,5) (5,0,0) | 4 | 0 | 0 | `S_2` (keine Menge mit `ρ < 1`; Liste aller Minimierer nicht erhoben) |
| 7 | — | nicht gelaufen | — | | | | Musterlisten zu groß (§5) |

Zertifikat je `q`: Die Aufzählung findet **keine** lochfreie Menge `S` mit `ρ(S) < 1`, und `S_2(q)` erreicht `ρ = 1` (von `count_ref.py` und vom MILP mit festem `x` nachgezählt). Also ist das Optimum bei `ρ* = 1` gleich 0 und bei jedem `ρ* > 1` negativ.

**Neue Schranken nach M6** (Formel M6 aus [`R3_TQ_M3_KONSTANTE_CHATGPT.md`](R3_TQ_M3_KONSTANTE_CHATGPT.md) §2, Status B; `H_0 = 0`; Rechnung [`m6.py`](../../scripts/fernziel/rho_exakt/m6.py)):

| `q` | `ρ` bisher (`b_q`) | `Δ ≥` bisher | `CAN ≥` bisher | `ρ_q` | `Γ` | `Δ ≥` neu | `CAN(q, q+2, q) ≥` neu | ca-tools-Boden ([BODEN_ABGLEICH](boden/BODEN_ABGLEICH.md), `ea7b0e2`) | B2 (A) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 15/32 | 23 | 279 | 1 | 47/75 | **29** | **285** | 257 (R13) | 278 |
| 5 | 12/25 | 196 | 3321 | 1 | 31/54 | **247** | **3372** | 3126 (R13) | 3295 |
| 6 | 35/72 | 2192 | 48848 | 1 | 79/147 | **2754** | **49410** | 47952 (R2) | 48501 |

Gegenüber 196 / 2192 (`q = 5, 6`) steigt `Δ` um 51 / 562; gegenüber dem ca-tools-Boden liegen die Werte um 28 / 246 / 1458 höher, gegenüber B2 um 7 / 77 / 909. Status der neuen Schranken: **B** (sie erben M6; der eingesetzte Wert `ρ_q` ist Rechnung exakt). Der Abgleich gilt für `ea7b0e2`; vor einer Meldung neu gegen die dann aktuelle `lower_bounds.csv` rechnen. Nebenbei: `ρ_3 = 14/15` (Aufzählung aller `2^27` Mengen) gibt mit M6 `Δ(3, 5, 3) ≥ 5`; nicht Teil des Auftrags, nicht abgeglichen.

## 1. Was gerechnet wurde

`ρ(S) = (Z_S + (3q/n) T_S)/(qk)`, `n = q + 2`, über alle `S ⊆ [q]^3` mit allen `3q` Ebenen getroffen und `k = |S| − q ≥ 1`.

1. **MILP (Modell des Auftrags, Form A)** mit CP-SAT (OR-Tools 9.15.6755) und HiGHS (highspy 1.16.1): Gate 0 bestanden (§3), bei `q = 3` exakt. Bei `q = 4` blieb CP-SAT nach 600 s (Form A, Schranke −72) und 800 s (Form V, Schranke −54) ohne Beweis bei `ρ* = 1`. Die LP-Relaxation liegt bei −499 (Form A) bzw. −174 (Form V) statt 0. **Abweichung:** Das MILP trägt das Zertifikat nicht; es dient nur als Gate-0-Kontrolle.
2. **`enum_q4.c`:** alle `S` bei `q = 4` mit `k ≤ 5` (29 492 062 Mengen nach Reduktion, 1,5 s). Kontrolle: ohne Reduktion (`k ≤ 3`, 107 360 064 Mengen) dieselben Minima je `k`.
3. **`enum_skel.c`** (Hauptwerkzeug, `q = 3 … 6`): alle `S` mit `ρ(S) < a/b` unter den Reduktionen R1–R3 (§2). Lauf mit `a/b = 1`.

## 2. Reduktionen (Begründung)

**Identität (I).** Für `w ∉ S` sei `D(w)` die Zahl der belegten Achsgeraden durch `w`, `V_j = #{w ∉ S : D(w) = j}`, `L` die Zahl der belegten Geraden, `r_S = 3|S| − L`. Doppelzählung der Paare (Außenpunkt, belegte Gerade durch ihn) gibt `V_1 + 2V_2 + 3V_3 = qL − 3|S|`; zusammen mit `X_S = V_2 + 3V_3`, `Z_S = 3qk − X_S` (bei `e = 0`) und `T_S = V_3`:

`2qk·ρ(S) = 3(q+1)k − 3q(q−1) + q·r_S + V_1 + (3(q−2)/n)·V_3.`

Geprüft an 2.000 Zufallsmengen und allen benannten Mengen (Gate 0 (a)).

- **R1 (`k`-Schranke).** Alle Summanden rechts außer den ersten beiden sind `≥ 0`. Aus `ρ(S) < a/b` folgt `k·(3(q+1)b − 2qa) < 3q(q−1)b`, bei `a/b = 1` also `k < 3q(q−1)/(q+3)`: `q = 4, 5, 6` → `k ≤ 5, 7, 9`.
- **R2 (Achse mit kleinstem `Z_c`).** `Z_S = Z_x + Z_y + Z_z`, `Z_c = Σ δ_F` über die Ebenen der Klasse `c`, `δ_F = q(m−1) − (ab − m) ≥ 0`, sogar `δ_F ≥ δ_min(m) = (m−1)(q−m)` für `m ≤ q` und `(q+1)(m−q)` für `m ≥ q` (aus `a, b ≤ min(m, q)`). Eine Achsenvertauschung macht `x` zur Klasse mit kleinstem `Z_c`; dann `ρ(S) ≥ Z_S/(qk) ≥ 3Z_x/(qk)`, also braucht `ρ(S) < a/b` die Bedingung `3b·Z_x < a·q·k`. Singleton-Ebenen haben `δ = 0`. Am Ende wird `Z_x ≤ Z_y, Z_z` verlangt.
- **R3 (Werte-Symmetrie, nur Wertpermutationen je Achse und Vertauschung `y ↔ z`).** Nicht-Singleton-`x`-Ebenen `P_1 … P_j` zuerst, Größen absteigend, Singletons zuletzt mit aufsteigender Position (`x`-Permutation). `P_1` ist eine größte Ebene und minimal in ihrer Bahn unter `y`-Perm., `z`-Perm. und `y ↔ z`. **R3b:** Unter dem Stabilisator von `P_1` wird das Paar (Gruppenelement, Ebene der Größe `m_2`) mit kleinstem Bild gewählt; dieses Bild ist `P_2` und minimal in seiner Stabilisator-Bahn, die übrigen Ebenen gleicher Größe folgen sortiert (`P_i ≥ P_{i−1}`). Alle Größen (`Z_c`, `T`, `ρ`) sind unter diesen Abbildungen invariant.

Jede Menge mit `ρ(S) < a/b` hat also ein Bild, das die Aufzählung besucht. Ausgewertet werden `Z_y`, `Z_z` über die Ebenenformeln und `T = Σ_v |U ∩ (Zeilen(P_v) × Spalten(P_v)) \ P_v|` mit `U = ∪ P_v` (Außenpunkt mit allen drei Geraden belegt).

## 3. Gate 0

Ausgabe [`out/gate0.txt`](../../scripts/fernziel/rho_exakt/out/gate0.txt) (Seed 20261208, 1.000 Zufallsmengen je `q`). **Ergebnis: GATE0 PASSED** (242 s, alle Teile ohne Fehler).

- **(a) Modelltreue:** Für 1.000 zufällige lochfreie `S` (`q = 4` und `q = 5`) sowie `S_0`, `S_1`, `S_2`, Muster (6), `S_3(q)` (`q = 3 … 6`) stimmen `X`, `T`, `Z` (Form A) und `r`, `V_1`, `T` (Form V) aus beiden Lösern mit festem `x` mit dem Zählskript [`count_ref.py`](../../scripts/fernziel/rho_exakt/count_ref.py) überein. Es gilt Ziel(V) = 2 · Ziel(A), und Identität (I) hält. `enum_q4` (eval) stimmt mit `count_ref.py` überein.
- **(b) Positivkontrolle `q = 3`:** Die Aufzählung aller `2^27` Teilmengen ([`enum_q3.c`](../../scripts/fernziel/rho_exakt/enum_q3.c), 131 964 469 zulässige, 2 s) ergibt `ρ_3 = 14/15` (324 Minimierer). Dinkelbach mit CP-SAT und HiGHS, je Form A und Form V mit `k`-Schranke, zertifiziert ebenfalls `14/15` (Optimum −2 bzw. −4 bei `ρ* = 1`, dann 0 bei `14/15`). `enum_skel` findet ebenfalls das Minimum `14/15`.
- **(b') `q = 4`:** `enum_q4` mit Reduktion gleich Rohaufzählung (`k ≤ 3`). `enum_skel` bei Schwelle 3/2 gleich `enum_q4` je `k ≤ 5` (1, 1, 5/4, 6/5).
- **Negativkontrollen** (schlagen an): verfälschtes `X` (+1) wird erkannt; Modell ohne `T`-Term gibt einen anderen Zielwert; `enum_skel` ohne `T` (`-DBREAK_T`) meldet bei `q = 4` falsche Mengen mit `ρ < 1` (1.556 Stück, Minimum 1/2).
- **(c) Bekannte Werte:** `ρ(S_2) = 1` und `ρ(S_3(q)) = 1 + (q−4)/(q(q+2))` für `q = 3 … 8` nachgezählt.

## 4. Hauptlauf

| `q` | Werkzeug | Reduktion | `k ≤` | Mengen ausgewertet | gefunden `ρ < 1` | Laufzeit | Durchsatz |
|---:|---|---|---:|---:|---:|---:|---:|
| 4 | `enum_q4 5` | Größe, Bahn von `P_0` | 5 | 29 492 062 | 0 (Minimum 1) | 1,5 s | ≈ 2·10^7 /s |
| 4 | `enum_skel 4 1 1` | R1–R3b | 5 | 41 128 | 0 | < 1 s | |
| 5 | `enum_skel 5 1 1` | R1–R3b | 7 | 15 434 925 | 0 | 3 s | ≈ 5·10^6 /s |
| 5 | `enum_skel` ohne R3b (Vorversion) | R1–R3 | 7 | 400 542 375 | 0 | 78 s | ≈ 5·10^6 /s |
| 6 | `enum_skel 6 1 1 run p 4`, `p = 0…3` | R1–R3b | 9 | 11 474 771 484 (Summe der 4 Teile; gleich der Vorabzählung im Zählmodus) | 0 | 1 233 s Wand (längster Teil), 3 965 s CPU | ≈ 2,9·10^6 /s je Kern |

| 6 | Wiederholung nach Gate 0 (`out/repro/`) | R1–R3b | 9 | 11 474 771 484 | 0 | 1 094 s Wand | gleich |

Hardware: Intel Xeon @ 2,30 GHz, 4 Kerne, 15 GiB; `gcc 13.3.0 -O2`, Python 3.13.18. Keine Zufallsanteile im Hauptlauf (Aufzählung deterministisch).

## 5. Abweichungen und offene Punkte

- **Löser:** Das Zertifikat ist eine vollständige Aufzählung, nicht das MILP. Grund: CP-SAT bewies schon `q = 4` nicht in 800 s. HiGHS wurde bei `q ≥ 4` nicht als Hauptlöser gerechnet. Bedingung „ein Löser plus Nachzählung des Minimierers“: Aufzählung plus Nachzählung von `S_2(q)`; bei `q = 4` zwei getrennte Aufzählungen (`enum_q4`, `enum_skel`), bei `q = 5` zwei Fassungen von `enum_skel` (mit und ohne R3b).
- **Reduktionen über die Symmetrie hinaus:** R1 (aus Identität (I)) und die Schranke `3 Z_x < qk` aus R2 sind keine Symmetrien, sondern notwendige Bedingungen für `ρ(S) < 1`. Begründet in §2, (I) zusätzlich numerisch geprüft.
- **Modell:** Form V (Zielfunktion über (I)) ergänzt; nur in Gate 0 benutzt.
- **Reihenfolge:** Der erste Gate-0-Lauf (Form A, 1.000 Mengen, bestanden 16:03 UTC) lag vor allen Hauptläufen; die Kontrollen der Aufzählungswerkzeuge kamen danach hinzu, der volle Gate-0-Lauf mit allen Werkzeugen lief parallel zum `q = 6`-Lauf. Der erste `q = 6`-Lauf begann 8 min vor dem Ende des vollen Gate-0-Laufs. Das Binary ist byte-gleich mit dem danach gebauten und geprüften (`cmp`). Der Lauf wurde nach bestandenem Gate wiederholt (`out/repro/`, Abschnitt 4). Die Hauptläufe `q = 4, 5` wurden nach dem Gate neu gerechnet; die Ausgaben sind gleich. Die Wiederholung ist in allen vier Teilen bis auf die Laufzeitzeile byte-gleich (Wand 1 094 s).
- **`verifiers/`:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. `python3 verifiers/test_verifiers.py` lief **nicht**: Es braucht das Binary `verifiers/ca_verify`, und das Kompilieren in `verifiers/` wurde in dieser Sitzung blockiert. Kein Array wird erzeugt oder gemeldet.
- **Minimierer `q = 4`:** Die Rohaufzählung (`k ≤ 3`) liefert 41 472 Mengen mit `ρ = 1`. Das sind genau die Bahnen von `S_2(4)` (20 736), `S_2'` (13 824) und `S_3(4)` (6 912) ([`orbit_q4.py`](../../scripts/fernziel/rho_exakt/orbit_q4.py), [`out/orbit_q4.txt`](../../scripts/fernziel/rho_exakt/out/orbit_q4.txt)). Bei `k = 4, 5` ist das Minimum 5/4 bzw. 6/5.
- **`q = 7`:** nicht gelaufen. Bei `k ≤ 12` und `δ ≤ 27` müssten Muster bis Größe 13 in 49 Zellen gelistet werden (`C(49, 13) ≈ 2,6·10^11`).
- **Unbelegt:** ob es bei `q = 5, 6` außer `S_2` weitere Minimierer gibt; die Aufzählung lief nur mit Schwelle `< 1`.

## Reproduktion

```bash
cd scripts/fernziel/rho_exakt && ./build.sh && python3 gate0.py build 1000 > out/gate0.txt
```

```bash
cd scripts/fernziel/rho_exakt && for p in 0 1 2 3; do ./build/enum_skel 6 1 1 run $p 4 > out/skel_q6_rho1_part$p.txt & done; wait
```

Einzelläufe (aus `scripts/fernziel/rho_exakt/`, nach `./build.sh`): `./build/enum_q3`, `./build/enum_q4 5`, `./build/enum_q4 3 full`, `./build/enum_skel 4 1 1`, `./build/enum_skel 5 1 1`, `python3 m6.py`; Minimierer `q = 4`: `./build/enum_q4 3 full dump | grep rho1 > rho1.txt && python3 orbit_q4.py rho1.txt`.

Alle Ausgaben mit SHA-256 in [`out/SHA256SUMS`](../../scripts/fernziel/rho_exakt/out/SHA256SUMS).

## HANDOVER

```
HANDOVER
run: TQ-RHO-EXAKT (A3, 08.12.2026)
branch: claude/r3-tq-rho-exakt-a3 (Basis main @ 3d620c1)
commit: siehe PR (letzter Commit des Branches)
target: rho_q exakt, q = 4, 5, 6; Einsatz in M6 fuer CAN(q, q+2, q)
live_record: ca-tools-Boden @ ea7b0e2: 257 / 3126 / 47952; eigene bisher (M6, b_q): 279 / 3321 / 48848
result: rho_4 = rho_5 = rho_6 = 1 (zertifiziert exakt; Minimierer S_2(q)); rho_3 = 14/15; q = 7 nicht gelaufen
bounds: M6 mit rho_q = 1: Delta >= 29 / 247 / 2754, CAN >= 285 / 3372 / 49410 (B, erbt M6)
evidence: Aufzaehlung enum_skel (q = 6: 11 474 771 484 Mengen, 0 mit rho < 1; Repro byte-gleich); q = 4 zusaetzlich enum_q4 (+ Rohaufzaehlung k <= 3)
gate_status: GATE0 PASSED (1000 Mengen je q = 4, 5; q = 3 Positivkontrolle = 2^27-Aufzaehlung; 3 Negativkontrollen schlagen an)
verified: verifiers/ sha256sum -c 3/3, git diff main leer; test_verifiers.py nicht gelaufen (Kompilieren in verifiers/ blockiert); kein Array erzeugt
run_log (letzte 3): ABNAHME-TQ-A2B2 | ABNAHME-TQ-B3 | TQ-RHO-EXAKT
files: 20 neu (Bericht, 11 Skripte, Ausgaben) / 4 geaendert (STATUS.md, docs/ANSAETZE.md, docs/THEOREMS.md, docs/RUN_LOG.md) / geschuetzte Pfade: leer
deviations: Zertifikat per Aufzaehlung statt MILP (CP-SAT beweist q = 4 nicht in 800 s); Reduktionen R1 (k-Schranke aus Identitaet I) und R2 (3 Z_x < qk) ueber Symmetrie hinaus, begruendet; Form V zusaetzlich; erster q = 6-Lauf begann vor Ende des vollen Gate 0, nach Gate wiederholt (gleich); Budget: ~80 min Sitzung, Erstlaeufe ~65 min Rechenzeit, Repro 18 min
unverified: Vollstaendigkeit der Aufzaehlung beruht auf den Reduktionsargumenten R1-R3b (Argument, §2; I numerisch an 2000 Mengen, Reduktionen an q = 3, 4 gegen Rohaufzaehlung); Schranken erben Status B von M6
repro: cd scripts/fernziel/rho_exakt && ./build.sh && for p in 0 1 2 3; do ./build/enum_skel 6 1 1 run $p 4; done  (SHA-256 in out/SHA256SUMS; enum_skel.c 78a80882…)
decision_question: (a) Boeden 285/3372/49410 in den naechsten BODEN-ABGLEICH aufnehmen (M6 mit rho_q = 1; Tabelle 257/3126/47952); (b) q = 7 nur mit neuer Aufzaehlung (Musterlisten C(49,13)), Vorhersage nach M6 bei rho_7 = 1: CAN >= 861155 (bisher 853516)
```
