# Auftrag (ChatGPT): Gegenlese der Fable-Lieferung K4L

**Ziel (eines):** Die Beweise in `docs/fernziel/claude/R3_TQ_K4L_FABLE.md` Schritt für Schritt prüfen und je Aussage ein Urteil geben. Es sollen keine neuen Ergebnisse entstehen; was falsch ist, mit Gegenbeispiel oder genauer Stelle.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch `main` (nach Merge von PR #320). Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht, vor allem für Gegenproben an kleinen `q`.

**Lesebasis** (unter `docs/fernziel/`):
- `claude/R3_TQ_K4L_FABLE.md`: die zu prüfende Lieferung.
- `AUFTRAG_FABLE_K4L.md`: Fables Auftrag.
- `R3_TQ_KORANG_S4_CHATGPT.md` §1 und §3.2: Reduktion und Satz K4 (Bezeichnungen `D_i`, `h`, `a_F`, `b_F`, `m_F`).
- `ideen/ABNAHME_K4L_BAU_AUSGABE.txt`: meine Nachrechnung der K4′-Bilanz an `W34` (exakt, 474 = 474).
- `messung/KORANG4_SUCHE.md` und `ideen/VORPRUEFUNG_K4L_AUSGABE.txt`: Prüfwerte für `q = 3, 4, 5`.

**Teilfragen (vier, in dieser Reihenfolge):**
1. **Satz K4′ (§1.1).** Schritte 1–4 prüfen, besonders `|D_i| = q(M − e_i)`, die Ungleichung `e_i e_j ≤ (m−1)(e_i + e_j)` und die Summation zu `X₂ − (q+1)E₁`. Gilt die Schlussungleichung auch bei abhängigen Paaren?
2. **Hyperebenen-Lemma (§1.3) und Satz FA (§1.4).** Lemma 1, Schritte 1–5 und den Gleichheitsfall 6 prüfen. Gegenprobe: Ist die Schranke `δ₄ ≥ q` mit `q = 3` (FA exakt `δ₄ = 3`) und den bekannten `W` vereinbar? Gilt der Satz für jede Lage „`q` Punkte auf einer Geraden plus zwei“, oder braucht er eine Zusatzannahme (z. B. Lage der zwei Punkte zur Geraden)?
3. **Satz FA⁺ (§1.5).** Schritte 1–5 prüfen, besonders Schritt 3 (`Σ R(ξ)N(ξ) ≥ (ρ+γ)q − q² − 2δ`) und Schritt 4. Prüfen, ob die Zitate passen: Bruen 1971 (nichttriviale Blockiermenge in `PG(2,q)` hat mindestens `q + √q + 1` Punkte) und Blokhuis 1994 (für Primzahl `q` mindestens `3(q+1)/2`). Ist `T ∪ {d₀}` wirklich eine nichttriviale Blockiermenge?
4. **Kurz:** Ist die Reformulierung in §2.1 (`Σ ‖μ_{ij}‖₂² ≥ …`) eine korrekte Folgerung aus K4′? Die Stern-Skizze nur auf offensichtliche Fehler ansehen.

**Abbruchregel.** Findest du in einem Satz einen Fehler, der sich nicht in wenigen Zeilen reparieren lässt, gib Stelle und Gegenbeispiel an und gehe zum nächsten Satz. Die übrigen Teilfragen werden dadurch nicht verkürzt.

**Form.** Am Ende eine Tabelle: Aussage | Urteil (richtig / Lücke, reparierbar / falsch) | Begründung in einem Satz | Reparatur, falls nötig. Code vollständig und ausführbar beilegen, Rohausgabe unverändert.
