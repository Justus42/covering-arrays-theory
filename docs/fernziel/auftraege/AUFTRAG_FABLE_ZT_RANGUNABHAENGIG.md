# Auftrag Fable: Z-T rangunabhängig

**Lesebasis (mitgeschickt):**
- `docs/fernziel/claude/R3_TQ_RANG7_STRUKTUR_FABLE.md` – deine Lieferung zu Satz Z7, besonders §8 (Bruchstelle über Rang 7 hinaus)
- `docs/fernziel/R3_TQ_GEGENLESE_Z7_CHATGPT.md` – Gegenlese: Z7 richtig nach lokaler Korrektur `c_K = β⁴/(16C₀⁴)`
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Stand aller Nummern (bis Nachtrag 12)

**Fernziel:** Stabilitätssatz für lateinische Hyperwürfel: Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `|T| − b = ω(b/q²)`, `b = q^{q−1}` (Z-T); robust gegen Störung (KV-L) folgt Lemma Z und damit `Δ(q, q+2, q) = ω(q^{q−2})`.

**Stand:** Z-T ist für periodische `T` in `F_q`-linearer Hülle bis Quotientenrang 7 bewiesen (H, FT, Z7, alle gegengelesen). Jede feste Rangstufe deckt für wachsendes `q` aber nur einen schwindenden Teil ab; der volle Rang ist `q+1`. In jeder linearen Hülle gilt bisher nur `s ≥ 2b/(q²+q)`.

**Ziel:** Ein Argument, das nicht an einer festen Rangstufe hängt: Z-T für periodische `T` mit Rang `r = r(q)`, der mit `q` wächst, im besten Fall bis zum vollen Rang, also für alle `T` in einer `F_q`-linearen Hülle. Oder ein begründetes Hindernis: eine Konstruktion, die zeigt, dass Z-T ab einem gewissen Rang falsch ist, oder ein Nachweis, dass die bisherigen Werkzeuge (Fourier über Geradenüberschüsse, Skalarklassen, Kreuzung) prinzipiell nicht weiter tragen und was stattdessen nötig wäre.

Die Bruchstelle aus deinem §8 ist ein naheliegender Einstieg. Wie du vorgehst, entscheidest du. Robustheit gegen gestörte Hüllen (KV-L) bearbeitet parallel ein anderer Auftrag; streife sie nur, wenn sie für deinen Weg nötig ist.

## Was zurückkommen soll

- Ganz oben ein Kopf mit einer Ergebnistabelle (Aussage | Ergebnis | vorgeschlagene Belegart | Stelle), darunter die Begründungen. Deutsch.
- Was bewiesen ist, was Skizze ist und was offen bleibt, klar getrennt. Untergrenzen nicht aufrunden. Abhängigkeit von `q`, `r` und `C₀` bei allen Konstanten und Schwellen ausweisen.
- Benutzte Literatursätze mit genauer Aussage und Quelle, und ob aus dem Gedächtnis.
- Wenn das Ziel nicht erreicht wird: das stärkste erreichte Teilergebnis (z. B. bis zu welchem `r(q)`), die genaueste Stelle, an der es hängt, und was du als Nächstes versuchen würdest.
