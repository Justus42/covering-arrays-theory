# Gegenlese K3-POLYNOM (ChatGPT) (`docs/fernziel/K3_POLYNOM_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug [`K3_POLYNOM_CHATGPT.md`](K3_POLYNOM_CHATGPT.md), Auftrag [`AUFTRAG_K3_POLYNOM.md`](auftraege/AUFTRAG_K3_POLYNOM.md). Alle Schritte nachgerechnet.

| Teil | Urteil |
|---|---|
| §1 (W-pol) `36U³ ≤ 8P_w³R` | trägt: `tr W³ = 6Σ_{i<j<l}√(w w w)` (Nulldiagonale), `‖W‖_F² = 2P_w`, `tr W³ ≤ ‖W‖_F‖W²‖_F ≤ ‖W‖_F³` (zweimal Cauchy–Schwarz), `u_J^{3/2} ≤ √(w w w)`, Hölder als `U³ ≤ R V_*²` über zweimal Cauchy–Schwarz; äquivalent zu (W) mit `c₀³ = 2/9` |
| §1.4 Spezialfälle (6.1), (6.2), (7.1), (7.2) | tragen; (7.1) braucht `min(m_J, b) ≤ min(δ_ij, b)` aus (2.3), (7.2) `(m_J − b)_+ ≤ d` |
| §2 Fassung (b) | trägt: Markov je Statistik `|E| ≤ εN`, `f ≥ 1 − 3ε`; `H_klein ≤ Y` aus der Kubikbedingung; `H_groß ≥ L` aus (4.1); Minimum von `h_b` auf `G` statt Mittelung, gleicher Faktor `(1 − 3ε)³` |
| §2.4 (b) ⇔ Prosa-K3-fin | trägt (universell über `Y`; rationale Umkehrung über Dichtheit) |
| §3 Fassung (c) | trägt: `d < q²` aus der Annahme; grobe Budgets `B_S ≤ 4d`, `B_R ≤ d`, `B_b ≤ 2(1+β)d` (mit `(q+2)(q+1) ≤ 3q²`), scharfes `C_b ≤ (1+1/β)(1+η) d/(2q)`; `Y = ηq²`, Potenzvergleiche (3.8), (3.9) mit expliziten `q₀`-Bedingungen (3.7); `4K/9 ≥ 1 − 9/M − 3/β − 27η > 1 − λ` |
| §4 (c) ⇔ liminf | trägt |

**Urteil:** B. Damit sind die für Lean umgestellten Beweiswege ((W) ohne Spektralsatz, Fassungen (b), (c)) als Prosa geprüft; (c) mit vollständig explizitem `q₀`. ChatGPTs Präzisierung zur Machbarkeitsskizze (die `o(1)` sind keine Polynomquotienten in `q` allein) ist richtig und ohne Folgen für die Aussagen.

**Folge für Lean:** Stufe C (Grenzwertaussage) kann direkt §3 folgen; reine Polynomarithmetik über `ℚ`, kein `Filter` nötig.
