# KORANG4-BAU — algebraische Familie für Korang 4

**Ergebnis (Beweis):** Für jede quadratische Primzahlpotenz \(q=r^2\ge4\) gibt es eine explizite surjektive Spaltenmatrix \(\Lambda_q\) und eine aperiodische echte Quotientenmenge \(W_q\subseteq\mathbb F_q^4\) mit

\[
\boxed{|W_q|=q^2+(q-1)\sqrt q,\qquad \delta_4(q)=(q-1)\sqrt q.}
\]

Die Konstruktion verallgemeinert sich auf alle Primzahlpotenzen \(q\ge4\); für Primzahlen \(q\ge5\) liefert sie \(\delta_4=(q^2-1)/2\). Für \(q=3\) wird eine einfache algebraische Ersatzkonstruktion verwendet. Alle sechs geforderten Fälle sind direkt geprüft. Eine Familie mit \(\delta_4<2q\) für unendlich viele \(q\) ist **nicht** gefunden. Innerhalb der Klasse der skalierungsinvarianten Mengen in einer linearen Hyperebene ist die quadratische Teilfamilie sogar optimal; dies ist ein eigenständiger Beweis für diese Bauklasse, keine allgemeine Schrankenaussage.

**Lesestand:** `Justus42/covering-arrays-theory`, [`main @ 7a26d0542aff895582ec02aa1ee78a93a8505566`](https://github.com/Justus42/covering-arrays-theory/commit/7a26d0542aff895582ec02aa1ee78a93a8505566). Nur der Auftrag und die bezeichnete Lesebasis am festen Commit wurden benutzt:

- [`AUFTRAG_CHATGPT_KORANG4_BAU.md`](https://github.com/Justus42/covering-arrays-theory/blob/7a26d0542aff895582ec02aa1ee78a93a8505566/docs/fernziel/AUFTRAG_CHATGPT_KORANG4_BAU.md).
- [`R3_TQ_KORANG_S4_CHATGPT.md`](https://github.com/Justus42/covering-arrays-theory/blob/7a26d0542aff895582ec02aa1ee78a93a8505566/docs/fernziel/R3_TQ_KORANG_S4_CHATGPT.md), §1 und §3.2: Reduktion und K4.
- [`messung/KORANG4_SUCHE.md`](https://github.com/Justus42/covering-arrays-theory/blob/7a26d0542aff895582ec02aa1ee78a93a8505566/docs/fernziel/messung/KORANG4_SUCHE.md): Modell, FA–FD, F0/FA-Gleichwertigkeit, Gate-0-Befund.
- [`messung/SPEKTRAL_MESSUNG.md`](https://github.com/Justus42/covering-arrays-theory/blob/7a26d0542aff895582ec02aa1ee78a93a8505566/docs/fernziel/messung/SPEKTRAL_MESSUNG.md), P4: Matrix und 34 Punkte.
- [`R3_TQ_KORANG4_SUCHE_ABNAHME_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/7a26d0542aff895582ec02aa1ee78a93a8505566/docs/fernziel/R3_TQ_KORANG4_SUCHE_ABNAHME_CLAUDE.md): unabhängige Prüfwerte; insbesondere \(26\le\min|W|\le34\) für F0, nicht global.

Keine Repo-Änderung, keine externe Literaturrecherche, keine Optimierung per ILP, keine Nutzung der parallelen Schrankenseite. Die Bauform und der Beweis unten sind hier hergeleitet; eine Prioritäts- oder Neuheitsbehauptung ist damit nicht verbunden.

## 1. Familie

### 1.1 Reduktion auf ein projektives Blockierproblem

**Status: Beweis.** Setze \(V=\mathbb F_q^4\), \(H=\mathbb F_q^3\times\{0\}\). Für eine Punktmenge \(T\subseteq\mathrm{PG}(H)=\mathrm{PG}(2,q)\) sei

\[
W(T)=\{0\}\cup\bigcup_{P\in T}(P\setminus\{0\}),
\qquad |W(T)|=1+(q-1)|T|,
\]

wobei ein projektiver Punkt \(P\) hier mit seinem eindimensionalen Vektorraum identifiziert wird. Ist \(T\) eine projektive Blockiermenge (jede projektive Gerade trifft \(T\)), so trifft \(W(T)\) alle affinen Geraden in \(H\), deren Richtung \(P\) außerhalb \(T\) liegt. Denn eine Gerade durch 0 trifft \(W\) in 0. Für eine Gerade \(v+P\) nicht durch 0 ist die Projektivierung von \(\langle v,P\rangle\) eine projektive Gerade; sie enthält einen Punkt aus \(T\), der von \(P\) verschieden ist. Ein eindeutiges skalares Vielfaches eines Repräsentanten dieses Punktes liegt auf \(v+P\).

Wähle nun \(q+2\) verschiedene affine Punkte \(p_i\in\mathbb F_q^3\), sodass

1. die \(p_i\) den affinen Dreiraum aufspannen;
2. für alle \(i\ne j\) die Differenzrichtung \([p_i-p_j]\) außerhalb \(T\) liegt.

Setze \(\lambda_i=(p_i,1)\in V\). Die Spalten sind paarweise unabhängig und spannen \(V\) auf. Jede Ebene \(U_{ij}=\langle\lambda_i,\lambda_j\rangle\) hat \(U_{ij}\cap H=\mathbb F_q(p_i-p_j,0)\) und \(U_{ij}+H=V\). Deshalb ist der Schnitt jeder Nebenklasse von \(U_{ij}\) mit \(H\) eine nichtleere affine Gerade genau dieser Richtung. Nach dem vorigen Absatz trifft \(W(T)\) jede solche Gerade. Also

\[
W(T)+U_{ij}=V\quad\text{für alle }i<j.
\]

Die Reduktion des Auftrags liefert \(S=\Lambda^{-1}(W)\) als echte Zeilenmenge mit \(N=q^{q-2}|W|\) und Überschuss \(d=q^{q-2}\delta_4\).

### 1.2 Explizite Blockiermenge aus einer Permutation

**Status: Beweis.** Sei \(f:\mathbb F_q\to\mathbb F_q\) eine Permutation mit \(f(0)=0\), die keine skalare lineare Abbildung ist. Definiere die Menge ihrer Sekantensteigungen

\[
D_f=\left\{\frac{f(x)-f(y)}{x-y}:x\ne y\right\}\subseteq\mathbb F_q^*,\qquad m_f=|D_f|,
\]

und die projektive Punktmenge (Koordinaten in \(H\))

\[
T_f=\{[x:f(x):1]:x\in\mathbb F_q\}\cup\{[1:s:0]:s\in D_f\}.
\]

Diese Menge hat genau \(q+m_f\) Punkte und ist eine projektive Blockiermenge. Vertikale affine Geraden treffen den Graphen von \(f\). Jede nichtvertikale Gerade der Steigung \(s\in D_f\) trifft den zugehörigen Fernpunkt. Für \(s\notin D_f\) ist \(x\mapsto f(x)-sx\) injektiv, damit surjektiv, sodass alle Geraden dieser Steigung den Graphen treffen. Die Ferngerade trifft \(T_f\), weil \(D_f\ne\varnothing\). Der Fernpunkt \([1:0:0]\) liegt nicht in \(T_f\), da \(f\) injektiv ist.

Damit ist

\[
|W(T_f)|=1+(q-1)(q+m_f)=q^2+(q-1)(m_f-1).
\tag{1}
\]

### 1.3 Spaltenlage: drei parallele affine Geraden

**Status: Beweis.** Für *jede* derartige Permutation und \(q\ge4\) lässt sich eine passende Spaltenlage explizit konstruieren. Schreibe \(g=f^{-1}\). Da \(g\) keine skalare lineare Abbildung ist und \(g(0)=0\), gibt es verschiedene \(u,v\in\mathbb F_q^*\) mit \(g(u)/u\ne g(v)/v\). Setze

\[
z=\frac{v}{v-u},\quad b=uz,\quad k=(z-1)g(v),\quad h=zg(u)-k.
\]

Dann \(z\notin\{0,1\}\), \(b\ne0\), \(b/(z-1)=v\) und

\[
h=b\left(\frac{g(u)}u-\frac{g(v)}v\right)\ne0.
\]

Wähle eine Zweipunktmenge \(A\subset\mathbb F_q\) mit \((A+h)\cap A=\varnothing\), z. B. \(A=\{0,a\}\) mit \(a\notin\{0,h,-h\}\). Das ist für \(q\ge4\) möglich. Setze \(B=\mathbb F_q\setminus A\). Die \(q+2\) affinen Punkte sind

\[
\begin{aligned}
P_0&=\{(x,0,0):x\in A\},\\
P_1&=\{(x,0,1):x\in B\},\\
P_2&=\{(x+k,b,z):x\in A\}.
\end{aligned}
\tag{2}
\]

Die drei Grundpunkte \((0,0),(0,1),(b,z)\) in der \((y,z)\)-Ebene sind nicht kollinear, und \(P_0\) enthält zwei verschiedene \(x\)-Werte. Somit wird der affine Dreiraum aufgespannt. Innerhalb jeder Gruppe haben Differenzen Richtung \([1:0:0]\notin T_f\). Bei zwei verschiedenen Gruppen ist die letzte Koordinate der Differenz ungleich 0; die Differenzrichtung liegt genau dann in \(T_f\), wenn \(\Delta x=\Delta z\,g(\Delta y/\Delta z)\).

- \(P_1-P_0\): Die verbotene Gleichheit ist \(x_1=x_0\), ausgeschlossen durch \(A\cap B=\varnothing\).
- \(P_2-P_1\): Die verbotene Gleichheit ist \(x_2+k-x_1=(z-1)g(v)=k\), also wieder \(x_2=x_1\) mit \(x_2\in A,x_1\in B\).
- \(P_2-P_0\): Die verbotene Gleichheit ist \(x_2+k-x_0=zg(u)=k+h\), also \(x_2-x_0=h\), ausgeschlossen durch \((A+h)\cap A=\varnothing\).

Alle Differenzrichtungen sind daher außerhalb \(T_f\). Mit \(\lambda_i=(p_i,1)\) und \(W=W(T_f)\) gilt die Zulässigkeit nach §1.1. Dies ist eine algebraische Bauvorschrift, keine Existenzsuche. Die Wahl der ersten geeigneten Elemente in einer festen Körperkodierung macht die Formel deterministisch.

**Status: Beweis (Anzahl der verschiedenen Ebenen).** Innerhalb der drei Gruppen entsteht jeweils genau eine projektive Sekante (alle Gruppengrößen sind mindestens zwei). Für gruppenübergreifende Paare gibt es keine Wiederholung: Eine Gerade, die zwei verschiedene Gruppen trifft, kann keine weiteren Punkte derselben Gruppe treffen; die Projektion in die \((y,z)\)-Ebene schließt eine dritte Gruppe auf derselben Geraden aus. Ebenso kann keine solche Gerade eine gruppeninterne Gerade sein. Die drei gruppeninternen Geraden sind verschieden. Folglich

\[
L(\Lambda)=3+2(q-2)+2(q-2)+4=4q-1.
\tag{3}
\]

**Status: Beweis (tatsächlicher Korang 4).** Die Menge \(W(T_f)\) ist skalarinvariant. Ein nichttrivialer additiver Translationsstabilisator enthielte daher mit \(v\ne0\) die ganze Gerade \(\mathbb F_qv\), und \(q\) müsste \(|W|\) teilen. Jedoch \(|W|\equiv1-m_f\pmod q\). Für die folgenden Permutationen gilt \(2\le m_f\le q-1\). Also ist der Stabilisator trivial. Aus Surjektivität von \(\Lambda\) folgt, dass der gesamte additive Stabilisator von \(S\) genau \(\ker\Lambda\) ist, nicht ein größerer Kern. Die Quotientenkonstruktion hat mithin wirklich Korang 4.

### 1.4 Zwei algebraische Wahlen von \(f\) und exakte Formeln

**Status: Beweis (Frobenius-Familie).** Für \(q=p^m\) mit \(m>1\) wähle den größten echten Teiler \(e\) von \(m\) und setze \(r=p^e\), \(f(x)=x^r\). Dies ist eine nichtskalare Permutation. Wegen \(x^r-y^r=(x-y)^r\) ist

\[
D_f=\{a^{r-1}:a\in\mathbb F_q^*\},\qquad m_f=\frac{q-1}{r-1},
\]

weil \(r-1\mid q-1\) und die multiplikative Gruppe zyklisch ist. Folglich

\[
\boxed{\delta_4(q)=(q-1)\left(\frac{q-1}{r-1}-1\right).}
\tag{4}
\]

Insbesondere für \(q=r^2\) gilt \(m_f=r+1\) und \(\delta_4=(q-1)r\). In diesem Fall ist \(T_f\) eine Baer-Unterebene: Wähle \(\alpha\in\mathbb F_q\setminus\mathbb F_r\). Die drei Vektoren \((1,1,0),(\alpha,\alpha^r,0),(0,0,1)\) sind über \(\mathbb F_q\) unabhängig. Die Projektivierung ihrer nichttrivialen \(\mathbb F_r\)-Linearkombinationen ergibt genau \(T_f\): Bei letzter Koordinate ungleich null erhält man den Graphen von \(x^r\), sonst die Fernpunkte mit Steigung \(x^{r-1}\). Für die Zulässigkeit genügt allerdings die oben elementar bewiesene Blockiereigenschaft und die Punktzahl.

**Status: Beweis (Zweisteigungs-Familie).** Für ungerade \(q\ge5\) sei \(c\ne1\) ein von Null verschiedenes Quadrat in \(\mathbb F_q\). Setze

\[
f(x)=\begin{cases}x&x=0\text{ oder }x\text{ Quadrat},\\cx&x\text{ Nichtquadrat}.\end{cases}
\]

Multiplikation mit \(c\) permutiert die Nichtquadrate, also ist \(f\) eine Permutation, und sie ist nicht skalar. Die Steigungen innerhalb einer Klasse (einschließlich der Sekanten zum Ursprung) sind 1 und \(c\). Für \(x\) ein von Null verschiedenes Quadrat und \(y\) ein Nichtquadrat ist die Steigung \((1-ct)/(1-t)\), \(t=y/x\) Nichtquadrat. Diese Möbius-Abbildung ist injektiv auf den Nichtquadraten, und ihr Bild enthält weder 1 noch \(c\). Alle \((q-1)/2\) Nichtquadrate treten als \(t\) auf. Daher

\[
m_f=(q+3)/2,\qquad \boxed{\delta_4(q)=(q^2-1)/2.}
\tag{5}
\]

Die verwendete Gesamtfamilie für \(q\ge4\) nimmt die kleinere verfügbare Zahl \(m_f\) aus (4) und (5), bei Gleichheit die Frobenius-Wahl. Für gerade \(q\ge4\) steht nur (4) zur Verfügung, für ungerade Primzahlen \(q\ge5\) nur (5). Damit ist die exakte Formel in allen Fällen angegeben. Die beiden Konstruktionen sind nicht als global optimale Bauweisen zu verstehen.

### 1.5 Algebraischer Ersatz für \(q=3\) und Vergleichsgrundlinie

**Status: Beweis.** Bei \(q=3\) ist jede Permutation mit \(f(0)=0\) skalar, sodass §1.3 hier nicht greift. Eine für alle \(q\ge3\) gültige, aber asymptotisch schlechtere Vergleichsfamilie benutzt FA:

\[
\lambda_t=(1,t,0,0)\ (t\in\mathbb F_q),\quad e_3,e_4,
\qquad W_0=\{(x,y,y,x):x,y\in\mathbb F_q\}.
\]

Die Ebene \(W_0\) ist zu jeder Spaltenpaarebene komplementär, außer zu \(U=\langle e_1,e_4\rangle\). In der Tat ist sie der Graph des Isomorphismus \((x,y)\mapsto(y,x)\); für die gemischten Paare ist der einzige Treffer zweier Richtungen \(e_1\mapsto e_4\), während \(e_2\mapsto e_3\) in FA nicht vertreten ist. Der Quotient nach \(U\) hat Koordinaten \((y,z)\), und \(W_0\) trifft exakt die \(q\) Klassen \(z=y\). Ergänze

\[
R=\{(0,y,z,0):z\ne y\}.
\]

Verschiebe den Punkt \((0,0,1,0)\in R\) nach \((1,0,1,0)\) (gleiche Nebenklasse von \(U\)), um den zusätzlichen Translationsstabilisator der einfachen Reparatur zu brechen. Sei \(R'\) die verschobene Menge. Dann ist \(W=W_0\cup R'\) zulässig, \(|W|=2q^2-q\) und \(\delta_4=q^2-q\). Im Bild auf die erste und vierte Koordinate besitzt genau die Faser \((1,0)\) einen einzigen Punkt; alle übrigen nichtleeren Fasern liegen auf der Diagonalen und besitzen mindestens \(q\) Punkte. Jede Translation, die \(W\) stabilisiert, muss die eindeutige Einpunktfaser erhalten und ihren Punkt fixieren, also trivial sein. Es gilt \(L=2q+2\). Für \(q=3\) wird genau diese Konstruktion benutzt (keine Behauptung, den bekannten Bestwert 11 zu erreichen).

### 1.6 Ernsthafter Versuch unter \(2q\): zwei präzise Bauhindernisse

**Status: Beweis — vollständiger affiner Ebenenkern.** Für *jede* zulässige Spaltenlage mit \(q+2\) Spalten und jede affine Zweiebene \(E\subseteq W\) gilt

\[
\delta_4\ge q^2-q.
\tag{6}
\]

Sei \(E_0\) die Richtungs-Zweiebene. Im zweidimensionalen Quotienten \(V/E_0\) gibt es nur \(q+1\) projektive Richtungen. Unter \(q+2\) Spaltenbildern existiert entweder ein Nullbild oder ein proportionales Paar. Somit existiert ein Paar \(i,j\) mit \(\dim\langle\lambda_i,\lambda_j\rangle\cap E_0\ge1\), sofern das Paar unabhängig ist. Bei abhängigen Spalten folgt ohnehin \(|W|\ge q^3\). Im unabhängigen Fall trifft \(E\) in diesem Quotienten \(V/U_{ij}\) höchstens \(q\) von \(q^2\) Nebenklassen. Die anderen Klassen benötigen mindestens \(q^2-q\) zusätzliche Punkte außerhalb \(E\). Dies beweist (6); die Vergleichskonstruktion §1.5 erreicht die Schranke. Ein linearer Graph plus wenige Reparaturpunkte kann also für großes \(q\) nicht unter \(2q\) kommen. Ein *nichtlinearer* Graph ist dadurch nicht ausgeschlossen.

**Status: Beweis — optimaler Hyperflächen-Kegel.** Betrachte nun die gesamte Bauklasse \(W=W(T)\subseteq H\), wobei \(H\le V\) irgendeine lineare Hyperebene ist, \(T\subseteq\mathrm{PG}(H)\) beliebig und \(W\) zulässig ist. Die Spaltenlage ist beliebig, nicht auf (2) beschränkt. Dann

\[
\boxed{|T|\ge q+\lceil\sqrt q\rceil+1,\qquad \delta_4\ge(q-1)\lceil\sqrt q\rceil.}
\tag{7}
\]

Beweis: Bei einem abhängigen Spaltenpaar gilt \(|W|\ge q^3\), und die Schranke folgt unmittelbar. Sonst kann höchstens eine Spalte in \(H\) liegen: zwei solche Spalten würden eine Ebene \(U\subseteq H\) erzeugen, für die \(W+U\ne V\). Mindestens \(q+1\) Spalten liegen außerhalb \(H\); normiere sie in einer affinen Schicht parallel zu \(H\) wie in §1.1. Zu jeder projektiven Geraden \(\ell\subseteq\mathrm{PG}(H)\) gehört eine lineare Zweiebene \(D\subseteq H\). Da der Quotient dieser affinen Schicht modulo \(D\) nur \(q\) Klassen besitzt, existieren zwei der normierten Spalten mit einer von Null verschiedenen Differenz in \(D\). Ihre Differenzrichtung \(P\) liegt auf \(\ell\). Die Zulässigkeit zwingt \(W\), alle affinen Geraden in \(H\) mit Richtung \(P\) zu treffen. Insbesondere trifft \(T\) die projektive Gerade \(\ell\) in einem von \(P\) verschiedenen Punkt (verwende eine affine Gerade \(v+P\) mit \(v\in D\setminus P\)). Damit ist \(T\) eine projektive Blockiermenge.

Enthält \(T\) eine ganze projektive Gerade \(\ell\), so gibt es wie gerade gezeigt eine durch ein Spaltenpaar erzwungene Richtung \(P\in\ell\). Die anderen \(q\) projektiven Geraden durch \(P\) müssen \(T\) jeweils außerhalb \(P\) treffen. Diese Treffer sind paarweise verschieden und außerhalb \(\ell\). Folglich \(|T|\ge2q+1\), was (7) impliziert.

Enthält \(T\) keine ganze projektive Gerade, schreibe \(|T|=q+c\). Für eine projektive Gerade \(\ell\) mit \(k_\ell=|T\cap\ell|\) gibt es \(P\in\ell\setminus T\). Die anderen \(q\) Geraden durch \(P\) müssen jeweils einen anderen Punkt aus \(T\setminus\ell\) enthalten. Also \(k_\ell\le c\); andererseits \(k_\ell\ge1\). Doppelte Zählung der Punkt-Geraden-Inzidenzen und der geordneten Paare verschiedener Punkte gibt

\[
\sum_\ell(k_\ell-1)=c(q+1)-1,\qquad
\sum_\ell k_\ell(k_\ell-1)=(q+c)(q+c-1).
\]

Aus \(k_\ell\le c\) folgt \((q+c)(q+c-1)\le c[c(q+1)-1]\). Umstellen liefert \((c-1)^2\ge q\). Da \(c\ge1\), gilt \(c\ge1+\lceil\sqrt q\rceil\). Die Formel \(|W|=1+(q-1)|T|\) ergibt (7). ∎

Für quadratische \(q\) erreicht (4) diese Schranke exakt. Für alle \(q\ge5\) ist schon \((q-1)\lceil\sqrt q\rceil\ge3(q-1)>2q\). In dieser Bauklasse ist das Ziel unter \(2q\) also nicht nur numerisch verfehlt, sondern strukturell unmöglich.

**Status: widerlegt (nur Bauansätze).** Die Hoffnung, durch einen vollständigen linearen Ebenenkern oder durch einen skalierungsinvarianten Kegel in einer Hyperebene mit nur konstant vielen zusätzlichen projektiven Punkten eine unendliche Familie unter \(2q\) zu erhalten, ist durch (6) bzw. (7) widerlegt. Nicht widerlegt ist die Existenz anderer Familien mit \(o(q)\) oder \(O(q)\), etwa nichtskalarinvarianter Mengen oder Kegel, die den ganzen Viererraum aufspannen und keine volle affine Zweiebene enthalten.

**Abbruchregel:** Die beste hier bewiesene asymptotische Teilfamilie hat \(\delta_4=(q-1)\sqrt q\) für alle quadratischen Primzahlpotenzen. Unter \(2q\) für unendlich viele \(q\) ist kein Bau gelungen. Der endliche Treffer \(q=4,\delta_4=6<8\) ist keine asymptotische Lösung. Nach den beiden strukturellen Hindernissen wird der Bauversuch beendet; keine weitere Suche, keine allgemeine Schrankenseite. Teilfrage 2 ist vollständig ausgeführt.

## 2. Code-Prüfung

**Status: Beweis (endliche direkte Prüfung, zusätzlich zum allgemeinen Beweis).** Der eigene Python-Code in Anhang A benutzt nur die Standardbibliothek und selbst implementierte Arithmetik in den im Auftrag verlangten Körpern:

- \(\mathbb F_3,\mathbb F_5,\mathbb F_7\) als Primkörper;
- \(\mathbb F_4=\mathbb F_2[X]/(X^2+X+1)\), \(\mathbb F_8=\mathbb F_2[X]/(X^3+X+1)\), \(\mathbb F_9=\mathbb F_3[X]/(X^2+1)\).

Ein Element wird als ganze Zahl \(\sum_i a_i p^i\) kodiert. Alle Körperoperationen werden vor Benutzung auf Assoziativität, Kommutativität, Distributivität, neutrale Elemente und Inverse geprüft. Der Verifier erzeugt alle Paarebenen als explizite Punktmengen, entfernt doppelte Ebenen, zerlegt für jede Ebene den gesamten Raum in Nebenklassen und zählt deren Schnitt mit \(W\). Er prüft zusätzlich surjektiven Spaltenrang, Paarunabhängigkeit und den gesamten additiven Translationsstabilisator. Bei den Kegeln werden auch alle projektiven Geraden und sämtliche Differenzrichtungen direkt geprüft.

Als Kalibrierung reproduziert er P4 exakt: \(L=12\), 300 Nebenklassen, keine fehlende; Belegungshistogramm \(1:211,2:72,3:15,4:2\). Die Negativkontrolle (Entfernung von `0000`) findet sechs fehlende Nebenklassen. Damit ist der Prüfer nicht auf ein bloßes positives Ergebnis zugeschnitten.

| q | Wahl | L(Λ) | #W | δ₄ | geprüfte verschiedene Nebenklassen | fehlend | Prüfergebnis |
|---:|---|---:|---:|---:|---:|---:|---|
| 3 | FA-Ebenenreparatur | 8 | 15 | 6 | 72 | 0 | OK |
| 4 | Frobenius, r=2 | 15 | 22 | 6 | 240 | 0 | OK |
| 5 | Zweisteigung, c=4 | 19 | 37 | 12 | 475 | 0 | OK |
| 7 | Zweisteigung, c=2 | 27 | 73 | 24 | 1323 | 0 | OK |
| 8 | Frobenius, r=2 | 31 | 106 | 42 | 1984 | 0 | OK |
| 9 | Frobenius, r=3 | 35 | 105 | 24 | 2835 | 0 | OK |

Alle sechs Stabilisatoren haben Ordnung 1. Insgesamt wurden in den sechs Familieninstanzen 6929 verschiedene Nebenklassen (über die Körper und Ebenen summiert) geprüft, keine fehlt. Die unveränderte Rohausgabe enthält für jede Zeile zusätzlich die vollständigen Spalten- und Punktlisten, also auch für Fälle ohne Rekord.

**Status: Beweis (Vergleich mit den im Auftrag genannten Schwellen).** Für \(q=4\) ergibt sich \(N=16\cdot22=352\), also kein Treffer unter 328 und kein Fortschritt gegenüber dem bekannten periodischen \(|W|=22\). Für \(q=5\) ergibt sich \(N=125\cdot37=4625\), schlechter als P4 mit 4250. Keine Rekordmeldung; für \(q=3\) ist der bekannte exakte Bestwert 11 ebenfalls besser als die hier verwendete Ersatzkonstruktion. Das Ziel ist die algebraische Skalierung, nicht die Verbesserung dieser Einzelzellen. Der aktuelle Tabellenstand außerhalb der vorgegebenen Lesebasis wurde nicht geprüft.

## 3. Einordnung

**Status: Beweis.** Auf der quadratischen Teilfolge wächst der Überschuss wie \(q^{3/2}\), also sogar schneller als linear in \(q\) (nicht zwischen \(\sqrt q\) und \(q\)). In der ursprünglichen Zeilenmenge gilt dort

\[
d=q^{q-2}(q-1)\sqrt q=(1-1/q)q^{q-1/2}.
\]

Allgemein steuert die Größe der größten echten Unterkörperordnung \(r\) in (4) den Exponenten. Für \(q=p^m\) und kleinsten Primteiler \(\ell\) von \(m\) ist \(r=q^{1/\ell}\); die Frobenius-Formel hat für festes \(\ell\) die Ordnung \(q^{2-1/\ell}\). Für Primzahlen liefert (5) quadratisches Wachstum. Auch auf der besten Teilfolge bleibt eine große Lücke zu K4, \(\delta_4\ge(\sqrt2-o(1))\sqrt q\); hier wird keine Verbesserung der allgemeinen unteren Schranke beansprucht.

**Status: Beweis (konkrete Geometrie), Skizze (Bedeutung für weitere Bauten).** Hilfreich sind die drei kollinearen Gruppen der Spaltenlage, weil ihre Differenzrichtungen eine kontrollierte projektive Menge meiden und \(L=4q-1\) statt \(\binom{q+2}{2}\) für eine Lage ohne kollineare Dreiergruppen beträgt. Die Nichtlinearität von \(f\) erzeugt den nichttrivialen Zyklusversatz \(h\) und ermöglicht \(q+2\) statt nur \(q\) Spalten. Ein großer Unterkörper erzeugt wenige Sekantensteigungen und damit eine kleine Blockiermenge. Schädlich sind Kollisionen der Spaltenprojektionen modulo eines vollständigen Ebenenkerns; sie erzwingen die teure Reparatur (6). Außerdem zwingt schon die Zahl \(q+2\) die Differenzrichtungen in jeder projektiven Geraden der Hyperebene zu mindestens einem Treffer, was (7) auslöst. Wenige verschiedene Ebenen allein garantieren dagegen keinen kleinen Überschuss: Die Vergleichsfamilie FA hat noch kleineres \(L\), aber größeren algebraischen Reparaturbedarf. Für eine mögliche lineare Bauweise müsste die Konstruktion mindestens die in §1.6 ausgeschlossenen Merkmale vermeiden. Das ist eine Einschränkung der Suchrichtung, kein neuer Auftrag und keine Prognose eines Erfolgs.

## Anhang A — vollständiger ausgeführter Python-Code

Aufruf: `python3 -I korang4_bau.py > korang4_bau_rohausgabe.txt 2>&1`.

```python
#!/usr/bin/env python3
"""Algebraic constructions and direct coset checks; standard library only."""
from itertools import product, combinations
from collections import Counter
from math import isqrt

PARAM = {3:(3,1,()), 4:(2,2,(1,1)), 5:(5,1,()),
         7:(7,1,()), 8:(2,3,(1,1,0)), 9:(3,2,(1,0))}

class Field:
    def __init__(self,q):
        self.q=q
        self.p,self.m,self.mod=PARAM[q]
        self.a=[[self.add_raw(x,y) for y in range(q)] for x in range(q)]
        self.b=[[self.mul_raw(x,y) for y in range(q)] for x in range(q)]
        self.neg=[next(y for y in range(q) if self.a[x][y]==0) for x in range(q)]
        self.inv=[None]+[next(y for y in range(q) if self.b[x][y]==1) for x in range(1,q)]
    def digits(self,x):
        return [(x//self.p**i)%self.p for i in range(self.m)]
    def pack(self,a):
        return sum((v%self.p)*self.p**i for i,v in enumerate(a))
    def add_raw(self,x,y):
        return self.pack([a+b for a,b in zip(self.digits(x),self.digits(y))])
    def mul_raw(self,x,y):
        if self.m==1: return (x*y)%self.p
        t=[0]*(2*self.m-1)
        for i,a in enumerate(self.digits(x)):
            for j,b in enumerate(self.digits(y)):
                t[i+j]+=a*b
        for k in range(len(t)-1,self.m-1,-1):
            c=t[k]%self.p
            for i,b in enumerate(self.mod): t[k-self.m+i]-=c*b
            t[k]=0
        return self.pack(t[:self.m])
    def add(self,x,y): return self.a[x][y]
    def sub(self,x,y): return self.a[x][self.neg[y]]
    def mul(self,x,y): return self.b[x][y]
    def div(self,x,y): return self.mul(x,self.inv[y])
    def power(self,x,n):
        t=1
        while n:
            if n&1: t=self.mul(t,x)
            x=self.mul(x,x); n//=2
        return t
    def va(self,x,y): return tuple(self.a[i][j] for i,j in zip(x,y))
    def vs(self,x,y): return tuple(self.sub(i,j) for i,j in zip(x,y))
    def sm(self,a,x): return tuple(self.b[a][i] for i in x)
    def proj(self,x):
        return self.sm(self.inv[next(i for i in x if i)],x)
    def selftest(self):
        q=self.q; A=self.a; B=self.b
        for x,y,z in product(range(q),repeat=3):
            assert A[A[x][y]][z]==A[x][A[y][z]]
            assert B[B[x][y]][z]==B[x][B[y][z]]
            assert B[x][A[y][z]]==A[B[x][y]][B[x][z]]
            assert A[x][y]==A[y][x] and B[x][y]==B[y][x]
        for x in range(q):
            assert A[x][0]==x and B[x][1]==x and B[x][0]==0
            assert A[x][self.neg[x]]==0
            if x: assert B[x][self.inv[x]]==1


def plane_repair(F):
    q=F.q
    cols=[(1,t,0,0) for t in range(q)]+[(0,0,1,0),(0,0,0,1)]
    W={(x,y,y,x) for x,y in product(range(q),repeat=2)}
    W|={(0,y,z,0) for y,z in product(range(q),repeat=2) if z!=y}
    # Move one repair point inside its bad coset, making W aperiodic.
    W.remove((0,0,1,0)); W.add((1,0,1,0))
    return cols,W,q*q-q,'plane+repair'


def cone(F):
    q,p,m=F.q,F.p,F.m
    # Prefer the smaller direction set of the two algebraic permutations.
    opts=[]
    if m>1:
        d=max(i for i in range(1,m) if m%i==0)
        r=p**d
        opts.append(((q-1)//(r-1),f'Frobenius r={r}',[F.power(x,r) for x in range(q)]))
    if p!=2 and q>=5:
        squares={F.mul(x,x) for x in range(1,q)}
        b=min(squares-{1})
        opts.append(((q+3)//2,f'two slopes b={b}',[x if x in squares or x==0 else F.mul(b,x) for x in range(q)]))
    D_expected,tag,f=min(opts,key=lambda x:x[0])
    assert f[0]==0 and len(set(f))==q
    g=[f.index(x) for x in range(q)]
    D={F.div(F.sub(f[x],f[y]),F.sub(x,y)) for x,y in combinations(range(q),2)}
    assert len(D)==D_expected and 0 not in D
    # Redei blocking set (normalised projective coordinates in H).
    T={F.proj((x,f[x],1)) for x in range(q)}|{(1,s,0) for s in D}
    assert len(T)==q+D_expected
    # Three parallel affine lines with inconsistent forbidden shifts.
    u,v=next((u,v) for u,v in combinations(range(1,q),2) if F.div(g[u],u)!=F.div(g[v],v))
    z=F.div(v,F.sub(v,u)); b=F.mul(u,z)
    k=F.mul(F.sub(z,1),g[v]); h=F.sub(F.mul(z,g[u]),k)
    assert z not in (0,1) and b and h
    a,c=next((a,c) for a,c in combinations(range(q),2) if F.sub(a,c) not in (h,F.neg[h]))
    A={a,c}; B=set(range(q))-A
    cols=[(x,0,0,1) for x in sorted(A)]+[(x,0,1,1) for x in sorted(B)]+[(F.add(x,k),b,z,1) for x in sorted(A)]
    assert len(cols)==q+2
    for x,y in combinations(cols,2):
        assert F.proj(F.vs(x[:3],y[:3])) not in T
    # Verify the projective blocking property as an additional independent check.
    normals={F.proj(v) for v in product(range(q),repeat=3) if any(v)}
    def dot(x,y):
        t=0
        for a,b in zip(x,y): t=F.add(t,F.mul(a,b))
        return t
    assert all(any(dot(n,t)==0 for t in T) for n in normals)
    W={(0,0,0,0)}|{F.sm(a,t)+(0,) for a in range(1,q) for t in T}
    delta=(q-1)*(D_expected-1)
    assert len(W)==q*q+delta
    return cols,W,delta,tag


def span(F,cols):
    S={(0,0,0,0)}
    for c in cols:
        S={F.va(v,F.sm(a,c)) for v in S for a in range(F.q)}
        if len(S)==F.q**4: break
    return S


def check(F,cols,W):
    q=F.q; V=set(product(range(q),repeat=4))
    assert len(cols)==q+2 and span(F,cols)==V
    planes={frozenset(span(F,(a,b))) for a,b in combinations(cols,2)}
    assert all(len(U)==q*q for U in planes)
    missing=0; checked=0; multiplicities=Counter()
    for U in planes:
        # Partition ALL q^4 points into affine cosets, not sampling.
        todo=V.copy(); n=0
        while todo:
            v=next(iter(todo)); C={F.va(v,u) for u in U}
            assert C<=todo
            todo.difference_update(C); m=len(C&W)
            multiplicities[m]+=1; missing+=int(m==0); n+=1
        assert n==q*q
        checked+=n
    w0=min(W)
    periods=[F.vs(w,w0) for w in W if {F.va(v,F.vs(w,w0)) for v in W}==W]
    return len(planes),checked,missing,len(periods),dict(sorted(multiplicities.items()))


def main():
    F=Field(5); F.selftest()
    cols=[(4,2,0,0),(3,3,0,0),(2,4,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    W={tuple(map(int,s)) for s in '0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 2104 2231 2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 4203 4212 4301 4424'.split()}
    control=check(F,cols,W)
    assert control==(12,300,0,1,{1:211,2:72,3:15,4:2})
    print('P4 control: q=5 |W|=34',control)
    # A negative control: removing a point from a singleton coset.
    W0=set(W); W0.remove((0,0,0,0)); neg=check(F,cols,W0)
    assert neg[2]>0
    print('P4 negative control (0000 removed): missing=',neg[2],sep='')
    print('q | construction | L | |W| | delta | cosets | missing | periods | multiplicities | result')
    for q in (3,4,5,7,8,9):
        F=Field(q); F.selftest()
        cols,W,delta,tag=plane_repair(F) if q==3 else cone(F)
        assert len(W)==q*q+delta
        L,checked,missing,periods,hist=check(F,cols,W)
        assert missing==0 and periods==1
        if q>=4: assert L==4*q-1
        print(f'{q} | {tag} | {L} | {len(W)} | {delta} | {checked} | {missing} | {periods} | {hist} | OK')
        print('  Lambda =',' '.join(''.join(map(str,c)) for c in cols))
        print('  W =',' '.join(''.join(map(str,w)) for w in sorted(W)))
        if q in (4,5):
            threshold={4:20,5:33}[q]
            print(f'  record threshold |W| <= {threshold}: {len(W)<=threshold}')
    print('ALL CHECKS PASSED')

if __name__=='__main__': main()
```

## Anhang B — unveränderte Rohausgabe des ausgeführten Codes

```text
P4 control: q=5 |W|=34 (12, 300, 0, 1, {1: 211, 2: 72, 3: 15, 4: 2})
P4 negative control (0000 removed): missing=6
q | construction | L | |W| | delta | cosets | missing | periods | multiplicities | result
3 | plane+repair | 8 | 15 | 6 | 72 | 0 | 1 | {1: 42, 2: 14, 3: 14, 4: 2} | OK
  Lambda = 1000 1100 1200 0010 0001
  W = 0000 0020 0100 0110 0120 0200 0210 0220 1001 1010 1111 1221 2002 2112 2222
4 | Frobenius r=2 | 15 | 22 | 6 | 240 | 0 | 1 | {1: 195, 3: 45} | OK
  Lambda = 0001 1001 2011 3011 1331 0331
  W = 0000 0010 0020 0030 1100 1110 1200 1230 1300 1320 2100 2130 2200 2220 2300 2310 3100 3120 3200 3210 3300 3330
  record threshold |W| <= 20: False
5 | two slopes b=4 | 19 | 37 | 12 | 475 | 0 | 1 | {1: 347, 2: 56, 3: 44, 4: 28} | OK
  Lambda = 0001 2001 1011 3011 4011 3221 0221
  W = 0000 0010 0020 0030 0040 1100 1110 1140 1200 1300 1400 1420 1430 2100 2200 2220 2230 2300 2310 2340 2400 3100 3200 3210 3240 3300 3320 3330 3400 4100 4120 4130 4200 4300 4400 4410 4440
  record threshold |W| <= 33: False
7 | two slopes b=2 | 27 | 73 | 24 | 1323 | 0 | 1 | {1: 957, 2: 168, 3: 156, 5: 42} | OK
  Lambda = 0001 2001 1011 3011 4011 5011 6011 6551 1551
  W = 0000 0010 0020 0030 0040 0050 0060 1100 1110 1120 1140 1200 1230 1250 1260 1400 1500 1600 2100 2200 2210 2220 2240 2300 2400 2430 2450 2460 2500 3100 3300 3330 3350 3360 3400 3500 3600 3610 3620 3640 4100 4130 4150 4160 4200 4300 4400 4410 4420 4440 4600 5200 5300 5310 5320 5340 5400 5500 5530 5550 5560 5600 6100 6200 6300 6500 6510 6520 6540 6600 6630 6650 6660
8 | Frobenius r=2 | 31 | 106 | 42 | 1984 | 0 | 1 | {1: 1375, 3: 588, 7: 21} | OK
  Lambda = 0001 1001 2011 3011 4011 5011 6011 7011 2771 3771
  W = 0000 0010 0020 0030 0040 0050 0060 0070 1100 1110 1200 1250 1300 1360 1400 1470 1500 1520 1600 1630 1700 1740 2100 2140 2200 2220 2300 2350 2400 2410 2500 2530 2600 2670 2700 2760 3100 3150 3200 3270 3300 3330 3400 3460 3500 3510 3600 3640 3700 3720 4100 4160 4200 4230 4300 4320 4400 4440 4500 4570 4600 4610 4700 4750 5100 5170 5200 5260 5300 5340 5400 5430 5500 5550 5600 5620 5700 5710 6100 6120 6200 6210 6300 6370 6400 6450 6500 6540 6600 6660 6700 6730 7100 7130 7200 7240 7300 7310 7400 7420 7500 7560 7600 7650 7700 7770
9 | Frobenius r=3 | 35 | 105 | 24 | 2835 | 0 | 1 | {1: 2555, 4: 280} | OK
  Lambda = 0001 1001 2011 3011 4011 5011 6011 7011 8011 7551 8551
  W = 0000 0010 0020 0030 0040 0050 0060 0070 0080 1100 1110 1120 1200 1230 1260 1300 1340 1380 1600 1650 1670 2100 2130 2160 2200 2210 2220 2300 2350 2370 2600 2640 2680 3100 3140 3180 3200 3250 3270 3300 3330 3360 3600 3610 3620 4400 4440 4480 4500 4530 4560 4700 4710 4720 4800 4850 4870 5400 5430 5460 5500 5550 5570 5700 5740 5780 5800 5810 5820 6100 6150 6170 6200 6240 6280 6300 6310 6320 6600 6630 6660 7400 7410 7420 7500 7540 7580 7700 7750 7770 7800 7830 7860 8400 8450 8470 8500 8510 8520 8700 8730 8760 8800 8840 8880
ALL CHECKS PASSED
```

SHA-256 der separat beigefügten Dateien:

- `korang4_bau.py`: `505d532ee769b1f59f7f889145512b9e3173acc3b43a8a89c0dd79e105a7fc17`
- `korang4_bau_rohausgabe.txt`: `81480ad10d9e57574ccf789808c8f3afd5d7d805bd69d367a6b8b8b1feb08e81`

## Abschluss — Ergebnistabelle

| Teilfrage | Ergebnis | Status |
|---|---|---|
| 1 — Familie | Alle Primzahlpotenzen q ≥ 3; für quadratische q ≥ 4 exakt δ₄=(q−1)√q; für andere q Formeln (4), (5) bzw. Ersatzbau. Unter 2q keine unendliche Familie; Bauhindernisse (6), (7) bewiesen. | Beweis; allgemeines Ziel o(q) offen |
| 2 — Code-Prüfung | Alle sechs q geprüft, keine fehlenden Nebenklassen, triviale Stabilisatoren; P4-Kalibrierung und Negativkontrolle bestanden; kein Rekord. Vollständiger Code und Rohdaten oben. | Beweis (endliche Prüfungen) |
| 3 — Einordnung | Beste Teilfolge q^(3/2), innerhalb der Hyperebenen-Kegel exakt optimal; L=4q−1, Unterkörper steuert die Richtungszahl; keine allgemeine Schranke behauptet. | Beweis; Ausblick Skizze |
