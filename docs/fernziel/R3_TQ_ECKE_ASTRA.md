# Die Ecke bei Stärke q durch gemeinsame Geraden und Parität

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| $\Delta(t,t+2,q)\ge (4-o(1))(t-q+1)q^{t-2}$, insbesondere Faktoren 4 bei $q$ und 8 bei $q+1$ | bewiesen, §§1–3 | alle Arrays, $q\le t=q+o(q)$ |
| $\Delta(q-1,q+2,q)\ge(2-o(1))q^{q-3}$ | bewiesen, §4 | alle Arrays, ungerades $q$ |
| $\Delta(q-1,q+2,q)=0$ | bewiesen, klassischer Bau in §4 | Zweierpotenzen |
| Bei Annäherung an Faktor 4 bleiben im Dreierschnitt zwei Grenzfälle | bewiesen, §5 | $t=q$, gewichtet mit Schnittüberschuss |
| Zählungen an 27 535 binären Viererschnitten und weitere Tests | gerechnet, §6 | endliche Kontrollen |

20.12.2026 · TQ-ECKE · Codex (Astra) · Basis 555be64 · Handbeweise zur Gegenlese (C).

**Lemma Z bleibt offen.** Für $\Delta(t,n,q)=CAN(t,n,q)-q^t$ verbessert §3 an der Ecke den asymptotischen Vorfaktor aus [Satz O](R3_TQ_KOMBINATION_MN_CHATGPT.md) von rund 3,0108 auf 4. Die genaue Ordnung bei $t=q$ und bei festem positivem Abstand darüber bleibt offen. Auf der anderen Seite der Ecke hängt schon das Verschwinden des Überschusses bei Abstand eins vom Alphabet ab.

## 1. Was eine besetzte Gerade leisten kann

Seien $q\ge2$, $n=t+2$, $t\ge1$, $B=q^t$, $J=\binom n2$. Lösche doppelte Zeilen. Dann trifft $S\subseteq[q]^n$ jede Koordinaten-2-Fläche und $|S|=B+d$. Jede Flächenorientierung zerlegt den Raum in $B$ Flächen. Mit $m_F=|F\cap S|$ gilt also

$$
R=\sum_F(m_F-1)=Jd.
$$

Eine Gerade ist besetzt, wenn sie $S$ trifft. Für $w\notin S$ sei $D(w)$ die Zahl seiner besetzten Achsen. Zu jedem Paar solcher Achsen buche in der aufgespannten Fläche $F$ den Wert $2/D(w)$ auf $w$. Das ist die Gewichtung aus [K3′](claude/R3_TQ_SATZ_E_FABLE.md). Die Summe ist

$$
V=\sum_{w\notin S}(D(w)-1)_+
\ \ge\ (q-1)(t+1-q)B-(t+1)d.                                      \tag{1}
$$

In jeder Richtung sind mindestens $B$ Geraden besetzt, wie man durch Bündeln in einer Flächenorientierung sieht. Also ist $\sum D\ge n(qB-|S|)$. Subtraktion der Zahl $q^n-|S|$ der Außenpunkte gibt (1).

**Satz.** Für alle diese Mengen gilt

$$
V\le P(q,t)d,\qquad P(q,t)=\binom{t+2}2\left(\frac q2+\frac{8(q-1)}t\right). \tag{2}
$$

Zum Beweis kopiere jede Buchung in die $t$ Dreierschnitte $C$ durch $F$. Im Schnitt gibt es durch $w$ zwei weitere Flächen, je eine durch jede der beiden gewählten Geraden. Behalte die Kopie genau dann, wenn **beide** Querflächen genau einen Punkt von $S$ enthalten. Sei $W_C$ der behaltene Wert. Wir zeigen zunächst

$$
0\le tV-\sum_C W_C\le 8(q-1)R.                                    \tag{3}
$$

Für eine besetzte Gerade $\ell$ sei $h_\ell$ die Zahl der Flächen durch sie mit mindestens zwei Punkten. An jedem Außenpunkt $w$ auf $\ell$ beträgt die Summe der ursprünglichen Buchungen mit dieser Achse genau $2(D(w)-1)/D(w)\le2$. Jede solche Buchung verliert wegen dieser Achse höchstens $(h_\ell-1)_+$ Kopien. Denn die Ausgangsfläche enthält schon mindestens zwei Punkte und jede weitere Fläche durch $\ell$ bestimmt eine einzige Zusatzrichtung. Auch wenn beide Achsen einen Verlust melden, liefert die Summe eine obere Schranke. Nun hat $\ell$ höchstens $q-1$ Außenpunkte und

$$
\sum_{\ell\ \mathrm{besetzt}} h_\ell
\le\sum_{F:m_F\ge2}2m_F\le4R.
$$

Das beweist (3). Hier wird die Kopplung über alle Spalten benutzt. Die Verteilung von $D(w)$ allein sagt nicht, welche weiteren Flächen durch eine bestimmte beteiligte Gerade mehrfach belegt sind. Der [Zeuge für $L_4$, Nr. 314](R3_TQ_METHODENGRENZE_ASTRA.md) mit Faktor 4 steht zum Ergebnis nicht im Widerspruch.

## 2. Die Aufteilung einer einfach belegten Querfläche

Fixiere $C$, setze $k=|S\cap C|-q$. Jede der drei Parallelklassen hat Überschuss $k$. Für $k=0$ gibt es keine Buchung. Sei also $k>0$. Jede Klasse hat höchstens $q-1$ einfach belegte Flächen.

Betrachte eine Fläche $F$ in $C$ mit $m=m_F\ge2$. Klassifiziere ihre $m$ Punkte aus $S$ danach, welche der beiden Querflächen durch den jeweiligen Punkt einfach belegt sind.

| Anzahl | einfach belegte Querflächen |
|---:|---|
| $g$ | beide |
| $r$ | nur die erste |
| $s$ | nur die zweite |
| $z$ | keine |

Für eine behaltene Buchung müssen die beiden Geraden in $F$ jeweils in einer einfach belegten Querfläche liegen. Es gibt $g+r$ bzw. $g+s$ solche besetzten Geraden. Genau $g$ ihrer Kreuzungen sind selbst Punkte aus $S$. Jede Buchung wiegt höchstens eins. Damit ist der Beitrag von $F$ zu $W_C$ höchstens $(g+r)(g+s)-g$.

Gib jeder einfach belegten Fläche eine Einheit. Ihr einziger Punkt liegt in zwei weiteren Flächen. Ist nur eine davon mehrfach belegt, bekommt sie die Einheit. Sind es beide, erhält jede die Hälfte. Sind es keine, verfällt die Einheit. Die Hälfte der so an $F$ vergebenen Menge ist

$$
u_F=g+(r+s)/4,\qquad \sum_{F:m_F\ge2}u_F\le 3(q-1)/2.
$$

Die Teilung ist nötig. Etwa im binären Würfel mit den drei Einheitsvektoren unterstützt jede einfach belegte Fläche zwei mehrfach belegte.

Die folgende Identität erklärt den Preis der Teilung. Schreibe $u=u_F$ und $m=g+r+s+z$. Dann

$$
mu-(g+r)(g+s)=\frac{(r-s)^2+g(r+s)}4+zu\ge0.                       \tag{4}
$$

Somit kostet die Fläche höchstens $(m-1)u+(r+s)/4$. Es gilt $m-1\le k$ und über alle mehrfach belegten Flächen in $C$ ist $\sum(r+s)\le\sum m\le6k$. Also

$$
W_C\le\tfrac32(q-1)k+\tfrac32 k=\tfrac32 qk.                      \tag{5}
$$

Über alle Schnitte gilt $\sum_C k_C=\binom n3d=tR/3$, denn jede Wahl dreier Achsen zerlegt $S$ in $q^{t-1}$ Schnitte. Mit (3) folgt $tV\le tqR/2+8(q-1)R$, also (2). Der Beweis erlaubt beliebige Geradenbesetzungen.

## 3. R3 einschließlich der endlichen Schranke

Aus (1) und (2) folgt für $t\ge q$

$$
\boxed{\displaystyle
\frac{\Delta(t,t+2,q)}{q^t}\ \ge\
\frac{(q-1)(t+1-q)}{P(q,t)+t+1}.}                                  \tag{6}
$$

Für $t=q+o(q)$ beträgt der Nenner $(1+o(1))q^3/4$. Für $t/q\to a>1$ fest erhält man $(4(a-1)/a^2-o(1))/q$. Insbesondere liefert schon $t=2q-2$ den Faktor $1-o(1)$ vor $q^{t-1}$. Das gilt dann auch für jedes größere $t$ durch Symbolschnitt wie in [Nr. 313](R3_DIAGONALE_ZWISCHENBEREICH_DOT.md). Bei Fixierung einer Spalte bleibt in jeder der $q$ Schichten ein Array auf der vorigen Diagonalstufe.

## 4. R4 bei Stärke $q-1$

Jetzt seien $n=q+2$, $B=q^{q-1}$, $|S|=B+d$. Jede Koordinaten-3-Fläche ist getroffen. Setze $b=1+n(q-1)$.

**Satz für ungerades $q\ge3$.**

$$
\boxed{\displaystyle
\frac{\Delta(q-1,q+2,q)}{B}\ \ge\
\frac{q^3-b}{b+nq(2P(q,q-1)+q)}
=\frac{2-o(1)}{q^2}.}                                               \tag{7}
$$

Lösche Spalte $i$ und entferne Duplikate. Die Bildmenge $S_i$ trifft jede 2-Fläche in $q+1$ Spalten. Ihr Überschuss $d_i$ liegt zwischen null und $d$. Für ihre Außenpunkte $y$ benutze $D_i,V_i$ wie in §1. Bei $t=q-1$ verschwindet der Hauptterm in (1). Die dortige ungekürzte Zählung gibt $\sum_y(D_i(y)-1)\ge -q d_i$. Mit (2) folgt

$$
\sum_{y\notin S_i}|D_i(y)-1|
=2V_i-\sum_{y\notin S_i}(D_i(y)-1)
\le (2P(q,q-1)+q)d_i.                                               \tag{8}
$$

Sei $x$ ein Wort im Abstand mindestens zwei von $S$. Auf den $n$ Spalten verbinde $i,j$ genau dann, wenn die $ij$-Fläche durch $x$ getroffen ist. Das Wort $x_{\hat i}$ nach Löschen von $i$ liegt außerhalb von $S_i$, und der Grad von $i$ ist genau $D_i(x_{\hat i})$. Bei ungeradem $n$ können nicht alle Grade eins sein. Jedes solche $x$ trägt also mindestens eins zur Summe der absoluten Abweichungen bei.

Es gibt mindestens $q^3B-b(B+d)$ solche Wörter, und jeder Außenpunkt einer Projektion hat höchstens $q$ solche Urbilder. Summieren von (8) gibt

$$
q^3B-b(B+d)\le nq(2P(q,q-1)+q)d.
$$

Umstellen beweist (7).

**Zweierpotenzen.** Über $\mathbb F_q$ mit Charakteristik zwei verwende als Spalten einer Prüfmatrix $(1,a,a^2)^\top$ für alle $a$ sowie $(0,1,0)^\top,(0,0,1)^\top$. Je drei sind unabhängig. Für die ersten Spalten gilt Vandermonde, bei einer Zusatzspalte treten Differenzen verschiedener Werte oder ihrer Quadrate auf, bei beiden ist die Determinante eins. Somit ergänzt der Kern jede Vorgabe von $q-1$ Koordinaten eindeutig. Das ist der klassische Hyperovalbau. Es folgt $\Delta=0$. Für übrige gerade Alphabete und für $t\le q-2$ ergibt sich hier keine Entscheidung.

## 5. Was bei Faktor 4 in den Dreierschnitten nötig wäre

Sei $t=q$ und $d=(4+o(1))q^{q-2}$ für eine Folge von Mengen wie in §1. Ziehe $C$ mit Wahrscheinlichkeit proportional zu $k_C$. Mit Wahrscheinlichkeit $1-o(1)$ hat jede der drei Orientierungen eine Fläche mit $m-1=k_C-o(q)$. Für diese drei Flächen gilt gemeinsam einer der folgenden Fälle.

| Typ | $k_C/q$ | Gestalt in jeder der drei Flächen |
|---|---:|---|
| Teilpermutation | $1/2+o(1)$ | $g=q/2+o(q)$ Punkte mit beiden Querflächen einfach belegt |
| Geraden | $2+o(1)$ | $r,s=q+o(q)$, bis auf $o(q)$ Punkte auf den beiden Schnittgeraden mit den anderen ausgezeichneten Flächen |

Die Menge der $g$ Punkte im ersten Fall ist eine Teilpermutation, da zwei ihrer Punkte auf derselben Geraden eine Querfläche doppelt belegen würden. Die Aussage erlaubt Mischungen der beiden Typen zwischen den Schnitten. Formal konvergiert der Abstand zum jeweils näheren Profil in Wahrscheinlichkeit gegen null.

**Beweis.** (1)–(3) geben $V\sim qR/2$ und $\sum W_C\sim tqR/2$. Nach (5) konvergiert $W_C/(qk_C)$ unter der angegebenen Verteilung in Wahrscheinlichkeit gegen $3/2$. Es genügt, eine beliebige Folge einzelner Schnitte mit dieser Konvergenz der Werte zu betrachten.

Schreibe $k=k_C$. Es ist $k=\Theta(q)$. Denn je Klasse ist die Summe der Produkte $(g+r)(g+s)$ höchstens $q^2$, da jede einfach belegte Querfläche innerhalb einer festen Klasse höchstens einmal zählt. Andererseits gilt $\sum m^2\le6k(k+1)$ über die mehrfach belegten Flächen. Diese beiden Schranken für $W_C$ geben die obere bzw. untere Schranke für $k$.

Aus den nichtnegativen Verlusten in (4)–(5) folgt

$$
\sum u_F=(3/2-o(1))q,\qquad
\sum (k-m_F+1)u_F=o(q^2),\qquad
\sum\big((r-s)^2+g(r+s)+4zu_F\big)=o(q^2).
$$

Der Zusatz $\sum(r+s)/4$ ist nur $O(q)$. In jeder Klasse hat höchstens eine Fläche $m_F-1>k/2$. Alle übrigen zusammen haben $\sum u_F=o(q)$ nach der mittleren Beziehung. Für die höchstens drei ausgewählten Flächen gehe zu einer Teilfolge über, auf der alle durch $q$ geteilten Zahlen konvergieren. Fehlende Flächen zählen mit Gewicht null.

In jeder Klasse von Querflächen müssen $q-o(q)$ der verfügbaren Einheiten verteilt werden. Eine ausgewählte Fläche empfängt von den beiden anderen Klassen $g+r/2$ und $g+s/2$, also jeweils $u_F+o(q)$. Jede der drei Paarsummen der ausgewählten Gewichte ist folglich $q+o(q)$. Damit sind alle drei Gewichte $q/2+o(q)$ und $m_F-1=k-o(q)$. Nach der letzten Verlustformel ist $z=o(q)$ und im Grenzwert verschwindet entweder $(r+s)/q$ oder $g/q$. Im ersten Fall ist $m_F/q\to1/2$, im zweiten $m_F/q\to2$. Das gemeinsame $k$ erzwingt denselben Fall in allen drei Klassen. Im zweiten Fall treffen die Punkte mit genau einer einfach belegten Querfläche bis auf $o(q)$ Ausnahmen eine der beiden anderen ausgewählten Flächen, denn dort verbleiben je Klasse nur $o(q)$ Überschuss und damit höchstens $o(q)$ Punkte in sonstigen Mehrpunktflächen. Das beweist die Behauptung auf jeder konvergenten Teilfolge und somit die Profilaussage.

**Lokale Schärfe.** Zähle für $D(w)$ im isolierten Würfel nur die drei Würfelachsen. Für $q=2h+1$ nimm den Ursprung und für $1\le i\le h$ die Punkte

$$
(0,i,i),\qquad(i,0,i+h),\qquad(i+h,i+h,0).
$$

Jeder von null verschiedene Wert kommt in jeder Spalte genau einmal vor.
Hier ist $k=h$ und $W_C=3h(h-1)$, denn in jeder Nullfläche bleiben die außerdiagonalen Kreuzungen der $h$ einfach belegten Querflächen je Seite. Für den zweiten Typ nimm die drei Koordinatenachsen samt Ursprung. Dann sind $k=2(q-1)$ und $W_C=3(q-1)^2$. In beiden Beispielen hat jede behaltene Kreuzung genau zwei besetzte Achsen. Beide Quotienten $W_C/(qk)$ streben gegen $3/2$. Eine uniforme Verbesserung von (5) im Hauptterm allein ist damit ausgeschlossen. Ob sich diese Muster in vielen überlappenden Schnitten global vertragen, bleibt offen.

## 6. Kontrollen

Der [Prüfer](../../scripts/fernziel/ecke_tq/check.py) berechnet die behaltenen Werte direkt an Außenpunkten und die Schranken separat aus den Zeilen. Er prüft alle 27 535 blockierenden Teilmengen des binären Viererwürfels, weitere 26 durch Ergänzen fehlender Tupel erzeugte Mengen bei $q=3,4,5$, beide Typen aus §5 bis $q=31$ und die Projektionen aus §4 an je einer Menge für $q=3,5$. Die Variante der drei Achsen ohne Ursprung wird ebenfalls geprüft. Sie widerlegt schon bei $q=2$ die stärkere Zwischenabschätzung $W_C\le3(q-1)k/2$ ohne den Teilungsrest.

Untere Schranken aus (6) und (7), auf sechs Stellen gerundet. Die ersten drei Spalten nach $q$ sind durch $q^{t-2}$ normiert, die letzte durch $q^{t-1}$. Das sind Formelwerte, keine Schätzungen von Optima.

| $q$ | $t=q-1$ | $t=q$ | $t=q+1$ | $t=2q-2$ |
|---:|---:|---:|---:|---:|
| 5 | 0,213732 | 0,518403 | 0,883652 | 0,265340 |
| 51 | 1,407231 | 2,827245 | 5,469894 | 0,838510 |
| 101 | 1,659332 | 3,322948 | 6,526784 | 0,912701 |
| 1001 | 1,960682 | 3,921423 | 7,827345 | 0,990583 |
| 100001 | 1,999600 | 3,999200 | 7,998240 | 0,999905 |

Keine Suche nach einem Tabellenrekord. Python 3.12.14, Seed 314, AMD EPYC 9V74, ein Prozess. Erstlauf 14,463 s, Wiederholungen 15,554 und 15,283 s, zusammen 45,300 s. Drei bytegleiche Ausgaben. [Ausgabe](../../scripts/fernziel/ecke_tq/output.txt) und [Prüfsummen](../../scripts/fernziel/ecke_tq/SHA256SUMS).

```bash
cd scripts/fernziel/ecke_tq
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
```
