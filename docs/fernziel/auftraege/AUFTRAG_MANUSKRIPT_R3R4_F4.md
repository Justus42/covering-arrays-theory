# Auftrag MANUSKRIPT-R3R4-F4: Turán-Rahmung und Bush (`docs/fernziel/AUFTRAG_MANUSKRIPT_R3R4_F4.md`)

- Datum 07.12.2026. Auftraggeber und Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Lieferung: unified diff gegen F3 (`docs/manuskript/r3r4_manuskript.tex` auf main) im Codeblock, dazu `docs/manuskript/MANUSKRIPT_R3R4_F4_AENDERUNGEN.md`. Prüfsummen berechnet Claude.
- Quellen: F3, [`../manuskript/RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md`](../../manuskript/RAHMUNG_GEGENLESE_CHATGPT_2026-12-07.md) Teil 2, [`NEUHEIT_ABNAHME_CLAUDE.md`](../NEUHEIT_ABNAHME_CLAUDE.md) (Turán-Abschnitt, Volltext-Nachträge, Bush-Nachtrag), [`F3_UND_GATE_ABNAHME_CLAUDE.md`](../F3_UND_GATE_ABNAHME_CLAUDE.md) (offene T01–T04).

## Aufgaben

1. **Turán-Rahmung** (Entscheidung 07.12.): Titel *Vertex Turán bounds for q-ary cubes and projective covering arrays* (oder besser, mit Begründung); Abstract und Einleitung beginnen mit dem Treffen bzw. Vermeiden voller Koordinaten-2-Flächen im `q`-ären Würfel; binärer Fall als Ausgangspunkt (Kostochka, Johnson–Entringer). `γ(q) = Θ(1/q)` entlang `q = s + 1` (und beschränkte Lücke) als eigenes Korollar; Turán-Form `π(q) = 1 − 1/q² − Θ(q^{−3})` (Claude nachgerechnet: Vermeidungsdichte `1 − (1+γ)/q²`). Mathematische Substanz unverändert.
2. **Risiken aus Teil 2b einarbeiten:** Gültigkeitsbereich der Ordnung sichtbar; Terminologie „vertex Turán density of full coordinate faces“; **nicht** „bisher nur binär untersucht“ (Wang–Zhang–Feng 2012, Li–Hao 2022 nennen); stärkere Konstante nicht als Schlagzeile; keine Prioritätsbehauptung über den dokumentierten Negativbefund hinaus.
3. **T01 Bush:** Original jetzt gelesen (Nachtrag in NEUHEIT_ABNAHME): S. 427 `f(s^t, s, t) ≤ t + 1` für `s ≤ t`; S. 430/431 `k ≤ s + t − 1` (`s` gerade) bzw. `s + t − 2` (`s` ungerade, `3 ≤ t ≤ s`); S. 431–432 Polynomkonstruktion `(s^t, s + 1, s, t)` für Primzahlpotenzen `s > t`, Zusatzzeile über Leitkoeffizient, bei `t = 3`, `s = 2^n` eine weitere. TODO T01 auflösen, Zitate mit Seitenzahl.
4. **T03:** Lauf-ID eines grünen Laufs auf `open-conjecture-targets` `main` nach Merge von #70/#71 als `\todo` mit Platzhalter lassen, Justus liefert die ID.

## Regeln

Keine neue Mathematik. Belegarten in Kommentaren erhalten. `pdflatex` zweimal ohne Fehler. Umfang darf um höchstens eine Seite wachsen.
