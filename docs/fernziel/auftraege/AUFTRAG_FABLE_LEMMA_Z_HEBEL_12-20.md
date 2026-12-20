# Auftrag (Fable): Ein anderer Hebel für Lemma Z

Repo: github.com/Justus42/covering-arrays-theory (`main`, nur lesen; Ergebnis als eigener PR). Stand 20.12.2026.

**Ziel.** Sei `S ⊆ [q]^{q+2}` ein Covering Array der Stärke `q` mit `B + d` Zeilen, `B = q^q`, `Q = q^{q−2}`. Lemma Z sagt: `d = ω(Q)` für `q → ∞`. Offen ist das Fenster `d ≤ CQ` mit festem `C`, auch schon für geradeneinfache Arrays (keine zwei Zeilen im Abstand 1). Finde einen Hebel, der das Fenster angreift, ohne an den unten genannten Stellen hängen zu bleiben. Auch die Gegenrichtung zählt: eine Familie mit `d = O(Q)` oder ein belastbarer Grund, warum es sie geben könnte.

Den Weg wählst du selbst. Ein neuer Blickwinkel mit einem kleinen, sauber bewiesenen Schritt ist mehr wert als eine weitere Umformung der bisherigen Kette. Du darfst die Reduktion auf Ankerschichten ganz verlassen.

**Zuerst lesen:** `docs/UEBERGABE_R3R4_2026-12-20.md`, dann Nachtrag 106–115 in `docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md` und die Zeilen zu Lemma Z in `docs/ANSAETZE.md` (`TQ-…`). Den Rest nur nach Bedarf.

**Was steht (B):**
- Im Fenster haben `≥ (½ − o(1))q` Ankerschichten `S_λ` (Größe `Q + c_λ`) ein Konfliktmatching `M_λ ≥ qc_λ/(8C)` (Nr. 283, 285). Konflikt heißt Abstand `≤ 2`.
- Für nabenarme Arrays genügt (St): `M < κq²c` für Schichten mit `c ~ Q/q²` (Nr. 302).
- Für festes `c` gilt `M = O(q^{3/2})`. Bei gruppenaffinen guten Scheiben gilt sogar `M ≤ c` (Nr. 305, 307).
- Die Paarbilanz gibt `d ≥ (2 − o(1))Q`.

**Wo die bisherige Kette hängt:**
- **(St) im Fenster:** Nr. 287 garantiert dort kein Korrekturmultiset. Nicht ausgeschlossen sind Defekte, die sich relativ zu jedem exakten OA über einen Radius von rund `0,417q` hinaus ausbreiten. Kleines `K` hilft nicht (Nachtrag 114, 115).
- **Nabenarmut:** Der Weg über Nahpaare bräuchte sehr wenige Kugellöcher (`H_0 = O(B/√q)`). Die Paarbilanz gibt nur `O(qB)` (Nr. 306).

**Was schon gescheitert ist:** Hall-Transport, Delsarte/Gram, Mehrwürfel-Kanten und die Summe über alle Farben enden jeweils an einer exakten Identität in denselben ersten Momenten (`TQ-HALL`, `TQ-DELSARTE`, `TQ-MEHRWUERFEL`, `TQ-WEG4`). Kriterium B in der Form über `Λ` scheitert an der Nabenlage (`TQ-LOCHSCHNITT`). Lineare und affine Zeugenmodelle sind als Gegenbeispiele ausgeschlossen (Nr. 292–294, 296, 297).

**Prüfe jeden neuen Hebel vor dem Ausarbeiten:**
1. Benutzt er mehr als erste Momente und Paarzahlen?
2. Bleibt sein Ziel richtig, wenn man dem Array Zeilen hinzufügt (Fenster `C → C + 1`)? Wenn nicht, muss Minimalität wesentlich eingehen.
3. Übersteht er das abstrakte Zählmodell aus Nr. 303 und die Streifen aus Nr. 301?

**Abbruch:** Trägt nach ernsthaftem Versuch kein Hebel, liefere die zwei besten Kandidaten mit der genauen Stelle, an der sie hängen, und je einer kleinsten prüfbaren Teilfrage. Das ist ein vollwertiges Ergebnis.

**Lieferung:** `docs/fernziel/claude/R3_TQ_LEMMA_Z_HEBEL_FABLE.md` auf frischem Branch von `main` mit eigenem PR.
- Oben ein Kurzergebnis in höchstens zehn Zeilen und eine Tabelle: Aussage, Belegart (bewiesen / gerechnet / vermutet), Geltungsbereich.
- Beweise vollständig, Vermutungen klar getrennt.
- Rechnungen nur, wenn sie etwas entscheiden, dann mit Skript, Ausgabe und SHA256SUMS unter `scripts/fernziel/lemma_z_hebel/`.
- `docs/THEOREMS.md`, `docs/RUN_LOG.md`, `STATUS.md` und `verifiers/` nicht ändern.
