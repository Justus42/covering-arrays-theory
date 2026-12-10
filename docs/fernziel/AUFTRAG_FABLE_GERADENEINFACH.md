# Auftrag (Fable über die Bridge): Lemma Z für geradeneinfache Arrays — ohne Typbedingung

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT (mit Code). **Abnahme:** Claude. Antwort auf Deutsch, knapp, höchstens etwa 5.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**. Schreib die Antwort, bevor das Denkbudget aufgebraucht ist; ein sauberes Teilergebnis ist mehr wert als ein abgebrochener Volltext.

Ersetzt den Entwurf `AUFTRAG_FABLE_UNTER_R.md` (nicht abgeschickt); Grund: die Messung unten.

## Lesebasis (alle mitgeschickt)

`claude/R3_TQ_N0_MECHANISMUS_FABLE.md` (ganz) mit Gegenlese `R3_TQ_GEGENLESE_N0_MECHANISMUS_CHATGPT.md` (§1–§3, §5); die Messung `R3_TQ_LEMMA_E_MESSUNG_CHATGPT.md` (§1–§4); `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` (§0–§2, besonders Lemma C in §2); `claude/R3_TQ_KERN_BELEGUNG_FABLE.md` §2 (Lemma N); `docs/THEOREMS.md` §4.

## Rahmen

**B (Gegenlesen ChatGPT):** C1^w, C2^w, Bilanz, D^rob, **Lemma E** in der robusten Klasse, **Satz L:** (R) leer für `q ≥ 4`. Die robuste Klasse verlangt aber, dass jede leere Gitterzelle einer schweren Fläche Typ `≤ 2` hat.

**Messung (ChatGPT, ca-tools `0030f9b`):** Das beste `CA(4250; 5, 7, 5)` (periodisch, Korang 4, `d = 9q^{q−2}`) ist **geradeneinfach**, also sind alle schweren Flächen Teilpermutationen (`m = 2, 3, 4`). Es verletzt aber die Typbedingung massiv: 60 % der Zellinzidenzen schwerer Flächen haben Typ `≥ 3` (bis 5), formale Spielräume `s` werden negativ. Das `CA(340; 4, 6, 4)` verletzt zusätzlich die Geradeneinfachheit (15 Geraden mit zwei Punkten). (Hinweis: Neuere ca-tools-Stände führen bei `q = 4` 328; gemessen wurde 340.) **Folgerung (von mir):** Die Typbedingung ist für echte Arrays die eigentlich unrealistische Annahme; der Überschuss gut gebauter Arrays sitzt gerade auf Zellen hohen Typs. Ein weiterer Angriff unterhalb von (R) *innerhalb* der robusten Klasse würde einen Randfall bearbeiten.

## Ziel (eines)

**Lemma Z für geradeneinfache Arrays** (jede Gerade höchstens ein Punkt; sonst keine Annahme), oder eine Reduktion von Lemma Z dort auf eine klar formulierte Aussage über die Masse hoher Typen, oder die genaue Stelle.

Teilfragen, in dieser Reihenfolge:

1. **Identitäten mit Typtermen.** C1^w und Lemma E in exakter Form mit Typ-`≥ 3`-Termen (Lemma C aus ROBUST §2 als Ausgang): Wie lautet Satz L, wenn hohe Typen erlaubt sind (eine Ungleichung `Σ_F (3m_F − q)(q − 2m_F + 1) ≤ Θ`, `Θ` = Typüberschuss)? Prüfe die Formeln an den Messgrößen von `q = 5`.
2. **Kostet Typüberschuss Überschuss?** Die Bilanz über alle leeren Punkte gilt allgemein: `Σ_{x ∉ S}(t(x) − 1) = (q−1)B + (q²+q−1)d`. Lässt sich zeigen, dass viel Masse auf Typ `≥ 3` ein großes `d` erzwingt, oder dass kleine Typmasse in den Satz-L-Fall zurückführt? Ziel: `d = ω(q^{q−2})` für geradeneinfache Arrays oder eine Dichotomie „Typmasse groß ⇒ `ω`; Typmasse klein ⇒ Satz L / Lemma E“. Satz-I-Technik, wenn sie passt.
3. **Nur wenn Budget bleibt:** Was bleibt für nicht geradeneinfache Arrays (wie `q = 4`, 15 Doppelgeraden)? Nur die Stelle benennen.

## Form

Beweise von Hand nachprüfbar, Konstanten nicht optimieren. Lesebasis vollständig angeben, Untergrenzen nicht aufrunden, endliche Rechnungen und Messungen nicht als allgemeine Aussagen ausgeben. Am Ende Tabelle: Teilfrage | Ergebnis | Status | was fehlt, dazu die tragenden Stellen für die Gegenlese. **Abbruchregel:** Nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle; Teilfrage 3 nur, wenn Budget bleibt.
