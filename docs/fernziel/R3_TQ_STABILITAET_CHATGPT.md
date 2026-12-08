# R3-TQ-STABILITÄT (B3) — Quantitative Stabilität und gewichtete Fünf-Schnitt-Obstruktion

**Arbeitsstand: Beweis zur unabhängigen Gegenlese, beide Teilfragen entschieden; keine Repo-Statusänderung.**

**Ergebnis (Beweis):** Eine Konstante über 3 folgt bereits in M3+. Mit bewusst groben, expliziten Konstanten erhält man

$$\boxed{\Delta(q,q+2,q)\ge (3+10^{-18})q^{q-2}\qquad(q\ge 10^{63}).}$$

Die Schwelle und der Gewinn sind nicht optimiert. Der Beweis benötigt keine Annahme $d=O(q^{q-2})$ und keine Dichteabschätzung im gesamten Würfel. Er verstärkt die Fünf-Schnitt-Obstruktion F5 aus B2 zu einer **überschussgewichteten** Obstruktion: In jedem nichtneutralen 5-Schnitt muss ein fester Anteil des lokalen Überschusses aus nicht fast-minimalen 3-Schnitten stammen. Die neue Kopplung verwendet nur die Größen $m_F$ der gemeinsamen Flächen; insbesondere keine exakte globale Punktmengenkopplung. Das Resultat ist asymptotischer Natur und verbessert keine der kleinen Tabellenzellen.

## 0. Lesebasis und Rahmen

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`d22f0c583829f513c3af2e47ee9291c40ad6c494`](https://github.com/Justus42/covering-arrays-theory/commit/d22f0c583829f513c3af2e47ee9291c40ad6c494), Merge PR #270. Alle vier zunächst von `main` gelesenen Dateien wurden anhand der Blob-SHAs gegen diesen Commit abgeglichen:

| Datei unter `docs/fernziel/` | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_STABILITAET.md` | vollständig | `ce58aeba0d1c31f4b0aad222ac750449ecd0fd38` |
| `R3_TQ_M3_ABSCHLUSS_CHATGPT.md` (A2) | vollständig | `88f3c8c79edde7dd226136671d78d8014a1ccce3` |
| `R3_TQ_FLAECHENTREU_CHATGPT.md` (B2) | vollständig | `dd64c95c69e0554b1207743eef4d21994deadf66` |
| `R3_TQ_A2B2_ABNAHME_CLAUDE.md` | vollständig | `0d72a92286855b90b70cbc7351336e7e0bbbf112` |

Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung der parallelen Rechnung zum exakten $\rho_q$. Im Folgenden sind alle lokalen Schnitte lochfrei; M3+ im Sinn von B2 §1. Es genügt die dort definierte Kopplung der Flächengrößen (sogar ohne die beiden Projektionsgrößen). Globale Kontenidentitäten sind die aus A2/B2. Bei echten Arrays kann man sich auf Mengen beschränken, da das Entfernen doppelter Zeilen die Überdeckung nicht ändert.

## 1. Teilfrage 1: quantitatives Stabilitätslemma

### S1. Aussage

**Status: Beweis.** Setze $n=q+2$. Für einen lochfreien 3-Schnitt $S\subseteq[q]^3$ mit $|S|=q+k$, $k>0$, schreibe wie in A2

$$X_S=3qk-Z_S,\quad W_S=X_S-3T_S,\quad \rho(S)=\frac{Z_S+(3q/n)T_S}{qk}.$$

Es seien $\varepsilon>0$, $\rho(S)\le1+\varepsilon$ und

$$u=\varepsilon+100q^{-1/3}\le10^{-6},\qquad \tau=\sqrt u,\qquad \delta_q=8\tau.$$

Dann gilt:

1. $(1-2u)q\le k\le(1+2u)q$.
2. In genau zwei verschiedenen Ebenenklassen existiert je eine ausgezeichnete Ebene, deren beide Projektionsgrößen mindestens $(1-\tau)q$ betragen. Ihre Größe $m_F$ liegt somit mindestens bei $(1-\tau)q$ und höchstens bei $k+1$.
3. In jeder dieser beiden Klassen ist der **gesamte** verbleibende Überschuss (außerhalb der ausgezeichneten Ebene) höchstens $(\tau+3u)q$.
4. In der dritten Klasse liegen mindestens $(1-\delta_q)q$ Ebenen mit $(m_F,a_F,b_F)=(2,2,2)$. Diese Klasse ist eindeutig bestimmt; sie heißt L-Rolle. Die beiden anderen Klassen heißen H-Rollen. In einer H-Klasse liegen höchstens $\delta_q q$ Zweierflächen, denn die ausgezeichnete Ebene ist keine Zweierfläche, und die übrigen Überschüsse sind wie in 3 beschränkt.
5. $3T_S\le u qk$.

Damit ist insbesondere die verlangte Fassung mit

$$\delta(\varepsilon)=8\sqrt{2\varepsilon},\qquad q\ge(100/\varepsilon)^3,\quad 0<\varepsilon\le 5\cdot10^{-7}$$

bewiesen. Alle Aussagen 1–4 gelten mit diesem $\delta$ anstelle von $\delta_q$, wo eine gröbere Schranke genügt. Die L-Rolle ist eindeutig, da die beiden H-Klassen höchstens $\delta_q q$ Zweierflächen besitzen und $\delta_q<1/2$.

### S2. Konzentration von k

**Status: Beweis.** Wegen $0\le T_S\le qk$ (A2 §1.1) folgt

$$W_S=3qk-\rho(S)qk-\frac6nT_S\ge (2-\varepsilon-6/q)qk.\tag{S2a}$$

L1 und L2 aus A2 geben zunächst $q/2\le k\le4q$: Aus L1 folgt $k+1\ge(2-\varepsilon-6/q)q/3$, aus L2 folgt $(1/2-\varepsilon-6/q)k\le3q/2$. Unter der hier vorausgesetzten Kleinheit von $u$ (insbesondere ist $q$ groß) implizieren diese beiden Aussagen die genannten Grenzen.

Wähle nun $L=\lceil q^{2/3}\rceil$, $h=\min(q,k+1)$ und $H$ wie in L3. Nach L3/L4 ist

$$\frac{X_S}{qk}\le \frac{h(q+k)}{qk}+\frac{3L}{q}+\frac{9k}{2L^2}\le \frac{h(q+k)}{qk}+24q^{-1/3}.\tag{S2b}$$

Hier benutzen wir $k\le4q$, $3L/q\le3q^{-1/3}+3/q$ und $18q/L^2\le18q^{-1/3}$. Da $X_S\ge W_S$, ergibt sich $h(q+k)/(qk)\ge2-u$.

Für $k\ge q$ ist diese mittlere Größe $1+q/k$, also $k\le q/(1-u)\le(1+2u)q$. Für $k<q$ gilt dagegen

$$\frac{h(q+k)}{qk}\le1+k/q+1/k+1/q\le1+k/q+3/q,$$

also $k\ge(1-u-3/q)q\ge(1-2u)q$. Damit ist S1.1 bewiesen.

### S3. Stabilität der Gleichheit in L4

**Status: Beweis.** Benutze den tripartiten Projektionsgraphen aus A2 §2.1. Ein Knoten $v$ steht für eine Ebene, $a_v,b_v$ sind seine beiden Grade, $m_v$ seine Zeilenzahl. Die hohen Knoten sind diejenigen mit beiden Graden größer als $L$. Setze

$$D=\sum_{v\text{ hoch}}(a_v+b_v),\qquad P=\sum_{v\text{ hoch}}a_vb_v.$$

Der Hoch-Niedrig-Kantenbeweis aus L4 ergibt (verschiedene Kanten, nicht Multiplizitäten)

$$D\le2(q+k)+H(H-1)\le (4+6u)q.\tag{S3a}$$

Tatsächlich ist $H\le3k/L\le12q/L$ und somit $H(H-1)/q\le144q^{-1/3}\le2u$, während $2(q+k)\le(4+4u)q$.

Die niedrigen Knoten tragen höchstens $3Lk$ zu $X_S$ bei. Daher

$$P\ge X_S-3Lk\ge(2-u)qk\ge(2-5u)q^2.\tag{S3b}$$

Weil $ab\le q(a+b)/2$, folgt zugleich $D\ge(4-10u)q$. Die gesamte Abweichung von Gleichheit in diesem Schritt ist

$$0\le\sum_{v\text{ hoch}}\left[\frac q2(a_v+b_v)-a_vb_v\right]\le8u q^2.\tag{S3c}$$

Nenne einen hohen Knoten *stark*, falls $\min(a_v,b_v)\ge(1-\tau)q$. Für einen nichtstarken hohen Knoten gilt durch Monotonie von $ab/(a+b)$ in beiden Variablen

$$\frac{ab}{a+b}\le\frac{1-\tau}{2-\tau}q\le\frac q2(1-\tau/2).$$

Sein Summand in S3c ist daher mindestens $\tau q(a+b)/4$. Die Summe der Grade aller nichtstarken hohen Knoten ist höchstens $32\tau q$. Für die starken Knoten verbleibt mindestens $(4-10u-32\tau)q>2q$. Da jeder Knoten höchstens $2q$ Grade beiträgt, existieren mindestens zwei starke Knoten. Drei starke Knoten würden bereits $6(1-\tau)q>(4+6u)q$ beitragen, Widerspruch zu S3a. Also existieren **genau zwei**. (Jeder Knoten mit beiden Graden mindestens $(1-\tau)q$ ist hier hoch, da $L<(1-\tau)q$.)

Diese beiden Ebenen können nicht derselben Klasse angehören: In einer Klasse ist $\sum_F(m_F-1)=k$; zwei solche Ebenen würden mindestens $2((1-\tau)q-1)>(1+2u)q$ an Überschuss erfordern. Für jede der zwei H-Klassen gilt nun

$$\sum_{F\ne F_*}(m_F-1)=k-(m_{F_*}-1)\le (2u+\tau)q+1\le(\tau+3u)q.\tag{S3d}$$

Die ausgezeichnete Ebene ist fast eine partielle Permutation: Sie hat beide Projektionen fast voll und $m_F\le k+1\le(1+2u)q+1$. Insbesondere kann man durch Löschen von höchstens $(m_F-a_F)+(m_F-b_F)$ Punkten eine partielle Permutation daraus machen (erst Mehrfachbelegung in der ersten Projektion, dann in der zweiten löschen). Die übrigen Punktezahl ist mindestens $a_F+b_F-m_F\ge(1-2\tau-2u)q-1$. Diese Zusatzbeobachtung wird für die Kopplung nicht benötigt.

### S4. Die dritte Rolle und Dreifachanschlüsse

**Status: Beweis.** Nach Umbenennung der Achsen seien die beiden starken Ebenen $x=x_*$ und $y=y_*$. Beide sehen mindestens $(1-\tau)q$ verschiedene $z$-Werte; ihre $z$-Projektionen haben mindestens $(1-2\tau)q$ gemeinsame Werte.

Die Zahl der $z$-Werte mit einem Schnittpunkt $(x_*,y_*,z)\in S$ ist höchstens

$$m_{x_*}-|\pi_y(S\cap\{x=x_*\})|+1\le(\tau+2u)q+2\le(\tau+4u)q.$$

Dies ist die einfache Schranke für die maximale Multiplizität eines Projektionswerts. Entferne diese $z$-Werte aus dem gemeinsamen Projektionsbereich. Es verbleibt eine Menge $I$ von mindestens $(1-3\tau-4u)q$ Werten, bei denen die $z$-Ebene mindestens zwei Punkte enthält: einen mit $x=x_*,y\ne y_*$ und einen mit $y=y_*,x\ne x_*$. Beide Projektionen unterscheiden diese Punkte.

In der $z$-Klasse ist $\sum_F(m_F-1)=k\le(1+2u)q$. Die Anzahl der Werte aus $I$ mit $m_F\ge3$ ist daher höchstens $k-|I|\le(3\tau+6u)q$. Damit bleiben mindestens

$$|I|-(k-|I|)\ge(1-6\tau-10u)q\ge(1-8\tau)q\tag{S4a}$$

exakte Zweierflächen, in beiden Projektionen verschieden. Zusammen mit S3d beweist dies S1.4.

Für die Dreifachanschlüsse gilt aus S2b und $h(q+k)/(qk)\le2+3/q$ die Abschätzung $X_S/(qk)\le2+27q^{-1/3}$. Mit S2a folgt

$$3T_S=X_S-W_S\le(\varepsilon+33q^{-1/3})qk\le u qk.\tag{S4b}$$

**Einordnung von $T>0$ (Beweis):** Für die benötigte grobe Stabilität gibt es keinen getrennt zu behandelnden Typ mit anderer Rollenstruktur. Sowohl $S_2$ als auch $S_3(q)$ erfüllen dieselbe Struktur. Letzterer hat $T=q-1$, zwei volle H-Ebenen, die sich in einem Punkt schneiden, und $q-1$ Zweierflächen in der L-Klasse. S4 entfernt gerade solche Schnittpunktwerte, ohne $T=0$ vorauszusetzen. S4b schließt weder $T=O(q)$ noch andere subquadratische Dreifachanschlusszahlen aus. Eine exakte Klassifikation aller endlichen fast-minimalen Profile wird nicht behauptet und ist für Teilfrage 2 entbehrlich.

## 2. Teilfrage 2: gewichtete Fortpflanzung

### G0. Wahl der Konstanten und Terminologie

**Status: Beweis.** Fixiere fortan

$$\varepsilon=10^{-11},\quad \delta=10^{-4},\quad \beta=10^{-4},\quad c_5=\beta/100=10^{-6},\quad \kappa=c_5/10=10^{-7}.$$

Für $q\ge10^{39}=(100/\varepsilon)^3$ ist $\delta_q\le8\sqrt{2\varepsilon}<\delta$. Ein aktiver Schnitt heißt *gut*, falls $\rho(S)\le1+\varepsilon$, andernfalls *schlecht*. Ein neutraler Schnitt ($k=0$) zählt zu keiner der beiden Klassen. Die guten Schnitte haben nach S1:

- $(1-\delta)q\le k\le(1+\delta)q$;
- genau eine L-Rolle mit mindestens $(1-\delta)q$ Zweierflächen;
- in jeder H-Rolle höchstens $\delta q$ Zweierflächen.

Für die folgenden Argumente ist nur die Größe 2 relevant, nicht die Lage der zwei Punkte. Der schlechte Überschuss ist stets die Summe der $k$ über schlechte Schnitte, nicht deren Anzahl.

### G1. Ein zuverlässiger 4-Schnitt ist fast voll gut besetzt

**Status: Beweis.** Betrachte einen beliebigen 4-Schnitt $W$ mit vier freien Achsen. Verwende den vierpartiten Graphen F1 aus B2, Klassen $i$ von $q$ Knoten (3-Schnitte $S_i(v)$), Kanten nach gemeinsamer Nichtsingleton-Fläche. Durch F2 beträgt der Überschuss in jeder Klasse gleich viel, nämlich $K=K(W)$. Schreibe $b_i$ für den schlechten Überschuss der Klasse, $b(W)=\sum_i b_i$, und $g_i$ für die Anzahl guter Knoten. Nenne $W$ *zuverlässig*, falls

$$K>0,\qquad b(W)\le\beta K.$$

In einem zuverlässigen $W$ gilt für jede Klasse

$$\frac{(1-\beta)K}{(1+\delta)q}\le g_i\le\frac{K}{(1-\delta)q}.\tag{G1a}$$

Insbesondere existieren gute Knoten. Für $i\ne j$ sei $g_{ij}$ die Anzahl guter Knoten in Klasse $i$, deren L-Richtung zu Klasse $j$ führt. Also $\sum_{j\ne i}g_{ij}=g_i$. Fixiere eine Klasse $i$ und wähle $j$ mit $g_{ij}\ge g_i/3>0$.

Zähle alle Kanten der Größe 2 von diesen $g_{ij}$ guten Knoten in Klasse $i$ zur Klasse $j$. Es gibt mindestens $(1-\delta)qg_{ij}$. Jede Kante endet an einem aktiven Knoten. An schlechten Endpunkten in Klasse $j$ können insgesamt höchstens $b_j$ solcher Kanten ankommen: In der zu $i$ gehörigen Ebenenklasse jedes solchen Endpunkts ist die Summe von $m_F-1$ genau $k$, jede Zweierfläche verbraucht eine Einheit. An guten Endpunkten können höchstens $g_{ij}g_j$ Kanten ankommen (einfacher Graph). Folglich

$$[(1-\delta)q-g_j]g_{ij}\le b_j\le\beta K.$$

Mit G1a folgt

$$g_j\ge\left(1-\delta-\frac{3\beta(1+\delta)}{1-\beta}\right)q\ge(1-\delta-4\beta)q.\tag{G1b}$$

Also ist $K\ge (1-\delta)qg_j\ge(1-\delta)(1-\delta-4\beta)q^2$. Wieder G1a liefert $g_i\ge0.99q$ für **alle** vier Klassen. Außerdem $K\le(1+\delta)q^2+\beta K$ (in jeder Klasse höchstens $q$ gute Knoten). Insgesamt

$$\boxed{0.99q^2\le K\le1.001q^2,\qquad g_i\ge0.99q\quad(\text{alle }i).}\tag{G1c}$$

Dieser Schritt ist die gewichtete Alternative zu F3: Statt einer exakten Regularität der L-Kanten wird nur das schlechte Überschussbudget belastet. Auch viele schlechte Schnitte mit kleinem $k$ sind vollständig erfasst; ihr Beitrag zur obigen Kantenbilanz ist höchstens ihre Überschusssumme.

### G2. Robuste L-Paarung in einem zuverlässigen 4-Schnitt

**Status: Beweis.** Im gleichen Graphen unterteile die Endpunkte in Klasse $j$ weiter. Die Kanten der Größe 2 von den $g_{ij}$ Knoten können enden:

- an schlechten Knoten: höchstens $b_j\le\beta K$ Kanten;
- an guten Knoten mit H-Richtung zu $i$: insgesamt höchstens $\delta qg_j\le\delta q^2$ Kanten, wegen S1.3/4;
- an guten Knoten mit L-Richtung zu $i$: höchstens $g_{ij}g_{ji}$ Kanten.

Die drei Gruppen sind disjunkt; neutrale Knoten können keine solche Kante tragen. Somit gilt für jedes Paar $i,j$

$$\boxed{g_{ij}[(1-\delta)q-g_{ji}]\le(\delta+2\beta)q^2.}\tag{G2a}$$

Hier wurde nur $K\le2q^2$ aus G1c benutzt. Wähle wie zuvor zu jeder Klasse $i$ ein $j$ mit $g_{ij}\ge g_i/3\ge0.33q>q/4$. Dann ergibt G2a

$$g_{ji}\ge[1-\delta-4(\delta+2\beta)]q>0.99q.$$

Mit G2a in umgekehrter Richtung folgt (da $g_{ji}>q/2$)

$$g_{ij}\ge[1-\delta-2(\delta+2\beta)]q>0.99q.$$

In einer Klasse können keine zwei verschiedenen $j$ diese Eigenschaft besitzen, da die L-Rollenmengen disjunkt sind und es nur $q$ Knoten gibt. Somit definiert die dominante L-Richtung eine reziproke, fixpunktfreie Zuordnung auf den vier Achsen, also eine perfekte Paarung. Für jede Klasse sind mindestens $0.99q$ ihrer $q$ Knoten gut und besitzen diese dominante L-Richtung. Es werden nicht alle Knoten als gut oder dominant vorausgesetzt.

### G3. Überschussbudget in einem 5-Schnitt und gewichtetes Produktargument

**Status: Beweis.** Fixiere einen 5-Schnitt $V$ mit freien Achsenmenge $I$ der Größe 5. Für jede Dreierorientierung $T\subset I$ zerfällt er in $q^2$ 3-Schnitte. Deren Überschusssumme ist unabhängig von $T$; bezeichne sie mit $K_5$. Für eine echte Menge ist dies unmittelbar $|A\cap V|-q^3$. Für M3+ folgt es aus F2: Zwei Dreierorientierungen, die eine Achse austauschen, liegen gemeinsam in einer Viererorientierung. Summiere F2 über die $q$ Werte der fünften Achse. Der Graph auf den zehn Dreierorientierungen mit solchen Austauschen ist zusammenhängend. Damit gilt die Gleichheit für alle Orientierungen ohne vorausgesetzte globale Punktmenge.

Schreibe $b_5$ für die Summe des schlechten Überschusses in allen zehn Dreierorientierungen in $V$. Die gesamte Überschusssumme dort ist $10K_5$.

Wir beweisen:

$$\boxed{K_5>0\ \Longrightarrow\ b_5>c_5K_5.}\tag{G3}$$

Angenommen dagegen $K_5>0$ und $b_5\le c_5K_5$. Fixiere $x\in I$. Die $q$ parallelen 4-Schnitte $W_x(v)$, $v\in[q]$, besitzen insgesamt $\sum_v K(W_x(v))=K_5$, denn sie partitionieren jede der vier darin enthaltenen Dreierorientierungen. Ebenso gilt $\sum_v b(W_x(v))\le b_5$: Es ist gerade der schlechte Überschuss dieser vier Dreierorientierungen. (Die anderen sechs kommen nicht vor.)

Sei $R_x\subseteq[q]$ die Menge der Werte $v$, bei denen $W_x(v)$ zuverlässig ist. Die unzuverlässigen 4-Schnitte mit positivem $K(W)$ haben $b(W)>\beta K(W)$; die neutralen haben $K(W)=0$. Daher

$$\sum_{v\notin R_x}K(W_x(v))\le b_5/\beta\le K_5/100.\tag{G3a}$$

Aus G1c und der Summenidentität folgt

$$0.99q^2 |R_x|\le K_5,\qquad 1.001q^2 |R_x|\ge0.99 K_5.\tag{G3b}$$

Wähle zwei verschiedene Achsen $x,y\in I$ und die Dreierorientierung $T=I\setminus\{x,y\}$. Ihre Schnitte bilden ein $q\times q$-Gitter mit Parametern $(v,w)$. Ihr Gesamtüberschuss beträgt $K_5$. Höchstens $K_5/100$ davon liegt außerhalb der zuverlässigen $x$-Werte, ebenso höchstens $K_5/100$ außerhalb der zuverlässigen $y$-Werte (G3a). Höchstens $b_5\le10^{-6}K_5$ ist schlecht. Somit liegt mindestens $0.97K_5$ Überschuss in **guten** Schnitten mit $(v,w)\in R_x\times R_y$. Jeder dieser Schnitte hat $k\le(1+\delta)q$. Es folgt

$$0.97K_5\le (1+\delta)q|R_x||R_y|\le\frac{(1+\delta)qK_5^2}{0.99^2q^4}.$$

Da $K_5>0$, erhält man

$$K_5\ge\frac{0.97\cdot0.99^2}{1+\delta}q^3\ge0.95q^3.\tag{G3c}$$

Wieder mit G3b folgt **für jede der fünf Achsen**

$$|R_x|\ge \frac{0.99\cdot0.95}{1.001}q\ge0.93q.\tag{G3d}$$

Dies ist das gewichtete Produktargument in zwei Parameterdimensionen: Wenig schlechter Überschuss erzwingt hohe Dichte zuverlässiger 4-Schnitte. Anders als F4 wird keine genaue Rollenregularität auf allen äußeren Koordinatengeraden benötigt. Der kleine globale Überschuss aus dem Zählhinweis des Auftrags ist hier nicht erforderlich.

### G4. Fünf robuste Paarungen sind unvereinbar

**Status: Beweis.** Unter der Widerspruchsannahme aus G3 wähle einen gleichverteilten Würfelpunkt $p\in[q]^5$ (nicht notwendig belegt). Für jede Achse $x$ ist $W_x(p_x)$ mit Wahrscheinlichkeit mindestens $0.93$ zuverlässig (G3d). Ist dieser 4-Schnitt zuverlässig, dann ist für jede weitere Achse $y\ne x$ sein Knoten mit festem Wert $p_y$ mit bedingter Wahrscheinlichkeit mindestens $0.99$ gut und besitzt die dominante L-Richtung der Paarung G2. Dies folgt, weil bei festem $p_x$ der Wert $p_y$ gleichverteilt bleibt. Eine Unabhängigkeitsannahme über verschiedene Schnitte ist nicht nötig.

Mit der Vereinigungsabschätzung ist die Wahrscheinlichkeit, dass eine der fünf Zuverlässigkeitsbedingungen oder eine der zwanzig gerichteten Dominanzbedingungen fehlschlägt (letztere jeweils nur bei zuverlässigem 4-Schnitt betrachtet), höchstens

$$5\cdot0.07+20\cdot0.01=0.55<1.$$

Also existiert ein Punkt $p$, bei dem alle fünf 4-Schnitte zuverlässig und sämtliche zwanzig Knoten in den jeweiligen 4-Schnitten gut und dominant gepaart sind. Jeder der zehn 3-Schnitte durch $p$ ist daher gut und besitzt eine intrinsische, eindeutige L-Rolle, gleichgültig in welchem der zwei ihn enthaltenden 4-Schnitte wir ihn betrachten. Die Punktbelegung wird hierfür nicht benutzt.

Für jedes Tripel $T\subset I$ sei $j(T)\in T$ seine L-Rolle, $e(T)=T\setminus\{j(T)\}$ das zugehörige H-Paar. In einer Vierermenge $\{a,b,c,d\}$ sind

$$e(\{a,b,c\})=\{a,b\}\quad\Longleftrightarrow\quad c\text{ und }d\text{ sind gepaart}\quad\Longleftrightarrow\quad e(\{a,b,d\})=\{a,b\}.$$

Denn im 4-Schnitt ist die L-Richtung des Knotens der ausgelassenen Achse gerade dessen Partner in G2. Damit ist für ein Paar $\{a,b\}$ unter allen drei möglichen Ergänzungen zu einem Tripel auf fünf Achsen unabhängig von der Ergänzung, ob es als H-Paar gewählt ist. Zeichne genau die gewählten Paare als Kanten eines Graphen auf $I$. Jedes Tripel hat genau eine Kante. Zwei inzidente Kanten würden in einem Tripel liegen und sind deshalb unmöglich. Der Graph ist eine Paarung. Jede Paarung auf fünf Knoten hat aber eine unabhängige Dreiermenge (wähle höchstens einen Knoten pro Kante und gegebenenfalls einen isolierten). Widerspruch.

Damit ist G3 bewiesen. Diese Schlussfigur ist F5 aus B2, nun unter einer **gewichteten** und nicht einer reinen Profilhypothese.

### G5. Globale Überschussquote der schlechten Schnitte

**Status: Beweis.** Sei $d=N-B>0$ mit $B=q^q$. Schreibe $D_{\rm bad}$ für die Summe von $k(S)$ über alle schlechten 3-Schnitte aller $\binom n3$ Orientierungen. In jeder Dreierorientierung ist die Gesamtsumme von $k$ gleich $d$ (A2). Für jede Fünferorientierung ist die Summe ihrer $K_5$ über alle konkreten 5-Schnitte ebenfalls $d$: Wähle eine darin enthaltene Dreierorientierung und benutze die Partition ihrer Schnitte. Jeder konkrete 3-Schnitt kommt in genau $\binom{n-3}{2}$ konkreten 5-Schnitten vor, einen für jedes Paar zusätzlicher freier Achsen; die äußeren festen Werte sind jeweils erzwungen.

Summiere G3 (für $K_5=0$ ist $b_5=0$):

$$\binom{n-3}{2}D_{\rm bad}\ge c_5\binom n5 d.$$

Wegen $10\binom n5=\binom n3\binom{n-3}{2}$ folgt

$$\boxed{\frac{D_{\rm bad}}{\binom n3 d}\ge \frac{c_5}{10}=\kappa=10^{-7}.}\tag{G5}$$

Also tragen die Schnitte mit $\rho\le1+\varepsilon$ höchstens den Anteil $1-\kappa$ am Überschuss **in der gewichteten Gesamtheit über alle Orientierungen**. Es ist nicht behauptet, dass jede einzelne Orientierung diesen Anteil einhält; für die verlangte globale Defizitquote genügt G5. Die Aussage ist für M3+ hergeleitet, nicht nur für echte Mengen, und setzt keinen kleinen Wert von $d$ voraus.

## 3. Globale Konstante und explizite Schwelle

**Status: Beweis.** Die uniforme Untergrenze L6 aus A2 impliziert für $q\ge6$ und jeden aktiven Schnitt

$$\rho(S)\ge1-e_q,\qquad e_q=\tfrac{33}{2}q^{-1/3}+8/q.$$

Denn $q/(q+2)=1-2/(q+2)$ und der Verlust aus der Multiplikation ist höchstens $2/q$. Nach G5 haben mindestens $\kappa$ des Überschusses $\rho>1+\varepsilon$, also ist das überschussgewichtete Mittel

$$\overline\rho=\frac{\sum_S k(S)\rho(S)}{\binom n3 d}\ge1+\kappa\varepsilon-e_q.$$

A2 §1.4 liefert auch in M3+ die untere Abschätzung der globalen Quote durch $\overline\rho/3$: $\sum_S Z_S=qZ$, $\sum_S\widetilde T_S=qG$ und $\widetilde T_S\ge(3q/n)T_S$. Der Term $P_1$ ist nichtnegativ. Also

$$\boxed{\gamma=\frac{Z+G+qP_1}{qJd}\ge\frac13+\frac{10^{-18}}3-\frac{e_q}3.}\tag{C1}$$

Hier ist $J=\binom n2$. Dies ergibt die im Auftrag verlangte Form mit $\eta'=10^{-18}/3$ **asymptotisch** (mit explizitem Fehler). Für eine strikt endliche Fassung setze $a=\kappa\varepsilon=10^{-18}$ und $q\ge Q=10^{63}$. Dann ist $e_q\le a/4$ und deshalb $\gamma\ge1/3+a/4$.

Die globale Identität K4a, in A2 §1.2/§2.3 enthalten, lautet

$$(qJ+q+1)d=(q-1)B+H_0+Z+G+qP_1.$$

Hier ist $H_0\ge0$ die globale Zahl unüberdeckter Außenpunkte. Für echte Arrays wie auch zulässige M3+-Konten folgt aus der vorigen unteren Grenze

$$d\ge\frac{(q-1)B}{qJ(2/3-a/4)+q+1}.$$

Der Nenner ist positiv. Teilt man durch $B/q^2=q^{q-2}$ und normiert den Nenner mit $q^3$, so erhält man

$$\frac{d}{B/q^2}\ge\frac{1-1/q}{(1+3/q+2/q^2)(1/3-a/8)+(q+1)/q^3}\ge\frac{1-1/q}{1/3-a/8+3/q}.\tag{C2}$$

Für $q\ge Q$ gilt $13/q\le a/24$, und

$$(3+a)(1/3-a/8+3/q)\le1-a/24+12/q\le1-1/q.$$

Damit folgt die oben angegebene endliche Aussage $d\ge (3+10^{-18})q^{q-2}$ für $q\ge10^{63}$, also insbesondere die geforderte asymptotische Form mit $\eta=10^{-18}$. Direkt aus C1 wäre der asymptotische Leitkoeffizient $3/(1-a/2)$ ableitbar; die explizite endliche Fassung wurde etwas schwächer gewählt. Eine Optimierung von $\eta$, $\varepsilon$, den Dichteverlusten oder der Schwelle ist nicht Gegenstand dieses Durchgangs.

## 4. Prüfpflicht

### P1. Lokale Zeugen und Stabilitätsbereich

**Status: Beweis (symbolischer Abgleich und exakte Nachzählung, §5).** $Q_1=q-1$ bezeichne hier zur Vermeidung einer Verwechslung mit der endlichen Schwelle die Zahl $q-1$. Die Muster stammen aus A2 §3/4 und B2 §5:

| Profil | $k$ | $\rho$ | größte Ebenengröße je Klasse (bis auf Permutation) | Zahl der (2,2,2)-Flächen je Klasse |
|---|---:|---|---|---|
| $S_2$ | $q-2$ | $1$ | $(q-1,q-1,2)$ | $(0,0,q-2)$ |
| $S_3(q)$ | $q-1$ | $1+(q-4)/(q(q+2))$ | $(q,q,2)$ | $(0,0,q-1)$ |
| $S_1$ | $Q_1$ | $2$ | $(q,2,2)$ | $(0,0,0)$ |
| Muster (6) | $Q_1$ | $2-4/q+3/(q+2)$ | $(q,2,2)$ | $(0,Q_1,Q_1)$ |
| K2 | $qQ_1$ | $3q/(q+2)$ | $(q,q,q)$ | $(0,0,0)$ für $q\ge3$ |

Die Tabelle verwendet $q\ge4$; bei $q=3$ ist die Trennung der Größen für $S_2$ nicht anwendbar, und die Stabilitätsschwelle ist ohnehin nicht erfüllt. Für $S_2$ und $S_3(q)$ gelten sämtliche Strukturfolgen von S1 für großes $q$, bei $S_3(q)$ zusätzlich $T=Q_1$; S4b ist erfüllt, da $u\ge100q^{-1/3}$ und $3T/(qk)=3/q$. Beide sind also ausdrücklich zugelassene lokale gute Profile. Bei $S_1$ und (6) geht $\rho$ gegen 2, bei K2 gegen 3. Sie liegen für die gewählten Konstanten und Schwellen nicht im guten Bereich; ihre abweichende Ebenenstruktur ist somit kein Gegenbeispiel. Der neutrale Diagonalschnitt $S_0$ hat $k=0$ und wird nicht normiert.

**$C_{\rm lin}$ (Beweis, anhand der in B2 §5.2 angegebenen Profiltypen):** Die diagonalen lokalen Schnitte haben $k=0$; die volle Permutationsfläche mit $q-1$ leeren Parallelflächen hat Löcher. Die Voraussetzung der Lochfreiheit in S1/G0 ist dort verletzt. Die signierte Budgetidentität F2 mit $m_F-1$ gilt weiter; die Nichtnegativitäts- und Aktivitätsfolgerungen dürfen auf solche Schnitte nicht übertragen werden. Das neue Resultat verbietet $C_{\rm lin}$ nicht. Die Lesebasis enthält keine explizite Punktliste dieses Zeugen, daher keine behauptete neue Rohdatenrechnung dazu.

### P2. M3+-Prüfung an echten Mengen, insbesondere K2

**Status: Beweis.** In einer echten Menge sind die zwei Seiten jeder gemeinsamen 2-Fläche identisch, also stimmen die Kanten und alle Gewichte in G1/G2 tatsächlich überein. F1/F2 werden nicht durch eine bloße Verteilungsmarginale ersetzt. Die Kantenbudgets gegen schlechte Knoten beruhen auf $\sum_F(m_F-1)=k$ je Ebenenklasse und sind für jede lochfreie echte Menge gültig. G3 verwendet nur Partitionen von Schnitten, keine zusätzlichen Annahmen über die Belegung von $p$. G4 benutzt den Punkt $p$ ausschließlich, um sich schneidende konkrete Schnitte auszuwählen.

Für K2 (Koordinatensumme null modulo $q$) besitzt jede 2-Fläche genau $q$ Punkte, jeder 3-Schnitt genau $q^2$ Punkte. Im 4-Schnitt hat jede Klasse $q$ Knoten, alle Klassenpaare sind vollständig bipartit verbunden. Es gilt $h_j=q=A_j(W)$ und beiderseits F2 $K(W)=q^2(q-1)$. Alle 3-Schnitte sind für den hier verwendeten Bereich schlecht, also $b_i=K(W)$, $b(W)=4K(W)>\beta K(W)$. Kein solcher nichtneutraler 4-Schnitt ist zuverlässig. In einem 5-Schnitt gilt $K_5=q^3(q-1)$, $b_5=10K_5$, also G3. Global ist $D_{\rm bad}/(\binom n3 d)=1$. Die Aussagen G1/G2 gelten nur unter Zuverlässigkeit und werden von K2 nicht verletzt. Die Rechnung §5 bestätigt die Budgetidentitäten auch an einer nichtuniformen echten Obermenge von K2 in einem 5-Würfel.

### P3. Messwerte und Schwelle

**Status: Beweis (arithmetischer Abgleich; keine Roharrayprüfung).** Der Auftrag nennt $d=84$ bei $q=4$ und $d=1125$ bei $q=5$. Dies entspricht Leitkoeffizienten $84/4^2=5.25$ bzw. $1125/5^3=9$. Beide liegen über $3+10^{-18}$. Auch die in B2 §5.3 genannten gerundeten globalen Defizitquoten (ca. $0.928$ und $0.9533$ einschließlich $qP_1$) liegen über der neuen asymptotischen Mindestquote. Die neue Aussage ist aber **nicht** für $q=4,5$ bewiesen; die explizite gültige Schwelle ist $q\ge10^{63}$. Die kleinen endlichen Schranken der Lesebasis bleiben unverändert. Kein Widerspruch zu den Messwerten, aber auch keine neue Verifikation der nicht in der erlaubten Lesebasis enthaltenen Roharrays.

## 5. Reproduzierbare Kontrolle

**Status: Beweis (ausgeführte exakte Teilprüfungen, kein Ersatz der allgemeinen Beweise).** Der folgende Code zählt die ausdrücklich vorgeschriebenen lokalen Punktmuster aus A2 nach, prüft die Flächen- und Überschussbudgets an echten Mengen und kontrolliert die numerischen Konstanten mittels exakter rationaler Arithmetik. Er berechnet kein exaktes Minimum $\rho_q$ und greift nicht in den Parallelauftrag ein. Wegen der hohen Schwelle kann die globale Stabilitäts- und Paarungsaussage selbst nicht an vollständigen Würfeln dieser Größe numerisch getestet werden. Die allgemeinen Aussagen werden durch die symbolischen Beweise S1–G5 getragen.

```python
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

def patterns(q):
    R=range(q)
    return dict(S1={(0,b,b) for b in R}|{(a,a,a) for a in R if a}, S2={(0,b,b) for b in R if b}|{(a,0,(a+1)%q) for a in R if a}, S6={(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in R if a}, S3={(0,b,b) for b in R}|{(a,0,a) for a in R if a}, K2={(a,b,(-a-b)%q) for a,b in product(R,repeat=2)})

def stats(q,S):
    k=len(S)-q; X=0; profiles=[]; P=[]
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        P.append({tuple(w[j] for j in js) for w in S})
        m=[]
        for v in range(q):
            A=[w for w in S if w[i]==v]
            a,b=[len({w[j] for w in A}) for j in js]
            X+=a*b-len(A);m.append((len(A),a,b))
        profiles.append(m)
    T=sum(all(tuple(w[j] for j in range(3) if j!=i) in P[i] for i in range(3)) for w in product(range(q),repeat=3) if w not in S)
    rho=F(3*q*k-X,q*k)+F(3*T,(q+2)*k)
    heavy=sorted((max(m for m,a,b in p) for p in profiles),reverse=True)
    doubles=sorted((sum((m,a,b)==(2,2,2) for m,a,b in p) for p in profiles),reverse=True)
    return k,X,T,rho,heavy,doubles

for q in (4,5,8,16):
    Q=q-1
    expected={'S1':(Q,q*Q,0,F(2)), 'S2':(q-2,2*q*(q-2),0,F(1)), 'S6':(Q,(q+4)*Q,Q,2-F(4,q)+F(3,q+2)), 'S3':(Q,2*(q+1)*Q,Q,1+F(q-4,q*(q+2))), 'K2':(q*Q,3*q*q*Q,q*q*Q,F(3*q,q+2))}
    for name,S in patterns(q).items():
        k,X,T,rho,H,L=stats(q,S)
        assert (k,X,T,rho)==expected[name]
        if name=='S2':assert H[:2]==[q-1,q-1] and L[0]==q-2
        if name=='S3':assert H[:2]==[q,q] and L[0]==q-1
        print(q,name,k,X,T,rho,H,L)

# 5-slice budget and the 4-slice identity on genuine sets.
# q=4,5; all 10 orientations and 5* q four-slices in a 5-cube.
for q in (4,5):
    A={w+((-sum(w))%q,) for w in product(range(q),repeat=4)}
    # K2, and one nonuniform genuine superset of K2
    for label,S in [('K2',A),('K2+extra',A|{w for w in product(range(q),repeat=5) if w[0]==0 and w[1]==0})]:
        K5=len(S)-q**3
        b=[]
        for T in combinations(range(5),3):
            C=[i for i in range(5) if i not in T]
            H=Counter(tuple(w[i] for i in C) for w in S)
            assert len(H)==q*q and min(H.values())>=q
            b.append(sum(v-q for v in H.values()))
        assert b==[K5]*10
        for x in range(5):
            for v in range(q):
                W=[w for w in S if w[x]==v]; K=len(W)-q*q
                for y in range(5):
                    if y==x:continue
                    h=Counter(w[y] for w in W)
                    assert len(h)==q and min(h.values())>=q
                    assert sum(m-q for m in h.values())==K
                    for z in range(y+1,5):
                        if z==x:continue
                        h2=Counter((w[y],w[z]) for w in W)
                        assert len(h2)==q*q and min(h2.values())>=1
                        assert sum(m-1 for m in h2.values())==K
        print('5-slice',q,label,'K5',K5,'all budgets OK')

delta=beta=F(1,10000); c5=beta/100; kap=c5/10; eps=F(1,10**11); a=kap*eps
assert (1-delta)*(1-delta-4*beta)>=F(99,100)
assert (1-beta)*(1-delta)*(1-delta-4*beta)/(1+delta)>=F(99,100)
assert (1+delta)/(1-beta)<=F(1001,1000)
assert 1-delta-4*(delta+2*beta)>F(99,100)
assert 1-delta-2*(delta+2*beta)>F(99,100)
assert F(97,100)*F(99,100)**2/(1+delta)>=F(95,100)
assert F(99,100)*F(95,100)/F(1001,1000)>=F(93,100)
assert 5*F(7,100)+20*F(1,100)<1
assert 64*2*eps<=delta**2
Q=10**63
assert F(33,2*10**21)+F(8,Q)<=a/4
assert F(13,Q)<=a/24
print('constants OK:', 'kappa',kap,'epsilon',eps,'eta',a,'q >= 10^63')

```

Tatsächliche Rohausgabe (Muster: q, Name, k, X, T, rho, größte Ebenen je Klasse absteigend, Anzahl (2,2,2)-Flächen je Klasse absteigend):

```text
4 S1 3 12 0 2 [4, 2, 2] [0, 0, 0]
4 S2 2 16 0 1 [3, 3, 2] [2, 0, 0]
4 S6 3 24 3 3/2 [4, 2, 2] [3, 3, 0]
4 S3 3 30 3 1 [4, 4, 2] [3, 0, 0]
4 K2 12 144 48 2 [4, 4, 4] [0, 0, 0]
5 S1 4 20 0 2 [5, 2, 2] [0, 0, 0]
5 S2 3 30 0 1 [4, 4, 2] [3, 0, 0]
5 S6 4 36 4 57/35 [5, 2, 2] [4, 4, 0]
5 S3 4 48 4 36/35 [5, 5, 2] [4, 0, 0]
5 K2 20 300 100 15/7 [5, 5, 5] [0, 0, 0]
8 S1 7 56 0 2 [8, 2, 2] [0, 0, 0]
8 S2 6 96 0 1 [7, 7, 2] [6, 0, 0]
8 S6 7 84 7 9/5 [8, 2, 2] [7, 7, 0]
8 S3 7 126 7 21/20 [8, 8, 2] [7, 0, 0]
8 K2 56 1344 448 12/5 [8, 8, 8] [0, 0, 0]
16 S1 15 240 0 2 [16, 2, 2] [0, 0, 0]
16 S2 14 448 0 1 [15, 15, 2] [14, 0, 0]
16 S6 15 300 15 23/12 [16, 2, 2] [15, 15, 0]
16 S3 15 510 15 25/24 [16, 16, 2] [15, 0, 0]
16 K2 240 11520 3840 8/3 [16, 16, 16] [0, 0, 0]
5-slice 4 K2 K5 192 all budgets OK
5-slice 4 K2+extra K5 240 all budgets OK
5-slice 5 K2 K5 500 all budgets OK
5-slice 5 K2+extra K5 600 all budgets OK
constants OK: kappa 1/10000000 epsilon 1/100000000000 eta 1/1000000000000000000 q >= 10^63
```

## 6. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Der eine Durchgang ist abgeschlossen. Beide Teilfragen sind in der verlangten asymptotischen Form beantwortet. Gegenleseschwerpunkte: S3c (Stabilitätsverlust), S4a (echte Zweierflächen statt bloßer Mehrfachflächen), G1b/G2a (schlechte Endpunkte mit ihrem Überschuss statt ihrer Zahl bezahlt), G3 (Budgetgleichheit in 5-Schnitten, Schnitt der zuverlässigen Parameterwerte), G4 (gleichzeitig dominante Paarungen) und G5 (globale Mehrfachzählung). Die kleine Konstante und extrem große Schwelle sind Folge absichtlich grober Abschätzungen, keine numerische Schätzung der tatsächlichen Methodenstärke. Keine weitere Optimierung, keine Ordnungsaussage, keine Änderung am Repo.

**Das Stabilitätslemma ist bewiesen, und vorbehaltlich der unabhängigen Gegenlese ist auch $\eta>0$ bewiesen, konkret $\eta=10^{-18}$ mit expliziter Schwelle $q\ge10^{63}$ (globale schlechte Überschussquote mindestens $\kappa=10^{-7}$).**
