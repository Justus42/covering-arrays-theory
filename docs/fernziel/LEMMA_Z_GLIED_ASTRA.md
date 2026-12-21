# Lemma Z – Überlappungen schwerer Dreierschnitte

21.12.2026 · Codex (Astra) · Lesestand `4ed3a19`, PR-Basis `34cb4ab` · Theorieauftrag `LEMMA-Z-GLIED`

## Teil 1. Ergebnis und Urteil

**Lemma Z bleibt offen.** Für geradeneinfache Arrays erhalte ich eine Untergrenze mit einem positiven zweiten Term. Für $q\ge1000$, $B=q^q$, $Q=B/q^2$ und ein geradeneinfaches $CA(B+d;q,q+2,q)$ gilt

$$
\boxed{\displaystyle d/Q\ \ge\ 4+10^{-5}/\sqrt q-100/q.}
$$

Damit ist $d/Q\ge4+\Omega(q^{-1/2})$ in dieser Klasse. Die Konstanten sind grob. Der angegebene Ausdruck übersteigt 4 erst für $q>10^{14}$. Ein fester Abstand von 4 folgt daraus ebensowenig wie ein Gegenmodell. Insbesondere bleibt $4+o(1)$ möglich. Die Hypothese bedeutet Mindestabstand mindestens zwei. Bei beliebigen Arrays bleibt das zweite Grenzprofil aus [Nr. 315, §5](R3_TQ_ECKE_ASTRA.md) mit langen Geraden offen.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Projektionsungleichung (2) für **jede** Auswahl von Dreierschnitten | C, Handbeweis | alle Arrays ohne Zeilenduplikate mit dem Zusatz unten |
| Zweiter Term, §§2–4 | C, Handbeweis unter Verwendung von Nr. 315 (B) | geradeneinfach |
| In der Nähe von 4 häufen sich die Überlappungen auf einem verschwindenden Anteil der Stellen fast jedes guten Würfels. Auch die normierte Varianz der Fünferschnitte divergiert. | C, Folgerungen in §5 | geradeneinfach, $d/Q\to4$ |
| Gemeinsame Kontrollen von Kernen, Schatten, Lücken und Momenten | Rechnung, §6 | konkrete Arrays und Grundauswahlen |

**Ansatz.** Schwere Flächen liefern die vielen Ecken aus [Fable, Satz 3](LEMMA_Z_STREIFEN_FABLE.md). Ich halte die beiden freien Richtungen der Fläche fest. Für jede dritte Richtung markiere ich ganze Würfel im Raum der Restwörter. Ein Restwort kann viele solcher Marken tragen. Der spektrale Defekt aus [Fables Paaridentität (II)](claude/R3_TQ_IDEEN_KORRELATION_FABLE.md) erzwingt dafür eine Untergrenze. Eine Zeile über dem Restwort liefert gleichzeitig zwei Geraden, an denen sich diese Überlappungen zählen lassen. Das ergibt die Gegenschranke.

Der Beweis benötigt weder eine Wahl größter Kerne noch eine Annahme über (St) aus der [Übergabe](../UEBERGABE_R3R4_2026-12-20.md) oder die Matchings aus [Nr. 285](R3_TQ_KONFLIKTPAARE_PHANTOM_DOT.md). Die drei Werkzeuge der Nachträge 159, 166 und 169 werden in §6 am selben Zeilenbestand getestet. Die neue Ungleichung benutzt zusätzliche globale Information. Sie bewertet daher auch nicht die Stärke einer bloßen Konjunktion dieser drei Werkzeuge. Die lokalen Zeugen des [Kugelblocks](LEMMA_Z_KUGELBLOCK_CHATGPT.md) lassen die benötigten Restworttabellen offen.

### 1. Ein Test für beliebig ausgewählte Würfel (C)

Sei $n=q+2$, $N=B+d$, $J=\binom n2$, $S$ die Zeilenmenge. Summen und Normquadrate auf Wörtern verwenden **Zählmaß**. Für ein Richtungspaar $I=\{i,j\}$ und ein Restwort $x$ auf den anderen $q$ Stellen seien $m_I(x)$ die Belegung der zugehörigen Fläche und $a_I(x)=m_I(x)-1$. Es gilt $a_I\ge0$, $\sum_x a_I=d$. Schreibe

$$
X=\sum_{I,x} m_I(x)a_I(x),\qquad
G=X-(q-1)N-\binom{q+1}2 Nd/B .
$$

Für jede Spalte $i$ sei $E_i$ die orthogonale Mittelung in dieser Koordinate, $E_A=\prod_{i\in A}E_i$. Zerlege $f=1_S-N/q^n$ nach den kommutierenden Projektionen $E_i$. Auf dem Summanden mit Index $T$ ist $E_i$ die Identität für $i\in T$, sonst null. Sei $p_r$ die Summe der Normquadrate für $|T|=r$. Setze

$$
L_j=q^2\sum_{|A|=j}\|E_A f\|^2=q^2\sum_r\binom rj p_r .
$$

Dann ist $L_0=q^2N-N^2/B$, $L_1=qnN-nN^2/B$ wegen der Geradeneinfachheit und $L_2=X-JNd/B$ durch Summieren der Flächenquadrate. Daher

$$
G=L_2-L_1+L_0=q^2\sum_r (r-1)(r-2)p_r/2\ge0 .
$$

Auf dem jeweiligen Restwortraum projiziere $g_I=a_I-d/B$ mit $P_I=\prod_{k\notin I}(1-E_k)$ auf die Funktionen mit Mittel null in jeder einzelnen Richtung. Es gilt

$$
Z=\sum_I\|(1-P_I)g_I\|^2
=q^2\sum_{r\ge3}\binom r2 p_r\le3G. \tag{1}
$$

Denn $g_I=q^2 E_I f$ nach Fortsetzung auf den ganzen Raum, die das Normquadrat um den Faktor $q^2$ vergrößert. Der Rest behält genau die $T\supset I$ mit mindestens einer weiteren gemittelten Richtung. Für $r\ge3$ ist $r/(r-2)\le3$.

Ein Würfel $C$ hat drei freie Richtungen, $k_C=|S\cap C|-q$. Markiere beliebige Paare $(I,C)$, bei denen $I$ in diesen Richtungen liegt. Jede Marke ist eine ganze Gerade von $q$ Restwörtern. Sei $D_I(x)$ die Zahl der zu $I$ gehörigen Marken durch $x$, $U=\sum_{I,x}D_I(x)^2$. Dann

$$
\boxed{\left(\sum_{(I,C)\ \mathrm{markiert}}(k_C-qd/B)\right)^2\le ZU\le3GU.} \tag{2}
$$

Tatsächlich ist $P_I D_I=0$, da jede Summandengerade in einer Koordinate konstant ist. Die Summe in der Klammer ist $\sum_I\langle g_I,D_I\rangle$. Jetzt gilt Cauchy–Schwarz mit (1). Entscheidend ist, dass man auch **nach** Betrachtung der Überlappungen ganze Marken weglassen darf.

**Zusatz für Mengen mit mehrfach besetzten Geraden (C).** Sei $D_1$ die Zahl geordneter Zeilenpaare im Abstand eins. In $L_1$ kommt $qD_1$ hinzu, weil in jeder Geraden das Quadrat der Belegung gezählt wird. $L_0,L_2$ bleiben unverändert. Damit gelten (1) und (2) mit $G-qD_1$ anstelle von $G$. In $X$ zählt ein solches Paar $q+1$ Mal, nach der Subtraktion noch einmal. Das ist genau die Paarzählung aus (II). Für die folgenden Abschnitte setze ich wieder Geradeneinfachheit voraus. Insbesondere geht in (4) ein, dass zwei sich schneidende Flächen höchstens eine gemeinsame Zeile haben.

### 2. Wie viel Überschuss außerhalb der drei größten Flächen bleibt (C)

Im Folgenden genügen $q\ge1000$, $d\le5Q$. Schreibe

$$
\delta=d/Q-4+100/q,\qquad R=Jd\le3B.
$$

Aus Nr. 315, (6) folgt $d/Q\ge4q^2(q-1)/(q^3+19q^2+50q)\ge4-81/q$ für $q\ge1000$ durch Aufrunden des Nenners. Also $\delta\ge19/q$.

Wir benutzen [Nr. 315, (1)–(5)](R3_TQ_ECKE_ASTRA.md). Für $w\notin S$ sei $t_w$ die Zahl besetzter Achsen durch $w$. Setze $V=\sum_w(t_w-1)_+$. Wegen Geradeneinfachheit ist $X=\sum_w\binom{t_w}2$. Im Würfel zählt $W_C$ jede Kreuzung zweier besetzter Geraden an einem Außenpunkt mit Gewicht $2/t_w$, sofern die beiden Querflächen durch die Geraden jeweils einfach belegt sind. Aus Nr. 315 folgen

$$
V\ge(q-1)B-(q+1)d,\qquad
\sum_C W_C\ge qV-8(q-1)R,\qquad W_C\le1.5q k_C .
$$

Jede Fläche liegt in $q$ Würfeln. Also $\sum_C k_C=qR/3$. Insbesondere

$$
\sum_C(1.5q k_C-W_C)\le\delta q^2 B. \tag{3}
$$

Nach Division durch $q^2B$ ist die rechte Abschätzung durch $(d/Q-4)/4+30/q\le\delta$ gegeben. Hier genügt $R/B\le 2+(d/Q-4)/2+8/q$.

Nenne $C$ **gut**, falls $k=k_C>0$ und $W_C\ge1.499qk$. Die übrigen Würfel haben zusammen höchstens $1000\delta qB$ Überschuss. In jeder der drei Parallelklassen wähle eine Fläche größten Überschusses $b_i$ und schreibe $r_i=k-b_i$, $r=\sum r_i$. Für gute Würfel gilt

$$
0.48q\le k\le 8q/15,\qquad r\le k/8,\qquad b_i>0.4q. \tag{4}
$$

**Details zu (4).** Für jede Mehrpunktfläche $F$ benutze $u_F=g_F+e_F/4$ aus Nr. 315, wobei $g_F,e_F$ die Zeilen mit zwei bzw. genau einer einfach belegten Querfläche zählen. Dort gilt $\sum u_F\le1.5(q-1)$ und $W_C\le\sum (m_F-1)u_F+1.5k$. Damit sind $\sum u_F\ge1.499q-1.5$ und $\sum(k-m_F+1)u_F\le0.001qk$. Die Flächen mit $m_F-1\le23k/24$ haben also Gesamtgewicht $u$ von höchstens $0.024q$.

Es gibt höchstens eine Fläche über dieser Schwelle pro Klasse. Gäbe es höchstens zwei insgesamt, hätten diese zusammen höchstens $q$ Zeilen vom Typ $g$ gezählt. Denn beide verbrauchen für jede solche Zeile eine andere Singletonfläche der dritten Klasse. Beim Typ $e$ hat die jeweils andere Mehrpunktfläche an derselben Zeile ebenfalls Typ $e$. Liegt sie unter oder auf der Schwelle, bezahlt ihr $u$ den Beitrag. Zwei Flächen über der Schwelle schneiden sich in höchstens einer Zeile von $S$. Somit wäre $\sum u_F\le q+2\cdot0.024q+1/2$, ein Widerspruch. Also $r\le k/8$.

Schreibe $A_C=\sum_{F\subset C}m_F(m_F-1)$ über alle drei Klassen. Es gilt $W_C\le A_C\le3k(k+1)$, also $k\ge0.48q$. Die drei größten Flächen haben zusammen mindestens $3k-r$ verschiedene Zeilen, da jedes Paar höchstens eine Zeile gemeinsam hat. Daher $2k-q\le r$, woraus die übrigen Schranken folgen.

Für gute Würfel ergibt die Quadratsumme je Klasse

$$
A_C\le 3k+\sum_i(b_i^2+r_i^2)
\le3k+3k^2-\tfrac74kr
\le1.5qk+3k-kr/4 .
$$

Für die übrigen gilt $A_C\le3qk$ wegen $m_F\le q$. Mit $\sum A_C=qX$, (3) und $W_C\le A_C$ erhält man

$$
\sum_{C\ \mathrm{gut}} r\le16000\delta qB,\qquad
X\le(1+1600\delta)qB,\qquad
G,\ X-V\le1602\delta qB. \tag{5}
$$

Zur Kontrolle der Konstanten ist $\sum_{\rm gut}kr/4$ höchstens die linke Seite von (3) plus $3\sum k$. Für $qX$ genügt $1.5q\sum k+3\sum k+1.5q\sum_{\rm schlecht}k$.

### 3. Zwei Geraden begrenzen die Überlappungen (C)

Markiere nun alle drei Paare jedes guten Würfels. Eine Stelle einer Marke ist eines ihrer $q$ Restwörter. Sei $M$ die Zahl der Marken. Eine Fläche heißt hier schwer bei $m_F-1>0.4q$. Für jede besetzte Gerade $\ell$ sei $h_\ell$ die Zahl schwerer Flächen durch sie. Für jede besetzte Gerade gilt

$$
\sum_{F\supset\ell}(m_F-1)=\sum_{w\in\ell\setminus S}(t_w-1).
$$

Jede weitere Zeile in der Fläche belegt genau eine Quergerade an einem Außenpunkt von $\ell$. Bei $h_\ell\ge3$ überschreitet die linke Seite $q-1$ um mindestens $qh_\ell/15$. Daher

$$
\frac q{15}\sum_{\ell:\ h_\ell\ge3} h_\ell
\le\sum_w t_w(t_w-2)_+
\le3(X-V).
\tag{6}
$$

Die Summen mit $t_w$ laufen nur über Außenpunkte. Die letzte Abschätzung folgt punktweise aus $t(t-2)\le3(t-1)(t-2)/2$ für $t\ge3$.

**Zählung der Ausnahmen.** Wähle je $I,x$ eine Zeile in der $I$-Fläche, für alle Marken an dieser Stelle dieselbe. Ist die dritte Richtung $l$, so kann die gewählte Zeile auf einer der beiden größten Querflächen $il,jl$ sitzen. In diesem Fall trifft jene Fläche die $i$- oder die $j$-Gerade durch die Zeile. Beide Querflächen sind nach (4) schwer. Buche die Stelle auf eine dieser Geraden, mit beliebiger fester Wahl bei Gleichstand.

* Liegt die gewählte Zeile auf keiner der beiden Querflächen, zählt die Stelle als Ausnahme. In der größten $ij$-Fläche gibt es dafür höchstens eine Stelle. Jede weitere solche Stelle benötigt eine eigene Zeile außerhalb aller drei größten Flächen. Das gibt höchstens $1+(q-2k)_++r$ Stellen pro Marke. Wegen $W_C\le3k(k+1)$ gilt $1.5k(q-2k)_+\le1.5qk-W_C+3k$. Also ist $\sum_{\rm gut}(q-2k)_+\le 3\delta qB$ nach (3) und (4).
* Eine Buchung auf $h_\ell\ge3$ zählt ebenfalls als Ausnahme. Pro Inzidenz von $\ell$ mit einer schweren Fläche $il$ gibt es höchstens $q$ Möglichkeiten für $j$. Damit sind Würfel, Marke und Stelle schon bestimmt. Nach (5)–(6) fallen höchstens $45\cdot1602\delta qB$ solche Stellen an.

Da $M\le3\sum k/(0.48q)\le7B$, ergeben sich mit (5) insgesamt höchstens $200000\delta qB$ Ausnahmen. An jedem $I,x$ verbleiben **höchstens vier** reguläre Buchungen. Denn jede der beiden Geraden der gewählten Zeile trägt höchstens zwei davon, und verschiedene dritte Richtungen liefern verschiedene Flächen. Folglich

$$
U\le4qM+200000\delta q^2B\le210000\delta q^2B . \tag{7}
$$

Hier wird $D_I(x)$ über alle dortigen Marken summiert. Eine Ausnahme kostet höchstens $q$, die regulären Buchungen kosten zusammen höchstens $4D_I(x)$ pro Restwort.

### 4. Untergrenze für den zweiten Term (C)

Es genügt $\delta\le10^{-4}$ zu betrachten. Aus (3) bzw. $1.5q\sum k\ge qV-8(q-1)R$ folgt $\sum k\ge0.6qB$. Die schlechten Würfel kosten höchstens $0.1qB$, also $M\ge B$ nach (4). Jede Marke liefert $k_C-qd/B\ge q/3$. Somit geben (2), (5) und (7)

$$
q^2B^2/9\le3\cdot1602\cdot210000\,\delta^2 q^3 B^2,
\qquad \delta\ge 10^{-5}/\sqrt q .
$$

Die letzte Ungleichung gilt auch für $\delta>10^{-4}$. Das beweist die angekündigte Untergrenze. Für $d>5Q$ ist sie unmittelbar erfüllt.

### 5. Was sich an der Grenze häufen müsste (C)

Sei $d/Q\to4$. Dann gilt $M=\Theta(B)$ und $G=o(qB)$. Für eine Marke $e=(I,C)$ setze $H_e=q^{-1}\sum_{x\in e} D_I(x)$, mit $D$ aus der vollen Markierung. Für jedes feste $K$ bilden die Marken mit $H_e\le K$ eine Teilmenge der Größe $m$. Ihr eigenes $U$ ist höchstens $Kqm$, da durch Weglassen keine Belegung wächst. Aus (2) folgt $m\le27KG/q=o(B)$. Also wächst $H_e$ in Wahrscheinlichkeit gegen unendlich bei gleichverteilter Wahl einer Marke. Eine andere Marke durch dieselbe Stelle benutzt eine vierte Richtung und bestimmt mit $e$ einen Viererschnitt. Gezählt wird mit Vielfachheit.

Gleichzeitig sind wegen §3 im Mittel nur $o(q)$ Stellen je Marke Ausnahmen. Da an jeder Stelle höchstens vier reguläre Marken vorkommen, gibt es für festes $K>4$ insgesamt höchstens $K/(K-4)$ mal so viele Markenstellen mit $D_I(x)\ge K$ wie Ausnahmen. Somit hat eine typische Marke nur $o(q)$ Stellen mit $D_I(x)\ge5$, aber deren Anzahl geht in Wahrscheinlichkeit gegen unendlich, weil jede höchstens $1$ zu $H_e$ beiträgt. Eine feste obere Schranke für die Zahl solcher Stellen bei einem positiven Anteil der Marken würde schon einen festen Abstand von 4 liefern. Quantitativ haben für $\delta\le10^{-4}$ und $0<\eta<1$ alle bis auf höchstens $\eta M$ Marken
$H_e>\eta/(27\cdot1602\delta)$, wie die Abschätzung für $m$ mit (5) und $M\ge B$ zeigt.

**Fünf freie Spalten.** Mit den $L_j$ aus §1 gilt

$$
3 L_3^2\le G(4L_4+3L_3),\qquad
4 L_4^2\le L_3(5L_5+4L_4).
$$

Das ist zweimal Cauchy–Schwarz mit Gewichten $q^2p_r(r-1)(r-2)/2$ bzw. $q^2p_r\binom r3$ und Faktoren $r$ bzw. $r-3$. Für einen gleichverteilten $j$-Schnitt (Orientierung und festes Restwort) sei $Y_j$ seine Zeilenzahl. Direkt aus der Projektion folgt

$$
L_j=q^{2-j}\binom nj q^{n-j}\operatorname{Var}Y_j .
$$

Die guten Würfel geben $L_3=\Omega(qB)$, da jeder von ihnen mindestens $(q/3)^2/q$ beiträgt. Also $L_4/L_3\to\infty$ und $L_5/L_4\to\infty$. Damit

$$
\operatorname{Var}Y_4=\omega(q),\qquad
\operatorname{Var}Y_5=\omega(q^2).
$$

Der zweite Schluss koppelt mehr als die vier freien Spalten von [Nr. 314](R3_TQ_METHODENGRENZE_ASTRA.md). Allein eine große Varianz lässt seltene dichte Schnitte zu. Die Aussage über $H_e$ gilt zusätzlich nach Auswahl der guten Würfel.

### 6. Gemeinsames LP und Kontrollen (Rechnung)

**Befund.** In allen 47 gerechneten Fällen bleibt das LP-Optimum für die Lücken nach Hinzunahme der Kern- und Schattenbedingungen auf sechs Nachkommastellen gleich. Bei $q=5$ liegt der Preis schon vorher über $4Q$. Das liegt an der festgehaltenen Grundauswahl. Es ergibt sich keine Untergrenze für beliebige Grundauswahlen und kein asymptotisches Gegenmodell.

**Modell (C, Gültigkeit als Relaxation).** Für ein Ankerpaar $u,v$ behalte über jedem alten Wort die erste Zeile der Eingabedatei. Nenne diese Menge $R_0$. Minimiere $d=\sum z_s$ über $0\le z_s\le1$ für alle weiteren Zeilen $s$ im Abstand mindestens zwei von $R_0$. Für beide Anker und jeden Wert $a$ gilt $c_a=|(R_0)_a|+\sum_{s\text{ im Streifen}}z_s-P\ge0$, $P=q^{q-1}$. Das sind die gemeinsamen Bedingungen aller drei Läufe.

* **Lücken** ($\texttt{cover}$). Für jedes auf einer alten Fläche fehlende Ankerpaar verlange $\sum_{s\text{ füllt Lücke}}z_s\ge1$. Die [Sternregel von Dot](LEMMA_Z_LUECKENSTERNE_DOT.md) steckt in der Ortswahl. Über einer blockierten Geraden haben die betreffenden Aufgaben paarweise disjunkte Spaltenträger, ihre Summenungleichung gilt auch gebrochen. Für zwei Familien lässt sich analog die doppelt genutzte Masse als gebrochenes Matching verbuchen. Hier darf jede zulässige Position beitragen, auch wenn sie in der Eingabe unbesetzt ist.
* **Kerne** ($\texttt{cuts}$). Wähle je Streifen von $R_0$ in lexikographischer Reihenfolge der alten Wörter gierig einen Kern $K$ von Mindestabstand drei auf den übrigen Spalten. Er bleibt in jeder Fortsetzung erhalten. Mit $h=P-|K|$ verlange [Dot (3)](LEMMA_Z_STREIFEN_REPARATUR_DOT.md) sowie [Fable A und 2](LEMMA_Z_STREIFEN_FABLE.md)
  $$
  qd\ge q(q-1)(Q-h)+E,\qquad qd\ge G_K+S_2,\qquad
  d\ge(q-1)(Q-c_a-h/2)-c_a/q .
  $$
  Für die Vereinigung $U_K$ der kernfreien alten Geraden sind $G_K=B-|K|-|U_K|$ und $E=(q^2-q+1)h-|U_K|$. Bei genau einer fehlenden Geraden ist ein Label durch die anderen Kernnachbarn ausgespart. $S_2$ summiert pro fehlender Geraden und ausgespartem Label die Wiederholungen über das erste Auftreten hinaus. Das erste rechte Glied ist $G_K$. Es bleibt als Kontrolle enthalten.
* **Gemeinsam** ($\texttt{joint}$). Beide Familien gelten gleichzeitig. Weitere Kerne, die volle gemischte Deckung sowie gegenseitige Abstandsbedingungen der Zusatzzeilen fehlen. Die Aussage über Ecken von Paaren außerhalb des Kerns wird am vollen Array geprüft. Das LP verwendet ihre lineare Konsequenz Satz 2.

Translationen der alten Wörter modulo $q$ mit $R_0(x+t)=R_0(x)$ für die gewählten Labelpaare, permutieren die Aufgaben. Mitteln der Variablen über diese Gruppe lässt $d,c_a$ und damit alle eingesetzten Kernbedingungen unverändert. [joint_lp.py](../../scripts/fernziel/lemma_z_glied/joint_lp.py) identifiziert deshalb Variablen derselben Bahn. Der unkomprimierte Vergleich lieferte für die ersten 46 Fälle dieselben sechs Nachkommastellen. Bei $(5,6)$ des 4250ers wurde nur die komprimierte Rechnung abgeschlossen.

| Eingabe | Ankerpaare (nullbasiert) | Kerne allein | Lücken allein und gemeinsam | gemeinsam geteilt durch $Q$ |
|---|---|---:|---:|---:|
| 33 | alle 10 | 1,3–2 | 6 | 2 |
| 35 | alle 10 | 2–4 | 5–7,5 | 1,667–2,5 |
| 45 plus und minus | je 10 | 7 | 9–11 | 3–3,667 |
| 4250 | $(0,1)$ bis $(0,4)$ | 10–15 | 1125 | 9 |
| 4250 | $(0,5)$ | 375 | 1062,5 | 8,5 |
| 4250 | $(0,6)$ | 500 | 1104,166667 | 8,833333 |
| 4250 | $(5,6)$ | 500 | 750 | 6 |

**Einordnung (C).** Schon bei $d\ge qQ$ gelten alle drei Kernbedingungen automatisch, da $G_K+S_2\le B$ und $c_a,h\ge0$. Genau das erklärt den fehlenden Zusatzgewinn bei $q=5$. Für festes $C$ und wachsendes $q$ liegt das gesuchte Fenster unter dieser Schwelle. Die LP-Werte sind numerisch (HiGHS, Prüfung der primalen Residuen mit Toleranz $10^{-6}$, keine rationalen Dualzertifikate).

**Packung (Rechnung mit ganzzahlig geprüften Untergrenzen).** [check.py](../../scripts/fernziel/lemma_z_glied/check.py) wählt je Label Aufgaben mit disjunkten Mengen zulässiger Reparaturorte. Das ist eine 0/1-Packung mit Kapazität eins je Ort. Bis 40 verschiedene Mengen wird durch Verzweigung auf Ein- oder Ausschluss gelöst. Darüber läuft ein MILP. Bei $q=5$ außerhalb $(0,1)$ bis $(0,5)$ gilt ein Knotenlimit von eins, bei fehlendem Lösungspunkt wird gierig gepackt. Ausgewählte Mengen werden auf Disjunktheit geprüft. Auch eine einzelne Richtungsfamilie oder ein blockierter Stern pro Label darf den Wert liefern. Die Ergebnisse sind Untergrenzen. Ein Wert $d$ ist exakt, weil die Eingabe selbst eine Fortsetzung mit $d$ Zeilen gibt.

* Beim 4250er verbessert sich gegenüber dem Maximum der Lückenzahlen **einer** Richtungspaarung über alle Labels der Wert bei 19 von 21 Ankerpaaren. Zwölf Packungen erreichen $d=1125$. Für $(0,3)$ steigt der Wert von 750 auf 1125. Bei $(0,5)$ bleibt zwischen der Packung 1050 und dem gebrochenen Deckungspreis 1062,5 ein Abstand.
* Bei $q=3$ verbessern sich 0/10, 1/10, 2/10, 2/10 Ankerpaare in der Reihenfolge 33, 35, 45 plus, 45 minus. Die Zahl blockierter Sterne zählt nur Sterne ab zwei Aufgaben und darf wegen Überlappungen nicht als Preis addiert werden.

**Weitere Kontrollen (Rechnung).** Auf allen fünf Arrays wurden Geradeneinfachheit und Deckung geprüft. Je geordnetem Ankerpaar und Streifen prüft der [Prüfer von Fable](../../scripts/fernziel/lemma_z_streifen_fable/streifen_pruefer.py) am gesamten Array einen gierigen Kern in Dateireihenfolge, einschließlich der Zählung zu Satz 3. Insgesamt sind es 450 Kerne. Für (1)–(2) verwendet der Test alle Schwellen $k_C\ge s$ ab $s=1$ und prüft auch die Momentenungleichungen bis $L_5$. Die Ausgabe nennt $M,U$ bei $s=\lceil q/2\rceil$. Diese kleinen Fälle überprüfen die Identitäten und testen keine asymptotische Sättigung von (3).

[general.py](../../scripts/fernziel/lemma_z_glied/general.py) prüft den Zusatz aus §1 separat mit Inklusion–Exklusion. Im 328er bzw. 380er sind $D_1=216$ bzw. 52. Markiert wird bei $k_C\ge2$, dann bleiben nur Marken mit $H_e\le3$. Die Zahlen der behaltenen Marken sind 960 und 1276, die zugehörigen $U$ sind 7296 und 9570.

**Reproduktion.** Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Xeon Platinum 8573C, je ein Python-Prozess, feste Dateireihenfolge, keine Stichprobe. Kein Suchlauf nach einem Tabellenarray. Die Prüfsummen enthalten auch die Eingaben und Fables importierten Prüfer. Die Ausgaben wurden bytegleich reproduziert. Das gemeinsame LP brauchte 23,325 s und 20,030 s, die Kontrolle mit mehrfachen Geraden 1,046 s und 1,005 s. Für `check.py` ist nach dem Neustart der Umgebung die Wiederholung mit 388,555 s gemessen. Die Laufzeit der ursprünglichen Ausgabe ist nicht erhalten.

```bash
cd scripts/fernziel/lemma_z_glied
set -eo pipefail
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
python3 joint_lp.py | diff -u lp_orbits.txt -
python3 general.py | diff -u general.txt -
```

## Teil 2. Zwei weiterführende Punkte

1. **Offen, Konzentration.** Eine positive Dichte guter Marken mit beschränktem $H_e$ würde die Grenze 4 ausschließen. Nach §3 sind zwei Ursachen zu unterscheiden. Die gewählte Zeile kann außerhalb der beiden größten Querflächen liegen, oder die Buchung trifft eine Gerade mit mindestens drei schweren Flächen. Entscheidend ist die Zahl weiterer guter Würfel gerade an diesen Ausnahmen.
2. **Offen, allgemeine Arrays.** Für das Geradenprofil von Nr. 315 wäre zu klären, wie viele der in (2) erzwungenen Überlappungen schon eine einzige mehrfach besetzte Gerade tragen kann. Die Korrektur $qD_1$ in §1 ist exakt. Für (4) und (6) fehlt noch eine entsprechende gemeinsame Zählung.
