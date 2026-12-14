# Auftrag G (ChatGPT): Trägt die Kopplung der Projektionsmengen die Ordnung? (`t = q`)

**Ziel (eines):** Entscheiden, ob es unter der Kopplung der **Projektionsmengen** (M3P) noch ein Gegenkonto mit `d = O(q^{q−2})` gibt. Konkret: Lässt sich das dichte Konto aus C (oder F) so wählen, dass jede 2-Fläche in allen `q` Schnitten durch sie dieselben Projektionsmengen hat?

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_ITERATION_CHATGPT.md` (C): Profile `P`, `P_1`, 2.2, `P_3`, Flächentabelle §3
- `R3_TQ_M4_CHATGPT.md` (E): §1, die OOOO-Konstruktion `R × T`
- `claude/R3_TQ_ITERATION_FABLE.md`: Dreibein und Lemma N5
- `R3_TQ_E_ABNAHME_CLAUDE.md` und `R3_TQ_F_FABLE_ABNAHME_CLAUDE.md`: Einordnung

Keine Literaturrecherche, keine Repo-Änderung.

**Definition M3P.** Zu M3+ kommt hinzu: Für jede 2-Fläche `F` und jede ihrer beiden freien Achsen `i` ist die Projektionsmenge `π_i(F) ⊆ [q]` fest. Jeder der `q` Schnitte durch `F` zeigt `F` mit genau diesen Projektionsmengen, nicht nur mit ihren Größen.
- Echte Arrays erfüllen M3P. Jede M3P-Untergrenze gilt also für sie.
- Das Dreibein-Konto (M3+-Grenze 4) fällt nach N5 schon in einem 4-Schnitt weg.

**Ausgangslage und Ansatz.**
- In `R × T` (E §1) hängt die Projektionsmenge jeder 2-Ebene nur von den **äußeren Symbolen** der fixierten Koordinaten ab: Es sind zwei äußere Blöcke mal alle inneren Werte. Eine solche Regel, „Projektionsmenge = Funktion der Flächenparameter“, könnte global konsistent sein.
- Im C-Konto sind die OO-Flächen aktiv mit Projektionsgrößen `(2r, 2r)`. Die OA-Flächen hängen von `f(s)` ab. E zeigt außerdem: Bei ungünstiger Wahl von `f` scheitert schon M4 (Paritätslemma). Wähle `f` also bewusst.

**Teilfragen (zwei):**
1. **Dichter Teil.** Gib eine globale Regel für die Projektionsmengen aller aktiven OO-Flächen an. Für jeden OOO-Schnitt (alle Sonderwerte am Anker) muss es dann eine lochfreie Menge mit Ebenen `(q+1, 2r, 2r)` und genau diesen Projektionsmengen geben, und dieselbe Regel muss zu den `P_1`-Ankerebenen passen. Oder beweise, dass keine solche Regel existiert.
2. **Entscheidung.** Genau eine der beiden Antworten ist zu liefern:
   - **(Ja)** ein vollständiges M3P-Konto mit `d = O(q^{q−2})`: Teil 1 plus OA/AA-Flächen, F1/F2, Positivität wie in C §4. Dann trägt auch M3P die Ordnung nicht; gib die Konstante `d/q^{q−2}` an.
   - **(Nein)** ein Hindernis, das jedes M3P-Konto mit `ρ̄ ≤ λ < 3` trifft, oder wenigstens alle Konten aus dichten Profilen mit `k = Θ(q²)`. Dazu die Folgerung für echte Arrays: eine Konstante über 4 oder die Ordnung.

**Prüfpflicht.**
- Jede Regel oder Konstruktion mit eigenem Code für `q = 9` und `q = 15` prüfen. Für jeden Schnitttyp (OOO, OOA, OAA, AAA) und alle Parameterwerte sind die lokalen Mengen zu bauen und alle Projektionsmengen mit der Regel zu vergleichen.
- Jedes Hindernis an K2 und an einer zufälligen dichten echten Menge prüfen; echte Mengen erfüllen M3P immer.
- Ein Hindernis darf das Dreibein-Ergebnis (N5) nicht widersprechen.

**Abbruchregel.** Ein Durchgang. Ist Teilfrage 1 nicht entschieden, gehe nicht zu Teilfrage 2. Liefere die beste Teilregel (welche Schnitttypen passen) und das Hindernis in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_PROJEKTION_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ja (mit Konstante) oder Nein (mit Folgerung für echte Arrays) oder offen.
