# Auftrag (ChatGPT): BESTANDSAUFNAHME R3/R4 — übergeordnete Problematik und höchstens zwei Moonshots

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`; Commit nennen): `docs/UEBERGABE_R3R4_2026-12-11.md`, `STATUS.md`, `docs/ANSAETZE.md`, `docs/THEOREMS.md` §4, `docs/FELD.md` (nur Überblick), und **zentral** die Urteilsliste `docs/fernziel/R3_TQ_ABNAHME_TEILPERM_KETTE_CLAUDE.md` (alle Ergebnisse vom 10.12. mit Belegart). Einzelne Lieferungen nur gezielt nachlesen, wenn ein Urteil davon abhängt.

**Hintergrund.** Ziel von R3/R4 ist die Ordnungsfrage `Δ = ω(q^{q−2})` für `t = q`. Der Beweis hängt an Lemma Z; offen waren am Morgen drei Fälle (i) fast volle Flächen `δL ≥ 1`, (ii) Teilpermutationen, (iii) Schwelle `√q ≲ L < q/2`. Am 10.12. wurde (ii) in einem einzigen Ast vertieft: starrer Bereich erledigt (Satz L), geradeneinfache Arrays exakt auf ein Fenster reduziert (Satz F). Dabei entstanden mehrere ähnliche Reduktionen (Lemma N, Satz F, Bilanzformen). Wir fürchten, uns in Kleinteiligkeit zu verlieren.

**Ziel (eines):** Die übergeordnete Problematik benennen, die hinter den offenen Fällen steckt, und daraus höchstens zwei Moonshot-Kandidaten ableiten.

## Teilfragen, in dieser Reihenfolge

1. **Architektur.** In höchstens zehn Zeilen: Wie führt die Beweiskette zu `Δ = ω(q^{q−2})`, welche Glieder sind B, welche offen? Stimmt die Zerlegung in (i)–(iii) noch, oder hat sich durch den 10.12. etwas verschoben?
2. **Gemeinsamer Kern.** Haben die offenen Fälle ein gemeinsames Hindernis? Insbesondere: Lässt sich Satz P/Satz F (Preisformel, Fenster) auf **alle** Arrays verallgemeinern, sodass Lemma Z insgesamt zur Leere eines einzigen Fensters wird? Was wäre dafür zu beweisen, und wo würde es voraussichtlich brechen (Doppelgeraden, Nicht-Teilpermutationen, leichte Flächen)?
3. **Höchstens zwei Moonshots.** Je: Aussage, warum sie viel auf einmal erledigen würde, wer sie bearbeiten sollte (Fable als Beweiser, Astra/Codex wenn Rechnen oder Code den Ausschlag gibt), erster billiger Test, und woran man früh erkennt, dass sie scheitert. Auch die Frage, ob Lemma Z überhaupt der richtige Weg ist oder ein direkterer (z. B. spektral/LP über Lemma Δ) besser wäre.

**Abbruchregel:** Ein Durchgang, kein Code, keine neuen Beweise, keine Repo-Änderung. Wenn eine Teilfrage nicht entscheidbar ist: kurz sagen warum und weiter. **Form:** Deutsch, höchstens etwa 1.500 Wörter, eine Markdown-Datei mit Abschnitten Architektur / gemeinsamer Kern / Moonshots / Empfehlung.
