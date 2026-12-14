# Auftrag LEAN-K3-MACHBARKEIT: Lean für R1-Untergrenze K3 prüfen (`docs/fernziel/AUFTRAG_LEAN_K3_MACHBARKEIT.md`)

- Datum 06.12.2026. Auftraggeber/Abnahme: Claude (Opus). Ausführung: Claude Code. **Stufe 0, nur Lesen: kein Lean-Code, kein Beweisversuch.** Lieferung `docs/fernziel/K3_LEAN_MACHBARKEIT.md` in `Justus42/covering-arrays-theory` (Branch + PR, Justus merged); `open-conjecture-targets` nur lesen.
- Anlass: R1 (`t = 3`, `k = q + 2`, `q` ungerade) hat die Untergrenze `Δ ≥ ((9/4)^{1/5} − o(1)) q^{7/5}` (K3) nur mit Beleg B. Externe Einschätzungen halten R1 für das mathematisch wertvollste Ergebnis, aber erst mit Lean für belastbar. Vor einer Entscheidung: Was würde das kosten?

## Lesen

`docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md` (K1, K2, K3; etwa 37 KB) mit `R1_GEGENLESE_K_CLAUDE.md`; Tafel `FERNZIEL.md` Abschnitt R1; zum Vergleich der Umfang bisheriger Formalisierungen in `open-conjecture-targets/ziele/can-464/lean/Can464/` (B2-, B3-Kette) und deren `STATUS.md`.

## Fragen

1. **Endliche Fassung.** Schlage eine Lean-taugliche Aussage ohne `o(1)` vor: entweder eine explizite Ungleichung für jedes ungerade `q ≥ q₀` (`Δ ≥ c·q^{7/5} − (expliziter Rest)`) oder das endliche Ungleichungssystem vor der Asymptotik, aus dem K3 folgt. Welche Fassung trägt mathematisch noch dasselbe, welche ist am billigsten?
2. **Kette.** Zerlege den Beweis in nummerierte Glieder (Paritätslemma §3, Kopplung §4, Abschluss §7 usw.) mit Abhängigkeiten. Je Glied: rein kombinatorisch / Zählung / reelle Analysis (Hölder, Potenzen mit rationalem Exponenten, Optimierung), und welche Mathlib-Bausteine es braucht.
3. **Stufenplan.** Ist K1 (`q^{6/5}`) oder K2 (`q^{9/7}`) ein sinnvoller Zwischenschritt, der die meisten Glieder schon enthält?
4. **Aufwand.** Schätzung in Runden im Maßstab der B2- und B3-Formalisierung, mit den größten Risiken (Stellen, an denen die Prosa für Lean zu ungenau ist; mögliche Lücken).
5. **Befunde.** Unklare oder lückenhafte Stellen der Prosa auflisten (wichtig auch ohne Formalisierung).

## Regeln

Keine Bewertung „richtig/falsch“ des Beweises über die Befundliste hinaus; keine Änderung an bestehenden Dateien außer der Lieferdatei, `docs/RUN_LOG.md`-Zeile und `STATUS.md` (unter 4000 Zeichen). Schluss mit HANDOVER-Block nach `RULES.md` §5.
