# Auftrag (ChatGPT, mit Websuche): LITERATUR-KVQ — gibt es Stabilitätssätze für fast optimale Orthogonal- bzw. Überdeckungsarrays im MDS-Bereich?

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/synthese-kv`): `docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md` §2–§4, `docs/fernziel/claude/R3_TQ_KV_FABLE.md` §2 (KV-Q, Lemma N) und §3 (KV-P, KV-2), dein Bericht `docs/fernziel/R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md` §4 (Literatur-Gate).

**Hintergrund (Claudes Lesart, bitte prüfen).** Eine Schicht `T ⊆ [q]^{q+1}`, die jede 2-Fläche trifft, ist ein Überdeckungsarray `CA(b + s; q−1, q+1, q)`, also Stärke `t′ = q−1` mit `k = t′+2` Spalten und `v = t′+1`. In diesem Bereich existieren für Primzahlpotenzen exakte Orthogonalarrays bzw. MDS-Codes (`s = 0`, Hamming-/Reed–Solomon-Dual, `h = 0`). Lemma Z für `t = v` reduziert sich damit (über KV1) auf eine **Stabilitätsaussage im Bereich, in dem perfekte Objekte existieren**: KV-Q, `Q(T) = Σ_F (m_F−1)² = o(qb)` für `s ≤ C₀b/q²` — fast minimale Arrays haben kaum große Flächen.

**Ziel (eines):** Klären, ob die Literatur Stabilitäts- oder Rigiditätssätze enthält, die KV-Q, KV-P oder KV-2 direkt liefern oder nahelegen, und die zwei von dir genannten arXiv-Treffer (2608.01134, 2608.25716) verifizieren.

## Teilfragen, in dieser Reihenfolge

1. **Verifikation:** Existieren die beiden arXiv-Arbeiten (Titel, Autoren, Datum, Abstract)? Was genau beweisen sie, und lässt sich deren „quadratische Diskrepanz“ mit `Q(T)` oder dem 2-Flächenüberschuss verbinden? Status je Arbeit: relevant / nur entfernt verwandt / nicht vorhanden.
2. **Suche:** Stabilität/Rigidität für (a) fast-MDS- oder near-MDS-Codes und Codes mit wenigen Defekten, (b) Orthogonalarrays bzw. Überdeckungsarrays nahe der Bush- oder Singleton-Schranke, (c) perfekte Codes und Mosaike in Hamming-Räumen (Tiling-Stabilität, „almost perfect codes“), (d) Bounds für `CAN(t, t+2, v)` bzw. `CAN(v−1, v+1, v)`. Höchstens etwa zehn Treffer, je ein Satz zur Relevanz und Belegstelle.
3. **Einordnung (fünf Sätze):** Gibt es ein Ergebnis, das als Baustein für KV-Q taugt, und was wäre der Brückenschritt?

**Abbruchregel:** Ein Durchgang; nur nachprüfbare Quellen mit Link; keine Behauptung aus Abstracts über Beweisdetails hinaus; „nicht gefunden“ ist ein gültiges Ergebnis. **Form:** Deutsch, Markdown, Quellenliste mit Links.
