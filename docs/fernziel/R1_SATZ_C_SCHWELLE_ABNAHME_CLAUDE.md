# Abnahme R1-SATZ-C-SCHWELLE (`docs/fernziel/R1_SATZ_C_SCHWELLE_ABNAHME_CLAUDE.md`)

**Stand:** 07.12.2026, Claude (Opus), Prüfer und Orchestrator R1. Gegenstand: PR #227 (Branch `claude/determined-keller-9itjo1`), Bericht [`R1_SATZ_C_SCHWELLE.md`](R1_SATZ_C_SCHWELLE.md), Auftrag [`AUFTRAG_R1_SATZ_C_SCHWELLE.md`](auftraege/AUFTRAG_R1_SATZ_C_SCHWELLE.md).

**Urteil: angenommen.** Die obere Schranke von Satz C, `d_𝓜(q) ≤ q⌈4√q⌉`, gilt für jedes ungerade `q ≥ 3`: für `q ≤ 10⁶+1` durch exakte Rechnung, darüber durch den analytischen Beweis im Manuskript. Die Belegart des endlichen Teils ist Rechnung mit drei Implementierungen; der Längen-unabhängige Teil (Zellmassen, Budgets) ist B.

## Geprüft

| Punkt | Ergebnis |
|---|---|
| Gates | `sha256sum -c verifiers/SHA256SUMS` 3/3; `git diff` in `verifiers/`, `submission/`, `staging/` leer |
| Dritte Rechnung ([`pruefung_claude.py`](../../scripts/r1_satz_c/pruefung_claude.py), eigene Formulierung mit Cramer-Regel) | alle 5 000 CSV-Zeilen `q ≤ 10001` (SHA-256 `7b322845…`): `m`, Gewichte exakt gleich, positiv, Längen, Kopplung, Budgets `S, R, P_b, h_b` für `b ∈ {2q/3, m, m/2, 2m}`; Standardlängen für jedes ungerade `q` von 10003 bis 1000001: 0 Fehler |
| Kleinste Kopplungsreserve | `66339/65600 ≈ 1,0113` bei `q = 81` (bis 10001); im Bereich 10003…10⁶+1 mindestens `≈ 1,118` (bei `q = 10815`) |
| Budgets für beliebige Längen (Handrechnung) | `S = km ≤ km·q(q+m)/(q²+m)`; `E R = C(k,3)(1+m)/(q²+m) ≤ 2C(k,3)m/(q²+m)`; `P_b`: `(q+m)min(m,b) ≤ (q+b)m`; `h_b`: `b < m ⇒ q+m ≤ m + qm/b`. Gilt für jedes Tripel `3 ≤ L_i ≤ k`, bestätigt den Bericht §4 (ii) |
| Zellmassen | Argument des Manuskripts braucht nur `k − L ≤ q − 1` (andere Symbole verschieden); Bericht zählt `q = 3, 5` vollständig aus |

## Befund am Manuskript (von mir behoben)

Die Bemerkung *Scope* behauptete `q·C(k, L₀) ≥ q·C(k, 3) > N`. Mit den freien Längen ist das bei `q = 3` falsch (`30 < 48`). Ersetzt durch die richtige Wortzahl des ersten Typs `q·C(k, L₀)·(q−1)_{k−L₀} > N`, für alle ungeraden `q ≤ 10⁶+1` gerechnet (0 Ausnahmen); darüber genügt `q·C(k,3) > N`. Die Aussage „der Zeuge ist kein Covering Array“ bleibt richtig.

## Ins Manuskript übernommen (dieser PR)

- Satz C: obere Schranke „for every odd `q ≥ 3`“, untere wie bisher ab 81.
- Beweis: Absatz zur endlichen Prüfung (zwei Programme plus dritte Prüfung, Standardlängen ab `q ≥ 131` und `q = 119`, 63 freie Tripel), Intervallrechnung ausdrücklich für `t ≥ 1000`, Kopplungsreserve bei `q = 81`.
- §9: endlicher Teil von Satz C als exakte Rechnung, nicht Lean; Daten und Skripte `scripts/r1_satz_c/`, `data/r1_satz_c_zeugen.csv`.
- `pdflatex` zweimal: 11 Seiten, 0 Fehler, keine undefinierten Referenzen.

## Kleinigkeiten an PR #227 (kein Hindernis)

- `STATUS.md`: die Zeile zu `R1-D` (`q = 5` unmöglich) ist gestrichen worden, um unter 4 000 Zeichen zu bleiben. Der Befund steht in FERNZIEL und ANSAETZE; tragbar.
- PR #226 und #227 ändern dieselbe Zeile in `STATUS.md`; nach dem Merge des einen muss der andere neu aufgesetzt werden.
- Die Vollausgabe (88 MB) liegt nicht im Repo; sie ist in 5 s neu erzeugbar, Hash `b47a6278…` dokumentiert. Nicht von mir neu erzeugt; meine Prüfung oberhalb 10001 rechnet die Standardlängen selbst.

## Grenzen

- `q > 10⁶+1`: analytischer Beweis (B), hier nicht neu gerechnet.
- Die drei Programme prüfen dieselbe Bedingungsliste; ein Fehler in der Liste selbst (Modelldefinition) würde alle drei treffen. Die Liste stimmt mit dem Text des Manuskripts überein (abgeglichen).
