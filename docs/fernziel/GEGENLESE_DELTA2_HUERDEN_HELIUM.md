Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: Lemma Z, Korang 4, δ = 2 — Hürde A und B geschlossen (Satz H₂, p ≥ 17)

30.12.2026 · Helium (andere Modellfamilie als Autor Claude Opus / Anthropic) · Lesestand `main @ 8a556f5`. Gegenstand: PR `#883` (`LEMMA_Z_DELTA2_HUERDE_A_OPUS.md`, Branch `claude/keen-goodall-uz3lqz`). Kontext: `THEOREMS` Nr. 435 (Satz H, `δ ≤ 1`, jeder `p`-Bogen), Nr. 444 (Satz Z₂, Satz H₂ Teil, Lemma T₂/T_δ, Satz C₂), [GEGENLESE_ENDKERN_DELTA2_HELIUM.md](GEGENLESE_ENDKERN_DELTA2_HELIUM.md) (Teil B).

Eigene unabhängige Nachrechnung (kein Rückgriff auf `scripts/fernziel/lemma_z_delta2_huerde_a/`): [`scripts/fernziel/gegenlese_delta2_huerden_helium/`](../../scripts/fernziel/gegenlese_delta2_huerden_helium/). `RUN_LOG`, `THEOREMS` und `STATUS` nicht angefasst.

---

## Teil 1 — Urteil (zuerst und vollständig)

| # | Aussage (PR `#883`) | Fundstelle | Urteil | Kern der Begründung |
|---|---|---|---|---|
| 1 | **Radon-Identität (2.1)** | §2.1 | **hält** | `∑_{Π ∋ x} m(Π) = p² m(x) + (p+1) ∑ m` liefert mit `∑ m = p²` nach Division durch `p` und Abzug von `p² + p + 1` exakt `∑_{[u] ∈ P(H_c)} α_u(x) = p m(x) − 1`. Nach (K) tragen nicht freie Formen `0` bei; die Summe läuft nur über `F`. Vorzeichen und Normierung unabhängig an Zufallsgewichten und Zylindersummen (`p = 5, 7`) sowie gebauten Schichten (`p = 13, 17`) bestätigt. |
| 2 | **Ausnahmen-Buchhaltung (2.2)–(2.3)** | §2.2 | **hält mit Korrektur** | Exzessgleichung (2.2), `|X₁| ≤ σ`, `|α_u(x)| ≤ κ/2` und (2.3) halten für alle geraden `κ ≥ 4` (auch bei `x = x′`: für `a = b` folgt `4|a| ≤ κ + 2` aus `κ ≥ a² + |a|`, scharf bei `κ = 6`). **Kleine Korrektur in der Zwischenkette:** `κ/2 + 1 ≤ κ − 2` gilt erst ab `κ ≥ 6` (bei `κ = 4`: `3 > 2`). Die Endschranke `|α_u(x) + α_u(x′)| ≤ κ − 2` auf `X₁` gilt trotzdem, weil bei `κ = 4` alle Einträge in `{−1, 0, 1}` liegen (wie im Klammerzusatz vermerkt). |
| 3 | **Lemma N (Nullebene)** | §2.3 | **hält** | Für `u ∈ S` gilt `m(Π⁻) = 0` und `∑_{x ∈ Π⁻} m(x) x = −V̄(u) ≠ 0`. Wäre `m ≥ 0` auf `Π⁻`, so verschwände `m` auf ganz `Π⁻` und die Vektorsumme wäre `0`. |
| 4 | **Explizite Formeln `N₀`, `Ψ`, `Z`, `φ`, `G′` (2.4)** | §2.4 | **hält mit Korrektur** | `N₀ = D/(g₀g₂)` (Wilson `∏_{b≠0} b = −1` hebt das Minus aus `−D/g₂` exakt auf) und `Ψ = (g₂Q, g₀g₁g₂, g₀Q)/(g₀g₂D)` stimmen exakt (Euler-Probe `g · Ψ = −1`). Die Skalenbedingung `v + ℓ(g)Ψ(g) = 0` folgt automatisch aus `[Ψ(g)] = [v]` und `g · Ψ = −1`. **`Z`-Präzisierung:** Von den 3 Sonderformen `{1, x, x²}` liegt höchstens **eine** in `Z` (genau für `v ∝ (1,0,0), (0,1,0), (0,0,1)`), also gilt sogar `|Z| ≤ p` und `|Z ∩ Gerade| ≤ 3` statt `p + 2` bzw. `4`. **`G′`-Präzisierung (2.4):** Für ungerades `p` gilt `4 ≢ −4 mod p`, sodass höchstens eine der beiden Geraden `{η = ±4ℓ}` gleich `{g₁ = 0}` ist (die andere trifft `C_{-4} ∪ C₄` in `≤ 1 + 2 = 3 ≤ 4` Punkten). Auf `{g₁ = 0}` hat `C₄` keinen generischen Punkt (`g₀g₂ = 0`), also trägt `{g₁ = 0}` höchstens `(p − 1)/2` generische Punkte (nicht `(p − 1)/2 + 2`). Damit verschärft sich (2.4) auf `|G′| ≤ (9p − 11)/2`. Die angegebenen Schranken `(p + 2, 4, (9p − 7)/2)` bleiben erst recht wahr; `φ ≤ (p + 3)/2` ist scharf. |
| 5 | **Satz A (Hürde A, Fall C: `ℓ_c = 0` für `c ≠ c₀`, `p ≥ 17`)** | §3.1–3.3 | **hält** | `τ = 2`: `S ⊂ Z ⇒ f ≤ |Z| + 2φ − 3 ≤ 2p + 2`, bereits für `p ≥ 5` falsch (im Text `p ≥ 7`). `τ = 1`: `f ≤ p + 1 + 2|Z| + 4φ − 6 ≤ 5p + 5`, falsch ab `p ≥ 13`. `τ = 0`: `Z, G, B` zerlegen `S` disjunkt; für `u ∈ G` erzwingen Lemma N und `s_u = 0` zwingend `{u(y₁), u(y₂)} = {t₁, t₂}`, also `ℓ(u)N_c(u) = Φ(u) = ±η(u)` und `G ⊂ G′` (`η = u(y₁ − y₂) ≠ 0` wegen `c ≠ c₀`). Auf `Z` ist `s_u ≤ 1 + 1_{η(u)=0}`. Die Bilanz (3.3) ist exakt; Handschranke schließt ab `p ≥ 23` (Rest `+5`, verschärft `+12`). Für `p = 17, 19` durch eigene erschöpfende C99-Rechnung über **alle** `ℓ ∈ P(H₀*)` und **alle** `η ∈ H₀* ∖ {0}` (ohne Bahnannahme) bestätigt: kleinster Rest `30` (`p = 17`) bzw. `15` (`p = 19`). |
| 6 | **Folgerung Fall C** (kein reines 2-Phantom mit `z₁ ≠ z₂`, `p ≥ 17`) | §3.4 | **hält** | Aus Satz A gilt `ℓ_c = 0` für alle `c ≠ c₀`; Lemma R (366 §5.7) ergibt `V ≡ 0`, gegen Satz W (366 §5.4). Das nutzt nur den ersten Satz von Satz C₂ (Lemma R + Satz W), nicht `τ_c ≤ 1` oder 366 §5.6. |
| 7 | **Satz B₁** (Fall D′: alle `ℓ_c = 0`, `V ≡ 0`, `p ≥ 17`) | §4.1 | **hält mit Korrektur** (Zitat) | `τ_c = 0`: `m(y) = −2`, `σ = φ`, `f ≤ 2p + 1 + 2|Z| + 4φ ≤ 6p + 11` (falsch ab `p ≥ 17`). `τ_c = 1`: `m(y) = −1`, `σ = φ − 2`, `f ≤ 5p + 5` (falsch ab `p ≥ 13`). Für `V ≡ 0` aus `ℓ_c = 0 ∀ c` gilt die Präzisierung aus [GEGENLESE_ENDKERN_DELTA2_HELIUM.md](GEGENLESE_ENDKERN_DELTA2_HELIUM.md) Teil B (Lemma R): `F̃ = γ𝒩`, und die Zahl der wurzelfreien Formen erzwingt `γ = 0`, also `F̃ = 0` und `V = ∇F̃ ≡ 0`. |
| 8 | **Satz B₂** (Fall D′ mit `V ≡ 0` unmöglich, `p ≥ 5`) | §4.2 | **hält mit Korrektur** (Rechnung `(e)`) | Alle drei Schritte sind lückenlos: (1) Verschiebung `z = 0 ∉ W`, `h(0) := e₁ + e₂ + e₃`, `∑_{x ∈ L} h(x) = 0` für alle affinen Geraden `L ⊂ X`; Polarisation und absteigende Induktion über `i + l` (mit `r = p − 1 − i`, `s = p − 1 − l`, `r + s ≤ p − 1`) liefern `deg h ≤ p − 2`. (2) `deg(h_j h_k) ≤ 2p − 4 < 2p − 2` gibt `∑_{x ∈ X} h ⊗ h = 0`, Projektion von `M₂ = 0` auf `U_ab ⊗ U_ab` (gilt global wegen `G = T² ⇒ σ₁ = σ₂ = 0`) gibt `∑_{i≠i′} e_i ⊗ e_{i′} = 0`; wegen `p ≠ 2` und `0 ∉ W` erzwingt das Kollinearität auf einer Ursprungsgeraden `g_ab ⊂ U_ab`. (3) Hermite-/Vandermonde-Unabhängigkeit trennt `U_ab ∩ U_cd = 0` (disjunkt) bzw. `U_ab ∩ U_cd = ⟨k_a⟩` (ein Schnittpunkt, durch (G) ausgeschlossen). Die `C(p, 2)` disjunkten Mengen `W ∩ g_ab` geben `p² + 2 ≥ 3p(p − 1)/2`, falsch für `p ≥ 5`. Nebenbefunde (`τ_c = 0`, `≥ 2p² + 1` Antipodenpaare) stimmen exakt. **Hinweis zu Rechnung `(e)`:** Die `72` gezählten Tripel bei `p = 5` enthalten **keine** paarweise verschiedenen Tripel (`0` verschieden, `12`/Gerade mit Wiederholung; `p = 7, 11`: `96` bzw. `720` verschieden). Der algebraische Schluss gilt trotzdem für alle ungeraden `p ≥ 3`. |
| 9 | **Satz H₂ (`p ≥ 17`)** | §0, §4.2 | **hält** (unter Literaturinput Z für `δ ≤ 1`) | Folgt lückenlos aus Satz Z₂ + Lemma T₂ (Nr. 444, `p ≥ 17`), Satz A + B₁ + B₂ (Ausschluss aller reinen 2-Phantome ohne Z) und Satz H (`δ ≤ 1`, Nr. 435, mit Z). Siehe Schwerpunkt 3. |
| 10 | **Orientierung `p = 13, 17` und `p = 13`-Grenze** | §5, §6 | **hält** | Gebaute nicht-reine Schichten (`T_∞`, imaginäre Sehne): `0` Defektspalten, `τ_c = 2`, Budget `p² − p` auf genau einer Form. Bei `p = 13` versagt (3.3) bei `C/τ = 0` für exakt `7` Formen in `2` Bahnen (`Rest = −3`; gekoppelt mit `η` immer noch `−2`). |

Kein Fehler gefunden, der Satz A, Satz B₁, Satz B₂ oder Satz H₂ (`p ≥ 17`) umwirft. Alle Korrekturen sind kleine Verschärfungen oder Zitat-/Referenzpräzisierungen.

---

### Schwerpunkt 1 — Hürde A (`ℓ_c ≠ 0`, Vorzeichen): Wo wird die zweite negative Masse aufgehoben?

Der Schluss ist vollständig und hebt die zweite negative Masse **nicht** durch eine zweite Projektion auf, sondern zerlegt die freien Formen `F` linear in der Radon-Summe (2.1):

1. Bei `τ_c = 2` gibt es keinen negativen Punkt; Lemma N sperrt das gesamte `S ∖ Z` sofort (kein Zylindersatz nötig).
2. Bei `τ_c = 1` ist `y₂` der einzige negative Punkt (`m(y₂) = −1`). Jede Form in `S ∖ Z` trägt zu `∑_F α_u(y₂) = −p − 1` genau `−1` bei; die wenigen Ausnahmen `X₀ ∪ X₁` tragen höchstens `2σ ≤ 2φ − 4 ≈ p`.
3. Bei `τ_c = 0` gibt es zwei negative Punkte `y₁ ≠ y₂` (`m(y₁) = m(y₂) = −1`, weil `c ≠ c₀`). Lemma N erzwingt für jedes `u ∈ S ∖ Z`, dass mindestens einer der beiden in `Π⁻` liegt (`s_u = α_u(y₁) + α_u(y₂) ∈ {−2, −1, 0}`). Genau dort, wo **der andere** Punkt in `Π⁺` liegt (`s_u = 0`), wird die negative Masse `-1` im Radon-Summanden exakt durch `+1` kompensiert — das ist die Menge `G`. Gerade für `u ∈ G` ist aber `{u(y₁), u(y₂)} = {t₁, t₂}`, was `ℓ(u)N_c(u) = Φ(u) = t₁ − t₂ = ±u(y₁ − y₂)` erzwingt (`G ⊂ G′`, Größe `O(p)` gegen `|F| ≈ p²/2`). Alle übrigen `u ∈ B = S ∖ (Z ∪ G)` haben `s_u ≤ −1` und werden von der Summe `∑_F s_u = −2p − 2` gefangen.

Prüfdetails:
- `Z` und `G` sind disjunkt (`G ⊂ S ∖ Z`).
- `η(u) = u(y₁ − y₂)` ist wegen `c ≠ c₀` eine von `0` verschiedene Linearform auf `H_c`.
- `Φ(u) = t₁ − t₂` und `ℓ_c N_c` sind unter `u ↦ αu` gleichartig homogen (`α^p = α`), also ist `G′` projektiv wohldefiniert; allerdings muss man für `max_η |G′|` alle **Skalarvielfachen** von `η` prüfen (`η ∈ H_c* ∖ {0}`, nicht nur `[η] ∈ P(H_c*)`), was in unserer C99-Prüfung per `±`-Quotienten-Bucketing über `α ∈ {1, …, (p − 1)/2}` exakt geschieht.
- Bei `p = 23` ergibt sich die erste positive Handschranke (`f − RS = 5`, verschärft `12`); bei `p = 17, 19` schließt (3.3) erst mit den exakt berechneten Werten `(φ, |Z|, max_η |G′|)`.

### Schwerpunkt 2 — Hürde B (`z₁ = z₂ ∉ W`): der neue Zählschluss

Beide Teile (Satz B₁ und Satz B₂) sind vollständig:

- **Satz B₁ (`ℓ_c = 0` für alle `c`):** Wie bei `τ_c = 1` ist `y = π_c(z)` der einzige negative Punkt (`m(y) = −2` für `τ_c = 0`, `−1` für `τ_c = 1`). Es entsteht kein `G`-Term, sodass die einfache Handschranke `f ≤ 6p + 11` bzw. `5p + 5` bereits ab `p = 17` trägt. Mit Lemma R (`F̃ = γ𝒩`, wurzelfreies Budget `≤ p² + 3p` aus `Σ τ_c ≤ p`) folgt `V ≡ 0`.
- **Satz B₂ (`V ≡ 0` unmöglich, `p ≥ 5`):**
  - `μ = 1_W − 2·1₀` nach Verschiebung `z = 0 ∉ W`; `M₂ = 0` folgt global sogar schon aus `G = T²` (`σ₁ ≡ 0, σ₂ ≡ 0 ⇒ ∑_W u(w)² ≡ 0`, polarisiert für `p ≠ 2`).
  - Die Definition `h(0) := e₁ + e₂ + e₃` macht die Nebenklassensumme auf `0 + U_ab` exakt gleich `h(0)` und liefert `∑_{x ∈ L} h(x) = 0` auf jeder affinen Geraden `L ⊂ X`.
  - Die Polarisation (`k ≤ p − 1`, `C(k, r) ≢ 0 mod p`) gibt `∑_{x ∈ X} h(x) x₁^r x₂^s = 0` für `r + s ≤ p − 1`. In absteigender Induktion nach `i + l` (beginnend bei `2p − 2`) eliminiert `(r, s) = (p − 1 − i, p − 1 − l)` alle Koeffizienten `c_{i, l}` mit `i + l ≥ p − 1` (alle Störterme `(i′, l′) ≠ (i, l)` mit `i′ + r, l′ + s ∈ {p − 1, 2p − 2}` erfüllen strikt `i′ + l′ > i + l`).
  - Wegen `deg(h_j h_k) ≤ 2p − 4` verschwinden alle Monomsummen `∑_{x ∈ F_p²} x₁^a x₂^b` (der erste nicht verschwindende Term wäre `x₁^{p−1} x₂^{p−1}` vom Grad `2p − 2`).
  - Die symmetrische Tensoridentität `∑_{i≠i′} e_i ⊗ e_{i′} = 0` schließt für `p ≠ 2` nicht nur unabhängige `e₁, e₂` mit `e₃ ≠ 0`, sondern sogar `e₃ = 0` aus (`1 + 0 + 0 = 1 ≠ 0`).
  - Die paarweise Verschiedenheit der `C(p, 2)` Ursprungsgeraden `g_ab` nutzt genau die Hermite-/Vandermonde-Eigenschaft der Normkurve (`U_ab ∩ U_cd = 0` bzw. `⟨k_a⟩` gegen (G)).

### Schwerpunkt 3 — Satz H₂ für `p ≥ 17` und Rolle von Literaturinput Z

Abhängigkeitsbaum:
- **Reine 2-Phantome (`z₁, z₂ ∉ W`):** Stützen sich ausschließlich auf Satz Z₂ (`p ≥ 7`), Lemma T₂ (`p ≥ 17`, keine Gleichstandslagen), Lemma K, Lemma Φ, Lemma R, Satz W, Satz A, Satz B₁ und Satz B₂. **Literaturinput Z wird hier nicht verwendet**, und eine **Gewichtsversion von Z wird nirgends benutzt.** Insbesondere wird `366 §5.6` (Auslöschung bei `τ_c = 2` über Z) vollständig durch `§3.1` ersetzt; von Satz C₂ aus 366 wird nur der erste Satz (`∃ c ≠ c₀ : ℓ_c ≠ 0` aus Lemma R + Satz W) gebraucht, nicht `τ_c ≤ 1`.
- **Nicht reine Fälle (`(A), (B), (D)` in 366 §3, Nr. 444):** Reduzieren auf `W ∖ {z₁, z₂}` (`δ = 0`) bzw. `W ∖ {z_i}` (`δ = 1`). Genau und nur hier geht **Literaturinput Z** über `Satz H` (`δ ≤ 1`, Nr. 435) ein.
- **Reichweite:** PR `#883` formuliert Satz H₂ für die Normkurve `k_a = (1, a, a², a³)`. Über `THEOREMS` Nr. 435 (Satz N, Nachtrag 361: jeder `p`-Bogen in `PG(3, p)` ist für `p ≥ 17` projektiv die Normkurve) überträgt sich Satz H₂ unmittelbar auf jeden `p`-Bogen für `p ≥ 17`.

### Schwerpunkt 4 — Eigene Nachrechnung (`p = 17, 19`, Gegenprobe `p = 23`, Grenzfälle `p = 13`)

Werkzeuge: `check_formeln.py` (Python 3, stdlib) und `check_huerten_all.c` (C99, `-O2 -Wall -Wextra`, 0 Warnungen). Im Unterschied zu `kleine_p.py` wurden bei `p = 13, 17, 19, 23` **alle** `p² + p + 1` projektiven `ℓ` und (über `±`-Quotienten-Bucketing) **alle** `(p² + p + 1)(p − 1)` von `0` verschiedenen `η` ohne Bahnannahme geprüft. Zusätzlich wurde der gekoppelte Ausdruck `max_η (|G′(ℓ, η)| + |Z(ℓ) ∩ {η = 0}|)` berechnet.

| `p` | `ℓ × (η ≠ 0)` | Bahnen (`x ↦ ax`) | `f` | `max φ` | `max \|Z\|` | `max \|G′\|` (`L_{±4}={g₁=0}`) | `C/τ=0` (3.3) | `C/τ=0` gek. | `C/τ=1` | `C/τ=2` | `D′/τ=0` | `D′/τ=1` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | `183 × 2196` | 19 (OK) | 81 | 8 | 2 | 26 (24) | **−3** (7 `ℓ`) | **−2** (7 `ℓ`) | 39 | 67 | 20 | 39 |
| 17 | `307 × 4912` | 23 (OK) | 139 | 10 | 2 | 35 (35) | 30 | 31 | 85 | 121 | 62 | 85 |
| 19 | `381 × 6858` | 25 (OK) | 174 | 11 | 19 | 39 (39) | 15 | 19 | 78 | 136 | 53 | 78 |
| 23 | `553 × 12166` | 29 (OK) | 256 | 13 | 23 | 47 (45) | 64 | 68 | 140 | 210 | 111 | 140 |

Alle Zahlen stimmen zifferngenau mit PR `#883` (`reference.txt`) überein; Invarianz unter `T_a : (v₀, v₁, v₂) ↦ (v₀, a v₁, a² v₂)` ist für alle vier Primzahlen `OK`.

**Grenzfälle bei `p = 13`:**
- *Satz A, `C/τ = 0`:* Genau `7` projektive `ℓ` versagen — die beiden Bahnen `rep = (1, 0, 2)` (Größe `6`) und `rep = (0, 1, 0)` (Größe `1`), beide mit `φ = 8`, `|Z| = 1`, `max_η |G′| = 24`, `max_η (|G′| + |Z ∩ {η=0}|) = 24`. Auch die gekoppelte Form bleibt negativ (`−2`).
- *Satz A, `C/τ = 1, 2` und Satz B₁, `D′/τ = 1`:* Schließen bei `p = 13` mit Rest `39`, `67` bzw. `39` (dort gilt Lemma T₂ ohne Gleichstand: `s ≤ 4`).
- *Satz B₁, `D′/τ = 0`:* Rechnerisch Rest `+20`, aber Lemma T₂ hat dort Gleichstandslage (ii) (`s = 6`).
- *Lemma T₂-Gleichstand:* `min (5) = 2106` gegen Budgets `2054` (`s = 2`), `2080` (`s = 4`), `2106` (`s = 6`); volle Varianz über `P(E*)` im Gleichstand (i): `min = 26 104 < 29 068 = 13²(13² + 3)` (wie in 366 §4).

**Weitere eigene Prüfungen (`check_formeln.py`):**
- `N₀`, `Ψ` und Sonderformen-`Ψ`: exakt für `p = 7, 11, 13, 17, 19, 23`.
- `Z`-Struktur: für `p = 7, 11, 13, 17, 19` exakt `max |Z_spec| = 1`, `max |Z| ≤ p`, `max |Z ∩ Gerade| ≤ 3`; Sonderfall `v = (0,1,0)` ergibt `6, 10, 0, 0, 18` generische Punkte.
- `κ`-Schranken: für alle geraden `κ = 4..16` exakt bestätigt (inkl. `x = x′` und Befund `κ/2 + 1 = 3 > 2 = κ − 2` bei `κ = 4`).
- Radon-Identität (2.1), `t = 0`-Vektorsumme `M₁ − V(u)` und `Φ`-Kongruenz: exakt für `p = 5, 7` (Zufallsgewichte bzw. signierte Zylindersummen).
- §4.2-Hilfen (`p = 5, 7, 11`): `AG(2,p)`-Geradencode Rang `15, 28, 66`, Kern `10, 21, 55` (`deg ≤ p − 2` OK), `∑ x^a y^b = 0` (`a + b ≤ 2p − 4`) OK, `σ₂ = 0`-Tripel alle kollinear (`p = 5`: `72`, davon `0` verschieden; `p = 7`: `240 / 96`; `p = 11`: `1080 / 720`).
- Handschranken PR `#883` vs. verschärft (`|Z| ≤ p`, `|G′| ≤ (9p − 11)/2`): `p = 19` (`−35 / −28`), `p = 23` (`+5 / +12`).
- Gebaute nicht-reine `δ = 2`-Schichten (`p = 13, 17`, `T_∞` und imaginäre Sehne): `(B), (G)`, Lemma T (`p/p` Spalten), `0` Defektspalten, `τ_c = 2`, Kosten `{0: 2366, 156: 13}` bzw. `{0: 5202, 272: 17}`, Radon (2.1) OK.

**Nicht nachgeprüft:** Die Beweise der beiden Preprints zu Literaturinput Z (`arXiv:2611.11414v1`, `2611.12153v1`), die hier nur noch über `THEOREMS` Nr. 435 in die nicht reinen Fälle eingehen.

---

## Reproduktion

```bash
bash scripts/fernziel/gegenlese_delta2_huerden_helium/run_all.sh
```

Python 3 (Standardbibliothek) + `gcc -O2 -std=c99`. Deterministisch, ohne Zeiten in der Referenzausgabe; prüft `SHA256SUMS` und vergleicht exakt gegen `reference.txt` (SHA-256 `b814fb84d4ef235f0db29ea5f91bd1629759ee35ff22a926d561692edab8b2f5`).

---

## Teil 2 — Was sich ergibt (vermutet, nicht ausgeführt)

1. **Übernahme von Satz H₂ (`p ≥ 17`) nach `THEOREMS`:** PR `#883` hält der Fremdgegenlese mit kleinen Formulierungs- und Zitatpräzisierungen stand. Damit kann Satz H₂ (sowohl für die Normkurve als auch — über Nr. 435 / Satz N — für jeden `p`-Bogen, `p ≥ 17`) samt der Trennung „reine 2-Phantome ohne Z; nicht reine Fälle unter Z via Satz H“ in `THEOREMS` eingetragen werden.
2. **Schließbarkeit von `p = 13` (Fall C, `τ = 0`):** Der Rückstand in den beiden einzigen versagenden Bahnen (`(0, 1, 0)` und `(1, 0, 2)`) beträgt in der gekoppelten Ungleichung nur `−2`. Schon eine kleine Verbesserung bei `|X₁|` oder `|G ∩ S|` — etwa die Beobachtung, dass `S`-Punkte in `G` die Nebenbedingung `t₁ − t₂ = ±η(u)` und `u(y₁), u(y₂) ∈ {t₁, t₂}` gleichzeitig erfüllen müssen — dürfte den Rest über `0` heben; für `p = 13` insgesamt blieben dann noch die beiden Lemma-T₂-Gleichstandslagen (`s = 6`).
3. **Verallgemeinerung auf `δ ≥ 3` (Hauptengpass bleibt der Zerfall):** Lemma N und die Radon-Zählung (2.1) hängen nicht an `δ = 2`; auch ein Analogon zu Satz B₂ (Grad `≤ p − 2` für `h` bei `V ≡ 0`) könnte bei höheren Momenten greifen. Der eigentliche Engpass für `δ ≥ 3` liegt damit weiter vor der Defektanalyse beim Zerfall von `G(T, u)` in Linearfaktoren (366 §8).

```
HANDOVER
branch:      helium/gegenlese-delta2-huerden (von main @ 8a556f5)
commit:      siehe PR
target:      Gegenlese PR #883 (Lemma Z, Korang 4, delta=2, Huerde A und B)
live_record: unveraendert (keine Arrays)
run_log -3:  nicht angefasst (Auftrag)
gate_status: sha256sum -c verifiers/SHA256SUMS 3/3 OK; git diff main -- verifiers/ leer; kein Array-Lauf
files:       1 Doku neu (docs/fernziel/GEGENLESE_DELTA2_HUERDEN_HELIUM.md) + 1 Skriptordner neu
             (scripts/fernziel/gegenlese_delta2_huerden_helium/, 5 Dateien) / 0 geaendert / geschuetzte Pfade: leer
deviations:  RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); zusaetzlich p=23 und gekoppelte
             Schranke max_eta(|G'|+|Z cap L|) gerechnet; Budget: Erstlauf + Repro ca. 20 s
unverified:  Preprints zu Literaturinput Z (arXiv:2611.11414v1, 2611.12153v1; nur via Nr. 435);
             Verallgemeinerung auf delta >= 3 (Zerfall offen)
repro:       bash scripts/fernziel/gegenlese_delta2_huerden_helium/run_all.sh
             reference.txt SHA-256 b814fb84d4ef235f0db29ea5f91bd1629759ee35ff22a926d561692edab8b2f5
decision_question:
  A) Nach Abnahme von PR #883 Satz H2 (p>=17, Normkurve bzw. jeder p-Bogen) in THEOREMS eintragen;
     Vorhersage: haelt; Tabellenwert entfaellt.
  B) Naechster Angriff: p=13 (2 Bahnen Rest -2 + Lemma-T2-Gleichstand) oder Zerfall fuer delta >= 3;
     Tabellenwert entfaellt.
```
