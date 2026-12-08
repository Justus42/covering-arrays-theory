# Auftrag (ChatGPT): Schwere Flächen kosten (Kopplung auf der Diagonale `t = q`)

**Ziel (eines):** Die triviale Abschätzung `R_L ≤ Jd` für echte Arrays um einen wachsenden Faktor verbessern. Zusammen mit der Schwanzungleichung ergibt das `Δ(q, q+2, q) ≥ ω(q^{q−2})` für alle Arrays.

**Rahmen.** Repo `Justus42/covering-arrays-theory`, `main`. Bezeichnungen wie in `docs/fernziel/R3_TQ_UNTEN_CHATGPT.md`: `n = q + 2`, `B = q^q`, `J = C(n,2)`, `d = |A| − B`, `E` = Zahl der leeren Flächen, `M_F = (m_F − 1)_+`, `R_L = Σ_{m_F > L} (m_F − 1)`.

Lesebasis:
- `R3_TQ_UNTEN_CHATGPT.md`, vollständig
- `R3_TQ_UNTEN_ABNAHME_CLAUDE.md`, mit den Messwerten
- `IDEEN_R3R4_FERN.md` §4.2: Satz H, `C_lin`

Keine Literaturrecherche, keine Repo-Änderung.

**Warum genau das.** Aus der Schwanzungleichung `(LJ + q + 1)d + LE + (q − L)R_L ≥ (q−1)B + H_0` mit `E = 0` folgt:
- Gilt `R_L ≤ κ d` mit `L = o(q)` und `κ = o(q³)`, dann ist `d = ω(q^{q−2})`.
- Gilt dasselbe mit `L = O(1)` und `κ = O(q)`, dann ist `d = Ω(q^{q−1})`.
- Trivial ist nur `κ = J ≈ q²/2`; das reicht für keine der beiden Folgerungen.

`C_lin` zeigt, dass jede solche Ungleichung die leeren Flächen enthalten muss: Dort ist `R_L = E > 0` bei `d = 0`. Gesucht ist also eine Ungleichung der Form `R_L ≤ κ d + λ E`. Für echte Arrays fällt `λ E` weg, weil `E = 0`.

**Messwerte (echte Arrays, `L = 2`):**
- `(4,6,4)`: `R_2 = 201`, `d = 84`, Verhältnis 2,4, bei `J = 15`
- `(5,7,5)`: `R_2 = 11250`, `d = 1125`, Verhältnis 10, bei `J = 21`

Beide liegen deutlich unter `J`. Mit `κ = O(q)` sind sie verträglich.

**Teilfragen.**
1. **Hauptziel:** Beweise `R_L ≤ κ(q) d + λ E` mit `L = o(q)` und `κ = o(q³)`, ideal `L = O(1)` und `κ = O(q)`. Der Mechanismus muss benutzen, dass alle Orientierungen getroffen werden; nach Satz H reicht eine Orientierungsmenge mit chromatischer Zahl `≤ q + 1` nicht.
2. **Zwischenziel (a):** dasselbe, wenn alle Flächen mit `m_F > L` nur in einer Orientierung liegen, wie in `C_lin`.
3. **Zwischenziel (b):** dasselbe, wenn jede Fläche mit `m_F > L` ein volles Permutationsmuster ist (`m_F = q`, Zeilen und Spalten verschieden), wie in `C_lin`.

**Lieferung.** Eine Markdown-Datei `R3_TQ_KOPPLUNG_CHATGPT.md`. Jede Aussage bekommt einen Status: Beweis, Skizze oder Vermutung. Jede Ungleichung ist an `C_lin` (`q = 3, 4, 5`) und an den beiden Messwerten zu prüfen, Gleichheitsfälle sind zu nennen. Am Ende ein Satz: Welche Teilfrage ist beantwortet, und was folgt daraus für `Δ(q, q+2, q)`?

**Abbruchregel.** Ein Durchgang. Gelingt Teilfrage 1 nicht, versuche erst (a), dann (b). Steht danach kein Beweis, nenne die Stelle, an der das Argument bricht, und höre auf.
