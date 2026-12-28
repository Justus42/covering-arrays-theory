# Gegenlese: Lemma Z, schwere Kerne im Raummodell (Dot, Nachtrag 332)

28.12.2026 · Opus (Anthropic), andere Modellfamilie als der Autor (Dot/OpenAI) ·
Branch `claude/wizardly-planck-jjj5pn`, Basis `main @ 972c9fb`.

Gegenstand: [LEMMA_Z_SCHWERE_KERNE_DOT.md](LEMMA_Z_SCHWERE_KERNE_DOT.md)
(SHA-256 `3df98297…3c20`) und Dots Prüfer
[`scripts/fernziel/lemma_z_schwere_kerne_dot/`](../../scripts/fernziel/lemma_z_schwere_kerne_dot/).
Kontext: THEOREMS Nr. 418, 419, 422, 423, 426;
[LEMMA_Z_KERN_STRUKTUR_OPUS.md](LEMMA_Z_KERN_STRUKTUR_OPUS.md) (Satz B, Lemma X),
[GEGENLESE_ST_STERN_RESTFALL_OPUS.md](GEGENLESE_ST_STERN_RESTFALL_OPUS.md),
[LEMMA_Z_ST_STERN_RESTFALL_DOT.md](LEMMA_Z_ST_STERN_RESTFALL_DOT.md) (Satz P, I, E, (M)).
Eigene Prüfer: [`scripts/fernziel/gegenlese_schwere_kerne_opus/`](../../scripts/fernziel/gegenlese_schwere_kerne_opus/)
(`sh run_all.sh`, etwa 40 s auf einem Kern, Python-Standardbibliothek und C99, feste Seeds,
Referenzen in `ref/` ohne Zeiten, `SHA256SUMS`). `RUN_LOG`, `THEOREMS`, `STATUS` sind unverändert.

Belegarten: **H** = von mir per Hand nachvollzogen, **R** = mit eigenem Programm exakt nachgerechnet
(unabhängig von Dots Code), **P** = nur Schlusskette auf Plausibilität geprüft (Auftrag Punkt 5),
**S** = Standardeingang der algebraischen Geometrie, nicht neu hergeleitet.
Dots Prüfer: `sha256sum -c` 11/11 OK, `sh run.sh` Rückgabe 0, alle fünf Referenzen identisch (2,8 s).
Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff origin/main -- verifiers/` leer.

---

# Teil 1: Urteil

## 1.0 Übersicht

| Aussage (Dot) | Urteil | Belegart |
|---|---|---|
| §1 Definition C_ε (größter Fixpunkt, reihenfolgeunabhängig) | **hält** | H |
| §1.1 Satz KH: Ungleichung (1), gemeinsame sichere Partner, ρ_D(z) ≥ (1−3η)p − O(√p), D_U ⊂ C_ε | **hält** | H, R (Zufallstest der Injektion) |
| §1.2 Kreuzpaare sind Konflikte, max nᵢ ≥ N − 2E/N, Anschluss an Satz E | **hält** | H, R (Zufallstest) |
| §1.2 „keine zwei Dreiergeraden mit gemeinsamem Kernpunkt genügt“ | **hält** | H |
| §1.2/§5.1 p = 17: drei kollineare Viererkomponenten, C_{1/4} leer nach einer Stufe | **hält** | R |
| §2 Satz J, Ungleichung (J), r = 4 ab p ≥ 61 | **hält** | H, R (Jacobi-Beträge, Nebenklassenzahlen) |
| §2.1 Vierstrahlfamilie: für p ≡ 1 mod 4, p ≥ 13 nur p = 17, c = 6, 11 mit affinen Kernpunkten (je 8) | **hält**; Nebenbemerkung zur Beschreibung des Tests | R (direkt bis p = 61, alle c) |
| §3 Satz AK (Büschelrest) | **hält** (Schlusskette) | P, S |
| §4 Radialgleichung (R), Dualbilanz (RD), negative λ erlaubt | **hält** | H |
| §5.2 d = 2: Δ an allen 60 Normalen quadratisch ⇒ Rang 1 ⇒ G zerfällt über F₁₇ | **hält** | R (eigener Vollscan, zwei Zählweisen) |
| §5.3 Zertifikate A, B; Fallunterscheidung; τ_W = d für d = 1, 2 und alle W | **hält mit Präzisierung** (B hat eigenen −8-Punkt) | R (alle Fälle, alle 307 Richtungen) |
| §6.1 Satz AΔ (rationale Identität, Polordnung, Trägerform), Folgerung parallele Geraden | **hält mit Präzisierung** (formaler Logarithmus) | H |
| §6.2 Drei-Strahl-Satz (Fourier, Phasenschranke, Rédei mit p₀) | **hält** | H, R (Rédei-Schritt, p₀) |
| §7 Momenten-Dualität | **hält** (Schlusskette); Gradschranke der dualen Kurve nur skizziert | P, S |
| §0/§8 „allgemeiner Restfall offen, kein Gegenbeispiel-Kandidat“ | **hält** | — |

**Keine Aussage ist falsch.** Zwei Präzisierungen (§1.6 und §1.4 unten) ändern keinen Schluss.
Eine Ergänzung zu §1.2 (Kopplungspunkt liegt immer auf einer Tangente) ist unten hergeleitet und für
Teil 2 wichtig.

Bezeichnungen wie bei Dot: K ⊂ PG(2,p), |K| = p, Z = Z(K), W ⊂ F_p³, |W| = p + d, E Zahl der
Konfliktpaare, E ≤ 6B_d p^{3/2} (Satz P), Momentenfenster (M) bis t = ⌊p^{0,51}⌋ (Satz I) im Restfall.

## 1.1 Satz KH (§1.1)

**Definition.** ρ_D(z) ist monoton in D. Ist M ⊂ Z mit ρ_M(z) > (1−ε)p für alle z ∈ M, so liegt M
induktiv in jeder Stufe Z_j; die Folge fällt und wird stationär. C_ε ist also der größte solche
Fixpunkt. **Hält.**

**Ungleichung (1).** Ist ρ_D(z) ≤ (1−ε)p < p, so gilt für jede Gerade Λ ∋ z mit s = |D ∩ Λ| ≥ 2:
(s−2)² ≤ (s−1)(s−2) ≤ p, also s ≤ 2 + √p. Ein c ∈ U∖g sieht die Punkte von g in paarweise
verschiedenen Richtungen auf der Richtungsgeraden der Ebene (c, g), die z enthält. Keine dieser
Richtungen ist z, weil c ∉ g. Also hat c höchstens 1 + √p sichere und höchstens ηp konfliktbehaftete
Partner auf g, und m ≤ ηp + 1 + √p. Benötigt wird nur U ⊄ g, nicht „U nicht eben“. **Hält.**

**Gemeinsame Partner.** Für c ∈ U∖g, sicher zu a und zu b, sind z₁ = [c−a], z₂ = [c−b] verschieden
(a, b, c nicht kollinear), beide ≠ z (c ∉ g) und liegen in D_U. Die Ebene (a, b, c) hat eine
Richtungsgerade durch z, z₁ und z₂. (z₁, z₂) ist ein geordnetes Paar verschiedener Punkte aus
D ∩ Λ ∖ {z}, und davon gibt es auf Λ genau (s−1)(s−2). Die Zuordnung c ↦ (z₁, z₂) ist injektiv:
c liegt auf a + ⟨z₁⟩ und auf b + ⟨z₂⟩, und diese Geraden sind verschieden, weil sonst z₁ = z₂ = z
wäre. Die Zahl dieser c ist ≥ |U| − m − 2ηp. Mit |U| ≥ p + d − 12B_d√p/η folgt Dots Zeile

    ρ_D(z) ≥ (1−3η)p − (12B_d/η + 1)√p − 1 + d,

und 3η = 3ε/8 < ε gibt den Widerspruch für p ≥ p₀(d, ε). Danach liegt D_U induktiv in jeder Stufe.
**Hält.** Rechnung (R, `kh_lemma.py`): an 3 140 sicheren Paaren in Zufallskonfigurationen
(p = 5, …, 17) sind Injektivität, Kollinearität und #c ≤ ρ_D(z) bestätigt; 48-mal gilt Gleichheit.

**Einordnung (H).** KH mit §1.2 umfasst Satz B (Nr. 426): Ist ρ(z) ≤ p/4 für z ∉ ℓ, so fallen
für ε < 3/4 alle z ∉ ℓ in der ersten Stufe, C_ε ⊂ ℓ ist kollinear, und §1.2 schließt. Beim p = 17-Kern
schließt §1.2 sogar schon mit ε = 3/4 (dann C = Z), denn die drei Komponenten sind kollinear. Die
Abschälung ist dort also gar nicht nötig.

**Schwelle.** p₀ hängt von d und ε ab und ist über Satz I/E nicht effektiv; das sagt Dot selbst.

## 1.2 Dreierkomponenten (§1.2)

**Kreuzpaare.** a hat in U Konfliktgrad ≤ 2E/|U| = O_d(√p), also N = p + O_{d,ε}(√p) sichere
Partner, deren Richtungen in D_U ⊂ C liegen. Liegen [b−a], [c−a] in verschiedenen Komponenten, so
sind sie verschieden und a, b, c nicht kollinear. Wäre (b, c) sicher, so läge [b−c] ∈ D_U ⊂ C als
dritter Punkt auf der Verbindungsgeraden, und die drei Punkte bildeten ein kollineares Tripel in C.
Dann wären die Komponenten verbunden. Also E ≥ Σ_{i<j} nᵢnⱼ = (N² − Σnᵢ²)/2 ≥ (N² − N·max nᵢ)/2 und
max nᵢ ≥ N − 2E/N = N − O_d(√p). Ist diese Komponente kollinear auf ℓ, so liegen a und diese
Partner in a + ℓ̃, und es fehlen O_{d,ε}(√p) Punkte. Satz E greift im Fenster t = ⌊p^{0,51}⌋.
**Hält.** Rechnung (R, `kh_lemma.py`): 5 448 Kreuzpaare in Zufallskonfigurationen mit mehreren
Komponenten, alle Konflikte, sowohl für den Hypergraphen von C als auch für den von D_U.

**Hinreichende Bedingung.** Eine Komponente ist eine Kette von Dreiern mit je einem gemeinsamen
Punkt. Zwei aufeinanderfolgende Dreier auf verschiedenen Geraden schneiden sich genau im gemeinsamen
Punkt, und dieser liegt in C. Ohne solche Paare liegt jede Komponente auf einer Geraden. **Hält.**

**Ergänzung (H, neu, trivial, aber für Teil 2 tragend).** Durch z ∈ Z gehen genau p Tangenten
(je ein K-Punkt) und genau eine K-freie Gerade ℓ_z (Lemma X, Nr. 426). Von zwei verschiedenen
Kerndreiergeraden durch denselben Kernpunkt ist daher **mindestens eine eine Tangente**. Jede
Kopplung, die Dots Zielaussage verhindern müsste, enthält also eine Tangente mit drei Kernpunkten.
Dort greift die Berührordnungsschranke aus Nr. 423 §7 (r(k) > |Z ∩ Λ| − 1). Für p = 17 ist das
bestätigt (R): Von den drei Dreiergeraden ist eine K-frei (die Ferngerade), zwei sind Tangenten im
Ursprung k₀.

**p = 17 (R, `kern_eps.py`, eigener Code).** |Z| = 12, ρ ≡ 6, drei Viererlinien mit Normalen
(1,0,0), (0,1,2), (0,1,15), Schnittpunkte (0,1,8), (0,1,9), (1,0,0) nicht in Z, drei kollineare
Komponenten. Stufen für ε = 1/10, 1/4, 1/2: 12 → 0. Für ε = 3/4: stationär bei 12. **Hält.**

**Eigene Gegenrechnung C_ε für weitere K (R, `kern_eps.py`).** Typ „p−1 kollinear plus eine“
ausgelassen (M₀ ≤ p−2), Z im Graphchart und für jeden K mit nichtleerem C_ε projektiv gegengerechnet.

| Familie | p | K | K mit max ρ > p/4 | Z hat nichtkoll. Dreierkomponente | C_ε ≠ ∅ (ε = 1/10 / 1/4 / 1/2 / 3/4) | davon nichtkollineare Komponente |
|---|---|---|---|---|---|---|
| alle Graphen, f(0)=f(1)=0 | 5 | 104 | 0 | 0 | 0 / 0 / 0 / 0 | 0 |
| alle Graphen, f(0)=f(1)=0 | 7 | 16 764 | 1 344 | **588** | 0 / 0 / 0 / 1 344 | 0 / 0 / 0 / **588** |
| Binome x^k + c x^j | 13 | 669 | 32 | 0 | 14 / 14 / 14 / 32 | 0 |
| Binome | 17 | 1 693 | 22 | 0 | 18 / 18 / 18 / 22 | 0 |
| Binome | 19 | 2 463 | 87 | 0 | 32 / 32 / 70 / 87 | 0 |
| Binome | 23 | 4 639 | 24 | 0 | 24 / 24 / 24 / 24 | 0 |
| Trinome, b, c ≠ 0 | 11 | 8 400 | 30 | 0 | 0 / 0 / 30 / 30 | 0 |
| Trinome, b, c ≠ 0 | 13 | 23 760 | 81 | 0 | 0 / 0 / 0 / 81 | 0 |
| Satz H | 11, 19, 23 | je 1 | 0 | 0 | 0 | 0 |
| p−1 kollinear plus eine | 11, 13, 17 | je 1 | — | 0 | voll (Z), zwei kollineare Komponenten | 0 |

Nichtleeres C_ε heißt in allen Fällen ab p = 11: Z ist kollinear (z. B. x⁷ bei p = 13: sechs
Kernpunkte auf einer Geraden, ρ = 20) oder besteht aus kollinearen Blöcken. Das ist der von §1.2
erledigte Fall. **Nichtkollineare Kopplungen gibt es aber im Kleinen:** Bei p = 7 haben 588 Graphen eine
Dreiecks-Kopplung in Z. Beispiel f = (0,0,0,1,0,2,4): drei Tangenten mit je drei Kernpunkten,
paarweise in Kernpunkten geschnitten, ρ ≤ 4. Für ε ≤ 1/2 werden sie vollständig abgeschält. Das
stützt die Wahl des iterativen Kerns statt einer reinen Geometrieaussage über Z (Teil 2, Punkt 1).

## 1.3 Satz J und die Vierstrahlfamilie (§2)

**Reduktion.** Ein affiner Punkt (x, y), xy ≠ 0 (Basis v, w), liegt genau dann auf der Sekante durch
(a,0), (0,b), wenn x/a + y/b = 1. Mit u = x/a liegt u in der Nebenklasse x·A⁻¹ und 1−u in y·B⁻¹.
u = 0, 1 sind automatisch ausgeschlossen. Die beiden Achsen sind Sekanten, sobald die Nebenklassen
mindestens zwei Punkte haben. **Hält.**

**(J).** Indikator einer Nebenklasse gH: (1/r)Σ_χ χ̄(g)χ(u). Unter N stehen r² Terme: einer mit
Wert p−2; 2(r−1) mit genau einem trivialen Charakter, vom Betrag 1; r−1 mit χψ = 1,
Wert −χ(−1); (r−1)(r−2) mit Betrag √p. Daraus r²N ≥ p − 2 − 3(r−1) − (r−1)(r−2)√p. Für r = 4 gilt
p − 11 > 6√p genau für √p > 3 + √20, also p ≥ 56; die erste Primzahl ≡ 1 mod 4 ist 61. **Hält.**
R (`vierstrahl.py`): |J|² = p bzw. 1 numerisch bestätigt (p = 13, 37, 61, 97; r = 4, 6), und für
r = 3, 4, 6 an 20 Primzahlen bis 409 liegt die exakte kleinste Nebenklassenzahl stets über der Schranke.
Für r = 4 ist (J) ab p = 61 positiv, und dort ist min N ≥ 2.

**Vierstrahlfamilie.** f_c(x)/x = ω(ω² + c), ω = x^j ∈ μ₄. Die Steigungen sind 1+c, −(1+c), i(c−1)
und −i(c−1), und mindestens zwei davon sind verschieden. **Hält.** R (`vierstrahl.py`, direkt über
Steigungsverschiedenheit, ohne (J), alle c): p = 13, 29, 37, 41, 53, 61: kein affiner Kernpunkt;
p = 17: genau c = 6 und c = 11 mit je 8 affinen Kernpunkten. **Bestätigt.**

**Nebenbemerkung zur Beschreibung (kein Fehler).** Im Text heißt es, nur bei p = 29 und 41 würden
„zusätzlich alle Graphen“ enumeriert. `families.py` enumeriert tatsächlich für **alle** p ≤ 61 alle c.
Das ist auch nötig, denn bei p = 13 und 17 hat die Nebenklassentafel ebenfalls Nullen (Dots eigene
Tabelle: min 0). Der Schluss bleibt richtig.

**Anschluss.** Z kollinear ⇒ τ_W = d braucht weiterhin die Restfall-Eingänge (bzw. die Sätze für reiche
Spalten). Dot sagt das. **Hält.**

## 1.4 Satz AΔ und Drei-Strahl-Satz (§6)

**AΔ, rationale Identität (H).** Die Ableitungen D_i = (γ·a_i)∂_T + γ·∂_u mit γ ⊥ V_i töten L_w für
w ∈ A_i. Für x ∉ A_i gibt es ein γ mit γ·(x − a_i) ≠ 0. Formel (6.1) ist die übliche Iteration; (s−1)! ≠ 0,
weil s < p. Daraus D log R = D log Q. **Präzisierung:** „log“ sollte man als logarithmische Ableitung
lesen. D₁R/R − D₁G/G hat als Koeffizienten von T^{−n−1} Ausdrücke in den Potenzsummen bis zur Ordnung
n + 1, und zwar über γ·∂_u P_{n+1}/(n+1). Gleichheit bis T^{−t−1} braucht n + 1 ≤ t < p − 1. Das ist
erfüllt. Die übrigen konstanten D_i senken die Ordnung am Unendlichen nicht. Nenner G^sQ^s,
T-Grad ≤ s(d+r) ≤ t ⇒ Identität. **Hält.**

**Polordnung (H).** In D log Q hat L_x genau einen Pol der Ordnung s mit Koeffizient ≠ 0. Daraus folgt
L_x | G und, weil die L_x verschieden sind, Q | G. Bei G₀ ist der Hauptteil μ(−1)^{s−1}(s−1)!ΠD_iF/F^s.
Wäre D_iF ≠ 0 für alle i wählbar, so teilte F das Produkt nicht, denn F ist irreduzibel und die Faktoren
haben kleineren Grad. **Hält.**

**Trägerform (H).** Die Invarianten der Ableitungen sind T − u(a_i) und u(v_{ij}). Bei deg F < p hängt F
nur von ihnen ab. Bei Geraden zerfällt die binäre Form linear, monisch in T, und die Wurzeln liegen auf
A_i. Rationalität: Jede Wurzel liegt an drei unabhängigen Sekantennormalen in F_p. **Hält.**
**Folgerung parallele Geraden (H):** Vandermonde der Ordnung 0..t über höchstens s + r + d Werte; die
Differenzen k_c·p sind ≥ 0 und summieren sich zu p. Also trägt eine Niveauebene ≥ p Punkte. **Hält.**

**Drei-Strahl (H).** Nach AΔ ist μ auf den Geraden getragen. μ(0) = 1, denn eine sichere Richtung
liegt in keiner Sekantenebene. (6.2) und (6.3) gelten an jeder Sekantennormalen. Zwei Kreise mit
verschiedenen Mittelpunkten (0 und −a, a ≠ 0) schneiden sich höchstens zweimal, also nimmt jedes
Phasenverhältnis höchstens zwei Werte an. Λ = v_iv_j enthält höchstens einen K-Punkt.
Rédei-Schritt mit p₀ = −ΣK_aff: In jeder unbestimmten Richtung fehlt genau der Wert −Σ, und p₀
trägt ihn. K_aff ∪ {p₀} ist eine nicht kollineare p-Menge mit denselben bestimmten Richtungen. Also gibt
es ≥ (p+3)/2 Sekantenpunkte auf Λ. Bei Ordnung h ≥ 4 liegen höchstens 2(p−1)/h ≤ (p−1)/2 Verhältnisse
in zwei Nebenklassen, ein Widerspruch. Das Spektrum liegt also in Ordnung 1, 2, 3, und die f_i sind auf
Nebenklassen vom Index gcd(6, p−1) konstant. Mit p > 6d + 1 folgt μ ≥ 0. **Hält.**
R (`dreistrahl.py`, alle Binome und je 400 Zufallsgraphen, p = 11, 13, 17): An 3 493 Geraden durch
zwei Kernpunkte gilt |K ∩ Λ| ≤ 1 und #Sekantenpunkte ≥ (p+3)/2, und zwar scharf: Minimum 7, 8, 10. An
1 761 Tangenten-Λ ergänzt p₀ in allen 8 201 unbestimmten Richtungen den fehlenden Wert, und p₀ ∉ K_aff.
Gegenprobe Typ p−1 kollinear plus eine: nur 2 Sekantenpunkte; Dot schließt diesen Typ zu Recht aus.

## 1.5 Satz AK (§3) und Momenten-Dualität (§7): Schlusskette

**§3 (P, S).** 3.1 ist exakt: Ein Basispolynom F(X − w_k) ist auf U nur bei Konfliktpartnern von w_k
ungleich null, denn sichere Richtungen liegen in D_U ⊂ C ⊂ V(F) und F(0) = 0. Die Vereinigung der
Träger hat O_{b,d}(√p) Punkte. Das Translatenargument und der Ebenenfall stimmen: Ist v ∉ Π, überdeckt
Π − v eine dichte Richtungsmenge. Bézout für zwei teilerfremde Flächen und der irreduzible Abschluss des
Differenzbilds sind Standard (S). Das Tangentenlemma 3.2 ist richtig: Seltsame Kurven brauchen
Grad ≥ p, hier ist deg < p. Auch die Differentiation von f(y − y′) = 0 längs Y ist richtig. Die
Zentrenschranke (deg f)³ ist nur skizziert, gebraucht wird aber nur O_b(1). 3.3: Nichtlineares Y ⇒
Ebene Π ⇒ höchstens O_b(1) Ausnahmen; lineares Y ⇒ sichere Richtung z ∈ C, Büschel. Die Kette ist
geschlossen. **Hält** (Plausibilität).

**§7 (P, S).** 7.1: Für jede Monomialableitung gilt (6.1). Daraus H(∂)log R = 0 und mit ds ≤ t
H(∂)log G = 0, und der Hauptpol liefert (7.1). Das Dimensionsargument ist richtig: C(s+2, 2) > p + d,
weil s/√p → ∞. Es braucht **keine** Reflexivität der dualen Varietät, nur „Ableitung ≡ 0 mod F ⇒ ≡ 0“
bei Grad < p. Das ist wichtig in Charakteristik p und hier richtig gemacht. Die Gradschranke der dualen
Kurve (d(d−1) bzw. d³) ist nur skizziert (S); gebraucht wird nur O_d(1). 7.2: Das
Interpolationsargument stimmt, m > s − h₀ = Ω(p^{0,51}). 7.3: Cauchy–Schwarz-Rechnung,
I₀ ≤ 2|Z| und N ≤ 2|Z|/k geprüft. Es gibt O_d(p/m) gute Zentren gegen p − O(p^{0,99}), also ist Y planar,
und (7.3) gilt. Bereich L ≥ p^{5/3+δ}: t ≈ L/p und E = O(p³/L + p) = o(t²). Geprüft. **Hält**
(Plausibilität). Dot behauptet richtig nur eine Zerfallsreduktion, keinen Abschluss.

## 1.6 Der Fall p = 17 (§§4–5)

**(R) und (RD) (H).** Die Klasse durch x zur Sekante L hat μ-Gewicht 1. Daraus
Σ_{P∈Λ} n_P = 1 − 1_W(x) + #{i : z_i = x} + #{z_i ≠ x : [z_i − x] ∈ Λ}, das ist (R) mit
a = #{i : z_i = x} − 1_W(x). Gewichtet summiert ergibt sich (RD) mit n_P ≥ 0 und Σn_P = p + d − 1_W(x).
Weil (R) eine Gleichung ist, sind negative λ zulässig. **Hält.** μ ≥ 0 ⇒ μ ist Indikator von p Punkten
mit Gewicht 1 je Klasse ⇒ konfliktfrei ⇒ τ = d. **Hält.**

**§5.1 (R, `p17_zert.py`, eigener Code).** 60 Sekanten (48 × 2, 8 × 4, 4 × 5), m_k = 9 für 16 Punkte und
4 für k₀ = (1,0,0). Σ C(|L∩K|, 2) = 136 = C(17, 2). **Hält.**

**§5.2 (R, `quadrik17.c`, eigener Code, eigene Normalen).** Ich durchlaufe alle 17⁶ − 1
Koeffizientenvektoren ohne projektive Normierung und zähle auf zwei Wegen. (i) Direkt: Die Werte an
allen 60 Normalen sind Quadrate (0 eingeschlossen). Ergebnis: 2 456 Vektoren, alle Rang 1, Rang 2 und
3 null. 2 456 = 307 · 8 sind genau die c·l² mit c ∈ □. (ii) Dots Kriterium „einheitlicher Charakter“,
projektiv als Anzahl/16: 307 Klassen, alle Rang 1. Kontrolle mit den Normalen (1,1,7), (1,1,12) wie bei
Dot: 840 430 Klassen, davon 49 419 Rang 2 und 790 704 Rang 3, zusammen 840 123. Das stimmt mit Dot
überein. Der Rang-1-Schluss (c·l², eine Normale mit l ≠ 0, also c Quadrat, also G = (T + a/2)² −
(√c·l/2)² zerfällt über F₁₇) **hält**. Dots Satz „unabhängig erzeugte 60 Normalen“ ist zu stark: Sie
stammen aus Dots eigenem geometry.py. Hier sind sie jetzt wirklich unabhängig erzeugt.

**§5.3 Zertifikate (R).** Σλ = 40 und c = 4 für A und B. Beide Lastverteilungen sind exakt
{−8: 1, −1: 16, 0: 46, 1: 32, 2: 68, 4: 144}. A: h(k₀) = −8, sonst ≥ −1. **Präzisierung zu B:**
h_B(k₀) = 0, aber B hat einen eigenen Punkt mit h = −8, nämlich (0,1,9). Dort schneiden sich die vier
negativ gewichteten Vierer. Die acht Vierersekanten zerfallen in je vier durch (0,1,8) und (0,1,9),
zwei der Schnittpunkte der Kerngeraden. Der Beweis bleibt richtig, denn für P ≠ k₀ wird A benutzt.
Das gespiegelte Zertifikat B′ (−2 auf den vier Vierern durch (0,1,8)) wirkt ebenso.

**Fallunterscheidung (R, vollständig).** Ich zähle jeden negativen Punkt x (Vielfachheit m_x, 1_W(x),
a = m_x − 1_W(x) ≥ 1) und jede Lage der übrigen Geister (alle 307 Richtungen) auf, jeweils mit dem
besseren Zertifikat. Kleinster Überschuss LHS − RHS:

| d | (m_x, 1_W(x)) | Überschuss mit {A, B} | A allein | B allein |
|---|---|---|---|---|
| 1 | (1, 0) | 8 | 8 | 8 |
| 2 | (1, 0) + ein Geist | 4 | **−4** (Richtung k₀) | **−4** (Richtung (0,1,9)) |
| 2 | (2, 0) | 44 | 44 | 44 |
| 2 | (2, 1) | 8 | 8 | 8 |

Alle Überschüsse sind > 0, die Fälle sind vollständig, und beide Zertifikate werden gebraucht.
**Die Aussage τ_W = d für d = 1, 2 und alle W an diesem K hält.**
**Gegenprobe d = 3 (nur zur Grenze):** Selbst mit A, B, B′ und unter Annahme linearen Zerfalls bleiben
225 von 94 249 Lagen (P₁, P₂) mit Überschuss 0 (Fall m_x = 1, x ∉ W; schlechteste Lage zweimal
(0,0,1) ∈ Z). Dots „d = 3 nicht entschieden“ ist also richtig und nicht nur eine Frage des Aufwands.

---

# Teil 2: Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Die Kopplung ist ein Tangentenphänomen, und der ρ-Preis muss sie tragen.** Nach der Ergänzung
   in 1.2 enthält jede nichtkollineare Kopplung in C_ε eine Tangente Λ an k ∈ K mit ≥ 3 Kernpunkten,
   mit Berührordnung r(k) ≥ |Z ∩ Λ| (Nr. 423 §7). Bei p = 7 gibt es solche Kopplungen in Z (588
   Dreiecke aus drei Tangenten), bei ρ ≤ 4 werden sie aber abgeschält. Ab p = 11 gibt es in den rund 41 600
   Familien-K der Tabelle keine. Vermutung: ρ_{C}(z) > (1−ε)p erzwingt Σ_Λ r(k_Λ)² ≫ p über die Tangenten durch z.
   Das heißt hohe Berührordnung an vielen K-Punkten zugleich. Über die Hermite-Bedingungen von
   H_{a,c} (Nr. 423 §7) sollte das nur der Typ „p−1 kollinear plus eine“ leisten. Erster Test: dieselbe
   Abschälung für alle Graphen bei p = 11 (11⁹ ≈ 2,4·10⁹, mit Symmetrie reduzierbar) oder gezielt für
   Graphen mit zwei Tangenten hoher Ordnung.

2. **(RD) mit Kastenschranken und Ganzzahligkeit.** (G) und e(P) ≤ B_d geben zusätzlich n_P ≤ d + 1 für
   Sekantenrichtungen P, n_P ≤ 1 für P ∈ K (0, falls x ∈ W), n_P ∈ Z≥0. Nur Z-Richtungen bleiben
   unbeschränkt. Die zugehörige Dualbilanz hat mehr Spielraum als Dots reines Maximum c. Weil |Z| ≤
   2(p−1) klein gegen die Sekantenpunkte ist, könnte eine allgemeine Gewichtsfamilie entstehen. Prüfstein:
   die bei p = 17, d = 3 verbleibenden 225 Lagen. Dort liegen die schlechtesten Geister in Z-Richtung,
   die Kasten helfen also nur, wenn n_P auf Z anders gebunden wird. Danach mit G zerfallend nach Sekantentypen
   gruppieren, wie Dot vorschlägt.

3. **Vier Strahlen: Parseval statt Kreisgeometrie.** Für k ≥ 4 aktive Strahlen gilt
   Σ_{u ∈ Sek} |Σ_i F_i χ(u(v_i))|² = 0. Ausmultipliziert reicht für das Verschwinden aller F_i(χ),
   dass die Charaktersummen Σ_{u ∈ Sek} χ(u(v_i)/u(v_j)) für i ≠ j klein gegen |Sek|/(k−1) sind. Vermutet
   wird also eine gleichverteilte Rédei-Aussage: Die Sekantenpunkte auf einer Geraden durch zwei sichere
   Richtungen liegen nicht gehäuft in wenigen Nebenklassen fester kleiner Ordnung. Die (p+3)/2-Schranke
   gibt nur die Trägergröße, nicht die Verteilung. Das wäre der direkte Weg vom Drei-Strahl-Satz zum
   Büschelrest aus §3.

---

## Reproduzierbarkeit

`sh scripts/fernziel/gegenlese_schwere_kerne_opus/run_all.sh` (Rückgabe 0, „Alle 7 Referenzvergleiche
OK.“, etwa 40 s). Inhalt: `p17_zert.py` (Sekanten, Normalen, Zertifikate, vollständige
(RD)-Fallanalyse d ≤ 2, Gegenproben, d = 3), `quadrik17.c` (Vollscan 17⁶ − 1, zwei Zählweisen,
Kontrolle), `kern_eps.py` (C_ε und Dreierkomponenten für die Familien der Tabelle, p = 17 nachgerechnet),
`kh_lemma.py` (Zufallstests §1.1/§1.2, feste Seeds), `vierstrahl.py` (Vierstrahlfamilie direkt, (J),
Jacobi-Beträge), `dreistrahl.py` (Rédei-Schritt mit p₀). Kein Code aus Dots Prüfer übernommen;
übernommen sind nur die zu prüfenden Daten (K, Zertifikatsvorschrift, Kontrollnormalen).

```
HANDOVER
branch: claude/wizardly-planck-jjj5pn (Basis main @ 972c9fb)
commit: siehe PR
target: Gegenlese Nachtrag 332 (Dot, LEMMA_Z_SCHWERE_KERNE_DOT.md), Lemma Z Raummodell Korang 3
live_record: unveraendert (keine Arrays)
run_log_last3: nicht angefasst (Auftrag)
gate_status: verifiers 3/3 OK, git diff origin/main -- verifiers/ leer; Dots Pruefer 11/11 SHA, 5/5 ref
files: 1 Doku + 6 Pruefer + run_all.sh + SHA256SUMS + 7 ref neu / 0 geaendert / geschuetzte Pfade: leer
verdict: keine Aussage falsch; KH, Dreierkomponenten, Satz J, Vierstrahlfamilie, p=17 (d=1,2), AΔ, Drei-Strahl halten; AK, §7 Schlusskette plausibel
corrections: B hat eigenen -8-Punkt (0,1,9) (Beweis unberuehrt); log als log. Ableitung lesen (n+1<=t<p-1); Testbeschreibung §2.1 (alle Graphen fuer alle p<=61); "unabhaengige Normalen" waren Dots eigene
deviations: keine; §§3,7 nur Schlusskette (Auftrag); RUN_LOG/THEOREMS/STATUS nicht angefasst
unverified: §3 Zentrenschranke (deg f)^3 und §7 Gradschranke der dualen Kurve nur skizziert (S, nur O(1) gebraucht); Satz I/E-Schwellen nicht effektiv; Teil 2 vermutet
repro: sh scripts/fernziel/gegenlese_schwere_kerne_opus/run_all.sh (rc 0, 7/7 ref, ca. 40 s); SHA256SUMS im Ordner
decision_question: Nr. 332 als B (Fremdgegenlese) fuer §§1,2,5,6 abnehmen, §§3,7 als B mit Vermerk "Standardeingaenge"? Naechster Auftrag Teil 2 Punkt 1 (Tangentenkopplung)?
```
