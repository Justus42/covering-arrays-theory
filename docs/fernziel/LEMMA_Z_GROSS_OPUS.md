Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z: (St_{1/q}) bei großem Überschuss

26.12.2026 · Claude Code (Anthropic) · Lesestand `main @ 2d01006` (nach #778) · Auftrag: Route Korollar 1b, der große Überschuss `q − 2 ≤ c_T ≤ 3(C−2)Q/q` von `(St_{1/q})`. Bezug: [THEOREMS](../THEOREMS.md) Nr. 371, 386, 387, 390, 393, 394, 396, 404, 406; [LEMMA_Z_ST1Q_KLEIN_OPUS.md](LEMMA_Z_ST1Q_KLEIN_OPUS.md) (kleiner Überschuss), [LEMMA_Z_ST_OPUS.md](LEMMA_Z_ST_OPUS.md) (Satz F, gebrochene Kompression falsch). Rechnungen: [`scripts/fernziel/lemma_z_gross/`](../../scripts/fernziel/lemma_z_gross/).

## 0. Ergebnis und Urteil

**Kurz.** Kein Beweis von `(St_{1/q})` im großen Überschuss, kein Gegenbeispiel für große `q`. Gezeigt ist `(St_{1/q})` auf drei Klassen: (1) Korang-3-Lifts, deren Spalten einen Bogen bilden (Korollar D, `M(T) ≤ (2δ′+2)(1+o(1))·c_T`, ab `q ≥ 18(C−2)(3C−5)`); (2) Korang-3-Lifts, deren Ausnahmerichtungen `Z(K)` auf einer Geraden liegen, mit `o(q)` Sekantenpunkten darauf (Satz E, Baer-Fall `M(T) = O(√q·δ′)·c_T`); (3) Zwei-Blatt-Schichten mit `c_T < pq` (Satz G, Kneser, dort ist `T` nah und `M ≤ c_T`). **Neu und gegen die Erwartung:** Für `q = 9, 16, 25` gibt es geradeneinfache blockierende Schichten im Fenster mit `M(T) ≥ (√q + 1)·c_T` (Baer-Spalten, `c_T = Q/q`). Damit ist `(St_{1/q})` an diesen `q` für **jedes** `C ≥ 3` falsch, also `q₀(C) ≥ 26`, und die bisherige Datenlage `M/c_T ≤ 2,6` (`q = 4, 5`), `1,32` (`q = 7`) ist überholt. Satz E zeigt für dieselbe Familie `M/c_T = O(√q)`, die Familie widerlegt `(St_{1/q})` also nicht; sie widerlegt nur jede Schranke `M = O(c_T)`, die schon ab `q ≤ 25` gelten soll.

**Wo es hängt (§6).** (H1) Korang 3 mit allgemeiner Spaltenmenge: Es fehlt eine Schranke für die Konfliktpaare, wenn `s_* = O(1)` und `Z(K)` weder Bogen noch auf einer Geraden ist; schon für Frobenius-Graphen `x ↦ x^p` über `F_{p^h}`, `p` fest, gibt Satz E nur `O(q/(p−1))`. (H2) Korang 4 (Normkurve): jeder Nichtkurvenpunkt liegt auf höchstens einer Sehne, das Paarbudget verstärkt nicht. (H3) Allgemeines `T` ohne Liftstruktur: die gebrochene Relaxation ist falsch (LEMMA_Z_ST Satz F), Satz G braucht zwei Blätter eines linearen Codes.

| Aussage | Belegart | Geltungsbereich |
|---|---|---|
| Satz A: Korang-3-Lift `T = Λ⁻¹(W)` ist geradeneinfach blockierend ⟺ `W` ist W-Schicht; `c_T = δ′q^{q−3}`; `q^{q−3}M_W ≤ M(T) ≤ τ(T) ≤ q^{q−3}τ_W` | Handbeweis; Rechnung: Lift ausgeschrieben in `[5]^5`, 6 Fälle | alle `q`, Spalten paarweise unabhängig, spannend |
| Lemma B (Paarbudget): `s_*·N ≤ Σ_L P_L ≤ \|Sec\|·C(δ′+1,2)` | Handbeweis; Gleichheit `Σ P_L = Σ s(u)` in allen 16 Suchzeilen von E2 | alle `K` |
| Satz C: `Z(K)` Bogen ⇒ `τ_W ≤ 2N/n + 2N/(n−1−2N/n)` | Handbeweis; `τ_W ≤ τ̄` in allen Kegelzeilen E2 | `K` mit `Z(K)` ohne drei kollineare Punkte |
| Korollar D: Spalten bilden einen Bogen ⇒ `(St_{1/q})` auf dem Lift, `M(T)/c_T ≤ τ̄/δ′ → 2δ′+2` | Handbeweis + Segre (zitiert, nicht nachgerechnet) + exakte Schwellentabelle | `q ≥ 18(C−2)(3C−5)`; exakt `q₀ = 62, 212, 462, 798` für `C = 3…6` (Primpotenzen ≤ 3000) |
| Satz E (Fernlinie): `Z(K) ⊆ ℓ`, `ℓ ∩ K = ∅` ⇒ `τ_W < 2N_×/n + \|D_ℓ\|·C(δ′+1,2)` | Handbeweis | `N_× = \|Sec\|C(δ′+1,2)/σ < n²/4` |
| Korollar E1 (Baer): `M(T)/c_T ≤ (√q+3+2/√q)(δ′+1)/2`; `(St_{1/q})` auf Baer-Lifts | Handbeweis + exakte Tabelle | `q = r²`; ab `q ≥ 289` (`C = 3`), `2809` (`C = 4`) |
| Zeugen: `M_W = τ_W = √q+1` bei `δ′ = 1` ⇒ `M(T) ≥ (√q+1)c_T`, `(St_{1/q})` verletzt | Rechnung (Raummodell exakt, Dateien in `zeugen/`) + Satz A | `q = 9, 16, 25`, jedes `C ≥ 3` |
| Satz G (Zwei-Blatt): `T ⊆ C ∪ (C+y₀)`, `c_T < min(pq, \|Y₀\| − q)` ⇒ `T` nah, `M(T) ≤ c_T` | Handbeweis (Kneser); Rechnung `q = 5` (alle 2-Flächen), `q = 7`; nur triviale Nahfälle getroffen | `C` lineares `[q, q−2, 3]`, `q = p^h`; ohne „geradeneinfach“ |
| `Z(K) = ∅` ⇒ Konfliktgraph vollständig; jede W-Schicht mit `δ′ ≤ 3(C−2)` und `⌊(q+δ′)/2⌋ ≥ qδ′/(7(C−2))` widerlegt `(St_{1/q})` | Handbeweis (eine Zeile) | Kriterium |
| `zwei_linien`, `q = 9` (`Z = ∅`): kleinste gefundene Schicht `δ′ = 8`, keine mit `δ′ ≤ 7` | Heuristische Suche, erfolglos unter `δ′ = 8` | ein Fall |
| Frobenius-Graph `q = 27` (`\|D_K\| = 13`): nur `M_W = 1` gefunden bei `δ′ = 1` | Heuristische Suche | ein Fall |
| `(St_{1/q})` für allgemeines `T` im großen Überschuss | **offen** | — |

## 1. Notation

`Q = q^{q−2}`, `T ⊆ [q]^q` blockiert jede 2-Fläche `F_I(x)`, `|I| = 2`; `c_T = |T| − Q`; geradeneinfach heißt Mindestabstand 2. Konfliktgraph: Paare im Abstand 2; `M(T)` größtes Matching, `τ(T)` kleinste Knotenüberdeckung, `M ≤ τ ≤ 2M`. Ziel `(St_{1/q})` (Nr. 393, Korollar 1b): `M(T) < q·c_T/(7(C−2))` für jede geradeneinfache blockierende Schicht mit `1 ≤ c_T ≤ 3(C−2)Q/q`, `q ≥ q₀(C)`. Am oberen Fensterrand verlangt das `M < 3Q/7`, die triviale Schranke ist `(Q + c)/2`.

**Korang-3-Lift.** `K = {k_1, …, k_q}` paarweise verschiedene Punkte von `PG(2,q)`, die die Ebene aufspannen; `Λ: F_q^q → F_q^3`, `x ↦ Σ x_i k_i`; `T = Λ⁻¹(W)` für `W ⊆ F_q^3`, `|W| = n = q + δ′`. `Sec(K)` = Geraden mit `≥ 2` Punkten von `K`; für `L ∈ Sec` sei `φ_L(y) = n_L·y` (`n_L` Normalenvektor). `s(u)` = Zahl der Sekanten durch den Punkt `u`; `Z(K)` = Punkte außerhalb `K` mit `s = 0`; `s_* = min{s(u) : u ∉ K ∪ Z}`. **W-Schicht:** (B) `φ_L(W) = F_q` für jede Sekante, (G) keine Differenz zweier Punkte von `W` liegt in einer `K`-Richtung. Für `w ≠ w′` heißt die Richtung `⟨w′ − w⟩` **Konfliktrichtung**, wenn sie nicht in `K ∪ Z` liegt (dann liegt sie auf einer Sekante). `M_W, τ_W` beziehen sich auf den Graphen dieser Paare.

## 2. Korang-3-Lifts (Satz A)

**Satz A.** Sei `T = Λ⁻¹(W)`.
1. `T` blockiert jede 2-Fläche ⟺ (B).
2. `T` ist geradeneinfach ⟺ (G).
3. `|T| = n q^{q−3}`, `c_T = δ′ q^{q−3}`. Fenster: `c_T ≥ q − 2` für `δ′ ≥ 1`, `c_T ≤ 3(C−2)Q/q` ⟺ `δ′ ≤ 3(C−2)`.
4. Unter (G): `q^{q−3}·M_W ≤ M(T) ≤ τ(T) ≤ q^{q−3}·τ_W`.

*Beweis.* (1) Für `I = {i, j}` bildet `Λ` die Fläche `F_I(x)` bijektiv auf die affine Ebene `Λx + ⟨k_i, k_j⟩ = φ_L⁻¹(φ_L(Λx))` ab, `L = k_i k_j`. `T ∩ F_I(x) ≠ ∅` ⟺ `φ_L(Λx) ∈ φ_L(W)`. Da `Λ` surjektiv ist, durchläuft `φ_L(Λx)` ganz `F_q`, und jede Sekante ist eine Gerade `k_i k_j`. (2) `x′ = x + a e_i` ⟺ `Λx′ − Λx = a k_i`; umgekehrt liefert jede Differenz `a k_i` in `W` ein solches Paar. (3) Fasern von `Λ` haben `q^{q−3}` Punkte. (4) Abstand 2: `x′ − x = a e_i + b e_j`, `a, b ≠ 0`, also `w′ − w = a k_i + b k_j ≠ 0` mit Richtung auf der Sekante `k_i k_j`, nicht in `K` nach (G), nicht in `Z`: ein Konfliktpaar. Also überdeckt `Λ⁻¹(Überdeckung von W)` alle Kanten von `T`. Umgekehrt hat jedes Konfliktpaar eine Richtung `u = a k_i + b k_j` auf einer Sekante, `a, b ≠ 0` weil `u ∉ {k_i, k_j}`; mit `w′ − w = λu` ist `x ↦ x + λa e_i + λb e_j` eine Bijektion `Λ⁻¹(w) → Λ⁻¹(w′)` aus Abstand-2-Paaren, und disjunkte W-Paare geben disjunkte Fasermatchings. ∎

`M(T)` kann echt über `q^{q−3}M_W` liegen: in `[5]^5` mit Kegelspalten, `δ′ = 2`: `M_W = 3`, `M(T) = 87 > 75` (E4).

## 3. Paarbudget und Bogen-Spalten

### 3.1 Lemma B

Für eine Sekante `L` sei `P_L = Σ_c C(m_c, 2)`, `m_c = |W ∩ φ_L⁻¹(c)|`. **Lemma B.** `P_L ≤ C(δ′+1, 2)`, `Σ_L P_L = Σ_{Paare} s(⟨w′−w⟩)`, also `N ≤ |Sec|·C(δ′+1,2)/s_*` für die Zahl `N` der Konfliktpaare.

*Beweis.* Mit `x_c = m_c − 1 ≥ 0`, `Σ x_c = δ′`: `Σ x_c(x_c+1)/2 ≤ δ′(δ′+1)/2`. Ein Paar liegt genau dann in einer `φ_L`-Faser, wenn seine Richtung auf `L` liegt; `K`-Richtungen kommen nach (G) nicht vor, `Z`-Richtungen zählen 0. ∎

### 3.2 Satz C (Z-Bogen)

**Satz C.** Liegen keine drei Punkte von `Z(K)` auf einer Geraden, so gilt `τ_W ≤ 2N/n + 2N/(n − 1 − 2N/n)`, falls der Nenner positiv ist.

*Beweis.* (i) Eine Menge `S ⊆ W` ohne Konfliktpaar liegt auf einer affinen Geraden: für nicht kollineare `a, b, c ∈ S` wären `b−a, c−a, c−b` drei verschiedene Punkte von `Z` auf der Geraden `⟨b−a, c−a⟩`. (ii) Wähle `x ∈ W` mit kleinstem Konfliktgrad `d₀ ≤ 2N/n`, sei `A` die Menge seiner `n − 1 − d₀` konfliktfreien Nachbarn, zerlegt nach der Richtung `z ∈ Z` von `y − x`. Für `y, y′` aus verschiedenen Klassen `z ≠ z′` liegt `y′ − y` auf der Geraden `zz′`, verschieden von `z, z′`, also nicht in `Z` (Bogen) und nicht in `K` (G): ein Konfliktpaar. Mit größter Klasse `S` gilt `|A|(|A| − |S|)/2 ≤ Σ_{Klassen i<j} S_i S_j ≤ N`. `{x} ∪ S` liegt auf einer Geraden in `Z`-Richtung und ist konfliktfrei, also `τ_W ≤ n − 1 − |S| = d₀ + (|A| − |S|) ≤ 2N/n + 2N/|A|`. ∎

### 3.3 Korollar D (Bogen-Spalten)

**Korollar D.** Bilden die Spalten einen Bogen (je drei Spalten unabhängig), so gilt für `q ≥ 18(C−2)(3C−5)` auf dem Lift `(St_{1/q})`; genauer `M(T)/c_T ≤ τ̄(q, δ′)/δ′` mit `τ̄` aus Satz C, `N = C(q,2)C(δ′+1,2)/s_*`, `s_* = (q−3)/2` (`q` ungerade), `(q−2)/2` (`q` gerade); `τ̄/δ′ → 2(δ′ + 1)`.

*Beweis.* Nach Segre liegt ein `q`-Bogen für ungerades `q > 49` in einem Kegelschnitt `Γ`, für gerades `q` in einem Hyperoval `H` (zitiert, nicht nachgerechnet; für die Normkurve `(1, t, t²)` unnötig). *q ungerade*, `K = Γ ∖ {P}`: äußere Punkte liegen auf `(q−1)/2`, innere auf `(q+1)/2` Sekanten von `Γ`, höchstens eine davon durch `P`, also `s ≥ (q−3)/2`; durch `P` geht keine Sekante von `K`, `Z = {P}`. *q gerade*, `K = H ∖ {P, P′}`: jeder Punkt außerhalb `H` liegt auf `(q+2)/2` Sekanten von `H`, höchstens zwei davon durch `P` oder `P′`, `s ≥ (q−2)/2`; `Z = {P, P′}`. Beide Male ist `Z` ein Bogen und `|Sec| = C(q,2)`. Schwelle: mit `β = 2N/q ≤ (q−1)d(d+1)/(q−3)` und `|A| ≥ q − 1 − β` ist `τ_W ≤ β(1 + q/(q−1−β))`. Für `d ≤ D = 3(C−2)` und `q ≥ 6D(D+1) = 18(C−2)(3C−5)` (`≥ 72`, also `q > 49`): `β/q ≤ 1,03/6`, Faktor `≤ 1,03·2,23 < 2,3`, also `τ_W/d < 2,3(D+1) < 18(D+1)/7 ≤ 3q/(7D) = q/(7(C−2))`. ∎

Exakte Schwellen (E1, `schranken.py`, Brüche, alle Primpotenzen bis 3000, darüber die analytische Schwelle): `q₀ = 62, 212, 462, 798` für `C = 3, 4, 5, 6`, gegenüber der Asymptotik `14(C−2)(3C−5) = 56, 196, 420, 728`. Gerechnet (E2, Annealing, `suche.py`): Kegelspalten `q = 7 … 11`, `δ′ ≤ 3`: stets `M_W = τ_W = δ′`; bei `q = 5`, `δ′ = 2` (E4) `M_W = 3`, `τ_W = 5`; alles unter `τ̄`.

## 4. Fernlinie und Baer-Spalten

### 4.1 Satz E

Sei `ℓ` eine Gerade mit `ℓ ∩ K = ∅` und `Z(K) ⊆ ℓ`; `D_ℓ = ℓ ∖ Z` (Punkte von `ℓ` auf Sekanten), `σ = min{s(u) : u ∉ ℓ ∪ K} ≥ 1`, `N_× = |Sec|·C(δ′+1,2)/σ`.

**Satz E.** Ist `N_× < n²/4`, so gilt `τ_W < 2N_×/n + |D_ℓ|·C(δ′+1,2)`.

*Beweis.* Sei `λ` eine Linearform mit Kern `ℓ` (als 2-Raum). Paare aus verschiedenen `λ`-Fasern haben Richtungen außerhalb `ℓ`, nicht in `K` (G), also mit `s ≥ σ`: nach Lemma B sind es höchstens `N_×`. Sind alle Fasern `≤ n/2`, so gibt es `≥ n²/4` solche Paare; also hat die größte Faser `W₀` mehr als `n/2` Punkte und `|W₀|(n − |W₀|) ≤ N_×`, `n − |W₀| < 2N_×/n`. Paare in `W₀` haben Richtungen auf `ℓ`; Konflikt genau bei Richtung `u ∈ D_ℓ`, und für eine Sekante `L ∋ u` liegen alle Paare der Richtung `u` in `φ_L`-Fasern, höchstens `C(δ′+1,2)` je `u`. Überdeckung: `W ∖ W₀` und ein Endpunkt je Konfliktpaar in `W₀`. ∎

**Ebenes Modell.** Liegt `W` in einer Ebene `π` parallel zu `ℓ` und ist `K` affin (`ℓ` = Ferngerade), so ist `W` genau dann W-Schicht, wenn `W` jede Gerade von `π` mit Richtung in `D_K` trifft; `D_K` ist die Menge der von `K` bestimmten Richtungen; Konflikt heißt Richtung in `D_K`. (G) gilt von selbst. Das ist `eben.py`; `zeugen.py` prüft dieselben Mengen unabhängig über Inzidenzen in `PG(2,q)`.

### 4.2 Baer-Spalten: obere Schranke und Zeugen

`q = r²`, `K` = affine Baer-Unterebene `AG(2, r) = F_r × F_r` (`q` Punkte), `ℓ` = Ferngerade. Jeder Punkt außerhalb der Baer-Unterebene liegt auf genau einer ihrer Geraden; also `|Sec| = q + r`, `σ = 1`, `Z = ℓ ∖ D_ℓ`, `|D_ℓ| = r + 1` (Baer-Unterlinie), `|Z| = q − r`.

**Korollar E1.** Für Baer-Spalten und `2(1 + 1/r)δ′(δ′+1) < q`: `M(T)/c_T ≤ τ_W/δ′ ≤ (r + 3 + 2/r)(δ′+1)/2`. `(St_{1/q})` gilt auf diesen Lifts für `q ≥ 289` (`C = 3`), `q ≥ 2809` (`C = 4`), `q ≥ 11881` (`C = 5`), `q ≥ 36481` (`C = 6`) (E1 exakt bis `r = 400`, darüber `(r+4)(3C−5)/2 < r²/(7(C−2))`).

**Zeugen (E3, E4).** Für `δ′ = 1` erreicht die Suche die ebene Schranke `|D_ℓ|·C(2,2) = r + 1` mit disjunkten Konfliktpaaren:

| `q` | `\|Sec\|` | `\|W\|` | Konfliktkanten | `M_W` | `τ_W` | `q/(7(C−2))`, `C = 3` | Datei |
|---|---|---|---|---|---|---|---|
| 9 | 12 | 10 | 4 | 4 | 4 | 1,29 | `zeugen/baer_q9_d1.txt` |
| 16 | 20 | 17 | 5 | 5 | 5 | 2,29 | `zeugen/baer_q16_d1.txt` |
| 25 | 30 | 26 | 6 | 6 | 6 | 3,57 | `zeugen/baer_q25_d1.txt` |

Nach Satz A ist der Lift eine geradeneinfache blockierende Schicht in `[q]^q` mit `c_T = Q/q` (im Fenster für jedes `C ≥ 3`) und `M(T) ≥ (√q + 1)·c_T > q·c_T/(7(C−2))`. Also: `(St_{1/q})` gilt an `q = 9, 16, 25` für kein `C ≥ 3`. Ob `M_W = r + 1` für alle `r` erreichbar ist, ist **offen** (bei `q = 49` fand die Suche keine Schicht); `δ′ = 2, 3` bei `q = 9`: `M_W = 5`, `6`.

### 4.3 Frobenius-Graphen

`K = {(x, x^p)}` über `F_{p^h}`: für `h = 2` ist das bis auf Kollineation der Baer-Fall (`q = 9, 25`: gleiche Parameter). Für `q = 27` (`p = 3`): `|Sec| = 117`, `σ = 4`, `Z ⊆ ℓ`, `|D_ℓ| = 13`. Satz E gibt nur `τ_W < (13 + 2,1)·C(δ′+1,2)`, allgemein `O(q/(p−1))·C(δ′+1,2)`, also kein `o(q)` bei festem `p`. Die Suche fand bei `δ′ = 1` nur `M_W = 1` (44 Schichten, E3 und Vorläufe).

## 5. Zwei Blätter (Satz G)

`C ⊆ F_q^q` linearer `[q, q−2, 3]`-Code (exaktes OA, jede Nebenklasse trifft jede 2-Fläche genau einmal), `y₀ ∉ C`, `Y₀` = Vektoren vom Gewicht `≤ 2` in `y₀ + C`. Für jedes `I` enthält `(y₀ + C) ∩ ⟨e_I⟩` genau einen Vektor, also `|Y₀| ≥ C(q,2) − q + 2` (zwei Gewicht-1-Vektoren in `y₀ + C` widersprächen `d = 3`). `T = A₁ ∪ A₂`, `A₁ = C ∖ B`, `A₂ ⊆ y₀ + C`.

**Lemma G1.** `T` blockiert ⟺ `A₂ ⊇ B + Y₀`. Dann `c_T ≥ |B + Y₀| − |B|`.

*Beweis.* Die Fläche `F_I(b)`, `b ∈ B`, trifft `y₀ + C` genau in `b + y`, `y ∈ Y₀ ∩ ⟨e_I⟩`; jede Fläche, deren `C`-Punkt in `A₁` liegt, ist blockiert. `c_T = |A₂| − |B|`. ∎

**Satz G.** Ist `c_T < min(pq, |Y₀| − q)`, `q = p^h`, so enthält `T` ein exaktes OA und `M(T) ≤ τ(T) ≤ c_T`.

*Beweis.* Kneser in der Gruppe `C` mit `X = B`, `Y = Y₀ − y₀`, `H = Stab(B + Y₀)`: `|B + Y₀| ≥ |B + H| + |Y₀ + H| − |H|`. Wäre `|H| ≤ q`, so `c_T ≥ |Y₀ + H| − |H| ≥ |Y₀| − q`. Also `|H| > q`, als `p`-Gruppe `|H| ≥ pq`. `T′ = (C ∖ (B + H)) ∪ (B + Y₀) ⊆ T` blockiert (Lemma G1 mit `B + H`, da `B + Y₀` `H`-periodisch ist), `c_{T′} = |B + Y₀| − |B + H|` ist durch `|H|` teilbar und liegt in `[0, c_T]`; also `c_{T′} = 0`. `T′` ist exakt, hat Mindestabstand 3, und `T ∖ T′` überdeckt alle Konflikte. ∎

Mit `|Y₀| − q ≥ (q−1)(q−4)/2` deckt Satz G die Zwei-Blatt-Schichten mit `q − 2 ≤ c_T < min(pq, (q−1)(q−4)/2)`, für Primzahlen also bis `(q−1)(q−4)/2`. „Geradeneinfach“ wird nicht gebraucht. Rechnung (E5): `q = 5` gegen alle 2-Flächen, `q = 7` über Lemma G1; die getroffenen Nahfälle haben alle `B = ∅`, die Rechnung prüft also (G1)–(G3) und nur den trivialen Teil von (G4).

## 6. Wo es hängt

**(H1) Korang 3, allgemeines K.** Die Beweise brauchen zweierlei: eine Schranke `N = O_{δ′}(q)` für die Konfliktpaare (Lemma B liefert sie bei `|Sec|/s_* = O(q)`) und Struktur der konfliktfreien Mengen (Bogen: Satz C; Gerade: Satz E). Offen sind Spaltenmengen mit `s_* = O(1)` und `|Sec| ≫ q` oder mit `Z` weder Bogen noch kollinear, z. B. `zwei_linien` (`q` Punkte auf zwei Geraden, `|Sec| ≈ q²/4`, `s_* = 1`), und Frobenius-Graphen bei festem `p` (`|D_ℓ| = Θ(q)`). Kriterium für ein Gegenbeispiel: `Z(K) = ∅` und eine W-Schicht mit beschränktem `δ′`; in `zwei_linien`, `q = 9, 11` ist `Z = ∅`, aber die kleinste gefundene Schicht hat `δ′ = 8` (`q = 9`), für `δ′ = 2…7` (`q = 9`) und `δ′ ∈ {3, 5, 7, 8, 9, 10}` (`q = 11`) fand die Suche keine. Eine Aussage der Form „`Z(K) = ∅` ⇒ `δ′ ≥ εq`“ würde diese Klasse erledigen; sie ist nicht bewiesen.

**(H2) Korang 4.** Normkurve `(1, t, t², t³)`: jeder Punkt außerhalb der Kurve liegt auf höchstens einer Sehne, also `s ∈ {0, 1}`; Lemma B gibt nur `N ≤ C(q,2)C(δ+1,2)`, nutzlos für `δ ≥ q − 2` (der Korang-4-Bereich ist `c_T ∈ [Q/q², 3(C−2)Q/q]`, also `δ = c_T q⁴/q^q` bis `3(C−2)q`). Die konfliktfreien Mengen sind keine Vereinigungen von Cliquen (imaginäre Sehnen). Das ist gleichwertig zur Stabilität von (St₄)/(F₄).

**(H3) Allgemeines T.** Ohne Liftstruktur fehlt jedes Paarbudget; die gebrochene Kompression ist falsch (LEMMA_Z_ST_OPUS Satz F, `f = ½(1_L + 1_{L+s})`), ein Beweis muss Ganzzahligkeit benutzen. Satz G nutzt sie über Kneser, aber nur für zwei Blätter eines linearen Codes.

**Folgerung für Korollar 1b.** Jeder Beweis von `(St_{1/q})` muss `q₀(C) ≥ 26` haben und auf Baer-Lifts `M/c_T` der Größe `√q` zulassen; eine Schranke `M(T) ≤ K₀·c_T` mit absolutem `K₀` ist bis `q = 25` falsch (`K₀ ≥ 6`), asymptotisch offen.

## 7. Rechnungen

Hardware: 4 vCPU Intel Xeon 2,10 GHz, Python 3.13.18, nur Standardbibliothek, `run_all.sh` einfädig, 53 s. Durchsatz `moves/sec` entfällt (Python-Annealing, keine `ca3_search`-Läufe). Zufall: `random.Random(seed)` mit festen Seeds; die Sollausgabe gilt für diese Python-Version.

| Lauf | Inhalt | Ergebnis | Belegart |
|---|---|---|---|
| E0 | Selbsttests `GF(q)`, `PG(2,q)`, Blüten-Matching und `τ` gegen Vollsuche (300 Graphen), Spaltenparameter | ok | Rechnung |
| E1 | `schranken.py 3000`: `τ̄`, `q₀(C)`, Schwelle `18(C−2)(3C−5)`, Baer-Schwellen | §3.3, §4.2 | Rechnung, exakt |
| E2 | `suche.py`: Kegel `q = 5…11`, `linie_punkt`, `zwei_linien`, `zufall` `q = 7` | Kegel `q ≥ 7`: `M_W = δ′`; sonst `M_W/δ′ ≤ 2` | Heuristische Suche |
| E3 | `eben.py`: Baer `q = 9, 16`, Frobenius `q = 27` | `M_W = r+1` (`q = 9, 16`), Frobenius `M_W = 1` | Heuristische Suche |
| E4 | `zeugen.py`: Baer-Zeugen `q = 9, 16, 25` im Raummodell; Lift in `[5]^5` | Tabelle §4.2; `25M_W ≤ M(T) ≤ 25τ_W` in 6 Fällen | Rechnung, exakt |
| E5 | `kneser.py`: Satz G, `q = 5, 7` | (G1)–(G4) ok | Rechnung |

Längere Vorläufe (nicht in `run_all.sh`, Aufrufe in §8): `eben.py baer 25 1 15 13 4000` (Zeuge `q = 25`, etwa 3 min), `eben.py baer 49 1 8 21 6000` (keine Schicht), `eben.py frob 27 1 15 11 4000` (15 Schichten, `M_W = 1`), `suche.py zwei_linien q δ 6 1 0 50` für `q = 9`, `δ = 2…7` und `q = 11`, `δ ∈ {3, 5, 7, 8, 9, 10}` (keine Schicht).

## 8. Reproduktion

```bash
bash scripts/fernziel/lemma_z_gross/run_all.sh
```

`run_all.sh` prüft `SHA256SUMS`, rechnet E0–E5 nach und vergleicht mit `output.txt`.

| Datei | Inhalt |
|---|---|
| `gf.py` | `GF(q)` (Primzahlen, `q = 4, 8, 9, 16, 25, 27, 32, 49`), `PG(2,q)` |
| `graphs.py` | Edmonds-Blüten-Matching, größte unabhängige Menge, `τ` |
| `korang3.py` | Spaltenmengen, `Sec`, `s`, `Z`, W-Schichten, Paarbudget |
| `schranken.py` | Satz C, Korollar D, Korollar E1, exakt |
| `suche.py` | Annealing für W-Schichten im Raummodell |
| `eben.py` | ebenes Modell (§4.1), Baer- und Frobenius-Spalten |
| `zeugen.py`, `zeugen/` | Prüfung der Baer-Zeugen über `PG(2,q)`-Inzidenzen; Lift in `[5]^5` |
| `kneser.py` | Satz G |
| `run_all.sh`, `output.txt`, `SHA256SUMS` | Reproduktion, Sollausgabe, Prüfsummen |

Zeugendateien neu erzeugen: `python3 eben.py baer 9 1 30 2 3000 <datei>`, `python3 eben.py baer 16 1 6 2 3000 <datei>`, `python3 eben.py baer 25 1 15 13 4000 <datei>` (Seeds wie angegeben; die Datei enthält das Paar `(w₁, w₂)` je Punkt der Ebene `w₀ = 0`, `F_q` wie in `gf.py` nummeriert).

## HANDOVER

```
branch: claude/intelligent-edison-zpksxk
commit: siehe PR (ein Commit auf main @ 2d01006)
target: Lemma Z, Korollar 1b, (St_{1/q}) fuer q-2 <= c_T <= 3(C-2)Q/q
live_record: unveraendert (kein Suchlauf auf CA-Zellen)
RUN_LOG (letzte 3, unveraendert): LEMMA-Z-LIN-STRICH | GEGENLESE-LIN-HALL-DOT | LIT-ADDITIV-25-27
gate_status: verifiers SHA256 ok, git diff main -- verifiers/ leer, test_verifiers.py ok
files: 1 Dokument + 14 Dateien unter scripts/fernziel/lemma_z_gross/ neu / 0 geaendert / geschuetzte Pfade: leer
deviations: kein Beweis fuer allgemeines T; RUN_LOG, STATUS, THEOREMS, ANSAETZE nicht
  angefasst (Auftrag); Budget Erstlauf ca. 25 min Rechenzeit, Repro 53 s
unverified: Segre-Saetze (zitiert) in Korollar D fuer q-Boegen, die nicht auf der
  Normkurve liegen; Saetze A, B, C, D, E, E1, G: Handbeweis ohne Fremdgegenlese
result: (St_{1/q}) bewiesen auf Bogen-Lifts (q >= 18(C-2)(3C-5)), Fernlinien-Lifts
  (Satz E), Zwei-Blatt-Schichten (c_T < pq); falsch an q = 9, 16, 25 fuer jedes C >= 3
  (Baer-Zeugen, M(T) >= (sqrt(q)+1) c_T); allgemein offen (H1-H3)
repro: bash scripts/fernziel/lemma_z_gross/run_all.sh  (SHA-256 output.txt in SHA256SUMS)
decision_question:
  A) Baer-Zeugen als Nr. aufnehmen: q0(C) >= 26 fuer alle C; Vorhersage Familie
     M_W = r+1 fuer alle r (offen ab q = 49)
  B) (H1): "Z(K) = {} => delta' >= eps q" beweisen oder W-Schicht mit
     delta' = O(1) bei Z = {} suchen (zwei_linien q = 9: Minimum gefunden delta' = 8)
  C) (H2) Korang 4 / (F_4)-Stabilitaet zuerst
```
