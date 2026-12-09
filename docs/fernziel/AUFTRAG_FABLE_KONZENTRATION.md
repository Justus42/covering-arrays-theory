# Auftrag (Fable über die Bridge): Konzentrationslemma — von einem Stern zu wenigen Sternen

**Modell:** Claude Fable 5.2, Denkstufe high, ein Durchgang. **Gegenlese:** ChatGPT. **Abnahme:** Claude. Parallel arbeitet ChatGPT an der Restmenge `R` (Lücke B); nicht darauf warten. Antwort auf Deutsch, knapp, höchstens etwa 6.000 Wörter. Jede Aussage mit Status: **Beweis**, **Skizze**, **Vermutung**, **widerlegt**.

## Rahmen

- Bezeichnungen wie in deiner Lieferung `claude/R3_TQ_MU_OQ_FABLE.md`. Abgenommen (B, siehe `R3_TQ_MU_OQ_ABNAHME_CLAUDE.md`): Satz Ü und Ü2–Ü4, Profil- und Kreuzungslemma, Starrheitssatz unter (E), Zerlegung `(S, R)`, Komplanar-Lemma, Achsenlast. Korrekturen der Gegenlese (`R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md`): Ü2 asymptotisch nur für `C ≥ 3`; `#R = q² − 1 − qt` für beide `ι`; Diagonalbedingung `A_l ∩ ρA_k = ∅`; R1 als `⊆ {0}`.
- Aus ChatGPTs STERN-BAU (B): Für den Zentralstern mit `k` Achsenpunkten und `s` zentralen Restpunkten je Paar gilt `(r−2)(k+s) ≤ q − 1` für jede Hyperebene mit `r ≥ 4` Spalten, und `J(k+s)² + (J−q−1)s ≥ q²(q−1) + (q²−2)(k+s)`. Damit ist der Zentralstern für `q = 4, 5, 7, 8` ausgeschlossen. Additive Restmengen und der Quadratgraph geben nur `δ₄ = Ω(q)`.
- `q + 2` Spaltenpunkte mit je vier unabhängigen gibt es für `q = 4, 5, 7, 8, 9` nicht (gerechnet, B).

## Ziel (eines)

**Lücke A schließen:** Aus `δ₄ = o(q)` allein (ohne die Annahme „ein Haufen je Orientierung“) eine starre Struktur folgern, oder zeigen, dass es sie nicht gibt.

Teilfragen, in dieser Reihenfolge:

1. **Konzentrationslemma.** Hat jede Orientierung höchstens `s` schwere Nebenklassen (`m_F ≥ 2`) und ist `q ≫ s`: Gehen alle schweren Nebenklassen durch höchstens `s′(s)` Punkte? Beweis, oder ein konkretes Gegenbeispiel-Muster (etwa das windschiefe Viereck aus deiner §2.5), das mit Ü, Profil- und Kreuzungslemma verträglich ist.
2. **Viele kleine Haufen.** Ü3/Ü4 erzwingen bei `δ = o(q)` Haufen der mittleren Größe `(2 − o(1))q/δ` in mindestens `(1 − o(1))q³/δ²` Paaren, aber nicht „wenige je Orientierung“. Lässt sich das Profil-Lemma (gleiches Überschussprofil in jeder 3-Raum-Klasse) mit Ü kombinieren, um die Zahl der schweren Nebenklassen je Orientierung zu beschränken? Ziel: entweder `s = O(1)` bei `δ = o(q)` beweisen, oder zeigen, dass ein Profil mit vielen kleinen Haufen allen Bilanzen genügt.
3. **Teilergebnis, falls 1 und 2 nicht ganz gelingen:** ein unbedingtes `μ(q) ≥ c·q^α` mit `α > ½` für eine klar benannte Klasse von Spaltenlagen (z. B. `L = J`), oder die genaue Stelle, an der es hängt.

## Prüfwerte

`q = 3`: `μ(3) = 2` (FB1, `m_F ≤ 2`). `q = 5`, W34: Belegungen `1: 382, 2: 99, 3: 42, 4: 2` (paargewichtet), `δ = 9`. `q = 7`, 71 Punkte (`δ = 22`): `1: 1117, 2: 573, 3: 4, 4: 69, 5: 1`. `q = 9`, Bau (`δ = 24`): `1: 4015, 4: 440`. Jede Aussage über die Zahl schwerer Nebenklassen je Orientierung muss mit diesen Zeugen verträglich sein.

## Form

Beweise vollständig, von Hand nachprüfbar. Am Ende eine Tabelle: Teilfrage | Ergebnis | Status | was fehlt. **Abbruchregel:** nach einem ernsthaften Versuch an Teilfrage 1 und 2 ohne Beweis: bestes Teilergebnis und genaue Stelle. Teilfrage 1 wird davon nicht verkürzt.
