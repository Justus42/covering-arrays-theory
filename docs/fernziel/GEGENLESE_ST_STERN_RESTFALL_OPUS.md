# Gegenlese: Lemma Z, (St\*) im Raummodell – Restfall (Dot, Nachtrag 316)

27.12.2026 · Opus (Anthropic), andere Modellfamilie als der Autor (Dot/OpenAI) ·
Branch `claude/admiring-brown-3yneo7`, Basis `main @ 631b063`.

Gegenstand: [LEMMA_Z_ST_STERN_RESTFALL_DOT.md](LEMMA_Z_ST_STERN_RESTFALL_DOT.md)
(SHA-256 `2a64e70d…15d5`) und Dots Prüfer
[`scripts/fernziel/lemma_z_st_stern_restfall_dot/`](../../scripts/fernziel/lemma_z_st_stern_restfall_dot/).
Kontext: THEOREMS Nr. 418, 419, 422,
[LEMMA_Z_ST_STERN_RAUM_OPUS.md](LEMMA_Z_ST_STERN_RAUM_OPUS.md),
[LEMMA_Z_ST_STERN_KORANG_ASTRA.md](LEMMA_Z_ST_STERN_KORANG_ASTRA.md) §5 (ebenes Modell).
Eigene Prüfer: [`scripts/fernziel/gegenlese_st_stern_restfall_opus/`](../../scripts/fernziel/gegenlese_st_stern_restfall_opus/)
(`sh run_all.sh`, etwa 3 min, Python-Standardbibliothek, feste Seeds, Referenz in `ref/`).
`RUN_LOG`, `THEOREMS`, `STATUS` und `ANSAETZE` sind unverändert.

Belegarten: **H** = von mir per Hand nachvollzogen, **R** = mit eigenem Programm nachgerechnet,
**Z** = Literatur, Wortlaut geprüft, Beweis nicht. Dots Prüfer: `sha256sum -c` 7/7 OK,
`sh run.sh` Rückgabe 0, alle drei Referenzen identisch.

---

# Teil 1: Urteil

## 1.0 Übersicht

| Aussage (Dot) | Urteil | Belegart |
|---|---|---|
| Satz E, E1 (r ≤ d) | **hält**; braucht nur `t ≥ max(r, d)` | H, R |
| Satz E, E2 (Q \| F, Quotient frei von z) | **hält**; Umweg über logarithmische Ableitungen unnötig | H, R |
| Satz E, E3 (W₀ deckt alle Sekantenklassen; Übergang zu Nr. 419 mit Überschuss d − r) | **hält** | H, R; Nr. 419 (B) |
| Satz E, Zusatz (konfliktfreie p-Menge ist Gerade, W eben) | **hält** | H, R; Rédei/Szőnyi (Z) |
| Satz P (Varianzidentität, P1, P2, P3) | **hält**, Konstanten richtig | H, R |
| Korollar Z0 | **hält** | H, R |
| Satz I (Momentenfenster `⌊p^0.51⌋`) | **hält mit Korrektur** (nur Kennzeichnung): richtige Anwendung von Stevens–de Zeeuw Thm 3, aber die Schwelle „p hinreichend groß“ ist nicht effektiv und astronomisch | H; Z |
| Momenteneingang (M) aus Satz I | **hält** (Nr. 422 Lemma 4); Translationsinvarianz fehlte als Argument, hier ergänzt | H |
| §1 Notwendige Zweiteilung | **hält** | H |
| §3 (p − 1 kollinear plus eine, τ_W = d + h) | **hält**; ein stillschweigender Schritt (Richtung der Blokhuis-Geraden) hier ergänzt | H, R |
| §5.1 (genau eine reiche Spalte ⇒ τ_W = d) | **hält** (unter Satz I, also nicht effektiv) | H |
| §5.2 Satz ZL mit Konstanten 64, 16, 12 | **hält** | H |
| §6 kubisches Dreieck, Kernlosigkeit | **hält** | H, R |
| §7 Nukleuskriterium | **hält** | H, R |
| §8 Restbedingungen | **hält** als Liste notwendiger Bedingungen; zwei Ergänzungen (§1.6) | H |

Kein Fehler, der eine Aussage kippt. Die einzige echte Korrektur betrifft die Kennzeichnung
der asymptotischen Aussagen, die auf Satz I beruhen (§1.3): §5.1, Satz ZL und Punkt 2/4 von §8.

## 1.1 Satz E (Ebenenabschälung) – der tragende Schritt

**Umformulierung von (M).** Für `t < p` ist (M) bis `t` nach Newton gleichwertig zu
`e_j(u(W)) = 0` als Form für `d < j ≤ t`, also zu
```
P_W(X,u) := ∏_{w∈W} (1 − X u(w))  ≡  F(X,u) := X^d G(1/X, u)   (mod X^{t+1}),
```
mit `deg_X F ≤ d`, konstantes Glied 1. Eine Form vom Grad `j ≤ t < p` ist genau dann null,
wenn sie auf allen Projektivpunkten verschwindet; so prüfen es die Programme.

*Translationsinvarianz (bei Dot nur behauptet, §2.2 letzter Satz).* Für `w ↦ w + a`, `c = u(a)`:
`P_{W+a}(X) = (1 − cX)^{p+d} P_W(X/(1 − cX))`. In Charakteristik `p` ist
`(1 − cX)^p = 1 − c^pX^p ≡ 1 mod X^{t+1}`, und `X/(1 − cX) = X + O(X²)` verträgt die
Kongruenz. Also wird `F` zu `(1 − cX)^d F(X/(1 − cX))`, wieder vom Grad `≤ d`. (H)

**E1 hält.** Dots Vandermonde-Argument ist richtig. Einfacher: an der Normalen `u₀` der Ebene
(`u₀ = 0` auf `Π`) ist `P_W(X,u₀) = Q(X,u₀) = ∏_{w∈R}(1 − X u₀(w))` vom genauen Grad `r`.
Aus `Q(X,u₀) ≡ F(X,u₀) mod X^{t+1}` und `r, d ≤ t` folgt Gleichheit, also `r ≤ d`. Es genügt
`t ≥ max(r, d)`; `r + d ≤ t` braucht man erst in E2. Auch Dots schärfere Fassung (Zahl der
verschiedenen nichtnull Außenwerte plus `d` höchstens `t`) hält. Dort genügt sogar, dass jeder
Außenwert mit Vielfachheit `< p` vorkommt, statt `r < p`. (H)

**E2 hält.** Nach Translation sei `Π = {w₃ = 0}`, `u = (v, z)`. Dann
`P_W = P_{W₀}(X, v) · Q(X, v, z)` und `Q` ist als Potenzreihe invertierbar, also
`F(z)/Q(z) ≡ P_{W₀}(X,v) mod X^{t+1}` unabhängig von `z`. Daraus direkt
`F(z)Q(z′) − F(z′)Q(z) ≡ 0 mod X^{t+1}`, und bei Grad `≤ d + r ≤ t` ist die Kreuzdifferenz null.
Die logarithmischen Ableitungen in Dots Text sind dafür nicht nötig, aber korrekt (Divisoren
`n ≤ t < p`). Teilerfremdheit: Jeder Faktor `1 − X(v·w′ + z w₃)` mit `w₃ ≠ 0` ist in `z` linear
mit teilerfremden Koeffizienten `1 − X v·w′` und `−X w₃`, also irreduzibel in
`F_p[X, v, z, z′]`. Er hängt von `z` ab, die Faktoren von `Q(z′)` nicht. Verschiedene Punkte
geben verschiedene Faktoren. Also `Q(z) | F(z)`, `G₀ := F/Q ∈ F_p[X, v, z]`. Kürzen von
`Q(z)Q(z′)` im Integritätsbereich gibt `G₀(z) = G₀(z′)`. `G₀` hat konstantes Glied 1 und Grad
`≤ d − r`, also ist `T^{d−r}G₀(1/T)` monisch vom Grad `d − r`. Die Aussage ist rein algebraisch:
Weder die Faktorstruktur von `G` noch Kegelschnitt- oder Annullatorlemmata gehen ein. Dots
Bemerkung, dass hochgradige irreduzible Faktoren hier nicht stören, ist richtig. (H)

**E3 hält.** Die Faktorisierung ist eine Polynomidentität, darf also an jeder
`F_p`-Sekantennormalen ausgewertet werden. Kürzen des monischen `∏_R(T − u(w))` gibt
`(T^p − T) | ∏_{W₀}(T − u(w))`: W₀ trifft jede Klasse jeder Sekante. Die drei Lagen der
Fernlinie `ℓ_Π` stimmen:
- `ℓ_Π` Sekante: `u` ist auf W₀ konstant, Teilbarkeit unmöglich.
- genau ein K-Punkt `k₀` auf `ℓ_Π`: (G) gibt höchstens einen W₀-Punkt je Gerade der Richtung
  `k₀` in `Π`, also `|W₀| ≤ p`. Mit der Deckung folgt `|W₀| = p`, `r = d`, und W₀ ist
  konfliktfrei (genau ein Punkt je Klasse). Nr. 419 wird hier gar nicht gebraucht.
- `ℓ_Π ∩ K = ∅`: Mit `ℓ_Π` als Ferngerade ist `K` eine affine p-Menge. Die Sekanten
  treffen `ℓ_Π` genau in den bestimmten Richtungen `D_K`. W₀ ist eine W-Schicht für dasselbe `K`
  mit Überschuss `d − r`, ganz in einer affinen Ebene: (B) gilt für alle Sekanten (eben gezeigt),
  (G) wird vererbt. Das ist genau das ebene Modell von Nr. 419 (Astra §5, „Fall 1 … direkt in der
  affinen Ebene von W“). Für festes `d` und `p ≥ p₀(d)` gibt Nr. 419 `τ_{W₀} = d − r`. Zusammen
  mit den `r` Außenpunkten ergeben sich `d` Löschungen, also `τ_W = d`.

**Zusatz hält.** Eine konfliktfreie p-Menge in `Π` trifft jede Gerade der Richtungen `D_K` genau
einmal und bestimmt keine Richtung aus `D_K`. Ist sie nicht kollinear, bestimmt sie nach
Rédei/Lovász–Schrijver mindestens `(p+3)/2` Richtungen, ebenso `K`. Zusammen `p + 3 > p + 1`.
Bei einem K-Punkt auf `ℓ_Π` gibt Szőnyi für die `p − 1` affinen K-Punkte `⌈(p+2)/2⌉ = (p+3)/2`.
Diese sind nicht kollinear, außer im §3-Typ. Die Ebenheit von W folgt dann wie bei Dot. Daraus
ergibt sich eine scharfe, prüfbare Folgerung (H): **Erfüllt eine Ebene `r + d ≤ t`, so ist
entweder `r = 0` oder `W₀` genau die sichere Gerade und `r = d`.**

**Gegenrechnungen (R, `satz_e.py`).** Für `p = 11, 13, 17` und `d = 2, 3` wird jede gefundene
Schicht gegen **alle** affinen Ebenen geprüft. Das Momentenfenster `t_M` wird exakt über alle
Formen bestimmt, bis Grad 9.
1. Dot §3, alle `h` (21 Schichten), und Opus Nr. 422 Satz 3 mit `j = d` (6 Schichten).
   Überall gilt `τ_W > d ⇒ t_M = d`: Das Fenster ist leer. Jede Ebene mit `r > d` hat `t_M < r`
   (E1 kontrapositiv). Bei `h = 0` ist `t_M = 9`, und Satz E greift an 88 Ebenen
   (`r ∈ {0, d}`) mit `τ = d`.
2. Suche nach Schichten `W = (g ∖ Y) ∪ R` mit sicherer Gerade `g`, `j = |Y| ∈ {0,…,d}` Löchern
   und `d + j` frei im Raum liegenden Deckpunkten (simuliertes Abkühlen). K: Kubik `(1,t,t³)`,
   Kegelschnitt ohne Punkt, Zufallsgraph, zwei Geraden (Graph von `x^{(p+1)/2}`, ohne reiche
   Spalte bei `d = 3`), §3-Typ. Ergebnis: 180 Schichten. Für alle K außer dem §3-Typ wurden nur
   ebene Schichten mit `j = 0` gefunden. Satz E griff an 1 700 Ebenen. Dort galten ohne Ausnahme
   `r ∈ {0, d}`, die Faktorisierung `G = ∏_R(T − u(w)) · G₀` an allen Formen, die volle Deckung
   durch W₀, `τ_W = d` und die Ebenheit von W. Die 60 nicht ebenen Schichten (alle beim §3-Typ,
   τ bis `2d`) haben `t_M = d`.
3. Am Rand: Beim §3-Typ gibt es nicht ebene Schichten mit einer Ebene, die nur **r = 1**
   Außenpunkt hat, und `τ_W = d + 1` (`d = 2` bei `p = 11, 13`). Dort ist `t_M = d`, also
   `r + d > t_M`. Kein Gegenbeispiel. Es zeigt aber, dass die Fensterbedingung in E2/E3 nicht
   einfach wegfallen kann.

## 1.2 Satz P und Korollar Z0 – hält

- Zählidentitäten: `Σ s = (p+1)L₀` (jede Sekante hat `p + 1` Punkte) und `Σ s² = pL₀ + L₀²`
  (geordnete Sekantenpaare schneiden sich genau einmal). Die Varianz ist
  `pL₀ + L₀² − (p+1)²L₀²/N = pL₀(1 − L₀/N)` wegen `N − (p+1)² = −p`. Rational exakt geprüft für
  49 Spaltenmengen bei `p = 5,…,23` (R, `satz_p.py`).
- (P1): Je Sekante ist `Σ_{P∈L} e(P) = Σ_c C(a_{L,c}, 2) ≤ B_d`, Maximum bei Bündelung
  (Konvexität). Tschebyschow gibt `#{s < μ/2} ≤ 4pL₀/μ²`, (P2) folgt. (H)
- (P3): Die Fallunterscheidung bei `L₀ = 2√p(p+1)` stimmt. Zweiter Fall:
  `2(p+1)(√p + 1) ≤ 6p^{3/2}` für `p ≥ 3`. Zusätzlich gerechnet: `min{…} ≤ 6p^{3/2}` für **alle**
  `1 ≤ L₀ ≤ N` und `3 ≤ p < 150` (R). Die Konstante ließe sich auf `(2 + o(1))B_d p^{3/2}`
  drücken, das ist unerheblich. Satz P benutzt keinen Primkörper, das stimmt.
- Z0: Bei `Z = ∅` liegt jede Differenzrichtung wegen (G) außerhalb von K, also auf einer Sekante.
  Alle Paare sind dann Konflikte. Dots Schwelle `(48B_d)²` ist hinreichend. Der Widerspruch
  `C(p+d, 2) > 6B_d p^{3/2}` tritt tatsächlich schon ab `p = 142, 1290, 5174, 14386` für
  `d = 1, 2, 3, 4` ein (R).

## 1.3 Satz I – hält mit Korrektur (Kennzeichnung der Schwelle)

**Wortlaut geprüft (Z).** Stevens–de Zeeuw, arXiv 1609.06284v4, Theorem 3 (Hauptsatz in §1.3):
`m` Punkte und `n` Geraden in `F²`, `m^{7/8} < n < m^{8/7}`, in Charakteristik `p` zusätzlich
`m^{−2}n^{13} ≪ p^{15}`. Dann gilt `I ≪ m^{11/15}n^{11/15}`. Die Geraden sind beliebig, auch
senkrechte. Die Konstanten sind nicht explizit. Theorem 2 ist Jones' Schranke
`N^{3/2−ε}`, `ε = 1/662`, für `m, n ≤ N < p`.

**Anwendung richtig (H).** `m = n = p` erfüllt Bereich und Charakteristikbedingung
(`p^{11} ≪ p^{15}`). Ein affiner Chart mit K-freier Ferngerade existiert
(`p(p+1) < N`). Keine lange Sekante ist die Ferngerade. Auffüllen eines Blocks auf genau `p`
Geraden vergrößert `I` nur. Die Zahl der Blöcke ist `≤ 1 + |𝓛|/p`, mit
`|𝓛| ≤ C(p,2)/C(s,2) ≈ 4t²`. Die Untergrenze `I ≥ (p − t)(p − 1)/(2t)` stimmt: Lange Sekanten
durch eine kleine Spalte decken mehr als `(p − 1)/2` Punkte, je höchstens `t − 1`. Der Ast
`M₀ > t` ist richtig auf den §3-Typ reduziert. Er braucht „höchstens eine reiche Spalte“ und
`2(p − t) ≥ p + 2d`.

**Exponent.** Aus `p²/t ≫ t²p^{7/15}` folgt `t < p^{23/45} = p^{0.5111…}`. Jedes
`t = p^θ` mit `1/2 < θ < 23/45` geht, `0.51` liegt innen. Dots Bemerkung zu Jones stimmt: mit
`ε` wird `θ < 1/2 + ε/3`.

**Korrektur der Kennzeichnung.** Der Spielraum im Exponenten ist `1.49 − 1.48667 = 1/300`. Die
Schwelle für „p hinreichend groß“ ist also etwa `C^{300}` mit der unbekannten Konstante `C` aus
Theorem 3, und damit **nicht effektiv**. Daran hängen §5.1, Satz ZL, Korollar „|Z| = O(√p)“ und
§8 Punkt 2/4. Satz ZL braucht zudem `p^{0.51} ≥ 12B_d√p + d`, also `p ≳ (12B_d)^{100}`. Für
`d = 2` ist das etwa `10^{155}`. Dot schreibt „kein praktischer kleiner p-Bereich wird
beansprucht“, das ist ehrlich. Im Register sollten diese Zeilen aber ausdrücklich **„asymptotisch,
nicht effektiv“** heißen. Effektiv sind dagegen: Satz P, Z0, §3, Satz E als Implikation (bis auf
`p₀(d)` aus Nr. 419), §6 und §7.

**Momenteneingang (H).** An Sekantennormalen ist `R = (T^p − T)G`, also `e_j = 0` für
`d < j ≤ p − 2`. Auf jeder der `> t` dualen Geraden `k*` (`m_k > t ≥ j` Nullstellen) verschwindet
die binäre Einschränkung. Eine ternäre Form vom Grad `j`, die auf `t + 1 > j` verschiedenen
Geraden verschwindet, ist null. Das ist Nr. 422 Lemma 4 wörtlich; richtig übernommen.

## 1.4 §3 und §5 – hält

**§3 (H, R).** Sekanten, Reichtum von `x` (`p > 2d + 1`), injektive Projektion längs `x` und
blockierende Menge der Größe `p + d + 2 < 3(p+1)/2` stimmen. **Ergänzung:** Dot sagt nicht,
warum die Blokhuis-Gerade die Richtung `n₁` oder `n₂` hat. Hätte sie die Richtung `a ∈ K ∩ A`,
wäre ihr Lift eine Klasse der Sekantenebene `⟨x, a⟩` mit `p` W-Punkten. Die übrigen `p − 1`
Klassen bräuchten je einen weiteren Punkt, zusammen `2p − 1 > p + d`. Die weiteren Schritte
stimmen: Konflikte in W₀ nur über `A`, also gleiche z-Werte; `0 ≤ h ≤ d`; je Außenpunkt
`p − 1` Konfliktpartner in W₀; `α = p − h`; `τ_W = d + h`. Die Konstruktion erfüllt (B) und (G).
Entscheidend ist dabei, dass die z-Werte von R in den fehlenden Werten `0, …, h−1` liegen, sonst
wäre `(1, t − t′, 0) ∈ K` eine verbotene Differenz. `M_W = τ_W` für `p ≥ 3d + 1` via Hall stimmt
(`p − 1 − 2h ≥ d`). Eigene Rechnung: `τ = M = d + h` für alle 21 Fälle.

**§5.1 (H).** Die Blokhuis-Gerade im Quotienten nach der reichen Spalte `k` liegt nicht im
Unendlichen und hat nach demselben Klassenargument keine Sekantenrichtung durch `k`. Also enthält
`ℓ_Π` genau den K-Punkt `k`. Das ist die zweite Lage in E3, `r = d`, und Satz E braucht nur
`t ≥ 2d`. Richtig, unter Satz I.

**§5.2 Satz ZL (H), Konstanten einzeln geprüft.** Mittlerer Konfliktgrad
`2E/n ≤ 12B_d√p ≤ p/4`. Konfliktfreie Partner von `w` haben Richtung in `Z`, liegen also in
`A = w + ℓ̃` oder auf `g_i`. Es sind `≥ 3p/4` Punkte, Schubfach gibt `m ≥ 3p/(4(b+1))`.
Partnerzahl außerhalb `C`:
- `C = A`: Richtungen in `ℓ` unmöglich, je `z_i` ein transversaler Schnitt, also `≤ b`.
- `C = g_i`: Die Ebene `y + ℓ̃` schneidet `g_i` einmal (`z_i ∉ ℓ`), jedes `z_j`, `j ≠ i`, höchstens
  einmal, `z_i` parallel nie, also `≤ b`.

`(b+1)² ≤ 3p/8` gilt unter (ZL) weit. Damit `m − b − 1 ≥ 3p/(8(b+1))`, dann
`r ≤ 16B_d(b+1)√p ≤ p/4`, dann `m − b − 1 ≥ p/2` und `r ≤ 12B_d√p`. Alles korrekt.

## 1.5 §6, §7 – hält

**§6 (H, R, `kubik.py`).** `det = 1 − hkl` stimmt. Sekantenzahl `3 + a² + a`, `a²`
Dreiergeraden, `m ∈ {a+1, a+2}`, `M₀ = a + 1`, `n(t₀) = 0` und keine reiche Spalte: alles
bestätigt für `p = 7, 13, 19, 31, 37, 43`. Die Dreiergerade durch `(1,h,0)`, `(0,1,k)` ist
`hk·x − k·y + z = 0`; die Fermat-Kubik ist glatt für `p ≠ 3`. Hasse–Weil mit `≤ 9` Randpunkten
und Neunfachzählung gibt `(p − 8 − 2√p)/9 > 0` für `p > 16`. Direkt gerechnet: `Z = ∅` für
`p = 13, …, 43`; die Mindestzahl von Dreiergeraden durch Innenpunkte ist `1, 2, 2, 3` für
`p = 19, 31, 37, 43`. Bei `p = 13` gibt es Innenpunkte auf keiner Dreiergeraden. Sie liegen auf
Eckverbindungen, und `Z = ∅` gilt trotzdem; Dots „Volltest bei p = 13“ ist damit bestätigt.

**§7 (H, R, `nuklei.py`).** Graphdarstellung aus einem sicheren Punkt; fehlende Steigung
`= f′(a)` (`Σ_x g = 0` für `deg g ≤ p − 2`); Permutationsform `H_{a,c}` mit `s^{−(j−1)} = s^{p−j}`;
`r = p − 1` gibt genau den §3-Typ. Im `r`-ten Moment trägt `l = 1, j = r` den Beitrag
`−r f_r(a)c^{r−1}` bei. Bei `r(e − 1) < p − 1` ist nur `Σ j_i = r` zulässig. Gerechnet für
`p = 11, 13, 17`: alle `x^e + c₃x³ + c₂x²` mit `e(e − 1) < p − 1` (371 Polynome) ohne affine
Nuklei. Dazu 180 Zufallspolynome jeden Grades und zwei Vergleichsgraphen. Direkter Test und
Permutationsform stimmten überall überein, ebenso fehlende Steigung `f′(a)` und die Schranke
`r − 1` je Vertikale.

## 1.6 §1 und §8 – hält, zwei Ergänzungen

§1: Monotonie von `n(t)` macht die Äquivalenz zu `n(t₀) ≤ t₀` exakt. `M₀ > t₀` führt auf den
§3-Typ, `M₀ ≤ 3` gibt `m_k ≥ (p − 1)/2 > t₀`. Die Schranke `3m_k − (p − 1) ≤ 6` stimmt
(6 für `p ≡ 1`, 5 für `p ≡ 2 mod 3`).

§8 ist eine vollständige Liste **notwendiger** Bedingungen nach den bewiesenen Ausschlüssen.
Zwei Ergänzungen:
1. Punkt 4 lässt sich nach §1.1 schärfer fassen: Satz E greift schon, wenn `t ≥ 2d` und
   `W ∖ Π` in höchstens `t − d` Parallelebenen zu `Π` liegt, jede mit weniger als `p` Punkten.
   E1 in der Vandermonde-Form gibt dann `r ≤ d`, also `r + d ≤ 2d ≤ t`. Im Restfall muss W daher
   in **jeder** Richtung mehr als `t − d` Parallelebenen außerhalb jeder Ebene treffen, solange
   keine davon `p` Punkte hat.
2. Punkt 2 und 4 hängen an Satz I, gelten also nur asymptotisch und nicht effektiv (§1.3).

Die Literaturangabe Gács–Sziklai–Szőnyi (`|Z| ≤ 2(p−1)`) habe ich nicht geprüft. Sie wird nicht
gebraucht. Die Schranke wird beim §3-Typ erreicht (gerechnet: `|Z| = 2(p − 1)` auf zwei Geraden
zu je `p − 1`, `p = 5, …, 23`).

---

# Teil 2: Was sich ergibt (vermutet, nicht ausgeführt)

1. **Effektive Fassung von §5.1 über Vinh.** Vinhs Inzidenzschranke über `F_p`,
   `I ≤ |P||L|/p + √(p|P||L|)`, gibt mit `|P| = p` und `|𝓛| ≈ 4t²` grob `I ≲ 4t² + 2pt`.
   Dem steht `I ≳ p²/(2t)` gegenüber. Das scheint ein **effektives** Momentenfenster
   `t = ⌊c√p⌋` mit kleinem `c` zu liefern. Für §5.1 genügt `t ≥ 2d` (Lage B in E3), also würde
   §5.1 mit expliziter Schwelle der Größenordnung `p ≳ d²` (mal `p₀` aus 419) folgen. Für Satz ZL
   reicht das nicht: Dort braucht man `t ≥ 12B_d√p`.
2. **Konzentration als Parallelebenen-Zählung.** Nach §1.6 Punkt 1 genügt für den Restfall eine
   Richtung, in der W außer einer schweren Ebene nur `O_d(1)·√p` Parallelebenen trifft. Vermutung:
   (P3) erzwingt mit den Sekantenbedingungen eine solche Richtung. Fast alle Paare haben dann eine
   Richtung in `Z`. Konflikte sind `O(p^{3/2})`, dagegen gibt es `~p²/2` sichere Paare.
3. **Struktur der Kernmenge Z einer p-Menge.** In allen gerechneten K ist `Z` kollinear
   (Kubik, Kegelschnitt ohne Punkt, Zufallsgraphen, zwei Geraden). Nur beim §3-Typ liegt `Z` auf
   zwei Geraden mit je `p − 1` Punkten. Vermutung: Für eine p-Menge in `PG(2,p)` mit
   `|Z| ≥ c√p` liegt `Z` bis auf `O(√p)` Punkte auf einer Geraden, oder K ist nahe am §3-Typ. Mit
   Satz ZL wäre der Restfall dann geschlossen. Vor einem Beweisversuch sollte die
   Nuklei-Literatur zu q-Mengen geprüft werden (Blokhuis–Wilbrink für (q+1)-Mengen,
   Gács–Sziklai–Szőnyi).

---

```
HANDOVER
branch: claude/admiring-brown-3yneo7 (Basis main @ 631b063)
target: Gegenlese Nachtrag 316 (Dot, St*-Restfall)
files: 1 Doku + 11 Pruefdateien neu (5 .py, run_all.sh, SHA256SUMS, 4 ref) / 0 geaendert / geschuetzte Pfade: leer
verdict: alle Aussagen halten; Satz I und alles daran (5.1, ZL, §8.2/4) nur asymptotisch, nicht effektiv
corrections: Kennzeichnung "nicht effektiv"; Ergaenzungen Translationsinvarianz, Blokhuis-Richtung §3/§5.1
deviations: keine; RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag)
unverified: Nr. 419 (B, uebernommen); Stevens-de Zeeuw Thm 3, Redei, Szoenyi, Blokhuis, Hasse-Weil (Z); Teil 2 Vermutung
repro: sh scripts/fernziel/gegenlese_st_stern_restfall_opus/run_all.sh (ca. 3 min, rc 0)
decision_question: THEOREMS-Zeile fuer 316 mit Vermerk "asymptotisch, nicht effektiv" fuer Satz I/5.1/ZL?
```
