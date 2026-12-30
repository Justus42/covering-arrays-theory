# Lemma Z · Viererkreise und Oktaeder im Gesamtarray

## Ergebnis zuerst

**[O] Lemma Z bleibt offen.** Kein globales Gegenbeispiel, kein Beweis für
beliebiges festes $C$. Die Grenze 4 lässt sich aber auf ein wesentlich
engeres globales Realisierungsproblem zurückführen.

**[H] Satz G (bei Annäherung an 4).** Sei $S$ geradeneinfach und
blockierend in Länge $n=q+2$, mit $B=q^q$, $Q=B/q^2$ und
$|S|=B+(4+o(1))Q$. Nenne eine Fläche mit Besetzung zwischen $0{,}49q$
und $0{,}51q$ schwer. Die folgenden Aussagen gelten längs solcher Folgen.

**Ohne weitere Annahme** ist am zufälligen Punkt mit hoher
Wahrscheinlichkeit fast jede Achse Quelle in genau einem regulären
Dreierschnitt. Das heißt, ihre beiden Partner treffen nach Einstellung
des Achsensymbols in der schweren Partnerfläche (§2, Gleichung (5a)).

Ferner hat fast jede Inzidenz von schwerer Fläche und enthaltener
Gerade den Grad eins oder zwei (Zahl schwerer Flächen an der Geraden).
Bis auf $o(B)$ Geraden vom Grad zwei sind die beiden Symbolmengen
bis auf $o(q)$ komplementär.
Für die nächste Stufe gilt eine **Dichotomie**. Entweder konzentriert
sich auf $o(B)$ Geraden ein nicht verschwindender Anteil der regulären
Flächenpaare, oder es gelten alle folgenden Schlüsse. Die Strukturfolgerungen gelten insbesondere, falls
$\sum_{h\ge3} h^3=o(qB)$. Die präzisen Folgenquantoren stehen in §4.

1. Fast jede schwere Fläche trifft in den $q$ Dreierschnitten durch sie
   auf jeder ihrer Achsen die anderen schweren Flächen entlang
   **$(1-o(1))q$ verschiedener Geraden**. An fast jeder beteiligten
   Geraden liegen genau zwei schwere Flächen, mit bis auf $o(q)$
   komplementären Symbolmengen.
2. An fast jedem Punkt mit genau zwei Kugeltreffern bilden die schweren
   Flächen durch ihn, als Kanten auf den Achsen gelesen, **genau einen
   Viererkreis** nebst isolierten Ecken. Die beiden Trefferrichtungen
   sind benachbart. Es gibt $(1+o(1))qB$ solche Punkte.
3. An einem gleichverteilten Punkt $y$ markiere ein Achsentripel, wenn
   der Dreierschnitt durch $y$ regulär im Sinne von §2 ist.
   Mit Wahrscheinlichkeit $1-o(1)$ zerfällt dieser Hypergraph bis auf
   $o(q)$ Achsen in **disjunkte Oktaeder**. In jeder Sechsergruppe
   gibt es drei Paare und genau die acht Tripel mit je einem Vertreter
   pro Paar. Auch die Zahl der Tripel im Rest ist $o(q)$. Die
   Trefferrichtungen orientieren die Kanten zwischen je zwei Paaren
   als gerichteten Viererkreis (§5).

Diese Aussagen brauchen alle $q$ Zusatzrichtungen. Im Beweis verhindert
das Dreiecks-Entfernungslemma, dass wenige sehr volle Dreierschnitte die
Kopplung am gemeinsamen Wort umgehen (§3). §6 prüft die direkte Übertragung
des Grobsymbolbaus aus Nachtrag 390. Bei allgemeinem $C$ bleibt eine
notwendige Überdeckung der Achsen
durch Dreierschnitte mit positivem Anteil von $q$ als Überschuss (§1).

**[R] Kleine Beispiele.** Bei $q=4,5,7$ sind die kleinsten hier
geprüften Werte unter den geradeneinfachen Beispielen $d/Q=11/2,9,19$.
Die rechte Seite von (0) erreicht dabei $305/308,1,1339/1343$ von $D$.
Gleichheit gelingt bei $7,9,23$ (§7). Keine Optimalitätsbehauptung.

Astra · 30.12.2026 · Basis [main nach #903](https://github.com/Justus42/covering-arrays-theory/commit/0aaa0d40d0535a97ebe6502651adc436f2c33b55) ·
[H] Handbeweis C, Fremdgegenlese ausstehend · [R] endliche Rechnung ·
[Ü] übernommener Eingang · [O] offen.

## 1. Was bei jedem festen C gelten muss [Ü, H]

Jede Koordinatengerade trifft $S$ höchstens einmal, jede Koordinatenfläche
mindestens einmal. Das sind genau Mindestabstand mindestens zwei und
Überdeckung jeder Wahl von $q$ Spalten. Mit $d=|S|-B\le CQ$ sind damit
die Eingänge für [Satz E, Nr. 441](LEMMA_Z_ENTROPIE_ASTRA.md) und
[(1), Nr. 448](LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md) gegeben. Insbesondere
sind die Aussagen über typische Anker Folgen, keine zusätzlichen frei
wählbaren Randbedingungen.

Setze $V=q^2 B$, $J=\binom n2$, $m_F=|S\cap F|$, $e_F=m_F-1$,
$h(y)=|S\cap B_1(y)|$ und $D=\sum_y(h(y)-1)_+$. Für $y\notin S$
sind die Treffer genau die besetzten Richtungen. Aus
[Nr. 449, (0) und Satz K](LEMMA_Z_ANKERKOPPLUNG_OPUS.md) und
direktem Zählen der geordneten Paare verschiedener Symbole folgt

$$
 D=(q-1)B+(q^2+q-1)d+|\{h=0\}|,\qquad
 \sum_y\binom{h(y)}2=\sum_F m_F e_F,\qquad \sum_F e_F=Jd. \tag{0}
$$

Tatsächlich liefert eine Teilpermutation der Größe $m$ genau $m(m-1)$
Kreuzungen zweier besetzter Geraden außerhalb von $S$. Im Dreierschnitt
$U$ ist $k_U=|S\cap U|-q$ in jeder der drei Orientierungen die Summe
der $e_F$. Somit $3\sum_U k_U=qJd$.

**[H] Überdeckungstest.** Für eine Gerade $L$ der Richtung $i$ sei
$u_L=|S\cap L|$. Dann

$$
 \sum_{y\in L}(h(y)-1)=1-u_L+\sum_{F\supset L}e_F. \tag{2}
$$

Denn die Wörter auf $L$ zählen je $q$ Mal, die übrigen Wörter in den
$q+1$ Flächen durch $L$ je einmal. Jede leere Gerade sieht also einen
Mehrfachtreffer. Wähle $0<a<1$. Am Punkt $y$ markiere Tripel mit
$k_U+1\ge aq$. Für eine zufällige Achse $i$ und einen zufälligen Punkt
$y$ ist die Wahrscheinlichkeit, dass $i$ isoliert bleibt, höchstens

$$
 \frac{|S|}{qB}+\frac{aqJd}{qB}\le O(1/q)+(C/2+o(1))a. \tag{3}
$$

Auf der leeren $i$-Geraden wähle dazu einen Mehrfachtreffer $z$ und
zwei Trefferrichtungen $j,l$. Ist $i$ isoliert, hat die $jl$-Fläche
durch $z$ Besetzung $m_F<aq$. Die Zahl der
möglichen $z$ ist dann höchstens $aqJd$ nach (0), und jedes $z$ liegt
auf genau einer $i$-Geraden. Bei der Schwelle $k_U\ge aq$ ersetzt man
$aq$ im Zähler durch $aq+1$, mit derselben Asymptotik. Der mittlere
Grad bei $k_U\ge aq$ ist höchstens
$3q^3\sum_U k_U/(aqnV)=O(C/a)$.
Dies gibt einen dünnen Hypergraphen an gewöhnlichen Punkten, auch wenn
die Treffer selbst selten sind.

## 2. Die Eingänge am Rand 4 [Ü, H]

Ab hier sei $d/Q\to4$. Nach [Nr. 315, §5](R3_TQ_ECKE_ASTRA.md)
hat bei Wahl mit Gewicht $k_U$ fast jeder Dreierschnitt
$k_U=(1/2+o(1))q$ und in jeder Orientierung eine Fläche mit
$m_F-1=k_U-o(q)$. Der dortige Geradentyp entfällt schon wegen
$m_F\le q$. Wähle eine gemeinsame gegen null gehende Toleranz $\eta_q$
langsam genug und nenne einen Schnitt **regulär**, wenn
$|k_U/q-1/2|\le\eta_q$ und in jeder Orientierung
$k_U-(m_F-1)\le\eta_q q$ für eine Fläche gilt. Die Summe der $k_U$
auf dem Rest ist $o(qB)$. Reguläre Schnitte haben genau drei schwere
Flächen. Auf jeder freien Achse sind die beiden Symbolmengen der sie
verwendenden schweren Flächen bis auf $o(q)$ komplementär. Denn ihre
Vereinigung verfehlt höchstens $o(q)$ Symbole, da außerhalb der drei
Flächen nur $o(q)$ Wörter liegen (paarweise Schnitt höchstens eins)
und jedes Symbol vorkommt. Ihre Größen sind beide $(1/2+o(1))q$.

Jede Fläche liegt in $q$ Dreierschnitten. Durch Rückzählen des
Überschusses gilt daher

$$
 \sum_{F\text{ nicht schwer}}e_F=o(B),\quad
 |\mathcal F|=(4+o(1))B/q,\quad
 \sum_{F\in\mathcal F} m_F=(2+o(1))B, \tag{4}
$$

wobei $\mathcal F$ die schweren Flächen bezeichnet. Bis auf $o(B/q)$
von ihnen gilt $m_F=(1/2+o(1))q$. Es gibt nur $o(B)$ Paare $(F,U)$
mit $F\in\mathcal F$, $F\subset U$ und $U$ irregulär.
Denn auf jedem irregulären Schnitt ist die Anzahl schwerer
Flächen höchstens $3k_U/(0{,}49q-1)$.
Mit (0) folgt $\sum_y\binom h2=(1+o(1))qB$. Da
$\binom h2-(h-1)_+=\binom{h-1}2$ für $h\ge2$, gilt

$$
 |\{h=0\}|+\sum_{h\ge3} h^2=o(qB),\qquad |\{h=2\}|\sim qB. \tag{5}
$$

Bei $h=2$ ist die Fläche der beiden Trefferrichtungen bis auf
$o(qB)$ Punkte schwer, wieder nach (0) und (4).

### Ein eindeutiges Tripel je Achse, ohne Momentenannahme [H]

Im regulären $ijk$-Schnitt nennen wir $i$ eine **Quelle** am Punkt $y$,
wenn die $j,k$-Symbole von $y$ beide in den jeweiligen Projektionen
der schweren $jk$-Fläche liegen. Stellt man das $i$-Symbol auf den
Wert der Fläche ein, erhält man entweder ein Wort von $S$ oder
die beiden Treffer $j,k$. Schreibe $b_i(y)$ für die Zahl dieser Tripel.
Dann gilt für gleichverteiltes $y$

$$
 \mathbb E_y\sum_i |b_i(y)-1|=o(q). \tag{5a}
$$

Zum Beweis hat nach (2) fast jede Gerade genau einen Doppeltreffer
und sonst nur Einfachtreffer. Unter den $nqB$ Geraden sind höchstens
$n|S|$ besetzt, höchstens $2qJd$ in einer mehrfach belegten Fläche
enthalten und höchstens $n|\{h=0\}|$ von einem Kugelloch betroffen.
Die drei Anteile sind $o(1)$. Ein Doppeltreffer mit nicht schwerer
Trefferfläche kostet nach (5) und dem Absatz danach insgesamt
$n\cdot o(qB)$ Geraden. Irreguläre Erweiterungen schwerer Flächen
kosten höchstens $q^2\cdot o(B)$ Geraden nach (4).
Also findet man auf fast jeder $i$-Geraden (über alle $i$ gemittelt)
mindestens ein Quelltripel. Umgekehrt ist der Mittelwert von $b_i(y)$
über $i,y$ genau

$$
 \frac{q^3}{nV}\sum_{U\text{ regulär}}\sum_{F\subset U, F\in\mathcal F}
      (m_F/q)^2=1+o(1),
$$

denn $\#\{U\text{ regulär}\}\sim4B/3$ und das Rechteck der
beiden Projektionen hat Größe $m_F^2$. Das beweist (5a), auch bei
beliebig großen Ausnahmewerten von $b_i$.

Man kann die drei Tests in einem Tripel zugleich lesen. Für die
Kante $ij$ zeichne $i\to j$, wenn $y_k$ in der $k$-Projektion
der schweren $jk$-Fläche liegt, und analog $j\to i$ mit der
$ik$-Fläche. Bis auf $o(q^3)$ Punkte dieses Schnitts ist jede Kante
genau einmal orientiert. Die drei Entscheidungen benutzen verschiedene
Koordinaten. Alle acht Orientierungen treten daher je mit Anteil
$1/8+o(1)$ auf. Eine Quelle hat zwei ausgehende Kanten, ein zyklisches
Dreieck hat keine Quelle. Nach (5a) haben am zufälligen Punkt mit hoher
Wahrscheinlichkeit $q+o(q)$ Tripel eine eindeutige Quelle. Bis auf
$o(q)$ Ausnahmen liegen diese Quellen auf verschiedenen Achsen. Die Zahl der zyklischen
Tripel ist **im Mittel** $q/3+o(q)$. Für denselben Achsenindex müssen die
Rechtecktests an der ganzen Geraden dieselbe Antwort geben.

## 3. Besetzte Geraden und das Problem dichter Ausnahmen [H]

Für jede Gerade $L$ sei $s_L$ die Zahl schwerer Flächen durch sie.
Jede davon hat auf der Geradenrichtung eine Symbolmenge, die **Projektion**
ihrer Wörter auf diese Achse. Bei besetztem $L$ gehört das Symbol des
einzigen Wortes zu allen diesen Mengen. Jedes weitere Symbol einer
Menge liefert einen Punkt auf $L$ mit einem zusätzlichen Treffer in
Richtung der zugehörigen zweiten Achse.

**Besetzte Geraden.** Es gilt $\sum_{L\text{ besetzt},\ s_L\ge3}s_L=o(B)$.
Denn mindestens $0{,}49q-1$ zusätzliche Treffer je Fläche stehen
höchstens $q-1$ Plätzen für je einen gegenüber. Bei $s_L\ge3$ liegen
also $\Omega(qs_L)$ zusätzliche Treffer an Punkten mit $h\ge3$.
Über alle besetzten Geraden ist deren Zahl höchstens
$\sum_{h\ge3}h(h-1)=o(qB)$. Auch bei $s_L=2$ summieren sich die
Überlappungen der beiden Symbolmengen außerhalb des gemeinsamen Wortes
zu $o(qB)$.

**Leere Geraden.** Auf einer leeren $i$-Geraden $L$ bezeichne $t_L(y)$
die Zahl der schweren $ij$-Flächen durch $L$, für die $j$ an $y$ trifft.
Es gilt $\sum_{y\in L}t_L(y)=\sum_{F\supset L, F\in\mathcal F}m_F$.
Wir zeigen

$$
 \sum_{L\text{ leer}}\sum_{y\in L}(t_L(y)-1)_+=o(qB). \tag{6}
$$

Nenne eine Trefferrichtung $j$ unbrauchbar, wenn die zugehörige
besetzte Gerade Grad mindestens drei hat. Alle Beiträge zu $t_L$ aus
solchen Richtungen summieren sich über die leeren Geraden zu $o(qB)$,
denn jede besetzte Gerade liefert höchstens $qs_L$ Beiträge.
Nach ihrem Weglassen kosten Punkte mit $h\ge3$ höchstens
$2\sum_{h\ge3}h=o(qB)$. Bei $h=2$ mit nicht schwerer Trefferfläche
fallen ebenfalls nur $o(qB)$ Beiträge an. Übrig bleiben Überschneidungen
mit den folgenden Eigenschaften.

* $L$ ist leer, $y\in L$ hat genau die Treffer $j,k$.
* Alle drei Flächen $F=ij,G=ik,H=jk$ durch $y$ sind schwer.
  Die besetzten $j$- und $k$-Geraden durch $y$ haben Grad genau zwei.

Hier und im Folgenden bezeichnen Achsenpaare die Flächen am jeweiligen
Punkt. Für $s_L\ge 6$ ist schon $\sum_{y\in L}(t_L(y)-2)_+\ge
(0{,}49s_L-2)q$, vollständig durch die verworfenen Beiträge bezahlt.
Somit $\sum_{L\text{ leer},s_L\ge6}s_L=o(B)$. Für die restlichen
Geraden gibt es insgesamt $O(B)$ Paare $(F,G)$, da
$\sum_L s_L=2q|\mathcal F|\sim8B$.

Angenommen, die verbliebenen Überschneidungen zählen $\Omega(qB)$
auf einer Teilfolge. Für ein festes $\delta>0$ gäbe es dann $\Omega(B)$
Paare $(F,G)$ mit je mindestens $\delta q$ solchen Punkten auf ihrer
Schnittgeraden. Betrachte sie nach Wahl von $i$ und $U=ijk$ als
Kanten eines bipartiten Graphen zwischen den $ij$- und $ik$-Flächen
in $U$ (ordne $j,k$ nach Index).

**Entscheidende Schranke an der Zahl der Knoten über alle Graphen.**
Für festes $F$ und feste gemeinsame Richtung $i$ verlangt jede
vorkommende Zusatzachse $k$ mindestens $\delta q$ verschiedene
$j$-Geraden in $F$, eine je $i$-Symbol der Überschneidung. Jede hat
genau zwei schwere Flächen, nämlich $F$ und $H$, bestimmt also $k$
eindeutig. Damit kommt $F$ für diese Rolle in höchstens $1/\delta$
Graphen vor. Dasselbe gilt von $G$ aus. Die Gesamtzahl der nichtisolierten
Knoten ist $O_\delta(B/q)$.

Also liegen $\Omega(B)$ Kanten in Graphen mit mindestens $c q^2$
Kanten für ein festes $c>0$. Denn ein Graph mit $e<cq^2$ Kanten und
$v$ Knoten hat $e\le\sqrt e\,v/2\le\sqrt c\,qv/2$.
Es gibt folglich $\Omega(B/q^2)$ solche dichten Graphen.

In jedem davon haben mindestens $cq$ verschiedene $F$ je mindestens
$\delta q$ der beschriebenen besetzten $j$-Geraden. Auf jeder wähle
das einzige Wort aus $S$. Die mindestens $c\delta q^2$ Wörter sind
verschieden, weil eine $j$-Gerade im Schnitt ihre $ij$-Fläche eindeutig
bestimmt. Zeichne jedes Wort als Dreieck auf den drei Symbolklassen
$i,j,k$. Die Dreiecke sind kantendisjunkt nach Geradeneinfachheit.

**[Ü] Dreiecks-Entfernungslemma** (Ruzsa–Szemerédi, *Triple systems with
no six points carrying three triangles*, 1978, in der üblichen
Graphenform). Bei $\Omega(q^2)$ kantendisjunkten Dreiecken auf $3q$
Knoten gibt es $\Omega(q^3)$ Dreiecke, denn zur Entfernung aller
Dreiecke wären $\Omega(q^2)$ Kanten nötig.
Bis auf $O(q^2)$ entsprechen sie Außenpunkten mit mindestens drei
Treffern. Ihre $ik$-Kante legt eine unserer besetzten $j$-Geraden fest.
Diese Gerade bestimmt durch ihre zwei schweren Flächen den ganzen
Dreierschnitt. Über alle Graphen zählt man so höchstens konstant oft
je Punkt und besetzter Richtung. Das widerspricht (5), da
$\Omega(B/q^2)\cdot\Omega(q^3)=\Omega(qB)$. Das beweist (6).

Für $3\le s_L\le5$ folgt aus (6) auch $\sum s_L=o(B)$ auf leeren
Geraden dieses Typs. Zusammen mit den besetzten Geraden ist somit

$$
 \sum_{s_L\ge3}s_L=o(B). \tag{7}
$$

Bei Grad zwei ist die gesamte Schnittgröße der beiden Symbolmengen
$o(qB)$ nach (6) und dem ersten Absatz (die gemeinsamen Wörter selbst
kosten $O(B)$). Da nur $o(B)$ Inzidenzen von Flächen abweichender Größe
stammen, folgt die behauptete Komplementarität.

## 4. Wo eine Konzentration noch möglich ist [H]

Sei $r_L$ die Zahl der Paare schwerer Flächen durch $L$, deren
gemeinsamer Dreierschnitt regulär ist, und
$R_*=\sum_{s_L\ge3}r_L$. Jeder reguläre Schnitt liefert drei Paare.
Mit $3\sum k_U=qJd$ und §2 folgt

$$
 \sum_L r_L=(4+o(1))B,\quad
 \sum_L s_L=(8+o(1))B,\quad
 2R_* = |\{s_L=1\}|+2|\{s_L=2,r_L=0\}|+o(B). \tag{8}
$$

Die letzte Gleichung entsteht durch Abziehen und (7). Ist $R_*/B$ nicht nullkonvergent, gibt es eine
Teilfolge mit $R_*=\Omega(B)$, getragen sogar von Graden $\to\infty$
nach (7) und $r_L\le\binom{s_L}2$. Auf jeder Folge mit $R_*=o(B)$
gelten die drei Strukturfolgerungen. Insbesondere liegen dann fast
alle Inzidenzen bei $s_L=2,r_L=1$. Für die erste Folgerung zähle
man die $q$ Geraden einer Richtung in $F$. Jede mit diesen Werten
bezeugt eine andere Zusatzrichtung, da ein regulärer Schnitt nur eine
schwere Fläche der jeweils anderen Orientierung hat.

**Hinreichender Momententest.** Sei $P=\sum_{h\ge3}h^3$. Für jede
Gerade und $y\in L\setminus S$ definiere $t_L(y)$ wie in §3, auch
auf besetzten Geraden, und setze $t_L=0$ auf $S$. Für $s_L\ge10$
ist $\sum_{y\in L,h\ge3}t_L(y)\ge (0{,}49q-1)s_L-2q\gg qs_L$.
Auf besetzten Geraden ist $t_L\le h$, also durch Cauchy

$$
 q\sum_{L\text{ besetzt},s_L\ge10}s_L^2\ll P,\qquad
 q\sum_{L\text{ besetzt}}s_L^2\ll P+qB.
$$

Für alle Geraden zusammen gilt am Außenpunkt
$\sum_{L\ni y}t_L(y)=\sum_{L\ni y,\ L\text{ besetzt}}s_L$.
Jede schwere Fläche zählt je besetzter Richtung einmal. Daher

$$
 q\sum_{s_L\ge10}s_L^2
 \ll \sum_{h\ge3}\sum_{L\ni y}t_L(y)^2
 \le \sum_{h\ge3} h(y)\sum_{L\ni y,\ L\text{ besetzt}}s_L
 \le \sqrt{P\,q\sum_{L\text{ besetzt}}s_L^2}.
$$

Mit (7) liefert $P=o(qB)$ also $R_*=o(B)$. Insbesondere genügt eine
feste obere Schranke für $h$. (5) allein kontrolliert das dritte
Moment nicht. Die Unterscheidung ist wesentlich, obwohl fast ganz
$D$ bei genau zwei Treffern sitzt.

## 5. Von der Geraden zum Oktaeder bei $R_*=o(B)$ [H]

Bilde an $y$ den Graphen $G_y$ auf den Achsen mit einer Kante je
schwerer Fläche durch $y$. Der Grad von $i$ ist gerade $s_L$ an der
$i$-Geraden durch $y$. Für $y\notin S$ markiere die besetzten Richtungen
mit 1, alle anderen mit 0. Bis auf $o(qB)$ Inzidenzen zwischen Punkten
und nichtisolierten Achsen gelten beide Regeln.

* Die Achse hat Grad zwei.
* Genau einer ihrer beiden Nachbarn ist markiert.

Die erste Aussage folgt aus (7) und (8) durch Multiplikation mit $q$.
Die zweite folgt aus den beiden komplementären Symbolmengen an der
Geraden. Auf der $i$-Geraden meldet die $ij$-Fläche genau dann einen
$j$-Treffer, wenn das $i$-Symbol in ihrer Projektion liegt. Die
Sonderpunkte in $S$ kosten höchstens $2\sum_{F\in\mathcal F}m_F=O(B)$
Inzidenzen. Auch mit dem Grad als Gewicht sind die Ausnahmen $o(qB)$.

An fast jedem Doppeltreffer gibt es demnach nur Kreise und isolierte
Ecken. Die beiden Markierungen liegen auf einer gemeinsamen Kante
nach (5) und dem Satz danach. Auf jedem Kreis gilt für die Bits
$b_{j+2}=1-b_j$ bei zyklischer Nummerierung. Jeder Kreis hat Länge
durch vier teilbar und zur Hälfte Einsen. Damit bleibt genau ein
Viererkreis. Die so erfassten Punkte tragen schon $(4+o(1))qB$
Kanten, während $\sum_y|E(G_y)|=q^2|\mathcal F|=(4+o(1))qB$.
Somit kosten alle übrigen Punkte zusammen $o(qB)$ Kanten.

Nun sei $\mathcal H_y$ der 3-uniforme Hypergraph der regulären
Dreierschnitte am Punkt $y$. Der Link von $k$ besteht aus den Paaren
$ij$ mit $ijk\in\mathcal H_y$. Betrachte die $k$-Gerade durch $y$.
Jede Kante $ij$ in diesem Link entsteht an genau einer Stelle $z$ der
Geraden als schwere $ij$-Fläche. Umgekehrt trägt jede schwere
$ij$-Fläche durch $z$ mit $k\notin\{i,j\}$ eine Linkkante bei, sofern
ihr Dreierschnitt mit $k$ regulär ist.

Wähle die Richtung und die Gerade gleichverteilt. Wie im Beweis
von (5a) hat sie mit Wahrscheinlichkeit $1-o(1)$ genau einen
Doppeltreffer. Mit Wahrscheinlichkeit
$1-o(1)$ hat dieser den obigen Viererkreis und $k$ ist darin isoliert.
Die fehlerhaften Doppeltreffer kosten $n\cdot o(qB)$ Geraden,
die vier Kreisrichtungen je Doppeltreffer nur $O(qB)$.
Die irregulären Erweiterungen schwerer Flächen kosten
$q^2\cdot o(B)$ Geradeninzidenzen nach (4). Damit enthält der
Link mit Wahrscheinlichkeit $1-o(1)$ einen Viererkreis.

Seine mittlere Kantenzahl ist aber genau
$3q^3\#\{U\text{ regulär}\}/(nV)=4+o(1)$ nach §2.
Also sind bis auf $o(1)$ im Mittel **alle** Linkkanten durch solche
exakten Viererkreise erklärt. Am zufälligen $y$ haben daher mit
Wahrscheinlichkeit $1-o(1)$ nur $o(q)$ Achsen einen anderen Link,
mit insgesamt $o(q)$ anliegenden Tripeln (Markov).

**Abschluss der Komponenten.** Meide diese Achsen und ihre Nachbarn,
dann bleiben $n-o(q)$ mögliche Startachsen. Sei $v$ eine davon mit
Link $a,b,c,d$ in Kreisfolge. Die zweite Spitze über $ab$ neben $v$
heiße $w$. Im Link von $a$ liegt der Weg $b,v,d$, den $w$ zum
Viererkreis schließt. Im Link von $b$ schließt dasselbe $w$ den Weg
$a,v,c$. Also ist $w$ auch die Spitze über $ad$ und $bc$ und liegt
außerhalb des Ausgangskreises. Der Link von $c$ erzwingt sie über
$cd$. Ist $w$ selbst fehlerhaft, lag eine der vier Nachbarachsen
neben einer fehlerhaften Achse. Entferne daher vorab auch die
Nachbarn der noch guten Nachbarn fehlerhafter Achsen, weitere $o(q)$
Achsen wegen Grad vier. Dann sind alle sechs Links ausgeschöpft.
Das ist eine ganze Komponente mit Paaren $vw,ac,bd$. Alle restlichen
Achsen tragen zusammen $o(q)$ Tripel. Damit steht die Zerlegung aus Satz G.

**Zusatz zur Kopplung der Symbole.** Bis auf $o(q)$ Achsen lässt sich
jedes dieser Oktaeder am zufälligen $y$ sogar wie folgt orientieren.
Sei $z_i$ der eindeutige Doppeltreffer auf der $i$-Geraden. Zeichne
$i\to j$, wenn $j$ an $z_i$ trifft. Zwischen je zwei der drei
Zweiergruppen entsteht ein **gerichteter Viererkreis**. In jeder
Gruppe haben also beide Achsen komplementäre Trefferrichtungen
unter den vier anderen Achsen.

Zum Beweis verwerfe die $o(q)$ Komponenten, in denen eine Achse die
obige Geradenbedingung verletzt oder der Link vom Viererkreis an $z_i$
abweicht. In einem regulären $ijk$-Schnitt gilt auf den verbleibenden
Komponenten, dass $z_i$ in der schweren $jk$-Fläche und $z_j$ in der
schweren $ik$-Fläche liegt. Daher entscheidet das $k$-Symbol von $y$,
ob $i\to j$ bzw. $j\to i$ gilt, durch Zugehörigkeit zu den jeweiligen
$k$-Projektionen dieser beiden Flächen. Diese sind bis auf $o(q)$
komplementär. Das Zählen des Fehlers geschieht **vor** Auswahl der
Komponenten. Pro regulärem Schnitt und Rollenwahl sind höchstens
$o(q^3)$ seiner $q^3$ Punkte betroffen. Da die mittlere Tripelzahl
$O(q)$ ist, gehen mit hoher Wahrscheinlichkeit nur $o(q)$ weitere
Komponenten verloren. Somit hat jede Kante genau eine Orientierung.
Die beiden Treffer an $z_i$ sind im Link benachbart, liegen also
in verschiedenen Zweiergruppen. Zwischen zwei Gruppen hat jede
Achse genau eine ausgehende Kante. Das beweist den Zusatz.

Auch entlang einer Geraden gibt es damit einen Test. Fixiere die
$i$-Gerade. Ihr Link, die Paarung seiner vier Ecken als Gegenüber
im Kreis und die beiden ausgehenden Pfeile von $i$ hängen nicht
vom $i$-Symbol ab. Dagegen muss die Orientierung zwischen den beiden
gegenüberliegenden Paaren des Links bei Variation dieses Symbols
annähernd hälftig zwischen den beiden möglichen Kreisrichtungen
wechseln. Denn für eine Linkkante $jk$ entscheidet die $i$-Projektion
der schweren $ik$-Fläche im festen $ijk$-Schnitt über $j\to k$.
Die Aussage gilt für fast alle Geraden mit jeweils $o(q)$
Ausnahmesymbolen, durch Mittelung der vorigen Fehler über $(y,i)$.
Der sechste Eckpunkt des Oktaeders darf dabei wechseln.

## 6. Zusammensetzen und verbleibende Hürde [H, Ü, O]

**Der Zeuge aus [Nr. 314](R3_TQ_METHODENGRENZE_ASTRA.md).** Sein Typ
P hat Gewicht $\sim3/q^2$. Jeder seiner Dreierschnitte hat Überschuss
$q-1$, also stammt bereits ein Anteil $3/4+o(1)$ des gewichteten
Dreierschnittgesetzes von diesem Typ. §2 verlangt stattdessen
$k_U/q\to1/2$ in diesem Maß. Das schließt auch Näherungen mit einem
festen solchen Anteil aus. Dieser Ausschluss folgt bereits aus Nr. 315.

**Die Halbflächen aus [Nachtrag 390, §2](LEMMA_Z_KAPPA_R_ASTRA.md).**
Drei verschiedene Hindernisse betreffen die direkte Fortsetzung.

* Dort ist die Dichte ausgezeichneter Flächen $1/(pq)$ für $q=pL$.
  Hier muss sie im Mittel über Orientierungen
  $|\mathcal F|/(JB)\sim8/q^3$ sein. Die naheliegende Fortsetzung
  müsste also stark ausdünnen.
* Selbst vor Wahl der Bits bräuchte der wörtliche Bau auf $n=q+2$
  Achsen einen groben Code der Länge $n$ und Größe $p^{n-4}$ mit
  Mindestabstand fünf. Disjunkte Radius-zwei-Kugeln verlangen
  $1+n(p-1)+J(p-1)^2\le p^4$. Schon $q\ge2p$ verletzt dies für
  große $p$. Das Argument gilt auch für nichtlineare grobe Codes.
* Auch wenn man nur eine Teilmenge eines Grobcodes mit Abstand fünf
  benutzt, liegen die Schnittgeraden an einer ausgezeichneten
  $ij$-Fläche bei höchstens $L$ verschiedenen $j$-Symbolen.
  Die groben Koordinaten außerhalb von $ijk$ bestimmen das Codewort
  eindeutig, und es ist dasjenige der Ausgangsfläche für jedes $k$.
  Somit ist das $j$-Grobsymbol einer anschließenden ausgezeichneten
  $ik$-Fläche fest. Bei $L=o(q)$ widerspricht dies §4 im Fall
  $R_*=o(B)$, selbst wenn nur $1-o(1)$ der schweren Flächen die
  Vorgabe erfüllen. Denn jede Ausnahme betrifft nur $q$ Erweiterungen
  und in jeder regulären Erweiterung nur zwei Partner.

**[O]** Für einen anderen Bau mit Faktor 4 bleibt im ersten Fall von
(8) die Aufgabe, auf wenigen Geraden sehr viele reguläre Paare
gleichzeitig zu realisieren. Nach (5) und §4 bräuchte das
unbeschränkte Trefferzahlen trotz vernachlässigbarer Masse im zweiten
Moment. Im anderen Fall müssen die Oktaeder an benachbarten Punkten
zusammenpassen. Insbesondere ist der Link von $k$ entlang jeder
$k$-Geraden konstant, und zu jeder seiner Kanten muss die schwere
Fläche an der passenden Stelle der Geraden liegen. Ein abstraktes
Oktaeder pro Sechsergruppe erfüllt nur den Test am Einzelpunkt.
Für $C>4$ fehlt schon der Übergang von (3) zur Halbflächenstruktur.
Der [Fermat-Bau, Nr. 440](LEMMA_Z_KOPPLUNG_ASTRA.md) mit
$m_F\le3$ liefert bei Fensterüberschuss zu wenig Paarmasse, denn
dann wäre $D\le3Jd=O(B)$. Sein Schichtüberschuss liegt zudem auf
einer größeren Skala.

Ein echtes Gegenbeispiel längs einer unbeschränkten Folge der
betrachteten $q$ würde unmittelbar
$CAN(q,q+2,q)-q^q\le Cq^{q-2}$ auf dieser Folge ergeben und damit
auch das R3-Ziel $\omega(q^{q-2})$ widerlegen. Die endlichen Beispiele
und die lokalen Gesetze haben diese Konsequenz nicht.

## 7. Kleine Gesamtarrays und Kontrollrechnungen [R, Ü]

$D_0$ bezeichnet die rechte Seite der Ungleichung (0) aus Nr. 449.
Die Differenz $D-D_0$ zählt Kugellöcher, keine ungedeckten Flächen.

| $q$ | Ausgangspunkt | $\lvert S\rvert$ | $d/Q$ | $D$ | $D-D_0$ | $D_0/D$ |
|---:|:---|---:|---:|---:|---:|---:|
| 4 | Opus, 43 Orbits zu 8 | 344 | 11/2 | 2 464 | 24 | 305/308 |
| 4 | Opus, 22 Orbits zu 16 | 352 | 6 | 2 608 | 16 | 162/163 |
| 4 | jeweils alle Löcher ergänzt | 368 | 7 | 2 896 | 0 | 1 |
| 5 | 34 Vertreter | 4 250 | 9 | 45 125 | 0 | 1 |
| 7 | 68 Vertreter | 1 142 876 | 19 | 22 571 801 | 67 228 | 1339/1343 |
| 7 | alle Löcher ergänzt | 1 210 104 | 23 | 26 202 113 | 0 | 1 |

[Ü] Quellen sind [Opus, Konstruktionen 464](messung/KONSTRUKTIV_464_OPUS.md)
und die [Phase-7-Listen](../PHASE7_T2_REDUCTION.md). Der Gleichheitsfall
bei $q=5$ steht schon in Nr. 449. Das kürzere 340er-Array der zweiten
Familie scheitert am Mindestabstand. Die beiden Ergänzungen auf 368
haben verschiedene Trefferhistogramme.

[R] Bei $q=4$ zählen wir direkt. Für $q=5,7$ werten wir Polynome vom
Grad $<q$ an allen Körperstellen aus und hängen $a,b$ an. Der Quotient
behält die beiden höchsten Koeffizienten $c,d'$ und $a,b$. Die
Änderung eines Auswertungswerts an $t$ um eins addiert
$1-(X-t)^{q-1}$, also in den höchsten Stellen $(-t,-1)$.
Die Richtungen im Quotienten sind somit $(t,1,0,0)$ und die beiden
letzten Einheitsrichtungen. Jede Kugel und jede Koordinatenfläche
bildet sich injektiv ab. Jede Klasse hat $Q$ Urbilder. Pro Orientierung
wird jede affine Ebene des angegebenen Richtungspaars genau $Q$ Mal
als Bild getroffen, wie man durch Zählen ihrer Urbilder sieht.
Damit sind die Zählungen exakt. Bei $q=5$ stimmt die volle Zeilenmenge
mit der Datei aus Phase 7 überein. Alle Ausgangsmengen und alle
Ergänzungen haben Mindestabstand mindestens zwei, keine leere Fläche
und erfüllen (0) und die Paaridentität. Die Löcher untereinander
haben Abstand mindestens zwei, daher braucht jede reine Erweiterung
bis zur Gleichheit in diesen Beispielen tatsächlich alle Löcher.

**Lokale Optimierung.** Für beide Viererbeispiele wurde jede Löschung
von bis zu zwei Zeilen mit höchstens ebenso vielen neuen Zeilen geprüft,
bei 5 und 7 jede
Löschung von bis zu drei Vertretern mit höchstens ebenso vielen neuen
Vertretern im selben Quotienten. Keine Verkleinerung und bei gleicher
Größe keine Verringerung der Lochzahl. Für 7 sind das allein
$\binom{68}3=50\,116$ Dreierlöschungen. Nach einer Löschung kommen nur
Punkte in Betracht, deren Kugel keine behaltene Zeile trifft. Gelöschte
Zeilen dürfen draußen bleiben, da jede Rücknahme einer kleineren
Löschung entspricht. Für jede fehlende Flächenklasse verzweigt der
Prüfer über alle zulässigen Punkte dieser Klasse und sperrt jeweils
ihre Kugel. Vollständigkeit gilt nur in diesen Nachbarschaften.

**Geradenkontrolle.** Der Prüfer testet (2) auf allen Geraden der
vier Ausgangsbeispiele. Zur endlichen Kontrolle der Doppelzählung
in (8) markiert er für diesen Test $m_F\ge2$ und zählt Dreierschnitte
mit genau einer solchen Fläche je Orientierung. Dreierschnitte mit
zweidimensionalem Bild haben in jeder Orientierung konstante
Besetzung, kommen also nicht in Frage. Die Referenz nennt die
Geradenzahlen im Quotienten ohne den gemeinsamen Liftfaktor. Bei
$q=7$ liegen 130 von 132 so gezählten Paaren an Geraden vom Grad
mindestens drei. Das ist eine Kontrolle der Zählweise bei kleiner
Ordnung, keine Messung des Grenzwerts von $R_*/B$.

**Reproduktion.** [Prüfer und Referenz](../../scripts/fernziel/lemma_z_global_astra/)
für LEMMA-Z-GLOBAL, Python ab 3.10, Standardbibliothek, deterministisch
ohne Seed oder Zeitgrenze, ein Prozess. Hinzu kommen die 16 Bitmuster
am Kreis und die $8^4$ Wahlen der vier Spitzen in §5 als endliche
Kontrolle. Auf einem Xeon Platinum 8573C dauerte die Kontrollrechnung
33,7 s, die beiden Wiederholungen 35,5 und 49,6 s (zusammen 118,8 s,
parallel zu anderen Prüfungen). Beide Wiederholungen stimmten bytegenau
mit der Referenz überein. Keine Suche nach einem Tabelleneintrag.
Der getrennte Aufruf
von `dual.sh` rollt alle sieben Beispiele temporär aus, prüft die
SHA-256-Werte und ruft beide Repository-Verifier auf. Dafür werden
ein C-Compiler und bei 7 mehrere GiB RAM benötigt. Nach Speicherabbruch
bei vier Threads lief der C-Prüfer bei 7 mit einem Thread durch.

```bash
bash scripts/fernziel/lemma_z_global_astra/run_all.sh
bash scripts/fernziel/lemma_z_global_astra/dual.sh
```
