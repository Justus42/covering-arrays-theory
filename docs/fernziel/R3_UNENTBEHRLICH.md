# R3-UNENTBEHRLICH — Ausdünnung zufälliger Rang-Arrays

**Status C; Entwickler: ChatGPT; Abnahme offen (Claude).** Ein Durchgang, 08.12.2026. Kein Neuheitsanspruch.

## 0. Lesestand und Rahmen

Repository `Justus42/covering-arrays-theory`, Zweig `main`. Der Branchkopf wurde nach der Lektüre als `e0dd1e3131718760a23b7207d1c859ba069f871b` ermittelt; die drei Leseabrufe erfolgten über `main`, nicht atomar auf diesen Commit fixiert. Zur eindeutigen Identifikation die Blob-SHAs der tatsächlich abgerufenen Dateien:

- `docs/fernziel/AUFTRAG_R3_UNENTBEHRLICH.md`, vollständig: `3179addf5fb40b0542966030c3472967e1647764`.
- `docs/fernziel/IDEEN_R3R4_BEWERTUNG_CLAUDE.md`, ausgewertet ausschließlich §2.2: `d93e83e57a7f405054344a4657ea452f001e12c8`.
- `docs/fernziel/IDEEN_R3R4_CHATGPT.md`, ausgewertet ausschließlich Tabellenzeile C4: `5aa1bfff68735133247dc11d7e699d605e76cd88`.

Keine weiteren Repo-Dateien ausgewertet; insbesondere kein Abruf von `r3r4_zeugen.py`, kein Suchlauf, keine Repo-Änderung. Die folgenden Beweise verwenden nur das in Auftrag und §2.2 gegebene Rangmodell. Die numerische Tabelle wertet die hergeleiteten Formeln aus, nicht die Abnahmedaten.

Notation: $K=\mathbb F_s$ für eine Primzahlpotenz $s\ge2$, $q=s+1$, $r\ge2$, $t\ge1$, $n=t+r$, $D=n+r-1=t+2r-1$. Die $q$ Buchstaben sind die Geraden von $K^2$. Für ein Wort $b$ wähle je einen Repräsentanten $u_{b_i}\ne0$ und eine Ergänzung $u'_i\notin Ku_{b_i}$. Setze $x_i=T_i u_{b_i}$, $y_i=T_i u'_i$, $X_b=(x_1,\ldots,x_n)$, $R=\operatorname{im} X_b$ und $d(b)=\dim\ker X_b$. Das Rang-Array ist die Menge $A_T=\{b:d(b)\ge1\}$ (keine mehrfach gezählten Wörter). In den probabilistischen Aussagen sind sämtliche Einträge sämtlicher $T_i\in K^{D\times2}$ unabhängig gleichverteilt. $E(T)$ zählt die einzeln entbehrlichen Wörter im ursprünglichen Array. $H(T)$ zählt die Wörter mit $d(b)\ge2$.

## 1. Gegenlesung des Kriteriums (C4(a))

**Aussage 1 (bewiesen).** Für beliebige $T$ ist eine Zeile mit $d(b)\ge2$ entbehrlich. Bei $d(b)=1$ und Relationsträger $S=\{i:c_i\ne0\}$ ist sie genau dann unentbehrlich, wenn die Bilder $y_i+R$ für $i\in S$ den Quotienten $K^D/R$ aufspannen.

Urteil zu den vier Schritten in §2.2:

1. **Richtig, mit Präzisierung:** Bei $\dim W_I=t$ ist ein vervollständigendes Wort genau dann abhängig, wenn es einen Nichtnullvektor in $\ker\psi_J$ gibt, dessen Nichtnullblöcke auf den gewählten Geraden liegen. Das ist eine Existenzbeschreibung, keine Bijektion. Bei Kerndimension mindestens zwei gibt es immer ein zweites Wort: Entweder ein Kernvektor hat einen Block außerhalb der vorgegebenen Gerade, oder alle Blöcke liegen stets in den vorgegebenen Geraden. Dann lässt sich in einem Block eine nichttriviale Relation mit Nullblock wählen (eine lineare Bedingung auf einem mindestens zweidimensionalen Raum), und dort der Buchstabe ändern. Bei eindimensionalem Kern ist die Eindeutigkeit äquivalent zu vollem Blockträger. Ist $\dim W_I<t$, sind ohnehin alle $q^r$ Vervollständigungen abhängig.
2. **Richtig:** Bei $\dim W_I=t$ hat der Zielraum Dimension $D-t=2r-1$; Rang-Nullität gibt $\dim\ker\psi_J\ge1$ und Gleichheit genau bei Surjektivität.
3. **Richtig:** Bei $d(b)=1$ ist $W_I$ unabhängig, sobald $J\subseteq S$. Modulo $W_I$ spannen die $x_j$ zusammen mit $W_I$ genau $R$; Surjektivität ist daher äquivalent dazu, dass die $r$ Bilder der $y_j$ eine Basis des $r$-dimensionalen Quotienten bilden. Umgekehrt erzwingt eindeutige Vervollständigung $J\subseteq S$. Eine solche Basis existiert unter den Indizes in $S$ genau beim angegebenen Aufspannkriterium.
4. **Richtig:** Bei unabhängigen $x_i$ für $i\in I$ ist die Restriktion des Relationenraums auf die Blöcke $J$ injektiv; andernfalls gilt der letzte Satz aus Schritt 1. Somit nie eindeutige Vervollständigung bei $d(b)\ge2$.

Das ist die in C4(a) behauptete Charakterisierung einschließlich der Behandlung von Nullblöcken. Die Wahl der zweiten Richtung ändert die Aufspanneigenschaft nicht: Eine andere Ergänzung liefert modulo $R$ ein von Null verschiedenes skalares Vielfaches des alten Bildes. Die von Claude berichtete Kontrollrechnung wird hier nicht erneut durchgeführt.

## 2. Erwartungswert der entbehrlichen Zeilen (C4(b))

**Aussage 2 (bewiesen).** Für jedes feste ganze $r\ge2$ existiert eine Konstante $C_r<\infty$, sodass für alle Primzahlpotenzen $s\ge2$, $q=s+1$ und alle ganzen $t\ge q$ gilt:

$$\mathbb E E(T)\le C_r q^{t-r-2}.$$

Es gibt keine obere Schranke an $t$ in dieser Aussage. Tatsächlich gilt gleichmäßig über alle $t\ge q$ für $q\to\infty$ bei festem $r$ sogar

$$\mathbb E E(T)=(1+o_r(1))q^{t-r-2}.$$

### 2.1 Endliche Formel (bewiesen)

Für ein festes Wort sind die $x_i,y_i$ gemeinsam unabhängig gleichverteilt in $K^D$, weil die Transformation auf jeder Zweispaltenmatrix eine invertierbare Basisänderung ist. Alle Wörter haben deshalb dieselben Wahrscheinlichkeiten, ohne dass Unabhängigkeit zwischen Wörtern erforderlich wäre.

Definiere

$$P_k=\prod_{i=0}^{k-1}(1-s^{i-D}),\qquad P_0=1,$$

$$G_1=\frac{s^n-1}{s-1},\qquad G_2=\frac{(s^n-1)(s^{n-1}-1)}{(s^2-1)(s-1)},$$

wobei $G_j$ die Zahl der $j$-dimensionalen Unterräume von $K^n$ für $j=1,2$ ist. Weiter sei

$$f_r(w)=\begin{cases}1,&w<r,\\1-\displaystyle\prod_{i=0}^{r-1}(1-s^{i-w}),&w\ge r.\end{cases}$$

Die getrennten Beiträge sind exakt

$$A(s,n,r)=q^n(1-P_n-G_1s^{-D}P_{n-1}),\tag{2.1}$$

$$B(s,n,r)=q^n s^{-D}P_{n-1}\sum_{w=1}^n\binom nw(s-1)^{w-1}f_r(w).\tag{2.2}$$

Somit ist die verlangte endliche Schranke, sogar als Gleichheit,

$$\boxed{F(s,n,r)=A(s,n,r)+B(s,n,r)=\mathbb E E(T).}\tag{2.3}$$

Alternativ eine etwas einfachere obere Schranke ohne Differenz fast gleicher Zahlen:

$$\mathbb E E(T)\le \widetilde F(s,n,r)=q^n G_2 s^{-2D}+B(s,n,r).\tag{2.4}$$

**Beweis von (2.1).** $P_n$ ist die Wahrscheinlichkeit vollen Spaltenrangs. Für eine vorgegebene Gerade $L\subset K^n$ hat $X_b|_L=0$ Wahrscheinlichkeit $s^{-D}$. Bedingt darauf ist die induzierte Abbildung $K^n/L\to K^D$ gleichverteilt, also mit Wahrscheinlichkeit $P_{n-1}$ injektiv. Die Ereignisse $\ker X_b=L$ sind disjunkt; folglich ist die Wahrscheinlichkeit von Kerndimension eins $G_1s^{-D}P_{n-1}$. Die Restwahrscheinlichkeit ist die von Kerndimension mindestens zwei; alle diese Wörter sind nach Aussage 1 entbehrlich. Für (2.4) genügt eine Vereinigungsschranke über die $G_2$ Zweiebenen im Kern.

**Beweis von (2.2).** Eine vorgegebene Kerngerade mit Trägergröße $w$ hat genau dieselbe Wahrscheinlichkeit $s^{-D}P_{n-1}$ wie oben. Es gibt $\binom nw(s-1)^{w-1}$ solche Geraden. Bedingt auf $X_b$ mit dieser Kerngerade bleiben die $y_i$ unabhängig uniform; ihre Bilder modulo $R$ sind daher unabhängig uniform im $r$-dimensionalen Quotienten. Die Wahrscheinlichkeit, dass $w$ solche Vektoren den Quotienten nicht aufspannen, ist $f_r(w)$ (Zählung voller Zeilenränge einer $r\times w$-Matrix). Nach Aussage 1 ist das genau die Entbehrlichkeitsbedingung. Summieren und mit $q^n$ multiplizieren beweist die Formel.

### 2.2 Gleichmäßige Asymptotik und Rolle von $t\ge q$ (bewiesen)

Zunächst gilt für den Beitrag $A$ die beidseitige Schranke

$$q^nG_2s^{-2D}P_{n-2}\le A(s,n,r)\le q^nG_2s^{-2D}.\tag{2.5}$$

Links zählt man exakt Kerndimension zwei: für jede feste Zweiebene wird die induzierte Abbildung aus dem $(n-2)$-dimensionalen Quotienten auf Injektivität geprüft. Rechts steht die Vereinigungsschranke aus (2.4). Ferner

$$G_2s^{-2D}=s^{-2r-2}\frac{(1-s^{-n})(1-s^{-(n-1)})}{(1-s^{-2})(1-s^{-1})},$$

$$0\le1-P_{n-2}\le\sum_{i=0}^{n-3}s^{i-D}\le\frac{s^{-(r+2)}}{1-s^{-1}}.$$

Für alle $n=t+r$ mit $t\ge1$ ist also bei festem $r$ gleichmäßig

$$A(s,n,r)=(1+O_r(s^{-1}))q^n s^{-2r-2}=(1+O_r(s^{-1}))q^{t-r-2}.\tag{2.6}$$

Beim Beitrag $B$ lässt sich das Nichtaufspannen durch Vereinigung über alle Hyperflächen des Quotienten abschätzen. Die Anzahl ist $h_r=(s^r-1)/(s-1)$; eine bestimmte Hyperfläche enthält alle $w$ uniformen Vektoren mit Wahrscheinlichkeit $s^{-w}$. Daher $f_r(w)\le h_r s^{-w}$, auch wenn die rechte Seite größer als eins ist. Aus (2.2) folgt

$$\begin{aligned}
B/q^n &\le s^{-D}\frac{h_r}{s-1}\sum_{w=1}^n\binom nw\left(\frac{s-1}{s}\right)^w\\
&=s^{-D}\frac{h_r}{s-1}\big[(2-1/s)^n-1\big]\\
&\le 4s^{-1}\rho_s^n,\qquad \rho_s=\frac{2-1/s}{s}<1.
\end{aligned}\tag{2.7}$$

Die letzte Zeile verwendet $D=n+r-1$ und $h_r/(s-1)\le4s^{r-2}$. Somit

$$\frac{B}{q^n s^{-2r-2}}\le 4s^{2r+1}\rho_s^n.\tag{2.8}$$

**Genau hier geht $t\ge q$ ein:** Dann $n\ge s+1+r$, und die rechte Seite ist höchstens $4s^{2r+1}\rho_s^{s+1+r}$. Für festes $r$ ist diese Schranke über alle $s\ge2$ endlich und geht für $s\to\infty$ gegen null (für $s\ge3$ etwa $\rho_s\le2/s$). Es wird keine obere Schranke für $n$ benötigt; größeres $n$ verbessert (2.8). Tatsächlich genügte eine schwächere, aus (2.8) ablesbare Trägerregime-Bedingung, doch wird hier kein weiterer Satz dazu beansprucht.

Aus (2.5)–(2.8) und $q^n s^{-2r-2}=q^{t-r-2}(q/s)^{2r+2}$ folgen beide Aussagen in §2, mit Gleichmäßigkeit in $t$. Beispielsweise kann man für den endlichen Allquantor die Konstante

$$C_r=(3/2)^{2r+2}\left(4+4\sup_{s\in\mathbb Z,\,s\ge2}s^{2r+1}\rho_s^{s+1+r}\right)$$

wählen; die endliche, direkt auswertbare Instanzschranke ist aber (2.3) oder (2.4), nicht diese gröbere Konstante.

### 2.3 Kontrollwerte (gerechnet)

Mit exakter rationaler Arithmetik ausgewertet, Dezimalwerte auf sechs Nachkommastellen gerundet. Auch die kleinen Fälle mit $t<q$ sind für die endlichen Formeln zulässig; nur die asymptotische Folgerung verlangt $t\ge q$.

| $(s,n,r)$ | $A$: $d\ge2$ exakt | $B$: $d=1$ exakt | $F$ exakt im Mittel | $\widetilde F$ obere Schranke |
|---|---:|---:|---:|---:|
| (2,5,2) | 8.358400 | 46.565173 | 54.923573 | 55.760730 |
| (2,6,2) | 26.154199 | 112.908334 | 139.062533 | 141.874338 |
| (3,5,2) | 2.293248 | 28.072417 | 30.365665 | 30.403889 |
| (3,6,2) | 9.271003 | 66.164433 | 75.435436 | 75.593944 |
| (2,6,3) | 6.883957 | 104.535495 | 111.419452 | 111.776996 |

Reproduzierbare Auswertung (kein Suchlauf):

```python
from fractions import Fraction as Q
from math import comb, prod

def values(s, n, r):
    q, D = s+1, n+r-1
    p = prod(1-Q(s**i, s**D) for i in range(n-1))
    g1 = (s**n-1)//(s-1)
    g2 = Q((s**n-1)*(s**(n-1)-1), (s**2-1)*(s-1))
    A = q**n*(1-p*(1-Q(s**(n-1),s**D))-g1*Q(1,s**D)*p)
    def failure(w):
        return 1 if w < r else 1-prod(1-Q(s**i,s**w) for i in range(r))
    B = q**n*Q(1,s**D)*p*sum(
        comb(n,w)*(s-1)**(w-1)*failure(w) for w in range(1,n+1))
    return A, B, A+B, q**n*g2*Q(1,s**(2*D))+B

for args in [(2,5,2),(2,6,2),(3,5,2),(3,6,2),(2,6,3)]:
    print(args, *(f'{float(v):.6f}' for v in values(*args)))
```

Die Abnahme sollte $F$ mit dem exakten Mittel der Kennzahl `disp` vergleichen, falls diese dieselbe Entbehrlichkeitsdefinition und dieselbe Verteilung auf allen Matrizen verwendet. Bei einer Stichprobe ist eine Abweichung vom Erwartungswert allein keine Widerlegung; bei exakter Enumeration des identischen Modells muss Gleichheit gelten. Dieser Vergleich ist noch offen.

## 3. Gleichzeitiges Streichen (C4(c))

**Aussage 3 (bewiesen, zur Gegenlese).** Unter demselben Zufallsmodell sei $M(T)$ die maximale Zahl von Zeilen, die gleichzeitig aus $A_T$ gestrichen werden können, ohne die Stärke-$t$-Überdeckung zu verlieren. Für jedes feste $r\ge2$ und jede Folge von Primzahlpotenzen $s\to\infty$ und ganzen $t=t(s)$ mit $q\le t=o(q^3)$ gilt

$$\boxed{\mathbb E M(T)=(1+o(1))q^{t-r-2}.}\tag{3.1}$$

Das gilt sogar für die unten beschriebene Reparatur des Arrays nach zunächst vollständigem Streichen aller Wörter mit $d(b)\ge2$. Es werden ausschließlich ursprüngliche Zeilen benutzt, keine fremden Zeilen. Die Reparatur ist eine Existenzkonstruktion; keine Laufzeitbehauptung.

### 3.1 Zwei elementare Hilfsabschätzungen (bewiesen)

**Lemma 3.1 (unabhängige Repräsentanten).** Sind $U_1,\ldots,U_l$ Unterräume eines Vektorraums, dann können genau dann $l$ unabhängige Vektoren $v_i\in U_i$ gewählt werden, wenn für alle Indexmengen $J$ gilt $\dim\sum_{j\in J}U_j\ge |J|$.

Beweis (Induktion, damit keine externe Quelle benötigt wird): Notwendigkeit ist klar. Für $l=1$ wähle einen Nichtnullvektor. Gibt es eine nichtleere echte Indexmenge $J$ mit Gleichheit, liefert Induktion unabhängige Repräsentanten für $J$, die ihren Summenraum $U_J$ aufspannen. Für jede Menge $L$ der übrigen Indizes gilt im Quotienten nach $U_J$ die Dimensionsbedingung, denn $\dim U_{J\cup L}-\dim U_J\ge |L|$. Induktion im Quotienten und beliebige Urbilder in den betreffenden Unterräumen ergänzen die Wahl. Gibt es keine solche echte Menge, wähle einen Nichtnullvektor in $U_l$ und quotientiere nach seiner Geraden. Jede nichtleere Menge der verbleibenden Indizes hatte mindestens eine Dimension Reserve, erfüllt also weiterhin die Bedingung. Induktion beendet den Beweis.

Folgerung: Es gibt eine Auswahl je eines Vektors mit Gesamtrang mindestens $l-1$ genau dann, wenn $\dim U_J\ge |J|-1$ für alle nichtleeren $J$. Notwendigkeit folgt, da die übrigen $l-|J|$ Vektoren höchstens ebenso viele Dimensionen beitragen. Für Suffizienz addiere in einem erweiterten Zielraum zu jedem $U_i$ dieselbe neue Gerade; Lemma 3.1 liefert $l$ unabhängige Vektoren, deren Projektionen noch Rang mindestens $l-1$ besitzen. Sind die $U_i$ Bilder von Zweispaltenmatrizen, kann ein gewählter Nullvektor nötigenfalls durch das Bild eines beliebigen Nichtnullvektors der Domäne ersetzt werden; dies vermindert den Gesamtrang nicht. Daher sind die Rangschranken auch mit Buchstaben aus $\mathbb P^1(K)$ realisierbar.

**Lemma 3.2 (uniforme Rangabschätzung).** Für eine uniforme $m\times k$-Matrix über $K$ und $0\le a\le\min(m,k)$ gilt

$$\Pr(\operatorname{rk}\le a)\le4s^{-(m-a)(k-a)}.\tag{3.2}$$

Beweis: Bei Rang höchstens $a$ liegt ein $(k-a)$-dimensionaler Unterraum im Kern. Die Vereinigungsschranke ist $\left[{k\atop k-a}\right]_s s^{-m(k-a)}$. Für jeden Gaußkoeffizienten gilt $\left[{k\atop h}\right]_s\le 4s^{h(k-h)}$: Der Produktnenner nach Ausklammern der Potenzen ist mindestens $\prod_{i\ge1}(1-2^{-i})\ge(1-1/2)(1-1/4)(1-\sum_{i\ge3}2^{-i})=9/32>1/4$, der Produktzähler höchstens eins. Das beweist (3.2).

### 3.2 Leere Fasern nach dem ersten Streichen (bewiesen)

Fixiere eine $t$-Menge $I$ und ein Buchstabenwort auf $I$. Der zugehörige Fasernraum umfasst die $q^r$ möglichen Vervollständigungen. Schreibe $W=\operatorname{span}(x_i:i\in I)$, $\delta=t-\dim W$, $J=[n]\setminus I$. Die auf $I$ fixierten $x_i$ sind unabhängig uniform als Zufallsvektoren (nicht notwendig linear unabhängig). Bedingt auf sie bleiben die $T_j$ für $j\in J$ unabhängig uniform. Im Quotienten $Q=K^D/W$ von Dimension $2r-1+\delta$ sind daher die projizierten Zweispaltenmatrizen weiterhin unabhängig uniform. Schreibe $U_j$ für deren Bildräume.

Für ein Vervollständigungswort ist $d=\delta+r-k$, wobei $k$ der Rang der $r$ gewählten Spaltenbilder im Quotienten ist. Eine Faser ist nach Entfernen aller Wörter mit $d\ge2$ genau dann leer, wenn es keine Vervollständigung mit $d=1$ gibt. Ursprünglich ist jede Faser nichtleer: Bei $\delta\ge1$ ist jede Vervollständigung abhängig; bei $\delta=0$ hat die gemeinsame Abbildung der $2r$ Spalten in den $(2r-1)$-dimensionalen Quotienten einen Nichtnullkern, dessen Blockrichtungen zu einer abhängigen Vervollständigung ergänzt werden können.

**Fall A: $\delta\ge2$.** Alle Vervollständigungen haben mindestens zwei Relationen. Mit (3.2), angewendet auf die $D\times t$-Matrix der fixierten Spalten und Rang höchstens $t-2$, gilt (bei $t=1$ ist das Ereignis unmöglich)

$$\Pr(\delta\ge2)\le4s^{-2(D-t+2)}=4s^{-4r-2}.\tag{3.3}$$

**Fall B: $\delta=1$.** Eine Zeile mit $d=1$ existiert genau dann, wenn unabhängige Repräsentanten der $r$ Unterräume im $2r$-dimensionalen Quotienten existieren. Nach Lemma 3.1 bedeutet Leere also, dass für eine nichtleere Menge $L\subseteq J$ der Größe $j$ die $2r\times 2j$-Matrix ihrer projizierten Spalten Rang höchstens $j-1$ besitzt. Bedingt auf die fixierten Spalten hat diese Wahrscheinlichkeit nach (3.2) höchstens

$$4s^{-(2r-j+1)(j+1)}\le4s^{-4r}\qquad(1\le j\le r).$$

Die Exponentenfunktion ist konkav in $j$, ihr Minimum auf $[1,r]$ liegt am Rand: $4r$ bzw. $(r+1)^2\ge4r$. Ferner $\Pr(\delta=1)\le\Pr(\delta\ge1)\le4s^{-(D-t+1)}=4s^{-2r}$. Damit ist der unbedingte Beitrag dieses Falls zur Leere höchstens

$$16(2^r-1)s^{-6r}.\tag{3.4}$$

**Fall C: $\delta=0$.** Gesucht ist ein Vervollständigungswort mit Quotientenrang genau $r-1$. Es gibt, wie oben gezeigt, mindestens ein Wort mit Rang höchstens $r-1$. Gibt es außerdem eines mit Rang mindestens $r-1$, dann gibt es eines mit Rang genau $r-1$: Die Menge der Vervollständigungen ist ein zusammenhängender Hamming-Graph und Austausch genau eines Buchstabens ändert den Rang um höchstens eins. Leere ist daher äquivalent dazu, dass der maximale Rang höchstens $r-2$ ist.

Nach der Folgerung aus Lemma 3.1 bedeutet das, dass eine Teilmenge $L\subseteq J$ der Größe $j\ge2$ existiert, deren projizierte $2j$ Spalten Rang höchstens $j-2$ haben. Der Quotient hat Dimension $2r-1$. Wieder liefert (3.2) pro Teilmenge die bedingte Schranke

$$4s^{-(2r+1-j)(j+2)}\le4s^{-4r-2}.$$

Denn das Minimum des konkaven Exponenten auf $[2,r]$ liegt bei $8r-4$ oder $(r+1)(r+2)$, beide mindestens $4r+2$ für $r\ge2$. Der unbedingte Beitrag zur Leere ist folglich höchstens

$$4(2^r-r-1)s^{-4r-2}.\tag{3.5}$$

Die Fälle sind disjunkt und erschöpfend. Insbesondere, da $6r\ge4r+2$ für $r\ge2$, gilt für jede Faser die uniforme endliche Schranke

$$\Pr(\text{Faser leer})\le K_r s^{-4r-2},\quad K_r=4+16(2^r-1)+4(2^r-r-1).\tag{3.6}$$

Hier wurde keine Unabhängigkeit zwischen verschiedenen Fasern vorausgesetzt. Auch wurden keine heuristischen Annahmen über generische Träger gemacht.

### 3.3 Reparatur und der Faktor $o(q^3)$ (bewiesen)

Sei $L(T)$ die Anzahl der leeren Fasern nach Streichen sämtlicher $H(T)$ Wörter mit $d\ge2$. Es gibt insgesamt $\binom nr q^t$ Fasern. Nach Linearität des Erwartungswerts und (3.6):

$$\mathbb E L(T)\le K_r\binom nr q^t s^{-4r-2}.\tag{3.7}$$

Reparatur: Für jede anfänglich leere Faser wähle eine beliebige Originalzeile aus dieser Faser und setze sie wieder ein, sofern die Faser noch leer ist. Eine solche Zeile existiert nach der ursprünglichen Überdeckung und war notwendigerweise gestrichen. Das Wiederaufnehmen einer Zeile zerstört keine Überdeckung. Höchstens $L(T)$ verschiedene Originalzeilen werden wieder eingesetzt. Man kann alle leeren Fasern reparieren, ohne irgendeine Zeile mit $d=1$ zu streichen. Es verbleibt eine gültige Überdeckung, und die Zahl $M_0(T)$ der tatsächlich gestrichenen Zeilen erfüllt

$$H(T)-L(T)\le M_0(T)\le H(T),\qquad M_0(T)\le M(T)\le E(T).\tag{3.8}$$

Die letzte Ungleichung gilt deterministisch: Eine im ursprünglichen Array unentbehrliche Zeile kann in keinem überdeckenden Teilarray fehlen. Die im C4-Text vorgeschlagenen „zwei unabhängigen Vervollständigungen“ werden hier durch die Rangcharakterisierung der leeren Fasern ersetzt; zum eigentlichen Wiederherstellen der Überdeckung genügt eine Originalzeile pro leerer Faser. Es handelt sich nicht um ein Tauschen gegen neue Zeilen.

**Genau hier geht die obere Schranke an $t$ ein:** Aus (3.7) folgt

$$\begin{aligned}
\frac{\mathbb E L(T)}{q^{t-r-2}}
&\le K_r\binom nr q^{r+2}s^{-4r-2}\\
&=K_r\binom nr s^{-3r}(q/s)^{r+2}\\
&\le \frac{K_r}{r!}(q/s)^{r+2}(n/s^3)^r.
\end{aligned}\tag{3.9}$$

Bei $t=o(q^3)$ und festem $r$ gilt $n/s^3\to0$. Also ist $\mathbb E L(T)=o(q^{t-r-2})$. Aus (2.6) ist $\mathbb E H(T)=(1+o(1))q^{t-r-2}$; aus Aussage 2 ist $\mathbb E E(T)=(1+o(1))q^{t-r-2}$, wobei dort die untere Bedingung $t\ge q$ eingeht. Die Sandwich-Ungleichung (3.8) beweist Aussage 3 sowohl für $M_0$ als auch für $M$. Für die Reparatur selbst wird die obere Abschätzung (2.7) nicht benötigt, weil $M_0\le H$ ohnehin gilt.

## 4. Grenzen und Abnahme

**Aussage 4 (Einschätzung).** Die drei Teilaufgaben sind in diesem Durchgang als mathematische Beweisvorschläge geschlossen. Der besonders relevante Punkt in (c) ist die Abschätzung der Wahrscheinlichkeit einer leeren Faser, nicht eine Unabhängigkeitsannahme über Streichkandidaten. Eine Schlussfolgerung für gezielt konstruierte Rang-Arrays, für Zeilentausch oder für beliebige Covering Arrays wäre unzulässig. Die Aussage betrifft Erwartungswerte, nicht automatisch hohe Wahrscheinlichkeit. Für $t$ von der Größenordnung $q^3$ oder darüber liefert (3.9) keinen verschwindenden relativen Reparaturverlust; das ist eine Grenze dieses Beweises, kein Gegenbeispiel zur stärkeren Aussage.

Abbruchregel: (c) wurde erst nach Herleitung von (b) bearbeitet und im selben Durchgang mittels (3.3)–(3.9) geschlossen; kein zweiter Durchgang begonnen. Externe Abnahme bleibt ausstehend; keine Hochstufung aus C.

**Prüfliste für Claude:**

- [ ] Die in §0 verwendete Rang-Array-Definition und das iid-Modell stimmen exakt mit dem Projektmodell überein (insbesondere keine Konditionierung auf nichtverschwindende oder vollrangige $T_i$).
- [ ] Kriterium: Nullblöcke, fehlende Bijektion, Invarianz unter Wahl der Ergänzungsrichtung und abhängige $W_I$ prüfen.
- [ ] Die fünf Werte in §2.3 mit der exakten `disp`-Enumeration der identischen Verteilung abgleichen. Dieser Abgleich wurde hier nicht vorgenommen.
- [ ] Die Gleichheit (2.3) und die asymptotische Gleichmäßigkeit (2.5)–(2.8) prüfen, insbesondere die Kerngeraden mit kleinem Träger.
- [ ] Lemma 3.1 samt der Rang-$r-1$-Variante und der Realisierung durch Nichtnull-Domänenvektoren prüfen.
- [ ] In §3.2 die drei Fälle für $\delta$, die Hamming-Graph-Interpolation und die Exponenten der Rangabschätzungen prüfen. Insbesondere ist $\delta=0$ nicht schon bei jeder Kerndimension der gemeinsamen Zweispaltenmatrix größer eins eine leere Faser.
- [ ] Reparatur und Quantoren in (3.7)–(3.9) prüfen: höchstens eine Originalzeile je leerer Faser; kein Tausch; keine Annahme der Unabhängigkeit zwischen Fasern.
- [ ] Bei positivem Ausgang der Gegenlese: Statusentscheidung durch Claude, nicht durch Entwickler. Keine Neuheitsbehauptung aus diesem Bericht ableiten.

Offen ist die unabhängige Abnahme, insbesondere der exakte Vergleich mit `disp`; keine offene mathematische Zwischenbehauptung wird als Prämisse der drei Beweise verwendet.
