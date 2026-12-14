# Auftrag LEAN-K3-B: K3-fin in Lean (`docs/fernziel/AUFTRAG_LEAN_K3_STUFE_B.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code im Repo `Justus42/open-conjecture-targets`, Ordner `ziele/can-464/lean/Can464`, Dateien mit Präfix `K3Fin…`, aufbauend auf `K3Coupling…` (Stufe A, PR #66). Branch + PR, Justus merged.
- Grundlage: [`K3_LEAN_MACHBARKEIT.md`](../K3_LEAN_MACHBARKEIT.md) §1 Fassung (b), §2 Glieder 7–10, §3 Stufe B; Mathematik [`R1_KOPPLUNG_SUPERLINEAR.md`](../R1_KOPPLUNG_SUPERLINEAR.md) §2 ((2.5)), §6.1 ((W), (6.1)), §7 ((7.1)–(7.3), K3-fin); Abnahme Stufe A [`K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md`](../K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md).
- Ziel: K3-fin (endliche, rein polynomiale Fassung von K3, ohne `rpow`) mit Beleg A. Keine Grenzwertaussage (das ist Stufe C).
- Regeln wie Stufe A: Aussage-Datei zuerst (`def … : Prop`, nur Mathlib-Import, Begriffe aus `K3CouplingChallenge.lean` übernehmen oder wortgleich wiederholen), Bindung und `#print axioms` in einer Checks-Datei, Actions grün, Bericht in `versuche/`, Zeile in `STATUS.md`. Bestehende Aussagen nicht ändern.

## Zu beweisen

1. **Glied 7 (W)** in polynomialer Form `36(Σ_{J∈𝒯} u_J)³ ≤ 8 P_w³ R` mit den Begriffen aus §6.1, und (6.1) als `36 t² ≤ 8 h³`. Beweisweg frei; Machbarkeit schlägt `tr W³ ≤ ‖W‖_F³` über Cauchy–Schwarz statt Spektralsatz vor.
2. **Glieder 8–9:** Zerlegung `H = H_klein + H_groß`, (7.1), (7.2) in der Form `36 H_groß² ≤ 8 d² h_b³`, Budgets (7.3).
3. **Glied 10, K3-fin** in Fassung (b) der Machbarkeit: für rationale `ε ∈ (0, 1/3)`, `b > 0`, `Y ≥ 0` mit `9ε⁴Y³ ≥ 2B_b³B_R`, `L = A_q − B_S/(2ε) − Y`: aus `L > 0` folgt `2d²C_b³ ≥ 9(1−3ε)³L²`; `A_q`, `B_S`, `B_R`, `B_b`, `C_b` wie in der Prosa (§4 (4.1), (2.5), §7.2–7.3). Fassung (b) ist von Claude Code abgeleitet und noch nicht gegengelesen: Im Bericht Schritt für Schritt zeigen, wie sie aus der Prosa-K3-fin hervorgeht und dass sie nicht schwächer ist.

## Abbruch und Lieferung

Budget höchstens 4 Runden. Ist eine Aussage falsch oder trägt ein Glied nicht: nicht anpassen, Stelle melden, bewiesenes Präfix liefern, anhalten. Lieferung: PR mit Aussagen wörtlich, Axiomliste, Lauf-ID, Liste der Präzisierungen der Prosa.
