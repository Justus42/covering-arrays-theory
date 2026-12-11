# Auftrag ChatGPT: Z-T exakt für kleine q

**Lesebasis:** Branch `claude/kv-wege`, `docs/fernziel/claude/R3_TQ_WEG4_FABLE.md` §4.2 (KV-L, Z-T), Synthese §11.

**Ziel (eins):** Für einen lateinischen Hyperwürfel `L ⊆ [q]^{q+1}` (genau ein Punkt je Koordinatengerade, `|L| = q^q`) das Minimum von `|T|` über alle `T ⊆ L`, die jede 2-Fläche treffen, exakt bestimmen. Ausgabe: `s_min = |T|_min − b` mit `b = q^{q−1}`, dazu `s_min/(b/q²)` und `s_min/b`.

## Teilfragen

1. **q = 3:** alle lateinischen Hyperwürfel in `[3]^4` bis auf Isomorphie (oder einfach alle), je ILP/SAT. Minimum und Maximum von `s_min` über die `L` angeben.
2. **q = 4:** mindestens der lineare `L = {x : Σ x_i = 0}` über `F_4` und über `Z/4`, sofern rechenbar. Weitere `L` nur, wenn billig.
3. Für jedes Optimum: Zeuge `T` verlustfrei kodiert und unabhängig geprüft (Flächenüberdeckung, `T ⊆ L`).

## Regeln

- **Abbruch:** Wenn `q = 4` mit einem Solver in angemessener Zeit nicht exakt geht: beste gefundene Lösung und beste untere Schranke (Solver-Bound) angeben, als solche kennzeichnen, aufhören.
- Kein Beweisversuch für allgemeines `q`.
- Code und unveränderte Rohausgabe mitliefern. Datei: `R3_TQ_ZT_EXAKT_CHATGPT.md`.
