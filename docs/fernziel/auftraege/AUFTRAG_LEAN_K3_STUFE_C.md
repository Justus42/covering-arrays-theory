# Auftrag LEAN-K3-C: K3 als Grenzwertaussage in Lean (`docs/fernziel/AUFTRAG_LEAN_K3_STUFE_C.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`, Dateien mit Präfix `K3Limit…`, aufbauend auf `K3Fin…` (Stufe B, PR #67). Branch + PR, Justus merged.
- Ziel: R1-Untergrenze K3 vollständig A.
- Mathematik: [`K3_POLYNOM_CHATGPT.md`](../K3_POLYNOM_CHATGPT.md) §3 (vollständig explizit, keine Grenzwerte im Beweis) mit Gegenlese [`K3_POLYNOM_GEGENLESE_CLAUDE.md`](../K3_POLYNOM_GEGENLESE_CLAUDE.md) (B).
- Regeln wie Stufe B (Aussage-Datei zuerst, nur Mathlib-Import, Checks-Datei mit Bindung und `#print axioms`, Actions grün, Bericht in `versuche/`, Zeile in `STATUS.md`; bestehende Aussagen nicht ändern).

## Zu beweisen (Fassung (c))

`∀ c : ℚ, c < 9/4 → ∃ q₀ : ℕ, ∀ q ≥ q₀, Odd q → ∀ N (A : Fin N → Fin (q+2) → Fin q), IsCoveringArray N 3 (q+2) q A → c · q⁷ ≤ (N − q³)⁵` (in `ℚ`).

Weg wie K3_POLYNOM §3: Fall `c ≤ 0` trivial; sonst `λ = 1 − 4c/9`, ganze `M > 36/λ`, `β > 12/λ`, `ε = 1/M`, `b = βq`, `η = λ/216`, `Y = ηq²`; Widerspruchsannahme `d⁵ < c q⁷`; grobe Budgets (3.3), scharfes `C_b` (3.5), `A_q` (3.6); `q₀` aus den Bedingungen (3.7); Potenzvergleiche (3.8), (3.9); `K3FinBound` anwenden; `K > c` über `∏(1 − a_i) ≥ 1 − Σ a_i`.

Optional, wenn ohne Mehraufwand: die äquivalente Form mit `liminf` (K3_POLYNOM §4) als zusätzliches Korollar; Pflicht ist nur (c).

## Abbruch und Lieferung

Budget höchstens 2 Runden. Trägt ein Schritt nicht: Stelle melden, bewiesenes Präfix liefern, anhalten. Lieferung: PR mit Aussage wörtlich, Axiomliste, Lauf-ID.
