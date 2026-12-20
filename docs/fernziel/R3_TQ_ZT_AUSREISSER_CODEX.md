# Ausreißer in Rang 7 und 8

20.12.2026 · Codex · Teil von `TQ-ZT-RANG8`. Belegart **C**, eigener Beweisvorschlag. Die Abschnitts- und Gleichungsnummern ohne Zusatz beziehen sich auf [Z-T über zwei gewählte Richtungen](R3_TQ_ZT_RANG8_CODEX.md). Ausgangspunkt sind [Nr. 127–130, insbesondere Lemma A und §3.3](claude/R3_TQ_ZT_ROBUST_CLAUDECODE.md) und die [Gegenlese](R3_TQ_GEGENLESE_ROBUST_CHATGPT.md).

## Aussage

Sei $V=\mathbb F_q\oplus H$ mit $H=\mathbb F_q^d$, $d=6$ oder $7$. Identifiziere $H$ mit der Schicht auf Höhe null. Die $n=q+1$ oder $q+2$ Spalten $(1,c_i)$ spannen $V$ auf, die $c_i$ seien verschieden. $W\subseteq V$ trifft jede Nebenklasse jeder von zwei Spalten erzeugten Ebene. Setze

$$
A=q^{d-1},\quad R=A/q^2,\quad \delta=|W|-A,\quad
W_0=W\cap H,\quad u=|W\setminus H|.
$$

Setze $N(f)=\#\{i<j:f(c_i)=f(c_j)\}$. Für Rang 7 ($d=6$) gibt es keine weitere Voraussetzung. Für Rang 8 ($d=7$) setzen wir $\#\{f:N(f)\le16L\}=O(Lq^5)$ für alle $1\le L\le q^{1/300}$ voraus, insbesondere genügt die Punktbedingung aus §1.

**Für jedes feste $C>0$ gilt für hinreichend großes $q$**
$$
\delta\le CR\quad\Longrightarrow\quad
u\gg R/\theta,\qquad
\theta=\begin{cases}
d/(a q) & \text{bei mindestens }a q\text{ Spaltenpunkten mit je }d+1\text{ affin unabhängig},\\
q^{-1/d} & \text{sonst}.
\end{cases}
$$
Die Konstante darf von $C$ und den festen Parametern der Spaltenbedingung abhängen. Dies ergibt in Rang 7 allgemein $u\gg q^{3+1/6}$, in der ersten Zeile für beide Ränge $u\gg A/q$. Nr. 130 gibt für kleine Fensterkonstanten in Rang 7 die stärkere numerische Schwelle. Wir erhalten keinen Ausschluss für beliebige $u=O(A/q)$. Insbesondere ist der in KV-L gewünschte Faktor $7C$ nicht erreicht.

Wir zeigen die Unvereinbarkeit
$$
L\to\infty,\qquad L\le q^{1/300},\qquad
\delta\le LR,\qquad u\le R/(\theta L^{20}). \tag{R}
$$
Hier ist $L$ variabel. Gäbe es bei festem $C$ eine Folge mit $u=o(R/\theta)$, wähle $L=\min(q^{1/300},(R/(u\theta))^{1/20})$ mit unendlichem zweitem Term bei $u=0$. Stets ist $u\le qR/L^{20}$ unter (R).

## 1. Das abgeschnittene Spektrum

Sei $D$ die Menge der verschiedenen Sekantenrichtungen. Für $v\in D$ bilde auf $H/v$ die Gewichte
$$
G_v(\ell)=|W_0\cap\ell|-1=E_v^+(\ell)-E_v^-(\ell)
$$
mit Positiv- und Negativteil. Es gelten
$$
E_v^-\in\{0,1\},\quad \sum E_v^-\le u,\quad
0\le E_v^+\le q-1,\quad\sum E_v^+\le\delta.
$$
Denn für ein Spaltenpaar mit Richtung $v$ entsprechen die Geraden bijektiv den Nebenklassen der Paarebene. Jede leere Gerade braucht mindestens einen eigenen Ausreißer. Die Differenz der Massen ist $\delta-u$.

Sei $F=1_{W_0}-1/q$ auf $H$ und $X=|\widehat F|^2$. Auf $v^\perp$ ist $\widehat F=\widehat G_v$. Somit
$$
T_v\le A((q-1)\delta+u)\le2Lq^3R^2,\qquad
\sum X=q^d[(1-1/q)A+(1-2/q)(\delta-u)]\ge q^5R^2/2.
$$
Hier zählt $N(f)$ alle annullierten **Paare mit Vielfachheit**, $m(f)$ die verschiedenen annullierten Richtungen und $k$ alle verschiedenen Richtungen in $D$. Wegen $\sum NX\le 2Lq^5R^2$ und $N\ge1$ tragen die Formen $N\le16L$ mindestens $3q^5R^2/8$. Ferner $k\ge q^2/(4L)$ wie in §2. Die Zahl der Formen $N\le16L$ ist $O(Lq^5)$, denn $m\le N$ und die Rechnungen aus §6 gelten auch mit dieser Schwelle. Im Rang 8 genügt daher auch direkt diese Zählbedingung mit absoluter Konstante.

Ersetze $X$ durch $X'=\min(X,4L^2R^2)$. Auf jedem $v^\perp$ ist bei $X>4L^2R^2$ bereits $X\le4|\widehat E_v^-|^2$, da $|\widehat E_v^+|\le LR$. Summiert über alle Richtungen ist der Verlust höchstens
$$
4 k A u\le 4q^5 R^2/L^{20}=o(q^5R^2).
$$
Bei einer festen Inzidenz von Klasse und Richtung schreibe $Y'$ für die Klassensumme von $X'$ und $Y_v^\pm$ für die von $|\widehat E_v^\pm|^2$. Betrachte nur Klassen mit $N\le16L$ und streiche Klassen mit $Y'<\eta q R^2/L$ für eine genügend kleine absolute Konstante $\eta>0$. Der Verlust an **einfach** gezählter Energie ist $O(\eta q^5R^2)$ nach der Klassenzahl. Summiere jetzt die verbliebenen Klassen über die Richtungen, die sie annullieren. Streiche Inzidenzen mit $Y_v^+<Y'/4$. Dort gilt $Y'\le4Y_v^-$ wegen der Dreiecksungleichung der euklidischen Norm. Der Verlust ist erneut höchstens $4kAu$.

Es bleiben $\gg q^5R^2$ an Inzidenzgewicht. Da $Y'\le4qL^2R^2$, liefern §§2–3 mit angepassten absoluten Konstanten $\gg q^2/L$ Richtungen mit je $\gg q^2/L^2$ Klassen. Wende §3 auf das **positive Maß** $E_v^+$ an. Die Identität für die Hyperebenen verwendet seine eigene Masse anstelle von $\delta$, die höchstens $LR$ beträgt. Die Räume aus (2) erfüllen jetzt
$$
E_v^+(B_v/v)\ge\beta R,\quad F(B_v)\ge\beta R-R/q,\quad
\#\{i<j:c_i-c_j\in U_v\}\le16L.
$$
Die zweite Aussage zählt höchstens $|B_v|/q=R/q$ leere Geraden. Die letzte folgt aus einer einzigen behaltenen Klasse. Für (4) nimmt man $X'$ und $Y'$ im ganzen Argument, mit $16L$ statt $4L$. Alle verwendeten oberen Schranken und die untere Schranke an das Klassengewicht bleiben bis auf absolute Faktoren erhalten.

## 2. Ersatz für (3)

Gruppiere die ausgewählten $v$ nach einem ersten Endpunkt $i$ eines darstellenden Paars. Projiziere ganz $W$ mit Vielfachheiten durch $(z,x)\mapsto x-zc_i$ nach $H$. Das Bildmaß $M_i$ hat Masse $A+\delta$, dominiert $1_{W_0}$ und trifft jede Gerade jeder Richtung in dieser Gruppe. Das Urbild einer solchen Geraden ist gerade eine Paarebenenklasse.

Für festes $T$ aus (3) und $U_v\subset T$ ist also die Masse von $M_i-1/q$ auf der zugehörigen Nebenklasse mindestens $F(B_v)\ge\beta R/2$. Es gibt pro Gruppe höchstens $2L/\beta$ derartige Nebenklassen. Auf ihrer Vereinigung hat $W_0$ wegen der Dominanz höchstens $(1+2/\beta)LR$ Punkte. Verwende bei der Hilfsrechnung für die Schnitte das Zählmaß von $W_0$, damit die Schnittkappe $R/q$ bleibt. Aus (3) wird nach Summation über die Endpunkte
$$
\#\{v: U_v\subset T\}\ll q L^{30}. \tag{3R}
$$
Diese Schranke genügt in §5, weil $qL^{30}=o(q^2/L^{91})$. Sie genügt auch im dualen Schlussschritt. Insbesondere können **zwei verschiedene feste** Räume $A_1,A_2$ der Kodimension drei nur bei $O(q L^{30}+L^9 q^{3/2})$ Mitgliedern gleichzeitig die Schnittbedingung (5) erfüllen.

## 3. Richtungswahl bei Löchern

Für jede Teilfamilie mit $n'\gg q^2/L^{61}$ Mitgliedern brauchen wir eine Richtung $w$ mit
$$
E_w^+((B_v+w)/w)\ge\beta R/4 \tag{T}
$$
für einen festen Anteil der Familie. Beim zweiten Durchgang erfüllen alle Mitglieder (5) für das erste $A_1$, und wir verlangen $w\not\subset A_1$.

**Auswahl der Punkte.** Im ersten Fall wähle für $S$ die angegebenen mindestens $a q$ Punkte. Jede affine Hyperebene enthält höchstens $d$ davon. Sonst starte mit allen Spaltenpunkten und ihrem affinen Spann. Solange die Dimension mindestens zwei ist und eine echte affine Hyperebene mehr als den Anteil $\theta$ enthält, gehe zu diesen Punkten und ihrem affinen Spann über. Nach höchstens $d-1$ Schritten verbleibt eine Menge $S$ mit mindestens $q\theta^{d-1}=q^{1/d}$ Punkten. Auf einer Geraden enthält jede echte affine Teilmenge höchstens einen Punkt.

In beiden Fällen habe $S$ den affinen Spann $x_0+K$, $x_0\in S$. Jeder echte affine Unterraum darin trifft höchstens den Anteil $\theta$. Für jedes Mitglied ist $K\not\subset U_v$, sonst würden schon die Paare aus $S$ die Schranke $16L$ verletzen.

Wir wählen einen Spaltenpunkt $c$ und danach $x$ gleichverteilt aus $S$. Der Vektor $x-c$ soll $w$ erzeugen. Das Ereignis $x=c$ gilt als Fehlschlag. Für einen festen Anteil der Mitglieder erreichen wir gleichzeitig

- die Wahrscheinlichkeit für $x=c$ oder im zweiten Durchgang $x-c\in A_1$ ist höchstens $\theta$,
- für jede Gerade durch null in $H/U_v$ liegt das Bild von $x-c$ mit Wahrscheinlichkeit höchstens $\theta$ darin.

Für die zweite Bedingung genügt, dass $K$ im Quotienten Bilddimension mindestens zwei hat oder $c\notin x_0+K+U_v$. Dann ist das Urbild der Geraden in $x_0+K$ ein echter affiner Unterraum oder leer. Für die erste Bedingung genügt im zweiten Durchgang $K\not\subset A_1$ oder $c\notin x_0+A_1$.

Im ersten Durchgang sowie im zweiten bei $K\not\subset A_1$ wähle aus einer festen affinen Basis der Spaltenpunkte. Bei Bilddimension eins ist $K+U_v$ von Kodimension zwei. Mindestens ein Basispunkt liegt außerhalb des zugehörigen affinen Raums. Eine gemeinsame Wahl bedient per Mittelung mindestens den Anteil $1/(d+1)$.

Bleibt der zweite Durchgang mit $K\subset A_1$. Wähle drei Spaltenpunkte $c_j$, deren Differenzen zu $x_0$ modulo $A_1$ eine Basis bilden. Alle drei erfüllen die erste Bedingung. Versagen alle drei hinreichenden Tests für die zweite Bedingung bei einem Mitglied, hat $K+U_v$ Kodimension zwei und enthält den festen Raum
$$
P=K+\langle c_1-x_0,c_2-x_0,c_3-x_0\rangle.
$$
Seine Dimension ist $\dim K+3\ge4\ge d-3$. Wähle darin einen festen $(d-3)$-Raum $A_2$ verschieden von $A_1$, etwa mit $c_1-x_0\in A_2$. Dann $\dim(U_v\cap A_2)\ge d-4$ wegen $U_v+A_2\subseteq U_v+K$. Nach (3R) und (4) im dualen Schlussschritt sind das $o(n')$ Mitglieder. Unter den übrigen genügt wieder eine der drei Wahlen für einen festen Anteil. Hier geht die Dimensionsgrenze ein.

**Verlustrechnung.** Für jedes so bediente $v$ besteht $(B_v+w)\setminus B_v$ aus $v$-Geraden. Eine feste leere $v$-Gerade außerhalb von $B_v$ kann darin nur liegen, wenn $x-c$ modulo $U_v$ in einer bestimmten Geraden durch null liegt. Diese wird durch die Differenz eines ihrer Punkte zum Aufpunkt von $B_v$ bestimmt. Daher ist der erwartete Verlust an negativen Einheiten höchstens
$$
u \theta\le R/L^{20}=o(\beta R).
$$

Markov und die Schranke $\theta=o(1)$ für Fehlschläge geben für jedes bediente Mitglied mit Wahrscheinlichkeit $1-o(1)$ eine zulässige Richtung mit Verlust höchstens $\beta R/4$. Dann gilt
$$
E_w^+((B_v+w)/w)\ge F(B_v+w)\ge F(B_v)-\beta R/4\ge\beta R/4.
$$
Durch Mittelung gibt es eine gemeinsame Wahl mit (T) für einen festen Anteil. Die beiden Durchgänge von §5 gelten daher mit $E_w^+$ und (3R), jeweils nach Einschränkung auf diesen Anteil. Alle Exponenten bleiben gleich. Die Schlussabschätzung $q^2/L^{121}\gg qL^{30}+L^9 q^{3/2}$ mit divergierendem Verhältnis widerspricht (3R) und (4).

**Grenze des Arguments.** Um in Rang 7 für alle Spaltenlagen $u\gg A/q$ zu erzwingen, müsste diese Rechnung die Löcher mit Faktor $O(1/q)$ mitteln. Allein $\theta=o(1)$ reicht dafür nicht. Die schwächere allgemeine Schranke hängt an der Wahl von $S$. Der Beweis benutzt überdies die gemeinsame Realisierung aller Paarebenen beim Projizieren entlang eines Endpunkts. Das abstrakte Modell getrennter Lochmengen liefert (3R) auf diesem Weg nicht.
