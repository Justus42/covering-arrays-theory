# Abnahme Manuskript R3/R4 F3 und LEAN-AXIOM-GATE (`docs/fernziel/F3_UND_GATE_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus).

## Manuskript F3 (ChatGPT, [Auftrag](auftraege/AUFTRAG_MANUSKRIPT_R3R4_F3.md))

- Lieferung als unified diff gegen F2 (Blob `9e37491`), weil der `.tex`-Download scheiterte. Angewendet, SHA-256 `bc71091b…5c5db` stimmt mit dem [Änderungsnachweis](../manuskript/MANUSKRIPT_R3R4_F3_AENDERUNGEN.md) überein; `pdflatex` zweimal: 19 Seiten, keine undefinierten Referenzen.
- Inhalt gelesen: nur Kopfkommentare, Bemerkungen in §4.2 (γ(2), Tang–Chen, `γ(3) ≥ 2/9 > 1/8`, Wang–Zhang–Feng, Negativbefund T1–T3 ohne Neuheitsanspruch), §7.4 (Castoldi als zweite Sekundärquelle zu Tang–Woo), §8 (Commit-Pins), Bibliografie, TODOs. Keine Beweisänderung. Zahlen nachgerechnet: `(q−1)/(2q²−q+1) = 1/8` bei `q = 3`; WZF-Obergrenze für `m = n−2` relativ zu `q^t` quadratisch in `n`.
- **Urteil: F3 angenommen.** Offen: T01 (Bush, PDF liegt jetzt bei Justus), T02 (Bai, Singer v1), T03 (gepinnter Lauf, nach Merge des Gates nur noch ein grüner Lauf auf `main`), T04.

## LEAN-AXIOM-GATE (Claude Code, oct PR #70)

- Workflow-Diff gelesen: neuer Schritt nach „Build“ fügt `build.txt` zu einer Zeile zusammen (umbrochene Listen), liest jede `depends on axioms`-Liste, lässt nur `propext`, `Classical.choice`, `Quot.sound` zu; rot bei fremdem Axiom, bei nicht lesbarer Meldung und bei 0 Zeilen; `build.txt` als Artefakt auch bei rotem Lauf.
- `B2Checks`, `DefinitionChecks`, `LemmaChecks`: nur `#print axioms`-Zeilen und Kommentare ergänzt (Diff gegen `main @ eca433b` geprüft), keine Aussage geändert. Lauf 33 grün (48 Zeilen), Negativkontrolle Lauf 34 rot (eigenes Axiom und `sorry` einzeln gemeldet; laut Bericht).
- **Urteil: Gate angenommen**, wirksam nach Merge von #70. Grenze: Das Gate prüft nur, was eine Checks-Datei ausgibt; dass die Hauptsätze ausgegeben werden, bleibt Prüfpunkt jeder Abnahme. Das volle Log ist ein Nachbau aus dem Job-Log (Artefakt-Host gesperrt), nicht bytegleich belegt.
