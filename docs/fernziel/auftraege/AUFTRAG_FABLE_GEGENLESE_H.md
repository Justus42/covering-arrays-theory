# Auftrag Fable: Gegenlese Satz H, H-R und Grenzen

**Rolle:** Du liest die Lieferung eines anderen Modells (ChatGPT) gegen. Prüfer ≠ Autor. Jeden Schritt selbst nachrechnen, nichts übernehmen.

**Lesebasis (mitgeschickt):**
- `docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md` – Prüfgegenstand, vollständig
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Kurzabnahme, Nr. 58–66 (was schon geprüft ist)
- `docs/fernziel/R3_TQ_NR58_CHATGPT.md` – §2 (Rangargument, Sekantenrichtungen)
- `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` – §0, §4 (KV-U, KV-L, Z-T)
- `docs/THEOREMS.md` – Zeilen zu Satz K4, K4′, FA/FA⁺, Bau Korang 4, Satz Ü
- `docs/fernziel/R3_TQ_KORANG4_BAU_CHATGPT.md`, `docs/fernziel/R3_TQ_KORANG_S4_CHATGPT.md` – Korang-4-Bau und -Schranken

**Fernziel (Kontext):** Z-T: Jede Teilmenge `T` eines lateinischen Hyperwürfels `L ⊆ [q]^{q+1}`, die alle 2-Flächen trifft, hat `|T| − b = ω(b/q²)`, `b = q^{q−1}`; robust gegen Störung (KV-L) folgt Lemma Z.

**Schon abgenommen (B, nur Randfälle prüfen):** Satz H §1.1–1.4, Kern: Schubfach ⇒ jede affine Hyperebene von `H` trägt `≥ A/q` Punkte; Identität `Σ(m − N/q)² = AN − N²/q`; Schluss `qδ² ≥ (q−1)A + (q−2)δ`; Folgen für Rang 4 und 5.

**Ziel (eins):** Die noch nicht geprüften Teile der Lieferung als richtig, reparierbar oder falsch einstufen.

## Teilfragen

1. **Randfälle Satz H (kurz).** Abhängige Spaltenpaare, Verschiedenheit der `c_i`, affine statt lineare Hyperebene, Bedingung „mindestens `q+1` Spalten außerhalb `H`“. Fehlt eine Voraussetzung?
2. **§1.5, lange Arrays (`q+2` Spalten).** Stimmt die Übertragung? Abgleich mit dem Bestand: Ist sie mit dem Bau Korang 4 (Rédei-Blockiermenge in einer Hyperebene, `δ₄ = (q−1)√q` für `q = r²`) verträglich, und steht sie schon dort („jeder Kegel `W(T) ⊆ H` hat …“) oder in FA/K4′? Neu, Spezialfall von Bekanntem, oder Widerspruch?
3. **§2, H-R.** Jeden Schritt prüfen, besonders: (a) dass jede Niveaumenge von `g_f` genau `A/q` disjunkte Nebenklassen der Paarebene enthält; (b) dass (1) für die verschobenen Niveaus gilt; (c) die Dreiecksungleichung und die Folgerung `ℓu ≥ (1 − o(1))A` im Fenster `δ = O(A/q²)`, `u ≤ CA/q`; (d) die Aussage „für festes `C < 1` ist das ganze Fenster ausgeschlossen“.
4. **§3.1, Zufallskonstruktion.** Stimmen Erwartungswerte, Chernoff- und Vereinigungsschranke? Belegt sie wirklich, dass Hyperebenenbedingungen im vollen Rang keine Z-T-Schranke liefern?

## Regeln

- **Abbruch:** Ist ein Schritt falsch, Stelle und Gegenbeispiel genau angeben, die übrigen Teilfragen knapp zu Ende führen, dann aufhören. Keine neuen Sätze, kein Angriff auf Rang ≥ 6.
- Untergrenzen nie aufrunden. Mit „Skizze“ markieren, was nicht vollständig nachgerechnet ist.
- **Form:** Ganz oben ein Kopf mit einer Ergebnistabelle (Teilfrage | Urteil | vorgeschlagene Belegart | Stelle), darunter die Begründungen. Deutsch.
