# Auftrag E (ChatGPT): Übersteht das M3+-Gegenkonto eine 4-Schnitt-Kopplung? (`t = q`, Ordnung)

**Ziel (eines):** Entscheiden, ob die Flächenkennzahlen des Gegenkontos aus Auftrag C sich in **jedem 4-Schnitt** durch eine echte lochfreie Menge realisieren lassen. Davon hängt ab, ob eine 4-Schnitt-Kopplung (M4) ein Weg zur Ordnung `Δ(q, q+2, q) = ω(q^{q−2})` sein kann.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`, Bezeichnungen wie in der Lesebasis. Lesebasis unter `docs/fernziel/`:
- `R3_TQ_ITERATION_CHATGPT.md`, vollständig: Gegenkonto, Profile `P`, `P_1`, 2.2, `P_3`, Flächentabelle §3
- `R3_TQ_CD_ABNAHME_CLAUDE.md`: Einordnung
- `R3_TQ_FLAECHENTREU_CHATGPT.md`: §1 (M3+, Kettenargument), F1/F2

Keine Literaturrecherche, keine Repo-Änderung. Parallel läuft ein unabhängiger Auftrag F (Konstante von M3+); nicht darauf eingehen.

**Definition M4.** Zu M3+ kommt hinzu: Jeder 4-Schnitt `W` (vier freie Achsen) bekommt eine echte lochfreie Menge `S_W ⊆ [q]^4`, also jede 2-Ebene getroffen. Jede 2-Fläche `F ⊂ W` hat in `S_W` genau die globalen Kennzahlen `(m_F, a_F, b_F)`.
- Gleichheit der Punktmengen zwischen verschiedenen 4-Schnitten wird **nicht** verlangt. Mit ihr wäre man nach dem Kettenargument (B2 §1) beim Originalproblem.
- Echte Arrays erfüllen M4. Jede M4-Untergrenze gilt also für sie.

**Teilfragen (zwei):**
1. **Kernfall OOOO.** Gesucht ist ein 4-Schnitt mit vier gewöhnlichen Achsen, alle Sonderwerte am Anker. Verlangt ist eine Menge `S ⊆ [q]^4` mit:
   - jede achsenparallele 2-Ebene (sechs Orientierungen, je `q²` Ebenen) hat genau `q + 1` Punkte;
   - beide Projektionen jeder solchen Ebene haben Größe `2r`, bei `q = 3r`, `r` ungerade.

   Daraus folgt `|S| = q²(q+1)`. Existiert eine solche Menge? Kandidat: translationsinvariante Familien `{(x, x+u, x+v, x+w) : (u,v,w) ∈ L₄}`, `|L₄| = q(q+1)`, analog zu `P`. Entscheide durch Konstruktion (Ja) oder durch Beweis der Unmöglichkeit (Nein), mindestens für alle großen `q` der Folge.
2. **Mischtypen.** Nur wenn 1 mit Ja beantwortet ist: Behandle die 4-Schnitte mit 1, 2 und 3 freien Sonderachsen nach der Flächentabelle §3 von C, mit den OA-Projektionen abhängig von `f(s)`, ebenso. Ergebnis: Ist das ganze C-Konto M4-realisierbar?
   - Bei Nein an einer Stelle: Ist das Hindernis robust? Gemeint ist, ob es jedes M3+-Konto mit `ρ̄ ≤ λ < 3` trifft oder nur dieses.

**Prüfpflicht.**
- Jede behauptete Realisierung mit eigenem Code für `q = 9` und `q = 15` vollständig nachzählen: alle 2-Ebenen, Lochfreiheit, Überschüsse der 3-Schnitte.
- Jede Unmöglichkeitsaussage darf echte Mengen nicht verbieten; prüfe sie an K2 und an einer zufälligen dichten echten Menge.

**Abbruchregel.** Ein Durchgang. Ist Teilfrage 1 nicht entschieden, gehe nicht zu Teilfrage 2. Liefere stattdessen die besten Teilkonstruktionen (welche Bedingungen erfüllt, welche nicht) und das Hindernis in einem Satz.

**Lieferung.** Eine Markdown-Datei `R3_TQ_M4_CHATGPT.md`. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung. Am Ende ein Satz: Ist das C-Konto M4-realisierbar (Ja / Nein / offen), und gegebenenfalls: Ist das Hindernis robust?
