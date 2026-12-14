# Auftrag ChatGPT: Gegenlese Kriterium B (Fable in Claude Code)

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`.

**Ziel:** Für Nr. 137–139 aus [Kriterium B](../claude/R3_TQ_KRITERIUM_B_FABLE.md) §§4–5 (siehe [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 26) entweder Belegart B oder ein konkreter Fehler.

## Teilfragen

1. **Satz 5 (§5).**
   - Bilden die Kerne ohne die `μ` Punkte einen Code der Länge `q+2` mit Mindestabstand 3?
   - Stimmt die Bilanz `μ + (2q+1)d ≥ q^q − A_q(q+2,3)`?
   - Benutze die Definitionen des privaten Kerns aus #379 (`R3_TQ_LOCHSCHNITT_CODEX.md` §3).
2. **Lemma 5a (§5).** Prüfe den Beweis von `A_q(q+2,3) ≤ q^{q+1}/(q+1)` über das Lochgeraden-Lemma (Nr. 123a).
3. **Satz 4 (§4).** Prüfe die Zerlegung der Kollisionsmasse in Kern- und Nabenanteil und die Schranke `Λ(R) ≥ (s_c + s_{c′})/(q−1)`.
4. **Nur kurz:** Ist Satz 1 (§1) plausibel? Nicht vollständig prüfen.

**Abbruch:** Ist Satz 5 falsch, hör dort auf und berichte.

**Lieferung:**
- Datei `docs/fernziel/R3_TQ_GEGENLESE_KRITERIUM_B_CHATGPT.md` mit einer Tabelle: Aussage, Urteil, vorgeschlagene Belegart.
- Code und unveränderte Rohausgabe, wo du rechnest.
