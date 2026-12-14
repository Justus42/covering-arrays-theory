# Auftrag R1-ELEGANZ: kurzer Beweis von K4 (`docs/fernziel/AUFTRAG_R1_ELEGANZ.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang; Gegenlese Claude. Runde R1, Punkt 3. **Im selben Durchgang:** [`AUFTRAG_R1_REICHWEITE.md`](AUFTRAG_R1_REICHWEITE.md) (Punkt 4).
- Lieferung: (i) `docs/fernziel/R1_ELEGANZ_CHATGPT.md` (Schrittliste, Lean-Zuordnung, Befunde); (ii) `docs/manuskript/R1_K4_BEWEIS.tex` als neuer Manuskriptabschnitt. Beide **im Codeblock** mit SHA-256 der Datei, weil Downloads oft nicht ankommen.

## Ziel

Ein in sich geschlossener, manuskriptreifer Beweis von

> **K4-fin.** Für jedes ungerade `q ≥ 101` und jedes `CA(N; 3, q+2, q)` gilt `9(N − q³)² > q³`.
> **K4.** `liminf Δ_q / q^{3/2} ≥ [(2000/729)^{1/4} + √(5/3)]^{−1} ≈ 0,3879`.

auf dem kürzesten Weg: Notation und Budgets → Paritätslemma → Kopplung (4.1) → Zerlegung `H = H_klein + H_groß` mit (W) und (M7) → affine Mittelung. **Ohne** K1, K2, K3, Markov, Profilmodell M und die Rechnungen aus R1_EXPONENT_32 §1–§4.

Quellen: [`R1_KOPPLUNG_SUPERLINEAR.md`](../R1_KOPPLUNG_SUPERLINEAR.md) §2–§4, §7.1–§7.2; [`R1_EXPONENT_32_CHATGPT.md`](../R1_EXPONENT_32_CHATGPT.md) §5; [`R1_EXPONENT_32_GEGENLESE_CLAUDE.md`](../R1_EXPONENT_32_GEGENLESE_CLAUDE.md); [`K4_LEAN_ABNAHME_CLAUDE.md`](../K4_LEAN_ABNAHME_CLAUDE.md) (Beweisweg in `K4Chain.lean`).

## Anforderungen

1. **Länge:** Beweis von K4-fin einschließlich Paritätslemma höchstens 2 Seiten im Manuskriptsatz; Grenzwertform höchstens eine weitere halbe Seite.
2. **Lean-Treue:** Jeder Schritt trägt den Namen der Lean-Aussage, die ihn deckt (`K3Coupling.couplingBound`, Kleinteil Stufe B, `RowLargeBound`, `K4FinBound`, `average`). Wo der Prosa-Beweis vom Lean-Weg abweicht, ausdrücklich sagen.
3. **Eleganzfragen**, je mit Antwort (ja mit Beweis / nein mit Grund):
   - (a) Lässt sich (W) durch etwas Einfacheres ersetzen, ohne den Exponenten `3/2` zu verlieren? (Vorsicht: `H_klein ≤ b·R` allein gibt nur lineare Ordnung.)
   - (b) Gibt es eine geschlossene Wahl von `b` und Konstanten, die `q₀ < 101` erlaubt, bei gleicher Aussage `9Δ² > q³`? Oder eine schönere Aussage (etwa `Δ ≥ q^{3/2}/4` ab kleinerem `q₀`)?
   - (c) Lässt sich das Paritätslemma (R1_KOPPLUNG §3) kürzer darstellen, etwa nur in der summierten Form, die (4.1) braucht?
4. **Keine Änderung der Aussage** ohne ausdrücklichen Vermerk. Eine stärkere Konstante ist willkommen, aber nur mit vollständigem Beweis.

## Zeugenfilter

- Jede Konstante `c` in `Δ ≥ c·q^{3/2}` aus denselben Eingängen muss unter dem Oberzertifikat des Profilmodells bleiben (`U/q^{3/2} ≈ 0,61` bei `q = 10001`, R1_EXPONENT_32 §4.3; der fraktionale Zeuge erlaubt höchstens 4). Ein Ergebnis darüber ist ein Fehler.
- Verträglich mit Fusion-Arrays (`d ≈ 3q²`) und Tabellenwerten.

## Regeln

Alles Neue C bis zur Gegenlese. Kein Neuheitsurteil (dafür [`AUFTRAG_R1_NEUHEIT.md`](AUFTRAG_R1_NEUHEIT.md)). Literaturverweise nur auf Arbeiten, die im Repo gelesen sind (CKRS 2010; weitere mit „ungelesen“ markieren). Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5).
