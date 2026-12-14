# Abnahme LEAN-RL-RG (`docs/fernziel/RL_RG_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Auftrag [`AUFTRAG_LEAN_RL_RG.md`](auftraege/AUFTRAG_LEAN_RL_RG.md); Ausführung Claude Code, `open-conjecture-targets` PR #65, Lauf 26 (Run 47670114320) grün.

| Prüfpunkt | Befund |
|---|---|
| Rahmen | endlicher Körper `K`, `|K| = s`, `s+1 ≤ q`, `rep : Fin q → Fin 2 → K` mit `rep a ≠ 0` und Surjektivität auf die Geraden (`∀ v ≠ 0, ∃ a c, c ≠ 0 ∧ rep a = c • v`), `r ≥ 1`; `IsCoveringArray` wortgleich mit `Challenge.lean` (`Iff.rfl`) |
| (RL1) `LabelCover` | jede Aufzählung `A` mit `range A = A_T` ist `CA(N; t, t+r, q)`, für jedes `T`; Nicht-Leerheit einer Aufzählung in der Checks-Datei. Entspricht RL (Überdeckung) |
| (RL2) `LabelSize` | Existenz mit `N·s^{Dn} + q^n ∏_{j<n}(s^D − s^j) ≤ q^n s^{Dn}`; entspricht RL (Größe) |
| (RG) `ClassBound` | zusätzlich `t ≥ 2`: `q^t + (q−1) q^{t−2} ≤ |A_T|` für jedes `T`; entspricht RG (a), (b) |
| Axiome | Log Lauf 26: alle drei nur `propext`, `Classical.choice`, `Quot.sound` |
| Lücke | wie bisher: Axiome nur im Log, nicht als CI-Fehler (T03) |

**Urteil:** RL (endliche Schranke) und RG **A**. Die Asymptotik RL-R2 (`(1+O((g+1)/q))(3g+4) q^{t−1}`) bleibt B.
