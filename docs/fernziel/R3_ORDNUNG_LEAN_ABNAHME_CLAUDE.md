# Abnahme LEAN-R3-ORDNUNG (`docs/fernziel/R3_ORDNUNG_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Auftrag: [`AUFTRAG_LEAN_R3_ORDNUNG.md`](auftraege/AUFTRAG_LEAN_R3_ORDNUNG.md). Ausführung: Claude Code, `Justus42/open-conjecture-targets` PR #64 (Commits `3e5e47f`…`6f13b4a`), Actions-Lauf 25 (Run 47662487279) grün.

| Prüfpunkt | Befund |
|---|---|
| Aussage-Datei `R3OrderChallenge.lean` | importiert nur Mathlib; `IsCoveringArray` wortgleich mit `Challenge.lean`, in `R3OrderChecks.lean` per `Iff.rfl` gebunden |
| (L1) `LowerBound` | `∀ q r t N, 2 ≤ q → 2 ≤ r → 2q−2 ≤ t → CA(N; t, t+r, q) → q^t(q−1) ≤ (2q²−q+1)(N − q^t)` in `ℤ`; entspricht Auftrag und Tafel (R3_DIAGONALE D1/D2). Wiederholte Zeilen zugelassen (stärker) |
| (L2) `UpperBound` | endlicher Körper `K`, `|K| = s`, `q = s+1`, `r ≥ 1`: es gibt `CA(N; t, t+r, q)` mit `N·s^{Dn} + q^n ∏_{j<n}(s^D − s^j) ≤ q^n s^{Dn}`; `ℕ`-Subtraktion schneidet nicht ab (`j < n ≤ D`). Entspricht RA2 |
| (L3) `UpperBoundExplicit` | Existenz mit `N − q^t ≤ q^t((1+1/s)^r s/(s−1) − 1)` in `ℚ`; dasselbe Array wie (L2). Für `s = 2, r = 1` trivial (ganzer Raum), für große `s` gibt es `(r+1+O(1/s)) q^{t−1}` |
| Bindung und Axiome | `example : LowerBound := lowerBound` usw. in `R3OrderChecks.lean`; Log Lauf 25: alle drei nur `propext`, `Classical.choice`, `Quot.sound` (kein `sorryAx`, also nicht über das `sorry`-`b2_bound` in `Challenge.lean`) |
| Lücke | Workflow prüft Axiome der neuen Aussagen nicht automatisch (nur Log); ein unerlaubtes Axiom färbte den Lauf nicht rot. Hinnehmbar, Log ist eingesehen |

**Urteil:** Tafel R3 „Ordnung, `k = t + r`“: beide Schranken **A** (Lean). Die Asymptotik `(r+1+O_r(1/q)) q^{t−1}` aus (L3) und die Ordnungsaussage bleiben Rechnung (B).
