# R3-TQ-M3PLUS-KONSTANTE (Auftrag F) – Neun als obere Methodengrenze

**Arbeitsstand: Beweis zur unabhängigen Gegenlese, ein Durchgang, keine Repo-Statusänderung.**

**Ergebnis (Beweis):** Die Vollclusterzahl des Gegenkontos C lässt sich von 20 auf asymptotisch minimal 10 reduzieren. Eine neue, gemischte Konstruktion mit neun Vollclustern und 60 kleineren Clustern liefert sogar

$$\boxed{d=(9+60/q)q^{q-2},\qquad \bar\rho\to7/3,\qquad \gamma\to7/9.}$$

Somit ist 9 eine bewiesene obere Grenze der asymptotischen M3+-Konstante, nicht bloß eine Hochrechnung der Quote. Dies gilt entlang ungerader Vielfacher von 3 für hinreichend großes $q$, insbesondere entlang großer Potenzen von 3. Es ist **keine** Konstruktion echter Covering Arrays. Auf der unteren Seite gelingt die Eingrenzung des verbleibenden Größenregimes; $\bar\rho\ge1{,}1$ ist nicht bewiesen. Die bereits abgenommene Untergrenze $3+10^{-7}$ bleibt bestehen.

## 0. Lesebasis und Rahmen

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, festgehaltener Commit [`f340a8e8fd732933de3c27ec689caf6b5151afd5`](https://github.com/Justus42/covering-arrays-theory/commit/f340a8e8fd732933de3c27ec689caf6b5151afd5).

| Datei unter `docs/fernziel/` | Gelesener Auftragsbereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_M3PLUS_KONSTANTE.md` | vollständig | `a42d65718cf0120e115a76b2f9417e37c9ddc78c` |
| `R3_TQ_ITERATION_CHATGPT.md` (C) | vollständig | `1fa9c6374c9f8c4d91458ff32d997108de9e0690` |
| `R3_TQ_CD_ABNAHME_CLAUDE.md` | vollständig | `408e294ef20f2509fece288100e585e96dd25418` |
| `R3_TQ_STABILITAET_CHATGPT.md` (B3) | S1, G1–G5 einschließlich G0 und Begründungen | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2) | §1, A1–A4 | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |

Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung des parallelen Auftrags E. Bei der Bestimmung der Abschnittsgrenzen lieferte der Dateiabruf auch Text außerhalb der verlangten Abschnitte der zwei letzten Dateien; es wurden keine weiteren Dateien geöffnet. Für die Profilprüfung verwende ich die Zeugenformeln aus C/B3 und die in C §1 herangezogenen lokalen Gradabschätzungen. Der neue Beweis benutzt genau die Kennzahlen-Kopplung von C, nicht gemeinsame konkrete Flächenpunktmengen.

Notation wie C: $n=q+2$, $B=q^q$, $J=\binom n2$, $q=3r$ mit ungeradem $r$, $k(S)=|S|-q$, $X_S=3qk-Z_S$, $W_S=X_S-3T_S$, $\rho(S)=(Z_S+(3q/n)T_S)/(qk)$ für $k>0$. Globale Richtungssets tragen ganzzahlige Häufigkeiten $v_D$. In diesem Bericht heißt $a$ gelegentlich die Zahl der Sonderachsen; Ankerwerte heißen $b$.

## 1. Teilfrage 1(a): exakte Schwelle der Vollcluster-Konstruktion C

**Status: Beweis.** Schreibe die pro Einheit Überschuss normierten Momentdaten aus C §4.1 als

$$\ell=\frac23-\frac1q,\quad h_N=\frac{4q}9-1-\frac1q,\quad h_1=2\ell,\quad h_2=2,$$
$$t_N=\frac{2q}9-1-\frac1q,\qquad t_1=\frac13-\frac1q,\qquad t_2=0,\qquad t_3=1.$$

Für $a=3$ Sonderachsen und $h=n-a=q-1$ gewöhnliche Achsen gilt $L_O=d\ell$, $L_A=d$. Die hohen Richtungssets in C tragen $d(t_N-3t_1)$ auf $O$, je $dt_1$ auf $O\cup\{z\}$ und $d$ auf $A$. Die Paarrestwerte pro Paar sind $2qd/9$, $(1-1/q)d$, $d$ für OO, OA, AA.

Der leere Rest folgt exakt aus

$$v_\varnothing=V-\sum_i A_i+\sum_{|D|\ge2}(|D|-1)v_D,$$
$$V-\sum_i A_i=-(q-1)B+(n-1)d-qd(h\ell+3).$$

Einsetzen liefert

$$\boxed{v_\varnothing=-(q-1)B+dF_3(q),\qquad F_3(q)=\frac{q^3-7q^2+13q+9}{9}+\frac2q.}\tag{F1}$$

Für $C$ Vollcluster, $d=CB/q^2$, ist die exakte Schwelle der leeren Restklasse daher

$$ C\ge c_3(q):=\frac{q^2(q-1)}{F_3(q)}=\frac{9q^3(q-1)}{q^4-7q^3+13q^2+9q+18}.$$

Die Entwicklung lautet

$$c_3(q)=9+\frac{54}{q}+\frac{261}{q^2}+O(q^{-3}).\tag{F2}$$

Also ist $C_{\min}=\lceil c_3(q)\rceil=10$ für alle hinreichend großen zulässigen $q$; die übrigen Positivitätsbedingungen sind dann erfüllt (siehe §3). Für $q=75,81$ ergibt die exakte Rechnung jeweils $C_{\min}=10$.

**Status: Beweis (sogar unabhängig von der Wahl des globalen Richtungsmengenkontos für dieselben Vollclusterprofile).** Es könnte grundsätzlich sein, dass C §4.2 ein nicht optimales $G$ verwendet. Aber für jedes Richtungsmengenkonto gilt

$$G=\sum_{|D|\ge3}\binom{|D|-1}{2}v_D\ge\frac3n U_3,\qquad U_3=\sum_{|D|\ge3}\binom{|D|}{3}v_D.$$

Für genau die Vollclusterprofile aus C sind $X$, $U_3$, $P_1$ fest. Daher ist der Koeffizient des Überschusses in $v_\varnothing$ höchstens

$$F_{\rm best}=n-1-q(h\ell+3)+\binom h2 h_N+3h h_1+3h_2-\frac3n\left[\binom h3 t_N+3\binom h2 t_1+t_3\right].$$

Direkte Algebra ergibt

$$F_{\rm best}=\frac{q^5-2q^4-34q^3+170q^2-171q+144}{9q(q+2)}=\frac{q^3}{9}-\frac{4q^2}{9}+O(q).$$

Damit $9F_{\rm best}-q^2(q-1)=-3q^2+O(q)<0$ für großes $q$. Nicht einmal ein anderes zulässiges Anschlusskonto kann neun **volle** Cluster derselben Art retten. Diese Minimalitätsaussage betrifft die feste C-Architektur, nicht alle denkbaren M3+-Konten.

## 2. Teilfrage 1(b): kleinere Cluster, konkrete Flächenkopplung

**Status: Beweis.** Um den ganzzahligen Sprung von 9 auf 10 zu vermeiden, erweitere C um Cluster, in denen eine zusätzliche gewöhnliche Koordinate fixiert ist. Die Profile selbst müssen nicht verändert werden.

### 2.1 Überschusshilfsmenge

Setze $A_0=\{z_1,z_2,z_3\}$ und $O_0=I\setminus A_0$ mit $|O_0|=q-1$ für die Achsenmenge $I$. Wähle $e\in O_0$ und $A_1=A_0\cup\{e\}$, $O_1=O_0\setminus\{e\}$. Für $q\ge69$ wähle 69 verschiedene Ankerwerte $b\in\mathbb Z/q\mathbb Z$ (etwa $0,\ldots,68$).

- Für die ersten neun Anker verwende die Vollcluster aus C:
  $$M_b=\{z_1=z_2=z_3=b,\ \sum_{i\in O_0}x_i=b\}.$$
- Für die anderen 60 Anker verwende die kleineren Cluster:
  $$M_b=\{z_1=z_2=z_3=b,\ x_e=0,\ \sum_{i\in O_1}x_i=b\}.$$

Die Cluster sind paarweise disjunkt; jeder volle hat $q^{q-2}$ Elemente, jeder kleine $q^{q-3}$. Setze $M=\bigcup_b M_b$, $d_3=9q^{q-2}$, $d_4=60q^{q-3}$ und $d=d_3+d_4$.

**Entscheidende Eindeutigkeit:** Jeder konkrete 3-Schnitt trifft höchstens einen Cluster. Ist eine der drei ursprünglichen Sonderachsen fixiert, erzwingt sie bereits den Anker. Sind alle drei frei, sind sämtliche ursprünglichen gewöhnlichen Koordinaten fixiert. Für beide Clusterarten gilt auf dem Cluster $\sum_{i\in O_0}x_i=b$ (bei einem kleinen Cluster wegen $x_e=0$). Die Summe bestimmt dann den Anker. Folglich trifft auch jede konkrete 2-Fläche höchstens einen Cluster. Das verhindert jede widersprüchliche Überlagerung zweier lokaler Profile, selbst wenn die Rolle der Achse $e$ zwischen den Clustern wechselt.

### 2.2 Flächentabelle und lokale Profile

**Status: Beweis.** Relativ zum eindeutig getroffenen Cluster seien $A=A_0$ bzw. $A_1$ und $O=I\setminus A$. Ein Cluster ist beschrieben durch fixierte Werte aller Sonderachsen und eine einzige Summengleichung in den gewöhnlichen Achsen. Sei $s$ die Summe der fixierten gewöhnlichen Werte. Die Funktion $f$ aus C §2.1 hat $r+1$ Werte 2, $r$ Werte 0 und $r-1$ Werte 1. Die konkrete Tabelle lautet:

| Freie Achsen einer 2-Fläche | Aktivitätsbedingung relativ zu diesem Cluster | $m_F$ | Projektionsgrößen in Achsenreihenfolge |
|---|---|---:|---|
| OO | alle fixierten Sonderwerte stimmen | $q+1$ | $(2r,2r)$ |
| AO | alle fixierten Sonderwerte stimmen | $2$ | $(1,2)$ falls $f(s)=2$, sonst $(2,2)$ |
| AA | alle fixierten Sonderwerte stimmen und $s=b$ | $2$ | $(2,2)$ |
| keine Clusterberührung | – | $1$ | $(1,1)$ |

In der AO-Zeile steht A zuerst. Bei kleinen Clustern muss die zusätzliche Sonderachse, falls fixiert, den Wert 0 besitzen. Für aktive Flächen ist jeweils $m_F=1+|M\cap F|$. Denn bei zwei freien gewöhnlichen Koordinaten hat die Summengleichung $q$ Lösungen, bei einer genau eine, bei keiner nach erfüllter Gleichung ebenfalls genau eine.

Für einen aktiven 3-Schnitt wähle den entsprechenden Baustein von C §2:

| Anzahl freier Sonderachsen | $k$ | Lokales Profil |
|---:|---:|---|
| 0 | $q^2$ | $P$ aus C §2 |
| 1 | $q$ | $P_1(s)$ aus C §2.1 |
| 2 | $1$ | C §2.2 mit Parameter $s$ und ausgezeichnetem gewöhnlichem Wert $t=b-s$ |
| 3 | $1$ | $P_3$ aus C §2.3 |

Inaktive Schnitte bekommen $S_0$. Je freie Sonderachse wird ihr normierter Ankerwert 0 auf den tatsächlichen Clusterwert umbenannt; dies ist bei $e$ bereits 0. Die Formeln für die aktiven Überschüsse folgen aus der Summengleichung (bei drei freien gewöhnlichen Koordinaten $q^2$ Lösungen, bei zwei $q$, bei einer bzw. keiner eine).

Die in C bewiesenen lokalen Eigenschaften gelten unverändert, weil die Bausteine nur die drei freien Achsen sehen. Zur vollständigen Zuordnungsprüfung:

- Bei OO ist die aktive Ebene in $P$ eine seiner gleichartigen Ebenen und in $P_1$ die ausgezeichnete Sonderfläche; beide haben $(q+1,2r,2r)$ und denselben bipartiten Graph-Isomorphietyp. Wird eine freie gewöhnliche Achse eines $P$-Schnitts fixiert, erhält man stets eine aktive OO-Fläche.
- Bei AO entsteht die Ebene in $P_1(s')$ durch Fixieren eines gewöhnlichen Werts $u$ mit $s=s'+u$; ihre Projektion auf A ist genau 1 bei $f(s)=2$, sonst 2. In einem Schnitt mit zwei Sonderachsen ist sie die aktive Sonderebene aus C §2.2, mit genau demselben Parameter $s$ und denselben Projektionen. Das gilt auch, wenn einer der Sonderwerte 0 statt $b$ ist, da nur Wertumbenennungen vorgenommen wurden.
- Bei AA ist die aktive gewöhnliche Ebene in C §2.2 durch $t=b-s'$ ausgezeichnet; Fixieren von $t$ erfüllt genau die Summengleichung. In $P_3$ sind die drei ausgezeichneten Sonderebenen vom Typ $(2,2,2)$. In beiden Fällen stimmen Größe und Projektionen.
- Nicht berührte Flächen sind in jedem einschließenden Baustein Singletonflächen, oder der ganze 3-Schnitt ist neutral. Wenn ein einschließender 3-Schnitt aktiv ist, kann er ausschließlich den Cluster treffen, der die Fläche trifft, sofern die Fläche selbst aktiv ist. Ist die Fläche inaktiv, gibt die lokale Tabelle unabhängig vom ggf. getroffenen Cluster stets $(1,1,1)$.

Somit haben alle $q$ Erweiterungen jeder konkreten 2-Fläche exakt dasselbe geordnete Kennzahlentripel. Die zusätzliche fixierte Achse führt zu keinem neuen lokalen 3-Schnitttyp.

### 2.3 F1/F2 in allen 4- und 5-Schnitten

**Status: Beweis.** Für jeden 3-Schnitt gilt $k(S)=|M\cap S|$ und für jede konkrete 2-Fläche $m_F-1=|M\cap F|$. In einem 4-Schnitt $W$ ist $K(W)=|M\cap W|$. Jede Zerlegung nach einer freien Achse in 3-Schnitte und jede Zerlegung nach zwei freien Achsen in 2-Flächen partitioniert $M\cap W$. Damit für alle Klassen $i,j$

$$\sum_u k(S_i(u))=\sum_{u,v}(m_{F_{ij}(u,v)}-1)=\sum_v k(S_j(v))=K(W).$$

In jeder Ebenenklasse eines aktiven 3-Schnitts summieren die nichtnegativen Flächenüberschüsse zu $k>0$. Daher existiert mindestens eine aktive Fläche in jeder solchen Klasse; jede aktive Fläche verbindet zwei aktive 3-Schnitte, und es gibt höchstens so viele verschiedene Flächen in dieser Klasse wie aktive Knoten der Gegenseite (F1). Neutralität entspricht allen Flächenüberschüssen null. Im 5-Schnitt $V$ ist $K_5=|M\cap V|$; jede der zehn Dreierorientierungen und jede Zerlegung in 4-Schnitte hat exakt diese Überschusssumme. Das beweist F2 und die 5-Schnitt-Identität für **sämtliche** konkreten Schnitte. Insbesondere sind die globalen Überschusssummen je Orientierung $d$. Die Hilfsmenge ist nur für diese Zahlen zuständig, nicht für die tatsächlichen lokalen Punktmengen.

## 3. M3-Marginalen, gerichtete Momente und Positivität

### 3.1 Daten für eine Clusterart

**Status: Beweis.** Sei $A$ die Sonderachsenmenge einer Clusterart mit $a=|A|\in\{3,4\}$, $O=I\setminus A$, $h=n-a$, und $d_a$ ihr Gesamtüberschuss. Die Zahl aktiver 2-Flächen je Paarorientierung beträgt $d_a/q,d_a,d_a$ für OO, OA, AA. Die Zahl aktiver 3-Schnitte je Dreierorientierung beträgt $d_a/q^2,d_a/q,d_a,d_a$ für 0,1,2,3 freie Sonderachsen. Das folgt aus der Partitionseigenschaft und der lokalen Überschussgröße.

Für OA-Flächen ist $s$ gleichverteilt: Eine gewöhnliche Achse ist frei, der Summenwert der fixierten gewöhnlichen Achsen kann gleichmäßig alle Werte annehmen, da mindestens eine gewöhnliche Achse fixiert ist. Dasselbe Argument gilt für aktive 3-Schnitte mit einer oder zwei Sonderachsen (mit zwei bzw. einer freien gewöhnlichen Achsen). Der Anteil $f(s)=2$ beträgt $(r+1)/q$. In Typen ohne freie gewöhnliche Achse hängt das Profil nicht von $f(s)$ ab.

Die vollständigen Flächenprofil-Marginalen stimmen überein, nicht nur die drei Kennzahlen: aktive OO-Flächen sind stets vom Graph-Isomorphietyp aus C §2 (ein Zyklus der Länge $2r$, ein Pfad der Länge 3, $r-2$ isolierte Kanten, restliche Knoten isoliert). Bei Zweierflächen legen beide Projektionsgrößen den Typ fest, bei Singletonflächen ist er eindeutig. Alle nichtleeren Geraden jedes lokalen Profils haben Länge 1 oder 2. Die Zahl nichtleerer Geraden in Richtung $i$ summiert sich zu $B+L_i$, wobei der Zusatzbeitrag der Clusterart $d_a\ell$ für $i\in O$ und $d_a$ für $i\in A$ beträgt. Dies folgt unabhängig von der Erweiterungsrichtung aus der Flächentabelle (vgl. C §4.1). Für beide Clusterarten zusammen ist der Zusatz $L_i$ die Summe der Beiträge. Somit sind die vollständigen Geradenprofil-Verteilungen global konsistent: $d-L_i$ doppelt belegte, $B+2L_i-d$ einfach belegte Geraden, die übrigen leer. Gleichzeitige Wertpermutationen in allen Achsen liefern die positionsaustauschbaren M3-Verteilungsmarginalen einschließlich Zellmarginalen; die Kennzahlen-Kopplung bleibt in jedem permutierten Konto erhalten.

Die Paarmomente $H_{ij}$ sind die Summen $a_Fb_F-m_F$ der entsprechenden Flächenorientierung; die Tripelmomente $K_{ijk}$ die zusätzlichen Dreiecke der entsprechenden Dreierorientierung. Pro Clusterart sind die Beiträge daher exakt:

| Moment | Typen | Beiträge in Einheiten $d_a$ |
|---|---|---|
| $L_i$ | O, A | $\ell,1$ |
| $H_{ij}$ | OO, OA, AA | $h_N,h_1,h_2$ |
| $K_{ijk}$ | OOO, OOA, OAA, AAA | $t_N,t_1,0,1$ |

Die Tripelwerte folgen aus $T_P=2q^3/9-q^2-q$, $T_{P_1}=r-1$, $T_{P_2}=0$, $T_{P_3}=1$, wie in C §2. Die Beiträge addieren sich wegen disjunkter aktiver 3-Schnitte. Der neutrale Sockel ist nur **einmal** zu zählen: $A_i=(q-1)B+qL_i-d$ und $V=(q^2-1)B-d$ sind die Einzel- bzw. Nullmomente des Gesamtkontos.

### 3.2 Gerichtetes Richtungsmengenkonto

**Status: Beweis.** Für jede Clusterart werden zunächst die hohen globalen Richtungsmengen wie folgt belegt, jeweils mit ihrem eigenen $A,O,d_a$:

$$v_O\mathrel{+}=d_a(t_N-a t_1),\qquad v_{O\cup\{z\}}\mathrel{+}=d_a t_1\ (z\in A),\qquad v_A\mathrel{+}=d_a.$$

Alle anderen hohen Richtungssets erhalten null; die Notation $\mathrel{+}=$ bedeutet Addition, auch wenn Sets beider Arten zusammenfallen. Die Wahl ist nichtnegativ für großes $q$, da $t_N=2q/9-O(1)$ und $a$ konstant ist. Sie trifft alle Tripelmomente exakt: Ein OOO-Tripel liegt in $O$ und allen $a$ Sets $O\cup\{z\}$; ein OOA-Tripel liegt in genau einem der letzteren; OAA in keinem; AAA liegt genau in $A$. Auch bei $a=4$ werden alle vier AAA-Tripel korrekt durch dasselbe Set $A$ gezählt.

Ergänze die Paare pro Clusterart mit den folgenden Resten (wieder additiv):

$$v_{\{i,j\}}\mathrel{+}=d_a\begin{cases}2q/9&OO,\\1-1/q&OA,\\1&AA.\end{cases}$$

Denn die hohen Sets verbrauchen pro Paar genau $d_at_N,d_at_1,d_a$. Die Reste sind nichtnegativ und die gerichteten Paarmomente stimmen. Schließlich fülle die Einzel- und Leerwerte für das **Gesamtkonto**:

$$v_{\{i\}}=A_i-\sum_{D\ni i,\,|D|\ge2}v_D,\qquad v_\varnothing=V-\sum_{D\ne\varnothing}v_D.$$

Die Einzelwerte sind positiv für großes $q$: Der Abzug ist pro Richtung $O(q^2d)=O(B)$, während $A_i=(q-1)B+O(qd)\sim qB$. Alle Häufigkeiten sind ganzzahlig; die auftretenden Nenner $q$ und 9 teilen die entsprechenden Potenzen in $d_3,d_4$ (entlang $q=3r$). Die Null-, Einzel-, Paar- und Tripelmomente bestimmen per Inklusion-Exklusion alle acht exakten lokalen Anschlussmasken jeder gerichteten Dreierorientierung. Diese können daher wie in A2 §1.2 als Verteilungsmarginalen den Außenpunkten zugewiesen werden. Kein globaler konkreter Außenpunkt mit simultaner Richtungsmenge wird vorausgesetzt.

### 3.3 Exakte leere Restklasse

**Status: Beweis.** Für beliebiges festes $a=3,4$ in dieser Bauart ergibt die Identität aus §1, linear pro Clusterart, den Überschusskoeffizienten

$$\begin{aligned}
F_a={}&n-1-q(h\ell+a)+\binom h2\frac{2q}{9}+ah(1-1/q)+\binom a2\\
&+(h-1)(t_N-a t_1)+ah t_1+(a-1).
\end{aligned}$$

Die erste Zeile enthält die Grundbilanz und die Paarrestwerte; die zweite Zeile enthält genau die Beiträge $(|D|-1)v_D/d_a$ der hohen Sets. Für $a=3$ ist dies (F1); für $a=4$, $h=q-2$, folgt

$$\boxed{F_4(q)=\frac{q^3}{9}-q^2+\frac{7q}{3}-\frac23+\frac7q.}$$

Damit für die neue Mischung exakt

$$\begin{aligned}
v_\varnothing&=-(q-1)B+d_3F_3+d_4F_4\\
&=q^{q-2}\left[9F_3+\frac{60}{q}F_4-q^2(q-1)\right]\\
&=q^{q-2}\left[\frac23 q^2-47q+149-\frac{22}{q}+\frac{420}{q^2}\right].\tag{F3}
\end{aligned}$$

Der Klammerausdruck ist positiv für hinreichend großes $q$, sogar für $q\ge75$ (denn $2q/3-47\ge3$ und der konstante Rest ist positiv). Die 69 Anker sind dann verfügbar. Es sind also alle globalen Häufigkeiten nichtnegativ für hinreichend großes zulässiges $q$; für $q=75,81$ werden unten sämtliche Werte exakt geprüft. Die Wahl 60 ist eine bequeme Positivitätsreserve, nicht eine Optimierung der subasymptotischen Korrektur. Mit 55 kleineren Clustern ist der führende Term der Klammer bereits $q^2/9$, aber die schlechtere endliche Schwelle ist hier ohne Interesse; die geprüfte Konstruktion verwendet ausschließlich 60.

### 3.4 K4a, Zusatzschranke und Grenzwerte

**Status: Beweis.** Setze $X=\sum_{i<j}H_{ij}$, $Z=qJd-X$, $P_1=\sum_i L_i$, $R=nd-P_1$, $U_3=\sum_{i<j<k}K_{ijk}$ und $G=\sum_{|D|\ge3}\binom{|D|-1}{2}v_D$. Die Flächen- und Geradenkonsistenz gibt $\sum_S X_S=qX$, $\sum_S Z_S=qZ$, $\sum_S T_S=U_3$ und $P_1=nd-R$. Ein lokaler Dreifachanschluss mit zugewiesenem globalem Set der Größe $j$ erhält Gewicht $3q/j\ge3q/n$. Weil $\binom j3(3q/j)=q\binom{j-1}2$, gilt $\sum_S\widetilde T_S=qG$.

Aus der Restwertidentität $v_\varnothing=V+X-G-\sum_iA_i$ folgt unmittelbar

$$\boxed{(qJ+q+1)d=(q-1)B+v_\varnothing+Z+G+qP_1.}$$

Die Zusatzschranke $Z\ge(q+1)^2R/2$ gilt für hinreichend großes $q$, denn $Z/(q^3d)\to5/18$ und $(q+1)^2R/(2q^3d)\to1/6$. Diese Grenzwerte gelten pro Clusterart mit $a$ fest (aus $h=q+O(1)$ und den oben angegebenen Momenten) und damit für die Mischung. Alle lokalen Profile sind lochfrei, $E=0$.

Für jede Clusterart trägt die Gesamtheit OOO genau den Anteil $\binom{n-a}{3}/\binom n3\to1$ ihres Überschusses; dort gilt $\rho(P)\to7/3$. Die anderen Profile haben $0\le\rho\le3$. Daher $\bar\rho\to7/3$ auch in der Mischung. Ferner $G/(q^3d)\to1/9$: Die Sets $O$ bzw. $O\cup\{z\}$ haben Größe $q+O(1)$ und tragen insgesamt $d_at_N\sim2qd_a/9$; die festen Sondermengen liefern nur $O(d_a)$. Also

$$\gamma=\frac{Z+G+qP_1}{qJd}\to\frac{5/18+1/9}{1/2}=\frac79.$$

Die neue Konstruktion erreicht den dazugehörigen Grenzwert $d/q^{q-2}\to9$ wirklich mit einem nichtnegativen Restkonto. Für jede feste Konstante $c>9$ gibt es daher zulässige M3+-Konten entlang einer unbeschränkten Folge von $q$ mit $d<cq^{q-2}$. Die untere Schranke $c>9$ kann innerhalb dieser Relaxation nicht universell bewiesen werden. Innerhalb der vorliegenden Profilfamilie mit fest beschränkter Anzahl Sonderachsen ist 9 selbst asymptotisch minimal: $\gamma\ge\bar\rho/3\to7/9$, und K4a mit $v_\varnothing\ge0$ erzwingt $d\ge(9-o(1))q^{q-2}$. Dies sagt nichts über eine mögliche weitere Verbesserung durch andere Profile.

## 4. Teilfrage 2: ein Schritt auf der unteren Seite

**Status: Beweis (lokale Regime-Eingrenzung).** Aus C §1 bzw. den dort benutzten Abschätzungen folgt für jedes lochfreie Profil mit $k>0$:

$$W\le X\le3k(k+1),\qquad W\le\frac32q(q+k),\qquad W=(3-\rho)qk-\frac6n T.$$

Mit $T\le qk$ ergibt insbesondere die zweite Ungleichung

$$\boxed{\rho\ge\frac32-\frac{3q}{2k}-\frac6{q+2}.}\tag{L-F1}$$

Somit haben alle Profile mit $k/q\to\infty$ die Untergrenze $3/2-o(1)$, insbesondere die dichten Profile. Schon $k\ge4q$ liefert $\rho\ge9/8-6/(q+2)\ge1{,}1$ für $q\ge238$. Für $k=o(q)$ folgt aus $X\le3k(k+1)$ sogar $\rho\ge3-o(1)$.

Man kann die noch kritische Größenklasse weiter eingrenzen: Für $\rho\le1{,}1$ folgt aus den ersten beiden Abschätzungen und $W\ge(1{,}9-6/n)qk$ für großes $q$ zunächst $q/2\le k\le4q$. Mit der Schwelle $L=\lceil q^{2/3}\rceil$, $h'=\min(q,k+1)$, $H\le3k/L$ liefert der in B3 S2 benutzte Hoch-Niedrig-Kantenbeweis

$$\frac{X}{qk}\le\frac{h'(q+k)}{qk}+\frac{3L}{q}+\frac{9k}{2L^2}.$$

Andererseits $X\ge(3-\rho)qk\ge1{,}9qk$ (da $T\ge0$). Setze $e_q=3L/q+18q/L^2=o(1)$. Für $k\ge q$ ist der erste Term $1+q/k$, für $q/2\le k<q$ höchstens $1+k/q+3/q$. Daher zwingend

$$\boxed{0{,}9-e_q-3/q\le k/q\le\frac{1}{0{,}9-e_q}}\tag{L-F2}$$

sobald der Nenner positiv ist. Asymptotisch bleibt also nur $k/q\in[0{,}9-o(1),10/9+o(1)]$ als möglicher Träger von $\rho\le1{,}1$.

**Status: Beweis (konkrete lokale Lücke der bisherigen Fortpflanzung).** Die kritische Klasse enthält nicht nur S2 und S3(q). Sei $p=\lfloor39q/40\rfloor$, nehme S2 auf den ersten $p$ Werten und füge auf den übrigen $q-p$ Werten neutrale Diagonalpunkte hinzu. Die Projektionen zwischen den zwei Wertblöcken sind leer, folglich entstehen keine zusätzlichen blockübergreifenden Kreuzungen oder Dreiecke. Für diesen abgeschnittenen S2-Typ gilt exakt

$$k=p-2,\quad X=2p(p-2),\quad T=0,\quad\rho=3-2p/q\longrightarrow1{,}05.$$

Der Typ ist lochfrei; die beiden H-Flächen haben Projektionen $p-1$ und die L-Klasse besitzt $p-2$ Zweierflächen (alle übrigen Werte außerhalb der aktiven Teilmenge sind neutral). Er liegt im Intervall L-F2, jedoch außerhalb der Gut-Schwelle von B3 G0 und der fast-minimalen Stabilitätsannahme S1. Das Beispiel ist **kein** vollständiges M3+-Konto, sondern ein präziser lokaler Typ, dessen Überschuss durch die bestehende G1/G2-Argumentation nicht als fortpflanzungspflichtig nachgewiesen wird.

**Status: Skizze/offen (Grenze dieses Durchgangs).** G1/G2 erfordern, dass nahezu der gesamte Überschuss im 4-Schnitt aus guten Schnitten kommt; ihr kleiner schlechter Überschussrest wird als Fehler absorbiert. Für die breitere Klasse L-F2 fehlt eine entsprechende gewichtete Paarungs- und Mischungsabschätzung. Insbesondere dürfen abgeschnittene S2-Typen und S2/S3-Mischungen in einem 4-Schnitt nicht einfach als gute Schnitte mit der alten Fehlertoleranz behandelt werden. Auch eine reine Wiederholung des Arguments über G5 liefert nur einen kleinen positiven Anteil oberhalb der Gut-Schwelle, nicht die verlangte mittlere Quote $1{,}1$. Die exakte lokale Beispielrechnung beweist nicht, dass die globale Schranke falsch ist. Sie identifiziert die nicht abgearbeitete mittlere Profilklasse und die fehlende Fortpflanzung; alle großen Überschüsse sind für diese lokale Schwelle bereits erledigt. Keine globale Verbesserung der abgenommenen Untergrenze wird beansprucht.

## 5. Prüfpflicht

**Status: Beweis (symbolischer Abgleich).** L-F1/L-F2 beruhen ausschließlich auf lochfreien lokalen Punktmengen und den Gradbudgets aus C/B3; sie sind keine Verbote der zulässigen Profile. Die Zeugen werden folgendermaßen eingeordnet:

| Profil | $k$ | $\rho$ | Abgleich |
|---|---:|---|---|
| S0 | 0 | – | unnormierte Abschätzungen null; keine Quote |
| S1 | $q-1$ | 2 | außerhalb der Niedrigquoten-Hypothese |
| S2 | $q-2$ | 1 | liegt im verbleibenden mittleren Regime |
| S3(q) | $q-1$ | $1+(q-4)/(q(q+2))$ | mittleres Regime; T nicht null erlaubt |
| Muster (6) | $q-1$ | $2-4/q+3/(q+2)$ | außerhalb der Hypothese für großes $q$ |
| P | $q^2$ | $\to7/3$ | dicht; erfüllt L-F1 |
| K2 | $q(q-1)$ | $3q/(q+2)$ | dicht; erfüllt L-F1, W=0 |

Die lokale Schranke für $k\ge4q$ ist erst bei hinreichend großem $q$ eine Aussage $\rho\ge1{,}1$; L-F2 ist ebenfalls asymptotisch. Keine dieser Aussagen widerspricht C. Die bereits in C geprüfte echte K2-Menge erfüllt F1/F2 weiterhin als Partitionsidentitäten, und die neuen Existenzkonstruktionen behaupten keine notwendige spezielle Form für alle M3+-Konten. Die Messwerte 5,25 bzw. 9 bei $q=4,5$ sind keine asymptotischen Gegenbeispiele und wurden nicht als Beweisgrundlage verwendet.

**Status: Beweis (ausgeführte exakte endliche Prüfungen).** Der folgende eigenständig implementierte Python-Code verwendet die Bausteindefinitionen aus C, nicht dessen Prüfroutine. Er prüft für $q=75,81$ sämtliche Flächentabellen der lokalen Profile (alle Parameter $s$ bzw. $t$ über Werttranslation), alle Geradenlängen, die lokalen Außenmasken durch direkte Aufzählung, die Zeugen einschließlich abgeschnittenem S2, die minimalen Vollcluster-Konten sowie die Mischkonten. Die gerichteten lokalen Masken werden aus den tatsächlichen Punktlisten und ihren orientierten Häufigkeiten zusammengesetzt und mit den globalen Momenten per Inklusion-Exklusion für jede Dreierorientierung verglichen. Dazu kommen Nichtnegativität, Ganzzahligkeit, exakte Leerwertformel, K4a und die Zusatzschranke. Die F1/F2-Prüfung aller konkreten 4-/5-Schnitte erfolgt durch den allgemeinen Partitionsbeweis in §2.3, nicht durch eine unrealistische vollständige Würfelaufzählung. Der Code verwendet exakte ganze und rationale Zahlen.

```python
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter, defaultdict
from math import comb, ceil

def plane_data(q,S):
    out=[]
    for i in range(3):
        j,l=[x for x in range(3) if x!=i]
        buckets=[[] for _ in range(q)]
        for p in S:buckets[p[i]].append((p[j],p[l]))
        out.append([(len(b),len({x for x,y in b}),len({y for x,y in b})) for b in buckets])
    return out

def histogram(q,S):
    pairs=[{(p[1],p[2]) for p in S},{(p[0],p[2]) for p in S},{(p[0],p[1]) for p in S}]
    h=[0]*8
    for x,y,z in product(range(q),repeat=3):
        if (x,y,z) not in S:
            h[int((y,z) in pairs[0])+2*int((x,z) in pairs[1])+4*int((x,y) in pairs[2])]+=1
    return h

def local(q):
    r=q//3; R=range(q)
    f=[2]*(r+1)+[0]*r+[1]*(r-1)
    uv=[(u,2*u%q) for u in R if u%3]+[(u,(2*u+3)%q) for u in R if u%3==1 or u==2]
    P={(x,(x+u)%q,(x+v)%q) for x in R for u,v in uv}
    H0={(y,z) for x,y,z in P if x==0}
    perm=[]
    for i in (0,1):
        c=Counter(p[i] for p in H0)
        perm.append({a:b for j in (0,1,2) for a,b in zip([x for x in R if c[x]==j],[x for x in R if f[x]==j])})
    H={(perm[0][x],perm[1][y]) for x,y in H0}
    zero=[x for x in R if f[x]==0]; one=[x for x in R if f[x]==1]
    E={(x,zero[(i+j)%len(zero)]) for i,x in enumerate(zero) for j in (0,1)}
    # Match the degree-one vertices by extending the forbidden partial matching.
    forbidden={x:y for x,y in H if x in one and y in one}
    rem=[y for y in one if y not in forbidden.values()]
    for x,y in zip([x for x in one if x not in forbidden],rem):forbidden[x]=y
    E|={(x,forbidden[one[(i+1)%len(one)]]) for i,x in enumerate(one)}
    assert len(E)==q-1 and not E&H
    P1={(0,x,y) for x,y in H}|{(i,x,y) for i,(x,y) in enumerate(sorted(E),1)}
    P2a={(0,0,0),(0,0,1),(1,1,0)}|{(i,i,i) for i in range(2,q)}
    P2b={(0,0,0),(0,1,1),(1,0,2),(2,2,0)}|{(i,i,i) for i in range(3,q)}
    P3={(0,0,1),(0,1,0),(1,0,0)}|{(i,i,i) for i in range(2,q)}
    S0={(i,i,i) for i in R}
    # All s in P1 are simultaneous cyclic shifts of its two ordinary axes.
    for s in R:
        Q={(z,(x-s)%q,(y-s)%q) for z,x,y in P1}
        p=plane_data(q,Q)
        assert p[0]==[(q+1,2*r,2*r)]+[(1,1,1)]*(q-1)
        assert p[1]==p[2]==[(2,1 if f[(s+x)%q]==2 else 2,2) for x in R]
    # All distinguished ordinary t in P2 are translations of the last axis.
    for t in R:
        for a,Q in [(1,P2a),(2,P2b)]:
            p=plane_data(q,{(x,y,(z+t)%q) for x,y,z in Q})
            assert p[0]==p[1]==[(2,a,2)]+[(1,1,1)]*(q-1)
            assert p[2]==[(2,2,2) if x==t else (1,1,1) for x in R]
    assert plane_data(q,P)==[[(q+1,2*r,2*r)]*q]*3
    assert plane_data(q,P3)==[[(2,2,2)]+[(1,1,1)]*(q-1)]*3
    assert plane_data(q,S0)==[[(1,1,1)]*q]*3
    L=[S0,P,P1,P2a,P2b,P3];ks=[0,q*q,q,1,1,1]
    hist=[]
    for S,k,T in zip(L,ks,[0,2*q**3//9-q*q-q,r-1,0,0,1]):
        assert len(S)==q+k
        assert all(max(Counter(tuple(p[j] for j in range(3) if j!=i) for p in S).values())<=2 for i in range(3))
        H=histogram(q,S);assert H[7]==T and sum(H)==q**3-len(S)
        X=sum(comb(i.bit_count(),2)*v for i,v in enumerate(H));assert X==sum(a*b-m for row in plane_data(q,S) for m,a,b in row)
        hist.append(H)
    # Check lower-side inequalities on every required witness (including K2).
    Q=q-1
    witnesses={'S0':S0,'S1':{(0,b,b) for b in R}|{(a,a,a) for a in range(1,q)},'S2':{(0,b,b) for b in range(1,q)}|{(a,0,(a+1)%q) for a in range(1,q)},'S3':{(0,b,b) for b in R}|{(a,0,a) for a in range(1,q)},'6':{(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in range(1,q)},'P':P,'K2':{(a,b,(-a-b)%q) for a,b in product(R,repeat=2)}}
    p=39*q//40
    witnesses["truncatedS2"]={(0,b,b) for b in range(1,p)}|{(a,0,(a+1)%p) for a in range(1,p)}|{(a,a,a) for a in range(p,q)}
    ratios={}
    for name,S in witnesses.items():
        k=len(S)-q;H=hist[0] if name=='S0' else hist[1] if name=='P' else histogram(q,S)
        X=sum(comb(i.bit_count(),2)*v for i,v in enumerate(H));T=H[7];W=X-3*T
        assert 0<=W<=F(3*q*(q+k),2) and X<=3*k*(k+1)
        h=min(q,k+1)
        for l in range(1,q+1):
            M=min(3*q,3*k//l)
            assert X<=3*l*k+h*(q+k)+F(h*M*(M-1),2)
        if k:
            rho=F(3*q*k-X,q*k)+F(3*T,(q+2)*k)
            assert rho>=3-F(3*(q+k),2*k)-F(6,q+2)
            if name=="truncatedS2":assert k==p-2 and T==0 and rho==3-F(2*p,q)
            ratios[name]=str(rho)
    print('local',q,'all faces/masks and witnesses OK',ratios)
    return hist

def fq(q,a):
    if a==3:return F(q**3-7*q*q+13*q+9,9)+F(2,q)
    return F(q**3,9)-q*q+F(7*q,3)-F(2,3)+F(7,q)

def account(q,clusters,hist,label):
    n=q+2;J=comb(n,2);B=q**q;I=tuple(range(n));A0=I[-3:];A1=I[-4:]
    # clusters = numbers of three-special and four-special anchor clusters
    d3=clusters[0]*q**(q-2);d4=clusters[1]*q**(q-3);d=d3+d4
    assert sum(clusters)<=q
    L=defaultdict(F);H=defaultdict(F);K=defaultdict(F);v=defaultdict(F)
    for A,e in ((A0,d3),(A1,d4)):
        if not e:continue
        O=tuple(i for i in I if i not in A); a=len(A)
        kn=e*(F(2*q,9)-1-F(1,q));k1=e*(F(1,3)-F(1,q));lo=e*(F(2,3)-F(1,q))
        v[O]+=kn-a*k1
        for x in A:v[tuple(sorted(O+(x,)))]+=k1
        v[A]+=e
        for i in I:L[i]+=e if i in A else lo
        for p in combinations(I,2):
            j=len(set(p)&set(A));H[p]+=[e*(F(4*q,9)-1-F(1,q)),2*lo,2*e][j]
        for p in combinations(I,3):K[p]+=[kn,k1,0,e][len(set(p)&set(A))]
    # Accumulate higher-set moments independently, then fill pairs and singles.
    def moment(j):
        out=defaultdict(F)
        for s,w in v.items():
            for p in combinations(s,j):out[p]+=w
        return out
    assert moment(3)=={p:w for p,w in K.items() if w} or all(moment(3).get(p,0)==w for p,w in K.items())
    hp=moment(2)
    for p,w in H.items():v[p]+=w-hp[p]
    sp=moment(1);single={i:(q-1)*B+q*L[i]-d for i in I}
    for i in I:v[(i,)]+=single[i]-sp[(i,)]
    V=(q*q-1)*B-d;v[()]=V-sum(v.values())
    assert all(w>=0 and w.denominator==1 for w in v.values())
    assert v[()]==-(q-1)*B+d3*fq(q,3)+d4*fq(q,4)
    m1,m2,m3=map(moment,(1,2,3))
    assert all(m1[(i,)]==single[i] for i in I) and all(m2[p]==w for p,w in H.items()) and all(m3[p]==w for p,w in K.items())
    # Compute eight directed exact mask counts from actual local histograms.
    # Only the role patterns matter; cache for the finitely many combinations.
    cache={}
    for p in combinations(I,3):
        key=tuple(tuple(i in A for i in p) for A in (A0,A1))
        if key not in cache:
            local=[B//q*x for x in hist[0]]
            for roles,e in zip(key,(d3,d4)):
                if not e:continue
                a=sum(roles);order=sorted(range(3),key=lambda j:not roles[j]);k=[q*q,q,1,1][a]
                hh=hist[a+1] if a<2 else hist[5] if a==3 else [F((q//3+1)*x+(2*q//3-1)*y,q) for x,y in zip(hist[3],hist[4])]
                for mask,w in enumerate(hh):
                    new=sum(1<<order[j] for j in range(3) if mask>>j&1)
                    local[new]+=F(e,k)*(w-hist[0][mask])
            cache[key]=local
        inc=[V]+[0]*7
        for mask in range(1,8):
            t=tuple(p[j] for j in range(3) if mask>>j&1)
            inc[mask]=(m1,m2,m3)[len(t)-1][t]
        exact=[sum((-1)**((u^mask).bit_count())*inc[u] for u in range(8) if u&mask==mask) for mask in range(8)]
        assert exact==cache[key] and min(exact)>=0
    X=sum(H.values());Z=q*J*d-X;P1=sum(L.values());R=n*d-P1
    G=sum(comb(len(s)-1,2)*w for s,w in v.items() if len(s)>=3)
    assert Z>=F((q+1)**2,2)*R
    assert (q*J+q+1)*d==(q-1)*B+v[()]+Z+G+q*P1
    rho=F(3*Z,q*J*d)+F(3*sum(K.values()),n*comb(n,3)*d)
    # correction: sum_S Z_S=q Z, sum_S k=comb(n,3)d
    assert rho==F(q*Z,q*comb(n,3)*d)+F(3*sum(K.values()),n*comb(n,3)*d)
    gamma=F(Z+G+q*P1,q*J*d)
    print(label,q,'clusters',clusters,'d/base',F(d,q**(q-2)),'empty/(qB)',F(v[()],q*B),'rho',rho,'gamma',gamma,'all masks/K4a OK')

if __name__=='__main__':
    for q in (75,81):
        hist=local(q)
        c=ceil(F(q*q*(q-1),fq(q,3)))
        assert c==10 and (c-1)*fq(q,3)<q*q*(q-1)
        account(q,(c,0),hist,'C-min')
        account(q,(9,60),hist,'mixed')
```

**Rohausgabe (unverändert, beide Konten für beide zulässigen $q$):**

```text
local 75 all faces/masks and witnesses OK {'S1': '2', 'S2': '1', 'S3': '5846/5775', '6': '11467/5775', 'P': '111509/48125', 'K2': '225/77', 'truncatedS2': '79/75'}
C-min 75 clusters (10, 0) d/base 10 empty/(qB) 16406/703125 rho 17374937/7411250 gamma 2211458/2743125 all masks/K4a OK
mixed 75 clusters (9, 60) d/base 49/5 empty/(qB) 140168/158203125 rho 9708824401/4139924250 gamma 325262066/403239375 all masks/K4a OK
local 81 all faces/masks and witnesses OK {'S1': '2', 'S2': '1', 'S3': '6800/6723', '6': '13357/6723', 'P': '420797/181521', 'K2': '243/83', 'truncatedS2': '29/27'}
C-min 81 clusters (10, 0) d/base 10 empty/(qB) 1276580/43046721 rho 1447590674/617715963 gamma 17954539/22327083 all masks/K4a OK
mixed 81 clusters (9, 60) d/base 263/27 empty/(qB) 1565438/1162261467 rho 380823902162/162459298269 gamma 4724291677/5872022829 all masks/K4a OK
```

## 6. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Ein Durchgang abgeschlossen. Teilfrage 1 ist verbessert: genaue Vollclusterschwelle, und ein M3+-Konto mit asymptotisch 9 statt 20 (bzw. statt ganzzahliger 10). Keine weitere Suche nach alternativen dichten Profilen oder nach einer Konstante unter 9. Teilfrage 2 liefert die lokale Regime-Eingrenzung, aber keine neue globale Untergrenze. Die Untergrenze $3+10^{-7}$ wird aus der unabhängigen Abnahme von D übernommen; der zugehörige Beweis wurde hier auftragsgemäß nicht erneut gelesen oder rekonstruiert. Die neue obere Grenze ist noch unabhängig gegenzulesen. Prüfpriorität: Eindeutigkeit des Clusterankers bei wechselnder Rolle der Achse $e$, geordnete Flächenkennzahlen, gerichtete Momentüberlagerung ohne doppelten neutralen Sockel und exakte Restformel (F3). Das Konto betrifft ausschließlich die definierte M3+-Relaxation; ein Wert für echte Arrays folgt daraus nicht.

**Bestes bewiesenes Intervall für die asymptotische M3+-Konstante in der Normierung $d/q^{q-2}$: $\boxed{[\,3+10^{-7},\ 9\,]}$ (untere Grenze aus der abgenommenen Arbeit D, obere Grenze aus der neuen Mischkonstruktion, zur unabhängigen Gegenlese).**
