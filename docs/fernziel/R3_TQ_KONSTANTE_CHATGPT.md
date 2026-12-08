# R3-TQ-KONSTANTE — Eine strikte Verbesserung der Konstante 2

**Arbeitsstand:** ein Durchgang, eigene Herleitung, noch nicht gegengelesen; keine Statusänderung im Repo.

**Ergebnis (Beweis, zur Gegenlese):** Teilfrage 1 gelingt ohne Zusatzannahme. Für alle ganzzahligen $q\ge1000$ gilt

$$\boxed{\displaystyle
\Delta(q,q+2,q)\ge
\left\lceil\frac{(q-1)q^q}{q\binom{q+2}{2}+q+1-\frac1{10000}\binom{q+2}{3}}\right\rceil.}$$

Insbesondere erhält man $c=2/29999>0$. Die Verbesserung ist quantitativ klein, aber unabhängig von $q$ und gilt für alle Arrays. Der neue Hebel ist eine lokale Alternative in jedem dreidimensionalen Schnitt: Entweder kostet die Verteilung der Mehrfachflächen einen festen Anteil des maximalen Kreuzungsbudgets, oder es gibt viele Außenpunkte, die in drei Achsrichtungen zugleich Anschluss an das Array haben. Beide Kosten lassen sich global ohne Verlust eines wachsenden Faktors abrechnen.

## 0. Lesebasis

Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`4838d6b85a6fd66498ec6760208eea0607adebb1`](https://github.com/Justus42/covering-arrays-theory/commit/4838d6b85a6fd66498ec6760208eea0607adebb1).

Ausschließlich die Auftragsdatei und die drei freigegebenen Dateien wurden gelesen, jeweils vollständig:

| Datei unter `docs/fernziel/` | Blob-SHA |
|---|---|
| `AUFTRAG_R3_TQ_KONSTANTE.md` | `78f7e3b4053851ebe90fbbc9a62f3b8673a8b2e5` |
| `R3_TQ_UNTEN_CHATGPT.md` | `0cd68f73a90da09c17b8f257960e9f4f79089671` |
| `R3_TQ_KOPPLUNG_CHATGPT.md` | `e0ccca8bb59698ff4dcc37cc1c2d5a1770f17526` |
| `R3_TQ_KOPPLUNG_ABNAHME_CLAUDE.md` | `b2931e15403da0c81855eb3c5ecef28a33ed8789` |

Die Auftragsdatei wurde zunächst über `main` abgerufen, die drei Quellen anschließend über den fixierten Commit. Keine Literaturrecherche, keine weitere Repo-Datei, keine Repo-Änderung. Die numerische Kontrolle stützt sich auf die gelieferten Histogramme und die Messwerte der Abnahme; die Originalarrays und die dort verlinkte Rohdatendatei wurden nicht geöffnet. Kein Bezug auf den parallelen Auftrag.

## 1. Exaktes globales Defizitkonto

Notation der Lesebasis: $n=q+2$, $B=q^q$, $J=\binom n2$, $A\subseteq[q]^n$, $N=|A|=B+d$. Eine Orientierung ist ein Paar freier Koordinaten; jede 2-Fläche $F$ besitzt Belegung $m_F$, Zahl belegter Zeilen und Spalten $a_F,b_F$, Mehrfachüberschuss $M_F=(m_F-1)_+$. Die Gesamtzahl leerer 2-Flächen sei $E$. Echte Arrays haben $E=0$. Doppelte Zeilen können vorher entfernt werden; eine Untergrenze für die resultierende Menge gilt daher auch für Arrays mit Wiederholungen.

**Lemma K4 (Beweis).** Definiere die nichtnegativen Flächendefizite

$$\delta_F=qM_F-(a_Fb_F-m_F),\qquad Z=\sum_F\delta_F.$$

Nichtnegativität folgt aus Lemma 1 der Lesebasis. Insbesondere sind leere und einfach belegte Flächen defizitfrei. Schreibe $X=\sum_F(a_Fb_F-m_F)$, und für einen Außenpunkt $w\notin A$ sei $D(w)$ die Zahl der Koordinatenrichtungen, in denen seine Koordinatengerade einen Punkt von $A$ enthält. Setze

$$G=\sum_{w\notin A:D(w)\ge1}\binom{D(w)-1}{2},\qquad U_3=\sum_{w\notin A}\binom{D(w)}{3},$$

wobei Binomialkoeffizienten bei nicht ausreichendem nichtnegativem oberen Index null sind. Sei $H_0=|\{w\notin A:D(w)=0\}|$ und $P_1=\sum_{i=1}^{n}(|\pi_i(A)|-B)$, mit $\pi_i$ der Projektion durch Weglassen von Koordinate $i$. Dann gilt exakt

$$\boxed{(qJ+q+1)d+qE=(q-1)B+H_0+qP_1+Z+G.}\tag{K4a}$$

Ferner

$$\boxed{U_3\le \frac n3G.}\tag{K4b}$$

Beweis: $X=\sum_{w\notin A}\binom{D(w)}2$, denn jede Kreuzungszelle einer Fläche ist genau ein Außenpunkt mit Anschluss in den beiden freien Richtungen. Weiter ist $\sum_{w\notin A}D(w)=\sum_i(q|\pi_i(A)|-N)$, da jede nichtleere Koordinatengerade einer Richtung genau $q$ Punkte, davon insgesamt $N$ Array-Punkte über alle Geraden dieser Richtung, hat. Aus $\binom D2=D-1+\binom{D-1}2$ für $D\ge1$ folgt

$$X=\sum_{w\notin A}D(w)-(q^n-N)+H_0+G
=(q-1)B-(q+1)d+qP_1+H_0+G.$$

Andererseits $X=q(Jd+E)-Z$ nach K1. Gleichsetzen beweist (K4a). Punktweise gilt für $D\ge3$ die Identität $\binom D3=(D/3)\binom{D-1}2$, und $D\le n$. Für $D=0,1,2$ sind die Beiträge zu $U_3,G$ null. Das beweist (K4b).

Für echte Arrays ist $P_1\ge0$, da jede Projektion auf $q+1$ Koordinaten auf eine vollständige $q$-Koordinatenprojektion weiterprojiziert. Auch beim Kalibrierungszeugen $C_{\rm lin}$ ist $P_1=0$. Im Folgenden wird keine obere Schranke für $P_1$ benötigt.

**Beweis (Reduktion):** Es reicht, $Z+G\ge \gamma qJd$ für eine feste $\gamma>0$ zu beweisen. Das ist stärker als die bloße Striktheit der Ungleichung aus Lemma 2: Striktheit allein liefert keine asymptotische Verbesserung. Wir gewinnen unten $\gamma=1/30000$.

## 2. Die lokale Alternative in einem 3-Schnitt

Wir fixieren eine Menge aus drei freien Koordinaten, die übrigen Koordinaten auf beliebige Werte. Der Schnitt ist ein Würfel $[q]^3$ mit belegter Punktmenge $S$. Seine 2-Flächen zerfallen in drei Klassen, nach der festgehaltenen Koordinate benannt als $x$-, $y$-, $z$-Ebenen. Jede Klasse besteht aus $q$ Ebenen und partitioniert den Schnitt.

Es sei $k=|S|-q$, $e_i$ die Zahl leerer Ebenen in Klasse $i$, $e=e_x+e_y+e_z$, $Z_S=\sum_{F\subset S\text{-Würfel}}\delta_F$ (Summe über die $3q$ Ebenen des Würfels, nicht nur über vollständig belegte Ebenen). Sei $T_S$ die Zahl der Außenpunkte des Schnitts, die in **allen drei** freien Koordinatenrichtungen Anschluss an einen belegten Punkt des Schnitts besitzen.

**Lemma K5 (Beweis).** Für $q\ge1000$ gilt, sogar mit Zulassung leerer Ebenen,

$$\boxed{Z_S+\frac{T_S}{500}+\frac{qe}{1000}\ \ge\ \frac{qk}{10000}.}\tag{K5}$$

### 2.1 Fast defizitfreie Ebenen

**Beweis.** Setze $\varepsilon=1/1000$. Eine Ebene heißt gut, wenn $M_F>0$ und $\delta_F\le\varepsilon qM_F$. Sonst heißt sie nichtgut. Insbesondere sind einfach belegte Ebenen nichtgut, verursachen aber keinen Überschuss. Für jede gute Ebene gilt

$$0.98q\le M_F\le1.01q,\qquad m_F\le1.01q,\qquad a_F,b_F\ge0.99q.\tag{9}$$

Tatsächlich liefert für $m_F\le q$ die Schranke $a_Fb_F\le m_F^2$ die Ungleichung $\delta_F\ge(q-m_F)M_F$, somit $m_F\ge(1-\varepsilon)q$. Für $m_F>q$ ergibt $a_Fb_F\le q^2$ die Schranke $\delta_F\ge(q+1)(m_F-q)$, also $m_F-q\le\varepsilon(m_F-1)$ und $m_F\le q/(1-\varepsilon)\le1.01q$. Die Untergrenze $M_F\ge0.999q-1\ge0.98q$ gilt für $q\ge1000$. Schließlich

$$a_Fb_F\ge(1-\varepsilon)q(m_F-1)+m_F\ge (1-\varepsilon)^2q^2\ge0.99q^2.$$

Für die zweite Ungleichung wurde $m_F\ge(1-\varepsilon)q$ verwendet. Da beide Faktoren höchstens $q$ sind, folgt (9). In einer guten Ebene beträgt die Zahl der Punkte über den ersten Punkt je belegter Zeile bzw. Spalte hinaus jeweils höchstens $m_F-\min(a_F,b_F)\le0.02q$. Insbesondere kann eine Menge von $h$ ausgewählten Zeilen oder Spalten höchstens $h+0.02q$ Punkte der guten Ebene enthalten.

### 2.2 Wenig Defizit zwingt viele gute Ebenen pro Klasse

**Beweis.** Für $k\le0$ ist (K5) unmittelbar wahr. Sei also $k>0$. Ist $e\ge k/10$, so genügt der Lochterm $qe/1000$. Sei daher $e<k/10$.

Schreibe $W_i$ für die Summe der $M_F$ über die nichtguten Ebenen der Klasse $i$, $W=W_x+W_y+W_z$. Ist $W\ge k/10$, so genügt

$$Z_S\ge\varepsilon qW\ge qk/10000.$$

Seien also auch $W<k/10$ und $h_i$ die Zahl guter Ebenen in Klasse $i$. Nach derselben Zählung wie K1, nun lokal, ist der Gesamtüberschuss jeder Klasse $k+e_i$. Also folgt aus (9)

$$\boxed{0.89\frac{k}{q}\le h_i\le\frac{1.1k}{0.98q}\quad(i=x,y,z).}\tag{10}$$

Denn die guten Ebenen tragen mindestens $k+e_i-W_i>0.9k$ und höchstens $k+e_i<1.1k$. Division durch die entsprechenden Grenzen für $M_F$ beweist (10), wobei $0.9/1.01>0.89$. Insbesondere sind alle drei $h_i$ positive ganze Zahlen.

### 2.3 Kleine Anzahlen guter Ebenen sind unmöglich

**Beweis.** Angenommen, $h_x,h_y,h_z\le q/10$. Betrachte die Punkte in den $q-h_y$ nichtguten $y$-Ebenen, die von guten $x$- oder guten $z$-Ebenen geliefert werden.

Jede gute $x$-Ebene trifft mindestens $0.99q$ verschiedene $y$-Werte, also mindestens $q-h_y-0.01q$ nichtgute $y$-Ebenen. Dasselbe gilt für jede gute $z$-Ebene. Innerhalb einer Klasse sind diese Punktmengen disjunkt. Ihre Überlappung zwischen den beiden Klassen ist höchstens $h_x(h_z+0.02q)$: In jeder guten $x$-Ebene liegen in den $h_z$ ausgewählten $z$-Spalten höchstens $h_z+0.02q$ Punkte, nach (9) und der anschließenden Beobachtung. Dies begrenzt auch die Überlappung in den nichtguten $y$-Ebenen.

Jede nichtgute $y$-Ebene kann einen solchen Punkt ohne Mehrfachüberschuss aufnehmen, aber nicht mehr. Selbst bei leeren Ebenen gilt daher

$$\begin{aligned}
 W_y&\ge(h_x+h_z)(q-h_y-0.01q)-h_x(h_z+0.02q)-(q-h_y)\\
 &=(h_x+h_z-1)(q-h_y)-0.01q(h_x+h_z)-h_x(h_z+0.02q)\\
 &\ge0.32q(h_x+h_z)\\
 &\ge0.32\cdot1.78 k>k/10.
\end{aligned}\tag{11}$$

Zur vorletzten Zeile: $h_x+h_z\ge2$, also $h_x+h_z-1\ge(h_x+h_z)/2$; $q-h_y\ge0.9q$ und $h_z+0.02q\le0.12q$. Der Koeffizient ist daher mindestens $0.45-0.01-0.12=0.32$. Die letzte Zeile ist (10). Dies widerspricht $W<k/10$. Also ist mindestens eines der $h_i$ größer als $q/10$.

### 2.4 Viele gute Ebenen erzeugen viele dreifache Anschlüsse

**Beweis.** Aus (10) und $\max h_i>q/10$ folgt

$$k>\frac{0.98}{11}q^2,\qquad \min_i h_i>\frac{0.89\cdot0.98}{11}q>0.075q.\tag{12}$$

Wir zählen Außenpunkte in den Schnitten guter $x$- und guter $y$-Ebenen. Fixiere zunächst eine gute $x$-Ebene. Mindestens $h_y-0.01q$ der guten $y$-Werte werden in ihr getroffen, nach (9). Für jedes solche Paar $(x,y)$ gibt es mindestens $0.98q$ Werte von $z$, die sowohl in der guten $x$-Ebene als auch in der guten $y$-Ebene als $z$-Wert auftreten. Für jede dieser Zellen $(x,y,z)$ gilt:

- die $y$-Gerade durch die Zelle ist in der $x$-Ebene belegt, weil ihr $z$-Wert dort vorkommt;
- die $x$-Gerade ist in der $y$-Ebene belegt, aus demselben Grund;
- die $z$-Gerade ist in der $x$-Ebene belegt, weil der gewählte $y$-Wert dort vorkommt.

Um nur Außenpunkte zu zählen, ziehen wir die belegten Punkte ab. Insgesamt gibt es in den guten $x$-Ebenen höchstens $1.01q h_x$ belegte Punkte. Verschiedene Paare $(x,y)$ ergeben disjunkte Zellmengen. Folglich

$$\begin{aligned}
 T_S&\ge0.98q h_x(h_y-0.01q)-1.01q h_x\\
 &\ge0.8q h_xh_y\\
 &\ge0.8\cdot0.89\cdot0.075\,qk\ge qk/20.
\end{aligned}\tag{13}$$

Für die zweite Zeile genügt nach (12) und $q\ge1000$

$$0.98(1-0.01q/h_y)-1.01/h_y
\ge0.98(1-0.01/0.075)-1.01/75>0.8.$$

Für die dritte Zeile benutzen wir $h_x\ge0.89k/q$, $h_y>0.075q$ und $0.8\cdot0.89\cdot0.075=0.0534>0.05$. Damit $T_S/500\ge qk/10000$. Dies schließt den letzten Fall von K5. Die beiden anderen Fälle wurden bereits durch das Flächendefizit bzw. den Lochterm erledigt. Ende des Beweises.

## 3. Globalisierung und Hauptsatz

**Satz K6 (Beweis).** Für $q\ge1000$ gilt für jede Menge $A\subseteq[q]^n$ die Defizitkopplung

$$\boxed{Z+G+\frac{qE}{1000}\ge\frac{d}{10000}\binom n3.}\tag{14}$$

Summiere (K5) über alle 3-Schnitte aller Orientierungen. Die folgenden Multiplizitäten sind exakt:

1. Jede 2-Fläche gehört zu $n-2=q$ solchen Schnitten, einmal je weiterer freier Koordinate. Also $\sum_S Z_S=qZ$ und $\sum_S e=qE$.
2. Jeder Außenpunkt mit $D(w)$ belegten Achsrichtungen wird in genau $\binom{D(w)}3$ der Zahlen $T_S$ gezählt: wähle drei dieser Richtungen, fixiere alle übrigen Koordinaten auf die Werte von $w$. Also $\sum_S T_S=U_3$.
3. Zu einer festen Dreierorientierung gibt es $q^{n-3}=B/q$ Schnitte. Ihre Punktmengen partitionieren $A$, also $\sum_S k=N-q(B/q)=d$ pro Orientierung und $d\binom n3$ insgesamt.

Somit

$$qZ+\frac{U_3}{500}+\frac{q^2E}{1000}\ge\frac{qd}{10000}\binom n3.$$

Dividiere durch $q$, verwende K4b und $n/(1500q)\le1$, um (14) zu erhalten. Insbesondere wird beim Übergang von Dreifachinzidenzen zum globalen Defizit $G$ kein wachsender Faktor eingebüßt: Der Faktor $n$ in K4b wird durch die $q$-fache Zählung jeder 2-Fläche kompensiert.

**Hauptsatz (Beweis).** Setzt man (14) in K4a ein, ergibt sich sogar die robuste Fassung

$$\boxed{\left(qJ+q+1-\frac1{10000}\binom n3\right)d+\frac{1001}{1000}qE\ge(q-1)B+H_0+qP_1.}\tag{15}$$

Für echte Arrays gilt $E=0$, $P_1\ge0$, $H_0\ge0$. Wegen $\binom n3=qJ/3$ ist der positive Nenner

$$qJ(1-1/30000)+q+1.$$

Folglich

$$\begin{aligned}
 d&\ge\left\lceil\frac{(q-1)B+H_0+qP_1}{qJ(1-1/30000)+q+1}\right\rceil\\
 &\ge\left(\frac{2}{1-1/30000}-o(1)\right)q^{q-2}
 =\left(2+\frac2{29999}-o(1)\right)q^{q-2}.
\end{aligned}\tag{16}$$

Die zweite Zeile ist eine asymptotische Untergrenze, nicht die Behauptung einer asymptotischen Gleichheit für $\Delta$. Der Nenner und die erste Zeile liefern die explizite endliche Fassung für $q\ge1000$. Für das Minimum über alle Arrays folgt genau das verlangte Hauptziel.

**Einordnung (Beweis):** Die Methode setzt nicht voraus, dass die Orientierungssupports klein sind (K3), dass alle Mehrfachflächen volle Permutationen sind oder dass $H_0>0$ ist. Sie verwendet die tatsächliche gemeinsame Realisierung in 3-Schnitten. Der dichte Paritätszeuge bleibt zulässig: Dort hat das Flächendefizit den Wert null, aber das Anschlussdefizit $G$ ist groß. Beim kalibrierten Zeugen mit Löchern bleibt der Lochterm in (15) erhalten. Das erklärt auch, warum eine ausschließlich auf Flächensättigung beruhende Argumentation nicht ausreicht. Das kleine Überschussregime wird über die globale Bilanz (K4a) erzwungen, nicht als zusätzlicher lokaler Dichteparameter vorausgesetzt.

## 4. Kontrollen an den vorgeschriebenen Zeugen und Messwerten

**Status: Beweis (symbolische und arithmetische Konsistenzprüfung).** Es wird zwischen einer direkten Kontrolle, einer Kontrolle mittels beweisbarer Intervallgrenzen und fehlenden Rohdaten unterschieden. Die lokalen Konstanten (9)–(13) sind für $q\ge1000$ hergeleitet; die kleinen Messwerte $q=4,5$ sind keine Instanzen dieser asymptotisch gewählten Schwelle. Wir prüfen trotzdem die resultierenden lokalen und globalen Ungleichungen an ihnen, soweit die berichteten Daten reichen.

### 4.1 $C_{\rm lin}$

Aus der Lesebasis: $d=H_0=P_1=0$, $E=(q-1)B/q$; alle Mehrfachflächen sind volle Permutationsmuster. Daher $Z=0$, $X=qE=(q-1)B$. Aus der Gleichheitsbedingung in Lemma 2 gilt $D(w)\le2$, also $G=U_3=0$. K4a und K4b sind exakt. Auch (14) ist erfüllt, mit linker Seite $qE/1000$ und rechter Seite null. In (15) beträgt die Reserve $qE/1000=(q-1)B/1000$.

Lokal: Nur eine Orientierung hat leere oder mehrfach belegte Flächen, alle übrigen Orientierungen haben genau einen Punkt pro Fläche. Jeder 3-Schnitt enthält eine solche übrige Orientierung und hat deshalb genau $q$ Punkte, also $k=0$. Somit greift der erste Fall von K5; $Z_S=T_S=0$, und sein Lochterm ist nichtnegativ. Die Fallannahmen für (10)–(13), insbesondere $k>0$, sind nicht erfüllt. Für die auftretenden guten Ebenen ist (9) für $q\ge1000$ unmittelbar erfüllt ($m_F=a_F=b_F=q$). Die lochfreie Fassung (16) ist nicht anwendbar, wie erforderlich.

| q | B | E | K4a, beide Seiten | Reserve (15) |
|---:|---:|---:|---:|---:|
| 3 | 27 | 18 | 54 | 0.054 |
| 4 | 256 | 192 | 768 | 0.768 |
| 5 | 3125 | 2500 | 12500 | 12.5 |

### 4.2 Paritätszeuge K2

Für $A=\{x:\sum_i x_i=0\pmod q\}$ gilt $N=qB$, $d=(q-1)B$, $E=H_0=0$, $Z=0$, $X=qJd$. Jede Koordinatengerade hat genau einen Array-Punkt. Folglich gilt $D(w)=n$ für **jeden** Außenpunkt, deren Zahl $qd$ ist. Damit $P_1=nd$, $G=qd\binom{n-1}{2}$ und $U_3=qd\binom n3$. K4a wird zur exakten Identität $qJd=-qd+qnd+qd\binom{n-1}{2}$ in ihrer $X$-Form, und K4b ist Gleichheit.

Lokal hat jeder 3-Schnitt $q^2$ Punkte, $k=q(q-1)$, $e=W=Z_S=0$, $h_x=h_y=h_z=q$, $T_S=q^3-q^2=qk$. Somit ist K5 mit Reserve $19qk/10000$ erfüllt, auch bei kleinem $q$. Für $q\ge1000$ erfüllen die guten Ebenen (9); (10) wird zu $0.89(q-1)\le q\le1.1(q-1)/0.98$. Der hypothetische kleine Fall (11) ist nicht anwendbar. (12) ist erfüllt; in (13) ist $T_S=q^3-q^2\ge0.8q^3$ für $q\ge1000$, und die erste Schranke dort folgt auch direkt durch Einsetzen von $h_x=h_y=q$. In (14) ist $G$ wesentlich größer als $d\binom n3/10000$. (15) und (16) sind ebenfalls erfüllt, schon wegen $d=(q-1)B$ und der Identität K4a. Der Zeuge ist gerade **kein** Gleichheitszeuge des neuen Anschlussdefizits.

| q | d | G | $d\binom n3/10000$ | $Z+G$ |
|---:|---:|---:|---:|---:|
| 3 | 54 | 972 | 0.054 | 972 |
| 4 | 768 | 30720 | 1.536 | 30720 |
| 5 | 12500 | 937500 | 43.75 | 937500 |

### 4.3 Reale Arrays aus der Abnahme

Die Zählung verwendet ausschließlich die Angaben der drei Quellen. Die Abnahme berichtet $s=15/15$ mit $6\le r_p\le26$ bei $q=4$ bzw. $s=19/21$ und $r_p\le750$ bei $q=5$. Die Histogramme der Vorgängerlieferung ergeben die folgenden Summen bei $L=2$:

| q | N | d | Jd | $R_2$ | s | $H_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 340 | 84 | 1260 | 201 | 15 | 6 |
| 5 | 4250 | 1125 | 23625 | 11250 | 19 | 0 |

K1 ist laut Abnahme orientierungsweise mit Gleichheit in der Gesamtüberschusszählung bestätigt. Die Kopplungsabschätzung $R_2\le sd$ ist erfüllt ($201\le1260$, $11250\le21375$). Die berichteten $r_p$-Bereiche sind ebenfalls verträglich: $15\cdot6\le201\le15\cdot26$ bzw. $11250\le19\cdot750$. In (S) sind die Reserven 2568 und 75250, wie in der Vorgängerlieferung. Dies zeigt, dass diese kleinen Arrays nicht nahe der asymptotischen Sättigung liegen.

Für das neue Konto lässt sich ohne Kenntnis der Permutationslagen eine starke Untergrenze für $Z$ gewinnen, nämlich aus Lemma 1

$$Z\ge\sum_{F:m_F\ge2}(q-\min(m_F,q))M_F.\tag{17}$$

Bei $q=4$ sind die Anzahlen der Belegungen 2,3,4 gleich 1059,99,1; bei $q=5$ gleich 12375,5250,250. Daher:

| q | $qJd$ | obere Schranke für $X$ | untere Schranke für $Z$ aus (17) | rechte Seite (14) |
|---:|---:|---:|---:|---:|
| 4 | 5040 | 2724 | 2316 | 0.168 |
| 5 | 118125 | 59250 | 58875 | 3.9375 |

Die Kreuzungsobergrenzen sind hier $\sum_F m_F(m_F-1)$. Die tatsächlichen $X$, $P_1$, $G$, $U_3$ sind nicht überliefert. K4a verlangt bei $q=4$ die Summe $X=354+qP_1+G$ und bei $q=5$ die Summe $X=5750+qP_1+G$. Die daraus folgenden Intervalle $354\le X\le2724$ bzw. $5750\le X\le59250$ sind nichtleer. K4b ist punktweise bewiesen, aber die beiden exakten globalen Seiten sind ohne die Außenpunktdaten nicht nachzählbar. (14) ist dennoch bereits allein durch die Untergrenze für $Z$ arithmetisch bestätigt. Bei $C_{\rm lin}$ und K2 ist (17) Gleichheit mit Wert null.

**Zusätzliche lokale Kontrolle bei $q=4,5$ (Beweis ohne Rohdaten).** Obwohl K5 nur für $q\ge1000$ beansprucht wird, erfüllt jeder 3-Schnitt der beiden gemessenen Arrays auch seine Ungleichung. Alle Ebenen sind nichtleer und haben höchstens 4 Punkte. Daher $0\le k\le3q$. Ist $Z_S>0$, so ist $Z_S\ge1>3q^2/10000\ge qk/10000$. Ist $Z_S=0$, so ist jede Mehrfachfläche eine volle Permutation (Gleichheitsfall von Lemma 1 mit Faktor $q$). Je Klasse gibt es genau $h=k/(q-1)$ volle Ebenen und alle übrigen Ebenen sind einfach belegt. Falls $1\le h<q$, muss $h\le1$ gelten: Jede einfach belegte $y$-Ebene trifft alle $h$ vollen $x$-Ebenen in jeweils einem Punkt. Für $h=1$ liegen für jeden der $q-1$ einfach belegten $y$-Werte die Punkte der vollen $x$- und der vollen $z$-Ebene in derselben Zelle der betreffenden $y$-Ebene; also hätten $q-1\ge2$ verschiedene Punkte in der vollen $x$-Ebene denselben $z$-Wert, ein Widerspruch zur Permutationslage. Somit gilt $h=0$ oder $h=q$. Der Fall $h=q$ benötigt $3q$ volle Ebenen im Schnitt: Er ist bei $q=4$ wegen der einzigen globalen Viererfläche und bei $q=5$ wegen der maximalen Belegung 4 unmöglich. Also $k=0$. Dies bestätigt K5 auch in diesem letzten Fall. Die konkreten $h_i,W_i,T_S$ der Messarrays sind nicht verfügbar; (9)–(13) in ihrer für große $q$ gewählten Form werden nicht als kleine-$q$-Sätze ausgegeben.

Für (15) mit $E=0$ und Weglassen von $qP_1$ ergeben sich folgende Reserven bzw. Untergrenzen (die volle Version einschließlich $P_1$ folgt hier auch aus der überprüften Schranke (14) und der exakten Identität K4a):

| q | $(qJ+q+1)d-(q-1)B-H_0$ | Abzug $d\binom n3/10000$ | verbleibende Reserve | gerundete Schranke (16), nur mit $H_0$ |
|---:|---:|---:|---:|---:|
| 4 | 4686 | 0.168 | 4685.832 | 12 |
| 5 | 112375 | 3.9375 | 112371.0625 | 113 |

Diese endlichen Werte sind lediglich Kontrollwerte der neuen Formel, nicht beanspruchte allgemeine Sätze für $q<1000$. Insbesondere wird keine Verbesserung der bereits besseren kleinen B2-Schranken 22 und 170 behauptet. Eine erneute Verifikation der Originalarrays oder ein Test auf großen $q$ fand nicht statt.

## 5. Abbruch und Übergabe

**Status: Beweis (eigene Herleitung, Gegenlese ausstehend).** Teilfrage 1 ist abgeschlossen. Der kritische neue Schritt ist K5, insbesondere die Überlappungsschranke in (11) und die Zählung echter Außenpunkte in (13); beide sind oben vollständig ausgeschrieben. Die Globalisierung (14) nutzt die exakten Multiplizitäten der 2-Flächen und der Dreifachanschlüsse, und K4a verbucht beide Defizite getrennt. Es handelt sich nicht um eine empirische Stabilitätsvermutung.

Teilfrage 2 ist nach der bedingten Auftragsformulierung nicht erforderlich. Ein Durchgang beendet; keine Optimierung der Konstanten, kein weiterer Suchlauf, keine Aussage zum Ordnungsziel und keine Repo-Änderung. Der Wert 1000 und die kleinen Dezimalkonstanten wurden zur einfachen Überprüfung gewählt, nicht optimiert; alle sind exakte rationale Zahlen. Die Messdatenkontrolle ist durch die fehlenden Rohdaten der einzelnen 3-Schnitte begrenzt, wie in §4 erläutert.

**Bewiesen (zur unabhängigen Gegenlese) ist $c=2/29999>0$ für alle Arrays ohne Zusatzannahme, asymptotisch über alle ganzzahligen $q\to\infty$, mit expliziter endlicher Untergrenze ab $q=1000$.**
