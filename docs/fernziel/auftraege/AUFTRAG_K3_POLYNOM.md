# Auftrag K3-POLYNOM: Prosa für die polynomialen Fassungen von K3 (`docs/fernziel/AUFTRAG_K3_POLYNOM.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Ergebnis: `K3_POLYNOM_CHATGPT.md` (Deutsch, Formeln in Markdown/LaTeX).
- Anlass: Für die Lean-Formalisierung von K3 (Stufen B, C) hat Claude Code zwei Beweiswege umgestellt und K3 in polynomiale Fassungen umgeschrieben ([`K3_LEAN_MACHBARKEIT.md`](../K3_LEAN_MACHBARKEIT.md) §1, §2 Glieder 7 und 11). Diese Umstellungen sind nur skizziert (C). Sie werden für ein späteres R1-Manuskript als geprüfte Prosa gebraucht, unabhängig davon, ob Lean sie trägt.
- Quellen (Repo `Justus42/covering-arrays-theory`, `main`): `K3_LEAN_MACHBARKEIT.md`, `R1_KOPPLUNG_SUPERLINEAR.md` (§2, §4, §6, §7), `R1_GEGENLESE_K_CLAUDE.md`, `K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md`.

## Aufgaben

1. **(W) ohne Spektralsatz:** vollständiger Beweis von `36(Σ_{J∈𝒯} u_J)³ ≤ 8 P_w³ R` (Begriffe §6.1) über `tr W³ = Σ W_ij (W²)_ij ≤ ‖W‖_F ‖W²‖_F ≤ ‖W‖_F³`, mit allen Voraussetzungen (Symmetrie, Nichtnegativität). Prüfe, dass daraus exakt das folgt, was §6.1/§7 benutzen.
2. **Fassung (b) von K3-fin:** Herleitung aus §7.1–§7.3 und (4.1), mit allen Umformungen (Kubieren, Ersatz des Terms `c₀ B_b B_R^{1/3} ε^{−4/3}` durch `Y`, `c₀³ = 2/9`). Ist (b) mindestens so stark wie die Prosa-K3-fin?
3. **Fassung (c):** Beweis, dass aus (b) folgt: für jedes rationale `c < 9/4` gibt es `q₀` mit `c·q⁷ ≤ (N − q³)⁵` für alle ungeraden `q ≥ q₀` und alle `CA(N; 3, q+2, q)`; Weg der Machbarkeit „ohne `q^{21/20}`“ (Wahl `ε = 1/M`, `b = βq`) ausschreiben, jedes `o(1)` als explizite Polynomabschätzung oder sauber begründet. Und: (c) ist äquivalent zu `liminf Δ_q / q^{7/5} ≥ (9/4)^{1/5}`.
4. **Befunde:** Lücken oder Abweichungen gegenüber der Prosa benennen.

## Regeln

Keine Änderung der Aussagen K1–K3; nur Beweiswege. Was nicht trägt: offen sagen, nicht reparieren. Kein Neuheitsurteil.
