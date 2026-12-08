# R3-TQ-ITERATION (Auftrag C) – Gegenkonto für M3+

**Arbeitsstand: Beweis zur unabhängigen Gegenlese, ein Durchgang, keine Repo-Statusänderung.**

**Ergebnis (Beweis): Nein.** Für eine unbeschränkte Folge ungerader Vielfacher von 3 konstruiere ich ein M3+-Konto mit

$$d=20q^{q-2},\qquad \overline\rho\longrightarrow 7/3.$$

Insbesondere kann man $\lambda_*=5/2$ wählen (für alle hinreichend großen $q$ dieser Folge). Die Flächenkennzahlen stimmen **konkret** überein, nicht nur als Verteilungsmarginalen. F1/F2 gelten in jedem 4- und 5-Schnitt. Auch die gerichteten M3-Anschlussmomente lassen sich ganzzahlig und nichtnegativ realisieren. Das Konto ist keine echte globale Punktmenge eines Covering Arrays. Die dafür benutzte Hilfsmenge zählt ausschließlich Überschussbudgets. Die neue Obstruktion gegen eine Iteration ist ein dichter lokaler Profiltyp mit $k=q^2$, nicht ein weiterer fast-minimaler S2-Typ.

## 0. Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, festgehaltener Commit [`3d620c1457d94b904b5490ebc9700310edc492d5`](https://github.com/Justus42/covering-arrays-theory/commit/3d620c1457d94b904b5490ebc9700310edc492d5).

| Datei unter `docs/fernziel/` | Auftragsbereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_ITERATION.md` | vollständig | `24ec6210fcb1c6d41afc3725ab9bf4e19e4ac2ae` |
| `R3_TQ_STABILITAET_CHATGPT.md` (B3) | vollständig | `dc5475c924f7a7c6b2f97a76d8f14ace6f802744` |
| `R3_TQ_STABILITAET_ABNAHME_CLAUDE.md` | Einordnung | `09855f2ab7dc1946869457ec375c3c46ed8a5c0f` |
| `R3_TQ_FLAECHENTREU_CHATGPT.md` (B2) | §§1–3, M3+, F1–F5 | `dd64c95c69e0554b1207743eef4d21994deadf66` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2) | §2.1, §3 | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |

Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung von D. Technische Abweichung: Der Dateiaufruf hat auch angrenzende Abschnitte der genannten Dateien geliefert; für das Anschlusskonto verwende ich ergänzend die in B3 referenzierten M3-Identitäten aus A2 §1.1–1.2. Keine weiteren Repo-Dateien geöffnet. Die negative Antwort bezieht sich auf M3+ wie in B2 §1 definiert: konkrete Kopplung der drei Flächenkennzahlen, nicht Kopplung der konkreten Punktmengen oder der konkreten Geradenbelegungen. Ich prüfe darüber hinaus die M3-Verteilungsmarginalen der vollständigen Flächen- und Geradenprofile.

Notation: $n=q+2$, $B=q^q$, $J=\binom n2$, $k(S)=|S|-q$, $X_S=3qk-Z_S$, $W_S=X_S-3T_S$, $\rho=(Z_S+(3q/n)T_S)/(qk)$, nur für $k>0$. Alle konstruierten lokalen Profile sind tatsächliche lochfreie Mengen.

## 1. Teilfrage 1 – Stufenstruktur und Reichweite der Fortpflanzung

**Status: Beweis (grobe Klassifikation, keine vollständige Liste lokaler Isomorphietypen).** Wähle die obere Stufe $\lambda=5/2$. Für $\rho\le\lambda$ gilt wegen $T\le qk$

$$W_S/(qk)=3-\rho-6T/(nqk)\ge 1/2-6/n.$$

L1 aus A2 erzwingt $k\ge q/6-O(1)$. Andererseits $W\le X\le3q^3$ erzwingt $k=O(q^2)$. Somit sind die folgenden Größenregime zu unterscheiden:

- $k=o(q)$: keine solchen aktiven Profile für großes $q$ (L1).
- $k=\Theta(q)$: wenige makroskopische Ebenen. Nahe $\rho=1$ greift S1 mit zwei H-Rollen und einer L-Rolle. An der Stufe 2 treten bereits Ein-H-Typen auf ($S_1$, Muster (6)); ihre beiden leichten Rollen können verschiedene Projektionsgrößen haben. Die eindeutige L-Paarung aus G2 darf daher nicht pauschal angenommen werden.
- $q\ll k\ll q^2$: die Zahl makroskopischer Ebenen kann wachsen; die S1-Form mit zwei ausgezeichneten Ebenen ist keine allgemeine Folgerung.
- $k=\Theta(q^2)$: viele makroskopische Ebenen können in allen drei Rollen vorkommen. §2–4 liefern einen solchen Typ mit $\rho\to7/3$, der sich in einer vollständigen M3+-Kopplung anordnen lässt.

Zur quantitativen Bedeutung von „makroskopisch“: Für hinreichend großes $q$ gilt $k\ge q/7$, $W\ge0.49qk$. Setze $\theta=1/400$. Im Projektionsgraphen beträgt die Summe aller Knotengrade höchstens $6(q+k)\le48k$. Knoten mit $\min(a,b)<\theta q$ tragen zu $X$ insgesamt höchstens $48\theta qk=0.12qk$ bei. Die übrigen Knoten tragen mindestens $0.37qk$ bei und jeder höchstens $q^2$. Ihre Zahl ist also mindestens $0.37k/q$ und wegen $\sum(m-1)=3k$ höchstens $3k/(\theta q-1)$. Dies ist eine grobe Strukturabschätzung für alle drei nichttrivialen Größenregime, kein Stabilitätslemma mit eindeutigem Rollenvektor. Für eine Stufe $\lambda<3/2$ folgt zusätzlich $k=O(q)$ direkt aus L2; oberhalb $3/2$ liefert L2 diese Beschränkung nicht mehr.

**Status: Beweis (Fortpflanzung).** Jede makroskopische Ebene erzwingt in jeder äußeren Erweiterungsrichtung einen aktiven Nachbarschnitt mit demselben Flächentripel und $k'\ge m_F-1$. Aber dies allein erzwingt weder eine bestimmte Rolle des Nachbarn noch hohe Dichte seiner gleichartigen Profile. Für reine S2/S0-Familien gilt F3–F5; für fast-minimale Mischfamilien gilt G1–G5. Auch reine S1- bzw. reine (6)-Familien neben S0 propagieren: eine H-Klasse mit einer großen Fläche und zwei L-Klassen mit je $q-1$ Zweierflächen, bei $q>3$ nach Größe getrennt. Zwischen zwei Klassen haben die L-Endpunkte auf beiden Seiten Grad $q-1$, die H-Endpunkte Grad 1; daraus folgen gleiche aktive Klassengrößen und mindestens $q-1$ aktive Knoten in jeder Klasse eines nichtneutralen 4-Schnitts. Das Produktlemma F4 ergibt mindestens $(q-1)^{q-1}$ aktive Schnitte einer nichtleeren Dreierorientierung. Mit $k=q-1$ kostet eine solche reine Familie $d\ge(q-1)^q$, nicht $O(B/q^2)$. Bei Mischfamilien sind diese Regularitäten nicht erzwungen. Der dichte Typ unten hat gerade keine dieser L-Paarungen; Nachbarn in Sonderorientierungen können einen viel kleineren Überschuss haben. Eine feinere Klassifikation im mittleren Regime ist nicht erreicht und für die nachfolgende negative Entscheidung nicht erforderlich.

## 2. Die lokale Bausteinfamilie

**Status: Beweis.** Sei $q=3r$ mit $r$ ungerade, $r\ge3$, Werte in $\mathbb Z/q\mathbb Z$. Setze

$$D=\{u:u\not\equiv0\pmod3\},\qquad U=\{u:u\equiv1\pmod3\}\cup\{2\}.$$

Definiere ein neues dichtes Profil $P$ aus Differenzen:

$$L=\{(u,2u):u\in D\}\cup\{(u,2u+3):u\in U\},$$
$$P=\{(x,x+u,x+v):x\in\mathbb Z/q\mathbb Z,\ (u,v)\in L\}.$$

Die zwei Differenzenfamilien sind disjunkt; $|L|=2r+r+1=q+1$. Also $|P|=q(q+1)$, $k=q^2$. Alle drei Paarprojektionen sind genau die Paare verschiedener Restklassen modulo 3: Bereits die erste Differenzenfamilie realisiert alle Differenzen in $D$ in jeder der drei Paarprojektionen (2 ist invertierbar); die zweite fügt keine neue Differenzklasse hinzu. In jeder Ebene gilt deshalb

$$ (m,a,b)=(q+1,2r,2r). \tag{P1}$$

Es gibt genau $6r^3=2q^3/9$ Dreiecke im Projektionsgraphen (drei verschiedene Restklassen), somit

$$T_P=2q^3/9-q^2-q,\qquad X_P=3q\big((2r)^2-(q+1)\big).$$

Insbesondere

$$\rho(P)=3-X_P/q^3+3T_P/((q+2)q^2)\longrightarrow 7/3.\tag{P2}$$

Wichtig für die Prüfpflicht und die M3-Marginalen: Jede 2-Ebene von $P$ besitzt als bipartiten Punktgraphen **denselben Isomorphietyp**. In jeder der beiden Achsen kommen $r+1$ Werte vom Grad 2, $r-1$ vom Grad 1 und $r$ vom Grad 0 vor. Genauer: Auf einer Restklassenpaarung bilden die beiden vollständigen Matchings einen Zyklus der Länge $2r$, auf der anderen Restklassenpaarung entsteht aus einem Matching und einer zusätzlichen Kante ein Pfad der Länge 3 und $r-2$ isolierte Kanten. Die verbleibenden Werte sind isolierte Knoten. Begründung: Im Schnitt $x=0$ unterscheiden sich die Matchings auf der vollen Restklasse um eine Verschiebung von 3 (in der Matching-Parametrisierung um $3/2$); im Schnitt $y=0$ sind die Kanten $(x,z)=(-u,u)$ bzw. $(-u,u+3)$; im Schnitt $z=0$ sind sie $(x,y)=(-2u,-u)$ bzw. $(-2u-3,-u-3)$. Die relativen Verschiebungen sind jeweils 3 oder $3/2$ bis auf Vorzeichen, also von Ordnung $r$ in der Restklasse. Die zusätzliche Einzelkante ist verschieden von der jeweiligen Matchingkante und verbindet zwei verschiedene Matchingkanten. Translation der fixierten Werte ändert den Isomorphietyp nicht. Alle belegten Geraden von $P$ haben Länge 1 oder 2.

### 2.1 Profil mit einer Sonderachse

**Status: Beweis.** Fixiere ein für alle Mal eine Funktion $f:\mathbb Z/q\mathbb Z\to\{0,1,2\}$ mit Häufigkeiten

$$\# f^{-1}(2)=r+1,\quad \# f^{-1}(1)=r-1,\quad \# f^{-1}(0)=r.$$

Beispielsweise auf den aufeinanderfolgenden Intervallen der Längen $r+1,r,r-1$ die Werte 2,0,1. Es gilt $\sum f=q+1$.

Die Koordinaten dieses Profils heißen $z$ (Sonderachse), $x,y$ (gewöhnlich). Sei $s$ ein Parameter. In der Sonderfläche $z=0$ verwende einen Ebenengraphen $H$ von $P$, unabhängig in beiden Achsen umbenannt, so dass sein Grad am Wert $u$ der jeweiligen Achse $f(s+u)$ ist. Dies ist wegen der obigen Gradanzahlen möglich.

Ergänze einen bipartiten Graphen $E$ auf $(x,y)$, disjunkt von $H$, mit Grad $2-f(s+u)$ auf beiden Seiten: auf Grad-0-Werten von $H$ zwei disjunkte Matchings (Identität und zyklische Verschiebung), auf Grad-1-Werten ein Matching, das die vorhandenen $H$-Kanten vermeidet, auf Grad-2-Werten keine Kanten. Das verbotene Teilmatching auf den Grad-1-Werten hat Grad höchstens 1 und kann zu einem vollständigen Matching ergänzt werden; eine zyklische Verschiebung dieses vollständigen Matchings vermeidet alle verbotenen Kanten, da $r-1\ge2$. Also $|E|=q-1$. Lege jede Kante von $E$ in eine andere Sonderfläche $z\ne0$ als einzigen Punkt. Nenne das Profil $P_1(s)$.

Es gilt $k=q$, $T=r-1$: Zusätzliche Dreiecke sind genau die $E$-Kanten zwischen den beiden Grad-1-Gruppen in der Ebene $z=0$. In einer anderen Sonderfläche ist nur ein Punkt möglich, also kein zusätzliches Dreieck. Der Ebenenplan lautet

- Sonderachse: bei $z=0$ genau (P1), sonst Singleton;
- gewöhnliche Achse mit fixiertem Wert $u$: Größe 2, Projektion auf die Sonderachse gleich 1 bei $f(s+u)=2$, sonst 2; Projektion auf die andere gewöhnliche Achse stets 2.

Denn beide Punkte bei Grad 2 liegen in $H$, bei Grad 0 in zwei verschiedenen Sonderwerten, bei Grad 1 in $H$ und $E$. Disjunktheit von $E,H$ und Einfachheit der Graphen gewährleisten die gewöhnliche Projektion 2. Auch hier haben alle nichtleeren Geraden Länge höchstens 2. Diese Aussage erfasst auch die Sondergeraden: jeder gewöhnliche Paarwert kommt in höchstens einem Punkt vor.

### 2.2 Profil mit zwei Sonderachsen

**Status: Beweis.** Koordinaten $(z_1,z_2,x)$, Sonderwerte auf 0 normiert. Sei $s$ der Parameter, $t$ der ausgezeichnete gewöhnliche Wert. Wähle zwei verschiedene Werte $b,c\ne t$. Bei $f(s)=2$ verwende

$$(0,0,t),(0,0,b),(1,1,t)$$

und je einen Punkt $(i,i,x_i)$ für $i=2,\ldots,q-1$, mit bijektiver Zuordnung der verbleibenden gewöhnlichen Werte (außer $t,b$). Bei $f(s)\ne2$ verwende

$$(0,0,t),(0,1,b),(1,0,c),(2,2,t)$$

und je einen Punkt $(i,i,x_i)$ für $i=3,\ldots,q-1$, mit den gewöhnlichen Werten außer $t,b,c$.

In beiden Fällen $k=1$, $T=0$. In den beiden Sonderklassen ist die Ebene bei 0 eine Zweierfläche, die Projektion auf die andere Sonderachse hat Größe 1 bei $f(s)=2$ und sonst 2, die gewöhnliche Projektion hat Größe 2. Die gewöhnliche Ebene bei $t$ hat $(2,2,2)$; alle übrigen Ebenen sind Singletons. Die angegebenen Punktlisten sind lochfrei. Bei $f(s)=2$ sind die Sonderpaare ausschließlich diagonal; die Dreiecke entsprechen genau den Punkten. Bei $f(s)\ne2$ sind die Sonderpaare $00,01,10,22$ und die restlichen Diagonalpaare; für $00$ ist der einzige gemeinsame gewöhnliche Nachbar $t$, für $01$ ist es $b$, für $10$ ist es $c$ und für die übrigen genau der jeweilige belegte Wert. Wieder sind alle Geradenlängen höchstens 2.

### 2.3 Profil mit drei Sonderachsen und neutrales Profil

**Status: Beweis.** Verwende bei einem aktiven Schnitt

$$P_3=\{(0,0,1),(0,1,0),(1,0,0)\}\cup\{(i,i,i):2\le i<q\}.$$

Dann $k=1$, $T=1$ (einziges zusätzliches Dreieck 000), die drei Ebenen bei 0 haben $(2,2,2)$, alle übrigen sind Singletons, alle nichtleeren Geraden Länge 1. In inaktiven Schnitten verwende stets $S_0$, eine Diagonale von $q$ Punkten. Alle Flächen sind dort Singletons. Die ausgezeichneten Sonderwerte dürfen in allen drei Bauarten unabhängig von 0 auf die verlangten Ankerwerte umbenannt werden.

## 3. Konkrete Kopplung im ganzen Würfel

**Status: Beweis.** Die $n=q+2$ Achsen zerfallen in die Menge $O$ von $h=q-1$ gewöhnlichen Achsen und drei Sonderachsen $A=\{z_1,z_2,z_3\}$. Für $q\ge21$ fixiere $C=20$ verschiedene Werte $a$ (etwa $0,\ldots,19$). Definiere die **reine Überschusshilfsmenge**

$$M=\bigcup_{a=0}^{C-1}\{z_1=z_2=z_3=a,\ \sum_{i\in O}x_i=a\pmod q\}.$$

Die Cluster sind disjunkt, jedes hat $q^{h-1}$ Punkte, also $|M|=d=Cq^{q-2}$. Die tatsächlichen lokalen Profile werden **nicht** als $M\cap S$ gewählt; nur deren Überschüsse sind $k(S)=|M\cap S|$. Für jede konkrete 2-Fläche $F$ setze

$$m_F=1+|M\cap F|.$$

Die zwei Projektionsgrößen werden in der jeweiligen Achsenreihenfolge wie folgt definiert:

| Freie Achsen von $F$ | Wann $F$ aktiv? | $m_F$ | Projektionsgrößen |
|---|---|---:|---|
| zwei gewöhnliche | alle drei fixierten Sonderwerte gleich einem Anker $a$ | $q+1$ | $(2r,2r)$ |
| Sonderachse und gewöhnliche Achse | die anderen zwei Sonderwerte gleich einem Anker $a$ | $2$ | auf Sonderachse: $1$ falls $f(s)=2$, sonst $2$; auf gewöhnliche Achse: $2$ |
| zwei Sonderachsen | der dritte Sonderwert ist ein Anker $a$ und die Summe aller gewöhnlichen Werte ist $a$ | $2$ | $(2,2)$ |
| beliebige inaktive | sonst | $1$ | $(1,1)$ |

Dabei ist $s$ in der zweiten Zeile die Summe der fixierten gewöhnlichen Werte. Die Werte der dritten Koordinate eines 3-Schnitts werden durch das Fixieren jeweils zu genau solchen Parametern der gemeinsamen 2-Fläche. Die Formeln für die Größen folgen direkt aus der Summenbedingung in $M$.

Ein konkreter 3-Schnitt trifft höchstens einen Cluster: falls mindestens eine Sonderachse fixiert ist, bestimmt deren Wert den Cluster; andernfalls bestimmt die Summe aller fixierten gewöhnlichen Werte den Cluster. Weise ihm gemäß seiner freien Achsen zu:

| Freie Sonderachsen | Aktiver Überschuss | Profil |
|---:|---:|---|
| 0 | $q^2$ | $P$ |
| 1 | $q$ | $P_1(s)$ mit $s$ Summe fixierter gewöhnlicher Werte, Sonderanker auf $a$ umbenannt |
| 2 | $1$ | §2.2, mit $s$ Summe fixierter gewöhnlicher Werte und $t=a-s$, beide Sonderanker auf $a$ umbenannt |
| 3 | $1$ | $P_3$, alle Sonderanker auf $a$ umbenannt |

Inaktive Schnitte bekommen $S_0$. Die Pläne aus §2 stimmen mit allen vier Zeilen der Flächentabelle überein. Beispielsweise wird in $P_1(s)$ beim Fixieren des gewöhnlichen Wertes $u$ der neue Parameter gerade $s+u$, also ist die Sonderprojektion die vorgeschriebene Funktion desselben konkreten Flächenparameters. Beim Fixieren des gewöhnlichen Wertes in einem Schnitt mit zwei Sonderachsen entsteht genau für $t=a-s$ eine aktive Sonderpaarfläche. Es gibt keine andere Fallunterscheidung, da jede 2-Fläche aus genau einer dieser drei Achsentypen besteht. Damit ist das Tripel $(m_F,a_F,b_F)$ in **allen** $n-2=q$ erweiternden 3-Schnitten gleich, einschließlich der Zuordnung der Projektionen zu den Achsen.

### 3.1 F1 und F2 in sämtlichen Schnitten

**Status: Beweis.** Für einen 4-Schnitt $W$ setze $K(W)=|M\cap W|$. Jede der vier Zerlegungen in 3-Schnitte ist eine Partition von $W$; jede Zerlegung nach einem Achsenpaar in 2-Flächen ebenfalls. Daher für jedes Paar $i,j$ seiner freien Achsen

$$\sum_u k(S_i(u))=|M\cap W|=\sum_{u,v}|M\cap F_{ij}(u,v)|=\sum_v k(S_j(v)).\tag{C-F2}$$

Alle Gewichte sind nichtnegativ. In jedem aktiven 3-Schnitt ist in jeder Ebenenklasse mindestens ein Gewicht positiv, und ein positives Gewicht verbindet zwei aktive Endpunkte. Damit gilt F1 einschließlich der oberen Schranke durch die Anzahl aktiver Gegenseiten. Für einen 5-Schnitt $V$ gilt dieselbe Partitionsidentität für alle zehn Dreierorientierungen mit $K_5=|M\cap V|$ und für alle darin enthaltenen 4-Schnitte $\sum_v K(W_i(v))=K_5$. Das ist die geforderte Budgetprüfung **für jeden** 4- und 5-Schnitt, nicht bloß eine durchschnittliche Identität. Die globale Überschusssumme je Dreierorientierung und je Zweierorientierung ist ebenfalls $d$.

## 4. M3-Verteilungsmarginalen und globales Anschlusskonto

**Status: Beweis.** Dieser Schritt ist notwendig: Die Erfüllung von F1/F2 allein würde noch kein vollständiges M3+-Konto ergeben. Bezeichne mit $H_{ij}$ das globale Paarmoment der Anschlüsse, mit $K_{ijk}$ das globale Tripelmoment und mit $L_i$ den Überschuss der Zahl nichtleerer Geraden in Richtung $i$ über $B$. Das sind die gerichteten Größen aus A2 §1, ohne Forderung der Achsensymmetrie. Als Paarmoment zählt man je konkreter 2-Fläche $a_Fb_F-m_F$.

### 4.1 Marginalen und Momentwerte

**Status: Beweis.** Je Zweierorientierung sind die Zahlen aktiver Flächen vom Typ OO, OA, AA jeweils $d/q,d,d$. Je Dreierorientierung mit 0,1,2,3 freien Sonderachsen sind die Zahlen aktiver Schnitte $d/q^2,d/q,d,d$ (Summation der in §3 angegebenen Überschüsse). Unter den OA-Flächen ist $f(s)=2$ genau im Anteil $(r+1)/q$: Für jeden Cluster ist mindestens eine der fixierten gewöhnlichen Koordinaten frei über alle Werte variierbar, daher ist $s$ gleichverteilt. Alle folgenden Zahlen sind ganzzahlig.

Die Richtung $i\in O$ hat

$$L_O=d(2r-1)/q=d(2/3-1/q),$$

denn bei Erweiterung um eine gewöhnliche Richtung bekommt man in $d/q$ Flächen $2r-1$ zusätzliche Geraden; bei Erweiterung um eine Sonderrichtung in $d$ Flächen je eine zusätzliche Gerade genau dann, wenn $f(s)\ne2$. Die Sonderrichtung hat $L_A=d$, sowohl bei Erweiterung um eine gewöhnliche als auch um eine andere Sonderrichtung. Die Zahlen nichtleerer Geraden $B+L_i$ sind also unabhängig von der Wahl der Erweiterung. Jede lokale Gerade hat höchstens zwei Punkte, wie §2 zeigt; deshalb sind in Richtung $i$ genau $d-L_i$ Geraden doppelt belegt, $B+2L_i-d$ einfach belegt, die übrigen leer. Damit stimmen die vollständigen Geradenprofil-Verteilungen (bis auf Wertumbenennung) überein. Jede aktive OO-Fläche hat in sämtlichen Erweiterungen denselben Graph-Isomorphietyp (§2, §2.1); bei Größe 2 legen die beiden Projektionen den Isomorphietyp fest, bei Größe 1 ist er trivial. Somit stimmen auch vollständige Flächenprofil-Verteilungen überein. Durch gleichzeitige unabhängige Wertpermutationen in allen Achsen kann man diese Verteilungen, wie in A2, über Positionen austauschbar machen; das erhält die konkrete Kennzahlenkopplung in jedem permutierten Konto. Zellmarginalen haben Dichte $N/q^n$ mit $N=B+d$. Es wird keine Übereinstimmung der konkreten Geraden- oder Flächenpunktmengen behauptet.

Die Paarmomente lauten

$$\begin{aligned}
H_{OO}&=d(4q/9-1-1/q),\\
H_{OA}&=2d(2/3-1/q),\\
H_{AA}&=2d.
\end{aligned}$$

Die Tripelmomente aus den direkt gezählten zusätzlichen Dreiecken sind

$$\begin{aligned}
K_{OOO}&=d(2q/9-1-1/q)=:K_N,\\
K_{OOA}&=d(1/3-1/q)=:K_1,\\
K_{OAA}&=0,\\
K_{AAA}&=d=:K_3.
\end{aligned}\tag{C1}$$

Die Einzelmomente der Außenpunkte sind $A_i=q(B+L_i)-N=(q-1)B+qL_i-d$. Für jede Dreierorientierung ist die Gesamtzahl Außenpunkte $V=(q^2-1)B-d$. Damit sind alle acht Einschlussmomente ihrer exakten lokalen Anschlussmengen bestimmt (inklusive der acht über Inklusion-Exklusion erhaltenen exakten Häufigkeiten).

### 4.2 Nichtnegatives ganzzahliges Richtungsmengenkonto

**Status: Beweis.** Definiere für jede globale Anschlussrichtungsmenge $D'\subseteq O\cup A$ eine Häufigkeit $v_{D'}$. Zuerst die Mengen mit mindestens drei Richtungen:

$$v_O=K_N-3K_1,\qquad v_{O\cup\{a\}}=K_1\ (a\in A),\qquad v_A=K_3,$$

alle anderen solchen Mengen bekommen null. Die erste Zahl ist positiv für hinreichend großes $q$ (bereits für $q\ge21$). Jedes OOO-Tripel wird insgesamt $K_N$-mal erfasst, OOA genau $K_1$-mal, OAA keinmal, AAA genau $K_3$-mal. Also stimmen sämtliche Tripelmomente **gerichtet**, ohne Symmetrisierung über Achsenrollen.

Fülle die Paarmengen jeweils mit der Differenz zwischen gefordertem Paarmoment und bereits verteilten Häufigkeiten. Explizit je Paar:

$$v_{\{i,j\}}=\begin{cases}
 H_{OO}-K_N=(2q/9)d & OO,\\
 H_{OA}-K_1=(1-1/q)d & OA,\\
 H_{AA}-K_3=d & AA.
\end{cases}$$

Alle Differenzen sind nichtnegativ. Setze dann

$$v_{\{i\}}=A_i-\sum_{D'\ni i,\ |D'|\ge2}v_{D'},\qquad v_\varnothing=V-\sum_{D'\ne\varnothing}v_{D'}.$$

Die Einzelrestwerte sind positiv für große $q$: Der abgezogene Betrag ist pro gewöhnlicher Richtung $O(q^2d)=O(B)$ und pro Sonderrichtung $O(qd)=O(B/q)$, während $A_i\sim qB$. Für den leeren Restwert benutze die exakte Identität

$$v_\varnothing=V-\sum_i A_i+\sum_{|D'|\ge2}(|D'|-1)v_{D'}.$$

Der erste Teil ist $-(q-1)B+(n-1)d-q\sum_iL_i=-qB+O(B)$, weil $d=20B/q^2$. Der Beitrag der gewöhnlichen Paare allein ist $\binom h2(2q/9)d=(20/9+o(1))qB$; die übrigen Beiträge sind nichtnegativ. Also ist $v_\varnothing>0$ für hinreichend großes $q$. Alle Größen sind ganzzahlig (die Nenner $q$ und 9 teilen die entsprechenden Potenzen in $d$). Das Konto realisiert damit die nullte, ersten, zweiten und dritten Einschlussmomente jeder Dreierorientierung. Durch Inklusion-Exklusion sind auch alle acht exakten lokalen Richtungsset-Häufigkeiten identisch; wie in A2 §1.2 kann pro Orientierung den lokalen Außenpunkten ein externes Richtungsset gemäß diesen Häufigkeiten zugewiesen werden. Das ist eine Verteilungsmarginal-Realisierung, keine simultane Zuordnung zu einem festen globalen Außenpunkt.

### 4.3 Globale Kontenprüfung

**Status: Beweis.** Setze $X=\sum_{i<j}H_{ij}$, $Z=qJd-X$, $P_1=\sum_i L_i$ (hier globaler Kontenbuchstabe, nicht lokaler Profilname), $R=nd-P_1=h(d-L_O)$, $U_3=\sum_{i<j<k}K_{ijk}$ und $G=\sum_{D'}\binom{|D'|-1}{2}v_{D'}$ über $|D'|\ge3$. Es gelten $X+Z=qJd$, $\sum_S X_S=qX$, $\sum_S Z_S=qZ$, $\sum_S T_S=U_3$, $P_1=nd-R$ und die Einzel-/Paar-/Tripelmomente der globalen Anschlussverteilung nach Konstruktion. Der lokale gewichtete Dreifachterm wird wie in A2 durch das zugewiesene Richtungsset realisiert: ein Dreifachanschluss mit globaler Größe $j$ erhält Gewicht $3q/j$; summiert über $\binom j3$ Tripel ist das $q\binom{j-1}2$, somit $\sum_S\widetilde T_S=qG$ und $\widetilde T_S\ge(3q/n)T_S$.

Die globale Identität K4a ergibt sich direkt aus $v_\varnothing=V+X-G-\sum_iA_i$ und lautet

$$(qJ+q+1)d=(q-1)B+v_\varnothing+Z+G+qP_1.$$

Auch die in A2 benutzte Zusatzschranke $Z\ge(q+1)^2R/2$ gilt für hinreichend großes $q$: $Z/(q^3d)\to5/18$, während $(q+1)^2R/(2q^3d)\to1/6$. Die Lochfreiheit aller Profile bedeutet $E=0$. Damit ist auch das additive Konto geprüft, nicht nur seine Flächenbudgets.

**Abgrenzung (Beweis):** Die Konstruktion behauptet keine konsistente konkrete Punktbelegung. Eine solche stärkere Kopplung würde nach B2 §1 bereits eine echte globale Menge ergeben. Das vorliegende Konto verwendet unterschiedliche lokale Belegungen, die in den Flächenkennzahlen und den M3-Verteilungsmarginalen übereinstimmen, und verwendet das Richtungsmengenkonto nur in dessen Verteilungssinn. Zusätzliche konkrete Kopplung von Geraden oder Außenpunkt-Richtungsmengen ist nicht Teil dieses Beweises.

## 5. Entscheidung der Ordnungsfrage

**Status: Beweis.** In jeder Dreierorientierung trägt jeder aktive Typ insgesamt genau $d$ Überschuss, und in jeder gewöhnlichen Dreierorientierung haben alle aktiven Schnitte Profil $P$. Der Anteil gewöhnlicher Dreierorientierungen beträgt

$$\frac{\binom{q-1}{3}}{\binom{q+2}{3}}\longrightarrow1.$$

Wegen $0\le\rho\le3$ in den übrigen Profilen und (P2) folgt $\overline\rho\to7/3$. Insbesondere ist für jedes feste $\lambda>7/3$ (z.B. $5/2$) sogar der Überschussanteil der Schnitte mit $\rho\le\lambda$ gleich $1-o(1)$. Also kann G5 nicht zur verlangten Aussage für alle $\lambda<3$ iterieren. Das ist stärker als das verlangte Gegenkonto mit $\overline\rho\le\lambda_*$; es gilt entlang unbeschränkt vieler $q=3r$ mit ungeradem $r$, auch entlang $q=3^j$ für große $j$. $d=20q^{q-2}$ ist von der verlangten Ordnung. Zur Kontrolle: Auch die tatsächlich im globalen Richtungsmengenkonto gewichtete Defizitquote $(Z+G+qP_1)/(qJd)$ tendiert gegen $7/9$, da die großen Richtungssets von Größe $q-1$ bzw. $q$ insgesamt $K_N\sim2qd/9$ tragen und die Sonder-Richtungsmengen nur untergeordnet beitragen.

Die negative Antwort ist eine Methodengrenze für die konkret definierte Relaxation. Sie widerlegt weder eine mögliche Ordnungsuntergrenze für echte Covering Arrays noch B3. Insbesondere ist die Konstante 20 lediglich eine bequeme Positivitätsreserve des Kontos, keine optimierte Konstante und keine obere Schranke für CAN.

## 6. Prüfpflicht: bekannte Zeugen und echte Mengen

**Status: Beweis (symbolischer Abgleich).** Alle neuen lokalen Aussagen in §1 sind notwendige, aus L1/L2 und Gradbudgets folgende Aussagen oder bedingt auf ausdrücklich reine Profilfamilien. Die neuen lokalen Profile in §2 sind Existenzbeispiele, keine Verbote. Die Zeugen der A2-Tabelle bleiben zugelassen:

| Profil | $k$ | $\rho$ | Abgleich |
|---|---:|---|---|
| S0 | 0 | – | neutral, keine Quotennormierung, F1 nicht auf neutralen Schnitt angewandt |
| S1 | $q-1$ | 2 | mittleres Regime; eine volle H-Fläche, beide L-Rollen mit Geraden-Zweierflächen |
| S2 | $q-2$ | 1 | mittleres Regime, zwei H-Flächen und eine L-Rolle; keine lokale Ausschlussbehauptung |
| S3(q) | $q-1$ | $1+(q-4)/(q(q+2))$ | mittleres Regime; S1–S4 aus B3 bleiben unverändert |
| Muster (6) | $q-1$ | $2-4/q+3/(q+2)$ | mittleres Regime, zwei leichte Rollen mit Permutations-Zweierflächen |
| K2 | $q(q-1)$ | $3q/(q+2)$ | dichter echter Zeuge, liegt asymptotisch außerhalb der neuen Schwelle $5/2$ |

Die Schwellenabschätzung aus §1 gilt erst für hinreichend großes $q$; die endlichen Quotenausnahmen kleiner $q$ (insbesondere S3(3)) sind nicht ausgeschlossen. Für die makroskopischen Grade genügen bei den mittleren Zeugen die jeweiligen vollen oder fast vollen Ebenen; die Aussagen folgen allgemein aus L1 und dem Knotengradbudget.

**K2 (Beweis):** Für die echte Menge mit Koordinatensumme 0 besitzt jede konkrete 2-Fläche $q$ Punkte, beide Projektionen Größe $q$, jeder 3-Schnitt $q^2$ Punkte. F1 ist $q\le q$, F2 ist in jeder Klasse $q\cdot q(q-1)=q^2(q-1)$; im 5-Schnitt ist jede der zehn Budgetsummen $q^3(q-1)$. Die globalen Gleichheiten folgen aus tatsächlicher Partitionierung, wie C-F2. $d=(q-1)B$, nicht die kleine Überschussannahme des neuen Kontos. Es gibt keine Aussage, dass jede echte Menge den speziellen Hilfsplan $M$ besitzen müsse. K2 widerspricht weder dem universellen Gradbudget noch der neuen Existenzkonstruktion.

**C_lin (Beweis anhand der Profilangaben in B3 §4/P1):** Die konkrete Flächenkopplung gilt bei jeder echten Menge, und die signierte Version von F2 bleibt eine Partitionsidentität auch bei Löchern. Bei der vollen Permutationsfläche mit $q-1$ leeren Parallelflächen ist Lochfreiheit verletzt; dort sind F1 und unsere positiven Gewichts- bzw. Quotenaussagen nicht anwendbar. Diagonale Schnitte sind neutral. Damit verbietet keine universelle Aussage dieses Zeugnis. Die gelesene Profilbeschreibung enthält keine konkrete vollständige Punktliste; daher ist dies eine symbolische Prüfung, keine neue Rohdatenrechnung zu C_lin.

Die Fünf-Schnitt-Aussage von B3 ist mit dem Gegenkonto vereinbar: Fast-minimale Schnitte tragen hier für großes $q$ nicht den dominanten Überschuss. Die Messdaten zu $q=4,5$ betreffen kleine echte Arrays, während diese Konstruktion erst für große ungerade Vielfache von 3 als globales Scheinkonto behauptet wird.

## 7. Reproduzierbare exakte Prüfungen

**Status: Beweis (ausgeführte endliche Teilprüfungen, zusätzlich zum allgemeinen symbolischen Beweis).** Der folgende Python-Code prüft die neuen Profiltypen bei $q=9,15,21,27$ anhand der tatsächlichen Punktlisten; er zählt die zusätzlichen Dreiecke und alle Flächentripel, prüft die Geradenlängen und realisiert das globale nichtnegative Richtungsmengenkonto für $q=21,27$. Die Auswertung der globalen Konten benutzt keine vollständige Aufzählung des riesigen Würfels. Die Budgetidentitäten in allen konkreten 4-/5-Schnitten werden allgemein in §3.1 bewiesen; keine bloße Stichprobenannahme. Die endlichen Rechnungen ersetzen nicht die asymptotischen Positivitätsbeweise. Ein anfänglicher größerer Rechenlauf mit unnötig teurer kombinatorischer Momentprüfung wurde wegen Laufzeit abgebrochen; der unten angegebene begrenzte Lauf wurde vollständig ausgeführt. Keine Aussage zu einem rechnerischen Test größerer $q$.

```python
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter

def generic(q):
 r=q//3; D=[u for u in range(q) if u%3]; U=[u for u in D if u%3==1]+[2]
 P={(u,2*u%q) for u in D}|{(u,(2*u+3)%q) for u in U}
 return {(x,(x+u)%q,(x+v)%q) for x in range(q) for u,v in P}

def f(q,x):
 r=q//3
 return 2 if x<r+1 else 0 if x<2*r+1 else 1

def profile(q,s):
 # one special, normal x and y; fixed normal sum s
 H={(u,v) for z,u,v in generic(q) if z==0}
 deg=[Counter(e[i] for e in H) for i in range(2)]
 maps=[]
 for i in range(2):
  p={}
  for a in range(3):
   p.update(zip([x for x in range(q) if deg[i][x]==a],[x for x in range(q) if f(q,(s+x)%q)==a]))
  assert len(p)==q; maps.append(p)
 H={(maps[0][u],maps[1][v]) for u,v in H}
 A=[x for x in range(q) if f(q,(s+x)%q)==0]
 C=[x for x in range(q) if f(q,(s+x)%q)==1]
 E={(x,A[(i+j)%len(A)]) for i,x in enumerate(A) for j in (0,1)}
 # find matching avoiding H among degree-one vertices (cyclic shift suffices or match greedily)
 for j in range(len(C)):
  K={(x,C[(i+j)%len(C)]) for i,x in enumerate(C)}
  if not K&H: break
 else: # general augmenting paths
  mt={}
  def aug(x,seen):
   for y in C:
    if y in seen or (x,y) in H:continue
    seen.add(y)
    if y not in mt or aug(mt[y],seen):mt[y]=x;return True
   return False
  assert all(aug(x,set()) for x in C); K={(x,y) for y,x in mt.items()}
 E|=K; assert len(E)==q-1 and not E&H
 return {(0,u,v) for u,v in H}|{(i,u,v) for i,(u,v) in enumerate(sorted(E),1)}

def two(q,s,t):
 b,c=[x for x in range(q) if x!=t][:2]
 if f(q,s)==2:
  return {(0,0,t),(0,0,b),(1,1,t)}|{(i,i,x) for i,x in zip(range(2,q),[x for x in range(q) if x not in (t,b)])}
 return {(0,0,t),(0,1,b),(1,0,c),(2,2,t)}|{(i,i,x) for i,x in zip(range(3,q),[x for x in range(q) if x not in (t,b,c)])}

def three(q):return {(0,0,1),(0,1,0),(1,0,0)}|{(i,i,i) for i in range(2,q)}
def stats(q,S):
 P=[{tuple(w[j] for j in range(3) if j!=i) for w in S} for i in range(3)]
 k=len(S)-q; T=sum(all(tuple(w[j] for j in range(3) if j!=i) in P[i] for i in range(3)) for w in product(range(q),repeat=3) if w not in S)
 faces=[]
 for i in range(3):
  js=[j for j in range(3) if j!=i]; row=[]
  for a in range(q):
   Q=[w for w in S if w[i]==a]; row.append((len(Q),*(len({w[j] for w in Q}) for j in js)))
  faces.append(row)
 X=sum(a*b-m for row in faces for m,a,b in row)
 assert all(len(p)>=q for p in P) and all(m>=1 for row in faces for m,a,b in row)
 assert all(max(Counter(tuple(w[j] for j in range(3) if j!=i) for w in S).values())<=2 for i in range(3))
 return k,T,X,faces

def accounts(q,C=20):
 n=q+2; h=q-1; B=q**q; d=C*q**(q-2)
 kn=d*F(2*q,9)-d-d//q; k1=d*F(q//3-1,q); k3=d
 hn=d*F(4*q,9)-d-d//q; hs=2*d*F(2*q//3-1,q); hss=2*d
 ln=d*F(2*q//3-1,q); ls=d
 an=(q-1)*B+q*ln-d; ass=(q-1)*B+q*ls-d
 D={tuple(range(h)):kn-3*k1}
 for j in range(h,n):D[tuple(range(h))+(j,)]=k1
 D[tuple(range(h,n))]=k3
 for i,j in combinations(range(n),2):
  H=hn if j<h else hs if i<h else hss
  D[i,j]=H-sum(v for a,v in D.items() if i in a and j in a)
 for i in range(n):D[i,]=(an if i<h else ass)-sum(v for a,v in D.items() if i in a)
 D[()]=(q*q-1)*B-d-sum(D.values())
 assert all(v>=0 and v.denominator==1 for v in D.values())
 for i,j,k in combinations(range(n),3):
  exp=kn if k<h else k1 if j<h else 0 if i<h else k3
  assert sum(v for a,v in D.items() if {i,j,k}<=set(a))==exp
 X=F(h*(h-1),2)*hn+3*h*hs+3*hss
 Z=q*(n*(n-1)//2)*d-X; R=h*(d-ln)
 assert Z>=F((q+1)**2,2)*R
 Ttot=F(h*(h-1)*(h-2),6)*kn+3*F(h*(h-1),2)*k1+k3
 rho=3-(q*X-3*F(q,n)*Ttot)/(q*F(n*(n-1)*(n-2),6)*d) # wait qX: sum X_S=qX; yes
 return float(rho),float(D[()]/(q*B)), float(D[tuple(range(h))]/d)

for q in (9,15,21,27):
 k,T,X,faces=stats(q,generic(q)); assert k==q*q and T==2*q**3//9-q*q-q
 assert all((m,a,b)==(q+1,2*q//3,2*q//3) for row in faces for m,a,b in row)
 for s in (0,q//3+1,2*q//3+1):
  k,T,X,faces=stats(q,profile(q,s)); assert (k,T)==(q,q//3-1)
  assert faces[0][0]==(q+1,2*q//3,2*q//3)
  for i in (1,2):
   assert faces[i]==[(2,1 if f(q,(s+x)%q)==2 else 2,2) for x in range(q)]
  k,T,X,faces=stats(q,two(q,s,0)); assert (k,T)==(1,0)
  assert faces[0][0]==faces[1][0]==(2,1 if f(q,s)==2 else 2,2)
  assert faces[2][0]==(2,2,2)
 k,T,X,faces=stats(q,three(q)); assert (k,T)==(1,1) and all(row[0]==(2,2,2) for row in faces)
 print('local',q,'OK')
for q in (21,27):print('account',q,accounts(q))
```

Tatsächliche Ausgabe des abgeschlossenen Laufs (`account`: q, rho-Mittel, leerer Rest normiert durch qB, Häufigkeit der Richtungsmenge O normiert durch d; nur die Darstellung ist in Gleitkommazahlen, die Tests nutzen rationale Arithmetik):

```text
local 9 OK
local 15 OK
local 21 OK
local 27 OK
account 21 (2.3816701796718, 0.5969734832708594, 2.761904761904762)
account 27 (2.3699149482608326, 0.7238470498136199, 4.074074074074074)
```

## 8. Abbruch und Übergabe

**Status: Beweis zur unabhängigen Gegenlese.** Ein Durchgang abgeschlossen. Teilfrage 1 ist grob nach Überschussregimen und makroskopischen Ebenen beantwortet; eine vollständige Klassifikation mittlerer Profile ist nicht behauptet. Teilfrage 2 ist durch das dichte Profil und das globale Gegenkonto negativ entschieden. Prüfpriorität für die Gegenlese: (i) Isomorphietyp der gewöhnlichen Ebenengraphen; (ii) exakte Übereinstimmung der Sonderprojektionen bei den Übergängen 0/1/2/3 Sonderachsen, insbesondere $f(s+u)$; (iii) Gültigkeit der Verteilungsmarginalen im exakt gemeinten M3+-Rahmen; (iv) Nichtnegativität und gerichtete Momentrealisierung in §4.2. Keine weitere Konstante optimiert, keine echte Arraykonstruktion behauptet.

**Nein: Das M3+-Konto hat $d=20q^{q-2}$ und $\overline\rho\to7/3$, also beispielsweise $\lambda_*=5/2<3$ für alle hinreichend großen ungeraden Vielfachen von 3.**
