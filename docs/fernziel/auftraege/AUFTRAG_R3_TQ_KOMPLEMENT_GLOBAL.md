# Auftrag (ChatGPT): KOMPLEMENT-GLOBAL — Astras Komplement-Lemma global machen

**Ziel (eines):** Astras lokales Lemma (Komplement schwerer Gitter) über alle schweren Flächen summieren, mit expliziter Kontrolle der Mehrfachzahlung. Dann feststellen, ob das Ergebnis nur eine Konstante gibt oder einen Faktor, der mit kleinen Gittern wächst, also einen möglichen Weg zu `Δ = ω(q^{q−2})`.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Keine Literaturrecherche, keine Repo-Änderung. Ein Durchgang.

**Lesebasis** (vollständig):
- `docs/fernziel/openrouter/R3_TQ_IDEEN_ORDNUNG_ASTRA.md`, §1: das Lemma.
- `docs/fernziel/R3_TQ_IDEEN_ORDNUNG_SICHTUNG_CLAUDE.md`: Einordnung, Identität `3Σk_C = q·Jd`, Behrend-Grenze.
- `docs/fernziel/messung/ORDNUNG_MESSUNG.md` und `ORDNUNG_MESSUNG_ABNAHME_CLAUDE.md`, M3: Mehrfachnutzung an `q = 4, 5`.
- `docs/fernziel/claude/R3_TQ_DICHOTOMIE_FABLE.md`, Q4: die Bilanz `(qJ + q + 1)d = (q−1)B + n₀ + Z + G + qP₁` und die Bedeutung von `t(p)`, `G`, `P₁`, `n₀`.
- `docs/fernziel/claude/R3_TQ_M3P_GEGENKONTO_FABLE.md`: Satz T, zum Vergleich.

**Bezeichnungen** (wie bei Astra):
- `F` ist eine Fläche mit `m_F ≥ 3`, Orientierung `{i, j}`, Projektionen `A`, `B′` der Größen `a`, `b`.
- `V = ([q]∖A) × ([q]∖B′) ⊂ F`.
- Lemma: `W_F + D_F + Σ_{p∈V} (t(p) − 1)_+ ≥ q(q−1) − (q−a)(q−b)`.

**Vorgeprüft (Claude, von Hand, bitte selbst nachprüfen):**
- Das Lemma ist richtig. Die Geraden `L_i(p)`, `L_j(p)` durch `p ∈ V` sind leer, also zählt `t(p)` nur Richtungen außerhalb von `{i, j}`.
- Ein Wandpunkt `x` (Teil von `W_F`) mit `x_i ∈ A` liegt zusammen mit einem Punkt `y ∈ S ∩ F` mit `y_i = x_i` in einer Querfläche `G` der Orientierung `{j, k}`. Dabei ist `k` die Koordinate, in der sich die Nachbarfläche von `F` unterscheidet. Also `m_G ≥ 2`: Wandzahlungen kosten Überschuss. Dieselbe Querfläche kann aber von vielen `F` beansprucht werden.
- An `q = 4, 5` ist die Vielfachheit der Zahlerzellen klein (meist 1, höchstens 10). Der lokale Bedarf übersteigt die einfach gezählten Zellen um den Faktor 11,4 bzw. 4,4. Die Wand- und Wiederholungsterme tragen also den Großteil.

**Teilfragen (drei, in dieser Reihenfolge):**
1. **Wandzahlungen.** Schätze `Σ_F W_F` über alle schweren `F` nach oben ab, durch den Überschuss der Querflächen. Wie oft wird eine Einheit `m_G − 1` höchstens beansprucht? Ist die Schranke linear in `m_G − 1` oder nur quadratisch (`C(m_G, 2)`)? Gib die Vielfachheit explizit an, mit Extremfall.
2. **Geraden- und Wiederholungsterme.** Schätze `Σ_F (D_F + Σ_{p∈V(F)} (t(p) − 1)_+)` durch globale Größen der Q4-Bilanz ab (`P₁`, `G`, Geradenwiederholungen), wieder mit expliziter Vielfachheit. Eine leere Zelle `p` liegt in `C(n,2)` Flächen; wie viele davon können sie als Zahler beanspruchen?
3. **Zusammenführung.** Die linke Seite ist `Σ_F [q(q−1) − (q−a_F)(q−b_F)]`, bei `a = b = δq` etwa `(2/δ − 1)·m_F` je Fläche; die rechte Seite stammt aus 1 und 2. Was folgt für `d`? Genauer:
   - Gibt das nur eine Konstante, oder einen Faktor, der wächst, wenn die schweren Gitter klein werden (`δ → 0`)?
   - Unter welcher Bedingung an die Verteilung der Gittergrößen folgt `d/q^{q−2} → ∞`?
   - Prüfe das Ergebnis gegen die Behrend-Grenze aus der Sichtung: Kein schnittlokales Argument gibt `q^{q−2+ε}`.

**Prüfpflicht.** Eigener Code:
- Die Ungleichungen aus 1 und 2 an K2 (`Σ x_i ≡ 0` in `[q]^n`, `q = 3, 4`) und an zufälligen echten Mengen (K2 plus Zufallspunkte, `q = 3, 4`) nachzählen.
- Die tatsächliche Vielfachheit mit deiner Schranke vergleichen.

Rohoutput beilegen.

**Abbruchregel.** Ein Durchgang. Ist die Vielfachheit in 1 oder 2 nicht beschränkbar (Beispiel angeben) oder gibt 3 nur eine Konstante: das klar sagen, die beste bewiesene Aussage liefern und aufhören. Keine Arbeit an Lemma S oder an D4′.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`. Status je Aussage (Beweis, Skizze, Vermutung). Am Ende ein Satz: was die globale Fassung liefert (Konstante, Bedingung für `ω` oder nichts), mit Grund.
