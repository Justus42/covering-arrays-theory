# Auftrag R1-REICHWEITE: K4 auf größere Stärken (`docs/fernziel/AUFTRAG_R1_REICHWEITE.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT **im Durchgang von** [`AUFTRAG_R1_ELEGANZ.md`](AUFTRAG_R1_ELEGANZ.md); Gegenlese Claude. Runde R1, Punkt 4. Lieferung als eigener Abschnitt in `R1_ELEGANZ_CHATGPT.md` und als Korollar in `R1_K4_BEWEIS.tex`.

## Befund vorab (Claude)

Die Übertragung ist schon B: [`FERNZIEL.md`](../FERNZIEL.md) §3 führt `Δ(t, q+t−1, q) ≥ q^{t−3}·Δ(3, q+2, q)` (Symbolschnitt: `t − 3` Spalten fest, jede der `q^{t−3}` Fasern ist auf den übrigen `q + 2` Spalten ein Array der Stärke 3). Mit K4-fin folgt sofort

> **Korollar.** Für `t ≥ 3`, ungerades `q ≥ 101` und `k ≥ q + t − 1`: `Δ(t, k, q) > q^{t−3/2}/3`.

Der Auftrag ist deshalb klein: sauber aufschreiben und die Ränder prüfen, nicht neu beweisen.

## Zu prüfen

1. Schnitt mit Wiederholungen und beliebigem `N`; Monotonie in `k` (Spalten streichen).
2. Einordnung: Ob bei `k = q + t − 1` ein OA mit Index 1 ausgeschlossen ist, ist nur teilweise bekannt (Bush für `t ≥ q`; Ball für Primzahlen `q`; sonst MDS-Vermutung). Das Korollar braucht das nicht, es liefert `Δ > 0` selbst. Diesen Punkt im Text ausdrücklich so sagen, jede Existenzgrenze mit Quelle.
3. Was **nicht** folgt: R2 (`t = q − 1`, `k = q + 2`) und R4 (`k = q + 2`, `t ≥ 4`) erreicht der Schnitt nicht (er führt auf `k = q + 1`, dort existieren OA). Ein Satz dazu.
4. Gibt es eine bessere Übertragung als den trivialen Schnitt (etwa Mittelung über Schnittspalten, oder Schnitt plus (4.1) in der Faser)? Nur benennen, falls offensichtlich; sonst „nein, nicht gesucht“.
5. Verhältnis zur bisherigen Tafelzeile (Ordnung `q^{t−8/5}` über K3): wird ersetzt.

## Option (Entscheidung Justus)

Lean-Lift des Korollars aus `K4FinBound` (Claude Code, `open-conjecture-targets`, kleiner Auftrag nach `RULES.md` §7). Empfehlung: nur, wenn das Korollar im Manuskript als Satz steht; dann ist es mit wenig Aufwand A.
