# Methodengrenze für Lemma Z bei vier freien Spalten

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| $d=(4+o(1))q^{q-2}$ ist zulässig, das Minimum hat Ordnung $q^{q-2}$ | C, Beweisvorschlag von Codex (Astra), ohne Gegenlese | Relaxation $L_4$ aus §1, alle hinreichend großen ganzen $q$ |
| LP mit endlicher Spaltenauswahl für $q=4,5,6,7$ und rationale Kontrollen bis $q=10001$ | numerische LPs bzw. exakte Rechnungen | §6, keine Optima des vollen LP behauptet |

20.12.2026 · Basis `09f8bd8`. Wie bei der [R1-Methodengrenze](FERNZIEL.md) gilt die Schranke für die angegebene Relaxation. **Lemma Z bleibt offen.**

## 1. Definition von $L_4$

Seien $n=q+2$, $B=q^q$, $Q=B/q^2$, $V=q^n$, $N=B+d$, $J=\binom n2$. Minimiere $d\ge0$. Alle Zählungen außer den lokalen Konfigurationen dürfen gebrochen sein. Wir mitteln über Symbolumbenennungen je Spalte und Permutationen der Spalten. Durch Mittelung eines echten Arrays ohne Zeilenduplikate erhält man die folgenden Daten.

**Schnitte.** Für jede Wahl von höchstens vier freien Spalten und aller übrigen Werte gibt es ein Wahrscheinlichkeitsmaß auf Teilmengen des Schnitts. Jede Realisierung ist eine 0/1-Menge und trifft jede darin enthaltene Koordinaten-2-Fläche. Einschränkung auf jeden kleineren Schnitt muss genau dessen Gesetz ergeben, auch für vorgegebene Werte. Der Einpunktwert ist $N/V$. Gleichwertig genügt ein symmetrisches Gesetz auf ganzen Viererschnitten. Das Gesetz auf dem Durchschnitt zweier sich schneidender Schnitte ist eindeutig. Denn die Symmetrie des Viererschnitts macht das Randgesetz unabhängig von der Wahl und den Werten der zusätzlich fixierten Achsen. Auch die üblichen Projektionen auf $j\le4$ **behaltene** Spalten haben damit je Tupel Erwartungswert $N/q^j$. Im Zeugen können sogar alle diese Tabellen ganzzahlig gewählt werden (§5).

**Punkte.** Zusätzlich gibt es eine Verteilung über ganze lokale Daten eines zufälligen Punktes $w$. Sie enthält seinen Belegungsindikator $b$, die $n$ Zahlen $l_i$ der weiteren Zeilen auf den Achsen durch ihn und bei $b=0$ einen einfachen Graphen auf den Achsen mit $l_i=0$. Bei einem echten Array markiert eine Kante $ij$ die [blinde Ecke](blinde_ecken/R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md) in der $ij$-Fläche durch $w$. Diese Fläche ist eine Teilpermutation der Größe 2 bis $q-1$, und beide Werte von $w$ sind unbenutzt. Die folgenden Ränder werden gleichgesetzt.

1. Für jede Wahl von bis zu vier Achsen muss das gemeinsame Gesetz von $b$ und den dortigen $l_i$ genau aus dem entsprechenden Schnitt stammen.
2. Für jedes Tripel müssen bei Außenpunkten das Muster der belegten Achsen und der induzierte Markierungsgraph gemeinsam wie im Dreischnitt verteilt sein. Die Kanten sitzen nur auf leeren Achsen. Bis auf Symmetrie sind die zusätzlichen Zähler daher die bedienten Markierungen $A_C$ (eine belegte Achse) und die Anzahlen $I_{j,C}$ der Punkte mit null belegten Achsen und genau $j=1,2,3$ Kanten. Für null Kanten folgt die Zahl durch Subtraktion. Die Normalisierung je Würfel ist Division durch $q^3$.

Es gibt keine Kopplung des **ganzen** Markierungsgraphen auf vier Achsen mit dem Viererschnitt. Die Schnitte haben gemeinsame Randgesetze, keine gemeinsame Realisierung auf allen $n$ Spalten.

**Teilkern.** Für jedes Ankerpaar gibt es eine zusätzliche rote Teilmenge in den Schnittgesetzen, ebenfalls konsistent unter Einschränkung. Rot hat Punktmasse $(B-h)/V$. In einer Fläche mit zwei alten oder zwei Ankerachsen liegt höchstens ein roter Punkt. Zwei rote Punkte im Abstand eins sind verboten. Die unmarkierten Gesetze bleiben dieselben für alle Ankerpaare. Für die Matchingszahl $M$ fordern wir
$$
0\le h\le B,\quad (q^2-1)h+2q^2d\ge(q-1)B,\quad
M\le h\le2M,\quad 2M\le B,\quad
M\le\sum_{F\ \mathrm{alt}}\mathbb E\lfloor m_F/2\rfloor. \tag{1}
$$
Hier ist $m_F$ die Zeilenzahl der Fläche. Zur Gültigkeit wähle in einem echten Array einen größtmöglichen [Teilkern, Nr. 283](R3_TQ_STREIFEN_OHNE_SOLLPARTITION_DOT.md) und ergänze auf einen Vertreter pro altem Wort. Bei gleichem Ankerlabel und altem Abstand höchstens zwei liegt ein Konflikt vor. Der Kern ist eine größte unabhängige Menge dieses Graphen. Somit ist $h$ die minimale Knotenüberdeckungszahl und $M$ die maximale Matchingzahl. Jedes Matchingpaar lässt sich auf eine alte Fläche buchen. Die Ungleichung für den größten Kern impliziert sie für jeden kleineren. Im LP wird die Maximalität durch diese notwendigen Bedingungen erfasst, kein globaler Konfliktgraph verlangt.

**Bilanzkontrolle.** Alle folgenden Gleichungen sind Teil von $L_4$ und folgen bereits aus den Rändern. Summen über Punkte bzw. Schnitte bedeuten jeweils Anzahl mal Erwartungswert.

- Für einen Außenpunkt sei $t=\#\{i:l_i>0\}$, $e$ die Kantenzahl und $F_j$ die Zahl der Dreiermengen leerer Achsen mit $j$ Kanten. Dann $\sum_C I_{j,C}=\sum_w F_j$, $\sum_C A_C=\sum_w te$ und $\sum_C B_C=q\sum_w e$ für die rohe Blindzahl. Also gelten die deduplizierte und die rohe Bilanz inklusive der Überlappungen aus [Nr. 277](blinde_ecken/R3_TQ_BLINDE_ECKEN_464_DOT.md) und [Nr. 278–280](blinde_ecken/R3_TQ_BLINDE_ECKEN_DEDUP_DOT.md).
- Mit $a_F,b_F$ den Projektionsgrößen in $F$, $Z_F=q(m_F-1)-(a_F b_F-m_F)$, $R_1=\sum_\ell(m_\ell-1)_+$ über alle Geraden und $T_C=V_3(C)$ gilt
$$
\sum_C(k_C,Z_C,r_C,T_C)=
\left(\binom n3 d,\ q\sum_F Z_F,\ \binom{n-1}2 R_1,\ \sum_{w\notin S}\binom t3\right).
$$
Dabei $k_C=m_C-q$, $Z_C,r_C$ sind die Summen im Würfel. Ferner $\sum_{w\notin S}t=n(q-1)N-qR_1$ und $\sum_{w\notin S}\binom t2=qJd-\sum_F Z_F$. Somit gelten die gemeinsame [Kq-Bilanz, Nr. 226](R3_TQ_KOPPLUNG_686_OPUS.md) und sämtliche gültigen lokalen Preise auf ihren ganzzahligen Würfeln. Eine Fortsetzung der numerischen K4–K6-Preise auf höhere $q$ wird nicht vorausgesetzt.
- Setze $c=b+\sum_i l_i$. Für die ungeordneten Paarzahlen $P_1,P_2$ in Abstand eins und zwei (aus Geraden bzw. Flächen mit Unterschied in beiden Koordinaten) gilt [Nr. 302 Satz 1](claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md)
$$
\sum_w(c-1)=(q-1)B+(q^2+q-1)d,\qquad
\sum_w\binom c2=qP_1+2P_2.
$$
Alle Produkte verwenden höchstens zwei Achsen. Auch die dortige Geradensumme folgt im Mittel aus den Flächenrändern.

Schon $R_1\le nd$ (jede Geradenrichtung in einer Flächenrichtung bündeln) und $a_F b_F-m_F\le q(m_F-1)$ geben mit $\binom t2\ge t-1$ die Untergrenze $q(J+n)d\ge(q-1)B$. Hier gilt $a_F b_F\le m_F^2$ bis $m_F=q$ und darüber $a_F b_F\le q^2$. Damit genügt für die Ordnung der folgende obere Zeuge.

## 2. Vier Typen ganzer Schnitte

Jeden Typ unabhängig von der Wahl der vier Achsen gleichmäßig umbenennen und permutieren. Alle Typen haben Mindestabstand mindestens zwei. Außerhalb ist also $l_i$ ein Bit und innerhalb stets null. Ein Dreischnitt entsteht durch Fixieren einer zufälligen Koordinate auf einen zufälligen Wert.

- **O.** Ein $OA(q^2;2,4,q)$, also zwei orthogonale lateinische Quadrate. Existenz für alle $q\ge7$ nach Bose, Shrikhande und Parker, *Further results on the construction of mutually orthogonal Latin squares and the falsity of Euler's conjecture*, Canadian Journal of Mathematics 12 (1960), 189–203. Jede Fläche trägt einen Punkt.
- **P.** Das [Matching-Paar aus Nr. 171](R3_TQ_KUGEL_OPUS.md), hier direkt als $(a,a,b,b)$ und $(a,b,a,b)$ für alle $a,b$, Vereinigung ohne Duplikate. Jedes Koordinatenpaar ist in mindestens einem Produkt frei. Größe $2q^2-q$. Jeder Dreischnitt ist bis auf Umbenennung $(0,t,t)$ und $(t,0,t)$ für alle $t$.
- **D.** Zu O eine unabhängig symbolpermutierte Kopie hinzufügen. Aus der Kopie alle Punkte im Abstand höchstens eins zu O entfernen. Im Mittel werden höchstens $1+4(q-1)$ Punkte entfernt, denn jeder Kopiepunkt ist gleichverteilt. Wähle eine solche Permutation mit höchstens diesem Verlust. Größe $2q^2-O(q)$. Alle Flächen tragen einen oder zwei Punkte.
- **H.** Alle Wörter mit Koordinatensumme null modulo $q$, Größe $q^3$. Jede Fläche ist eine volle Permutation.

Pro Dreischnitt bezeichne $A,I_j$ die mittleren Blindzahlen. O und H liefern null. Für P ist
$$
A=I_2=I_3=0,\qquad I_1=(q-1)(q-2)^2=:s.
$$
Nur die Ebenen mit dritter Koordinate ungleich null markieren. Beide ersten Werte müssen außerhalb von null und dem dritten Wert liegen. Die dritte Achse bleibt dann leer.

Für D gilt
$$
A=6q^2+O(q),\qquad I_3=q^3+O(q^2),\qquad I_1+I_2=O(q^2). \tag{2}
$$
Vor Löschung liegen je Würfel zwei Transversalen vor. Im Mittel fehlen nach Löschung $O(1)$ Kopiezeilen, also haben $3q-O(1)$ Ebenen zwei Punkte. Bei einer solchen Ebene liefert jede der beiden Transversalen entlang der senkrechten Achse bis auf $O(1)$ und die fehlenden Zeilen je einen Treffer pro Zeile. Denn die zwei verbotenen Werte je Querkoordinate streichen höchstens vier Zeilen pro Transversale, und doppelte Achstreffer sind ausgeschlossen. Dies gibt die erste Formel. Jede Einzelebene kostet höchstens $q^2$ dreifach markierte Punkte, belegte Achsen kosten zusammen $O(q^2)$ Punkte. Der Rest ist dreifach markiert.

## 3. Mischung und Punktmomente

Setze $r=\lfloor\sqrt q\rfloor$, $t_*=r+3$, $a=3+12/r$. Gib P, D und H die Gewichte
$$
x=a/q^2,\qquad y=\frac{x s}{(q-1)A-I_1-2I_2-3I_3},\qquad
z=\frac{x r}{(n-t_*)q^2},
$$
wobei die Blindzahlen rechts zu D gehören. O erhält den Rest. Der Nenner von $y$ ist $3q^3+O(q^2)$, also $y/x=1/3+O(1/q)$. Alle Gewichte sind für große $q$ zulässig. Da $N/B$ die mittlere Größe geteilt durch $q^2$ ist, folgt
$$
d/Q=q^2\left[x(1-1/q)+y(1-O(1/q))+z(q-1)\right]=4+O(q^{-1/2}).
$$

Schreibe $p_j$ für die Masse von Außenpunkten mit $t=j$, normiert durch $V$. Die ersten vier Binomialmomente $m_i=\sum_j\binom ji p_j$ bestimmen durch Inversion das ganze symmetrische Bitgesetz auf vier Achsen. Die Masse der Innenpunkte ist $\rho=N/V$, also $m_0=1-\rho$, $m_1=n(q-1)\rho$. Für $i=2,3,4$ ist $m_i/\binom ni$ die Wahrscheinlichkeit, dass am Außenpunkt alle $i$ ausgewählten Achsen belegt sind, mit Normierung durch sämtliche Punkte.

| Typ | zwei | drei | vier |
|---|---|---|---|
| O | 0 | 0 | 0 |
| P | $2(q-1)(q+1)/(3q^3)$ | $(q-1)/q^3$ | 0 |
| D | $(2+O(1/q))/q^2$ | 0 | 0 |
| H | $(q-1)/q$ | $(q-1)/q$ | $(q-1)/q$ |

Für P liefern im beschriebenen Würfel zwei volle Ebenen und $q-1$ Zweier je $m_F(m_F-1)$ Kreuzungen, zu teilen durch $3q^3$. Drei Achsen treffen genau bei $(0,0,t)$ mit $t\ne0$. Vier sind unmöglich, denn die erfüllten Gleichheiten der beiden Paarungen dürfen keine ganze Paarung enthalten. Zwei Gleichheiten verschiedener Paarungen teilen eine Koordinate, ihre komplementären Achsen decken nur drei Stellen. Bei D kann jede beteiligte OA höchstens eine Achse treffen, und es gibt je Orientierung $q^2-O(q)$ Zweierflächen.

Die Wahl von $z$ ergibt exakt $m_4/m_3=(t_*-3)/4$. Setze alle Außenmassen außer den folgenden auf null.
$$
p_{t_*}=m_3/\binom{t_*}3,\quad
p_2=m_2-\binom{t_*}2p_{t_*},\quad
p_1=m_1-2p_2-t_*p_{t_*},\quad
p_0=m_0-p_1-p_2-p_{t_*}.
$$
Es gilt $m_2=a/(3q)+O(q^{-2})$, $m_3=a/(6q)+O(q^{-3/2})$. Daher $p_2\sim1/q$, $p_1\to1$ und
$$
p_0=m_0-m_1+m_2-3m_3/t_*=(5/2+o(1))q^{-3/2}>0.
$$
Hier geht die Identität $\binom{t_*-1}2/\binom{t_*}3=3/t_*$ ein. Die letzte Gleichung nutzt $m_0-m_1=-1/q+O(q^{-2})$. Wähle die $j$ belegten Achsen jeweils gleichverteilt.

## 4. Ein Markierungsgraph für alle Blindzahlen

Seien $U_j=\binom n3 (x s\,1_{j=1}+y I_j)/q^3$ die verlangten Anzahlen unbedienter Tripel pro Umgebungspunkt und $D_A=\binom n3 y A/q^3$. Die Wahl von $y$ ist gerade
$$
U_1+2U_2+3U_3=(q-1)D_A.
$$
Alle Marken kommen auf Punkte mit $t=1$. Ihre $m=n-1$ leeren Achsen erhalten einen der folgenden gleichmäßig umbenannten Graphen. Die Massen sind absolut, also noch durch $p_1$ zu teilen, wenn man auf $t=1$ bedingt.

| Graph | einziges positives $F_j$ | Masse |
|---|---|---|
| Matching mit $\lfloor m/2\rfloor$ Kanten | $F_1=\lfloor m/2\rfloor(m-2)$ | $U_1/F_1$ |
| vollständiger bipartiter Graph mit Teilen $b=\lfloor m/2\rfloor$ und $m-b$ | $F_2=b(m-b)(m-2)/2$ | $U_2/F_2$ |
| vollständiger Graph | $F_3=\binom m3$ | $U_3/F_3$ |

Alle übrigen Punkte erhalten den leeren Graphen. Die Massen passen, weil $U_j=O(q)$ und alle Nenner mindestens von Ordnung $q^2$ sind. Jede Kante liegt in $m-2=q-1$ Tripeln leerer Achsen und genau einem bedienten Tripel. Damit stimmt auch $D_A$. Da Graphen auf drei Ecken durch die Kantenzahl bis auf Umbenennung bestimmt sind, stimmt der ganze in §1 verlangte Dreier-Rand. Insbesondere braucht der Zeuge keine einzige Markierung an einem Kugelloch.

## 5. Teilkern und Rundung

Auf O färbe mit bedingter Wahrscheinlichkeit $2/[3(1-x-y-z)]$ alle Punkte rot, sonst keinen. Alle anderen Typen bleiben farblos. Das ist für große $q$ möglich und verträgt sich gleichzeitig mit allen Ankerwahlen. Die roten Punkte in O haben Abstand mindestens drei. Damit ist $h=B/3$. Wähle $M=B/4$. Die erste Schranke in (1) gilt schon ohne den Term mit $d$. Für die letzte liefern allein die Zweierflächen aus D
$$
\binom q2 B y (1-O(1/q))\sim B/2.
$$
Somit sind die Matchingbudgets erfüllt. Die Variable $M$ ist ein skalares Konto. Das LP speichert keine Identitäten der Matchingpartner über verschiedene Schnitte hinweg.

Für ganzzahlige kurze Projektionstabellen runde $d$ zum nächsten Vielfachen von $q^4$ auf und skaliere $x,y,z$ gemeinsam mit $d_{\rm rund}/d=1+O(q^4/Q)$. Das erhält beide exakten Verhältnisse in §§3–4. Die Änderung der Momente ist kleiner als jede feste inverse Potenz von $q$, die Positivität bleibt erhalten. Die bedingte Rotwahrscheinlichkeit wird mit den neuen Gewichten berechnet. Alle Tupelzahlen $N/q^j$ für $j\le4$ sind nun ganz. Die Häufigkeiten ganzer Schnittkonfigurationen bleiben rationale Gewichte.

**Methodengrenze.** Jede aus $L_4$ gültig gefolgerte Untergrenze hat damit höchstens die Ordnung $Q$. Die Mischung benutzt im Gegensatz zum [gebrochenen Punkt aus Nr. 226](R3_TQ_KOPPLUNG_686_OPUS.md) ganze Viererschnitte, die volle Blindbilanz der Tripel und ein viertes Achsenmoment. Eine gemeinsame Belegung des gesamten Raumes oder eine Relaxation mit fünf freien Spalten ist hiermit nicht entschieden.

## 6. Kontrollen

[`check.py`](../../scripts/fernziel/methodengrenze_tq/check.py) löst eine **Einschränkung** von $L_4$ auf geradeneinfache Schnittspalten und eine Auswahl von Graphen. Die Werte sind numerische obere Vergleichswerte für das LP. Weder ein Minimum des unbeschränkten Programms noch ein Wert für CAN folgt daraus. Die Spaltenzahlen zählen auch Wiederholungen.

| $q$ | Viererschnitte | Punktspalten | $d/Q$ | $d$ |
|---:|---:|---:|---:|---:|
| 4 | 19 | 40 | 4,17083947 | 66,733432 |
| 5 | 19 | 56 | 4,94207940 | 617,759925 |
| 6 | 26 | 76 | 11,00000000 | 14256,000000 |
| 7 | 19 | 98 | 5,06450674 | 85119,164797 |

Die Spalten umfassen P und H sowie O und Varianten von D, bei $q=6$ mangels O stattdessen 24 gierig erzeugte Teilmengen von H. Der Sprung bei 6 ist daher kein belastbarer Trend. Für (1) wird im kleinen LP jeweils eine zufällige Zeile je Viererschnitt rot und $M=h/2$. Die ersten fünf Gleichungen vergleichen die Anzahl belegter Achsen auf vier Stellen, die nächsten vier die Blindzahlen je Tripel. Die Einschränkung der Spaltenauswahl kann das Minimum nur erhöhen.

[`witness.py`](../../scripts/fernziel/methodengrenze_tq/witness.py) prüft unabhängig vom Solver die Brüche für ungerades $q$. Hier besteht D aus $(i,j,i+j,i+2j)$ und der Verschiebung der letzten beiden Spalten um $(1,3)$ modulo $q$. Eine Übereinstimmung in drei Spalten würde eine Verschiebung auf einer der Geraden mit Richtungen $(1,0),(0,1),(1,1),(1,2)$ erfordern. Daher ist keine Löschung nötig. Im Würfel sind $A=6q(q-3)$, $I_3=q^3-6q^2+10q$ und $I_1=I_2=0$, denn alle Ebenen sind Zweier und es gibt keine Dreifachtreffer. Der erste Prüfer vergleicht diese und die P-Formeln direkt mit Punktzählungen für 5, 7, 9 und 11.

| $q$ | 11 | 17 | 31 | 101 | 1001 | 10001 |
|---|---:|---:|---:|---:|---:|---:|
| $d/Q$ | 8,4202 | 7,4452 | 6,8964 | 5,5222 | 4,5095 | 4,1594 |
| $q^{3/2}p_0$ | 2,1249 | 2,0681 | 2,3641 | 2,3074 | 2,4862 | 2,4977 |

Theorieauftrag `TQ-METHODENGRENZE`, 20.12.2026. Keine Suche nach einem Array für eine Tabellenzelle. Python 3.12.14, SciPy 1.17.0 mit HiGHS, Seed 226 für die Spaltenauswahl, AMD EPYC 9V74, ein Python-Prozess. Erstlauf 1,657 s, Wiederholungen 1,739 und 1,701 s, zusammen 5,097 s. Alle drei Ausgaben bytegleich. [Ausgabe](../../scripts/fernziel/methodengrenze_tq/output.txt) und [Prüfsummen](../../scripts/fernziel/methodengrenze_tq/SHA256SUMS).

```bash
cd scripts/fernziel/methodengrenze_tq
sha256sum -c SHA256SUMS
(python3 check.py && python3 witness.py) | diff -u output.txt -
```
