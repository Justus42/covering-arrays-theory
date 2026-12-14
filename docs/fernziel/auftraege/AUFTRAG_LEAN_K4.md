# Auftrag LEAN-K4: R1-Untergrenze `9(N − q³)² > q³` in Lean (`docs/fernziel/AUFTRAG_LEAN_K4.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`, Dateien mit Präfix `K4…`, aufbauend auf `K3Coupling…` (#66) und `K3Fin…` (#67). Branch + PR, Justus merged. **Ersetzt Stufe C von K3** ([`AUFTRAG_LEAN_K3_STUFE_C.md`](AUFTRAG_LEAN_K3_STUFE_C.md)); ist Stufe C schon fertig, trotzdem ausführen.
- Mathematik: [`R1_EXPONENT_32_CHATGPT.md`](../R1_EXPONENT_32_CHATGPT.md) §5.1–§5.3 mit Gegenlese [`R1_EXPONENT_32_GEGENLESE_CLAUDE.md`](../R1_EXPONENT_32_GEGENLESE_CLAUDE.md) (B).
- Regeln wie Stufe B (Aussage-Datei zuerst, nur Mathlib-Import, Checks-Datei mit Bindung und `#print axioms`, Actions grün, Bericht in `versuche/`, Zeile in `STATUS.md`).

## Zu beweisen

1. **(M7)** je Zeile: `3 · H_groß(r) ≤ S(r) · h_b(r)` für jedes `CA(N; 3, q+2, q)`, jedes `b ≥ 0`, jede Zeile (Begriffe aus `K3FinChallenge.lean`).
2. **K4-fin:** `∀ q N, 101 ≤ q → Odd q → ∀ A, IsCoveringArray N 3 (q+2) q A → (q:ℚ)³ < 9 · (N − q³)²`.

Weg §5.2–§5.3: `b = 2q/3`; Widerspruchsannahme `9d² ≤ q³`; rationale Schranken `a ≤ 9/20`, `g ≤ 53/100` (über `a⁴ < (9/20)⁴`, `g² < (53/100)²`); je Zeile mit `ū = (9/20)(3p+r)/4`, `v̄ = (53/100)(s + (h_b+3/2)/(h₀+3/2))/2` zeigen: `ū + v̄ ≥ 1` (wurzelfrei: `(H_klein/A)³ ≤ ū⁴`, `(H_groß + S/2)/A ≤ v̄²`, (4.1)); Mittelung über die Budgets gibt `9/20 + 53/100 ≥ 1`, Widerspruch.

Optional: die Grenzwertform (§5.4) nur, wenn ohne Mehraufwand.

## Abbruch und Lieferung

Budget höchstens 3 Runden. Trägt ein Schritt nicht: Stelle melden, bewiesenes Präfix liefern, anhalten. Lieferung: PR mit Aussagen wörtlich, Axiomliste, Lauf-ID.
