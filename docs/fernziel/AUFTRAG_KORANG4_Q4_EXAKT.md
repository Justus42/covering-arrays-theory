# Auftrag (Claude Code, Opus): KORANG4-Q4-EXAKT — Rekordfrage bei `q = 4` exakt entscheiden

**Ziel (eines):** Für jedes Kandidaten-`Λ` bei `q = 4` exakt entscheiden, ob es ein zulässiges `W ⊆ F_4^4` mit **`#W ≤ 20`** gibt. Das ergäbe `CA(16·#W; 4, 6, 4)` mit `N ≤ 320` (Tabelle: 328, ca-tools @ `e788002`).

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch von `main`, ein PR, Justus merged. Ein Durchgang. Zuerst `AGENTS.md`, `RULES.md`, `STATUS.md` lesen. `verifiers/` nur lesen. Cloud-Sitzung mit 4 Kernen: höchstens 4 Rechenprozesse gleichzeitig, auch Nachrechnungen zählen mit.

**Lesebasis:** `docs/fernziel/messung/KORANG4_SUCHE.md` (Modell, Körper, Programme A und B), `docs/fernziel/R3_TQ_KORANG4_SUCHE_2_ABNAHME_CLAUDE.md`, `docs/THEOREMS.md` §4 (K4′, Satz FA). Modell und Prüfprogramme aus `scripts/fernziel/messung/` unverändert weiterverwenden.

## Modell

Wie bisher: Variable `x_v ∈ {0,1}` für `v ∈ F_4^4`, je Ebene `U_{ij}` und Nebenklasse `F` die Bedingung `Σ_{v ∈ F} x_v ≥ 1`, `x_0 = 1`.

- **Löser:** OR-Tools CP-SAT (`pip install ortools`, Version protokollieren), 4 Worker je Prozess höchstens so, dass insgesamt 4 Kerne nicht überbucht werden.
- **Symmetrie:** Pflicht ist `x_0 = 1`. Zusätzlich den Stabilisator von `Λ` in `GL(4,4)` berechnen (Abbildungen, die die Menge der projektiven Spaltenpunkte erhalten) und seine Ordnung angeben. Nutzung freigestellt (z. B. Lex-Leader auf Erzeugern); die Wahl dokumentieren.
- **Bekannte Schranken als Schnitte erlaubt:** `Σ x ≥ 18` für jedes `Λ` (K4′), `Σ x ≥ 20` für FA (Satz FA). Beide sind B in THEOREMS.

## Gate 0 (höchstens 15 min, sonst Stopp mit Bericht)

1. `q = 3`: FB1 liefert optimal 11, FA optimal 12 (Positivkontrolle, bekannte exakte Werte).
2. `q = 4`, FA, **ohne** den FA-Schnitt: `Σ x ≤ 19` muss als **unzulässig bewiesen** werden (Satz FA). Gelingt das nicht in 15 min, ist der Löser für diese Größe zu schwach: Stopp.
3. `q = 4`, FA: Das bekannte `W` mit 22 Punkten aus `korang4_ilp_2.csv` ist zulässig (Programm B).

## Ablauf je Kandidat

1. Entscheidungsfrage **`Σ x ≤ 20`**: zulässig (Lösung) oder unzulässig (Beweis des Lösers). Höchstens 45 min.
2. Nur wenn unzulässig bewiesen: **`Σ x ≤ 21`** entscheiden, höchstens 15 min. Damit ist `min #W ∈ {21, 22}` oder `= 21` bestimmt.
3. Endet eine Stufe an der Zeitgrenze, „offen“ eintragen und weiter.

**Kandidaten in dieser Reihenfolge:** FA, FB1, FB2_3_3, FC, **BAU4** (ChatGPTs Bau, Spalten `0001 1001 2011 3011 1331 0331`, siehe `R3_TQ_KORANG4_BAU_CHATGPT.md` Anhang B), dann FD00 bis FD19 aus `korang4_kandidaten.json`. Gesamtbudget **höchstens 4 h Wandzeit**; was dann nicht gelaufen ist, als „nicht gerechnet“ eintragen.

## Bei einem Treffer (`#W ≤ 20`)

- Sofort stoppen, die übrigen Kandidaten ruhen lassen.
- `S = Λ^{-1}(W)` ausrollen (`16·#W` Zeilen, `k = 6`) und dual verifizieren: `./verifiers/ca_verify` und `verify_independent.py`, SHA-256 und Log nach `results/` (AGENTS.md §2).
- **Nichts einreichen.** Im Bericht den aktuellen Wert von `CA(N; 4, 6, 4)` in ca-tools (`main`, `table/ca_frame.csv`, Commit angeben) nennen. Die Einreichung entscheidet Justus.

## Bericht

- `docs/fernziel/messung/KORANG4_Q4_EXAKT.md` mit Pflichtfeldern nach AGENTS.md §2, CSV `korang4_q4_exakt.csv` (Kandidat, `L`, Stabilisatorordnung, Ergebnis `≤ 20` / `= 21` / `≥ 22` (bzw. `= 22`, falls eine 22er-Lösung vorliegt) / offen / nicht gerechnet, Laufzeit, Löserstatus).
- Belegart ehrlich: „unzulässig“ ist ein Beweis **des Lösers** (CP-SAT), keine Rechnung von Hand. Wo möglich, eine Unzulässigkeit zusätzlich mit HiGHS bestätigen (höchstens 15 min je Fall, zählt zum Budget).
- RUN_LOG-Kurzzeile, STATUS (unter 4.000 Zeichen), ANSAETZE `TQ-KORANG`, Verifier-Gates, HANDOVER nach RULES §5.
