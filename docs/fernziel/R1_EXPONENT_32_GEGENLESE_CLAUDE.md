# Gegenlese R1-EXPONENT-3/2 (ChatGPT): Satz K4 (`docs/fernziel/R1_EXPONENT_32_GEGENLESE_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug [`R1_EXPONENT_32_CHATGPT.md`](R1_EXPONENT_32_CHATGPT.md), Auftrag [`AUFTRAG_R1_EXPONENT_32.md`](auftraege/AUFTRAG_R1_EXPONENT_32.md). Den Beweis (§5) habe ich Schritt für Schritt nachgerechnet, die Rechnungen §3–§4 nicht wiederholt.

## Satz K4

Für jedes ungerade `q ≥ 101` und jedes `CA(N; 3, q+2, q)` (Wiederholungen erlaubt) gilt `9(N − q³)² > q³`, also `Δ(3, q+2, q) > q^{3/2}/3`. Asymptotisch `liminf Δ_q / q^{3/2} ≥ [(2000/729)^{1/4} + √(5/3)]^{−1} ≈ 0,3879`.

| Schritt | Urteil |
|---|---|
| **(M7)** `3 H_groß(r) ≤ S(r)·h_b(r)` je Zeile | trägt: Tripel mit `m_J > b` sind Dreiecke im Graphen `δ_ij > b`; `3(m_J − b)_+ ≤ Σ_{i∈J} e_i(r_i)` wegen `m_J ≤ e_i` aus (2.3); Dreiecke durch `i` injektiv auf die Gegenkanten, also `t_i ≤ h_b`. Elementar, nur ≤ 3-Spalten-Daten |
| (M8) `H_klein/A ≤ u^{4/3}`, `u = a(3p+r)/4`, `a⁴ = 2P₀³R₀/(9A³)` | trägt: (7.1) mit `c₀³ = 2/9`, `c₀P₀R₀^{1/3}/A = a^{4/3}`, AM–GM auf `p,p,p,r` |
| (M9) `(H_groß + S/2)/A ≤ v²`, `v = g(s + (h_b+3/2)/(h₀+3/2))/2`, `g² = S₀(1/2 + h₀/3)/A` | trägt (aus M7, dann `xy ≤ ((x+y)/2)²`); `E v ≤ g` wegen `E h_b ≤ h₀` |
| (M11) `a + g ≥ 1` | trägt: je Zeile (4.1) `1 ≤ u^{4/3} + v²`; wäre `u + v < 1`, so `u^{4/3} ≤ u`, `v² ≤ v`, Widerspruch; also `u + v ≥ 1` je Zeile, Mittelung. Keine Produktmittelung, kein Markov |
| §5.3 endliche Schranke | trägt: `b = 2q/3`; unter `9d² ≤ q³`, `q ≥ 101`: `d/q² ≤ 1/30`; Budgetabschätzungen mit `N ≥ q³` einzeln nachgerechnet; `a⁴ ≤ 0,03927 < (9/20)⁴ = 0,04101`, `g² ≤ 0,27398 < (53/100)² = 0,2809`; `a + g < 49/50` |
| §5.4 Grenzwert | trägt (Grenzquotienten `S₀/d → 1`, `R₀/d → 1/3`, `P₀/d → 5/6`, `qh₀/d → 5/4`, `A/q² → 1/4`) |
| Zeugenfilter | verträglich: fraktionaler Zeuge `d ≈ 4q^{3/2}` (Konstante 0,388 < 4), Fusion `d ≈ 3q²` |
| §1–§4 (Profilmodell, numerische Intervalle) | nicht nachgerechnet; für K4 nicht nötig | 

**Urteil: K4 ist B.** Eingänge: (4.1) A (Lean #66), (7.1) und Budgets A (Lean #67), (2.3) A (in #67 je Zeile bewiesen), neu nur (M7) und die Mittelung. R1 hat damit Untergrenze `Ω(q^{3/2})`, genau die bewiesene Decke der Methode; K3 (`q^{7/5}`) ist überholt. Lücke R1 jetzt: Exponent `3/2` gegen `2` (unendlich viele `q`).
