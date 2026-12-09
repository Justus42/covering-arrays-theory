> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 23:27
> - Batch: Auftrag claude:msgbatch_01LMDEwwajKqTyr2eGft1qkJ, abgegeben 09.12.2026, 23:22, fertig 09.12.2026, 23:25
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 208.869 · Ausgabe 13.841 (davon Denken 3.469)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,11 US-$ (Eingabe 208.869 × 4 $/M, Ausgabe inkl. Denken 13.841 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 208.852 Tokens (Ursprung: Eingabe 80.852, Ausgabe 128.000), gemeldet 208.869
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Obere Schranke für `M(Λ)`: Abbruch nach Regel – kein Beweis von `M ≤ (1−c)q²`

**Kurzfassung.**
- **Ziel nicht erreicht.** Weder `M(Λ) ≤ (1−c)q²` für alle Lagen noch eine Familie mit `M = q² − o(q²)`.
- **Bewiesen:**
  - **Satz Φ:** eine exakte Fourier-Bilanz. Sie liefert `M ≤ q²−2q+3` neu und benennt den Gleichheitsfall.
  - **Lemma S:** eine elementare Hyperebenen-Schranke, gleichwertig zur projektiven LP, mit Kennzahl `γ`: `M ≤ q(q+γ)/(1+γ)`.
  - **`q = 9`, FC:** das 13-Hyperebenen-Zertifikat ist von Hand bewiesen, also `M ≤ 27`.
  - **Satz H:** `M ≤ q²/2` für `q` gerade und `q+1` komplanare Spalten.
- **Bestes allgemeines Teilergebnis bleibt `q² − M ≥ 2q − 3`.** Ein `c·q^{1+ε}` habe ich nicht.
- **Vermutung aus den RESTMENGE-Daten:** Die LP gibt `γ → 0`, also nie `(1−c)q²`. Die Fehlmenge passt zu `≈ 1,6·q^{3/2}` bei Zufallslagen und zu `O(q)` bis `q^{3/2}` bei FC.
- **Teilfrage 2:** Die Folgerung gilt mit Konstanten, aber nur für axiale Sterne. Mit Satz Z allein folgt sie nicht, weil achsenfremde Haufenpunkte nur mit Gewicht 1 statt `q+1` zählen.
- **Teilfrage 3:** Die Brücke zu beliebigem `W` trägt nicht. Drei Stellen sind genau benannt, eine mit Gegenbeispiel.

Alles ist von Hand hergeleitet, nichts gerechnet. Die Datenaussagen stützen sich auf die Tabellen der RESTMENGE.

## 0. Bezeichnungen

- `V = F_q^4`, `n = q+2`, `J = C(n,2)`, `a = q(q+1)/2 = J − q − 1`.
- Für `u ∈ V*∖0` ist `r(u)` die Zahl der Spalten in `ker u`.
- `R` mit `(R−R) ∩ K ⊆ {0}`, `m = #R`, `F(u) = |Σ_{x∈R} χ_u(x)|²`.
- „Erlaubt“ heißt: Richtung außerhalb `K`.
- Für einen Unterraum `N ≤ V*` gilt `Σ_{u∈N} F(u) = |N|·Σ_C |R∩C|²`, Summe über die Nebenklassen `C` von `N^⊥`.

## 1. Teilfrage 1

### 1.1 Satz Φ (exakte Bilanz) — Status: Beweis

> `Φ := Σ_{u≠0} C(r(u)−1, 2)·F(u) = a·m·(M₀ − m)`, mit `M₀ = q(q²−q+2)/(q+1)`.

Die Gewichte `C(r−1,2)` sind 1 für `r = 0`, 0 für `r = 1, 2`, 1 für `r = 3`, 3 für `r = 4`.

**Beweis.** Drei Summen:
1. `Σ_{u≠0} F = q⁴m − m²` (Parseval).
2. `Σ_{u≠0} r(u)F(u) = Σ_i Σ_{u⊥λ_i, u≠0} F = (q+2)(q³m − m²)`. Jede `L_i`-Gerade trägt höchstens einen Punkt, weil `L_i ⊂ K`.
3. `Σ_{u≠0} C(r(u),2)F(u) = Σ_{i<j} Σ_{u⊥U_ij, u≠0} F = J(q²m − m²)`. Jede `U_ij`-Nebenklasse trägt höchstens einen Punkt.

Wegen `C(r−1,2) = C(r,2) − r + 1` ist `Φ = (3) − (2) + (1) = m[q²(J−2q) − (J−q−1)m]`. Mit `J − 2q = (q²−q+2)/2` folgt die Formel. ∎

**Folgerungen (Beweis).**
- `Φ ≥ 0` gibt `m ≤ M₀`, also `M ≤ q²−2q+3`. Das ist die R-F-Schranke von ChatGPT, ohne Eigenwertrechnung.
- Gleichheit gilt genau dann, wenn `1̂_R` nur auf Hyperebenen mit genau einer oder zwei Spalten lebt.
- `m = M₀ − Φ/(am)`. Jede untere Schranke für die Fourier-Masse auf spaltenfreien Hyperebenen und auf solchen mit mindestens drei Spalten senkt `M`.
- `m ≤ (1−c)q²` ist gleichwertig zu `Φ ≥ a·m·(cq² − 2q + 4 − 4/(q+1))`. Das ist ein Anteil von etwa `c/2` der Gesamtmasse `≈ m·q⁴`.
- Anders gesagt: Man muss zeigen, dass `1_R` in `L²` nicht bis auf den Anteil `c/2` eine Summe von `q+2` Funktionen ist, die je längs einer Spaltenrichtung konstant sind. Die ersten drei Momente (Satz Φ) erlauben das noch.

**Prüfwerte.** `q = 5`: `M₀ = 275/15`, Schranke 18 ≥ 9. `q = 9`: `M₀ = 2997/45`, Schranke 66 ≥ 27.

### 1.2 Lemma S (Hyperebenenfamilie) — Status: Beweis

Sei `S` eine Familie von Hyperebenen mit Gewichten `w_H ≥ 0`, `|S| = Σ w_H`. Sei `s_max` das größte Gewicht der Hyperebenen durch einen erlaubten Punkt. Ist `|S| > q·s_max`, so gilt

> `m ≤ 1 + (q−1)|S| / (|S| − q·s_max)`.

**Beweis.** Für jedes `H` haben die `q` Nebenklassen Besetzungen `n_c` mit `Σ n_c = m`. Also gibt es mindestens `m²/q − m` geordnete Paare `x ≠ y` mit `x−y ∈ H`. Gewichtet summiert: `|S|(m²/q − m) ≤ s_max·m(m−1)`, weil jede Differenz erlaubt ist. Umstellen. ∎

**Kennzahl `γ` (Beweis; die Gleichheit ist LP-Dualität).**
- Sei `β = min_S s_max/|S|` und `β = 1/(q+1+γ)`. Dann

> `M(Λ) ≤ q(q+γ)/(1+γ)`.

- Nach dem Minimax-Satz ist `β = max_ν min_H ν(H)`, Maximum über Wahrscheinlichkeitsmaße `ν` auf den erlaubten Richtungen. Das ist genau der Wert der projektiven Delsarte-LP.
- `γ = 0` ist die triviale Schranke `q²` (alle Hyperebenen durch ein `U_ij`).
- R-F entspricht `γ = 2/(q−1)`.
- `M ≤ (1−c)q²` über die LP ist gleichwertig zu `γ ≥ c/(1−c) − o(1)`: Jedes Maß auf den erlaubten Richtungen muss einer Hyperebene höchstens `1/(q+1+γ)` geben.

**Robuste Fassung (Beweis).** Hat eine Menge `P_K` geordnete Paare mit Differenz in `K`, und ist `s_K` das größte `S`-Gewicht durch einen `K`-Punkt, so gilt `|S|(m²/q − m) ≤ s_max·m(m−1) + s_K·P_K`.

### 1.3 `q = 9`, FC: `M ≤ 27` von Hand — Status: Beweis

`F_9 = F_3[X]/(X²+1)`. Spalten `c_t = (1,t,t²,t³)`, `c_∞ = (0,0,0,1)`, `λ* = (0,1,0,0)`. `Q = {±1, ±X}` sind die Quadrate ≠ 0; `−1 ∈ Q`.

**Die 13 Normalen** (identisch mit der Liste der RESTMENGE §2.2):
- `n_∞ = (0,0,0,1)`;
- `a_c = (1,0,c,0)` für `c ∈ Q`;
- `b_s = (1,0,s²,s³)` für `s ∈ F_9^*`.

Alle haben zweite Koordinate 0, alle Hyperebenen enthalten `λ*`. Zwei von ihnen schneiden sich in der Faser `{(v₀,y,v₂,v₃) : y} ∪ {λ*}` über einem Punkt `v̄ = (v₀,v₂,v₃)`.

**Fasern in `K`.**
- **(B1)** `v̄ = (1,t²,t³)` oder `(0,0,1)`: Die Faser ist die Sekante `λ*c_t` bzw. `λ*c_∞`.
- **(B2)** `v̄ = (1,u,0)` mit `u ∈ Q`, Punkt `p_y = (1,y,u,0)`:
  - `y² = u`: `p_y = c_y − y³c_∞`.
  - `y² ≠ u`: `p_y ∈ ⟨c_s,c_t⟩` genau dann, wenn `s,t` die Wurzeln von `z² − e₁z + e₂` sind mit `u = e₁y − e₂`, `0 = e₁u − e₂y`. Das gibt `e₁ = uy/(y²−u)`, `e₂ = u²/(y²−u)`.
  - Die Diskriminante ist `u²(4u − 3y²)/(y²−u)² = u³/(y²−u)²` (Charakteristik 3), ein Quadrat ≠ 0. Also gibt es zwei verschiedene Wurzeln in `F_9`, und `p_y` liegt auf einer echten Sehne.

**Alle 78 Schnittpunkte liegen in (B1) ∪ (B2).**
1. `n_∞, a_c`: `(1, −1/c, 0)`, und `−1/c ∈ Q`.
2. `n_∞, b_s`: `(1, −s⁻², 0)`.
3. `a_c, a_c′`: `(0,0,1)`.
4. `a_c, b_s`:
   - `s² = c`: `(1, −1/c, 0)`.
   - Sonst wähle `t` mit `t² = −1/c` und setze `z = st`, also `z² ≠ −1`. Dann `v̄ = (1, t², −(1+z²)t³/z³)`.
   - Für die sechs `z ∈ {±1, ±(1+X), ±(1−X)}` ist `−(1+z²)/z³ = ±1`. Nachgerechnet: `z = 1` gibt `1`; `z = 1+X` (`z² = 2X`, `z³ = 1+2X`) gibt `−1`; `z = 1−X` (`z² = X`, `z³ = 1+X`) gibt `−1`; die Negativen das andere Vorzeichen.
   - Also `v̄ = (1, t′², t′³)` mit `t′ = ±t`.
5. `b_s, b_s′`:
   - `s′ = −s`: `v₃ = 0`, `v̄ = (1, −s⁻², 0)`.
   - Sonst: `(1,t²,t³)` liegt auf `b_s` genau für `st ∈ Z`, `Z` die Nullstellen von `z³+z²+1 = (z−1)((z+1)²+1)`, also `Z = {1, −1+X, −1−X}`.
   - Mit `g = 1+X` ist `Z = {g⁰, g⁷, g⁵}`. Die Quotienten verschiedener Elemente sind `g^k` mit `k ∈ {1,2,3,5,6,7}`, das ist alles außer `±1`.
   - Zu `s/s′ ∉ {±1}` gibt es also `z, z′ ∈ Z` mit `s/s′ = z/z′`. Mit `t = z/s` liegt `(1,t²,t³)` auf beiden.

Jeder erlaubte Punkt liegt daher in höchstens einer der 13 Hyperebenen. Lemma S mit `|S| = 13`, `s_max = 1`: `m ≤ 1 + 8·13/4 = 27`. ∎

- Der Zeuge der RESTMENGE erreicht 27; hier ist `γ = 3`.
- Schritt (B2) gilt für jedes `q = 3^h`. Ob es dort mehr als `q+1` passende Hyperebenen gibt, weiß ich nicht.
- Für `q = 5` habe ich kein Handzertifikat. Die allgemeinen Schranken (18, LP 15) liegen über `M = 9`.

### 1.4 Satz H (`q` gerade, `q+1` komplanare Spalten) — Status: Beweis

Sei `q ≥ 4` gerade, `q+1` Spalten bilden einen Bogen in `P(H₀)`, eine Spalte `λ_o ∉ H₀`. Dann `M(Λ) ≤ q²/2`.

**Beweis.**
- Der Bogen liegt in einem Hyperoval `O`; `N` sei dessen zusätzlicher Punkt. Jeder andere Punkt von `P(H₀)` außerhalb `O` liegt auf mindestens `q/2` Bogensekanten. `N` liegt auf keiner Sekante von `Λ`.
- Schreibe `x = (a, s)` mit `a ∈ H₀` und `s` der `λ_o`-Koordinate. Zwei Punkte mit gleichem `s` unterscheiden sich um ein Vielfaches von `N`. Die Schicht `s` ist also `a_s + T_s·N` mit `T_s ⊂ F_q`.
- Für `s ≠ s′` darf `a − a′` in keinem `F_q·λ_i` liegen (auch nicht 0), sonst läge die Differenz in `⟨λ_o, λ_i⟩`. Sei `b = a_s − a_s′`.
  - `b ∈ F_q·N`: Ein `τ₀` gibt `b + τ₀N = 0`.
  - Sonst: Die Gerade durch `[b]` und `N` enthält genau einen Bogenpunkt `λ_j`; genau ein `τ₀` gibt `b + τ₀N ∈ F_q·λ_j`.
- In beiden Fällen ist `T_s ∩ (T_s′ + τ₀) = ∅`, also `|T_s| + |T_s′| ≤ q`.
- Bei einer Schicht ist `m ≤ q`. Bei `k ≥ 2` Schichten mit größter Schicht `M₁ ≥ q/2` ist `m ≤ M₁ + (q−1)(q−M₁) ≤ q²/2`. ∎

Das ist eine unendliche Klasse mit `c = ½`, allerdings eine entartete (Muster (K)). Für `q` ungerade überdecken dort die Sekanten die Ebene, und `M ≤ q`.

### 1.5 Wie weit die LP trägt — Status: Vermutung (Datenlage)

Aus den LP-Werten `L` der RESTMENGE ergibt sich `γ = (q² − L)/(L − q)`:

| `q` | 5 | 7 | 8 | 9 | 11 |
|---|---|---|---|---|---|
| R-F: `2/(q−1)` | 0,50 | 0,33 | 0,29 | 0,25 | 0,20 |
| FC | 0,8 | 0,5 | 0,4 | (3) | 0,3 |
| Zufall / FD | 0,7 | 0,7 | 0,6 | 0,6 | 0,5 |

- `γ` fällt in beiden Reihen. Bei den Zufallslagen ist `γ·√q ≈ 1,5` bis `1,9`, also Fehlmenge `≈ 1,6·q^{3/2}`.
- Bei FC liegt die Fehlmenge bei 10, 15, 16, 27 für `q = 5, 7, 8, 11`. Das ist mit `≈ 2,3·q` und mit `≈ 0,8·q^{3/2}` verträglich.
- `q = 9` FC ist ein Unterkörper-Sonderfall.
- **Vermutung:** Die projektive LP, und damit jede Eigenwert- oder Zwei-Punkt-Schranke, gibt für allgemeine Lagen höchstens `q² − Θ(q^{3/2})`.

**Heuristik (Skizze).** Hyperebenen durch drei Spalten enthalten im Mittel einen um etwa `3/q` kleineren Anteil erlaubter Punkte. Das gäbe `γ ≈ 2`. Die Zahl dieser Hyperebenen durch einen erlaubten Punkt streut aber um etwa `0,4·q` bei Mittel `q²/6`. Ein Maß `ν`, das Punkte mit vielen solchen Hyperebenen bevorzugt, gleicht den Vorteil fast aus.

### 1.6 Abbruch: die genaue Stelle

- **Was fehlt:** eine untere Schranke `Φ ≥ (c/2)·m·q⁴` (Satz Φ), gleichwertig ein `γ ≥ c′` (Lemma S).
- **Warum es hängt:**
  - Die ersten drei Momente von `F` sind durch die Bedingung an `R` festgelegt und lassen Gleichheit zu.
  - Das Hindernis ist global. Zu je `q+1` Spalten auf einer Normkurve gibt es ein `R` mit `q²` Punkten: die Ebene über einer imaginären Sehne (Skizze, mit dem Standardsatz „genau eine Sehne durch jeden Punkt“). Erst die `(q+2)`-te Spalte zerstört es, per Schubfach: `q+2` Punkte auf `q+1` Ebenen durch die Sehne.
  - Für Unterräume `R` gibt das sofort `#R ≤ q`. Für beliebige `R` fehlt die quantitative Fassung.
- **Nächster Ansatz:** Drei-Punkt-Schranken (SDP), oder ein Struktursatz für `R` mit kleinem `Φ`.
- **Bestes allgemeines Teilergebnis:** `q² − M ≥ 2q − 3`. Ein `c·q^{1+ε}` für alle Lagen habe ich nicht; bei FC gibt es die LP nach den Daten auch nicht sicher her.

## 2. Teilfrage 2: Folgerung für `μ(q)`

### 2.1 Im `T`-Sterne-Profil — Status: Beweis

Aus `#R = q² − T(qt+1) ≤ M` und `δ = 2tT`:

> `δ ≥ 2(q² − M − T)/q`.

- Mit R-F: `δ ≥ 4 − (6+2T)/q`. Das ist leer.
- **Bedingt** (`M ≤ (1−c)q²`): `δ ≥ 2cq − 2T/q > 2cq − 2`, weil `T < q`.
- **Bedingt** (`M ≤ Cq^{3/2}`): `δ ≥ 2q − 2C√q − 2`.
- **Schwelle:** `q² − M ≥ γ′q^{3/2}` gibt nur `δ ≥ 2γ′√q − 2`. Die Bilanz `B′ ≥ 0` gibt schon `δ ≳ 2√(2qT)`. Eine Fehlmenge der Ordnung `q^{3/2}` bringt also nichts Neues. Man braucht `q² − M ≫ q^{3/2}·√T`.

### 2.2 Axiale Sterne allgemein — Status: Beweis

**Voraussetzung.** Die schweren Nebenklassen sind genau die `z_a + U_ij` (`a ≤ T`). `S` sei die Menge der Punkte von `W` in schweren Nebenklassen, `R = W∖S`.

- `R` erfüllt R1, also `#S ≥ q² + δ − M`.
- Je Orientierung ist `Σ_{F schwer} m_F ≤ δ + T`.
- Ein Punkt auf einer Achse `z_a + L_i` liegt in mindestens `q+1` schweren Nebenklassen, ein achsenfremder Punkt in mindestens einer.

Also `(q+1)·#S_ax + #S_off ≤ J(δ+T)`, und daraus

> `δ ≥ [2(q² − M) − (q+2)T]/q − 2·#S_off/(q+1)`.

### 2.3 Unter Satz Z — Status: Beweis, mit Korrektur der Erwartung

- Satz Z liefert die Voraussetzung von 2.2 mit `T ≤ 2`. Er legt die Kollisionen auf `L_i`-Geraden auf die Achsen, schließt aber achsenfremde Haufenpunkte nicht aus.
- Also gilt `δ ≥ 2(q²−M)/q − 2 − 4/q − 2·#S_off/(q+1)`.
- Die Aussage „unter (G) und Satz Z folgt `δ₄ ≥ (2c − o(1))q`“ gilt nur mit der Zusatzannahme `#S_off = o(q²)`.
- Die Achsenlast (MU-OQ §2.4c) reicht dafür nicht. Sie lässt je Zentralebene etwa `2τ` achsenfremde Punkte zu, zusammen bis zu `J(2τ+1) ≥ q²`.

**Prüfwerte.**
- `q = 9`, FC, `M = 27`: reine Achsensterne brauchen `δ ≥ 12 − 2T/9`, also `δ ≥ 11`. Der Bau hat `δ = 24`, kein Konflikt.
- `q = 5`, `M = 9`: `δ ≥ (32 − 2T)/5`, also `δ ≥ 5`. Bekannt ist 9 (FA, nicht `L = J`).
- `q = 7`, `M ≤ 34`: `δ ≥ 4`. Bekannt ist 22.

## 3. Teilfrage 3: Brücke zu beliebigem `W`

**Ansatz (Beweis).** `W₁` seien die Punkte in keiner schweren Nebenklasse, also `#W₁ ≤ M`. Für `x ∈ W₂ = W∖W₁` sei `h⁺(x)` die Zahl der Orientierungen, in denen `x` schwer liegt. Dann

> `Σ_{x∈W₂} h⁺(x) = Σ_{i<j} Σ_{F schwer} m_F ≤ 2Jδ`, also `δ ≥ (q² + δ − M)·h̄/(2J)`,

mit `h̄` dem Mittel von `h⁺` auf `W₂`. Aus `M ≤ (1−c)q²` folgt `δ ≥ c′q` genau dann, wenn `h̄ ≳ q`. Ohne das bleibt `δ ≥ 2c`.

**Wo es scheitert.**
1. **Billige Punkte.** Ein Punkt mit einer Kollision `x − y ∈ U_ij` abseits der Achsen hat `h⁺ = 1`. Die bekannten Zeugen (`q = 7`: rund 18 schwere Nebenklassen je Orientierung bei `δ = 22`) bestehen fast nur aus solchen Paaren. Dort greift Ü2 (`m_F ≤ 2 ⇒ δ ≳ q²/2`), nicht `M`.
2. **Die robuste Fassung ist falsch (Skizze, mit Standardfakten zur Raumkubik).** Sei `M_k` die größte Menge, in der jeder Punkt in höchstens `k` Orientierungen kollidiert. Für FC ist `M₁ ≥ q²`:
   - Sei `E` die Ebene über einer imaginären Sehne `ℓ` der Kubik.
   - Jede Ebene durch `ℓ` enthält genau einen Kubikpunkt. Die Ebene `⟨ℓ, λ*⟩` enthält ein `c_t`, und nur die Sekante `λ*c_t` trifft `ℓ`.
   - Also ist `K ∩ E` eine einzige Richtung in einem einzigen `U`. Jeder der `q²` Punkte liegt in genau einer schweren Nebenklasse, mit `m_F = q`.
   - Eine Brücke muss die Haufengröße wiegen, nicht nur Orientierungen zählen.
3. **Paarzählung sieht nur `δ·m*`.** Lemma S (robust) auf `W` selbst mit `P_K ≤ J·m*·δ` gibt `δ·m* ≥ 2(γ(q−1) − 1)·s_max/s_K`. Das ist die Form von Ü2 und endet mit `m* ≤ δ+1` bei `√q`. Kein LP-artiger Beweis für `M` überträgt sich direkt auf `W`.

**Was reichen würde (Vermutung).** Eine Aussage der Form `#W ≤ M(Λ) + C·q·δ` für jedes zulässige `W`. Für axiale Sterne gilt sie mit `C = ½` (2.2). Sie ist ein Konzentrationslemma mit Gewichten: Punkte in schweren Nebenklassen liegen im Mittel in `Ω(q)` davon. Zusammen mit `M ≤ (1−c)q²` gäbe sie `δ₄ ≥ (c/C)·q`.

## Tabelle

| Teilfrage | Ergebnis | Status | was fehlt |
|---|---|---|---|
| 1, Ziel | `M ≤ (1−c)q²` für alle `L = J` | nicht erreicht | untere Schranke `Φ ≥ (c/2)mq⁴` bzw. `γ ≥ c′` |
| 1, Satz Φ | `Σ C(r−1,2)·F = a·m·(M₀ − m)`; R-F neu; Gleichheit nur bei Träger auf `r ∈ {1,2}` | Beweis | – |
| 1, Lemma S | `m ≤ 1 + (q−1)·S/(S − q·s_max)`; `M ≤ q(q+γ)/(1+γ)`; robuste Fassung | Beweis | – |
| 1, `q = 9` FC | 13 Hyperebenen durch `λ*`, alle 78 Schnitte in `K`; `M ≤ 27`, scharf, `γ = 3` | Beweis von Hand | Verallgemeinerung auf `q = 3^h` offen |
| 1, `q = 5` | allgemeine Schranken 18 bzw. 15 gegen `M = 9` | verträglich | Handzertifikat für 9 |
| 1, Satz H | `q` gerade, `q+1` komplanare Spalten: `M ≤ q²/2` | Beweis | – |
| 1, Reichweite der LP | `γ → 0`; Fehlmenge `≈ 1,6·q^{3/2}` (Zufall), `O(q)` bis `q^{3/2}` (FC) | Vermutung (Daten) | Beweis; Drei-Punkt-Schranke |
| 1, Teilergebnis | `q² − M ≥ 2q − 3`; kein `c·q^{1+ε}` | Beweis / offen | siehe §1.6 |
| 2, Profil | `δ ≥ 2(q²−M−T)/q`; bedingt `δ > 2cq − 2` bzw. `2q − 2C√q − 2`; Schwelle `q² − M ≫ q^{3/2}√T` | Beweis (bedingt an `M`) | Schranke für `M` |
| 2, axial allgemein | `δ ≥ [2(q²−M) − (q+2)T]/q − 2·#S_off/(q+1)` | Beweis | – |
| 2, unter Satz Z | Folgerung nur mit `#S_off = o(q²)` | Beweis; Erwartung korrigiert | Schranke für achsenfremde Haufenpunkte |
| 3, Brücke | `δ ≥ (q²+δ−M)·h̄/(2J)`; scheitert an billigen Punkten, an `M₁(FC) ≥ q²`, an der Paarzählung | Beweis / Skizze (Gegenbeispiel) | `#W ≤ M + Cqδ` (Vermutung) |
