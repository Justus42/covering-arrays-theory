# Auftrag (Claude Code, Opus): EXAKT-KLEIN — `m₃(3)` abschließen, dann `CAN(2,8,4)`

**Ziel:** zwei kleine exakte Werte, in dieser Reihenfolge. Teil B nur nach bestandenem Teil A oder dessen Zeitgrenze.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch von `main`, ein PR, Justus merged. Ein Durchgang. Zuerst `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. `verifiers/` nur lesen. Cloud-Sitzung mit 4 Kernen: höchstens 4 Rechenprozesse gleichzeitig. Gesamtbudget **höchstens 6 h Wandzeit** (A höchstens 2 h, B höchstens 4 h). Nichts einreichen; Meldungen nach außen entscheidet Justus.

## Teil A: `m₃(3)` exakt (`42` oder `43`)

**Lesebasis:** `docs/phase9/M3_EXAKT_KLEIN.md` §6 (Lauf `M3-EXAKT-Q3-M42`), `data/phase9_m3/q3_m42_drat.csv`, die Skripte dort (`enum_cubes_q3.cpp`, CaDiCaL/drat-trim-Kette).

- Offen sind **49 Teilfälle in 7 Teil-B-Bahnen** (Typ D/S, alle 27 Ebenen genau 14), bisher mit Timeout 45 s / 120 s. Dieselben Kodierungen unverändert mit längerem Timeout neu lösen (Vorschlag: 15 min je Fall, parallel auf 4 Kernen).
- Jedes `UNSAT` mit `drat-trim` prüfen (`s VERIFIED`), SHA-256 je Beweis in eine neue CSV.
- **Ergebnis:** alle 49 `UNSAT` ⇒ `m₃(3) = 43` (unter dem dokumentierten Vorbehalt, dass die Vollständigkeit der Würfelaufzählung für `M = 42` an `enum_cubes_q3.cpp` hängt; diesen Vorbehalt im Bericht stehen lassen). Ein `SAT` ⇒ Lösung ausrollen, mit beiden Verifiern prüfen, `m₃(3) = 42`, sofort weiter zu Teil B.
- Zeitgrenze: Anzahl offener Teilfälle melden, weiter zu Teil B.

## Teil B: `CAN(2,8,4) ∈ {21, 22}`

**Lesebasis:** `docs/fernziel/luecken/LUECKEN.md` (Kandidat K3).

**Gate 0 (höchstens 30 min, sonst Stopp):**
1. **Literaturstand.** Prüfen, ob der exakte Wert schon bekannt ist: Colbourns CA-Tabelle, ca-tools (`table/ca_frame.csv`, Commit angeben) und Kokkala, Meagher, Naserasr, Nurmela, Östergård, Stevens, „On the structure of small strength-2 covering arrays“ (J. Combin. Des. 2020) samt Nachfolgearbeiten. Ist der Wert bekannt: Stopp, Fundstelle melden.
2. **Positivkontrolle:** Mit demselben Modell einen bekannten exakten Wert reproduzieren (`CAN(2,k,4)` mit kleinerem `k`, Wert aus der Tabelle; Existenz bei `N` und Unmöglichkeit bei `N − 1`), in höchstens 20 min.

**Lauf:** Entscheidungsfrage „gibt es `CA(21; 2, 8, 4)`?“ als SAT mit Symmetriebrechung (Zeilen-, Spalten- und Symbolpermutationen; Wahl dokumentieren). Wenn sinnvoll, nach Spaltenstruktur aufteilen (z. B. Verteilung der Symbolhäufigkeiten je Spalte). `UNSAT` nur mit DRAT-Prüfung als Ergebnis werten.

- **`UNSAT`** ⇒ `CAN(2,8,4) = 22`. Im Bericht die Folgen über die ca-tools-Regel R2 nennen (`CAN(3,9,4) ≥ 88`, `CAN(4,10,4) ≥ 352`, laut LUECKEN), nicht selbst eintragen.
- **`SAT`** ⇒ Array mit beiden Verifiern prüfen, SHA-256 und Log nach `results/` (AGENTS.md §2). Nichts einreichen.
- Zeitgrenze ⇒ „offen“, mit Fortschritt (gelöste Teilfälle).

## Bericht

- `docs/fernziel/messung/EXAKT_KLEIN.md` mit Pflichtfeldern nach AGENTS.md §2, je Teil eine CSV (Fall, Status, Laufzeit, Beweis-SHA-256).
- Belegart ehrlich: `UNSAT` ist ein Beweis des Lösers mit DRAT-Prüfung, die Reduktionen sind Argumente (noch nicht gegengelesen).
- RUN_LOG-Kurzzeilen, STATUS (unter 4.000 Zeichen), ANSAETZE (`M3`, `LUECKEN`), Verifier-Gates, HANDOVER nach RULES §5.
