# Z-T robust: Ausreißer außerhalb der linearen Hülle (KV-L periodisch, Rang ≤ 7)

- **Datum:** 13.12.2026
- **Auftrag:** [`AUFTRAG_CLAUDECODE_ZT_ROBUST.md`](../auftraege/AUFTRAG_CLAUDECODE_ZT_ROBUST.md)
- **Bearbeitung:** Claude Code (Cloud-Sitzung), Branch `claude/zt-robust`
- **Status:** eigener Beweisvorschlag. Gegenlese offen. Exakte Kontrollrechnung mit eigenem Code (§4).
- **Lesebasis:**
  - WEG4 §4.1–4.2
  - FT_STOERUNG_FABLE und GEGENLESE_FTR
  - MOONSHOT_HYPEREBENEN §2 (H-R)
  - RANG7_STRUKTUR_FABLE und GEGENLESE_Z7
  - RANG7_GEWICHTET_FABLE
  - ZT_ABNAHME_CLAUDE

## Ergebnisse

| Aussage | Ergebnis | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| **Lemma T** (tomographische Starrheit) | Für `f ≠ 0` und `β, β' ∈ B(f)` gilt `O_{f,β} − O_{f,β'} = e_β − e_{β'}`, also `‖O_{f,β} − O_{f,β'}‖₁ ≤ 2δ`. Gilt in jedem Rang. | C; Identität exakt nachgerechnet | §2.2 |
| **Satz P** (Paarebenen-Ungleichung) | `Σ_{f≠0} N(f)·(√X₀(f) − 2δ)₊² ≤ Σ_{i<j}(A·n_ij − n_ij²) ≤ binom(q+1,2)·A·u`. Gilt in jedem Rang. | C; Summenidentität und Einzelterme exakt nachgerechnet | §2.3 |
| **Satz R** (robuste Lokalisierung) | `u ≥ (2A/(q+1))·[λ_h − 4C₀θ√(γ_hλ_h)]` mit expliziten `λ_h, γ_h` und `θ = q^{(r−7)/2}`. In Rang 4–6 folgt `u ≥ (2 − o(1))·A/q` für **jedes** feste `C₀`. | C | §2.4 |
| Korollar R5 (ohne Lokalisierung) | `u ≥ (2A/(q+1))·(σ − 4C₀q^{(r−6)/2}√σ)`. Nicht trivial in Rang 4 und 5. | C | §2.5 |
| **Korollar KV-L** | In der periodisch-linearen Klasse von KV-L gibt es in Rang ≤ 6 kein Paar `(T,P)` mit `C₁ < 2`, für jedes `C₀`, sobald `q ≥ q₀(C₀,C₁)`. Mit `C₁ = 7C₀` (Weg 4) ist das `C₀ < 2/7`. | C | §2.6 |
| Korollar Prüffamilie | Fables Prüffamilie (FT_STOERUNG §3: transversaler `(r−3)`-Flat, `u = (1−1/q)A/q`) ist in Rang 4–6 für jedes `C₀` ausgeschlossen. Das gilt auch für jedes andere `W` mit `u ≤ (2 − η)A/q`. | C | §2.6 |
| **Rang 7, robust** | Ausschluss, falls `2(1 − 4C₀√(C₀+C)) > C`, für `q ≥ q₀`. KV-L mit `C = 7C₀`: ausgeschlossen für `C₀ ≤ 0,131525` (Wert abgerundet). | C; Schwelle exakt per Bisektion | §2.7 |
| Schichtform (H-R auf Rang 6 erweitert) | `ℓ·u ≥ A·[λ_h − 2C₀θ√(γ_hλ_h)]`. In Rang ≤ 6 ist das `ℓu ≥ (1 − o(1))A` für jedes `C₀`; H-R hatte in Rang 6 nur `C₀ < 1`. | C | §2.8 |
| **Satz FL** (flache Ausreißer) | `W ⊇ Z ∖ H` für einen transversalen `(r−3)`-Flat `Z` mit `Π ∩ P_ij = 0`. Dann gilt `(N₀ − qε)₊²·s̄ ≤ (q−1)·A·τ`. Ist `M` ein Bogen, folgt der Ausschluss, sobald `(q−1−D₀)² > 2qD₀`. Gilt in **jedem** Rang ≥ 4, auch 7 und höher, und mit beliebigen weiteren Ausreißern. | C (Qvist: Literatur) | §2.9 |
| Lemma U (Bedingung 4) | Periodisch-linear gilt `|U₀ ∩ Σ(O)| ≤ (q+1)δ` und `|Σ(O)| ≤ (q+1)u`. Fables Folgerungen aus Bedingung 4 kommen also bis auf Konstanten schon aus der Zulässigkeit. Bedingung 2 ist dort automatisch erfüllt. Die Unabhängigkeit von `P` ist in dieser Klasse **kein** Hebel. | C | §2.10 |
| Schranke `C = 2` | Mit Satz P allein nicht zu überwinden. Zwei transversale Flats liegen auf der Schranke. | offen, Stelle benannt | §3.1 |
| Flats mit Nicht-Bogen-`M` | nicht erfasst. Beispiel: `q` Punkte auf einer Geraden plus ein weiterer Punkt, `s̄ ≤ 2` | offen | §3.2 |
| robustes Z7 (Rang 7, jedes `C₀`) | nicht erreicht. Die Löcher machen `X ≤ δ²` aus Lemma KL ungültig. | offen, Stelle benannt | §3.3 |
| Code (§4) | exakte Prüfung aller Identitäten und Ungleichungen in 34 Konfigurationen (`q = 3, 4, 5, 7`, Rang 4/5, mit Zeugen W3/W4) | Code (Kontrollrechnung, keine Suche) | §4 |

**Kurzfassung.**
- Die Paarebenen-Ungleichung (Satz P) zwingt im Fenster, in Rang ≤ 6, mindestens `(2 − o(1))·A/q` Ausreißer. Das gilt für jedes feste `C₀` und ohne Annahme über die Lage der Ausreißer.
- Damit fallen KV-L (periodisch-linear) mit `C₁ < 2` und Fables Prüffamilie in Rang 4–6 weg.
- In Rang 7 reicht dasselbe Argument nur für kleine `C₀`.
- Flache Ausreißer mit Bogen-Lage sind in jedem Rang ausgeschlossen (Satz FL).
- Das Ziel „KV-L periodisch-linear für alle `C₀, C₁`" ist **nicht** erreicht. Die Schranke liegt bei `C₁ = 2` (§3.1).

---

## 1. Rahmen und Bezeichnungen

**Rahmen.**
- `V = F_q^{d+1} = F_q v ⊕ H`, `d = dim H = r − 1`, `A = q^{d−1}`.
- Spalten `λ_i = v + c_i` für `i = 0..q`. Die `c_i ∈ H` sind paarweise verschieden, und die `λ_i` spannen `V` auf.
- Paarebenen `P_ij = ⟨λ_i, λ_j⟩`.
- `W ⊆ V` ist **zulässig**, wenn `W` jede Nebenklasse jeder `P_ij` trifft. Das ist die periodische Form, `T = Λ^{-1}(W)` in der `F_q`-linearen Hülle `L = Λ^{-1}(H)`.

**Größen von `W`.**
- `U₀ = W ∩ H` mit `N₀ = |U₀|`.
- Ausreißer `O = W ∖ H` mit `u = |O|`.
- `δ = |W| − A`.
- Ausreißerschichten `O_z = {x : zv + x ∈ O}` für `z ≠ 0`, Schichtzahl `ℓ`.

**Fenster.**
- `δ ≤ C₀A/q²` und `u ≤ CA/q`.
- `D₀ := C₀ + C`.
- In KV-L periodisch-linear ist `C = C₁` (Gegenlese FTR §3, `u ≤ C₁A/q`).

**Richtungen.**
- `ν_ij = F_q(c_i − c_j)`, `D` = Menge dieser Richtungen, `k = |D| ≤ binom(q+1,2)`.
- Für `f ∈ H*`:
  - `m(f)` = Anzahl der `ν ∈ D` mit `f(ν) = 0`.
  - `N(f)` = Anzahl der Paare `i<j` mit `f(c_i) = f(c_j)`.
  - `B(f)` = Werte, die `f` auf `{c_i}` mindestens zweimal annimmt.
- Nach dem Schubfachprinzip (`q+1` Punkte, `q` Werte) gilt `N(f) ≥ m(f) ≥ 1` und `B(f) ≠ ∅` für alle `f`.

**Fortsetzungen.**
- `g_{f,β}(zv + x) := f(x) − βz`.
- `g_{f,β} ∈ P_ij^⊥` genau dann, wenn `f(c_i) = f(c_j) = β`.
- Jedes `g ∈ P_ij^⊥ ∖ 0` ist von dieser Form mit `f = g|_H ≠ 0`. Wäre `f = 0`, so `g = g₀·α` mit `g(λ_i) = g₀ = 0`.

**Fourier.**
- `χ` ist ein nichttrivialer additiver Charakter, `Ŝ(f) = Σ_{x∈S} χ(f(x))`.
- `X₀(f) = |Û₀(f)|²`.
- `S₀ := N₀ − N₀²/(qA)`, also `Σ_{f≠0} X₀(f) = qA·S₀`.
- Klassenenergie `Y₀([f]) = Σ_{t≠0} X₀(tf) = q·Σ_a U_f(a)² − N₀²` mit `U_f(a) = |{x ∈ U₀ : f(x) = a}|`.

**Eingänge, zitiert.**
- **Lemma 1** (Niveaus): Für `g ∈ P_ij^⊥ ∖ 0` ist `|W ∩ g^{-1}(c)| = A/q + e(c)` mit `e ≥ 0` und `Σ_c e(c) = δ`. Also `|Ŵ(g)| ≤ δ`.
  - Beweis: Die Niveaumenge besteht aus `A/q` Nebenklassen von `P_ij`, und jede trägt `1 + E(K)` Punkte von `W`.
- **Lemma A** (FT-R): Sei `G_ℓ = |U₀ ∩ ℓ| − 1` über die `A` Geraden `ℓ ⊂ H` der Richtung `ν ∈ D`. Dann `Σ_ℓ G_ℓ² ≤ τ := (q−1)δ + u`.
  - Beweis: `Σ_{ℓ≠∅}(c_ℓ − 1)² ≤ (q−1)(δ − u + μ)` mit `μ` leeren Geraden. Jede leere Gerade ist `H ∩ K` für eine Nebenklasse `K` von `P_ij` mit Ausreißer, also `μ ≤ u`.
- **Lemma B** (FT-R): Für jedes Paar ist `Σ_K (R(K) − 1)₊ + Σ_{K: R(K)≥1} |U₀ ∩ K| ≤ δ`. Dabei ist `R(K) = |O ∩ K|`.
  - Beweis: `E(K) ≥ R(K) − 1 + |U₀ ∩ K|`, falls `R(K) ≥ 1`.
- **m-Identität**: `Σ_{f≠0} m(f)X₀(f) = Σ_ν (A·Σ_ℓ G_ℓ² − (A − N₀)²) ≤ A·k·τ`.
  - Beweis: Parseval auf `H/ν`, Größe `A`. Das ist FT (6) in robuster Form, im Code exakt geprüft.
- **FT-R (a)**: Mit `m ≥ 1` folgt `qA·S₀ ≤ Akτ`, also `k ≥ q·S₀/τ`.

**Elementare Abschätzungen im Fenster.**
- `τ ≤ (q−1)C₀A/q² + CA/q ≤ D₀·A/q`.
- `S₀ ≥ σ·A` mit `σ := 1 − (1+C)/q`.
  - `N ↦ N(1 − N/(qA))` ist konkav auf `[A − u, A + δ]`.
  - Am linken Rand gilt `≥ (A−u)(1 − 1/q) ≥ A(1−C/q)(1−1/q) ≥ σA`.
  - Am rechten Rand gilt `≥ A(1−1/q)`, weil `δ ≤ (q−2)A`.
- Daraus `k ≥ k₀ := q²σ/D₀`.

---

## 2. Beweise

### 2.1 Vorbemerkung zur Herkunft

Neu in diesem Dokument:
- Lemma T, Satz P, Satz R und die Korollare
- die Schichtform in Rang 6
- Satz FL
- Lemma U
- die Lokalisierung von §3

Übernommen:
- Lemma A, Lemma B und FT-R (a) aus FT-R (Fable)
- die H-R-Struktur aus MOONSHOT (ChatGPT)
- Lemma KL und Z7 aus Fable
- die Prüffamilie aus Fable FT_STOERUNG §3
- Qvists Satz über Tangenten an Ovale (Literatur)

### 2.2 Lemma T (tomographische Starrheit)

**Aussage.** Sei `f ≠ 0` und `β ∈ B(f)`. Setze `O_{f,β}(c) := |{w ∈ O : g_{f,β}(w) = c}|`. Dann gibt es `e_β : F_q → Z_{≥0}` mit `Σ_c e_β(c) = δ` und

`O_{f,β}(c) = A/q + e_β(c) − U_f(c)` für alle `c`.

Insbesondere gilt für `β, β' ∈ B(f)`: `O_{f,β} − O_{f,β'} = e_β − e_{β'}` und `‖O_{f,β} − O_{f,β'}‖₁ ≤ 2δ`.

**Beweis.**
- `g = g_{f,β}` liegt in `P_ij^⊥` für ein Paar mit `f(c_i) = f(c_j) = β`.
- Nach Lemma 1 ist `|W ∩ g^{-1}(c)| = A/q + e_β(c)`.
- Auf `H` ist `g = f`, also `|U₀ ∩ g^{-1}(c)| = U_f(c)`. Dieser Anteil hängt nicht von `β` ab.
- Abziehen gibt die Behauptung. □

**Inhalt.** Für jede Form, die auf den Spalten zwei Kollisionswerte hat, sehen die Ausreißer in zwei verschiedenen „Scherrichtungen" bis auf `2δ` dasselbe Profil. Satz P nutzt das nicht. Es ist der Ansatzpunkt für §5 (1).

### 2.3 Satz P (Paarebenen-Ungleichung)

**Aussage.** Für jedes zulässige `W`, in jedem Rang `r ≥ 3`, gilt mit `n_ij := |{Nebenklassen K von P_ij : R(K) ≥ 1}|`

(★) `Σ_{f≠0} N(f)·(√X₀(f) − 2δ)₊² ≤ Σ_{i<j} (A·n_ij − n_ij²) ≤ binom(q+1,2)·A·u`.

**Beweis.**
1. Fixiere `i<j`. Schreibe `R = ι + ζ` auf `V/P_ij` (Größe `A`), mit `ι = 1_{R≥1}` und `ζ = (R−1)₊`. Nach Lemma B ist `Σζ ≤ δ`, also `|ζ̂(g)| ≤ δ`.
2. Sei `g ∈ P_ij^⊥ ∖ 0` und `f = g|_H ≠ 0`. Wegen `W = U₀ ⊔ O` und `g|_H = f` gilt
   - `Û₀(f) = Ŵ(g) − Ô(g) = Ŵ(g) − ι̂(g) − ζ̂(g)`.
   - Hier ist `Ô(g) = Σ_K R(K)χ(g(K))`.
3. Mit `|Ŵ(g)| ≤ δ` (Lemma 1) folgt `|ι̂(g)| ≥ √X₀(f) − 2δ`.
4. Parseval auf `V/P_ij` gibt `Σ_{g ∈ P_ij^⊥} |ι̂(g)|² = A·Σι² = A·n_ij`. Ohne `g = 0` bleibt `A·n_ij − n_ij²`.
5. Die Paare `(i<j, g ∈ P_ij^⊥∖0)` entsprechen bijektiv den Paaren `(f ≠ 0, i<j mit f(c_i) = f(c_j))`, über `g = g_{f, f(c_i)}`. Die linke Seite ist also `Σ_{f≠0} N(f)·(√X₀ − 2δ)₊²`.
6. `n_ij ≤ u`. □

**Klassenform** (im Code exakt geprüft): `√Y₀([f]) ≤ 2√(q−1)·δ + √Y_ι([g])` je Klasse und kollidierendem Paar. Dabei ist `Y_ι` die Klassenenergie von `ι`. Grund: `Σ_{t≠0}|Ê(tg)|² = qΣe² − δ² ≤ (q−1)δ²`, ebenso für `ζ`.

**Vergleich.**
- H-R zerlegt `Ô(g)` nach Schichten.
- Satz P zerlegt `Ô(g)` nach den Nebenklassen von `P_ij`. Die Fourier-Masse der Ausreißer wird dabei über alle `binom(q+1,2)` Paarebenen je einmal abgerechnet, und zwar mit dem Indikator `ι`, nicht mit `R`. Daher der Faktor `A·u` statt `ℓ·qA·u`.

### 2.4 Satz R (robuste Lokalisierung)

**Konstanten.**
- `h ≥ 1` mit `h·D₀ < q·σ`.
- `λ_h := σ − (q+1)·D₀/(2qh)`
- `γ_h := D₀ / (σ·(1 − hD₀/(qσ))²)`
- `θ := (A/q⁵)^{1/2} = q^{(d−6)/2} = q^{(r−7)/2}`

**Aussage.** Im Fenster gilt, falls `λ_h > 0`:

`u ≥ (2A/(q+1)) · [λ_h − 4C₀·θ·√(γ_h λ_h)]`.

Ist die Klammer `≤ 0`, so sagt die Aussage nichts.

**Beweis.** Sei `J_h = {f ≠ 0 : m(f) < h}`.

1. **Masse auf `J_h`.**
   - Nach der m-Identität und Markov ist `Σ_{m(f)≥h} X₀ ≤ Akτ/h ≤ (q+1)D₀A²/(2h)`. Dabei werden `k ≤ q(q+1)/2` und `τ ≤ D₀A/q` benutzt.
   - Also `Σ_{J_h} X₀ ≥ qA·S₀ − (q+1)D₀A²/(2h) ≥ qA²·λ_h`.
2. **Größe von `J_h`.**
   - Für zufälliges `f ∈ H*` (gleichverteilt, `qA` Formen) sind die Ereignisse `f(ν) = 0` für verschiedene `ν` paarweise unabhängig mit Wahrscheinlichkeit `1/q`.
   - Also `E m = k/q` und `Var m = k(q−1)/q²`.
   - Tschebyschow gibt `|J_h| ≤ qA · k(q−1)/(k − qh)²`.
   - Der Ausdruck fällt in `k` für `k > qh`, und `k ≥ k₀ = q²σ/D₀ > qh`.
   - Einsetzen von `k₀`: `|J_h| ≤ A·(1 − 1/q)·D₀/(σ(1 − hD₀/(qσ))²) ≤ A·γ_h`.
3. **Einsetzen in (★).**
   - `N(f) ≥ 1`, und für `a ≥ 0` gilt `(a − 2δ)₊² ≥ a² − 4δa`.
   - Mit Cauchy–Schwarz auf `J_h`, `S_J := Σ_{J_h} X₀`:
     - `binom(q+1,2)·A·u ≥ S_J − 4δ√(|J_h| S_J)`.
   - Die Funktion `s ↦ s − a√s` mit `a = 4δ√(Aγ_h)` steigt für `√s ≥ a/2`.
   - Bei positiver Klammer gilt `√(qA²λ_h) > 4C₀θ√γ_h·A√q ≥ a/2`, also ist `S_J ≥ qA²λ_h` einsetzbar.
   - Mit `δ ≤ C₀A/q²` wird `4δ√(Aγ_h·qA²λ_h) ≤ qA²·4C₀θ√(γ_hλ_h)`.
   - Teilen durch `q(q+1)A/2` gibt die Behauptung. □

**Asymptotik.**
- Wähle `h = ⌈√q⌉`. Dann `λ_h ≥ 1 − (1+C)/q − D₀(q+1)/(2q√q)` und `γ_h → D₀`.
- Rang 4, 5, 6 (`θ ≤ q^{−1/2}`): die Klammer ist `1 − O((1 + D₀ + C₀√D₀)/√q)`, also `u ≥ (2 − o(1))·A/q`. Das `o(1)` hängt nur von `C₀, C` ab.
- Rang 7 (`θ = 1`): die Klammer strebt gegen `1 − 4C₀√D₀` (§2.7).

**Zahlen** (Code, Anzeige, abgerundet):
- Rang 6, `C₀ = C = 1`: `u/(A/q) ≥ 1,7886` bei `q = 10⁴`, `≥ 1,9554` bei `q = 10⁶`.
- Rang 6, `C₀ = 2`, `C = 1,9`, `q = 10⁸`: `≥ 1,9838 > C`.
- Bei `q ≤ 7` ist die Schranke leer. Der Code prüft dort nur (★), nicht Satz R.

### 2.5 Korollar R5 (ohne Lokalisierung)

**Aussage.** Im Fenster gilt in jedem Rang

`u ≥ (2/(q+1))·(S₀ − 4δ√S₀) ≥ (2A/(q+1))·(σ − 4C₀·q^{(r−6)/2}·√σ)`,

sofern `√(σA) ≥ 2δ`.

**Beweis.**
- (★) über alle `f ≠ 0`, `N ≥ 1`, Cauchy–Schwarz mit `qA` Formen: `Σ√X₀ ≤ qA√S₀`.
- Also `binom(q+1,2)·A·u ≥ qA(S₀ − 4δ√S₀)`.
- `s ↦ s − 4δ√s` steigt für `√s ≥ 2δ`.
- `4δ√(σA)/A ≤ 4C₀√σ·q^{(d−5)/2}`. □

**Folgerung.** In Rang 5 ist das `u ≥ (2A/(q+1))·σ·(1 − 4C₀/√(σq))`, explizit und ohne Markov. In Rang 6 ist die Korrektur `4C₀√σ` nicht klein. Dort braucht man Satz R.

### 2.6 Korollare: KV-L und Prüffamilie

**Korollar KV-L (periodisch-linear, Rang ≤ 6).**
- Seien `C₀ > 0` und `0 ≤ C₁ < 2` fest.
- Für `q ≥ q₀(C₀, C₁)` gibt es kein zulässiges `W` mit `δ ≤ C₀A/q²` und `u ≤ C₁A/q`.
- Explizit genügt `(2q/(q+1))·[λ_h − 4C₀θ√(γ_hλ_h)] > C₁` für ein zulässiges `h`. Mit `h = ⌈√q⌉` gilt das für große `q`.
- KV-L mit Spaltenhülle und `P ⊆ L` hat `u ≤ C₁A/q` (Gegenlese FTR §3). Diese Konfigurationen sind also in Rang ≤ 6 ausgeschlossen.
- In der Kette KV-L ⇒ Z ist `C₁ = 7C₀`. Ausgeschlossen ist dann `C₀ < 2/7`.

**Korollar Prüffamilie.**
- Fables Familie `O ⊆ (x₀ + Π) ∖ H`, `dim Π = r − 3`, `Π ⊄ H`, hat `u ≤ (1 − 1/q)·A/q`.
- Nach Satz R ist das in Rang 4–6 für jedes `C₀` und `q ≥ q₀(C₀)` ausgeschlossen, mit beliebigem `U₀`.
- Allgemeiner gilt das für jede Ausreißermenge mit `u ≤ (2 − η)A/q`, `η > 0` fest.
- Fables Skizze (FT_STOERUNG §3) schloss die Familie in Rang 6 nur für `C₀ < 0,29` aus. Der dort als „nächster Test" genannte Fall (Rang 6, `C₀ ≥ 0,3`) ist hiermit erledigt.

### 2.7 Rang 7, robust (kleine Konstanten)

**Aussage.**
- Rang 7, also `θ = 1`.
- Mit `h → ∞` und `h = o(q)` gilt `λ_h → 1` und `γ_h → D₀`.
- Ist `2(1 − 4C₀√(C₀ + C)) > C`, so gibt es für `q ≥ q₀(C₀, C)` kein zulässiges `W` im Fenster.

**Schwellen** (exakte Bisektion in `Fraction` auf die quadrierte Bedingung `(2 − C)² > 64C₀²(C₀+C)` mit `C < 2`, abgerundet):

| `C` | Ausschluss für `C₀ ≤` |
|---|---|
| `7C₀` (KV-L ⇒ Z) | 0,131525 |
| 0 | 0,396850 |
| 0,5 | 0,220841 |
| 1 | 0,118208 |
| 1,5 | 0,050198 |
| 1,9 | 0,009046 |

Für `C = 0` ist das schwächer als Z7, das `u = 0` für jedes `C₀` erledigt.

### 2.8 Schichtform (H-R in Rang 6)

**Aussage.** Im Fenster gilt in jedem Rang

`ℓ·u ≥ A·[λ_h − 2C₀θ√(γ_hλ_h)]`.

**Beweis.**
1. Wähle für `f ≠ 0` ein `β ∈ B(f)` und `g = g_{f,β}`. Dann `Û₀(f) = Ŵ(g) − Ô(g)` und `|Ŵ(g)| ≤ δ`.
2. `Ô(g) = Σ_{z≠0} χ(−βz)·Ô_z(f)`, also `√X₀ − δ ≤ Σ_z |Ô_z(f)|`.
3. Cauchy–Schwarz über die `ℓ` belegten Schichten und Parseval auf `H` geben
   - `Σ_f (Σ_z |Ô_z(f)|)² ≤ ℓ·Σ_z qA·u_z = ℓ·qA·u`.
4. Die linke Seite ist `≥ Σ_{J_h}(√X₀ − δ)₊²`. Wie in §2.4 Schritt 3, mit `2δ` statt `4δ`. □

**Folgerung.**
- In Rang ≤ 6: `ℓ·u ≥ (1 − o(1))·A` für jedes `C₀`, also `ℓ ≥ (1 − o(1))·q/C`.
- H-R (MOONSHOT §2) hatte das in Rang 4/5. In Rang 6 hatte H-R nur `C₀ < 1` (FT_STOERUNG §2).

### 2.9 Satz FL (flache Ausreißer, jeder Rang)

**Voraussetzungen.**
- `d ≥ 3`.
- `Π ≤ V` mit `dim Π = d − 2`, `Π ⊄ H`, `Π ∩ P_ij = 0` für alle `i<j`.
- `Z = x₀ + Π` und `W ⊇ Z ∖ H`. `W` ist zulässig und sonst beliebig, weitere Ausreißer sind erlaubt.

Lemma B erzwingt `Π ∩ P_ij = 0` im Fenster (Fable FT_STOERUNG §3). Hier wird es vorausgesetzt.

**Bezeichnungen.**
- `μ_k` := Bild von `λ_k` in `V/Π ≅ F_q³`.
- `M = {[μ_k]} ⊂ PG(2,q)`. Diese `q+1` Punkte sind verschieden, weil `Π ∩ P_kl = 0`.
- Für `ν ∈ D` sei `p(ν)` das Bild von `(0, ν)` in `PG(2,q)`. Es ist definiert, weil `(0, c_k − c_l) ∈ P_kl`.
- `s(ν)` := Anzahl der Sekanten von `M` durch `p(ν)`, und `s̄ := (1/k)Σ_ν s(ν)`.
- `ε := |Z ∩ H| + δ = A/q² + δ`.

**Aussage.** `(N₀ − qε)₊² · s̄ ≤ (q−1)·A·τ`.

Im Fenster folgt `s̄ · (1 − (1+D₀)/q)² ≤ D₀(1 − 1/q)`.

**Beweis.**
1. **Lochhyperebenen.**
   - Für eine Sekante `ℓ = ⟨[μ_i],[μ_j]⟩` ist `x₀ + Π + P_ij` eine affine Hyperebene von `V`.
   - Sei `ψ_ij` die zugehörige Form: `ψ_ij(y) = det(μ_i, μ_j, ȳ)` auf `V/Π`.
   - `K_ij := (Z + P_ij) ∩ H = {x : φ_ij(x) = ψ_ij(x₀)}` mit `φ_ij = ψ_ij|_H ≠ 0`.
   - `Z + P_ij` ist die direkte Summe, `|Z| = A/q`. Jede der `A/q` Nebenklassen von `P_ij` darin enthält genau einen Punkt von `Z`.
   - Liegt dieser Punkt in `Z ∖ H ⊆ W`, so ist jeder Punkt von `U₀` in der Nebenklasse Überschuss.
   - Sonst trägt sie höchstens `1 + E(K)` Punkte von `U₀`.
   - Also `|U₀ ∩ K_ij| ≤ |Z ∩ H| + δ = ε`.
2. **Verschiedene Sekanten geben verschiedene Paare `([φ], Niveau)`.**
   - Zwei verschiedene affine Hyperebenen durch `Z` mit gleichem Schnitt `K` mit `H` enthielten beide `aff(K ∪ Z)`.
   - Dieser Raum hat Dimension `d`, weil `Z ⊄ H`. Widerspruch.
3. **Klassenenergie.**
   - Hat die Klasse `[φ]` genau `e ≥ 1` Lochniveaus mit je `≤ ε` Punkten, so ist jede Abweichung dort `≥ N₀/q − ε`.
   - Die übrigen Niveaus gleichen die Summe aus. Also
     - `Y₀([φ]) = qΣ_a(U_φ(a) − N₀/q)² ≥ e(N₀ − qε)₊²/(q − e) ≥ e·(N₀ − qε)₊²/(q−1)`.
4. **`m` über die Sekanten.**
   - `φ_ℓ(ν) = 0` genau dann, wenn `p(ν) ∈ ℓ`.
   - Also `Σ_{Sekanten ℓ} m(φ_ℓ) = Σ_ν s(ν) = k·s̄`.
5. **Zusammensetzen.**
   - Mit der m-Identität auf Klassenebene, `Σ_{[f]} m·Y₀ + k(δ−u)² = A·Σ_νΣ_ℓ G_ℓ² ≤ Akτ`, folgt
     - `(N₀ − qε)₊²/(q−1) · k·s̄ ≤ Akτ`.
   - Die zweite Form folgt mit `N₀ − qε ≥ A(1 − (1 + C₀ + C)/q)` und `τ ≤ D₀A/q`. □

**Bogen-Fall.**
- Ist `M` ein `(q+1)`-Bogen, so ist `p(ν) ∉ M`. Denn `p(ν_kl)` liegt auf der Sekante `[μ_k][μ_l]`, ist verschieden von beiden Punkten, und ein Bogen hat höchstens zwei Punkte auf einer Geraden.
- Nach Qvist (Literatur) liegt ein Punkt außerhalb eines Ovals für ungerades `q` auf 0 oder 2 Tangenten. Für gerades `q` gehen alle Tangenten durch den Nukleus. `p(ν)` liegt auf einer Sekante, ist also nicht der Nukleus, und liegt deshalb auf genau einer Tangente.
- Mit `2s + t = q + 1` folgt `s(ν) ≥ (q−1)/2`.
- Also gilt im Fenster `(q−1)(1 − (1+D₀)/q)² ≤ 2D₀(1 − 1/q)`, d. h. `(q − 1 − D₀)² ≤ 2qD₀`.
- Für `(q − 1 − D₀)² > 2qD₀` ist der Fall **in jedem Rang ≥ 4 ausgeschlossen**. Aufgelöst: `q > 1 + 2D₀ + √(3D₀² + 2D₀)`.

**Code.**
- Geprüft wird `|U₀ ∩ K_ij| ≤ |Z ∩ H| + δ` für alle Paare, außerdem die Klassenschranke und `Σ m·Y₀ ≤ Akτ`.
- Ebenfalls geprüft: die Identität `Σ_K m(φ_K) = Σ_ν s(ν)` aus Schritt 4 und, bei Bogen-Lage, `s(ν) ≥ (q−1)/2`.
- 18 Flats mit `q = 3, 4, 5, 7` in Rang 4/5, alle bestanden.
- Bogen-Lage trat nur dreimal auf, alle bei `q = 3`. Dort ist `s ≥ (q−1)/2 = 1` trivial. Die Bogen-Folgerung ist für `q ≥ 4` also bewiesen, aber nicht an Beispielen geprüft.

### 2.10 Lemma U (Bedingung 4 und Unabhängigkeit)

**Aussage.**
- Sei `Σ(O) := {x − z·c_i : zv + x ∈ O, 0 ≤ i ≤ q}`, die Scherpunkte.
- Dann `|Σ(O)| ≤ (q+1)u` und `|U₀ ∩ Σ(O)| ≤ (q+1)δ`.

**Beweis.**
- Die erste Ungleichung ist trivial.
- Für festes `i` und ein `j ≠ i` ist `(0, x − zc_i) = w − zλ_i ∈ w + P_ij`. Der Scherpunkt liegt also in einer Nebenklasse von `P_ij` mit Ausreißer `w`.
- Nach Lemma B liegen höchstens `δ` Punkte von `U₀` in solchen Nebenklassen.
- Vereinigung über `i`. □

**Einordnung.**
- Fable (FT_STOERUNG §4) leitet aus Bedingung 4 von KV-L ab: Die Scherpunkte sind höchstens `C₁A`, und `|U₀ ∩ Σ(O)| + u ≤ C₁A/q`.
- Lemma U liefert beides bis auf Konstanten aus der Zulässigkeit allein, denn `(q+1)δ ≤ (1 + 1/q)C₀A/q`.
- Bedingung 2 (Unabhängigkeit von `P`) ist für `P` in einer linearen lateinischen Hülle automatisch (Fable, ebd.).
- **Folgerung für den Auftrag:** In der periodisch-linearen Klasse ist die Unabhängigkeit von `P` kein Hebel. Sie kann nur bei nichtlinearem `P` etwas leisten. Das habe ich nicht untersucht.

---

## 3. Wo es hängt (Skizzen, keine Beweise)

### 3.1 Die Schranke `C₁ = 2`

Satz P verliert an drei Stellen:
- `N(f) ≥ 1`
- `n_ij ≤ u`
- `A·n − n² ≤ A·n`

Gleichheit verlangt dreierlei:
- (a) Die Energie `X₀` sitzt auf Formen mit genau einer Kollision auf den Spalten.
- (b) Für jedes Paar liegen die Ausreißer in verschiedenen Nebenklassen.
- (c) `|ι̂|` ist auf den kollidierenden Fortsetzungen konzentriert.

Zwei disjunkte transversale Flats haben `u = 2(1 − 1/q)A/q` und erfüllen (b) bis auf `O(A/q²)`. Sie liegen genau auf der Schranke.

**Skizze.** Ich habe eine Rechnung zweiter Ordnung mit der Hyperebenen-Identität `Σ_{[f],a}(U_f(a) − N₀/q)² = AN₀ − N₀²/q` gemacht, in der die Lochklassen beider Flats eingesetzt sind. Sie gibt keinen Widerspruch zu zwei Flats. Ausgeschrieben habe ich sie nicht. Sie ist kein Beleg.

**Warum die m-Identität nicht hilft.**
- m-Identität und Satz P sind beides **obere** Schranken an gewichtete Energiesummen.
- Die m-Identität gibt `Σ mX₀ ≤ Akτ`. Der `X₀`-gewichtete Mittelwert von `m` ist also `≤ (1 + o(1))D₀/2`.
- Satz P gibt `Σ N·(√X₀ − 2δ)₊² ≤ binom(q+1,2)·Au`.
- Kombiniert ergibt das keinen Widerspruch.

**Was fehlt.**
- Eine **untere** Schranke `Σ N(f)X₀(f) ≥ (1 + η)ΣX₀`, die die Energie von den Formen mit `N = 1` wegdrängt. Jedes feste `η > 0` verschiebt die Schranke auf `C₁ = 2(1 + η)`.
- Für alle `C₁` braucht man den gewichteten Mittelwert `N̄ → ∞`.
- Das ist dieselbe Art Aussage wie die offene Frage Nr. 79 in Rang 7 (`E[X·1_{m<h}]`), jetzt mit `N` statt `m` und schon in Rang 5/6.

### 3.2 Flats mit Nicht-Bogen-Lage

- Satz FL braucht `s̄ > D₀(1 + o(1))`.
- Beispiel: `M` = `q` Punkte auf einer Geraden `L` plus ein Punkt `p`.
  - Für Richtungen aus Paaren in `L` liegt `p(ν)` auf `L`, und `s(ν) ≤ 2`.
  - Für Richtungen aus Paaren `(p, x)` ist `s(ν) = 1`.
  - Also `s̄ ≤ 2`, und FL greift nicht.
- In Rang ≤ 6 ist ein einzelner Flat trotzdem durch Satz R erledigt, weil `u < 2A/q`.
- Offen bleiben: ein einzelner Nicht-Bogen-Flat in Rang ≥ 7, und zwei oder mehr Nicht-Bogen-Flats in Rang 5/6.

### 3.3 Robustes Z7

**Wo Z7 an der exakten Hülle hängt.**
- Z7 benutzt Lemma KL: `h_a ≥ 0` und damit `X ≤ δ²`.
- Das gilt, weil jede Niveauhyperebene einer Form Vereinigung voller `ν`-Geraden ist und jede Gerade mindestens einen Punkt trägt.

**Was Ausreißer daran ändern.**
- Mit Ausreißern dürfen Geraden in `H` leer sein. Es entstehen Lochhyperebenen mit `h_a ≈ −A/q` (Satz FL, Schritt 1).
- Für die betroffenen Klassen ist `Y₀ ≈ A²/q ≫ δ²`.
- Satz P beschränkt die gesamte Lochenergie durch `binom(q+1,2)·A·u ≤ (q+1)CA²/2`. In Rang 7 ist das `Θ(q^{11})`.
- Lemma AX arbeitet mit dem Budget `3C₀^{3/2}q^{21/2}` je projektivem Punkt.

**Nicht entschieden:** ob sich die Ausreißerenergie auf die Mengen `J_N ∩ a^⊥` aus Z7 verteilen kann. Eine robuste Fassung von Lemma KL mit Lochklassen habe ich nicht.

---

## 4. Code und Rohdaten

- **Skript:** [`scripts/fernziel/zt_robust/zt_robust.py`](../../../scripts/fernziel/zt_robust/zt_robust.py). Nur Standardbibliothek, Seed `20261213`.
- **Rohausgabe:** [`zt_robust_out.txt`](../../../scripts/fernziel/zt_robust/zt_robust_out.txt), unverändert.
- **Aufruf:** `python3 -I scripts/fernziel/zt_robust/zt_robust.py > scripts/fernziel/zt_robust/zt_robust_out.txt`. Laufzeit etwa 4 s auf 1 Kern.
- **SHA-256:**
  - Skript `97e25d3c247bc1ef05b7791c9a194ebe9aa95737c69eab72b3549922838c9cee`
  - Ausgabe `0d0778ff6f0d91eaaa4896a201be02e31dcc5f45dda807d1b15ed4fe7b9036df`
  - Ein zweiter Lauf gab dieselbe Ausgabe.

**Konfigurationen.**
- Sechs Zellen `(q, r) ∈ {(3,4), (4,4), (5,4), (7,4), (4,5), (5,5)}` mit zufälliger Spaltenlage.
- Je fünf Bauarten, jeweils mit Greedy-Vervollständigung:
  - **E:** exakte Hülle
  - **Z1:** ein transversaler `(r−3)`-Flat (Prüffamilie)
  - **Z2:** zwei Flats
  - **R:** `A/q` zufällige Ausreißer
  - **G:** Greedy frei in `V`
- Dazu die H-R-Zeugen W3 (`q = 3`) und W4 (`q = 4`), je ohne und mit einer Zusatzschicht.
- Zusammen 34 Konfigurationen. Alle Prüfungen bestanden, 275 PASS-Zeilen.

**Exakt geprüft** (ganzzahlig bzw. `Fraction`; Wurzelvergleiche durch exakte Quadrierung):
1. Zulässigkeit, Lemma 1 (`e ≥ 0`, `Σe = δ`), Lemma B.
2. `m(f) ≥ 1` für alle `f ≠ 0`, die Tschebyschow-Schranke für `|J_h|` (bei diesen `k` nur `h = 1`, also trivial), Lemma A und die m-Identität `Σ_{[f]} m·Y₀ + k(δ−u)² = A·Σ_νΣG²`.
3. Die Hyperebenen-Identität `Σ_{[f],a}(U_f(a) − N₀/q)² = AN₀ − N₀²/q`.
4. Lemma T: Profilidentität und `ℓ¹ ≤ 2δ` für alle `(f; β, β')`.
5. Satz P:
   - Klassenform für alle `q`.
   - Einzelform für `q = 3` (Eisenstein-Norm `x² − xy + y²`) und `q = 4` (Spurcharakter, reell).
   - Die Summenidentität `Σ Y_ι = Σ_ij (An_ij − n_ij²)`.
6. Lemma U.
7. Satz FL: Lochschranke, Klassenschranke, `Σm·Y₀ ≤ Akτ`, `Σ_K m(φ_K) = Σ_ν s(ν)`, Bogentest für `M`.

**Nur angezeigt** (Gleitkomma, abgerundet): die Schranke aus Satz R für große `q` und die Rang-7-Schwellen. Die Schwellen sind exakt per Bisektion in `Fraction` bestimmt und abgerundet ausgegeben.

**Beleggrenze.**
- Der Code ist keine Suche nach Gegenmodellen und prüft keine Asymptotik.
- Bei `q ≤ 7` liegt keine Konfiguration im Fenster: `δ` ist von der Ordnung `A/q` bis `A`.
- Nebenbefund Lauf G, `q = 3`, Rang 4: zulässiges `W` mit `δ = 0` und `u = 6 = (1 − 1/q)A`, eine perfekte Transversale. Das zeigt, dass die Fensterbedingung `u ≤ CA/q` wesentlich ist.

---

## 5. Was als Nächstes zu versuchen ist

1. **Gewichtete Satz-P-Schranke.**
   - Zeigen, dass `X₀`-Masse nicht nur auf Formen mit `N(f) = 1` liegen kann.
   - Ansatz: Lemma T. Formen mit `b_f ≥ 2` zwingen gleiche Ausreißerprofile in zwei Scherrichtungen.
   - Ziel: zuerst `η > 0` fest (Schranke `2 + 2η`), dann `N̄ → ∞`.
2. **Zwei Flats, exakt.**
   - Rang 5, `q = 5, 7`: das minimale `δ` bei zwei vorgegebenen transversalen Flats mit Nicht-Bogen-`M` rechnen. Ganzzahliges Programm über `U₀ ⊆ H`, `|H| = q⁴`.
   - Prüft, ob §3.1 eine echte oder nur eine methodische Schranke ist.
3. **Rang 7 robust.**
   - Lemma KL mit Lochklassen. Die Klassen `[φ]` mit Löchern sind nach FL höchstens `binom(q+1,2)` je Flat.
   - Prüfen, ob Satz P ihre Gesamtenergie unter das Budget von Lemma AX drückt.
4. **Gegenlese** von Satz P, Satz R und Satz FL. Tragende Stellen:
   - Schritt 5 von Satz P: die Bijektion `(i<j, g) ↔ (f, kollidierendes Paar)`.
   - §2.4 Schritt 2: die paarweise Unabhängigkeit und die Monotonie in `k`.
   - §2.9 Schritt 1: die Nebenklassenzählung und `ε = |Z∩H| + δ`.
5. **Nichtlineares `P`:** die einzige Stelle, an der die Unabhängigkeit aus KV-L noch etwas leisten kann (Lemma U).
