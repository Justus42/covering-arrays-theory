# Auftrag ChatGPT: Rang 7 über das vierte Moment – erst widerlegen

**Lesebasis (Branch `claude/zt-rang7`):**
- `docs/fernziel/R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md` – Satz FT, besonders §1.2–1.4 und §4
- `docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md` – Nachtrag 2 (Nr. 71, 72)
- `docs/fernziel/R3_TQ_RANG6_CHATGPT.md` §1 – Reduktion auf Sekantenrichtungen

**Fernziel (Kontext):** Stabilitätssatz für lateinische Hyperwürfel (Z-T, dann KV-L). Stand: Z-T für periodische `T` bis Rang 6 (Satz H, FT). Dieser Auftrag zielt nur auf Rang 7.

**Ausgangspunkt.** `H = F_q^6`, `C ⊂ H` mit `q+1` verschiedenen Punkten, die `H` affin aufspannen; `D` die verschiedenen Sekantenrichtungen, `k = |D|`; `f` gleichverteilt im Dualraum (`q^6` Formen); `m(f) = #{v ∈ D : f(v) = 0}`. Bekannt: `m ≥ 1`, `E m = μ = k/q`, `Var m = k(q−1)/q²`. Aus FT (7) folgt im Fenster `δ ≤ C₀q³` (Rang 7, `A = q⁵`): `k ≥ (1 − o(1))q²/C₀`. Aufspaltung aus FT §4: `S ≤ δ²·P(m < h) + k(q−1)δ/(qh)`. Rang 7 fällt, wenn für jedes feste `h` gilt: **`P(m < h) = o(1/q)`**, gleichmäßig über alle zulässigen `C` mit `k ≥ q²/C₀`.

Tschebyschow gibt nur `P(m < h) ≲ q/k = O(1/q)`. Es fehlt also genau ein Faktor `o(1)`.

**Ziel (eins):** Entscheiden, ob `P(m < h) = o(1/q)` gilt, zuerst durch Suche nach Gegenlagen, dann über das vierte zentrale Moment.

## Teilfragen

1. **Exakte Verteilung (Messung).** Für `q = 7, 8, 9` (und `11`, falls in vertretbarer Zeit) und mehrere Lagen von `C`: generisch (fest gewählte, nicht zufällig erzeugte Punkte; Erzeugung dokumentieren), Momentkurve, viele Punkte in einer affinen Ebene bzw. einem affinen Dreiraum, viele Punkte auf wenigen Geraden, bei `q = 8, 9` Teilkörperstruktur (Punkte über `F_2` bzw. `F_3`). Je Lage: `k`, `μ`, `Var`, viertes zentrales Moment, und `q·P(m < h)` für `h = 1, …, 5`. Alles exakt über alle `q^6` Formen, ganzzahlig.
2. **Formel.** Das vierte zentrale Moment exakt durch Zählgrößen von `D` ausdrücken: Für eine Teilmenge `U ⊆ D` ist `P(f(v) = 0 für alle v ∈ U) = q^{−rank(U)}`. Welche abhängigen Tripel (Rang 2) und Quadrupel (Rang ≤ 3) gehen ein? Formel gegen Teilfrage 1 prüfen.
3. **Schranke oder Gegenlage.** Entweder zeigen, dass das vierte zentrale Moment für alle zulässigen `C` mit `k ≥ q²/C₀` höchstens `O(μ²)` ist (dann `P(m < h) = O(1/q²)`), oder eine Familie von Lagen angeben, für die das scheitert oder `q·P(m < h)` nicht gegen 0 geht.
4. **Nur wenn 3 positiv ausgeht:** Rang 7 von Z-T zu Ende führen (Wahl von `h` abhängig von `C₀`, Rückübersetzung wie FT §1.5). Beweis vollständig aufschreiben, mit „Skizze“ markieren, was nicht ausgeführt ist.

## Regeln

- **Abbruch:** Findet Teilfrage 1 oder 3 eine Lage mit `k = Ω(q²)` und `q·P(m < h)` nicht fallend in `q`, ist das der Hauptbefund: doppelt prüfen, Teilfrage 4 weglassen, aufhören.
- Kein Angriff auf Rang ≥ 8 oder den vollen Rang. Die Polynom- und Kakeya-Literatur nur heranziehen, wenn Teilfrage 3 sie konkret braucht.
- Untergrenzen nie aufrunden.
- Code und unveränderte Rohausgabe mitliefern. Datei: `docs/fernziel/R3_TQ_RANG7_MOMENT_CHATGPT.md`.
