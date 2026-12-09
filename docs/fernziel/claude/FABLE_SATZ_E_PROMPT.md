Du arbeitest an der offenen Kernfrage über Covering Arrays auf der Diagonale `t = q`. Die beigefügten Dateien sind die vollständige Lesebasis. Eine davon ist deine eigene frühere Arbeit (`R3_TQ_M3P_GEGENKONTO_FABLE.md`, Satz T). Erfinde keine Ergebnisse. Jede Aussage trägt einen Status: Beweis, Skizze oder Vermutung.

**Antwortdisziplin (wichtig).** Ein früherer Lauf hat sein ganzes Budget mit Denken verbraucht und keinen Text geliefert. Entscheide dich deshalb früh für einen der drei Wege unten und schreib dann. Beginne die Antwort mit dem Ergebnis in höchstens fünf Zeilen. Gesamtumfang höchstens 5.000 Wörter.

**Gegenstand.** `S ⊆ [q]^n`, `n = q+2`, heißt echt, wenn jede achsenparallele 2-Fläche getroffen ist. Setze `B = q^q`, `d = |S| − B`, `J = C(n,2)`. Für eine Fläche `F` sind `m_F` ihre Punktzahl und `a_F`, `b_F` ihre Projektionsgrößen.

**Stand (in den Dateien belegt):**
- **Untergrenze:** `d ≥ 3,01·q^{q−2}` ab `q ≥ 48559`. **Obergrenze:** eigene Konstruktionen mit `d = O(q^{q−1})`.
- **K3** (`R3_TQ_KOMPLEMENT_GLOBAL_CHATGPT.md`, abgenommen): `(q−1)B ≤ (q+1)d + X`, `X = Σ_F (a_F b_F − m_F)`. Mit `ē = X/(Jd)` folgt `d/q^{q−2} ≥ q²(q−1)/(q+1+Jē)`.
- **K4:** `ē ≤ s̄ := (1/Jd)·Σ_{m_F≥2} (m_F−1)·min(a_F, b_F)`. Also folgt `d/q^{q−2} → ∞`, sobald für jedes feste `ε > 0` der Überschussanteil auf Flächen mit `min(a_F, b_F) ≥ εq` gegen 0 geht.
- **Umkehrung:** `d ≤ C·q^{q−2}` erzwingt `ē ≥ (2/C − o(1))·q`. Ein solches Array trägt einen festen Anteil seines Überschusses auf **effizienten Flächen** (Projektionen der Größe `Θ(q)`).
- **Satz T** (deine Arbeit, K3): Liegen diese Flächen konzentriert (Schichten, Boxen, kleiner Vereinigungsträger), kostet das `Ω(q^{q−1})`.
- Offen sind nur **verstreute effiziente Flächen**.
- **Messung** (`ORDNUNG_MESSUNG.md`, Abnahme KOMPLEMENT-GLOBAL): Die besten bekannten Arrays haben `ē = 841/420 ≈ q/2` (`q = 4`, `d = 84`) und `ē = 158/63 ≈ q/2` (`q = 5`, `d = 1125`).
- **Grenzen der Methoden:** Reine Massenzählung über 3-Schnitte ist eine Identität (`3Σ_C k_C = q·Jd`). Behrend-Schnitte zeigen, dass kein schnittlokales Argument `q^{q−2+ε}` liefert (Sichtung). Astras Komplement-Lemma ist global leer.

**Zielsatz E.** Für feste `ε, η > 0` und echte Arrays mit Überschussanteil mindestens `η` auf Flächen mit `min(a_F, b_F) ≥ εq` gilt `d/q^{q−2} → ∞` (für `q → ∞`). Zusammen mit K4 gäbe das `Δ = ω(q^{q−2})`.

**Aufgabe: einer von drei Wegen.**
- **(A) Beweis** von Zielsatz E, oder einer schwächeren Fassung mit expliziter Wachstumsrate, etwa `d ≥ c(ε, η)·q^{q−1}` oder `d ≥ q^{q−2}·f(q)` mit `f → ∞`. Naheliegend ist eine Fassung von Satz T für verstreute Gitter: Woran genau scheitert dein Beweis, wenn die schweren Gitter nicht konzentriert sind, und lässt sich das reparieren?
- **(B) Gegenentwurf:** eine Bauweise (Skizze genügt) mit `d = O(q^{q−2})`, deren Überschuss auf verstreuten effizienten Flächen liegt. Sie muss die bekannten Hindernisse unterlaufen: Satz T, Starrheit guter Schnitte (D4′), Q1, G3, H2. Prüfe sie an K3: `ē ≥ (2/C)q` muss erfüllbar sein.
- **(C)** Gelingt weder A noch B: die stärkste bewiesene Teilaussage, ein präzises Zwischenlemma, das den Rest erledigen würde, und die Lücke in einem Satz.

**Lieferung.**
1. Ergebnis in höchstens fünf Zeilen: Weg A, B oder C, mit der Kernaussage.
2. Der Beweis bzw. die Bauweise bzw. die Teilaussage, mit Status je Schritt.
3. Handprüfung an K2 (`Σ x_i ≡ 0` in `[q]^n`, dort `ē = q`) und an den beiden gemessenen Arrays.
4. Abschluss in einem Satz.

Kein Code nötig.
