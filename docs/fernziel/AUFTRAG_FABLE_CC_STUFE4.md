# Auftrag Claude Code (Fable): Stufe 4 und das Wachstum von `ρ_r`

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/stufe4`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.
- Rechnungen sind erwünscht. Den Weg wählst du selbst.

## Ziel

Z-T über die Schubfach-Hierarchie. Gegengelesen (Nr. 146, B):
- Z-T gilt uniform über alle lateinischen Hüllen genau dann, wenn `ρ_{q+1}(q) = o(q⁴)`.
- Hinreichend ist `ρ_r(q) = o(r³q)` für ein `r = r(q)`.

Dein Ziel ist eine Schranke dieser Art, zunächst für lineare Hüllen (`A_q`). Wenn das nicht gelingt, dann ein tragender Zwischenschritt. Wenn es ein Gegenmodell gibt, das zeigt, dass `ρ_r` in linearen Hüllen wie `r³q` wächst, ist auch das ein Ergebnis: Dann ist die Hierarchie für Z-T in linearen Hüllen zu.

## Lage

- **Gegengelesen (B, Nr. 142–146):**
  - Stufe 3: `ρ₃ = (2 + O(q^{−1/2}))q`, also `s ≥ (3 − o(1))b/q²` in jeder lateinischen Hülle.
  - Das Kreuz (zwei volle Flächen durch einen Punkt) ist der Grund, warum Stufe 3 nicht mehr gibt.
- **Noch C bzw. Messung (Nr. 147, 148):**
  - Feste Stufen in linearen Hüllen geben höchstens `s ≥ 2(r−1)b/(q(q−1))`.
  - Lemma K: In Gruppenhüllen kostet ein Kreuz im 4-Flach mindestens `q`. Gerechnet sind es `2q−3` bei `q = 4, 5`.
- **Deine Bruchstelle:** Es fehlt eine robuste Fassung von Lemma K, denn der bisherige Beweis braucht genau einen Punkt je Gerade. Es fehlt auch jede obere Schranke für `ρ_r` bei wachsendem `r`. Die Matching-Vermutung `ρ_r = O(r²q)` würde sogar `s ≥ c·b/q` geben.

Ob die robuste Lemma-K-Fassung, eine Induktion über `r` oder ein ganz anderer Hebel trägt, entscheidest du.

## Material

Alle Pfade relativ zu `docs/`:
- `fernziel/claude/R3_TQ_SCHUBFACH2_FABLE.md`, deine letzte Lieferung
- `fernziel/R3_TQ_GEGENLESE_SCHUBFACH2_CHATGPT.md`
- `fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 19–24, 29, 30
- `scripts/fernziel/schubfach2/`

## Lieferung

- `docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md` mit Ergebnistabelle (Aussage, Ergebnis, vorgeschlagene Belegart, Stelle) und genauer Bruchstelle.
- Code unter `scripts/fernziel/stufe4/` mit unveränderter Rohausgabe.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen.
