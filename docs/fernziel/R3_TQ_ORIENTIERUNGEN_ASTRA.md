# Orientierungen an einer gemeinsamen Querfläche

R3/R4 · TQ-ORIENTIERUNGEN · Codex (Astra) · Basis `37355a7` ·
`CA(q^q+d; q,q+2,q)` · Handbeweis, keine Suche oder Messung.
C bezeichnet jeweils einen vollständigen Beweisvorschlag zur Gegenlese.

## 1. Ergebnis (C)

Sei das Array geradeneinfach. Setze für festes $c>1$
$h=\lfloor c\sqrt q\rfloor$, $H=\{F:m_F\ge q-h\}$ und
$T=\max(1,\sum_{F\notin H}m_F(m_F-1)/R)$, mit $R=\binom{q+2}2d$.
Dann gilt mit $u=1-1/c^2$

$$
T=o(q)\quad\Longrightarrow\quad
\liminf\frac{d}{q^{q-2}}\ \ge\ K(c)=2(1+u^{-1}+u^{-2}).                 \tag{1}
$$

Insbesondere gilt für jedes feste $0<C<K(c)$ ohne T-Annahme im Fenster
$d\le Cq^{q-2}$ für geeignete $\alpha,\beta>0$ und alle großen $q$

$$
\sum_{\alpha q\le m_F<q-c\sqrt q}(m_F-1)\ge\beta R.
$$

| $c$ | Nr. 229 | Skizze Nr. 240 | (1) |
|---|---:|---:|---:|
| $\sqrt 2$ | 6 | 10 | 14 |
| $2$ | $26/9$ | $62/9$ | $74/9$ |

Der Gewinn gegenüber der Skizze ist $4/(c^2-1)$. Wir zählen wie bei
Lemma O, wie oft dieselbe Last verschiedenen Orientierungen dienen kann.
Dazu wählen wir **nur einen Punkt pro Außenschicht**. Seine beiden
Querflächen müssen sich die Kosten mit anderen Dreierwürfeln teilen.
Auch die dritte Fläche am Punkt ist nach einer Streichung klein. Darum
sperrt eine große Fläche an einem der beiden Enden einer Querfläche
die betreffende Richtung für **beide** möglichen Orientierungen.
Das verteuert die Querlast selbst.

Grundlagen sind [Nr. 215–217, 229, 232–233, 236–238](../THEOREMS.md),
[Fable §§2–4, 6–7](claude/R3_TQ_DUENN_GETEILT_FABLE.md),
[Gemini K1–K5](R3_TQ_GEGENLESE_DUENN_GETEILT_GEMINI.md) und
[Nachträge 64–68](R3_TQ_ABNAHME_2_CLAUDE.md).
(1) betrifft die geradeneinfache Klasse. Lemma Z und die Frage nach
wachsendem $r$ bleiben offen.

## 2. Auswahl für beliebiges $h=o(q)$ (C)

Wir arbeiten zunächst im Fenster mit festem $C>0$, ganzzahligem
$0\le h=o(q)$ und $T=o(q)$. Alle Koordinaten liegen in derselben Karte.
$S$ trifft jede Koordinatenfläche, $m_F=|S\cap F|$, jede Gerade hat
höchstens einen Punkt. Nach Lemma S gilt $R=\sum_F(m_F-1)$.
An einer leeren Position $x$ zählt $t(x)$ die belegten Geraden.
$v(F)$ summiert $2/t(x)$ über leere Positionen mit zwei belegten Geraden
in $F$. Wir benutzen $v(F)\le m_F(m_F-1)$ und K3′.

Fixiere $0<\varepsilon<\min(1,2/C)$. Für die wertvollen Flächen
$\mathcal B_\varepsilon$ mit $m_F>1$ und
$v(F)\ge\varepsilon q(m_F-1)$ gilt nach Lemma R, Schritt 4, und O1

$$
2/C-\varepsilon-o(1)\le R_{\mathcal B_\varepsilon}/R
\le \mu_r(\mathcal B_\varepsilon)/\binom r2.
$$

Hier und durchweg ist $\mu_r$ nur bei positivem Familienüberschuss
definiert. Bei Null entfällt die Division. Wir verschärfen die
Abschätzung des Anteils direkt, ohne eine obere Schranke für $\mu_r$
zu behaupten.

Aus [Nr. 215 §§2–3](R3_TQ_UEBER_KLASSE_A_ASTRA.md) verwenden wir
die Auswahl $V\subseteq H\cap\mathcal B_\varepsilon$ mit
$E_F<A=\sqrt{Tq}$. Im Einzelnen gelten folgende Eigenschaften.

* $w=|V|q/R\ge 2/C-\varepsilon-o(1)$ und $R_V=(w+o(1))R$.
  Außerhalb $H$ ist der Wert höchstens $TR$, unter der Wertschwelle
  höchstens $\varepsilon qR$, und die gestrichenen wertvollen H-Flächen
  sind $o(R/q)$ Stück mit Wert höchstens $q^2$.
* Jede Fläche in $V$ hat $q-o(q)$ freie Außenrichtungen $k$.
  Im Würfel mit freien Richtungen $i,j,k$ durch $F\parallel ij$
  gibt es dann keine H-Fläche parallel zu $ik$ oder $jk$.
  Für jede der $2q$ Geraden $a$ in $F$ zählt $D(a)$ alle H-Flächen
  durch $a$. Es gilt $D(a)\le 1+4/\varepsilon+e_F(a)$ mit
  $\sum_a e_F(a)<A$, auch für leere Geraden.
* Über alle solchen $(F,k)$ gibt es $N_2=o(qR)$ Außenpunkte
  (mit Vielfachheiten), deren Projektion längs $k$ auf zwei belegten
  Geraden von $F$ liegt. Hier genügt die Abschätzung
  $N_2=O_\varepsilon((T+A)R)$ für $M=1$ aus Nr. 215.
  Für die weitere Auswahl setzen wir zusätzlich
  $N_1=o(qR)$ für genau eine belegte Gerade voraus. Bei
  $h=O(\sqrt q)$ folgt dies aus Nr. 215, Fall I vor dem letzten
  Kapazitätsschluss, da $(1+\sqrt A)h=o(q)$.

Diese Schritte liegen vor dem Kapazitätsschluss in Nr. 215.
Die Geradenbesetzung in $H$ ist durch 1 beschränkt.

**Auswahllemma.** Setze $s=4(h+\lceil\sqrt q\rceil+1)$ und
$L=\lfloor\sqrt{q/(h+1)}\rfloor$. Es gibt
$N=(w+o(1))qR$ Tripel $(F,k,y)$ mit $y\in S$ außerhalb von $F$ im
genannten Würfel, höchstens eines pro $(F,k,y_k)$. In jedem benutzten
Würfel ist $F$ die einzige H-Fläche. Durch $y$ haben die beiden
Querflächen $ik,jk$ jeweils $L<m\le s$, die parallele $ij$-Fläche
hat $m\le s$.

*Beweis.* Eine weitere parallele H-Fläche liefert mindestens $q-3h$
Punkte zu $N_2$, da jede ihrer beiden Koordinaten höchstens $h$ fehlende
Werte von $F$ treffen kann. Verwirf die $o(R)$ betroffenen Paare.
Jede der $q-1$ anderen Schichten ist getroffen. Schichten mit mehr als
$s$ Punkten enthalten mindestens $s-2h$ Punkte für $N_2$. Verwirf
sie und wähle in jeder übrigen einen Punkt. Bis hier gingen $o(qR)$
Wahlen verloren. Streiche die gewählten Punkte aus $N_2$.

Streiche auch die Wahlen aus $N_1$. Jede verbliebene Projektion $x$
liegt im Rechteck der beidseitig fehlenden Werte. Pro Querorientierung
kommen daher höchstens $h$ Querflächen in Frage, jede mit höchstens
$h$ Rechteckpunkten wegen Geradeneinfachheit. Eine Querfläche mit
$m>s$ enthält mehr Außenpunkte außerhalb des Rechtecks als darin
(die Schnittgerade ist leer). Über beide Orientierungen kosten diese
Streichungen höchstens $2(N_1+N_2)$. Querflächen mit $m\le L$ kosten
höchstens $2hL=o(q)$ Wahlen je Paar. Dies beweist das Lemma. ∎

## 3. Zwei Kosten auf disjunkten Größenbereichen (C)

Für $y\in S$ und Richtung $k$ sei $r_k(y)$ die Zahl der Richtungen
$i\ne k$, für die durch $y$ die $ik$-Fläche mehr als $s$ Punkte hat.
Schreibe $Q=q+1$, $z=r_k(y)/Q$ im gewählten Tripel und $a=\mathbb E z$
für das gleichverteilte Tripelmittel. Alle folgenden Abschätzungen
gelten auch nach Streichung weiterer $o(qR)$ Tripel.

**Kleine Querflächen.** Fixiere $y$ und eine Querfläche $G$ durch $y$
mit Richtungen $i,k$. Schreibe $b=\max(r_i(y),r_k(y))$.
Für jede dritte Richtung $j$ gibt es höchstens ein Tripel mit diesem
$y$, das $G$ in diesem Würfel als Querfläche benutzt. Denn der Würfel
bestimmt seine einzige H-Fläche und damit die Außenrichtung. Die
H-Fläche kann parallel zu $ij$ oder $kj$ sein. In **beiden** Fällen
müssen die beiden anderen Flächen durch $y$ klein sein, einschließlich
der zur H-Fläche parallelen Schicht. Unter den $q$ Möglichkeiten für
$j$ fallen daher mindestens $b$ aus. Hier wird die gemeinsame Lage
von $y$ in allen Würfeln gebraucht.

Belaste jede der beiden Querflächen am Punkt mit $1/(1-z)$.
Da $r_k(y)$ für die tatsächliche Außenrichtung höchstens $b$ ist
(bei Vertauschung entsprechend $r_i(y)$), beträgt die Last pro
$(G,y)$ höchstens $(q-b)Q/(Q-b)\le Q$. Jensen liefert

$$
\frac{2N}{1-a}\le 2\sum_{\rm Tripel}\frac1{1-z}
\le Q\sum_{L<m_G\le s}m_G
\le Q(1+1/L)R_{L<m\le s}.                                      \tag{2}
$$

Insbesondere bleibt $1-a$ von null getrennt. Das ungewichtete Zählen
ergäbe nur $2N$ auf der linken Seite. Der Faktor $1/(1-a)$ ist der
zusätzliche Gewinn gegenüber der Trennung in Nr. 240.

**Große Flächen.** Wie in [Nr. 229 §3](R3_TQ_LINEARE_TEILPERM_ASTRA.md)
sei $g$ eine belegte $k$-Gerade mit eindeutigem Punkt $y$,
$r(g)=r_k(y)$. Pro $g$ gibt es höchstens $\binom{Q-r(g)}2$ Tripel,
denn beide Querrichtungen müssen klein sein und das Paar bestimmt den
Würfel. Für festes $0<\lambda<1$ ersetze $z<\lambda$ durch null,
Ergebnis $z'$. Mit der wachsenden konvexen Funktion
$f(t)=t/(1-t)^2$ auf $[0,1)$ folgt

$$
N f((a-\lambda)_+)\le\sum_{\rm Tripel}f(z')
\le \frac Q2\sum_{g:r(g)\ge\lambda Q}r(g)
\le Q\big(R_{m>s}-R_V+o(R)\big).                              \tag{3}
$$

Tatsächlich liefert jede Fläche außerhalb $V$ mit $m>s$ höchstens
$2m\le 2(1+1/s)(m-1)$ Inzidenzen. Insgesamt ist $\sum_g r(g)=O(R)$,
also gibt es $O(R/(\lambda Q))$ berücksichtigte Geraden. Jede mit
V-Beitrag trägt höchstens $1+4/\varepsilon+A=o(q)$ davon nach der
D-Schranke. Das ist der Abzug aus
[Opus K6](R3_TQ_GEGENLESE_ASTRA_LINIE_OPUS.md). Alle V-Flächen
haben $m>s$ für große $q$.

**Zusammenführung.** Addiere die unteren Schranken für die beiden
disjunkten Überschüsse. Auf jeder Teilfolge mit $a\to a_*$ folgt
nach $\lambda\downarrow0$

$$
1\ge (\limsup w)\left(1+\frac{2}{1-a_*}
                  +\frac{a_*}{(1-a_*)^2}\right)
=(\limsup w)\left(1+\frac1{1-a_*}+\frac1{(1-a_*)^2}\right).      \tag{4}
$$

Die Limes superior beziehen sich auf dieselbe Teilfolge. Für eine
untere Schranke $a_*\ge\theta$ gleichmäßig für alle kleinen festen
$\varepsilon$ ergibt sich mit $\varepsilon\downarrow0$ die notwendige
Fensterkonstante $2(1+(1-\theta)^{-1}+(1-\theta)^{-2})$.
Für $\theta=0$ steht hier die 6 aus D1. D1 selbst benötigt keine
Zusatzannahme an $N_1$.

## 4. Von der Rechteckgröße zur Konstanten (C)

Sei jetzt $h=\lfloor c\sqrt q\rfloor$. Wir prüfen den Übergang aus
[Nr. 229](R3_TQ_LINEARE_TEILPERM_ASTRA.md) für die ausgedünnte Auswahl.
Streiche Tripel, bei denen eine der zwei Geraden durch die Projektion
$x$ in $F$ mehr als $Z=\sqrt{h+A}$ H-Flächen trägt. Über alle leeren
Geraden in $F$ summiert sich $D$ zu $O_\varepsilon(h+A)$. Daher
entfallen pro $(F,k)$ höchstens $O_\varepsilon(Zh)=o(q)$ Punkte.

Für festes $(g,x)$ ist die Anzahl der Tripel höchstens $QZ/2$.
Die Paare $ij$ bilden einen einfachen Graphen, und alle an $i$
anliegenden Flächen enthalten dieselbe $i$-Gerade durch $x$.
Andererseits gilt über alle belegten $g$ und leeren $x\in g$

$$
\sum_{g,x}(t(x)-1-r(g))_+\le 2\sum_{m\le s}m(m-1)\le 2sR.
$$

Jede weitere belegte Richtung, die $r(g)$ nicht erfasst, bildet mit
$g$ ein geordnetes Paar in einer kleinen Teilpermutation. Multipliziert
mit $QZ/2$ ist die rechte Seite $o(q^2R)$, weil $Zs=o(q)$.
Also $\mathbb E t(x)\le 1+Qa+o(q)$.

Pro $(F,x)$ sind höchstens $t(x)$ Außenrichtungen möglich, je eine
Wahl pro Richtung wegen Geradeneinfachheit. Das harmonische Mittel gibt

$$
\sum_{\rm Tripel}1/t(x)\le |V|h^2,\qquad
\mathbb E t(x)\ge N/(|V|h^2)\ge (1/c^2-o(1))q.
$$

Damit $a_*\ge 1/c^2$. (4) beweist $C\ge K(c)$ auf jeder Fensterfolge
mit $T=o(q)$. Eine Teilfolge unterhalb von $K(c)$ mit festem Abstand
würde ein solches Fenster liefern, was (1) beweist.

Wäre die Überschussfolgerung in §1 falsch, wähle für
$\alpha=\beta=1/j$ Gegenbeispiele mit streng wachsendem $q_j$.
Außerhalb von $H$ gilt wegen der Rundung genau $m<q-c\sqrt q$.
Die kleinen Größen tragen höchstens $q_jR/j$ zum Zähler von $T$ bei,
die übrigen außerhalb von $H$ höchstens ebenso viel. Damit
$T\le 1+2q_j/j=o(q_j)$, Widerspruch. ∎

## 5. Wie viel windschiefe Teilung nötig ist (C)

Hier genügt wieder $h=o(q)$ mit den Voraussetzungen von §2 einschließlich
$N_1=o(qR)$. Die folgende Zählung präzisiert Typ I aus
[Fable §4](claude/R3_TQ_DUENN_GETEILT_FABLE.md). Sie erzwingt sogar
diesen Typ allein, unabhängig davon, wie oft komplementäre Flächen
auftreten.

Für jede kleine Querfläche $G$ mit $L<m_G\le s$ und jedes $y\in S\cap G$
trenne die Benutzungen nach der **gemeinsamen Richtung** $i$ von $G$
und der Ausgangsfläche. Schreibe $n(G,y,i)$ für ihre Zahl. Bei
$G\parallel ik$ hat eine solche Benutzung die Form $(F,k,y)$ mit
$F\parallel ij$. Die $j$ sind verschieden nach §3. Also

$$
\sum n=2N,\qquad
\#\{(G,y,i)\}\le 2(1+1/L)(R-R_V).
$$

Zähle geordnete Paare verschiedener Benutzungen derselben Gruppe.
Sie bestimmen einen Viererwürfel mit Richtungen $i,k,j,l$ und zwei
Ausgangsflächen parallel zu $ij,il$. Cauchy liefert

$$
\sum n(n-1)\ge \left(\frac{2w^2}{1-w}-o(1)\right)q^2R,
$$

wobei $1-w$ nach (2) von null getrennt ist. Stimmen die festen
$k$-Werte der beiden Ausgangsflächen überein, liegen sie gemeinsam
im Dreierwürfel durch $F$ in Richtung $l$. Diese Richtung ist dann
nicht frei für $F$. Je erster Benutzung betrifft das nur $o(q)$
Partner, weil $l$ den Partner bestimmt. Somit gilt für die Zahl
$P$ der geordneten Paare mit **verschiedenen** festen $k$-Werten

$$
P\ge \left(\frac{2w^2}{1-w}-o(1)\right)q^2R.                  \tag{5}
$$

Die Flächen sind disjunkt und haben verschiedene Orientierungen.
Gezählt wird mit dem Zeugen $(G,y,i)$, nicht bloß nach Viererwürfeln.

**Folge für einzelne Würfel.** Ziehe ein Tripel, eine seiner beiden
Querflächen und eine der $q-1$ weiteren Richtungen $l$ gleichverteilt.
Die Wahrscheinlichkeit eines windschiefen Partners desselben Typs ist
$P/(2N(q-1))\ge w/(1-w)-o(1)$. Fixiere dazu erst $(F,k)$, die
gemeinsame Richtung $i$ und $l$, gewichtet mit der Anzahl der
gewählten Punkte. In einem festen positiven Anteil dieser Gruppen
gibt es $\Omega(q)$ erfolgreiche Punkte. Tatsächlich haben bis auf
$o(R)$ Paare $(F,k)$ mindestens $q/2$ Wahlen, weil von den ursprünglich
$|V|q(q-1)$ Möglichkeiten nur $o(qR)$ fehlen. Die bedingte Erfolgsquote
ist höchstens 1 und im Mittel von null getrennt.

Jede Partnerfläche parallel zu $il$ legt den $j$-Wert fest, damit auch
$G$ im ersten Dreierwürfel. Sie erklärt höchstens $s$ Punkte.
In den genannten Gruppen gibt es also $\Omega(q/s)$ verschiedene
parallele Partner und nach Lemma S einen Überschuss
$e_4(W)=\Omega(q^2/s)$. Wegen der ursprünglichen Wahl aus höchstens
$q-1$ Schichten pro Paar gilt der positive Anteil auch bei
gleichverteilter Wahl von $F\in V$, $k$, $i\in\mathrm{dir}(F)$ und $l$
außerhalb des Dreierwürfels.

## 6. Grenze des Beweises (Skizze)

Bei $h/\sqrt q\to\infty$ sinkt der aus der Rechteckgröße gewonnene
Unterwert für $\mathbb E t/q$ auf null. Auch $Zs=o(q)$ folgt dann
nicht mehr aus der Wahl in §4. Selbst mit $N_1=o(qR)$ und perfekter
Kontrolle des Typfehlers lässt (4) deshalb $a\to0$ zu. Für diesen
Fall benennt (5) eine konkrete hinreichende Zusatzschranke.
Es genügt, für die tatsächlich gewählten Punkte $P=o(q^2R)$ zu zeigen.
Sogar eine Schranke unter der rechten Seite von (5) mit festem Abstand
reicht für das jeweilige Fenster. Die relevanten Partner wechseln
nur **eine** Flächenrichtung und müssen an derselben kleinen Querfläche
denselben Punkt benutzen. Die bloße Anzahl besetzter Orientierungen
im Viererwürfel unterscheidet diese Situation nicht.

Nr. 232 begrenzt die Zahl paralleler wertvoller Flächen im typischen
Block auf $O_\varepsilon(q)$. Schon der Größenvergleich mit
$\Omega(q/s)$ liefert keinen Widerspruch. Das Modell Nr. 233 und die
dünne Variante Nr. 239 bedienen nur ausgewählte Außenrichtungen je
Karte. (5) verlangt die Zählung an identischen Punkten in einer Karte.
Ein Ausschluss dieser Konfiguration würde den Bereich von §2 erledigen.
Für lineare Lücken fehlt bereits die Auswahl aus §2.

## 7. Offene Punkte

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| (1) und Überschussfolgerung | C | Gegenlese der Schichtauswahl und der Sperre beider Orientierungen in (2) |
| Notwendige windschiefe Paare (5) und Häufung im Viererwürfel | C | Gegenlese der Zählung mit Zeugen und der Gewichtung |
| Ausschluss des Fensters bei größeren sublinearen Lücken | Skizze | Kontrolle von $N_1$ und obere Schranke für $P$ unter (5) oder stärkerer Unterwert für $a$ in (4) |
| Lemma Z bei linearen Lücken, Nr. 234/240 | Skizze | Ersatz für die freie Auswahl bei $T$ von Ordnung $q$, dann Kontrolle der gemeinsamen Orientierungen für wachsendes $r$ oder Gegenmodell in einer Karte |

---

**Hinweis der Abnahme (Nachtrag 70):** Gegengelesen von Claude Opus in
[`R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md`](R3_TQ_GEGENLESE_ORIENTIERUNGEN_OPUS.md):
Nr. 241 und Nr. 242 tragen, Textkorrekturen K1–K13 dort. Wichtig sind K10 (Nr. 242 gilt
nur mit `N₁ = o(qR)`) und K13 (Nr. 243 betrifft Fensterfolgen mit `T = o(q)`; die
Schranke mit festem Abstand ist mit `w₀ = 2/C` zu formulieren). Im Verlustschritt (d) des
Auswahllemmas genügt `2N₁` statt `2(N₁+N₂)` (K2).
