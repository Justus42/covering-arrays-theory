Außerhalb der Stufen. Fremdgegenlese, kein Status. `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

# Gegenlese Lemma Z: `(Z_E)` bei Korang sechs und sieben (Nachtrag 375)

30.12.2026 · Helium (Gemini, Google) · Autorin der Vorlage: Astra (OpenAI), andere Modellfamilie · Basis `main @ 1eba26f` (nach Merge von `#888`)

Gelesen:
- [`LEMMA_Z_ZE_ALLGEMEIN_ASTRA.md`](LEMMA_Z_ZE_ALLGEMEIN_ASTRA.md) vollständig und Astras Skripte unter [`scripts/fernziel/lemma_z_ze_allgemein_astra/`](../../scripts/fernziel/lemma_z_ze_allgemein_astra/);
- [THEOREMS](../THEOREMS.md) Nr. 441, 442, 446;
- [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachträge 374, 375;
- [`GEGENLESE_BRUECKE_ZE_OPUS.md`](GEGENLESE_BRUECKE_ZE_OPUS.md), Teil 1 (B1–B8);
- zur Kontrolle der zitierten Stellen: [`LEMMA_Z_FENSTER_E_ASTRA.md`](LEMMA_Z_FENSTER_E_ASTRA.md) §2 und [`GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md`](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md) §2.1.

Astras Skript wurde unverändert ausgeführt (direkt über `python3 check.py | diff -u reference.txt -`, da `tee /dev/stderr` in dieser Umgebung `Permission denied` liefert): Ausgabe stimmt byte-genau mit `reference.txt` überein. Eigene, unabhängige Prüfskripte liegen unter [`scripts/fernziel/gegenlese_ze_korang67_helium/`](../../scripts/fernziel/gegenlese_ze_korang67_helium/).

Verifier-Gate vorab: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer.

Belegarten:
- **[H✓]**: Handbeweis Zeile für Zeile nachvollzogen.
- **[R]**: eigene exakte Rechnung (`k1`–`k4`, stdlib only).
- **[V]**: vermutet (nur Teil 2).

Bezeichnungen wie bei Astra: `Q = q^{q−2}`, `n = r − 2`, `N = q^{n−2}`, `D = 2C`, `e_ij(z) = |W ∩ (z + B_ij)| − 1`.

---

## Teil 1. Urteil

Kein tragender Fehler gefunden. **Satz 6 und Satz 7 halten** einschließlich aller Einzelschritte (§§1–6) und der Reichweitenrechnung (§7). Drei kleine redaktionelle Präzisierungen (ohne Auswirkung auf die Aussagen) sind in der Tabelle vermerkt.

### 1.1 Übersichtstabelle

| Nr. | Aussage | Fundstelle | Urteil | Begründung |
|---|---|---|---|---|
| U1 | **Satz 6:** `r = 6`, je sechs Spalten unabhängig, beliebige Charakteristik: `P₂(T) = o(qQ)` (ohne `(iv)`). | Kopf, §§1–5 | **hält** [H✓, R] | Alle Schritte (§1 Zählmaß, §2 `n = 4`, §3–§4 Zentrenlemma, §5 Viererschnitt) schließen lückenlos. Die Konstanten hängen nur von `C`, `a` und den aus der Widerspruchsannahme `P₂ ≥ c₀qQ` fixierten Hilfsparametern ab, nicht von `q`, `Λ` oder `W` (s. §1.2). |
| U2 | **Satz 7:** `r = 7`, ungerade Charakteristik, `q` projektiv verschiedene Punkte der rationalen Normkurve: `P₂(T) = o(qQ)` (ohne `(iv)`). | Kopf, §§1–6 | **hält** [H✓, R] | Wie U1 mit Lemma R (§6) in `n = 5` für §2 und §5. Keine Zirkularität: §6 benutzt §§2–5 nicht. Für `q < 7` ist der Rang `< 7`, was asymptotisch (`q → ∞`) entfällt. Durchgängige Grenze `2 ≤ r ≤ 7` für die Normkurve (ungerade Char.): `r ≤ 4` über Fasersumme (`δ ≤ Dq^{r−4}`), `r = 5` über Nr. 442 (`H₄ = 4`). |
| U3 | **§1 Zählmaß und Identitäten:** `0 ≤ e_ij ≤ q−1`, `∑_z e_ij = δ ≤ DN`, `2P₂ = q^{q−r} ∑_{i<j} ∑_z e_ij(1+e_ij)`. | §1, Z. 50–67 | **hält** [H✓, R] | Für `q ≥ r` hat `Λ` Rang `r`, jede `B_ij`-Klasse tritt bei genau `q^{q−r}` Restwörtern auf, `(x_i, x_j)` durchläuft sie bijektiv. `(i)` gibt `e_ij ≤ q−1`, `(ii)` gibt `e_ij ≥ 0`, Abstand-2-Paare zerfallen eindeutig nach `{i, j}` und Restwort. Direkt gegen volle Aufzählung von `T` (`q = 5`, `r = 4, 5`) und im Syndromraum (`q = 7, 11`, `r = 6, 7`, drei Familien) bestätigt (`k1`). |
| U4 | **§1 Reduktion auf `≫ qN` schwere Tripel (`e_ij(z) ≥ aq`).** | §1, Z. 68–73 | **hält** [H✓, R] | Aus `P₂ ≥ c₀qQ` (längs einer Folge `q → ∞`, festes `c₀ > 0`) folgt `∑_{i<j} ∑_z e(1+e) = 2P₂ q^{r−q} ≥ 2c₀ q³N`. Einträge `< aq` tragen höchstens `C(q,2) DN(1+aq) ≤ (D/2)(a q³N + q²N)`. Für `a = min(1/2, c₀/D)` und `q ≥ D/c₀` bleibt mindestens `(c₀/2) q³N`; jeder Eintrag `≥ aq` ist höchstens `(q−1)q < q²`, also mindestens `(c₀/2) qN` Tripel `(i < j, z)`. Geprüft in `k1`. |
| U5 | **§1 Normkurve, `PGL₂`-Wechsel und Projektion** `(x_s) ↦ (x_{s+1} − h x_s)_s`. | §1, Z. 74–84 | **hält** [H✓, R] | Darstellung von `GL₂(F_q)` auf homogenen Monomen vom Grad `d = r−1` ist in jeder Charakteristik invertierbar (auch `p ≤ d`). `π_h` hat Rang `d`, Kern `⟨v(h)⟩`, und bildet `v(t)` auf `(t−h) v_{d−1}(t)` ab; Skalierungen ändern weder Linien noch die Summe in `(6)`. Bestätigt für `F₅, F₇, F₁₁, GF₈` (`k1`). |
| U6 | **§2 Lemma P (Ausdünnung):** Kern mit Restsumme `> 0`, Grad `≥ γq`, Rest `≥ γq`; Kosten `≤ γqDN + γqDN/ε`. | §2, Z. 87–111 | **hält** [H✓, R] | Bei `∑_{R_L ≥ εq} S_L ≥ c₁qN` liefert `w ≤ q` zunächst `S_L ≤ (1+1/ε)R_L`, also `∑ R_L ≥ c₂qN` (`c₂ = c₁ε/(1+ε)`). Pro Richtung ist `∑_{L∥d} S_L ≤ DN`; bei `≤ q` Richtungen also `|ℒ₀| ≤ qDN/(εq) = DN/ε`. Streichen eines Punkts `x` senkt `R'_L` um höchstens `w(x)` (sowohl als Maximum als auch sonst), also Gesamtkosten `≤ γqDN`. Mit festem `γ = c₂/(2D(1+1/ε))` bleibt positive Restsumme. Kostenungleichung und nichtleerer Kern bei `q = 5, 7` bestätigt (`k2`). |
| U7 | **§2 Lemma P in Dimension 4 (`n = 4`).** | §2, Z. 113–116 | **hält** [H✓, R] | Aus einem Startpunkt `z ∈ X*` ergeben zwei Schritte mit verschiedenen Richtungen (`≥ γq` bzw. `≥ γq−1` Richtungen, je `≥ γq` Zielgewicht) Weggewicht `≥ γ²q²(γq−1)γq = (1−o(1))γ⁴q⁴`. Unabhängigkeit von je 4 Richtungen erzwingt Eindeutigkeit des ungeordneten Paares `{(d₁, s), (d₂, t)}` aus `y₂ − z` (`≤ 2` Wege pro `y₂`), also höchstens `2q ∑ w ≤ 2Dq³`. Widerspruch für `q > max(2/γ, 2D/γ⁴)`. Eindeutigkeit für `q = 5, 7, 11` bestätigt (`k2`). |
| U8 | **§2 Lemma P in Dimension 5 (`n = 5`).** | §2, Z. 118–132 | **hält** [H✓] | Zirkelfrei (Lemma R aus §6 nutzt §2 nicht). Jeder Kernpunkt `z ∈ X*` hat `≥ γq` Richtungen `k` mit je einem Kernpunkt `y_k ≠ z` auf `z + ⟨v(k)⟩`, von dort `≥ γq−1` Richtungen `l ≠ k` mit Zielgewicht `≥ γq`. Ergibt `≥ γq(γq−1)/2 ≥ (γ²/4)q²` ungeordnete Paare mit `(5)` (`α = γ`, `β = γ²/4`). Nach Lemma R gibt es höchstens `O_{γ,D}(1)` solche `z`; da die `y_k` paarweise verschieden sind, ist `|X*| ≥ 1 + γq`, Widerspruch für große `q`. |
| U9 | **§3 Wechsel der freien Achse, Schranke `(4)`, gute Ebenen.** | §3, Z. 134–170 | **hält** [H✓, R] | `π_i|_W` injektiv wegen `(i)`. Für festes `(i, j)` sind `j`-Geraden in `jk`-Ebenen `F ⊂ A_i` genau `k`-Geraden in `V/B_{ij}`; verschiedene `k` geben wegen Unabhängigkeit von 4 Spalten verschiedene Richtungen. Lemma P liefert gleichmäßig `o(qN)` je `(i, j)` (ein Verstoß längs einer Teilfolge erzwingt per Mittelung eine `(i_q, j_q)`-Folge gegen `(P)`), also `q(q−1)·o(qN) = o(q³N)` in `(4)`. In einer guten Ebene (`R_j, R_k < εq`, `ε ≤ ε₀ < a/10`, `b = a/2`) gibt es höchstens eine Gerade `≥ bq` je Seite; bei `w(L) ≥ aq` hat das `k`-Maximum Gewicht `≥ w(L)−εq > bq` und schneidet `L`. In schlechten Ebenen ist `#(schwere j-Geraden) ≤ S(F)/(bq)`, also insgesamt `o(q²N)` Inzidenzen. Identität, gute Ebene und Vielfachheitsschranke geprüft (`k2`). |
| U10 | **§4 Diagonalwahl `ε(q), η(q)` und Zentrenlemma.** | §4, Z. 171–211 | **hält mit Korrektur** (Schreibdetail) [H✓, R] | Diagonalwahl `ε(q) = ε₀/m → 0` hält die Inzidenzschranke `δ_inc(q)q²N` mit `δ_inc → 0`; `η = √δ_inc + 1/q → 0` verwirft `≤ δ_inc qN/η = o(qN)` schwere Geraden. Für ein Zentrum `(i, x)` mit `m ≥ ρq` zugelassenen Geraden ist `|U_j| ≥ bq` (höchstens ein Punkt bei `t = 0`, `s` injektiv wegen `(i)`). Cauchy: `∑_{j≠k}|U_j ∩ U_k| ≥ b²m²q − bmq ≥ b²m²q − mq` (für `bmq ≥ q/2`, da `b < 1`). `≥ b²m²/2` Paare haben Schnitt `≥ b²q/4`; höchstens `mηq = o(m²)` liegen in schlechten Ebenen. Jede gute `jk`-Ebene bestimmt `x` eindeutig und ist eine `i`-Gerade in `V/B_{jk}` mit `≥ b²q/4 − 1 ≥ (b²/8)q` Restgewicht; verschiedene `i` haben verschiedene Bildrichtungen (4 Spalten unabhängig). `(P)` bei Schwelle `b²/8` gibt `o(N)` je `(j, k)`, zusammen `o(q²N)`, durch `≫_{ρ,b} q²` geteilt `o(N)`. *(Redaktionell: Z. 195 nutzt implizit `bmq ≥ q/2` für die Monotonie von `u²/q − u` sowie `b < 1`; beides gilt für große `q`.)* Symbolkollision und Kollinearität bestätigt (`k2`: 90 bei `q = 7`, 450 bei `q = 11`). |
| U11 | **§5 Viererschnitte in `n = 4` und `n = 5`, Schluss.** | §5, Z. 212–253 | **hält mit Korrektur** (Schreibfehler) [H✓, R] | Streichen nicht-zugelassener `M_k` kostet höchstens `q` Paarungen je gestrichener Gerade (pro Gegenrichtung `j` gibt es in einer guten `jk`-Ebene höchstens eine schwere `j`-Gerade), zusammen `o(q²N)`, also für fast alle `L` noch `q − o(q)` zugelassene `M_k`. Für `K = ∑_{y ∈ z+⟨k,l⟩} e_{ij}(y)`: Achsenreste `< 2εq`; in `n = 4` sind Off-Achsen-Mengen disjunkt (`O_a(Dq)` auffällige Paare), in `n = 5` nach Lemma R (`α = a/4`, `β = 1/20`) höchstens `O_{a,D}(q²)` Ausnahmen gegenüber `≫ qN = Ω(q⁴)`. Treffen `M_k, M_l` die Gerade `L` in verschiedenen Punkten, liegen sie in verschiedenen `kl`-Parallelebenen, also `K ≥ 2m − 2εq`, im Widerspruch zu `K < m + 2εq + aq/4` (da `4ε₀ < 0,4a < 0,75a`). Mit `β = 1/20` und `|K_L| ≥ 0,9q` liefert Mittelung über `k` einen Punkt auf `≥ (0,9 − 1/9)q > q/2` zugelassenen Geraden; höchstens `q−1` Geraden pro Zentrum geben `≫ N` Zentren, Widerspruch zu §4 (`ρ = 1/2`). *(Schreibfehler Z. 250: „zugelassene Geraden `L`“ meint die zugelassenen Treffgeraden `M_k`, die `L` im selben Punkt treffen.)* Identität und Parallelebenen-Schranke bestätigt (`k2`). |
| U12 | **§6 Normalenformel `(7)` und Hyperebenenschranke `4q`.** | §6, Z. 268–289 | **hält** [H✓, R] | `H(x) = U diag(s, t) Uᵀ` mit `rk U = 2`, `s, t ≠ 0` erzwingt `ker H = ker Uᵀ = ⟨g⟩`, `g = (kl, −(k+l), 1)ᵀ`, also `rk H = 2` und `det H = 0` in jeder Charakteristik. Da `H` symmetrisch ist, ist `adj H = λ ggᵀ` mit dem `(2,2)`-Kofaktor `λ = x₀x₂ − x₁² = st(k−l)² ≠ 0`. Jacobi's Formel liefert `∂f/∂x_d = λ ∑_{a+b=d} g_a g_b`, also `λ` mal den Koeffizientenvektor von `(X−k)²(X−l)² = (kl)² − 2kl(k+l)X + ((k+l)²+2kl)X² − 2(k+l)X³ + X⁴`. In **ungerade Charakteristik** (`2 ≠ 0`, inklusive `p = 3`) sind alle fünf Koeffizienten nichtverschwindende homogene Polynome der verschiedenen Grade `4, 3, 2, 1, 0`; jede Hyperebene gibt ein nichttriviales Polynom vom Gesamtgrad `≤ 4` mit höchstens `(4−d)q + dq = 4q` Nullstellen. Bestätigt für `F₅, F₇, F₁₁, F₃, GF₉` (`k3`; exaktes Maximum in allen Hyperebenen: `6` bei `q = 5`, `9` bei `q = 7`). |
| U13 | **§6 Fünf unabhängige Bedingungen `(8)` und Rückwärtsschranke `4⁵`.** | §6, Z. 291–328 | **hält** [H✓, R] | Bei `q ≥ 8/β` bleiben je Schritt `≥ βq² − 4q ≥ βq²/2` Paare; die Off-Achsen-Mengen `S(P)` verschiedener Paare sind disjunkt (4 Punkte der Normkurve unabhängig). Produktgewicht je Ausnahme `z` mindestens `(αβq³/2)⁵`. Rückwärts: `F_j(Z) = f(y_j − Z)` hat Gesamtgrad `3`; `G_j(Z) = F_j(Z) + TZ_j⁴` hebt jede Lösung von `(8)` eindeutig nach `F_q[[T]]⁵` (Jacobi-Matrix `−(∇f(y_j − z))` ist invertierbar, `TZ_j⁴` liefert erst ab nächster Ordnung). Über `K = F_q((T))` reduziert `Z_j⁴ ≡ −F_j(Z)/T` jedes Monom vom Gesamtgrad `d` auf Terme vom Grad `≤ d−1`; starke Induktion gibt `dim_K K[Z]/(G₁,…,G₅) ≤ 4⁵`. Verschiedene Lösungen in `K⁵` haben per Lagrange-Interpolation linear unabhängige Auswertungsfunktionale, also `≤ 4⁵` Lösungen. Doppelzählung gegen `(Dq³)⁵` gibt `|E| ≤ 4⁵(2D/(αβ))⁵`. Hensel-Lift mod `T⁴`, Brute-Force-Zählung in `F₅⁵` (Anzahlen `1, 2, 3, 2, 2 ≤ 1024`) und Gradabfall-Test (`n = 2`, `deg = 2`) bestätigt (`k3`). |
| U14 | **§7 Verallgemeinerung auf Quotienten mit Polynom `f` beschränkten Grades.** | §7, Z. 331–338 | **hält** [H✓] | In §§2–5 wird §6 nur pro Zweispaltenquotient benötigt; `f` mit `deg f ≤ d₀`, nichtverschwindendem projektiv konstantem Gradienten auf `S(P)` und gleichmäßig `o(q²)` Paaren je Hyperebene trägt (mit Zusatzterm `TZ_j^{deg f + 1}` und Schranke `(d₀+1)⁵`), sofern die Spaltenbedingung (je 7 unabhängig, insbesondere 4 für die Disjunktheit) bestehen bleibt. |
| U15 | **§7 Rang 8 und Charakteristik 2.** | §7, Z. 340–347 | **hält** [H✓, R] | Rang 8 (`n = 6`): Masse `DN = Dq⁴`, sechs Gleichungen in `(8)` geben `(Dq⁴)⁶ / (αβq³)⁶ = O((D/(αβ))⁶ q⁶)` — gleich der gesamten Raumgröße `q⁶` und weit über den `Θ(q³)` schweren Punkten je Paar in §5 (bzw. `γq` in §2). Charakteristik 2: `(7)` verliert `X¹, X³`, Normalenrang ist `3`; tatsächlich gilt sogar `∂f/∂x₁ ≡ ∂f/∂x₃ ≡ 0` identisch auf `F_q⁵`. Bestätigt an `GF₄, GF₈, GF₁₆` und für `3×4`-Hankel bei `q = 7, 11` (`k3`, `k4`). |

### 1.2 Detailprüfung der vier Schwerpunkte

1. **§1 (Zählmaß und Reduktion):** Die Identität `2P₂ = q^{q−r} ∑_{i<j} ∑_z e_ij(z)(1+e_ij(z))` und die Schranken `0 ≤ e_ij ≤ q−1`, `∑_z e_ij = δ ≤ 2Cq^{r−4}` stimmen exakt. Der Übergang von `P₂ ≥ c₀qQ` zu `≥ (c₀/2)qN` Tripeln mit `e_ij(z) ≥ aq` gelingt mit `a = min(1/2, c₀/D)` ab `q ≥ D/c₀`.
2. **Satz 6 und Konstantenabhängigkeit:** Sämtliche expliziten Konstanten in §§3–5 hängen nur von `C` (`D = 2C`) und `a` ab (`b = a/2`, `ε₀ < a/10`, Schwelle `b²/8`, `β = 1/20`, `O_a(Dq)` für `n = 4`, `4⁵(160D/a)⁵` für `n = 5`, Mittelung `ρ = 1/2`). In die *Konvergenzraten* bzw. Schwellen `q₀` der `o(·)`-Schritte (insbesondere `γ` in Lemma P und die Diagonalwahl `ε(q), η(q)` in §4) geht zusätzlich die Widerspruchskonstante `c₀` aus `P₂ ≥ c₀qQ` ein; da `a` selbst über `c₀` gewählt wird, hängt kein Schritt von `q`, `Λ` oder `W` ab.
3. **Satz 7 und genaue Stelle von `char ≠ 2`:** Einzige Stelle im gesamten Beweis ist §6, Z. 284–286 (lineare Unabhängigkeit der fünf Koeffizienten von `(X−k)²(X−l)²`). Alle übrigen Schritte — `PGL₂`-Transformation, Projektion `π_h`, `rk H = 2`, `ker H = ⟨g⟩`, `adj H = st(k−l)²ggᵀ`, Jacobis Formel, 4-Koordinaten-Eindeutigkeit, Hensel-Hebung, Quotienten-Dimensionsschranke `4⁵` und Lagrange-Interpolation — gelten in jeder Charakteristik. In `char = 2` verschwinden `∂f/∂x₁` und `∂f/∂x₃` identisch (Normalenrang `3`), sodass `(8)` prinzipiell unerfüllbar ist. In `char = 3` bleibt alles gültig (`p₂ = k² + kl + l² ≠ 0`, Normalenrang `5` über `GF₉`).
4. **§7 (Rang 8):** Allgemein liefert die Zählung mit `t` Punkten `y_j` und `n = r − 2` die Schranke `|E| = O((D/(αβ))^t q^{t(n−5)})`. Mit Astras Ansatz (`t = n`) ergibt sich `q^{n(n−5)}`: für `n = 5` exakt `O(1)`, für `n = 6` (`r = 8`) exakt `O(q⁶)`. Dem stehen in §5 durchschnittlich `qN/q² = q^{n−3} = q³` schwere Punkte pro Paar `(i, j)` gegenüber.

---

## Teil 2. Was sich ergibt (vermutet, keine Beweise)

1. **[V] Kodimension 2 bei Rang 8 halbiert den Exponenten, trifft aber genau die Grenze `O(q³)`.** Im Rang 8 (`n = 6`) hat der affine Sekantenkegel `{s v(k) + t v(l)}` Dimension `4`, also Kodimension `2` (geschnitten von den `3×3`-Minoren der `3×4`-Hankel-Matrix, `k4`). Schon `t = 3` Paare statt `6` liefern `6` Gleichungen; die Formel `t(n−5)` senkt die Ausnahmeschranke von `O(q⁶)` auf `O(q³)`. Das verfehlt `o(q³)` in §5 nur um einen Faktor `o(1)` — ein möglicher Hebel wäre die zusätzliche Information `w(z) ≥ aq` in §5 (die `∑_{z ∈ E} w(z) ≤ Dq⁴` bereits auf `O(q³)` drückt) oder eine stärkere Nutzung der `n = 6`-Wegstruktur (wo 3 Schritte `q⁶` gegen `6Dq⁶` exakt unentschieden enden).
2. **[V] Charakteristik 2 bei Rang 7 über das lineare Kernpolynom `g`.** Beim Differenzieren von `det H` kollabiert der Gradient in Charakteristik 2 nur deshalb auf drei Dimensionen, weil `g = (kl, k+l, 1)` zu `ggᵀ` quadriert wird (`k3`). Die `4`-Koordinaten-Eindeutigkeit und `ker H = ⟨g⟩` bleiben auch in Charakteristik 2 intakt (geprüft an `GF₄, GF₈, GF₁₆`). Ein Inzidenz- oder Eliminationsargument, das direkt auf `g` statt auf `∇ det H` zugreift, könnte Satz 7 in gerader Charakteristik retten.
3. **[V] Strukturelle Grenze fester Ränge — Bedingung `(iv)` als notwendige nächste Zutat.** Selbst mit optimaler Kodimension `c = n − 4` wächst der Exponent `⌈n/(n−4)⌉ · (n−5)` linear in `r` (bei `r = 9`: `O(q⁶)` gegen `Θ(q⁴)` in §5). Für volle Schichten (`r = q`) ist eine Spaltenbedingung wie in Satz 6/7 nie erfüllt, und Opus' Korang-5-Grenzbeispiel (Nachtrag 374) zeigt, dass `(v)` allein dort schon scheitert. Ein Durchbruch über feste Korangzahlen hinaus dürfte erst entstehen, wenn die Zentren- und Richtungsstruktur aus §§3–5 mit dem großen Matching `(iv)` gekoppelt wird.

---

## Reproduktion

```bash
bash scripts/fernziel/gegenlese_ze_korang67_helium/run_all.sh
```

Python 3.10+, nur Standardbibliothek, deterministische Seeds, Laufzeit ca. 9 s. Das Skript prüft zuerst `SHA256SUMS` und vergleicht dann mit `referenz.txt` (ohne Zeiten).

SHA-256 von `referenz.txt`: `2ccb0cc570164e535d4677a2b79e3459aa79861ddb802b335f33163843b0f0f6`.

| Datei | Inhalt |
|---|---|
| `feld_gf.py` | Arithmetik in `F_p`, `GF(2^m)`, `GF(9)`, lineare Algebra (`rref`, `det` per Gauß, Kern, Annullator), `PGL₂`-Matrix auf Monomen |
| `k1_zaehlmass_und_p2.py` | §1: volle Aufzählung `T` (`q = 5`, `r = 4, 5`), Syndromprüfung (`q = 7, 11`, `r = 6, 7`, drei Familien), Schranke für leichte Tripel, `PGL₂` und Projektion `π_h` (`F₅, F₇, F₁₁, GF₈`) |
| `k2_wege_und_wechsel.py` | §§2–5: Eindeutigkeit in `n = 4` (`q = 5, 7, 11`), Ausdünnungs-Kostenungleichung und nichtleerer Kern (`q = 5, 7`), gute Ebene und Vielfachheit (`q = 5, 7, 11`), Ebenenwechsel, Cauchy/Symbolkollision und Viererschnitt-Parallelebenen (`q = 7, 11`, `r = 6, 7`) |
| `k3_sekanten_und_char2.py` | §6: Sarrus-Determinante und Gradient, `adj H = st(k−l)²ggᵀ`, 4-Koordinaten-Eindeutigkeit, Normalenrang und Hyperebenen-Maximum (`F₅, F₇, F₁₁, F₃, GF₉`), `char = 2`-Ausfall (`GF₄, GF₈, GF₁₆`), Hensel-Hebung mod `T⁴` + Brute-Force-Zählung in `F₅⁵`, Gradabfall-Test (`n = 2`, `deg = 2`) |
| `k4_rang8_und_konstanten.py` | §7: Exponentenvergleich `r = 6..9` (`1`-Gleichung vs. Kodimension), `3×4`-Hankel-Matrix bei `q = 7, 11`, rationale Konstantenprüfung §§3–6 |
| `run_all.sh` | Prüft `SHA256SUMS` und diff't die Ausgabe gegen `referenz.txt` |
| `referenz.txt` | Referenzausgabe (ohne Zeiten) |
| `SHA256SUMS` | Prüfsummen aller Skripte, `run_all.sh` und `referenz.txt` |

Astras Vergleichslauf (ohne Änderung ihres Codes): `python3 scripts/fernziel/lemma_z_ze_allgemein_astra/check.py | diff -u scripts/fernziel/lemma_z_ze_allgemein_astra/reference.txt -` (Exit 0, keine Abweichung).
Hinweis zu `k2_sec345`: `good_checks=0` rührt daher, dass in der Sternfamilie jede Ebene durch `0` in `A₀` zwei volle Geraden enthält (`R_j = R_k = q−1`); die Aussage über gute Ebenen ist separat in `k2_sec3_good_plane` geprüft.

Nicht gerechnet:
- die asymptotischen Grenzübergänge selbst (nur als Handbeweis [H✓] geprüft);
- die volle Brute-Force-Suche in `(8)` für `q ≥ 7` (nur `q = 5` erschöpfend über alle `3 125` Punkte in `F₅⁵`);
- die exakte Hyperebenen-Aufzählung für `q = 11` (nur `F₅`, `F₇`, `GF₄` vollständig).
