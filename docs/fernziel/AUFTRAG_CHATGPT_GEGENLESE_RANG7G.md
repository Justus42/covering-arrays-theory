# Auftrag ChatGPT: Gegenlese „Rang 7 gewichtet“ (Fable)

**Lesebasis (Branch `claude/zt-rang7`):**
- `docs/fernziel/claude/R3_TQ_RANG7_GEWICHTET_FABLE.md` – Prüfgegenstand, vollständig
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT (§1)
- `docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md` – §3 (Gegenfamilie Nr. 73)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nachtrag 4 (Nr. 76–79)

**Rolle:** Du liest die Lieferung eines anderen Modells (Fable) gegen. Prüfer ≠ Autor. Jeden Schritt selbst nachrechnen.

**Ziel (eins):** Nr. 76, 77 und die notwendige Bedingung in Nr. 79 als richtig, reparierbar oder falsch einstufen.

## Teilfragen

1. **Lemma S (Scheibenlemma), §1:** Beweis Schritt für Schritt, besonders die Schranke `κ_U = min{k_U(1−1/q), q^{(u−1)/2} + 1}` und das Entfallen von „+1“ für `u ≥ 3`.
2. **Satz G, §1:** gewichtete Aufspaltung `S ≤ δ·[Σκ_i + k(q−1)/(qh)]`; Voraussetzungen, und ob `h` wirklich mit `q` wachsen darf.
3. **Nr. 76, §2:** Lage aus Nr. 73: die seltenen Frequenzen annullieren nur die `3q−3` Richtungen durch `e₄, e₅, e₆`; Schranken `E[X·1_G] ≤ 3(q−1)²δ/q`, `E[X·1_{G^c}] ≤ qδ`; Schluss `δ ≥ (q−1)q⁵/(4q²−7q+5)`.
4. **§3 und §4:** die Schranke für die `F₂`-verdrehte Lage, und die notwendige Bedingung aus Nr. 79 (Frequenzen mit `m < 2C₀` annullieren zusammen mehr als `(3/4 − 1/q)q²/C₀` Richtungen). Die Momentkurven-Skizze nur einordnen, nicht beweisen.
5. **Eigener Code:** exakte Kontrollen an kleinen Fällen (z. B. Lemma S als Assert an den vorhandenen Zeugen `q = 3, 4` und an der Lage Nr. 73 für `q = 8` mit einem blockierenden `W`, etwa zwei Hyperebenen wie in Rang 6 §4).

## Regeln

- **Abbruch:** Ist ein Schritt falsch und nicht in wenigen Zeilen reparierbar, Stelle und Gegenbeispiel angeben, Teilfrage 5 kurz ausführen, aufhören.
- Keine neuen Sätze. Untergrenzen nie aufrunden.
- Kopf mit Ergebnistabelle (Teilfrage | Urteil | vorgeschlagene Belegart | Stelle).
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_GEGENLESE_RANG7G_CHATGPT.md`.
