# Lemma Z, Korang 3 – der nichtkollineare, dreier-gekoppelte Endkern (Opus)

29.12.2026 · Opus (Anthropic) · Branch `claude/gifted-ritchie-57z4uk`, Basis `main @ d997fff`.

Auftrag: den letzten offenen Fall aus THEOREMS Nr. 431 präzise fassen, einen Ausschluss versuchen,
kleine Fälle rechnen. Gelesen: Nr. 418–426, 431;
[LEMMA_Z_SCHWERE_KERNE_DOT.md](LEMMA_Z_SCHWERE_KERNE_DOT.md),
[GEGENLESE_SCHWERE_KERNE_OPUS.md](GEGENLESE_SCHWERE_KERNE_OPUS.md),
[LEMMA_Z_KERN_STRUKTUR_OPUS.md](LEMMA_Z_KERN_STRUKTUR_OPUS.md),
[LEMMA_Z_ST_STERN_RESTFALL_DOT.md](LEMMA_Z_ST_STERN_RESTFALL_DOT.md) §7.
Skripte: [`scripts/fernziel/lemma_z_endkern/`](../../scripts/fernziel/lemma_z_endkern/).
`RUN_LOG`, `THEOREMS`, `STATUS` sind nicht angefasst (Auftrag).

Belegarten: **H** = Handbeweis hier (nicht gegengelesen), **R** = vollständige exakte Rechnung mit
Gegenprobe, **E** = Eingang aus dem Repo (Nr. 423, 426, 431, mit deren Belegart B), **S** = klassischer
Literatursatz (Rédei, Lovász–Schrijver), **V** = Vermutung.

---

## 0. Ergebnis zuerst

**Der Endkern ist nicht allgemein ausgeschlossen.** Er ist aber deutlich enger gefasst als in Nr. 431,
und in den gerechneten Fällen tritt er nicht auf.

| Nr. | Aussage | Belegart | Geltung |
|---|---|---|---|
| 1 | **Satz BH (beschränktes Büschel).** Liegt jeder Punkt von C_ε(Z) auf höchstens h₀ ≤ p^{1/8}/2 Geraden mit je ≥ 3 Punkten von C_ε(Z), so ist τ_W = d. Das schließt jeden Endkern mit beschränkter Kopplung, insbesondere jedes endliche Gitter oder Netz aus gekoppelten Dreiern. Nr. 431 §1.2 ist der Fall h₀ = 1. | H (Eingänge E: P, I, E, KH, Lemma X) | Restfall von Nr. 423/431, festes d, p ≥ p₀(d, ε) |
| 2 | **Präzise Restklasse (Satz R).** Ein Gegenbeispiel braucht einen **Sternpunkt**: z* ∈ C_ε(Z) auf mehr als p^{1/8}/2 schweren C_ε-Geraden. Davon sind alle bis auf höchstens eine Tangenten an verschiedene K-Punkte. Dazu kommt: Die sicheren Richtungen nach O(√p) Löschungen liegen in **einer** zusammenhängenden Komponente, und jede von zwei schwach belasteten W-Punkten realisierte Richtung ist Kopplungspunkt (liegt auf ≥ 2 schweren Geraden). | H | wie 1 |
| 3 | **Kleinste nichtkollineare Komponente:** der **Doppeldreier**, 5 Punkte (zwei Dreiergeraden durch einen gemeinsamen Kernpunkt), mindestens eine davon Tangente. Er kommt wirklich vor: Für p = 11, 13, 17, 19 gibt es K mit Z = genau diesem Doppeldreier. Im iterativen Kern C_ε hat jede nichtkollineare Komponente aber ≥ 2 + 2√((1−ε)p) Punkte (scharf bis auf O(1): das Kreuz). | H; R | Konfiguration allgemein; Beispiele p = 11–19 |
| 4 | **Satz N (Nichtexistenz, gerechnet).** Für p ∈ {11, 13, 17, 19} und **jede** nicht kollineare p-Menge K ⊂ PG(2,p) gilt: Hat Z(K) einen Doppeldreier, so ist \|Z\| ≤ 6, jede schwere Kerngerade trägt genau 3 Kernpunkte, kein Kernpunkt liegt auf mehr als 2 schweren Geraden, und ρ_Z ≤ 4. Folglich hat C_ε(Z(K)) für **jedes** ε ≤ 1 − 2/p nur kollineare Komponenten. **Es gibt dort keine Schicht mit nichtkollinearem Endkern.** Bei p = 7 gibt es solche K (C_{3/4} ≠ ∅, 6 Punkte). Bei p = 23 nur der Fall „freie Gerade plus Tangente“ gerechnet, gleiches Bild (§5.4). | R (vollständige Suche, zweiter Suchweg, Vollaufzählung p = 7) | p = 7, 11, 13, 17, 19; p = 23 teilweise |
| 5 | Momente/AΔ, Jacobi-Summen für allgemeinere Träger: kein Ausschluss des Sternkerns (Gründe in §4). | — | — |
| 6 | **Vermutung D:** Für p ≥ 11 erzwingt ein Doppeldreier \|Z\| ≤ 6. Schon die viel schwächere Form „kein Kernpunkt liegt auf mehr als p^{1/8}/2 schweren Kerngeraden“ schließt mit Satz BH den Restfall von Nr. 431 und damit (St\*) im Raummodell Korang 3 für festes d. | V (gestützt durch Satz N) | — |

**Kein Gegenbeispiel-Kandidat** zu (St\*) gefunden.

---

## 1. Notation und Eingänge

Wie in Nr. 423/431: K ⊂ PG(2,p), \|K\| = p, spannend; S = Sekanten; Z = Z(K) Punkte auf keiner Sekante
(die Nuklei von K). W ⊂ F_p³, \|W\| = p + d, (B) und (G). Ein Paar w, w′ heißt **sicher**, wenn
[w′ − w] ∈ Z, sonst Konflikt. E = Zahl der Konfliktpaare, deg(w) = Zahl der Konfliktpartner von w.
**Restfall:** keine reiche Spalte, K nicht vom Typ „p − 1 kollinear plus eine“, (M) bis t = ⌊p^{0,51}⌋.
Eine Gerade Λ ⊂ PG(2,p) heißt **schwer** bezüglich D ⊂ Z, wenn \|Λ ∩ D\| ≥ 3; H_D(z) = Menge der
schweren D-Geraden durch z. ρ_D(z) = Σ_{Λ∋z} (\|Λ∩D\| − 1)(\|Λ∩D\| − 2). C_ε = C_ε(Z) iterativer Kern
(Nr. 431 §1).

Benutzte Eingänge (E):

* **P** (Nr. 423): E ≤ 6B_d p^{3/2}, B_d = C(d+1, 2).
* **E** (Nr. 423 mit 419): Liegen alle bis auf r Punkte von W in einer affinen Ebene und r + d ≤ t, so τ_W = d.
* **KH** (Nr. 431 §1.1): Ist τ_W > d, U = {w : deg(w) ≤ ηp}, η = ε/8, so \|W∖U\| ≤ (12B_d/η)√p und
  D_U ⊂ C_ε (D_U = Richtungen sicherer Paare in U).
* **Lemma X** (Nr. 426) und Tangentenfassung (Nr. 431 §6.2, Ergänzung mit p₀ = −ΣK_aff, gegengelesen):
  Im Restfall trägt jede Gerade höchstens (p−1)/2 Punkte von Z. (Freie Gerade: nicht bestimmte Richtungen
  einer p-Menge; Tangente an k: nicht bestimmte Richtungen von (K∖{k}) ∪ {p₀}; Rédei–Lovász–Schrijver
  (S): eine nicht kollineare affine p-Menge bestimmt ≥ (p+3)/2 Richtungen.) Nachgerechnet (R,
  `zgerade.py`): p = 11–19, alle Binome und 300 Zufallsgraphen je p, Gleichheit bei x^{(p+1)/2},
  Gegenprobe Typ p−1 plus eine: p − 1 Kernpunkte auf einer Geraden.
* **Kopplungslemma** (Gegenlese Nr. 431, 1.2): Durch z ∈ Z gehen p Tangenten (je ein K-Punkt) und genau
  eine K-freie Gerade ℓ_z. Von zwei schweren Geraden durch z ist also mindestens eine eine Tangente.

---

## 2. Die Restklasse nach Nr. 431, präzise

### 2.1 Lemma A (Autarkie der Komponenten) — H

*Für D ⊂ Z und eine Komponente Γ des Dreier-Hypergraphen von D gilt ρ_D(z) = ρ_Γ(z) für alle z ∈ Γ.
Insbesondere ist jede Komponente von C_ε selbst ein Fixpunkt der Abschälung, und C_ε ist die disjunkte
Vereinigung solcher autarken Komponenten.*

Beweis: Zu ρ_D(z) tragen nur Geraden Λ ∋ z mit \|Λ∩D\| ≥ 3 bei. Jeder Punkt einer solchen Geraden liegt
mit z in einem Dreier, also in Γ. Daher Λ ∩ D = Λ ∩ Γ. ∎

### 2.2 Lemma 1K (eine Komponente) — H

*Sei η < 1/4, p groß, U wie in KH. Dann liegt D_U in **einer** Komponente des Dreier-Hypergraphen von
D_U selbst (also auch in einer Komponente von C_ε).*

Beweis. (i) Fest a ∈ U, sichere Partner b, c ∈ U. Es gibt w ∈ U∖{a,b,c}, das zu a, b und c sicher ist,
denn \|U\| − 4 − 3ηp > 0. Liegt w nicht auf ab, so sind [b−a], [w−a], [w−b] drei verschiedene Punkte von
D_U auf der Richtungsgeraden der Ebene (a, b, w), also ein Dreier. Liegt w auf ab, ist [w−a] = [b−a].
In beiden Fällen ist [w−a] in der Komponente von [b−a], ebenso in der von [c−a]. Alle sicheren
Richtungen an a liegen also in einer Komponente Γ(a).
(ii) Für a, a′ ∈ U gibt es einen gemeinsamen sicheren Partner w (\|U\| − 2 − 2ηp > 0). [w−a] ∈ Γ(a) und
[w−a′] ∈ Γ(a′) sind beide sichere Richtungen an w, also Γ(a) = Γ(w) = Γ(a′). ∎

Das verschärft Nr. 431 §1.2 („eine groß belegte Komponente“) zu „alle realisierten sicheren Richtungen
in einer Komponente“, ohne zusätzliche Löschung.

### 2.3 Der Doppeldreier und die Größe im Kern — H

Eine Komponente ist genau dann nicht kollinear, wenn sie zwei Dreier auf verschiedenen Geraden mit
gemeinsamem Punkt enthält (Weg entlang der Dreier; beim ersten Geradenwechsel teilen zwei
aufeinanderfolgende Dreier genau einen Punkt). Die **kleinste nichtkollineare Komponente** ist daher der
**Doppeldreier**: ein Kopplungspunkt z₀ und zwei Geraden durch z₀ mit je zwei weiteren Punkten, 5 Punkte.
Nach dem Kopplungslemma ist mindestens eine der beiden Geraden eine Tangente. Er kommt wirklich als
ganzes Z vor (R, §5):

* p = 11, f = (0, 0, 8, 8, 9, 5, 5, 8, 0, 2, 1) (Werte f(0), …, f(10), K = {(1, x, f(x))}):
  Z = {(0:0:1), (1:0:1), (1:0:2), (1:1:3), (1:1:7)}, zwei Tangenten x = 0 (an (1:0:0)) und x = 1 (an (1:1:0)).
* p = 19, f = (0, 2, 4, 18, 12, 9, 5, 13, 15, 6, 1, 14, 17, 3, 8, 7, 11, 10, 16):
  Z = {(0:0:1), (1:0:1), (1:0:2), (0:1:0), (0:1:1)}, Tangente x = 0 und die freie Ferngerade.

Im **iterativen Kern** ist der Doppeldreier allein nicht lebensfähig (seine Endpunkte haben ρ = 2).
Allgemein:

**Lemma S (Größe).** *Ist Γ ⊂ PG(2,p) nicht kollinear und ρ_Γ(z) > θ für alle z ∈ Γ, so ist
\|Γ\| ≥ 2 + 2√θ.* Für C_ε: θ = (1−ε)p.

Beweis: s = größte Zahl von Γ-Punkten auf einer Geraden ℓ, w ∈ Γ∖ℓ. Jede Gerade Λ ∋ w trifft ℓ höchstens
einmal, trägt also ≥ s_Λ − 2 Punkte von Γ∖(ℓ ∪ {w}), und diese Mengen sind für verschiedene Λ disjunkt.
Mit (s_Λ − 1)(s_Λ − 2) ≤ (s − 1)(s_Λ − 2) folgt θ < ρ(w) ≤ (s−1)(\|Γ∖ℓ\| − 1). Also
\|Γ\| ≥ s + 1 + θ/(s−1) ≥ 2 + 2√θ. ∎ Scharf bis auf O(1) ist das **Kreuz**: zwei Geraden durch einen Punkt
mit je s Punkten, (s−1)(s−2) > θ.

### 2.4 Satz R (Restklasse) — H, mit Satz BH aus §3

*Im Restfall, festes d, ε ∈ (0,1), p ≥ p₀(d, ε). Hat eine W-Schicht τ_W > d, so gilt mit U aus KH:*

1. *D_U ⊂ C_ε, ρ_{D_U}(z) > (1−ε)p für alle z ∈ D_U (KH), D_U ist nicht kollinear und liegt in einer
   Komponente des Dreier-Hypergraphen von D_U (Lemma 1K, Nr. 431 §1.2).*
2. *(**Doppelschwer**) Jede Richtung z = [b−a], die ein sicheres Paar mit deg(a), deg(b) ≤ λ√p
   realisiert (λ = p^{0,005}), liegt auf mindestens zwei schweren D_U-Geraden, davon mindestens eine
   Tangente.* (§3.4)
3. *(**Sternpunkt**) Es gibt z\* ∈ C_ε, das auf mehr als p^{1/8}/2 Geraden mit je ≥ 3 Punkten von C_ε
   liegt (Satz BH). Alle bis auf höchstens eine (ℓ_{z\*}) sind Tangenten an paarweise verschiedene
   K-Punkte. Im Graphchart von z\* sind das mehr als p^{1/8}/2 − 1 Vertikalen mit je ≥ 2 affinen Nuklei,
   also Berührordnung r ≥ 3 an diesen Stellen (Nr. 423 §7: höchstens r − 1 Nuklei je Vertikale).*

Ein Gegenbeispiel muss **alle drei** Punkte zugleich erfüllen. Gegenüber Nr. 431 („eine nichtkollineare
Komponente“) ist neu: Kopplung allein genügt nicht, es braucht unbeschränkt viele schwere Geraden durch
einen Kernpunkt.

---

## 3. Satz BH (beschränktes Büschel) — H

**Satz BH.** *Restfall, festes d und ε, p ≥ p₀(d, ε). Liegt jeder Punkt von C_ε(Z) auf höchstens
h₀ ≤ p^{1/8}/2 Geraden mit je mindestens drei Punkten von C_ε(Z), so ist τ_W = d für jede W-Schicht.*

Die Voraussetzung betrifft nur K. Sie gilt zum Beispiel, wenn C_ε ein endliches Netz, Gitter oder eine
Vereinigung beschränkt vieler Geraden ist, für jede Komponentenstruktur.

Wir nehmen τ_W > d an und benutzen U aus KH. Setze λ = p^{0,005}, „gut“ = deg(w) ≤ λ√p, G = gute Punkte.
Nach P ist \|W∖G\| ≤ 2E/(λ√p) ≤ 12B_d p^{0,995} = o(p), und G ⊂ U. Für gute a, b, c ist die Zahl der
Punkte, die zu einem von ihnen im Konflikt stehen, ≤ 3λ√p = 3p^{0,505} = o(t). Schwer heißt im Folgenden
schwer bezüglich C_ε.

### 3.1 Büschellemma

*Seien a, b ∈ G sicher, z = [b−a], g = ab. Jeder Punkt c ∈ U∖g, der zu a und b sicher ist, liegt in einer
Ebene g + Λ̂ mit Λ ∈ H(z) (Λ̂ der zu Λ gehörige 2-dimensionale Richtungsraum).*

Beweis: a, b, c nicht kollinear; [b−a], [c−a], [c−b] sind drei verschiedene Punkte von D_U ⊂ C_ε auf der
Richtungsgeraden Λ der Ebene (a, b, c). Also Λ ∈ H(z), und c ∈ a + Λ̂ = g + Λ̂. ∎

Ausnahmen: Punkte im Konflikt mit a oder b (≤ 2λ√p) und W∖U (O(√p)).

### 3.2 Lemma G (lange Geraden)

*Im Restfall trägt jede affine Gerade m höchstens (p−1)/2 + ηp + 1 Punkte von W, außer U ⊂ m; im
zweiten Fall ist \|W∖m\| = O(√p), und eine Ebene durch m erfüllt Satz E.*

Beweis: c ∈ U∖m ist zu mindestens \|W∩m\| − ηp Punkten x ∈ m sicher. Die Richtungen [x − c] sind
paarweise verschieden (c ∉ m), liegen in Z und auf der Richtungsgeraden der Ebene (c, m). Nach Lemma X
sind es höchstens (p−1)/2. ∎

### 3.3 Beweis von Satz BH

Für gutes a sei S_a die Menge der zu a sicheren guten Punkte, \|S_a\| ≥ \|G\| − 1 − λ√p. Zwei Fälle.

**Fall A:** S_a liegt in keiner Ebene durch a. Dann gibt es b, b′ ∈ S_a, nicht kollinear mit a, und
b″ ∈ S_a außerhalb der Ebene (a, b, b′). Ein Punkt c ∈ W, der zu a, b, b′ sicher ist und in U liegt,
liegt nach 3.1 auf g = ab, auf g′ = ab′, oder in π ∩ π′ mit π = g + Λ̂ (Λ ∈ H(z)), π′ = g′ + Λ̂′
(Λ′ ∈ H(z′)). Beide Ebenen enthalten a. Sind sie gleich, ist es die Ebene (a, b, b′); sonst ist π ∩ π′
eine Gerade durch a. Also

    W ⊂ Ebene(a,b,b′) ∪ L₁ ∪ X₁,

L₁ = höchstens h₀² + 2 Geraden durch a, \|X₁\| ≤ 3λ√p + O(√p). Ebenso mit b″ statt b′:
W ⊂ Ebene(a,b,b″) ∪ L₂ ∪ X₂. Die beiden Ebenen schneiden sich in ab ⊂ L₁. Also liegt W bis auf
\|X₁ ∪ X₂\| ≤ 6λ√p + O(√p) Punkte auf h₁ ≤ 2h₀² + 4 Geraden durch a.

**Fall B:** S_a ⊂ Π für eine Ebene Π durch a. Dann \|W∖Π\| ≤ \|W∖G\| + λ√p = o(p), also
\|G ∩ Π\| ≥ p − o(p).

*Gibt es ein gutes a in Fall B:* Für gutes a₁ ∈ Π hat S_{a₁} ∩ Π mindestens p − o(p) Punkte, nach
Lemma G nicht alle auf einer Geraden durch a₁ (sonst greift Satz E schon). Mit b, b′ ∈ S_{a₁} ∩ Π, nicht
kollinear mit a₁, ist Ebene(a₁, b, b′) = Π, und wie in Fall A liegt W∖Π bis auf X auf höchstens h₀²
Geraden durch a₁, die nicht in Π liegen. Dasselbe für ein zweites gutes a₂ ∈ Π. Eine Gerade durch a₁ und
eine durch a₂, beide nicht in Π, schneiden sich höchstens in einem Punkt (eine gemeinsame Gerade enthielte
a₁a₂ ⊂ Π). Also \|W∖Π\| ≤ h₀⁴ + 6λ√p + O(√p).

*Sind alle guten a in Fall A:* Für zwei gute a ≠ a′ liegt c ∈ W außerhalb der Ausnahmen auf einer
Geraden ℓ ∋ a aus L(a) und ℓ′ ∋ a′ aus L(a′). Ist ℓ = ℓ′, so ℓ = aa′; sonst c = ℓ ∩ ℓ′. Also
\|W∖aa′\| ≤ h₁² + 12λ√p + O(√p), und jede Ebene durch aa′ lässt so viele Punkte aus.

In beiden Fällen gibt es eine Ebene mit r ≤ 4h₀⁴ + 16h₀² + 16 + 12p^{0,505} + O(√p) Außenpunkten. Mit
h₀ ≤ p^{1/8}/2 ist 4h₀⁴ ≤ √p/4, also r + d ≤ t = ⌊p^{0,51}⌋ für großes p. Satz E gibt τ_W = d,
Widerspruch. ∎

**Bemerkungen.** (1) Nr. 431 §1.2 (alle Komponenten kollinear) ist h₀ = 1. (2) Benutzt sind nur P, E,
KH, Lemma X; keine Faktorisierung von G, kein AΔ. (3) Die Schwelle p₀ ist wie in Nr. 423/431 nicht
effektiv. (4) Die Exponenten (0,005; 1/8) sind nicht optimiert; nötig ist nur λ → ∞, λ√p = o(t) und
h₀⁴ = o(t).

### 3.4 Folgerung: Doppelschwer — H

Ist a, b gut und sicher, z = [b−a], und liegt z auf höchstens einer schweren Geraden Λ, so liegt nach 3.1
ganz W bis auf 2λ√p + O(√p) Punkte in der einen Ebene g + Λ̂. Satz E gibt τ_W = d. Im Restfall liegt also
jede von einem guten Paar realisierte Richtung auf ≥ 2 schweren Geraden, nach dem Kopplungslemma
mindestens eine davon Tangente. (Ist z auf gar keiner schweren Geraden, liegt W bis auf diese Ausnahmen
auf g, und jede Ebene durch g erfüllt Satz E.)

---

## 4. Weitere Ansätze aus dem Auftrag

**Zählargument über gekoppelte Dreier (Erfolg, Teilsatz).** Das ist §3: Zwei Büschel durch denselben
Punkt schneiden sich in wenigen Geraden; zwei solche Geradenbüschel in wenigen Punkten. Das trägt genau
so weit, wie die Zahl h(z) schwerer Geraden je Kernpunkt klein ist. Für einen Sternpunkt mit h(z) ≥ √p
gibt die Schnittzählung nichts mehr; man bräuchte Gewichte (welche der h(z) Ebenen tragen wirklich
Punkte von W). Die Injektion aus KH gibt nur \|W ∩ (g + Λ̂)∖g\| ≤ (s_Λ − 1)(s_Λ − 2), und das ist bei
vielen kurzen Geraden zu schwach.

**Momente (M) und AΔ.** Im Büschelfall (W fast in s Ebenen durch eine Gerade) greift AΔ für
s(d + r) ≤ t, also s ≤ p^{0,01}/C. Ergebnis: Außenpunkte sind Linearfaktoren von G, die übrigen Faktoren
sind je einer Ebene zugeordnet. Einen Widerspruch liefert das nicht. Satz BH umgeht AΔ ganz. Für einen
Sternpunkt mit h(z) > p^{0,01} ist AΔ nicht anwendbar.

**Jacobi-Summen für allgemeinere Träger.** Satz J braucht volle multiplikative Nebenklassen von K auf
zwei Strahlen. Ein Sternpunkt im Kern gibt keine solche Struktur in K: er verlangt im Graphchart von z\*
nur viele Stellen hoher Berührordnung (r ≥ 3). Eine Übertragung habe ich nicht gefunden; nicht
weiterverfolgt.

**Struktur sicherer Richtungen im Raummodell (Teilergebnis).** Aus Fall A folgt: An jedem guten a liegen
die sicheren Richtungen außerhalb der Geraden zz′ in der Schnittmenge {Λ ∩ Λ′ : Λ ∈ H(z), Λ′ ∈ H(z′)}
zweier Büschel schwerer Geraden. Die Richtungsmenge ist also ein Teil eines „Gewebes“ aus zwei
Geradenbüscheln. Das ist die Struktur, die ein Sternkern haben müsste; für ihren Ausschluss fehlt eine
Aussage über Nuklei von p-Mengen mit vielen Tangenten hoher Kernbelegung durch einen Punkt
(Vermutung D, §6).

---

## 5. Rechnungen p = 7 bis 19 (und 23)

### 5.1 Methode — R

Jede nichtkollineare Komponente (von Z oder von C_ε ⊂ Z) enthält einen Doppeldreier (§2.3). Also genügt
es, **alle** K mit einem Doppeldreier in Z aufzuzählen. Chart des Kopplungspunkts z₀: z₀ = (0:0:1),
ℓ_{z₀} = Ferngerade, K = Graph von f. Durch z₀ gehen die Ferngerade (frei) und die p Vertikalen
(Tangenten). Bis auf (x, y) ↦ (αx + β, γy + δx + ε) gibt es zwei Fälle:

* **TT:** Vertikalen x = 0 und x = 1 mit je zwei affinen Nuklei (0, b₁), (0, b₂), (1, b₃), (1, b₄);
  normiert f(0) = f(1) = 0, b₁ = 1.
* **TI:** Ferngerade mit den Fernpunkten der Steigungen 0 und 1 (f und f − x Permutationen), Vertikale
  x = 0 mit (0, 1), (0, b₂); normiert f(0) = 0.

Nukleusbedingung: (a, b), b ≠ f(a), ist Nukleus ⇔ x ↦ (f(x) − b)/(x − a) ist injektiv auf x ≠ a;
(0:1:m) ⇔ f(x) − mx ist injektiv. `doppeldreier.c` zählt alle f mit Rückverfolgung, Vorwärtsprüfung und
MRV vollständig auf, ohne Schranke. `analyse.py` verwirft lineare f (K kollinear) und berechnet für jedes
übrige K **projektiv und unabhängig vom Chart** Z (jeder Punkt gegen alle Sekanten), die schweren
Geraden, die Komponenten, C_ε für ε = 1/10, 1/4, 1/2, 3/4 und für die Schwelle ρ > 2 (ε = 1 − 2/p), und
prüft, dass am Chartpunkt ein Doppeldreier liegt.

**Gegenproben** (`gegenprobe.py`): (1) zweiter Suchweg in Python (feste Reihenfolge, Mengen, kein MRV):
für p = 7, 11, 13, beide Fälle, **identische Lösungsmengen**. (2) p = 7 Vollaufzählung aller 16 807
Graphen mit f(0) = f(1) = 0: 588 K mit nichtkollinearer Dreierkomponente (dieselbe Zahl wie in der
Gegenlese zu Nr. 431), eine Invariantenklasse, **identisch** mit der Suche.

### 5.2 Ergebnis — R

| p | Lösungen f (verschieden) | davon nichtlinear | \|Z\| | schwere Geraden | max schwere Geraden je Kernpunkt | max ρ_Z | C_ε nichtkollinear (ε = 1/10, 1/4, 1/2, 3/4, 1−2/p) |
|---|---:|---:|---|---|---:|---:|---|
| 7 | 10 | 4 | 7 | 3 × 3 Punkte | 2 | 4 | 0, 0, 0, **4**, 0 |
| 11 | 14 | 4 | 5 | 2 × 3 | 2 | 4 | 0, 0, 0, 0, 0 |
| 13 | 68 | 56 | 5 oder 6 | 2 × 3 oder 3 × 3 | 2 | 4 | 0, 0, 0, 0, 0 |
| 17 | 36 | 20 | 5 | 2 × 3 | 2 | 4 | 0, 0, 0, 0, 0 |
| 19 | 242 | 224 | 5 oder 6 | 2 × 3 oder 3 × 3 | 2 | 4 | 0, 0, 0, 0, 0 |

(Lineare f sind die kollinearen K; sie erfüllen die Bedingungen trivial und sind ausgeschlossen.) Die
6-Punkt-Fälle mit drei schweren Geraden sind Dreiecke aus drei Tangenten (nicht konkurrent), z. B. p = 13,
f = (0, 0, 0, 1, 2, 8, 7, 9, 4, 9, 0, 11, 9). M₀ (meiste K-Punkte auf einer Geraden) reicht bei p = 19 bis 16;
der Typ „p − 1 kollinear plus eine“ hat keinen Doppeldreier.

**Satz N (R).** *Für p ∈ {11, 13, 17, 19} und jede nicht kollineare p-Menge K ⊂ PG(2,p): Hat Z(K) einen
Doppeldreier, so ist \|Z\| ≤ 6, jede schwere Kerngerade trägt genau 3 Kernpunkte, jeder Kernpunkt liegt
auf ≤ 2 schweren Geraden, und ρ_Z ≤ 4 überall. Daher hat C_ε(Z(K)) für jedes ε ≤ 1 − 2/p nur kollineare
Komponenten (Abschälung der Punkte mit ρ = 2 zerlegt jeden Doppeldreier und jedes Dreieck).*

Beweis: Vollständigkeit der Aufzählung (jedes K mit Doppeldreier ist projektiv zu einer normierten Lösung
äquivalent; ρ, Z und C_ε sind projektiv invariant), dann die Tabelle. Ohne Doppeldreier sind alle
Komponenten von Z kollinear, also auch die von C_ε (Komponenten von C_ε liegen in Komponenten von Z). ∎

**Antwort auf Frage 3:** Bei p = 11, 13, 17, 19 gibt es **keine** Schicht mit nichtkollinearem Endkern,
bei keinem K und keinem ε ≤ 1 − 2/p. Gekoppelte Dreier gibt es, aber nur als isolierte Atome (\|Z\| ≤ 6).
Insbesondere gibt es keinen Sternpunkt (≥ 3 schwere Geraden durch einen Kernpunkt). Bei p = 7 hat C_{3/4}
eine nichtkollineare Komponente (6 Punkte, drei Tangenten im Dreieck); das ist der bekannte kleine Fall.

### 5.3 Laufzeit und Umfang

Knoten der Rückverfolgung (deterministisch, in `ref/zaehler.txt`): p = 13: 0,85 Mio. (TT) und 0,04 Mio. (TI);
p = 17: 125 Mio. und 3,7 Mio.; p = 19: 1,77 Mrd. und 43,5 Mio. Wandzeit p = 19 etwa 2 min auf 4 Kernen.

### 5.4 p = 23

Nur **Fall TI** (die freie Gerade ℓ_{z₀} ist eine der beiden schweren Geraden) ist vollständig gerechnet:
8,4 Mrd. Knoten, etwa 15 min auf 4 Kernen (`FULL=1`). Ergebnis (R): 49 verschiedene Lösungen, 28 nicht
linear; \|Z\| ∈ {5, 6}, jede schwere Gerade mit genau 3 Kernpunkten, ≤ 2 schwere Geraden je Kernpunkt,
ρ_Z ≤ 4, C_ε ohne nichtkollineare Komponente für alle fünf Schwellen. **Fall TT** (zwei Tangenten) ist bei
p = 23 **nicht gelaufen**: Hochrechnung aus p = 13, 17, 19 (Knoten je Normierung ×60, ×10) ergibt 5–18 h auf
4 Kernen; der Lauf wurde nach 15 min ohne Teilergebnis abgebrochen. Für p = 23 ist Satz N daher nur für
Kopplungen mit der freien Geraden belegt.

---

## 6. Was offen bleibt und was als Nächstes lohnt

Offen ist genau der **Sternkern** (Satz R, Punkt 3): ein Kernpunkt auf mehr als p^{1/8}/2 schweren
Kerngeraden, zugleich mit allen Bedingungen aus Satz R. In den Rechnungen bis p = 19 hat kein Kernpunkt
mehr als 2 schwere Geraden, und jede Kopplung macht Z winzig.

**Vermutung D (V).** Für p ≥ 11 und jede nicht kollineare p-Menge K: hat Z(K) einen Doppeldreier, so ist
\|Z(K)\| ≤ 6.

Schwächere, für (St\*) im Raummodell Korang 3 bei festem d **hinreichende** Form (V): kein Punkt von
C_ε(Z) liegt auf mehr als p^{1/8}/2 schweren C_ε-Geraden. Mit Satz BH folgt dann τ_W = d im ganzen
Restfall von Nr. 431.

Vorschläge:

1. **Vermutung D für zwei Tangenten im Graphchart.** Im Fall TT heißt ein Doppeldreier: π(x) = (f(x) − 1)/x
   und π(x) + c/x (c = 1 − b₂) sind beide injektiv auf F_p\*, und ebenso an x = 1. Das ist ein System aus
   vier „Fast-Orthomorphismen“. Ein Polynomansatz (Potenzsummen der vier Steigungsmengen, wie bei der
   r − 1-Schranke in Nr. 423 §7) könnte zeigen, dass jeder weitere Kernpunkt eine fünfte, unverträgliche
   Bedingung erzeugt.
2. **Sternpunkt direkt.** Mehr als h Vertikalen mit je ≥ 2 Nuklei verlangen im Chart von z\* an h Stellen
   Berührordnung ≥ 3, und an jeder Stelle a zwei Werte c mit H_{a,c} Permutation (Nr. 423 §7). Ziel:
   h = O(1) für große p.
3. **Rechnung p = 23 (Fall TT), 29** gezielt für Sternpunkte (drei schwere Geraden durch z₀): sechs
   Injektivitätsbedingungen, viel stärkere Beschneidung als bei TT; dafür muss die dritte Vertikale
   samt ihren zwei Nuklei während der Rückverfolgung mitgeführt werden (noch nicht programmiert).

---

## 7. Reproduktion

`sh scripts/fernziel/lemma_z_endkern/run_all.sh` (C99 und Python 3, nur Standardbibliothek, kein Zufall
außer festem Seed in `zgerade.py`; etwa 3 min auf 4 Kernen). Ausgabe „Alle Referenzvergleiche OK.“;
Referenzen ohne Zeiten in `ref/`. `FULL=1` nimmt p = 23 hinzu (Referenz `ref/*_full.txt`).
SHA-256 aller Dateien in `SHA256SUMS`.

* `doppeldreier.c`: vollständige Doppeldreier-Suche, Fälle TT/TI, optional Teilbereich von b₂.
* `analyse.py`: projektive Auswertung (Z, schwere Geraden, Komponenten, C_ε), `--liste` gibt alle
  nichtlinearen Lösungen aus.
* `gegenprobe.py`: zweiter Suchweg p = 7, 11, 13; Vollaufzählung p = 7.
* `zgerade.py`: Kontrolle von Lemma X (≤ (p−1)/2 Kernpunkte je Gerade).

```
HANDOVER
branch: claude/gifted-ritchie-57z4uk (Basis main @ d997fff)
commit: siehe PR
target: Lemma Z Korang 3, Restfall Nr. 431 (nichtkollinearer, dreier-gekoppelter Endkern)
live_record: unveraendert (keine Arrays)
run_log_last3: nicht angefasst (Auftrag)
gate_status: siehe Abschlussmeldung (verifiers sha256 3/3, git diff main -- verifiers/ leer)
files: 1 Doku + scripts/fernziel/lemma_z_endkern/ (doppeldreier.c, analyse.py, gegenprobe.py, zgerade.py, run_all.sh, SHA256SUMS, ref/) neu / 0 geaendert / geschuetzte Pfade: leer
result: Satz BH (H): beschraenkte Kopplung (h0 <= p^(1/8)/2 schwere Geraden je Kernpunkt) => tau_W = d; Restklasse = Sternkern (Satz R)
result: Satz N (R): p = 11, 13, 17, 19: Doppeldreier => |Z| <= 6, rho <= 4; kein K mit nichtkollinearem C_eps (eps <= 1-2/p)
smallest: Doppeldreier (5 Punkte), real fuer p = 11..19; im Kern >= 2 + 2 sqrt((1-eps)p) Punkte
deviations: kein allgemeiner Ausschluss; RUN_LOG/THEOREMS/STATUS nicht angefasst (Auftrag); p = 23 nur Fall TI, Fall TT abgebrochen (Hochrechnung 5-18 h); Budget: Suche gesamt ca. 45 min Wandzeit auf 4 Kernen, Repro run_all ca. 3 min
unverified: Satz BH, Lemma A, 1K, S, G, Satz R: Handbeweise ohne Fremdgegenlese; Eingaenge P, E, I, KH, Lemma X mit Belegart B; p0 nicht effektiv; Vermutung D nur gerechnet bis p = 19
repro: sh scripts/fernziel/lemma_z_endkern/run_all.sh (rc 0, 4/4 ref); SHA256SUMS im Ordner
decision_question: Gegenlese von Satz BH (Fremdmodell) beauftragen? Danach Vermutung D (zwei Tangenten im Graphchart) oder Sternpunkt-Rechnung p = 23, 29
```
