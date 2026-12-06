# K3-POLYNOM — Prosa für die polynomialen Fassungen von K3

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude (Opus) · **Ein Durchgang, Status C für die neuen Beweiswege, keine Selbstabnahme.**

## 0. Ergebnis und Quellenstand

**Ergebnis:** Alle drei verlangten Schritte tragen. Das gewichtete Dreieckslemma (W) folgt ohne Spektralsatz und sogar ohne gesonderten Hölder-Aufruf aus endlichen Cauchy–Schwarz-Ungleichungen. Die universell quantifizierte Fassung (b) ist äquivalent zur endlichen Prosa-K3-fin, nicht bloß eine schwächere hinreichende Fassung für die Asymptotik. Fassung (c) folgt aus (b) mit festen rationalen Parametern und einem vollständig polynomialen Widerspruchsargument. Insbesondere wird dieselbe Konstante 9/4 in der fünften Potenz erreicht. Es werden weder K1 noch K2 als Eingang benötigt.

**Präzisierungen:** Bei (b) muss die Quantifizierung über Y erhalten bleiben; ein einzelnes übergroßes Y kann die endliche Bedingung leer machen. Die Aussage der Machbarkeitsskizze, alle o(1)-Terme seien Quotienten von Polynomen in q, ist wörtlich zu stark: die Budgets hängen auch von d ab, und der ursprüngliche Wurzelterm ist kein solcher Quotient. Unten werden die benötigten Kleinheitsaussagen stattdessen durch explizite polynomiale Ungleichungen mit festen rationalen Koeffizienten abgesichert. Das ist eine Ausarbeitung des skizzierten Beweiswegs, keine Änderung der Sätze. Keine mathematische Lücke in K3 gefunden.

Nur lesend: `Justus42/covering-arrays-theory`, `main @ 0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139` ([Merge PR #195](https://github.com/Justus42/covering-arrays-theory/commit/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139)). Gelesen über GitHub:

| Datei / Abschnitt unter `docs/fernziel/` | Blob-SHA |
|---|---|
| [AUFTRAG_K3_POLYNOM.md](https://github.com/Justus42/covering-arrays-theory/blob/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139/docs/fernziel/AUFTRAG_K3_POLYNOM.md) | `754b295c61a4bbee523d7c9bd33e690094cee153` |
| [K3_LEAN_MACHBARKEIT.md](https://github.com/Justus42/covering-arrays-theory/blob/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139/docs/fernziel/K3_LEAN_MACHBARKEIT.md), insbesondere §1, §2 Glieder 7–11, §5 | `01966bb171813700eed58bc2829b2c7ce9bb06be` |
| [R1_KOPPLUNG_SUPERLINEAR.md](https://github.com/Justus42/covering-arrays-theory/blob/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), §§2, 4, 6, 7 | `111e87f4e4c1808a55895763fb79e4492a59de83` |
| [R1_GEGENLESE_K_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139/docs/fernziel/R1_GEGENLESE_K_CLAUDE.md), ganz | `300d842a8591b80b9279e52ccdb798d3cef090eb` |
| [K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/0bf6e0f0af7b65e2938f0f9f09fdee3c40b91139/docs/fernziel/K3_STUFE_A_LEAN_ABNAHME_CLAUDE.md), ganz | `f64ca5af85c828ebe18171616016a35c75ecff22` |

**Belegarten:** B = bereits gegengelesene Prosaaussagen (K1–K3, insbesondere §§2, 4, 6, 7); A gemäß der vorliegenden Stufe-A-Abnahme = (2.4), Paritätslemma und Kopplung (4.1), nicht unabhängig hier erneut in Lean ausgeführt; Herleitung C = die hier ausgeschriebenen neuen Beweiswege. Keine numerischen Experimente benötigt oder ausgeführt. Kein Neuheitsurteil, keine Repo-Änderung, kein Lean-Code.

## 1. (W) ohne Spektralsatz (Herleitung C)

### 1.1 Voraussetzungen und Aussage

Sei k eine nichtnegative ganze Zahl. Auf den ungeordneten Paaren verschiedener Knoten eines einfachen Graphen seien nichtnegative reelle Gewichte w_{ij} gegeben (fehlende Kanten Gewicht 0). Erweitere sie symmetrisch durch w_{ji}=w_{ij} und w_{ii}=0. Setze

$$P_w=\sum_{i<j} w_{ij}.$$

Sei $\mathcal T$ eine Menge von R verschiedenen ungeordneten Dreiermengen, die Dreiecke des Graphen sind. Für jedes $J\in\mathcal T$ sei $0\le u_J\le \min_{\{i,j\}\subset J}w_{ij}$. Es genügt sogar, dass die Dreiermengen beliebig sind und diese Schranken gelten. Keine Orientierung, keine Multimenge von Tripeln.

Zu zeigen ist die polynomial geschriebene Ungleichung

$$\boxed{36\left(\sum_{J\in\mathcal T}u_J\right)^3\le8P_w^3R.}\tag{W-pol}$$

Die Fälle R=0 oder P_w=0 sind trivial: alle relevanten Summanden verschwinden. Im Folgenden sind die Zahlen nichtnegativ, so dass Potenzieren und Ziehen der nichtnegativen Wurzeln die Ordnung erhalten.

### 1.2 Matrixabschätzung

Definiere die reelle k×k-Matrix W durch $W_{ij}=\sqrt{w_{ij}}$. Dann ist W symmetrisch, eintragsweise nichtnegativ und hat Nulldiagonale. Auch $W^2$ ist symmetrisch. Für eine reelle Matrix X setze $\|X\|_F^2=\sum_{i,j}X_{ij}^2$; die Frobeniusnorm ist die nichtnegative Wurzel hiervon.

Durch Ausmultiplizieren der Spur, ohne Diagonalisierung,

$$\operatorname{tr}(W^3)=\sum_{i,j,l}W_{ij}W_{jl}W_{li}=6\sum_{i<j<l}\sqrt{w_{ij}w_{jl}w_{il}}.\tag{1.1}$$

Tritt ein Index doppelt auf, enthält das Produkt einen Diagonaleintrag und ist null. Für drei verschiedene Indizes sind wegen der Symmetrie alle sechs Anordnungen gleich. Die rechte Seite ist nichtnegativ. Ferner

$$\|W\|_F^2=\sum_{i,j}w_{ij}=2P_w=\operatorname{tr}(W^2).\tag{1.2}$$

Nun gilt wegen der Symmetrie von $W^2$

$$\operatorname{tr}(W^3)=\sum_{i,j}W_{ij}(W^2)_{ji}=\sum_{i,j}W_{ij}(W^2)_{ij}.$$

Cauchy–Schwarz für die k² Einträge liefert

$$\operatorname{tr}(W^3)\le\|W\|_F\|W^2\|_F.\tag{1.3}$$

Die nächste Normabschätzung wird nicht als spektrale oder operatornormbezogene Eigenschaft vorausgesetzt. Für jedes i,j gilt erneut durch Cauchy–Schwarz

$$((W^2)_{ij})^2=\left(\sum_l W_{il}W_{lj}\right)^2\le\left(\sum_l W_{il}^2\right)\left(\sum_l W_{lj}^2\right).$$

Summe über i,j und Faktorisieren der getrennten Summen:

$$\begin{aligned}
\|W^2\|_F^2&\le\sum_{i,j}\left(\sum_l W_{il}^2\right)\left(\sum_l W_{lj}^2\right)\\
&=\left(\sum_{i,l}W_{il}^2\right)\left(\sum_{l,j}W_{lj}^2\right)=\|W\|_F^4.
\end{aligned}$$

Somit $\|W^2\|_F\le\|W\|_F^2$. Zusammen mit (1.2) und (1.3):

$$0\le\operatorname{tr}(W^3)\le\|W\|_F^3=(2P_w)^{3/2},\qquad (\operatorname{tr}(W^3))^2\le8P_w^3.\tag{1.4}$$

Symmetrie wird für die Spurrechnung und den Faktor 6 gebraucht; die Frobenius-Produktabschätzung selbst gilt auch ohne Symmetrie. Nichtnegativität sichert die Definition der Wurzeln und die Monotonie beim Quadrieren sowie beim Erweitern der Dreieckssumme.

### 1.3 Dreieckssumme und Schluss

Schreibe $U=\sum_{J\in\mathcal T}u_J$ und $V_*=\sum_{J\in\mathcal T}u_J^{3/2}$. Aus $u_J\le w_{ij},w_{jl},w_{il}$ folgt durch Multiplikation $u_J^3\le w_{ij}w_{jl}w_{il}$. Also

$$0\le V_*\le\sum_{J\in\mathcal T}\sqrt{w_{ij}w_{jl}w_{il}}\le\frac{\operatorname{tr}(W^3)}6.\tag{1.5}$$

Die letzte Abschätzung benutzt, dass $\mathcal T$ verschiedene ungeordnete Dreiermengen enthält, und dass alle Summanden nichtnegativ sind. Für die noch benötigte Hölder-Ungleichung genügt folgende elementare Form. Setze $a_J=\sqrt{u_J}$. Dann

$$U^2=\left(\sum_J a_J^{3/2}a_J^{1/2}\right)^2\le\left(\sum_J a_J^3\right)\left(\sum_J a_J\right)=V_*\sum_J a_J,$$

$$\left(\sum_J a_J\right)^2\le R\sum_J a_J^2=RU.$$

Somit $U^4\le V_*^2 RU$. Falls U=0 ist der Schluss trivial; andernfalls Division durch U ergibt $U^3\le RV_*^2$. (Dies ist genau die benötigte Hölder-Folge, ohne Jensen.) Mit (1.5) und (1.4) folgt

$$36U^3\le36RV_*^2\le R(\operatorname{tr}(W^3))^2\le8P_w^3R.$$

Damit (W-pol). Eintragsweise reelle Wurzeln bleiben zulässig; die algebraische Zielform hat keine gebrochenen Exponenten. Die Potenzen $a_J^{3/2}$ und $a_J^{1/2}$ in der Cauchy–Schwarz-Anwendung sind lediglich Schreibweisen für $a_J\sqrt{a_J}$ und $\sqrt{a_J}$; kein allgemeines `rpow` erforderlich.

### 1.4 Vergleich mit sämtlichen relevanten Anwendungen der Prosa

Da alle Größen nichtnegativ sind, ist (W-pol) exakt äquivalent zu

$$U\le c_0P_w R^{1/3},\qquad c_0=\frac2{6^{2/3}},\qquad c_0^3=\frac8{36}=\frac29.$$

Dies ist wörtlich (W) in §6.1. Die Spezialfälle:

- **(6.1):** w ist die 0/1-Kantenindikatorfunktion eines einfachen Graphen, h die Zahl der Kanten, t_\triangle die Zahl seiner Dreiecke. Wähle $\mathcal T$ als die Menge aller Dreiecke und $u_J=1$. Dann U=R=t_\triangle und P_w=h. Bei $t_\triangle>0$ liefert (W-pol) nach Division durch $t_\triangle$ die Form $36t_\triangle^2\le8h^3$. Bei $t_\triangle=0$ gilt sie unmittelbar. Dies ist genau $t_\triangle\le (2h)^{3/2}/6$; der Fall h=0 ist eingeschlossen.
- **(6.2):** Für jede Zeile r eines CA setze $w_{ij}=\delta_{ij}(r)$, $\mathcal T=\{J:m_J(r)>0\}$, $u_J=m_J(r)$. (2.3) liefert die Voraussetzungen. U=H(r), R=R(r), P_w=P(r) im Sinn von §6.2. Also $36H(r)^3\le8P(r)^3R(r)$, die exakte Kubikform von (6.2). Kein Schritt aus K1 wird für diese endliche Aussage benötigt.
- **(7.1):** Verwende $w_{ij}=\min(\delta_{ij}(r),b)$, dieselbe Menge $\mathcal T$ und $u_J=\min(m_J(r),b)$. U=$H_{\rm klein}(r)$, P_w=$P_b(r)$. Die Ungleichung lautet $9H_{\rm klein}(r)^3\le2P_b(r)^3R(r)$.
- **(7.2):** Jedes J mit $m_J(r)>b$ ist Dreieck im einfachen Graphen mit Kanten $\delta_{ij}(r)>b$. Jeder Summand $(m_J(r)-b)_+$ ist höchstens d. Also $H_{\rm groß}(r)\le d t_\triangle$, und Quadrieren mit (6.1) liefert $36H_{\rm groß}(r)^2\le8d^2h_b(r)^3$.

Insbesondere gehen beim spektralfreien Ersatz weder ein Faktor noch eine Voraussetzung verloren. Der nachfolgende K3-Abschluss benutzt nur die letzten beiden Spezialfälle, nicht die asymptotische Auswertung von K2.

## 2. Fassung (b) von K3-fin (Herleitung C)

### 2.1 Eingänge und Vorzeichen

Sei q≥3 ungerade, k=q+2, A ein beliebiges `CA(N;3,k,q)`; Zeilen indiziert, Wiederholungen erlaubt. Aus der vollständigen Belegung eines Spaltentripels folgt $N\ge q^3>0$. Setze $d=N-q^3$ als ganze Zahl, nicht als unkontrollierte natürliche Subtraktion. Die nichtnegativen Überschüsse $e_i$, $\delta_{ij}$, $m_J$ und die Zeilenstatistiken S,R,H seien wie §2 der Prosa. Für jede feste Projektion summiert sich der entsprechende Überschuss zu d, und $0\le m_J\le\delta_{ij}\le d$ für die betreffenden Zellen. Es gilt (4.1) (Stufe A abgenommen):

$$H(r)\ge A_q-S(r)/2,\qquad A_q=\frac{(q-1)(q^2-1)}{4q}>0.$$

Falls d=0, sind sämtliche e und m null; (4.1) wäre $0\ge A_q>0$. Also d>0. Die späteren Teilungen durch d sind rechtmäßig.

Setze für $b>0$

$$\begin{aligned}
B_S&=\frac{kd(q^2+d)}N, & B_R&=\frac{2\binom k3d}N,\\
B_b&=\frac{(q+b)\binom k2d}N, & C_b&=\frac{(1+q/b)\binom k2d}N.
\end{aligned}$$

Aus (2.5) bzw. (7.3) gelten die vier Mittelwertschranken $\overline S\le B_S$, $\overline R\le B_R$, $\overline{P_b}\le B_b$, $\overline{h_b}\le C_b$. Alle Budgets sind positiv für die vorliegenden Parameter. Insbesondere kommt die zweite Paarbudgetabschätzung aus der punktweisen Ungleichung $(q+\delta)\mathbf1_{\delta>b}\le(1+q/b)\delta$: jede Paarzelle erscheint $q+\delta$-mal beim Summieren über Zeilen; Summe der δ je Spaltenpaar ist d. Analog für $P_b$ mit $(q+\delta)\min(\delta,b)\le(q+b)\delta$. Damit sind die in (b) benutzten Budgets genau diejenigen von §7.2, keine neuen Parameter.

### 2.2 Markov und der Ersatz durch Y

Wähle rationale $0<\varepsilon<1/3$ und $b>0$. Sei $Y\ge0$ (rational, falls die ganze Fassung über Q formuliert wird) mit

$$9\varepsilon^4Y^3\ge2B_b^3B_R.\tag{2.1}$$

Definiere $L=A_q-B_S/(2\varepsilon)-Y$. Zu zeigen: Ist L>0, dann

$$\boxed{2d^2 C_b^3\ge9(1-3\varepsilon)^3L^2.}\tag{b}$$

Setze $G=\{r:S(r)\le B_S/\varepsilon,\ R(r)\le B_R/\varepsilon,\ P_b(r)\le B_b/\varepsilon\}$. Für jede der drei Statistiken X mit Mittelwert ≤B gilt für die Ausnahmemenge E={X>B/ε}:

$$\frac{|E|B}{\varepsilon}\le\sum_{r\in E}X(r)\le NB.$$

Da B>0, folgt $|E|\le\varepsilon N$; die strikte Version ist nicht erforderlich. Vereinigungsabschätzung liefert

$$f:=|G|/N\ge1-3\varepsilon>0.\tag{2.2}$$

Für r in G liefert die polynomiale Form von (7.1) aus §1.4

$$9\varepsilon^4 H_{\rm klein}(r)^3\le2\varepsilon^4 P_b(r)^3R(r)\le2B_b^3B_R\le9\varepsilon^4Y^3.$$

Da $\varepsilon>0$ und $H_{\rm klein},Y\ge0$, folgt $H_{\rm klein}(r)\le Y$. Dies ist der verlangte Ersatz des Terms $c_0B_b B_R^{1/3}\varepsilon^{-4/3}$: dessen dritte Potenz ist $(2/9) B_b^3 B_R\varepsilon^{-4}$; (2.1) ist genau die Anforderung, Y nicht kleiner als dieser Term zu wählen. Der Beweis über Kuben braucht diesen Ausdruck selbst nicht zu bilden.

Aus der exakten Zerlegung $H=H_{\rm klein}+H_{\rm groß}$ und (4.1) folgt auf G

$$H_{\rm groß}(r)\ge A_q-S(r)/2-Y\ge A_q-B_S/(2\varepsilon)-Y=L.$$

### 2.3 Der endliche Schluss vollständig polynomial

Sei nun L>0. Aus der polynomialen Form von (7.2) folgt für jedes r in G

$$36L^2\le36H_{\rm groß}(r)^2\le8d^2 h_b(r)^3,\qquad 9L^2\le2d^2h_b(r)^3.\tag{2.3}$$

Da G endlich und nichtleer ist, wähle $r_*\in G$ mit minimalem $h_*:=h_b(r_*)$ auf G. Dann $N C_b\ge\sum_r h_b(r)\ge |G|h_*$. Also $C_b\ge f h_*\ge(1-3\varepsilon)h_*$. Alle beteiligten Größen sind nichtnegativ; Kubieren, Multiplikation mit $2d^2$, anschließend (2.3) für $r_*$ ergeben

$$2d^2C_b^3\ge2d^2(1-3\varepsilon)^3 h_*^3\ge9(1-3\varepsilon)^3L^2.$$

Genau (b). Diese Minimumvariante der Mittelung vermeidet das Bilden einer Kubikwurzel. Die Prosa mittelt stattdessen die individuelle untere Schranke für $h_b(r)$; beides führt zum selben Faktor $f^3\ge(1-3\varepsilon)^3$.

Wichtig: Der Schritt $H_{\rm groß}^2\ge L^2$ benutzt L>0. Für L≤0 darf nicht einfach die quadratische rechte Seite mit L anstelle von $L_+$ verwendet werden.

### 2.4 Ist (b) mindestens so stark wie Prosa-K3-fin?

**Ja, als universell quantifizierte Aussage sogar exakt gleich stark.** Für feste zulässige b,ε (zunächst reell) definiere für diesen Vergleich den nichtnegativen reellen Wert

$$Y_0=c_0B_b B_R^{1/3}\varepsilon^{-4/3},\qquad L_0=A_q-B_S/(2\varepsilon)-Y_0.$$

Prosa-K3-fin lautet

$$C_b\ge\frac{1-3\varepsilon}{2}\left(\frac{6(L_0)_+}{d}\right)^{2/3}.\tag{2.4}$$

Für $L_0\le0$ ist sie wegen $C_b\ge0$ trivial. Für $L_0>0$ sind beide Seiten nichtnegativ. Kubieren ergibt

$$C_b^3\ge\frac{(1-3\varepsilon)^3}{8}\frac{36L_0^2}{d^2},$$

also nach Multiplikation mit $2d^2$ genau die rechte Seite $9(1-3\varepsilon)^3L_0^2$. Bedingung (2.1) ist äquivalent zu $Y\ge Y_0$. Ist $L=A_q-B_S/(2\varepsilon)-Y>0$, gilt $0<L\le L_0$; (2.4) impliziert also (b). Umgekehrt liefert (b) für $Y=Y_0$ die kubierte (2.4) unmittelbar, falls reelle Y zugelassen sind.

**Rationale Fassung:** Bei rationalem ε,b und rationalem Y darf $Y_0$ irrational sein. Für $L_0>0$ wähle eine Folge rationaler $Y_n\ge Y_0$, $Y_n\to Y_0$, mit $Y_n<A_q-B_S/(2\varepsilon)$ (für alle hinreichend großen n möglich durch Dichtheit von Q). Dann gilt (b) mit $L_n>0$. Grenzübergang in der polynomialen rechten Seite liefert (b) für $L_0$ und durch die bereits gezeigte Umkehrung des Kubierens (2.4). Für beliebige reelle ε,b im offenen zulässigen Bereich approximiert man diese durch rationale Werte; die Budgets und der Ausdruck in (2.4) einschließlich $L_+$ sind dort stetig, N,d>0. Deshalb folgt auch die wörtliche Prosa-K3-fin für reelle Parameter. Alternativ: Bei einer strikten Verletzung von (2.4) wäre L_0>0 und die Verletzung bestünde in einer offenen Umgebung, also auch bei rationalen Parametern und einem genügend nahe darüber gewählten rationalen Y, Widerspruch zu (b).

Dieser Äquivalenzvergleich benötigt die Dichtheit bzw. Stetigkeit nur, wenn man aus der rationalen Form wieder die alte reelle Form gewinnen möchte. Der folgende Beweis von (c) verwendet keine solche Approximation der Arrayparameter und keine reelle Wurzel. Ein *einzelnes* beliebig zu groß gewähltes Y ist nicht gleich stark wie (2.4), da L≤0 werden kann. Die universelle Form (b) aus dem Auftrag hat genau die richtigen Quantoren.

## 3. Fassung (c) aus (b), ohne variable gebrochene Exponenten (Herleitung C)

### 3.1 Quantoren und Wahl der festen Parameter

Wir zeigen die wörtliche Aussage:

> Für jedes rationale c<9/4 existiert eine natürliche Zahl q₀≥3, so dass für jede ungerade ganze Zahl q≥q₀, jede Zeilenzahl N und jedes CA(N;3,q+2,q) gilt: c q⁷≤(N−q³)⁵.

Für c≤0 genügt q₀=3 wegen d≥0. Sei also $0<c<9/4$. Setze die rationale Lücke $\lambda=1-4c/9\in(0,1)$. Wähle ganze Zahlen M,β mit

$$M>36/\lambda,\qquad\beta>12/\lambda,$$

und setze $\varepsilon=1/M$. Dann $0<\varepsilon<1/3$. Für jede Ordnung q wird $b=\beta q$ gesetzt. M und β hängen ausschließlich von c ab; b wächst linear, nicht wie eine gebrochene Potenz von q. Insbesondere

$$\frac94\frac{(1-3\varepsilon)^3}{(1+1/\beta)^3}>c,$$

wie die folgende etwas stärkere Parameterabschätzung zeigt. Wähle zusätzlich ein festes rationales $0<\eta<\lambda/108$ (etwa $\eta=\lambda/216$). Dann $1/4-3\eta>0$. Definiere

$$K=\frac{36(1-3\varepsilon)^3(1/4-3\eta)^2}{(1+1/\beta)^3(1+\eta)^3}=\frac94\frac{(1-3/M)^3(1-12\eta)^2}{(1+1/\beta)^3(1+\eta)^3}.\tag{3.1}$$

Für $x\in[0,1]$ gelten $(1-x)^3\ge1-3x$, $(1-x)^2\ge1-2x$ durch Ausmultiplizieren; auch $1/(1+x)\ge1-x$, folglich $(1+x)^{-3}\ge1-3x$. Die verwendeten Unterfaktoren $1-9/M$, $1-24\eta$, $1-3/\beta$, $1-3\eta$ sind positiv. Für Zahlen $a_i\in[0,1]$ gilt $\prod_i(1-a_i)\ge1-\sum_i a_i$ (Induktion, denn beim Multiplizieren zweier Faktoren entsteht der nichtnegative Kreuzterm). Somit

$$\frac{4K}9\ge1-9/M-3/\beta-27\eta>1-3\lambda/4>1-\lambda=4c/9.$$

Also $K>c$. Dies rechtfertigt sowohl die in der Machbarkeitsskizze vorgeschriebene Parameterwahl als auch eine feste Fehlertoleranz; kein anschließender Grenzübergang in M oder β nötig.

### 3.2 Einheitliche Abschätzungen unter der Widerspruchsannahme

Sei q≥3 ungerade, A ein beliebiges CA wie oben und $d=N-q^3$. Nehmen wir zum Widerspruch an, dass

$$d^5<cq^7<3q^7.\tag{3.2}$$

Wie in §2 folgt d>0 aus (4.1); insbesondere N≥q³. Da $3q^7<q^{10}$ für q≥3, folgt aus (3.2) auch $d<q^2$. Für die Abschätzungen verwenden wir nur diese beiden polynomialen Bedingungen, nicht die Behauptung, reale optimale Arrays hätten subquadratischen Überschuss. Alle folgenden Abschätzungen gelten gleichmäßig für *jedes* Array unter (3.2).

Mit k=q+2 und N≥q³ gilt zunächst

$$B_S=\frac{(q+2)d(q^2+d)}N\le2(1+2/q)d\le4d,$$

$$B_R=\frac{(q+2)(q+1)q}{3N}d\le\frac{(q+2)(q+1)}{3q^2}d\le d,$$

$$B_b=\frac{(1+\beta)q(q+2)(q+1)}{2N}d\le2(1+\beta)d.$$

Die letzten beiden groben Faktoren folgen aus $(q+2)(q+1)\le3q^2$ für q≥3 (und damit erst recht ≤4q²). Wir erhalten die einheitlichen rationalen Schranken

$$\boxed{B_S\le4d,\quad B_R\le d,\quad B_b\le2(1+\beta)d.}\tag{3.3}$$

Der große Paarbudgetterm darf **nicht** so grob abgeschätzt werden, da seine führende Konstante in K3 eingeht. Hier verwenden wir exakt

$$C_b=(1+1/\beta)\frac{(q+2)(q+1)d}{2N}\le(1+1/\beta)(1+3/q+2/q^2)\frac d{2q}.\tag{3.4}$$

Für q≥5/η ist $3/q+2/q^2\le5/q\le\eta$. Damit

$$\boxed{C_b\le(1+1/\beta)(1+\eta)\frac d{2q}.}\tag{3.5}$$

Die positive Hauptgröße ist

$$\frac{A_q}{q^2}=\frac14(1-1/q)(1-1/q^2)=\frac14(1-1/q-1/q^2+1/q^3)\ge\frac14-\frac1{2q}.$$

Für q≥5/η insbesondere

$$A_q\ge(1/4-\eta)q^2.\tag{3.6}$$

### 3.3 Explizite Wahl des rationalen Y und ein q₀

In (b) ist die zulässige Hilfsschranke Y frei. Statt den irrationalen Wert $Y_0$ möglichst genau zu approximieren, wählen wir einfach

$$Y=\eta q^2>0.$$

Das ist rational, und für jedes fest gewählte c hinreichend klein relativ zur Hauptgröße. Zu zeigen bleibt, dass Y für *alle* betrachteten Arrays bei ausreichend großem q die erforderliche Kubikbedingung erfüllt. Dafür wählen wir q₀ ausschließlich anhand der folgenden expliziten Forderungen:

$$\begin{aligned}
q_0&\ge3,\qquad q_0\ge5/\eta,\\
\eta^5 q_0^3&\ge3(2M)^5,\\
(9\varepsilon^4\eta^3)^5 q_0^2&\ge3^4\bigl(16(1+\beta)^3\bigr)^5.
\end{aligned}\tag{3.7}$$

Alle Koeffizienten sind feste positive rationale Zahlen. Es gibt eine solche natürliche Zahl q₀ (die Potenzen q₀² und q₀³ sind unbeschränkt). Die Forderungen sind nach oben monoton in q₀, gelten also auch mit jedem q≥q₀. Man kann q₀ durch reines Durchlaufen natürlicher Zahlen oder durch hinreichend große ganzzahlige obere Schranken nach Nennerbeseitigung wählen. Keine numerische Optimierung und kein `rpow` wird hier benötigt.

**Erster Fehlerterm.** Aus (3.3) und ε=1/M folgt $B_S/(2\varepsilon)\le2Md$. Aus (3.2) und (3.7):

$$(2Md)^5<3(2M)^5 q^7\le\eta^5 q^{10}=(\eta q^2)^5.$$

Da beide Basen nichtnegativ sind, folgt $2Md\le\eta q^2$, also

$$\boxed{B_S/(2\varepsilon)\le\eta q^2.}\tag{3.8}$$

**Zweiter Fehlerterm.** Nach (3.3) gilt

$$2B_b^3B_R\le16(1+\beta)^3d^4.$$

Schreibe $E=16(1+\beta)^3$ und $F=9\varepsilon^4\eta^3$ (beide positiv). Aus (3.2) folgt $d^{20}=(d^5)^4<3^4q^{28}$. Unter (3.7) erhalten wir daher

$$(Ed^4)^5=E^5d^{20}<3^4E^5q^{28}\le F^5q^{30}=(Fq^6)^5.$$

Wieder folgt durch Monotonie der fünften Potenz auf nichtnegativen Zahlen $Ed^4\le Fq^6$. Damit

$$\boxed{2B_b^3B_R\le Ed^4\le Fq^6=9\varepsilon^4Y^3.}\tag{3.9}$$

Y erfüllt exakt die verlangte Bedingung (b); insbesondere ist keine Annahme der rationalen Darstellbarkeit einer Kubikwurzel nötig. Nach (3.6), (3.8) und Y=ηq² gilt

$$L=A_q-B_S/(2\varepsilon)-Y\ge(1/4-3\eta)q^2>0.\tag{3.10}$$

Damit sind alle Voraussetzungen von (b) explizit geprüft. Die Wahl q₀ ist unabhängig von N und A. Die beiden Fehlerterme werden nicht nur auf einer gewählten Folge klein, sondern einheitlich unter der Widerspruchsannahme. Die Potenzdifferenzen 10−7=3 und 30−28=2 in (3.7) sind die beiden reinen Polynomreserven, die das erlauben.

### 3.4 Einsetzen und Schluss

Aus (b) und (3.10) folgt

$$2d^2 C_b^3\ge9(1-3\varepsilon)^3(1/4-3\eta)^2q^4.$$

Aus (3.5), der Nichtnegativität von C_b und d und dem Kubieren der oberen Schranke:

$$2d^2 C_b^3\le2d^2\left((1+1/\beta)(1+\eta)\frac d{2q}\right)^3=\frac{(1+1/\beta)^3(1+\eta)^3d^5}{4q^3}.$$

Kombinieren und mit dem positiven Faktor $4q^3/((1+1/\beta)^3(1+\eta)^3)$ multiplizieren ergibt

$$d^5\ge\frac{36(1-3\varepsilon)^3(1/4-3\eta)^2}{(1+1/\beta)^3(1+\eta)^3}q^7=Kq^7>cq^7.$$

Das widerspricht (3.2). Also gilt $cq^7\le d^5$ für alle ungeraden q≥q₀ und jedes A, wie gefordert. **Damit (c).** Die Ungeradheit wird nur beim abgenommenen Eingang (4.1) benötigt. K1 und K2, Jensen, allgemeine reelle Potenzfunktionen und ein spektraler Satz werden nicht verwendet. Das beweist noch keine Lean-Kompilierbarkeit, wohl aber die angefragte Prosa.

### 3.5 Vergleich mit der Machbarkeitsskizze und den o(1)-Termen

Die Wahl $b=\beta q$, $\varepsilon=1/M$ ist genau die der Machbarkeitsskizze. Dort wird $Y\asymp d^{4/3}$ vorgeschlagen. Das ist bei festen M,β als Größenordnung des *minimal zulässigen reellen* $Y_0$ gerechtfertigt: (3.3) gibt $Y_0^3\le E d^4/(9\varepsilon^4)$; ferner $N=q^3+d\le q^3+q^2\le2q^3$, so dass $B_b\ge(1+\beta)d/4$ und $B_R\ge d/6$. Daher $Y_0^3$ auch von unten ≥ einer festen positiven Konstante mal $d^4$. Wir müssen aber kein rationales Y derselben Größenordnung auswählen. Die in §3.3 gewählte feste Fehlerschranke Y=ηq² ist für die Zielkonstante ausreichend, da η beliebig klein in Abhängigkeit von c gewählt werden darf. Sie ist nicht selbst o(q²) bei festem η; vielmehr ist die notwendige untere Schranke $Y_0/q^2$ beliebig klein für große q. (3.9) zeigt präzise, dass sie unter jeder vorab gewählten positiven rationalen Toleranz liegt.

In der üblichen reellen Landau-Schreibweise liefert (3.2) $d=O(q^{7/5})$. Deshalb gelten nach (3.3) $B_S,B_R,B_b=O(q^{7/5})$, $Y_0=O(q^{28/15})=o(q^2)$. Die Behauptung über $L$ in der Skizze bezieht sich auf ein Y nahe $Y_0$, nicht auf jedes beliebige zulässige Y. Für $C_b$ ist der (1+o(1))-Faktor in (3.4) durch $1+5/q$ von oben kontrolliert. Der ursprüngliche Fehlerterm ist kein wörtlicher Quotient zweier Polynome nur in q; die **Abschätzungen** (3.7)–(3.9) vermeiden diese ungenaue Beschreibung. Der Beweis §3.1–3.4 braucht die gebrochenen Exponenten aus diesem Vergleichsabsatz nicht.

## 4. Äquivalenz von (c) mit der liminf-Fassung von K3 (Herleitung C)

Für jede ungerade ganze Ordnung q≥3 setze $\Delta_q=CAN(3,q+2,q)-q^3$. Es gibt ein CA (beispielsweise alle Wörter), also existiert wegen der Wohlordnung der natürlichen Zahlen ein kardinalitätsoptimales Array; $\Delta_q\ge0$. Für jedes beliebige A ist $d\ge\Delta_q$. Da die fünfte Potenz auf nichtnegativen reellen Zahlen monoton ist, ist (c) für alle Arrays genau dann wahr, wenn sie für die optimalen gilt:

$$\forall c\in\mathbb Q,\ c<9/4:\quad \exists q_0\ \forall\ q\ge q_0\text{ ungerade}:\quad \frac{\Delta_q^5}{q^7}\ge c.\tag{4.2}$$

Setze für den Vergleich $z_q=\Delta_q/q^{7/5}\ge0$ und $a=(9/4)^{1/5}>0$. Dann $z_q^5=\Delta_q^5/q^7$. Gebrochene Potenzen treten hier nur in der **zu vergleichenden ursprünglichen Aussage** auf, nicht im Beweis von (c).

**(c) ⇒ liminf.** Wäre $\liminf_{q\to\infty,\ q\ \mathrm{ungerade}} z_q<a$, wähle eine reelle Zahl $b_0$ strikt zwischen diesem unteren Grenzwert und a, mit $b_0>0$. Es gäbe unbeschränkt viele ungerade q mit $z_q<b_0$. Wähle rationales c mit $b_0^5<c<9/4$, möglich durch Dichtheit von Q. Für alle diese q gilt $z_q^5<b_0^5<c$, Widerspruch zu (4.2) ab dessen q₀. Folglich $\liminf z_q\ge a$.

**liminf ⇒ (c).** Sei $0<c<9/4$ rational. Wähle $b_0$ mit $c^{1/5}<b_0<a$. Aus $\liminf z_q\ge a>b_0$ folgt, dass schließlich alle ungeraden q $z_q\ge b_0$ erfüllen, also $\Delta_q^5/q^7=z_q^5\ge b_0^5>c$. Für jedes CA gilt $d\ge\Delta_q$. Der Fall c≤0 ist trivial. Dies beweist (c), auch wenn der liminf unendlich wäre.

Somit ist (c) genau

$$\boxed{\liminf_{\substack{q\to\infty\\q\ {\rm ungerade}}}\frac{\Delta_q}{q^{7/5}}\ge(9/4)^{1/5}.}$$

Insbesondere darf der rationale Quantor c<9/4 nicht durch c=9/4 ersetzt werden: Die liminf-Aussage garantiert im Allgemeinen nicht, dass die Grenzkonstante selbst schließlich als endliche Untergrenze gilt.

## 5. Befunde und Prüfliste für Claude

| Prüfpunkt | Befund | Belegart |
|---|---|---|
| W-pol: 36 U³≤8P_w³R | Trägt. Symmetrie, Nulldiagonale, verschiedene ungeordnete Dreiecke und Nichtnegativität ausdrücklich berücksichtigt; die Produktabschätzung der Frobeniusnorm direkt durch Cauchy–Schwarz. | Herleitung C |
| §6.1 / §6.2 / §7.1–7.2 | Exakt dieselben Konstanten; insbesondere 36t²≤8h³, 9 H_klein³≤2 P_b³R, 36 H_groß²≤8d²h_b³. | Herleitung C auf B-Eingängen |
| (b), Markov, Y | Trägt. Drei Ausnahmemengen, positiver Anteil ≥1−3ε, Kubikbedingung für Y und L>0; Minimum auf G liefert die gleiche Konstante wie die Prosa-Mittelung. | Herleitung C |
| Stärke von (b) gegenüber K3-fin | Äquivalent mit universeller Quantifizierung über zulässige Y. Bei rein rationalen Parametern Dichtheits-/Stetigkeitsschritt für die Umkehrung in die ursprüngliche reelle Prosa. Ein fixes zu großes Y allein wäre schwächer. | Herleitung C |
| (c), feste Parameter | Trägt. Explizite rationale Wahl von M,β,η, Zielkoeffizient K>c; q₀ aus vier polynomialen Schranken in (3.7), unabhängig von A. | Herleitung C |
| (c) ↔ liminf | Trägt, wegen Monotonie, Dichtheit und Existenz optimaler Arrays. c≤0 gesondert trivial; strikte Grenze c<9/4 gewahrt. | Herleitung C |
| Skizze „alle o(1) Quotienten von Polynomen in q“ | Wörtlich nicht korrekt für den ursprünglichen Wurzelterm und variables d. Kein Fehler der Zielaussage; polynomial kontrollierte Abschätzungen statt dieser Beschreibung. | Präzisierung |
| Stufe A und Abhängigkeiten | (4.1), (2.4) und Paritätslemma gemäß Abnahmedatei A; K1/K2/K3 als bisherige Prosasätze B. Nur W und K3-Abschluss werden neu ausgeführt. | Übernommen (A/B) |

**Prüfliste zur Abnahme:**

- [ ] In (1.1) nur verschiedene Indizes und genau sechs Permutationen; W symmetrisch, nichtnegativ, Nulldiagonale.
- [ ] Die Normproduktabschätzung summiert wirklich über alle i,j; in (1.5) kein mehrfach gezähltes Dreieck; Division nur bei U>0.
- [ ] In §2.1 N>0 und d>0 aus CA und (4.1); alle vier Budgets wie in der Prosa.
- [ ] In §2.2 die vierte Potenz von ε (drei Faktoren P_b und ein Faktor R) und c₀³=2/9; (2.3) Faktor 9 nach Division durch 4.
- [ ] In §2.3 Minimum existiert wegen f>0; Kubieren nur nichtnegativer Größen; bei L≤0 keine quadratische Zusatzforderung.
- [ ] In §2.4 rationale Dichtheit von oben für Y; Stetigkeit in ε,b nur innerhalb des offenen Bereichs.
- [ ] In (3.1) Faktor 36 und (1/4−3η)²; K>c mit fester rationaler Parameterwahl; q₀ in (3.7) unabhängig von d.
- [ ] In (3.8) Potenzvergleich mit Exponenten 5,7,10; in (3.9) Potenzvergleich mit 20,28,30 und Faktor 3⁴; alle Basen nichtnegativ.
- [ ] In §3.4 keine Anwendung von K1, K2 oder eines nur für d=o(q²) vorausgesetzten Satzes. d<q² folgt hier ausschließlich aus der zu widerlegenden Annahme.
- [ ] In §4 optimaler Zeuge existiert, q nur ungerade, c rational und strikt kleiner als 9/4; keine unzulässige Aussage bei c=9/4.

**Abschluss:** Empfehlung B für die neuen Prosabeweiswege nach unabhängiger Gegenlese, keine Selbstabnahme. Die bisherige K3-Aussage bleibt unverändert. Kein neuer Untergrenzenexponent, keine Veränderung von K1/K2, keine neuen Tabellenwerte, kein Neuheitsurteil. Die Machbarkeit in Lean selbst ist hier nicht geprüft.
