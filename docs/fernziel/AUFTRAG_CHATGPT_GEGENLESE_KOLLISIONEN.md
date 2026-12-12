# Auftrag ChatGPT: Gegenlese „Rang 7 – wandernde Kollisionen“ (Fable)

**Lesebasis (Branch `claude/zt-rang7b`):**
- `docs/fernziel/claude/R3_TQ_RANG7_KOLLISIONEN_FABLE.md` – Prüfgegenstand, vollständig
- `docs/fernziel/claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md` §0–1 – Bezeichnungen, Satz R
- `docs/fernziel/R3_TQ_GEGENLESE_DICHOTOMIE_CHATGPT.md` §3, §5 und `raw.log` – deine Messdaten zu `J_N`
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nachtrag 9 (Nr. 86–91)

**Rolle:** Du liest die Lieferung eines anderen Modells (Fable) gegen. Prüfer ≠ Autor. Jeden Schritt selbst nachrechnen.

**Ziel (eins):** Nr. 86–91 als richtig, reparierbar oder falsch einstufen.

## Teilfragen

1. **Schattenungleichung (§1) und Satz O (§2).** Beweise Schritt für Schritt, mit den Konstanten (`q ≥ 8C₀²`, `q⁶/(5C₀³)`).
2. **Satz A (§3).** Die Größenschranken für `Λ_v`, die Schranke für die additive Energie (`≥ q⁹/(256C₀⁷)`) und die Aussage über höchstens `32C₀³q^{3/2}` gute Richtungen in einem Vierraum.
3. **§4–5:** σ-Regel, Lemma J2, Satz Q (Rangbedingung genau benennen) und die Widerlegung des Hankel-Ansatzes. Die σ-Regel an deinen `J₂`-Daten prüfen (Momentkurve: genau `q` getroffene Richtungen bei `q = 7, 8, 9, 11`; bei `q = 13` nur eine).
4. **Modellsatz (§6).** Ist das exakte Flachmodell wirklich unmöglich? Wo genau setzt die Übertragung auf den allgemeinen Fall an, und was fehlt dort?

## Regeln

- **Abbruch:** Ist ein Schritt falsch und nicht in wenigen Zeilen reparierbar, Stelle und Gegenbeispiel angeben, die übrigen Teilfragen knapp, dann aufhören.
- Keine neuen Sätze, keine Versuche, §7 zu schließen. Untergrenzen nie aufrunden.
- Kopf mit Ergebnistabelle (Nr. | Urteil | vorgeschlagene Belegart | Stelle).
- Code (für die Datenprüfung in Teilfrage 3) und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_GEGENLESE_KOLLISIONEN_CHATGPT.md`.
