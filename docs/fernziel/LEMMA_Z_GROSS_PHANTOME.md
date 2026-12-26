Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: (St_{1/q}) bei großem Überschuss – Summenpunkt, reine Phantome, Baer-Familie für alle Quadrate

26.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 938767e` (nach #786) · Auftrag: Weg zu `M(T) = o(q)·c_T` im großen Überschuss `q − 2 ≤ c_T ≤ 3(C−2)Q/q`, oder ein Gegenbeispiel für unendlich viele `q`. Bezug: [LEMMA_Z_GROSS_OPUS.md](LEMMA_Z_GROSS_OPUS.md) (Sätze A–G, Hängestellen H1–H3), [THEOREMS](../THEOREMS.md) Nr. 392, 393, 404, 406. Die im Auftrag genannte Gegenlese `GEGENLESE_LEMMA_Z_GROSS_HELIUM.md` liegt auf `main @ 938767e` nicht vor; gelesen ist nur Nachtrag 282. Rechnungen: [`scripts/fernziel/lemma_z_gross_phantome/`](../../scripts/fernziel/lemma_z_gross_phantome/).

## 0. Ergebnis und Urteil

**Kurz.** `(St_{1/q})` ist im großen Überschuss weder bewiesen noch für unendlich viele `q` widerlegt. Gezeigt ist:

1. **`M = O(c_T)` ist für unendlich viele `q` falsch.** Für jede Primzahlpotenz `r ≥ 3` und `q = r²` gibt es eine ausgeschriebene geradeneinfache blockierende Schicht mit `c_T = Q/q` und `M(T) = τ(T) = (√q + 1)·c_T` (Korollar 4). Das schließt die Lücke „offen ab `q = 49`“ aus [LEMMA_Z_GROSS_OPUS.md](LEMMA_Z_GROSS_OPUS.md) §4.2 und gibt `q₀(C) > r²` für jede Primzahlpotenz `r ≤ 7(C−2)`, also `q₀(3) ≥ 50`, `q₀(4) ≥ 170`, `q₀(5) ≥ 362`, `q₀(6) ≥ 730`. `(St_{1/q})` selbst verletzt die Familie für großes `q` nicht.
2. **Bei `δ′ = 1` ist die Struktur vollständig beschrieben** (Satz 1, jeder Korang): Der Korrekturpunkt ist `p₀ = Σ_{w∈W} w`. Liegt `p₀` in `W`, so ist `τ_W ≤ 1`; sonst (reines Phantom) sind die Konfliktpaare genau die Paare in den Sekantenebenen durch `p₀`. Im ebenen Modell ist `M_W ∈ {1, |D_K|}`, und ein reines Phantom verlangt `2|D_K| ≤ q + 1` (Satz 2). Mit Balls Richtungssatz bleibt nur `F_s`-lineares `K` mit `s ≥ 3`; für Primzahlen `q` ist im ebenen Modell stets `τ_W ≤ 1`.
3. **Abschlussprinzip** (Lemma 5): Ein reines Phantom ist Phantom zu jeder Untergruppe, deren Annullator im Sekantenspektrum liegt. Folgen: bei `F_s`-linearen Spalten sind die Partnerpunkte `F_s`-proportional; `s = 2` ist ausgeschlossen, bei `s = 3` ist `W ∩ Q` symmetrisch. Für `q = 9` sind alle 24 reinen Phantome „Kegelschnitt und Pol“ in `PG(3,3)`.
4. **Korang 3, großes Sekantenbüschel** (Lemma 6, Sätze 6 und 7): Die Projektion aus einer Spalte `k` macht aus `W` eine blockierende Menge der Größe `2q + 1 + δ′ − m_k`. Für Primzahlen `q` und zwei „reiche“ Spalten (`2m_k ≥ q + 2δ′`) enthält `W` mindestens `q − δ′` kollineare Punkte, also `τ_W ≤ 2δ′` und `M(T) ≤ 2c_T` (Blokhuis). Für beliebiges `q` und `δ′ < p` gilt `τ_W ≤ 2n_rδ′/ρ_*` (Szőnyi); für Kegelschnittspalten `τ_W ≤ 2δ′` ab `q > 6δ′ + 3`. Damit gilt `(St_{1/q})` auf Kegelschnitt-Lifts schon für `q > 18(C−2) + 3` in Charakteristik `p > 3(C−2)`, statt ab `18(C−2)(3C−5)`.
5. **Wo ein Gegenbeispiel sitzen müsste** (§7, §8): Feste kleine Teilkörper. (a) Korang 3, ebenes Modell, `K` `F_s`-linear vom Rang `h ≥ 3`, `3 ≤ s ≤ 7(C−2) + 1`: ein reines Phantom gäbe `M(T) = |D_K|·c_T ≥ (q/s)·c_T`. Rechnung: keines bei `q = 27` (beide Typen) und bei `q = 81`, `K = Graph(x³)`. (b) Neu, Korang `h + 1`: Spalten `(1, a)`, `a ∈ F_s^h`, `q = s^h`. Ein „reines Phantom eines MRD-Codes“ in `M_h(F_s)` gäbe `M(T) ≥ (q−1)/(s−1)·c_T` und widerlegte `(St_{1/q})` für jedes `C ≥ 3` an allen `q = s^h` (`s ∈ {3, 4, 5, 7}`). Für `h = 2` ist das die Baer-Familie. Für `h = 3` ist die Frage **offen**: Die erzwungene Rangverteilung ist ganzzahlig und nichtnegativ, bei `(s,h) = (3,3)` sind alle 26 geprüften Symmetrieansätze (zyklisch von der Ordnung 13, Frobenius von der Ordnung 3) unlösbar, das volle Modell blieb nach 1500 s unentschieden. (c) Korang 4, Normkurve, `δ = 1`: Jedes reine Phantom hätte `M_W ≥ ⌊q/2⌋` (Lemma 8); bei `q = 5, 7` gibt es keines.

**Urteil.** Die Hängestelle (H1) ist auf zwei Lagen eingeengt: kleine Charakteristik oder kleine Teilkörper (`F_s`-lineare Spalten), und Spaltenmengen mit höchstens einer reichen Spalte (viele kollineare Tripel). (H2) beginnt bei `δ = 1` mit derselben Phantomfrage. (H3) ist nicht berührt. Der kürzeste Weg zu einer Entscheidung ist die Phantomfrage `(Ph_{s,3})` aus §7.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Satz 1 (Summenpunkt): bei Überschuss 1 ist die doppelt getroffene Nebenklasse jeder Sekante `p₀ + U`, `p₀ = Σ W`; `p₀ ∈ W` ⇒ `τ_W ≤ 1`; sonst Konfliktpaare = `W ∩ (p₀ + U)` | Handbeweis; an allen gefundenen Phantomen geprüft (`pruefe_eben`) | jeder Korang `r ≥ 3`, `q > 2` |
| Satz 2: ebenes Modell, `δ′ = 1`: `M_W = τ_W ∈ {1, \|D_K\|}`; rein ⇒ `2\|D_K\| ≤ q + 1` | Handbeweis; E1, E3 | alle `q`, `K` affin |
| Korollar 2a: rein ⇒ `K` ist `F_s`-linear, `3 ≤ s ≤ √q`; `q` prim ⇒ `τ_W ≤ 1` | Handbeweis + Ball 2003 (zitiert) | ebenes Modell, `δ′ = 1` |
| Satz 3: `H ≤ F_q^*`, `τ ∉ R(H)` ⇒ reines Phantom mit `B(W) ⊇ H` | Handbeweis; E2 (alle Untergruppen für 20 Werte von `q`) | alle `q` |
| Korollar 4 (Baer-Familie): `q = r²`, `r ≥ 3`: `M(T) = τ(T) = (√q+1)·c_T`, `c_T = Q/q` | Handbeweis + Satz A (Opus); E1 im Raummodell für `r = 3, 4, 5, 7, 8, 9, 11, 13` | jede Primzahlpotenz `r ≥ 3` |
| `q₀(C) > r²` für jede Primzahlpotenz `r ≤ 7(C−2)` | Folgerung aus Korollar 4 | jedes `C ≥ 3` |
| Lemma 5 (Abschluss) und Korollar 5a–5c (Partner `F_s`-proportional; `s = 2` unmöglich; `s = 3` symmetrisch) | Handbeweis; `q = 9`: 24/24 Lösungen symmetrisch (E3) | `F_s`-lineares `K`, Gewicht-1-Richtungen |
| `q = 9`: genau 24 reine Phantome zur Baer-Teilgeraden, alle `±(z^⊥ ∩ Q) ∪ ±z` | Rechnung, vollständige Aufzählung (CP-SAT) | `q = 9` |
| Größte Richtungszahl `b` eines reinen Phantoms: `4, 3, 5, 4, 4` für `q = 7, 8, 9, 11, 13` | Rechnung, vollständig über alle Richtungsmengen (CP-SAT) | kleine `q` |
| Lemma 6 (Projektion): `π_k(W) ∪ (ℓ_∞ ∖ D_k)` blockiert, Größe `2q+1+δ′−m_k` | Handbeweis | alle `q`, Korang 3 |
| Satz 6: `q` prim, zwei reiche Spalten ⇒ `≥ q − δ′` kollineare Punkte, `τ_W ≤ 2δ′`, `M(T) ≤ 2c_T` | Handbeweis + Blokhuis 1994 (zitiert); E7 an einer Instanz | `q` prim, `2m_k ≥ q + 2δ′` für zwei Spalten |
| Satz 7: `δ′ < p` ⇒ `τ_W ≤ 2n_rδ′/ρ_*`; Kegelschnitt: `τ_W ≤ 2δ′` | Handbeweis + Szőnyi 1997 (zitiert) | alle `q`, `q > 6δ′ + 3` für den Kegelschnitt |
| Ebenes Modell, `K` `F_3`-linear: kein reines Phantom | laut CP-SAT (UNSAT) | `q = 27` (beide Typen); `q = 81`, `K = Graph(x³)` |
| Ebenes Modell, `q = 64`, `K = Graph(x⁴)`; `q = 81`, `K = Graph(Spur)` | offen (Zeitlimit 300 s) | — |
| §7: MRD-Phantom ⇒ `M(T) ≥ (q−1)/(s−1)·c_T`; Rangverteilung `N_k` erzwungen, zulässig | Handbeweis | `q = s^h`, `s ≥ 3` |
| `(Ph_{3,3})`: keine Lösung mit zyklischer Symmetrie der Ordnung 13 (12 Exponenten, mit und ohne `−1`) und keine mit Frobenius-Symmetrie (mit und ohne `−1`) | laut CP-SAT (UNSAT, 26 Ansätze) | `M_3(F_3)` |
| `(Ph_{3,3})` ohne Symmetrie; mit `W = −W` allein; `(Ph_{4,3})` | offen (CP-SAT, Zeitlimit) | — |
| Lemma 8: Korang 4, Normkurve, `δ = 1`: rein ⇒ `M_W ≥ ⌊q/2⌋` | Handbeweis | alle `q ≥ 4` |
| Korang 4, Normkurve, `δ = 1`: kein reines Phantom | laut CP-SAT (UNSAT) | `q = 5, 7` |
| `(St_{1/q})` für allgemeines `T` im großen Überschuss | **offen** | — |

## 1. Notation

Wie in [LEMMA_Z_GROSS_OPUS.md](LEMMA_Z_GROSS_OPUS.md) §1: `Q = q^{q−2}`, `T ⊆ [q]^q` blockiert jede 2-Fläche, `c_T = |T| − Q`, `M`, `τ` Matching- und Überdeckungszahl des Abstand-2-Graphen. `(St_{1/q})`: `M(T) < q·c_T/(7(C−2))`.

**Lift vom Korang `r`.** `K = {k_1, …, k_q} ⊆ F_q^r` paarweise unabhängig und erzeugend, `Λ(x) = Σ x_i k_i`, `U_{ij} = ⟨k_i, k_j⟩`. `W ⊆ F_q^r` heißt W-Schicht mit Überschuss `δ`, wenn (B) `W` jede Nebenklasse jedes `U_{ij}` trifft, (G) keine Differenz zweier Punkte von `W` Vielfaches eines `k_i` ist, und `|W| = q^{r−2} + δ`. Dann ist `T = Λ⁻¹(W)` geradeneinfach blockierend, `c_T = δ·q^{q−r}`, und `q^{q−r}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−r}τ_W` (Satz A bzw. Satz L, der Beweis hängt nicht von `r` ab). Konfliktpaar: `w′ − w ∈ U_{ij} ∖ 0` für ein Paar `i ≠ j`. Für `r = 3` schreibe ich `δ′`, `Sec`, `L̃` (der 2-Raum zur Sekante `L`), `m_k` für die Zahl der Sekanten durch `k ∈ K` und `Z(K)` wie bei Opus.

**Ebenes Modell** (Opus §4.1): `K ⊆ AG(2,q)` affin, `D_K ⊆ ℓ_∞` die von `K` bestimmten Richtungen, `W ⊆ AG(2,q)` mit `|W| = q + δ′`. W-Schicht heißt: `W` trifft jede Gerade mit Richtung in `D_K`; Konflikt heißt: Paar mit Richtung in `D_K`. Für eine beliebige Menge `W` sei `B(W)` die Menge der Richtungen, deren sämtliche Geraden `W` treffen.

Zeichen: `ψ` ein nichttrivialer additiver Charakter von `F_q`, `f̂(χ) = Σ_x f(x)χ(x)`, `H^⊥` der Annullator einer Untergruppe.

## 2. Der Summenpunkt (Satz 1)

**Satz 1.** Sei `q > 2`, `W` eine W-Schicht vom Korang `r ≥ 3` mit Überschuss 1 und `p₀ = Σ_{w∈W} w`.
1. Für jedes Paar `i ≠ j` ist `p₀ + U_{ij}` die einzige Nebenklasse von `U_{ij}` mit zwei Punkten von `W`.
2. Ist `p₀ ∈ W` („echtes Zentrum“), so enthält jedes Konfliktpaar `p₀`; `τ_W ≤ 1`, und `W ∖ {p₀}` ist eine konfliktfreie W-Schicht mit Überschuss 0.
3. Ist `p₀ ∉ W` („reines Phantom“), so sind die Konfliktpaare genau die Mengen `E_{ij} = W ∩ (p₀ + U_{ij})`.

*Beweis.* (1) Die Abbildung `W → F_q^r/U_{ij}` ist surjektiv auf `q^{r−2}` Nebenklassen, also ist genau eine Nebenklasse `c*` doppelt getroffen. Sei `ν ≠ 0` eine Linearform mit `ν(U_{ij}) = 0`. Sie nimmt auf `F_q^r/U_{ij}` jeden Wert `q^{r−3}`-mal an, und `Σ_{t∈F_q} t = 0` für `q > 2`. Also `ν(p₀) = Σ_{w∈W} ν(w) = 0 + ν(c*)`. Das gilt für alle `ν ∈ U_{ij}^⊥`, also `c* = p₀ + U_{ij}`. (2), (3) Ein Konfliktpaar zur Richtung `U_{ij}` liegt in einer Nebenklasse mit zwei Punkten, also in `p₀ + U_{ij}`. Für `p₀ ∈ W` ist es `{p₀, w}`. Umgekehrt ist `E_{ij}` ein Paar mit Differenz in `U_{ij} ∖ 0`, nach (G) kein Vielfaches von `k_i` oder `k_j`, also ein Konfliktpaar. In (2) trifft `W ∖ {p₀}` jede Nebenklasse genau einmal. ∎

Fall (2) ist „nah“ im Sinn von Nr. 392, 404: `T ∖ Λ⁻¹(p₀)` ist ein exaktes OA und `M(T) ≤ c_T`. Für Korollar 1b zählt bei Überschuss 1 also nur das reine Phantom.

**Spalten vom Typ (i) und (ii)** (`r = 3`, rein, `p₀ = 0`). Wegen (G) ist `|W ∩ ⟨k⟩| ≤ 1`. Typ (i): `W ∩ ⟨k⟩ = {w_k}`; dann enthält jedes `E_L` mit `L ∋ k` den Punkt `w_k`. Typ (ii): `W ∩ ⟨k⟩ = ∅`; dann schneiden sich die `m_k` Ebenen `L̃`, `L ∋ k`, paarweise in `⟨k⟩`, tragen je zwei Punkte von `W` und geben `m_k` paarweise disjunkte Konfliktpaare. Also

`(2.1)  2m_k ≤ q + 1  und  M_W ≥ m_k  für jede Spalte vom Typ (ii).`

Projektiv: Das Multiset `W̄` der Richtungen `⟨w⟩` hat `q + 1` Punkte und trifft jede Sekante von `K` genau zweimal.

## 3. Ebenes Modell bei `δ′ = 1` (Satz 2)

**Satz 2.** Sei `K` affin, `W ⊆ AG(2,q)` eine W-Schicht mit `|W| = q + 1`, `q > 2`, `p₀ = Σ W`.
1. `p₀ ∈ W` ⇒ `M_W = τ_W = 1`.
2. `p₀ ∉ W` ⇒ der Konfliktgraph besteht aus `|D_K|` paarweise disjunkten Kanten, je eine auf der Geraden durch `p₀` mit Richtung `d ∈ D_K`. Also `M_W = τ_W = |D_K|` und `2|D_K| ≤ q + 1`.
3. Für den Lift gilt `M(T) = τ(T) = c_T` bzw. `= |D_K|·c_T`.

*Beweis.* Nach Satz 1 trägt für jedes `d ∈ D_K` genau die Gerade `p₀ + ⟨d⟩` zwei Punkte, alle anderen Geraden der Richtung `d` einen. Ein Konfliktpaar hat eine Richtung `d ∈ D_K` und liegt auf einer Geraden mit zwei Punkten. Geraden durch `p₀` verschiedener Richtung schneiden sich nur in `p₀ ∉ W`. (3) folgt aus `q^{q−3}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−3}τ_W`. ∎

**Korollar 2a.** Gibt es im ebenen Modell zu `K` ein reines Phantom, so ist `K` (affin) ein `F_s`-Unterraum mit `3 ≤ s ≤ √q`, und `√q + 1 ≤ q/s + 1 ≤ |D_K| ≤ (q−1)/(s−1)`. Für Primzahlen `q`, und allgemein wenn `F_q` keinen Teilkörper `F_s` mit `3 ≤ s ≤ √q` hat (etwa `q = 2^h`, `h` prim), gilt bei `δ′ = 1` im ebenen Modell `τ_W ≤ 1`.

*Beweis.* Wegen `|D_K| ≤ (q+1)/2 < q + 1` ist `K` affin der Graph einer Funktion. Ball (2003): Mit `s = p^e` maximal, sodass jede Gerade mit bestimmter Richtung `K` in einem Vielfachen von `s` Punkten trifft, gilt `s = 1` und `|D_K| ≥ (q+3)/2`, oder `F_s` ist Teilkörper und `q/s + 1 ≤ |D_K| ≤ (q−1)/(s−1)`, oder `s = q` (Gerade); für `s > 2` ist `K` `F_s`-linear. Die Fälle `s = 1` und `s = 2` (`|D_K| ≥ q/2 + 1`) widersprechen `2|D_K| ≤ q + 1`; `s = q` widerspricht „erzeugend“. ∎

**Blockierende Mengen.** `W ∪ (ℓ_∞ ∖ B(W))` ist eine minimale blockierende Menge von `PG(2,q)` der Größe `2q + 2 − b`, `b = |B(W)|`, mit `|· ∖ ℓ_∞| = q + 1` („fast Rédei-Typ“, Blokhuis–Pellikaan–Szőnyi 1997; den Inhalt dieser Arbeit habe ich nicht nachgeschlagen). `b ≤ (q+1)/2` heißt: Solche Mengen haben mindestens `3(q+1)/2` Punkte. Gleichheit gibt es bei `q = 7` (`b = 4`) und `q = 9` (`b = 5`), siehe E3.

**Was Satz 2 für `(St_{1/q})` bedeutet.** Bei `δ′ = 1` im ebenen Modell ist `(St_{1/q})` genau dann verletzt, wenn es ein reines Phantom mit `|D_K| ≥ q/(7(C−2))` gibt. Wegen `|D_K| ≤ (q−1)/(s−1)` ist das für `s − 1 > 7(C−2)` unmöglich. Für `h = 2` (`s = √q`, Baer) ist `|D_K| = √q + 1`. Offen bleibt: `3 ≤ s ≤ 7(C−2) + 1` und `q = s^h` mit `h ≥ 3`.

## 4. Die Untergruppen-Familie (Satz 3) und Baer für alle `r` (Korollar 4)

Für eine Untergruppe `H ≤ F_q^*` sei `R(H) = {(1−e)/(1−e′) : e, e′ ∈ H ∖ {1}}`.

**Satz 3.** Sei `H ≤ F_q^*`, `|H| = b ≥ 2`, und `ρ, ρ′ ∈ F_q^*` mit `ρ′/ρ ∉ R(H)`. Setze `X = {ρ, ρ′}·(1 − (H∖{1}))` und

`W = {(ρ/d, ρ), (ρ′/d, ρ′) : d ∈ H} ∪ {(0, y) : y ∈ F_q^* ∖ X}.`

Dann ist `|W| = q + 1`, `0 ∉ W`, und jede Gerade `y = dx + c` mit `d ∈ H` trifft `W` genau einmal, für `c = 0` genau zweimal. `W` ist also ein reines Phantom mit `B(W) ⊇ H`.

*Beweis.* `1 ∈ R(H)`, also `ρ ≠ ρ′`. Wäre `ρ(1−e) = ρ′(1−e′)`, so `ρ′/ρ ∈ R(H)`; also `|X| = 2(b−1)` und `|W| = 2b + (q − 1) − 2(b−1) = q + 1`. Sei `d′ ∈ H` und `π(x, y) = y − d′x` (die Gerade `y = d′x + c` ist `π⁻¹(c)`). Dann `π(ρ/d, ρ) = ρ(1 − d′/d)` und `π(0, y) = y`. Für `d = d′` ergibt das zweimal den Wert 0 (`ρ` und `ρ′`). Für `d ≠ d′` durchläuft `e = d′/d` die Menge `H ∖ {1}`, die Werte sind genau die Elemente von `X`, jedes einmal. Die Punkte `(0, y)` liefern genau `F_q^* ∖ X`. ∎

*Bemerkung.* Innerhalb dieser Bauart (die `2b` Punkte auf den Geraden durch 0 liegen auf zwei Parallelen `y = ρ`, `y = ρ′`, der Rest auf der Achse `x = 0`) muss die Richtungsmenge `B` Nebenklasse einer Untergruppe sein: Das Bild `{ρ, ρ′}·(1 − d′B^{-1})` unter `π` darf nicht von `d′ ∈ B` abhängen, also `d′B^{-1} = d″B^{-1}` für alle `d′, d″ ∈ B`.

**Wann ist `R(H) ≠ F_q^*`?** `|R(H)| ≤ (b−1)² − (b−2)`, also sicher für `(b−1)² < q`. Darüber hinaus bei Zwischenkörpern: `q = 81`, `b = 20` (`|R| = 79`); `q = 121`, `b = 15`. Für Untergruppen von beschränktem Index ist `R(H) = F_q^*` zu erwarten (Weil; in E2 in jedem Fall). Tabelle E2: größtes `b` in der Familie `3, 4, 2, 4, 5, 4, 6, 2, 6, 2, 7, 6, 9, 8, 7, 2, 8, 9, 20, 15` für `q = 7, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 37, 41, 43, 47, 49, 64, 81, 121`.

**Korollar 4 (Baer-Familie).** Sei `r ≥ 3` eine Primzahlpotenz, `q = r²`, `K = {(1, x, x^r) : x ∈ F_q}` und `H = {d : d^{r+1} = 1}`. Dann ist `D_K = H`, `R(H) ∩ F_r^* = {1}`, und mit `ρ = 1`, `ρ′ ∈ F_r ∖ {0, 1}` ist das `W` aus Satz 3 (in der Ebene `w₀ = 0`) eine W-Schicht mit `δ′ = 1` und `M_W = τ_W = r + 1`. Der Lift `T = Λ⁻¹(W)` ist eine geradeneinfache blockierende Schicht in `[q]^q` mit `c_T = Q/q` und `M(T) = τ(T) = (√q + 1)·c_T`.

*Beweis.* `(x^r − y^r)/(x − y) = (x − y)^{r−1}` durchläuft die `(r−1)`-ten Potenzen, das ist `H`. Für `e ∈ H ∖ 1` ist `(1 − e)^r = 1 − e^{−1} = −(1−e)/e`, also `(1−e)^{r−1} = −1/e`. Für `e ≠ e′` ist daher `((1−e)/(1−e′))^{r−1} = e′/e ≠ 1`, der Quotient liegt nicht in `F_r`. Also `R(H) ∩ F_r^* = {1}`, und `F_r^* ∖ {1} ≠ ∅` wegen `r ≥ 3`. Der Rest ist Satz 3, Satz 2 und Satz A. ∎

Geprüft im Raummodell (E1): für `r = 3, 4, 5, 7, 8, 9, 11, 13` gilt (B) für alle `C(q,2)` Spaltenpaare, `D_K = H`, und der Konfliktgraph hat genau `r + 1` paarweise disjunkte Kanten. Für `r = 2` gibt es kein reines Phantom (`2·3 > 5`).

**Folgerung für `q₀(C)`.** `(St_{1/q})` ist an `q = r²` verletzt, sobald `(r+1)·7(C−2) ≥ r²`, also für alle Primzahlpotenzen `r ≤ 7(C−2)`: `C = 3`: `q ∈ {9, 16, 25, 49}`, also `q₀(3) ≥ 50`; `C = 4`: bis `r = 13`; `C = 5`: bis `r = 19`; `C = 6`: bis `r = 27`. Allgemein `q₀(C) > (7(C−2)/2)²`. Für großes `q` ist `√q + 1 < q/(7(C−2))`; die Familie widerlegt `(St_{1/q})` nicht.

## 5. Abschlussprinzip (Lemma 5)

**Lemma 5.** Sei `G` eine endliche abelsche Gruppe, `𝒰` eine Familie von Untergruppen, `f: G → ℤ` mit `f * 1_U` konstant für jedes `U ∈ 𝒰`. Dann ist `f * 1_H` konstant, gleich `f̂(1)·|H|/|G|`, für jede Untergruppe `H` mit `H^⊥ ⊆ ⋃_{U∈𝒰} U^⊥`.

*Beweis.* `f * 1_U` konstant ⟺ `f̂(χ) = 0` für alle `χ ∈ U^⊥ ∖ {1}`. Dann verschwindet `f̂` auf `H^⊥ ∖ {1}`. ∎

Anwendung: `f = 1_W − δ_{p₀}` für ein Phantom mit Überschuss 1 (Satz 1 sagt `f * 1_{U_{ij}} ≡ 1`). Jede Nebenklasse von `H` trägt dann `|H|·q^{r−2}/q^r` Punkte von `W`, die durch `p₀` einen mehr. Das Sekantenspektrum `𝒮 = ⋃ U_{ij}^⊥` ist im ebenen Modell die Vereinigung der Geraden durch 0 mit Richtung in `D_K`: Mit `χ_v(x) = ψ(Tr(v₁x₂ − v₂x₁))` ist `(F_q u)^⊥ = F_q u`, also `𝒮 = Q := F_q·K` (für `K ∋ 0` linear).

**Korollar 5a (`F_s`-lineare Spalten).** Sei `K = {(x, φ(x))}` mit `φ` `F_s`-linear, `φ̂` die Adjungierte bezüglich `Tr(xy)`, `K^⊥ = {(y, φ̂(y))}` der Annullator von `K` unter `Tr(v₁x₂ − v₂x₁)`, und `W` ein reines Phantom zu `D_K` mit `p₀ = 0`. Dann:
1. `D_{K^⊥} = D_K`, und für jedes `μ ∈ F_q^*` trägt jede Nebenklasse von `μK^⊥` genau einen Punkt von `W`, `μK^⊥` selbst genau zwei.
2. Die zwei Punkte von `W ∩ μK^⊥` sind ein Partnerpaar `{a_d, b_d}`, und für jedes `d ∈ D_K` liegen `a_d, b_d` gemeinsam in `μV_d`, `V_d = F_q(1,d) ∩ K^⊥`, für jedes `μ` mit `a_d ∈ μK^⊥`. Hat `d` das Gewicht 1 (`dim_{F_s} V_d = 1`), so ist `b_d = t·a_d` mit `t ∈ F_s^* ∖ {1}`.

*Beweis.* (1) `m ∈ D_K` ⟺ `φ − m·id` singulär ⟺ `φ̂ − m·id` singulär ⟺ `m ∈ D_{K^⊥}`. Für `λ ∈ F_q^*` ist `λK ⊆ Q = 𝒮`, und `(λK)^⊥ = λ^{-1}K^⊥` hat `q` Elemente; Lemma 5. (2) Die Differenz der zwei Punkte liegt in `μK^⊥ ∖ 0 ⊆ F_qK^⊥ = Q`, also auf einer Geraden `F_q(1,d)`; die Punkte liegen in einer Nebenklasse dieser Geraden mit zwei Punkten, das ist die Gerade selbst. Umgekehrt liegt `a_d ∈ Q = F_qK^⊥` in einem `μK^⊥`, dessen zweiter Punkt der Partner ist. `F_q(1,d) ∩ μK^⊥ = μV_d`. ∎

**Korollar 5b.** Für `s = 2` gibt es kein reines Phantom, sobald `D_K` eine Richtung vom Gewicht 1 hat. (Unabhängig von Ball; im ebenen Modell deckt sich das mit `2|D_K| ≤ q + 1`.)

**Korollar 5c.** Für `s = 3` und gestreutes `K` (alle Gewichte 1) ist `W ∩ Q = −(W ∩ Q)`. Für `K = Graph(x³)` (`|D_K| = (q−1)/2`) ist dann `W = −W`, und die Frage lautet: Gibt es `(q+1)/2` Punkte `P` in `PG(2h−1, 3)`, davon je einer auf jeder `F_q`-Geraden von `Q` und einer außerhalb, sodass jede Verbindungsgerade zweier Punkte von `P` die Hyperfläche `Q = {N(x₁) = N(x₂)}` nur in diesen trifft? Für `h = 2` ist `Q` die hyperbolische Quadrik `Q⁺(3,3)`, und die Lösungen sind genau „Kegelschnitt `z^⊥ ∩ Q` und Pol `z`“ für die 24 Punkte `z ∉ Q` (E3: 24 Lösungen, alle von dieser Form). Für `h = 3` (kubische Hyperfläche in `PG(5,3)`) müsste jede Verbindungsgerade zweier Punkte auf `Q` dort Tangente sein; laut E4 gibt es das nicht.

## 6. Korang 3 mit großem Sekantenbüschel

Für `k ∈ K` sei `π_k: F_q³ → F_q³/⟨k⟩ ≅ AG(2,q)`. Die Geraden von `AG(2,q)` sind die Bilder der Ebenen, die die Richtung `k` enthalten; ihre Richtungen entsprechen den Geraden von `PG(2,q)` durch `k`. `D_k` sei die Menge der `m_k` Richtungen, die zu Sekanten durch `k` gehören.

**Lemma 6 (Projektion).** Für jede W-Schicht `W` und jedes `k ∈ K` ist `π_k` auf `W` injektiv, `π_k(W)` trifft jede Gerade mit Richtung in `D_k`, und `B_k = π_k(W) ∪ (ℓ_∞ ∖ D_k)` ist eine blockierende Menge von `PG(2,q)` mit `2q + 1 + δ′ − m_k` Punkten.

*Beweis.* Injektiv nach (G). Eine Gerade mit Richtung in `D_k` ist das Bild einer Nebenklasse von `L̃`, `L ∋ k` Sekante; (B). Jede andere Gerade enthält einen Punkt von `ℓ_∞ ∖ D_k`, der wegen `m_k ≤ q − 1` existiert. ∎

Eine Spalte heiße **reich**, wenn `2m_k ≥ q + 2δ′`; dann ist `|B_k| < 3(q+1)/2`.

**Satz 6 (`q = p` prim).** Hat `K` zwei reiche Spalten, so enthält jede W-Schicht mit Überschuss `δ′` mindestens `p − δ′` Punkte auf einer Geraden mit Richtung in `Z(K)`. Insbesondere `τ_W ≤ 2δ′` und `M(T) ≤ τ(T) ≤ 2c_T`.

*Beweis.* Blokhuis (1994): Eine blockierende Menge von `PG(2,p)` mit weniger als `3(p+1)/2` Punkten enthält eine Gerade. Für reiches `k` enthält `B_k` also eine Gerade `λ`. Wegen `D_k ≠ ∅` ist `λ ≠ ℓ_∞`; die `p` affinen Punkte von `λ` liegen in `π_k(W)`, ihr Fernpunkt in `ℓ_∞ ∖ D_k`. Zurückgezogen: `W_k = W ∩ π_k⁻¹(λ)` hat `p` Punkte in einer affinen Ebene `Π_k`, deren Ferngerade `t_k` eine Tangente an `K` in `k` ist (`t_k ∩ K = {k}`). Für zwei reiche Spalten `k₁ ≠ k₂` ist `t₁ ≠ t₂` (sonst `k₂ ∈ t₁`), also `Π₁ ≠ Π₂`, und `|W₁ ∩ W₂| ≥ 2p − (p + δ′) = p − δ′ ≥ 2`. Diese Punkte liegen auf der Geraden `g = Π₁ ∩ Π₂` mit Richtung `z₀ = t₁ ∩ t₂ ∉ K`. Läge `z₀` auf einer Sekante `L`, so lägen `p − δ′` Punkte in einer Faser von `φ_L`, Überschuss `≥ p − δ′ − 1 > δ′` (aus `2(p−1) ≥ 2m_k ≥ p + 2δ′` folgt `p ≥ 2δ′ + 2`). Also `z₀ ∈ Z(K)`, die `p − δ′` Punkte sind konfliktfrei, und `τ_W ≤ (p + δ′) − (p − δ′)`. ∎

*Zusatz (eine reiche Spalte).* Dann liegt `W_k` (`p` Punkte) in `Π_k`, und jede Sekantenrichtung `u ∈ t_k` trägt höchstens `β = C(δ′+1, 2)` Paare von `W_k`. Enthält `t_k` höchstens einen Punkt von `Z(K)`, so folgt für `p > 2β² + 2β`: `W_k` hat `≥ p − β` kollineare Punkte, `τ_W ≤ δ′ + β`. (Die `p − 1` Sekantenrichtungen tragen zusammen `≤ (p−1)β` Paare; mit `j = p − m_max` für die übrige Richtung ist `j(p − j) ≤ (p−1)β`.) Enthält `t_k` mehrere `Z`-Punkte, bleibt der Fall offen.

**Satz 7 (beliebiges `q`, `δ′ < p`).** Sei `K_r` die Menge der reichen Spalten, `n_r = |K_r|`, und `ρ_* > 0` so, dass für jeden Punkt `u ∉ K` auf einer Sekante mindestens `ρ_*` reiche Spalten auf Sekanten durch `u` liegen. Dann `τ_W ≤ 2n_rδ′/ρ_*`.

*Beweis.* Sei `k` reich und `B′ ⊆ B_k` minimal blockierend. Szőnyi (1997): Eine minimale blockierende Menge von `PG(2,q)`, `q = p^h`, mit weniger als `3(q+1)/2` Punkten trifft jede Gerade in `1 mod p` Punkten. Für `d ∈ D_k` liegen die Punkte von `B′` auf den `q` affinen Geraden durch `d` alle in `π_k(W)`, je `≡ 1 mod p`; ihre Zahl ist `≤ q + δ′ < q + p`, also genau `q`, je einer pro Gerade. Also gibt es `W_k ⊆ W` mit `|W_k| = q`, ohne Paar mit Richtung auf einer Sekante durch `k`; `E_k = W ∖ W_k` hat `δ′` Punkte. Ein Konfliktpaar `{w, w′}` mit Richtung `u` trifft `E_k` für jede reiche Spalte `k` auf einer Sekante durch `u`; das sind `≥ ρ_*` verschiedene Spalten. Einer der Endpunkte liegt also in `≥ ρ_*/2` der Mengen `E_k`. Die Menge `S` dieser „schweren“ Punkte überdeckt alle Konfliktpaare, und `|S|·ρ_*/2 ≤ Σ_k |E_k| = n_rδ′`. ∎

**Korollar 7a (Kegelschnittspalten).** Für `K ⊆` Kegelschnitt, `q` ungerade, ist `m_k = q − 1`, `n_r = q` und `ρ_* ≥ q − 3`. Für `δ′ < p` und `q > 6δ′ + 3` ist `τ_W ≤ ⌊2qδ′/(q−3)⌋ = 2δ′`. Also gilt `(St_{1/q})` auf diesen Lifts für `q > 18(C−2) + 3` und `p > 3(C−2)`; Opus' Korollar D braucht `q ≥ 18(C−2)(3C−5)`, gilt dafür in jeder Charakteristik.

**Was (H1) danach noch enthält.** (a) `δ′ ≥ p` oder kleine Teilkörper: dort versagt „`1 mod p` ⇒ Überschuss 0“, und dort liegen die `F_s`-linearen Spaltenmengen. (b) Spaltenmengen mit höchstens einer reichen Spalte, also `m_k < q/2 + δ′` für fast alle `k`: jede Spalte liegt auf vielen 3-Sekanten. Beispiele: zwei Geraden (`m_k ≈ q/2`), die `p` Punkte einer anomalen elliptischen Kurve (`m_k = (p+1)/2`, jede Sekante ist 3-Sekante oder Tangente). In beiden Beispielen schließt das Paarbudget (Opus, Lemma B) eine W-Schicht mit beschränktem `δ′` aus, weil fast alle Punkte auf `Ω(q)` Sekanten liegen; allgemein ist das nicht gezeigt. (c) Im ebenen Modell für Primzahlen `q` und `δ′ ≥ 2`: Spaltenmengen mit `2|D_K| < q + 2δ′`, darunter der Graph von `x^{(q+1)/2}` (`|D_K| = (q+3)/2`). Dort hat `W ∪ (ℓ_∞ ∖ D_K)` mindestens `3(q+1)/2` Punkte, und Blokhuis' Satz greift nicht.

## 7. High-risk-Route: Phantome von MRD-Codes

**Aufbau.** `q = s^h`, `s ≥ 3`, `h ≥ 2`. Spalten `k_a = (1, a) ∈ F_q^{h+1}`, `a ∈ F_s^h`: `q` Spalten, paarweise unabhängig, erzeugend. `U_{aa′} ∩ {x₀ = 0} = ⟨(0, a − a′)⟩`, und jede Nebenklasse von `U_{aa′}` schneidet die Hyperebene `x₀ = 0 ≅ F_q^h` in genau einer Geraden der Richtung `a − a′`. Für `W ⊆ F_q^h` heißt (B): `W` trifft jede Gerade mit `F_s`-rationaler Richtung, `D = PG(h−1, s)`, `|D| = (q−1)/(s−1)`; (G) gilt von selbst; Konflikt heißt `F_s`-rationale Richtung.

**`(Ph_{s,h})`:** Gibt es `W ⊆ F_q^h ∖ 0`, `|W| = q^{h−1} + 1`, sodass jede Gerade durch 0 mit Richtung in `D` genau zwei Punkte von `W` trägt und jede andere Gerade mit Richtung in `D` genau einen?

**Satz 9.** Aus `(Ph_{s,h})` folgt eine geradeneinfache blockierende Schicht `T ⊆ [q]^q` mit `c_T = q^{q−h−1}` (im Fenster für `h + 2 ≤ q`) und `M(T) ≥ (q−1)/(s−1)·c_T`. Für `s ≤ 7` verletzt das `(St_{1/q})` für jedes `C ≥ 3`; für festes `s` und alle `h ≥ h₀` wäre `(St_{1/q})` für `C ≥ 2 + s/7` an unendlich vielen `q` falsch.

*Beweis.* Wie Satz 2: die `|D|` Geraden durch 0 tragen paarweise disjunkte Konfliktpaare, und disjunkte W-Paare heben sich zu disjunkten Fasermatchings (Satz L (b)). `(q−1)/(s−1) ≥ q/7` für `s ≤ 7`, `q ≥ 7`. ∎

**Matrixform.** `F_q^h = F_q ⊗ F_s^h ≅ M_h(F_s)`. `Q = F_q·(F_s^h ∖ 0)` sind die Matrizen vom Rang 1, die Geraden `g_d = F_q d` die Matrizen mit Zeilenraum `⟨d⟩`. Mengen ohne Rang-1-Differenz sind Rangabstand-2-Codes, höchstens `s^{h(h−1)} = q^{h−1}` Elemente (Singleton), mit Gleichheit für MRD-Codes; diese sind die Schichten mit Überschuss 0. `(Ph_{s,h})` fragt nach einer Menge `W`, für die `1_W − δ_0` ein „signierter MRD-Code“ ist.

**Was erzwungen ist.**
1. *Spektrum.* `𝒮 = {ν : ν₁, …, ν_h` `F_s`-abhängig`}` sind die singulären Matrizen. `f̂ = 0` auf allen singulären `ν ≠ 0`, `f = 1_W − δ_0`.
2. *Spaltenfamilie* (Lemma 5 mit `H = y·F_s^h`, `H^⊥ = (yF_s)^{⊥h} ⊆ 𝒮`): Jede Nebenklasse jedes `yF_s^h` trägt einen Punkt, `yF_s^h` selbst zwei. Wie in Korollar 5a ist das Paar in `yF_s^h` ein Partnerpaar in `g_d ∩ yF_s^h = yF_s d`. Also `W ∩ Q = {t_d y_d d, t′_d y_d d : d ∈ D}` mit `t_d ≠ t′_d ∈ F_s^*` und einer Bijektion `d ↦ y_dF_s^*` von `PG(h−1,s)` auf `F_q^*/F_s^*`. **`s = 2` ist unmöglich**; für `s = 3` ist `W ∩ Q = −(W ∩ Q)`.
3. *Weitere Untergruppen.* Jeder `F_s`-Raum `V` aus singulären Matrizen gibt eine Bedingung für `H = V^⊥`. Für `h = 3` gehören dazu die symmetrischen Matrizen (`V` = alternierende Matrizen): Jede Nebenklasse von `A·Sym_3·B` trägt `q` Punkte, die durch 0 `q + 1`.
4. *Schnitte.* Für jede `F_s`-rationale Ebene `Π` durch 0 ist `W ∩ Π` ein ebenes reines Phantom zu den `s + 1` Richtungen der Geraden, und jede andere Parallele trägt `q` Punkte ohne diese Richtungen.
5. *Rangverteilung.* Mit `v_k` = Zahl der Matrizen vom Rang `k` und dem Eigenwert `P_k(h) = (−1)^k s^{C(k,2)} [h, k]_s` des Bilinearformen-Schemas ist die Zahl `N_k` der Punkte von `W` vom Rang `k` erzwungen:

`N_k = (v_k − (q+1)·P_k(h))/q,  k ≥ 1.`

Denn `Σ_{Rang x = k} f(x) = |G|⁻¹(f̂(0)v_k + P_k(h)·Σ_{ν regulär} f̂(ν))` und `Σ_{ν regulär} f̂(ν) = |G|f(0) − f̂(0)`. Es ist `N_1 = 2|D|`, `N_2 = [h,2]_s(q − 1 − 2s)`, und alle `N_k` sind nichtnegative ganze Zahlen (`h = 2`: `s² − 2s − 1`, wie in Satz 3; `(s,h) = (3,3)`: `26, 260, 444`). Dieselbe Rechnung um einen Punkt `c ∈ W` gibt für `f` die Abstandsverteilung eines MRD-Codes, `(v_k + (q−1)P_k(h))/q`. **Die Delsarte-Bedingungen schließen `(Ph_{s,h})` also nicht aus.**

**Stand.** `h = 2`: Baer-Familie, Lösung für jedes `s ≥ 3`. Die dortige Bauart (Rest von `W` in einer transversalen Hyperebene) überträgt sich nicht auf `h ≥ 3`: Die Projektionen von `W ∩ Q` längs `g_{d′}` liegen auf Geraden, die von `d′` abhängen. `(s,h) = (3,3)` (`|W| = 730` in `F_3^9`): Mit der zyklischen Symmetrie `c_i ↦ b^{s^i − m}c_i` der Ordnung 13, für alle 12 zulässigen `m`, mit und ohne `−1`, hat das Modell keine Lösung; ebenso mit der Frobenius-Symmetrie `c ↦ (c_0³, c_1³, c_2³)`, mit und ohne `−1` (E5). Für `h = 2` liefern beide Ansätze Lösungen. Das volle Modell (19 682 Variablen) blieb in 1500 s offen, der Ansatz `W = −W` allein in 540 s. `(s,h) = (4,3)`: offen (§9). Eine Lösung bei `(3,3)` hätte also weder eine der zyklischen Symmetrien noch die Frobenius-Symmetrie.

## 8. Korang 4, Normkurve, `δ = 1` (zu H2)

**Lemma 8.** Sei `W ⊆ F_q^4` ein reines Phantom mit Überschuss 1 zu den Spalten `v_t = (1, t, t², t³)`. Dann `M_W ≥ ⌊q/2⌋`, also `M(T) ≥ ⌊q/2⌋·c_T` mit `c_T = Q/q²`: Jedes solche Phantom verletzt `(St_{1/q})` für jedes `C ≥ 3`.

*Beweis.* `p₀ = 0` nach Satz 1. Je vier Spalten sind unabhängig, also `U_{st} ∩ U_{uv} = 0` für disjunkte Paare und `U_{st} ∩ U_{su} = ⟨v_s⟩`. Sei `I₁` die Menge der Spalten vom Typ (i) (`W ∩ ⟨v_s⟩ = {w_s}`), `n₁ = |I₁|`. Für `s, t ∉ I₁` ist `E_{st}` disjunkt zu jedem anderen Konfliktpaar: das gibt `C(q − n₁, 2)` disjunkte Kanten. Für `s ∈ I₁`, `t ∉ I₁` ist `E_{st} = {w_s, x_{st}}` mit paarweise verschiedenen `x_{st}`; das gibt `n₁` weitere disjunkte Kanten, falls `n₁ < q`. Für `n₁ = q` bilden die `w_s` eine Clique. Minimum über `n₁`: `⌊q/2⌋`. ∎

Bei `δ = 1` ist `(St_{1/q})` auf Normkurven-Lifts vom Korang 4 also gleichwertig zu „kein reines 1-Phantom“, der ersten Stufe von (F₄) (Nr. 392). Rechnung (E6): keines für `q = 5` und `q = 7`.

## 9. Rechnungen

Hardware: 4 vCPU, Python 3.13.18, OR-Tools 9.15 (CP-SAT, 4 Worker, fester Seed). Kein `ca3_search`-Lauf, `moves/sec` entfällt. `run_all.sh` rechnet E1–E7 nach (etwa 1 min).

| Lauf | Inhalt | Ergebnis | Belegart |
|---|---|---|---|
| E1 | `familie.py baer`: Korollar 4 im Raummodell, `r = 3, 4, 5, 7, 8, 9, 11, 13` | (B) für alle Spaltenpaare, `D_K = H`, `r + 1` disjunkte Konfliktkanten | Rechnung, exakt (ohne Löser) |
| E2 | `familie.py tabelle`: alle Untergruppen `H`, `\|R(H)\|`, Bau und Prüfung | Tabelle §4 | Rechnung, exakt (ohne Löser) |
| E3 | `phantom.py alle9`; `bmax` für `q = 7, 8, 9, 11, 13` über alle `D ⊇ {0, 1, ∞}` | 24 Lösungen, alle „Kegelschnitt + Pol“; größtes `b`: `4, 3, 5, 4, 4` | Aufzählung bzw. UNSAT laut CP-SAT; Zeugen geprüft |
| E4 | `phantom.py linear 27 3`, `27 spur` | kein reines Phantom (`\|D_K\| = 13`, `10`) | laut CP-SAT (UNSAT) |
| E5 | `mrd.py voll 3 2`, `4 2`; `mrd.py sym 3 3` und `mrd.py frob 3 3`, je mit und ohne `−1` | `h = 2`: gefunden und voll geprüft; `h = 3`: 26 Ansätze unlösbar | Zeuge geprüft bzw. laut CP-SAT (UNSAT) |
| E6 | `korang4.py 5` | kein reines Phantom | laut CP-SAT (UNSAT) |
| E7 | `prim.py 7 1 kegel` | W-Schicht existiert; keine ohne 6 kollineare Punkte | laut CP-SAT |

Längere Läufe (nicht in `run_all.sh`):

| Aufruf | Ergebnis |
|---|---|
| `phantom.py linear 81 3 600` | kein reines Phantom (`\|D_K\| = 40`), UNSAT nach 257 s |
| `phantom.py linear 64 4 300`, `phantom.py linear 81 spur 300` | offen (Zeitlimit) |
| `phantom.py zaehle16` | 7380 reine Phantome zur Baer-Teilgeraden bei `q = 16` (108 s); sechs Bahnen der Längen 180, 900, 900, 1800, 1800, 1800 unter der Gruppe der Ordnung 3600 (Bahnrechnung nicht im Repo) |
| `phantom.py bmax 16 4`, `bmax 13 6` | `q = 16`, `b = 4`: 14/14 lösbar; `q = 13`, `b = 6`: 120 von 165 Mengen geprüft, alle unlösbar |
| `mrd.py voll 3 3 1500` | offen (UNKNOWN, 1,7·10⁶ Konflikte) |
| `mrd.py sym 4 3 0 60` | offen: die ersten 5 von 18 Exponenten (`m = 1, 4, 10, 13, 16`) je 60 s ohne Entscheidung, dann abgebrochen |
| `(Ph_{3,3})` mit `W = −W` allein (9841 Bahnen; Skript nicht im Repo) | offen (540 s) |
| `korang4.py 7 600` | kein reines Phantom, UNSAT nach 228 s |

## 10. Was sich ergibt

1. **Für Korollar 1b.** Jeder Beweis von `(St_{1/q})` braucht `q₀(C) > (7(C−2)/2)²` und muss auf Baer-Lifts `M/c_T = √q + 1` zulassen, und zwar für alle Quadrate. Eine Schranke `M(T) ≤ K₀·c_T` mit absolutem `K₀` ist endgültig falsch. Offen bleibt, ob `√q` die richtige Größenordnung ist: In den Familien dieses Berichts ist `M/c_T ≤ √q + 1`.
2. **Überschuss 1 ist eine Phantomfrage.** In jedem Korang gilt bei Überschuss 1: nah (`τ_W ≤ 1`) oder reines Phantom. Im ebenen Modell ist `M_W = |D_K|`, auf der Normkurve im Korang 4 `M_W ≥ ⌊q/2⌋`. `(St_{1/q})` verlangt dort Nichtexistenz bzw. wenige Richtungen. Das ist dieselbe Art Aussage wie (F_q) im kleinen Überschuss, nur in niedrigem Korang, und dort gibt es Phantome (Baer).
3. **Wo `(St_{1/q})` gilt** (Korang 3): bei Primzahlen `q` mit zwei reichen Spalten (`M ≤ 2c_T`); bei `δ′ < p` mit vielen reichen Spalten (Satz 7); im ebenen Modell bei `δ′ = 1` für alle `q` ohne Teilkörper `F_s`, `3 ≤ s ≤ √q`, und für Baer ab `r > 7(C−2)`.
4. **Wo es kippen kann.** An festen kleinen Teilkörpern: `F_s`-lineare Spalten im Korang 3 (Rang `h ≥ 3`) und die Teilgeometrie `F_s^h` im Korang `h + 1`. Dort haben die Spalten `Θ(q)` Sekantenrichtungen bei nur `q` Punkten, und ein einziges reines Phantom je `q` widerlegt `(St_{1/q})`. Die geprüften Fälle (`q = 27`; `q = 81`, `x³`; Symmetrieansätze in `M_3(F_3)`) haben keines. Zählbedingungen (Delsarte, Rangverteilung) verbieten es nicht.
5. **Nächste Schritte, nach Ertrag geordnet.**
   - `(Ph_{3,3})` entscheiden: SAT mit DRAT auf dem vollen Modell, mit den Zusatzgleichungen aus §7 (3), (4) und Symmetriebrechung über `GL_3(3) × GL_3(3)`. Ein Zeuge wäre ein Gegenbeispiel bei `q = 27`, `C = 3`, im Korang 4 mit `c_T = Q/q²`; die Bauart für alle `h` wäre dann zu suchen. UNSAT stützt die Vermutung „keine Phantome für `h ≥ 3`“.
   - Beweisziel: „Ist `K` `F_s`-linear vom Rang `h ≥ 3`, so gibt es kein reines Phantom“. Ansatz: Korollar 5a liefert `q`-fach überbestimmte Transversalbedingungen (`g_d`, `μK`, `μK^⊥`); für `s = 3` die Tangentenbedingung aus Korollar 5c.
   - (H1), Rest (b): Spaltenmengen ohne reiche Spalten über das Paarbudget ausschließen (zu zeigen: `s(u) ≥ εq` für fast alle `u`, wenn alle `m_k ≤ q/2 + δ′`).
   - `δ′ ≥ 2`: Das Korrekturpolynom `G(T; ν)` (Grad `δ′`, auf den Sekantennormalen gleich `∏(T − ν(e))`) ersetzt den Summenpunkt; zu klären ist, wann es über allen Sekanten in Linearfaktoren eines festen Multisets zerfällt.
6. **(H3)** ist nicht berührt. Lemma 5 gilt für jede abelsche Gruppenstruktur auf `[q]^q`, liefert bei großem `c_T` aber nur `|T̂(χ)| ≤ c_T` auf Charakteren vom Gewicht `≤ q − 2`.

## 11. Literatur (zitiert, nicht nachgerechnet)

- S. Ball, The number of directions determined by a function over a finite field, J. Combin. Theory Ser. A 104 (2003).
- A. Blokhuis, On the size of a blocking set in PG(2,p), Combinatorica 14 (1994).
- T. Szőnyi, Blocking sets in Desarguesian affine and projective planes, Finite Fields Appl. 3 (1997).
- A. Blokhuis, R. Pellikaan, T. Szőnyi, Blocking sets of almost Rédei type, J. Combin. Theory Ser. A 78 (1997) (nur als Einordnung genannt).
- Singleton-Schranke und Eigenwerte des Bilinearformen-Schemas: Delsarte 1978.

## 12. Reproduktion

```bash
pip install ortools          # 9.15
bash scripts/fernziel/lemma_z_gross_phantome/run_all.sh
```

| Datei | Inhalt |
|---|---|
| `ff.py` | `GF(q)` (Tabellen), Steigung, Geradenindex, Richtungen |
| `familie.py` | Satz 3, Korollar 4: Bau und Prüfung, Raummodell, `R(H)` (nur Standardbibliothek) |
| `phantom.py` | ebenes Modell: reine 1-Phantome mit CP-SAT (Aufzählung `q = 9`, größtes `b`, lineare Spalten) |
| `mrd.py` | `(Ph_{s,h})`: Symmetrieansatz und volles Modell, Vollprüfung jedes Zeugen |
| `korang4.py` | Korang 4, Normkurve, `δ = 1` |
| `prim.py` | Satz 6 an einer Instanz (Raummodell) |
| `run_all.sh`, `output.txt`, `SHA256SUMS` | Reproduktion, Sollausgabe, Prüfsummen |

## HANDOVER

```
branch: claude/peaceful-galileo-3lem23
commit: siehe Branch (ein Commit auf main @ 938767e)
target: Lemma Z, Korollar 1b, (St_{1/q}) fuer q-2 <= c_T <= 3(C-2)Q/q
live_record: unveraendert (kein Suchlauf auf CA-Zellen)
RUN_LOG (letzte 3, unveraendert): siehe docs/RUN_LOG.md
gate_status: verifiers SHA256 3/3 ok, git diff main -- verifiers/ leer
files: 1 Dokument + 9 Dateien unter scripts/fernziel/lemma_z_gross_phantome/ neu / 0 geaendert / geschuetzte Pfade: leer
budget: Rechenzeit Erstlauf ca. 2,5 h (4 vCPU, meist CP-SAT), Repro run_all.sh ca. 1 min
deviations: kein Beweis und kein Gegenbeispiel fuer allgemeines T; RUN_LOG, STATUS, THEOREMS,
  ANSAETZE nicht angefasst (Auftrag: Bericht); GEGENLESE_LEMMA_Z_GROSS_HELIUM.md lag nicht vor;
  OR-Tools als Abhaengigkeit (Opus-Skripte: nur Standardbibliothek)
unverified: Ball 2003, Blokhuis 1994, Szonyi 1997 zitiert; Saetze 1-3, 6, 7, 9, Lemmata 5, 6, 8,
  Korollare: Handbeweis ohne Fremdgegenlese; UNSAT-Aussagen ohne DRAT
result: M(T) = (sqrt(q)+1) c_T fuer alle Quadrate q >= 9 (explizit); q0(C) > (7(C-2)/2)^2;
  delta' = 1: nah oder reines Phantom, eben M_W in {1, |D_K|}; q prim + zwei reiche Spalten:
  M <= 2 c_T; Gegenbeispiel-Kandidat (Ph_{s,h}) offen ab h = 3
repro: bash scripts/fernziel/lemma_z_gross_phantome/run_all.sh
decision_question:
  A) Korollar 4 als Nr. aufnehmen (Baer-Familie fuer alle r; ersetzt die Zeugen q = 9, 16, 25)
  B) (Ph_{3,3}) mit SAT/DRAT entscheiden (Gegenbeispiel-Kandidat bei q = 27)
  C) Gegenlese der Saetze 6, 7 (blockierende Mengen) durch eine andere Modellfamilie
```
