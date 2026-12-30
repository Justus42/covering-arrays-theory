# Lemma Z · Die Würfelkonstante in Dimension vier

## Ergebnis zuerst

**[H] Satz 4.** Für alle ganzen $q\ge2$ gilt die untere Schranke, für $q\ge200$ sogar Gleichheit.

$$
 \boxed{\displaystyle \kappa_4(q)\ \ge\ 4+\frac1{q(q-1)}.}
$$

Damit ist **(c)** erreicht. Der Grenzwert ist **4**. Stufe vier von
[Satz H und Korollar H1](LEMMA_Z_ANKERKOPPLUNG_OPUS.md#3-satz-h-würfelhierarchie-h-r)
liefert asymptotisch nur den Faktor $12/4=3$ vor $Q$. Sie kann weder
Satz O noch den Faktor 4 aus [Nr. 315](R3_TQ_ECKE_ASTRA.md) verbessern.

**[R]** Bei $q=3$ ergibt vollständige Enumeration $25/6$. Bei $q=4,5$
liefert die Konstruktion $49/12$ und $81/20$, jeweils ohne Optimalitätsaussage.

**[H] Wachstum.** Für $K_r=\limsup_{q\to\infty}\kappa_r(q)$ zeigen §§5–6

$$
 2r-\lceil2\sqrt r\rceil\ \le\ K_r\ \le\
 (1/3-1/30000000)\,r(r-1)\qquad(r\ge5).
$$

Die kleine strikte Verbesserung rechts kommt von Stufe fünf.
**[O]** Ob $K_r=o(r^2)$ gilt, bleibt offen. Der Vierersatz widerlegt
die Vermutung $K_r=r-1$ und entscheidet weder Lemma Z noch das
[D(T)-Ziel Nr. 448](LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md).

Astra · 30.12.2026 · Basis main 680889d · [H] Handbeweis C, ohne
Fremdgegenlese · [R] endliche Rechnung · [Ü] übernommener Eingang · [O] offen.

## 1. Vom Suchtreffer zur Konstruktion [H, Ü]

[Ü] Wir verwenden die Definition von [Opus §3](LEMMA_Z_ANKERKOPPLUNG_OPUS.md).
$W\subseteq[q]^r$ hat Mindestabstand mindestens zwei und trifft jede
Fläche mit zwei freien Koordinaten. Schreibe
$\varepsilon=|W|-q^{r-2}$, $h(y)=|W\cap B_1(y)|$ und
$D=\sum_y(h(y)-1)_+$. Maximiert wird $D/(q\varepsilon)$ bei $\varepsilon>0$.
In jeder festen Orientierung summieren sich die Überschüsse der
$s$-Schnitte ($s$ freie Achsen) zu $\varepsilon$, durch Zerlegung von $W$.

Das Beispiel mit Quotient 4 aus der Suche bei $q=4$ ist bis auf
Umbenennung das Matching-Paar aus [Nr. 171](R3_TQ_KUGEL_OPUS.md#2-satz-m-das-matching-paar)
und [Nr. 314, Typ P](R3_TQ_METHODENGRENZE_ASTRA.md#2-vier-typen-ganzer-schnitte).
Man nimmt $(a,a,b,b)$ und $(a,b,b,a)$ für alle $a,b$.
Den kleinen Zusatzterm verrät der bessere Treffer bei $q=3$.

**Konstruktion.** Setze $A=[q]\setminus\{0\}$. Nimm

* $(a,a,b,b)$ und $(a,b,b,a)$ für $a,b\in A$, $a\ne b$,
* alle vier Positionen der Null in $(0,a,a,a)$ für $a\in A$,
* $(0,0,0,0)$.

Das sind $2(q-1)(q-2)+4(q-1)+1=q^2+(q-1)^2$ Wörter.
Bei Fixierung einer Null bleibt die Diagonale $(t,t,t)$.
Bei Fixierung eines $a\ne0$ bleiben auf den beiden zyklischen Nachbarachsen
und der gegenüberliegenden Achse, in dieser Reihenfolge,

$$
 (a,t,\pi_a(t)),\quad(t,a,\pi_a(t))\qquad (t\in[q]),
$$

wobei $\pi_a$ die Transposition von $0,a$ ist. Jedes Symbol tritt auf
jeder Achse auf und je zwei Koordinaten bestimmen das Wort.
Das prüft Blockierung und Geradeneinfachheit im Viererwürfel.

## 2. Die Rechnung mit Dreierschnitten [H, Ü]

In einem Dreierschnitt $C$ schreiben wir $N=q+k$ für die Wortzahl.
Eine **Linie** ist hier wie in [W3](LEMMA_Z_ANKERKOPPLUNG_OPUS.md#4-satz-w3-die-stufe-r--3-h-r)
die Wortmenge bei Fixierung **einer** der drei Koordinaten.
Ihre Länge $m$ liegt in $[1,q]$, je Klasse gilt $\sum(m-1)=k$.
Verschiedene Linien schneiden sich in höchstens einem Wort.
Seien $P_C=\sum m(m-1)$ und $T_C$ die Anzahl der Punkte mit drei
Treffern im Schnitt. [Ü] Wie in W3 zählt $P_C$ die Trefferpaare.
Denn zwei Wörter in einer Linie liefern genau zwei Kreuzungen.

Im Viererwürfel sei $H_4$ die Zahl der Punkte mit vier Treffern. Es gilt

$$
 2D=\sum_C(P_C-2T_C)+2H_4. \tag{1}
$$

Jedes Trefferpaar kommt in zwei Dreierschnitten vor, jedes Tripel
in einem. Dabei zählen nur Außenpunkte, an denen jeder Treffer
eine eigene Richtung hat. Für $h\le4$ gilt
$(h-1)_+=\binom h2-\binom h3+[h=4]$.

Ein **Kreuz** ist die Vereinigung zweier voller Linien verschiedener Klassen.
Sie schneiden sich in einem Wort, weil jede volle Linie alle Symbole
auf beiden anderen Achsen benutzt. Hier sind $k=q-1$,
$P_C=(2q+2)k$ und $T_C=q-1$. In der dritten Klasse kommen einmal
Länge eins und sonst Längen zwei vor. Die Dreifachtreffer liegen genau
bei den beiden festen Symbolen der vollen Linien und einem beliebigen
dritten Symbol außer dem des Schnittwortes. Tatsächlich braucht ein
Dreifachtreffer auf jeder der drei durch ihn bestimmten Linien
mindestens zwei Wörter. Umgekehrt liefern die beiden vollen Linien
dort alle drei Nachbarn. Also ist $P_C-2T_C=2qk$.

In §1 sind alle Schnitte Kreuze oder Diagonalen. Vier Treffer
erfordern in allen vier Schnitten drei Treffer. Also sind alle vier
Symbole ungleich null und jedes stimmt mit beiden zyklischen Nachbarn
überein. Umgekehrt hat $(a,a,a,a)$ für jedes $a\in A$ vier Treffer.
Somit $H_4=q-1$ und nach (1)

$$
 D=4q\varepsilon+q-1,\qquad \varepsilon=(q-1)^2.
$$

Das beweist die untere Schranke. Der Zusatzterm kommt in (1)
genau von den $q-1$ Vierfachtreffern.

## 3. Wann die Paarzahl groß sein kann [H]

Unterdrücke den Index $C$. Drei Hilfsschranken sind

$$
 \begin{aligned}
 P&\le k(q+k+3),\\
 P&\le(q-1)(q+k)+3k^2/(q-1),\\
 P&\le q(q-1)+kM+2k+3k^2/M\quad(M>0).
 \end{aligned} \tag{2}
$$

Hier ist $M$ der zweitgrößte Wert von $m-1$ unter **allen** Linien,
mit Vielfachheiten. Für die erste Schranke nimm wie in W3 die drei
Klassenmaxima der Längen. Ihre Summe ist höchstens $N+3$.

Für die zweite schreibe $P$ als Summe der drei Werte $a_i=m_i-1$
an jedem Wort. Für $0\le a_i\le L$ gilt

$$
 \sum_i a_i\le L+\sum_{i<j}a_i a_j/L\qquad (L>0)
$$

durch Ausmultiplizieren von $\prod_i(1-a_i/L)\ge0$.
Jede der drei Produktsummen über alle Wörter ist höchstens $k^2$,
da je zwei Linien verschiedener Klassen höchstens einmal zusammentreffen.
Setze $L=q-1$. Für die dritte Schranke entferne die längste Linie
der Länge $m_*$. Auf ihren Wörtern summieren sich die beiden anderen
Beiträge auf höchstens $2k$. Auf den übrigen Wörtern gilt die Rechnung
mit $L=M$ und den ursprünglichen Längen. Verwende noch
$m_*(q-1)+(N-m_*)M\le q(q-1)+kM$.

**Lemma.** Sei $q\ge200$, $k\le4q$ und $P>2qk$. Dann ist $C$ ein
Kreuz oder besteht aus zwei Linien verschiedener Klassen mit gemeinsamem
Wort und **einem** Zusatzwort außerhalb ihrer Vereinigung. Im zweiten
Fall haben die Linien Länge mindestens $q-1$ und $P-2qk\le12$.

*Beweis.* Nach (2) gilt $k\ge q-2$ und $k<q+3k^2/[q(q-1)]$.
Einsetzen von $4q$ gibt $k<q+49$, erneutes Einsetzen $k<q+5$.
Wegen $P\le q(q-1)+3kM$ ist $M\ge q/4$. Die letzte Zeile von (2) gibt

$$
 q-M<q(q-1-k)/k+2+3k/M\le q/(q-2)+2+3k/M.
$$

Mit $M\ge q/4$ folgt $q-M<16$, damit im zweiten Durchgang $q-M<7$.
Die beiden längsten Linien haben also Längen $q-u,q-v$ mit
$0\le u,v\le5$. Sie liegen in verschiedenen Klassen, da sonst ihre
Überschüsse zusammen größer als $k$ wären.

Sei $\delta$ die Größe ihres Schnitts und $s$ die Zahl der übrigen Wörter.
Dann $k=q-u-v-\delta+s$, also $s\le15$ und
$u,v\le s+1-\delta$. Für Letzteres beachte, dass in der Klasse der
zweiten Linie die erste $q-u$ Symbole deckt und die zweite nur bei
$\delta=0$ ein weiteres. Außerhalb der beiden Hauptlinien zählen wir
für $P$ noch höchstens $2q$ geordnete Paare zwischen den Linien
(gleiches drittes Symbol), $8s$ zwischen Zusatzwörtern und Linien
(je höchstens zwei Partner pro Linie) und $s(s-1)$ unter Zusatzwörtern.
Folglich

$$
 P-2qk\le 2q(\delta-s)+u(u+1)+v(v+1)+s^2+7s. \tag{3}
$$

Bei $s\ge2$ ist das höchstens $-400(s-1)+3s^2+13s+4<0$ für
$2\le s\le15$. Auch $s=1,\delta=0$ scheidet aus.
Bei $s=\delta=0$ müssen $u=v=1$ sein, da eine volle Linie die
andere träfe. In der dritten Klasse decken beide Linien zusammen
alle $q$ Symbole, haben also $q-2$ gemeinsame.
Somit $P=2(q-1)(q-2)+2(q-2)=2qk$.
Bei $s=0,\delta=1$ folgt das Kreuz, bei $s=\delta=1$ liefert (3)
die Behauptung. ∎

## 4. Obere Schranke im Viererwürfel [H]

Sei $q\ge200$. Ein Knoten ist ein Achsen-Symbol-Paar und bezeichnet
den zugehörigen Dreierschnitt. Ein Punkt wählt vier Knoten. Zwei davon
verbinden wir, falls die durch beide festgelegte Fläche voll ist.
Ein Kreuzknoten hat genau zwei Nachbarn, auf verschiedenen Achsen.
Bei einem Vierfachtreffer müssen beide unter den vier gewählten Knoten
sein, nach der Beschreibung der Dreifachtreffer in §2.

Sind alle vier Knoten Kreuze, bilden sie also einen Viererzyklus.
Jeder beteiligte Knoten bestimmt durch seine beiden Nachbarn und deren
Nachbarn den ganzen Zyklus, damit auch den Punkt. Diese Punkte sind
höchstens ein Viertel der Anzahl der Kreuze, also höchstens
$\varepsilon/(q-1)$, weil $\sum_C k_C=4\varepsilon$.

Die übrigen Vierfachtreffer verteilen ihre zwei Einheiten aus (1)
zu gleichen Teilen auf die beteiligten Nichtkreuze. Schreibe $B_C$
für die erhaltene Summe. Wir zeigen für jedes Nichtkreuz

$$
 P_C-2T_C+B_C\le 2qk_C. \tag{4}
$$

**Kleine und mittlere Schnitte.** Immer ist $B_C\le2T_C$.
Bei $k\le4q$ bleibt also nach §3 nur der Fall $s=\delta=1$.
Die beiden langen Linien liefern mindestens $q-u-v-1\ge q-3$
Dreifachtreffer mit beiden festen Symbolen. Nimm dazu jedes gemeinsame
dritte Symbol außer dem des Schnittwortes. Diese Punkte sind außen,
da beide festen Symbole zusammen nur im Schnittwort auftreten können.

Höchstens einer davon kann zwei Einheiten erhalten. Dafür müssen die
anderen drei Knoten Kreuze sein. Die zwei festen Nachbarknoten
sind dann mit $C$ verbunden, weil ihre gemeinsamen Flächen mit $C$
Länge mindestens $q-1$ haben und in einem Kreuz nur $1,2,q$ vorkommen.
Der vierte Knoten ist nicht mit $C$ verbunden, denn jede weitere Linie
hat Länge höchstens drei. Als Kreuz muss er also mit beiden festen
Nachbarknoten verbunden sein und ist dadurch eindeutig. Jeder der
übrigen Punkte erhält höchstens eine Einheit. Somit
$2T-B_C\ge q-4>12$, wie benötigt.

**Große Schnitte.** Sei $k\ge4q$. Bei vier Nichtkreuzen beträgt
der Anteil nur $1/2$. Bei Beteiligung eines Kreuzes hat eine Linie
im betrachteten Schnitt Länge zwei oder $q$, weil sie zugleich
eine Linie des Kreuzes ist und am Dreifachtreffer mindestens zwei
Wörter enthält. Auf einer Linie der Länge zwei gibt es höchstens zwei
Dreifachtreffer (die zwei Kreuzungen). Auf einer vollen Linie mit
Kreuz als Gegenknoten kommen höchstens $q-1$ solche Vierfachtreffer
in Frage, schon wegen der Zahl der Dreifachtreffer im Kreuz.
Derartige Punkte gibt es zusammen höchstens $2\sum(m-1)=6k$.
Also $B_C\le T/2+9k$.

[Ü] Aus W3(c) gilt $P-3T/2\le3(q-1)N/2$. Direkt zählt
$2P-3T$ die Trefferinzidenzen an Punkten mit mindestens zwei Treffern,
höchstens $3(q-1)N$. Somit

$$
 P-2T+B_C\le \tfrac32(q-1)(q+k)+9k\le 2qk
$$

für $k\ge4q,\ q\ge200$. Damit ist (4) bewiesen.

Zusammen mit den Kreuzen und den reinen Viererzyklen ergibt (1)
$2D\le8q\varepsilon+2\varepsilon/(q-1)$. Das beweist Satz 4. ∎

## 5. Ein strikter Verlust in Dimension fünf [H]

Wir zeigen $K_5\le(20-10^{-6})/3$. Die Idee ist, dass nahe am Wert
$20/3$ fast der ganze Überschuss in Dreierschnitten mit zwei fast
vollen Linien liegen müsste. Deren dritte Klasse verteilt den
Überschuss über fast alle Symbole. Zweimaliges Anwenden zwingt
$|W|$ so nahe an $2q^3$, dass zu wenige Wörter für alle schweren
Flächen übrig sind.

**Dreierschnitte.** Für einen Fünferwürfel schreibe $E=|W|-q^3>0$.
Summiert wird über alle Dreierschnitte, also $\sum k=10E$.
Ein Punkt mit $h$ Treffern trägt $3\binom h2$ zur Summe der $P$
und $\binom h3$ zur Summe der $T$ bei. Für $0\le h\le5$ folgt

$$
 3D\le\sum_C (P_C-\tfrac32T_C). \tag{5}
$$

Nenne einen Dreierschnitt regulär, wenn
$0{,}99q\le k\le1{,}01q$ und zwei Linien verschiedener Klassen Länge
mindestens $0{,}98q$ haben. Für alle hinreichend großen $q$ gilt

$$
 P-\tfrac32T\le
 \begin{cases}
 (2+o(1))qk &\text{immer},\\
 1{,}999qk &\text{außerhalb der regulären Schnitte}.
 \end{cases} \tag{6}
$$

Für $k=0$ ist das klar, für $k\ge4q$ folgt sogar der Faktor $15/8$
wie in §4. Bei $0<k\le4q$ und $P>1{,}999qk$ geben die ersten beiden
Zeilen von (2)
$0{,}999-o(1)\le k/q\le1/0{,}999+o(1)$ und $P/(qk)\le2+o(1)$.
Für Letzteres nimmt man das Minimum von $1+k/q$ und $1+q/k$,
jeweils bis auf $o(1)$. Aus $P\le q(q-1)+3kM$ folgt wieder
$M\ge q/4$. Die letzte Zeile von (2) liefert
$M/q\ge1{,}999-1/0{,}999-o(1)>0{,}98$. Die beiden Linien
können nicht derselben Klasse angehören. Alle Fehler sind uniform.

Ist der Anteil nichtregulärer Schnitte an $\sum k$ mindestens
$10^{-4}$, liefern (5) und (6) schon
$3D\le(20-10^{-6}+o(1))qE$.

**Vom Dreier- zum Viererschnitt.** Betrachte nun einen Viererschnitt
mit Überschuss $e>0$. Nenne ihn gut, falls seine nichtregulären
Dreierschnitte zusammen höchstens $0{,}04e$ Überschuss tragen.
In jeder der vier Richtungen tragen die regulären Schnitte also
mindestens $0{,}96e$. Insbesondere $e\le1{,}01q^2/0{,}96$.

Fixiere eine Achse $i$. Es gibt mindestens $0{,}96e/(1{,}01q)$
reguläre Symbole auf ihr. In jedem zugehörigen Schnitt verwende
die beiden langen Linien. In der dritten Klasse kommen mindestens
$0{,}96q-1$ Symbole mit Länge mindestens zwei vor, durch Schnitt
der beiden Symbolmengen und Abzug eines möglichen gemeinsamen Wortes.
Für mindestens $0{,}31e/q$ der regulären $i$-Symbole ist diese dritte
Achse dieselbe Achse $j$. Gibt es $g$ reguläre $j$-Symbole, so folgt

$$
 (0{,}31e/q)(0{,}96q-1-g)\le0{,}04e.
$$

Denn jede gezählte Kombination mit nichtregulärem $j$-Symbol kostet
eine eigene Überschusseinheit in dessen Schnitt, durch Fixierung
von $i$. Daher $g\ge0{,}82q$ für große $q$ und $e\ge0{,}99qg$.
Für jeden guten Viererschnitt gilt also

$$
 0{,}8q^2\le e\le 1{,}01q^2/0{,}96. \tag{7}
$$

**Vom Vierer- zum Fünferschnitt.** Im verbleibenden Fall tragen
nichtreguläre Dreierschnitte insgesamt weniger als $0{,}001E$.
Jeder liegt in genau zwei Viererschnitten. Deshalb summieren sich
die Überschüsse aller Viererschnitte mit $e>0$, die nicht gut sind,
auf höchstens $0{,}002E/0{,}04=0{,}05E$. Schnitte mit $e=0$ zählen
wir ebenfalls als nicht gut.

Auf einer Achse $i$ gibt es nach (7) mindestens
$0{,}95\cdot0{,}96E/(1{,}01q^2)\ge0{,}90E/q^2$ gute Symbole.
Für jedes davon liefern auf einer anderen festen Achse $j$ mindestens
$0{,}96\cdot0{,}8q/1{,}01\ge0{,}76q$ Symbole reguläre Dreierschnitte.
Sind $G$ Symbole auf $j$ gut, so gilt analog

$$
 (0{,}90E/q^2)(0{,}76q-G)\,0{,}99q\le0{,}05E.
$$

Also $G\ge0{,}70q$ und $E\ge0{,}56q^3$.

**Zählung an den Wörtern.** Eine Fläche sei schwer bei $m\ge q/100$.
Leichtere Flächen tragen zur globalen Paarzahl $\sum_F m_F(m_F-1)$
höchstens $0{,}1qE$ bei. Eine schwere Inzidenz $(x,F)$ mit $x\in W\cap F$
zählt höchstens $q$ dazu. Wir schätzen ihre Anzahl.

* Streiche jede solche Inzidenz, deren Fläche in einem nichtregulären
  Dreierschnitt liegt. Das kostet höchstens $6\sum_{\rm nichtreg.}k
  \le0{,}006E$, da $m\le2(m-1)$ für schwere Linien.
* Haben zwei verbleibende Flächen durch ein Wort eine freie Achse
  gemeinsam, so liegen sie in einem regulären Dreierschnitt.
  Dort gibt es pro Klasse höchstens $1{,}01q/(q/100-1)=O(1)$
  schwere Linien. Je zwei schneiden sich höchstens einmal. Also gibt es
  insgesamt $O(E/q)$ solche Konfliktpaare, denn jeder reguläre Schnitt
  kostet mindestens $0{,}99q$ von $10E$.
* Streiche je Paar eine Inzidenz. Pro Wort bleiben höchstens zwei,
  weil die freien Achsenpaare nun disjunkt sind.

Wegen $D\le\sum_F m_F(m_F-1)$ folgt

$$
 \frac{D}{qE}\le0{,}106+2(1+1/0{,}56)+o(1)<6
$$

für große $q$. Das beweist die behauptete Schranke für $K_5$.
[Ü] Mit Korollar H2(a) folgt die obere Schranke für alle $r\ge5$.
Der Beweis benötigt keine Gleichheitsklassifikation aus §4. ∎

## 6. Rechteckige Anordnung der Spalten [H, Ü]

[Ü] Aus [Opus, Satz M′](R3_TQ_KUGEL_OPUS.md#23-satz-m-beliebige-zerlegungen)
übernehmen wir das Modell mit zwei Gleichungen auf der Paritätshülle.
Für $D$ kommt es auf die Anzahl **aller** nichtleeren Fasern an.
Sei $q$ eine Primzahlpotenz. Wähle $r$ verschiedene Punkte
$(u_i,v_i)$ in einem $a\times b$-Gitter über $\mathbb F_q$,
die alle Zeilen und Spalten nutzen und nicht kollinear sind. Setze

$$
 W=\{x:\ \textstyle\sum_i x_i=0,\quad
          u\cdot x=0\ \text{oder}\ v\cdot x=0\}.
$$

Die erste Gleichung garantiert Mindestabstand zwei. Für jedes
freie Paar unterscheiden sich die Koeffizienten in mindestens einer
der beiden weiteren Gleichungen. Zusammen mit der ersten ergibt sie
genau eine Lösung. Wegen Rang drei ist $\varepsilon=(q-1)q^{r-3}$.

Punkte auf der Paritätshülle tragen nichts zu $D$ bei. Für
$\delta=\sum_i y_i\ne0$ gibt es genau einen möglichen Nachbarn
je Achse $i$, nämlich $y-\delta e_i$. Er trifft genau bei
$u_i=\alpha=u\cdot y/\delta$ oder $v_i=\beta=v\cdot y/\delta$.
Jedes Paar $(\alpha,\beta)$ tritt über alle $\delta\ne0$ genau
$\varepsilon$-mal auf. Summiert über die $q^2$ Paare ist die
Trefferzahl $r(2q-1)$ und die Anzahl getroffener Paare
$q(a+b)-ab$. Daher

$$
 \frac D{q\varepsilon}=2r-a-b+\frac{ab-r}{q}.
$$

Für $r\ge4$ wähle $a,b$ möglichst gleich mit Summe
$\lceil2\sqrt r\rceil$. Dann $ab\ge r$ und $a+b-1\le r$.
Fülle zuerst die erste Zeile und Spalte, danach beliebig auf.
Das ergibt die behauptete untere Schranke für den Limes superior.

**[O] Hürde.** In §5 braucht man eine fast vollständige Konzentration
auf regulären Schnitten. Für $K_r\ge c r^2$ mit kleinem festem $c$
erzwingt (5) in entsprechender Dimension keine solche Konzentration.
Der Schritt von zwei langen Linien zur Verteilung des Überschusses
über fast alle Symbole der dritten Klasse fällt dann aus.

## 7. Gezielte Suche und Kontrollen [R]

Lauf LEMMA-Z-KAPPA4-ASTRA, 30.12.2026, R3. Extremalproblem auf
$[q]^4$, keine Einreichung eines CA-Tabellenwerts.
Vorab geschätzt bis zu 60 s für $q=3$, zusammen 10–60 s für $q=4,5$.
Ein Thread auf Intel Xeon Platinum 8573C, g++ 14.2.0.

| $q$ | direkte Suche | Wortzahl aus §1 | $\varepsilon$ | $D$ | bester belegter Quotient | Aussage |
|---:|---:|---:|---:|---:|---:|---|
| 3 | $25/6$ | 13 | 4 | 50 | $25/6$ | Maximum |
| 4 | $4$ | 25 | 9 | 147 | $49/12$ | Untergrenze |
| 5 | $369/95$ | 41 | 16 | 324 | $81/20$ | Untergrenze |

**Vollständigkeit bei $q=3$.** [exact3.cpp](../../scripts/fernziel/lemma_z_kappa4_astra/exact3.cpp)
erzeugt durch Ein- und Ausschluss alle Teilmengen eines Dreierschnitts
ohne wiederholtes Koordinatenpaar und mit jedem Symbol in jeder
Koordinate. Das ergibt 7158 Möglichkeiten. Durch Umbenennung der
ersten Achse kann der kleinste Schnitt zuerst stehen. Die übrigen
drei Achsen und ihre Symbole lassen sich gleichzeitig in allen
Schnitten permutieren. Die Bahnen unter diesen durch benachbarte
Transpositionen erzeugten Permutationen haben 23 Vertreter als
ersten Schnitt. Die beiden anderen Schnitte sind ungeordnet,
mindestens ebenso groß und disjunkt zum ersten. Von 36 566 379 Paaren
sind 2 029 452 auch untereinander disjunkt und decken zusammen mit
dem ersten alle Paare der drei restlichen Achsen. Das sind genau
die noch fehlenden Bedingungen. Die Zahlen enthalten Symmetrien.
Die Kugelvereinigung in einem Schnitt besteht aus der lokalen
Kugelvereinigung und allen drei Wortmasken. Ihre Gesamtgröße
wird von $9|W|$ abgezogen. Laufzeit 0,17 s, rund 215 Mio. Paare/s.

**Suche bei $q=4,5$.** [search.cpp](../../scripts/fernziel/lemma_z_kappa4_astra/search.cpp)
startet mit dem lateinischen Hyperwürfel als Positivkontrolle
(Quotient 3). Pro Schritt wird ein Wort umgeschaltet. Einfügen entfernt
seine Abstand-eins-Konflikte. Simulated Annealing optimiert
$D-c|W|-p\,z$ mit $z$ leeren Flächen und wechselnden Parametern
$c/q=3{,}05$ bis $3{,}65$, $p/q=1{,}1$ bis $2{,}5$.
Gewertet werden ausschließlich blockierende Zustände mit positivem
Überschuss, per ganzzahligem Kreuzprodukt. MT19937 mit Seed $448+q$,
je 100 Temperaturzyklen zu 200 000 Schritten, zusammen 6,59 s
(rund 6,1 Mio. Schritte/s). Die Heuristik belegt nur die ausgegebenen
Zeugen. §1 verbessert beide Werte durch den Strukturvergleich mit $q=3$.

**Reproduktion.** Im Repository mit Bash, C++17 und Python ab 3.10

    bash scripts/fernziel/lemma_z_kappa4_astra/run_all.sh

[check.py](../../scripts/fernziel/lemma_z_kappa4_astra/check.py)
prüft die Suchzeugen unabhängig über Projektionen und ausgeschriebene
Kugeln. In der [Referenzausgabe](../../scripts/fernziel/lemma_z_kappa4_astra/reference.txt)
stehen sie als $q,\varepsilon,D$ gefolgt von den Wortnummern zur Basis
$q$ mit vier Stellen. Weitere Prüfungen betreffen (1), (2), (5),
die numerischen Abschätzungen in §§3 und 5, einen Dreierschnitt mit
Zusatzwort bei $q=200$, §1 für $q=2,\ldots,10,16,25$ und §6 für
fünf Gitter. Zwei vollständige Reproduktionen einschließlich Kompilieren
dauerten 11,32 und 10,05 s mit identischer Ausgabe.
Diese Rechnungen ersetzen keine Gegenlese der Handbeweise.
