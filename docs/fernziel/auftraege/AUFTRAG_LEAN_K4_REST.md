# Auftrag LEAN-K4-REST: Schwelle 81, Korollar und Grenzwertkonstante in Lean (`docs/fernziel/AUFTRAG_LEAN_K4_REST.md`)

- Datum 06.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`, neue Dateien mit Präfix `K4Rest…`, aufbauend auf `K4Chain.lean`, `K4Row.lean`, `K3Fin…`, `K3Coupling…`. Branch + PR, Justus merged. Ziel: Palomar-Eintrag R1 vollständig in Lean.
- Mathematik (B): [`../manuskript/R1_K4_BEWEIS.tex`](../../manuskript/R1_K4_BEWEIS.tex), [`R1_ELEGANZ_CHATGPT.md`](../R1_ELEGANZ_CHATGPT.md) §3(b), §4, Gegenlese [`R1_ELEGANZ_GEGENLESE_CLAUDE.md`](../R1_ELEGANZ_GEGENLESE_CLAUDE.md); Grenzwert R1_EXPONENT_32 §5.4.
- Regeln: `RULES.md` §7 (volles Build-Log als `versuche/<auftrag>-lauf<N>-build.txt.gz` mit SHA-256; Axiom-Gate muss grün sein). Aussage-Datei zuerst, nur Mathlib-Import, Checks-Datei mit Bindung an die bestehenden Begriffe (`rfl`/`Iff.rfl`) und `#print axioms` für jede Hauptaussage. Kein `sorry`, kein `native_decide`, kein `maxHeartbeats`-Hochsetzen ohne Begründung. Bestehende Aussagen und Workflows nicht ändern.

## Zu beweisen (Reihenfolge = Priorität)

1. **K4-fin ab 81.** `∀ q N, 81 ≤ q → Odd q → ∀ A, IsCoveringArray N 3 (q+2) q A → (q:ℚ)³ < 9·((N:ℚ) − (q:ℚ)³)²`. Weg wie `K4Chain.lean`, nur mit `d/q² ≤ 1/27` und den Konstanten aus R1_ELEGANZ §3(b): `a⁴ ≤ 1945791161/47775744000 < (9/20)⁴`, `g² ≤ 1712207/5977800 < (54/100)²`, `α + γ = 99/100`. Am besten die vorhandene Kette über `q₀` parametrisieren statt kopieren.
2. **Korollar.** `∀ t q k N, 3 ≤ t → 81 ≤ q → Odd q → q + t − 1 ≤ k → ∀ A, IsCoveringArray N t k q A → (q:ℚ)^(2t−3) < 9·((N:ℚ) − (q:ℚ)^t)²` (gleichwertig `Δ > q^{t−3/2}/3`). Weg: Spalten auf `q + t − 1` beschränken; `t − 3` Spalten festhalten; jede Faser ist ein CA der Stärke 3 mit `q + 2` Spalten; Punkt 1 je Faser; Summe über `q^{t−3}` Fasern, dann quadrieren (`Δ > 0`).
3. **Grenzwertform, wurzelfrei.** `∀ x : ℚ, 0 < x → ∀ α γ : ℚ, 0 < α → 0 < γ → (2000/729)·x⁴ < α⁴ → (5/3)·x² < γ² → α + γ < 1 → ∃ q₀, ∀ q N, q₀ ≤ q → Odd q → ∀ A, IsCoveringArray N 3 (q+2) q A → x²·(q:ℚ)³ < ((N:ℚ) − (q:ℚ)³)²`. Das ist `liminf Δ/q^{3/2} ≥ [(2000/729)^{1/4} + √(5/3)]^{−1}` ohne Wurzeln und ohne liminf. Weg: R1_EXPONENT_32 §5.4 mit expliziten Fehlertermen (Budgetquotienten gegen `1, 1/3, 5/6, 5/4`, `A/q² → 1/4`, `d/q² → 0` unter `d ≤ x q^{3/2}`); Vorlage für den Umgang mit `q₀` ist K3 Stufe C (`K3`-Dateien aus #68). Optional zusätzlich eine Fassung über `ℝ` mit `Real.sqrt` und `x < c*`.

## Kontrollen (Pflicht)

- **Nicht-Leerheit:** für Punkt 3 die Annahmen bei `x = 3/8`, `α = γ = 49/100` in Lean belegen; für Punkt 1 und 2 eine Instanz (`q = 81`, `t = 4`) der Annahmen außer der CA-Eigenschaft.
- **Positivkontrolle:** kein `CA(q³; 3, q+2, q)` für ungerades `q ≥ 81` als Folgerung aus Punkt 1 (wie `no_index_one_array`).
- **Gegenprobe lokal:** eine Konstante, die die Abschätzung nicht trägt (z. B. `α + γ = 1` in Punkt 1), muss am Beweis scheitern; im Bericht kurz vermerken.

## Abbruch und Bericht

- Punkte 1 und 2 sind klein. Kommt Punkt 3 in diesem Durchgang nicht durch, Punkte 1 und 2 als PR liefern und Punkt 3 mit genauer Stelle des Steckenbleibens berichten. Kein Herabsetzen der Aussage ohne Rückfrage.
- Bericht `versuche/lean-k4-rest-bericht.md`, Zeile in `STATUS.md` des Lean-Repos, Schlussbericht mit `HANDOVER`-Block (`RULES.md` §5).
