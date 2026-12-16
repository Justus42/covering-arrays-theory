# R3/R4: Leere Ecken und gemeinsame Ursprungsrichtungen

**Modell:** ChatGPT (Dot, OpenAI).  
**Lesestand:** Justus42/covering-arrays-theory, Merge von [PR #495](https://github.com/Justus42/covering-arrays-theory/pull/495), Commit 4e591ba8e98467cdd1499b0183e7834d095493d4.  
**Status:** Außerhalb der Stufen, ungeprüft, kein Registerstatus. **C** = vollständiger Beweisvorschlag zur Gegenlese, **Skizze** = offener Ansatz, **Messung** = empirische bzw. numerische Auswertung. Der Bericht enthält keine Messung und keinen Beweis von Lemma Z.

## 0. Vollständige Voraussetzungen (V) und Notation

Die Verweise auf **(V)** in jeder Aussage bezeichnen stets die gesamte folgende Liste aus [Leichte Ecken, §1](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_LEICHTE_ECKEN_ASTRA.md), nicht nur das Überschussfenster. In §1 wird zusätzlich die schwächere, rein geometrische Voraussetzung genannt, unter der das Lemma für sich bereits gilt. In §2 wird (V) ausdrücklich **nicht** vorausgesetzt.

1. Entlang einer Folge $q\to\infty$ trifft $S\subseteq[q]^{q+2}$ jede Koordinaten-2-Fläche. Jede Koordinatengerade enthält höchstens einen Punkt von $S$ (Geradeneinfachheit). Es seien $m_G=|S\cap G|$, $d=|S|-q^q$, $J=\binom{q+2}{2}$ und $R=Jd=\sum_G(m_G-1)>0$, summiert über alle Koordinaten-2-Flächen.
2. $d\le Cq^{q-2}$ mit festem $C\ge6$.
3. $h$ ist ganzzahlig, $0\le h=o(q)$, und $H=\{G:m_G\ge q-h\}$.
4. $T=\max(1,R^{-1}\sum_{G\notin H}m_G(m_G-1))=o(q)$.
5. $N_1=o(qR)$. $N_1$ zählt, mit Inzidenzvielfachheit über $F\in V$ und freie Außenrichtungen $k$, die Punkte von $S$ außerhalb $F$ im Würfel $F+L_k$, deren Projektion auf $F$ auf genau einer belegten der zwei Koordinatengeraden liegt. Eine Richtung $k$ ist frei, wenn dieser Würfel keine $H$-Querfläche enthält. $+L_k$ bedeutet, dass auch Koordinate $k$ freigegeben wird.
6. Festes $0<\varepsilon<2/C$. Wähle $V$ wie in [Orientierungen, §2](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_ORIENTIERUNGEN_ASTRA.md) aus den wertvollen $H$-Flächen mit $E_F<\sqrt{Tq}$ (Ausnahmesumme wie in [Nr. 215, §2](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_UEBER_KLASSE_A_ASTRA.md)). Die Tripel $\mathcal T$ stammen aus dem dortigen Auswahllemma, mit höchstens einer Wahl je $(F,k,\text{Außenschicht})$. Setze $s=4(h+\lceil\sqrt q\rceil+1)$, $L=\lfloor\sqrt{q/(h+1)}\rfloor$ und $T_Q=\max(1,R^{-1}\sum_{L<m_G\le s}m_G(m_G-1))\le T$ für große $q$.

**Übernommene Eingaben aus Leichte Ecken, §1 (keine neuen Beweise):** $w=|V|q/R$ erfüllt $2/C-\varepsilon-o(1)\le w\le1/3+o(1)$, $N=|\mathcal T|=(w+o(1))qR$ und $h\to\infty$. Für $(F,k,y)\in\mathcal T$, $F\parallel ij$, ist $F$ die einzige $H$-Fläche in $F+L_k$. Der Punkt $y$ liegt in einer anderen $ij$-Schicht $P$ mit $m_P\le s$. Seine Projektion auf $F$ liegt im Rechteck aus fehlenden Zeilen und Spalten; die beiden Querflächen durch $y$ in den Richtungen $ik,jk$ haben je $L<m\le s$. Wir schreiben $ij$ für das Paar verschiedener Koordinaten $\{i,j\}$ und „$F\parallel ij$“ für eine Fläche mit genau diesen freien Koordinaten.

## 1. Lemma „leere Ecke“ (C)

**Voraussetzungen.** Für die Anwendung auf Astras Pfeile gilt die vollständige Liste (V1–V6) aus §0 samt der dort genannten Auswahl. Für das geometrische Lemma allein genügen Geradeneinfachheit und Pfeile in Koordinaten-2-Flächen zwischen verschiedenen Punkten aus $S$, mit festem Mittelpunktindex $k$ je Gruppe und ohne mehrfach gezählte Pfeile derselben Gruppe. Für die Zählidentität werden keine fast vollen Ursprungsflächen benötigt.

**Aussage.** Betrachte ein geordnetes Paar von Pfeilen $y\to x$ in Richtung $ik$ und $y\to z$ in Richtung $jk$, das Astras [Schritt 3](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_LEICHTE_ECKEN_ASTRA.md#schritt-3-zwei-pfeile-erreichen-dasselbe-niveau) bei gemeinsamem Endniveau $t=x_k=z_k\ne y_k$ zählt. Setze $e=y[k\leftarrow t]$. Dann ist $e\notin S$ und $y,x,z$ liegen auf den drei Koordinatengeraden durch $e$ in Richtung $k,i,j$. Die Endpunkte liegen in derselben $ij$-Fläche durch $e$.

Für $e\notin S$ sei $u_a(e)$ der eindeutige Punkt von $S$ auf der Geraden durch $e$ in Richtung $a$, wenn es ihn gibt. Sei $I(e,k)$ die Menge aller $i\ne k$, für die $u_k(e)$ und $u_i(e)$ existieren und der Pfeil $u_k(e)\to u_i(e)$ in der Gruppe mit Richtungen $ik$ und Mittelpunkt $k$ tatsächlich gezogen wurde. Dann gilt exakt
$$
K=\sum_{e\notin S}\sum_k |I(e,k)|\bigl(|I(e,k)|-1\bigr).
$$
Die Summanden zählen geordnete Paare. Ein Pfeil kann bei verschiedenen Paarbildungen vorkommen; die Identität zählt keine neuen Punkte.

**Beweis.** Zwei verschiedene Punkte einer geradeneinfachen $ik$-Fläche unterscheiden sich in beiden freien Koordinaten. Damit hat eine einzelne Gruppe bei Ursprung $y$ höchstens einen Pfeil zum Niveau $t$; folglich ist $i\ne j$. Die Änderung von $y$ nach $e$ betrifft nur $k$, die von $e$ nach $x$ nur $i$, die von $e$ nach $z$ nur $j$. Da $y\in S$ und $e\ne y$ auf derselben $k$-Geraden liegen, ist $e\notin S$. Die drei Geraden bestimmen ihre belegten Punkte eindeutig. Umgekehrt erzeugen $e,k$ und zwei verschiedene geordnete Indizes $i,j\in I(e,k)$ genau das Paar $(u_k(e)\to u_i(e),u_k(e)\to u_j(e))$ mit gemeinsamem Endniveau $e_k$. Seine Ecke und Indizes sind wieder dieselben. Das gibt die behauptete Bijektion. $\square$

## 2. Prüfsummen-Beispiel über einem Unterkörper (C)

**Voraussetzungen und Abgrenzung.** Nicht (V1–V6) aus §0: Hier ist $q=p^2$ mit $p$ prim, und es gibt **$q$ Spalten statt $q+2$**. Untersucht wird nur das Pfeilmodell ohne Herkunftsmarken, aber mit vollständiger 2-Flächen-Überdeckung im kleineren Würfel. Keine fast vollen Flächen auf der Skala $h=o(q)$, keine aus solchen Flächen ausgewählten Tripel. Insbesondere ist das **kein** Gegenbeispiel zu Lemma Z, Nr. 255 oder §3.

**Konstruktion und Überdeckung.** Wähle paarweise verschiedene $a_1,\dots,a_q\in\mathbb F_q$ und definiere
$$
S_0=\{x\in\mathbb F_q^q:\ \sum_i x_i=0,\ \sum_i a_i x_i=0\},\qquad
P=\{x\in\mathbb F_p^q:\ \sum_i x_i=0\},\qquad S=S_0\cup P.
$$
Die beiden Prüfgleichungen haben in zwei freien Koordinaten $i,j$ die invertierbare Koeffizientenmatrix mit Spalten $(1,a_i)^\top,(1,a_j)^\top$. Also liegt in jeder 2-Fläche genau ein Punkt aus $S_0$, und $|S_0|=q^{q-2}$. Alle Punkte von $S$ erfüllen dieselbe erste Prüfsumme über $\mathbb F_q$. Auf jeder Koordinatengeraden ist damit die freie Koordinate eindeutig festgelegt. Das beweist Geradeneinfachheit auch für die Vereinigung.

Eine 2-Fläche enthält entweder keine Punkte aus $P$ oder genau $p$ (eine Gleichung in zwei Unterkörperkoordinaten). Insgesamt gilt $m_G\le p+1=o(q)$. Es ist $|P|=p^{q-1}$, und $P\not\subseteq S_0$, denn $e_i-e_j\in P$ hat gewichtete Summe $a_i-a_j\ne0$ (hier sind $e_i$ Einheitsvektoren). Mit $d_0=|P\setminus S_0|$ ist der Überschuss
$$
0<R_0=\binom q2 d_0\le\binom q2 |P|.
$$
Insbesondere ist $d_0/q^{q-2}\le p^{3-q}\to0$. Da alle Flächen getroffen werden und $m_G(m_G-1)\le(p+1)(m_G-1)$ gilt, ist auch das zu (V4) analoge Verhältnis höchstens $p+1=o(q)$.

**Häufung (C).** Markiere auf jeder $ik$-Fläche, die $P$ trifft, die $p$ Punkte aus $P$, mit gesonderter Gruppe für jede Wahl des Mittelpunktindex $k$. Ordne sie zyklisch durch die Translation $e_i-e_k$; das ist ein $p$-Zyklus. Ziehe die nächsten $D$ Pfeile für $1\le D<p$, etwa $D=\lfloor p/8\rfloor$ für große $p$. Von jedem $y\in P$ aus haben bei festem $k$ sämtliche $q-1$ Richtungen $i\ne k$ für denselben Schritt $\delta=1,\ldots,D$ das gleiche Endniveau $y_k-\delta$. Daher
$$
K=qD(q-1)(q-2)|P|,\qquad
\frac{K}{D^2 R_0}\ \ge\ \frac{2(q-2)}{D}.
$$
Das Verhältnis divergiert für die genannte Wahl von $D$. Selbst bei unabhängig zufälligen Zyklen in den Gruppen erhält man $\mathbb E K=q(q-1)(q-2)|P|D^2/(p-1)$: Pro geordnetem Paar von Richtungen und pro gemeinsamem Endniveau unter den $p-1$ möglichen liegen beide betreffenden Pfeile mit Wahrscheinlichkeit $(D/(p-1))^2$ vor. Zufallswahl allein verhindert die Häufung in diesem Modell also nicht. $\square$

**Verhältnis zu Nr. 256.** Astras [lineares Modell](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_MITTELPUNKTE_ASTRA.md) zeigt lokal die Schärfe des Faktors $b$; das Prüfsummen-Beispiel zeigt verwandte Häufung trotz vollständiger 2-Flächen-Überdeckung in einem schmaleren Würfel, aber ebenfalls ohne die tatsächlichen $H$-Ursprünge.

## 3. Strukturlemma: gemeinsame Ursprungsrichtungen (C)

**Voraussetzungen.** Die vollständige Liste (V1–V6) aus §0 sowie die dort ausdrücklich aufgeführten Eingaben aus dem Auswahllemma. Verwende alle $\mathcal T$, **ohne** Astras Kürzung aus Schritt 1. Setze $D=\lfloor q/(8h)\rfloor$ für hinreichend großes $q$, sodass $D\to\infty$. Verwende die Gruppen aus Astra §2, Schritt 2.

**Aussage.** Es gibt positive Konstanten $c_1,c_2$ nur in Abhängigkeit von $C,\varepsilon$, sodass sich die Gruppenzyklen für große $q$ so wählen lassen, dass mindestens $c_1 D^2R$ geordnete Pfeilpaare des Lemmas aus §1 je mindestens $c_2 D$ gemeinsame Ursprungsrichtungen besitzen.

**Definition der Marke.** Sei $(y\to x,y\to z)$ ein Paar wie in §1 mit erster Querfläche $G\parallel ik$ und zweiter $G'\parallel jk$. Eine gemeinsame Ursprungsrichtung ist ein $\ell\notin\{i,j,k\}$ mit folgenden vier **tatsächlich erhaltenen** Tripeln: Für dieselbe Ursprungsfläche $F\parallel i\ell$ liegen $(F,k,y)$ und $(F,k,x)$ vor, beide mit Querfläche $G$; für dieselbe Ursprungsfläche $F'\parallel j\ell$ liegen $(F',k,y)$ und $(F',k,z)$ vor, beide mit Querfläche $G'$. Insbesondere liegen $F,F',y,x,z,e$ im selben Koordinaten-4-Würfel mit Achsen $i,j,k,\ell$. Die beiden Ursprungsflächen müssen nicht denselben festen $k$-Wert haben.

**Beweis.**

1. **Gruppen und Tripel.** Sei $Y(G,k)$ die Menge der Punkte in $\mathcal T$, die $G\parallel ik$ als Querfläche mit Mittelpunkt $k$ benutzen. Behalte genau Gruppen mit $r_G:=|Y(G,k)|\ge D+1$. In allen Summen zu Gruppen ist $k$ Teil des Index, auch bei der Kurznotation $r_G$. Verwirf für die Tripelrechnung jedes Tripel, das eine gestrichene Gruppe benutzt. Die Punktmengen $Y$ der behaltenen Gruppen bleiben unverändert. Wie in Astra §2, Schritt 2 gibt es pro $(F,k)$ pro Querorientierung höchstens $h$ Gruppen, weil die Projektion im fehlenden Rechteck liegt. Jede verworfene Gruppe enthält höchstens $D$ ihrer Faserpunkte, und je $(F,k,y)$ gibt es höchstens ein Tripel. Daher bleiben
   $$
   M\ge N-2whDR\ge(3w/4-o(1))qR
   $$
   Tripel. Ferner $\sum_{(G,k)}r_G=\sum_{y,k}d'_{yk}\le4R$, wobei $d'_{yk}$ die Zahl der behaltenen Richtungen $i$ am Punkt $y$ mit Mittelpunkt $k$ ist. Denn jede mehrfach belegte Fläche wird in höchstens zwei Gruppen benutzt und $m_G\le2(m_G-1)$ für $m_G\ge2$.

2. **Viele Pfeile mit vielen tatsächlichen Ursprüngen.** Für jede behaltene Gruppe $(G,k)$ und jede Ursprungsfläche $F$ sei $d_{GF}$ die Zahl der Punkte aus $Y(G,k)$ mit einem erhaltenen Tripel $(F,k,y)$, das $G$ benutzt. Jede Gruppe hat höchstens $q$ mögliche $F$: Für jede $\ell$ außerhalb $ik$ ist eine Ursprungsfläche $F\parallel i\ell$ mit dieser Eigenschaft eine $H$-Fläche im Würfel $G+L_\ell$. Dieser Würfel ist auch $F+L_k$ und enthält nur ein $H$-Element. Es gibt $q$ mögliche $\ell$. Jedes erhaltene Tripel zählt für zwei Gruppen, also $U:=\sum d_{GF}=2M$. Außerdem $U\le 2qR$ für große $q$ nach der oberen Schranke für $w$ und $M\le N$.

   In jeder Gruppe ziehe zunächst einen gleichverteilten Zyklus und von jedem Punkt Pfeile zu den nächsten $D$ Punkten. Ein bestimmtes geordnetes Paar verschiedener Punkte der Gruppe wird mit Wahrscheinlichkeit $D/(r_G-1)$ zum Pfeil. Markiere einen Pfeil mit $\ell$, wenn beide Endpunkte ein erhaltenes Tripel mit genau demselben Ursprung $F\parallel i\ell$ und derselben Querfläche $G$ tragen. Verschiedene $F$ derselben Gruppe haben verschiedene $\ell$. Für die Gesamtzahl $Z$ markierter Pfeile *mit* Markenvielfachheit gilt
   $$
   \begin{aligned}
   \mathbb E Z
    &=D\sum_{(G,k),F}\frac{d_{GF}(d_{GF}-1)}{r_G-1}\\
    &\ge D\sum_{(G,k),F}\frac{d_{GF}^2}{r_G}-U
    \ge D\,\frac{U^2}{4qR}-U .
   \end{aligned}
   $$
   Die erste Ungleichung benutzt $r_G-1\ge D$ und $(r_G-1)^{-1}\ge r_G^{-1}$; die zweite ist Cauchy–Schwarz mit $\sum_{(G,k),F}r_G\le q\sum_{(G,k)}r_G\le4qR$.

   Setze $w_*=2/C-\varepsilon$, $\delta=w_*/4$. Für große $q$ gilt $M\ge\delta qR$, also $\mathbb E Z\ge\delta^2DqR-2qR\ge aDqR$ mit $a=\delta^2/2$. Fixiere eine Zykluswahl mit $Z\ge aDqR$. Es gibt insgesamt höchstens $4DR$ Pfeile. Nenne einen Pfeil **reich**, wenn er mindestens $\eta q$ Marken mit $\eta=a/8$ trägt. Nichtreiche Pfeile liefern höchstens $4\eta DqR=(a/2)DqR$ Marken. Die reichen Pfeile tragen daher zusammen mindestens $(a/2)DqR$ Marken.

3. **Konzentration auf wenige Ursprünge und Kollision mit derselben Marke.** Hat ein Pfeil $y\to x$ mit Mittelpunkt $k$ die Marke $\ell$, dann trägt schon $y$ das entsprechende erhaltene Tripel. Dessen *andere* Querfläche liegt in Richtung $\ell k$ und ihre Gruppe wurde behalten. Ein reicher Pfeil startet also nur an $(y,k)$ mit $d'_{yk}\ge\eta q$. Davon gibt es höchstens $4R/(\eta q)$. Sortiere sämtliche Marken der reichen Pfeile nach $(y,k,t,\ell)$ mit $t$ dem Endniveau. Höchstens $B_0=4qR/\eta$ Fächer sind möglich, weil es je Ursprung weniger als $q$ Niveaus und je Niveau höchstens $q$ mögliche Markenrichtungen gibt. Schreibe $b_f$ für die Fachgröße und $U_{\rm reich}=\sum b_f$. Aus Cauchy–Schwarz und $U_{\rm reich}\le 4DqR$ folgt
   $$
   \sum_f b_f(b_f-1)\ \ge\
   \frac{U_{\rm reich}^2}{B_0}-U_{\rm reich}
   \ \ge\ \frac{\eta a^2}{16}\,qD^2R-4qDR.
   $$
   Für große $q$ ist das mindestens $\gamma qD^2R$ mit $\gamma=\eta a^2/32$. Die linke Seite zählt geordnete Paare reicher Pfeile mit gemeinsamem Endniveau und gemeinsamer Marke, mit Markenvielfachheit. Zwei verschiedene Pfeile in einem Fach haben verschiedene Querorientierungen, weil eine Gruppe für $(y,k,t)$ höchstens einen Pfeil liefert. Die Marke kann keine der beiden Blattrichtungen $i,j$ sein, da sie auf beiden Pfeilen vorkommt. Damit sind es genau Marken im Sinn der Aussage.

4. **Von Marken zu verschiedenen Paaren.** Es gibt überhaupt höchstens $4qDR$ geordnete Pfeilpaare mit gemeinsamem Endniveau: Jeder der höchstens $4DR$ ersten Pfeile hat höchstens $q$ Partner, einen je anderer Orientierung. Paare mit weniger als $c_2D$ gemeinsamen Marken tragen daher höchstens $4c_2qD^2R$ zur Summe bei. Wähle $c_2=\gamma/8$. Mindestens $(\gamma/2)qD^2R$ Markeninzidenzen verbleiben auf Paaren mit mindestens $c_2D$ Marken. Jedes Paar hat höchstens $q$ Marken, also gibt es mindestens $c_1D^2R$ solche Paare mit $c_1=\gamma/2$. Schließlich sind $F,F'$ wie in der Definition durch Freigeben von $\ell$ im 3-Würfel des Pfeilpaars enthalten. Das beweist auch die Aussage über den 4-Würfel. $\square$

## 4. Überlagerung der Viererwürfel: lokaler Kostenschritt und Bruchstelle

**Voraussetzungen für den gesamten Abschnitt.** Die vollständige Liste (V1–V6) aus §0 mit den dort genannten Eingaben und eine Auswahl samt Markierung aus §3. Untersucht wird jeweils eine Markeninzidenz $(y\to x,y\to z,\ell)$, nicht bloß ein potenzieller Würfel aus einem linearen Modell. Als **Zusatzkosten** zählen wir $m_B-1$ pro Fläche $B$, nicht die Zugehörigkeit zu einer vorab ausgezeichneten Menge von Zusatzzeilen.

**Gleiches Ursprungsniveau in $k$ (C).** Haben $F,F'$ denselben festen $k$-Wert $u$, schneiden sie sich entlang der $\ell$-Geraden mit $i=y_i,j=y_j$. Diese Gerade ist in beiden Ursprungsflächen leer: Die Projektion von $y$ auf $F$ liegt in der fehlenden Zeile $i=y_i$, die auf $F'$ in der fehlenden Zeile $j=y_j$ (jeweils eine $\ell$-Gerade). In jeder Ursprungsfläche kommen mindestens $q-h$ verschiedene $\ell$-Werte vor, denn bei festem $\ell$ erlaubt die Geradeneinfachheit höchstens einen Punkt. Also gibt es mindestens $q-2h$ gemeinsame $\ell$-Werte. Pro gemeinsamem Wert liegen die beiden verschiedenen Ursprungspunkte in derselben $ij$-Fläche mit $k=u$ und diesem festen $\ell$-Wert. Sie sind verschieden, weil keiner auf der leeren Schnittgeraden liegt. Die $q-2h$ verschiedenen Flächen sind mehrfach belegt und liefern **innerhalb dieses markierten Würfels** je mindestens eine Einheit Überschuss. $\square$

**Verschiedene Ursprungsniveaus in $k$ (C, geometrische Grenze).** Bei verschiedenen festen $k$-Werten liefert derselbe Vergleich bei gemeinsamem $\ell$-Wert keine solche Kostenbuchung. Die beiden Punkte unterscheiden sich dann in $i,j,k$: Beide fehlen auf der jeweiligen $\ell$-Geraden mit dem Blattwert von $y$, und ihre $k$-Werte sind verschieden. Sie können daher nicht zusammen in irgendeiner Koordinaten-2-Fläche liegen. Das schließt andere Kostenbuchungen für diese Konfiguration nicht aus.

**Globale Bilanz (Skizze).** Der Beweis aus §3 erzwingt $\Omega(qD^2R)$ Markeninzidenzen, aber keinen positiven Anteil mit gleichen Ursprungsniveaus. Selbst für diesen Teil darf man die $q-2h$ lokalen Kosten nicht einfach addieren: Dieselbe mehrfach belegte Fläche $B$ kann durch viele Markeninzidenzen bezahlt werden. Präzise: Für deren gleichstufige Teilmenge $\mathcal M_=$ sei $a_B$ die Zahl der Inzidenzen, die $B$ auf die obige Weise benutzen. Bewiesen ist $(q-2h)|\mathcal M_=|\le\sum_B a_B$. Zum Vergleich mit $R=\sum_B(m_B-1)$ fehlt ein scharfes Vielfachheitenbudget für diese Summe. Beispiel für eine *hinreichende*, nicht bewiesene Form: Bei $|\mathcal M_=|=\Omega(qD^2R)$ würde $\sum_B a_B=o(q^2D^2R)$ widersprechen. Die bloße Lokalaussage liefert weder den ersten Anteil noch die zweite Schranke. Für den windschiefen Teil ist zusätzlich eine Kopplung über weitere Schnitte nötig, die auch bei verschiedenem $k$-Wert tatsächlich eine begrenzte Ressource verbraucht. Dies ist die Bruchstelle, nicht ein Widerspruch zu (V). Sie ist verträglich mit den Grenzen in [Neons Schnittzählung](https://github.com/Justus42/covering-arrays-theory/blob/4e591ba8e98467cdd1499b0183e7834d095493d4/docs/fernziel/R3_TQ_SCHNITTZAEHLUNG_GEMINI.md), Nr. 259.

## Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Gruppierung nach der leeren Ecke, §1; Anwendung unter (V1–V6) | C | Unabhängige Gegenlese; keine globale Schranke allein aus der Identität. |
| Prüfsummen-Beispiel, §2; ausdrücklich außerhalb von (V1–V6) | C | Keine Übertragung auf den Würfel mit $q+2$ Spalten oder auf markierte $H$-Ursprünge beansprucht. |
| Mindestens $c_1 D^2R$ Pfeilpaare mit je mindestens $c_2D$ gemeinsamen Ursprungsrichtungen, §3 unter (V1–V6) | C | Unabhängige Gegenlese insbesondere der Fasergröße und des Wechsels von Inzidenzen zu Paaren. |
| Mindestens $q-2h$ lokale Flächenkosten bei gleichem $k$-Ursprungsniveau, §4 unter (V1–V6) | C | Globale Vielfachheit derselben kostenpflichtigen Fläche nicht kontrolliert. |
| Globaler Ausschluss über markierte Viererwürfel, §4 unter (V1–V6) | Skizze | Gleiche Niveaus erzwingen und Überlagerungen begrenzen oder verschiedene Niveaus separat belasten. |
| Fensterausschluss / Lemma Z | Skizze | Widerspruch bzw. hinreichende Schranke unter (V) und separate Behandlung der Folgen außerhalb der Voraussetzungen (V1–V6). |

