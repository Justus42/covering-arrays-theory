# Gegenlese – Faktor b, Schnittzählung, leere Ecken (Nr. 256–264)

R3/R4 · gebündelte Gegenlese · Claude Opus (Claude Code) · 16.12.2026 · Basis `4e591ba` ·
`CA(q^q+d; q,q+2,q)` · Handprüfung. Begleitrechnung nur für Zählkerne, kleine Modelle und
Konstanten, keine Suche.

**Gegenstand (SHA-256 stimmen mit den Nachträgen 76–78 überein):**

| Lieferung | Modell | Nr. | SHA-256 |
|---|---|---|---|
| [`R3_TQ_MITTELPUNKTE_ASTRA.md`](R3_TQ_MITTELPUNKTE_ASTRA.md) | Codex/Astra (GPT-Familie) | 256, 257 | `a7e48fb5efdf23c1a604ed12e695b357dff38c3a703893cb5b4cd57b003c0df6` |
| [`R3_TQ_SCHNITTZAEHLUNG_GEMINI.md`](R3_TQ_SCHNITTZAEHLUNG_GEMINI.md) | Gemini 4 Neon | 258–260 | `4838f9ced6af77ac4dd96123a22def44b7d80d5b70fea28a8e9cfd391cf8431a` |
| [`R3_TQ_LEERE_ECKEN_DOT.md`](R3_TQ_LEERE_ECKEN_DOT.md) | ChatGPT/Dot (GPT-Familie) | 261–265 | `9c29dc0f1c4c23e6cd9f260752394bed443438f26d1c6b610685b6df7e1d8cc6` |

Dots Datei liegt am Stand dieser Gegenlese nur im offenen PR `#496` (Branch
`claude/leere-ecken-dot`, `1798bdb`). Der Link oben wird erst mit dessen Merge gültig.

**Benutzt:** [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md), Nachtrag 74–78 (78 aus `#496`);
[`THEOREMS.md`](../THEOREMS.md) Nr. 215, 242, 245, 248, 252–254;
[Leichte Ecken](R3_TQ_LEICHTE_ECKEN_ASTRA.md) §§1–3 mit
[Gegenlese](R3_TQ_GEGENLESE_LEICHTE_ECKEN_OPUS.md); [Orientierungen](R3_TQ_ORIENTIERUNGEN_ASTRA.md)
§2 und §5; [Über (a)](R3_TQ_UEBER_KLASSE_A_ASTRA.md) §1. Modellwechsel: Astra und Dot
(GPT-Familie), Neon (Gemini) → Opus (Claude). Die Lieferungen, `THEOREMS.md`, `RUN_LOG.md` und
`STATUS.md` habe ich nicht verändert.

**Begleitrechnung:**
[`scripts/fernziel/gegenlese_256_264/check.py`](../../scripts/fernziel/gegenlese_256_264/check.py),
Einzelheiten in §10.

**Bezeichnungen wie in Leichte Ecken §§1–2.** Gruppe `(G,k)`: Querfläche `G ∥ ik` mit
Mittelpunkt `k`, Punktmenge `Y(G,k)`, behalten bei `|Y| ≥ D+1`, `r_G = |Y(G,k)|`. `d′_yk`: Zahl
der `i` mit `y` in einer behaltenen Gruppe `G ∥ ik`. `K`: geordnete Paare verschiedener Pfeile
mit gleichem Ursprung `(y,k)` und gleichem Endniveau. `w_* = 2/C − ε`.

## 0. Ergebnis

| Nr. | Aussage | Ergebnis | Fundstelle | Korrekturen |
|---|---|---|---|---|
| 256 | Lineares Modell: Flächengrößen `p, q, 1`, Faser genau `bD`, `K = Θ(bD·R_X)` | **trägt mit Korrektur (Text)** | Astra §1 | K1, K2 |
| 257 | `Ω_{C,ε}(D²R) ≤ K ≤ S_RHS` unter (V) | **trägt mit Korrektur (Text)** | Astra §2 | K3, K4 |
| 258 | Fehlzeilen-Einschluss, `Σ\|E₁\| ≤ N₁`, Ausschluss `h ≤ √(q/(8(1+η)))` | **trägt mit Korrektur** (Definition, Text) | Neon §3 | K5, K6, K7 |
| 259 | Zwei Untergrenzen für `S_RHS`, Barriere `Σc² = o(qR)` | **trägt mit Korrektur (Text)** | Neon §4 | K8, K9 |
| 260 | Bedingter Ausschluss unter (Z1) + (Z2)/(Z2′) | **trägt mit Korrektur (Text)** | Neon §5 | K10 |
| 261 | Leere Ecke, `K = Σ_{e∉S}Σ_k \|I(e,k)\|(\|I(e,k)\|−1)` | **trägt** | Dot §1 | – |
| 262 | Prüfsummen-Beispiel `S₀ ∪ P` | **trägt mit Korrektur (Text)** | Dot §2 | K11 |
| 263 | `c₁D²R` Pfeilpaare mit je `c₂D` gemeinsamen Ursprungsrichtungen | **trägt mit Korrektur (Text)** | Dot §3 | K12 |
| 264 | `q − 2h` mehrfach belegte `ij`-Flächen bei gleichem Ursprungsniveau | **trägt mit Korrektur (Text)** | Dot §4 | K13 |

Einen Beweisfehler habe ich nicht gefunden. K5 ist die einzige Korrektur an einer Definition.
Sie macht den Beweis von Nr. 258 (2) erst wörtlich richtig, ändert aber keine Aussage. K7 stellt
fest, dass die Folgerung von Nr. 258 durch Nr. 215 I überholt ist. Alle anderen Korrekturen sind
Präzisierungen. **Zu Nr. 265 (§9):** Dots Bruchstelle ist richtig benannt, aber ungleich gewichtet.
Der gleichstufige Teil ist kein freier Vorrat. Er läuft über das Budget `e_F(a)` der Auswahl (V6).
Offen bleibt im Kern der windschiefe Teil.

## 1. Nr. 256: lineares Modell (Astra §1) – trägt

**Aufbau.** `p ≥ 3` prim, `q = p²`, Alphabet `𝔽_p²`. `p` Mittelpunkte `k` mit Werten
`u_k ∈ 𝔽_p²`. Dazu `p − 1` Blattklassen zu je `p` Koordinaten mit Werten `a_i ∈ 𝔽_p` und zwei
Konstanten, zusammen `p + p(p−1) + 2 = q + 2` Spalten. Je Klasse ein Erzeuger `v_i` einer
eigenen Geraden durch null. `p − 1 ≤ p + 1` Geraden stehen zur Verfügung. Die Gleichung lautet
`Σ_k u_k + Σ_i a_i v_i = 0`.

- **Geradeneinfachheit.** `u_k` ist bei festen übrigen Werten eindeutig. `a_i` ist eindeutig,
  wenn lösbar, denn `v_i ≠ 0`. Konstanten haben nur einen Wert. **Hält.**
- **Flächengrößen durch einen Punkt.** `ik` (Blatt, Mittelpunkt): `a_i` frei, `u_k` bestimmt,
  also `p` Punkte. `ij` in derselben Klasse: `a_i + a_j` fest, also `p` Punkte. `ij` in
  verschiedenen Klassen: `v_i, v_j` ist eine Basis, also ein Punkt. `kl` (zwei Mittelpunkte):
  `u_k + u_l` fest, also `q` Punkte. Jede Fläche mit einer Konstanten hat einen Punkt.
  **Hält.** Rechnung bei `p = 3` über alle 55 Richtungspaare und alle belegten Flächen (T1).
- **Kollisionen nur in einer Klasse.** Ein Schritt `t ∈ {1,…,D}` in der Gruppe `(G_ik(y),k)`
  endet auf dem Niveau `u_k − t v_i`. Gleichheit `t v_i = t′ v_j` mit `t, t′ ≠ 0` ist bei
  verschiedenen Klassen unmöglich. In derselben Klasse folgt `t = t′`. **Hält.** Kollisionen
  liegen also auf `ij`-Flächen derselben Klasse. Diese Blattpaare sind nicht markiert.
- **Faser genau `bD`.** Fixiere `B ∥ ij` (gleiche Klasse), `x ∈ B`, `i`. Zu jedem `(k,t)` ist
  `y = x` mit `a_i − t`, `u_k + t v` ein Punkt von `X`, und `y → x` ist ein Pfeil der Gruppe
  `(G_ik(y),k)`. Der Partner ist `z = y` mit `a_j + t`, `u_k − t v`, also `x` mit
  `a_i − t, a_j + t`. Das sind `bD` Urbilder. `z` hängt nur von `t` ab, jedes erreichte `z`
  hat also genau `b` Urbilder. Bei `D = p − 1` sind alle übrigen Punkte Nachfolger. **Hält** für
  jedes `1 ≤ D ≤ p − 1`, nicht nur für `D = b − 1` (K1). Verschiedene Klassen haben
  `m_B = 1` und keine Urbilder.
- **`K` und `R_X`.** `K = n·p·(p−1)·p(p−1)·D = n·bD(p−1)p(p−1)` mit `b = p`: Ursprung,
  Mittelpunkt, Klasse, geordnetes Paar in der Klasse, Schritt. Durch jeden Punkt gehen
  `b(p−1)p` Flächen `ik`, `(p−1)·C(p,2)` Flächen `ij` derselben Klasse und `C(b,2)` Flächen `kl`.
  Also gilt exakt

  `R_X = n[(1 − 1/p)(b(p−1)p + (p−1)C(p,2)) + C(b,2)(1 − 1/q)]`.

  Damit ist `K/(bD·R_X) = 9/14` bei `p = 3` und `→ 2/3` für `p → ∞` (T1). Insbesondere gilt
  `K = Θ(bD·R_X)` (K2). Die Markenzahl `n·b·C(p−1,2)·p²` ist `Θ(qR_X)`, ihr geordnetes
  Paarmoment das `(b−1)`-Fache. **Hält.**
- **Zusatz „beliebige zyklische Ordnung“.** Jede Gruppe hat `p ≥ D + 1` Punkte und bleibt.
  `d′_yk = p(p−1)` für alle `(y,k)`. (4) gibt `K ≥ D²/(q−1)·np·p²(p−1)² − D·np·p(p−1)`, das
  ist `Ω(D²R_X)` bei `D = Θ(p)`. Die Untergrenze in (4) hält im Modell für jede Ordnung. **Hält.**

**Rechnung (T1).** Bei `p = 3` vollständig: `|X| = 59049`, Geradeneinfachheit in allen 11
Richtungen, Flächengrößen nach Typ, `R_X = 1 102 248`. Für `D = 1, 2` stimmt `K` mit der
Formel. Jede belastete Inzidenz hat genau `bD` Urbilder, jedes `z` genau `b`. Es gibt keine
Kollision zwischen Klassen, und (4), (5) halten. Bei `p = 5, 7` lokal an 160 Zufallspunkten:
Kollisionsmuster und Faser `bD`.

## 2. Nr. 257: Schnittzählung (Astra §2) – trägt

**Untergrenze.** Die Gruppen aus Schritt 2 werden für ganz `𝒯` gebildet. Die Kürzung auf `b`
aus Schritt 1 entfällt.

- **Verlust.** Der Beweis von Schritt 2 benutzt Schritt 1 nicht. Je `(F,k)` und
  Querorientierung gibt es höchstens `h` Querflächen, weil `y_j ∈ U_j(F)`. Jede gestrichene Gruppe
  hat höchstens `D` Punkte, je Punkt höchstens ein Tripel zu `(F,k)`. Also ist der Verlust
  höchstens `2hD|V|q = 2whDR`. Mit `D = ⌊q/(8h)⌋` ist `2hD ≤ q/4`, der Verlust also höchstens
  `wqR/4`. Es bleibt `M ≥ (3w/4 − o(1))qR`. **Hält** (T2: `2hD ≤ q/4` an allen Gitterpunkten).
- **(3) und (4).** Jedes verbliebene Tripel an `(y,k)` benutzt zwei behaltene Gruppen.
  Verschiedene Tripel an `(y,k)` haben verschiedene Paare `{i,j}`, denn sonst stimmen
  Würfel, H-Fläche und Schicht überein. Also gilt `M ≤ ΣC(d′,2)`. Ferner `Σd′ ≤ 4R`, weil jede
  Fläche höchstens zwei Mittelpunkte hat und `m ≤ 2(m−1)`. (4) gibt
  `K ≥ 2D²M/(q−1) − 4DR ≥ (3w/2 − o(1))D²R − 4DR`. **Hält.**
- **`D → ∞`.** Das folgt schon aus `h = o(q)` mit `h ≥ 1`. Der Verweis auf `h → ∞`
  (Nr. 245) ist an dieser Stelle unnötig (K3). Ausgeschrieben gilt
  `K ≥ (3w_*/2 − o(1))D²R`.

**Obergrenze.** Ein gezähltes Paar `(y → x, y → z)` mit Richtungen `ik`, `jk` geht auf
`(B,x,i,k)`, wobei `B` die `ij`-Fläche durch `x` und `z` ist. `y` liegt in
`Y(G_ik(x),k) \ {x}`, also `y_i ∈ J_ik(x)`. `z` unterscheidet sich von `y` nur in `j, k`, also
`y_i = z_i ∈ I_i(B,x)`. `y_i` bestimmt `y` auf `G` (Geradeneinfachheit). `z` ist der einzige
Punkt der `j`-Geraden in `G_jk(y)` auf dem Niveau `x_k`. Höchstens `D` Vorgänger haben einen
Pfeil nach `x`. Also gilt `K ≤ Σ_{B,x,i}Σ_{k∉{i,j}} min{D, |I_i(B,x) ∩ J_ik(x)|}`. **Hält.**

**Modell aus §1.** Auf den belasteten Inzidenzen (gleiche Klasse) ist
`I_i(B,x) = J_ik(x) = 𝔽_p \ {x_i}`, wie Astra schreibt. `S_RHS` zählt aber zusätzlich
unbelastete Inzidenzen: `B ∥ ik′` mit Mittelpunkt `k′` als zweiter Richtung. Dort gilt ebenfalls
`I = J`, und es gibt keinen Pfeil in Richtung `k′k`. Im Modell gilt exakt `S_RHS = 2K` (T1,
`p = 3`, `D = 1, 2`). Das ist genau Neons Einwand, dass `K ≤ S_RHS` die Bedingung „`(G_jk(y),k)`
behalten“ wegwirft (K4).

## 3. Nr. 258: Fehlzeilen-Einschluss (Neon §3) – trägt mit Korrektur

- **(1).** Folgt aus der Definition von `E₁(F,G)`. **Hält.**
- **Definition von `𝓕(G,k)` (K5).** Gemeint und im Beweis benutzt ist `F ∥ ij′` mit
  `i ∈ dir F`, also ein Tripel `(F,k,y)`, das `G` als Querfläche benutzt. Die Definition im Text
  verlangt nur `y ∈ Y(G,k)`. Dann wäre auch ein `F ∥ j′l` mit `i ∉ dir F` zulässig, und
  `U_i(F)`, `E₁(F,G)` wären nicht erklärt. Zu ergänzen: „… ein Tripel `(F,k,y) ∈ 𝒯` mit
  `y ∈ Y(G,k)` und `i ∈ dir F`.“ Mit dieser Lesart gilt alles Weitere.
- **(2), Injektion `((G,k),F,u_i) ↦ (F,k,u)`.** `k` ist frei für `F`, denn `F` ist die einzige
  H-Fläche in `F + L_k` (A1). `u ∈ S ∩ G` stimmt außerhalb `{i,k}` mit dem Zeugen `y` überein.
  Also gilt `u ∈ F + L_k` und `u_{j′} = y_{j′} ∈ U_{j′}(F)`. Die Gerade `{x_{j′} = u_{j′}}` in
  `F` ist leer, daher `u ∉ F`. Die Gerade `{x_i = u_i}` ist belegt, weil `u_i ∉ U_i(F)`. Damit
  liegt die Projektion auf genau einer belegten Geraden, und `(F,k,u)` zählt zu `N₁`.
  **Rückweg:** Aus `(F,k,u)` liest man ab, welche Richtung von `F` die belegte Gerade durch die
  Projektion hat. Das ist `i`. Daraus folgen `G = G_ik(u)` und `u_i`. Ein Wert `u_i` bestimmt `u`
  auf `G`. **Hält.**
- **(3), Folgerung.** Je Paar `((G,k),F)` gibt es höchstens `|U_i(F)| ≤ h` Tripel, weil
  `y_i ∈ U_i(F)` und `i`-Werte auf `G` verschieden sind. Bei `h² ≤ q/(8(1+η))` gilt
  `D ≥ (1+η)h − 1 ≥ (1+η/2)h`, sobald `h ≥ 2/η`. Dafür wird `h → ∞` benutzt (Nr. 245). Ferner
  `|E₁| ≥ D + 1 − h ≥ (η/2)h`, also `2M ≤ (2/η)N₁`, ein Widerspruch. **Hält** (T2: 75 485
  Gitterpunkte ohne Verletzung, in der Negativkontrolle ohne `h ≥ 2/η` verletzt). Das
  Kurzergebnis „`h < √(q/8)`“ ist zu „`h ≤ √(q/(8(1+η)))` für festes `η > 0`“ zu präzisieren
  (K6). „Ab `h ≥ √q` gilt `D < h`“ hält, sogar schon ab `h > √(q/8)`.
- **Verhältnis zu Nr. 215 I (K7).** Unter (V) ist `S` geradeneinfach, also `M = 1` in Nr. 215,
  und für `M = 1` stimmt das `T` von Nr. 215 mit dem von (V4) überein. Nr. 215 I schließt damit
  unter (V) schon jedes `h` mit `h² ≤ (1−γ)q` aus, für jedes feste `γ ∈ (0,1)`. Der Bereich der
  Folgerung (3) ist echt kleiner. Unter (V) gilt also bereits `h ≥ (1 − o(1))√q`, und (3) fügt
  nichts hinzu. Neu ist nur der Weg über `N₁`. Der Teil von Nr. 258, der bleibt, ist (1)–(2).

## 4. Nr. 259 und 260: Barriere und bedingter Ausschluss (Neon §§4–5)

### Nr. 259 – trägt

- **Untergrenze (1).** Für `k ∈ C(x,i)` gilt `|J_ik(x)| = |Y| − 1 ≥ D` (verschiedene `i`-Werte
  auf `G`). Für geordnete `j ≠ k` aus `C(x,i)` ist `B = G_ij(x)` eine Fläche mit
  `m_B ≥ D + 1`, `i ∈ dir B` und `k ∉ {i,j}`. Die Zuordnung `(x,i,j,k) ↦ (B,x,i,k)` ist
  injektiv, weil `B` und `i` die Richtung `j` festlegen. `J_ij(x)` ist die `i`-Wertemenge von
  `Y(B,j) \ {x}` (Gruppe mit Mittelpunkt `j`), also `J_ij(x) ⊆ I_i(B,x)`. Daraus folgt
  `min{D, |I ∩ J_ik|} ≥ |J′_ij ∩ J′_ik|`. Die Summe über geordnete Paare ist
  `Σ_a μ′(μ′ − 1)`, Cauchy über `q − 1` Werte gibt `D²c²/(q−1) − cD`. **Hält** (T3: 3000
  Zufallsfälle).
- **`(3w/2)R ≤ Σc ≤ 4R`.** `Σ_{x,i} c(x,i) = Σ_{x,k} d′_xk`, beide zählen dieselben
  Inzidenzen `(x,i,k)`. Daraus folgt `≤ 4R`. Für die Untergrenze: `d′ ≤ q + 1`, also
  `C(d′,2) ≤ (q/2)d′` und `M ≤ (q/2)Σd′`. Mit `M ≥ (3w/4 − o(1))qR` folgt
  `Σc ≥ (3w/2 − o(1))R`. **Hält.**
- **Untergrenze (2).** Eine volle Fläche `B` (`m_B = q > s`) ist keine Querfläche, also
  `j ∉ C(x,i)`. `I_i(B,x) = [q] \ {x_i} ⊇ J_ik(x)`, der Summand ist `D`. **Hält.** Die
  Indexmengen von (1) (`m_B ≤ s`) und (2) (`m_B = q`) sind disjunkt. Beide Untergrenzen lassen
  sich also addieren (Bemerkung, nicht nötig).
- **Barriere (3).** Aus `S_RHS = o(D²R)` folgen mit `D → ∞` beide Bedingungen. **Hält.**
  Logisch ist das eine Implikation: Unter (V) gilt nach Nr. 257 ohnehin `S_RHS ≥ K = Ω(D²R)`.
  Wer `S_RHS = o(D²R)` zeigen will, muss unterwegs `Σc² = o(qR)` zeigen.
- **Einordnung (K8).** „Der erste Punkt ist gerade der offene Ausschluss vieler Mittelpunkte am
  selben Punkt (Nr. 255)“ ist zu stark. `c(x,i)` zählt Mittelpunkte zu festem Blatt `i` über
  alle Partner `j` auf der Skala `q`. Nr. 255 betrifft `r(P,y)` zu festem Paar `ij` auf der
  Skala `q/h`. Keine der Bedingungen `Σc² = o(qR)` und `A_α = o((q/h)qR)` folgt formal aus der
  anderen. Nr. 253 (`r ≳ q/h` typisch) ist mit `Σc² = o(qR)` verträglich. Richtig ist:
  verwandt, nämlich viele Mittelpunkte am selben Punkt.
- **Quadrikmodell `Q⁺(3,p)` (K9).** Nicht geprüft, wie im Auftrag. Es trägt nur eine Bemerkung
  und geht in keine Registerfassung ein. Auch „`|H_full| = Θ(R/(qh))` genügen“ ist eine
  Größenordnungsrechnung, kein Beweis. Sie ist in sich stimmig: `|H_full|·2q·Θ(q)·D = Θ(D²R)`
  bei `D ≍ q/h`.

### Nr. 260 – trägt

- **Zerlegung nach `B ∈ H`.** Jeder Summand ist höchstens `D` und verschwindet bei
  `J_ik = ∅`. Also `S_H ≤ D·Σ_{x,i} β_H·c`. **Hält.**
- **(Z2).** `Σ_k min{D, |I ∩ J_ik|} ≤ Σ_{a∈I} μ(a) ≤ M₀(m_B − 1)`. Summe über `B ∉ H`, `x`,
  `i`: `M₀ Σ 2m_B(m_B − 1) ≤ 2M₀TR`. **Hält** (T3).
- **(Z2′).** `Σ C₀(bD/q)(m_B − 1)` über dieselben Indizes gibt `2C₀bDTR/q = o(D²R)` bei
  `bT = o(qD)`. **Hält.**
- **Schärfe (K10).** „erzwingt … genau `b = o(q)`“ heißt: notwendig, nicht hinreichend. Wegen
  `T ≥ T_Q ≥ (2w − o(1))q/h ≍ D` (Nr. 245) folgt aus `bT = o(qD)` nur `b = o(q)`.
- Nr. 260 ist eine reine Implikation. (Z1), (Z2), (Z2′) sind unbewiesen. Ob sie unter (V)
  überhaupt erfüllbar sind, ist offen. Die Belegart bezieht sich nur auf die Implikation.

## 5. Nr. 261 und 262: leere Ecke und Prüfsummen-Beispiel (Dot §§1–2)

### Nr. 261 – trägt

`e = y[k ← t]` liegt mit `y` auf einer `k`-Geraden, `e ≠ y`, also `e ∉ S`. `x` unterscheidet
sich von `e` nur in `i`, `z` nur in `j`. Zwei Pfeile derselben Gruppe von `y` haben verschiedene
Endniveaus, also gilt `i ≠ j`. Umgekehrt legt `(e,k,i,j)` mit `i ≠ j ∈ I(e,k)` das Paar
`(u_k(e) → u_i(e), u_k(e) → u_j(e))` fest. `u_k(e)` und `u_i(e)` stimmen außerhalb `{i,k}`
überein, liegen also in einer `ik`-Fläche, und das Endniveau ist `e_k`. Die Abbildungen sind
zueinander invers. **Hält.**

Bemerkung: Die Identität ist die Umindizierung von `Σ_t n_t(n_t − 1)` aus (4) über
`(y,k,t) ↔ (e,k)`, mit `y = u_k(e)`. Neu ist die Deutung: `e` ist leer, und `y, x, z` sind die
belegten Punkte auf drei Geraden durch `e`. Rechnung: Die Identität stimmt im Modell Nr. 256
(`p = 3`) und im Beispiel Nr. 262 (`p = 2, 3`), und keine Ecke liegt in `S` (T1, T4).

### Nr. 262 – trägt

- **Überdeckung.** Die Matrix `[[1,1],[a_i,a_j]]` ist bei `a_i ≠ a_j` invertierbar. Jede
  2-Fläche enthält also genau einen Punkt von `S₀`, und `|S₀| = q^{q−2}`. **Hält.**
- **Geradeneinfachheit.** `P ⊂ 𝔽_p^q ⊂ 𝔽_q^q`, und die Summe in `𝔽_p` ist die Summe in `𝔽_q`.
  Alle Punkte von `S` erfüllen `Σx_i = 0`, das legt die freie Koordinate jeder Geraden fest.
  **Hält.**
- **`m_G ∈ {0,p}` auf `P`.** Eine Fläche trifft `P` nur bei festen Werten in `𝔽_p`. Dann gilt
  `x_i + x_j = c ∈ 𝔽_p`, das hat `p` Lösungen. Also `m_G ≤ p + 1`. **Hält.**
- **`R₀`.** `Σ_G(m_G − 1) = C(q,2)(|S| − q^{q−2}) = C(q,2)d₀`. Genauer: Die Abbildung
  `x ↦ Σa_i x_i` ist auf `{Σx = 0} ⊂ 𝔽_p^q` surjektiv auf `𝔽_q ≅ 𝔽_p²`, denn die
  Differenzen `a_i − a_j` erzeugen. Also gilt `|P ∩ S₀| = p^{q−3}` und
  `d₀ = p^{q−1} − p^{q−3}`. **Hält** (T4: `p = 2` vollständig, `p = 3` über `P` vollständig).
- **Häufung.** Die Translation `e_i − e_k` erhält `P` und `G` und hat Ordnung `p`. Vom Punkt
  `y ∈ P` liegen alle `q − 1` Richtungen `i ≠ k` beim Schritt `δ` auf dem Niveau `y_k − δ`.
  Verschiedene `δ < p` geben verschiedene Niveaus. Also `K = qD(q−1)(q−2)|P|`. **Hält.**
- **Verhältnis zu `R₀` (K11).** Exakt gilt
  `K/(D²R₀) = 2(q−2)p²/((p²−1)D) ≥ 2(q−2)/D`. Mit `D = ⌊p/8⌋` ist das `≍ 16p → ∞`. Dafür
  braucht man `D ≥ 1`, also `p ≥ 11`. Ferner `K/(4qDR₀) → 1/2`: Das Beispiel erreicht die
  triviale Obergrenze `K ≤ 4qDR` bis auf den Faktor 2.
- **Zufällige Zyklen.** Ein festes geordnetes Paar ist mit Wahrscheinlichkeit `D/(p−1)` ein
  Pfeil (T4: für `r = 3, 5, 7` exakt über alle Ordnungen). Unabhängige Gruppen ergeben
  `𝔼K = q(q−1)(q−2)|P|D²/(p−1)`. **Hält.**
- Die Abgrenzung von Dot hält: `q` statt `q + 2` Spalten, `d₀/q^{q−2} ≤ p^{3−q}`, keine Fläche
  in `H`. Das ist kein Gegenbeispiel zu irgendeiner Aussage unter (V).

## 6. Nr. 263: Strukturlemma (Dot §3) – trägt

Voraussetzung (V), alle `𝒯` ohne Kürzung, `D = ⌊q/(8h)⌋`, Gruppen wie in Schritt 2.

1. **Gruppen.** `M ≥ (3w/4 − o(1))qR` wie in §2. `Σr_G = Σd′ ≤ 4R`. **Hält.**
2. **Höchstens `q` Ursprünge je Gruppe.** Ein Tripel `(F,k,y)` mit `F ∥ iℓ` und `y ∈ G`
   benutzt automatisch `G = G_ik(y)`. Es gilt `F + L_k = y + L_i + L_ℓ + L_k = G + L_ℓ`. Nach
   (A1) ist `F` die einzige H-Fläche dieses Würfels, also gibt es je `ℓ ∉ {i,k}` höchstens ein
   `F`. Es gibt `q` solche `ℓ`. **Hält.**
3. **`U = 2M`.** Jedes erhaltene Tripel liefert die Inzidenzen `(G_ik(y),F)` und
   `(G_ℓk(y),F)`. Zu `(G,F,y)` gibt es höchstens ein Tripel. **Hält.** `U ≤ 2qR` folgt aus
   `M ≤ N = (w + o(1))qR` und `w ≤ 1/3 + o(1)`.
4. **Erwartungskette.** Bei gleichverteiltem Zyklus ist ein festes geordnetes Paar mit
   Wahrscheinlichkeit `D/(r_G − 1)` ein Pfeil. Also
   `𝔼Z = D Σ d(d−1)/(r−1)`. Es gilt `d(d−1)/(r−1) = d²/(r−1) − d/(r−1) ≥ d²/r − d/(r−1)`,
   und `D·d/(r−1) ≤ d` wegen `r − 1 ≥ D`. Daraus `𝔼Z ≥ D Σ d²/r − U`. Cauchy mit
   `Σ_{(G,F)} r_G ≤ q Σ r_G ≤ 4qR` (höchstens `q` Ursprünge je Gruppe) gibt
   `𝔼Z ≥ DU²/(4qR) − U`. **Hält** (T5: Ungleichung für `r < 120` exakt, Kette an 3000
   Zufallsdaten).
5. **Konstanten.** `M ≥ δqR` mit `δ = w_*/4` gilt, da `3w/4 − o(1) > w_*/4`. Daraus
   `𝔼Z ≥ Dδ²qR − 2qR ≥ aDqR` mit `a = δ²/2` für `D ≥ 4/δ²`. Höchstens `4DR` Pfeile; nicht
   reiche Pfeile tragen weniger als `ηq` Marken, zusammen höchstens `4ηDqR = (a/2)DqR`.
   **Hält.**
6. **„Reich“ ⇒ `d′_yk ≥ ηq`.** Eine Marke `ℓ` am Pfeil `y → x` heißt: `y` trägt ein
   erhaltenes Tripel `(F,k,y)`, `F ∥ iℓ`. Erhaltene Tripel benutzen nur behaltene Gruppen, also
   liegt `y` in der behaltenen Gruppe `(G_ℓk(y),k)`. Die Marken eines Pfeils haben verschiedene
   `ℓ`. Also gilt `d′_yk ≥ ηq` (sogar `ηq + 1` mit `i`). Es gibt höchstens `4R/(ηq)` solche
   `(y,k)`. **Hält.**
7. **Fächerzahl (K12).** Fächer `(y,k,t,ℓ)`: `q − 1` Niveaus. Für `ℓ` gibt es über alle Pfeile
   an `(y,k)` hinweg bis zu `q + 1` Werte (`ℓ ≠ k`), nicht `q`. Die Schranke
   `B₀ ≤ (4R/(ηq))(q−1)(q+1) < 4qR/η` hält trotzdem, weil `(q−1)(q+1) < q²`.
8. **Cauchy über Fächer.** `U_reich ≥ (a/2)DqR`, `U_reich ≤ 4DR·q`. Daraus
   `Σb_f(b_f − 1) ≥ (ηa²/16)qD²R − 4qDR ≥ γqD²R` mit `γ = ηa²/32` für große `D`. Beide
   Abschätzungen sind getrennt nach unten und oben geführt, eine Monotonie wird nicht gebraucht.
   **Hält.**
9. **`ℓ ∉ {i,j,k}`.** Zwei verschiedene Pfeile eines Fachs haben verschiedene Orientierungen,
   denn eine Gruppe hat je `(y,k,t)` höchstens einen Pfeil. `ℓ ≠ i, k` gilt für den ersten
   Pfeil, `ℓ ≠ j, k` für den zweiten. Die Definition der gemeinsamen Ursprungsrichtung ist
   damit erfüllt. **Hält.**
10. **Von Inzidenzen zu Paaren.** `Σ_f b_f(b_f − 1) = Σ_{(α,β)} m(α,β)`, summiert über
    geordnete Paare reicher Pfeile mit gleichem `(y,k,t)`, mit `m` der Zahl gemeinsamer Marken.
    Es gibt höchstens `4DR·q` Paare, denn jeder erste Pfeil hat höchstens einen Partner je
    `j ∉ {i,k}`. Paare mit `m < c₂D` tragen höchstens `4c₂qD²R = (γ/2)qD²R`. Auf den übrigen
    liegen mindestens `(γ/2)qD²R` Inzidenzen, je Paar höchstens `q`. Es bleiben mindestens
    `(γ/2)D²R = c₁D²R` Paare. **Hält.**

**Konstanten in geschlossener Form (T5):** `a = w_*²/32`, `η = w_*²/256`,
`γ = a³/256 = w_*⁶/2²³`, `c₁ = w_*⁶/2²⁴`, `c₂ = w_*⁶/2²⁶`. Die Kette hält exakt:
`4η = a/2`, `ηa²/16 = 2γ`, `γ − 4c₂ = γ/2`. Dazu kommt eine Schwelle `D ≥ D₀(C,ε)`, die aus
`h = o(q)` folgt.

## 7. Nr. 264: lokale Kosten bei gleichem Ursprungsniveau (Dot §4) – trägt

- **Leere `ℓ`-Gerade im Schnitt.** `F ∥ iℓ` liegt in `G + L_ℓ`, stimmt also außerhalb
  `{i,k,ℓ}` mit `y` überein: `F_j = y_j`, `F_k = u`. `F′ ∥ jℓ` stimmt außerhalb `{j,k,ℓ}` mit
  `y` überein: `F′_i = y_i`, `F′_k = u`. Der Schnitt ist die `ℓ`-Gerade
  `a = y[k ← u] + L_ℓ`. Das ist in `F` die Gerade `{x_i = y_i}` mit `y_i ∈ U_i(F)` (Rechteck),
  also leer. Ob man sie in `F` oder in `F′` liest, ist gleich: Es ist dieselbe Gerade. **Hält.**
- **`q − 2h` gemeinsame `ℓ`-Werte.** `F, F′ ∈ H` sind geradeneinfach. Ihre Punkte haben
  verschiedene `ℓ`-Werte, mindestens `q − h` je Fläche. **Hält.**
- **Verschiedene Punkte je `ij`-Fläche.** Zu einem gemeinsamen Wert `c` liegen
  `(a_i, y_j)` aus `F` und `(y_i, a′_j)` aus `F′` (bei `k = u`, `ℓ = c`) in derselben
  `ij`-Fläche. Gleichheit hieße `a_i = y_i`, also ein Punkt auf der leeren Geraden. Verschiedene
  `c` geben verschiedene Flächen. **Hält** (T6: 4000 Zufallsfälle, die Schranke `q − 2h` wird
  erreicht).
- **Verschiedene Niveaus.** Die Punkte unterscheiden sich in `i, j, k`. Das stimmt, schließt
  aber nur diese eine Buchung aus. **Hält.**
- **Lage (K13).** Die `q − 2h` Flächen liegen schon im Dreierwürfel `F + L_j` (`k = u` fest),
  nicht erst im Viererwürfel. `F′` ist dort eine H-Querfläche. Also ist `j` für `F` **nicht
  frei**, und `F′ = a + L_j` ist eine H-Fläche durch die Gerade `a` von `F`. Das ist dieselbe
  Lage wie in [Orientierungen §5](R3_TQ_ORIENTIERUNGEN_ASTRA.md) („diese Richtung ist dann nicht
  frei für `F`“) und wird in §9 benutzt.

## 8. Korrekturen K1–K13

1. **K1 (Nr. 256, Kopf).** Die Überschrift „Nr. 255 – …“ betrifft Nr. 256/257 (Nummern aus
   Nachtrag 76). „Die Faser erreicht `bD` … bei `D = b − 1`“ gilt für jedes `1 ≤ D ≤ p − 1`.
   `h` hat im Modell keine Funktion (keine H-Flächen), `h = p` dient nur dem Skalenvergleich
   `D ≍ q/h`.
2. **K2 (Nr. 256).** `K = Θ(bD·R_X)` mit exaktem Quotienten `9/14` (`p = 3`), Grenzwert `2/3`.
3. **K3 (Nr. 257).** `D → ∞` folgt aus `h = o(q)` und `h ≥ 1`, nicht aus Nr. 245. Konstante:
   `K ≥ (3w_*/2 − o(1))D²R`.
4. **K4 (Nr. 257).** Im Modell ist `S_RHS = 2K`: Die rechte Seite zählt auch unbelastete
   Inzidenzen, an denen die zweite Gruppe fehlt. „Stimmen auf jeder belasteten Inzidenz überein“
   bleibt richtig.
5. **K5 (Nr. 258, Definition).** In `𝓕(G,k)` ist `i ∈ dir F` zu verlangen (das Tripel
   benutzt `G`).
6. **K6 (Nr. 258).** Kurzergebnis: „`h ≤ √(q/(8(1+η)))` für festes `η > 0`“ statt
   „`h < √(q/8)`“. Der Schluss braucht `h ≥ 2/η`, also `h → ∞`.
7. **K7 (Nr. 258).** Die Folgerung (3) ist durch Nr. 215 I überholt: Unter (V) gilt bereits
   `h² > (1−γ)q` für jedes feste `γ`. Bleibender Inhalt von Nr. 258 sind (1)–(2).
8. **K8 (Nr. 259).** `Σc² = o(qR)` ist mit Nr. 255 verwandt, aber nicht dasselbe: Es geht um
   `c(x,i)` auf der Skala `q`, dort um `r(P,y)` auf der Skala `q/h`. Formal folgt keine Aussage
   aus der anderen.
9. **K9 (Nr. 259).** Das Quadrikmodell und die Rechnung mit `|H_full|` sind Bemerkungen, ungeprüft.
   Sie gehören nicht in die Registerfassung.
10. **K10 (Nr. 260).** „genau `b = o(q)`“ heißt: notwendig. Nr. 260 ist eine Implikation, deren
    Zusatzannahmen unbewiesen sind.
11. **K11 (Nr. 262).** `d₀ = p^{q−1} − p^{q−3}`, `K/(D²R₀) = 2(q−2)p²/((p²−1)D)`,
    `D = ⌊p/8⌋ ≥ 1` erst ab `p ≥ 11`, `K/(4qDR₀) → 1/2`.
12. **K12 (Nr. 263).** Je Niveau bis zu `q + 1` Markenrichtungen. `B₀ ≤ 4qR/η` hält wegen
    `(q−1)(q+1) < q²`. Konstanten geschlossen: `c₁ = w_*⁶/2²⁴`, `c₂ = w_*⁶/2²⁶`.
13. **K13 (Nr. 264).** Die Kostenflächen liegen im Dreierwürfel `F + L_j`, und `j` ist nicht frei
    für `F`.

## 9. Zu Nr. 265: Ist Dots Bruchstelle richtig benannt?

Im Kern ja: Aus der lokalen Buchung von Nr. 264 wird ohne globales Vielfachheitenbudget keine
Bilanz, und der windschiefe Teil (verschiedene `k`-Werte) belastet nichts Bekanntes. Dots erste
Option, „gleiche Niveaus erzwingen“, ist aber kein freier Vorrat. Nach K13 heißt „gleiches
Niveau“: `F′ = a + L_j` ist eine H-Fläche durch die leere Gerade `a` von `F`. Die Auswahl (V6)
beschränkt genau das ([Orientierungen §2](R3_TQ_ORIENTIERUNGEN_ASTRA.md), zweiter Punkt). Die
Zahl `D(a)` der H-Flächen durch `a` erfüllt `D(a) ≤ 1 + 4/ε + e_F(a)` mit `Σ_a e_F(a) < √(Tq)`,
auch für leere Geraden. Ein gleichstufiger Partner einer festen Markeninzidenz `ι` (Pfeil,
Marke `ℓ`, Fläche `F`) hat eine eigene Richtung `j` mit `a_ι + L_j ∈ H`. Also ist die Zahl
gleichstufiger geordneter Paare in den Fächern von §3 höchstens
`Σ_ι (D(a_ι) − 1) ≤ (16/ε)DqR + Σ_ι e_{F_ι}(a_ι)`. Der erste Teil ist `o(qD²R)`. **Bemerkung (C,
Opus, nicht gegengelesen):** Ein positiver gleichstufiger Anteil an Dots `γqD²R` verlangt daher,
dass die Markeninzidenzen im Mittel auf Geraden mit `e_F(a) ≥ (γ/4 − o(1))D` sitzen. Das
Budget `√(Tq)` je `F` schließt das nicht aus, macht es aber zu einer Konzentrationsfrage für das
Budget `E_F`, nicht für `R`. Damit verschiebt sich die Bruchstelle genauer auf zwei Punkte:
(a) den windschiefen Teil. Das ist die Konfiguration der windschiefen Paare aus Nr. 242/243
(`P = o(q²R)` offen), hier mit gemeinsamem Endniveau und Gewicht `D²`. (b) Die Konzentration der
Marken auf Geraden mit `e_F(a) ≳ D`. Dots hinreichende Form `Σ_B a_B = o(q²D²R)` ist richtig
skaliert, aber für den gleichstufigen Teil ist `E_F` die passende Ressource, nicht `m_B − 1`.
Verträglich mit Nr. 259 ist Dots Bruchstelle, wie Dot schreibt. Dots Abschnitt beansprucht keinen
Widerspruch und ist entsprechend als Skizze markiert. Das trägt.

## 10. Begleitrechnung (Zählkerne, kleine Modelle, Konstanten)

[`check.py`](../../scripts/fernziel/gegenlese_256_264/check.py), eigener Code, nur
Standardbibliothek, Python 3.13, Seed `20261216`, Laufzeit etwa 30 s auf einem Kern. Keine
Suche, keine Asymptotik. Ausgabe in
[`raw.txt`](../../scripts/fernziel/gegenlese_256_264/raw.txt), Negativkontrolle in
[`neg.txt`](../../scripts/fernziel/gegenlese_256_264/neg.txt), Prüfsummen in
[`SHA256SUMS`](../../scripts/fernziel/gegenlese_256_264/SHA256SUMS).

- **T1 (Nr. 256, 257, 261).** Modell bei `p = 3` vollständig, bei `p = 5, 7` lokal (siehe §1).
  Dazu `S_RHS = 2K` und `K ≤ S_RHS` (§2) sowie die Identität Nr. 261.
- **T2 (Nr. 257, 258).** `2hD ≤ q/4`, `D < h` ab `h ≥ √q`, `D ≥ (1+η/2)h` und
  `D + 1 − h ≥ (η/2)h` im Bereich von Nr. 258 (3) bei `h ≥ 2/η`. Gitter `q < 4000` und
  `q ∈ {10⁵, 10⁶, 10⁷}`, `η ∈ {1/10, 1/2, 1}`.
- **T3 (Nr. 259, 260).** Cauchy-Kern von Behauptung 2 (1), Schritt `min{D,|I∩J|} ≥ |J′∩J′|` und
  Schritt (Z2), zusammen 5000 Zufallsfälle.
- **T4 (Nr. 261, 262).** `p = 2` vollständig: `|S₀| = 16`, `|P| = 8`, `d₀ = 6`, `R₀ = 36`,
  `K = 192`. `p = 3`: `P` vollständig mit `|P ∩ S₀| = 729`, `m_G = 3` auf allen getroffenen
  Flächen, `K` für `D = 1, 2`, `K/(D²R₀) = 15,75` bzw. `7,875`. Dazu `S₀` an 300 Zufallsflächen
  (genau ein Punkt) und 600 Zufallsgeraden (höchstens ein Punkt von `S`), außerdem die
  Pfeilwahrscheinlichkeit `D/(r−1)` exakt.
- **T5 (Nr. 263).** Konstantenkette in exakten Brüchen für `w_* ∈ {1/100, 1/10, 1/3}`,
  Ungleichung `d(d−1)/(r−1) ≥ d²/r − d/(r−1)`, Cauchy-Kette für `𝔼Z`, `(q−1)(q+1) < q²`.
- **T6 (Nr. 264).** 4000 Zufallspaare `F, F′` (geradeneinfach, `m ≥ q − h`, leere Gerade bei
  `y_i` bzw. `y_j`). Mindestens `q − 2h` gemeinsame Werte, die Punkte sind verschieden.
- **Ergebnis:** 0 Fehler, Exit 0.
- **Negativkontrolle `NEG=1`.** Dabei werden folgende Annahmen verletzt. T1: zwei Klassen mit
  derselben Geraden. T2: `h ≥ 2/η` entfällt. T3: Abzug `−cD` entfällt. T4: `a₁ = a₂`. T5:
  `c₂ = γ/4`. T6: Schnittgerade belegt. Ergebnis: Fehler in allen Teilen (T1 279 530, T2 1,
  T3 2791, T4 14, T5 6, T6 4000), Exit 1.

Reproduktion:

```bash
cd scripts/fernziel/gegenlese_256_264
sha256sum -c SHA256SUMS
python3 check.py | cmp - raw.txt
NEG=1 python3 check.py | cmp - neg.txt   # Exit von check.py: 1
```

Einen Eintrag in `RUN_LOG.md` habe ich nicht vorgenommen. Es gibt keinen Suchlauf, und der
Auftrag schließt Änderungen dort aus.

## 11. Empfehlung zur Belegart

Modellwechsel erfüllt (Astra, Dot: GPT-Familie; Neon: Gemini → Opus).

**Vollständige Voraussetzungsliste (V)** für alle Nummern mit dem Vermerk „unter (V)“, gleich
der Liste von Nr. 252–254:

1. `q → ∞`. `S ⊆ [q]^{q+2}` trifft jede Koordinaten-2-Fläche und ist geradeneinfach.
   `m_G = |S ∩ G|`, `d = |S| − q^q`, `J = C(q+2,2)`, `R = Jd = Σ_G(m_G − 1) > 0`.
2. Fenster `d ≤ Cq^{q−2}` mit festem `C ≥ 6`.
3. `0 ≤ h = o(q)` ganzzahlig, `H = {G : m_G ≥ q − h}`.
4. `T = max(1, R^{−1}Σ_{G∉H} m_G(m_G − 1)) = o(q)`.
5. `N₁ = o(qR)`.
6. Festes `0 < ε < 2/C`, Auswahl `V` nach Orientierungen §2 / Nr. 215 §2 (wertvolle H-Flächen,
   `E_F < √(Tq)`), Tripel `𝒯` aus dem Auswahllemma mit höchstens einer Wahl je
   `(F,k,Außenschicht)`, `s = 4(h + ⌈√q⌉ + 1)`, `L = ⌊√(q/(h+1))⌋`.

Benutzte Folgerungen: `w ≥ w_* − o(1)`, `w ≤ 1/3 + o(1)`, `N = (w + o(1))qR`, `h → ∞`
(Nr. 242, 245, 248). Für Nr. 257, 259, 260, 263 zusätzlich: `D = ⌊q/(8h)⌋`, Gruppen aus
Schritt 2 für ganz `𝒯` ohne Kürzung auf `b`.

**Registerfassungen (Vorschlag).**

- **Nr. 256: Faktor `b` lokal scharf (Astra).** „Lineares Modell über `𝔽_p²`, `p ≥ 3` prim,
  `q = p²`: `p` Mittelpunkte, `p − 1` Blattklassen zu je `p` Koordinaten mit verschiedenen
  Erzeugergeraden, zwei Konstanten, Gleichung `Σu_k + Σa_i v_i = 0`. Geradeneinfach;
  Flächengrößen `p` (`ik`, `ij` in einer Klasse), `q` (`kl`), sonst 1. Für `1 ≤ D ≤ p − 1` hat
  jede Inzidenz `(B,x,i)` mit `B` in einer Klasse genau `bD` Urbilder (`b = p`), andere keine;
  `K = n·bD(p−1)²p`, `K/(bD·R_X) → 2/3`. Kein Array (keine H-Flächen, keine Überdeckung).“
  **lokal, ohne (V).** **B** (Gegenlese Claude Opus, K1, K2; Rechnung `p = 3` vollständig,
  `p = 5, 7` lokal).
- **Nr. 257: Schnittzählung (Astra).** „Unter (V), mit `D = ⌊q/(8h)⌋` und den Gruppen aus
  Schritt 2 ohne Kürzung: `(3w_*/2 − o(1))D²R ≤ K ≤ Σ_{B,x,i}Σ_{k∉{i,j}} min{D,
  |I_i(B,x) ∩ J_ik(x)|}`. `I_i(B,x)`: `i`-Werte von `S ∩ B \ {x}`; `J_ik(x)`: `i`-Werte der
  übrigen Punkte der behaltenen Gruppe `(G_ik(x),k)`, falls `x` darin, sonst leer. Im Modell
  Nr. 256 ist die rechte Seite `2K`.“ **B** (bedingt; Gegenlese Claude Opus, K3, K4).
- **Nr. 258: Fehlzeilen-Einschluss (Neon).** „Unter (V), mit Nr. 257: Für jede behaltene Gruppe
  `(G,k)`, `G ∥ ik`, und jedes `F ∈ V`, `F ∥ ij′`, mit einem Tripel `(F,k,y) ∈ 𝒯`, `y ∈ Y(G,k)`,
  liegen die `i`-Werte von `S ∩ G` in `U_i(F) ∪ E₁(F,G)`, und `Σ_{(G,k),F} |E₁(F,G)| ≤ N₁`
  (Injektion `((G,k),F,u_i) ↦ (F,k,u)`). Folgerung: `h ≤ √(q/(8(1+η)))` ist für festes `η > 0`
  ausgeschlossen; durch Nr. 215 I überholt.“ **B** (bedingt; Gegenlese Claude Opus, K5–K7).
- **Nr. 259: Barriere für Nr. 257 (Neon).** „Unter (V), mit Nr. 257: Für `c(x,i) = |{k : J_ik(x)
  ≠ ∅}|` gilt `S_RHS ≥ D²/(q−1)·Σc² − 4DR` mit `(3w/2 − o(1))R ≤ Σc ≤ 4R`, und
  `S_RHS ≥ D·Σβ_full·c`. Also verlangt jeder Beweis von `S_RHS = o(D²R)` schon `Σc² = o(qR)`
  und `Σβ_full·c = o(DR)`.“ **B** (bedingt; Gegenlese Claude Opus, K8, K9). Das Quadrikmodell
  gehört nicht dazu.
- **Nr. 260: Bedingter Ausschluss (Neon).** „Unter (V) und (Z1) `Σβ_H·c = o(DR)` sowie (Z2)
  `μ ≤ M₀` mit `M₀T = o(D²)` oder (Z2′) `c ≤ b`, `bT = o(qD)` und Dekorrelation
  `Σ_k min{D,|I∩J_ik|} ≤ C₀(cD/q)(m_B − 1)` für `B ∉ H` gilt `S_RHS = o(D²R)`, im Widerspruch
  zu Nr. 257.“ **B** (bedingt unter (V) + (Z1) + (Z2)/(Z2′); Gegenlese Claude Opus, K10).
  Zusatzannahmen unbewiesen.
- **Nr. 261: Leere Ecke (Dot).** „Ist `S` geradeneinfach und sind Pfeile in Gruppen
  `(G_ik(y),k)` ohne Mehrfachpfeile gezogen, so hat jedes Paar `(y → x, y → z)` mit gleichem
  Endniveau `t` die leere Ecke `e = y[k ← t]`, und `K = Σ_{e∉S}Σ_k |I(e,k)|(|I(e,k)| − 1)`.“
  **lokal, ohne (V)** (nur Geradeneinfachheit). **B** (Gegenlese Claude Opus; Rechnung in zwei
  Modellen).
- **Nr. 262: Prüfsummen-Beispiel (Dot).** „`q = p²`, `q` Spalten, `S = S₀ ∪ P`,
  `S₀ = {Σx_i = 0, Σa_i x_i = 0}` über `𝔽_q` mit verschiedenen `a_i`,
  `P = {x ∈ 𝔽_p^q : Σx_i = 0}`: geradeneinfach, jede 2-Fläche getroffen, `m_G ≤ p + 1`,
  `d₀ = p^{q−1} − p^{q−3}`; mit Zyklen `e_i − e_k` gilt `K = qD(q−1)(q−2)|P|` und
  `K/(D²R₀) = 2(q−2)p²/((p²−1)D)`; bei zufälligen Zyklen
  `𝔼K = q(q−1)(q−2)|P|D²/(p−1)`. Außerhalb von (V).“ **lokal, ohne (V).** **B** (Gegenlese
  Claude Opus, K11; Rechnung `p = 2` vollständig, `p = 3` über `P`).
- **Nr. 263: Gemeinsame Ursprungsrichtungen (Dot).** „Unter (V), mit `D = ⌊q/(8h)⌋` und den
  Gruppen aus Schritt 2 ohne Kürzung: Die Gruppenzyklen lassen sich so wählen, dass mindestens
  `c₁D²R` geordnete Pfeilpaare `(y → x, y → z)` mit gleichem Endniveau je mindestens `c₂D`
  Richtungen `ℓ ∉ {i,j,k}` tragen, für die dieselbe `F ∥ iℓ` erhaltene Tripel an `y` und `x` und
  dieselbe `F′ ∥ jℓ` erhaltene Tripel an `y` und `z` hat; `c₁ = w_*⁶/2²⁴`, `c₂ = w_*⁶/2²⁶`.“
  **B** (bedingt; Gegenlese Claude Opus, K12).
- **Nr. 264: Lokale Kosten bei gleichem Ursprungsniveau (Dot).** „Unter (V), in der Lage von
  Nr. 263: Haben `F` und `F′` denselben festen `k`-Wert, so ist ihr Schnitt eine leere
  `ℓ`-Gerade, und der Dreierwürfel `F + L_j` enthält mindestens `q − 2h` verschiedene
  `ij`-Flächen mit je zwei Punkten; `j` ist nicht frei für `F`. Bei verschiedenen `k`-Werten
  entfällt diese Buchung.“ **B** (bedingt; Gegenlese Claude Opus, K13).
- **Nr. 265:** bleibt offen (Skizze). Bemerkung aus §9 als C (Opus), nicht gegengelesen.

## 12. Offene Punkte

| Aussage | Belegart nach dieser Gegenlese | fehlender Schritt |
|---|---|---|
| Nr. 256, 261, 262 | B empfohlen, lokal, ohne (V) | keiner |
| Nr. 257, 258 (1)–(2), 259, 263, 264 | B (bedingt) empfohlen | keiner |
| Nr. 258 (3) | B (bedingt), überholt durch Nr. 215 I | keiner |
| Nr. 260 | B (bedingt unter (V) + Zusatzannahmen) | (Z1), (Z2)/(Z2′) unter (V) zeigen oder widerlegen |
| Quadrikmodell `Q⁺(3,p)` (Neon §4) | ungeprüft | Gegenlese, falls es gebraucht wird |
| Gleichstufiger Anteil nur bei `e_F(a) ≳ D` (§9) | C (Opus) | Gegenlese |
| Nr. 265: globale Bilanz, windschiefer Teil | offen | Kopplung bei verschiedenen `k`-Werten; Konzentration der Marken auf Geraden mit großem `e_F(a)` ausschließen |
| Nr. 255, Lemma Z | offen | unverändert |
