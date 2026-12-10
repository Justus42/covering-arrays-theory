# Auftrag (ChatGPT, mit Code): F3 — gibt es nichtaffine starre Kerne unter dem affinen Wert?

**Lesebasis** (Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`): `docs/fernziel/claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` §2 (Kern als Geradenfamilie, Lemma G, Satz Aff, Frage (Q) in §2.3), deine Gegenlese `docs/fernziel/R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` §3–§4.

**Hintergrund.** Im starren Bereich (R) hängt Lemma Z an Frage (Q). Affine Kerne kosten `|𝓛_b| = q^{q−1}` (Satz Aff, nur `q` gerade); bewiesen ist allgemein nur `(q+1)·|𝓛_b| ≥ q(q−1)·binom(q−2, s)`, `s = ⌊(q−1)/2⌋` (G.6, deine Fassung §3.3). Ein Kern deutlich unter `q^{q−1}` wäre der erste nichtaffine Kern.

**Ziel (eines):** Für `q = 3` und `q = 4` exakt das kleinste `|𝓛_b|` im Modell unten bestimmen, oder Unlösbarkeit.

## Modell (Frage (Q) in endlicher Form)

`𝓛` ist eine **nichtleere** Familie achsenparalleler Geraden in `[q]^{q+1}`, Richtungen `b ∈ {0,…,q}`, `𝓛_b` die Geraden der Richtung `b`.
- **(Q1)** Jeder Punkt liegt auf 0 oder 2 Geraden aus `𝓛`.
- **(Q2)** Zwei verschiedene parallele Geraden unterscheiden sich in mindestens zwei festgehaltenen Koordinaten.

Prüfe zuerst kurz die in der Gegenlese bestätigten Folgen G.3/G.4 (alle `|𝓛_b|` gleich, `H′`) am Modell, ohne sie als Nebenbedingung einzubauen. Keine weiteren Bedingungen erfinden.

## Teilfragen, in dieser Reihenfolge

1. **Gate (prüft das Modell, nicht den Löser):** Eine affine Familie für `q = 4` über `F_4` nach Satz Aff (gemeinsamer Richtungsraum `W`, Dimension 3; Quotient `AG(2,4)` mit 5 paarweise schneidenden Geraden ohne Dreifachpunkt) ausschreiben und auf (Q1), (Q2) prüfen; `H′ = 64` erwartet. Scheitert das Gate, angeben woran, und nicht weiterrechnen ohne Rückmeldung.
2. **Exakte Suche** (SAT oder CP-SAT, frei wählbar): `q = 3` in `[3]⁴` und `q = 4` in `[4]⁵`. Kleinstes `H′`, und ob `H′` zwischen der G.6-Schranke und dem affinen Wert vorkommt. Symmetriebrechung erlaubt, aber dokumentieren. Zeugen als Geradenlisten.
3. **Deutung in zwei Sätzen:** Gibt es nichtaffine Kerne, und wie weit unter `q^{q−1}`?

**Abbruchregel:** Ein Durchgang; je Fall höchstens 15 Minuten Rechenzeit; ein Zeitlimit ist „nicht entschieden“, kein Befund. `q = 5` nicht. **Form:** Deutsch, Tabelle je `q` (G.6-Schranke, affiner Wert, gefundenes Minimum, Status), Code und unveränderte Rohausgabe beilegen.
