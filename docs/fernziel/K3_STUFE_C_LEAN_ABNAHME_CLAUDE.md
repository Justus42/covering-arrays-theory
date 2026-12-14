# Abnahme LEAN-K3-C (`docs/fernziel/K3_STUFE_C_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus), neuer Prüfer-Chat. Auftrag [`AUFTRAG_LEAN_K3_STUFE_C.md`](auftraege/AUFTRAG_LEAN_K3_STUFE_C.md); Ausführung Claude Code, `open-conjecture-targets` PR #68 (gemergt, `main @ eb7031d`), Lauf 30 (Run 47691251245, Commit `0ec4172`), Runde 1 von 2.

| Prüfpunkt | Befund |
|---|---|
| Aussage (`K3LimitChallenge.lean`) | `K3Bound`: `∀ c : ℚ, c < 9/4 → ∃ q₀ : ℕ, ∀ q, q₀ ≤ q → Odd q → ∀ N A, IsCoveringArray N 3 (q+2) q A → c·q⁷ ≤ (N − q³)⁵` in `ℚ`. Wörtlich wie im Auftrag. Import nur Mathlib |
| Prädikat | `IsCoveringArray` textgleich mit `Challenge.lean`; in `K3LimitChecks.lean` per `Iff.rfl` an `Challenge.lean` und Stufe B gebunden |
| Bindung | `example : K3Bound := k3Bound`; Gegenprobe laut Bericht (`:= K3Fin.k3FinBound`) bricht mit „Type mismatch“ (nicht selbst ausgeführt) |
| Beweisweg | `K3LimitChain.lean` gelesen: Fall `c ≤ 0` über `d ≥ 0`; sonst `λ = 1 − 4c/9`, ganze `M > 36/λ`, `β > 12/λ`, `η = λ/216`, `q₀` als Maximum dreier expliziter Schwellen und 3; Widerspruchsannahme, Budgets, (3.8), (3.9), dann `k3FinBound` (Stufe B, A) mit `ε = 1/M`, `b = βq`, `Y = ηq²`. Folgt K3_POLYNOM §3 (B). Kein `sorry`, kein `native_decide`, kein `maxHeartbeats` |
| Bestehende Aussagen | `git diff b55c5c8..eb7031d`: nur drei neue `K3Limit*`-Dateien, Bericht, Lauf-Auszug, `STATUS.md`. Keine alte Challenge-Datei geändert |
| Kontrollen | Nicht-Leerheit (`hypothesis_satisfiable`, alle Wörter); Positivkontrolle `no_index_one_array_eventually` (aus `c = 1`: kein `CA(q³; 3, q+2, q)` für große ungerade `q`, Bush) |
| Axiome | Lauf-Auszug: `k3Bound` und Kontrolle nur `propext`, `Classical.choice`, `Quot.sound`; Build grün, Schritt „Forbid native_decide“ grün |

**Urteil:** K3 in Fassung (c) **A**. Damit ist K3 als Ganzes A: (4.1) (#66), K3-fin (b) (#67), Fassung (c) (#68). Die `liminf`-Form ist nicht gebaut (optional); sie ist zu (c) gleichwertig (B, K3_POLYNOM §4).

**Einschränkung:** Das CI-Log habe ich nicht selbst gelesen, nur den vom Entwickler per `grep` ausgewählten Auszug `versuche/lean-k3-stufe-c-lauf30.txt` (GitHub-API für `open-conjecture-targets` in dieser Sitzung gesperrt, 403). Die `K3Limit`-Axiome werden im Workflow nur ausgegeben, nicht als Fehler gewertet (T03). Lean lokal nicht neu gebaut.

**Einordnung:** K3 (`q^{7/5}`) ist mathematisch durch K4 (`q^{3/2}`, B) überholt; der Wert dieser Abnahme ist, dass die ganze K3-Kette bis zur Endaussage maschinell steht. K4 in Lean läuft ([`AUFTRAG_LEAN_K4.md`](auftraege/AUFTRAG_LEAN_K4.md)).
