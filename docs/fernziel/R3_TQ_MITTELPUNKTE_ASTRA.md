# Nr. 255 – Der Faktor $b$ in der Rückzählung

Astra · Basis `225c664` · Handbeweis · Bezug auf
[Leichte Ecken, §2 (4)–(6)](R3_TQ_LEICHTE_ECKEN_ASTRA.md).

**C (lokal).** Die Faser in (5) erreicht $bD$ schon für festes
$(B,x,i)$ bei $D=b-1$. Auch summiert über alle Flächen ist die
Ordnung $bDR_X$ in der lokalen Rechnung scharf. **Skizze (offen).**
Die obere Schranke für $A_\alpha$ unter (V) bleibt offen.

## 1. Gemeinsame Endpunkte für alle Mittelpunkte (C, ohne (V))

Sei $p\ge3$ prim, $q=p^2$, $h=b=p$. Verwende als Alphabet
$\mathbb F_p^2$. Von den $q+2$ Koordinaten sind $p$ Mittelpunkte $k$
mit Werten $u_k\in\mathbb F_p^2$. Die Blätter bilden $p-1$ Klassen
zu je $p$ Koordinaten $i$ mit Werten $a_i\in\mathbb F_p$ (eingebettet
ins Alphabet). Zwei Koordinaten bleiben konstant. Wähle je Klasse
eine andere Gerade durch null mit Erzeuger $v_i$, innerhalb der Klasse
identisch. Die Punktmenge $X$ besteht aus allen Lösungen von

$$
\sum_k u_k+\sum_i a_i v_i=0.
$$

Jede einzelne Variable ist bei festen übrigen eindeutig bestimmt,
sofern lösbar. Durch jeden Punkt haben $ik$-Flächen und $ij$-Flächen
innerhalb einer Blattklasse je $p$ Punkte, $kl$-Flächen für zwei
Mittelpunkte $q$ Punkte, alle anderen Flächen einen Punkt. Das folgt
durch Freigeben der beiden Variablen, da je zwei verschiedene Klassen linear
unabhängige Erzeuger haben.

Markiere an jedem Punkt jedes Blattpaar **verschiedener** Klassen
mit allen $b$ Mittelpunkten. Für festes $i,j,k$ und feste restliche
Werte gibt es genau einen Punkt je $k$-Niveau, denn $v_i,v_j$ bilden
eine Basis. Damit gilt die Eindeutigkeit je Schicht. Alle Endpunkte
tragen selbst $b$ Mittelpunkte je markiertem Paar. Die Marken ersetzen
nur die Tripeldaten für die Pfeile. Es fehlen die zugehörigen H-Flächen
$F\parallel ij$ und die globale Überdeckung.

In jeder $ik$-Gruppe stehen alle $p$ Punkte. Ordne sie zyklisch nach
$a_i$ und benutze $1\le D\le p-1$ Nachfolger. Ein Schritt $t$ erhöht
$a_i$ um $t$ und senkt $u_k$ um $tv_i$. Gleiches Endniveau bedeutet
also gleiche Klasse und gleichen Schritt. Für ein geordnetes Paar
$i\ne j$ dieser Klasse und festen Endpunkt $x$ des ersten Pfeils
erhält man für **jedes** $k,t$ den Vorgänger durch Umkehr des Schritts.
Der zweite Endpunkt $z$ entsteht aus $x$ durch Änderungen $-t,+t$
an $i,j$ allein. Somit hat $(B,x,i)$ genau $bD$ Urbilder und jedes
erreichte $z$ genau $b$ davon. Bei $D=p-1$ ist die Pfeilmenge von der
zyklischen Ordnung unabhängig.

Mit $n=|X|$ und $R_X=\sum_B(m_B-1)_+$ über alle Flächen der Karte gilt

$$
K=n bD(p-1)p(p-1),\qquad
R_X\le n\left[b(p-1)p+(p-1)\binom p2+\binom b2\right].
$$

Die Klammer zählt alle Mehrpunktflächen je Punkt. Allein die
$ik$-Flächen liefern $n b(p-1)p(1-1/p)$ Überschuss. Also
$K=\Theta(bDR_X)$. Die Zahl der Marken ist
$n b\binom{p-1}2 p^2=\Theta(qR_X)$, ihr geordnetes Paarmoment das $(b-1)$-Fache.
Auch für beliebige zyklische Ordnungen und $D=\Theta(p)$ erzwingt
(4) mit allen Marken als $M$ schon $K=\Omega(D^2R_X)=\Omega(bDR_X)$,
da jede Gruppe erhalten bleibt und (2) nur Mehrpunktflächen braucht.

Die Kollisionen entstehen gerade auf **unmarkierten**
Blattpaaren, die (4) mitzählt.

## 2. Welche zusätzliche Struktur genügt?

**Vollständige Voraussetzungen (V) für den folgenden Schluss** wie
[Nr. 242](../THEOREMS.md) und [Leichte Ecken, §1](R3_TQ_LEICHTE_ECKEN_ASTRA.md).

1. $q\to\infty$, $S\subseteq[q]^{q+2}$ trifft jede Koordinaten-2-Fläche
   und enthält auf jeder Koordinatengeraden höchstens einen Punkt. Mit $m_G=|S\cap G|$,
   $d=|S|-q^q$ gilt $R=\binom{q+2}2d=\sum_G(m_G-1)>0$.
2. $d\le Cq^{q-2}$ bei festem $C\ge6$.
3. $0\le h=o(q)$ ganzzahlig, $H=\{G:m_G\ge q-h\}$.
4. $T=\max(1,R^{-1}\sum_{G\notin H}m_G(m_G-1))=o(q)$.
5. $N_1=o(qR)$ zählt mit Vielfachheiten über $F\in V$ und freie
   Außenrichtungen $k$ (keine H-Querfläche im Würfel $F+L_k$)
   die Außenpunkte aus $S$ im Würfel mit Projektion auf genau eine
   belegte Gerade in $F$.
6. Festes $0<\varepsilon<2/C$, Auswahl $V$ aus den wertvollen
   H-Flächen mit $E_F<\sqrt{Tq}$ und $\mathcal T$ nach
   [Orientierungen, §2](R3_TQ_ORIENTIERUNGEN_ASTRA.md), höchstens
   eine Wahl je $(F,k,\text{Außenschicht})$.
   $s=4(h+\lceil\sqrt q\rceil+1)$, $L=\lfloor\sqrt{q/(h+1)}\rfloor$,
   $T_Q=\max(1,R^{-1}\sum_{L<m_G\le s}m_G(m_G-1))\le T$ für große $q$.

**C (unter (V)).** Setze $D=\lfloor q/(8h)\rfloor$ und bilde die
eingefrorenen Gruppen aus Schritt 2 für ganz $\mathcal T$ ohne Kürzung.
Für $B\parallel ij$, $x\in S\cap B$ sei $I_i(B,x)$ die Menge der
$i$-Werte der übrigen Punkte in $B$. Für die behaltene $ik$-Gruppe
durch $x$ mit $x\in Y(G,k)$ sei $J_{ik}(x)$ entsprechend die Menge
aus $Y(G,k)\setminus\{x\}$, sonst leer. Dann gilt

$$
\Omega_{C,\varepsilon}(D^2R)\le K\le
\sum_{B,x,i}\sum_{k\notin\{i,j\}}
\min\{D,|I_i(B,x)\cap J_{ik}(x)|\}.
$$

Links bleiben wegen $w=|V|q/R\ge2/C-\varepsilon-o(1)$ mindestens
$(3w/4-o(1))qR$ Tripel nach Schritt 2. Nun gilt (4) mit $D\to\infty$
($h\to\infty$ nach Nr. 245 und $T_Q=o(q)$). Rechts muss jeder
Vorgänger $y$ den Wert $y_i=z_i$ aus dem Schnitt haben. Dieser Wert
bestimmt $y$ in $G$ und damit $z$. Im Modell aus §1 stimmen beide
Wertemengen auf jeder belasteten Inzidenz vollständig überein.

**Skizze.** Für den Widerspruch genügt, aus den fehlenden Zeilen und
Spalten der tatsächlichen H-Flächen über verschiedene Würfel hinweg
eine Schranke $o(D^2R)$ für die rechte Seite herzuleiten.

## Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Lokale Schärfe und Schnittzählung | C | Gegenlese |
| Fensterausschluss unter (V) aus §2 | Skizze | Gemeinsame Werte über viele Mittelpunkte begrenzen oder $A_\alpha=o((q/h)qR)$ beweisen |
