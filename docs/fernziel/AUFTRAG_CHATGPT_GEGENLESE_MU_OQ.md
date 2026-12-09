# Auftrag (ChatGPT): Gegenlese der Fable-Lieferung MU-OQ

**Ziel (eines):** Die Beweise in `docs/fernziel/claude/R3_TQ_MU_OQ_FABLE.md` prüfen und je Aussage ein Urteil geben. Keine neuen Ergebnisse; Fehler mit Gegenbeispiel oder genauer Stelle.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, Branch `main` (nach Merge von PR #328 und #329). Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht, vor allem für Gegenproben an kleinen `q`.

**Lesebasis** (unter `docs/fernziel/`): `claude/R3_TQ_MU_OQ_FABLE.md` (zu prüfen), `AUFTRAG_FABLE_MU_OQ.md`, `claude/R3_TQ_K4L_FABLE.md` §1.1 und deine `R3_TQ_GEGENLESE_K4L_CHATGPT.md` (K4′), deine `R3_TQ_STERN_BAU_CHATGPT.md` §1 und `R3_TQ_STERN_BAU_ABNAHME_CLAUDE.md`, `R3_TQ_UNTEN_CHATGPT.md` (flache Arrays). Zeugen für Gegenproben: `messung/korang4_ilp_2.csv`, `R3_TQ_STERN_BAU_CHATGPT.md` §2.3–2.4.

**Teilfragen (vier, in dieser Reihenfolge):**
1. **Satz Ü und Folgerungen Ü2–Ü4 (§1).** Besonders Schritt 2 (Fall `m > q`) und den Nenner in Ü2. Gegenprobe an den Zeugen mit bekanntem `max m_F` (FB1 `q = 3`, W34 `q = 5`, Bau `q = 9`).
2. **Starrheitssatz (§2.2) und Zerlegung (§2.3).** Gilt der Satz wirklich für jedes `Λ` vom Rang 4 (kollineare Tripel, komplanare Vierergruppen)? Schritt 3 braucht vier unabhängige Spalten `i, j, k, l`; Schritt 6 schließt mit `λ_m = λ_i`. Ist die Äquivalenz in §2.3 vollständig?
3. **Abgleich mit deinem Stern-Bau.** Stimmen Fables §2.4 (a) und (b) (Komplanar-Lemma, kein reiner Achsenstern für `4 ≤ q ≤ 9`) mit deinen Sätzen Z1 und Z2 überein? Wo ist eine der beiden Fassungen schärfer?
4. **Übertrag auf beliebige Arrays (§1.3, Skizze).** Gilt für flache echte Arrays (`m_F ≤ C` je 2-Fläche) wirklich `d ≥ (q−1)q^q / (CJ − q² − q + 1)`, also `2/(C−2)` statt `2/C` aus `R3_TQ_UNTEN_CHATGPT.md`? Wenn ja: vollständiger Beweis für Arrays; wenn nein: wo bricht er. Gegenprobe an den Tabellen-Arrays `q = 4, 5` (Fable nennt 19 ≤ 84 und 228 ≤ 1125).

**Abbruchregel.** Ein nicht in wenigen Zeilen reparierbarer Fehler: Stelle und Gegenbeispiel nennen, weiter zur nächsten Teilfrage.

**Form.** Am Ende eine Tabelle: Aussage | Urteil (richtig / Lücke, reparierbar / falsch) | Begründung in einem Satz | Reparatur. Code vollständig, Rohausgabe unverändert.
