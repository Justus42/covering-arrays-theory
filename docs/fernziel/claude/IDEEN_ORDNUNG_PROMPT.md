Du arbeitest an einer offenen Frage über Covering Arrays auf der Diagonale `t = q`. Die beigefügten Dateien sind die vollständige Lesebasis. Gesucht sind **Ideen mit einem ersten prüfbaren Schritt, keine fertigen Beweise**. Erfinde keine Ergebnisse. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung.

**Gegenstand.** Für ein echtes Array `S ⊆ [q]^n`, `n = q+2`, das jede achsenparallele 2-Fläche trifft, sei `d = Δ = |S| − q^q`.

**Stand (in den Dateien belegt):**
- **Unten:** `Δ ≥ 3,01·q^{q−2}` für `q ≥ 48559`, für echte Arrays (Satz Q mit M und N, Datei `R3_TQ_KOMBINATION_MN_CHATGPT.md`). Die Methode mittelt über alle 3-Schnitte. Gute Schnitte (`ρ_C` nahe 1) sind nach D4′ starr: genau zwei starke Ebenen und etwa `q` strukturierte Zweier, also im Wesentlichen `S₂` oder `S₃(q)`. Die Grenze dieser Methode liegt bei etwa 3,011.
- **Oben:** eigene Rang-Konstruktionen mit `Δ ≤ (3 + o(1))·q^{q−1}` (FERNZIEL). Publiziert ist nur `Θ(q^q)`.
- **Satz T** (`R3_TQ_M3P_GEGENKONTO_FABLE.md`, K3): Schicht- und Boxarchitekturen kosten `Ω(q^{q−1})`.
- **J2** (`R3_TQ_ISOLIERT_CHATGPT.md`): Unter reiner Isolation schwerer Flächen gilt `Δ ≥ (8 − o(1))·q^{q−2}`. Eine robuste Fassung für gemischte Konten fehlt (Lücke K).
- **Messung** (`SATZ_T_MESSUNG.md`): Die besten bekannten Arrays (`q = 4`: `d = 84`; `q = 5`: `d = 1125`, also `d/q^{q−2} = 5,25` bzw. `9`) haben keine isolierten schweren Flächen, sondern Blöcke und Schichten.
- Unter M3P (Projektionsmengen gekoppelt) ist kein Gegenkonto mehr bekannt. Offen sind nur Bauweisen mit verstreuten schweren Gittern (ANSAETZE, Zeile `TQ-PROJ`).

**Hinweis (Claude, Umformung, nicht geprüft).** Aus der Bilanz von Q4, `(qJ + q + 1)d = (q−1)B + n₀ + Z + G + qP₁`, folgt: `d/q^{q−2} → ∞` verlangt entweder `ρ̄ → 3` (fast alle Überschussmasse in teuren Schnitten) oder dass die Restterme `n₀ + qP₁ + (Z + G − ρ̄·qJd/3)` schneller wachsen als `q³d`. Prüfe das selbst, bevor du es benutzt.

**Frage (eine).** Ist für echte Arrays `Δ = ω(q^{q−2})`, also `Δ/q^{q−2} → ∞`? Wenn ja, wie könnte man das beweisen? Wenn nein, wie sähe eine Bauweise mit `Δ = O(q^{q−2})` aus, die alle bekannten Hindernisse umgeht (Satz T, H2, I, G3, N5, Starrheit guter Schnitte)?

**Lieferung.**
1. Höchstens **drei** Ansätze, je höchstens 25 Zeilen: Kernidee, welches bekannte Hindernis oder Werkzeug sie nutzt und warum sie nicht an denselben Stellen scheitert wie Satz Q und J2.
2. Zu jedem Ansatz **einen ersten Schritt**, der in einem kleinen Auftrag prüfbar ist: ein Lemma mit genauer Aussage, eine Rechnung an `q = 4, 5` (Arrays `CA(340;4,6,4)`, `CA(4250;5,7,5)`) oder ein Gegenbeispielkandidat.
3. Zu jedem Ansatz deine Einschätzung in einem Satz: Erfolgsaussicht (hoch, mittel, gering) mit Grund.
4. Abschluss in einem Satz: welcher Ansatz zuerst, und warum.

Keine langen Beweisversuche. Bricht ein Ansatz schon im ersten Schritt, sag es und nimm den nächsten. Kein Code nötig.
