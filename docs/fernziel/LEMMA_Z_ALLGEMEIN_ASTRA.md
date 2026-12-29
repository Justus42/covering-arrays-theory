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
