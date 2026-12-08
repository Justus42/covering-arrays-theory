# Auftrag N — D4′ durch Finanzierung wiederholter Kanteninzidenzen

**Arbeitsstand: Beweis zur unabhängigen Gegenlese, keine Repo-Statusänderung.**

**Ergebnis (Beweis zur Gegenlese).** Für ganzzahliges $q\ge4592$ erhält man den uniformen lokalen Fehler und den Stabilitätsfehler

$$\boxed{\widehat e'(q)=12/q,\qquad E(q)=16/q.}$$

Das Stabilitätslemma gilt mit $u=\varepsilon+16/q\le1/27$, also nicht nur im alten Bereich $u\le1/100$. Die beiden Rollenkoeffizienten sind

$$\boxed{\beta_2(u)=\tfrac72-\tfrac94u,\qquad\beta_3(u)=6-\tfrac92u.}$$

Die gemeinsame Rechnung verbessert Q2 Fall a auf

$$\boxed{zh(C)-nzh(C)\ge (2-54u+\tfrac{81}{2}u^2)q-2.}$$

Mit dem unveränderten Faktor 6 in Fall b folgt für **echte Arrays** unter anderem

$$\boxed{\Delta(q,q+2,q)\ge 3.007503\,q^{q-2}\quad(q\ge100000).}$$

Hier ist der exakte Nenner aus Q4 benutzt. Mit der gröberen angezeigten Formel aus Q4 erhält man an derselben Schwelle $3.007322$. Die bisherigen Zielgrößen $O(1/q)$, größerer Bereich, Schwelle im Bereich $10^4$ bis $10^6$ und Überschreiten der bisherigen Decke 3.0075 werden damit erreicht; die Marke 3.01 wird nicht erreicht. Die neue lokale Hauptidee ist eine Zeileninzidenzbilanz ohne Wurzelschwelle. Alle Zahlen sind nach unten gerundet. Kein Anspruch auf Optimalität der Konstanten oder auf unabhängige Abnahme.

## 0. Lesebasis und Rahmen

**Status: dokumentierte Lesung.** Repo `Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`51b4a145aa009ce759ebc1f64ec3974385b83793`](https://github.com/Justus42/covering-arrays-theory/commit/51b4a145aa009ce759ebc1f64ec3974385b83793) (Merge PR #293). Die zunächst auf `main` gelesenen Dateien wurden anhand der Blob-SHAs gegen den fixierten Commit abgeglichen. Die Abschnitte der Lesebasis wurden wie im Auftrag verwendet; D §5 zusätzlich für die ausdrücklich verlangten Testprofile und den Vergleich der exakten Prüfweise.

| Datei (unter `docs/fernziel/`, sofern nicht anders angegeben) | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_STABILITAET_D4.md` | vollständig | `5b2e0e49810970a283455048c39c7d3ce48fba8c` |
| `R3_TQ_KONSTANTE_OPT_CHATGPT.md` (D) | §1, §4, §5 (Prüfung) | `f483c65c6ca64625ffbbda818818f4756600187c` |
| `R3_TQ_STABILITAET_CHATGPT.md` (B3) | S1–S4 | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2) | §2, L1–L10 | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |
| `claude/R3_TQ_DICHOTOMIE_FABLE.md` | Satz Q | `5356487aabd6a1a697bec50e3badfb3e58f85f84` |
| `R3_TQ_DICHOTOMIE_ABNAHME_CLAUDE.md` | Prüfstand | `7534180093626f56bbd4fd0f25c561f002e01fc8` |
| `R3_TQ_GEGENLESE_Q_ABNAHME_CLAUDE.md` | Prüfstand | `ffd926a72447b3dc3214bbd90efd5651b02f6b44` |
| `ideen/TQ_Q_KONSTANTE_SZENARIEN_AUSGABE.txt` | vollständig | `3e4ce217f1339938a14918e4246be89ca7b306f7` |
| `scripts/fernziel/ideen/tq_q_konstante_szenarien.py` (Repo-Wurzel) | Bezug der Szenarien | `d8944c0cba84b851028f5379247df4d8924` |

Keine Literaturrecherche, keine Repo-Änderung, kein Eingriff in Auftrag M. Q2 Fall b wird unverändert mit Faktor 6 benutzt. Lokale Aussagen gelten für lochfreie Punktmengen; die globale Einsetzung nur für echte Arrays (Q1). Kein Satz über Scheinkonten.

## 1. Teilfrage 1 — Fehler $O(1/q)$

### N1. Neue lokale Bilanz ohne Wurzelschwelle (Beweis)

Sei $S\subseteq[q]^3$ lochfrei, $s=|S|=q+k$, $k>0$. Im tripartiten Projektionsgraphen benutze $m_v,a_v,b_v,X,W,T$ wie A2. Insbesondere

$$X=\sum_v(a_vb_v-m_v),\quad W=X-3T,\quad \sum_v m_v=3s,\quad \sum_{v\text{ einer Klasse}}(m_v-1)=k.$$

Sei $h$ eine gemeinsame obere Schranke der beiden Grade jedes Knotens, etwa $h=\min(q,k+1)$ oder $h=q$. Definiere die Knotenmengen

$$A=\{v:\min(a_v,b_v)\ge h/8\},\qquad H=\{v:\min(a_v,b_v)\ge3h/4\},\qquad M=A\setminus H,\quad B=A^c.$$

$M$ in N1 bezeichnet mittlere Knoten, nicht die parallele Aufgabe M. Schreibe $r_A,r_H$ für die maximale Anzahl der entsprechenden Knoten in einer der drei Klassen. Die Überschusskonten geben

$$r_A\le\left\lfloor\frac{k}{\lceil h/8\rceil-1}\right\rfloor,\qquad r_H\le\left\lfloor\frac{k}{\lceil3h/4\rceil-1}\right\rfloor\tag{N1a}$$

sofern die jeweiligen Nenner positiv sind. Für Knotenmengen $D,D'$ sei $E_{DD'}$ die Zahl verschiedener Kanten zwischen ihnen (für $D=D'$ nur einmal zählen). Für $i=0,1,2,3$ sei $s_i$ die Zahl der **Zeilen** mit genau $i$ Knoten in $A$. Setze

$$R=2(s_1+s_2)-E_{AB}\ge0.$$

Dies ist genau die Zahl wiederholter $A$-$B$-Kanteninzidenzen in Zeilen. Ferner seien

$$D_M=\sum_{v\in M}(a_v+b_v),\quad F_D=\sum_{v\in D}[h(a_v+b_v)/2-a_vb_v]\quad(D=H,M),$$
$$B_D=\sum_{v\in B}|N(v)\cap D|^2\quad(D=A,H).$$

Alle diese Größen sind nichtnegativ. Die Gradsumme über $A$ ist **exakt**

$$\sum_{v\in A}(a_v+b_v)=2(s_1+s_2)-R+2E_{AA}.\tag{N1b}$$

Anders als in D1 wird hier die Differenz zwischen Zeileninzidenzen und verschiedenen Kanten als verfügbares Defizit behalten.

**Schwache Knoten.** Fixiere $v\in B$. Sei $d=|N(v)\cap A|$. Für die Zeilen durch $v$ bezeichne $m_0,m_1,m_2$ die Anzahlen mit null, einem bzw. zwei anderen Knoten in $A$. Die Wiederholungszahl an $v$ ist

$$R_v=m_1+2m_2-d\ge0,\qquad\sum_{v\in B}R_v=R.$$

Die Zahl verschiedener Nachbarn außerhalb $A$ ist höchstens $2m_0+m_1$. Also

$$a_v+b_v\le d+2m_0+m_1\le2d+2m_0+R_v.$$

Für $t\ge0$ hat das Maximum $g(t)$ des Produkts zweier nichtnegativer reeller Zahlen mit Summe höchstens $t$ und Minimum höchstens $h/8$ die Form

$$g(t)=\begin{cases}t^2/4,&t\le h/4,\\(h/8)(t-h/8),&t\ge h/4.\end{cases}$$

Es ist monoton und $h/8$-Lipschitz. Zudem $g(2d)\le d^2$. Daher

$$a_vb_v\le d^2+(h/8)(2m_0+R_v).$$

Eine Zeile ohne $A$-Knoten tritt in genau drei der $m_0$-Summen auf. Es folgt

$$\boxed{\sum_{v\in B}a_vb_v\le B_A+(h/8)(6s_0+R).}\tag{N1c}$$

Dies ist der neue entscheidende Schritt: statt eines pauschalen $3Lk$-Budgets werden schwache Produkte aus Zeilen ohne große Knoten und wiederholten Kanten finanziert; der unverrechnete Rest sind Quadrate der Anzahlen großer Nachbarn.

**Mittlere Knoten.** Für $v\in M$ gilt wie in D1, aus $\min(a_v,b_v)<3h/4$,

$$F_M\ge(h/14)D_M.$$

Schreibt man für $v\in B$ die Nachbarschaftszahlen zu $H,M$ als $d_H,d_M$, so ist $(d_H+d_M)^2-d_H^2\le(2r_A+2r_H)d_M$. Summation gibt

$$B_A\le B_H+(2r_A+2r_H)D_M.$$

Jede $A$-$A$-Kante außerhalb $H$-$H$ hat mindestens einen mittleren Endpunkt. Jeder mittlere Knoten hat höchstens $2r_A$ Nachbarn in $A$ und trägt mindestens $h/4$ zu $D_M$ bei. Folglich

$$h(E_{AA}-E_{HH})\le8r_A D_M.\tag{N1d}$$

Weiter gilt

$$B_H\le2r_H\sum_{v\in B}|N(v)\cap H|\le4r_Hs,\qquad E_{HH}\le3r_H^2.\tag{N1e}$$

Denn jede Zeile besitzt höchstens zwei Kanten zwischen $H$ und dessen Komplement. Alle Kantenzahlen sind verschieden, nicht mit Multiplizität gezählt.

**Hauptungleichung.** Mit N1b und N1c ergibt sich zunächst ohne Größenannahme

$$X\le hs+hE_{AA}+B_A-3s-F_H-F_M-\tfrac h4 s_0-\tfrac{3h}8 R-hs_3.\tag{N1f}$$

Hier ist die Subtraktion von $3s=\sum_v m_v$ wichtig. Definiere $C_A=10r_A+2r_H$. Die Zusatzkosten in N1d einschließlich der Quadrate sind höchstens $C_A D_M$. Für $0\le\sigma<1$ gilt somit unter der expliziten Bedingung

$$h\ge\frac{14 C_A}{1-\sigma}$$

die Bilanz

$$\boxed{X\le hs+hE_{HH}+B_H-3s-\mathcal L_\sigma,\qquad\mathcal L_\sigma=F_H+\sigma F_M+\tfrac h4s_0+\tfrac{3h}8R+hs_3.}\tag{N1g}$$

Zwei Wahlen genügen: $\sigma=0$ für die Konzentration, $\sigma=3/4$ für die Rollen. Die mittleren Knoten werden durch ihr eigenes Produktdefizit bezahlt. Die verbleibenden Kanten und Quadrate sind bei $k=O(q)$ und $h\asymp q$ nur $O(q)$ im unnormierten Konto. Eine Wurzelschwelle ist nicht nötig.

**Zusatz für die Rollen.** Setze $P_H=\sum_{v\in H}a_vb_v$. Bei $h\ge56C_A$ ist auch

$$\boxed{X\le P_H+B_H-3s+\tfrac{28}3\mathcal L_{3/4}.}\tag{N1h}$$

Beweis: N1c und die Abschätzung für $B_A$ liefern zunächst

$$X\le P_H+\tfrac h2D_M-F_M+B_H+(2r_A+2r_H)D_M+\tfrac{3h}4s_0+\tfrac h8 R-3s.$$

Da $2r_A+2r_H\le C_A\le h/56<h/14$, bezahlt $F_M$ den entsprechenden Zusatzterm. Es verbleibt $(h/2)D_M\le(28/3)(3F_M/4)$; die beiden übrigen Fehlerterme werden mit Faktoren 3 bzw. $1/3$ aus $\mathcal L_{3/4}$ bezahlt. N1h folgt. Dies ist eine zweite, von N1g verschiedene Abschätzung desselben $X$; kein doppeltes Ausgeben in einem Konto.

### N2. Uniforme Abschätzung D3′ (Beweis)

Setze im Folgenden $q\ge4592$. Für die Fälle $k\le q/2$ bzw. $k\ge3q$ liefern A2 L1 bzw. L2 bereits $W\le2qk$. Betrachte zunächst den etwas weiteren Mittelbereich

$$q/2\le k\le13q/4,
\qquad h=\min(q,k+1).$$

Aus N1a folgen:

| Bereich | $r_A$ höchstens | $r_H$ höchstens |
|---|---:|---:|
| $k<q$ | 8 | 1 |
| $q\le k\le13q/4$ | 26 | 4 |
| $q\le k<11q/10$ | 8 | 1 |

In der dritten Zeile reicht für die Anwendung $r_H\le1$; auch $r_A\le8$ folgt direkt aus $k<11q/10$ und $q\ge4592$. Die Ganzzahlabschätzungen: bei $k<q$ ist $k/(\lceil h/8\rceil-1)\le8k/(k-7)<9$ und $k/(\lceil3h/4\rceil-1)\le4k/(3k-1)<2$; bei $k\ge q$ werden die entsprechenden Nenner durch $q/8-1$ bzw. $3q/4-1$ nach unten abgeschätzt. Alle Quotienten sind für $q\ge4592$ wie in der Tabelle beschränkt. Insbesondere ist $h\ge14(10r_A+2r_H)$: bei $k\ge q$ genügt $h\ge3752$, bei $k<q$ genügt $h\ge1148$. Daher darf N1g mit $\sigma=0$ verwendet werden.

Mit N1e folgt

$$\frac X{qk}\le \frac{h(q+k)}{qk}+\frac{3h r_H^2}{qk}+\frac{(4r_H-3)(q+k)}{qk}.\tag{N2a}$$

In den drei relevanten Teilbereichen:

* $q/2\le k<q$: Der erste Term ist höchstens $1+k/q+3/q$, die anderen zusammen höchstens $6/q+6/q^2$. Also $X/(qk)\le1+k/q+10/q$.
* $q\le k<11q/10$: Der erste Term ist $1+q/k$, die übrigen zusammen höchstens $5/q$.
* $11q/10\le k\le13q/4$: Mit $r_H\le4$ sind die übrigen Terme höchstens $48/q+26/q=74/q$. Somit $X/(qk)\le1+10/11+74/q<2$.

Die dritte Abschätzung ist bewusst grob; sie dient zugleich dem Ausschluss von großem $k$ für gute Schnitte. Zusammen mit L1/L2 und $W\le X$ ergibt sich uniform für alle aktiven Schnitte $W/(qk)\le2+10/q$. Nun liefert L6

$$\boxed{\rho(S)\ge\frac q{q+2}(1-10/q)=1-\frac{12}{q+2}\ge1-\frac{12}{q}\quad(q\ge4592).}\tag{D3′}$$

Das ist ein $O(1/q)$-Fehler, nicht nur eine Verbesserung des Wurzelkoeffizienten. Unterhalb 4592 wird keine neue universelle Abschätzung behauptet (D3 bleibt dort unberührt).

### N3. Konzentration und Rollen von D4′ (Beweis)

Sei $\rho(S)\le1+\varepsilon$ mit $\varepsilon>0$, setze

$$u=\varepsilon+16/q,\qquad x=k/q.$$

Für Teilfrage 1 genügt $u\le1/100$. Die nachfolgenden Abschätzungen werden gleich mit der oberen Schranke $U=1/27$ angegeben; die Prüfung dieses größeren Bereichs wird in §2 explizit abgeschlossen.

**Konzentration.** Aus B3 S2a folgt $W\ge(2-\varepsilon-6/q)qk$. L1/L2 erzwingen zunächst $q/2\le k\le13q/4$: ausreichend sind $2-U-6/q\ge3/2+3/q$ und $(3/2)/(1/2-U-6/q)\le13/4$; beide gelten am unteren Rand $q=4592$ und danach monoton. Der letzte Bereich von N2 ist ausgeschlossen, da $1+10/11+74/q<2-U-6/q$. Die beiden übrigen N2-Abschätzungen ergeben

$$\boxed{1-u\le x\le\frac1{1-u}\le1+2u.}\tag{N3a}$$

Für $k<q$ ist dies $x\ge1-\varepsilon-16/q$; für $k\ge q$ folgt sogar $q/k\ge1-\varepsilon-11/q$. Die zusätzliche rationale obere Schranke wird für Q verwendet.

**Starke Ebenen.** Wähle jetzt $h=q$. Wegen N3a, $u\le U$, ist $r_A\le8$, $r_H\le1$, und die Bedingung $q\ge56(10\cdot8+2)=4592$ gilt. Die Definition von $H$ ist nun exakt die in Satz Q verwendete ($\min(a,b)\ge3q/4$). N1g/N1h sind mit $\sigma=3/4$ anwendbar; schreibe $\mathcal L=\mathcal L_{3/4}$ und

$$f=1-x+ux.$$

Mit $E_{HH}\le3$, $B_H-3s\le s$ und S2a ergibt sich

$$\begin{aligned}
\mathcal L&\le q(q+k)+3q+s-X\\
&\le q^2(1-x+\varepsilon x)+(4+7x)q\\
&=f q^2-(9x-4)q\le f q^2.
\end{aligned}\tag{N3b}$$

Also $f\ge0$. Aus N3a und der Monotonie von $1-x+ux$ in $x$ folgt $f\le(2-u)u$.

N1h gibt nun

$$\frac{P_H}{q^2}\ge(2-u)x-\frac{1+x}{q}-\frac{28}{3}f>1.\tag{N3c}$$

Für das letzte strikte Zeichen genügt $(2-U)(1-U)-(1+1/(1-U))/4592-(28/3)(2-U)U>1$, exakt geprüft. Daher mindestens zwei H-Knoten, denn ein einzelner hat Produkt höchstens $q^2$. Andererseits ist die Gradsumme über $H$ höchstens $2s+2E_{HH}\le2s+6<4.5q$, wie im Kantenargument von L4. Drei H-Knoten hätten zusammen mindestens $4.5q$ Grade. Also gibt es **genau zwei** H-Knoten, wegen $r_H\le1$ in verschiedenen Klassen.

**Verbessertes Graddefizit.** Sei $D_*$ die Summe der vier Defizite $d_a=q-a,d_b=q-b$ an diesen zwei H-Knoten. Für jeden gilt $d_a,d_b\le q/4$. Zunächst wie D4:

$$F_H=\sum_{v\in H}[q(d_a+d_b)/2-d_ad_b]\ge(3q/8)D_*,\quad D_*\le(8/3)f q.$$

Nun lässt sich diese erste Schranke in dasselbe Defizit zurücksetzen, ohne neue Annahme. Denn $\sum_{v\in H}d_ad_b\le D_*^2/4$. Daher

$$F_H\ge\left(\tfrac12-\tfrac23 f\right)qD_*\ge\tfrac49qD_*,$$

sobald $f\le1/12$. Bei $U=1/27$ ist $(2-U)U<1/12$. Aus der noch nicht vergröberten N3b folgt folglich

$$\boxed{D_*\le\tfrac94 f q-\tfrac94(9x-4)\le\tfrac94 f q-2.}\tag{N3d}$$

Das letzte Zeichen verwendet $9(1-U)-4>8/9$. Der explizite ganzzahlige Reserveverlust von mindestens 2 wird im nächsten Schritt eingesetzt. Insbesondere ist das Rücksetzen der ersten Defizitschranke nicht zirkulär: die erste Abschätzung benutzt lediglich $d_a,d_b\le q/4$, die zweite dann die daraus bewiesene Schranke für die Summe.

**Rollen, strukturierte Zweier.** Nenne die ausgezeichneten Ebenen $X^*,Y^*$. Der gesamte Restüberschuss in jeder ihrer H-Klassen ist höchstens $k-q+D_*+1$. Mit N3d ist er höchstens

$$bq,\qquad b=x-1+\tfrac94 f.\tag{N3e}$$

Dies ist insbesondere eine Schranke für die Zahl aller Zweierflächen in dieser Klasse.

Für die dritte Koordinate $z$ haben mindestens $q-d_{xz}-d_{yz}$ Werte Nachbarn in beiden starken Ebenen. Ein $z$-Wert, bei dem der ausgewählte Punkt zugleich in beiden starken Ebenen liegen könnte, wird vorsorglich entfernt: die **gesamte** Anzahl der $z$-Werte auf der Schnittgeraden $X^*\cap Y^*$ ist nach B3 S4 höchstens $k-q+d_{xy}+2$ (maximale Multiplizität des Projektionswerts $y^*$ in $X^*$). Die übrige Menge $I$ hat damit mindestens $q-D_*-(k-q)-2$ Werte. Für jeden dieser Werte existieren zwei Punkte, einer in $X^*\setminus Y^*$, der andere in $Y^*\setminus X^*$, die sich in beiden Projektionen unterscheiden. Entfernt man alle Werte mit mehr als zwei Punkten, bleiben nach S4a mindestens $2|I|-k$ strukturierte Zweier. Also ist deren Zahl mindestens

$$q-2D_*-3(k-q)-4\ \ge\ q(1-\ell),\qquad \ell=3(x-1)+\tfrac92 f.\tag{N3f}$$

Hier bezahlt die Reserve $-2$ in N3d gerade die vier Einheiten in der Rollenrechnung. Es ist exakt der strukturierte Zweiertyp von Fable Q2 (nicht nur $(m,a,b)=(2,2,2)$). Insbesondere ist kein Fall $T>0$ ausgeschlossen; die Schnittgeradenmultiplikität wird mitgerechnet.

Für $u\le1/100$ ergeben N3a/e/f bereits die alten Aussagen D4 (i)–(iii) mit $E(q)=16/q$, denn §2 zeigt sogar $b\le(7/2)u<5u$, $\ell\le6u<8u$. Die Konzentration, der Restüberschuss und die strukturierten Zweier sind alle nachgewiesen. Damit ist Teilfrage 1 geschlossen.

## 2. Teilfrage 2 — Bereich bis $u=1/27$ (Beweis)

Die vorstehende Rechnung wurde mit $U=1/27$ statt $1/100$ geführt. Alle benötigten numerischen Nebenbedingungen sind einheitlich erfüllt (exakte Endpunktprüfungen siehe §4). Insbesondere:

* L1/L2 liefern den Mittelbereich $[q/2,13q/4]$; der äußere Teil ab $11q/10$ ist ausgeschlossen.
* $r_A\le8,r_H\le1$ für $h=q$ nach N3a, damit N1g/h mit $\sigma=3/4$.
* Die strikte Untergrenze in N3c, $2(1+1/(1-U))+6/q<9/2$, und $(2-U)U<1/12$ gelten an $q=4592$.
* Die Rollenkoeffizienten werden nicht durch getrenntes Abschätzen von $x$ und $f$ vergröbert. Mit $f=1-x+ux$ lauten sie

$$b=\tfrac54(1-x)+\tfrac94ux,\qquad \ell=\tfrac32(1-x)+\tfrac92ux.$$

Beide Ausdrücke sind für $u\le1/27$ fallend in $x$. Ihr Maximum unter N3a liegt deshalb bei $x=1-u$. Das ergibt

$$\boxed{b\le\left(\tfrac72-\tfrac94 u\right)u,\qquad \ell\le\left(6-\tfrac92u\right)u.}\tag{D4′-R}$$

Da $u(7/2+6)<1$, ist die L-Rolle eindeutig; ihr Bestand an strukturierten Zweiern übersteigt den maximalen Restüberschuss einer H-Rolle. Insgesamt:

**D4′ (Beweis zur Gegenlese).** Für $q\ge4592$, $\rho\le1+\varepsilon$ und $0<u=\varepsilon+16/q\le1/27$ mit $\varepsilon>0$ gilt:

1. $(1-u)q\le k\le q/(1-u)\le(1+2u)q$.
2. Genau zwei H-Ebenen, eine in jeder von zwei verschiedenen Klassen, mit beiden Graden mindestens $3q/4$; in jeder H-Klasse Restüberschuss höchstens $\beta_2(u)u q$, $\beta_2(u)=7/2-9u/4$.
3. Mindestens $(1-\beta_3(u)u)q$ strukturierte Zweier in der dritten, eindeutig bestimmten L-Klasse, $\beta_3(u)=6-9u/2$. Jeder besteht aus einem Punkt in $X^*\setminus Y^*$ und einem Punkt in $Y^*\setminus X^*$.

Die stärkeren gemeinsamen Konten N3e/f sind für Teilfrage 3 mitzunehmen. Schon die getrennten Konstanten sind kleiner als die alten 5 und 8; insbesondere bleibt Q2 auch jenseits $1/100$ wirksam. Nicht beansprucht: größtmöglicher Bereich für D4′ oder eine vollständige Klassifikation fast-minimaler Schnitte.

## 3. Teilfrage 3 — Einsetzen in Satz Q (Beweis)

### N4. Fall a mit gemeinsamem Rollenverlust

Verwende Q1/Q2 aus Fable und den abgenommenen Prüfstand. Fall b bleibt $nzh(C)\le6k_C$; kein Versuch, ihn zu ändern. Im guten Schnitt sei $str$ die Anzahl strukturierter Zweier, $\nu$ die Zahl der Nichtsingleton-Ebenen und $t_3$ die Zahl der Punkte auf strukturierten Zweiern, die auch auf einer weiteren Nichtsingleton-Ebene liegen. Der Beweis von Q2a gibt mit den hier neuen Konten

$$zh\ge2str,\qquad t_3\le4bq,\qquad \nu\le q+2+2bq,$$
$$nzh\le3k+\nu-4str+t_3.$$

Die $t_3$-Schranke zählt Punkte auf Restebenen in den beiden H-Klassen: jede Nichtsingleton-Restebene hat $m\le2(m-1)$. Die beiden ausgezeichneten Ebenen sind keine Zweier; die strukturierten Punkte liegen jeweils nur in einer davon. Daher gilt die ursprüngliche Punktrechnung unverändert. Mit N3e/f:

$$\begin{aligned}
zh-nzh &\ge 6str-3k-q-2-6bq\\
&\ge q[2-27(x-1)-\tfrac{81}{2}f]-2\\
&=q[2-\tfrac{27}{2}(1-x)-\tfrac{81}{2}ux]-2.
\end{aligned}\tag{N4a}$$

Die gemeinsame Verwendung desselben $x,f$ vermeidet einen zusätzlichen Fehler durch unabhängige Worst-Case-Wahlen. Minimierung in $x$ (Koeffizient $27/2-81u/2>0$) liefert

$$\boxed{zh-nzh\ge q(2-54u+\tfrac{81}{2}u^2)-2.}\tag{N4b}$$

Dies ersetzt die frühere Verlustgröße $84u$ durch $54u-81u^2/2$. Für Q3 günstiger ist die **direkte** Normierung von N4a nach $k=xq$:

$$zh-nzh\ge\theta(u)k-2,\qquad\boxed{\theta(u)=\tfrac{27}{2}-\tfrac{81}{2}u-\frac{23}{2(1-u)}}.\tag{N4c}$$

Hier ist $-23/(2x)$ minimal bei $x=1-u$. $\theta$ ist fallend; bei $U=1/27$ ist $\theta(U)=3/52>0$. Die alte Koeffizientengrenze $2-84u=0$ bei $1/42$ ist beseitigt, ohne Fall b anzutasten.

### N5. Q3 mit neuem Koeffizienten (Beweis)

Schreibe $K=\sum_C k_C$, $K_b$ und $K_g$ wie Fable. Neutrale Schnitte haben Gewicht null. Für echte Arrays und $K>0$ gelten Q1, die dortige Flächensumme $\sum_{F\in\mathcal N}m_F\le6K/q$, und für die Zahl $N_g$ der aktiven guten Schnitte $N_g\le K_g/((1-u)q)$. Damit

$$6K_b\ge\theta(u)K_g-2N_g-6K/q,$$
$$6(1+1/q)K_b\ge\left[\theta(u)-\frac{6+2/(1-u)}{q}\right]K_g.$$

Ist die rechte Koeffizientenklammer positiv, ergibt Auflösen nach $K_b/K$ einen Nenner $6+\theta(u)-2/((1-u)q)\le6+\theta(u)$. Andernfalls gilt die nachstehende schwächere Schranke ohnehin, da $K_b/K\ge0$. Somit

$$\boxed{\frac{K_b}{K}\ge g(u)-\frac{27}{20q},\qquad g(u)=\frac{\theta(u)}{6+\theta(u)}.}\tag{N5}$$

Denn $(6+2/(1-u))/(6+\theta(u))\le (6+2/(1-U))/6<27/20$. Die Zahl $27/20$ ist eine konservative rationale Wahl, keine Optimierung. $g$ ist positiv, monoton fallend und $g(0)=1/4$, $g(U)=1/105$.

### N6. Q4 und exakte Konstanten (Beweis)

Die abgenommene Q4-Bilanz wird unverändert übernommen:

$$d\ge\frac{(q-1)q^q}{qJ(1-\bar\rho/3)+q+1},\qquad J=\binom{q+2}{2}.$$

D3′ liefert $\rho\ge1-12/q$. Über die Schwellen $\varepsilon\in(0,U-16/q]$ integrieren wir N5 (überschussgewichtetes Mittel wie Fable Q4). Die negative Abweichung von 1 ist höchstens $12/q$; die positive Abweichung wird durch das Integral der Überschussanteile über den Schwellen von $\rho-1$ nach unten abgeschätzt. Damit

$$\begin{aligned}
\bar\rho-1&\ge\int_{16/q}^{U}g(u)\,du-\frac{27U}{20q}-\frac{12}{q}\\
&\ge I_- -\frac{321}{20q}=:a(q),
\end{aligned}$$

wobei $I_-$ eine rationale Untergrenze für $\int_0^U g$ ist. Der abgeschnittene Anfang des Integrals kostet höchstens $(16/q)/4=4/q$. Die Prüfung benutzt einen rechten Riemann-Summenwert mit 10000 Teilintervallen, dessen Summanden einzeln auf das Raster $10^{-14}$ nach unten gerundet sind. Wegen der Monotonie ist dies eine **zertifizierte** Untergrenze ohne numerische Integrationsannahme:

$$I_-=\frac{8825611324222603}{1687500000000000000}\ge0.005229991895.$$

Die Richtung der letzten Ungleichung bezeichnet nur die abgeschnittene Dezimaldarstellung der exakten rationalen Untergrenze. $a(q)$ ist monoton wachsend und bereits bei 4592 positiv. Auch $16/q<U$ gilt dort.

Für $q\ge Q\ge4592$ folgt aus Q4s vereinfachter Formel

$$\boxed{c_{\mathrm{Q4}}(Q)=\frac{1-1/Q}{1/3-a(Q)/6+3/Q}.}\tag{N6a}$$

Die tatsächlich aus der Q4-Bilanz folgende, etwas stärkere Konstante behält den exakten Nenner:

$$\boxed{c_{\mathrm{ex}}(Q)=\frac{1-1/Q}{(1/3-a(Q)/6)(1+3/Q+2/Q^2)+(Q+1)/Q^3}.}\tag{N6b}$$

Beweis der Uniformität: $a(q)$ wächst, $1/3-a(q)/6$ bleibt positiv, $1+3/q+2/q^2$ und $(q+1)/q^3$ fallen, und der Zähler $1-1/q$ wächst. Daher ist der Quotient monoton wachsend. N6a folgt durch den gröberen Nenner wie in Fable; N6b verändert keine lokale oder globale Kombinatorik. Beide sind gültige Untergrenzen für $\Delta/q^{q-2}$ an allen ganzzahligen $q\ge Q$.

| $Q$ | $a(Q)$ mindestens | $c_{\mathrm{Q4}}(Q)$ mindestens | $c_{\mathrm{ex}}(Q)$ mindestens |
|---:|---:|---:|---:|
| $10^4$ | 0.003624991895 | 3.002439 | 3.004245 |
| $10^5$ | 0.005069491895 | 3.007322 | 3.007503 |
| $10^6$ | 0.005213941895 | 3.007811 | 3.007829 |
| $10^8$ | 0.005229831395 | 3.007865 | 3.007865 |
| $Q\to\infty$ | 0.005229991895 | 3.007865 | 3.007865 |

Alle Dezimalwerte sind abgeschnittene rationale Werte (keine kaufmännische Rundung). Die kleinste Schwelle mit $c_{\mathrm{Q4}}(Q)>3$ in N6a ist exakt $6893$, denn die Bedingung lautet $I_- Q>20+321/20$; bei 6892 ist sie falsch. Mit N6b ist die kleinste Schwelle dieser Rechnung **4598** (exakter Vergleich bei 4597 und 4598, monotoner Quotient, $Q\ge4592$). Dies ist die kleinste Schwelle **der hier zertifizierten Formel**, nicht eine Behauptung über die wirkliche kleinste $q$-Schwelle für $\Delta>3q^{q-2}$ oder eine global optimierte Konstantenrechnung. N6b liegt bei $Q=4598$ strikt über 3, auch wenn sechs Dezimalstellen nach unten abgeschnitten nur 3.000000 ergeben.

Damit ist sowohl die im Auftrag genannte alte Schranke 3.0075 der konkreten Methode als auch die Schwelle im Zielbereich übertroffen bzw. unterschritten. Satz Q mit Faktor 6 allein erreicht hier nicht 3.01. Eine Verbesserung durch den parallelen Auftrag M wird nicht vorweggenommen.

## 4. Prüfpflicht — eigenständige exakte Rechnung

**Status: Beweis (symbolische Prüfung und ausgeführte exakte Kontrollrechnung; keine vollständige Enumeration aller großen Profile).**

Die Profildefinitionen sind die aus D §5. Für $S_2$ gelten $k=q-2$, $\rho=1$, zwei starke Ebenen mit je $q-1$ Punkten, null Restüberschuss und $q-2$ strukturierte Zweier. Für $S_3(q)$ gelten $k=q-1$, $\rho=1+(q-4)/(q(q+2))$, zwei volle starke Ebenen, null Restüberschuss, $q-1$ strukturierte Zweier und genau eine HH-Kirsche. Für $q=3$ ist $\rho(S_3)=14/15$, womit die Fassung von D3′ mit expliziter Schwelle verträglich ist. $S_0$ ist neutral und wird nicht normiert. $S_1$ hat $\rho=2$, Muster (6) hat $\rho=2-4/q+3/(q+2)$ und K2 hat $\rho=3q/(q+2)$: bei $q\ge4592$ sind diese nicht gut. D3′ gilt an ihnen direkt, D4′ ist dort nicht anwendbar. Die offenen Kantenkonten werden an allen Mustern bei kleinen $q$ unabhängig aus Punktlisten nachgezählt.

Dazu werden $S_2$, $S_3(q)$ und eine deterministisch gestörte Variante von $S_2$ auch bei großen $q$ als Punktmengen konstruiert (4592, 4600, 6893, 10000), nicht nur symbolisch eingesetzt. Die Projektionen werden als Graphkantenmengen gezählt. Dreiecke zählen wir über Schnittmengen der Adjazenzmengen: jede Dreieckskante zählt ein Dreieck einmal, also insgesamt dreimal. $T$ ist Dreieckszahl minus Punktzahl. Die Q2-Kirschen und die strukturierten Zweier werden direkt an den Punktlisten gezählt. An guten Schnitten werden jeweils eine kleine zulässige Toleranz und die volle Randtoleranz geprüft. K2 wird bei großen $q$ nur mit seiner exakt bekannten Formel getestet (das vollständige Profil hätte $q^2$ Punkte); die kleinen K2-Instanzen sind tatsächlich ausgezählt. Alle 40 aktiven vorgeschriebenen kleinen Profilinstanzen und 488 weitere aktive kleine Testfälle werden durch die neue Vorbilanz N1f geprüft, die bezahlte Bilanz N1g/h jeweils unter ihrer Voraussetzung. Die kleinen Zusatztests bestehen aus allen lochfreien 2-Würfelmengen mit $k>0$ und aus 300 deterministisch erzeugten, lochfreien kleinen Profilen (gegebenenfalls mit $k=0$).

Die einheitlichen rationalen Parameterabschätzungen werden am Endpunkt $q=4592$ geprüft; alle verwendeten Ungleichungen werden für größeres $q$ monoton leichter. Die Prüfungen ersetzen nicht den allgemeinen Beweis N1–N6. Die Konstantenrechnung benutzt nur `Fraction` und Ganzzahlarithmetik, insbesondere keine Fließkommaentscheidungen. Die beiden Schwellen beziehen sich auf das gewählte Riemann-Zertifikat und die jeweilige Bilanzformel.

### 4.1 Code (eigener, ausgeführt; Python-Standardbibliothek)

```python
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict, Counter
from random import Random

U=F(1,27); QMIN=4592

def patterns(q, dense=True):
    R=range(q)
    yield 'S0',{(a,a,a) for a in R}
    yield 'S1',{(0,b,b) for b in R}|{(a,a,a) for a in R if a}
    yield 'S2',{(0,b,b) for b in R if b}|{(a,0,(a+1)%q) for a in R if a}
    yield 'S6',{(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in R if a}
    yield 'S3',{(0,b,b) for b in R}|{(a,0,a) for a in R if a}
    if dense: yield 'K2',{(a,b,(-a-b)%q) for a,b in product(R,repeat=2)}

def data(q,S):
    adj=defaultdict(set); m=Counter(); rows=[]; planes=defaultdict(list)
    for w in S:
        row=tuple(enumerate(w)); rows.append(row)
        for v in row: m[v]+=1; planes[v].append(w)
        for v,w2 in combinations(row,2): adj[v].add(w2); adj[w2].add(v)
    assert len(m)==3*q
    deg={v:tuple(sum(w[0]==j for w in adj[v]) for j in range(3) if j!=v[0]) for v in m}
    edges=[(v,w) for v in m for w in adj[v] if v[0]<w[0]]
    X=sum(a*b-m[v] for v,(a,b) in deg.items()); k=len(S)-q
    # Every projected triangle is counted three times by its edges.
    triangles=sum(len(adj[v]&adj[w]) for v,w in edges)
    assert triangles%3==0
    T=triangles//3-len(S); W=X-3*T
    assert 0<=T<=q*k and 0<=W<=X<=3*q*k
    rho=F(3*q*k-X,q*k)+F(3*T,(q+2)*k) if k else None
    if k: assert W<=3*k*(k+1) and 2*W<=3*q*(q+k)
    return rows,adj,m,deg,edges,planes,k,X,W,T,rho

def bound(q,S,d,h):
    rows,adj,m,deg,edges,planes,k,X,W,T,rho=d; s=len(S)
    A={v for v,(a,b) in deg.items() if 8*min(a,b)>=h}
    H={v for v,(a,b) in deg.items() if 4*min(a,b)>=3*h}; M=A-H
    B=set(m)-A
    RA=max(sum(v[0]==i for v in A) for i in range(3))
    RH=max(sum(v[0]==i for v in H) for i in range(3))
    counts=Counter(sum(v in A for v in row) for row in rows)
    EAA=sum(v in A and w in A for v,w in edges)
    EHH=sum(v in H and w in H for v,w in edges)
    EAB=sum((v in A)!=(w in A) for v,w in edges)
    R=2*(counts[1]+counts[2])-EAB; assert R>=0
    DM=sum(sum(deg[v]) for v in M)
    FH=sum(F(h,2)*(a+b)-a*b for v,(a,b) in deg.items() if v in H)
    FM=sum(F(h,2)*(a+b)-a*b for v,(a,b) in deg.items() if v in M)
    BA=sum(len(adj[v]&A)**2 for v in B); BH=sum(len(adj[v]&H)**2 for v in B)
    Pweak=sum(deg[v][0]*deg[v][1] for v in B)
    assert Pweak<=BA+F(h,8)*(6*counts[0]+R)
    assert BA<=BH+(2*RA+2*RH)*DM
    assert h*(EAA-EHH)<=8*RA*DM and FM>=F(h,14)*DM
    assert BH<=4*RH*s
    pre=h*s+h*EAA+BA-3*s-FH-FM-F(h,4)*counts[0]-F(3*h,8)*R-h*counts[3]
    assert X<=pre
    slack=FH+F(h,4)*counts[0]+F(3*h,8)*R+h*counts[3]
    if h>=14*(10*RA+2*RH):
        assert X<=h*s+h*EHH+BH-3*s-slack
    if h>=56*(10*RA+2*RH):
        slack+=3*FM/4
        assert X<=h*s+h*EHH+BH-3*s-slack
        assert X<=sum(deg[v][0]*deg[v][1] for v in H)+BH-3*s+F(28,3)*slack
    return H,RH,RA,FH,slack

def good(q,S,d,eps):
    rows,adj,m,deg,edges,planes,k,X,W,T,rho=d
    u=eps+F(16,q); x=F(k,q); assert 0<eps and u<=U and rho<=1+eps
    H,RH,RA,FH,slack=bound(q,S,d,q)
    assert 1-u<=x<=1/(1-u) and x<=1+2*u
    assert len(H)==2 and RH==1 and RA<=8
    f=1-x+u*x
    assert slack<=f*q*q-(9*x-4)*q
    Dstar=sum(2*q-sum(deg[v]) for v in H)
    assert Dstar<=F(8,3)*f*q
    assert Dstar<=F(9,4)*f*q-2
    (v,w)=sorted(H); L=3-v[0]-w[0]
    rest=[sum(m[z]-1 for z in m if z[0]==y[0] and z!=y) for y in H]
    strct=0
    for z,pts in planes.items():
        if z[0]!=L or len(pts)!=2: continue
        p1,p2=pts
        def hit(p,y):return p[y[0]]==y[1]
        if ((hit(p1,v) and not hit(p1,w) and hit(p2,w) and not hit(p2,v)) or
            (hit(p2,v) and not hit(p2,w) and hit(p1,w) and not hit(p1,v))):strct+=1
    assert max(rest)<=q*(x-1+F(9,4)*f)
    assert strct>=q*(1-3*(x-1)-F(9,2)*f)
    assert max(rest)<=q*u*(F(7,2)-F(9,4)*u)
    assert strct>=q*(1-u*(6-F(9,2)*u))
    zh=nzh=0
    for row in rows:
        for a,b in combinations(row,2):
            if m[a]<2 or m[b]<2: continue
            if (m[a]==2 and b in H) or (m[b]==2 and a in H):zh+=1
            else:nzh+=1
    assert zh-nzh>=q*(2-F(27,2)*(1-x)-F(81,2)*u*x)-2
    assert zh-nzh>=q*(2-54*u+F(81,2)*u*u)-2
    assert zh-nzh>=k*(F(27,2)-F(81,2)*u-F(23,2)/(1-u))-2
    return max(rest),strct,zh,nzh

nsmall=0
for q in (3,4,5,8,16,24,32,64):
    out={}
    for name,S in patterns(q):
        d=data(q,S); k,X,W,T,rho=d[-5:]
        if k:
            bound(q,S,d,min(q,k+1)); bound(q,S,d,q)
            nsmall+=1
        out[name]=str(rho)
    print('q',q,'rho',out)
    if q==3:assert out['S3']=='14/15'
# all hole-free 2-cubes, plus random lochfreie 3..8 profiles
cnt=0
for mask in range(1,256):
    q=2; S={w for i,w in enumerate(product(range(q),repeat=3)) if mask>>i&1}
    if any(len({w[j] for w in S})!=q for j in range(3)):continue
    d=data(q,S); k=d[-5]
    if k: bound(q,S,d,min(q,k+1)); bound(q,S,d,q); cnt+=1
rng=Random(20261209)
for i in range(300):
    q=rng.randrange(3,9); S={(a,a,a) for a in range(q)}
    S.update(tuple(rng.randrange(q) for _ in range(3)) for _ in range(rng.randrange(1,q*q+1)))
    d=data(q,S); k=d[-5]
    if k: bound(q,S,d,min(q,k+1)); bound(q,S,d,q); cnt+=1
print('small pattern active',nsmall,'extra active',cnt)

for q in (4592,4600,6893,10000):
    P=dict(patterns(q,False)); S2=P['S2']
    P['S2+perturb']=S2|{(1+i,1+i,(2*i+1)%q) for i in range(q//300)}
    for name,S in P.items():
        d=data(q,S); k,X,W,T,rho=d[-5:]
        if not k: continue
        assert rho>=1-F(12,q)
        if F(q,2)<=k<=F(13*q,4):
            bound(q,S,d,min(q,k+1))
        eps=max(F(1,q),rho-1+F(1,q))
        if eps+F(16,q)<=U:
            res=good(q,S,d,eps)
            good(q,S,d,U-F(16,q))
            print('large',q,name,'rho',str(rho),'rest,str,zh,nzh',res)
        else: print('large',q,name,'rho',str(rho),'not good')
    # K2 symbolic (small instances independently counted above)
    assert F(3*q,q+2)>=1-F(12,q) and F(3*q,q+2)>1+U

# uniform estimates, exact endpoint calculations
q=QMIN
assert F(2)-U-F(6,q)>F(3,2)+F(3,q)
assert F(3,2)/(F(1,2)-U-F(6,q))<=F(13,4)
assert F(13*q,4)/(F(q,8)-1)<27 and F(13*q,4)/(F(3*q,4)-1)<5
assert F(8)*F(q,2)/(F(q,2)-7)<9 and F(4)*F(q,2)/(F(3*q,2)-1)<2
assert q>=14*(10*26+2*4) and F(q,2)>=14*(10*8+2) and q>=56*(10*8+2)
assert 1+F(10,11)+F(74,q)<2-U-F(6,q)
assert F(11*q,10)<2*(F(3*q,4)-1)
assert F(9)+F(6,q)<=10 and 1/(1-U)<=1+2*U
assert q/(1-U)/(F(q,8)-1)<9
assert 9*(1-U)-4>=F(8,9)
assert (2-U)*(1-U)-F(1+1/(1-U),q)-F(28,3)*(2-U)*U>1
assert 2*(1+1/(1-U))+F(6,q)<F(9,2)
assert U*(F(7,2)+6)<1
assert (2-U)*U<=F(1,12)
assert 2-54*U+F(81,2)*U*U>0
assert (6+2/(1-U))/6<F(27,20)
print('uniform rational inequalities OK')

def theta(u):return F(27,2)-F(81,2)*u-F(23,2)/(1-u)
def g(u):return theta(u)/(6+theta(u))
N=10000; scale=10**14
I=U*F(sum((g(U*F(i,N))*scale).__floor__() for i in range(1,N+1)),N*scale)
assert g(U)>0 and g(F(0))==F(1,4)
B=16+F(27,20)*U

def a(Q):return I-B/Q
def c(Q):
    assert Q>=QMIN and F(16,Q)<U and a(Q)>0
    return (1-F(1,Q))/(F(1,3)-a(Q)/6+F(3,Q))
def c_exact(Q):
    assert Q>=QMIN and a(Q)>0
    return (1-F(1,Q))/((F(1,3)-a(Q)/6)*(1+F(3,Q)+F(2,Q*Q))+F(Q+1,Q**3))
def down(v,d=6):
    z=(v*10**d).__floor__(); return f'{z//10**d}.{z%10**d:0{d}d}'
print('I lower exact',I,'I lower decimal',down(I,12),'theta(U)',theta(U))
for Q in (10**4,10**5,10**6,10**8):
    print('Q',Q,'a lower',down(a(Q),12),'c lower',down(c(Q)),'c exact-den lower',down(c_exact(Q)))
Qstar=max(QMIN,((20+B)/I).__floor__()+1)
assert c(Qstar)>3 and c(Qstar-1)<=3
print('Qstar',Qstar,'c(Qstar-1)>3',c(Qstar-1)>3,'c(Qstar)>3',c(Qstar)>3)
Qex=next(Q for Q in range(QMIN,Qstar+1) if c_exact(Q)>3)
assert Qex==QMIN or c_exact(Qex-1)<=3
print('Q exact-den',Qex,'previous >3',c_exact(Qex-1)>3,'current >3',c_exact(Qex)>3)
print('asymptotic lower',down(1/(F(1,3)-I/6)))

```

### 4.2 Tatsächlicher Rohoutput

```text
q 3 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '19/15', 'S3': '14/15', 'K2': '9/5'}
q 4 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '3/2', 'S3': '1', 'K2': '2'}
q 5 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '57/35', 'S3': '36/35', 'K2': '15/7'}
q 8 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '9/5', 'S3': '21/20', 'K2': '12/5'}
q 16 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '23/12', 'S3': '25/24', 'K2': '8/3'}
q 24 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '76/39', 'S3': '161/156', 'K2': '36/13'}
q 32 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '267/136', 'S3': '279/272', 'K2': '48/17'}
q 64 rho {'S0': 'None', 'S1': '2', 'S2': '1', 'S6': '349/176', 'S3': '357/352', 'K2': '32/11'}
small pattern active 40 extra active 488
large 4592 S1 rho 2 not good
large 4592 S2 rho 1 rest,str,zh,nzh (0, 4590, 9180, 0)
large 4592 S6 rho 5273337/2636956 not good
large 4592 S3 rho 5275059/5273912 rest,str,zh,nzh (0, 4591, 9182, 1)
large 4592 S2+perturb rho 48889099843/48572729520 rest,str,zh,nzh (15, 4576, 9183, 103)
large 4600 S1 rho 2 not good
large 4600 S2 rho 1 rest,str,zh,nzh (0, 4598, 9196, 0)
large 4600 S6 rho 881954/441025 not good
large 4600 S3 rho 1764483/1764100 rest,str,zh,nzh (0, 4599, 9198, 1)
large 4600 S2+perturb rho 16381411097/16275586600 rest,str,zh,nzh (15, 4584, 9199, 103)
large 6893 S1 rho 2 not good
large 6893 S2 rho 1 rest,str,zh,nzh (0, 6891, 13782, 0)
large 6893 S6 rho 95047569/47527235 not good
large 6893 S3 rho 47534124/47527235 rest,str,zh,nzh (0, 6892, 13784, 1)
large 6893 S2+perturb rho 330646684059/328555775555 rest,str,zh,nzh (22, 6870, 13785, 152)
large 10000 S1 rho 2 not good
large 10000 S2 rho 1 rest,str,zh,nzh (0, 9998, 19996, 0)
large 10000 S6 rho 8334583/4167500 not good
large 10000 S3 rho 8335833/8335000 rest,str,zh,nzh (0, 9999, 19998, 1)
large 10000 S2+perturb rho 168316883249/167216770000 rest,str,zh,nzh (33, 9966, 19999, 229)
uniform rational inequalities OK
I lower exact 8825611324222603/1687500000000000000 I lower decimal 0.005229991895 theta(U) 3/52
Q 10000 a lower 0.003624991895 c lower 3.002439 c exact-den lower 3.004245
Q 100000 a lower 0.005069491895 c lower 3.007322 c exact-den lower 3.007503
Q 1000000 a lower 0.005213941895 c lower 3.007811 c exact-den lower 3.007829
Q 100000000 a lower 0.005229831395 c lower 3.007865 c exact-den lower 3.007865
Qstar 6893 c(Qstar-1)>3 False c(Qstar)>3 True
Q exact-den 4598 previous >3 False current >3 True
asymptotic lower 3.007865
```

## 5. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Ein Durchgang abgeschlossen, alle drei Teilfragen in der verlangten Reihenfolge entschieden. Keine weitere Optimierung, keine Bearbeitung von Q2 Fall b. Die ursprüngliche Wurzelschwelle wird nicht bloß anders gewählt, sondern durch N1c/N1f ganz ersetzt. Dies ist der neue Hebel. Die weitergehende Aussage ist nicht die exakte lokale Minimalquote, sondern eine explizite gleichmäßige Fehlerrate und eine stabile Rollenstruktur. Die neuen Beweise sind zur unabhängigen Gegenlese bestimmt; der Repo-Status bleibt unverändert. Gegenleseschwerpunkte: (1) N1c, insbesondere $R_v$ und die Lipschitz-Abschätzung für schwache Produkte; (2) die Finanzierung N1d/N1g und Zusatz N1h; (3) die Reserve und das Rücksetzen in N3d; (4) die Schnittgeradenentfernung N3f und der gemeinsame $x,f$-Verlust N4a; (5) die uniforme Normierung N5/N6. Der Test an großen K2-Profilen war symbolisch, nicht als explizite $q^2$-Punktliste. Die angegebenen Schwellen sind nicht optimiert über alle möglichen Stabilitätsbeweise oder feinere Integrationszertifikate. Die Marke 3.01 bleibt offen.

**Neues $E(q)=16/q$, $\widehat e'(q)=12/q$ (beide für $q\ge4592$), $u_{\max}=1/27$; mit Satz Q und unverändertem Faktor 6 gilt $c=3.007503$ ab $q_0=10^5$ (exakter Q4-Nenner), die zertifizierte Schwelle für $c>3$ ist 4598 bzw. 6893 mit der gröberen Q4-Formel.**
