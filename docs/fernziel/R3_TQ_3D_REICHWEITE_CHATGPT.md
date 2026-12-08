# R3-TQ-3D-REICHWEITE — Offene Dreieckswege und eine lokale Methodengrenze

**Arbeitsstand:** ein Durchgang, eigene Herleitungen, Gegenlese ausstehend; keine Statusänderung im Repo.

**Ergebnis (Beweis, zur Gegenlese):** Für alle ganzzahligen $q\ge3$ ergibt sich eine neue endliche Untergrenze, asymptotisch

$$\boxed{\Delta(q,q+2,q)\ge (2\sqrt{10}-4-o(1))q^{q-2}=(2+c-o(1))q^{q-2},\qquad c=2\sqrt{10}-6=0.3245553203\ldots .}$$

Das ist eine Verbesserung der bisherigen Konstanten $c=2/29999$ ohne Zusatzannahme. Die Schwelle für die endliche Formel sinkt von 1000 auf 3. Die neue lokale Abschätzung zählt offene Zweikantenwege in einem dreiteiligen Projektionsgraphen statt fast voller Ebenen mit mehreren groben Fallkonstanten. $G$ wird über eine exakte Gewichtung auf die 3-Schnitte verteilt; $P_1$ wird über ein zusätzliches exaktes Flächendefizit einbezogen.

**Ergebnis zu Stufe 2 (Beweis für die in §4 definierte Relaxation):** Die reine Methode aus intrinsischen 3-Schnitt-Ungleichungen, ihren additiven Summen, konsistenten Schnittmarginalen und K4a hat eine asymptotische Methodengrenze $\gamma^*\le2/3$ bzw. $c_{\mathrm{M3}}\le4$. Ein explizites lokales Muster mit $T_S=0$ liefert ganzzahlige globale Konten mit $d\sim6q^{q-2}$. Das ist **kein echtes globales Array**. Die Grenze gilt nicht für Beweise, die die gemeinsame Realisierbarkeit der verschiedenen 3-Schnitte zusätzlich erzwingen. Für eine solche Erweiterung bleibt das Ordnungsziel offen.

## 0. Lesebasis und Rahmen

Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`88e51492c0207f6b7ebfdfb897461dee4718144b`](https://github.com/Justus42/covering-arrays-theory/commit/88e51492c0207f6b7ebfdfb897461dee4718144b).

| Datei unter `docs/fernziel/` | Stellen | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_3D_REICHWEITE.md` | vollständig | `ef919c72955e0ed9e93043f03d2ad181ba95b563` |
| `R3_TQ_KONSTANTE_CHATGPT.md` | vollständig | `3ddf1131ec6db315baf057403094e80e476cba8d` |
| `R3_TQ_ORDNUNG_CHATGPT.md` | vollständig | `73de8c00b21b6fce2fb52f51cfdb53ba77abaefe` |
| `R3_TQ_KONSTANTE_ORDNUNG_ABNAHME_CLAUDE.md` | vollständig | `0c5f359f0c2a06a04f0af1313404c363b17395cc` |
| `IDEEN_R3R4_FERN.md` | ausschließlich §4.2 (Satz H) | `08551eaa1bc1c7fb592469fe913a1bc8eae9be15` |

Die Auftragsdatei wurde zunächst über `main`, anschließend nochmals am fixierten Commit gelesen. Die Ordnungsdatei ist über den festen [Commit-Pfad](https://github.com/Justus42/covering-arrays-theory/blob/88e51492c0207f6b7ebfdfb897461dee4718144b/docs/fernziel/R3_TQ_ORDNUNG_CHATGPT.md) eindeutig identifiziert. Keine Literaturrecherche, keine weitere Repo-Datei, keine Repo-Änderung. Die numerische Prüfung verwendet die in der Lesebasis und im Auftrag berichteten Messaggregate; die Originalarrays und das verlinkte Prüfprogramm wurden nicht geöffnet.

Notation wie in K4a: $n=q+2$, $B=q^q$, $J=\binom n2$, $A\subseteq[q]^n$, $N=B+d$, $E$ leere 2-Flächen. Ein echtes Array trifft jede 2-Fläche, also $E=0$. Mehrfach vorhandene identische Zeilen können vorher entfernt werden; die Untergrenze für Mengen gilt daher auch für Arrays mit Wiederholungen.

Für eine 2-Fläche $F$ seien $m=m_F$ ihre Punktzahl, $a=a_F,b=b_F$ die Anzahlen der in beiden Richtungen belegten Geraden, $M_F=(m_F-1)_+$, $\delta_F=qM_F-(a_Fb_F-m_F)$, $Z=\sum_F\delta_F$. Weiter $X=\sum_F(a_Fb_F-m_F)$, $P_1=\sum_i(|\pi_i(A)|-B)$, $D(w)$ die Anzahl belegter Achsrichtungen am Außenpunkt $w$, $G=\sum_{w\notin A,D(w)\ge1}\binom{D(w)-1}{2}$, $H_0=|\{w\notin A:D(w)=0\}|$.

**Status: Beweis (übernommen).** Die abgenommenen Identitäten sind

$$X=q(Jd+E)-Z,\qquad X=\sum_{w\notin A}\binom{D(w)}2,$$
$$ (qJ+q+1)d+qE=(q-1)B+H_0+qP_1+Z+G.\tag{K4a}$$

Bei echten Arrays ist $B\le|\pi_i(A)|\le N$, also

$$0\le P_1\le nd,\qquad 0\le\frac{qP_1}{qJd}\le\frac{n}{J}=\frac2{q+1}\quad(d>0).\tag{1}$$

**Status: Beweis.** Damit ist die mögliche asymptotische Rolle des Projektionsterms geklärt: Er kann zwar bei $q=4,5$ etwa ein Drittel des Kontos ausmachen, aber nicht direkt eine feste asymptotische Konstantenverbesserung oder das Ordnungsziel tragen. Eine endliche Verbesserung und eine Kopplung mit $Z$ sind dennoch möglich (§3).

## 1. Stufe 1: ein neues lokales Defizitlemma

### 1.1 Der Projektionsgraph eines 3-Schnitts

Fixiere drei freie Koordinaten und alle übrigen Werte. Sei $S\subseteq[q]^3$ die Punktmenge im Schnitt, $k=|S|-q$, $e_i$ die Zahl leerer Ebenen in der Klasse $i=x,y,z$, $e=\sum_i e_i$, $Z_S$ die Summe der $\delta_F$ über seine $3q$ Ebenen. $T_S$ zählt Außenpunkte im Schnitt mit allen drei lokalen Achsrichtungen belegt.

Bilde den einfachen dreiteiligen Graphen $\Gamma_S$ mit je $q$ Knoten (Koordinatenwerte) in den drei Teilen $x,y,z$. Eine Kante liegt vor, wenn das zugehörige Wertepaar in einer Zeile von $S$ auftritt. Der Knoten $v$ entspricht einer 2-Ebene, mit $m_v$ Punkten und $a_v,b_v$ Nachbarn in den zwei anderen Teilen. Jede Kante des Graphen liegt in mindestens einem Dreieck, denn sie stammt aus einem Punkt von $S$. Jedes Dreieck ist entweder ein Punkt von $S$ oder ein Außenpunkt mit drei lokalen Anschlüssen. Die Dreieckszahl ist folglich $|S|+T_S$.

Ein **offener Zweikantenweg** ist ein Paar von Kanten mit gemeinsamem Mittelknoten und Endknoten in verschiedenen anderen Teilen, zwischen denen keine Kante besteht; die beiden Endknoten werden nicht geordnet gezählt. Sei $W_S$ die Anzahl dieser Wege.

**Lemma R1 (Beweis).** Setze $Q=q-1$. Dann gelten exakt

$$W_S=\sum_v a_vb_v-3(|S|+T_S)=X_S-3T_S=q(3k+e)-Z_S-3T_S,\tag{2}$$

$$W_S=\frac12\sum_{uv\in E(\Gamma_S)}|N_c(u)\mathbin\triangle N_c(v)|,\tag{3}$$

wobei $c$ den dritten Teil für die Kante $uv$ und $N_c$ die Nachbarn in diesem Teil bezeichnet (Graphkanten $E(\Gamma_S)$, nicht die globale Lochzahl $E$).

Beweis: $\sum a_vb_v$ zählt alle Zweikantenwege mit Enden in verschiedenen Teilen; genau drei Wege pro Dreieck sind geschlossen. Für (2) benutze zusätzlich $\sum_{F\text{ einer Klasse}}M_F=k+e_i$, wie in O1/K1. In (3) zählt die symmetrische Differenz für jede Kante die offenen Wege, die diese Kante enthalten: Der dritte Knoten ist genau zu einem ihrer Enden benachbart. Jeder offene Weg hat zwei Kanten. ∎

### 1.2 Eine binäre Markierung der Ebenen

**Lemma R2 (Beweis).** Für jede Punktmenge $S$ im 3-Schnitt, auch mit leeren Ebenen, gilt

$$\boxed{W_S\le Q|S|+C_q Z_S,\qquad C_q=\frac{q+1}{q-1}.}\tag{4}$$

Beweis. Markiere einen Knoten $v$ mit 0, wenn $m_v\le(q+1)/2$, sonst mit 1. Für jede seiner beiden anderen Koordinatenklassen definiere den Fehler $\eta$ als

- $\eta=a_v-1$ bzw. $b_v-1$ bei Markierung 0 und $m_v\ge1$;
- $\eta=q-a_v$ bzw. $q-b_v$ bei Markierung 1.

Isolierte Knoten ($m_v=0$) erhalten Fehler null; sie kommen in keiner Kante und keiner Zeile vor. Alle Fehler sind nichtnegativ.

Betrachte eine Kante $uv$, und schreibe $a,b$ für die zwei Nachbarschaftsgrößen in ihrem dritten Teil $c$. Da die Kante in einem Dreieck liegt, haben die beiden Nachbarschaftsmengen mindestens ein gemeinsames Element. Ihre symmetrische Differenz hat daher Größe höchstens $a+b-2$, höchstens $2q-a-b$ und höchstens $Q$. Bei gleichen Markierungen 0 benutze die erste, bei gleichen Markierungen 1 die zweite Schranke, bei verschiedenen Markierungen die dritte. Insgesamt gilt

$$|N_c(u)\triangle N_c(v)|\le Q\,\mathbf1_{\{\text{Markierungen verschieden}\}}+\eta_{u,c}+\eta_{v,c}.\tag{5}$$

Die Summation über alle drei Kanten jeder Zeile von $S$ ist eine obere Schranke für die Summe über verschiedene Graphkanten (jede kommt mindestens einmal vor, alle Summanden sind nichtnegativ). Unter drei binären Markierungen gibt es höchstens zwei ungleiche Paare. Durch (3) ergibt sich daher

$$W_S\le Q|S|+\frac12\sum_v m_v(\eta_{v,a}+\eta_{v,b}).\tag{6}$$

Es bleibt pro Ebene die Abschätzung

$$\frac m2(\eta_a+\eta_b)\le C_q\delta_F.\tag{7}$$

Für $m=0,1$ ist die linke Seite null. Für $2\le m\le(q+1)/2$ benutzen wir $a,b\le m$ und $\delta_F\ge(q-m)(m-1)$ (Lemma 1 der Lesebasis). Dann

$$\frac m2(a+b-2)\le m(m-1)\le\frac{q+1}{q-1}(q-m)(m-1)\le C_q\delta_F.$$

Für die hohe Markierung ist der Fehlerterm $m(q-(a+b)/2)$. Es gilt exakt

$$\delta_F-m\left(q-\frac{a+b}{2}\right)=m-q+\frac{a(m-b)+b(m-a)}2\ge m-q.$$

Falls $m\ge q$, ist (7) damit bereits mit Faktor 1 bewiesen. Für $(q+1)/2<m<q$ erhalten wir

$$\frac m2(2q-a-b)\le\delta_F+q-m\le\left(1+\frac1{m-1}\right)\delta_F\le C_q\delta_F.$$

Dabei wurde nochmals $\delta_F\ge(q-m)(m-1)$ benutzt. Einsetzen von (7) in (6) schließt den Beweis von (4). ∎

**Einordnung (Beweis):** Die binäre Markierung nutzt die gemeinsame Realisierung aller drei Ebenenklassen in einer Zeile, statt fast volle Ebenen einzeln zu transportieren. Insbesondere wird weder O1s exakte Starrheitsvoraussetzung noch eine Schwelle $q\ge1000$ benötigt.

### 1.3 Zwei komplementäre Schranken und direkte Verteilung von G

**Lemma R3 (Beweis).** Setze $s=(q-1)/q$ und

$$r_q=\frac{s}{12}\left(3+s+\sqrt{(3+s)^2+24}\right),\qquad \beta_q=3(s-r_q),\qquad \gamma_q=\beta_q/3=s-r_q.\tag{8}$$

Für $q\ge3$ gilt im 3-Schnitt die robuste Alternative

$$\boxed{Z_S+\widetilde T_S+Qe\ge\beta_q q k,\qquad \widetilde T_S=\sum_{\substack{w\in [q]^3\setminus S\\ D_S(w)=3}}\frac{3q}{D(w)}.}\tag{9}$$

Hier ist $D_S(w)$ die Zahl belegter lokaler Achsen, $D(w)$ dagegen die globale Zahl am selben Außenpunkt. Für die intrinsische lokale Version darf $\widetilde T_S$ durch $(3q/n)T_S$ ersetzt werden. Insbesondere ist keine Information über die unbekannten globalen Werte $D(w)$ für den lokalen Beweis erforderlich.

Beweis. Ist $k\le0$, ist (9) trivial. Sei $k>0$.

**Erste Schranke (kleiner Schnittüberschuss).** In Klasse $i$ summieren sich die $M_F$ zu $k+e_i$. Daher $m_F\le k+e_i+1$ für jede nichtleere Ebene, und aus $\delta_F\ge(q-\min(m_F,q))M_F$ folgt

$$Z_S\ge\sum_{i=x,y,z} f(k+e_i),\qquad f(u)=(Q-u)_+u\quad(u\ge0).$$

Die Funktion $f$ kann auf einem Intervall der Länge $e_i$ um höchstens $Qe_i$ fallen: auf $[0,Q]$ ist ihre Ableitung $Q-2u\ge-Q$, danach ist sie null. Somit

$$ Z_S+Qe\ge3(Q-k)_+k.\tag{10}$$

Insbesondere ergibt sich bei $e=0$ und $k<q-1$ die einfache Schranke $Z_S\ge3(q-1-k)k$ ohne Klassifizierung schwerer Ebenen.

**Zweite Schranke (großer Schnittüberschuss).** (2) und (4) liefern, mit $L_q=1+C_q=2q/(q-1)=2/s$,

$$L_q Z_S+3T_S\ge q(3k+e)-Q(q+k).\tag{11}$$

Für jeden Summanden von $\widetilde T_S$ gilt $D(w)\le n$, also $\widetilde T_S\ge(3q/n)T_S$. Ferner $L_q\ge n/q$ für $q\ge3$, denn $2q^2\ge(q-1)(q+2)$. Also $L_q\widetilde T_S\ge3T_S$. Dividiere (11) durch $L_q q k$, verwerfe den nichtnegativen Lochterm und verwende (10). Mit $r=k/q>0$ ergibt sich

$$\frac{Z_S+\widetilde T_S+Qe}{qk}\ge\max\left\{3(s-r)_+,\ \frac{s}{2}\left(3-s-\frac{s}{r}\right)\right\}.\tag{12}$$

Die erste Funktion fällt bis $r=s$, die zweite steigt auf $r>0$. Die positive Schnittstelle vor $r=s$ ist die positive Lösung von

$$6r^2-s(3+s)r-s^2=0,$$

also genau $r_q$ aus (8). Das Polynom ist bei 0 negativ und bei $s$ positiv ($s^2(2-s)>0$). Die rechte Seite von (12) ist für jedes $r>0$ mindestens $3(s-r_q)=\beta_q>0$: für $r\le r_q$ genügt die erste, für $r\ge r_q$ die zweite Funktion. Damit ist (9) bewiesen. ∎

**Optimierung (Beweis):** (8) ist das exakte Minimum der beiden verwendeten normierten Schranken über reelle $r>0$; es gibt hier keine willkürlichen kleinen Fallkonstanten. Das Minimum über ganzzahlige $k$ könnte bei festem kleinen $q$ noch etwas größer sein. Eine globale Optimalität unter sämtlichen lokalen Ungleichungen wird nicht behauptet.

### 1.4 Globale Summation ohne den Verlust aus K4b

**Satz R4 (Beweis).** Für jede Menge $A\subseteq[q]^n$, $q\ge3$, gilt

$$\boxed{Z+G+QE\ge\gamma_q qJd.}\tag{13}$$

Jede 2-Fläche liegt in genau $q$ 3-Schnitten, also $\sum_S Z_S=qZ$ und $\sum_S e=qE$. Für jedes Tripel freier Koordinaten ist $\sum_S k=d$, da die $B/q$ Schnitte die Menge partitionieren. Über alle Tripel gilt $\sum_S k=\binom n3d$.

Entscheidend ist die **exakte** Gewichtung der Anschlüsse:

$$\sum_S\widetilde T_S=\sum_{w\notin A,D(w)\ge3}\binom{D(w)}3\frac{3q}{D(w)}=qG.\tag{14}$$

Der Grund ist, dass jeder Außenpunkt in genau $\binom{D(w)}3$ Schnitten drei belegte lokale Richtungen hat. Bei $D=3$ ist der Beitrag pro Schnitt $q$, nicht der für $D=n$ scharfe Minimalwert $3q/n$; die Summation verschenkt also nicht den Faktor $n/3$.

Summiere (9), dividiere durch $q$, und benutze $\binom n3=qJ/3$. Dies beweist (13). ∎

**Präzisierung (Beweis):** Die Globalisierung (14) ist exakt. Der uniform garantierte Wert $\gamma_q$ in (13) benutzt im lokalen Beweis nur die minimale Punktgewichtung $3q/n$. Ist $D(w)$ kleiner, kann die wirkliche Reserve größer sein; eine allgemeine quantitative Zusatzverbesserung aus der Verteilung der $D(w)$ wurde hier nicht vorausgesetzt. Insbesondere ist nicht behauptet, K4b sei falsch; sein Gleichheitsfall bleibt zulässig.

## 2. Die asymptotische Konstante ohne Projektionsterm

**Satz R5 (Beweis).** Für echte Arrays gilt nach (13) und K4a

$$[qJ(1-\gamma_q)+q+1]d\ge(q-1)B+H_0+qP_1.\tag{15}$$

Für $q\to\infty$ ist $s\to1$ und

$$r_q\to\frac{2+\sqrt{10}}6,\qquad \gamma_q\to\gamma_\infty=\frac{4-\sqrt{10}}6=0.1396203899\ldots .$$

Mit $J\sim q^2/2$ folgt aus (15) bereits

$$d\ge\left(\frac2{1-\gamma_\infty}-o(1)\right)q^{q-2}=(2\sqrt{10}-4-o(1))q^{q-2}.\tag{16}$$

Das neue $c=2\sqrt{10}-6$ ist strikt positiv. Der beste in diesem Durchgang bewiesene asymptotische Wert bleibt auch nach §3 derselbe; §3 verbessert die endliche Formel. Es handelt sich um Untergrenzen, nicht um asymptotische Gleichheiten für $\Delta$.

## 3. Einbeziehung von P₁ und explizite endliche Schranke

### 3.1 Exakte Zerlegung des Flächendefizits in Wiederholung und fehlende Richtungen

**Lemma R6 (Beweis).** Für jede nichtleere 2-Fläche gilt die Identität

$$\boxed{\delta_F=\frac{q+1}{2}\big((m-a)+(m-b)\big)+\frac{(a-1)(q-b)+(b-1)(q-a)}2.}\tag{17}$$

Einfach ausmultiplizieren: Die rechte Seite ist $(q+1)m-q-ab=\delta_F$. Der zweite Summand ist wegen $1\le a,b\le q$ nichtnegativ. Bei leeren Flächen sind $m=a=b=0$ und der erste Summand null; die Identität (17) wird dort nicht benutzt, die daraus folgende nichtnegative Schranke gilt auch dort.

Die Summen $m-a,m-b$ zählen Punkte über den ersten pro belegter Koordinatengerade. Für eine feste Richtung $i$ und eine weitere freie Koordinate $j\ne i$ summiert sich der entsprechende Geradenterm über alle 2-Flächen zu $N-|\pi_i(A)|$. Jede Richtung hat $n-1$ solche Erweiterungen. Somit

$$\sum_F[(m_F-a_F)+(m_F-b_F)]=(n-1)(nd-P_1).$$

Mit $A_q=(q+1)(n-1)/2=(q+1)^2/2$ folgt

$$\boxed{Z\ge A_q(nd-P_1).}\tag{18}$$

Dies ist eine zusätzliche exakte Verbindung des in K4a bislang weggelassenen Projektionsterms mit dem Flächendefizit. Sie gilt ohne die Annahme $E=0$.

### 3.2 Endliche Hauptformel

**Satz R7 (Beweis).** Setze

$$\theta_q=1-\frac{q}{A_q}=1-\frac{2q}{(q+1)^2},\qquad \Gamma_q=\theta_q\gamma_q+\frac2{q+1}.\tag{19}$$

Dann gilt für jedes echte Array, $q\ge3$,

$$\boxed{\displaystyle d\ge\left\lceil\frac{(q-1)B+H_0}{qJ(1-\Gamma_q)+q+1}\right\rceil.}\tag{20}$$

Beweis. Nach (18) ist $qP_1\ge qnd-(q/A_q)Z$. Wegen $0<\theta_q<1$, $G\ge0$ und (13) erhalten wir auch robust

$$\begin{aligned}
Z+G+qP_1&\ge\theta_q Z+G+qnd\\
&\ge\theta_q(Z+G)+qnd\\
&\ge\Gamma_q qJd-\theta_q QE.
\end{aligned}\tag{21}$$

In der letzten Zeile wurde $qnd/(qJd)=n/J=2/(q+1)$ benutzt (die lineare Identität gilt auch für $d=0$). Setze (21) in K4a ein:

$$[qJ(1-\Gamma_q)+q+1]d+[q+\theta_q Q]E\ge(q-1)B+H_0.\tag{22}$$

Bei echten Arrays ist $E=0$. Der Nenner in (20) ist positiv: Aus (8) folgt $r_q/s>2/3$ (bereits $3+\sqrt{33}>8$), also $0<\gamma_q<1/3$, und $\Gamma_q<1/3+2/(q+1)\le5/6$ für $q\ge3$. Division und Ganzzahligkeit beweisen (20). ∎

**Status: Beweis.** Die Verbesserung gegenüber (15) in der von $P_1$ unabhängigen Fassung ist strikt, denn $\Gamma_q-\gamma_q=2/(q+1)-(2q/(q+1)^2)\gamma_q>0$. Wegen (1) und (19) bleibt asymptotisch $\Gamma_q\to\gamma_\infty$. Damit liefert (20) den besten hier bewiesenen asymptotischen Wert $c=2\sqrt{10}-6$, mit Schwelle **$q\ge3$** und ohne zusätzliche Hypothese. Die genaue Formel lautet (8), (19), (20); für $\Delta$ setze $H_0=0$ als untere Schranke.

| q | $\gamma_q$ | $\Gamma_q$ | Nenner (20), ca. | Untergrenze für $d$ mit $H_0=0$ |
|---:|---:|---:|---:|---:|
| 3 | 0.123008 | 0.576880 | 16.693597 | 4 |
| 4 | 0.130032 | 0.488422 | 35.694677 | 22 |
| 5 | 0.133333 | 0.429630 | 65.888889 | 190 |

Die Werte sind rein arithmetisch aus der neuen Formel bestimmt. Bei $q=5$ gilt sogar $\gamma_5=2/15$ und $\Gamma_5=58/135$, daher ist die Rundung auf 190 nicht numerisch empfindlich. Die Lesebasis nennt als B2-Vergleich für $q=4,5$ die Werte 22 bzw. 170; insoweit gewinnt die neue Formel auch endlich bei $q=5$. Keine Behauptung, dies seien die besten bekannten Tabellenuntergrenzen.

## 4. Stufe 2: Grenze der reinen additiven 3-Schnitt-Methode

### 4.1 Präzise Definition und Geltungsumfang

**Status: Beweis (Definition der untersuchten Relaxation und Folgerungsprinzip).** Mit **M3** bezeichne ich folgendes Verfahren:

1. In jedem 3-Schnitt wird die vollständige ganzzahlige lokale Belegungsmenge $S\subseteq[q]^3$ zugelassen; bei $E=0$ muss jede ihrer $3q$ Ebenen getroffen werden. Zulässig sind beliebige intrinsische lokale Ungleichungen über diese Menge, ihre Ebenen, Geraden, Projektionen, Anschlussmuster und deren Verteilung. Insbesondere sind O1, K5, R1–R3 eingeschlossen, nicht bloß eine Relaxation der Ebenenbelegungszahlen.
2. Solche Ungleichungen werden additiv über die Schnitte summiert. Dabei sind exakte Mehrfachzählungen, die Marginalkonsistenz auf gemeinsamen 2-Flächen, Geraden und Zellen sowie die globalen Konten für $d,E,Z,X,P_1,H_0,G,U_3$ zugelassen. Zu den globalen Konten gehören die nichtnegativen ganzzahligen Anzahlen der Außenpunkte nach $D$, ihre Anschlussmomente und K4a. Punktgewichtungen wie (14) sind zugelassen.
3. Es wird **nicht** verlangt, dass die getrennt zugelassenen lokalen Mengen simultan die Einschränkungen einer einzigen globalen Menge sind. Insbesondere sind nichtadditive Kopplungen zwischen mehreren Schnitten oder zusätzliche Beschränkungen externer Achsrichtungen, die aus Überdeckung außerhalb des betrachteten Schnitts folgen, nicht Teil von M3.

Die Grenze wird für diese präzise Klasse nachgewiesen. Das ist die natürliche lokale Summationsmethode von K5/K6 und R1–R7. Eine über Punktgewichte hinausgehende Aussage über die gemeinsame Realisierbarkeit verschiedener Schnitte wäre eine echte Erweiterung. Diese Unterscheidung ist wesentlich: Ein lokaler Gegenzeuge darf nicht als Gegenbeispiel zum mathematischen Ordnungsziel für echte Arrays ausgegeben werden.

### 4.2 Ein lokales Muster mit offenem Kreuzungsbudget, aber ohne Dreifachanschlüsse

**Lemma R8 (Beweis).** Für jedes ganzzahlige $q\ge3$ existiert eine echte lokale 3-Schnitt-Belegung $S_1$ mit folgenden Werten:

$$k=q-1,\quad e=0,\quad X_{S_1}=qk,\quad Z_{S_1}=2qk,\quad T_{S_1}=0,\quad \sum_{i=x,y,z}(|\pi_i(S_1)|-q)=2k.\tag{23}$$

Konstruktion, als Variante von Muster (6) aus `R3_TQ_ORDNUNG_CHATGPT.md`:

$$S_1=\{(0,b,b):b\in\mathbb Z/q\mathbb Z\}\ \cup\ \{(a,a,a):a\ne0\}.$$

Die Änderung gegenüber (6) ist $a$ statt $a+1$ in der dritten Koordinate der zweiten Teilmenge. Dadurch werden die Dreifachanschlüsse vermieden, aber wiederholte Koordinatengeraden zugelassen.

- Alle Ebenen sind nichtleer. Die $x$-Klasse besteht aus einer vollen Permutation und $q-1$ Singletons. Die $y$- und $z$-Klassen bestehen je aus $q-1$ Zweierflächen und einem Singleton. Jede Zweierfläche hat ihre beiden Punkte auf derselben Geraden, also Kreuzungszahl null. Nur die volle Permutation trägt Kreuzungen bei, genau $q(q-1)=qk$. Der Gesamtüberschuss der drei Klassen ist $3k$, also $Z_{S_1}=3qk-X_{S_1}=2qk$.
- Im Projektionsgraphen sind alle $yz$-Kanten diagonal ($y=z$). Die Dreiecke mit $x=0$ sind genau $(0,b,b)$; bei $x=a\ne0$ gibt es genau das Dreieck $(a,a,a)$. Alle Dreiecke sind bereits belegte Punkte. Daher $T_{S_1}=0$, und nach (2) $W_{S_1}=qk$.
- Die Projektion durch Weglassen von $x$ hat $q$ verschiedene Paare, die anderen beiden Projektionen je $2q-1=q+k$ Paare. Damit gilt die letzte Identität in (23).

Das Muster erfüllt die lokale Überdeckungsbedingung in allen drei Klassen; es verletzt O1s Voraussetzung, denn die Zweierflächen sind keine vollen Permutationen. Es ist lokal ganzzahlig realisiert. Es kann sogar in ein (dichtes) globales echtes Array eingebettet werden, indem alle Punkte außerhalb des Schnitts hinzugefügt werden: Eine nicht im Schnitt enthaltene 2-Fläche hat mindestens einen Außenpunkt des Schnitts, und alle 2-Flächen im Schnitt sind getroffen. ∎

Als Basisprofil verwende $S_0=\{(a,a,a):a\in[q]\}$. Dieses hat $k=e=X_S=Z_S=T_S=0$, und jede seiner drei Projektionen hat $q$ Paare. Beide Profile sind somit zulässige echte lokale Konfigurationen, keine fraktionalen Ebenenmuster.

### 4.3 Ein ganzzahliges, marginalsymmetrisches Scheinkonto

**Satz R9 (Beweis für M3).** Für alle hinreichend großen ganzzahligen $q$ gibt es in M3 ein zulässiges Konto mit $E=0$, $d=(6+o(1))B/q^2$ und

$$\frac{Z+G+qP_1}{qJd}=\frac23+\frac4{3(q+1)}\longrightarrow\frac23.\tag{24}$$

Beweis. Setze $k_*=q-1$, $M=B/q$ (Zahl der 3-Schnitte je Dreierorientierung) und

$$F_q=\frac{qJ}{3}+q+1-\frac{2qn}{3}=\frac{q^3-q^2+6}{6}.$$

Wähle die ganzzahligen Größen

$$d=3k_*\left\lceil\frac{(q-1)B}{3k_*F_q}\right\rceil,\qquad a_*=d/k_*,\qquad h_*=F_qd-(q-1)B.\tag{25}$$

Es gilt $a_*\in3\mathbb Z$, $h_*\in\mathbb Z_{\ge0}$ (der Nenner von $F_q$ teilt 3) und $0\le h_*<3k_*F_q=O(q^4)$. Außerdem $d=(q-1)B/F_q+O(q)=(6+o(1))B/q^2$, folglich $a_*/M=(6+o(1))/q^2<1$ für hinreichend große $q$.

Für **jede** Dreierorientierung wähle separat $a_*$ aktive Schnitte mit Profil $S_1$ und $M-a_*$ Schnitte mit Profil $S_0$. Je $a_*/3$ aktive Schnitte haben die volle Permutation in jeder der drei möglichen Klassen. Innerhalb der Orientierung können die Schnitte tatsächlich disjunkt belegt werden; zwischen verschiedenen Orientierungen wird nur Marginalkonsistenz verlangt. Für jede Orientierung ist $\sum_S k=d$.

Symmetrisiere durch gleichmäßige Permutation der Koordinatenwerte und durch Verteilung der aktiven Schnitte auf die Positionen. Dies ist eine Verteilung über ganzzahlige lokale Muster, keine Fraktionalisierung innerhalb eines Schnitts. Die aggregierten Häufigkeiten pro Orientierung sind bereits ganzzahlig und bleiben bei der Symmetrisierung unverändert. Restriktionen auf gemeinsame 2-Flächen, Geraden und Zellen haben identische Marginalverteilungen: Die drei Koordinatenrollen sind durch die ausgeglichene Wahl austauschbar, und die Werte innerhalb jeder Rolle durch die Symmetrisierung. Dies liefert nicht die gemeinsame Verteilung über sämtliche Schnitte eines einzigen globalen Arrays.

Insbesondere stimmen die folgenden Konten überein:

- Jede 2-Flächenorientierung hat $d/(3k_*)$ volle Permutationen, $2d/3$ Zweierflächen in Geradenlage, sonst Singletons. Die Summe der Überschüsse je Orientierung ist $d/3+2d/3=d$. Der Wert $r_p$ für $L=2$ ist $d/3$ in jeder Orientierung, also $s=J$. K1 und die lokalen Überschussgleichungen gelten exakt.
- Für jede Richtung ergibt die Summation über die Schnitte einer Dreierorientierung, die diese Richtung enthält, $|\pi_i|=B+2d/3$. Denn in einem Drittel der aktiven Schnitte hat die entsprechende lokale Projektion keine Zusatzpaare und in zwei Dritteln $k_*$ Zusatzpaare. Für alle Richtungen ist daher $P_1=2nd/3$. Die Geradenmarginale aus den Mustern ist ganzzahlig (pro Richtung $d/3$ doppelt belegte Geraden; übrige nichtleere Geraden einfach belegt).
- Aus den Flächenprofilen bzw. (23) erhält man

$$E=0,\qquad X=\frac{qJd}{3},\qquad Z=\frac{2qJd}{3},\qquad U_3=0,\qquad P_1=\frac{2nd}{3}.\tag{26}$$

Insbesondere stimmt $\sum_S X_S=qX$, $\sum_S Z_S=qZ$ und $\sum_S T_S=U_3$. Alle lokalen Dreifachanschlusszahlen verschwinden.

**Globales Anschlusskonto.** Setze $V=q^n-N=(q^2-1)B-d$ und wähle formal die Außenpunktzahlen

$$V_0=h_*,\quad V_2=X,\quad V_1=V-h_*-X,\quad V_j=0\quad(j\ge3).\tag{27}$$

Sie sind ganzzahlig und nichtnegativ für große $q$: $X=O(qB)$, $V\sim q^2B$, $h_*=O(q^4)$. Sie geben $H_0=h_*$, $G=U_3=0$, $\sum\binom D2=X$ und $\sum D=V-h_*+X$. Die erste Anschlussmomentidentität $\sum D=q\sum_i|\pi_i|-nN$ gilt genau, denn die Gleichsetzung ist äquivalent zu

$$h_*=\left(\frac{qJ}{3}+q+1-\frac{2qn}{3}\right)d-(q-1)B=F_qd-(q-1)B,$$

also (25). Das ist zugleich die exakte Identität K4a für (26) und (27).

**Konsistenz der lokalen Anschlussmomente.** In den lokalen Mustern hat jeder Außenpunkt $D_S\in\{0,1,2\}$. Über alle Schnitte gilt

$$\begin{aligned}
\sum_S\sum_{w\notin S}1&=\binom n3V,\\
\sum_S\sum_{w\notin S}D_S(w)&=\binom{n-1}{2}\sum_{j=0}^n jV_j,\\
\sum_S\sum_{w\notin S}\binom{D_S(w)}2&=qX,\\
\sum_S\sum_{w\notin S}\binom{D_S(w)}3&=0.
\end{aligned}\tag{28}$$

Die erste Formel folgt aus der Punktzahl je Orientierung. Für die zweite benutze pro Schnitt die elementare Geradenzählung $\sum D_S=q\sum_{i\text{ frei}}|\pi_i(S)|-3|S|$, dann die bereits konsistenten Projektions- und Punktkonten. Die dritte und vierte sind (26). Die rechte Seite in jeder Zeile entspricht exakt der Einschränkung des globalen $D$-Kontos (27) auf Dreierorientierungen. Da $D_S\le2$, bestimmen die ersten drei Binomialmomente bereits die vollständigen lokalen Häufigkeiten für $D_S=0,1,2$. Durch die symmetrische Verteilung gilt das auch für die gerichteten Teilmengen der lokalen Achsen: ein bestimmtes belegtes Achspaar hat je Dreierorientierung den Schnittbeitrag $qd/3=X/J$; die Einzelrichtungszahlen folgen aus dem jeweiligen Projektionskonto. Deshalb lassen sich diese Randverteilungen mit einer gleichmäßigen Wahl der globalen belegten Richtungsmenge je $D$-Klasse koppeln. Insbesondere widerspricht kein lokaler Anschlussmoment oder die punktweise Abschätzung $D_S\le D$ der Verteilung (27). Das ist keine Behauptung, dass dieselben Richtungsmarkierungen gleichzeitig auf sämtlichen Schnitten eines globalen Würfels realisierbar sind.

Aus (26) und (27) folgt schließlich (24) durch Division. ∎

**Kontrollwerte (Beweis, arithmetisch):** Die ganzzahlige Rundung (25) funktioniert bereits bei den drei kleinen Werten (für die asymptotische Methodengrenze genügt die bewiesene Nichtnegativität bei großen $q$):

| q | $d$ | $h_*$ | $V_2=X$ | $V_1$ | aktive Schnittquote $a_*/M$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 18 | 18 | 180 | 0 | 1 |
| 4 | 90 | 42 | 1800 | 1908 | 0.46875 |
| 5 | 708 | 8 | 24780 | 49504 | 0.2832 |

Das sind Scheinkonten, keine ca-tools-Arrays oder konstruktiven oberen Schranken. Bei $q=3$ hat das Konto überhaupt keine inaktiven Schnitte, was für die Grenzfolge irrelevant ist.

### 4.4 Folgerung und genaue Grenze der Aussage

**Status: Beweis (Methodengrenze).** Jede intrinsische lokale Ungleichung, die für alle zulässigen 3-Schnitt-Belegungen gilt, gilt für $S_0$ und $S_1$ einzeln. Ihre additiven Summen gelten für die in (25) gewählten Profile. Alle angegebenen Mehrfachzählungen und das globale Konto gelten exakt; bei einer punktweisen Gewichtung der Dreifachanschlüsse wie in (14) ist sowohl der lokale als auch der globale Term null. Daher kann die so definierte Methode M3 die Schranke

$$Z+G+qP_1\ge(1-o(1))qJd$$

nicht aus ihren Bedingungen ableiten. Für jede gleichmäßig beweisbare asymptotische Defizitkonstante $\gamma$ gilt vielmehr $\gamma\le2/3$, also

$$\boxed{\gamma^*_{\mathrm{M3}}\le2/3,\qquad c_{\mathrm{M3}}\le\frac2{1-2/3}-2=4.}\tag{29}$$

Äquivalent: Das Scheinkonto besitzt $d\sim6q^{q-2}$ und erfüllt die Bedingungen, aus denen M3 Untergrenzen folgert. Eine aus diesen Bedingungen allein ableitbare Untergrenze kann nicht asymptotisch stärker sein. Die Grenze ist nicht als exakt bestimmt zu verstehen; bewiesen ist derzeit das Intervall $\gamma_\infty\le\gamma^*_{\mathrm{M3}}\le2/3$ bzw. $2\sqrt{10}-6\le c^*_{\mathrm{M3}}\le4$.

**Status: Skizze (offene Erweiterung, kein Beweis des Ordnungsziels).** Im Gegensatz zu $C_{\rm lin}$ aus Satz H ist der Zeuge hier kein globaler Würfelpunktbestand, sondern ein lokaler Marginalzeuge. Er benutzt wiederholte Geraden; ein zusätzlich bewiesener globaler Satz über deren Seltenheit im kritischen Regime könnte diese Variante ausschließen. Ebenso könnte ein quantitatives Kopplungslemma über mehrere überlappende 3-Schnitte die seltenen $S_1$-Profile verbieten. Ein solches Lemma würde die gemeinsame Realisierung erzwingen, nicht nur weitere intrinsische Ungleichungen in einem einzelnen 3-Schnitt. Die Existenz bzw. Nichtexistenz einer tatsächlichen globalen Realisierung dieses Kontos ist hier nicht entschieden; sie wird auch nicht benötigt, um (29) für M3 zu beweisen. Eine universelle Methodengrenze für jede denkbare Argumentation mit 3-Schnitten (einschließlich nichtadditiver Kopplung oder lokal formulierter, aber von äußeren Richtungen abhängiger Zusatzbedingungen) ist folglich **offen**. Die Behauptung „mit 3-Schnitten kann man das Ordnungsziel grundsätzlich nicht beweisen“ wäre zu stark.

## 5. Prüfungen an C_lin, Paritätszeugen und Messdaten

**Status: Beweis (symbolische sowie aggregierte arithmetische Kontrolle).** Die globalen Identitäten und die punktweisen Ungleichungen sind oben bewiesen. In den Messdaten liegen keine Rohbelegungen einzelner 3-Schnitte oder vollständigen $D(w)$-Histogramme vor; eine unabhängige Nachzählung jeder lokalen Ungleichung ist damit nicht möglich. Die folgenden Prüfungen trennen exakte symbolische Auswertung, aus Aggregaten garantierte Schranken und Anwendbarkeit der Hypothesen.

### 5.1 C_lin (Satz H3)

Hier $d=H_0=P_1=Z=G=U_3=0$, $E=(q-1)B/q$ und $X=qE$. Jede Koordinatengerade enthält höchstens einen Punkt; (17), (18) haben Gleichheit (beide Seiten null). (1) gilt in der unnormierten Fassung, der Quotient bei $d=0$ ist nicht definiert. K4a ist exakt mit $qE=(q-1)B$.

Jeder 3-Schnitt hat $q$ Punkte, also $k=0$. Enthält sein freies Tripel die doppelte Farbe, gibt es in einer Klasse eine volle Permutation und $q-1$ leere Ebenen; die anderen Klassen haben nur Singletons. Andernfalls haben alle drei Klassen nur Singletons. In jedem Fall $Z_S=T_S=0$, denn sämtliche Mehrfachflächen sind volle Permutationen und $D(w)\le2$. Im ersten Fall ist $e=Q$, $X_S=W_S=qQ$, im zweiten $e=0$, $X_S=W_S=0$. Damit gilt (2), (3) exakt; (4) ist im ersten Fall sogar Gleichheit $W_S=Q|S|$, im zweiten strikt. Bei allen vorhandenen Ebenen ist der Markierungsfehler null (Singleton oder voll), daher erfüllen (5)–(7) die angegebenen Schranken direkt. In (10) ist $k=0$; die f-Schranke ergibt ebenfalls null. (11) lautet $0\ge qe-Qq$, mit Gleichheit bei $e=Q$. (9) ist wegen $k=0$ wahr. (12) gilt nur für $k>0$ und ist nicht anzuwenden. (14) ist exakt mit Wert null.

Global hat die robuste Fassung (13) Reserve $QE$. Die lochfreie Fassung (15)/(20) ist unzulässig; (22) hat Reserve $\theta_q QE$ über K4a. Damit respektiert der Beweis die Kalibrierung H4: Eine Verbesserung der Arrayuntergrenze wird hier gerade nicht bei unverändertem Lochpreis behauptet.

| q | E | K4a: beide Seiten | Reserve in (13) |
|---:|---:|---:|---:|
| 3 | 18 | 54 | 36 |
| 4 | 192 | 768 | 576 |
| 5 | 2500 | 12500 | 10000 |

### 5.2 Paritätszeuge K2

Für $A=\{x:\sum_i x_i=0\pmod q\}$ gilt $N=qB$, $d=(q-1)B$, $E=H_0=Z=0$, $P_1=nd$, $D(w)=n$ an jedem Außenpunkt, $G=qd\binom{n-1}{2}$, $U_3=qd\binom n3$. K4a und (14) sind exakt; die obere Schranke in (1) ist Gleichheit. Alle belegten Geraden haben genau einen Punkt, also (17) und (18) Gleichheiten mit Wert null.

In jedem Schnitt $S$ liegt eine lokale Paritätsmenge mit $q^2$ Punkten vor. Jede Ebene ist eine volle Permutation, $k=q(q-1)$, $X_S=3qk$, $T_S=qk$, $Z_S=e=W_S=0$. Der Projektionsgraph ist vollständig dreiteilig, also sind sämtliche symmetrischen Differenzen in (3) null und (2)–(7) unmittelbar erfüllt. Alle Knoten haben hohe Markierung ohne Fehler. In (10) ist die rechte Seite null, (11) lautet $3qk\ge3qk-Q(q+k)$. (9) gilt, weil $\widetilde T_S=(3q/n)qk\ge\beta_q qk$; (12) folgt aus denselben Schranken. Global ist

$$\frac{G}{qJd}=\frac{\binom{n-1}{2}}J=\frac qn,\qquad\frac{Z+G+qP_1}{qJd}=\frac qn+\frac2{q+1}.$$

Damit sind (13), (15), (20)–(22) erfüllt: $q/n\ge3/5>\gamma_q$ und $\Gamma_q=\theta_q\gamma_q+2/(q+1)$ liegt strikt unter dem zweiten Quotienten. Die eigentliche Arraygröße ist weit oberhalb der Schranke. Der dichte Paritätszeuge sättigt K4b, aber nicht die neue Defizitkopplung.

| q | d | G | $G/(qJd)$ | $(Z+G+qP_1)/(qJd)$ |
|---:|---:|---:|---:|---:|
| 3 | 54 | 972 | 0.6000 | 1.1000 |
| 4 | 768 | 30720 | 0.6667 | 1.0667 |
| 5 | 12500 | 937500 | 0.7143 | 1.0476 |

### 5.3 Echte Arrays (4,6,4) und (5,7,5)

Die vorgegebenen gerundeten Anteile der exakt nachgezählten Konten werden unverändert verwendet. Für konservative Zahlenprüfungen nehme ich eine Abweichung von höchstens 0.001 je berichteter Quote an; die Reserven sind groß. $H_0=6,0$ und die Belegungshistogramme sind in der Lesebasis genannt.

| q | N | d | qJd | Z-Quote | G-Quote | qP₁-Quote | $(Z+G)/(qJd)$ | $(Z+G+qP_1)/(qJd)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 340 | 84 | 5040 | 0.499 | 0.042 | 0.388 | 0.541 | 0.929 |
| 5 | 4250 | 1125 | 118125 | 0.498 | 0.120 | 0.333 | 0.618 | 0.951 |

K4a: Summiert man die vier gegebenen Anteile einschließlich $( (q-1)B+H_0)/(qJd)$, ergibt sich gerundet 1.083 bzw. 1.057, gegenüber exakt $1+(q+1)/(qJ)=1.083333\ldots$ bzw. $1.057142\ldots$. Das stimmt innerhalb der Rundung. (1): Die obere Grenze für den Projektionsterm ist 0.4 bzw. 1/3. Die berichteten Werte 0.388 und 0.333 passen.

Für (2), (3) und (14) fehlen die lokalen Rohdaten; ihre Beweise sind exakte Doppelzählungen und unabhängig von der Messung. Die Abnahme hat die zugrunde liegenden Anschluss- und Schnittzählungen (K4a, $\sum T_S=U_3$) bereits an neun Mengen exakt geprüft. Die neuen Summenschranken lassen sich auch mit den berichteten Aggregaten prüfen:

- (4): Aus $W_S=X_S-3T_S$ folgt $\sum W_S\le qX$. Der Summenwert der rechten Seite in (4) ist $Q\binom n3 N+C_q qZ$. Mit den konservativen Quotenintervallen erhält man bei $q=4$ eine linke obere Schranke 10121 und rechte untere Schranke 37132, bei $q=5$ entsprechend 297085 und 1035310. Die Summenprüfung ist damit positiv. Für (5)–(7) fehlen die einzelnen Nachbarschaftsmengen und Fehler; die punktweisen Beweise gelten für jede einzelne mögliche Ebene, insbesondere auch bei den gemeldeten maximalen Belegungen 4. Es wird keine unabhängige lokale Nachzählung vorgetäuscht.
- (10): In einem echten Schnitt gilt $k\ge0$, und für ganzzahliges $k$ ist $3(Q-k)_+k\le3\lfloor Q^2/4\rfloor$. Über alle $\binom n3 B/q$ Schnitte ist die rechte Seite daher höchstens 7680 bei $q=4$ und 262500 bei $q=5$. Die linke Summe $qZ$ ist aus den Quotenintervallen mindestens 10039 bzw. 293540. Somit ist selbst diese konservative Summenprüfung erfüllt.
- (11) folgt exakt aus (2), (4); auch die aggregierte Prüfung ist damit positiv. (12) ist eine algebraische Folgerung; ohne die lokalen $k$-Werte kann sie nicht für einzelne Schnitte numerisch wiederholt werden. (8) wurde durch explizite Lösung der quadratischen Gleichung bestimmt.
- (9), (13): Nach Summation und (14) ist die relevante normierte linke Seite 0.541 bzw. 0.618, während $\gamma_q$ nur 0.130032 bzw. 0.133333 beträgt. Schon $Z$ allein reicht in beiden Messungen. Die lokale Gewichtung $3q/D(w)$ ist ohne Rohdaten nicht einzeln nachzählbar; ihre globale Summe ist die bewiesene Identität (14).
- (17), (18): Die punktweise Identität (17) ist unabhängig von den konkreten Daten. Die normierte rechte Seite von (18) beträgt $\frac{A_q}{q}(\frac2{q+1}-\frac{qP_1}{qJd})$. Aus den Quotenintervallen ist sie höchstens 0.040625 bzw. 0.0048; beide Werte liegen weit unter den berichteten $Z$-Quoten.
- (15), (20)–(22): Die normierte linke Seite der Defizitschranke (21) ist 0.929 bzw. 0.951, die verlangte rechte Seite bei $E=0$ nur 0.488422 bzw. 0.429630. Die nominellen Reserven in (21) betragen 2220.5 bzw. 61586.9 Einheiten des unnormierten Kontos (Rundungsunsicherheit höchstens 15.12 bzw. 354.38). Die resultierenden gerundeten Untergrenzen (20) sind 22 bzw. 190 (auch bei $H_0=6$ bleibt 22 unverändert). Die tatsächlichen Überschüsse 84 bzw. 1125 erfüllen diese. Die asymptotischen Ungleichungen werden nicht als endliche Behauptungen mit festem Grenzkoeffizienten an $q=4,5$ getestet.

Zur zusätzlichen Kontrolle von (2) und (17) an der Histogramminformation: Die bekannten oberen Schranken für $X$ lauten 2724 bzw. 59250. Die aus den neuen Messquoten abgeleiteten $X$-Werte sind etwa 2525 bzw. 59299; letztere scheinbare Abweichung ist innerhalb der Rundung (118125 mal 0.0005 ist 59.06). Die Untergrenze $Z\ge qJd-X_{\max}$ lautet 2316 bzw. 58875; die gerundeten $Z$-Quoten sind damit vereinbar. Es wird kein exakter neuer Rohwert aus den Dezimalquoten rekonstruiert.

### 5.4 Kontrolle der Methodengrenze an den Kalibrierungen

**Status: Beweis.** R8 ist ein zusätzliches lokales Muster, kein Satz, der die Kalibrierungen als Spezialfälle enthalten muss. Beim $C_{\rm lin}$ sind einige Ebenen leer, also liegt er außerhalb der lochfreien Klasse von M3 in §4; das robuste R4/R7-Konto wurde in §5.1 geprüft. Der Paritätszeuge besitzt $T_S=qk$ statt $T_S=0$, liegt somit außerhalb der speziellen Zeugenfamilie (23)–(27), nicht außerhalb von M3 selbst. Seine Quoten sind mit einer universellen Untergrenze aus M3 und mit der Existenz eines anderen Kontos unter $2/3+o(1)$ verträglich. Dasselbe gilt für die beiden gemessenen Arrays mit positivem $G$. Die asymptotische obere Methodengrenze (29) ist keine Obergrenze für jedes einzelne Defizitkonto; sie ist eine Obergrenze für eine universell garantierbare **Untergrenze**.

Für das neue Muster $S_1$ selbst ergibt (23) bei $q=3,4,5$ die lokalen Werte $(k,X_S,Z_S,T_S)=(2,6,12,0),(3,12,24,0),(4,20,40,0)$. Insbesondere ist (9) erfüllt, da $Z_S=2qk>\beta_q qk$. Die Wiederholungsabschätzung (18) gilt auch im Scheinkonto: Dort ist $nd-P_1=nd/3$ und somit $A_q(nd-P_1)/(qJd)=(q+1)/(3q)<2/3$. (21) gilt ebenfalls: $\Gamma_q\le2/3+4/[3(q+1)]$ (bereits weil $\gamma_q<1/3$ und $2/(q+1)-4/[3(q+1)]=2/[3(q+1)]\le1/6$). Alle Konten (25)–(28) sind exakt durch die Muster und die gewählte Rundung gegeben. Die scheinbar kleinen Überschüsse sind keine Gegenbeispiele zu den neuen endlichen Untergrenzen, sondern zeigen die fehlende globale Schließung.

## 6. Abbruch und Übergabe

**Status: Beweis (zur Gegenlese).** Stufe 1 abgeschlossen. Neue Haupthebel sind (4) (offene Zweikantenwege, binäre Ebenenmarkierungen), (9)/(14) (optimierte lokale Schranke mit exakter Anschlussgewichtung) und (17)/(18) (Projektion und Geradenwiederholung). Die endliche Schranke (20) ist ab $q=3$ gültig. Die Konstanten sind innerhalb der beiden Schranken in (12) exakt optimiert; ein Optimalitätsnachweis unter allen 3-Schnitt-Ungleichungen wird nicht behauptet.

**Status: Beweis für M3; Skizze/offen für Erweiterungen.** Stufe 2 abgeschlossen in der definierten lokalen Relaxation. Der ganzzahlige lokale Marginalzeuge benutzt eine Variante des bekannten Musters (6) und zeigt eine echte Grenze der additiven Methode, nicht eine neue obere Schranke für CAN. Für überlappungsübergreifende Kopplungen wurde kein Schluss versucht, der über die offengelegte Definition von M3 hinausginge. Insbesondere sind die gemeinsame Realisierbarkeit der Scheinkonten und das volle Ordnungsziel für echte Arrays nicht entschieden.

Ein Durchgang beendet. Kein weiterer Suchlauf, keine Literaturrecherche, keine Repo-Änderung. Die Gegenlese sollte insbesondere (3)–(7), die genaue Gewichtung in (14), die Identität (17) und die Reichweite der Marginalkonsistenz in §4 prüfen. Die kleinen Messwerte wurden nur aggregiert kontrolliert, nicht erneut aus Originalarrays berechnet.

**Bewiesen ist $c=2\sqrt{10}-6$ ohne Zusatzannahme, mit expliziter endlicher Formel für $q\ge3$; die Ordnung $\omega(q^{q-2})$ ist mit der in §4 definierten rein additiven 3-Schnitt-Methode nicht erreichbar ($\gamma^*_{\mathrm{M3}}\le2/3$, $c^*_{\mathrm{M3}}\le4$), mit zusätzlich schnittübergreifender Kopplung bleibt sie offen.**
