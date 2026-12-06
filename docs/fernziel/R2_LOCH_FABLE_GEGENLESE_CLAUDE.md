# Gegenlese R2-LOCH (Fable) (`docs/fernziel/R2_LOCH_FABLE_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler Fable. Bezug: [`R2_LOCH_FABLE.md`](R2_LOCH_FABLE.md) (PR #174). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| §3.1 Konvention, (S1), (S2) | trägt (`D = q+4`, Symbolvektoren `(1,a)`, `(0,1)`; `(v_b, σ′)` Basis von `K²`). | B |
| L0 Lochkriterium | trägt: ohne `E(v)` liegt ein Wort im Abstand 0 in `A_T`; unter `E(v)` muss der Koeffizient von `T_b(β)` ≠ 0 sein, also `y_b ∈ Π`; Umkehrung mit eindeutigem `β` und `γ` eindeutig bzw. frei (`m_b ∈ {1, q}`). Nachgeprüft auch der entartete Fall `y_b ∈ K x_b` (nicht injektives `T_b`, Kernsymbol, `m_b = q`). | B |
| L1 `E[H_c] = q^{q+1} π_q (1 − 1/s)^{s+2}` | trägt: `q+3` unabhängige gleichverteilte Vektoren in `K^{q+4}`, `P(E) = ∏_{h=2}^{q+4}(1 − s^{−h})`; gegeben `E` ist `Π` Hyperebene, die `s+2` Vektoren `y_b` unabhängig, je `P = 1/s`. | B |
| L2 Abbruch A | trägt: `E[H̄ − ρq²x] > 0` für `ρ < ρ* = (1/(4e) − o(1))q`; (b), (c) mit Markov und umgekehrter Markov-Schranke. `c_q` aus RA3 mit `r = 3` nachgerechnet. Zeilenminimale Zeugen zulässig (Streichen senkt `x`, hebt `H̄`). | B |
| L3 (3.2) scharf bis `2e` | trägt. | B |
| M1 Grenze der Kette (3.6)/(3.7) | trägt: für `Φ(x)/x` nicht wachsend folgt `Φ(x) > ρq²x` auf `[0, x_T]`; Fallunterscheidung `x₁ ≤ x_T` / `x₁ > x_T` korrekt; `x₀ ≤ (2e + o(1)) q^{t−2}`. | B |
| L4, Q1, §4–§5 (Zellstruktur, Coset-Lifts, LIN-2D) | nicht geprüft; LIN-2D-Formeln laut Bericht nur angepasst. | C |
| §6 Suche kleines `q` | Teilergebnis, ein Solver; eine Ausgabezeile von Hand berichtigt, nicht bitgenau reproduzierbar. | Rechnung (fremd, eingeschränkt) |

## Einordnung

- **Die globale Lochschranke `H̄ ≤ C q^{3−δ} x` ist für jedes `δ > 0` unbedingt falsch** (B), an echten Arrays (Rang-Arrays, RA1 in Lean) auf `q = 2^h + 1`; auch mit Zusatz `o(q^{t+1})` und im Mittel über die Punktierungen.
- **Methodengrenze (B):** Paritätsbilanz plus jede in `x` lineare oder konkave Lochschranke ergibt höchstens `(2e + o(1)) q^{t−2}`. R2-K hat Konstante 1; der Exponent `t − 2` ist auf diesem Weg ausgereizt.
- **Fehler Claude:** In R2_LOCH_GEGENLESE_CLAUDE.md stand, die Daten `q ≤ 7` sprächen nicht gegen die Lochschranke. Eine Aussage über das Wachstum in `q` lässt sich an drei kleinen `q` nicht prüfen; nötig ist eine Familie über viele `q` (hier: Rang-Arrays, Quotient `≈ q/(4e)`, über 1 erst ab `q = 17`).
- **Offen (D):** überlineare Lochbudgets (Fable Option B, spekulativ); Konstante `1 → 3/2` über Dreieckswörter (Option C, nur Konstante).
