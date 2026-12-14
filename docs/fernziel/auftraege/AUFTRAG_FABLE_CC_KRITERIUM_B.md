# Auftrag Claude Code (Fable): Kriterium B mit vielen Kernen gemeinsam

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/kriterium-b`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.
- Kleine Rechnungen zur Kontrolle sind erwünscht. Den Weg wählst du selbst.

## Ziel

Ein Beweis von Lemma Z (`CAN(q, q+2, q) − q^q = ω(q^{q−2})`) über Codex' Lochschnitt-Linie. Wenn das nicht gelingt, dann ein tragender Zwischenschritt oder ein Gegenmodell, das zeigt, warum diese Linie nicht trägt.

## Lage

- **#379:** Lemma Z folgt aus einem Färbungskriterium auf dem Lochschnitt `U` von `h` gelesenen Schichten.
- **#383, Satz 2:** Im echten Array gibt es mindestens `q/10` disjunkte Zweifarbkerne `R`. Jeder ist fast bipartit: Ungerade Kreise kosten Flächenüberschuss, je Orientierung höchstens `16Cb/q²`, also `Λ(R) ≤ 16Cb/q²`.
- **Kriterium B** (offen): Die gelesenen Schichten müssten für jede zulässige Familie genug ungerade Kreise erzwingen.
- **Fables Einschätzung** (Starrheit, Nachtrag 23/24): Die Bilanz über ein einzelnes Schichtpaar erzwingt keine schweren Flächen. Die Unmöglichkeit dürfte erst in `Θ(q)` Schichten gemeinsam stecken.

Daher die Idee: **alle Kerne gemeinsam** benutzen, statt einen einzelnen `R` zu betrachten. Die Kerne teilen sich denselben Lochschnitt `U`. Ihre Flächenbudgets und ihre fast perfekte Überdeckung (punktierte Geraden, #379 §4) müssen gleichzeitig passen. Ob das hilft und wie, ist deine Entscheidung. Wenn du eine bessere Kopplung siehst, nimm sie.

## Material

Alle Pfade relativ zu `docs/`:
- `UEBERGABE_R3R4_2026-12-14.md`
- `fernziel/R3_TQ_LOCHSCHNITT_CODEX.md`
- `fernziel/R3_TQ_LOCHSCHNITT_KREISE_CODEX.md`
- `fernziel/claude/R3_TQ_STARRHEIT_FABLE.md`
- `fernziel/R3_TQ_GEGENLESE_STARRHEIT_CHATGPT.md`
- `fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md`, Nachträge 14, 18, 23–25

## Lieferung

- `docs/fernziel/claude/R3_TQ_KRITERIUM_B_FABLE.md`.
  - Kopf mit Ergebnistabelle: Aussage, Ergebnis, vorgeschlagene Belegart, Stelle.
  - Bei Teilergebnissen die genaue Bruchstelle.
- Code unter `scripts/fernziel/kriterium_b/` mit unveränderter Rohausgabe, falls gerechnet.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen, das macht die Abnahme.
