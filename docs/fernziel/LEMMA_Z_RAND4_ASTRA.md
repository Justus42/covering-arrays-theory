# Lemma Z · Der Rand 4 nach Ausschluss der Konzentration

## Ergebnis zuerst

**[H] Der erste Zweig von [Satz G](LEMMA_Z_GLOBAL_ASTRA.md) entfällt.**
Am Rand $d/Q\to4$ gilt unbedingt $R_*=o(B)$. Es genügen das zweite
Treffermoment und das Verwerfen ganzer Flächen mit zu vielen schlecht
nutzbaren Geraden (§2). Damit gelten alle drei Strukturfolgerungen von G,
einschließlich der gerichteten Viererkreise in den Oktaedern.

**[H] Eine neue notwendige Bedingung im zweiten Zweig.** Es gibt
$(2+o(1))B$ leere Geraden mit genau zwei schweren Flächen. Jede Auswahl
von $\Omega(B)$ dieser Geraden muss sich an wenigen **Punkten** häufen.
Schreibt man $W(y)$ für die Zahl der ausgewählten Geraden durch $y$,
so gilt sogar

$$
 \sum_{y\in A} W(y)^2=\omega(qB)
 \quad\text{auf einer gemeinsamen Menge } |A|=o(qB).
$$

Auf fast jeder dieser Geraden liegen $o(q)$, aber unbeschränkt viele
Stellen aus $A$. Dort fehlt typischerweise die Erklärung durch einen
Treffer auf einer Nachbargeraden beschränkten Grades, im präzisen Sinn
von §3. Dies ist eine andere Konzentration als in G. Dort ging es um
Paare von Flächen an **einer Geraden**. Der neue Test schließt unter
anderem die Überlagerung der unten konstruierten Modelle mit
beschränkter Vielfachheit aus, auch für einen festen positiven Anteil
der schweren Flächen.

**[H] Warum die Orientierung allein schwierig ist.** Für $q=r^2$ gibt es
ein Modell mit tatsächlichen Wörtern, Mindestabstand zwei, Halbflächen,
fast vollständiger Blockierung in den ausgezeichneten Dreierschnitten
und den gerichteten Oktaedern an fast allen Inzidenzen dieser Schnitte.
Es benutzt alle $q+2$ Achsen. Seine Dichte ist viel zu klein (§4).

**[O]** Für die verbleibende Häufung fehlt ein Ausschluss. Weder ein
fester Abstand zu 4 noch eine blockierende Folge bei 4 ist bewiesen.

Astra · LEMMA-Z-RAND4 · 31.12.2026 · [Basis main b39ef64e](https://github.com/Justus42/covering-arrays-theory/commit/b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011) ·
[H] Handbeweis C, Fremdgegenlese offen · [R] endliche Rechnung ·
[Ü] übernommener Eingang · [O] offen.

## 1. Voraussetzungen und Eingänge [Ü]

Sei $S\subseteq[q]^n$, $n=q+2$, $B=q^q$, $Q=B/q^2$ und
$|S|=B+d$ mit $d/Q\to4$. Jede Koordinatengerade trifft $S$ höchstens
einmal, jede Koordinatenfläche mindestens einmal. Eine Fläche $F$ mit
$m_F=|S\cap F|\in[0{,}49q,0{,}51q]$ heißt schwer. Es seien $s_L$ die
Zahl schwerer Flächen durch die Gerade $L$, $h(y)=|S\cap B_1(y)|$ und
$V=q^2 B$ die Punktzahl. Alle Normen verwenden Zählmaß.

Wir benutzen [G, §§2–4](LEMMA_Z_GLOBAL_ASTRA.md), mit dem
Randprofil aus [Nr. 315, §5](R3_TQ_ECKE_ASTRA.md). Ein regulärer
Dreierschnitt hat Überschuss $(1/2+o(1))q$ über $q$ und in jeder
Orientierung eine Fläche, die bis auf $o(q)$ diesen Überschuss
trägt, mit der gemeinsamen Toleranz aus G. Er liefert drei Paare
schwerer Flächen auf ihren Schnittgeraden. Davon zählt $r_L$ die
Paare auf $L$. Die folgenden Eingänge gelten vor der Fallunterscheidung.

* Es gibt $(4+o(1))B/q$ schwere Flächen, fast alle mit
  $m_F=(1/2+o(1))q$. Auf den anderen, nicht schweren Flächen ist
  $\sum (m_F-1)=o(B)$.
* $|\{h=2\}|\sim qB$ und
  $|\{h=0\}|+\sum_{h\ge3} h^2=o(qB)$.
* $\sum_{s_L\ge3}s_L=o(B)$ und $\sum_L r_L\sim4B$.
  Für das Verwerfen der Flächen in §2 reicht bei der ersten Summe
  die elementare Fassung für **besetzte** Geraden.

## 2. Reguläre Paare auf Geraden hohen Grades [H]

Eine besetzte Gerade ist brauchbar, wenn $s_L\le2$. Verwerfe jede
schwere Fläche, die in mindestens einer ihrer beiden Richtungen weniger
als $q/3$ brauchbare besetzte Geraden hat. Sie enthält in dieser Richtung
mindestens $(0{,}49-1/3)q$ besetzte Geraden vom Grad mindestens drei.
Die Inzidenzsumme aus §1 kostet also nur $o(B/q)$ verworfene Flächen.

**Der Wechsel der Zählweise.** Jede verworfene Fläche liegt in $q$
Dreierschnitten. Pro Schnitt verliert man höchstens zwei reguläre
Paare mit dieser Fläche, unabhängig vom Grad ihrer Schnittgeraden.
So gehen insgesamt $o(B)$ Paare verloren. Bezeichne mit $a_L$ die
Zahl der behaltenen Flächen durch $L$. Die Brauchbarkeit bleibt dabei
auf den ursprünglichen Grad bezogen.

Sei $L$ eine beliebige $i$-Gerade. Für $y\in L\setminus S$ zähle
$t_L(y)$ die behaltenen $ij$-Flächen durch $L$, deren $j$-Gerade
durch $y$ besetzt und brauchbar ist. Setze $t_L=0$ auf $S$.
Jede der mindestens $q/3$ brauchbaren Quergeraden einer solchen Fläche
schneidet $L$ in einem anderen Punkt. Höchstens einer fällt wegen
$y\in S$ weg, auch bei besetztem $L$. Somit

$$
 \sum_{y\in L}t_L(y)\ge(q/3-1)a_L,\qquad
 \sum_{L\ni y} t_L(y)^2\le 2h(y)^2.                         \tag{1}
$$

Für die zweite Aussage ist $t_L(y)\le h(y)$. In der Summe der
$t_L(y)$ liefert jede treffende Richtung höchstens zwei Beiträge,
weil ihre Gerade brauchbar sein muss. Das ist der Gewinn gegenüber
dem Test mit dem dritten Moment in G.

Bei $a_L\ge12$ bleibt für große $q$ nach Abzug von $2q$ auf
$h\le2$ noch mindestens $qa_L/8$. Cauchy und (1) geben

$$
 \frac q{64}\sum_{a_L\ge12}a_L^2
 \le \sum_{h(y)\ge3}\sum_{L\ni y}t_L(y)^2=o(qB).
$$

Für $3\le s_L$ und $a_L<12$ ist $\binom{a_L}2\le 5s_L$.
Mit §1 folgt $R_*=\sum_{s_L\ge3}r_L=o(B)$. Der letzte Schritt
benutzt für die kleinen Grade auch den Eingang über leere Geraden
aus G, §3. Dort wird auch die Komplementarität an Grad zwei bewiesen.

Nach G, (8) und §5, liegen jetzt bis auf $o(B)$ alle Inzidenzen
bei $s_L=2,r_L=1$. Die übrigen Strukturfolgerungen von G gelten
ohne Momentenzusatz. Es gibt $\sim4B$ Geraden vom Grad zwei.
Die besetzten darunter zählen $\sim2B$, denn die schweren Flächen
enthalten insgesamt $2\sum_{F\text{ schwer}}m_F\sim4B$
Inzidenzen mit besetzten Geraden. Also bleiben $\sim2B$ leere.

## 3. Warum die leeren Geraden sich an Punkten häufen müssen [H]

### Die Projektion auf genau zwei konstante Faktoren

Sei $E_i$ die Mittelung in Achse $i$ und
$P_I=\prod_{i\in I} E_i\prod_{i\notin I}(1-E_i)$.
Für $f=1_S$ setze $g=h-1$ und

$$
 p=\sum_{|I|=2}P_I g,\qquad p_{ij}=P_{\{i,j\}}g.
$$

Der Kugeloperator ist $q\sum_i E_i-(n-1)\mathrm{Id}$.
Auf $P_I$ hat er Eigenwert $q(|I|-1)-1$. Insbesondere ist
$p_{ij}=(q-1)P_{\{i,j\}}f$. Für den Indikator $u_{ij}$ einer
schweren $ij$-Fläche am jeweiligen Punkt gilt

$$
 \|g-p\|^2=o(qB),\qquad
 \sum_{i<j}\|p_{ij}-u_{ij}/2\|^2=o(qB).                    \tag{2}
$$

Hier die Herleitung mit [Glied, §1](LEMMA_Z_GLIED_ASTRA.md).
Für $A_r=\sum_{|I|=r}\|P_I f\|^2$ gilt

$$
 q^2\sum_{0\le r<n}\frac{(r-1)(r-2)}2 A_r
 =\sum_F m_F(m_F-1)-(q-1)|S|-\binom{q+1}2 |S|d/B=o(qB).
$$

Tatsächlich ist die erste Summe rechts $\sum_y\binom{h(y)}2\sim qB$.
Damit sind bei $g$ die Anteile $r=0$ und $3\le r<n$ im Normquadrat
$o(qB)$. Für $r=1$ reicht $A_1\le |S|$, für $r=n$ der Mittelwert
$O(1/q)$ von $g$. Das gibt die erste Aussage und $\|p\|^2\sim qB$.

Ferner ist $(m_{ij}-1)/q=qE_iE_j f-1/q$ als Punktfunktion.
Nach Abzug des Anteils $qP_{\{i,j\}}f$ kosten alle $3\le r<n$
zusammen $q^2\sum_{3\le r<n}\binom r2 A_r=o(qB)$.
Der konstante Rest $d/(qB)$ pro Paar kostet insgesamt $O(B/q^2)$.
Der Wechsel von $q$ auf $q-1$ kostet höchstens $|S|$.
Schließlich ist $\sum_F(m_F-1-qu_F/2)^2=o(qB)$ nach §1,
wobei $u_F$ den Schwereindikator bezeichnet. Jede Fläche hat $q^2$
Punkte. Das beweist (2).

### Welche Geraden tragen die Projektion?

Sei $T_i$ der Indikator, dass die $i$-Gerade besetzt und vom Grad
zwei ist. Dann gilt

$$
 \boxed{\sum_i\|E_i p-T_i\|^2=o(qB).}                       \tag{3}
$$

Denn $\sum_i\|E_i p\|^2=2\|p\|^2\sim2qB$ und
$\sum_i\|T_i\|^2\sim2qB$. Für das Skalarprodukt genügt

$$
 \sum_{i\ne j}\|E_j T_i\|^2=O(qB).
$$

Auf einer $ij$-Fläche ist der Beitrag für diese Reihenfolge das
Quadrat der Zahl $b$ ihrer mit $T_i$ markierten Geraden, denn
$E_jT_i=b/q$ auf allen $q^2$ Punkten. Summiert man $b$ über beide
Reihenfolgen und alle Flächen, zählt jede markierte Gerade $n-1$
Mal. Außerdem ist $b(b-1)\le m_F(m_F-1)$. Das gibt die Schranke.

Nun ist $E_i p=\sum_{j\ne i} p_{ij}$ mit symmetrischen Indizes.
Im Skalarprodukt mit $T_i$ darf man jeweils $E_jT_i$ einsetzen.
Cauchy und (2) erlauben daher den Ersatz
$p_{ij}\mapsto u_{ij}/2$ mit Gesamtfehler $o(qB)$.
Auf dem Träger von $T_i$ ist $\sum_{j\ne i}u_{ij}/2=1$.
Das Skalarprodukt ist also $\sim2qB$, wie für (3) benötigt.

### Der negative Anteil auf leeren Geraden

Sei $\mathcal L$ die Menge der leeren Geraden vom Grad zwei.
Bis auf $o(qB)$ Inzidenzen mit diesen Geraden gilt $h=2$ nach
G, §5. Für die Verwendung von (2) brauchen wir eine
Schranke für die Vielfachheit. Nenne eine Inzidenz $(L,y)$ erklärt,
wenn in einer der beiden schweren Flächen durch $L$ die Quergerade
durch $y$ besetzt und vom Grad höchstens zwei ist. Bis auf $o(qB)$
Inzidenzen gilt dies. In der Tat liefern die komplementären
Projektionen den Treffer, und besetzte Geraden höheren Grades kosten
höchstens $q\sum_{s_L\ge3}s_L=o(qB)$ Beiträge. An einem Punkt mit
$h=2$ gibt es höchstens vier erklärte Inzidenzen. Also folgt aus
(2) und (3) für fast jedes $L\in\mathcal L$ gleichzeitig

$$
 p(y)=1+o(1)\text{ an }q-o(q)\text{ Stellen},\qquad
 q^{-1}\sum_{y\in L}p(y)=o(1).                               \tag{4}
$$

Hier und unten kann man die Toleranzen durch Markov gemeinsam wählen.
Wähle $K=K_q\to\infty$ so langsam, dass die $o(q)$ übrigen Stellen
aus (4) auf jeder guten Geraden sogar nur $o(q/K)$ Stellen sind.
Sei $A=\{y:p(y)<-K\}$. Da $g\ge-1$, folgt aus (2)

$$
 \sum_A p^2=o(qB),\qquad |A|=o(qB),\qquad
 \sum_{y\in L\cap A}(-p(y))\ge (1-o(1))q                    \tag{5}
$$

für fast alle $L\in\mathcal L$. Die letzte Aussage folgt durch
Abziehen der positiven Stellen in (4), denn die negativen Stellen
außerhalb $A$ können zusammen nur $o(q)$ ausgleichen.

**Verschärfung.** Man darf in (5) sogar Stellen weglassen, an denen
eine der beiden Quergeraden besetzt ist und Grad $\le K$ hat,
gegebenenfalls nach langsamerer Wahl von $K$. An jedem $y\in A$
gibt es höchstens $K h(y)$ solche Inzidenzen. Wegen
$\sum_A h^2=o(qB)$ nach §1 und (5) ist ihr Beitrag
$\le K\sqrt{\sum_A h^2\sum_A p^2}=o(qB)$ bei langsamer Wahl
(die Abschätzungen gelten schon auf $\{p<-2\}$).
Markov genügt. Die verbleibenden Inzidenzen heißen im Folgenden
Fehlstellen. Eine Fehlstelle kann beide Quergeraden leer haben.

Für **jede** Auswahl $\mathcal M\subseteq\mathcal L$ mit
$|\mathcal M|=\Omega(B)$ sei $w(y)$ die Zahl ihrer Fehlstellen an
$y$. Nach Cauchy

$$
 (1-o(1))q|\mathcal M|\le\sum_A w(-p)
 \le\sqrt{\sum_A w^2\sum_A p^2},\qquad
 \sum_A w^2=\omega(qB).                                    \tag{6}
$$

Damit gilt die Behauptung im Kopf, weil $w\le W$. Insbesondere hat
eine zufällige Gerade in $\mathcal L$ in Wahrscheinlichkeit
unbeschränkt viele Fehlstellen. Sonst wähle auf einer Teilfolge
$\Omega(B)$ Geraden mit je höchstens $C$ Fehlstellen, dann wäre
$\sum w^2\le nC|\mathcal M|$. Ebenso wächst der Mittelwert von
$W$ längs einer zufälligen ausgewählten Geraden gegen unendlich
in Wahrscheinlichkeit. Für eine Teilfamilie mit beschränktem
Mittel wäre schon die Quadratsumme ihrer eigenen Vielfachheiten
$O(qB)$. Zugleich hat fast jede Gerade nur $o(q)$ Stellen in $A$
nach (4). Im Unterschied zur [Überlappung von Dreierschnitten](LEMMA_Z_GLIED_ASTRA.md#5-was-sich-an-der-grenze-häufen-müsste-c)
sind dies Aussagen über ursprüngliche Geraden und Punkte.

**[O] Hürde.** Bei zwei leeren Quergeraden fehlt das Geradensymbol
in beiden Projektionen. Komplementarität bis auf $o(q)$ Symbole
lässt unbeschränkt viele solche Lücken zu. Bei einem Treffer auf
einer Geraden hohen Grades greift die Vielfachheitsschranke für
erklärte Inzidenzen nicht. Das Verwerfen ganzer Flächen aus §2
erhält einen positiven Anteil der Paare, beseitigt aber nicht
einzelne fehlende Symbole auf jeder Geraden. Eine Schranke
$O(qB)$ in (6) für nur eine Teilfamilie positiver Dichte würde
den Rand ausschließen.

## 4. Ein Modell über Permutationen [H]

### Die ausgezeichneten Flächen und die Geraden

Sei $q=r^2$ mit $r\to\infty$. Teile die Symbole in $r$ Gruppen
der Größe $r$. Eine $ij$-Fläche heißt ausgezeichnet, wenn auf den
übrigen Achsen jedes Symbol genau einmal vorkommt. Ein
$ijk$-Schnitt heißt ausgezeichnet, wenn außerhalb alle $q-1$
Symbole verschieden sind. Er enthält genau eine ausgezeichnete
Fläche je Orientierung, jeweils beim fehlenden Symbol $t$.
Jede ausgezeichnete Fläche hat alle $q$ Erweiterungen dieser Art.
In diesem Abschnitt sind dies Vorgaben, keine Schwellen für $m_F$.

Jede enthaltene $j$-Gerade hat außerhalb $j$ genau ein doppeltes
Symbol $a$, etwa an $i,k$, und alle anderen Symbole einmal.
Sie liegt in genau zwei ausgezeichneten Flächen. Nenne solche
Geraden Knoten. Ihre Zahl ist
$M=n\binom{n-1}2 q!$. An einem Punkt auf irgendeiner
ausgezeichneten Fläche kommen alle Symbole vor. Bei zwei doppelten
Symbolen bilden die vier ausgezeichneten Flächen einen Viererkreis,
bei einem dreifachen Symbol drei Flächen ein Dreieck.

### Wahl der besetzten Geraden

Schreibe $i<k$. Trage an die Stelle $i$ eine neue Marke $*$ und
an $j$ eine zweite Marke $\star$ ein. Die so entstehende
Permutation der $q+2$ Zeichen hat Vorzeichen $\sigma$, in der
Reihenfolge der Symbole gefolgt von $*,\star$. Multipliziere
$\sigma$ mit einem fairen Zufallsvorzeichen. Dessen Index besteht aus

* dem Symbol $a$ und dem Paar $i,k$,
* den Positionen aller anderen Symbole der Gruppe von $a$ in
  fester Symbolreihenfolge.

Verschiedene Indizes bekommen unabhängige Vorzeichen. Wähle den Knoten
bei Produkt $+1$. Vertauscht man die freie Position $j$ mit einem
Symbol außerhalb der Gruppe von $a$, wechselt die Wahl exakt.
Der Index bleibt gleich und die Permutation hat eine Transposition
erfahren. Das paart auch für jeden festen Index die beiden Vorzeichen
gleich häufig, indem man mit einem fest gewählten gruppenfremden
Symbol tauscht. Genau $M/2$ Knoten sind gewählt.

Pro ausgezeichneter Fläche und Richtung werden im Erwartungswert
$q/2$ Geraden gewählt. Denn die $q$ Tests haben verschiedene verdoppelte Symbole
und sind unabhängig, also ist die erwartete absolute Abweichung
$O(\sqrt q)$.

### Gleichzeitig Wörter auf den gewählten Geraden

Als mögliche Wörter dienen die Punkte mit allen Symbolen und zwei
doppelten Symbolen $a,b$ derselben Gruppe. Jedes Wort hat vier
Knoten, durch Freilassen jeweils einer der vier doppelten Positionen.
Behalte es als Hyperkante, wenn alle vier gewählt sind.
Verschiedene Knoten gehören zu höchstens einer gemeinsamen Kante,
weil sich zwei verschiedene Geraden höchstens einmal schneiden.

Bedingt auf die Wahl eines Knotens ist sein Grad exakt
$\mathrm{Bin}(r-1,1/8)$. Für jedes $b\ne a$ der Gruppe trage $b$
in die freie Position $j$ ein. Der bisherige Ort von $b$ sei $l$.
Freilassen von $l$ ergibt denselben Doppelbuchstaben $a$ mit
verschobener Position von $b$ im Vorzeichenindex. Freilassen von
$i$ oder $k$ ergibt Doppelbuchstaben $b$ mit Positionen $j,l$
und verschiedenen Positionen von $a$ im Index. Alle $3(r-1)$
Indizes sind untereinander und vom Ausgangsindex verschieden.

Setze $D=(r-1)/8$. Die erwartete Summe der absoluten Abweichungen
der gewählten Grade von $D$ ist $O(M\sqrt r)$. Wähle die Vorzeichen
so, dass diese Summe $o(MD)$ und zugleich der mittlere Fehler der
Flächengrößen $o(q)$ ist, möglich durch Markov. Lösche an zu großen
Graden Kanten, bis der Maximalgrad $\le\lfloor D\rfloor$ ist.
Das kostet $o(MD)$ Kanten. Mit Gewicht $1/D$ pro übriger Kante ist
die Gesamtmasse $M/8-o(M)$, jede Knotenlast höchstens eins und
jede gemeinsame Last zweier Knoten höchstens $1/D$.
Nach dem [Rundungslemma, Nr. 451, §5](LEMMA_Z_KAPPA_R_ASTRA.md)
[Ü] erhält man ein Matching der Größe $M/8-o(M)$.

Nenne die zugehörige Wortmenge $S_0$. Sie besetzt alle bis auf
$o(M)$ gewählten Knoten und keinen ungewählten. Sie hat
Mindestabstand zwei oder mehr. Eine Änderung einer einfach
vorkommenden Stelle würde ein Symbol verlieren, eine Änderung
einer doppelten Stelle würde denselben Knoten zweimal benutzen.
Jeder Knoten liegt in zwei ausgezeichneten Flächen. Somit haben
fast alle diese Flächen $q/2+o(q)$ Wörter, und die Besetzung
ist eine Teilpermutation.

### Blockierung und Orientierung im Modell

In einem ausgezeichneten Schnitt mit fehlendem Symbol $t$ muss jedes
Wort von $S_0$ mindestens eine seiner drei freien Stellen mit $t$
belegen. Also liegt es auf einer der drei ausgezeichneten Flächen.
Deren paarweise Schnitte kosten jeweils höchstens ein Wort.
Fast jeder ausgezeichnete Schnitt hat folglich $(3/2+o(1))q$
Wörter, weil alle Flächen gleich oft erweitert werden.

Fixiere etwa die $i$-Stelle auf $a$ außerhalb der Gruppe von $t$.
In der so erhaltenen $jk$-Fläche kann ein Wort nur $j=t$ oder
$k=t$ haben. Die beiden entsprechenden Knoten mit Doppelbuchstaben
$a$ gehen durch Vertauschung der freien Stelle mit $t$ ineinander
über. Genau einer ist gewählt. Wenn er im Matching vorkommt, ist
die Fläche genau einfach belegt. Ein fehlender Knoten kostet hier
höchstens $2q$ Tests, da er auf zwei ausgezeichneten Flächen liegt,
jeweils mit $q$ Erweiterungen. Insgesamt gibt es
$3q\binom n3 q!=\Theta(qM)$ Tests, und die ausgeschlossene
Symbolgruppe kostet den Anteil $r/q$. Damit gilt in fast jedem
ausgezeichneten Schnitt je Richtung die einfache Blockierung bis auf
$o(q)$ Stellen. Dieselbe Rechnung zeigt Komplementarität bis auf
$o(q)$ Symbole auf den Schnittgeraden.

Wähle nun einen ausgezeichneten Dreierschnitt und darin einen Punkt
gleichverteilt. Mit Wahrscheinlichkeit $1-o(1)$ liegen seine drei
freien Symbole und $t$ in vier verschiedenen Gruppen. Der Punkt
hat drei doppelte Symbole und das fehlende $t$. Die ausgezeichneten
Tripel durch ihn sind genau die acht Wahlen eines Vertreters pro
Doppelpaar. Stellt man einen Vertreter $i$ auf $t$, bleibt ein
Viererkreis aus den beiden anderen Paaren. Nur deren vier Richtungen
können treffen, weil bei Änderung eines einfachen Symbols dieses
verloren ginge. Der Punkt selbst liegt wegen der verschiedenen
Gruppen nicht in $S_0$.

Zeichne $i\to j$, falls die $j$-Gerade nach dieser Einstellung gewählt
ist. Für $j,j'$ aus demselben anderen Paar wechselt die Wahl beim
Tausch der freien Position mit dem Symbol dieses Paars. Der
Doppelbuchstabe des Knotens gehört zum dritten Paar. Für $i\to j$
und $j\to i$ tauscht man die freie Position mit $t$. Wieder wechselt
die Wahl. Also entsteht zwischen je zwei Paaren ein gerichteter
Viererkreis. Die Entscheidungen stimmen mit wirklichen Treffern
überein bis auf Wahrscheinlichkeit $o(1)$. Für eine feste Rollenwahl
im ursprünglichen Tripel ist der geprüfte Knoten vor der
Gruppenbedingung gleichverteilt, denn die gegenüberliegende
ausgezeichnete Fläche ist gleichverteilt und ebenso die Position
der Geraden in ihr. Jede andere Wahl der Vertreter erhält das Maß
auf guten Inzidenzen durch Vertauschen der beiden Kopien in der
Wahl des Tripels. Es sind nur konstant viele Tests. Auch die
beiden Kreisrichtungen im Link wechseln bei Variation des
Spitzensymbols annähernd hälftig für fast jeden solchen Test.
Betrachte im ursprünglichen $ijk$-Tripel den Pfeil $j\to k$ bei
Variation des $i$-Symbols. Nach Einstellung von $j$ auf $t$ entscheidet
die $i$-Projektion der ausgezeichneten $ik$-Fläche darüber, ob $k$
trifft. Sie umfasst fast immer $q/2+o(q)$ Symbole. Die Ausnahmen
bei der Orientierung kosten nach Mittelung fast immer $o(q)$ Symbole.

**Reichweite.** Das ist ein Oktaeder an einer zufälligen
ausgezeichneten Inzidenz. Für einen zufälligen Raumpunkt liefert
dieses Modell gewöhnlich gar kein Tripel. Es hat
$|S_0|\sim M/8=o(B)$ und pro Orientierung $q!$ ausgezeichnete
Flächen. Der benötigte Mittelwert in G ist $\sim8B/q^3$.
Beide Vergleiche folgen bereits aus $q!/q^q\le 2^{-\lfloor q/2\rfloor}$.

**Ausschluss für Überlagerungen.** Erlaube Kopien mit unabhängigen
Symbolumbenennungen je Achse. Sei $C(y)$ die Zahl der Kopien, in
denen $y$ auf einer ausgezeichneten Fläche liegt. Enthalten diese
Flächen einen positiven Anteil der schweren Flächen eines
Randarrays, so liegen darin $\Omega(B)$ verschiedene leere
Geraden vom Grad zwei. Denn jede schwere Fläche enthält mindestens
$0{,}98q$ leere Geraden, und die Inzidenzen mit Grad ungleich zwei
kosten $o(B)$. Für diese Auswahl gilt $W(y)\le4 C(y)$, weil
in einer Kopie nur doppelte oder dreifache Positionen als
Geradenrichtungen in Frage kommen. Also verlangt (6)
$\sum_A C(y)^2=\omega(qB)$. Insbesondere scheitert beschränkte
Vielfachheit, auch wenn nur Teilmengen der Kopien verwendet werden.
Im letzteren Fall darf $C$ nur die tatsächlich verwendeten
ausgezeichneten Flächen je Kopie berücksichtigen.

## 5. Kontrollen und Beispiele [R, Ü]

[Prüfer und Referenz](../../scripts/fernziel/lemma_z_rand4_astra/) ·
Python 3.12.14, Standardbibliothek, ein Prozess auf AMD EPYC 9V74,
deterministisch ohne Seed oder Zeitgrenze. Kein Suchlauf nach
einem Tabellenarray. Der erfolgreiche Erstlauf dauerte 20,444 s,
die beiden Wiederholungen 19,799 und 18,283 s, zusammen 58,526 s.

```bash
bash scripts/fernziel/lemma_z_rand4_astra/run_all.sh
```

**Gesamtarrays.** Die Eingaben und die Quotientengeometrie bei 5
und 7 stammen aus [G, §7](LEMMA_Z_GLOBAL_ASTRA.md). Deren beste
dort geprüfte geradeneinfache Beispiele haben bei $q=4,5,7$
die Werte $d/Q=11/2,9,19$ [Ü]. Hier kommt als Vergleich noch das
352er-Array bei 4 hinzu. Keine Optimalitätsaussage.
Für die kleine Inzidenzkontrolle verwenden wir $m_F\ge3$ und
behalten ab zwei brauchbaren besetzten Geraden je Richtung.
Das Skript prüft (1) mit $2-\mathbf1_{L\text{ besetzt}}$ anstelle
von $q/3-1$ und berechnet $p$ ganzzahlig skaliert als Koeffizient
von $z^2$ in $\prod_i(q\mathrm{Id}-qE_i+zqE_i)g$.
Es prüft den Kugeleigenwert, die Projektionsnorm und Cauchy für
$W$ und $g-p$. Die Spalte `line_error` der Referenz gibt die linke Seite von (3) an.
Die Quotientenwerte haben keinen Liftfaktor.

| $q$ | $\lvert S\rvert$ | behalten | $\sum W$ | $\sum W^2$ | $\min p$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 344 | 88 | 256 | 416 | $-435/512$ |
| 4 | 352 | 160 | 128 | 160 | $-87/128$ |
| 5 | 4 250 | 14 | 10 | 10 | $-336/625$ |
| 7 | 1 142 876 | 31 | 189 | 219 | $-1164/2401$ |

**Modell.** Die Regeln funktionieren auch für $r$ als Teiler von $q$ mit
$1<r<q$. Für $(q,r)=(4,2),(6,3)$ testet der Prüfer alle Knoten,
die Verschiedenheit der Vorzeichenindizes und 2 880 bzw. 362 880
Vorzeichenwechsel. Für ein festes Vorzeichen je Index
$(-1)^{a+ik+\sum\text{Positionen}}$ (nullbasiert) liefert ein
gieriges Matching 32 bzw. 3 216 Wörter mit Mindestabstand mindestens
zwei. Das ist nur eine Inzidenzkontrolle. Bei $q=8$ testen wir alle
18 900 Platzierungen der Paare $0,2,4$ bei festen übrigen Symbolen
in der Reihenfolge $1,3,5,6$ mit fehlender 7. Geprüft werden die
gerichteten Kreise der **Wahl** vor dem Matching.

**Negativkontrolle.** Ein Vorversuch bei $q=4$ paarte $a$ fest mit
$b=a\mathbin{\mathrm{xor}}1$. Auf einer ausgezeichneten $ij$-Fläche
mit $a,b$ an $k,l$ außerhalb sollte $(a,b)$ aufgenommen werden,
wenn $\sigma(-1)^a R_{ik}R_{jl}=1$, mit Marken an $i,j$ und
$R_{uv}=1$ für zyklischen Abstand $(v-u)\bmod 6$ von 1 oder 2
sowie bei Abstand 3 mit $u<v$, sonst $-1$. Die Regel ist unter
Vertauschung der beiden Kopien eines Doppelbuchstabens invariant
und unter Tausch der Rollen $(i,a),(j,b)$ ebenfalls.
Doch in $(0,*,*,0,2,1)$ bestehen weder $(1,3)$ noch $(3,1)$
den Test. Der Faktor $R_{jl}$ stört den nötigen Vorzeichenwechsel.
In §4 ist die freie Position deshalb aus dem Zufallsindex entfernt.
