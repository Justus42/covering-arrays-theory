# Stand der Forschung zu $CAN(t,t+2,v)$ bei $t=v$ und zum Überschuss $\Delta=CAN(t,t+2,v)-v^t$

Deep Research vom 8. Dezember 2026 – Markdown-Export des Forschungsberichts.

**Exporthinweis:** Der folgende Bericht gibt die Ergebnisse der Deep-Research-Sitzung wieder. Die internen Quellenverweise wurden durch gewöhnliche Markdown-Links bzw. DOI-Links ersetzt. Es wurde keine neue Volltextrecherche durchgeführt. Die bibliographischen und mathematischen Verifikationsangaben stammen aus dem ursprünglichen Bericht. Die beim Export erkannte wesentliche Lücke ist im folgenden Vorbehalt dokumentiert; die ursprünglichen Schlussfolgerungen sind insoweit nicht belastbar.

## Vorbehalt beim Export (wichtig für eine Neuheitsbewertung)

Bei einer Neuheitsbewertung muss man auch die unmittelbaren Folgerungen aus den gefundenen Schranken prüfen. Nach der Spalten-Sektionsungleichung gilt für $2\le s\le t$:

$$CAN(t,t+2,q)\ge q^{t-s}CAN(s,s+2,q).$$

Beweis: Fixiere die Werte in $t-s$ Spalten. Jede der $q^{t-s}$ Sektionen muss nach Löschen der fixierten Spalten ein $CA(N_a;s,s+2,q)$ sein. Summation über die disjunkten Sektionen liefert die Behauptung.

Das allein hebt eine Schranke für $CAN(2,4,q)$ an; die im Recherchematerial genannte Schranke $CAN(2,q+2,q)\ge q^2+3$ für $q\ge8$ lässt sich **nicht** so auf $CAN(q,q+2,q)$ übertragen, weil beim Schnitt die verbleibende Spaltenzahl vier beträgt, nicht $q+2$. Analog lässt sich Theorem 8.1 für $CAN(3,q+2,q)$ nicht direkt anheben. Eine Übertragung erfordert zusätzliche Argumente oder Schranken im passenden Spaltenregime.

Eine Lücke im ursprünglichen Bericht ist die fehlende systematische Auswertung der übrigen dort gefundenen allgemeinen OA-Nichtexistenzbedingungen und einschlägiger allgemeiner CA-Untergrenzen; der Bericht belegt keine Vollständigkeit der Literatur. Insbesondere wäre für ein Neuheitsgutachten eine Prüfung aller anwendbaren publizierten Ungleichungen und ihrer Kombinationen erforderlich. Ferner ist die Behauptung, die Schichtfärbung mit $d+1$ Farben sei für **Vertex**-Polychromasie stets maximal, vor Verwendung anhand der richtigen Färbungsdefinition zu prüfen. Der Bericht ist als Recherchematerial, nicht als abschließendes Neuheitsgutachten zu behandeln.

Bei Alon–Krech–Szabó ist der Vorname von Krech in den gefundenen Verlagsmetadaten **Anja**, nicht Michael wie im ursprünglichen Bericht. Dies wurde im Export korrigiert.

---

## Kurzfazit

Für die Diagonale $t=v=q$ ist die veröffentlichte allgemeine Information überraschend dünn. Der im ursprünglichen Bericht als universell verifiziert bezeichnete Unterbound ist

$$CAN(q,q+2,q)\ge q^q+1,\qquad\text{also}\qquad\Delta\ge1.$$

Er ist eine direkte Folge der Bush-Schranke für Orthogonal Arrays vom Index 1; Colbourn–Kéri–Rivas Soriano–Schlage-Puchta führen ihn ausdrücklich in der Form $CAN(s,s+2,q)\ge q^s+1$ für $s\ge q$ auf. [CKRS, Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7); [Bush](https://doi.org/10.1214/aoms/1177729387). Damit liegt diese publizierte allgemeine Untergrenze auf der Diagonale um den Faktor $q^{q-2}$ unter einer gewünschten Aussage

$$\Delta\ge (3+\eta)q^{q-2}.$$

Die Recherche hat **keinen publizierten Satz gefunden**, der für wachsendes $q$ auf der Diagonale $t=q$ einen Lower Bound $\Delta=\Omega(q^{q-2})$ liefert, geschweige denn mit Konstante $>3$. Ebenso wurde **keine verifizierte Konstruktion gefunden, die auf der Diagonale $t=q$ einen Überschuss $\Delta=o(q^{q-1})$ erzielt**. Die gefundenen allgemeinen algebraischen oberen Schranken für den Exzess haben dort vielmehr die Größenordnung $\Theta(q^q)$, also um einen Faktor $\Theta(q)$ mehr als $q^{q-1}$. [CKRS, Lemma 3.3](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7).

Der Sonderfall $q=2$ ist dagegen exakt gelöst:

$$CAN(t,t+2,2)=\left\lfloor\frac{2^{t+2}}3\right\rfloor=\left\lfloor\frac43\,2^t\right\rfloor.$$

Dies ist äquivalent zum Satz von Johnson–Entringer über die größte $C_4$-freie induzierte Teilmenge des binären Würfels. [Johnson–Entringer](https://www.sciencedirect.com/science/article/pii/0095895689900543); [Johnson–Talbot](https://arxiv.org/pdf/0904.1479). Für $t=q=2$ ergibt sich $CAN(2,4,2)=5$, also $\Delta=1$, was schwächer ist als $(3+\eta)2^0$ für jedes $\eta>0$.

Die eng verwandte Vertex-Turán-Literatur für den **binären** Würfel ist wesentlich weiter entwickelt: Für das Treffen aller zweidimensionalen Unterwürfel ist die asymptotische Dichte exakt $1/3$; es existieren außerdem lokale Stabilitätssätze. Für höhere Dimensionen $d$ sind allgemeine Bounds und neue exponentiell kleine Konstruktionen bekannt. Diese Resultate sind aber für $q>2$ nicht unmittelbar auf die hier benötigten vollständigen $q\times q$-Flächen in $[q]^n$ übertragbar. [Ellis–Ivan–Leader](https://doi.org/10.1112/blms.13171); [Johnson–Talbot](https://arxiv.org/pdf/0904.1479).

## Direkte Übersetzung in ein Hitting-Set-Problem

Eine $CA(N;t,t+2,q)$ kann als Menge $C\subseteq[q]^{t+2}$ von Zeilen betrachtet werden. Für jede Wahl von $t$ Koordinaten und jedes Wort auf diesen Koordinaten müssen die übrigen zwei Koordinaten wenigstens einmal ergänzt werden. Äquivalent muss $C$ jede achsenparallele zweidimensionale Fläche

$$\{x\in[q]^{t+2}:x_i=a_i\text{ für alle }i\in I\},\qquad |I|=t,$$

treffen. Jede solche Fläche hat $q^2$ Punkte. Diese Äquivalenz folgt unmittelbar aus der Definition eines Covering Arrays; sie ist hier eine **Deduktion aus den Definitionen**, kein separat zitierter Satz. Die Standarddefinition von $CAN(t,k,v)$ ist beispielsweise bei [Izquierdo-Márquez–Torres-Jiménez](https://www.sciencedirect.com/science/article/pii/S0096300319300864) explizit angegeben.

Damit ist

$$CAN(t,t+2,q)=\tau(\{\text{achsenparallele }q\times q\text{-Flächen in }[q]^{t+2}\}),$$

also die minimale Größe eines Vertex-Hitting-Sets für alle zweidimensionalen Koordinatenflächen. Das Komplement ist die größtmögliche Teilmenge von $[q]^{t+2}$, die **keine vollständige** solche Fläche enthält.

Für die Forschungsfrage liegt $t=q$, also genau der nichtstandardmäßige Bereich

$$n=q+2,\qquad\text{Alphabetgröße}=q,$$

in dem **Dimension und Alphabet gleichzeitig wachsen**. Das ist wichtig: Die klassische Vertex-Turán-Literatur fixiert meist den verbotenen Würfel $Q_d$ und lässt die binäre Umgebungsdimension $n\to\infty$; asymptotische Sätze aus diesem Regime beantworten die Covering-Array-Frage daher nicht direkt. [Ellis–Ivan–Leader](https://doi.org/10.1112/blms.13171).

Ein weiteres nützliches Reformulieren betrifft den Überschuss. In jeder Projektion auf $t$ Spalten müssen genau $q^t$ verschiedene Wörter auftreten. Bei $N=q^t+\Delta$ entstehen deshalb in **jeder** $t$-Spalten-Projektion insgesamt genau $\Delta$ zusätzliche Vorkommen über die erste Vorkommensschicht hinaus. Das macht $\Delta$ zu einem global gekoppelten „Defektbudget“ über $\binom{t+2}{t}=\binom{t+2}{2}$ Projektionen. Auch dies ist eine direkte Zähl-Deduktion, kein Literaturtheorem.

## Verifizierte Bounds für $CAN(t,t+2,v)$ und nahe Parameter

Die folgende Tabelle enthält die für die Frage direkt relevanten veröffentlichten Sätze, die laut ursprünglichem Recherchebericht auf Satz- oder Formel-Ebene verifiziert wurden. „Vergleich“ bezieht sich stets auf

$$\Delta\stackrel{?}{\ge}(3+\eta)q^{q-2}$$

bei $t=q$, mit festem $\eta>0$, sofern der Satz überhaupt auf $t=q$ anwendbar ist.

| Quelle und Aussage | Parameterrestriktionen | Bei $t=q$ | Größenordnung / Vergleich |
|---|---|---|---|
| **K. A. Bush**, “Orthogonal Arrays of Index Unity”, *Ann. Math. Statist.* 23 (1952), 426–434. [DOI 10.1214/aoms/1177729387](https://doi.org/10.1214/aoms/1177729387). Bush begrenzt die Zahl der Spalten eines OA vom Index 1. In der CA-Sprache wird daraus ausdrücklich $CAN(s,s+2,q)\ge q^s+1$ für $s\ge q$. [CKRS](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7) | alle $q\ge2$, $s\ge q$; keine Primzahlpotenzannahme für die Nichtexistenzschranke | **Ja:** $CAN(q,q+2,q)\ge q^q+1$ | $\Delta\ge1$. **Asymptotisch viel schwächer** als $(3+\eta)q^{q-2}$. |
| **K. A. Johnson, R. C. Entringer**, “Largest induced subgraphs of the n-cube that contain no 4-cycles”, *JCT B* 46(3) (1989), 346–355. [DOI 10.1016/0095-8956(89)90054-3](https://doi.org/10.1016/0095-8956(89)90054-3). Sie bestimmen die größte induzierte $C_4$-freie Vertexmenge im $n$-Würfel exakt; in CA-Notation folgt $CAN(t,t+2,2)=\lfloor2^{t+2}/3\rfloor$. | Alphabet $q=2$, alle $t\ge1$ | nur für $t=q=2$ auf der Diagonale | Bei $q=2$: $\Delta=1$. **Schwächer** als Zielschranke für jedes $\eta>0$. Für wachsendes $q$ nicht anwendbar. |
| **C. J. Colbourn, G. Kéri, P. P. Rivas Soriano, J.-C. Schlage-Puchta**, “Covering and radius-covering arrays: Constructions and classification”, *Discrete Appl. Math.* 158 (2010), 1158–1180. [DOI 10.1016/j.dam.2010.03.008](https://doi.org/10.1016/j.dam.2010.03.008). Lemma 3.3: $CAN(s,q+2,q)\le q^s+(q-1)q^{s-1}-q^{s-2}$. [Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7) | $q$ Primzahlpotenz, $2\le s\le q$ | **Ja**, bei $s=q$ | $\Delta\le(q^2-q-1)q^{q-2}=\Theta(q^q)$ (Größenordnung der rechten Seite). Kein Widerspruch zum Ziel-Lower-Bound; als Upper Bound sehr weit davon entfernt. **Nicht** $o(q^{q-1})$. |
| Derselbe Artikel, Theorem 3.2: $CAN(s+1,n+1,q)\le CAN(s+1,n,q)+q(q-1)CAN(s-1,n-1,q)$. [Volltext](https://www.academia.edu/98391713/Covering_and_radius_covering_arrays_Constructions_and_classification) | allgemein, bei definierten Parametern | über Rekursion anwendbar | Generische Juxtaposition; ohne zusätzliche Struktur typischerweise zu groß, um auf der Diagonale einen Überschuss $o(q^{q-1})$ zu liefern. |
| Derselbe Artikel, Theorem 8.1: $CAN(3,q+2,q)\ge q^3+b(q)$, wobei $b(3)=6$, $b(5)=10$, $b(7)=b(9)=11$, $b(q)=12$ für ungerade $q\ge11$. [Verlags-PDF](https://www.sciencedirect.com/science/article/pii/S0166218X10001022/pdf#page=22) | $t=3$, ungerades $q$ in den angegebenen Fällen | nur bei $q=t=3$ | Für $q=3$: $\Delta\ge6$, während das Ziel $>9$ verlangt. **Schwächer.** Für $q\to\infty$ ist $t$ fix und daher nicht diagonal. |
| Derselbe Artikel gibt als konkrete Konstruktion $CA(340;4,6,4)$, also $CAN(4,6,4)\le340$. [Volltext](https://www.academia.edu/98391713/Covering_and_radius_covering_arrays_Constructions_and_classification) | spezieller Fall | **Ja**, $q=t=4$ | $\Delta\le84$. Das ist nur ein einzelner Wert, **keine asymptotische Familie** und daher nicht als $\Delta=o(q^{q-1})$ zu werten. |
| **I. Izquierdo-Márquez, J. Torres-Jiménez**, “New covering array numbers”, *Applied Mathematics and Computation* 353 (2019), 134–146. [DOI 10.1016/j.amc.2019.01.069](https://doi.org/10.1016/j.amc.2019.01.069). Satz 1 zerlegt jede $CA(N;t+1,k+1,v)$ nach einer Spalte in $v$ Arrays $CA(N_i;t,k,v)$ mit $\sum_i N_i=N$. [Artikel](https://www.sciencedirect.com/science/article/pii/S0096300319300864) | allgemein | methodisch ja | Kein neuer asymptotischer Diagonalbound, aber eine wichtige strukturelle Reduktion für Lower-Bound-Beweise. |
| Derselbe Artikel bestimmt u.a. exakt $CAN(4,13,2)=32$, $CAN(5,8,2)=52$, $CAN(5,9,2)=54$, $CAN(5,14,2)=64$, $CAN(6,15,2)=128$, $CAN(7,16,2)=256$. | binär, einzelne Parameter | nicht $t=q$ | Nützlich für kleine additive Spaltenabstände bzw. Juxtaposition, aber nicht für wachsendes $q=t$. |

Für $k=t$ und $k=t+1$ ist die Situation trivial bzw. OA-artig: $CAN(t,t,v)=v^t$, und ein Index-1-OA mit $t+1$ Spalten lässt sich etwa über eine Gruppenoperation konstruieren. Der erste systematisch nichttriviale additive Spaltenüberschuss ist daher tatsächlich $+2$. Bushs Resultat erklärt zugleich, warum auf der Diagonale $t=v$ ein Index-1-Array mit $t+2$ Spalten unmöglich ist. [Bush](https://doi.org/10.1214/aoms/1177729387); [CKRS](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7).

Für $CAN(t,t+k,v)$ mit festem kleinem $k>2$ hat die Recherche **keinen verifizierten allgemeinen Satz gefunden, der im Regime $t=v\to\infty$ einen schärferen Überschuss-Lower-Bound als den durch Monotonie geerbten $\Delta\ge1$ liefert**. Viele bekannte CA-Asymptotiken behandeln stattdessen festes $t,v$ und die Zahl der Spalten $k\to\infty$; ihre Quantoren sind für diese Diagonalfrage grundsätzlich anders und sie sollten nicht als Bounds für $t=v\to\infty$ interpretiert werden. (Diese Aussage ist ein Suchbefund, keine Vollständigkeitsbehauptung.)

### Eine neue, aber noch nicht peer-reviewte Konstruktion

Die Recherche fand außerdem eine 2026er Arbeit von **XunDi Bai, “Covering Arrays From Line-Polychromatic Colourings of Affine Planes”**. Der im ursprünglichen Bericht angegebene Identifier ist ein **Zenodo-DOI, kein Journal-DOI**: [10.5281/zenodo.23787051](https://doi.org/10.5281/zenodo.23787051). Die Aussagen werden deshalb ausdrücklich als **Preprint**, nicht als publizierter Peer-Review-Satz behandelt. Der DOI wurde beim Export nicht erneut geprüft.

Für eine Primzahlpotenz $q$ und $2\le t\le q+1$ behauptet die Arbeit aus einer linien-polychromatischen Färbung von $AG(2,q)$ mit $c$ Farben

$$CAN(t,q+2,q)\le q^t+(q-c)q^{t-1}.$$

Für ungerades $q$ wird ferner für $(q+1)/2\le v\le q$ die Schranke

$$CAN(t,q+2,v)\le q^t+\left(v-\frac{q+1}{2}\right)q^{t-1}+\frac{q-1}{2}q^{t-2}$$

angegeben. Bei $t=v=q$ ist die rechte Seite nach Abzug von $q^q$ immer noch $\Theta(q^q)$, also **nicht** $o(q^{q-1})$. [Gefundene Preprint-Seite](https://www.alphaxiv.org/abs/2610.covering-arrays-affine-plane-colourings).

**Flag:** Unter den im ursprünglichen Bericht ausgewerteten Familien wurde keine Konstruktion mit $\Delta=o(q^{q-1})$ für $t=q$ identifiziert.

## Vertex-Turán- und Subcube-Hitting-Resultate

Im binären Würfel ist das exakte Analogon ausgesprochen gut verstanden. Schreibe

$$g(n,d)=\min\{|F|:F\subseteq\{0,1\}^n,\ F\text{ trifft jeden }d\text{-dimensionalen Unterwürfel}\}.$$

Dann ist $g(n,d)=2^n-\operatorname{exc}(n,Q_d)$. Ellis–Ivan–Leader fassen den Stand so zusammen, dass

$$\gamma_d:=\lim_{n\to\infty}\frac{g(n,d)}{2^n}$$

existiert und die ältere Schranke von Alon–Krech–Szabó

$$\frac{\log_2(d+2)}{2^{d+2}}\le\gamma_d\le\frac1{d+1}$$

gilt. Die obere Schranke stammt aus jeder $(d+1)$-ten Hamming-Gewichtsschicht. [Ellis–Ivan–Leader](https://doi.org/10.1112/blms.13171).

**Noga Alon, Anja Krech, Tibor Szabó, “Turán’s Theorem in the Hypercube”, SIAM Journal on Discrete Mathematics 21(1) (2007), 66–72, [DOI 10.1137/060649422](https://doi.org/10.1137/060649422).** Die polychromatische Färbungsformulierung des ursprünglichen Berichts besagt, dass $d+1$ Farben möglich sind, so dass jeder $d$-Unterwürfel alle Farben enthält. Eine kleinste Farbklasse liefert somit die $1/(d+1)$-artige Hitting-Set-Konstruktion. Die im Original zusätzlich behauptete Unmöglichkeit von $d+2$ Farben ist hinsichtlich der genauen Vertex-/Edge-Färbungsdefinition vor einer Verwendung zu prüfen. Dieses Resultat ist **binär** und betrifft festes $d$ bei großer Umgebungsdimension; es impliziert keinen $q$-ären Diagonalbound der gewünschten Größenordnung.

Für $d=2$ ist die Lage exakt. **Johnson–Entringer** sowie unabhängig **E. A. Kostochka** zeigen

$$\operatorname{exc}(n,Q_2)=\left\lceil\frac{2^{n+1}}3\right\rceil,$$

und die Extremalmengen sind laut ursprünglichem Bericht bis auf Würfelautomorphismen die Vereinigungen zweier von drei Gewichtsklassen modulo 3. [Johnson–Talbot](https://arxiv.org/pdf/0904.1479); [Johnson–Entringer](https://doi.org/10.1016/0095-8956(89)90054-3). Folglich

$$g(n,2)=2^n-\left\lceil\frac{2^{n+1}}3\right\rceil=\left\lfloor\frac{2^n}{3}\right\rfloor.$$

Setzt man $n=t+2$, erhält man exakt die binäre Covering-Array-Formel. Für Kostochkas Originalarbeit von 1976 konnte in den gefundenen Quellen **kein DOI verifiziert** werden.

Die wichtigste Stabilitätsarbeit ist **J. Robert Johnson, John Talbot, “Vertex Turán problems in the hypercube”, Journal of Combinatorial Theory, Series A 117(4) (2010), 454–465, [DOI 10.1016/j.jcta.2009.07.004](https://doi.org/10.1016/j.jcta.2009.07.004).** Ihr Theorem 2 betrifft eine Familie $G_d$ von lokalen Konfigurationen und besagt:

$$\lambda(G_d)=\frac23.$$

Außerdem gilt die folgende **lokale Stabilität**, in der Formulierung des ursprünglichen Berichts: Für jedes $\varepsilon>0$ gibt es $\delta=\delta(\varepsilon,d)\to0$ für $\varepsilon\to0^+$ und $n_0=n_0(\varepsilon,d)$, so dass jede $G_d$-freie Menge $S\subseteq\{0,1\}^n$ mit

$$|S|\ge(2/3-\varepsilon)2^n,\qquad n\ge n_0,$$

außerhalb einer Ausnahmemenge $T$ mit $|T|\le\delta2^n$ lokal wie die „zwei von drei Schichten“-Konstruktion aussieht: Für fast alle $x\notin S$ liegen mindestens $(1-\delta)n$ Nachbarn in $S$; für fast alle $x\in S$ liegt die Zahl der Nachbarn in $S$ in $[n/2-\delta n,n/2+\delta n]$; und die Distanz-2-Nachbarschaft ist bis auf höchstens $\delta\binom n2$ Kanten die erwartete Clique-minus-Clique-Struktur. [Volltext](https://arxiv.org/pdf/0904.1479). Die Autoren betonen zugleich, dass eine entsprechende **globale** Stabilitätsaussage falsch ist.

Diese Stabilität ist methodisch relevant, weil sie zeigt, wie man aus vielen überlappenden lokalen Würfeln eine nahezu globale Struktur erzwingt. Sie ist jedoch wiederum binär und nicht direkt eine Stabilitätstheorie für minimale Hitting Sets vollständiger $q\times q$-Koordinatenflächen in $[q]^n$.

Eine jüngere Verschärfung des allgemeinen binären Bildes ist **David Ellis, Maria-Romina Ivan, Imre Leader, “Turán densities for daisies and hypercubes”, Bulletin of the London Mathematical Society 56 (2024), 3838–3853, [DOI 10.1112/blms.13171](https://doi.org/10.1112/blms.13171).** Sie beweisen für ein absolutes $c<1$

$$\gamma_d\le c^d$$

für alle $d$, und insbesondere $\gamma_d<1/(d+1)$ für $d\ge8$. Damit widerlegen sie die zuvor naheliegende Vorstellung, die Schichtkonstruktion $1/(d+1)$ sei für alle $d$ asymptotisch optimal. Auch das ist ein Fixed-$d$, binäres Resultat und nicht mit $q=t\to\infty$ gleichzusetzen.

Für echte $q$-äre Würfel fand die Recherche **Xiao-Chen Li, Rong-Xia Hao, “The vertex Turán density in 3-ary n-cubes”, Discrete Applied Mathematics 311 (2022), 129–141, [DOI 10.1016/j.dam.2022.01.015](https://doi.org/10.1016/j.dam.2022.01.015).** Die Autoren entwickeln Johnson–Talbots Konfigurationsbegriff für $3$-äre bzw. allgemein $k$-äre Würfel weiter, bestimmen Turán-Dichten bestimmter kleiner Konfigurationen und Bounds für ihre Größe $\mu(d,k)$; unter anderem erhalten sie für ihre $3$-äre Version von $G_d$ wieder $\lambda(G_d)=2/3$. [Artikel](https://www.sciencedirect.com/science/article/pii/S0166218X22000130). Wichtig ist aber die Abgrenzung: Die dort verbotenen Konfigurationen sind **nicht dasselbe** wie die Forderung, eine vollständige $q^2$-Punkt-Koordinatenfläche in $[q]^n$ zu vermeiden. Die Recherche identifizierte in dieser Arbeit keinen Satz, der direkt $CAN(q,q+2,q)$ verbessert.

Daher ist der sachlich wichtigste Befund zu Teil (2): **Für genau die $q$-ären vollständigen zweidimensionalen Koordinatenflächen ist das Covering-Array-Problem selbst bereits die natürliche Hitting-Set-Formulierung. Die ausgebaute Vertex-Turán-Theorie liefert vor allem binäre Analogien und Stabilitätstechniken, aber in den ausgewerteten Quellen keinen verifizierten asymptotischen Diagonalbound für $q\to\infty$.**

## Techniken, die mehrere überlappende lokale Schnitte koppeln

Die Literatur enthält mehrere Techniken, die der gewünschten „mehrere überlappende 3-dimensionale Schnitte“-Strategie nahekommen, auch wenn die Recherche keinen publizierten Beweis gefunden hat, der genau diese Methode bereits zu einem $\Omega(q^{q-2})$-Exzess für $CAN(q,q+2,q)$ ausbaut.

**Juxtaposition nach einer Spalte.** Izquierdo-Márquez–Torres-Jiménez beweisen, dass jede $CA(N;t+1,k+1,v)$, nach den $v$ Werten einer ausgezeichneten Spalte geschnitten, in $v$ Covering Arrays $CA(N_i;t,k,v)$ zerfällt, wobei $\sum_i N_i=N$. [Artikel](https://doi.org/10.1016/j.amc.2019.01.069). Das ist ein exakter Kopplungsmechanismus: Derselbe ursprüngliche Array muss gleichzeitig $v$ kompatible Schnitte tragen. Die veröffentlichten Anwendungen koppeln diese Schnitte vor allem über Klassifikation und exhaustive Juxtaposition. Für die Diagonalfrage wäre der natürliche nächste Schritt, **gleichzeitig zwei oder drei verschiedene Spalten zu schneiden** und Konsistenzbedingungen auf den gemeinsamen $3$-dimensionalen bzw. Codimension-$(q-1)$-Sektionen auszunutzen. Diese letzte Aussage ist eine von der Literatur motivierte **Deduktion/Forschungsrichtung**, kein publizierter Satz.

**Überlappende OA-Teile und Wiederverwendung.** In Lemma 3.3 von Colbourn et al. beginnt man mit dem Reed–Solomon-artigen $OA(q^s;s,q+1,q)$, partitioniert die Zeilen nach dem Grad des zugehörigen Polynoms in $A_1\cup A_2$, konstruiert aus $A_2$ ein niedrigerstarkes Hilfsarray und verwendet dann dieselben Zeilen so, dass $q^{s-2}$ Zeilen der naiven Juxtaposition redundant werden. [CKRS, Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7). Das ist ein konkreter publizierter Beweis, in dem **Überlappung verschiedener lokaler Abdeckungsaufgaben** explizit genutzt wird. Quantitativ spart er aber auf $t=q$ nur den $q^{q-2}$-Term gegenüber der gröberen Konstruktion; die verbleibende obere Schranke für den Exzess hat Größenordnung $\Theta(q^q)$.

**Projektive-Ebene-Technik aus einem besonders kleinen Schnitt.** Der Beweis von Theorem 8.1 in Colbourn et al. nimmt bei einem hypothetisch sehr kleinen $CA(q^3+a;3,q+2,q)$ eine Spalte und ein seltenes Symbol. Die zu diesem Symbol gehörenden $q^2$ oder $q^2+1$ Zeilen werden zu „plane rows“. Aus deren Werten in den übrigen $q+1$ Spalten entsteht eine Inzidenzstruktur, die zu einer projektiven Ebene der Ordnung $q$ ergänzt wird. Anschließend wird **jede nicht-plane row gleichzeitig gegen alle Linien dieser Ebene** gezählt. Für ungerades $q$ erzwingt die Nichtexistenz eines Hyperovals, dass die durch eine solche Zeile bestimmten $q+2$ Punkte eine Linie in mindestens drei Punkten treffen; das limitiert die Zahl der noch nicht abgedeckten Tripel und liefert den Lower Bound. [CKRS, Theorem 8.1](https://www.sciencedirect.com/science/article/pii/S0166218X10001022/pdf#page=22). Dies ist unter den gefundenen Arbeiten die stärkste konkrete Technik, die viele überlappende lokale Schnitte wirklich global koppelt.

**Lokale Hamming-Sphären plus Mehrfachzählung.** Johnson–Talbot definieren für $x\in\{0,1\}^n$

$$h_\ell(x)=|S\cap\Gamma_\ell(x)|$$

und interpretieren $S\cap\Gamma_\ell(x)$ als $\ell$-uniformen Hypergraphen auf den Koordinaten. Ihre zentrale Mehrfachzählung verknüpft Quadrate der lokalen Größen $h_\ell(x)$ mit Distanz-$2\ell$-Beziehungen zwischen Punkten von $S$, danach kommen Cauchy–Schwarz sowie extremale Graph-/Hypergraphensätze zum Einsatz. [Johnson–Talbot, Volltext](https://arxiv.org/pdf/0904.1479). Das ist genau die Art von Methode, bei der **viele sich überlappende kleine Unterwürfel nicht unabhängig behandelt werden**, sondern über gemeinsame Zentren und gemeinsame Koordinaten gekoppelt werden. Ihr Stabilitätssatz zeigt, dass fast optimale lokale Statistiken eine starre lokale Geometrie erzwingen.

**Partition-Matrix-/Linear-Algebra-Technik.** Colbourn et al. kodieren Spalten als Partitionen der Zeilenmenge. Unter der Annahme, dass alle relevanten Mehrfachschnitte zu groß bzw. zu regelmäßig sind, konstruieren sie viele Indikatorvektoren von Schnittmengen; eine Dimensionszählung erzwingt eine lineare Abhängigkeit, die durch wiederholtes Skalarproduktieren mit Indikatorvektoren kleinerer Schnitte zum Widerspruch geführt wird. [CKRS, Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf). Diese Methode wurde dort hauptsächlich für binäre Lower Bounds eingesetzt, aber formal ist sie besonders nah an einer Strategie, in der mehrere überlappende Sektionen gleichzeitig kontrolliert werden.

Für die konkrete Zielschranke $(3+\eta)q^{q-2}$ scheint deshalb die aussichtsreichste literaturgestützte Kombination zu sein: zunächst eine oder mehrere nahezu index-1-artige Sektionen aus dem kleinen Exzess erzwingen; dann deren Überlappungen als Designs/nahe Designs interpretieren; schließlich eine Stabilitäts- oder Mehrfachzählung verwenden, die verhindert, dass derselbe Exzess in allen $\binom{q+2}{2}$ Projektionen „wiederverwendet“ werden kann. Das ist **keine publizierte Schlussfolgerung**, sondern eine Synthese der oben belegten Beweistechniken.

## Vergleich mit $\Delta\ge(3+\eta)q^{q-2}$ und offene Lücke

Für festes $\eta>0$ und $q\to\infty$ ordnen sich die im ursprünglichen Bericht ausgewerteten Aussagen folgendermaßen ein:

$$\underbrace{1}_{\text{Bush-Lower-Bound}}\ll\underbrace{(3+\eta)q^{q-2}}_{\text{gesuchtes Niveau}}\ll\underbrace{q^{q-1}}_{\text{Flag-Schwelle}}\ll\underbrace{\Theta(q^q)}_{\text{gefundene allgemeine Upper Bounds}}.$$

Die erste Ungleichung ist asymptotisch für $q\to\infty$; die zweite ebenfalls, weil $(3+\eta)q^{q-2}/q^{q-1}=(3+\eta)/q\to0$. Die obere Konstruktion von Colbourn et al. hat explizit

$$\Delta\le(q-1)q^{q-1}-q^{q-2}=(q^2-q-1)q^{q-2},$$

also einen Koeffizienten vor $q^{q-2}$, der wie $q^2$ wächst. [CKRS, Lemma 3.3](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf#page=7). Damit befindet sich zwischen dem hier aufgeführten allgemeinen Lower Bound und den bekannten algebraischen Upper Bounds eine enorme Lücke.

Bei kleinen diagonal liegenden Werten liefert die Literatur punktuelle Information. Für $q=2$ ist $\Delta=1$ exakt. [Johnson–Entringer](https://doi.org/10.1016/0095-8956(89)90054-3). Für $q=3$ liefert Theorem 8.1 mindestens $\Delta=6$. Für $q=4$ existiert die Konstruktion mit $N=340$, also $\Delta\le84$. [CKRS](https://doi.org/10.1016/j.dam.2010.03.008). Solche einzelnen $q$ dürfen nicht mit asymptotischen Aussagen verwechselt werden.

Insbesondere wurde **kein verifizierter Satz mit einem absoluten $\eta>0$** gefunden, der

$$CAN(q,q+2,q)\ge q^q+(3+\eta)q^{q-2}$$

für alle hinreichend großen $q$, für unendlich viele $q$, oder auch nur für alle hinreichend großen Primzahlpotenzen $q$ beweist. Die Recherche identifizierte auch keinen Satz der Form $\Delta\ge c q^{q-2}$ mit irgendeinem festen $c>0$ für $q\to\infty$. Das ist die Aussage des ursprünglichen Suchbefundes; **sie ist kein Nachweis der Nichtexistenz entsprechender Resultate oder ihrer elementaren Folgerungen**.

Umgekehrt wurde **keine asymptotische Konstruktion mit $\Delta=o(q^{q-1})$ bei $t=q$** gefunden. Daher wird eine Schranke $(3+\eta)q^{q-2}$ durch keine der gefundenen Konstruktionen widerlegt. Die aufgeführten veröffentlichten oberen Schranken sind vielmehr so grob, dass selbst $\Delta=\Theta(q^{q-1})$ oder deutlich kleiner mit ihnen vereinbar wäre.

## Quellenstatus und bibliographische Verifikation

Die zentralen im ursprünglichen Bericht als verifiziert bezeichneten Zeitschriftenquellen sind:

1. K. A. Bush, *Orthogonal Arrays of Index Unity*, **The Annals of Mathematical Statistics 23(3)** (1952), 426–434. DOI: [10.1214/aoms/1177729387](https://doi.org/10.1214/aoms/1177729387).
2. K. A. Johnson und R. C. Entringer, *Largest induced subgraphs of the n-cube that contain no 4-cycles*, **Journal of Combinatorial Theory, Series B 46(3)** (1989), 346–355. DOI: [10.1016/0095-8956(89)90054-3](https://doi.org/10.1016/0095-8956(89)90054-3).
3. N. Alon, A. Krech und T. Szabó, *Turán’s Theorem in the Hypercube*, **SIAM Journal on Discrete Mathematics 21(1)** (2007), 66–72. DOI: [10.1137/060649422](https://doi.org/10.1137/060649422).
4. C. J. Colbourn, G. Kéri, P. P. Rivas Soriano und J.-C. Schlage-Puchta, *Covering and radius-covering arrays: Constructions and classification*, **Discrete Applied Mathematics 158(11)** (2010), 1158–1180. DOI: [10.1016/j.dam.2010.03.008](https://doi.org/10.1016/j.dam.2010.03.008). [Frei zugänglicher Volltext](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf).
5. J. Robert Johnson und John Talbot, *Vertex Turán problems in the hypercube*, **Journal of Combinatorial Theory, Series A 117(4)** (2010), 454–465. DOI: [10.1016/j.jcta.2009.07.004](https://doi.org/10.1016/j.jcta.2009.07.004). [arXiv:0904.1479](https://arxiv.org/abs/0904.1479).
6. I. Izquierdo-Márquez und J. Torres-Jiménez, *New covering array numbers*, **Applied Mathematics and Computation 353** (2019), 134–146. DOI: [10.1016/j.amc.2019.01.069](https://doi.org/10.1016/j.amc.2019.01.069).
7. Xiao-Chen Li und Rong-Xia Hao, *The vertex Turán density in 3-ary n-cubes*, **Discrete Applied Mathematics 311** (2022), 129–141. DOI: [10.1016/j.dam.2022.01.015](https://doi.org/10.1016/j.dam.2022.01.015).
8. David Ellis, Maria-Romina Ivan und Imre Leader, *Turán densities for daisies and hypercubes*, **Bulletin of the London Mathematical Society 56** (2024), 3838–3853. DOI: [10.1112/blms.13171](https://doi.org/10.1112/blms.13171).

Für Kostochkas unabhängigen 1976er Beweis der binären $Q_2$-Extremalzahl konnte bibliographisch der Titel *Piercing the edges of the n-dimensional unit cube* und die Veröffentlichung in *Diskretnyi Analiz*, Heft 28 (1976), 55–64, nachvollzogen werden, aber **kein DOI verifiziert**. Johnson–Talbot und Ellis–Ivan–Leader bestätigen ausdrücklich die unabhängige Priorität Kostochkas.

Der 2026er Bai-Text ist im ursprünglichen Bericht dagegen **nur als Preprint** ausgewiesen; der angegebene DOI [10.5281/zenodo.23787051](https://doi.org/10.5281/zenodo.23787051) ist ein Repository-DOI. [Gefundene Preprint-Seite](https://www.alphaxiv.org/abs/2610.covering-arrays-affine-plane-colourings). Seine Resultate sollten daher nicht mit peer-reviewten Sätzen gleichgestellt werden.

Insgesamt ergibt die gefundene Literatur damit folgenden Forschungsansatz: **Die OA-Nichtexistenz erklärt unmittelbar nur $\Delta>0$; die bekannten Design-/Sektionstechniken können in Spezialfällen konstante Exzesse erzwingen; die binäre Vertex-Turán-Literatur zeigt, dass stark gekoppelte lokale Schnitte und Stabilität mächtige Werkzeuge sein können.** Ein veröffentlichter Übergang zu einem uniformen $\Omega(q^{q-2})$-Exzess für $CAN(q,q+2,q)$ wurde im ursprünglichen Recherchebericht nicht identifiziert. Für eine belastbare Neuheitsbehauptung sind die ausdrücklich markierten Lücken und weitere bekannte Schranken zu prüfen.

---

Ende des Markdown-Exports. Die gesamte thematische Gliederung und die im Bericht ausgewerteten Quellen wurden übernommen; einzelne Formulierungen wurden zur Klarstellung redigiert. Der Export ist keine erneute unabhängige Verifikation des Forschungsberichts.
