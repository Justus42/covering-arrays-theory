# Auftrag ChatGPT: Nr. 58 prüfen (Z-T, periodischer Rang-4-Fall)

**Lesebasis (Branch `claude/zt-moonshot`):**
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md`: §0 (Notation), §4.1–4.2 (KV-U, KV-L, Z-T, Nr. 58 als „Prüfstein“)
- `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md`: §11–12 (Nr. 57–59)
- `docs/fernziel/R3_TQ_ZT_EXAKT_CHATGPT.md`: Z-T-Messung `q = 3, 4` mit Code und Zeugen
- für `Λ`, periodische Arrays und Korang: `docs/fernziel/R3_TQ_LEMMA_Z_ABNAHME_CLAUDE.md` und die dort verlinkten Dateien, soweit nötig

**Fernziel (Kontext, nicht Teil dieses Auftrags):** Ein Stabilitätssatz für lateinische Hyperwürfel: Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `|T| − b = ω(b/q²)` mit `b = q^{q−1}` (Z-T), zuerst für additive `L`, dann robust gegen kleine Störungen (KV-L).

**Ziel (eins):** Prüfen, ob Nr. 58 stimmt: Im periodischen Rang-4-Fall `T = Λ^{-1}(W) ⊆ L = {u·x = 0}` mit komplanaren normierten Spaltenpunkten gilt `s ≥ (1 − 1/q)·b`.

## Teilfragen

1. **Zitat.** Genaue Aussage und Fundstelle von Jamison (1977) bzw. Brouwer–Schrijver (1978). Welche Form wird gebraucht (alle Geraden von `AG(2, q)` blockieren ⇒ mindestens `2q − 1` Punkte)? Quelle selbst prüfen, keine Zitate aus zweiter Hand.
2. **Übertragung, Schritt für Schritt.** (a) Warum liegt `W` in einer Hyperebene `H ≅ AG(3, q)` ohne Spalte? (b) Warum bestimmen komplanare Spaltenpunkte *alle* `q + 1` Richtungen ihrer Ebene (insbesondere: sind die `q + 1` Punkte paarweise verschieden)? (c) Zerlegung in `q` parallele Ebenen, je `≥ 2q − 1` Punkte, also `|W| ≥ q(2q − 1)`. (d) Faserzählung `|T| = |W| · q^{q−3}`, also `s ≥ (1 − 1/q)·b`. Jeden Schritt als richtig, lückenhaft (mit Reparatur) oder falsch markieren.
3. **Abgleich mit Nr. 59.** Für `q = 3` ist `s_min = 4`, aber `(1 − 1/3)·b = 6`. Fällt bei `q = 3` jedes `T` (oder der gefundene Zeuge) unter den periodischen Rang-4-Fall? Wenn ja: Sind die Spaltenpunkte dort komplanar? Ein Treffer wäre ein Gegenbeispiel zu Nr. 58. Ebenso für die `q = 4`-Zeugen (`F₄`-Hülle `s = 31 < 48`): periodisch Rang 4 oder nicht? Mit eigenem Code nachrechnen.
4. **Schärfe.** Wird `s = (1 − 1/q)·b` im komplanaren Fall erreicht (z. B. zwei sich schneidende Geraden je Ebene)? Nur kurz.

## Regeln

- **Abbruch:** Scheitert Teilfrage 2 an einem Schritt, der sich nicht in wenigen Zeilen reparieren lässt, oder liefert Teilfrage 3 ein Gegenbeispiel: Stelle bzw. Gegenbeispiel genau angeben, Teilfragen 3 und 4 trotzdem kurz beantworten, dann aufhören.
- Den nicht komplanaren Fall nicht bearbeiten. Höchstens eine Einschätzung in fünf Zeilen, ob die Methode dort grundsätzlich greifen kann.
- Untergrenzen nie aufrunden.
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_NR58_CHATGPT.md`.
