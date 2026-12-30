# Lemma Z · Ankerkopplung: Gesamtarray-Zählung und Würfelhierarchie

## Ergebnis zuerst

**Kein vollständiger Schluss.** Weder $L(T)=o(qQ)$ für fast alle
Schichten noch ein Widerspruch zu $D(T)\ge qQ/2$ für jedes feste C ist
bewiesen. Die Abbruchregel greift. Geliefert werden:

1. **[H] Satz A (exakte Ankersummen).** Summiert man über alle
   Ankerpaare und Ankersymbole, so ergeben die Schichtgrößen N und D
   genau Zählungen am Gesamtarray. Schwere Flächen sind
   dieselben Objekte. Die lokalen Konfliktgrade unterscheiden sich nur
   um die **Ankerkollisionen**, also höchstens um 2. Daraus folgt ein
   anker- und entropiefreies Ziel auf Ebene von S (Korollar A5):
   $N^S(a,b)=o(B)$ für alle festen $a,b$ ergibt schon Lemma Z, und
   das ist gleichwertig zu $\overline{N_T}=o(Q)$ im Schichtmittel.
   Eine Zählung, die nur über Anker summiert, liefert also nichts über
   S hinaus.
2. **[H] Satz K (Kohärenz, Ankerkopplungsidentität).** In jedem
   Teilwürfel K ist der Flächenüberschuss in allen Orientierungen
   gleich $\varepsilon(K)=|S\cap K|-q^{\dim K-2}$. In Ankersprache
   (K mit den freien Achsen $i,j,\alpha,\beta$): Die Summe der
   Überschüsse einer ij-Fläche über alle Ankersymbole ist gleich der
   Summe der Ankervielfachheiten $m_z-1$ ihrer Restwörter. Das ist die
   gesuchte Identität zwischen schweren Flächen und wechselnden
   Restwörtern.
3. **[H] Satz H (Würfelhierarchie), die stärkste allgemeine
   Kopplungsungleichung.** Für jedes $2\le r\le n$ gilt

   $$
   (q-1)B+d(q^2+q-1)\ \le\ D(S)\ \le\ \binom{n-2}{r-2}^{-1}\sum_{K:\,r\text{-Würfel}}D_K
   \ \le\ \kappa_r(q)\,q\,d\,\frac{n(n-1)}{r(r-1)} .
   $$

   $\kappa_r(q)$ ist eine rein **r-dimensionale** Extremalgröße: das
   größte $D_W/(q\,\varepsilon_W)$ über alle geradeneinfachen,
   blockierenden $W\subseteq[q]^r$. Es kommen weder Rang noch Lift noch
   q+2 vor. **Lemma Z folgt aus (K):** $\kappa_r=o(r^2)$, genauer
   $\lim_{r}\limsup_q\kappa_r(q)/r^2=0$. Das Fenster wird erst im
   letzten Schritt benutzt, quantitativ.
4. **[H] Satz W3: $\kappa_3(q)\le 2+15q^{-1/5}$, scharf bis auf
   $O(1/q)$** (lateinisches Quadrat: 2; „Zeile und Spalte voll“:
   $2+1/q$). Folge: $d\ge(3-O(q^{-1/5}))Q$. Das ist **schwächer als Satz O**
   ($d\ge3{,}01\,Q$, B). Neu ist nicht die Konstante, sondern die
   Feststellung: **Die Stufe r = 3 ist ausgeschöpft.** Kein Argument,
   das nur Dreierwürfel koppelt, kommt über 3 hinaus.
5. **[O] Genaue Hürde: (K₄), die erste echt vierdimensionale
   Kopplung.** Aus $\limsup_q\kappa_4(q)<3{,}9857$ folgte schon eine
   Konstante über Satz O. Aus $\kappa_4\to3$ (Latein-Hyperwürfel
   erreicht 3) folgte $d\ge(4-o(1))Q$. Der allgemeine Fall (K) ist
   Lemma Z. Satz K schließt bereits ein konkretes Viererwürfel-Muster
   aus: volle Flächen in den vier Orientierungen 13, 14, 23, 24 (§5.3). Ein allgemeiner Beweis fehlt.
6. **[R]/[M] Tests** bei q = 4, 5 an sieben Gesamtarrays, darunter
   das echte CA(4250; 5, 7, 5) aus `results/phase7`, an Fermat-Schichten
   (Nr. 440) für q = 4, 5, 6 und an allen 7158 Dreierwürfeln mit q = 3.
   Alle Identitäten gelten exakt, alle Ungleichungen ebenfalls.
   Bei q = 3, 4 liegt $\kappa_4$ über 3 (58/15, 83/24), die lokale
   Suche ist aber schwach (§6).

Opus · Basis [main 4e08775](https://github.com/Justus42/covering-arrays-theory/tree/4e08775) ·
[H] Handbeweis C ohne Fremdgegenlese · [R] exakte endliche Rechnung ·
[M] Messung (heuristische Suche, nur untere Schranken) ·
[Ü] übernommener Eingang · [O] offen.

## 0. Bezeichnungen

$n=q+2$, $B=q^q$, $Q=q^{q-2}$. $S\subseteq[q]^n$ ist
**geradeneinfach** (Mindestabstand $\ge2$, jede Koordinatengerade trägt
höchstens ein Wort) und **blockierend** (jede Fläche mit zwei freien
Achsen trägt ein Wort). Ferner gilt $|S|=B+d$. Für eine Fläche F ist
$e_F=|S\cap F|-1\ge0$, und je Orientierung gilt $\sum_F e_F=d$.
$h(y)=|S\cap B_1(y)|$, $D(S)=\sum_y(h(y)-1)_+$. Für $y\notin S$ ist
$\mathrm{Dir}(y)$ die Menge der Richtungen, in denen y einen
Nachbarn in S hat. Es gilt $|\mathrm{Dir}(y)|=h(y)$.
Für $x\in S$ und eine Achse i ist
$M_i(x)=\{j\ne i: e_{F_{ij}(x)}\ge1\}$ (j über alle $n-1$ Achsen),
$n^S_i(x)=|M_i(x)|$. Eine Fläche heißt schwer bei $e_F\ge aq$. Es gilt
$N^S(a,b)=\#\{(x,i,j):x\in S,\ e_{F_{ij}(x)}\ge aq,\ n^S_i(x)\le b\}$.
Die Schicht $T=T^{\alpha\beta}_{\sigma\tau}\subseteq[q]^q$ entsteht durch
Festlegen der Ankerachsen $\alpha,\beta$ auf die Symbole $\sigma,\tau$
und Streichen beider Achsen. $N_T(a,b)$, $n^T_i$, $D(T)$, $L(T)$ sind wie
in [Astra §§1–2](LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md) definiert.

**Kugelzählung (exakt).** $D(S)=|S|(1+n(q-1))-\#\{y:h(y)\ge1\}$, also

$$
D(S)\ \ge\ (q-1)B+d(q^2+q-1). \tag{0}
$$

Gleichheit gilt genau dann, wenn jeder Punkt Abstand $\le1$ von S hat.
Das echte CA(4250; 5, 7, 5) erreicht Gleichheit (§6).

## 1. Satz A: Ankersummen [H, R]

**Satz A.** Für jedes geradeneinfache, blockierende S, jedes $a>0$ und
jede ganze Zahl $b\ge0$ gilt:

* (A1) $\displaystyle\sum_{\alpha<\beta}\sum_{\sigma,\tau}N_{T^{\alpha\beta}_{\sigma\tau}}(a,b)
  =\sum_{(x,i,j):\,e_{F_{ij}(x)}\ge aq}\#\bigl\{\{\alpha,\beta\}\subseteq[n]\setminus\{i,j\}:
  |M_i(x)\setminus\{\alpha,\beta\}|\le b\bigr\}.$
* (A2) $\binom q2 N^S(a,b)\ \le\ \sum_{\text{Schichten}}N_T(a,b)\ \le\ \binom q2 N^S(a,b+2).$
* (A3) $\displaystyle\sum_{\text{Schichten}}D(T)=\sum_{y\notin S}g_n(h(y))$ mit
  $g_n(h)=\binom{n-h}2(h-1)_++h(n-h)(h-2)_++\binom h2(h-3)_+$.
* (A4) Für $x\in T^{\alpha\beta}_{\sigma\tau}$ ist
  $n^S_i(x)-n^T_i(x)=[F_{i\alpha}(x)\text{ mehrfach}]+[F_{i\beta}(x)\text{ mehrfach}]$.
  $F_{i\alpha}(x)$ ist genau dann mehrfach besetzt, wenn die Restgerade
  durch das Restwort von x in Richtung i ein Wort zu einem anderen
  ersten Ankersymbol trägt (**Ankerkollision**).

*Beweis.* Eine Fläche $F_{ij}(x)$ mit $\{i,j\}\cap\{\alpha,\beta\}=\emptyset$
liegt für das Ankerpaar $\{\alpha,\beta\}$ in genau einer Schicht, nämlich
der mit den Ankersymbolen von x. Dort ist sie die ij-Fläche durch x mit
derselben Besetzung. Also sind schwere Flächen der Schicht schwere
Flächen von S. Ebenso gilt $M^T_i(x)=M_i(x)\setminus\{\alpha,\beta\}$, das
ist (A4). Zählt man jedes Tripel $(x,i,j)$ über die Ankerpaare
außerhalb $\{i,j\}$, folgt (A1). (A2) folgt aus
$|M_i|-2\le|M_i\setminus\{\alpha,\beta\}|\le|M_i|$ und
$\binom{n-2}2=\binom q2$. Für (A3) liegt jeder Punkt y je Ankerpaar
in genau einer Schicht. Dort zählen nur die Treffer in Richtungen
außerhalb $\{\alpha,\beta\}$, das sind $h-|\mathrm{Dir}(y)\cap\{\alpha,\beta\}|$
viele. Je nachdem, ob 0, 1 oder 2 Anker in $\mathrm{Dir}(y)$ liegen,
gibt es $\binom{n-h}2$, $h(n-h)$ bzw. $\binom h2$ solche Paare. ∎

**Korollar A5 (Ziel ohne Anker und Entropie).** Gibt es ein
Fensterarray mit $d\le CQ$, so ist

$$
N^S(a,b)\ \ge\ \Bigl(1-\tfrac1q-2C\bigl(1+\tfrac3q+\tfrac2{q^2}\bigr)\bigl(a+\tfrac1b\bigr)\Bigr)B .
$$

*Beweis.* Das ist [Astra §2](LEMMA_Z_ZE_OHNE_LIFT_ASTRA.md#2-welche-schweren-flächen-zählen-h),
(3) und (4), in Länge n mit $J_n=\binom n2$ und Überschuss d:
$D(S)\le L(S)\le 4J_ndq(a+1/b)+qN^S(a,b)$. Dazu kommt (0) mit
$4J_ndq\le 2C(1+3/q+2/q^2)\,qB$. ∎

Mit (A2) heißt das: Im Mittel über alle $\binom n2q^2$ Schichten ist
$N_T(a,b)\ge(1-o(1))(1-2C(a+1/b))Q$. Also gilt

$$
(Z_S):\ N^S(a,b)=o(B)\ \forall a,b\ \Longrightarrow\ \text{Lemma Z},\qquad
(Z_S)\iff \overline{N_T(a,b)}=o(Q)\ \forall a,b .
$$

**Antwort auf Frage 1.** Schwere Flächen, Restwörter und kleine
Konfliktgrade verteilen sich über die Anker *genau* wie in (A1)–(A4).
Über die Anker summiert entsteht nichts Neues: Jede Schichtzählung ist
eine Zählung an S, verschoben um höchstens zwei Ankerkollisionen. Eine
echte Kopplung muss die **Anker als freie Achsen** benutzen. Das leisten
Satz K und Satz H.

## 2. Satz K: Kohärenz [H, R]

**Satz K.** Sei K ein Teilwürfel mit freier Achsenmenge A, $|A|=r\ge2$,
und $\varepsilon(K)=|S\cap K|-q^{r-2}$. Für jedes Paar $\{i,j\}\subseteq A$ gilt

$$
\sum_{F\subseteq K,\ F\text{ vom Typ }ij}e_F=\varepsilon(K)\ \ge0,\qquad
\sum_{K\text{ vom Typ }A}\varepsilon(K)=d .
$$

*Beweis.* Die $q^{r-2}$ Flächen vom Typ ij zerlegen K, und jede trägt
mindestens ein Wort. ∎

**Ankerform.** Nimm $A=\{i,j,\alpha,\beta\}$. Das Restwort $\rho$ legt die übrigen
$q-2$ Koordinaten fest. Für $z\in[q]^q$ sei $m_z\ge1$ die Zahl der Wörter
von S über z, also die Zahl der Ankerpaare. Blockierung der
$\alpha\beta$-Flächen ergibt $m_z\ge1$. Dann gilt

$$
\sum_{\sigma,\tau}e_{T^{\alpha\beta}_{\sigma\tau}}\bigl(F_{ij}(\rho)\bigr)
=\sum_{u,v\in[q]}\bigl(m_{(\rho,u,v)}-1\bigr).\tag{K1}
$$

Eine schwere ij-Fläche in *einer* Schicht ($e\ge aq$) erzwingt also
mindestens $aq$ überzählige Ankerpaare unter den $q^2$ Restwörtern
dieser Fläche. Mit $A=\{i,j,\alpha\}$ und festem $\tau$ erhält man die
Kopplung über das erste Ankersymbol:
$\sum_{\sigma}e_{T_{\sigma\tau}}(F_{ij}(\rho))=\sum_v e(F_{i\alpha}\text{ bei }x_j=v)$.
Der Überschuss schwerer Flächen über alle Ankersymbole ist gleich dem
Überschuss der Flächen mit freier Ankerachse.

Satz K ist eine Identität. Sie schließt nichts aus. Ihre Kraft liegt
darin, dass sie in **jedem Teilwürfel** gilt. Satz H macht daraus eine
Ungleichung.

## 3. Satz H: Würfelhierarchie [H, R]

Für einen r-Würfel K sei $h_K(y)=|S\cap K\cap B_1(y)|$ (Treffer nur in
Richtungen aus A) und $D_K=\sum_{y\in K}(h_K(y)-1)_+$.

**Satz H.** Für jedes geradeneinfache S und $2\le r\le n$:
$\ D(S)\le\binom{n-2}{r-2}^{-1}\sum_K D_K$.

*Beweis.* Für $y\notin S$ mit $h=h(y)\ge2$ ist
$h-1=\sum_{\{i,j\}\subseteq\mathrm{Dir}(y)}2/h$. Jedes Paar
$\{i,j\}\subseteq\mathrm{Dir}(y)$ liegt in genau $\binom{n-2}{r-2}$ Würfeln
$K\ni y$ vom Typ $A\supseteq\{i,j\}$. Dort ist
$\{i,j\}\subseteq\mathrm{Dir}_K(y)=\mathrm{Dir}(y)\cap A$ und
$h_K(y)\le h$, also $2/h\le 2/h_K(y)$. Umgekehrt ist jedes Paar in
$\mathrm{Dir}_K(y)$ ein Paar in $\mathrm{Dir}(y)$. Summiert:
$\binom{n-2}{r-2}D(S)\le\sum_K\sum_{y\in K}\sum_{\{i,j\}\subseteq\mathrm{Dir}_K(y)}2/h_K(y)=\sum_KD_K$. ∎

**Definition.** $\kappa_r(q)=\max D_W/(q\,\varepsilon_W)$ über alle
geradeneinfachen, blockierenden $W\subseteq[q]^r$ mit $\varepsilon_W\ge1$.
Bei $\varepsilon_W=0$ ist $D_W=0$: Jede Fläche trägt dann genau ein Wort,
und zwei Wörter im Abstand 2 lägen in einer gemeinsamen Fläche.

**Korollar H1.** Mit (0) und Satz K ($\sum_K\varepsilon(K)=\binom nr d$):

$$
(q-1)B+d(q^2+q-1)\le \kappa_r(q)\,q\,d\,\frac{n(n-1)}{r(r-1)},\qquad
d\ \ge\ \frac{(q-1)q^2\,Q}{\kappa_r(q)\,q(q+2)(q+1)/(r(r-1))-(q^2+q-1)} .
$$

Ist $\limsup_q\kappa_r(q)\le\kappa<r(r-1)/C$, so gibt es für große q kein
Fensterarray mit Konstante C.

**Korollar H2 (Struktur).**
(a) $\kappa_r(q)/\binom r2$ fällt in r. Wende Satz H innerhalb eines
r-Würfels mit $s<r$ an.
(b) $\kappa_2(q)=1$, denn $D_F=e(e+1)\le qe$. Das ist die bekannte
Bilanz erster Ordnung $d\ge(2-o(1))Q$ (Nr. 56).
(c) $\kappa_r(q)\ge r-1$ für alle r wegen des Latein-Hyperwürfels
$\{x:\sum x\equiv0\}$: Jeder Nichtwortpunkt hat $h=r$, also
$D=(r-1)(q^r-q^{r-1})=(r-1)q\,\varepsilon$. Auf Stufe r ist daher höchstens
$d\ge(r-o(1))Q$ erreichbar.

**Korollar H3 (Reduktion).** Gilt
$(K):\ \lim_{r\to\infty}\limsup_{q\to\infty}\kappa_r(q)/r^2=0$, so gilt Lemma Z.
Die Vermutung $(K_r):\ \limsup_q\kappa_r(q)=r-1$ für jedes feste r
ergäbe $d\ge(r-o(1))Q$ für jedes r.

**Schichtform.** Dieselbe Rechnung in Länge q ergibt
$D(T)\le\kappa_r(q)\,q\,c_T\,q(q-1)/(r(r-1))$. Für typische Schichten
gilt $c_T=(1+o(1))d/q^2$ [Ü, Satz E]. Dann widerspricht das Astras
$D(T)\ge(1-o(1))qQ$ genau für $C<r(r-1)/\kappa_r$, wie in Korollar H1.
Mit nur (iii) ($c_T\le 2CQ/q^2$) verliert man den Faktor 2.

**Fermat-Prüfstein.** Die Ungleichungen in Satz H und im Folgenden
gelten für *jede* geradeneinfache Menge, auch für die Fermat-Schichten
(geprüft, §6). Ein Widerspruch entsteht erst durch Vergleich mit (0) bei
kleinem d. Das Fenster geht also quantitativ ein. Bei der Fermat-Schicht
ist $qc_T/Q\approx2{,}6$. Dort ist auch $L(T)/(qQ)\approx4{,}6$: Ohne
Fenster ist $L(T)=o(qQ)$ falsch.

## 4. Satz W3: die Stufe r = 3 [H, R]

Ein geradeneinfaches, blockierendes $W\subseteq[q]^3$ ist ein partielles
lateinisches Quadrat (Zeile, Spalte, Symbol), in dem jede Zeile, jede
Spalte und jedes Symbol vorkommt. Es hat $N=q+\varepsilon$ Zellen. Die
drei Arten von **Linien** (Zeile, Spalte, Symbolklasse) sind die Flächen
des Würfels. Linie $\ell$ hat $r_\ell=1+a_\ell$ Zellen, und je Art gilt
$\sum a_\ell=\varepsilon$. Zwei Linien verschiedener Art haben höchstens eine
gemeinsame Zelle. Für einen Punkt $y=(u,v,t)\notin W$ zählt $h(y)$, ob die
Zelle $(u,v)$ besetzt ist, ob t in Zeile u steht und ob t in Spalte v
steht.

**Satz W3.** Mit $P=\sum_\ell r_\ell(r_\ell-1)$ über alle $3q$ Linien und
$T_3=\#\{y:h(y)=3\}$ gilt:

* (a) $D=P-T_3$.
* (b) Für $\varepsilon\le q$: $D\le P\le(2q+3)\varepsilon$.
* (c) Stets: $D\le P/3+(q-1)N\le(2q-1)\varepsilon+q(q-1)$.
* (d) Für $q\le\varepsilon\le Kq$ und $\theta q\ge2$:
  $D\le P\le\bigl(2+3\theta+12K^2/(\theta^2q)\bigr)\,q\varepsilon$.

Mit $\theta=q^{-1/5}$ und $K=q^{1/5}$ folgt **$\kappa_3(q)\le2+15q^{-1/5}$**. Dagegen
ist $\kappa_3(q)\ge2+1/q$: Zeile 0 voll mit $(0,v,v)$ und Spalte 0 voll
mit $(u,0,2u)$, q ungerade. Dann ist $\varepsilon=q-1$ und
$D=(q-1)(2q+1)$.

*Beweis.* (a) $\sum_y\binom{h(y)}2=P$: Jedes Trefferpaar bei y liegt auf
genau einer Linie durch eine der beteiligten Zellen. Für Zeilen zählt
man Paare (Zelle, anderes Symbol derselben Zeile), das sind
$\sum r_\ell(r_\ell-1)$. Weiter ist $(h-1)_+=\binom h2-[h=3]$ für $h\le3$.

(b) Je Art ist $P_o=\sum r_\ell a_\ell\le m_o\varepsilon$ mit größter
Linienlänge $m_o\le\min(q,\varepsilon+1)$. Die drei größten Linien
(je eine Art) schneiden sich paarweise in höchstens einer Zelle. Also gilt
$m_R+m_C+m_S-3\le N=q+\varepsilon$, und damit
$P\le\varepsilon\min(3(\varepsilon+1),\,q+\varepsilon+3)\le(2q+3)\varepsilon$ für $\varepsilon\le q$.

(c) Für eine Zelle x seien $R(x),C(x),S(x)$ die anderen Zellen ihrer Zeile,
ihrer Spalte bzw. ihrer Symbolklasse. Die Symbole von $R(x)$ und von $C(x)$
liegen in $[q]\setminus\{\sigma(x)\}$. Mit
$I_x=|\sigma(R(x))\cap\sigma(C(x))|$ folgt $|R|+|C|-I_x\le q-1$, analog
$|R|+|S|-J_x\le q-1$ (Spalten) und $|C|+|S|-K_x\le q-1$ (Zeilen). Jede
der Summen $\sum_xI_x$, $\sum_xJ_x$, $\sum_xK_x$ ist $T_3$: Jeder
Punkt mit $h=3$ ist ein Dreieck aus drei Zellen mit genau einer Ecke je
Typ. Summiert ergibt das $2P-3T_3\le3(q-1)N$. Dann ist
$D=P-T_3\le P/3+(q-1)N$, und es gilt $P\le3q\varepsilon$.

(d) Nenne eine Linie schwer bei $r_\ell\ge\theta q$. Leichte Linien
tragen je Art höchstens $\theta q\sum a_\ell\le\theta q\varepsilon$ zu P bei,
schwere höchstens $q\,\varepsilon^o_H$ mit $\varepsilon^o_H=\sum_{\text{schwer}}a_\ell$.
Es gibt je Art $h_o\le\varepsilon/(\theta q-1)\le2K/\theta$ schwere Linien.
Ihre Zellmengen $X_o$ haben $|X_o|=\varepsilon^o_H+h_o$ und
$|X_o\cap X_{o'}|\le h_oh_{o'}$. Also gilt
$\sum_o\varepsilon^o_H\le N+\sum_{o<o'}h_oh_{o'}-\sum_oh_o\le q+\varepsilon+12K^2/\theta^2$.
Daraus folgt $P\le q(q+\varepsilon+12K^2/\theta^2)+3\theta q\varepsilon$. Für
$\varepsilon\ge q$ ist $q^2\le q\varepsilon$ und $12qK^2/\theta^2\le(12K^2/\theta^2)\varepsilon$.

Zusammen: Für $\varepsilon\le q$ ist das Verhältnis $\le2+3/q$ nach (b),
für $q\le\varepsilon\le Kq$ ist es $\le2+15q^{-1/5}$ nach (d), für
$\varepsilon\ge Kq$ ist es $\le2+1/K$ nach (c). ∎

**Korollar W3.** $d\ge(3-O(q^{-1/5}))\,Q$ für jedes geradeneinfache,
blockierende S. Das ist Korollar H1 mit r = 3.

**Einordnung.** Satz O ([THEOREMS](../THEOREMS.md), Zeile „Satz O (Q mit M und N)“, **B**) gibt schon
$d\ge3{,}01\,Q$ für $q\ge48559$. Nr. 237 (**B**) gibt unter
Zusatzannahmen den Faktor 6, mit einer verwandten Dreierwürfel-Idee.
W3 bringt also **keine neue Konstante**. Er bestimmt aber die Stufe 3
der Hierarchie exakt: $\lim_q\kappa_3(q)=2$. Damit ergibt jede
Anwendung von Satz H mit $r=3$ höchstens $3+o(1)$.

## 5. Wo es zu schwach ist, und die genaue Hürde [O]

**5.1 Warum $L(T)=o(qQ)$ nicht folgt.** Das Grenzbeispiel „Zeile und
Spalte voll“ aus Satz W3 ist genau das Muster, das Astras Zählung
offenlässt. Zwei schwere Flächen (sogar volle) liegen in verschiedenen
Orientierungen eines Dreierwürfels. Jedes ihrer Wörter liegt im
Würfel in höchstens zwei mehrfach besetzten Flächen, also $n_i\le2$.
Die Ecken haben fast überall $h=2$. Der Überschuss je Orientierung ist
nur $q-1$. Jede Ungleichung, die nur Dreierwürfel koppelt, muss
dieses Muster zulassen. Dazu gehört jede Kombination von Satz A, Satz K
mit $r\le3$ und Satz W3. Mehr als $d\ge(3+o(1))Q$ ist damit nicht zu
holen, und $N^S=o(B)$ schon gar nicht.

**5.2 Die Hürde.** Die erste offene Stufe ist

$$
(K_4):\qquad \limsup_{q\to\infty}\kappa_4(q)\ \le\ 3 .
$$

Jede Schranke $\limsup\kappa_4<12/3{,}0108\approx3{,}9857$ ergäbe über
Korollar H1 eine Konstante über Satz O. $(K_4)$ selbst ergäbe
$d\ge(4-o(1))Q$, der Latein-Hyperwürfel zeigt $\kappa_4\ge3$. Lemma Z
verlangt (K), also $\kappa_r=o(r^2)$. Das ist eine Familie
**endlichdimensionaler** Extremalprobleme über blockierende Mengen in
$[q]^r$ mit festem r. Lift, Korang und die Länge q+2 kommen darin
nicht vor. Die Länge q+2 geht nur über (0) ein. Unbekannt ist, ob
$\kappa_r$ für festes r bei großem q wirklich bei r − 1 bleibt. Bei
r = n kann es größer sein: Ein Array mit $d=\lambda qQ$ hat nach (0)
$\kappa_n\ge(1+1/\lambda-o(1))q$.

**5.3 Was vierdimensional schon greift [H].** Sei K ein Viererwürfel
mit $\varepsilon(K)=q-1$ und $q\ge3$. Dann kann K nicht in den vier
Orientierungen $\{1,3\},\{1,4\},\{2,3\},\{2,4\}$ je eine volle Fläche
tragen. Das Muster ist das vierdimensionale Gegenstück zu „Zeile und
Spalte voll“ aus 5.1. Seinen Wert $D/(q\varepsilon)$ haben wir nicht berechnet.

*Beweis.* Die volle Fläche $F_{13}$ liegt in einem Dreierwürfel
$C=F_{13}+e_2$ (Typ 123). Nach Satz K ist $\varepsilon(C)\ge q-1=\varepsilon(K)$.
Da alle Teilwürfel-Überschüsse nichtnegativ sind und sich zu
$\varepsilon(K)$ summieren, liegt der ganze 12- und 23-Überschuss von K in C.
Also liegt auch $F_{23}$ in C. Wegen $|C\cap S|=2q-1$ ist
$C\cap S=F_{13}\cup F_{23}$ mit einem gemeinsamen Wort. Damit trägt jede
12-Fläche von C außerhalb der Höhe dieses Wortes genau zwei Wörter. Der
12-Überschuss von K verteilt sich also auf q − 1 Flächen mit e = 1.
Dasselbe Argument für $F_{14}$, $F_{24}$ und den Würfel $F_{14}+e_2$
(Typ 124) legt den 12-Überschuss in diesen zweiten Würfel. Der Schnitt
beider Würfel ist eine einzige 12-Fläche, und sie müsste alle $q-1\ge2$
Einheiten tragen. Widerspruch. ∎

Das ist der Typ von Kopplung, den $(K_4)$ allgemein braucht. In Dreierwürfeln
allein ist jedes der vier Teilmuster zulässig (5.1). Erst die
Kohärenz über zwei Dreierwürfel desselben Viererwürfels schließt es aus.
Eine Fassung für allgemeines ε und beliebige Mischungen schwerer und
leichter Flächen fehlt.

**5.4 Rechenaufwand.** Eine belastbare Messung von $\kappa_4(q)$ für
$q\ge5$ braucht eine echte Optimierung (ILP/SAT) über
$q^4$ Variablen. Das liegt außerhalb der Standardbibliothek und des
Rahmens von zwei CPU-Stunden. Satz H ist selbst das reduzierende Lemma:
Er ersetzt die Länge q+2 durch feste Dimension r.

## 6. Kontrollen [R], [M]

Aus dem Repo mit Python 3.10+ und Bash, nur Standardbibliothek, etwa eine
CPU-Minute:

    bash scripts/fernziel/lemma_z_ankerkopplung/run_all.sh

[Prüfer](../../scripts/fernziel/lemma_z_ankerkopplung/check.py) ·
[Referenzausgabe](../../scripts/fernziel/lemma_z_ankerkopplung/reference.txt) ·
[SHA256SUMS](../../scripts/fernziel/lemma_z_ankerkopplung/SHA256SUMS)

**Teil A, Gesamtarrays $S\subseteq[q]^{q+2}$ [R].** Sieben Objekte:
- Paritätshülle, lexikographisch bzw. zufällig minimal reduziert, je für q = 4, 5;
- ein Korang-3-Lift für q = 5 ($|W|=9$), einmal mit 60 zufälligen Zusatzwörtern (gestört);
- das echte CA(4250; 5, 7, 5) aus `results/phase7`, nur gelesen.

Für jedes Objekt werden exakt geprüft:
- Gültigkeit;
- (0);
- $D\le L$;
- (A1)–(A3) durch direkte Berechnung aller $\binom n2q^2$ Schichten gegen die Formel am Gesamtarray;
- Satz K in allen Dreier- und Viererwürfeln;
- Satz H für r = 2, 3, 4;
- alle Ungleichungen aus Satz W3 in jedem Dreierteilwürfel, 1280 bzw. 21875 Stück.

| Objekt | d/Q | $N^S/B$ | max $D_K/(q\varepsilon_K)$ r = 2, 3, 4 | $D/H_3$ | $H_3/(2\binom n3d)$ |
|---|---:|---:|---|---:|---:|
| q=4 Hülle lex. | 27,19 | 0,078 | 1,00 · 2,25 · 3,30 | 0,551 | 0,987 |
| q=4 Hülle zufällig | 16,69 | 0,281 | 1,00 · 2,25 · 3,27 | 0,660 | 0,902 |
| q=5 Hülle lex. | 56,98 | 0,230 | 1,00 · 2,20 · 3,25 | 0,472 | 0,966 |
| q=5 Hülle zufällig | 32,18 | 0,019 | 1,00 · 2,20 · 2,94 | 0,609 | 0,806 |
| q=5 Korang-3-Lift | 20,00 | 0,800 | 0,80 · 1,70 · 3,10 | 0,702 | 0,804 |
| q=5 CA(4250) | 9,00 | 1,240 | 0,80 · 2,00 · 3,13 | 0,807 | 0,710 |
| q=5 Lift gestört | 20,48 | 0,707 | 1,00 · 1,76 · 3,10 | 0,697 | 0,803 |

Hier ist $H_3=\sum_CD_C/q$. N verwendet $e\ge2$ und $n_i\le2$.
Beobachtungen:
- Das CA(4250) erfüllt (0) mit Gleichheit. Jeder Punkt von $[5]^7$ hat
  Abstand $\le1$, kein einziges Wort lässt sich hinzufügen (20000
  Versuche, 0 zulässig).
- Der Verlust in Satz H (Spalte $D/H_3$) entsteht an Punkten mit
  $h\ge4$.
- Die Spalte $H_3/(2\binom n3d)$ zeigt, wie weit die Würfel vom Grenzwert
  $\kappa_3=2$ entfernt sind.
- Bei q = 4, 5 sind beide Faktoren von Ordnung 1. Die Schranke aus
  r = 3 bleibt weit unter dem wahren d (Ausgabezeile „Grenzwert
  kappa_3=2“).
- Die lokalen Werte auf Stufe 4 liegen bei 2,94 bis 3,30, also in der
  Nähe von $r-1=3$.

**Teil B, Fermat-Schichten (Nr. 440) [R].** q = 4, 5, 6 (n = 3, 4, 5,
für n = 4 mit $\mathbb F_4$):

| q | $qc_T/Q$ | $D/(qQ)$ | $L/(qQ)$ | max $D_C/(q\varepsilon_C)$, r = 3 |
|---:|---:|---:|---:|---:|
| 4 | 3,250 | 2,266 | 4,828 | 2,125 |
| 5 | 2,840 | 2,096 | 4,650 | 1,600 |
| 6 | 2,644 | 2,064 | 4,572 | 1,417 |

Satz K, Satz H und die Ungleichungen aus W3 gelten. Fermat liegt um den
Faktor q außerhalb des Fensters und hat $L(T)=\Theta(qQ)$, siehe §3.

**Teil C, Würfel allein.**
- [R] q = 3: Alle 7158 partiellen lateinischen Quadrate, in denen jede
  Linie vorkommt. Alle Ungleichungen aus W3 gelten. Das Maximum
  $D/(q\varepsilon)=7/3=2+1/q$ wird bei $\varepsilon=2$ erreicht.
- [R] Lateinisches Quadrat: genau 2 (q = 5, 7, 9).
- [R] „Zeile und Spalte voll“: genau $2+1/q$.
- [R] Latein-Hyperwürfel: genau r − 1 (r = 4 bei q = 3, 4; r = 5 bei q = 3).
- [M] Lokale Suche mit Schwellenakzeptanz, drei Starts:
  - r = 3: 9/4 bei q = 4, 2 bei q = 5, 41/21 bei q = 6. Die Suche
    findet die bekannten $2+1/q$ für $q\ge5$ nicht, ist also schwach.
  - r = 4: 58/15 ≈ 3,87 bei q = 3, 83/24 ≈ 3,46 bei q = 4,
    2,87 bei q = 5 (unter dem Latein-Wert 3).
  - Das spricht für $\kappa_4(q)=3+O(1/q)$ wie bei r = 3. Belastbar
    ist es nicht.

## 7. Was nicht gemacht wurde

* Kein Beweis von $L(T)=o(qQ)$ und kein Widerspruch für C ≥ 3. Der
  stärkste bewiesene Ausschluss ($C<3$) liegt unter Satz O.
* $(K_4)$ ist weder bewiesen noch belastbar gemessen. Die Suche in Teil C
  ist eine Heuristik ohne Optimalitätsaussage.
* Keine Einzelbeweise für feste Korangzahlen, keine δ = 3.
* Keine Fremdgegenlese. Alle [H] sind C.
* RUN_LOG, THEOREMS, STATUS und ANSAETZE sind unverändert (Auftrag).
