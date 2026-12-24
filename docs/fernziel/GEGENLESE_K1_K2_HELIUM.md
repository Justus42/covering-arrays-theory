# Fremdgegenlese K1–K2 (Helium)

24.12.2026 · Helium (andere Modellfamilie als Sol/OpenAI und Fable/Anthropic, Antigravity) · Basis `main @ ce4eb2e` (nach Merge von `#720`) · Nur Bericht und eigener Python-Prüfer; keine Änderung an `THEOREMS.md`, `RUN_LOG.md`, `STATUS.md`, `FERNZIEL.md`, `ANSAETZE.md` oder `verifiers/`.

Gegenstand: gebündelte Fremdgegenlese der beiden Lemma-Z-Beiträge (Belegart C):
- **K1:** [`LEMMA_Z_KOPPLUNG_SOL.md`](LEMMA_Z_KOPPLUNG_SOL.md) (GPT-6.2 Sol, Nachtrag 229).
- **K2:** [`LEMMA_Z_NABENREICH_FABLE.md`](LEMMA_Z_NABENREICH_FABLE.md) (Claude Code / Fable, Nachtrag 233).
- Grundlagen: [`THEOREMS.md`](../THEOREMS.md) Nr. 302–307, 314, 366 (sowie Nr. 139/141 bei N19); [`LEMMA_Z_ZWEIG_B_FABLE.md`](LEMMA_Z_ZWEIG_B_FABLE.md); [`R3_TQ_NABEN_DICHOTOMIE_FABLE.md`](claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md); [`R3_TQ_METHODENGRENZE_ASTRA.md`](R3_TQ_METHODENGRENZE_ASTRA.md).

Prüfcode: [`verify_k1_k2.py`](../../scripts/fernziel/gegenlese_helium_k1_k2/verify_k1_k2.py), [`run_all.sh`](../../scripts/fernziel/gegenlese_helium_k1_k2/run_all.sh), [`output.txt`](../../scripts/fernziel/gegenlese_helium_k1_k2/output.txt), [`SHA256SUMS`](../../scripts/fernziel/gegenlese_helium_k1_k2/SHA256SUMS).

---

## Teil 1 · Urteil und Befunde

### Gesamtübersicht

| Beitrag | Kernaussage | Urteil | Befunde (Lücken / Präzisierungen) |
|---|---|---|---|
| **K1** | S1–S2 (Nachbarbudget `(1)`, Schwellenwechsel `(4)–(7)`), Ungleichung `(8)` in S3, S4 (Quaderbau) | **trägt** (mit einer asymptotischen Lücke in **S3**) | **1 echte Lücke in S3** (Fehler `E_ℓ = o(qB)` gilt für `s = o(q)` nicht ohne `r = o(√q·Q)`; mit nur `w ≤ 1` gilt er erst ab `s = o(√q)`); leicht reparierbar. Außerdem 2 kleine Hinweise zu S1/S4 (nicht-tragend). Keine Doppelzählung in `(2)` oder `(3)`; Konstante `D + C′` in `O(√q·B)` exakt. |
| **K2** | N14–N16, `(N-W)`, `L₄`-Negativbefund, N17/R″ (`(St) + (FC₀) ⇒ Lemma Z`), N18, N19, `CA(33)` | **trägt vollständig** | Keine tragende Lücke. N17 (ii) (Code mit Mindestabstand 3) und N17 (i) / R″ sind lückenlos; `(FC₀)` ist logisch exakt das fehlende Gegenstück zu N17 (i). 4 kleine Präzisierungs-/Formulierungsbefunde (alle trivial reparierbar). |

---

### K1 · Kopplung über mehrere Viererschnitte (Sol, Nachtrag 229)

Quelle: [`LEMMA_Z_KOPPLUNG_SOL.md`](LEMMA_Z_KOPPLUNG_SOL.md), §§1–5.

**Urteil: S1, S2, die Ungleichung `(8)` in S3 sowie S4 tragen vollständig. Die asymptotische Aussage in S3 (`s = o(q) ⇒ Fehler o(qB)`) hat eine echte, leicht reparierbare Lücke.**

#### Schwerpunkte der Prüfung

1. **Keine Doppelzählung in `(2)` und `(3)` (S1):**
   - **Gleichung `(2)`:** Jede neue Zeile `(y, σ) ∈ S⁺ \ S` hat in `X` genau `q(q − 1)` Nachbarpaare `(i, x)` mit `x ~ y` in Richtung `i`. Unter `(L)` für `S⁺` konnte `i` zuvor nicht in `I(x, σ)` liegen (sonst läge eine ältere Zeile `(y′, σ) ∈ S` auf derselben Geraden), und zwei verschiedene neue Zeilen derselben Schicht `σ` können nicht dasselbe Tripel `(x, σ, i)` erzeugen (sonst verletzten beide gemeinsam `(L)`). Damit ist `∑_{x, σ} (g_σ⁺(x) − g_σ(x)) = q(q − 1) r` eine **exakte** disjunkte Zerlegung. Dieselbe Nachbarinzidenz `(x, σ, i)` bedient bis zu `q − 1` verschiedene Viererschnitte `{i, j}`, wird in `(2)` aber genau einmal gezählt.
   - **Gleichung `(3)`:** Für jede feste alte Fläche `F` mit freien Richtungen `{i, j}` (`i < j`) und jede Schicht `σ` sind die Punkte `z ∈ F` mit `{i, j} ⊆ I⁺(z, σ)` in **exakter Bijektion** zu den geordneten Paaren `(u, v)` verschiedener Punkte aus `T_σ⁺ ∩ F`: `(u, v) ↦ z` mit `z_i = u_i`, `z_j = v_j` (und den gemeinsamen Restkoordinaten). Wegen `(L)` sind `u_i ≠ v_i` und `u_j ≠ v_j`, sodass `z` sich von `u` genau in `j` und von `v` genau in `i` unterscheidet; umgekehrt liefern `I⁺(z, σ) ⊇ {i, j}` eindeutige `u, v ∈ T_σ⁺ ∩ F` mit `u ≠ v`. Jedes Tripel `(z, σ, {i, j})` bestimmt eindeutig eine Fläche `F`. Damit ist `∑_{x, σ} C(g_σ⁺(x), 2) = ∑_{F, σ} m_F⁺(σ)(m_F⁺(σ) − 1)` **exakt** und doppelzählungsfrei. Wegen `1 ≤ m_F⁺(σ) ≤ q` (blockierend + `(L)`) folgt `m_F⁺(σ)(m_F⁺(σ) − 1) ≤ q(m_F⁺(σ) − 1)`, summiert `≤ q ∑_F k_F⁺ = q J d⁺`.
   - In [`verify_k1_k2.py`](../../scripts/fernziel/gegenlese_helium_k1_k2/verify_k1_k2.py) zusätzlich als **exakte Mengengleichheit** auf drei `(L)`-Arrays geprüft (`CA(33;3,5,3)` Anker `(0,1)`, `CA(340;4,6,4)` Anker `(0,2)`, `CA(4250;5,7,5)` Anker `(0,1)`): `65.734` Fläche×Schicht-Bijektionen und `2.378` disjunkte Zuordnungen neuer Nachbarinzidenzen (`shared_face_pairs` = `20`, `242`, `3.226`).

2. **Fallunterscheidung in `(1)` und Konstante `D + C′` in `O(√q·B)`:**
   - **Monotonie & Schichtfilter:** `S ⊆ S⁺` und `S` blockierend impliziert `X°_+ ⊆ X°` (jedes in `S⁺` einfarbige Wort war in `S` einfarbig). Ein fest gewählter Schichtfilter `𝒩` (etwa `c_σ(S⁺) ≤ Q/(4C′q)`) ist monoton: `𝒩⁺(C′) ⊆ 𝒩(S, C′) ⊆ 𝒩(S, C)` für `C′ ≥ C`.
   - **Fall `g⁺ ≤ ℓ`:** Für feste Familie `ℋ` hängt die Zugehörigkeit `F ∈ ℋ` nicht von `S` vs. `S⁺` ab, also `c_ℋ⁺ − c_ℋ ≤ C(g⁺, 2) − C(g, 2) = h(g⁺ + g − 1)/2 ≤ (ℓ − 1)h`, und `(g⁺ − 1)_+ − (g − 1)_+ ≤ h`. Mit `min(a+Δa, b+Δb) − min(a, b) ≤ max(Δa, Δb) ≤ Δa + Δb` trägt Sols Schranke `ℓh` (und sogar die verschärfte Schranke `(ℓ − 1)h`, die für `ℓ ≥ 2` scharf und für `ℓ = 1` null ist; geprüft für alle `0 ≤ g ≤ g⁺ ≤ ℓ ≤ 9`).
   - **Fall `g⁺ > ℓ`:** Wegen `g⁺ ≥ ℓ + 1` (ganzzahlig) ist `g⁺ − 1 ≤ g⁺(g⁺ − 1)/(ℓ + 1) = 2 C(g⁺, 2)/(ℓ + 1)`.
   - **Konstante in Z. 59:** Für `r ≤ DQ`, `d⁺ ≤ C′Q` und `ℓ = ⌊√q⌋` gilt `ℓ ≤ √q` und `ℓ + 1 > √q`, also
     $$E_\ell = \ell q(q-1) r + \frac{2q J d^+}{\ell + 1} \le D\sqrt{q}\Bigl(1 - \frac{1}{q}\Bigr)B + C'\sqrt{q}\Bigl(1 - \frac{1}{q}\Bigr)\frac{\sqrt{q}}{\lfloor\sqrt{q}\rfloor+1}B < (D + C')\sqrt{q}\,B.$$
     Die Konstante **`D + C′`** (Faktor `1` vor beiden Summanden) stimmt exakt und sogar strikt für alle `q ≥ 1` (nicht beide `D, C′` null). (Optimieren von `ℓ` senkt dies nur für `D ≠ C′` weiter auf `2√(DC′)·√q·B`, da `2√(DC′) ≤ D + C′`.)

3. **S2 – Schwellenwechsel `(4)–(7)`:**
   - `(4)` folgt aus `(1)` auf `ℋ = {F : k_F⁺ > b}` mit `ℋ ⊆ {F : k_F > a} ∪ 𝒫(a, b)` und `min(u+v, w) ≤ min(u, w) + v`.
   - `(5)` ist Markov auf `𝒫(a, b)` mit `w_F > b − a` und `∑_F w_F = Jr`.
   - `(6)` zählt geordnete Paare `(x, y)` korrekt (`J` für `x = y`, `q − 1` für `dist(x, y) = 1`, `1` für `dist(x, y) = 2`).
   - `(7)` und Z. 97: Für `α = β/(1 + 32D)` ist `α/(β − α) = 1/(32D)`, also `(D/2)·α/(β − α) = 1/64`, sodass `1/16 − 1/64 = 3/64` verbleibt. Für `q > (64(D + C′))²` ist `(D + C′)/√q < 1/64`, also `Ξ_{αq², 𝒩}(S) ≥ qB/32`. Der Grenzübergang `α ↓ 0` trägt unter demselben Schichtfilter `𝒩` und festem `C′` (z. B. `C′ = C + D`).

4. **S3 – Scheibenfassung `(8)` und asymptotischer Schluss:**
   - Die Ungleichung `(8)` selbst ist **vollständig korrekt**: Für `x ∉ U` schneidet jede Fläche `F` durch `x` jede Kodimension-2-Scheibe `Λ_m` in höchstens `q` Wörtern (0, 1 oder `q`, je nach `|{i, j} ∩ {i_m, j_m}|`), also `w_F ≤ sq`; `(1)` darf auf `X \ U` eingeschränkt werden. Auf `U` ist `∑_{x ∈ U, σ} g_σ⁺(x) = q(q−1)|U| + ∑_{x ∈ U} ∑_{y ~ x} δ⁺(y) ≤ q(q−1)(sQ + d⁺)`.

5. **S4 – Quaderbau und Zeilenmodell:**
   - Alle Ungleichungen stimmen exakt: `1/(pq²) > 2^q/q² ≥ 2` ab `q = 7` ⇒ `T ≥ 1/(2pq²)`; `Tm^q ≤ Q`; disjunkte Ereignisse über `{i, j} ≠ {1, 2}` ⇒ `u = (J−1)p((q−m)/m)²`; `Tu ≥ (J−1)/(2q²) ≥ 10/49`; `1 − (1−u)^T ≥ Tu/(1+Tu) ≥ 10/59 > 1/6` (wegen `(1+Tu)(1−u)^T ≤ e^{Tu}e^{-Tu} = 1`); `m² = (q−1)²/4 > q²/8` ab `q ≥ 4`. Die deterministische Gierwahl erreicht dieselbe Rekursion `|R_{t+1}| ≤ (1−u)|R_t|`.
   - Zeilenmodell (Z. 116): `|𝔽_q^×| = q − 1` nimmt genau die `q − 1` verschiedenen Werte `{λ_1, λ_3, …, λ_q}` bei `λ_1 = λ_2` auf. `(L)` gilt, weil `A(x) = ∑ x_i` entlang jeder alten Geraden strikt variiert. Alle `20` übrigen Stärke-`q`-Projektionen sind voll (Determinante `1`, `λ_i` bzw. `λ_j − λ_i ≠ 0`), nur `{1, 2}` hat zwei parallele Geraden (`2q < q²` Paare). Für `q = 7` und zehn Primzahlen `7..1009` in `verify_k1_k2.py` bestätigt.

#### Befunde zu K1

1. **Z. 9 (Tabelle S3) & Z. 106 — Echte Lücke (Asymptotik, leicht reparierbar):**
   - *Aussage:* „Für `s = o(q)` ist der Fehler mit `ℓ = ⌊√q⌋` von Ordnung `o(qB)`“ (bzw. Tabelle S3 ohne Zusatzvoraussetzung an `r`).
   - *Problem:* Aus `w ≤ 1` auf `s` Scheiben folgt nur `r ≤ |U| ≤ sQ` und `d⁺ = d + r ≤ (C + s)Q`, **nicht** `r = O(Q)`. Eingesetzt in `E_ℓ` ergibt das bei `ℓ = ⌊√q⌋`:
     $$\frac{E_\ell}{qB} = \frac{\ell(q-1)(r/Q)}{q^2} + \frac{(q-1)(d^+/Q)}{q(\ell+1)} \approx \frac{s}{\sqrt{q}} + \frac{C + s}{\sqrt{q}} = \Theta\!\left(\frac{s}{\sqrt{q}}\right).$$
     Auch eine optimale Wahl `ℓ ≈ √(q(C+s)/s)` liefert bei `r ≈ sQ` und `s ≫ C` weiterhin `E_ℓ/(qB) = Θ(s/√q)`. Für `s = q^{1/2}` (`o(q)`) konvergiert `E_ℓ/(qB)` gegen **`2`** (nicht `0`); für `s = q^{3/4}` (`o(q)`) divergiert es wie `2q^{1/4}` (`q = 10^8`: `199,99`, siehe `output.txt`). Der Term `q(q−1)(sQ + d⁺)/(qB)` ist hingegen tatsächlich `O(s/q) = o(1)` für `s = o(q)`.
   - *Reparatur:* Entweder die Voraussetzung **`r = o(√q·Q)`** (z. B. `r ≤ DQ` wie in S1/S2) ausdrücklich in S3 und Z. 106 aufnehmen, oder die asymptotische Behauptung auf **`s = o(√q)`** einschränken.
2. **Z. 43 (Beweis S1) — Schärfungs-/Darstellungshinweis (nicht-tragend, trivial):**
   - `min(a+Δa, b+Δb) − min(a, b) ≤ max(Δa, Δb) = (ℓ − 1)h` (statt `Δa + Δb = ℓh`) gilt für alle `ℓ ≥ 1` (für `ℓ = 1` ist `Δ = 0`). In Z. 51 wäre zur Vermeidung von Missverständnissen hilfreich, die Indizes `z_i = u_i, z_j = v_j` explizit auszuschreiben (die Bijektion selbst stimmt).
3. **Z. 116 (S4) — Einordnungshinweis (nicht-tragend, trivial):**
   - Das Zeilenmodell ist nicht geradeneinfach (`(x, A, L)` und `(x, A, L+1)` teilen eine `v`-Gerade), wie K1 durch die Wortwahl „Zeilenmodell mit (L)“ bereits abgrenzt. Ein kurzer Halbsatz zu `|𝔽_q^×| = q − 1` (genau passend zu `q − 1` verschiedenen Steigungen bei `λ_1 = λ_2`) würde den Beweis noch klarer machen.

---

### K2 · Nabenreicher Fall (Fable, Nachtrag 233)

Quelle: [`LEMMA_Z_NABENREICH_FABLE.md`](LEMMA_Z_NABENREICH_FABLE.md), §§1–9.

**Urteil: trägt vollständig.** Alle Sätze N14–N19, `(N-W)`, die Auswertung des `L₄`-Zeugen und die Reduktion R″ sind mathematisch lückenlos.

#### Schwerpunkte der Prüfung

1. **Reduktion N17 / R″ — Alternative „Code mit Mindestabstand 3“:**
   - **Herleitung von N17 (ii) korrekt?** **Ja, vollständig.**
     - Wegen Geradeneinfachheit enthält `S` keine Paare im Hamming-Abstand `1`.
     - Drei paarweise disjunkte Ankerpaare `P₁, P₂, P₃` (möglich ab `n = q + 2 ≥ 6`, also `q ≥ 4`) decken alle Richtungen `{i, j}` in dem Sinn ab, dass jede 2-Menge `{i, j}` mindestens eines der drei `P_k` meidet. Jedes Paar `{x, y} ⊆ S` mit `dist(x, y) = 2` ist daher eine Kante in mindestens einem Konfliktgraphen `G_{P_k}` (und zwar innerhalb einer Schicht `λ`, weil `x, y` auf `P_k` übereinstimmen).
     - Gilt (i) für kein `k`, so hat ein größtes (insbesondere maximales) Matching `𝓜_k` von `G_{P_k}` Größe `∑_λ M_λ(P_k) < cB`. Die Vereinigung `V_k` seiner Endpunkte ist eine Knotenüberdeckung von `G_{P_k}` der Größe `2|𝓜_k| < 2cB`.
     - `K := S \ (V₁ ∪ V₂ ∪ V₃)` enthält also keine zwei Zeilen im Abstand `1` oder `2` (Mindestabstand `≥ 3`), und `|K| > |S| − 6cB = (1 − 6c)B + d ≥ (1 − 6c)q^q`.
   - **Herleitung von N17 (i) korrekt?** **Ja, exakt.**
     - Aus `∑_λ M_λ ≥ cB = cq²Q` und `M_λ ≤ (Q + c_λ)/2` folgt für `𝓖 = {λ : M_λ ≥ cQ/2}`, dass `(|𝓖|Q + d)/2 ≥ ∑_{λ ∈ 𝓖} M_λ > cq²Q/2`, also `|𝓖| > cq² − C`.
     - Mit `c_λ ≥ 0` und `∑_λ c_λ = d ≤ CQ` haben weniger als `cq²/4` Schichten `c_λ > (4C/c)·Q/q²`. Wegen `q² ≥ 2C/c` (`C ≤ cq²/2`) bleiben mehr als `cq²/2 − cq²/4 = cq²/4` Schichten in `𝓖` mit `c_λ ≤ (4C/c)·Q/q²`.
     - Für diese gilt `M_λ ≥ cQ/2 ≥ (c²/(8C))·q²c_λ` sowie (wegen `M_λ ≤ C(q,2)c_λ < (q²/2)c_λ`, Nr. 285) `c_λ > cQ/q²`.
   - **Ist `(FC₀)` genau das, was danach fehlt?** **Ja, im strengen Sinn äquivalent.**
     - Mit `c = ε/6`, `μ = c`, `K = 4C/c = 24C/ε` und `κ = c²/(8C) = ε²/(288C)` liefert N17 (i) alle drei Schranken von `(St)` in [`THEOREMS.md`](../THEOREMS.md) Nr. 302 (`μQ/q² ≤ c_λ ≤ KQ/q²` und `M_λ ≥ κq²c_λ`). Gilt `(St)` für alle `(μ, K, κ)` und `(FC₀)` für alle `C`, folgt Lemma Z für geradeneinfache Arrays (`q ≥ max(4, q₀, q₁, ⌈√(2C/c)⌉)`).
     - **Umkehrung (keine versteckte Lücke, nicht zu stark):** Enthält `S` einen Abstand-3-Code `K` mit `|K| ≥ (1 − ε)B`, so ist `K` in *jedem* `G_{P_k}` eine unabhängige Menge, also trifft jede Kante `S \ K`, und somit gilt `∑_λ M_λ(P_k) ≤ |S \ K| = B + d − |K| ≤ (ε + C/q²)B`. Bis auf den Faktor `6` zwischen `ε` und `c` ist `(FC₀)` damit **logisch äquivalent** zu „`∃ c(C) > 0: max_{P_k} ∑_λ M_λ(P_k) ≥ cB` für große geradeneinfache `S` mit `d ≤ CQ`“.

2. **N14, N15, N15a, N15b, N15c:**
   - **N14:** `∑_x cov(x) = (B+d)(q²+q−1)` gibt `∑_{cov≥1}(cov−1) = (q−1)B + (q²+q−1)d + H₀`; Geradeneinfachheit macht `cov = 1` auf `S` und verteilt `cov − 1` exakt auf die `cov` Nachbarn in `S`. `r/(r+1) ≤ r/2` und `∑ r = 2 deg₂(p)` stimmen. Die Fensterbilanz stimmt wegen `qJ − (q²+q−1) = (q³+q²+2)/2`.
   - **N15:** Zerlegung `r = r^l + r^h`, Geradeneinfachheit gibt `r^h(p, i, a) ≤ D_i(p)`, Subadditivität von `ψ(r) = r/(r+1)` liefert `ψ(r) ≤ r^l/2 + D_i/(D_i+1)`. Summieren über `q − 1` Werte `a` und `n` Achsen gibt `g(p) ≤ ℓ(p) + (q−1)e(p)`. Schwellenpolynom `(q−1)q² − (q−4)(q+1)(q+2) = 10q + 8 > 0` exakt.
   - **N15a:** `E[1_{i ∉ {u,v}} D_i′/(D_i′+1)] ≥ [(n−2)/n]·[(n−3)/(n−1)]·D/(D+1) = (C(q,2)/J)·D/(D+1)` und `C(q,2)/J = 1 − (4q+2)/(q²+3q+2) > 1 − 4/q` exakt.
   - **N15b:** `e(p) ≤ (1/2)∑ D_i = t(p)` und `e(p) ≤ n` ⇒ für `t(p) > λn` ist `e(p) < t(p)/λ`. `4I_h/B ≤ 2C(m_*/(m_*−1))(q²+3q+2)/q² ≤ 2C(m_*/(m_*−1))(1+4/q)` gilt für alle `q ≥ 2`. Achsengradzählung `2I_h / (8I_h/B) = B/4` exakt.
   - **N15c:** `D_i/2 − D_i/(D_i+1) = D_i(D_i−1)/(2(D_i+1))` exakt.

3. **N16, `(N-W)`, Kreuzungen, `L₄`-Zeuge (§§2–3):**
   - **N16:** Cauchy–Schwarz liefert `∑ D_i² ≥ 4t²/n`, also `A + t = (1/2)∑ D_i² ≥ 2t²/n`, damit `(n/4)(A + t) ≥ t²/2 ≥ C(t, 2)`.
   - **`(N-W)`:** `t² ≤ 2nt + 2J(t − n)_+` gilt für alle `0 ≤ t ≤ J` (`t ≤ 2n` bzw. `2n < t ≤ J`); `e(p) ≤ min(t(p), n)` gibt `∑(t − n)_+ ≤ I_h − Ẽ`.
   - **Kreuzungen:** `h_e, h_f ≤ k/(m_*−1)`, jede `e`-Fläche und `f`-Fläche treffen sich in genau einem Wort ⇒ `X ≤ min(km_*/(m_*−1), (k/(m_*−1))²)`.
   - **`L₄`-Zeuge:** Typ-P- und Typ-H-Zahlen stimmen exakt. Mit der **exakten** `D`-Formel aus `witness.py` (Nr. 314) statt der Schätzung `y = x/2` prüft `verify_k1_k2.py` für ungerades `q ∈ {11, 17, 31, 65, 101, 401, 10001}`: `y/x` steigt monoton gegen `1/3` (`< 1/2`, K2s `y = x/2` ist also tatsächlich konservativ), `(N-W)` ist ab `q = 65` verletzt (`q = 401`: `0,6031` gegen `0,2108`; `q = 10001`: `0,5201` gegen `0,0403`, inkl. des positiven `d`-Terms in `Ẽ`), und der Nabenanteil bei `T = q` beträgt `0,9852 ≥ 0,98` bei `q = 401`.
   - **5-Ecken-Graphenlemma:** Per vollständiger Aufzählung aller `1024` Graphen auf 5 Ecken bestätigt (`[0, 10]` Kanten). Für allgemeines `n ≥ 5` genügt ein beliebiger induzierter 5-Ecken-Untergraph mit einer Kante und einer Nichtkante.

4. **N18 und N19 (§§4–5):**
   - **N18 (a)–(d):** vollständig korrekt (auch die Trennung: (a), (d) ohne, (b), (c) mit Geradeneinfachheit).
   - **N19 (a):** `J − n(q−1)/2 = n = q + 2`, und jedes `K`-Wort im Abstand `2` von einem Loch `p` wird von genau `2` Nicht-Loch-Nachbarn von `p` getroffen.
   - **N19 (b):** Eindeutige Darstellung `s − σ = c h_k`, lineare Unabhängigkeit von `h_i, h_j` ⇒ höchstens `n − 1` freie Paare mit `k ∈ {i, j}` (`p_k = −c`) und höchstens `n − 1` freie Paare `{i, g(i)}` mit `k ∉ {i, j}` (denn `c h_k + p_i h_i ≠ 0` und `B = −p_j ⇔ i = g(j)` liefert dieselbe ungerichtete Menge). Zusammen `≤ 2(n − 1) = 2q + 2`. Mit `J/(2q+2) − 1 = (q−2)/4` und Lemma 5a (Nr. 139: `U ≥ B/(q+1)`) folgt `d ≥ B(q−2)/(4(q+1))`. In `verify_k1_k2.py` über **alle** `Q²` Fasern für `Q = 4` (`16` Fasern) und `Q = 5` (`25` Fasern) vollständig geprüft (`max f = 8 = 2q+2` bei `Q = 4`, `max f = 10 = 2q+2` bei `Q = 5` — Schranke ist scharf).

#### Befunde zu K2 (alle nicht-tragend, trivial reparierbar)

1. **Z. 29 (Tabelle, Folgerung R″) — fehlender `- C/q²`-Term (leicht reparierbar):**
   - Die Tabelle schreibt „`t`-Nabenarmut `⇒ ¬`FC mit `ε < (1 − 4/q)/(16t)`“. Im Text Z. 141 steht korrekt `|K| ≤ |S| − (1 − 4/q)B/(16t)`, woraus wegen `|S| = B + d ≤ B + CQ` streng nur `ε < (1 − 4/q)/(16t) − C/q²` folgt (für festes `t` und hinreichend großes `q` also jedes feste `ε < 1/(16t)`). Endliches Gegenbeispiel zur wörtlichen Tabellenform: `q = 20, C = 2, t = 2` (erfüllt `t ≤ (q−4)/(4C) = 2`) mit `ε = 9/400 = 0,0225 ∈ (0,020, 0,025)`.
2. **Z. 20 & Z. 60 (Satz N15) — Randfall `m₀ < 1` (trivial reparierbar):**
   - Der erste Satz verlangt `m₀ ≥ 1`, der zweite setzt `m₀ = 2θ(q−4)/C_S`. Für sehr großes `C_S` (z. B. `q = 5, θ = 1/2, C_S = 2 ⇒ m₀ = 1/2`) ist `m₀ < 1`; dann ist `L₂ = 0` und `∑e ≥ B ≥ (1−θ)B` gilt trivial ohne den ersten Satz. Ein Halbsatz „für `m₀ < 1` ist `L₂ = 0`“ schließt die Lücke.
3. **Z. 92 (Satz N16) — Formulierungsunschärfe (trivial):**
   - „Gleichheit bei regulären Graphen“ gilt exakt in Jensens Schritt `A + t = 2t²/n`, während `t²/2 = C(t, 2) + t/2 > C(t, 2)` für jedes `t ≥ 1` strikt ist (Beispiel `K₄`: `15 < 18`).
4. **Z. 129 & Z. 137 (N17/R″) — implizite Parameter (trivial):**
   - Im Nenner `8C` von N17 (i) ist `C > 0` implizit (bei `C = 0` ist `d = 0`, also `M_λ = 0`, sodass (i) ohnehin unmöglich ist). Bei R″ setzt `(St)` in [`THEOREMS.md`](../THEOREMS.md) Nr. 302 die Untergrenze `c_λ ≥ μQ/q²` voraus (sonst wäre `c_λ = 0 ⇒ 0 < 0` falsch); N17 (i) liefert sie mit `μ = c = ε/6` automatisch.

---

### Eigene Python-Prüfung (Reproduktion)

```sh
cd scripts/fernziel/gegenlese_helium_k1_k2
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
```

Lauf `GEGENLESE-HELIUM-K1-K2`, 24.12.2026. Python 3 (`std`-only, deterministisch, kein Seed, exakte Ganzzahl-/`Fraction`-Arithmetik), ein Prozess, Zweitlauf bytegleich via `run_all.sh`. `SHA256SUMS` 3/3 OK, **649.021 Einzelkontrollen, 0 Fehlschläge.**

- **K1:** Verschärfte Fall-1-Schranke `(ℓ−1)h` (`ℓ = 1..9`, Schärfe bestätigt); exakte Mengenbijektion `(3)` und disjunkte Tripel-Zuordnung `(2)` an `CA(33;3,5,3)`, `CA(340;4,6,4)` und `CA(4250;5,7,5)`; exakte Konstante `E_ℓ < (D + C′)√q·B`; S2-Spielraum `3/64`; explizite S3-Lücke (`q = 100..10^8`); S4-Schranken für zehn Primzahlen `7..1009` und Projektionsmatrix `q = 7`.
- **K2:** N14, N15, N15a (über alle Ankerpaare), N15c, exakte Matchingzahlen `M_λ` an `CA(33;3,5,3)` (`12/12`) und `CA(35;3,5,3)` (`12/14`); N15-Randfall `m₀ < 1`, N16-`K₄`-Hinweis, Z.-29-Gegenbeispiel (`q = 20, C = 2, t = 2`), `R″`- und `N19(b)`-Algebra; N19(a)/(b) vollständig über **alle** `16` bzw. `25` Hamming-Fasern für `Q = 4, 5`; 5-Ecken-Graphenlemma (`1024` Graphen); `L₄`-Zeuge mit **exakter** `D`-Formel aus Nr. 314 gegen `(N-W)` (`q = 11..10001`).

---

## Teil 2 · Was sich ergibt (vermutet, höchstens drei Punkte, keine Beweise)

**Direktantwort:** Nein, Sols Kopplung (K1) liefert **weder für `(St)` noch für `(FC₀)` unmittelbar eine Schranke**. `(St)` betrifft die Matchingzahl `M_λ` einer *einzelnen* Schicht `S_λ ⊆ [q]^q`, während K1 den Zuwachs von `Ξ` zwischen zwei ineinander liegenden `(L)`-Mengen `S ⊆ S⁺` in `[q]^{q+2}` begrenzt. Und bei `(FC₀)` (`S = K ⊔ R`) ist der „Zusatz“ `|R| = U + d ≥ B/(q+1)` (Nr. 139, bzw. `≈ εB = εq²Q`) um den Faktor `q²` größer als das Budget `r = O(Q)` in K1; Sols `E_ℓ` degeneriert dort zu `O(εq²B)` und bleibt über der Zielskala `qB`.

1. **Stabilität eines Fast-Code-Arrays unter `O(Q)` Zusatzzeilen (K1 + K2):** Da jedes geradeneinfache `S = K ⊔ R` mit `d ≤ CQ` automatisch `(L)` erfüllt, verhindert K1-S1/S2, dass man `(FC₀)` durch einen billigen `(L)`-Zusatz von `O(Q)` Zeilen in `(b′)` (`Ξ ≥ qB/16`) verschieben kann — analog zu Z2, aber für den Fast-Code-Fall. Vermutet wird, dass diese Stabilität nur einseitig wirkt und ohne Zusatzstruktur keine obere Schranke für `Ξ` bei *Fehlen* von `K` liefert.
2. **Trennung von `K`-freien Flächen und schweren Flächen über das gemischte Moment K1-(6):** In `S = K ⊔ R` hat `K` selbst null Ecken, sodass jede Ecke in `(3)` mindestens eine `R`-Zeile braucht und `R` nach N18 (c) fast alle schweren Inzidenzen sowie nach N18 (d) alle `JU` `K`-freien Flächen trägt. Vermutet wird, dass ein zu K1-(6) (`∑_F k_F w_F`) analoges gemischtes Moment zwischen der `K`-Deckung (`1_{F K-frei}`) und der `R`-Überschussmasse (`k_F`) die eigentliche Kopplungsgröße für `(FC₀)` wäre — und nicht `r = |R|`.
3. **Gemeinsamer Engpass `L₄ + (N-W)` vs. schärferes `E_ℓ` bei `s = o(q)`:** K2 zeigt, dass eine Realisierung von `L₄` an der Achsenkopplung `(N-W)` scheitert, während K1-S4 zeigt, dass `(L)` und `q − 1` von `q` vollen Projektionen bei `d ≤ Q` noch `≥ B/6` Wörter in schweren Flächen zulassen. Vermutet wird, dass ein Weiterbau über K1 und K2 hinaus erst dann gegen `(FC₀)` oder `(b′)` schneidet, wenn die Nachbarinzidenz-Kopplung aus K1-(3) mit der Achsensättigung `(N-W)` aus K2 kombiniert wird (statt `g_σ(x)` allein über alle Richtungen zu kappen).
