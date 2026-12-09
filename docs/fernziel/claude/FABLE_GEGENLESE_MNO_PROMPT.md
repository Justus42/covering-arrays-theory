Du liest einen Beweis gegen, den ein anderes Modell (ChatGPT) geschrieben hat. Die beigefügten Dateien sind die vollständige Lesebasis. Deine Aufgabe ist, **Fehler zu finden, nicht zu verbessern**. Erfinde nichts. Jede Aussage trägt einen Status: geprüft, korrigierbar (mit Korrektur) oder falsch.

**Gegenstand.** Für ein echtes Array `S ⊆ [q]^n`, `n = q+2`, das jede achsenparallele 2-Fläche trifft, sei `Δ = |S| − q^q`. Deine eigene frühere Arbeit (`R3_TQ_DICHOTOMIE_FABLE.md`, Satz Q) gab `Δ ≥ 3,0008·q^{q−2}` ab `q ≥ 10⁸`. Drei neue Lieferungen bauen darauf auf:
- **N** (`R3_TQ_STABILITAET_D4_CHATGPT.md`): ersetzt D3/D4 durch D3′ (`ρ ≥ 1 − 12/q`) und D4′ (Fehler `16/q`, Bereich bis `u = 1/27`) für `q ≥ 4592`.
- **M** (`R3_TQ_FALL_B_CHATGPT.md`): ersetzt Q2 Fall b (`nzh ≤ 6k`) durch `nzh ≤ 4k + R_C` mit `R_C = [Z_C − (q−4)k]_+/(q−1)` und absorbiert den Rest gekoppelt (M4/M5).
- **O** (`R3_TQ_KOMBINATION_MN_CHATGPT.md`): verbindet M und N und behauptet **`Δ ≥ 3,01·q^{q−2}` für `q ≥ 48559`**.

M und O hat bisher nur ein Claude-Modell geprüft. N hat ChatGPT selbst gegengelesen. Deshalb brauchen wir eine Prüfung durch ein Modell, das an keinem der Beweise beteiligt war.

**Prüfpunkte (sieben, in dieser Reihenfolge):**
1. **M1/M2:** die Verlustzerlegung `6k − nzh = D_C + L_C + zh` und `a_F b_F − m_F ≤ (q+1)(m_F − 2) + 2`. Ist die Kirschenzahl je Punkt wirklich `C(j_p, 2)`?
2. **M3:** der Zeuge `C_*` (zwei disjunkte Diagonalen) mit `nzh = 6k`. Widerlegt er wirklich jeden reinen Faktor unter 6?
3. **M4/M4a:** die Restkontrolle `R_C ≤ α k_C y_C + 4k_C/(Q−1)` und die gekoppelte Ungleichung `(4+θ)b ≥ θ − αy − H`. Wird `Z_C` irgendwo doppelt verbraucht, einmal im Rest und einmal in `ρ̄` aus Q4?
4. **M5/O3:** die Auflösung `ρ̄ ≥ 1 + (I − HA)/(1 + αA) − e`. Gilt `y ≥ ∫ b(s) ds` auch für Schnitte mit `ρ_C < 1`?
5. **N Kern:** N1c (schwache Produkte über wiederholte Inzidenzen, `Σ_B R_v = R`, die Funktion `g`) und das Rücksetzen in N3d (`D_* ≤ (9/4)fq − 2`). Das sind die neuen Ideen von N. Den Rest von N nur stichprobenhaft.
6. **O2:** der Fall-a-Koeffizient `θ_N(u) = 27/2 − 81u/2 − 23/(2(1−u))` als Koeffizient von `k`, eingesetzt mit `u = s + 16/Q ≥ s + 16/q`, und jeder Term von `H = 4/(Q−1) + (6 + 2/(1−U))/Q` bei `U = 1/27`.
7. **Konstante:** `c` bei `Q = 10⁵` mit exaktem Q4-Nenner (behauptet `3,010405`) und die Schwelle 48559 für `c ≥ 3,01`, nachgerechnet von Hand oder über die geschlossene Form `1/(4+θ_N) = 2(1−u)/(12 − 116u + 81u²)`.

**Lieferung.**
1. Je Prüfpunkt: geprüft, korrigierbar (mit Korrektur) oder falsch, mit dem entscheidenden Rechenschritt.
2. Findest du einen Fehler: genau sagen, ob er die Konstante 3,01 zerstört, verkleinert oder nur die Schwelle verschiebt, und dort aufhören.
3. Abschluss in einem Satz: `3,01 ab 48559` bestätigt, korrigiert (neuer Wert) oder widerlegt.

Prüfe von Hand mindestens an `S₂`, `S₃(q)` und `C_*` bei `q = 5`. Kein Code nötig.
