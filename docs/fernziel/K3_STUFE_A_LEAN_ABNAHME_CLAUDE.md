# Abnahme LEAN-K3-A (`docs/fernziel/K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Auftrag [`AUFTRAG_LEAN_K3_STUFE_A.md`](auftraege/AUFTRAG_LEAN_K3_STUFE_A.md); Ausführung Claude Code, `open-conjecture-targets` PR #66, Lauf 27 (Run 47674961371) grün, 1 von 3 Runden.

| Prüfpunkt | Befund |
|---|---|
| Begriffe (`K3CouplingChallenge.lean`) | `e_i(a) = n_i(a) − q²`, `m_J(r) = n_J(r|_J) − 1`, `S(r) = Σ_i e_i(r_i)`, `H(r) = Σ_{|J|=3} m_J(r)`, `a(r,s)`: wörtlich wie [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md) §2; Zeilen indiziert, Wiederholungen erlaubt |
| `RowTripleIdentity` | (2.4): `H(r) = Σ_{s≠r} C(a(r,s), 3)` |
| `ParityLemma` | `q` ungerade, `q²+q+1` Punkte, Blöcke der Größe `q+1` (indiziert, Wiederholung erlaubt), jedes Paar in mindestens einem Block, `|X| = q+2`: `4qT + 2qD ≥ q² − 1`; entspricht §3.1–3.4 |
| `CouplingBound` | `q ≥ 3` ungerade, `CA(N; 3, q+2, q)`, jede Zeile `r`: `(q−1)(q²−1) ≤ 4q·H(r) + 2q·S(r)`; das ist (4.1) mal `4q` |
| Negativkontrollen | für `q = 2` beide Aussagen in Lean widerlegt (Fano-Ebene, 8-Zeilen-Array): die Ungeradheit wird gebraucht |
| Axiome | Log Lauf 27: alle drei Sätze und beide Kontrollen nur `propext`, `Classical.choice`, `Quot.sound` |
| Zeilengrenze | laut Palomar-Policy je Datei 10 000 Zeilen; Stufe A unkritisch |

**Urteil:** Paritätslemma, (2.4) und Kopplung (4.1) **A**. K1–K3 (Wachstumsaussagen) bleiben B. Präzisierungen der Prosa (10 Stellen) stehen im Bericht `versuche/lean-k3-stufe-a.md`; keine ändert eine Aussage.
