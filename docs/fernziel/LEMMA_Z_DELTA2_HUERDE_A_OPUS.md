Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z, Korang 4, δ = 2: Hürde A und Hürde B geschlossen

30.12.2026 · Claude Code (Opus) · Lesestand `1d001dc` (nach #879) · Auftrag: Hürde A aus [Nachtrag 366](LEMMA_Z_KORANG4_DELTA2_OPUS.md) (Zeile 6) schließen, danach Hürde B (Zeile 7). Rechnungen: [`scripts/fernziel/lemma_z_delta2_huerde_a/`](../../scripts/fernziel/lemma_z_delta2_huerde_a/). `RUN_LOG`, `THEOREMS`, `STATUS` nicht angefasst.

---

## 0. Ergebnis zuerst

**Beide Hürden sind geschlossen.** Zusammen mit 366 folgt Satz H bei Überschuss 2 für alle Primzahlen `p ≥ 17`:

**Satz H₂.** Sei `p ≥ 17` prim, `k_a = (1, a, a², a³)` und `W` eine W-Schicht mit Überschuss 2. Dann gilt `z₁ ≠ z₂`, beide liegen in `W`, und `W ∖ {z₁, z₂}` ist eine sichere affine 2-Fläche. Insbesondere ist `τ_W = 2`.

Für den Ausschluss der reinen 2-Phantome wird Literaturinput Z nicht mehr gebraucht; der Schritt §5.6 von 366 entfällt. Z geht nur noch über Satz H bei δ ≤ 1 ein (nicht reine Fälle, 366 §3).

| # | Aussage | Belegart | Geltung |
|---|---|---|---|
| 1 | **Lemma N (Nullebene).** Hat eine freie Form `u ∈ H_c` das Minimalprofil `1 + e_{t₁} − e_{t₂}` und ist `V(u) ≢ 0 mod k_c`, so enthält die Ebene `{u = t₂}` der Projektion einen Punkt negativer Masse (§2.3). | Handbeweis C | jedes p |
| 2 | **Radon-Identität.** `Σ_{u frei} (ν_{u(x)}(u) − 1) = p·m_c(x) − 1` für jeden Punkt `x` der Projektion (§2.1). | Handbeweis C; Rechnung an Zufallsgewichten (`p = 5, 7`) und an gebauten Schichten (`p = 13, 17`) | jedes p |
| 3 | **Explizite Formeln** auf `H_c`: `N_c = D/(g₀g₂)`, `∇N_c = N_c·Ψ` mit geschlossenem `Ψ`; Ausnahmemenge `Z` mit `\|Z\| ≤ p + 2` und `≤ 4` Punkten auf jeder Geraden; `φ_c ≤ (p+3)/2`; Schranke `(9p−7)/2` für die Zeugenmenge `G′` (§2.4). | Handbeweis C; Rechnung exakt `p ≤ 23` bzw. `≤ 29` | `p ≥ 7` |
| 4 | **Satz A (Hürde A).** Im Fall C (`z₁ ≠ z₂ ∉ W`) gilt `ℓ_c = 0` für jede Spalte `c ≠ c₀`, gleich welches `τ_c` (§3). | Handbeweis C für `p ≥ 23`; für `p = 17, 19` exakte Rechnung über alle `ℓ` und alle `η` (Gegenprobe `p = 23, 29`) | `p ≥ 17` |
| 5 | **Folgerung:** Reine 2-Phantome mit `z₁ ≠ z₂` gibt es nicht (Satz A gegen Satz C₂ aus 366). | Handbeweis C | `p ≥ 17` |
| 6 | **Satz B₁.** Im Fall D′ (`z₁ = z₂ ∉ W`) gilt `ℓ_c = 0` für **alle** Spalten. Nach Lemma R (366) folgt `V ≡ 0` (§4.1). | Handbeweis C; exakte Rechnung bestätigt `p = 13, …, 29` | `p ≥ 17` |
| 7 | **Satz B₂.** Fall D′ mit `V ≡ 0` ist unmöglich. Jedes `W ∩ U_ab` besteht aus drei Punkten auf **einer** Geraden durch `z`. Diese `C(p,2)` Geraden sind paarweise verschieden, also `\|W\| ≥ 3p(p−1)/2 > p² + 2` (§4.2). | Handbeweis C; Hilfslemmata (d), (e) gerechnet für `p = 5, 7, 11` | `p ≥ 5` (unter den Voraussetzungen von 366) |
| 8 | **Satz H₂** wie oben | Handbeweis C aus 1–7, 366 (§3, §5) und Nr. 435 (Literaturinput Z, nur für δ ≤ 1) | `p ≥ 17` |
| 9 | **Orientierung `p = 13, 17`.** Gebaute δ = 2-Schichten (sichere Fläche + 2 Punkte) haben keine Defektspalte. Es gilt `τ_c = 2`, und das ganze Spaltenbudget `p² − p` liegt auf einer Form. Bei `p = 13` schließt die Zählung von Satz A im Fall τ = 0 für zwei `ℓ`-Bahnen **nicht** (Rest −3). | Rechnung exakt | wie genannt |

**Zentrale neue Schritte.**
- *Nullebene statt zweiter Projektion.* Eine Ebene mit Masse 0 und von null verschiedener Vektorsumme muss einen negativen Punkt treffen. Im Minimalprofil ist das die Ebene `{u = t₂}`. Damit sitzt fast jede der rund `p²/2` freien Formen mit `ℓ_c(u) ≠ 0` auf einem der höchstens zwei negativen Punkte.
- *Radon-Zählung an den negativen Punkten.* In der Ebenensumme durch einen negativen Punkt `y` haben nur die freien Formen Gewicht, denn die nicht freien sind konstant (das sind die `p − 1` Kegelschnittrichtungen). Die Summe ist `p·m(y) − 1 ≥ −2p − 1`. Wenn fast alle freien Formen dort `−1` beitragen, ist das unmöglich. Übrig bleibt im Fall τ = 0 die Menge `G`: Formen, deren Plus- und Minusebene genau `y₁` und `y₂` enthalten.
- *Polynomschluss für `G`.* Auf `G` gilt `Φ(u) = t₁ − t₂ = ±u(y₁ − y₂)`, also `ℓ·D = ±η·g₀g₂` mit der irreduziblen Diskriminante `D`. Auf jeder Geraden durch `{ℓ = η = 0}` hat das höchstens 4 Lösungen. Also ist `|G| = O(p)` gegen `p²/2`.
- *Hürde B, zweiter Teil.* Bei `V ≡ 0` sind die Vertreter `h` über `E/U_ab` ein Polynom vom Grad `≤ p − 2`. Das zweite Moment erzwingt dann, dass die drei Punkte von `W ∩ U_ab` mit `z` kollinear sind. Das sind zu viele Punkte.

---

## 1. Modell und was aus 366 benutzt wird

Bezeichnungen wie in 366 §1. `W` ist ein reines 2-Phantom und `μ = 1_W − 1_{z₁} − 1_{z₂}`. Fall C heißt `z₁ ≠ z₂`, Fall D′ heißt `z₁ = z₂`. Wir fixieren eine Spalte `c`, im Fall C mit `c ≠ c₀`. Projiziert wird längs `k_c`:

- `A = E/⟨k_c⟩ ≅ F_p³`, `Y = π_c(W)` (injektiv nach (G)), `y_i = π_c(z_i)`, `m = 1_Y − 1_{y₁} − 1_{y₂}`. Im Fall C ist `y₁ ≠ y₂`, da `c ≠ c₀`.
- Formen auf `A` sind die `u ∈ H_c`. `F` ist die Menge der projektiv freien Formen, `f = |F| = 3 + p(p−1)/2`. Für `u ∈ H_c` und `t ∈ F_p` ist `ν_t(u) = m({u = t})/p`. Die Kosten sind `κ(u) = Σ_t (ν_t(u) − 1)²`.
- `ℓ = ℓ_c` ist der Defekt, eine Linearform auf `H_c`. Ferner `F₀ = {u ∈ F : ℓ(u) = 0}`, `φ = |F₀|` (in 366: `φ_c`) und `F₁ = F ∖ F₀`.

Aus 366 werden genau diese Tatsachen benutzt (dort Handbeweis C, Gegenlese offen):

- **(T)** Lemma T₂: alle `m`-Ebenenmassen sind durch `p` teilbar, `ν_t ∈ Z` (`p ≥ 17`).
- **(K)** Nicht freie Formen `u ∈ H_c ∩ H_b` haben konstantes Profil `ν ≡ 1`.
- **(Φ)** Lemma Φ: `Φ(u) := Σ_t t·ν_t(u) = ℓ(u)·N_c(u)` auf `H_c` mit `N_c(u) = ∏_{b≠c} f_u(b)`.
- **(V)** Lemma K und Stammform: `V̄(u) := V(u) mod k_c = ∇(ℓN_c)(u)`. Jede Ebene `{u = t}` hat die `m`-Vektorsumme `−V̄(u)` (366 §5.1, §5.2).
- **(B)** Budget (345 (3)): `Σ_{[u] ∈ P(H_c)} κ(u) = Σ m² − p`. Im Fall C ist das `2f − 2 − 2τ_c`, im Fall D′ `2f − 4τ_c`.

Satz C₂ (erster Satz), Lemma R und Satz W aus 366 werden nur in §3.4 und §4.1 zitiert.

## 2. Werkzeuge

### 2.1 Radon-Identität

Für jeden Punkt `x ∈ A` gilt `Σ_{Π ∋ x} m(Π) = p²·m(x) + (p+1)·Σm`. Summiert wird über die `p² + p + 1` Ebenen durch `x`. Mit `Σm = p²` und `α_u(x) := ν_{u(x)}(u) − 1` folgt

```
Σ_{[u] ∈ P(H_c)} α_u(x) = p·m(x) − 1.                                               (2.1)
```

Nach (K) tragen nur freie Formen bei. Die Summe läuft also über `F`.

### 2.2 Buchhaltung der Ausnahmen

`κ(u)` ist gerade, denn `κ ≡ Σ(ν_t − 1) = 0 mod 2`. Für `u ∈ F₁` ist `Φ(u) ≠ 0` (der Faktor `N_c` verschwindet auf freien Formen nicht), also ist das Profil nicht konstant und `κ ≥ 2`. Wir setzen

- `S = {u ∈ F₁ : κ(u) = 2}`. Hier ist das Profil `1 + e_{t₁} − e_{t₂}` mit `t₁ − t₂ = Φ(u)`.
- `X₁ = F₁ ∖ S` (`κ ≥ 4`) und `X₀ = {u ∈ F₀ : κ(u) > 0}`. Im zweiten Fall ist `κ ≥ 4`, denn `Φ(u) = 0` schließt das Profil `1 + e_a − e_b` aus.

Aus (B) folgt die **Exzessgleichung**

```
Σ_{X₁} (κ − 2) + Σ_{X₀} κ = 2σ,    σ = φ − 1 − τ_c (Fall C),   σ = φ − 2τ_c (Fall D′).     (2.2)
```

Daher ist `|X₁| ≤ σ`. Für ganzzahlige Profile mit Summe 0 gilt `a² + |a| ≤ κ` für jeden Eintrag `a`. Daraus folgen für Punkte `x, x′`

```
|α_u(x)| ≤ κ/2,     |α_u(x) + α_u(x′)| ≤ κ/2 + 1 ≤ { κ − 2 auf X₁,  κ auf X₀ }.
```

(Bei `κ = 4` sind alle Einträge in `{−1, 0, 1}`.) Mit (2.2) ergibt sich

```
Σ_{X₀ ∪ X₁} |α_u(x)| ≤ σ + |X₁| ≤ 2σ,      Σ_{X₀ ∪ X₁} |α_u(x) + α_u(x′)| ≤ 2σ.           (2.3)
```

Formen in `F₀ ∖ X₀` sind konstant und tragen zu (2.1) nichts bei.

### 2.3 Lemma N (Nullebene)

Sei `u ∈ S` und `Π⁻ = {u = t₂}`. Ist `V̄(u) ≠ 0`, so enthält `Π⁻` einen Punkt `x` mit `m(x) < 0`.

*Beweis.* Es gilt `m(Π⁻) = 0`, und nach (V) ist die Vektorsumme `Σ_{x∈Π⁻} m(x)x = −V̄(u) ≠ 0`. Wäre `m ≥ 0` auf `Π⁻`, so wäre `m ≡ 0` auf `Π⁻` und die Vektorsumme null. ∎

Setze `Z = {u ∈ S : ∇(ℓN_c)(u) = 0} = {u ∈ S : V̄(u) = 0}`. Negative Punkte sind im Fall C die `y_i ∉ Y`, im Fall D′ der Punkt `y = y₁ = y₂`.

### 2.4 Explizite Formeln auf H_c

Ohne Einschränkung ist `c = 0`, denn die Parameterverschiebung wirkt linear auf `E`. Dann ist `f_u(x) = x·g(x)` mit `g = g₀ + g₁x + g₂x²`. Die freien Formen sind die drei **Sonderformen** `g ∈ {1, x, x²}` und die `p(p−1)/2` **generischen** mit irreduziblem quadratischem `g`. Insbesondere ist dort `g₀g₂ ≠ 0`, und `D := g₁² − 4g₀g₂` ist ein Nichtquadrat.

- **`N`.** Es gilt `∏_{b∈F_p} g(b) = −D/g₂` (wie 345 §2.3) und `∏_{b≠0} b = −1`. Also ist `N_0(u) = D/(g₀g₂)`.
- **`Ψ`.** `∇N_0(u) = N_0(u)·Ψ(u)` mit `Ψ = Σ_{b≠0} d_b/f_u(b)` und `d_b = (b, b², b³)`. Für generische `g` ist
  `Ψ = (g₂Q, g₀g₁g₂, g₀Q)/(g₀g₂D)` mit `Q = 2g₀g₂ − g₁²`. Das folgt aus Partialbrüchen und `Σ_{b∈F_p} 1/(b − θ) = 1/(θ^p − θ)`.
- **`Z` ist klein.** Schreibe `ℓ(g) = v·g`. Nach (V) heißt `u ∈ Z` genau `v + ℓ(g)Ψ(g) = 0`, also `[g₂Q : g₀g₁g₂ : g₀Q] = [v]`. Fälle:
  - `v₀v₂ ≠ 0`: Dann ist `g₂/g₀ = v₀/v₂` fest, und `g₁` löst eine echte quadratische Gleichung. Das gibt höchstens 2 generische Punkte.
  - Genau eines von `v₀, v₂` ist null: keine Lösung.
  - `v ∝ (0,1,0)`: Dann ist `Z` der generische Teil des Kegelschnitts `Q = 0`. Er ist nur bei `p ≡ 3 mod 4` nicht leer (`D = −g₁²`), dann mit `p − 1` Punkten. Die Skalenbedingung ist dort automatisch erfüllt.

  Mit den Sonderformen folgt `|Z| ≤ p + 2`, und jede Gerade trifft `Z` in höchstens `2 + 2 = 4` Punkten.
- **`φ ≤ (p+3)/2`.** Eine Form `(x − c)g` liegt auf höchstens zwei der `p − 1` Spaltengeraden `H_c ∩ H_b`. Die Gerade `{ℓ = 0}` enthält also mindestens `(p−1)/2` nicht freie Punkte.
- **Zeugenmenge `G′`.** Für eine Linearform `η ≠ 0` auf `H_c` sei `G′ = {u ∈ F₁ : ℓ(u)N_c(u) = ±η(u)}`. Dann ist

  ```
  |G′| ≤ (9p − 7)/2.                                                                    (2.4)
  ```

  *Beweis.* Für generisches `u ∈ G′` mit `η(u) = ρ·ℓ(u)` gilt `N_0(u) = ±ρ`, also liegt `u` auf `C_κ = {g₁² − (4 + κ)g₀g₂ = 0}` mit `κ = ±ρ ≠ 0`. `C_κ` ist ein nicht ausgearteter Kegelschnitt, außer bei `κ = −4` (Doppelgerade `g₁ = 0`).
  - Sind `ℓ, η` unabhängig, so liegt `u` auf einer der `p − 1` Geraden `{η = ρℓ}`, `ρ ≠ 0`, durch `P₀ = {ℓ = η = 0}`. Jede davon trifft `C_ρ ∪ C_{−ρ}` in höchstens 4 Punkten. Ausgenommen ist nur `{g₁ = 0}`, die dann höchstens `(p − 1)/2 + 2` generische Punkte trägt.
  - Ist `η = ρ₀ℓ`, so ist `G′ ⊂ C_{ρ₀} ∪ C_{−ρ₀}` mit höchstens `2p + 2` Punkten.

  Dazu kommen höchstens 3 Sonderformen. ∎

Alle Formeln sind in `formeln.py` für `p = 7, …, 23` an allen Formen geprüft. Die Schranken prüft `kleine_p.py` für `p = 13, …, 29` exakt (§6).

## 3. Satz A: Hürde A

**Satz A.** Sei `p ≥ 17`, `W` ein reines 2-Phantom im Fall C und `c ≠ c₀`. Dann ist `ℓ_c = 0`.

*Beweis.* Angenommen `ℓ ≠ 0`. Es ist `|S| = f − φ − |X₁|`. Wir unterscheiden nach `τ = τ_c`.

### 3.1 τ = 2

Es gibt keinen negativen Punkt. Nach Lemma N ist `S ⊂ Z`, also `f − φ − σ ≤ |Z|` und

```
f ≤ |Z| + 2φ − 3 ≤ 2p + 2.
```

Das ist für `p ≥ 7` falsch. (Hier entfällt Literaturinput Z, den 366 §5.6 benutzte.)

### 3.2 τ = 1

Sei `y₁ ∈ Y` und `y₂ ∉ Y`. Der einzige negative Punkt ist `y₂`. Nach Lemma N gilt für `u ∈ S ∖ Z`, dass `y₂ ∈ Π⁻`, also `α_u(y₂) = −1`. (2.1) bei `y₂` gibt `Σ_F α_u(y₂) = −p − 1`. Mit `α ≤ 1` auf `Z` und (2.3) folgt

```
|S| − |Z| ≤ p + 1 + |Z| + σ + |X₁|    ⇒    f ≤ p + 1 + 2|Z| + 4φ − 6 ≤ 5p + 5.
```

Das ist für `p ≥ 13` falsch.

### 3.3 τ = 0

Beide `y_i ∉ Y`, `m(y_i) = −1`. Setze `s_u = α_u(y₁) + α_u(y₂)` und `η(u) = u(y₁ − y₂)`, eine Linearform `≠ 0`. (2.1) an beiden Punkten gibt

```
Σ_{u∈F} s_u = −2p − 2.                                                               (3.1)
```

Für `u ∈ S ∖ Z` liegt nach Lemma N ein `y_i` in `Π⁻`. Also ist `s_u ∈ {−2, −1, 0}`, und `s_u = 0` gilt genau dann, wenn einer der Punkte in `Π⁺ = {u = t₁}` und der andere in `Π⁻` liegt. Diese Formen bilden `G`. Für sie ist `{t₁, t₂} = {u(y₁), u(y₂)}`, also

```
ℓ(u)·N_c(u) = Φ(u) = t₁ − t₂ = ±η(u),     d. h. G ⊂ G′.                                 (3.2)
```

Für `u ∈ Z` ist `s_u ≤ 1`, außer wenn beide `y_i` in `Π⁺` liegen. Dann ist `u(y₁) = u(y₂)`, und `u` liegt auf der Geraden `{η = 0}`. Mit `B = S ∖ (Z ∪ G)` gibt (3.1) zusammen mit (2.3)

```
|B| ≤ Σ_B (−s_u) ≤ 2p + 2 + |Z| + |Z ∩ {η = 0}| + 2σ.
```

Mit `f = |B| + |G| + |Z| + φ + |X₁|`, `|X₁| ≤ σ = φ − 1` und (2.4) folgt

```
f ≤ |G′| + 2p + 2 + 2|Z| + min(|Z|, 4) + 4φ − 3                                         (3.3)
  ≤ (9p − 7)/2 + 6p + 13.
```

Das ist für `p ≥ 23` falsch, denn `p² − 22p − 13 > 0`. Für `p = 17, 19` rechnet `kleine_p.py` die rechte Seite von (3.3) exakt aus, für jede Bahn von `ℓ` (unter `x ↦ ax`, Invarianz bei `p = 13` voll geprüft) und mit dem Maximum von `|G′|` über **alle** `η`. Der kleinste Rest `f − RS` ist 30 (`p = 17`) bzw. 15 (`p = 19`), also positiv. ∎

### 3.4 Folgerung

Nach Satz C₂ aus 366 (erster Satz, über Lemma R und Satz W) hat ein reines 2-Phantom im Fall C eine Spalte `c ≠ c₀` mit `ℓ_c ≠ 0`. Satz A verbietet sie. **Für `p ≥ 17` gibt es keine reinen 2-Phantome mit `z₁ ≠ z₂`.**

## 4. Satz B: Hürde B (Fall D′)

### 4.1 Satz B₁: alle Defekte verschwinden

Sei `z₁ = z₂ = z ∉ W`, `p ≥ 17`, `c` beliebig und `y = π_c(z)`. Dann ist `m(y) = −2` (`τ_c = 0`) bzw. `−1` (`τ_c = 1`), und `y` ist der einzige negative Punkt. Wäre `ℓ_c ≠ 0`, so gäbe Lemma N `α_u(y) = −1` für `u ∈ S ∖ Z`. Mit (2.1) bei `y` (Summe `−2p − 1` bzw. `−p − 1`), (2.2) und (2.3) folgt

```
τ_c = 0:  f ≤ 2p + 1 + 2|Z| + 4φ ≤ 6p + 11,
τ_c = 1:  f ≤ p + 1 + 2|Z| + 4φ − 6 ≤ 5p + 5.
```

Beides ist für `p ≥ 17` falsch. Also gilt `ℓ_c = 0` für alle `c`, und nach Lemma R (366 §5.8, Fall D′) folgt `V ≡ 0`. ∎

### 4.2 Satz B₂: V ≡ 0 ist im Fall D′ unmöglich

Verschiebe `z = 0`. Dann gilt `μ = 1_W − 2·1_0`, und jede affine Hyperebene hat die `μ`-Vektorsumme `−V(u) = 0`. Ferner gilt `M₂ = 0` (366 §5.1, `p ≥ 5`).

Fixiere `a ≠ b` und eine Ergänzung `E = X ⊕ U_ab`. Nach Satz Z₂ ist der Überschuss in `E/U_ab` die doppelte Klasse von 0. Also ist `W ∩ U_ab = {e₁, e₂, e₃}`, und jede andere Nebenklasse `x + U_ab` (`x ∈ X ∖ 0`) enthält genau einen Punkt `x + h(x)` mit `h(x) ∈ U_ab`. Setze `h(0) := e₁ + e₂ + e₃`.

1. *`h` hat Grad `≤ p − 2`.* Für `u ∈ U_ab^⊥` ist `{u = t}` das Urbild einer affinen Geraden `L ⊂ X`. Die Vektorsumme null gibt `Σ_{x∈L} h(x) = 0`, denn `Σ_{x∈L} x = 0`. Gilt das für jede affine Gerade, so ist `Σ_x h(x)·λ(x)^k = 0` für jede Linearform `λ` und jedes `k ≤ p − 1`. Durch Polarisierung (`k!/β! ≢ 0`) folgt `Σ_x h(x)x^β = 0` für `|β| ≤ p − 1`. Absteigende Induktion über die Monome vom Grad `≥ p − 1` gibt `deg h ≤ p − 2`. (Gleichwertig: Der Geradencode von `AG(2,p)` hat Dimension `p(p+1)/2`; Rechnung (d).)
2. *Kollinearität.* `M₂ = 0` heißt `Σ_W w ⊗ w = 0`. Wir projizieren auf `U_ab`. Wegen `deg(h_j h_k) ≤ 2p − 4` ist `Σ_{x∈X} h ⊗ h = 0`, also `Σ_{x≠0} h ⊗ h = −h(0) ⊗ h(0)`. Es folgt
   ```
   Σ_{i≠i′} e_i ⊗ e_{i′} = 0     (symmetrischer Tensor in U_ab ≅ F_p²).
   ```
   Wären `e₁, e₂` unabhängig und `e₃ = αe₁ + βe₂`, so stünde links `2α e₁e₁ + 2β e₂e₂ + (1+α+β)(e₁e₂ + e₂e₁)`. Das ist ungleich null. Also liegen `e₁, e₂, e₃` (alle `≠ 0`, da `0 ∉ W`) auf einer Geraden `g_ab` durch 0. (Rechnung (e) bestätigt das für `p = 5, 7, 11`.)
3. *Zählung.* Es gilt `g_ab ⊂ U_ab`. Für disjunkte Paare ist `U_ab ∩ U_cd = 0`. Für `{a,b} ∩ {a,c} = {a}` wäre `g_ab = g_ac = ⟨k_a⟩` eine Spaltengerade mit drei W-Punkten, gegen (G). Die `C(p,2)` Geraden `g_ab` sind also paarweise verschieden, schneiden sich nur in `0 ∉ W` und tragen je drei W-Punkte:
   ```
   p² + 2 = |W| ≥ 3·p(p−1)/2,
   ```
   falsch für `p ≥ 5`. ∎

**Folgerung.** Für `p ≥ 17` gibt es auch im Fall D′ keine reinen 2-Phantome. Mit §3.4 und 366 §3 folgt Satz H₂.

*Nebenbefund (nicht gebraucht).* Bei `V ≡ 0` im Fall D′ ist zusätzlich `τ_c = 0` für jede Spalte. Bei `τ_c = 1` enthielte jede Ebene durch `y` mindestens `p + 2` Punkte von `Y`, also `Σ_u (ν_0 − 1) ≥ 0 > −p − 1`. Außerdem treffen mindestens `2p² + 1` lineare Hyperebenen `W` in genau einem Antipodenpaar `{±w}`.

## 5. Einordnung

- **Welche der vorgeschlagenen Wege trugen.** Benutzt wurden der „direkte Widerspruch aus dem Profil“ (Lemma N) und eine verfeinerte Varianzbilanz (Exzessgleichung (2.2) statt nur Abweichungszahl). Die `p − 1` Kegelschnittrichtungen gehen über (K) ein: In (2.1) zählen nur freie Formen. Eine zweite Projektion war nicht nötig. Die Lücke der Varianzrechnung in 366 (Rest `2φ_c − 2 − 2τ_c`) wird nicht durch eine schärfere Kostenschranke geschlossen. Sie wird umgangen, weil die Radon-Summe an den negativen Punkten **linear** in den Profilen ist und dort nur `O(p)` Spielraum lässt.
- **Hürde 2 (Gegenlese Helium) bei δ = 2.** Nach 366 Zeile 10 war sie bei δ = 2 genau der Ausschluss konzentrierter reiner 2-Phantome. Sie ist damit für `p ≥ 17` erledigt, soweit die dort zitierten Bedingungen gelten (`p ≡ 1 mod 3`, `p ≥ 19`, bzw. `p ≡ 2 mod 3` mit Fernebene `≠ {x₀ = 0}`). Für δ = 2 braucht man R₄\* aber gar nicht mehr.
- **Offen.**
  - (i) `p = 13`: Lemma T₂ hat dort zwei Gleichstandslagen (366 §4), und (3.3) schließt für zwei `ℓ`-Bahnen nicht (Rest −3, §6). Fall D′ schließt rechnerisch (Rest ≥ 20), aber nur unter Lemma T₂.
  - (ii) δ ≥ 3: Der Zerfall fehlt (366 §8). Lemma N und (2.1) übertragen sich unter Zerfall wörtlich. Bei δ negativen Punkten verschiebt sich die Zählung in (3.1) auf `δ` Punkte und `|G|` auf Formen, deren Plus- und Minusebene beide negative Punkte tragen.
  - (iii) Gegenlese von 366 §§2–5 und dieses Dokuments aus anderer Modellfamilie.

## 6. Rechnungen

Alle Skripte in [`scripts/fernziel/lemma_z_delta2_huerde_a/`](../../scripts/fernziel/lemma_z_delta2_huerde_a/), nur Standardbibliothek, zusammen etwa 10 s. Belegart: exakte Rechnung an endlichen Fällen.

| Skript | Inhalt | Ergebnis |
|---|---|---|
| `formeln.py` | (a) `N`, `Ψ` geschlossen an allen generischen Formen, `p = 7, …, 23`. (b) Fasern von `Z` für alle `v`. (c) Radon-Identität an Zufallsgewichten, `p = 5, 7`. (d) Geradencode von `AG(2,p)`, `p = 5, 7, 11`. (e) Tripel mit `σ₂ = 0`, `p = 5, 7, 11` | alle bestätigt. Sonderfall `v ∝ (0,1,0)` genau bei `p = 7, 11, 19, 23` mit `p − 1` Punkten. `\|Z ∩ Gerade\| ≤ 3` |
| `kleine_p.py` | für jede Bahn von `ℓ`: `φ`, `\|Z\|`, `max_η \|G′\|` und die Reste von (3.1)–(3.3) und §4.1; Handschranken-Tabelle | siehe unten |
| `kandidaten.py` | gebaute δ = 2-Schichten (Fläche `T∞` bzw. imaginäre Sehne + 2 Punkte), `p = 13, 17`: alle Formen aller `H_c` | Lemma T in allen Spalten. **Keine Defektspalte** (`Φ ≡ 0` auf jedem `H_c`), `τ_c = 2`. Kosten: je Spalte eine Form mit `p² − p` (156 bzw. 272), sonst 0. Radon-Identität an Stichproben |

**Exakte Reste** (`f − rechte Seite`, kleinster Wert über alle `ℓ`; positiv heißt Widerspruch):

| p | f | max φ | max \|Z\| | max \|G′\| | C, τ=0 (3.3) | C, τ=1 | C, τ=2 | D′, τ=0 | D′, τ=1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 81 | 8 | 2 | 26 | **−3** | 39 | 67 | 20 | 39 |
| 17 | 139 | 10 | 2 | 35 | 30 | 85 | 121 | 62 | 85 |
| 19 | 174 | 11 | 19 | 39 | 15 | 78 | 136 | 53 | 78 |
| 23 | 256 | 13 | 23 | 47 | 64 | 140 | 210 | 111 | 140 |
| 29 | 409 | 16 | 2 | 61 | 229 | 319 | 379 | 284 | 319 |

Mit den Handschranken (`φ ≤ (p+3)/2`, `|Z| ≤ p+2`, `|G′| ≤ (9p−7)/2`) ist der Rest bei C, τ = 0 ab `p = 23` positiv (5, 95, 133, …). In den übrigen Fällen ist er ab `p = 17` positiv (Tabelle in der Referenzausgabe). Die gemessenen `|G′|` liegen bei etwa `2p`, also deutlich unter `(9p−7)/2`.

**Orientierung.** Echte reine Kandidaten gibt es nach Satz H₂ nicht. Bei den gebauten (nicht reinen) Schichten liegt das gesamte Spaltenbudget auf der einen Form, die die Flächenrichtung und `k_c` enthält. Ein reines Phantom müsste dasselbe Budget auf rund `p²/2` Minimalprofile verteilen. Genau das schließen Lemma N und (2.1) aus.

## 7. Reproduktion

```
bash scripts/fernziel/lemma_z_delta2_huerde_a/run_all.sh
```

Das Skript prüft `SHA256SUMS`, führt `formeln.py`, `kleine_p.py`, `kandidaten.py` aus und vergleicht mit `reference.txt` (ohne Zeiten). SHA-256 der Referenzausgabe: `a1a27aa89d9f97d4a44027a82f5692668219cfc42a6ad5e5c988d75d26b429fa`.

## HANDOVER

```
branch: claude/keen-goodall-uz3lqz
commit: siehe PR (Dokument + scripts/fernziel/lemma_z_delta2_huerde_a/)
target: Lemma Z, Korang 4, Normkurve, delta = 2: Huerde A und B
live_record: unveraendert (keine Arrays)
run_log_last3: nicht angefasst (Auftrag)
gate_status: verifiers/ ohne Diff; keine Arrays, Dual-Verifikation nicht einschlaegig
files: 1 Dokument + 1 Skriptordner (6 Dateien) neu / 0 geaendert / geschuetzte Pfade: leer
result: Satz A (Fall C: l_c = 0 fuer c != c0, p >= 17), Satz B1 (D': alle l_c = 0),
        Satz B2 (D' mit V = 0 unmoeglich, p >= 5) => Satz H2 vollstaendig fuer p >= 17;
        reine 2-Phantome ohne Literaturinput Z ausgeschlossen
deviations: keine zweite Projektion noetig; p = 13 offen (Lemma T2-Gleichstand, (3.3) Rest -3
        fuer 2 Bahnen); Budget ca. 2 h Wandzeit, Rechnungen ca. 10 s
unverified: Saetze A, B1, B2: Handbeweis C ohne Gegenlese; p = 17, 19 in Satz A (tau=0) per
        exakter Rechnung; alles baut auf 366 §§2-5 (Handbeweis C, ohne Gegenlese) und fuer
        nicht reine Faelle auf Nr. 435 (Literaturinput Z, zwei Preprints)
repro: bash scripts/fernziel/lemma_z_delta2_huerde_a/run_all.sh
        (reference.txt sha256 a1a27aa8...b429fa, SHA256SUMS im Ordner)
decision_question: (1) Gegenlese 366 §§2-5 + dieses Dokument (andere Modellfamilie), Vorhersage:
        haelt, kritisch sind Lemma Phi und (2.2); (2) danach THEOREMS-Eintrag Satz H2 (p >= 17);
        (3) delta >= 3: Zerfall (366 §8) ist der einzige fehlende Baustein vor Lemma N,
        Vorhersage offen. Tabellenwerte: nicht einschlaegig (keine Arraykonstruktion)
```
