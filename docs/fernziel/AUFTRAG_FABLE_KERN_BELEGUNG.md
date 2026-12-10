# Auftrag (Fable über die Bridge): Was kostet die Belegung eines starren Kerns? (F4 als Theoriefrage)

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Lesebasis (alle mitgeschickt)

Deine Lieferung `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (ganz), ihre Gegenlese `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` (§1–§4, §6), die Rechnung `R3_TQ_F3_KERN_CHATGPT.md` (Modell, Ergebnis, Zeugen; Anhang nur bei Bedarf), `claude/R3_TQ_LEMMA_Z_FABLE.md` §0, `docs/THEOREMS.md` §4, `docs/UEBERGABE_R3R4_2026-12-11.md`.

## Rahmen

Gegenlese ROBUST: **B** sind C1^w, C2^w, die Bilanz mit `d ≥ (4−o(1))q^{q−2}`, Satz D^rob unter (R) (mit „Kreise und isolierte Ecken“), G.5, G.6, Satz Aff (affiner Kern: `q` gerade, `d > q^{q−1}(q−1)/3`), Doppel-Dreibein (`ε ≤ 1/4`). Frage (Q) nur für **nichtleere** Familien.

**Neu (F3, rechnergestützt):** Nichtaffine Kerne existieren. Exakte Minima `H′ = 6` (`q = 3`) und `H′ = 24` (`q = 4`, affin 64). Beide gleich `q(q−1)(q−2)`; ob das allgemein gilt, ist offen (läuft parallel bei ChatGPT). Folgerung, von mir, nicht bewiesen: Lassen sich Kerne zu jeder Dichte zusammensetzen, ist (Q) mit Ja beantwortet, und Lemma Z im Bereich (R) muss aus der **Belegung** kommen, nicht aus der Geradenstruktur.

## Ziel (eines)

**Im Bereich (R): eine Untergrenze `d = ω(q^{q−2})` aus der Belegung des Kerns**, oder ein Bau, der Kern und Belegung mit `d = O(q^{q−2})` lokal verträglich macht, oder die genaue Stelle.

Teilfragen, in dieser Reihenfolge:

1. **Belegung exakt formulieren.** In deiner Sprache aus §2.1: Für festes `i` sind die Punkte von `Λ = [q]^{q+1}` die `i`-Geraden; welche sind belegt, und welche Bedingungen gelten für die belegten Punkte auf einer Kerngeraden (`m_F ≥ εq`, Teilpermutation, Typ `≤ 2` der leeren Zellen) und über verschiedene `i` hinweg? Welche davon sind lokal (in einem Würfel), welche global?
2. **Kostet die Belegung `ω(q^{q−2})`?** Die Bilanz gibt nur `Θ(q^{q−2})`. Gibt es eine Zählung, die Belegung und Kreisstruktur von `G_u` (D^rob) koppelt und mehr liefert, etwa über die Zentrumspermutationen oder über die Verträglichkeit zweier Richtungen `i ≠ i′`? Satz-I-Technik nutzen, wenn sie passt.
3. **Nur falls 2 scheitert:** eine endliche, exakt entscheidbare Fassung (kleines `q`, z. B. ein F3-Zeuge plus Belegung, nur für ein `i` oder für zwei), die ChatGPT oder Claude Code rechnen kann. Modell präzise angeben, Gate vorschlagen (prüft das Modell, nicht den Löser).

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden, endliche Rechnungen nicht als allgemeine Aussagen ausgeben. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
