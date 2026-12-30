Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z · Wege zwischen schweren Flächen bei Korang sechs und sieben

Astra · Basis main `8a556f5` · [H] Handbeweis C ohne Fremdgegenlese · [Ü] Eingang · [R] endliche Rechnung · [O] offen

## Ergebnis zuerst

**[H] Variante (a) mit fester Grenze 7.** Sei q eine Primzahlpotenz,
$Q=q^{q-2}$ und nach separaten Symbolumbenennungen

$$
 T=\{x\in\mathbb F_q^q:\Lambda x\in W\},\qquad
 \Lambda=(v_1,\ldots,v_q),\quad V=\mathbb F_q^r,\quad W\subseteq V.
$$

Unter (i) Mindestabstand mindestens zwei, (ii) jede 2-Fläche getroffen
und (iii) $|T|-Q\le 2CQ/q^2$ für festes C gilt

$$
 \boxed{P_2(T)=o(qQ)}
$$

in beiden folgenden Fällen, jeweils für beliebiges W.

* **Satz 6.** $r=6$, je sechs Spalten unabhängig, beliebige Charakteristik.
* **Satz 7.** $r=7$, ungerade Charakteristik, Spalten auf einer
  rationalen Normkurve, projektiv verschieden. Das heißt bis auf Basiswahl,
  Skalierungen und Reihenfolge $v(t)=(1,t,\ldots,t^6)$ für $t\in\mathbb F_q$.

Damit scheitert (v) auch ohne (iv). Für die Normkurve in Charakteristik
ungleich zwei gilt dies durchgehend für $2\le r\le7$ [H/Ü], bei $r\le4$
durch die Fasersumme unten, bei $r=5$ durch
[Nr. 442](LEMMA_Z_FENSTER_E_ASTRA.md) mit $H_4=4$.
Das Ziel mit Reserven steht in [Opus §2.1](GEGENLESE_LEMMA_Z_FERMAT_ENTROPIE_OPUS.md)
und Nr. 441. Der Beweis verwendet keine Aussage aus Nachtrag 368.

**[H] Idee.** Im Quotienten nach zwei Spalten betrachten wir die
Überschüsse als Punktgewichte. Eine typische Gerade durch einen schweren
Punkt trägt fast ihr ganzes Gewicht an diesem Punkt. Sonst gäbe es zu
viele Wege mit Richtungswechsel (§2). Das erzwingt im Quotienten nach
einer Spalte viele Schnittpunkte schwerer Geraden. Häufen sie sich an
gemeinsamen Zentren, kollidieren die Symbole (§4). Bei Rang sechs
erzwingt das eine Viererschnittrechnung. Bei Rang sieben liefert die
Geometrie der Sekanten die dafür fehlende Abschätzung (§§5–6).

**[O]** Eine mit q wachsende Ranggrenze, allgemeine Bögen bei Rang sieben
und das unbedingte $(Z_E)$ bleiben offen. §7 benennt die Dimensionshürde.

## 1. Notation und Zählmaß [H]

Alle kleinen o gelten für $q\to\infty$ bei festem C. Schreibe
$n=r-2$, $N=q^{n-2}$, $D=2C$. Für $B_{ij}=\langle v_i,v_j\rangle$
auf $V/B_{ij}$ sei
$e_{ij}(z)=|W\cap(z+B_{ij})|-1$ mit beliebigem Repräsentanten.
Alle verwendeten Spaltenpaare sind unabhängig. Jede Klasse kommt bei
$q^{q-r}$ Restwörtern vor, da die übrigen Spalten den Quotienten erzeugen.
Die zwei freien Symbole durchlaufen die Klasse bijektiv. Damit

$$
 0\le e_{ij}\le q-1,\qquad
 \sum_z e_{ij}(z)=|W|-q^n=\delta\le DN,\qquad
 2P_2=q^{q-r}\sum_{i<j}\sum_z e_{ij}(z)(1+e_{ij}(z)).
$$

Die obere Punktschranke folgt aus (i), die untere aus (ii).
Für $r\le4$ ist $\delta=O(1)$ und $P_2=O(Q)$.
Im Folgenden ist $n=4$ oder 5. Angenommen, längs einer Folge gilt
$P_2\gg qQ$. Dann gibt es ein festes $0<a<1$, für das insgesamt
$\gg qN$ Tripel $(i,j,z)$ mit $e_{ij}(z)\ge aq$ existieren.
Denn die kleineren Einträge tragen höchstens
$\binom q2 DN(1+aq)$ zur Doppelsumme bei, jeder andere höchstens $q^2$.

Bei der Normkurve kann man den Parameter eines fehlenden Punkts nach
unendlich schicken. Basiswechsel auf den homogenen Monomen eines Grades
realisieren die gebrochen linearen Parameterwechsel. Projektion von
einem Kurvenpunkt liefert wieder eine Normkurve eines Grades weniger:
Nach Verschieben dieses Punkts nach unendlich fällt die letzte Koordinate
weg. Die übrigen Parameter sind endlich. Iteration erlaubt dasselbe
nach mehreren Projektionen. Für endliches h realisiert auch
$(x_s)\mapsto(x_{s+1}-h x_s)_s$ die Projektion, denn $v(t)$ geht auf
$(t-h)v(t)$ kürzerer Länge. Die Richtungen bleiben also in allen
benutzten Quotienten in allgemeiner Lage (Vandermonde).

## 2. Punktgewichte und Wege [H]

**Lemma P.** In Dimension n seien höchstens q verschiedene Richtungen
gegeben, bei $n=4$ je vier unabhängig (auch kleinere Teilmengen),
bei $n=5$ auf der Normkurve wie in Satz 7. Punktgewichte $0\le w\le q$
haben Summe höchstens $DN$. Für eine affine Gerade L dieser Richtungen
sei $S_L=\sum_L w$, $R_L=S_L-\max_L w$. Für jedes feste $\epsilon>0$ gilt

$$
 \sum_{L:R_L\ge\epsilon q}S_L=o(qN). \tag{P}
$$

**Ausdünnung.** Andernfalls ist auf diesen Geraden die Summe der Reste
$\gg qN$, da $S_L\le(1+1/\epsilon)R_L$. Ihre Anzahl ist höchstens
$DN/\epsilon$. Entferne iterativ Punkte auf weniger als $\gamma q$
verbliebenen Geraden und Geraden mit aktuellem Rest unter $\gamma q$.
Ein Punktverlust verringert die Restsumme um höchstens sein Gewicht
mal seinen aktuellen Grad. Die Gesamtkosten sind höchstens
$\gamma qDN+\gamma qDN/\epsilon$. Für genügend kleines festes
$\gamma>0$ bleibt ein Kern mit positiver Restsumme.

Starte in einem Punkt positiven Gewichts und gehe entlang verbliebener
Geraden zu jeweils anderen Punkten positiven Gewichts, mit paarweise
verschiedenen Richtungen. Gewichte einen Weg mit dem Produkt der
Gewichte aller besuchten Punkte außer dem Start. Pro Schritt gibt es
mindestens $\gamma q-O(1)$ Richtungen und je mindestens $\gamma q$
Zielgewicht, auch nach Ausschluss des aktuellen Punkts.

**Dimension vier.** Zwei Schritte geben $\gg q^4$ Weggewicht. Die
Enddifferenz bestimmt die beiden Richtungen und Koeffizienten bis auf
Reihenfolge, da jede Vereinigung zweier Paare unabhängig ist.
Das Weggewicht ist höchstens $2qDN=O(q^3)$, Widerspruch.

**Dimension fünf.** Wir verwenden das unabhängig bewiesene Lemma R
aus §6. Für jeden Startpunkt z im Kern mit positivem Gewicht gibt es
$\gg q^2$ geordnete Richtungspaare k,l, für die

$$
 \sum_{s,t\ne0} w(z+s v(k)+t v(l))\ge \gamma q. \tag{5}
$$

Wähle zu jeder ersten Richtung k einen anderen Kernpunkt positiven
Gewichts auf der Geraden und gehe von dort in jeder weiteren
Kernrichtung l außer k. Alle diese zweiten Schritte liegen abseits
der beiden Achsen. Nach Lemma R gibt es nur $O_{\gamma,D}(1)$ solche
Startpunkte. Schon die Geraden durch einen einzigen Kernpunkt erfordern
aber mindestens $\gamma q$ verschiedene weitere Kernpunkte.
Dies beweist (P).

## 3. Wechsel der freien Achse [H]

Arbeite bei festem i in $A_i=V/\langle v_i\rangle$ mit dem injektiven
Bild X von W. Bezeichne Bilder von Spalten wieder mit ihren Indizes.
Eine j-Gerade L hat Gewicht $w(L)=|L\cap X|-1=e_{ij}(z)$, wobei z
ihr Punkt im weiteren Quotienten nach j ist. Für eine andere Richtung k
sei F die affine jk-Ebene durch L. Dann

$$
 S(F)=|F\cap X|-q
 =\sum_{L'\subset F,\ L'\parallel j} w(L')
 =\sum_{M\subset F,\ M\parallel k}w(M).
$$

Nenne F schlecht bei Schwelle $\epsilon$, wenn auf mindestens einer
Seite nach Weglassen eines Maximums mindestens $\epsilon q$ bleibt.
Für jede Seite ist dies genau der Test aus (P) im entsprechenden
Zweispaltenquotienten. Über alle i,j,k,F zusammen gilt also

$$
 \sum_{i,j,k,F\ {\rm schlecht}} S(F)=o(q^3 N). \tag{4}
$$

Hier wird über die dritte Richtung bereits in (P) summiert. Die Schranke
ist gleichmäßig, denn ein Verstoß auf einer Teilfolge wäre selbst eine
Folge im Widerspruch zu (P).

Fixiere $b=a/2$ und $0<\epsilon_0< a/10$. Nenne Geraden ab Gewicht
$bq$ schwer. Für $0<\epsilon\le\epsilon_0$ gilt für jede j-Gerade mit
$w(L)\ge aq$ und jede gute jk-Ebene durch sie die folgende Aussage. Es gibt genau eine
k-Gerade M darin mit $w(M)\ge bq$. Sie hat sogar Gewicht
$\ge w(L)-\epsilon q$. Beide Geraden schneiden sich.
Allgemein gibt es in einer guten Ebene höchstens eine Gerade je Seite
mit Gewicht $\ge bq$. Nach (4) gibt es insgesamt nur $o(q^2N)$
Inzidenzen einer Geraden von Gewicht $\ge bq$ mit einer schlechten
Ebene, für jede feste Schwelle $\epsilon>0$.

## 4. Wenige Zentren mit vielen Richtungen [H]

Wir präzisieren die Wahl der Fehlergröße. Durch eine Diagonalwahl
dürfen wir eine Schwelle $\epsilon=\epsilon(q)\to0$ mit
$\epsilon\le\epsilon_0$ verwenden, für die die letzte Inzidenzschranke
weiter gilt (nacheinander die Schwellen $\epsilon_0/m$, jeweils erst
ab Fehleranteil $\le1/m$). Streiche unter den Geraden mit Gewicht
$\ge bq$ diejenigen mit mehr als $\eta q$ schlechten Richtungen,
wobei $\eta=o(1)$ langsam genug fällt. Das kostet $o(qN)$ Geraden
über alle i, etwa mit der Quadratwurzel des Inzidenzfehlers plus $1/q$
als $\eta$. Nenne die verbleibenden Geraden zugelassen.

**Zentrenlemma.** Für jedes feste $\rho>0$ gibt es über alle i zusammen
$o(N)$ Paare $(i,x)$ mit $x\in A_i$ auf mindestens $\rho q$
zugelassenen Geraden.

Wähle einen Repräsentanten z von x. Für jede dieser m Geraden durch x
mit Richtung j setze
$U_j=\{s:z+sv_i+tv_j\in W\text{ für ein }t\ne0\}$.
Es gilt $|U_j|\ge bq$, weil höchstens ein Punkt bei $t=0$ liegt
und s auf der Zeugenfläche injektiv ist. Wie bei der lokalen
Symbolzählung in [Nr. 442 §2](LEMMA_Z_FENSTER_E_ASTRA.md) gibt Cauchy

$$
 \sum_{j\ne k}|U_j\cap U_k|\ge b^2m^2q-mq.
$$

Also liefern $\gg_{\rho,b} q^2$ geordnete Paare mindestens $b^2q/4$
gemeinsame Symbole. Nur $o(q^2)$ Paare liegen in schlechten Ebenen
nach der Streichung. Für jedes übrige Paar bestimmt die jk-Ebene in
$A_i$ den Punkt x eindeutig, da sie nur eine schwere Gerade jeder
der beiden Richtungen enthält.

Diese Ebene ist zugleich eine i-Gerade im Quotienten $V/B_{jk}$.
Jedes gemeinsame Symbol liefert dort einen anderen Punkt positiven
Gewichts $e_{jk}$: die beiden W-Punkte sind verschieden, und i,j,k
sind unabhängig. Nach Weglassen eines Maximums bleibt mindestens
$b^2q/4-1$. Nach (P) bei fester Schwelle $b^2/8$ gibt es pro j,k
nur $o(N)$ solche Geraden über alle i (verschiedene Bildrichtungen).
Division durch die Anzahl der Paare pro Zentrum beweist die Behauptung.

## 5. Viererschnitte in beiden Rängen [H]

Es bleiben $\gg qN$ zugelassene L mit Gewicht $m\ge aq$.
Für jede gibt es in $q-o(q)$ Richtungen k eine schwere Treffgerade
$M_k$ aus §3. Wir können für fast alle diese L in $q-o(q)$ Richtungen
sogar zugelassene $M_k$ verlangen: Jede gestrichene Gerade kostet
höchstens q Zuordnungen über gute Ebenen, da pro Gegenrichtung nur
eine schwere Gerade in Frage kommt. Das gibt $o(q^2N)$ Verluste,
und die Aussage folgt durch Mitteln.

Fixiere ein solches L der Richtung j mit Quotientenpunkt z in
$V/B_{ij}$. Für zwei dieser Richtungen k,l ist der Überschuss K des
affinen jkl-Dreiraums durch L in $A_i$ über $q^2$ gleich

$$
 K=\sum_{y\in z+\langle k,l\rangle} e_{ij}(y).
$$

Auf den beiden Achsen durch z außerhalb von z liegen zusammen höchstens
$2\epsilon q$ Gewicht wegen der guten Ebenen.
Nenne das Paar auffällig, wenn abseits der Achsen mindestens $aq/4$
Gewicht liegt.

* In Dimension $n=4$ gehört jeder solche Punkt abseits der Achsen zu
  höchstens einem ungeordneten Paar, da je vier Richtungen unabhängig
  sind. Gesamtgewicht $\le Dq^2$ gibt nur $O_a(Dq)$ auffällige Paare.
* In Dimension $n=5$ gibt es nach Lemma R für jedes feste $\beta>0$
  pro i,j nur $O_{a,\beta,D}(1)$ Punkte z mit mindestens $\beta q^2$
  auffälligen Paaren. Streichen dieser L kostet insgesamt $O(q^2)$
  Geraden gegenüber $\gg qN=\Omega(q^4)$.

Nimm etwa $\beta=1/20$. Für jedes übrige L gilt außerhalb der
auffälligen Paare $K\le m+2\epsilon q+aq/4$.
Treffen $M_k,M_l$ die Gerade L in verschiedenen Punkten, so liegen
sie in verschiedenen kl-Parallelebenen des Dreiraums. Jede davon
trägt mindestens $m-\epsilon q$ zum Überschuss bei (summiere entlang
k bzw. l), jede weitere mindestens null. Dies widerspricht der letzten
Schranke, da $m\ge aq$ und $\epsilon\to0$. Durch Mitteln über k
treffen daher mindestens $q/2$ zugelassene Geraden L im selben Punkt.
Da ein Zentrum höchstens q Geraden enthält, entstehen $\gg N$ Zentren.
§4 schließt dies aus.

## 6. Wenige Ausnahmen für die Sekanten der Normkurve [H]

**Lemma R.** Im Fünferraum über einem Körper ungerader Ordnung q
seien $v(k)=(1,k,k^2,k^3,k^4)$ und $w\ge0$ beliebige reelle Gewichte
mit $\sum w\le Dq^3$. Für feste $\alpha,\beta>0$ gibt es höchstens
$O_{\alpha,\beta,D}(1)$ Punkte z, für die mindestens $\beta q^2$
ungeordnete Paare verschiedener Parameter k,l die Bedingung

$$
 \sum_{s,t\in\mathbb F_q^\times} w(z+s v(k)+t v(l))\ge\alpha q \tag{6}
$$

erfüllen. Dabei darf z außerhalb des Trägers liegen.

**Normalen.** Setze $H(x)=(x_{a+b})_{0\le a,b\le2}$ und
$f(x)=\det H(x)$. Für $x=s v(k)+t v(l)$ wie in (6) hat H Rang zwei:
Mit $u(k)=(1,k,k^2)^T$ ist
$H=s u(k)u(k)^T+t u(l)u(l)^T$, die zwei Spalten sind unabhängig.
Der Kern wird vom Koeffizientenvektor g des Polynoms $(X-k)(X-l)$
erzeugt. Damit ist $f(x)=0$ und $\operatorname{adj}H$ ein von null
verschiedenes Vielfaches von $gg^T$. Die Ableitung nach $x_d$ summiert
die Kofaktoren der Gegendiagonale $a+b=d$. Somit ist der Gradient
ein von null verschiedenes Vielfaches des Koeffizientenvektors von

$$
 (X-k)^2(X-l)^2. \tag{7}
$$

Jede feste lineare Hyperebene enthält nur $O(q)$ dieser Normalenpaare.
Denn ihre Gleichung angewandt auf (7) ist ein nichttriviales Polynom
in k,l vom Gesamtgrad höchstens vier. Die fünf Koeffizienten sind
nichtverschwindende homogene Polynome verschiedener Grade
$4,3,2,1,0$ (hier braucht man ungerade Charakteristik).
Die Nullstellenschranke $4q$ folgt etwa durch Betrachten als Polynom
in l vom Grad d: Der Leitkoeffizient hat höchstens $4-d$ Nullstellen
in k und sonst gibt es höchstens d Werte von l.

**Fünf unabhängige Bedingungen.** Fixiere ein z wie im Lemma.
Wähle nacheinander fünf Paare mit (6), deren Normalen unabhängig sind.
Solange weniger als fünf gewählt sind, liegt ihr Spann in einer
Hyperebene. Also bleiben in jedem Schritt mindestens $\beta q^2/2$
Paare für große q. Für jedes gewählte Paar gibt es mindestens
$\alpha q$ Endgewicht an Punkten y wie in (6). Die Punktmengen
verschiedener Paare sind disjunkt, da je vier Kurvenrichtungen
unabhängig sind und beide Koeffizienten nicht null sind. Somit hat
die Menge der geordneten Endpunkttupel $(y_1,\ldots,y_5)$ mit

$$
 f(y_j-z)=0\quad(1\le j\le5),\qquad
 \det(\nabla f(y_j-z))_{j=1}^5\ne0 \tag{8}
$$

Produktgewicht mindestens $(\alpha\beta q^3/2)^5$ für dieses z.

**Rückwärts.** Jedes feste Tupel hat höchstens $4^5$ solche z.
Hier ein elementarer Beweis, der auch weitere Komponenten der
Nullstellenmenge zulässt. Schreibe $F_j(Z)=f(y_j-Z)$, mit Variablen
$Z_1,\ldots,Z_5$. Ersetze die Gleichungen durch
$F_j(Z)+T Z_j^4=0$ mit formaler Variable T. Jede Lösung aus (8)
hebt sich zu einer Lösung über $\mathbb F_q[[T]]$: In jeder positiven
Ordnung bestimmt die invertierbare Jacobi-Matrix am konstanten Term
die fünf neuen Koeffizienten durch ein lineares System, da der
Zusatzterm einen Faktor T enthält. Verschiedene konstante Terme
bleiben verschieden. Über dem Laurent-Reihenkörper ist die Dimension
der Quotientenalgebra höchstens $4^5$, denn jede vierte Potenz wird
durch $-F_j/T$ ersetzt und der Gesamtgrad sinkt. Auswertung an endlich
vielen verschiedenen Lösungen liefert unabhängig viele Funktionale
(für jeden anderen Punkt wähle eine trennende Koordinate und
multipliziere die normierten linearen Faktoren). Damit gilt die
behauptete Grenze.

Das gesamte Tupelgewicht ist höchstens $(Dq^3)^5$. Doppelzählung
in (8) gibt höchstens $4^5(2D/(\alpha\beta))^5$ Ausnahmen für große q
und schließt den Beweis.

## 7. Reichweite [H/O]

[H] In §6 werden nur die Zweispaltenquotienten gebraucht. Satz 7 gilt
deshalb auch für je sieben unabhängige Spalten, wenn in jedem solchen
Quotienten die verbleibenden Richtungen auf einer rationalen Normkurve
liegen. Noch allgemeiner genügt pro Quotient ein Polynom f beschränkten
Grades, das auf den Summen zweier Richtungen verschwindet und dort
für jedes Paar abseits der Achsen eine feste projektive Gradientrichtung
besitzt, wobei jede Hyperebene nur $o(q^2)$ Paare enthält (gleichmäßig).
Der Beweis von (8) verwendet dann einen Zusatzterm vom Grad $\deg f+1$.

[O] Im Rang acht ist die zulässige Masse bereits $Dq^4$.
Die fünf Bedingungen in (8) müssten durch sechs ersetzt werden.
Selbst mit passenden Normalen gäbe dieselbe Zählung nur $O(q^6)$
Ausnahmen, während pro Paar schon $\Theta(q^3)$ schwere Punkte
genügen würden. Auch in Charakteristik zwei fällt ein Schritt aus:
(7) hat nur gerade Potenzen und die Normalen spannen höchstens drei
Dimensionen. Daraus folgt kein Gegenbeispiel. Eine Reduktion beliebiger
Schichten auf diese Lifts ist hier ebenfalls nicht bewiesen.

## 8. Kontrollen [R]

Aus dem Repo mit Bash und Python 3.10+ ausführen

    bash scripts/fernziel/lemma_z_ze_allgemein_astra/run_all.sh

Für $p=3,5,7,11,13$ zählt das Skript für alle Parameterpaare und
beide Koeffizienten ungleich null die Punkte abseits der Achsen.
Es prüft die Eindeutigkeit schon in den ersten vier Koordinaten und
berechnet Determinante und Gradient per Leibnizregel unabhängig von
(7). Die Normalen haben Rang 3 bei p = 3 (nur drei Paare) und sonst 5.

Bei $p=7$ und $r=6,7$ verwenden wir die Normkurve und
$W=\{(0,0,y):y\in\mathbb F_p^{r-2}\}\cup
\{s(v(0)-v(j)):s,j\ne0\}$.
Der erste Teil trifft jede Zweispaltenklasse genau einmal
(invertierbare erste zwei Koordinaten), die erste Koordinate verbietet
Abstand eins. Die Zusatzpunkte erzeugen volle Flächen. Das Skript
zählt sämtliche Fasern direkt und vergleicht jeden Dreier- und
Viererschnitt mit der Summe der Überschüsse für jedes enthaltene
Achsenpaar. Die 90 gemeinsamen Symbole am Ursprung pro Rang werden
auf verschiedene positive Klassen je Richtungspaar geprüft.
Die endlichen Tests betreffen die Identitäten. Sie liefern keine
asymptotische Verifikation und keine Gegenlese.
