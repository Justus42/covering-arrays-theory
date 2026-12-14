# Auftrag (Fable über die Bridge): Lemma Z über Klasse (a) hinaus — fast volle Flächen und die Schwelle `L`

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist.

## Rahmen

Deine Lieferungen `claude/R3_TQ_LEMMA_Z_FABLE.md` und `claude/R3_TQ_K2_INSELN_FABLE.md` mit Gegenlesen und Abnahmen (Bezeichnungen von dort). Jetzt **B**: W0, W1, (★), W2, Lemma K, Satz I und **Korollar Z(a)** (Lemma Z in Klasse (a) für `L² = o(q)`, `d ≥ q^{q−3/2}/(64L)`). Nach Lemma R haben wertvolle Flächen `min(a_F, b_F) ≥ εq`. Offen sind also wertvolle Flächen, die nicht voll sind.

## Ziel (eines)

**Lemma Z für eine Klasse (a′), die fast volle Flächen zulässt:** Jede Fläche hat `m_F ≤ L` oder ist fast voll (`m_F ≥ (1−δ)q` und Teilpermutation bis auf `o(q)` Doppelungen, oder eine passendere Definition, die du begründest). Zu zeigen: `η_ε → 0` für kleine `δ` und `L² = o(q)`, oder die genaue Stelle, an der W2 bzw. (★) ohne exakte Vollheit bricht.

Teilfragen, in dieser Reihenfolge:

1. **Robuste W2.** Gilt eine Würfel-Dichotomie mit Fehlertermen: fast lateinisch oder wenige fast volle Flächen je Orientierung? Welche Rolle spielt die Bedingung, dass die gemeinsame Gerade einer fast vollen und einer leichten Fläche einen Punkt trägt (in (★) war das exakt)?
2. **Robuste (★) und Lemma K.** Fehlerterme quantifizieren; reicht das für eine Fassung von Satz I?
3. **Schwelle `√q ≲ L < q/2` in Klasse (a)** (kurz): Hängt es nur an `λ_{p,i} ≤ (q+1)(L−1)`, und lässt sich `Σλ²` ohne diese Maximalschranke besser abschätzen?

Teilpermutationen mit `m ≤ q/2` (Dreibeine, `𝔓_k`) sind **nicht** Gegenstand.

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis, genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
