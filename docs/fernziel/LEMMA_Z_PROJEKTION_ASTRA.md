# Lemma Z · Wie viel tragen gemeinsame Klassen in den Projektionen?

## Ergebnis zuerst

**[O] Lemma Z bleibt offen.** Der in [§5 des Ausgangstexts](LEMMA_Z_SPEKTRUM_ASTRA.md)
vorgeschlagene erste Test lässt sich entscheiden. Die Ausdehnung vom
einzelnen Wort zu einer gemeinsamen Klasse kostet im Fenster einen
Faktor der Größenordnung $q$. Am Rand $d/Q\to4$ kann man diesen
Verlust scharf bestimmen.

* **[H] Einzelwort und gemeinsame Wahl.** In jeder Projektion liegt
  jedes vorgegebene Wort in einer Klasse der Größe $(1-o(1))B$, die
  jede Gerade höchstens einmal trifft. Wählt man pro Projektion
  $t$ disjunkte solche Klassen ohne Größenvorgabe, ist der maximal
  erfasste Anteil der Kugelzählung bei $d=O(Q)$ von der Ordnung
  $t/q$. Für $d/Q\to4$ ist er gleich
  $(1+o(1))\min(2t/q,1)$, gleichmäßig für $1\le t\le q$ (§§1–2).
* **[H] Wechselnde Achsengruppen.** Bei gleich großen Symbolteilen
  mit wachsender Größe lässt sich die Frage nach einem positiven
  Anteil auf die mittlere Belegungsdichte der getroffenen Kästen
  zurückführen. Eine Optimierung über alle Färbungen entfällt (§3).
* **[H] Alle Achsen gleichzeitig am Rand 4.** Selbst die beste
  Wahl einer dritten Achse je geordnetem Achsenpaar erfasst nur
  $o(D)$ des Gewichts an Wörtern mit einem weiteren Konflikt in
  dieser Richtung (Satz C, §4). Daher gilt der Ausschluss aus
  Satz A am Rand 4 auch für **beliebig viele Gruppen mit mindestens
  zwei Achsen** und $o(q)$ Symbolteilen, auch ungleich großen (§5).
  Es gibt keine Voraussetzung über das dritte Moment der Trefferzahl.
* **[H] Gegenversuch.** Daraus folgt ein Ausschluss für lokale
  Verschiebungen in den Projektionen. Bei Annäherung an 4 darf nur
  ein verschwindender Anteil der Achsenpaare auch nur einen Partner
  mit einer gemeinsamen Untergruppe der Ordnung mindestens drei
  besitzen. Für jedes feste $C$ gilt eine Version mit vielen Partnern (§6).

Astra · Fortsetzung von [#911](https://github.com/Justus42/covering-arrays-theory/pull/911)
auf 25e9f98 · [H] Handbeweis C, Fremdgegenlese offen · [R] Rechnung ·
[Ü] übernommener Eingang · [O] offen. Außerhalb der Stufen.
Die Eingänge am Rand 4 werden unten aus [Nr. 315](R3_TQ_ECKE_ASTRA.md)
und direkten Zählungen hergeleitet.

## 1. Das einzelne Wort und der gemeinsame Preis [H]

Wie in [Satz A, §§1–2](LEMMA_Z_SPEKTRUM_ASTRA.md) sei $S$ geradeneinfach
und blockierend, $n=q+2$, $B=q^q$, $Q=B/q^2$, $N=|S|=B+d$,
$J=\binom n2$, $R=Jd$. Löschen von $j$ identifiziert $S$ bijektiv
mit $A_j$. Eine Klasse ist eine Teilmenge von $A_j$, die jede
Koordinatengerade höchstens einmal trifft. Für die Fläche $F=F_{ij}(x)$
sei $m_F=|S\cap F|$ und $e_F=m_F-1$. Mit $h(y)=|S\cap B_1(y)|$ setze

$$
 \gamma_{ji}(x)=\sum_{x'\in(S\cap F)\setminus\{x\}}
   \frac1{h(x_{j\leftarrow x'_j})},\qquad
 g_j(x)=\sum_{i\ne j}\gamma_{ji}(x).
$$

Hier bezeichnet $g_j$ ein Wortgewicht. Die Gruppenzahl aus dem
Ausgangstext heißt hier $b_j$. Nach (1)–(2) dort gilt

$$
 \gamma_{ji}(x)\le e_F/2,\quad g_j(x)\le q-1,\quad
 \sum_{x,j}g_j(x)=D=\sum_y(h(y)-1)_+\ge(q-1)B.                      \tag{9}
$$

Ein Wort in $A_j$ heißt isoliert, wenn alle seine Geraden einfach
belegt sind. Sei $I_j$ die Menge dieser Wörter. Jede Richtung enthält
höchstens $2d$ Wörter auf mehrfach belegten Geraden, denn $m\le2(m-1)$
für $m\ge2$. Also

$$
 |I_j|\ge N-2(n-1)d=B-(2n-3)d.
$$

**Jede** Klasse lässt sich um ganz $I_j$ erweitern. Dies gilt insbesondere
für ein einzelnes vorgegebenes Wort. Alle Isolierten haben Gewicht null.

Sei $M_t$ die maximale Summe der erfassten $g_j$ über alle $j$, wenn
man je $j$ höchstens $t$ paarweise disjunkte Klassen wählt. Die Wahl
darf von $j$ abhängen. Für $1\le t\le q$ ist

$$
 \frac tq D\le M_t\le\min(D,tR).                                   \tag{10}
$$

Die ursprünglichen $j$-Symbole liefern $q$ disjunkte Klassen.
Die $t$ schwersten je Projektion genügen links. Jede $i$-Gerade liefert
rechts höchstens $t e_F/2$ nach (9). Summieren zählt jede Orientierung
zweimal. Im Fenster $c=d/Q\le C$ ist folglich
$M_t/D=\Theta_C(t/q)$.

Sei $W_1$ das Maximum der linken Seite von Satz A für eine Gruppe
aller Achsen außer $j$ je Projektion und ungeteilte Alphabete.
Eine Partition der Treffer in Klassen lässt sich durch einzelne
Nichttreffer auf den ganzen Raum ergänzen. Es gilt

$$
 \frac{\min_j|I_j|}{B} M_1 \le W_1\le\frac NB M_1.                 \tag{11}
$$

Links fülle man die beste Klasse mit den Isolierten auf. Rechts
summieren sich die Klassengewichte $|Z\cap A_j|/B$ je Projektion zu
$N/B$. Also ist $W_1=(1+O_C(1/q))M_1$. Maximieren **je Wort**
gäbe hingegen $(1-o(1))D$. Das erklärt den Verlust bei der gemeinsamen
Wahl bereits für eine Gruppe.

## 2. Die scharfe Kurve bei Annäherung an 4 [H, Ü]

Ab hier gelte in diesem Abschnitt $c\to4$. Wir begründen die folgenden
Eingänge auch für §§4–6. Es gibt eine Toleranz $\eta_q\to0$, sodass
für die schweren Flächen $\mathcal H=\{F:|m_F/q-1/2|\le\eta_q\}$ gilt

$$
 \sum_{F\notin\mathcal H} e_F=o(B),\qquad
 \sum_{h(y)\ge3} h(y)^2=o(qB),\qquad D\sim qB.                     \tag{12}
$$

In der Tat ist nach [Nr. 315, §5](R3_TQ_ECKE_ASTRA.md) bei Wahl
eines Dreierschnitts $U$ mit Gewicht $k_U=|S\cap U|-q$ fast immer
$k_U/q\to1/2$ in Wahrscheinlichkeit, und in jeder Orientierung liegt
bis auf $o(q)$ der ganze Überschuss auf einer Fläche. Der zweite
Grenzfall entfällt wegen $m_F\le q$. Wähle die Toleranz genügend
langsam fallend. Weil jede Fläche in $q$ Dreierschnitten liegt und
$\sum_U3k_U=qR$, folgt die erste Aussage. Weiter ist
$\sum_y\binom{h(y)}2=\sum_F m_Fe_F\sim qR/2\sim qB$ durch Zählen
der Kreuzungen in jeder Fläche. Subtraktion von (9) lässt bei
$h\ge3$ den Rest $\binom{h-1}2\ge h^2/9$. Das gibt (12).

Für $x\in S$ sei $a_j(x)$ die Zahl schwerer Flächen durch die
$j$-Gerade von $x$. Dann

$$
 \sum_{x,j:\,a_j(x)\ge3}a_j(x)=o(B).                              \tag{13}
$$

Jede schwere Fläche liefert auf dieser Geraden mindestens
$(1/2-\eta_q)q-1$ zusätzliche Treffer in ihrer zweiten Richtung.
Bei $a_j(x)\ge3$ bleiben selbst nach Abzug von $q-1$ Plätzen für
einzelne Zusatztreffer noch $\Omega(q a_j(x))$ an Punkten mit
$h\ge3$. Diese zählen global höchstens $\sum_{h\ge3} h(h-1)$.
Die Rechnung benutzt nur besetzte Geraden und entspricht dem
ersten Schritt in [#909, §3](https://github.com/Justus42/covering-arrays-theory/blob/f82729a/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md).

**Satz P.** Gleichmäßig in $1\le t\le q$ gilt

$$
 \boxed{M_t/D=(1+o(1))\min(2t/q,1),\qquad W_1/D\sim2/q.}           \tag{14}
$$

Die obere Schranke folgt aus (10), (12) und $R\sim2B$.
Verwerfe in jeder Projektion die Wörter auf mindestens einer
mehrfach besetzten nicht schweren Geraden sowie diejenigen mit
$a_j(x)\ge3$. Insgesamt kostet dies nach (12)–(13) nur $o(B)$
Paare $(x,j)$ und daher $o(D)$ Gewicht. Isolierte lasse vorerst weg.

Die übrigen Wörter liegen auf einer oder zwei schweren Geraden.
Mache pro Projektion die schweren Geraden zu Knoten und jedes
Wort zu einer Kante zwischen seinen beiden Geraden. Bei nur einer
Geraden erhält das Wort einen eigenen Blattknoten. Der Graph ist
einfach, weil zwei verschiedene Geraden höchstens einen Punkt gemeinsam
haben. Sein Maximalgrad ist höchstens $(1/2+\eta_q)q$.
Nach dem klassischen Kantenfärbungssatz von Vizing [Ü, einfache
endliche Graphen, höchstens $\Delta+1$ Farben] genügen
$L=\lfloor(1/2+\eta_q)q\rfloor+1$ Matchings. Jedes ist eine Klasse,
denn jede noch mögliche Kollision läge auf einer schweren Geraden.

Die $\min(t,L)$ schwersten Farben je Projektion tragen zusammen
mindestens $\min(t/L,1)(D-o(D))$. Der Fehler steht **innerhalb**
des Faktors, also gilt der relative Schluss auch für $t=1$.
Mit (11) folgt der zweite Teil. $\square$

## 3. Wechselnde Achsengruppen ohne Suche über alle Färbungen [H]

Hier ist $c\le C$ beliebig. Nutze die Kästen aus Satz A mit einer
festen Gruppierung je Projektion und $s$ gleich großen Symbolteilen
je Achse der Größe $r=q/s\ge3$. Jeder Kasten $U$ einer Gruppe $G$
der Größe $b$ hat $r^b$ Punkte und $K=r^{b-1}$ Geradenstücke je
Richtung. Setze $a_U=|A_j\cap U|$, $\rho_U=a_U/r^b$.
Ziehe $(x,j,i)$ mit Wahrscheinlichkeit $\gamma_{ji}(x)/D$ und
verwende den Kasten des Bilds von $x$ in der Gruppe von $i$.
Sei $A=\mathbb E_\gamma\rho_U$ und $W$ das Maximum von
$\mathbb E_\gamma w$ über alle zulässigen Klasseneinteilungen,
$w=|A_j\cap Z|/K$ in Klasse $Z$. Dann

$$
 \boxed{(1-(r-1)^{-2})A-2/r\le W\le\sqrt{(qR/D)\,A}.}             \tag{15}
$$

**Oben.** Auf jedem Geradenstück sind die Klassen verschieden.
Dort ist die Summe von $w$ über die Treffer höchstens $a_U/K=r\rho_U$.
Daher summiert sich $w/\rho_U$ je ganzer Geraden über die Treffer
zu höchstens $sr=q$. Nach (9) ist
$\mathbb E_\gamma(w/\rho_U)\le qR/D$. Cauchy und $w\le1$ liefern
die Behauptung. Leere Kästen haben kein Stichprobengewicht.

**Unten.** Färbe je Kasten durch Addition modulo $r$, nach unabhängigen
zufälligen Symbolpermutationen je Achse des Kastens. Bei Hammingabstand
$l\ge1$ haben zwei Punkte dieselbe Farbe mit Wahrscheinlichkeit

$$
 p_l=\frac{1+(-1)^l/(r-1)^{l-1}}r .
$$

Die Differenz jeder beteiligten Stelle ist gleichverteilt auf den
Nichtnullwerten. Also $p_1=0$ und $p_{l+1}=(1-p_l)/(r-1)$.
Für $l\ge2$ ist $p_l\ge(1-(r-1)^{-2})/r$. Bei einem gegebenen Treffer
sind höchstens $b(r-1)$ andere Treffer Nachbarn. Mit seinem eigenen
Beitrag $1/K$ ergibt sich ein erwartetes Gewicht von mindestens
$(1-(r-1)^{-2})\rho_U-b/K$. Für $b\ge2$ ist $b/K\le2/r$, für
$b=1$ ist das Gewicht ohnehin eins. Mitteln beweist (15). $\square$

Für $r\to\infty$ ist ein positiver Anteil in der gewichteten
Klassenfrage also gleichwertig zu einem positiven Anteil in Kästen
positiver Dichte, jeweils mit festen positiven Schwellen.
Der Faktor $qR/D$ bleibt im Fenster beschränkt. Insbesondere kann
die Wahl komplizierterer Klassen in dünnen Kästen das Problem nicht
lösen. Die Färbung wird nur für die untere Abschätzung randomisiert.


## 4. Satz C · Wahl einer dritten Achse [H, Ü]

Es gelte wieder $c\to4$. Schreibe $m_{ji}(x)=m_{F_{ij}(x)}$. Dann

$$
 \boxed{H_*:=\sum_{j\ne i}\max_{k\notin\{j,i\}}
      \sum_{x\in S}\gamma_{ji}(x)\,{\bf1}_{m_{jk}(x)\ge2}=o(D).}   \tag{16}
$$

Das Maximum steht **vor** der Summe über Wörter. Es gibt sogar eine
räumlich variable Fassung. Markiere Dreierschnitte $U$ mit geordneten
Achsen $(j,i,k)$ so, dass jede orientierte $ij$-Fläche für die
Reihenfolge $(j,i)$ in höchstens einem so markierten Schnitt liegt.
Dann ist die Summe der obigen Beiträge über die markierten Schnitte
und ihre Wörter $o(D)$, gleichmäßig in der Markierung. Die maximierenden
Achsen aus (16) definieren eine solche Markierung durch Auswahl
sämtlicher Schnitte mit diesen Achsen.

**Beweis.** Setze $M=(1/2-\eta_q)q$. Es genügen zunächst Inzidenzen
$(x,j,i)$ mit schwerer $ij$- und schwerer $jk$-Fläche.

* Beiträge mit nicht schwerer erster Fläche kosten höchstens
  $q\sum_{F\notin\mathcal H} e_F=o(qB)$ nach (9) und (12).
* Bei schwerer erster Fläche verwirf $a_j(x)\ge3$ nach (13).
  Nun gibt es höchstens zwei mögliche $i$ je $(x,j)$. Eine
  mehrfach belegte, nicht schwere zweite Fläche trifft insgesamt
  nur $o(B)$ Paare $(x,j)$, denn $\sum_{F\notin\mathcal H,m_F\ge2}
  2m_F\le4\sum_{F\notin\mathcal H}e_F$. So entstehen weitere $o(qB)$
  Kosten. Eine Beschränkung der Häufigkeit, mit der dieselbe Achse
  $k$ gewählt wird, ist entbehrlich.

Fixiere $0<\delta<1$. In markierten Schnitten mit $|S\cap U|<\delta q^2$
gibt es weniger als $\delta q^2/M$ schwere $jk$-Flächen. Jede trifft
eine gegebene schwere $ij$-Fläche in höchstens einem Wort, weil der
Schnitt eine Gerade ist. Jede orientierte erste Fläche zählt nur
einmal, und es gibt $O(B/q)$ solcher schweren Flächen. Das kostet
$O(\delta B)$ Inzidenzen, also $O(\delta qB)$ Gewicht.

Es bleiben die dichten Schnitte mit $|S\cap U|\ge\delta q^2$.
Über alle markierten Schnitte summieren sich die Wörter mit mehrfach
besetzter erster Fläche zu höchstens $4R$, mit Markierungsvielfachheit.
In jedem dichten Schnitt zählen davon mindestens $\delta q^2-q$.
Folglich gibt es nur $O_\delta(B/q^2)$ dichte Markierungen. Verwerfe
in diesen Schnitten

1. Wörter auf einfach besetzten ersten Flächen, höchstens $q$ je Schnitt,
2. Wörter auf mehrfach besetzten, nicht schweren ersten Flächen,
3. Wörter mit schwerer erster Fläche und $a_j(x)\ge3$.

Dies verwirft nach (12)–(13) insgesamt $o(B)$ Inzidenzen. Nenne die
übrigen Wörter behalten. Die dichten Markierungen mit weniger als
$\delta q^2/2$ behaltenen Wörtern enthalten insgesamt $o(B)$ Wörter,
weil dort mehr als die Hälfte verworfen wurde.

In jeder verbleibenden Markierung zeichne die behaltenen Wörter als
Dreiecke auf den drei Symbolklassen $i,j,k$. Die Dreiecke sind
kantendisjunkt. Nach dem Dreiecks-Entfernungslemma [Ü, Ruzsa und
Szemerédi, *Triple systems with no six points carrying three triangles*,
1978, in der Graphenform] gibt es $\Omega_\delta(q^3)$ Dreiecke in
der Vereinigung der Kanten. Denn zur Entfernung aller Dreiecke wären
mindestens $\delta q^2/2$ Kanten nötig. Nur $O(q^2)$ sind die
ursprünglichen Dreiecke. Jedes weitere Dreieck liefert einen Außenpunkt
$y$ mit drei Treffern. Es kann kein verworfenes Wort von $S$ sein,
weil schon seine $ik$-Kante eine besetzte $j$-Gerade festlegt.

**Die globale Zählung.** Fixiere $(y,j)$ mit Treffer $x$ auf dieser
Geraden. Die $ik$-Kante stammt von einem behaltenen Wort, also gerade
$x$. Es gibt höchstens zwei Möglichkeiten für $i$ wegen $a_j(x)\le2$.
Zu jeder bestimmt die orientierte Fläche $F_{ij}(x)$ die Markierung
eindeutig. Damit zählen sämtliche zusätzlichen Dreiecke zusammen
höchstens $2\sum_{h(y)\ge3} h(y)=o(qB)$. Dieser Schritt nutzt die
Auswahlregel für die **erste** Fläche, auch wenn am selben $y$ sehr
viele Achsen treffen. Die Technik des Dreiecks-Entfernens ist mit
[#909, §3](https://github.com/Justus42/covering-arrays-theory/blob/f82729a/docs/fernziel/LEMMA_Z_GLOBAL_ASTRA.md)
verwandt. Hier stellt die Markierung die beschränkte Vielfachheit her.

Es verbleiben $o_\delta(B/q^2)$ Markierungen mit je höchstens $q^2$
Wörtern. Die dichten Schnitte kosten also $o_\delta(qB)$ Gewicht.
Erst $q\to\infty$, dann $\delta\downarrow0$ gibt (16). $\square$

## 5. Satz A ohne Grenze für die Gruppenzahl am Rand 4 [H]

Bilde wie in Satz A je Projektion eine beliebige Partition der
übrigen Achsen. Sei $s_*$ die maximale Anzahl von Symbolteilen
je Achse in der jeweiligen Gruppe. Die Größen dürfen variieren.
Sei $W_{\ge2}$ die **unnormierte** linke Seite von Satz A, beschränkt
auf Gruppen mit mindestens zwei Achsen.
Für jede solche Gruppe seien $k$ die Referenzachse und $l\ne k$
eine weitere feste Achse der Gruppe. Für $a$ eine Achse und $v$ ein
Symbol definiere

$$
 d_{a,v}=|\{x\in S:x_a=v\}|-B/q.
$$

Dies ist die Summe der $e_F$ über alle Flächen mit $x_a=v$ in
**jeder** festen Orientierung, die $a$ auslässt. Insbesondere ist
$d_{a,v}\ge0$ und $\sum_v d_{a,v}=d$. Sei
$T_{jG}$ die Menge der $l$-Symbole in Teilen mit Länge kleiner als $L$.
Für $\lambda>1$, $L\ge1$ gilt

$$
\begin{aligned}
 W_{\ge2}\le{}& \lambda(s_*+q/L)R + H_* +
           \frac{2(q-1)d}{\lambda-1}\sum_j b_j\\
 &+\frac q2\sum_{j,G:\,|G|\ge2}\sum_{v\in T_{jG}}d_{l,v}.           \tag{17}
\end{aligned}
$$

**Beweis.** Schreibe $r_a$ für die Seitenlänge des aktuellen Kastens
in Richtung $a$ und $K_a=|U|/r_a$. Das Originalgewicht hat
Nenner $K_k$. Für jede feste Achse $a$ der Gruppe gilt
$\sum_U(a_U-K_a)_+\le d$ nach (4) im Ausgangstext.

* Für alle $i\ne k$ der Gruppe zusammen teste Achse $k$.
  Bei $a_U\le\lambda K_k$ ist die Summe der Gewichte der Treffer pro
  Geradenstück höchstens $\lambda$. Bei $a_U>\lambda K_k$ haben
  höchstens $K_k$ Treffer einfache ganze $k$-Geraden. Über diese
  Kästen summieren sich die $K_k$ zu höchstens $d/(\lambda-1)$.
  Jeder Treffer kostet nach (9) über alle $i$ zusammen höchstens $q-1$.
  Mehrfache $k$-Geraden erfasst (16).
* Für $i=k$ teste stattdessen $l$. Bei $x_l\in T_{jG}$ genügt
  $\gamma_{jk}(x)\le e_F/2$ mit höchstens $q$ Wörtern je Fläche.
  Das ist der letzte Term von (17). Bei $r_l\ge L$ und
  $a_U\le\lambda K_l$ ist die Summe der Gewichte der Treffer eines
  $k$-Geradenstücks höchstens $\lambda K_l/K_k=\lambda r_k/r_l$.
  Entlang der ganzen Geraden summieren sich die $r_k$ zu $q$.
  Bei $a_U>\lambda K_l$ gibt es wie oben in Summe höchstens
  $d/(\lambda-1)$ Treffer mit einfacher $l$-Gerade.

Damit ist je geordnetem Paar genau eine Testachse bestimmt, also genügt
einmal $H_*$. Die beiden Schranken pro ganzer Geraden ergeben mit (9)
den ersten Term. $\square$

**Kurze Teile.** Für $d>0$ sei $\epsilon_a$ die Totalvariation von
$(d_{a,v}/d)_v$ zur Gleichverteilung. Bei $c\to4$ gilt

$$
 \sum_a\epsilon_a\le 2+\sqrt{\tfrac q2\log((q-1)B/d)}
                      =O(\sqrt{q\log q}).                        \tag{18}
$$

Fixiere eine Flächenorientierung. Verteile auf den $B$ Restwörtern
die Wahrscheinlichkeiten $e_F/d$. Ihr Maximum ist höchstens $(q-1)/d$,
das Entropiedefizit bei natürlichen Logarithmen also höchstens
$\log((q-1)B/d)$. Entropiesubadditivität beschränkt die Summe der
Defizite der $q$ Einzelkoordinaten durch denselben Wert. Ihre
Randverteilungen sind gerade die obigen. Pinskers Ungleichung und
Cauchy geben (18) nach Hinzunahme zweier ausgelassener Stellen.
Das verwendet denselben Entropiegedanken wie
[Nr. 441](LEMMA_Z_ENTROPIE_ASTRA.md).

Da $|T_{jG}|\le s_*L$ und die $l$ für festes $j$ verschieden sind,
ist die Doppelsumme im letzten Term von (17) höchstens
$d(n^2s_*L/q+n\sum_a\epsilon_a)$. Für $s_*=o(q)$ wähle etwa
$L=(q/s_*)^{1/2}$ und $\lambda=(q/s_*)^{1/4}$. Mit (16), (18)
und $\sum_j b_j\le n(n-1)$ folgt

$$
 \boxed{c\to4,\quad s_*=o(q)\quad\Longrightarrow\quad
              W_{\ge2}=o(D).}                                    \tag{19}
$$

Dies ist gleichmäßig über die Zerlegungen. Eine Gruppe mit nur
einer Achse hat dagegen Gewicht eins an jedem Treffer, wenn man
Einpunktklassen benutzt. Bei gegebener Gruppierung trägt das Optimum
also bis auf $o(D)$ genau die Masse der Einachsengruppen. Insbesondere
erfasst keine Aufteilung in Zweier- und Dreiergruppen einen festen
Anteil. Die frühere Schranke (3) allein erlaubt dafür noch $O(D)$.

## 6. Anwendung auf den Gegenversuch mit lokalen Verschiebungen [H]

Im Bild $A_j$ sei zu $i$ eine weitere Achse $k$ verfügbar, wenn es
auf jeder $i$-Geraden eine Partition ihrer $q$ Symbole in höchstens
$p$ Teile mit folgender Eigenschaft gibt. Sind zwei Treffer im
selben Teil, so liegen beide auf mehrfach belegten $k$-Geraden.
Die Partition darf von der Geraden abhängen, die Wahl von $k$ nur
von $(j,i)$. Pro $i$-Gerade bleiben höchstens $p$ Treffer, deren
$k$-Gerade einfach ist. Daher hat die Gesamtheit solcher geordneten
Paare bei Auswahl je eines Partners höchstens Gewicht

$$
 H_*+\tfrac12\,p\,d\cdot\#\{\text{betrachtete geordnete Paare}\}.   \tag{20}
$$

Am Rand $c\to4$ trägt jede Teilmenge von $u$ geordneten Paaren
zusammen $(q/4)ud+o(qB)$, gleichmäßig in der Teilmenge. Denn
$\gamma_{ji}\le e_F/2$ hat über alle Inzidenzen zusammen Schlupf
$\sum_y\binom h2-D=o(qB)$, und (12) erlaubt das Ersetzen von
$m_F$ durch $q/2$ in der Summe von $m_Fe_F/2$. Für
$p\le(1/2-\epsilon)q$ mit festem $\epsilon>0$ liefert (20)
folglich $u=o(q^2)$.

**Beliebiges festes C.** Angenommen, außer einem Anteil $\theta$
der geordneten Paare gibt es jeweils mindestens $b$ verschiedene
Partner mit höchstens $p$ Teilen. Mittle (20) je Paar über seine
$b$ gewählten Partner, mit der jeweiligen inneren Summe statt des
Maximums. Für $x,j$ sei $t_j(x)$ die Zahl mehrfach belegter
Geraden durch das Bild von $x$. Dann sind je $i$ höchstens
$t_j(x)$ der Partner mehrfach belegt und
$\sum_{x,j}t_j(x)\le4R$. Mit (9) folgt

$$
 (q-1)B\le D\le qR\left(\theta+\frac pq+\frac4b\right).             \tag{21}
$$

So scheidet $d=O(Q)$ aus, falls $\theta=o(1)$, $p=o(q)$ und
$b\to\infty$. Die Partnerlisten können sich beliebig überschneiden.

**Konkrete Modellklasse.** Ordne den Symbolen je Achse eine abelsche
Gruppe der Ordnung $q$ zu. Sei $A_j$ invariant unter einer Gruppe von
Verschiebungen nur in $i,k$, die der Graph eines Isomorphismus
zwischen zwei Untergruppen der Ordnung $a$ ist. Zwei $i$-Treffer in
derselben Nebenklasse unterscheiden sich um einen zulässigen
$i$-Schritt. Verschiebe jeweils den anderen Treffer zum betrachteten
$i$-Symbol. Wegen der Injektivität ändert sich dabei das $k$-Symbol.
Damit gilt die Bedingung mit $p=q/a$. Die Gruppen dürfen für die
verschiedenen Partner unterschiedlich sein.

Insbesondere gelte $S=\{x:\sum_i\phi_i(x_i)\in W\}$ für injektive
Homomorphismen in eine abelsche Gruppe mit Bildern $U_i$.
Bei $d<B$ ist $U_i\cap U_j=0$ für $i\ne j$, sonst käme auf jeder
Fläche mindestens die Kerngröße zwei vor. Im Quotienten modulo $U_j$
ist $A_j$ durch Zugehörigkeit zur Bildmenge von $W$ beschrieben.
Schneiden sich die Bilder von $U_i$ und $U_k$ dort in Ordnung $a$,
geben entgegengesetzte Schritte im Schnitt die verlangte
Verschiebung. Am Rand 4 darf für fast alle $(j,i)$ **kein** $k$
mit $a\ge3$ existieren. Ordnung zwei bleibt in (20) offen.
Für allgemeines $C$ greift (21) bei wachsenden Schnittgrößen und
Partnerzahlen für fast alle Paare. Das Argument braucht weder einen
Körper noch eine feste Anzahl von Prüfsummen.

## 7. Reichweite und Kontrollen

**[O] Globale Hürde.** Der Einzelwortansatz ist quantitativ geklärt.
Der Anteil der großen Klasse mit vorgegebenem Wort darf nicht über
die Zeugenauswahl gemittelt werden, als gelte dieselbe Klasse für
alle Wörter. Selbst bei maximaler gemeinsamer Auswahl sind am Rand 4
etwa $q/2$ Klassen nötig, um fast die gesamte Masse zu tragen.
Zwar schließt (19) die bisherige Lücke bei kleinen Achsengruppen,
aber der Test erlaubt, dass der zweite Partner auf einer schweren
Fläche von Wort zu Wort wechselt. (16) erlaubt keine unabhängige
Wahl von $k$ an jedem einzelnen Wort. Genau dort wäre die
Konsistenz mehrerer Projektionen am selben Wort zu benutzen.
Aus (16) folgt auch keine Kontrolle der auf wenigen Geraden
konzentrierten Flächenpaare in #909. Außerhalb des Randes fehlt
bereits der kleine Fehlerterm in (12).

**[R]** [projection.py](../../scripts/fernziel/lemma_z_spektrum_astra/projection.py)
verwendet dieselben drei Repo-Arrays wie der
[Ausgangstext](LEMMA_Z_SPEKTRUM_ASTRA.md). Exakte Brüche, keine
Zufallsstichproben. Die Untergrenze verwendet die ursprünglichen
Labels, die Obergrenze summiert die $t$ größten Einzelbeiträge je
Gerade. Bei $q=3$ werden die Konfliktkomponenten mit bis zu zwölf
Wörtern durch vollständige Teilmengenrekursion gelöst.

| $q,N$ | $M_1/D$ | $H_*/D$ | $A$ in (15) | eine additive Färbung, Gewicht geteilt durch $D$ |
|---|---:|---:|---:|---:|
| 3, 33 | $1/2$ exakt | $1/2$ | $4/9$ | $17/30$ |
| 4, 344 | $[3193/12320,157/308]$ | $67/105$ | $56431/147840$ | $79/176$ |
| 5, 4250 | $[11257/54150,167/361]$ | $3151/4332$ | $906403/2707500$ | $20567/54150$ |

Beim 33er ist $M_2=M_3=D$. Die Kästen der letzten beiden Spalten
verwenden je $j$ die ersten zwei übrigen Achsen und den Rest als
zwei Gruppen, mit ungeteilten Alphabeten. Der Distanzkern in §3 wird
für $r=3,4$ bis Abstand drei über alle Permutationen nachgezählt.
In §4 wird die endliche Zählung mit Schwelle
$\max(2,\lceil q/2\rceil)$ kontrolliert. In diesen drei Beispielen
bleiben keine zusätzlichen Dreiecke im ausgewählten Teil. Deshalb
prüft ein eigenes lateinisches Quadrat je $q=3,5,7$ die Vielfachheit
zwei als Positivkontrolle. Für (17) teilen wir die zweite Gruppenachse in
ein Einzelsymbol und seinen Rest und testen $\lambda=3/2$, $L=2$.
Schon beim 344er haben alle fünf Summanden der Fallunterscheidung
positives Gewicht. Die Entropieschranke auf den $q$ Randverteilungen
in (18) wird nach Exponentiation mit ganzen Zahlen geprüft. Diese
Tests messen keine asymptotischen Grenzwerte.

[Gesamtlauf](../../scripts/fernziel/lemma_z_spektrum_astra/run_all.sh) ·
[Referenz](../../scripts/fernziel/lemma_z_spektrum_astra/reference.txt)

~~~sh
bash scripts/fernziel/lemma_z_spektrum_astra/run_all.sh
~~~
