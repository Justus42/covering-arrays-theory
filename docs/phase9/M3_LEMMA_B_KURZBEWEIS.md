# M₃, Lemma B ohne SAT (`docs/phase9/M3_LEMMA_B_KURZBEWEIS.md`)

**Stand:** 05.12.2026. Beweisidee: ChatGPT (Dot), weitergeleitet von Justus. Gegenlese und unabhängige Zählung: Claude (Opus). Bezug: [`M3_EXAKT_KLEIN.md`](M3_EXAKT_KLEIN.md) §2.5, Lemma B. Belegart von Lemma B bleibt **A** (DRAT); dies ist ein zweiter, menschlich lesbarer Weg.

## Aussage

Sei `A ⊆ F₃³` mit Schichten `X, Y, Z ⊆ F₃²` (`z = 0, 1, 2`), keine Schicht voll. Trifft `A` alle 81 Geraden der Richtungen `(v, w, 1)`, dann `|A| ≥ 15`.

## Beweis (für `|A| = 14`; Gegenlese Claude: trägt)

1. Drei Punkte `x ∈ X`, `y ∈ Y`, `z ∈ Z` (Schichten 0, 1, 2) liegen genau dann auf einer transversalen Geraden, wenn `x + y + z = 0` in `F₃²` (aus `y − x = z − y`). Die Bedingung ist symmetrisch in den Schichten.
2. Vorausgesetzt (Schichtlemma, §2.5): `|A| ≥ 14`, und bei `|A| = 14` ist das Profil `(4, 5, 5)`. Wegen 1. o. B. d. A. `|X| = 4`, `|Y| = |Z| = 5`.
3. Für `x ∉ X` müssen alle neun Geraden `(x, y, −x−y)` getroffen werden: `Y ∪ (−x − Z) = F₃²`. Zwei Fünfermengen überdecken 9 Punkte nur mit `|Y ∩ (−x − Z)| = 1`.
4. `Σ_{x ∈ F₃²} |Y ∩ (−x − Z)| = |Y × Z| = 25`, denn jedes Paar `(y, z)` gehört zu genau einem `x = −y − z`. Die fünf `x ∉ X` liefern 5, also die vier `x ∈ X` zusammen 20, jeder höchstens 5: jeder genau 5, d. h. `Y = −x − Z` für alle `x ∈ X`.
5. Für `x₁ ≠ x₂` in `X` folgt `Z = Z + (x₂ − x₁)`: `Z` ist Vereinigung von Nebenklassen einer Untergruppe der Ordnung 3, also `3 | |Z| = 5`. Widerspruch. ∎

## Unabhängige Zählung (Claude, A-artig, ohne SAT)

[`scripts/pruefer/m3_lemma_b_zaehlung.py`](../../scripts/pruefer/m3_lemma_b_zaehlung.py): alle `511²` Paare `(X, Y)`, dazu das kleinste zulässige `Z = {−x−y : x ∉ X, y ∉ Y}` und alle nicht vollen Obermengen. Ergebnis nach `|A|`: `15: 108`, `16: 1296`, `17: 21951`, `18: 92574`; kein Träger mit `|A| ≤ 14`. Damit ist Lemma B ohne Schichtlemma und ohne SAT bestätigt, und die Anzahlen 108 / 1.296 aus Dots Aufzählung stimmen.

## Typ S für 15 und 16 Punkte (Idee Dot, Gegenlese Claude 06.12.: trägt, B)

Sei `X` die kleinste Schicht, `A`, `B` die Komplemente der beiden anderen (nicht leer, da keine Schicht voll). Aus Schritt 3 oben: `−(A+B) ⊆ X`. Bei `N = |A| ≤ 16` (Trägergröße) ist `|X| ≤ 5` und `|A| + |B| − 1 = 17 − N + |X| > |X| ≥ |A+B|`.

1. Nach Kneser (`|A+B| ≥ |A+H| + |B+H| − |H|`, `H` Stabilisator von `A+B`) ist `H` nicht trivial; `H = F₃²` scheidet aus (`|A+B| = 9 > |X|`). Also `|H| = 3`, `A+B` Vereinigung von Nebenklassen mit `|A+B| ≤ 5`: genau eine affine Gerade `L`. Dann liegen `A` und `B` je in einer Nebenklasse von `H`.
2. **15 Punkte:** `|Y|, |Z| ≥ 6`, `|X| ≥ |L| = 3` erzwingen `(3, 6, 6)`: `X = −L`, `Y`, `Z` je zwei volle Parallelen zur Richtung `H`. Anzahl: 4 Richtungen · 3 Wahl der Linienschicht · 3 · 3 Nebenklassen = **108**.
3. **16 Punkte:** Profile `(4, 6, 6)` oder `(3, 6, 7)` (bis auf Vertauschung); `X` enthält die volle Gerade `−L` und keine zweite (zwei Geraden haben ≥ 5 Punkte). Ein 15er-Kern muss seine Einzelgerade in der einzigen Schicht mit < 6 Punkten haben, also `−L`; seine Doppelgeraden sind die Komplemente der eindeutigen Nebenklasse von `H`, die `A` bzw. `B` enthält. Also genau ein Kern; umgekehrt ist jeder Kern plus einer der 12 fehlenden Punkte ein Träger (keine Schicht wird voll): **108 · 12 = 1296**.

Beide Anzahlen stimmen mit der unabhängigen Zählung oben überein. Die sieben offenen Teilfälle bei `M = 42` berührt das nicht. Die Gegenlese durch Fable für diesen Punkt entfällt.
