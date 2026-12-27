# Gegenlese: (St\*) über Primkörpern bei kleinem Korang (Astra, Nachtrag 308)

27.12.2026 · Opus (Anthropic) · Branch `claude/optimistic-euler-w6wabv` (Basis `main @ c9e62c0`)

Gegengelesen (andere Modellfamilie, Autor Astra/OpenAI):
[`LEMMA_Z_ST_STERN_KORANG_ASTRA.md`](LEMMA_Z_ST_STERN_KORANG_ASTRA.md) mit
[`scripts/fernziel/lemma_z_st_stern_astra/`](../../scripts/fernziel/lemma_z_st_stern_astra/),
abgenommen als [Nachtrag 308](R3_TQ_ABNAHME_2_CLAUDE.md). Kontext: THEOREMS Nr. 417, 418,
[Bestandsaufnahme §1.1–1.2](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md).

Eigene Prüfskripte: [`scripts/fernziel/gegenlese_st_stern_opus/`](../../scripts/fernziel/gegenlese_st_stern_opus/)
(`ebene_dfs.c`, `ebene.py`, `ebene_lauf.py`, `raum.py`, `kontrollen.py`, `run_all.sh`,
`ausgabe.txt`, `ausgabe_lang.txt`, `SHA256SUMS`). Alle neu geschrieben; Astras `checks.py` habe ich gelesen und
ausgeführt (Ausgabe wie in Astra §7), aber keinen Code übernommen. `RUN_LOG`, `THEOREMS` und
`STATUS` sind auftragsgemäß unverändert.

Belegarten: **H** = von Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet,
**Z** = Literatur zitiert, nicht im Original geprüft.

Schreibweise wie bei Astra: `d = δ′ ≤ D`, `W` die W-Schicht mit `|W| = p + d`, `m` die Zahl der
Sekantennormalen in einem Büschel bzw. `|D_K|` im ebenen Modell, `N = min(m−1, p−2)`.

---

## Teil 1 · Urteil

### Gesamttabelle

| Nr. | Aussage (Astra) | Urteil | Kernbefund |
|---|---|---|---|
| A1 | §1: `τ_W ≥ d`; Kontrollen Satz A, Lemma 6/Satz 6, Satz 1, Lemma 8 | **hält** | H. Siehe 1.1. |
| A2 | §0 Fall 1, §§2, 3, 5: **ebenes Modell**, `τ_W = d` für jedes spannende K, alle `d ≤ D`, `p ≥ p₀(D)` | **hält mit Korrektur** | H, R. Beweis lückenlos. Korrektur: `p₀` ist nicht angegeben und wächst nach dem Beweis wie `2^{O(D)}`; die Aussage ist für kleine p falsch (`p = 5, 7`, `d = 2`, `K = Graph(x^{(p+1)/2})`: reine Schichten mit `τ_W = 4` bzw. `5`). Für `p = 11, 13, 17` bei `d = 2` und `p = 11, 13` bei `d = 3` gilt sie (vollständige Suche über alle realisierbaren Richtungsmengen). Zitate präzisieren (Aubry–Perret statt „Hasse–Weil mit Reserve“). |
| A3 | §2 Behauptung: Zerfall von G auf einem Büschel mit `m ≥ b` | **hält** | H. Zählung `em − e(e−1)` und Kubikausschluss mit großer Reserve; Konstante `10(D+1)²` ist dafür mehr als genug. |
| A4 | §3: keine Kegelschnittfaktoren | **hält mit Präzisierung** | H, R. (2), `A_k`, Cauchy-Matrix, Trennungsschritt nachgerechnet. Präzisierung: Polkoeffizient `ord − ord − 3/2` ist nur bei `\|ord_{Q₁}h₁ − ord_{Q₁}h_i\| ≤ (p−5)/2` sicher ≠ 0 (bei `−(p−3)/2` verschwindet er); die Gradgrenze `O_D(√p)` sichert das. |
| A5 | §4 „Auch global zerfällt G“ (Klebeschritt) | **falsch (Schluss)** | H, R. Gegenbeispiel zum Schluss: Kegelschnittspalten, `G = T² − (u₂² − 4u₁u₃)`, zerfällt auf **allen** p Büscheln und an allen Sekantennormalen, ist aber absolut irreduzibel. Das ist genau `D = 2` mit Astras expliziter Schranke. |
| A6 | §0 Fall 2: **Raummodell** unter der Sekantenbedingung | **unbewiesen** (nicht widerlegt) | Folgt aus A5. Die übrigen Schritte von §4 und §5 Fall 2 halten (H), *falls* G global zerfällt. Für Kegelschnittspalten gilt die Aussage trotzdem, aus Satz 6 (Nr. 418) und einem Paarbudget, für `p > 4d` (H, R). |
| A7 | Sekantenbedingung „`(1/3+ε)p` Spalten mit so vielen Sekanten“ | **hält mit Korrektur** | H. Verlangt sind **beide**: mindestens b gute Spalten **und** je mindestens b Sekanten, also `(1/3+ε)p` Spalten mit je `≥ (1/3+ε)p` Sekanten, und `p ≥ p₀(D, ε)`. Für `D ≥ 3` ist die explizite Formel unterhalb `p ≈ 2,9·10⁵` leer. |
| A8 | §6 Ebenenschranke auf der Normkurve, `δ = 1` | **hält** | H, R. Um 1 verbesserbar (die verworfenen Paare zum Sonderindex geben ein gemeinsames Loch). |
| A9 | §0 Beispiel `(1,t,t³)`: Büschel `(p−1)/2` bis `(p+1)/2`, keine reichen Spalten | **hält mit Korrektur** | H, R. Genauer: `m_k = (p−1)/2` für `t = 0`, sonst `(p+1)/2`. Reich ist keine Spalte schon ab `d ≥ 1`. Die Sekantenbedingung erfüllt `(1,t,t³)` erst ab `p ≈ 45` (`D = 2`) bzw. `p ≈ 9·10⁵` (`D = 3`). |
| A10 | §7 Kontrollen (`run_all.sh`) | **hält** | R. Lief in 0,15 s, Ausgabe wie in §7 angegeben. Prüft keine Schwelle (so auch Astra). |

**Konsequenz für Nachtrag 308.** Belastbar ist der ebene Fall (A2) für `p ≥ p₀(D)`, mit Rechenbeleg
für `d = 2` bei `p = 11, 13, 17` und `d = 3` bei `p = 11, 13`; `p = 17`, `d = 3` ist nicht gerechnet. Der Raumfall (A6)
ist **nicht** bewiesen. Er wäre nur mit einem neuen globalen Zerfallsargument zu retten (Teil 2, Punkt 1). §6 hält, ist aber nur eine Schranke, kein Ausschluss.

### 1. Ebenes Modell (Schwerpunkt 1)

#### 1.1 Grundlagen (A1)

- `τ_W ≥ d`: Eine konfliktfreie Menge trifft jede Nebenklasse einer Sekante höchstens einmal, hat also
  höchstens p Punkte. Gleichheit `τ_W = d` heißt: W enthält eine konfliktfreie p-Menge, also eine
  W-Schicht mit Überschuss 0. (H)
- Satz A für beide Koränge, Lemma 6 und Satz 6, Satz 1, Lemma 8: Astras Kontrollen stimmen mit 282/286
  überein (H). In der Satz-6-Kontrolle gilt `2p + 1 + d − m_k ≤ 3p/2 + 1 < 3(p+1)/2` für `2m_k ≥ p + 2d`,
  und die Schnittgerade hat `p − d > d + 1` Punkte. (H)

#### 1.2 §2 Rédei-Koeffizienten und Newton (H)

- `R(T,u) = (T^p − T)·∏_{c∈C_u}(T − c)` an jeder Sekantennormalen. Der Koeffizient von `T^{p+d−j}`
  stimmt für `j ≤ p − 2` überein (der Term `−T·E` hat Grad `≤ d+1`). Also `G = E` für `d ≤ p − 2`, und
  `[T^{p+d−j}]R = 0` für `d < j ≤ p − 2`.
- Diese Koeffizienten sind binäre Formen vom Grad j. Verschwinden an `m > j` projektiven Punkten heißt
  identisch null. Das gilt als **Polynomidentität** in u, nicht nur an F_p-Punkten.
- Newton: `P_n = Σ_{i<n}(−1)^{i−1} e_i P_{n−i} + (−1)^{n−1} n e_n` enthält `P₀` nicht. Damit gilt (1)
  für `1 ≤ n ≤ N` in jeder Charakteristik, und `n = 0` durch `p + d ≡ d`. Richtig.

#### 1.3 §2 Behauptung, Zerfall (H)

- `F` irreduzibel, normiert in T, Grad `e ≤ d < p` ⇒ `∂_T F ≠ 0`. Die T-Diskriminante ist eine
  nichtverschwindende Form vom Grad `e(e−1)`. Verluste je Faser höchstens deren Ordnung. Also mindestens
  `em − e(e−1)` rationale Punkte. Richtig.
- Geometrisch reduzibel: Die rationalen Punkte liegen im Schnitt konjugierter Komponenten, höchstens
  `e²/4`. Richtig.
- **Zitat präzisieren.** Gemeint ist Aubry–Perret (1996): Für eine absolut irreduzible, auch singuläre,
  projektive ebene Kurve vom Grad e über F_q gilt `|N − (q+1)| ≤ (e−1)(e−2)√q` (Z). Astras Reserve
  `+e(e−1)` ist überflüssig, schadet aber nicht.
- **Konstanten.** Für `e ≥ 3` und `m ≥ b = p/3 + 10(D+1)²√p` ist `em − e(e−1) ≥ p + 30(D+1)²√p − D²`.
  Das liegt weit über `p + 1 + D²√p + D²`. Im ebenen Fall (`m ≥ (p+3)/2`) genügt `p ≥ max(29, 4D²)`
  (R: `kontrollen.py` prüft das für `3 ≤ e ≤ D ≤ 39`).

#### 1.4 §3 Kegelschnitte (H, R)

- Normalform: Wurzeln `ℓ(u) ± √(u₁′u₂′)`, Funktional `L(x^i y^j) = [i=j]/C(2i,i)`. Richtig, denn
  `L((u₁x + u₂y)^{2i}) = (u₁u₂)^i`.
- (2) für `∂_x` und `∂_y`, `A_k = (−1)^{k+1}/(2k−1)` und die Invertierbarkeit der Hankel-Matrix
  `(A_{i+j})` für `4s + 2 < p` (Cauchy mit `x_i = 2i`, `y_j = 2j − 1`): R für `p = 11, 13, 17, 29, 43`.
- Gewichtskomponenten, Reduktion auf `H(Q)`: richtig, der Verlust ist a.
- Trennung mehrerer Quadriken: Die Identität
  `h_iF − (Q_i∂g − ½∂Q_i·g) = h_iBf(∂h₁/h₁ − ∂h_i/h_i − 3/2·∂Q₁/Q₁ + 3/2·∂Q_i/Q_i)` mit
  `g = h_iBf/Q_i` habe ich nachgerechnet. Alle Koeffizienten sind Polynome.
- **Präzisierung (Polkoeffizient).** Er ist `(2(α−β) − 3)/2` mit `α, β` den Q₁-Ordnungen. Bei
  `α − β = −(p−3)/2` verschwindet er modulo p (R). Nötig ist also `|α − β| ≤ (p−5)/2`. Wegen
  `α, β ≤ deg/2 = O_D(√p)` ist das für großes p erfüllt. Ebenso nötig: `∂` mit `∂Q₁ ≠ 0` wählen, und
  `Q_i` sind paarweise teilerfremd, weil verschiedene glatte Kegelschnitte verschiedene duale haben.
- **Abhängigkeit `p₀(D)`.** Je Eliminationsschritt verdoppelt sich der Höchstgrad etwa
  (`g_{k+1} ≤ 2g_k + 2r`, `r ≤ ⌊D/2⌋` Quadriken, Start `g₀ ≈ √(2(p+2D))`). Nach `r − 1` Schritten ist der
  Grad `≤ 2^{r−1}(g₀ + 2r)`, und Annullator samt Testverlust brauchen etwa das Vierfache davon unter N.
  Das gibt `p₀(D) = 2^{O(D)}`, grob `p ≳ 2^{D+6}`. Schon für `D = 2` (ohne Elimination) verlangt der
  Annullator `p` in der Größenordnung 10². Astra schreibt nur „für große p“; inhaltlich richtig, aber
  `p₀` sollte genannt werden.

#### 1.5 §5 Fall 1 (H)

- `m = |D_K| ≥ (p+3)/2`: `K ∪ D_K` blockiert jede Gerade, enthält keine (K spannend, `m ≤ p`), also nach
  Blokhuis (1994, *Combinatorica* 14, 111–114, p prim) mindestens `3(p+1)/2` Punkte (Z). Gleichwertig
  Rédei bzw. Lovász–Schrijver (1981) (Z). Die Voraussetzung „p prim“ ist hier wesentlich.
- (3) bis `t = N ≥ (p+1)/2`, Gewicht 1 je Gerade einer bestimmten Richtung: richtig, denn die
  Überschussgeraden der Richtung d sind genau die `u_d = u_d(z_i)`.
- Kurve vom Grad `≤ 2`: Abschneiden, zweite Kurve vom Grad `j = ⌊n_e/e⌋ + e`
  (`C(j+2,2) − C(j−e+2,2) = e(j + (3−e)/2) > n_e`), Interpolation in Grad `e + j − 2` auf dem
  vollständigen Durchschnitt (klassisch: Cayley–Bacharach bzw. Regularität `e + j − 1`, Z; Astras
  affine Skizze genügt). Ergebnis `|S| > s(t − 2s)`. Für `s = 3` braucht das `p ≥ 4D + 33`; am oberen
  Ende `s ≈ √(2p)` ist es trivial (konkav in s). Richtig.
- Negativer Punkt: m Geraden durch ihn mit je drei Trägerpunkten wären Komponenten. Richtig.
- **Wo der Beweis K benutzt.** Nur über `m ≥ (p+3)/2`. Der Beweis zeigt also `τ_W = d` für **jede**
  Richtungsmenge mit `|D| ≥ (p+3)/2`, sobald `p ≥ p₀(D)`. Für kleine p ist das falsch, auch bei
  realisierbarem D (siehe 4.1).

#### 1.6 Eigene Umformulierung und Rechnung (R)

Für `|D| ≥ (p+3)/2` bestimmt eine konfliktfreie p-Teilmenge höchstens `(p−1)/2` Richtungen, ist nach
Rédei also eine Gerade. Daher (H)

> `τ_W = d` ⟺ W enthält eine volle Gerade mit Richtung außerhalb D.

Für `|D| > (p−1)/2 + d` hat `W ∪ (ℓ_∞ ∖ D)` weniger als `3(p+1)/2` Punkte und enthält nach Blokhuis eine
Gerade. Zu rechnen sind also nur `(p+3)/2 ≤ |D| ≤ (p−1)/2 + d`. Das habe ich vollständig getan, für alle
PGL(2,p)-Bahnen von Richtungsmengen, mit eigener Realisierbarkeitsprüfung als `D_K` (Abschnitt 4.1).

Zusätzlich gilt für **reine** Schichten (H, als Schnitt in der Suche benutzt): Liegen `p − j ≥ 1` Punkte
auf einer Nicht-D-Geraden, so muss jedes Paar (fehlender Punkt, Richtung aus D) durch einen der
`d + j` übrigen Punkte gedeckt werden, und jeder deckt je fehlendem Punkt höchstens eine Richtung. Also
`jm ≤ (d+j)j`, d. h. `j ≥ m − d`. Eine reine Schicht hat auf jeder Nicht-D-Geraden höchstens `p − m + d`
Punkte.

### 2. Raummodell unter der Sekantenbedingung (Schwerpunkt 2)

#### 2.1 Was hält

- §2/§3 auf jedem guten Büschel: wie im ebenen Fall, mit `N ≥ b − 1 ≥ p/3`. (H)
- **Falls** G global in Linearformen `u(z_i)` zerfällt, hält der Rest von §4 (H):
  - Differenz der Potenzsummen vom Grad `n ≤ b − 1` verschwindet auf `≥ b` Ebenen (ternäre Form vom
    Grad n auf `b > n` Geraden), also identisch. (3) mit `t = b − 1`.
  - `|S| ≤ p + 2d ≤ 3t` gilt für beide b-Formeln (`3(b−1) ≥ p + 6D + 6`).
  - Matroid-Partition (Edmonds 1965, Z): Kriterium `|A| ≤ t·rk(A)`. Bei Verletzung eine Gerade mit
    `≥ t + 2` oder eine Ebene mit `≥ 2t + 2` Punkten. Ebenenfall: Rest `≤ t − 2`, trennbar. Geradenfall:
    zweite Gerade mit `≥ t + 1` Restpunkten, dann Rest `≤ t − 3`. Windschief: affine Funktion mit
    Werten 0/1 gibt `μ(g), μ(g′) ≡ 0 mod p`, beide positiv (`t + 1 > 2d`), Summe p. Widerspruch. Richtig.
  - §5 Fall 2: zwei Spalten auf ℓ ⇒ Gewicht p in einer Nebenklasse; eine Spalte ⇒ `|W ∩ E| ≤ p`,
    Gesamtgewicht p erzwingt `μ ≥ 0`; sonst wie Fall 1 mit Gewicht 1 je Gerade. Richtig.
- Die Behauptung für `D ≤ 2` mit `b = ⌈p/3 + 2D + 3⌉` ist konsistent: Kubiken fehlen, und
  `3(b−1) ≥ p + 2d` gilt.

#### 2.2 Die Lücke: Klebeschritt in §4 (A5)

Astra: „Jede weitere gute Spalte außerhalb der Geraden ac hat auf ihrer Formenebene eine Wurzel, die mit
einer dieser höchstens d² Formen übereinstimmt. Denn ihre Einschränkungen auf die beiden Schnittgeraden
sind Wurzeln der dortigen Produkte.“

Das folgt nicht. Sei ν eine Wurzel auf `P_k`. Dann ist `ν(u_ak) = λ_i(u_ak)` für **ein** i und
`ν(u_ck) = μ_j(u_ck)` für **ein** j. Die Linearform z mit `z|_{P_k} = ν` ist eine der Kandidatenformen
nur dann, wenn `(λ_i, μ_j)` **kompatibel** ist, also `λ_i(u_ac) = μ_j(u_ac)`. Das wird nicht gezeigt.
(`u_ak, u_ck, u_ac` sind eine Basis des Formenraums, weil a, c, k nicht kollinear sind.)

**Gegenbeispiel zum Schluss (H, R).** `K = {(1,t,t²)}`, `d = 2`,
`G(T,u) = T² − Δ(u)` mit `Δ = u₂² − 4u₁u₃` (duale Kegelschnittform).

- Auf `P_{k_t} = {u₁ + tu₂ + t²u₃ = 0}` ist `Δ = (u₂ + 2tu₃)²`. G zerfällt auf **jedem** der p Büschel
  in `T = ±(u₂ + 2tu₃)`.
- An jeder Sekantennormalen `u = (st, −(s+t), 1)` ist `Δ = (s−t)²`. G zerfällt also an allen
  `C(p,2)` Sekantennormalen über F_p, wie es ein Überschusspolynom muss.
- Δ hat Rang 3, also ist G absolut irreduzibel. Es gibt keinen globalen Linearfaktor.
- R (`raum.py`, Teil b): Für `p = 11, 13, 17` und die Startpaare `(a,c) = (k₀,k₁), (k₁,k₂)` gibt es je
  4 Kandidatenformen. Auf **keinem** der Büschel außerhalb von ac stimmt eine Wurzel mit einer
  Kandidatenform überein (0/99, 0/143, 0/255).

Alle Spalten sind hier gut (`m_k = p − 1 ≥ b(2) = ⌈p/3 + 7⌉` ab `p = 13`). Der Schluss „Zerfall auf
vielen Büscheln ⇒ globaler Zerfall“ ist also schon bei `D = 2` und erfüllter Sekantenbedingung falsch.
Geometrisch: Die Fläche `G = 0` ist eine Quadrik, die Büschel sind ihre Tangentialebenen durch
`O = (1:0:0:0)`, und deren Schnitte sind Geradenpaare.

**Ist die Aussage selbst betroffen?** Für Kegelschnittspalten nicht. Satz 6 (Nr. 418, B) liefert
`≥ p − d` Punkte auf einer Geraden g der Richtung `N = (0,0,1)` (einziger Punkt von `Z(K)`, R für
`p = 11, 13, 17`). Fehlen dort j Punkte, so muss jede der `C(p,2)` Sekanten jeden der j fehlenden Werte
über die `d + j` übrigen Punkte erhalten. Ein Punkt deckt je Wert höchstens `p − 1` Sekanten (R: exakt
`p − 1`). Also `C(p,2) ≤ (d+j)(p−1)`, d. h. `p ≤ 2(d+j) ≤ 4d`. Für `p > 4d` ist `j = 0` und `τ_W = d`
(H). Den einzigen nicht durch die Zählung erledigten Fall `p = 11, d = 3, j = 3` schließt eine
vollständige Suche aus (R, `raum.py` Teil c). Die Lücke betrifft also den Beweis, nicht dieses Beispiel.
Für Spalten ohne reiche Spalte (etwa `(1,t,t³)`) bleibt der Raumfall offen.

#### 2.3 Die Bedingung (A7)

- Gebraucht wird: mindestens b gute Spalten (für das Kleben und für `t = b − 1` in (3)) **und** je gute
  Spalte mindestens b Sekanten (für §2/§3). Also „`(1/3+ε)p` Spalten mit je `≥ (1/3+ε)p` Sekanten“ und
  `p ≥ p₀(D, ε)`. Die Lesart „`(1/3+ε)p` Spalten“ allein (Nachtrag 308) ist nur mit „solche = je
  `≥ b` Sekanten“ richtig.
- Im Sonderfall „höchstens `d³` gute Spalten außerhalb ac“ benutzt Astra Spalten mit nur `b − d³`
  Sekanten. Das ist asymptotisch harmlos, aber mit der expliziten Formel für `D ≤ 2` nicht mehr gedeckt
  (`3(b − d³ − 1) < p + 2d` möglich). Da dieser Teil ohnehin hinter A5 liegt, ohne Folgen.
- Häufigkeit (R, `raum.py` Teil a):

| p | `b(1)`, `b(2)`, `b(3)` | Kegelschnitt | `(1,t,t³)` | `(1,t,t^{(p+1)/2})` | 200 zufällige spannende K |
|---|---|---|---|---|---|
| 11 | 9, 11, 535 | `m_k = 10`; D=1 ja, D=2 nein | `m_k ∈ {5,6}`; nein | `m_k ∈ [2,6]`; nein | `m_k ∈ [4,10]`; D=1: 0, D=2: 0; zwei reiche Spalten bei `d = 2`: 180 |
| 13 | 10, 12, 582 | `m_k = 12`; D=1, D=2 ja | `{6,7}`; nein | `[2,7]`; nein | `[4,12]`; 0, 0; 198 |
| 17 | 11, 13, 666 | `m_k = 16`; D=1, D=2 ja | `{8,9}`; nein | `[2,9]`; nein | `[7,15]`; D=1: 125, D=2: 0; 200 |

  Zufällige K haben `m_k/p ≈ 1 − 1/e ≈ 0,63` (R bei `p = 53, 101`). Mit `b(2)` ist die Bedingung dort
  für alle Spalten erfüllt (ab etwa `p = 24`). Die allgemeine Formel `b(D) = ⌈p/3 + 10(D+1)²√p⌉`
  unterschreitet `0,63p` erst ab `p ≈ 2,9·10⁵` (`D = 3`) bzw. `7,0·10⁵` (`D = 4`). Bei kleinen p fallen
  zufällige K fast immer unter Satz 6 (zwei reiche Spalten), nicht unter die Sekantenbedingung.

### 3. §6 Normkurve, `δ = 1` (Schwerpunkt 3, A8)

Geprüft (H): `0 ∉ W` nach Satz 1, `|W ∩ U_ij| = 2`, sonst 1 je Nebenklasse.

- Fall `V ∩ U_ij ≠ 0`: A trifft höchstens p Nebenklassen von `U_ij`, also `|A ∩ W| ≤ p + 1` und
  `|W ∖ A| ≥ p² − p`, das ist mehr als die Schranke.
- Fall `V ∩ U_ij = 0` für alle Paare: Jede Nebenklasse trifft A in genau einem Punkt. Für `x ∉ U_ij`
  ist `h_ij` ein Loch. `x` liegt in höchstens `p − 1` Ebenen `U_ij` (R: Achsenvektoren in genau `p − 1`,
  alle anderen in höchstens einer).
- Zusammenfallende Löcher: `h_ij = h_kl` nur bei gemeinsamem Index s und `x − h ∈ ⟨k_s⟩`. Da
  `x − h ≡ x − a (mod V)` fest und ≠ 0 ist und die Bilder `k̄_s` paarweise unabhängig sind, gibt es
  höchstens ein solches s. Richtig.
- Ergebnis `|A ∖ W| ≥ C(p,2) − 2(p−1)`, also `|W ∖ A| ≥ C(p,2) − 2(p−1) + 1`. **Hält.**
- Verbesserung um 1: Alle Paare mit dem Sonderindex s geben dasselbe Loch, nämlich
  `(x + ⟨k_s⟩) ∩ A`. Man kann es einmal mitzählen. R (Stichproben, `p = 7, 11, 13`): kleinste Lochzahl
  11, 37, 56 gegen die Schranken 9, 35, 54.
- Astras Einordnung bleibt richtig: Das ist eine Schranke, kein Ausschluss. Die Schranke lässt Phantome
  zu, deren Punkte über viele Ebenen verteilt sind.

### 4. Eigene Gegenrechnung (Schwerpunkt 4)

#### 4.1 Ebenes Modell, vollständig (R, `ebene_dfs.c` + `ebene_lauf.py`)

Suche: Alle W mit `|W| = p + d`, die jede D-Gerade treffen und keine volle Nicht-D-Gerade enthalten
(also `τ_W > d`). Normierung: `0, ∞ ∈ D` (PGL), Spalte 0 ist eine Überschussspalte mit `(0,0) ∈ W`
(Translation). Schnitte: Überschussbudget d je Richtung, Vorausschau, Lemma aus 1.6. Die Bahnen von D
unter PGL(2,p) werden vollständig aufgezählt. Realisierbarkeit als `D_K` prüft eine eigene Tiefensuche
(für `|D| = (p+3)/2` genau die Klasse von `x^{(p+1)/2}`, wie nach Lovász–Schrijver).

| p | d | `\|D\|` | Bahnen (davon realisierbar) | reine Schichten |
|---|---|---|---|---|
| 5 | 2 | 4 | 1 (1) | **ja**, z. B. `τ_W = 4` |
| 7 | 2 | 5 | 1 (1) | **ja**, z. B. `D = {0,3,5,6,∞}`, `W = {(0,0),(0,1),(0,3),(1,2),(2,4),(3,6),(4,5),(5,6),(6,6)}`, `τ_W = 5` |
| 11 | 2 | 7 | 2 (1) | 0 |
| 11 | 3 | 7, 8 | 2 (1), 2 (1) | realisierbar: 0. Nicht realisierbare Bahn `\|D\| = 7`: 60 normierte Lösungen (Langteil, `τ_W = 9`) |
| 13 | 2 | 8 | 5 (1) | 0 |
| 13 | 3 | 8, 9 | 5 (1), 3 (0) | realisierbar: 0 |
| 17 | 2 | 10 | 17 (1) | realisierbar: 0 (nicht realisierbare Bahnen nicht gerechnet) |
| 17 | 3 | 10, 11 | 17 (1), 10 (0) | nicht gerechnet (Existenztest nach 83 min abgebrochen, Teilsuche `SPLIT = 16` nach 30 min ohne Ende) |

Befund:
- Für `p = 5, 7` ist A2 bei `d = 2` falsch, mit `K = Graph(x^{(p+1)/2})`. Also `p₀(2) ≥ 11`. Das
  widerspricht Astras asymptotischer Aussage nicht, zeigt aber, dass `p₀` echt ist.
- Für **nicht realisierbare** Richtungsmengen gibt es schon bei `p = 11`, `d = 3` reine Schichten, z. B.
  `D = {0,1,4,6,7,9,∞}`, `W = {(0,0),(0,1),(1,3),(2,5),(3,2),(4,0),(4,7),(5,10),(6,9),(7,0),(7,4),(8,3),(9,6),(10,8)}`,
  `τ_W = 9`. Astras Beweis benutzt von K nur `|D| ≥ (p+3)/2` (1.5) und würde für `p ≥ p₀` auch diese D
  abdecken. Für diese allgemeinere Fassung ist also `p₀(3) > 11`.
- Für die realisierbaren Richtungsmengen bei `p = 11, 13, 17` und `d = 2` sowie `p = 11, 13` und `d = 3`
  gibt es keine reine Schicht. A2 gilt dort für **jedes** spannende K (alle übrigen liegen im
  Blokhuis-Bereich). Für `p = 17`, `d = 3` bleibt die realisierbare Klasse `x^{(p+1)/2}` offen.
- Zufällige K (Graph einer zufälligen Funktion, 200 Stichproben je p) haben `|D_K| ≥ p − 1` und liegen
  im Blokhuis-Bereich.
  `Graph(x³)` hat `|D_K| = p − 1` bzw. p, `Graph(x²)` hat p: ebenfalls trivial.

#### 4.2 Raummodell (R, `raum.py`)

- Sekantenbedingung: Tabelle in 2.3.
- Klebeschritt: Gegenbeispiel in 2.2.
- Kegelschnitt: `Z(K) = {(0,0,1)}`, Deckung je Punkt und Wert `p − 1`. Reine Schichten sind für
  `p = 11, 13, 17` und `d = 2, 3` ausgeschlossen (Zählung, Restfall `p = 11, d = 3, j = 3` durch Suche;
  Positivkontrolle: bei `p = 5, d = 3, j = 1`, außerhalb von Satz 6, findet dieselbe Suche Lösungen).
- `(1,t,t³)` direkt: Eine CP-SAT-Suche nach reinen Raumschichten (`p = 11`, `d = 2`, Translation
  normiert, 15 min, 2 Worker) endete mit `UNKNOWN`. Sie ist nicht in `run_all.sh` aufgenommen. Der
  Raumfall ohne reiche Spalten bleibt auch rechnerisch offen.

#### 4.3 Das Beispiel `K = {(1,t,t³)}` (A9)

- `m_k`: `(p−1)/2` für `t = 0`, `(p+1)/2` sonst (H: `s² + st + t² = c` hat für `t ≠ 0` genau für die
  `(p+1)/2` Werte mit `c − 3t²/4 ∈ □ ∪ {0}` eine Lösung `s ≠ t`; die Werte `3t²` und `3t²/4` werden von
  `s = −2t` bzw. `s = −t/2` getroffen). R für `p = 11, 13, 17, 19`.
- Keine reiche Spalte für jedes `d ≥ 1` (`2m_k ≤ p + 1 < p + 2d`). Astras „für `d ≥ 2`“ ist zu
  vorsichtig, nicht falsch.
- `|Z(K)|` = 2, 1, 2, 1 für `p = 11, 13, 17, 19`. Exakte Teilschichten sind Geraden mit Richtung in
  `Z(K)` (drei Punkte mit nur zwei Differenzrichtungen sind unmöglich).
- Im ebenen Modell ist `(1,t,t³)` trivial: `|D_K| ∈ {p − 1, p}` liegt im Blokhuis-Bereich.
- Die Sekantenbedingung gilt erst ab `p ≈ 45` (`D ≤ 2`, wegen `m_k ≥ (p−1)/2 ≥ ⌈p/3 + 7⌉`) bzw. ab
  `p ≈ 9,2·10⁵` (`D = 3`). Wegen A5 deckt Astras Beweis dieses Beispiel aber nicht ab.

---

## Teil 2 · Was sich ergibt (vermutet)

1. **Klebeschritt dreidimensional statt durch Kleben.** Die Koeffizienten `e_j(u(W))` für
   `d < j < min(b, p−1)` verschwinden auf b Büscheln, also als ternäre Formen identisch. Damit gilt (1)
   auf dem ganzen Formenraum. Ich vermute, dass sich §3 auf ternäre Quadriken `T² − sT + q` mit
   Diskriminante vom Rang 3 überträgt (Funktional mit `L((u·x)^{2i}) = Δ(u)^i`, Annullator über eine
   Kugelfunktions-Rekursion). Das schlösse Quadrikfaktoren global aus. Für Kubiken und höher genügte dann
   die Büschelzählung, weil eine nicht kegelige Fläche nur `O_D(1)` Geraden enthält. Das Gegenbeispiel in
   2.2 zeigt, dass ohne einen solchen globalen Schritt nichts zu holen ist.
2. **Ebenes Modell auf eine Richtungsmenge reduziert.** Nach 1.6 ist A2 äquivalent dazu, dass
   `W ∪ (ℓ_∞ ∖ D_K)` eine Gerade enthält, und nicht trivial nur für `|D_K| ≤ (p−1)/2 + d`. Nach Gács
   (2003, Z) ist das für `p ≳ 6D` nur die Klasse von `x^{(p+1)/2}` (projektives Dreieck). Ich vermute
   ein Stabilitätslemma für das projektive Dreieck mit **linearem** `p₀(D)` statt `2^{O(D)}`. Die
   Rechnung stützt `p₀(2) = 11`.
3. **Satz 6 plus Paarbudget allgemein.** Die Rechnung in 2.2 nutzt nur: eine Gerade der Richtung
   `z₀ ∈ Z(K)` mit `≥ p − d` Punkten und Deckung je Punkt höchstens `p − 1` Sekanten je fehlendem
   Wert. Ich vermute, dass so für **jedes** K mit zwei reichen Spalten und `|Sec(K)| > 2d(p−1)` aus
   Satz 6 (`τ_W ≤ 2d`) schon `τ_W = d` folgt. Offen bliebe dann genau der Fall ohne reiche Spalten wie
   `(1,t,t³)`, und dort hilft weder Blokhuis noch die Sekantenbedingung bei kleinen p.

---

## Reproduktion

```
cd scripts/fernziel/gegenlese_st_stern_opus && sh run_all.sh > /tmp/a.txt && diff /tmp/a.txt ausgabe.txt && sha256sum -c SHA256SUMS
```

`run_all.sh` kompiliert `ebene_dfs.c` (gcc, C99) in ein temporäres Verzeichnis und ruft
`ebene.py`, `ebene_lauf.py`, `raum.py` und `kontrollen.py` auf (Python 3, Standardbibliothek, 4
Prozesse). Die Ausgabe ist deterministisch und enthält keine Zeiten. Laufzeit
auf 4 Kernen: Standardteil 22 min. `sh run_all.sh lang` (Referenz `ausgabe_lang.txt`, `p = 11`, `d = 3`
über alle Bahnen mit exakten Zahlen) etwa 16 min; beide liefen gleichzeitig.
Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23,
`git diff main -- verifiers/` leer, geschützte Pfade ohne Diff.

## HANDOVER

```text
branch: claude/optimistic-euler-w6wabv (Basis main @ c9e62c0), eigener PR
commit: der Commit dieses PR (Hash im PR)
target: Gegenlese LEMMA_Z_ST_STERN_KORANG_ASTRA.md (Nachtrag 308), THEOREMS 417/418
live_record: unverändert (kein Suchlauf nach CA-Rekorden)
run_log_last3: LEMMA-Z-BESTANDSAUFNAHME (#807) | GEGENLESE-BST-282-286 (#810) |
  LEMMA-Z-ST-STERN-KORANG (#811); kein neuer Eintrag (Auftrag: RUN_LOG nicht anfassen)
gate_status: verifiers/SHA256SUMS 3/3 OK; test_verifiers 23/23; git diff main -- verifiers/ leer
files: 10 neu (dieses Dokument, scripts/fernziel/gegenlese_st_stern_opus/: ebene_dfs.c,
  ebene.py, ebene_lauf.py, raum.py, kontrollen.py, run_all.sh, ausgabe.txt,
  ausgabe_lang.txt, SHA256SUMS) / 0 geändert / geschützte Pfade: leer
urteil: A1, A3, A8, A10 hält; A2, A4, A7, A9 hält mit Korrektur/Präzisierung;
  A5 falsch (Klebeschritt §4, Gegenbeispiel G = T² − (u₂² − 4u₁u₃)); A6 unbewiesen
deviations: p=17, d=3 (ebenes Modell) nicht gerechnet, nach 83 min abgebrochen;
  p=17, d=2 nur realisierbare Bahnen; CP-SAT-Suche (1,t,t³), p=11, d=2: UNKNOWN
  nach 15 min, nicht aufgenommen. Budget: Standardteil 22 min, Langteil 16 min,
  Kontrolllauf 22 min, abgebrochene Läufe etwa 2 h CPU
unverified: p₀(D) = 2^{O(D)} (H, Abschätzung); Kegelschnitt-Raumfall p > 4d (H,
  gerechnet p = 11, 13, 17); Teil 2 Punkte 1–3 (Vermutungen, ohne Beleg);
  Literatur Blokhuis 1994, Aubry–Perret 1996, Gács 2003, Lovász–Schrijver 1981 (Z)
repro: cd scripts/fernziel/gegenlese_st_stern_opus && sh run_all.sh | diff - ausgabe.txt && sha256sum -c SHA256SUMS
  ausgabe.txt sha256 d79d86dfce1315c47696d650528f785c309013d3b5f1501f263db1ad6e2ea6cc
decision_question: Nachtrag 308 Raumfall (A6)
  (a) zurückstufen auf „offen“: Vorhersage Kegelschnittspalten bleiben einziger
      bewiesener Raumfall (p > 4d), Tabellenwert A6 = unbewiesen
  (b) Reparatur über Teil 2 Punkt 1 (ternäres §3) beauftragen: Vorhersage
      Quadrikfaktoren global ausgeschlossen für p ≥ 2^{O(D)}, Tabellenwert A6 offen bis Beleg
```
