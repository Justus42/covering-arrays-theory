Du arbeitest an der offenen Kernfrage über Covering Arrays auf der Diagonale `t = q`. Die Dateien der Lesebasis (unten) sind vollständig. Gesucht sind **Ideen zweiter Ordnung mit einem ersten prüfbaren Schritt, keine fertigen Beweise**. Erfinde keine Ergebnisse. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung.

**Antwortdisziplin.** Entscheide früh, welche Ansätze du ausarbeitest, und schreib dann. Beginne mit dem Ergebnis in höchstens fünf Zeilen. Gesamtumfang höchstens 4.000 Wörter. Keine langen Beweisversuche.

**Gegenstand.** `S ⊆ [q]^n`, `n = q+2`, heißt echt, wenn jede achsenparallele 2-Fläche getroffen ist. Setze:
- `B = q^q`, `d = |S| − B`, `J = C(n,2)`;
- für `x ∉ S` ist `t(x)` die Zahl belegter Geraden durch `x`;
- eine Fläche `F` (Orientierung `{i,j}`) hat Punktzahl `m_F`, Projektionen `A`, `B′` und Gitter `G_F = A × B′`;
- Wert `v(F) = Σ_{x∈G_F∖S} 2/t(x)`.
`F` heißt ε-wertvoll, wenn `m_F ≥ 2` und `v(F) ≥ εq(m_F−1)`. Dann gilt `min(a,b) ≥ εq`, und der harmonische Typ der leeren Gitterzellen ist `≤ 2/ε`. `η_ε` ist der Überschussanteil `Σ(m_F−1)/(Jd)` auf ε-wertvollen Flächen.

**Stand (alles gegengelesen, in den Dateien belegt):**
- `d ≥ 3,01·q^{q−2}` ab `q ≥ 48559`. Eigene Konstruktionen geben `d = O(q^{q−1})`.
- **Lemma R** (Fable, gegengelesen von ChatGPT): `d/q^{q−2} ≥ q²(q−1)/(q+1+Jq(η_ε+ε))`. Also verlangt `d ≤ Cq^{q−2}`, dass `η_ε ≥ 2/C − ε − o(1)`.
- **Lemma Z (offen, äquivalent zu `Δ = ω(q^{q−2})`):** Für festes `ε, C` und echte Mengen mit `d ≤ Cq^{q−2}` gilt `η_ε → 0`. Inhaltlich: Ein hypothetisches Array mit `d = O(q^{q−2})` müsste einen festen Überschussanteil auf wertvollen Flächen tragen. Zu zeigen ist, dass das unmöglich ist.
- **Satz T′:** Liegen die effizienten Gitter auf einem Träger `o(qB)`, gilt `ω`. Die quantitativen Schichtfolgerungen gelten nur mit `εc ≤ 1`.
- **Was nicht reicht:**
  - Massenzählung über 3-Schnitte ist eine Identität (`3Σk_C = q·Jd`).
  - Behrend-Schnitte zeigen, dass kein schnittlokales Argument `q^{q−2+ε}` gibt.
  - Astras Komplement-Lemma ist global leer (Wandkapazität `q²`).
  - Fables drei Überschläge (Außenzonen, wiederholte Geraden, Hochtyp-Punkte, Datei Satz E §6) gehen bei `d = Θ(q^{q−2})` alle genau auf.
  - **Zählungen erster Ordnung entscheiden Lemma Z nicht.**
- **Messung** (`KORRELATION_MESSUNG.md`), nur `q = 4, 5`, Arrays mit `d = Θ(q^{q−1})`:
  - `η_{1/2} = 0,65 / 0,12`;
  - Überschusszellen liegen nur 1,06- bis 1,5-mal häufiger in Außenzonen wertvoller Flächen als zufällig;
  - `v̄ = 11/6 / 361/189`;
  - harmonischer Typ der schweren Gitter 2,45 / 2,90;
  - keine wiederholten Geraden bei `q = 5`.

**Frage (eine).** Welches Argument **zweiter Ordnung** (Korrelationen, Varianz, Paare von Flächen, Entropie oder Shearer-Ungleichungen, Container, Polynommethode, SDP- oder Flaggen-Relaxationen lokaler Profile, Diskrepanz oder Ähnliches) könnte Lemma Z beweisen? Oder: Wie sähe eine Bauweise aus, die mit `d = O(q^{q−2})` einen festen Anteil `η_ε` erreicht?

**Lieferung.**
1. Höchstens **drei** Ansätze, je höchstens 25 Zeilen:
   - Kernidee;
   - welche Größe zweiter Ordnung sie benutzt;
   - **warum sie nicht wie die Zählungen erster Ordnung genau aufgeht** (konkret: welcher Term in welcher Bilanz um welchen Faktor kippen soll).
2. Zu jedem Ansatz **ein erster Schritt**, der in einem kleinen Auftrag prüfbar ist: ein Lemma mit genauer Aussage, eine Rechnung an den Arrays `q = 4, 5` oder ein kleines Modellproblem.
3. Zu jedem Ansatz die Erfolgsaussicht (hoch, mittel, gering) mit Grund in einem Satz.
4. Abschluss in einem Satz: welcher Ansatz zuerst, und warum.

Bricht ein Ansatz schon im ersten Schritt, sag es und nimm den nächsten.

**Lesebasis** (unter `docs/fernziel/`):
- `claude/R3_TQ_SATZ_E_FABLE.md`: Satz T′, Lemma R, Lemma Z, §6 Überschläge.
- `R3_TQ_GEGENLESE_T_STRICH_R_CHATGPT.md` und `R3_TQ_GEGENLESE_LEMMA_R_CHATGPT.md`: Korrekturen und Präzisierungen.
- `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`: K3, K4, warum Astras Lemma leer ist.
- `R3_TQ_IDEEN_ORDNUNG_SICHTUNG_CLAUDE.md`: Identität, Behrend.
- `messung/KORRELATION_MESSUNG.md` und `R3_TQ_KORRELATION_LEMMA_R_ABNAHME_CLAUDE.md`: Messzahlen.
- `claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: Satz T.
- `messung/SATZ_T_MESSUNG.md`: Profil der besten Arrays.
