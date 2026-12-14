# Abnahme LEAN-K3-B (`docs/fernziel/K3_STUFE_B_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Auftrag [`AUFTRAG_LEAN_K3_STUFE_B.md`](auftraege/AUFTRAG_LEAN_K3_STUFE_B.md); Ausführung Claude Code, `open-conjecture-targets` PR #67, Lauf 29 (Run 47689507529, Commit `3d4d3e4`) grün, 1 von 4 Runden.

| Prüfpunkt | Befund |
|---|---|
| Begriffe (`K3FinChallenge.lean`) | `δ_ij(r) = n_ij − q`, `R(r)`, `P_b(r) = Σ min(δ_ij(r), b)`, `h_b(r) = #{δ_ij(r) > b}`, `H_klein`, `H_groß = Σ (m_J − b)_+`; `d = N − q³`, `A_q`, `B_S = k d(q²+d)/N`, `B_R = 2C(k,3)d/N`, `B_b = (q+b)C(k,2)d/N`, `C_b = (1+q/b)C(k,2)d/N`, `L = A_q − B_S/(2ε) − Y`, `k = q+2`: wörtlich wie R1_KOPPLUNG §2, §6, §7 und K3_POLYNOM §2 |
| (W), (6.1), Zerlegung, (7.1), (7.2), Budgets | wie K3_POLYNOM §1.4, §2.1 (dort B) |
| `K3FinBound` | `q ≥ 3` ungerade, `CA(N; 3, q+2, q)`, rationale `0 < ε < 1/3`, `b > 0`, `Y ≥ 0`, `2B_b³B_R ≤ 9ε⁴Y³`, `L > 0` ⇒ `9(1−3ε)³L² ≤ 2d²C_b³`: genau Fassung (b) |
| Positivkontrolle | in Lean: für ungerades `q ≥ 3` kein `CA(q³; 3, q+2, q)` (Bush) |
| Axiome | Log Lauf 29: alle sieben Sätze und die Kontrolle nur `propext`, `Classical.choice`, `Quot.sound`; kein `native_decide` |

**Urteil:** K3-fin (b) und alle Glieder 7–10 **A**. Die Gleichwertigkeit (b) ⇔ Prosa-K3-fin ist B ([`K3_POLYNOM_GEGENLESE_CLAUDE.md`](K3_POLYNOM_GEGENLESE_CLAUDE.md) §2.4). Offen bis A: nur Stufe C (Fassung (c)).
