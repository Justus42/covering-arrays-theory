# Abnahme STRATEGIE (ChatGPT) (`docs/fernziel/STRATEGIE_ABNAHME_CLAUDE.md`)

**Stand:** 06.12.2026, Claude (Opus). Bezug: [`STRATEGIE_CHATGPT.md`](STRATEGIE_CHATGPT.md), Auftrag [`AUFTRAG_STRATEGIE.md`](auftraege/AUFTRAG_STRATEGIE.md). Belegart des Berichts: D.

**Urteil:** abgenommen; Lagebild und Präzisierungen treffen den Stand (Stichproben gegen Tafel, Manuskript, Gegenlesen). Übernommen:

1. **Reihenfolge:** (1) Paket R3/R4 abschließen (T01–T04, gepinnter Lean-Build), (2) K3 absichern (nach [`AUFTRAG_LEAN_K3_MACHBARKEIT.md`](auftraege/AUFTRAG_LEAN_K3_MACHBARKEIT.md); Zielstufe K3-fin, Budget legt Justus nach dem Machbarkeitsbericht fest), (3) höchstens ein begrenzter Fable-Durchgang zur Übergangszone `q ≤ t < 2q − 2` (insbesondere `t = q`), sonst Theorieslot für R2-K in Lean.
2. **Begrenzung des Ordnungssatzes:** `Θ(q^{t−1})` gilt für `t ≥ 2q − 2`. Bei `t = q` stehen B2 (`(2 − o(1)) q^{t−2}`) und Rang (`(3 + o(1)) q^{t−1}`) einen Faktor `q` auseinander; die ursprüngliche R3-Frage ist dort offen. Das Manuskript sagt das bereits; in jeder Zusammenfassung so formulieren.
3. **Axiom-Gate:** Für alle künftig benutzten Hauptsätze soll die CI unerlaubte Axiome als Fehler werten, nicht nur ausgeben (T03; gilt auch für LEAN-RL-RG und K3).
4. **„Nicht weiter“-Liste** übernommen.
5. **Registerpflege:** R2-Paritätszeile (Belegfeld) und `ANSAETZE.md` R2-LOCH nachgezogen (dieser PR). `FELD.md` (Stand 30.11.) ist teils veraltet; bei der nächsten Pflege an Tafel und Manuskriptnotizen angleichen.

**Abweichung:** RL/RG-Lean läuft bereits (geringer Aufwand, dient Schritt 1); ChatGPT hielt es für optional. Kein Konflikt.
