# Auftrag L (ChatGPT): Gegenlese Fable Q1–Q4 — `Δ ≥ 3,0008·q^{q−2}` ab `q ≥ 10⁸`

**Ziel (eines):** Unabhängig prüfen, ob Fables Beweis (`claude/R3_TQ_DICHOTOMIE_FABLE.md`) korrekt ist. Fehler finden, nicht verbessern. Das Ergebnis wäre eine neue Untergrenze für echte Covering Arrays auf der Diagonale `t = q`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Lesebasis unter `docs/fernziel/`:
- `claude/R3_TQ_DICHOTOMIE_FABLE.md`: der zu prüfende Beweis
- `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D): §D3, §D4, insbesondere der Absatz „Rollen“ und die Menge `I`
- `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md`: meine Prüfung, als Vergleich. Erst lesen, wenn die eigene Prüfung fertig ist.

**Prüfpunkte (fünf, in dieser Reihenfolge):**
1. **Q1:** Liegt jede Kirsche an genau einem Paar `(p, a)`? Ist die Summierung von `(z+h)/2` gleich `Σ_{Z∪H} m_F`?
2. **D4-Zwischenaussagen:** Folgt aus dem Text von D wirklich
   - (ii) „die übrigen Ebenen jeder H-Klasse tragen höchstens `5uq` Überschuss“ und
   - (iii) „mindestens `(1−8u)q` Ebenen der dritten Klasse mit genau zwei Punkten `p₁ ∈ X*∖Y*`, `p₂ ∈ Y*∖X*`“?

   Achte besonders auf Punkte in `X* ∩ Y*` und auf Ebenen der Menge `I` mit mehr als zwei Punkten.
3. **Q2 Fall a:** die Bilanz `nzh ≤ Σ j_p − 4·str + t₃` und die Schranke `t₃ ≤ 20uq`.
4. **Q3:** die Ungleichungskette, insbesondere welche Abschätzung der Zahl guter Schnitte (`≥ K_g/((1+2u)q)` bzw. `≤ K_g/((1−u)q)`) an welcher Stelle benutzt wird.
5. **Q4:** die Mittelung `ρ̄ − 1 ≥ ∫ κ_q(s+δ_q) ds − ê(q)` (Schichtformel für den überschussgewichteten Mittelwert) und die Bilanz `Z + G ≥ ρ̄·qJd/3`. Dazu die Werte der Tabelle für `q = 10⁸, 10¹⁰` exakt nachrechnen.

**Prüfpflicht.** Eigener Code für Punkt 5 (exakte oder hochgenaue Rechnung). Die Bilanz an K2 (`Σ x_i ≡ 0`, `q = 3, 4`) und an einer Zufallsmenge prüfen. Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Findet sich ein Fehler, genau benennen, ob er die Konstante zerstört, verkleinert oder nur die Schwelle verschiebt, und dann aufhören.

**Lieferung.** Eine Markdown-Datei `R3_TQ_GEGENLESE_Q_CHATGPT.md`. Je Prüfpunkt: korrekt, korrigierbar (mit Korrektur) oder falsch. Am Ende ein Satz: Konstante bestätigt (Wert, Schwelle), korrigiert oder widerlegt.
