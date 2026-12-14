# Auftrag (Fable über die Bridge): Lemma Z in Klasse (a) — K2-Inseln

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT. **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Rahmen

Deine Lieferung `claude/R3_TQ_LEMMA_Z_FABLE.md` mit Gegenlese `R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md` und Abnahme `R3_TQ_LEMMA_Z_ABNAHME_CLAUDE.md` (Bezeichnungen von dort). Bewiesen (B): W0, W1, (★), Satz A (Nabenschranke `D`), Satz A′ mit Korollar (keine halbvollen Würfel), Lemma D (dicht ⇒ `v(F) ≤ (3/4)q² − (2/3)q`, global nur `c ≥ 8/3`). Paritätszeuge K2: alle Würfel dicht, `d = (q−1)B`.

## Ziel (eines)

**Lemma Z in Klasse (a) ohne Zusatzannahme:** Jede Fläche ist voll oder hat höchstens `L` Punkte (`L` fest oder `L² = o(q)`). Zu zeigen: `d = ω(q^{q−2})`, gleichwertig `η_ε → 0` auf Arrays mit `d ≤ Cq^{q−2}`. Oder eine Folge in Klasse (a) mit `d = O(q^{q−2})` und konstantem Anteil voller Flächen.

Teilfragen, in dieser Reihenfolge:

1. **Ausbreitung.** Deine Vermutung aus §1.6: Dichte Paare `(F, c)` erzwingen weitere dichte Paare, bis K2-artige Inseln entstehen, die fast nur Zellen hohen Typs haben. Präzise fassen und beweisen oder widerlegen. Ansatz frei, z. B. (★) auf die Familie der dichten vollen Flächen, Bilanz `Σ_Q ε_Q = d` je Tripelorientierung (gibt nur `O(qd)` dichte Würfel — wo genau fehlt der Faktor `q`?), oder Zählung über 4-Würfel.
2. **Kosten einer Insel.** Wenn eine volle Fläche in `≥ εq` dichten Richtungen liegt: Folgt `v(F) = o(q²)` (dann ist sie nicht wertvoll) oder ein globaler Überschuss `ω(q^{q−2})`?
3. **Rückfall:** Lemma Z in Klasse (a) unter einer schwächeren Zusatzannahme als bisher (z. B. Zahl der dichten Würfel `o(q·d)`), mit genauer Stelle, an der es ohne sie hängt.

## Form

Beweise vollständig, von Hand nachprüfbar. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: Teilfrage 3 mit dem besten Teilergebnis. Bekanntes nicht wiederholen, nur verweisen.
