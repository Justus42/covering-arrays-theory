# Auftrag (ChatGPT): Gegenlese der Fable-Lieferung KONZENTRATION

**Ziel (eines):** Die Aussagen in `docs/fernziel/claude/R3_TQ_KONZENTRATION_FABLE.md` prüfen und je Aussage ein Urteil geben. Keine neuen Ergebnisse; Fehler mit Gegenbeispiel oder genauer Stelle.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main` (nach Merge des PR mit dieser Datei). Keine Repo-Änderung. Ein Durchgang. Code ausführen ist erwünscht.

**Lesebasis** (unter `docs/fernziel/`): die Lieferung; `AUFTRAG_FABLE_KONZENTRATION.md`; `claude/R3_TQ_MU_OQ_FABLE.md` und deine Gegenlese dazu; `R3_TQ_MU_OQ_ABNAHME_CLAUDE.md`; deine `R3_TQ_RESTMENGE_CHATGPT.md` (für Teilfrage 4).

**Teilfragen (vier, in dieser Reihenfolge):**
1. **FB1-Rechnung (§1.2) mit Code.** Kollisionstabelle, `R = {p4}`, Punktsymmetrie um `p4`, die Form `ρ` mit Gram-Matrix `2J − I` und Rang 4. Stimmt die Koordinatenumrechnung?
2. **Satz Z (§1.3).** Schritte 1–5 einschließlich aller Rangfälle. Besonders: (∗) aus Lemma P bei Multimengen mit zwei Elementen; die Ausbreitung in Schritt 3 (mindestens drei verschiedene gute Hyperebenen außerhalb des Bogens); Rang 3 („keine drei Tangenten durch einen Punkt“ für `q` ungerade) und Rang 4. Ist (G) richtig formuliert, und gilt die gierige Bogenverlängerung `q + 5 − 2r > C(2r−3,3)(r−3)`?
3. **Muster (K) (§1.2) und `T`-Sterne-Profil (§2.1).** Stimmen Profil und Kreuzung für (K)? Stimmen `B′ = T[Jt² − (q²−2)t] − q²(q−1)`, der Zulässigkeitsbereich für `T` und die Ü-Prüfung?
4. **Abgleich mit RESTMENGE.** Fable verschiebt die Entscheidung auf die Restmenge für `T` Sterne (`#R = q² − T(qt+1)`, Differenzen meiden `K`). Ist das richtig, und was folgt aus deinen Werten `M(Λ)` (exakt 9 bei `q = 5`, 27 bei `q = 9` FC; LP-Schranken bis `q = 11`) für die Bereiche von `T` und `t` bei `q = 5, 7, 8, 9, 11`?

**Abbruchregel.** Ein nicht in wenigen Zeilen reparierbarer Fehler: Stelle und Gegenbeispiel nennen, weiter zur nächsten Teilfrage.

**Form.** Am Ende eine Tabelle: Aussage | Urteil (richtig / Lücke, reparierbar / falsch) | Begründung in einem Satz | Reparatur. Code vollständig, Rohausgabe unverändert.
