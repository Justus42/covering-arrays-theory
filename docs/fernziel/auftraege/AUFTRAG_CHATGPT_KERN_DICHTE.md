# Auftrag (ChatGPT, mit Code): KERN-DICHTE — allgemeine Kerne und Kerne der Größe `Θ(q^{q−3})`

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): dein Bericht `docs/fernziel/R3_TQ_F3_KERN_CHATGPT.md` (Modell (Q1)/(Q2), Zeugen, Code), `docs/fernziel/claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` §2 (Frage (Q) in §2.3), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` §3–§4.

**Hintergrund.** Frage (Q) fragt nach Kernen mit `|𝓛_b| ≤ Cq^{q−3}` für große `q`. Ein echtes Array erzwingt über die Bilanz ohnehin `H′ ≳ q^{q−3}`. F3 fand kleinste Kerne `H′ = 6, 24` (`q = 3, 4`), beide gleich `q(q−1)(q−2)` — aus zwei Werten nur eine Beobachtung. Wenn sich Kerne zu Familien beliebiger Dichte zusammensetzen lassen, ist (Q) mit Ja beantwortet, und Lemma Z kann im starren Bereich nicht aus der Geradenstruktur allein folgen.

**Ziel (eines):** Entscheiden, ob es für große `q` Kerne mit `H′ = Θ(q^{q−3})` gibt (Konstruktion), oder eine Hürde benennen.

## Teilfragen, in dieser Reihenfolge

1. **Struktur der F3-Zeugen.** Was sind die Minimalkerne für `q = 3, 4` strukturell (Symmetrien, Zerlegung, Bezug zu Permutationen oder Nebenklassen)? Lässt sich daraus ein Kern mit `H′ = q(q−1)(q−2)` (oder allgemein `poly(q)`) für **jedes** `q ≥ 3` bauen? Beweis oder präzise Skizze; Prüfung mit Code für `q = 5, 6` (nur Prüfung eines Baus, keine freie Suche).
2. **Zusammensetzen.** Unter welchen Bedingungen ist die Vereinigung zweier Kerne wieder ein Kern (disjunkte Punktmengen für (Q1), Abstand `≥ 2` zwischen parallelen Geraden verschiedener Kerne für (Q2))? Gibt es einen Bau (Translate, Produkt, Blöcke auf Teilalphabeten o. Ä.), der für große `q` Kerne mit `c₁q^{q−3} ≤ H′ ≤ c₂q^{q−3}` liefert? Wenn nicht: woran scheitert es?
3. **Optional, nur wenn Zeit bleibt:** exakte Suche `q = 5` (`[5]⁶`), ob `H′ = 60` erreicht wird; höchstens 15 Minuten, sonst „nicht entschieden“.

**Abbruchregel:** Ein Durchgang. Nach einem ernsthaften Versuch an 1 und 2 ohne Bau: bestes Teilergebnis und genaue Stelle. Keine Belegung der Geraden durch Arraypunkte (das ist F4, nicht Gegenstand). **Form:** Deutsch; Status je Aussage (Beweis / Skizze / Vermutung / widerlegt); endliche Rechnungen nicht als allgemeine Aussagen ausgeben; Code und unveränderte Rohausgabe beilegen.
