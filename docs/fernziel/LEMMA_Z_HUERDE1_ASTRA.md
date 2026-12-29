# Lemma Z — Hürde 1 für die Normkurve bei Überschuss 0 und 1

## 0. Ergebnis

**Satz H (Handbeweis C, Gegenlese offen).** Sei p prim,
`p ≡ 1 mod 3`, `p ≥ 13`, und `k_a=(1,a,a²,a³)` für a in F_p.
Jede W-Schicht zu diesen p Spalten mit `δ ∈ {0,1}` enthält eine
sichere affine 2-Fläche. Genauer gilt

```
δ = 0     W = x + V,   dim V = 2.
δ = 1     P = Σ_{w∈W} w liegt in W,   W ∖ {P} = x + V.
```

In beiden Fällen ist `V ∩ ⟨k_a,k_b⟩ = {0}` für alle a ≠ b.
Insbesondere gilt `τ_W = δ`. Damit folgen (H1⁰) und der Ausschluss
reiner 1-Phantome. Die Richtungsgeraden sind nach
[Opus, Nachtrag 343, Satz A](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md)
die Tangente in ∞, die imaginären Sehnen und die imaginären Achsen.
Als Codeaussage ist jeder in der Frage genannte unter
`RS_{p−4}` translationsinvariante MDS-Code affin (§4).

| Baustein | Geltung | Belegart |
|---|---|---|
| Teilbarkeit aller Hyperebenenschnitte nach Korrektur (§2) | wie Satz H, auch für die signierte Masse | Handbeweis C, endliche Rechnung für p=13,19,31 |
| Starker Zylindersatz in Dimension 3 | Primkörper, echte Mengen von p² Punkten | Literatur, zwei Preprints von 2026 mit jeweils Theorem 1.1, hier nicht nachbewiesen |
| Affinität aus zwei Zylinderprojektionen (§3–4) | δ=0 | Handbeweis C, benutzt Satz A aus Nachtrag 343, eigene Zählung für p=13 |
| Keine negative Korrekturstelle (§5–7) | δ=1 | Handbeweis C, benutzt den Zylindersatz nur für echte Mengen |
| Prüfung von Chen–Huang–Wu–Zhang (§8) | direkter Transfer der §§2–4 | Methodenanalyse C, kein Urteil über den Gesamtbeweis des Preprints |

**Entscheidende Schritte.** Nachtrag 338 liefert die Momente bis p−2.
Im nächsten Grad bleibt auf jeder Spaltenebene ein einziges skalares
Vielfaches eines Produkts übrig. Wäre der Skalar ungleich null,
würden die Restklassen der Schnittgrößen mehr Varianz verlangen als
insgesamt verfügbar ist. So erreicht man die Voraussetzung des
starken Zylindersatzes. Bei δ=1 verschwindet das negative Gewicht
durch Projektion entlang eines Punkts der doppelten Sekantenklasse.
Eine weitere Polynomrechnung im Grad p schließt den letzten Fall aus.

Offen bleiben insbesondere δ ≥ 2 und die Verallgemeinerung auf
beliebige Spaltenmengen. Alle eigenen Beweise haben Belegart C.

## 1. Korrektur und Notation

Setze `E=F_p⁴`, `U_ab=⟨k_a,k_b⟩`. Nach
[Nachtrag 338, §1.1](LEMMA_Z_KORANG4_OPUS.md) hat W genau p²+δ
Punkte, trifft jede Nebenklasse jedes U_ab und ist auf Geraden
parallel zu einer Spalte einfach. Je vier Spalten sind unabhängig
(Vandermonde). Eine Form u auf E entspricht dem Polynom
`f_u(t)=u(k_t)` vom Grad höchstens 3. Schreibe
`L_a(u)=f_u(a)`, `H_a=ker L_a ⊂ E*`.

Bei δ=1 gibt es in E/U_ab genau eine doppelt belegte Stelle. Sie
ist das Bild von P, denn die Summe aller Elemente des Quotienten
ist null. Verschiebe W im Fall δ=1 um −P. Seine Summe ist dann
null, da p²+1 im Körper gleich 1 ist. Arbeite mit dem ganzzahligen
Gewicht

```
μ = 1_W − δ 1_{0}.
```

Bei δ=0 ist keine Verschiebung nötig. Die Gesamtmasse ist p².
Das Bild von μ in jedem E/U_ab ist konstant 1. Insbesondere gilt
auch für δ=0 `Σ μ(w)w=0` in E, da dieser Vektor in allen U_ab
liegt. Eine Form, die auf zwei Spalten verschwindet, hat auf jedem
Niveau Masse p. Bei δ=1 und 0 in W ist nach Entfernen von 0 schon
eine exakte Schicht erreicht.

## 2. Die fehlende Teilbarkeit im Grad p−1

**Lemma T.** Für jede affine Hyperebene von E ist ihre μ-Masse
durch p teilbar.

### 2.1 Die letzte mögliche Form

Setze `M_j(u)=Σ_w μ(w)u(w)^j` in F_p. Für 1 ≤ j ≤ p−1
verschwindet M_j auf allen `H_a ∩ H_b`, auch als Polynom dort.
Eine binäre homogene Form dieses Grades mit p+1 projektiven
Nullstellen ist null. Auf H_a sind die p−1 linearen Faktoren
`L_b|_{H_a}` für b ≠ a paarweise nicht proportional. Also gilt

```
M_j = 0            für 1 ≤ j ≤ p−2,
M_{p−1}|_{H_a} = C_a ∏_{b≠a} L_b|_{H_a}.                    (1)
```

Für die erste Zeile verschwindet die Einschränkung auf jedes H_a
und dann das ganze Polynom durch Teilbarkeit durch alle p Faktoren.
Das ist die Momentenrechnung aus Nachtrag 338, §2.3, hier direkt
für μ. Auch M₀ ist null im Körper.

Sei `n_t(u)=Σ_{u(w)=t} μ(w)`. Die Indikatorformel
`1_{z=t}=1−(z−t)^{p−1}` und (1) geben

```
n_t(u) ≡ −M_{p−1}(u)   (mod p)    für jedes t.                (2)
```

### 2.2 Ganzzahlige Varianz in einer Spaltenprojektion

Fixiere a. Das Bildgewicht m von μ in E/⟨k_a⟩ hat Masse p² und
`Σ m² ≤ p²+2` wegen der Geradeneinfachheit. Eine negative Stelle
ist hier ausdrücklich erlaubt. Für die projektiven Formen auf
diesem dreidimensionalen Raum gilt

```
Σ_{[u]∈P(H_a)} Σ_t (n_t(u)−p)²
     = p² (Σ m² − p) ≤ p⁴−p³+2p².                           (3)
```

In der Summe der Quadrate werden gleiche Punkte p²+p+1-mal und
verschiedene Punkte p+1-mal mit ihren Gewichtsprodukten gezählt.
Zur Zentrierung zieht man je Form p³ ab.

Haben die p Zahlen n_t gemeinsamen Rest r in {0,…,p−1}, so ist
ihre Varianzsumme mindestens `p r(p−r)`. Tatsächlich ist
`(n_t−r)(n_t−r−p) ≥ 0` und der Mittelwert ist p. Auch das
verwendet keine Positivität. Folglich ist mit `F(r)=r(p−r)`
für den kleinsten nichtnegativen Rest

```
Σ_{[u]∈P(H_a)} F(−M_{p−1}(u)) ≤ p²(p−1)+2p.                (4)
```

### 2.3 Das Produkt überschreitet das Budget

Unterstelle C_a ≠ 0. Nach Translation des Parameters sei a=0.
Projektive Formen normalisieren wir monisch. Außer t, t², t³
haben genau die folgenden Polynome eine einzige endliche Nullstelle 0,

```
t ((t−h)²−D),     h ∈ F_p,    D ein Nichtquadrat.
```

Die Produkte über die p−1 Stellen ungleich 0 sind für die drei
Potenzen −1,1,−1. Für die übrigen erhält man

```
∏_{b≠0} b ((b−h)²−D) = 4D/(h²−D) = 4/(z−1),   z=h²/D.
```

Denn das quadratische Polynom hat über alle b das Produkt −4D,
durch Auswertung von `X^p−X` an den konjugierten Wurzeln.
Der Wert z=0 tritt (p−1)/2-mal auf und jedes Nichtquadrat z
genau p−1-mal. Mit `C=−C_a` ist die linke Seite von (4) also

```
3 F(C) + (p−1)/2 F(−4C) + (p−1) Σ_{z Nichtquadrat} F(4C/(z−1)).
                                                                    (5)
```

Die letzte Summe enthält s=(p−1)/2 verschiedene Nichtnullargumente.
Sortiert nach Abstand von 0 modulo p hat das i-te Abstand mindestens
i/2. Sein F-Wert ist mindestens pi/4. Daher ist die letzte Summe
mindestens `p s(s+1)/8 = p(p²−1)/32`. Schon dieser Beitrag
mit Faktor p−1 übersteigt (4) für p ≥ 37.

Für die kleineren Primzahlen der betrachteten Restklasse ergeben
sich durch Minimierung über alle C ≠ 0 folgende ganzen Zahlen.
Das Skript multipliziert zusätzlich alle monischen Formen direkt aus.

| p | Minimum (5) | Obergrenze (4) |
|---:|---:|---:|
| 13 | 2106 | 2054 |
| 19 | 8892 | 6536 |
| 31 | 68820 | 28892 |

Also ist jedes C_a null. Dann ist M_{p−1} durch p verschiedene
Linearformen teilbar, somit identisch null. (2) beweist Lemma T. ∎

## 3. Zwei Hilfssätze über Richtungen

**Literaturinput Z.** Eine Menge von p² Punkten in F_p³, deren
Schnittgröße mit jeder affinen Ebene ein Vielfaches von p ist,
ist die Vereinigung von p verschiedenen parallelen affinen Geraden.
Dies ist jeweils Theorem 1.1 in

- H. Deng, W. Li, W. Zhang, [The strong cylinder conjecture and
  Rédei’s factorization conjecture in three dimensions](https://arxiv.org/abs/2611.11414v1),
- P. Sziklai, [The strong cylinder conjecture over prime fields](https://arxiv.org/abs/2611.12153v1).

Verwendet wird nur dieser Satz über gewöhnliche Punktmengen.
Lemma T vererbt sich unter jeder linearen Projektion auf drei
Dimensionen durch Urbildbildung. Vor Anwendung von Z prüfen wir
jeweils, dass das Bildgewicht ein Indikator ist.

**Elementare Richtungsgrenze.** Eine nichtkollineare p-Menge
in F_p² bestimmt mindestens (p+3)/2 Richtungen.
Falls eine Richtung fehlt, schreibe die Menge als Graph von h
mit reduziertem Polynomgrad d zwischen 2 und p−1. Setze
`k=⌊(p−1)/d⌋, l=p−1−kd`. Dann ist `l ≤ k(d−2)` (bei d=2
ist l=0, bei k=1 gilt d ≥ (p+1)/2, sonst genügt l ≤ d−1).
Somit ist `s=k+l ≤ (p−1)/2`. Die Summe
`Σ_x x^l h(x)^k` ist das Negative des nichtverschwindenden
Leitkoeffizienten von `X^l h(X)^k`. Also ist
`Σ_x (A x+B h(x))^s` eine nichtverschwindende binäre Form.
Jede fehlende Richtung liefert eine projektive Nullstelle, da die
zugehörige Form auf dem Graphen alle Werte einmal annimmt.
Es fehlen höchstens s Richtungen. ∎

**Sichere Geraden durch einen Punkt.** Durch einen Punkt in
PG(3,p) gehen höchstens drei sichere Geraden. Für p ≥ 19 folgt
dies aus Satz A in [Nachtrag 343](LEMMA_Z_KORANG4_NORMKURVE_OPUS.md#2-satz-a-die-sicheren-geraden-der-normkurve).
Zwei verschiedene imaginäre Sehnen sind windschief, weil ihre
vier Kurvenpunkte über dem algebraischen Abschluss unabhängig sind.
Zwei verschiedene imaginäre Achsen sind ebenfalls windschief, da
die vier Schmiegebenenformen `(t−θ)^3` unabhängig sind
(Vandermonde und p > 3). Dazu kommt höchstens die Tangente in ∞.
Für p=13 zählt §9 direkt maximal zwei sichere Geraden je Punkt.
Hier geht es um Geraden **durch einen Punkt**, anders als bei der
Ebenenschranke in Satz A.

## 4. Exakter Fall

Wähle zwei Spalten a,b. In einer Zerlegung
`E=X ⊕ ⟨k_a⟩ ⊕ ⟨k_b⟩` ist W der Graph

```
w(x) = x + f(x) k_a + g(x) k_b,      x ∈ X ≅ F_p².
```

Das Bild längs k_b ist ein Graph mit p² verschiedenen Punkten,
also nach T und Z ein Zylinder. Seine Geraden können nicht vertikal
sein. Folglich ist f von der Form
`f(x)=L(x)+h(ℓ(x))` mit L linear und ℓ eine Nichtnullform auf X.
Denn Translation um den Achsenvektor addiert einen festen Wert,
der sich durch eine lineare Funktion abziehen lässt. Analog gilt
`g(x)=M(x)+j(m(x))` durch Projektion längs k_a.

Sind ℓ und m unabhängig, so ist W in der Basis zu diesen beiden
Koordinaten die direkte Summe zweier p-Mengen in komplementären
Zweiräumen A und B. Genauer sind die beiden zu ℓ,m dualen Basisvektoren von X um die
linearen Beiträge L und M zu scheren. Der erste so erhaltene
Basisvektor spannt mit k_a den Raum A, der zweite mit k_b den
Raum B. Die Mengen darin sind die Graphen von h und j.

Es gibt ein U_cd, das beide Räume nur in 0 trifft. Wähle k_c
außerhalb beider Räume (jeder enthält höchstens zwei Spalten).
Die beiden Dreiräume `A+⟨k_c⟩` und `B+⟨k_c⟩` enthalten jeweils
höchstens drei Spalten. Wähle k_d außerhalb beider. Im Quotienten
nach U_cd sind die Bilder von A und B also beide isomorph zur
Quotientenebene. Die beiden p-Mengen darin summieren sich eindeutig
zur ganzen Ebene. Für den Übergang von Differenzen zu Richtungen nutzt man
die Primzahleigenschaft.

Für jede nichttriviale additive Charakterform der Quotientenebene
ist das Produkt der beiden Charaktersummen null. Eine p-Menge mit
verschwindender Summe nimmt unter der zugrunde liegenden Linearform
alle Werte genau einmal an, wegen des Minimalpolynoms
`1+X+…+X^{p−1}` einer primitiven p-ten Einheitswurzel.
Daher fehlt jede Richtung in mindestens einer der beiden Mengen.
Die Richtungsgrenze in §3 verbietet zwei nichtkollineare Summanden.
Also ist mindestens einer eine Gerade und W hat eine Translationsachse.

Sind ℓ und m abhängig, so liefert bereits ihre gemeinsame Kernrichtung
mit den linearen Beiträgen eine Translationsachse von W.
In beiden Fällen ist W also eine Vereinigung von p parallelen Geraden
mit Richtung v. Im Quotienten nach v bleiben p Punkte Y.
Jede ihrer Differenzrichtungen liefert eine sichere projektive Gerade
durch [v], denn alle Hebungen der zugrunde liegenden Differenz um
Vielfache von v sind W-Differenzen, ebenso alle Vielfachen von v.
Also bestimmt Y höchstens drei Richtungen. Wäre Y nicht kollinear,
lieferten zwei Punkte auf einer Geraden und ein Außenpunkt schon
ein Dreieck. Jede Gerade mit mindestens zwei Y-Punkten hätte wegen
eines Außenpunkts höchstens zwei Y-Punkte (die Richtung der Geraden
selbst kommt hinzu). Von einem Y-Punkt aus ergäben sich dann p−1
verschiedene Richtungen. Widerspruch. Somit ist Y kollinear und W
eine sichere affine 2-Fläche. ∎

**Codeform.** Für δ=0 betrachten wir die Abbildung `Λ(x)=Σ_a x_a k_a`. Ihr Kern ist
`RS_{p−4}` durch die Potenzsummen bis Grad p−2 und Dimensionsvergleich.
Ein darunter translationsinvarianter Code der angegebenen Größe ist
ein volles Urbild von p² Punkten. Mindestabstand 3 schließt jede
nichttriviale Differenz in einem U_ab aus, da ein solches Syndrom
durch ein Wort auf a,b realisiert wird. Die Quotienten sind also
bijektiv belegt. Umgekehrt hat das Urbild einer sicheren Fläche
Mindestabstand mindestens 3, damit genau 3 nach Singleton.
Das beweist die behauptete Affinität in den gegebenen Koordinaten.

## 5. Überschuss 1 — Projektionen aus dem doppelten Paar

Nimm ab jetzt an, dass nach der Verschiebung 0 nicht in W liegt.
Für jedes a ≠ b hat `E_ab=W ∩ U_ab` genau zwei Punkte. Alle
anderen Nebenklassen sind einfach belegt. Definiere die vektorwertige
Form vom Grad p−1

```
V(u) = Σ_w μ(w) w u(w)^{p−1}.
```

Wegen der verschwindenden ersten Gesamtsumme ist −V(u) die
Vektorsumme auf `u=0`. Für `u ∈ H_a ∩ H_b` liegt V(u) in U_ab,
denn im Quotienten ist die Vektorsumme auf der entsprechenden
Geraden null. Bei drei verschiedenen Nullstellen a,b,c gilt also

```
V(u) ∈ U_ab ∩ U_ac ∩ U_bc = {0}.                            (6)
```

**Lemma P.** Für jeden Punkt e eines E_ab und jede Form u mit
u(e)=0 gilt `V(u) ∈ ⟨e⟩`.

*Beweis.* Projiziere μ längs e. Im Nullfaserpaar E_ab wird ein
Exemplar von 0 durch die negative Masse aufgehoben. Liegen beide
Punkte auf ⟨e⟩, bleibt eines bei 0, sonst bleibt das Bild des anderen
Punkts. Außerhalb U_ab kann es keine Doppelung geben, denn jede
andere U_ab-Klasse war einfach. Das Bild ist also eine echte p²-Menge
Y und bildet sich weiterhin bijektiv auf `X=E/U_ab` ab.
Nach T und Z ist Y ein Zylinder und in geeigneten Koordinaten
ein Graph

```
Y = {(x, L(x)+h(ℓ(x))) : x ∈ X}.
```

Für u mit drei Nullstellen a,b,c folgt aus (6), dass die Vektorsumme
über den Punkten über `ker u ⊂ X` verschwindet. Die p−2 Wahlen
von c liefern verschiedene Geraden in X, da vier Spalten unabhängig
sind. Wähle eine davon verschieden von ker ℓ. Die letzte Komponente
der Summe zeigt

```
Σ_{t∈F_p} h(t) = 0.                                         (7)
```

Jetzt hat **jede** lineare Ebene im Bildraum Vektorsumme null auf Y.
Für eine Ebene durch die Achsenrichtung ist der Schnitt eine
Vereinigung voller Geraden. Andernfalls schneidet die Ebene jede
der p Geraden einmal. Als Vertreter der Geraden wähle
`(t x₀, t L(x₀)+h(t))` mit `ℓ(x₀)=1`. Ihre Summe ist null nach
(7), und der Schnitt entsteht durch lineare Projektion dieser
Vertreter längs der Achse auf die Ebene. Damit verschwindet V(u)
modulo ⟨e⟩ für jedes u, das über den Bildraum faktorisiert. ∎

## 6. Ein unabhängiges Paar ist unmöglich

Seien die Punkte e,f eines E_ab unabhängig. Schreibe
`E=X ⊕ ⟨e,f⟩` mit einer linearen Ergänzung X. Über x ≠ 0 liegt
genau ein W-Punkt `x+A(x)e+B(x)f`, über 0 liegen e und f.
Setze `A(0)=B(0)=1`. Dann sind A und B genau die Graphfunktionen
der korrigierten Projektionen längs f bzw. e aus §5. Insbesondere

```
A(x)=L(x)+h(ℓ(x)),       B(x)=M(x)+j(m(x)),
Σ_t h(t)=Σ_t j(t)=0.
```

Hieraus folgt `Σ_x A(x)B(x)=0`. Das Produkt zweier Linearformen
summiert sich zu null durch die Potenzsummen. Auf jeder
Niveaulinie von ℓ oder m summiert sich jede Linearform zu null,
was die gemischten Terme erledigt. Für das Produkt von h und j
greift bei unabhängigen Argumenten (7), sonst die p-fache
Wiederholung.

Andererseits ist das gemischte zweite Moment der beiden
Koordinatenformen zu e,f auf μ null durch (1) und Polarisation.
Die beiden Punkte über 0 und die negative Masse tragen dazu 0 bei.
Folglich ist `Σ_{x≠0} A(x)B(x)=0`, im Widerspruch zu
`A(0)B(0)=1`. ∎

## 7. Nur abhängige Paare sind ebenfalls unmöglich

Beide Punkte jedes E_ab liegen nun auf einer Geraden durch 0.
Diese Richtung gehört keiner Spaltenachse an, wegen der
Geradeneinfachheit. Insbesondere enthält **keine** Spaltenachse
einen W-Punkt. Eine Richtung aus E_ab liegt auf keiner weiteren
Sekante. Dies folgt für disjunkte Indexpaare aus der Unabhängigkeit
von vier Spalten, für Paare mit gemeinsamem Index aus der von drei.

### 7.1 Eine Stammform im Grad p

Es gibt eine homogene Form F vom Grad p auf E* mit

```
dF(u)[h] = h(V(u)).
```

Tatsächlich verwende für jedes w mit Koordinaten w_i die Form

```
((Σ_i w_i u_i)^p − Σ_i w_i^p u_i^p)/p.
```

Hier wird erst in ganzen Zahlen mittels beliebiger ganzzahliger
Vertreter ausmultipliziert. Jeder gemischte Multinomialkoeffizient
ist durch p teilbar. Nach Division reduziere modulo p und summiere
mit Gewichten μ(w). Die bei der Ableitung abzuziehenden reinen
Beiträge verschwinden wegen `Σ μ(w) w_i^p=0`.

Ist V(u) auf einem zweidimensionalen Formenraum D stets im
Annullator von D, so verschwinden dort die beiden partiellen
Ableitungen der Einschränkung von F. Das gilt als Polynom, weil
der Grad p−1 ist. Daher ist F auf D die p-te Potenz einer
Linearform (nur die reinen Monome können auftreten).

### 7.2 Zwei zusätzliche Geraden

Nimm disjunkte Paare a,b und d,f und Punkte e aus E_ab sowie
e' aus E_df. Sie sind unabhängig. Wähle c außerhalb der vier
Indizes mit `k_c ∉ ⟨e,e'⟩`. Dies geht, weil der Zweiraum höchstens
zwei Spalten enthält.

Auf der projektiven Ebene zu H_c betrachten wir die p−1 Geraden
zu `H_c ∩ H_i`, i ≠ c, und zusätzlich die beiden zu

```
H_c ∩ e^⊥,              H_c ∩ (e')^⊥.
```

Sie sind alle verschieden. Die neuen Geraden sind verschieden
durch die Wahl von c, und eine Übereinstimmung mit einer alten
würde e oder e' auf eine Sekante durch c setzen. Nach §5 ist
F auf jeder alten Geraden eine p-te Potenz, da V auf dem
zugehörigen Zweiraum in U_ci liegt. Auf den beiden neuen gilt
dasselbe nach Lemma P.

Diese p-ten Wurzeln verkleben zu einer Linearform L auf H_c.
Die Wurzeln auf zwei alten Geraden stimmen auf dem Schnitt überein
und bestimmen L eindeutig. Jede weitere alte Gerade trifft beide
in verschiedenen Punkten, da keine drei alten Geraden konkurrent
sind (vier unabhängige Spalten). Also stimmt auch ihre Wurzel
mit L überein. Jede neue Gerade trifft die alten in mindestens
zwei verschiedenen Punkten, was dasselbe erzwingt.

Damit ist `F|_{H_c}−L^p` durch p+1 verschiedene Linearformen
teilbar, bei Grad p also null. Ableiten ergibt

```
V(u) ∈ ⟨k_c⟩   für jedes u ∈ H_c.                            (8)
```

### 7.3 Widerspruch am Ursprung

Projiziere jetzt **W** längs k_c. Das Bild Y hat p²+1 Punkte
und enthält 0 nicht. Für jede lineare Ebene im Bildraum ist die
Anzahl ihrer Y-Punkte nach T kongruent 1 modulo p. Die Vektorsumme
ist nach (8) null. Ein einzelner Punkt ist daher unmöglich, und
jede solche Ebene enthält mindestens p+1 Punkte. Es gibt p²+p+1
lineare Ebenen, aber jeder der p²+1 von null verschiedenen Punkte
liegt nur auf p+1 davon. Das widerspricht

```
(p²+p+1)(p+1) > (p²+1)(p+1).
```

Damit ist 0 in W erzwungen. Nach Rückverschiebung und §4 folgt
Satz H auch für δ=1. ∎

## 8. Prüfung von Chen–Huang–Wu–Zhang

Untersucht wurde [Chen, Huang, Wu, Zhang, *MDS conjecture in odd
characteristic*, arXiv:2612.43509](https://arxiv.org/pdf/2612.43509),
insbesondere §§2–4. Der direkte Widerspruchsmechanismus liefert
hier keine Linearitätsaussage.

- **§2, (2.1), (2.2), Lemma 2.3.** Aus einem linearen Bogen der
  hypothetischen Länge q+2 erhalten die Autoren nach Gale-Dualität
  eine Polynomidentität auf allen Minimalrelationen. Bei uns ist
  die lineare Datenquelle der wirkliche p-Bogen der Prüfmatrix
  bzw. sein Gale-Dual vom Rang p−4. Die Menge W ist eine Auswahl
  von Nebenklassen, keine Verlängerung des Bogens. Ein konkreter
  Unterschied zeigt sich schon bei der gemeinsamen Translation
  der Parameter einer Minimalrelation. Mit den Bezeichnungen des
  Papers gilt dort `b+s−1=q`. Bei Länge p, k=4, ℓ=p−4,
  b=ℓ+1 und s=k−2=2 wäre hingegen `b+s−1=p−2`.
  Der Koeffizient von z in `h₂(t+z·1)` ist dann
  `(b+1)h₁(t)=−2h₁(t)` im Körper. Er verschwindet nicht identisch,
  obwohl das Argument auf der linken Seite von (2.2) wegen der
  Minimalrelation unverändert bleibt. Die Konstruktion mit
  nichtverschwindendem Skalar aus Lemma 2.3 bricht bereits hier.
- **§3, Proposition 2.2 und Lemma 3.1.** Die Idealzugehörigkeit
  hat auch eine von q+2 losgelöste Fassung. Sie erledigt den
  Verschwindensschritt für vorgegebene Identitäten. Sie konstruiert
  aus W keinen nichtverschwindenden Zeugen. Eine Anwendung nur
  dieses Schrittes würde den fehlenden Eingang aus §2 nicht liefern.
- **§4.** Die zusätzliche Injektivität über den beiden durch
  Frobenius gekoppelten Bögen betrifft den Ausnahmezweig in
  Charakteristik 3. Unsere Primzahlen liegen außerhalb dieses
  Zweigs.

Übertragbar ist die Idee, Verträglichkeit lokaler Polynome durch
Schnittbedingungen zu erzwingen. In §7 sind die lokalen Daten
p-te Potenzen, und zwei zusätzliche Geraden kommen aus den
Zylinderprojektionen. Die Minimalrelationsidentität des Papers
wird für Satz H nicht vorausgesetzt.

## 9. Reproduktion und Reichweite

[Prüfer und Referenzausgabe](../../scripts/fernziel/lemma_z_huerde1_astra/)
mit `bash scripts/fernziel/lemma_z_huerde1_astra/run_all.sh`.
Nur Python-Standardbibliothek. Die Belegart der Rechnungen ist C.

- Für p=13,19,31 werden alle monischen Formen zu a=0, ihre Produkte
  und alle nichtverschwindenden Skalare in (5) geprüft.
- Für p=13 werden alle 31110 projektiven Geraden per reduzierter
  Zeilenstufenform durchlaufen. Von 157 sicheren Geraden gehen
  höchstens zwei durch einen Punkt.
- Für p=5 werden alle 15625 Parameterpaare h,b der Graphen
  `z=h(x)+by` auf die Implikation zu (7) getestet. Dies ist nur
  eine lokale Kontrolle und kein erneuter Klassifikationslauf.
- Für p=7,13,19 prüft eine Rangrechnung §7.2 auf H₀ mit den
  zusätzlichen Normalen k₁+k₂ und k₃+k₄. Das Skript setzt auf jeder
  Geraden die gemischten Koeffizienten der eingeschränkten Form vom
  Grad p gleich null. Die Lösungsdimension nach p−1, p und p+1
  Geraden ist jeweils 6, 4 und 3. Am Ende bleiben nur die p-ten
  Potenzen. Hier werden konkrete Geradenkonfigurationen getestet,
  unabhängig von der Existenz eines Phantoms.

Die Rechnungen verifizieren weder die Literaturbeweise von Z noch
die symbolischen Schritte für allgemeines p. Für größere Überschüsse
fehlt schon die hier benutzte Korrektur durch einen einzigen Punkt.
Bei mehreren Korrekturstellen würde die Projektion längs eines
doppelt belegten Paars auch nicht automatisch alle negativen
Gewichte beseitigen.
