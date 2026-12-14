# Auftrag STRATEGIE: Gesamtbild und nächste Forschungsrichtungen (`docs/fernziel/AUFTRAG_STRATEGIE.md`)

- Datum 06.12.2026. Auftraggeber: Justus; Abnahme: Claude (Opus). Ausführung: ChatGPT, ein Durchgang. Ergebnis: `STRATEGIE_CHATGPT.md` (Deutsch).
- Zweck: eine unabhängige, kritische Bewertung, **welche Richtungen das Projekt als Nächstes angehen sollte**, nachdem du dir selbst einen vollständigen Überblick verschafft hast. Keine neue Mathematik, keine Beweisprüfung.

## 1. Überblick verschaffen (Repo `Justus42/covering-arrays-theory`, `main`)

Pflicht: `STATUS.md`, `docs/ANSAETZE.md`, `docs/FELD.md`, `docs/fernziel/FERNZIEL.md` (ganze Tafel, Belegarten A–D), `docs/manuskript/` (Entwurf R3/R4, Notizen, Gegenlese), `docs/fernziel/IDEEN_FABLE.md` mit Gegenlese, `NEUHEIT_ABNAHME_CLAUDE.md`. Nach Bedarf: die in der Tafel verlinkten Ergebnis- und Gegenlesedateien, `docs/RUN_LOG.md`, Lean-Stand in `Justus42/open-conjecture-targets/ziele/can-464/` (`STATUS.md`, `lean/Can464/`).

Arbeitsweise des Projekts: Justus orchestriert; Claude (Opus) prüft und nimmt ab; ChatGPT entwickelt und prüft; Fable (Claude Code) für große Theorieaufträge; Claude Code für Lean; Antigravity/Gemini für Sichtungen und Rechnungen. Entwickler ≠ Abnehmer. Externe Schritte (Einreichung, Meldungen, Kontakt) nur mit Justus' Ja; Einreichung gilt derzeit als verfrüht.

## 2. Externe Einschätzung zum Mitprüfen (Gemini, 06.12., teils veraltet)

> R1 hat das höchste rein mathematische Potenzial: polynomial mit `q` wachsende Untergrenzen für `Δ(3, k, q)` knapp oberhalb der OA-Grenze sind selten und berühren endliche Geometrie (MDS-Erweiterungen, Kappen, OA-Defizienz). Haken: Solange `Δ = Ω(q^{7/5})` nur Belegart B hat, ist die Relevanz potenziell; erst Lean macht es belastbar.
> R3/R4: Rang-Konstruktion plus passende Untergrenze ergibt eine vollständige asymptotische Charakterisierung; derzeit das am schnellsten publikationsreife Paket. Haken: hängt am Volltextabgleich (Tang–Woo 1983, Tang–Chen 1984, Bai 2026); ist die Rang-Konstruktion nur eine Umformulierung, verschiebt sich der Neuheitswert auf die Untergrenze.

Was seitdem geschah, steht im Repo (u. a. Volltextabgleich, Lean für die R3-Ordnung, RL/RG, Manuskriptentwurf). Prüfe Geminis Punkte gegen den aktuellen Stand: Was stimmt, was ist überholt, was fehlt?

## 3. Bewerten

Für jede Richtung, die du für erwägenswert hältst (bestehende Zellen R1–R4, geparkte Linien, neue Fragen aus FELD.md oder den offenen Problemen des Manuskripts), knapp:

- Ziel und mathematischer Wert (was wäre gewonnen, für wen relevant);
- Neuheitsrisiko nach Literaturstand;
- Machbarkeit mit unseren Werkzeugen und bisherigen Methodengrenzen (welche bewiesene Grenze müsste umgangen werden, mit welchem neuen Input);
- Aufwand und Wer (ChatGPT, Fable, Claude Code/Lean, Antigravity);
- Lean-Eignung: lohnt Formalisierung, in welchem Umfang (endliche Form statt Asymptotik?).

Ausdrücklich zu beantworten:
1. Soll R1 (`Ω(q^{7/5})`, Methode höchstens `q^{3/2}`, obere `O(q²)`) wieder aufgenommen werden, und wenn ja, über Lean (Absicherung) oder über neue Mathematik (Exponent)?
2. Wie weiter mit dem Paket R3/R4: Was fehlt bis zu einer Fassung, die man einer Fachperson zeigen könnte?
3. Was sollte ausdrücklich **nicht** weiterverfolgt werden?

## 4. Lieferung `STRATEGIE_CHATGPT.md`

1. Lagebild in höchstens zehn Sätzen (dein eigenes, nicht abgeschrieben).
2. Abgleich mit Geminis Einschätzung (stimmt / überholt / fehlt).
3. Bewertungstabelle der Richtungen (Spalten wie in §3).
4. Empfehlung: höchstens drei nächste Schritte in Reihenfolge, je mit Ausführendem und einem Satz Auftragsziel; dazu Liste „nicht weiter“.
5. Risiken und offene Entscheidungen für Justus.

Regeln: Widersprich, wo begründet, auch Claude und der Tafel. Keine Aussage über Neuheit über den dokumentierten Lesestand hinaus. Kein Beweis, keine Rechnung als Ergebnis.
