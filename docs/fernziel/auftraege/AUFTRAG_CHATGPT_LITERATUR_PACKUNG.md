# Auftrag ChatGPT: Literatur zur Packungs-Stabilität

**Repo:** github.com/Justus42/covering-arrays-theory, Branch `main`. Hintergrund: [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachträge 33–34, und [Stufe 4](../claude/R3_TQ_STUFE4_FABLE.md) §§0–3.

**Ziel:** Feststellen, ob es in der Literatur ein Stabilitätsresultat gibt, das unsere offene Frage beantwortet oder ein Werkzeug dafür liefert.

## Die Frage

Sei `L ⊆ [q]^r` ein lateinischer Hyperwürfel: Jede Achsengerade trifft `L` genau einmal, `L` ist also ein MDS-Code mit Abstand 2. Sei `S ⊆ L` eine Menge, die jede 2-Fläche trifft, mit `|S| = q^{r−2} + e`. Eine Transversale ist ein Teil-MDS-Code mit Abstand 3, Größe `q^{r−2}`.
- Wie viele Punkte muss man höchstens aus `S` entfernen, damit eine Packung übrig bleibt (höchstens ein Punkt je 2-Fläche)?
- Ist dieser Abstand `vc(S)` stets `≤ C·e` mit einer von `r` unabhängigen Konstante `C`, zumindest in linearen Hüllen über `F_q` mit `r ≤ q`?
- Bekannt ist bei uns `e ≤ vc ≤ C(r,2)·e`.

## Teilfragen

1. **Stabilitäts- und Abstandsresultate für MDS-Codes und Latin-Hyperwürfel**, zum Beispiel:
   - Potapov und Krotov zu `n`-ären Quasigruppen,
   - Mindestabstand zwischen MDS-Codes,
   - Switching,
   - „nahezu MDS ⇒ nahe an MDS“,
   - Ergebnisse zu Teiltransversalen in lateinischen Quadraten und Hyperwürfeln.

   Gibt es eine Aussage der Form „eine Menge mit kleinem Überschuss enthält eine große Packung“?
2. **Verwandte Hypergraph-Aussagen:** Stabilität von Überdeckungen bzw. Packungen in linearen Hypergraphen, Turán- und Füredi-artige Stabilität.

**Abbruch:** nach den ersten 10 bis 15 einschlägigen Quellen. Lieber wenige genau geprüfte Treffer als eine lange Liste.

## Lieferung

- Datei `docs/fernziel/R3_TQ_LITERATUR_PACKUNG_CHATGPT.md`.
- Je Treffer: Quelle mit DOI oder Link, genaue Aussage (Satznummer) und Einschätzung, ob sie die Frage beantwortet, ein Werkzeug liefert oder nur verwandt ist.
- Bitte keine Treffer aus dem Gedächtnis ohne Nachprüfung.
