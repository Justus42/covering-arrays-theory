# Auftrag Fable: Satz FT unter Störung (FT-R)

**Lesebasis (mitgeschickt):**
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT (Beweis §1, Grenzen §4)
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` – Satz H, **H-R in §2** (Vorbild)
- `docs/fernziel/claude/R3_TQ_GEGENLESE_H_FABLE.md` – deine Gegenlese von H-R
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` – §4.2 (KV-L, Bedingungen 1–4)
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nr. 58–72

**Fernziel (Kontext):** Stabilitätssatz für lateinische Hyperwürfel: Z-T, dann robust gegen Störung (KV-L), daraus Lemma Z. Stand: Z-T für periodische `T` bis Rang 6 (H, FT). H-R zeigt für Rang 4/5, dass Ausreißer außerhalb der Hülle über viele Schichten verteilt sein müssen. Parallel prüft ChatGPT Rang 7 über das vierte Moment; das ist **nicht** Teil dieses Auftrags.

**Ziel (eins):** Gibt es eine robuste Form von Satz FT, die in Rang 5/6 Ausreißer außerhalb der linearen Hülle zulässt, analog zu H-R, und wie weit reicht sie in Richtung KV-L?

## Teilfragen

1. **Ansatz.** `W ⊆ V = F_q^r` nicht mehr in `H`, Zerlegung in Schichten `zv + U_z` wie in H-R. Welche Rolle übernehmen die Geradenüberschüsse `E_v` aus FT, wenn `W` die Nebenklassen der Paarebenen in `V` treffen muss, aber nicht mehr in `H` liegt? FT §4 warnt: Ausreißer können je Richtung negative Defekte der Größe `A/q` verdecken. Stimmt das, und an welcher Stelle genau bricht die einfache Dreiecksungleichung?
2. **Satz oder Hindernis.** Entweder eine Aussage FT-R (Voraussetzungen, Schranke, Beweis), die im Fenster `δ = O(A/q²)` mehr ausschließt als H-R, oder ein konkretes Gegenmodell in Rang 5 oder 6 (gestörte Hülle, wenige Ausreißer, kleiner Überschuss), das zeigt, dass FT sich so nicht robust machen lässt.
3. **Einordnung KV-L (höchstens zehn Zeilen).** Welche KV-L-Konfigurationen (Bedingung 3 mit `C₁ = 7C₀`) erfasst das Ergebnis, welche nicht? Hilft die Unabhängigkeit von `P` (Bedingung 2), die H-R nicht benutzt?

## Regeln

- **Abbruch:** Ist nach Teilfrage 1 klar, dass weder Satz noch Gegenmodell in Reichweite ist, die genaue Stelle angeben und aufhören.
- Nur Rang 5 und 6. Kein Rang 7, kein voller Rang.
- Untergrenzen nie aufrunden. Mit „Skizze“ markieren, was nicht vollständig nachgerechnet ist.
- **Form:** Ganz oben ein Kopf mit einer Ergebnistabelle (Teilfrage | Ergebnis | vorgeschlagene Belegart | Stelle), darunter die Begründungen. Deutsch.
