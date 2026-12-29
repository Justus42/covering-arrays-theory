# Lemma Z im Fenster für zwei parallele Blätter

## Ergebnis

**Satz 1 (Handbeweis C, Gegenlese offen).** Für alle hinreichend großen Primzahlen `p` sei
`C ≤ F_p^p` ein linearer `[p,p−2,3]`-Code. Sei `T` eine Menge, die jede
2-Fläche trifft (zwei freie Koordinaten), und
`T ⊆ C ∪ (y+C)`, `y ∉ C`. Setze `Q=p^{p−2}`, `c=|T|−Q`.
Dann gilt für Konflikte im Abstand 1 oder 2

```
M(T) ≤ τ(T) ≤ (256√p + O(log^10 p)) c.
```

Hier sind M die maximale Matchinggröße und τ die minimale Größe einer
Knotenüberdeckung. Bei ausschließlich endlichen Indizes enthält eines der beiden Blätter bis auf so viele
Punkte ganz T. Die Wahl der Teilmengen beider Blätter ist frei, insbesondere
brauchen sie keine gemeinsame Translationssymmetrie. Koordinatenweise
Umbenennung der Symbole und Translation sind zulässig.

**Folge (C).** Damit gilt (St*) für diese Klasse im gesamten Fenster
`ηQ/p³ ≤ c ≤ KQ/p` für jedes feste positive θ, η, K ab genügend großem p.
Dies erweitert [Satz G](LEMMA_Z_GROSS_OPUS.md#5-zwei-blätter-satz-g)
im Primfall in den Bereich von [Route A](LEMMA_Z_BESTANDSAUFNAHME_OPUS.md)
(Nr. 417). Unterhalb des Fensters gibt Satz G bei kleinem c die bessere
Konstante 1. Für allgemeine Schichten bleibt (St*) offen.

**Strategie für den Allgemeinfall (§5).** Beim Fixieren von bis zu
√p zufälligen Koordinaten bleiben fast alle Matchingkanten erhalten.
Es reicht, im Mittel die Hälfte der ursprünglichen Kanten in Schnitten
zu finden, die sich mit dem Budget aus §5.2 reparieren oder durch
zwei Blätter mit wenigen Ausnahmen erklären lassen. Ob diese Schnitte
genug Kanten tragen, ist offen. Für drei Blätter mit Syndromen
0, d, 2d gelingt die Trennung der Fourierkoeffizienten innerhalb der
Fasern. Zwischen den Fasern muss der Faktor O(p) noch auf o(p) sinken.

**Idee.** Auf einer Reserve von nur polylogarithmisch vielen Koordinaten
erzwingen kleine Phasen aller Sekantensteigungen eine affine Funktion.
Dadurch sind die Fehlmengen innerhalb der Fasern fast konstant. Auf den
übrigen Koordinaten wirken die gemittelten Deckungsbedingungen wie
gerichtete Verschiebungen in einem Produkt. Ihre gemeinsame äußere
Grenze kostet nur einmal c. Das liefert den Faktor √p.

## 1. Verschiebungen und Reserve

Alle folgenden Lemmata und Folgerungen haben Belegart C (Handbeweis).
Normiere die Prüfmatrix H durch Zeilenoperationen so, dass `Hy=(0,1)`.
Die Spalten sind paarweise unabhängig. Nach Skalierung der Koordinaten
lauten sie `(1,t)` für alle oder alle bis auf ein `t ∈ F_p`, im zweiten
Fall zusätzlich `(0,1)` mit Index ∞. In jedem Koordinatenpaar gibt es
genau einen Vektor mit Syndrom `(0,1)` und Träger im Paar. Dies sind

```
y_ij = (e_i−e_j)/(i−j)     (i,j endlich),
y_i∞ = e_∞.
```

Schreibe `B=C ∖ T`, `A=T ∩ (y+C)`. Für jede dieser Verschiebungen gilt
`B+y_ij ⊆ A`, denn genau diese beiden Blattpunkte liegen in der jeweiligen
Fläche durch b aus B. Umgekehrt genügen die Inklusionen. Es gilt
`|A|−|B|=c`.

**Reservelemma.** Setze `m=⌈log₂ p⌉`, `N=100m`, `J=3m`. Es gibt eine
Menge R von `r=O(m⁴)` Spalten, nur endliche Indizes, mit

1. Ist für Werte `a_i ∈ F_p` auf R und ein `s ∈ F_p` jeder Rest
   `a·y_ij−s` für Paare in R im zentrierten Betrag höchstens `p/(10N)`,
   so ist a im Zeilenraum von H auf R.
2. Es gibt eine Liste U von endlichen Indizes in R, so dass für jedes
   endliche `i ∉ R` und jedes `k ≠ 0` in `F_p` gilt

```
Re E_{j∈U} χ_k(1/(i−j)) ≤ 1/2.
```

Hier ist `χ_k(t)=exp(2πi [kt]/p)` mit ganzzahligem Vertreter [kt].
Die Liste wird mit Wiederholungen gemittelt.

**Beweis von 1 auf einem Gitter.** Nimm für `h ≠ 0` die Punkte
`u+k h_j`, `0 ≤ k ≤ N`, `h_j=h/2^j`, `0 ≤ j ≤ J`. Betrachte modulo p

```
b_j(k) = (a(u+k h_j)−a(u))/h_j − sk.
```

Die aufeinanderfolgenden Differenzen haben ganzzahlige Vertreter vom
Betrag höchstens `p/(10N)`. Summiere diese ab 0 zu ganzen Zahlen
`B_j(k)`. Für k > l ist auch die Differenz `B_j(k)−B_j(l)` gleich
`(k−l)` mal dem kleinen Vertreter der entsprechenden Steigung minus s
(die Subtraktion von s erfolgt vor Wahl des Vertreters). Beide Seiten
sind kongruent und vom Betrag höchstens p/10. Insbesondere teilt
`k−l` die Differenz.

Setze `D=N/2`. Auf jedem Teilintervall der Länge D (D+1 Werte) ist
die D-te Vorwärtsdifferenz durch `lcm(1,…,D)` teilbar. Hier die Begründung
für jedes verschobene Intervall mit Startwertindex 0. In der Newtonform
`Σ c_d binom(k,d)` ist induktiv `L_d=lcm(1,…,d)` ein Teiler von
`c_d=Δ^d B_j(0)` für d ≥ 1. Jeder frühere Summand respektiert
die Differenzteilbarkeit, denn in der Vandermonde-Entwicklung für
`binom(k+t,d)−binom(k,d)` haben die Terme Faktoren `binom(t,l)`
mit `1 ≤ l ≤ d`, und `l binom(t,l)=t binom(t−1,l−1)`.
Nach ihrem Abzug verschwindet der Rest an 0 bis d−1 und hat Wert
`c_d` an d. Das gibt alle Teiler 1 bis d.

Nach dem Primzahlsatz in der Form `log L_D = D+o(D)` (einziger
zahlentheoretischer asymptotischer Input) ist `L_D > 2^D p` für große p,
da `D=50m`. Die Differenz ist also null. Folglich stimmt jede Folge
auf 0 bis N mit einem rationalen Polynom `P_j` vom Grad < D überein
(Newtoninterpolation und Fortsetzung per Differenzengleichung).

Auf 0 bis D gilt `P_{j+1}(2k)=2P_j(k)` zunächst modulo p für die
ganzzahligen Werte, dann wegen der Größenbeschränkung exakt. Also gilt
die Polynomidentität. Bei gemeinsamem Grad d ≥ 2 wäre daher

```
0 < |Δ^d P_0(0)| = 2^{J(d−1)} |Δ^d P_J(0)| ≥ 2^{J(d−1)} > 2^d p,
```

ein Widerspruch. Die Nullfolge ist harmlos. Alle Polynome sind linear
mit konstantem Term 0 und derselben Steigung. Zurück in F_p ist a
auf der ganzen Gittervereinigung affin.

**Zusammenbau und Beweis von 2.** Ziehe zunächst `40m` unabhängige
gleichverteilte Punkte U in ganz F_p. Für festes i,k bedinge darauf,
dass i fehlt. Dann sind die Charakterargumente gleichverteilt auf den
Nichtnullwerten, der mittlere Realteil ist `−1/(p−1)`. Hoeffdings
Ungleichung für Werte in [−1,1] gibt Fehlerwahrscheinlichkeit höchstens
`exp(−40m/8)`. Die Summe über weniger als p² Paare ist < 1.
Fixiere eine erfolgreiche Liste.

Beginne mit dem Gitter `u=0,h=1`. Für jeden gewünschten Punkt t
(Vertreter 2 bis p−1) erzwinge zuerst rekursiv `⌊t/2⌋` bei geradem t
bzw. `(t+1)/2` bei ungeradem t. Füge dann das Gitter von 0 nach t
bzw. von 1 nach t hinzu (u ist der Start und h die Differenz).
Start und Mittelpunkt sind zwei verschiedene bereits festgelegte
Punkte. Die affine Funktion stimmt dadurch auf jedem neuen Gitter
mit der bisherigen überein. Das kostet `O(m²)` Gitter zu je `O(m²)`
Punkten. Falls ein endlicher Index fehlt, verschiebe die ganze Konstruktion
samt U so, dass dieser Index vermieden wird. Das geht wegen `r=o(p)`
und ändert die Differenzen nicht. ∎

## 2. Die Produktabschätzung

Auf einer endlichen gleichverteilten Gruppe sei z eine zufällige Verschiebung
mit `Re E χ(z) ≤ 1/2` für alle nichttrivialen Charaktere (hier nur F_p).
Für `0 ≤ f ≤ 1` definiere

```
Gf(x) = (E_z (f(x−z)−f(x))_+²)^{1/2},     I(t)=t(1−t).
```

**Lemma.** Im Produkt beliebig vieler solcher Faktoren mit jeweils eigenen
Verschiebungsgesetzen gilt

```
I(E f) ≤ E sqrt(I(f)² + 16384 Σ_i (G_i f)²).
```

*Beweis.* Für eine Menge S der Dichte α ist nach Parseval die
Wahrscheinlichkeit `P(x ∉ S, x−z ∈ S) ≥ α(1−α)/2`.
Denn der Realteil des Skalarprodukts des zentrierten Indikators mit
seiner mittleren Verschiebung ist höchstens die halbe Varianz.
Die umgekehrte Übertrittswahrscheinlichkeit ist gleich groß.

Sei b ein Median von f und `g=(f−b)_+`. Integriere die Abschätzung
über die Niveaumengen von g², alle von Dichte höchstens 1/2. Mit
`x'=x−z` folgt

```
E g² / 4 ≤ E (g(x')²−g(x)²)_+
         ≤ 2 sqrt(E g²) sqrt(E (g(x')−g(x))_+²).
```

Für `h=(b−f)_+` verfahre ebenso mit vertauschten Endpunkten.
Die beiden quadrierten positiven Differenzen summieren sich punktweise
zu höchstens `(f(x')−f(x))_+²`. Daher
`Var(f) ≤ E(g²+h²) ≤ 64 E(Gf)²`.
Für `0 ≤ v ≤ 1` ist
`sqrt(I²+128²v²)−I ≥ 64v²` bei `0 ≤ I ≤ 1/4`
(durch Quadrieren). Mit `I(Ef)=E I(f)+Var(f)` folgt der Einzelfall.

Zur Induktion mittelt man zuerst im letzten Faktor. Auf diese Mittelung
wende man die Aussage für die übrigen Faktoren an. Die erste Komponente
I des dortigen Normvektors ist höchstens das Mittel der Einzelfaktor-Norm
über den letzten Faktor. Jede übrige Komponente ist durch das Mittel
der entsprechenden Komponente beschränkt (Konvexität des positiven
Teils und Dreiecksungleichung in L²). Die Dreiecksungleichung für die
äußere euklidische Norm liefert die Behauptung. ∎

**Folgerung.** Wenn `1 ≥ g ≥ f ≥ 0` und `g(x) ≥ f(x−z e_i)` für alle
erlaubten Schritte z des Faktors i, so ist bei n Faktoren

```
Var(f) ≤ 128√n E(g−f).
```

Wende das Lemma auf die Indikatoren `1_{f>t}` an. Jeder Gradient ist
höchstens 1 und verschwindet außerhalb von `{f ≤ t < g}`. Integrieren
über t in [0,1] gibt die Behauptung, denn die Varianz des Integrals
ist höchstens das Integral der Varianzen (Jensen nach Zentrierung).

## 3. Beweis von Satz 1

Fixiere bei vorhandener ∞-Spalte ihren Wert w in beiden Blättern.
Sonst gibt es nur einen Schnitt. Beide Blattteile im Schnitt haben
dieselbe Größe L, weil zwei endliche Spalten unabhängig sind.
Bezeichne die Einschränkungen mit B_w, A_w und setze
`c_w=|A_w|−|B_w| ≥ 0` durch eine endliche Paarverschiebung.
Es gilt `Σ c_w=c`.

Projiziere auf die n endlichen Koordinaten außerhalb R. Jede Faser
in jedem Blattteil hat Größe `p^{r−2}`. Schreibe f und g für die
Faserdichten von B_w und A_w. Interne Paare in R geben `g ≥ f`,
Paare zwischen i außerhalb und j in U geben

```
g(x) ≥ f(x−e_i/(i−j)).
```

Die Folgerung aus §2 und das Reservelemma geben
`Var(f) ≤ 128√p c_w/L`.

Innerhalb einer Faser wähle eine feste interne Verschiebung y₀.
Für jede interne Verschiebung y liegen die beiden verschobenen
Fehlmengen in derselben A-Faser. Daher ist das normierte symmetrische
Differenzmaß höchstens `2(g(x)−f(x))`. Auf der B-Seite ist dies
das mittlere Quadrat der Differenz des Fehlmengenindikators F
unter Translation um `y−y₀`.

Identifiziere die Faser per Translation mit dem Kern der Prüfmatrix
auf R. Seine Charaktere werden durch Vektoren a modulo Zeilenraum
dargestellt. Für jeden nichttrivialen Charakter gibt es nach Teil 1
des Reservelemmas mit `s=a·y₀` ein y mit
`|χ(y−y₀)−1| ≥ 4/(10N)` (Sehnenabschätzung auf dem Einheitskreis).
Parseval, summiert über alle internen Paare, gibt somit

```
(4/(10N))² f(x)(1−f(x)) ≤ 2 binom(r,2) (g(x)−f(x)).
```

Setze `H_p=2 binom(r,2)(10N/4)²=O(log^10 p)`.
Mit `β=|B_w|/L` folgt aus der Varianzzerlegung

```
L β(1−β) ≤ (128√p + H_p)c_w.
```

Um eine Knotenüberdeckung im Schnitt zu erhalten, lösche den
kleineren der beiden besetzten Blattteile. Das kostet höchstens
`c_w + L min(β,1−β) ≤ (1+256√p+2H_p)c_w`.
Zwischen verschiedenen Schnitten sind nur Konflikte über `e_∞`
möglich. Wegen `B+e_∞ ⊆ A` sind es genau c Kanten, für die jeweils
ein Endpunkt genügt. Summation beweist Satz 1. ∎

Die Trennung der ∞-Spalte ist wesentlich für dieses Argument.
Der Charakter nur auf dieser Spalte mit Frequenz 1 hätte auf allen
Paarverschiebungen Phasen 0 oder 1 modulo p. Bei einer Aufteilung
nach w dürfen die bevorzugten Blätter wechseln.

## 4. Grenze der Reduktion und Kontrollen

**Beispiel ohne Perioden (C).** Wähle alle endlichen Spalten und
schreibe Y für die Menge der d = binom(p,2) Verschiebungen.
Wähle in C sukzessive `Q/p⁴+1` Punkte B mit paarweise disjunkten
Mengen b+Y. Jeder gewählte Punkt sperrt höchstens d² Kandidaten
(Differenzen aus Y), also reicht der Platz. Setze `A=B+Y`.
Dann blockiert T und `c=(d−1)(Q/p⁴+1) ∼ Q/(2p²)` liegt im Fenster.
Jeder Ersatzpunkt ist für mindestens eine Fläche unverzichtbar.
Wegen `|T| ≡ −1 mod p` gibt es keine nichttriviale Translationsperiode
und keine Darstellung als volles Urbild unter einer linearen Abbildung
mit nichttrivialem Kern. Das Beispiel illustriert die Reichweite der
Hypothese, ohne eine untere Schranke für M/c zu beanspruchen.

**Hürde (exakte Identität, C).** Wähle bei beliebigem T ein lineares
Bezugsblatt C und zerlege die übrigen Punkte nach Syndrom d in A_d.
Für jedes Paar I bezeichne y_I(d) den eindeutigen Vektor auf I mit
Syndrom d. Dann gilt auf C

```
Σ_{d≠0} 1_{A_d}(b+y_I(d)) = 1_B(b) + E_I(b),
E_I ≥ 0,    Σ_b E_I(b) = c.
```

Das ist die Flächenzählung, da jede Translation bijektiv auf ihr
Blatt geht. Schon bei zwei Ersatzsyndromen darf sich die Aufteilung
der linken Seite mit I ändern. Kleine Differenzen der Summen liefern
keine kleinen symmetrischen Differenzen der einzelnen verschobenen
Mengen. Außerdem wirken auf die äußeren Fasern verschiedene Schritte.
Es fehlt eine Kontrolle dieser Umbesetzungen für alle Paare zugleich.
Satz 1 erzwingt daher keinen Lift kleinen Korangs. Er schließt für
Primzahlen in dieser Klasse ein lineares Wachstum von M/c aus,
lässt langsameres Wachstum offen.

**Rechnung C.** [Skripte](../../scripts/fernziel/lemma_z_allgemein_astra/)
mit `bash scripts/fernziel/lemma_z_allgemein_astra/run_all.sh`.
Bei p=5 werden beide Spaltentypen direkt über alle Projektionen geprüft,
einschließlich Wegnahme jedes einzelnen Ersatzpunkts. Die minimale
zyklische Breite der Charakterphasen über alle nichttrivialen Charaktere
beträgt 3 bzw. 1. Im gerichteten Produkt zweier Dreierzyklen prüft das
Skript alle 512 Indikatoren. Bei p=2³¹−1 prüft es nur die numerischen
Trennschranken des Gitterarguments, zusätzlich die Verdopplungsformel
für Newtonkoeffizienten in Graden 2 bis 19. Diese Kontrollen ersetzen
keine Gegenlese und ergeben keine effektive Schwelle für (St*).

## 5. Strategie für allgemeine Schichten

**Empfehlung.** Ich würde zuerst untersuchen, wie ein großes Matching
unter dem Fixieren von Koordinaten aussieht. Die Blattwahl darf dann
vom Schnitt abhängen. Man muss weder T global linearisieren noch jeden
Schnitt klassifizieren. Entscheidend ist, ob die Schnitte mit vielen
verbleibenden Matchingkanten eine einfache Beschreibung haben.
§5.1 beziffert, wie genau zwei Blätter dafür passen müssen. §5.2 gibt
eine notwendige Bedingung für jedes Gegenbeispiel, §5.3 einen konkreten
Test für den noch fehlenden Schritt. §§5.4–5.5 behandeln drei
Syndrome in arithmetischer Folge 0, d, 2d.
Alles Bewiesene hier hat Belegart C,
die Forschungsziele sind offen.

### 5.1 Wie teuer ist ein drittes Blatt?

**Satz 2 (Handbeweis C).** Sei S eine beliebige blockierende Menge in
`F_p^n`, `p−√p ≤ n ≤ p`, mit Überschuss `b=|S|−p^{n−2}`.
Wähle zwei verschiedene Nebenklassen eines linearen
`[n,n−2,3]`-Codes und bezeichne mit e die Zahl der Punkte außerhalb
ihrer Vereinigung. Für große p gilt gleichmäßig

```
τ(S) ≤ A_p b + B_p e,
A_p = 2 + 512√p + 2H_p,       B_p = 1 + 256p + 2H_p,
H_p = O(log^10 p).
```

Auch bei dieser Verkürzung enthalten die endlichen Spalten nach
Normierung wie in §1 eine verschobene Kopie der dort konstruierten
Reserve. Höchstens `(p−n+1)r < p` Translationen treffen einen fehlenden
Index. H_p wird mit derselben Reserve wie in §3 gebildet.

*Beweis.* Übersetze das erste Blatt auf C. Schneide wie in §3 nach ∞,
falls vorhanden. Im Schnitt w seien L die Größe eines Blattteils,
b_w der Überschuss des gesamten Schnitts über L und e_w die Zahl der
Punkte außerhalb beider Blattteile. Die endlichen Paare garantieren
`b_w ≥ 0`, die Summen sind b und e. Verwende wieder f für die Dichte
der Fehlmenge im ersten Blatt und g für die Dichte im zweiten. Schreibe
h für die Zahl der übrigen Punkte je Faser geteilt durch `p^{r−2}`.
Dabei kann h größer als 1 sein. Setze

```
D = g+h−f ≥ 0,       E D = b_w/L,       E h = e_w/L.
```

Die erste Ungleichung folgt durch Zählen der Flächen eines internen
Paares in derselben Faser. Für jedes interne y fehlen höchstens h
(in Fasereinheiten) der verschobenen Fehlpunkte in der zweiten Menge.
Zwei solche verschobenen Mengen haben daher Vereinigung von Maß
höchstens `g+2h`, also symmetrische Differenz höchstens `2(D+h)`.
Parseval wie in §3 ergibt

```
E I(f) ≤ H_p (b_w+e_w)/L.
```

Für ein gemischtes Paar i,j aus §3 setze `z=1/(i−j)` und
`q_i(x,z)=(f(x−z e_i)−g(x))_+`, wobei e_i der Einheitsvektor ist.
Für jedes feste Paar gilt `E_x q_i(x,z) ≤ e_w/L`. Tatsächlich verlangt
jeder nicht im zweiten Blatt gedeckte Fehlpunkt einen Punkt außerhalb
beider Blätter in seiner Fläche. Für dieses Paar sind alle diese Flächen
disjunkt, auch über die Fasern hinweg.

**Hilfsrechnung (C).** Für beliebige nichtnegative Fehler q_i im Produkt
aus §2 setze

```
V_i(x)² = E_z (f(x−z e_i)−f(x)−q_i(x,z))_+².
```

Dann gilt

```
I(E f) ≤ E sqrt(I(f)² + 256² Σ_i V_i²) + 128 Σ_i E q_i.
```

In einem Faktor gilt punktweise nach Mittelung über z
`(Gf)² ≤ 2V² + 2 E_z q`, weil der abgezogene Anteil höchstens
`min(q,1)` ist. Also ist die Varianz nach §2 höchstens
`128 E V² + 128 E q`. Nun gilt
`sqrt(I²+256²v²) ≥ I+128v²` für `0 ≤ v ≤ 1`, `0 ≤ I ≤ 1/4`.
Bei der Induktion über die Faktoren mittelt man mit f auch die q_i
der verbleibenden Faktoren. Die positive Differenz nach Abzug von q_i
ist gemeinsam konvex in beiden Funktionswerten und q_i. Daher greift
die Normabschätzung aus §2 unverändert. Der additive Fehler des letzten
Faktors tritt nur in der ersten Normkomponente auf und lässt sich durch
die Dreiecksungleichung einmal nach außen ziehen. Das beweist die Formel.

Mit obiger Wahl der q_i ist `V_i ≤ (g−f)_+ ≤ D`. Es folgt direkt

```
L I(E f) ≤ H_p (b_w+e_w) + 256√p b_w + 128p e_w.
```

Lösche alle e_w Ausnahmen und den kleineren besetzten Blattteil.
Der zweite Teil hat Größe `L E f + b_w−e_w`. Daher genügen insgesamt
`e_w+b_w+2L I(E f)` Löschungen im Schnitt. Nach Entfernung der
Ausnahmen wechseln Konflikte zwischen Schnitten nur um e_∞.
Fixiere ein Paar aus ∞ und einer endlichen Spalte. Alle verbleibenden
Schnittwechsel liegen in dessen Flächen, mit höchstens einer Kante je
Fläche, da jedes Blatt dort genau einen Punkt hat. Jede solche Fläche
verbraucht mindestens eine Einheit des ursprünglichen Überschusses b.
Das gibt den Satz. ∎

**Konsequenz (C).** Schon `e=o(b)` genügt für `τ=o(pb)`.
Für das eigentliche Ziel mit festem θ reicht sogar
`e ≤ δb` mit `256δ < θ` für große p. Die Schranke misst Ausnahmen
relativ zum Überschuss. Ein Fehler von `o(|S|)` kann im Fenster um
mehrere Potenzen von p zu groß sein.

### 5.2 Was muss ein Gegenbeispiel in den Schnitten hinterlassen?

**Schnittkriterium (Handbeweis C).** Fixiere ein Matching der Größe M
in T. Wähle gleichverteilt k Koordinaten, `0 ≤ k ≤ √p`, und zerlege T
nach ihren Werten in Schnitte S mit `n=p−k` freien Achsen. Jeder Schnitt
blockiert und `Σ_S b_S=c` für jede Wahl der Achsen. Eine Kante bleibt
mit Wahrscheinlichkeit mindestens

```
ρ = (p−k)(p−k−1)/(p(p−1))
```

erhalten, denn sie unterscheidet sich in höchstens zwei Koordinaten.
Setze `m_S` gleich der Zahl erhaltener Matchingkanten im Schnitt.
Damit ist `E Σ_S m_S ≥ ρ M`.

Wähle in jedem Schnitt unabhängig die günstigste der folgenden
Abschätzungen. Auch die Koordinaten und Symbole dürfen je Schnitt
umbenannt werden.

| Nachweis im Schnitt | Obergrenze für m_S |
|---|---|
| Exaktes OA D der Länge n und Stärke n−2, Index 1 | Anzahl der Punkte von S außerhalb D |
| Zwei parallele Blätter mit e_S Ausnahmen | A_p b_S + B_p e_S |
| Kein Strukturwissen | min(⌊#S/2⌋, binom(n,2) b_S) |

Die erste Zeile folgt aus Mindestabstand 3. Für die letzte ordne jeder
Kante ein freies Koordinatenpaar zu, das ihre Differenz trägt. Je Paar
trägt eine Fläche mit u Punkten höchstens `⌊u/2⌋ ≤ u−1` Kanten.

Für eine konkrete Zielkonstante θ aus Route A setze `λ=θ/4`.
Nenne einen Schnitt erklärt, wenn eine der drei Schranken höchstens
`λ p b_S` ist. Dazu genügt etwa `e_S ≤ θ b_S/2048` für großes p.
Auch alle Schnitte mit `b_S ≥ p^{n−2}/(2λp−1)` sind erklärt.
Für `M ≥ θpc` folgt notwendig

```
E Σ_{S unerklärt} m_S ≥ ρ M − λpc ≥ (ρ−1/4) M.
```

Also bleiben bei jeder solchen Schnitttiefe asymptotisch mindestens
drei Viertel des Matchings im Erwartungswert unerklärt. Umgekehrt
würde es für (St*) genügen, für jedes größte Matching bei irgendeinem
solchen k im Mittel mindestens die Hälfte der ursprünglichen Kanten
in erklärten Schnitten wiederzufinden, denn dann wäre
`M/2 ≤ λpc`. Dieses hinreichende Ziel kann man auf Matchings mit
`M ≥ θpc` beschränken. Die Rechnung setzt keine untere Fensterschranke
für einzelne Schnitte voraus.

**Warum diese Gewichtung?** Eine Aussage über den Anteil der Schnitte
allein kann das Ziel verfehlen. Schon `binom(n,2)b_S` erlaubt bei
`n ∼ p`, dass Schnitte mit nur `O(c/p)` Gesamtüberschuss die gesamte
kritische Größenordnung `pc` tragen. Für einen Test ziehe man daher
zuerst eine gleichverteilte Matchingkante und dann k Achsen außerhalb
ihres Differenzträgers. So sieht man genau ihren Schnitt bedingt auf
Erhaltung. Die unbedingte Erhaltungswahrscheinlichkeit liegt zwischen
ρ und 1 und muss beim Zurückrechnen mitgeführt werden.

### 5.3 Nächster Angriff und Entscheidung über die Route

**Erste Priorität (offen) — Reparatur in den Schnitten.** Für eine
erhaltene Kante untersuche im Schnitt ein Ankerpaar J. Über jedem
Wort u auf den übrigen n−2 Achsen steht eine nichtleere Liste L(u)
von Wertepaaren auf J. Zusammen haben diese Listen genau b_S Einträge
über die Mindestgröße hinaus. Wähle je einen Vertreter F(u).

**Reparaturkriterium (C).** Gelingt es, F durch Änderungen an r Stellen
zu einer Abbildung G mit einem exakten OA als Graph zu machen, so gilt
`m_S ≤ b_S+r`. Denn alle unveränderten Vertreter sind konfliktfrei.
Für die erste Zeile in §5.2 reicht also `r ≤ (λp−1)b_S`. Das ist ein
wesentlich größeres Fehlerbudget als bei den Ausnahmen in Satz 2.

Ein konkreter Ansatz zur Reparatur nutzt zwei Arten von Bedingungen an G.

1. Auf jeder Achsenlinie in u sind beide Komponenten von G Permutationen.
2. Auf jeder Koordinatenebene in u nimmt G alle p² Wertepaare an.

Zusammen sind sie äquivalent zur OA-Bedingung, indem man die beiden
weggelassenen Achsen nach der Zahl ihrer Elemente in J sortiert.
Für F fehlen **je Achsenwahl über alle zugehörigen Linien bzw. Ebenen
zusammen höchstens b_S Werte**. Denn die gestrichenen b_S Listenpunkte
ergänzen jede dieser Projektionen zur Surjektion. Auch diese Aussage
ist eine Zählung (C). Die bloße Summe der Fehler kostet quadratisch
viele Achsenwahlen.

**Arbeitsfrage (offen).** Lassen sich die Reparaturen verschiedener
Ebenen auf gemeinsamen Linien so wählen, dass ihre Änderungen dieselben
Stellen treffen? Als erstes würde ich auf dreidimensionalen Schnitten
des Definitionsbereichs die jeweils minimalen Reparaturmengen für
zwei sich schneidende Ebenen vergleichen. Zu messen ist die kleinste
Größe der Vereinigung bei *übereinstimmenden neuen Werten* auf der
Schnittlinie, auch wenn eine der beiden Reparaturen dafür größer
werden muss. Dann auf vier Achsen testen, ob die paarweisen Wahlen
gleichzeitig möglich sind. Lokale Verträglichkeit allein liefert noch
keine globale Reparatur.

**Zweite Priorität (offen) — zwei Blätter bei gescheiterter Reparatur.**
Nach Wahl der Symbolnamen hat ein Paar paralleler Blätter über J die
Form `G_0(u)=Wu+a`, `G_1(u)=Wu+a+d` mit festem `d ≠ 0`.
Die Prüfmatrix `[−W | Id₂]` muss paarweise unabhängige Spalten haben.
Ein direkt prüfbares Ziel ist daher

```
Σ_u # ( L(u) ∖ {G_0(u),G_1(u)} ) ≤ θ b_S / 2048.
```

Die Summe ist exakt e_S (C). Alle Listenpunkte müssen eingehen.
Nur die gewählten Vertreter zu testen könnte b_S Ausnahmen übersehen.
Die zweite Zeile von §5.2 erlaubt also eine Alternative zur simultanen
Reparatur, falls die konkurrierenden Werte durch eine gemeinsame
Translation beschrieben werden können.

**Wann die Strategie wechseln?** Ein Schnitt mit großem Reparaturbedarf
und vielen Ausnahmen widerlegt für sich genommen nichts. Bleiben aber
bei allen getesteten Schnitttiefen gerade die *Matchingkanten* überwiegend
in solchen Schnitten, würde ich als nächstes die kleinste Erweiterung
von §5.1 untersuchen, drei Blätter mit Syndromen 0, d, 2d.
Auf jeder inneren Faser haben dann die Fourierkoeffizienten der drei
Indikatoren bei einem nichttrivialen Charakter χ nach Identifikation
der Blätter durch 0, y₀, 2y₀ die Form

```
a₀ + z_y a₁ + z_y² a₂ = Fehler_y,    z_y = χ(y−y₀),
```

wobei y die internen Paarverschiebungen für d durchläuft. Man nimmt
`a_j = E_x 1_S(x+j y₀) conjugate(χ(x))` in Kernkoordinaten x
mit festem Faserursprung. Transformation der Summe
`Σ_j 1_S(x+j y)` liefert die Formel. Der konstante Anteil 1
verschwindet, der Fehler ist der Fourierkoeffizient des nichtnegativen
Flächenüberschusses (C).

### 5.4 Drei Phasen auf der Reserve

**Lemma (Handbeweis C).** Für die Reserve aus §1 und jeden
nichttrivialen Kerncharakter gibt es drei z_y mit paarweisen
Abständen mindestens `4ε`, wobei `ε=1/(100N²)`.

*Beweis.* Schreibe die Steigungen `a·y` als Punkte des Kreises
`R/Z` durch Division der Restvertreter durch p. Der gemeinsame Abzug
von `a·y₀` spielt für die Abstände keine Rolle. Fehlen drei Punkte
mit paarweisem Kreisabstand mindestens ε, so überdecken zwei Kreisbögen
vom Radius ε mit Zentren s,t aus den Steigungen alle Punkte
(maximale getrennte Teilmenge). Ein einziges Zentrum oder Abstand
`dist(s,t) ≤ 5ε` widerspricht schon §1.

Betrachte auf einer Stufe eines Gitters die Steigungen auf
aufeinanderfolgenden Einzelschritten. Zwei benachbarte solche
Steigungen u,v erfüllen `u+v=2w` auf dem Kreis, wobei w die Steigung
über beide Schritte ist. Lägen u,v in verschiedenen Bögen, gäbe die
Zuordnung von w zu einem der Bögen `dist(s,t) ≤ 4ε`.
Also liegen alle Einzelschritte dieser Stufe im selben Bogen.

Liegt eine Steigung über l Schritte im anderen Bogen, dann folgt
durch Summieren der Einzelschritte
`dist(ls,lt) ≤ 2lε`. Folglich liegen **alle** mit l multiplizierten
Steigungen der Reserve innerhalb `3lε ≤ 1/(10N)` von ls.
Dies widerspricht §1 für den Vektor la, weil `1 ≤ l ≤ N < p` und
der Charakter somit nichttrivial bleibt.

Also benutzt jede Stufe nur einen Bogen. Benachbarte Stufen haben
eine gemeinsame Sekante (Schritt 1 bzw. 2 vom Startpunkt aus).
Damit liegt jedes ganze Gitter in einem Bogen. Der lokale Gitterbeweis
aus §1 erzwingt auf jedem Gitter eine affine Funktion, auch wenn
verschiedene Gitter zunächst verschiedene Zentren benutzen.
Die Überlappung an jeweils zwei festgelegten Punkten verklebt sie zu
einer einzigen affinen Funktion auf R. Widerspruch. Der Übergang
vom Kreisabstand zur Sehnenlänge liefert den Faktor 4. ∎

**Folgerung (C).** Sei S in den drei genannten Blättern enthalten.
Fixiere wieder alle äußeren Koordinaten und gegebenenfalls ∞.
Seien f_j die drei inneren Dichten und `D=Σ_j f_j−1`.
Dann gilt in jeder solchen Faser

```
Σ_j f_j(1−f_j) ≤ O(N^12 r²) D.
```

Denn die Vandermonde-Matrix der drei ausgewählten Phasen hat
Determinantenbetrag mindestens `(4ε)³` und ihre Kofaktoren haben
Betrag höchstens 2. Nach Inversion ist die Summe der drei
Koeffizientenquadrate höchstens `O(ε^{−6})` mal der Summe der
Fehlerquadrate über alle internen Paare. Dies erlaubt eine andere
Auswahl je Charakter. Der Flächenüberschuss liegt punktweise in
`{0,1,2}` und hat Mittel D, also zweites Moment höchstens 2D.
Parseval über die nichttrivialen Charaktere gibt die Behauptung.

### 5.5 Was die Linienrechnung bereits liefert

**Linienabschätzung (Handbeweis C).** Für eine äußere Koordinate i
und einen gemischten Schritt z aus §3 gilt entlang jeder i-Linie

```
f₀(t) + f₁(t+z) + f₂(t+2z) = 1 + E_z(t),     0 ≤ E_z(t) ≤ 2.
```

Hier bezeichnet E_z den Überschuss, keine Erwartung. Das folgt wie
in §3 durch die drei möglichen Blattpunkte einer Fläche, gemittelt
über die innere Faser. Der Mittelwert von E_z auf der Linie ist gleich
dem Linienmittel von D, unabhängig von z.

Man kann U in §1 so wählen, dass für jeden äußeren Index und jede
Nichtnullfrequenz der **Betrag** des mittleren Charakters höchstens
1/4 ist. Dazu ziehe man etwa 2000m statt 40m Punkte. Bei Abweichung
jeder der beiden Komponenten vom Erwartungswert um höchstens 1/8
ist dies für große p erfüllt. Die Fehlerwahrscheinlichkeit je
Index und Frequenz ist nach Hoeffding höchstens
`4 exp(−2000m/128)`, also genügt wieder die Vereinigungsabschätzung.
Die Größe von R bleibt von derselben Ordnung.

Fouriertransformation in t bei Frequenz k ≠ 0 gibt als linke Seite
der transformierten Gleichung die Summe der drei Fourierkoeffizienten
mit Faktoren `1, χ_k(z), χ_{2k}(z)`. Mittelt man das Betragsquadrat
über j aus U mit `z=1/(i−j)`, so hat die Gram-Matrix Diagonale 1 und
Nebeneinträge vom Betrag höchstens 1/4. Ihr kleinster Eigenwert ist
also mindestens 1/2. Mit Parseval und `E_z² ≤ 2 E_z` folgt

```
Σ_{a=0}² Var_t(f_a) ≤ 4 Mittel_t D.
```

Bei D=0 auf der Linie sind somit alle drei Dichten konstant, nach
§5.4 also zwei null und eine eins. Das schließt jeden Farbwechsel
in einer exakten Linie aus.

**Verlust und konkretes Ziel (offen).** Bei positivem Überschuss
liefert die Varianzabschätzung für Produktmaße (Efron–Stein) zunächst
nur

```
Σ_a Var_x(f_a) ≤ Σ_i Σ_a Mittel_{x ohne i} Var_{x_i}(f_a)
               ≤ 4p Mittel_x D.
```

Für die Drei-Blatt-Klasse würde rechts `o(p) Mittel_x D` genügen.
Denn zusammen mit §5.4 ergäbe das
`Σ_a I(Mittel_x f_a) ≤ o(p) Mittel_x D`. Die beiden kleineren
mittleren Dichten kosten zusammen höchstens das Dreifache dieser
Summe plus `4 Mittel_x D`. Für `Mittel_x D ≤ 1/3` sind sie jeweils
höchstens 2/3, sonst ist ihre Summe höchstens `1+Mittel_x D`
und damit höchstens `4 Mittel_x D`.
Nach Löschen dieser beiden Blattteile pro Schnitt kosten Wechsel
über ∞ höchstens den Überschuss wie in §5.1, da sie in Flächen
eines festen Paares mit ∞ liegen. In jeder solchen Fläche mit u
ursprünglichen Punkten genügen höchstens u−1 weitere Löschungen.

Ich würde daher die Deckungsungleichungen entlang der
gemischten Schritte **vor** dem Summieren über i auswerten. Ein
hinreichendes Zwischenziel wäre für jede Farbe a eine Familie von
Schrittgesetzen mit der Lücke aus §2, so dass
`(f_a(x−z e_i)−f_a(x))_+ ≤ H(x)+q_i(x,z)` gilt, mit
`Mittel H = o(√p) Mittel D` und
`Σ_i Mittel q_i = o(p) Mittel D`, H und q_i nichtnegativ.
Die Hilfsrechnung in §5.1 würde dann mit `V_i ≤ H` direkt genügen.
Entscheidend ist ein gemeinsames H für alle Achsen. Die obige
Linienrechnung allein liefert es nicht. Eine bloße Mittelung der
Blattdichten ohne die Indikatoren in den Fasern scheitert bereits an
[Satz F zur gebrochenen Kompression](LEMMA_Z_ST_OPUS.md).

**Kontrolle (Rechnung C).** Das Skript zählt zusätzlich für alle
endlichen Spalten bei p=5 und 7 die verschiedenen Phasen jedes
nichttrivialen Kerncharakters. Das Minimum ist 4 bzw. 5. Dies prüft
weder die asymptotische Trennung auf der dünnen Reserve noch das
offene Zwischenziel.

**Stand.** Der direkte Weg zu (St*) wäre ein Reparatur- oder
Struktursatz mit der Kantengewichtung aus §5.2. Die Drei-Blatt-Frage
isoliert eine mögliche Ursache seines Scheiterns. Sie ist für sich
allein keine Reduktion der allgemeinen Frage. Für einen numerischen
Gegenversuch muss ein tatsächliches Matching vorgelegt werden.
Große Abstände zu den getesteten Blättern liefern keine Untergrenze
für M.
