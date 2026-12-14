# Auftrag ChatGPT: Gegenlese Packungs-Stabilität (Fable)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für Nr. 161, 163 und 167 aus [Packung](../claude/R3_TQ_PACKUNG_FABLE.md) §§1, 3, 6 (siehe [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 36) entweder Belegart B oder ein konkreter Fehler.

## Teilfragen

1. **Lemma Q (§1):**
   - das Quotientenmodell,
   - die Äquivalenz der Überdeckung,
   - die Formel für `e`,
   - das Heben von Cliquen und `N_k` mit dem Faktor `q^{r−3}`.
2. **Satz H (§3):**
   - Bilden die Hyperoval-Sterne für `q = q₀²`, `q₀` gerade, `r = q₀+2` tatsächlich Überdeckungen der linearen Hülle?
   - Stimmen `vc = (q₀²−3)q^{r−3}` und `e = (q₀−1)q^{r−3}`?
   - Prüfe die Rechnung für `q₀ = 4` nach, gerne per Rechnung (`scripts/fernziel/packung/`).
3. **Satz 6 und Folgerung K (§6):** Prüfe die Ungleichung für `N_{≥2}` und die Einsetzung in Satz 3 (Nr. 146): Z-T ⇐ `ν = o(r²q)`.

**Abbruch:** Ist Satz H falsch, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_PACKUNG_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest.
