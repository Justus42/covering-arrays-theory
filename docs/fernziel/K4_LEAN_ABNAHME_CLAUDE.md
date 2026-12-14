# Abnahme LEAN-K4 (`docs/fernziel/K4_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Auftrag [`AUFTRAG_LEAN_K4.md`](auftraege/AUFTRAG_LEAN_K4.md); Ausführung Claude Code, `open-conjecture-targets` PR #69 (Head `f028c16`), Lauf 32 (Run 47694030363, Commit `2178d5a`), Runde 1 von 3.

| Prüfpunkt | Befund |
|---|---|
| Aussage K4-fin (`K4Challenge.lean`) | `K4FinBound`: `∀ q N, 101 ≤ q → Odd q → ∀ A, IsCoveringArray N 3 (q+2) q A → (q:ℚ)³ < 9·((N:ℚ) − (q:ℚ)³)²`. Wörtlich wie im Auftrag. Import nur Mathlib |
| Aussage (M7) | `RowLargeBound`: jedes CA mit `q + 2` Spalten, jedes `b ≥ 0`, jede Zeile: `3·H_groß ≤ S·h_b`. Wie im Auftrag; die zunächst zusätzliche Annahme `1 ≤ q` ist vor dem PR entfernt |
| Begriffe | `agreeCount`, `colCount`, `colExcess`, `tripleExcess`, `rowS`, `pairExcess`, `rowHb`, `hLarge`, Prädikat: in `K4Checks.lean` per `rfl`/`Iff.rfl` an Stufe A, Stufe B und `Challenge.lean` gebunden |
| Beweisweg (`K4Chain.lean` gelesen) | `b = 2q/3`; Widerspruchsannahme `9d² ≤ q³`; je Zeile (4.1) aus `K3Coupling.couplingBound` (A), Kleinteil `36H_klein³ ≤ 8P³R` (Stufe B, A), (M7); wurzelfreie Fassung von `ū + v̄ ≥ 1` mit `α = 9/20`, `γ = 53/100`; affine Mittelung (`average`) über die vier Budgets (Stufe B); `α + γ = 49/50 < 1`. Folgt R1_EXPONENT_32 §5.1–§5.3 (B). Kein `sorry`, kein `native_decide`, kein `maxHeartbeats` |
| Bestehende Aussagen | `git diff main..pr69`: nur vier neue `K4*`-Dateien, Bericht, Lauf-Auszug, `STATUS.md`. Keine alte Challenge-Datei, kein Workflow geändert |
| Kontrollen | Positivkontrolle `no_index_one_array` (kein `CA(q³; 3, q+2, q)` für ungerades `q ≥ 101`, Bush); Nicht-Leerheit bei `q = 101`; Gegenprobe laut Bericht lokal |
| Axiome | Lauf-Auszug: `rowLargeBound`, `k4FinBound` und beide Kontrollen nur `propext`, `Classical.choice`, `Quot.sound`; alle Schritte grün |

**Urteil:** (M7) und K4-fin **A**, sobald PR #69 gemergt ist. Die Grenzwertform mit Konstante `0,3879` (§5.4) ist nicht gebaut und bleibt B.

**Einschränkungen:** wie bei Stufe C. Das CI-Log habe ich nur als ausgewählten Auszug gelesen (API gesperrt); die Axiome werden im Workflow nur ausgegeben, nicht als Fehler gewertet. Behebung: [`AUFTRAG_LEAN_AXIOM_GATE.md`](auftraege/AUFTRAG_LEAN_AXIOM_GATE.md). K4-fin ist für echte Arrays bewiesen, nicht für das Profilmodell M; für die Tafel ist das genau die gewünschte Aussage.
