# Auftrag (Fable über die Bridge): Lemma Z in der robusten Klasse unterhalb von (R)

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

## Lesebasis (alle mitgeschickt)

Deine Lieferung `claude/R3_TQ_N0_MECHANISMUS_FABLE.md` (ganz) und ihre Gegenlese `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` (§1–§3, §5); `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (§0–§1, Doppel-Dreibein) mit Gegenlese `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` (§1–§2, §5); `claude/R3_TQ_KERN_BELEGUNG_FABLE.md` §2 (Lemma N, W); die Messung `R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` (echte Arrays `q = 4`, ggf. `q = 5`); `docs/THEOREMS.md` §4.

## Rahmen

**B (Gegenlesen ChatGPT):** C1^w (Spielraumform, beide Geradentypen), C2^w mit `m_F ≤ (q+1)/2`, Bilanz mit `d ≥ (4−o(1))q^{q−2}`, D^rob unter (R), **Lemma E in der ganzen robusten Klasse** (`Σ_{κ belegt} D·s + 2Σ_{ℓ leer, D≥1} n₀ ≤ Σ_{ℓ leer, D≥1} s`, ohne (R)), **Satz L:** (R) leer für `q ≥ 4`. Folge: Jedes Mitglied von `𝔓^rob` mit `q ≥ 4` hat mindestens eine schwere Fläche mit `3(m_F − 1) ≤ q − 1`. Lokal (Doppel-Dreibein) gibt es für `ε ≤ 1/4` keine Starrheit.

**Offen:** Lemma Z in `𝔓^rob(ε)` für `ε ≤ 1/3`. Hier fehlen D^rob und Lemma W; `D` kann größer als 2 sein, und die Partner einer Geraden können verschieden groß sein.

## Ziel (eines)

**Lemma Z in `𝔓^rob(ε)` für ein festes `ε ≤ 1/3`** (möglichst für jedes feste `ε > 0`), oder eine Konstruktion mit `d = O(q^{q−2})` in dieser Klasse, oder die genaue Stelle.

Teilfragen, in dieser Reihenfolge:

1. **Lemma E ohne Starrheit auswerten.** In Satz L ersetzte D^rob den Faktor `D` durch 2 und machte die Partner gleich groß. Welche Ungleichung liefert Lemma E mit freiem `D` und gemischten Größen? Gibt es eine gewichtete Fassung (z. B. über `Σ_{F ⊃ ℓ}` oder Kreuzwürfel mit `h ≥ 2`), die zusammen mit C2^w und der Bilanz einen Widerspruch oder `n₀ = ω(q^{q+1})` liefert? Wo nötig, Lemma N außerhalb von (R) neu herleiten.
2. **Mischfälle.** Ist ein Array mit wenigen kleinen (`3(m_F − 1) ≤ q − 1`) und vielen großen schweren Flächen möglich, oder vererbt sich Satz L auf den Anteil großer Flächen (z. B. „der Überschuss auf Flächen mit `m_F > (q+2)/3` ist `o(d)`“)? Das wäre eine robuste Fassung von Satz L.
3. **Nur falls 1–2 scheitern:** Kandidatenbau aus dem Doppel-Dreibein (Blöcke, Produkte) für `ε ≤ 1/4` mit der Stelle, an der er global bricht, oder eine kleine endliche Fassung mit Gate.

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden, endliche Rechnungen nicht als allgemeine Aussagen ausgeben. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
