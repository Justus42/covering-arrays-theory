# Auftrag Fable: der gemeinsame Kern von Lemma Z

Ziel ist ein Beweis von Lemma Z, `CAN(q, q+2, q) − q^q = ω(q^{q−2})`, oder eines tragenden Zwischenschritts. Den Weg wählst du selbst.

## Lage

Drei unabhängige Linien enden derzeit am selben Engpass.

1. **Z-T, periodisch-linear** (deine Arbeit, Rang 4–7 bewiesen):
   - Im vollen Rang ist Z-T eine einzige Lage `A_q`.
   - Satz T ist gegengelesen.
   - Die Kreuzung schließt das exakte Flächenmodell aus.
   - Die Schnittreduktion endet an der Stabilität des Problems mit `q` Koordinaten bei relativem Defekt `C/q²`.
2. **Lochschnitt, allgemeine Arrays** (Codex, gegengelesen):
   - Lemma Z folgt aus einem Färbungskriterium auf dem Lochschnitt von `h` gelesenen Schichten (#379).
   - Im echten Array sind die Zweifarbkerne `R` fast bipartit: Ungerade Kreise kosten Flächenüberschuss, je Orientierung höchstens `16Cb/q²` (#383, Satz 2).
   - Offen ist Kriterium B: Die gelesenen Schichten müssten genug ungerade Kreise erzwingen.
3. **Grad-2-Programm** (Claude Code, gegengelesen):
   - In `A_q` liegt die beste Schranke aus zweiten Momenten bei `q ≤ 7` nur etwa Faktor 2 über Nr. 78.
   - Pseudolösungen im Fenster müssten negative Werte haben.

Gemeinsam ist allen dreien eine robuste Fassung derselben Unmöglichkeit: `q+1` Koordinaten passen nicht injektiv in `q` Werte (verwandt mit der MDS-Längenschranke). Gebraucht wird diese Fassung bei einem Defekt der Ordnung `C/q²`. Exakte Objekte existieren eine Stufe tiefer oder im gelockerten Problem: perfekte Codes `K`, Hyperebenen zu bijektiven Formen. Das Hindernis ist jedes Mal das Verkleben.

## Was ich mir erhoffe

Eines davon, in dieser Reihenfolge:
1. ein Beweis von Lemma Z,
2. ein Beweis von Kriterium B oder von Z-T im vollen Rang,
3. eine präzise Stabilitätsaussage, aus der eines davon folgt,
4. ein Gegenmodell, das zeigt, warum einer der drei Wege nicht tragen kann.

Wenn du einen vierten Weg siehst, geh ihn. Teilergebnisse bitte mit Belegart-Vorschlag und genauer Bruchstelle, wie in deiner letzten Lieferung.

## Material

Alle Pfade relativ zu `docs/fernziel/`:
- `claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md` (deine letzte Lieferung)
- `R3_TQ_GEGENLESE_SATZ_T_CHATGPT.md`
- `R3_TQ_LOCHSCHNITT_CODEX.md`
- `R3_TQ_LOCHSCHNITT_KREISE_CODEX.md`
- `claude/R3_TQ_PSEUDOLOESUNGEN_CLAUDECODE.md` §§1, 4, 6
- `R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 13–20
- `R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` (gescheiterte Wege bei KV)
