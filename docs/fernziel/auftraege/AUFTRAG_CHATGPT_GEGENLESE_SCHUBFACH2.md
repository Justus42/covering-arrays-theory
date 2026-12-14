# Auftrag ChatGPT: Gegenlese Schubfach zweiter Ordnung (Fable)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für Nr. 142–144 und 146 aus [Schubfach 2](../claude/R3_TQ_SCHUBFACH2_FABLE.md) §§1–3 (siehe [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 29) entweder Belegart B oder ein konkreter Fehler.

## Teilfragen

1. **§1, Lokalisierung (Nr. 142):**
   - Liegt jede Kollision der Schubfachbilanz (Nr. 120) in einem 3-Flach?
   - Stimmt die Budgetzerlegung `Σ_G e_G = s`?
2. **§2, Satz 1 und Satz 2 (Nr. 143, 144):**
   - Prüfe beide Schranken für `ρ₃(q)` und die Folgerung `s ≥ 6(q−1)b/(ρ₃·q(q−1)+6)`.
   - Ist die Definition von `ρ₃` so, dass Satz 2 für jede lateinische Hülle gilt, auch für nichtlineare?
3. **§3, Satz 3 und Kriterium (Nr. 146):** Prüfe die Hierarchie und die Äquivalenz „Z-T ⇔ `ρ_{q+1}(q) = o(q⁴)`“.
4. **Optional:** Prüfe die CP-SAT-Werte `ρ₃(4) = 15/2` und `ρ₃(5) = 9` (`scripts/fernziel/schubfach2/`), wenn das mit vertretbarem Aufwand geht.

**Abbruch:** Ist die Lokalisierung in 1 falsch, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_SCHUBFACH2_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest.
