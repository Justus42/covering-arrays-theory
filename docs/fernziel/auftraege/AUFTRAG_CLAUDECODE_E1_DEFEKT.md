# Auftrag Claude Code (Sonnet): Defektzentrum bei `e = 1`

**Repo:** github.com/Justus42/covering-arrays-theory, Basis `main`.
- Neuer Branch `claude/e1-defekt`, am Ende PR öffnen, nicht mergen, danach nichts mehr auf den Branch pushen.
- Keine Bridge-Anfragen.

## Frage

Sei `L = {x ∈ F_q^r : Σx_i = 0}`, `q` eine Primzahlpotenz, `4 ≤ r ≤ q`. Gibt es eine Überdeckung `S ⊆ L` aller 2-Flächen mit `|S| = q^{r−2} + 1` und den folgenden Eigenschaften (nach Translation `c = 0`)?
- `0 ∉ S`,
- auf jeder Fläche `F_ij(0)` genau zwei Punkte von `S`,
- auf jeder anderen 2-Fläche genau ein Punkt.

Das ist der zweite Typ aus Lemma C (Nr. 157, [Abnahme](../R3_TQ_ZT_ABNAHME_CLAUDE.md), Nachtrag 35; Beweis im [Literaturbericht](../R3_TQ_LITERATUR_PACKUNG_CHATGPT.md) §4). Existiert so ein `S`, dann ist `vc(S) = C(r,2)` bei `e = 1`.

## Vorgehen

- SAT-Kodierung, wie bei [Stern q=6](../R3_TQ_STERN_Q6.md): Kissat, bei UNSAT `drat-trim`.
- Fälle `(q, r)`, soweit machbar: `(5,4)`, `(7,4)`, `(7,5)`, `(8,4)`, `(9,4)`, `(7,6)`, `(8,5)`. Dabei für `q = 8, 9` die lineare Hülle über `F_8` bzw. `F_9`, nicht über `Z_8` oder `Z_9`.
- **Kontrollen:**
  - `q = 4` muss UNSAT sein (Zusatz zu Lemma C: `q ≥ 5` nötig).
  - Eine Positivkontrolle, nämlich der erste Typ mit `0 ∈ S`, muss SAT sein.
- **Bei SAT:** Zeuge als Datei, unabhängige Prüfung (Überdeckung, Flächenbelegung, `vc = C(r,2)` per exaktem `α`).

**Abbruch:** nach etwa 2 h Rechenzeit.

## Lieferung

- `docs/fernziel/R3_TQ_E1_DEFEKT_CLAUDECODE.md` mit einer Tabelle: `q`, `r`, Ergebnis, Laufzeit, Zertifikat bzw. Zeuge.
- Skripte unter `scripts/fernziel/e1_defekt/` mit Rohausgabe.
- Eine RUN_LOG-Zeile.
- THEOREMS, STATUS und ANSAETZE nicht anfassen.
