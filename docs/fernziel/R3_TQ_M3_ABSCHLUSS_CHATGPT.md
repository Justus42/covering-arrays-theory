# R3-TQ-M3-ABSCHLUSS — Abschluss der additiven 3-Schnitt-Methode auf der Diagonale

**Arbeitsstand:** ein Durchgang, Beweise zur unabhängigen Gegenlese, keine Repo-Statusänderung.

**Ergebnis (Beweis zur Gegenlese):** Beide Teilfragen werden asymptotisch entschieden:

$$\boxed{\lim_{q\to\infty}\rho_q=1,\qquad \gamma^*_{\rm M3}=1/3,\qquad c^*_{\rm M3}=1.}$$

Für echte Arrays folgt $\Delta(q,q+2,q)\ge (3-o(1))q^{q-2}$. Die additive M3-Methode kann den asymptotischen Leitkoeffizienten 3 nicht überschreiten. Der neue lokale Beweis benutzt eine Schwellenzerlegung der Knoten des Projektionsgraphen, nicht eine neue Kopplung über Schnitte. Das reine Scheinkonto gelingt gleichmäßig für alle lokalen Minimierer; für beliebige Profile gelingt die verlangte Quote mit einer expliziten Mischung, die nur $O(1/q)$ des Überschusses aus einem Hilfsprofil bezieht. Die endliche Formel unten liefert für $q=4,\ldots,7$ noch keine Verbesserung von M6.

## 0. Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, fixierter Commit [`cc565a212a16c9a65fab30dcf310ff6991772b72`](https://github.com/Justus42/covering-arrays-theory/commit/cc565a212a16c9a65fab30dcf310ff6991772b72) (Merge PR #268).

| Datei unter `docs/fernziel/` | Lesebereich | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_M3_ABSCHLUSS.md` | vollständig | `7fa6d0d4bfefce13f0c0d51c362b0c196d7b56e6` |
| `R3_TQ_3D_REICHWEITE_CHATGPT.md` | §§4.1, 4.3 | `8f5c7f8b3df6cfeb52cf8c6061f06031e5effc06` |
| `R3_TQ_M3_KONSTANTE_CHATGPT.md` | vollständig | `df18339fe84462fac6962dfedd14866dbb87a088` |
| `R3_TQ_GERADEN_CHATGPT.md` | §3 | `13517a923b85afb05a26c74ee48cb5025c67a643` |
| `R3_TQ_M3_GERADEN_ABNAHME_CLAUDE.md` | vollständig | `882cf037338283d201676f20c5ab6c50920a563b` |

Keine Literaturrecherche, keine Repo-Änderung. M3 stets im Sinn von §4.1/R9 (Verteilungsmarginalen, keine simultane globale Realisierung). Kein Rückgriff auf nicht genannte Lesedateien.

## 1. Teilfrage 1 — allgemeines Scheinkonto

### 1.1 Lokale Daten und ganzzahlige Rollenblöcke

**Status: Beweis.** Setze $n=q+2$, $B=q^q$, $J=\binom n2$, $M=B/q$. Für ein lochfreies Profil $S$ seien $s=|S|=q+k$, $p_i=|\pi_i(S)|$ (Projektion entlang Richtung $i$),

$$\ell_S=\sum_i(p_i-q),\quad r_S=3s-\sum_i p_i=3k-\ell_S.$$

Es gilt $0\le \ell_S\le3k$, da jede Projektion wegen Lochfreiheit mindestens $q$ Elemente hat und höchstens $s$ Elemente. $r_S$ zählt die Überschüsse über alle lokalen nichtleeren Geraden. Schreibe $X_S=3qk-Z_S$ und $T_S$ wie in M1. Die acht exakten lokalen Achsmengenhäufigkeiten werden durch die Einschlussmomente (Gesamtzahl, drei Einzel-, drei Paar-, ein Tripelindikator) bestimmt. Pro Profil gilt:

$$\sum_i\#\{w\notin S:i\text{ belegt}\}=q\sum_i p_i-3s,\qquad \sum_{i<j}\#\{w\notin S:i,j\text{ belegt}\}=X_S.$$

Die zweite Identität folgt durch Zählung der Kreuzungen je Ebene, einschließlich der drei Paare eines Dreifachanschlusses. Insbesondere $X_S\ge3T_S$, $T_S\le qk$, $0\le\rho(S)\le3$ (Nichtnegativität von $Z_S$ und $3q/n\le3$).

Erlaube zunächst eine Liste aktiver Profile $S_j$ mit ganzzahligen Blockhäufigkeiten $b_j\in6\mathbb Z_{>0}$ und $k_j\ge1$. Definiere die Blockdaten

$$D_0=\sum_j b_j k_j,\quad a_0=\sum_j b_j,\quad (x,z,t,l)=\sum_j b_j(X_{S_j},Z_{S_j},T_{S_j},\ell_{S_j}).$$

Innerhalb jeder Dreierorientierung kommen je $b_j/6$ Exemplare aller sechs Achsenpermutationen des Profils vor, auch wenn manche identisch sind. Für eine ganze Zahl $m\ge1$ verwende $m$ Blöcke und $M-ma_0$ neutrale Schnitte $S_0$. Also $a_*=ma_0\in6\mathbb Z$, $d=mD_0$ und $N=B+d$. Symmetrisiere in der Verteilung über Positionen und Werte genau wie R9. Die Verteilung der vollständigen 2-Flächenprofile ist dann für jede Erweiterungsrichtung dieselbe: für jede Rolle der dritten Achse kommen gleich viele Kopien jedes Profils vor; unabhängige Wertpermutationen machen jede festgelegte Flächenposition austauschbar. Gleiches gilt für die vollständigen Geradenprofile und für Zellen. Diese Symmetrisierung setzt keine gemeinsame Belegung eines globalen Würfels voraus.

Damit sind die folgenden Konten erzwungen und konsistent:

$$\begin{aligned}
E&=0,&X&=Jmx/3,& Z&=Jmz/3,\\
P_1&=nml/3,&R&=nm(3D_0-l)/3,& U_3&=\binom n3 mt.
\end{aligned}\tag{A1}$$

Insbesondere $P_1=nd-R$ auch bei mehrfach belegten Geraden. Für eine globale Richtung beträgt die Zahl nichtleerer Geraden $B+ml/3$, ihre Überschusssumme $d-ml/3$. Die Summe lokaler Wiederholungen in allen Schnitten ist $\binom{n-1}{2}R$, also stimmt auch diese Mehrfachzählung. Aus G3 folgt damit wieder $Z\ge(q+1)^2R/2$. Es gelten $X+Z=qJd$, $\sum_S k=\binom n3 d$, $\sum_S X_S=qX$, $\sum_S Z_S=qZ$.

### 1.2 Anschlusskonto und exakte gerichtete Konsistenz

**Status: Beweis unter den in §1.3 geprüften Zulässigkeitsbedingungen.** Definiere

$$A=(q-1)B+m(ql/3-D_0),\quad H=mx/3,\quad K=mt.$$

Je Dreierorientierung sind die acht Einschlussmomente der lokalen Außenpunkte: insgesamt $V=(q^2-1)B-d$, je Einzelrichtung $A$, je Paar $H$, für das Tripel $K$. Der Einzelwert folgt aus der Geradenzählung einschließlich $S_0$; der Paarwert aus der Rollensymmetrie und der Kreuzungszählung. Wähle das globale Konto

$$V_n=K,\quad V_2=J(H-K),\quad V_1=n[A-(n-1)(H-K)-K],\quad V_0=V-V_1-V_2-V_n,\tag{A2}$$

alle anderen Klassen null. Dann ist $V_2\ge0$, weil $x\ge3t$. Die Anzahlen je einzelnem globalem Richtungsset sind $V_2/J=H-K$, $V_1/n=A-(n-1)(H-K)-K$, $V_n=K$, $V_0$ — sämtlich ganzzahlig, da alle $b_j$ Vielfache von sechs sind. Wenn $V_0,V_1\ge0$, lässt sich das Konto symmetrisch über die globalen Richtungsmengen verteilen.

Für jedes feste Tripel stimmen die acht Einschlussmomente mit der Restriktion dieses globalen Kontos überein: $V$ insgesamt, $V_1/n+(n-1)V_2/J+V_n=A$ je Einzelrichtung, $V_2/J+V_n=H$ je Paar, $V_n=K$ für alle drei. Insbesondere sind die **exakten** Häufigkeiten pro lokalem Richtungsset $L\subseteq I$:

| $|L|$ | Häufigkeit für jedes einzelne $L$ |
|---:|---|
| 0 | $V_0+(n-3)V_1/n+\binom{n-3}{2}V_2/J$ |
| 1 | $V_1/n+(n-3)V_2/J$ |
| 2 | $V_2/J$ |
| 3 | $V_n$ |

Dies ist Inklusion-Exklusion über acht Teilmengen, nicht nur Gleichheit der ungerichteten Momente. Daher kann man pro Dreierorientierung den lokalen Punkten die externen Richtungssets entsprechend den ganzzahligen Restriktionshäufigkeiten zuweisen. Ein Dreifachanschluss stammt stets aus $D=n$; keiner der anderen lokalen Typen erhält $D=n$. Genau wie G13 gilt

$$G=\binom{n-1}2 K=(qJ/n)K,\quad \sum_S\widetilde T_S=\binom n3 K(3q/n)=qG.$$

Erstes globales Anschlussmoment: $\sum_j j V_j=nA=q(nB+P_1)-nN$. Zweites und drittes Moment: $\sum_j\binom j2V_j=JH=X$, $\sum_j\binom j3V_j=\binom n3 K=U_3$. Die Identität K4a ist äquivalent zur folgenden Formel für $V_0$:

$$\begin{aligned}
\bar\rho&=\frac{z}{qD_0}+\frac{3t}{nD_0}=\frac{\sum_j b_j k_j\rho(S_j)}{D_0},\\
F&=qJ(1-\bar\rho/3)+q+1-\frac{qn l}{3D_0},\\
V_0&=Fd-(q-1)B.
\end{aligned}\tag{A3}$$

Zur direkten Kontrolle: $X-G=V_2+(n-1)V_n$, $V_0=V+X-G-nA$, und Einsetzen von A1 liefert A3. Kein freier Restterm. Insbesondere lautet die Defizitquote genau

$$\boxed{\frac{Z+G+qP_1}{qJd}=\frac{\bar\rho}{3}+\frac{P_1}{Jd},\qquad 0\le\frac{P_1}{Jd}\le\frac{2}{q+1}.}\tag{A4}$$

Alle intrinsischen lokalen Ungleichungen gelten an den verwendeten tatsächlichen Profilen; ihre additiven Summen und die zugelassenen Anschlussgewichte sind durch A1–A3 konsistent. Die Behauptung gilt für M3 mit Verteilungsmarginalen im Sinne der Lesebasis.

### 1.3 Rundung, Positivität und Reichweite des Lemmas

**Status: Beweis.** Sofern $F>0$, setze

$$m=\left\lceil\frac{(q-1)B}{FD_0}\right\rceil,\quad d=mD_0,\quad a_*=ma_0.$$

Dann $0\le V_0<FD_0$, ganzzahlig wegen $b_j\in6\mathbb Z$ und $qJ/n=\binom{n-1}2$. Für die reine Konstruktion mit einem Profil $S$, $b_1=6$, genügen exakt $F>0$, $ma_0\le M$ und $V_1\ge0$ (A2). Diese Bedingungen gelten **gleichmäßig für alle Profile mit $\rho(S)\le1$** für hinreichend große $q$: Denn

$$F\ge (2/3)qJ+q+1-qn\sim q^3/3.$$

Ferner $F=O(q^3)$, $D_0=6k=O(q^3)$; folglich $d=O(B/q^2)+O(q^3)$ und $a_*\le d=o(M)$. Weiter $V_n=mt\le qd$, $V_2\le X\le qJd=O(qB)$, $V_0=O(q^6)$, $V\sim q^2B$. Somit $V_1=V-V_0-V_2-V_n\ge0$ für große $q$. Dies beweist die **reine** Konstruktion für jeden lokalen Minimierer, da $S_2$ stets Quote 1 besitzt. Dasselbe Argument gilt für $\rho(S)\le3-\varepsilon$ bei festem $\varepsilon>0$.

Die reine Konstruktion mit erzwungener Sechserteilbarkeit braucht nicht für alle Profile zu funktionieren: Für $S=[q]^3$ sind $k=q^3-q$, $\rho=3$, $F=1/(q+1)$, und A3 verlangt $a_*\ge M$, also $a_*=M$. Für ungerade $q$ ist $M$ nicht durch sechs teilbar. Dieses Beispiel widerlegt nicht die Existenz eines Kontos ohne überflüssige Rollenteilbarkeit für das symmetrische Vollprofil, zeigt aber, weshalb die reine Rundung nicht pauschal behauptet werden darf.

**Allgemeines Lemma in der verlangten asymptotischen Quote (Beweis, mit Hilfsprofil).** Für ein beliebiges $S$ verwende im Block neben $S$ das Profil $S_2$, mit $k_2=q-2$ und Blockhäufigkeiten

$$b_S=6qk_2,\qquad b_{S_2}=72k.$$

Falls $S=S_2$, darf man beide Beiträge zusammenfassen. Der Anteil von $S_2$ am Überschuss beträgt $\lambda=12/(q+12)$. Somit

$$\bar\rho=(1-\lambda)\rho(S)+\lambda,\qquad \bar\rho\le3-2\lambda,\qquad |\bar\rho-\rho(S)|\le2\lambda.$$

Hier ist $D_0=6kk_2(q+12)=O(q^5)$. Gleichmäßig in $S$ gilt

$$F\ge \frac{2\lambda}{3}qJ+q+1-qn=(3+o(1))q^2.$$

Insbesondere $F\ge2q^2$ für hinreichend große $q$, also $d\le B/(2q)+O(q^5)$, $a_*\le d<M$. Die grobe Schranke $X\le qJd$ wäre für diese Mischung nicht ausreichend für Positivität. Stattdessen gilt, da $q/n<1$,

$$0\le V_2=X-Jmt\le X-(qJ/n)mt=qJd(1-\bar\rho/3)=Fd-(q+1)d+qP_1.$$

Die letzte Größe ist höchstens $(q-1)B+V_0+qnd=O(qB)$, da $V_0=O(q^8)$ und $d=O(B/q)$. Außerdem $V_n\le qd=O(B)$ und $V\sim q^2B$. Deshalb $V_1\ge0$ gleichmäßig für große $q$. Zusammen mit A4 folgt

$$\boxed{\left|\frac{Z+G+qP_1}{qJd}-\frac{\rho(S)}3\right|\le\frac{8}{q+12}+\frac{2}{q+1}=O(q^{-1}).}\tag{A5}$$

Damit ist das allgemeine Scheinkonto-Lemma asymptotisch bewiesen. Präzisierung: Wenn „zu jedem $S$“ ausschließlich aktive Kopien von $S$ und inaktive Kopien von $S_0$ meint, ist der Beweis nur unter den genannten Zulässigkeitsbedingungen geführt; die allgemeine Fassung A5 nutzt $S_2$ als Hilfsprofil. Alle Minimierer benötigen dieses Hilfsprofil nicht.

### 1.4 Exakte Reduktion der Methodengrenze

**Status: Beweis.** Für jedes zulässige M3-Konto mit $d>0$ gilt, weil $\widetilde T_S\ge(3q/n)T_S$ und $\sum_S k=\binom n3d$,

$$\frac{Z+G+qP_1}{qJd}\ge\frac{Z+G}{qJd}\ge\rho_q/3.$$

Umgekehrt wähle für jedes $q$ einen lokalen Minimierer $S$ (endliche nichtleere Minimierungsmenge, $\rho_q\le1$). Die reine Konstruktion liefert für alle genügend großen $q$ ein Konto mit Quote höchstens $\rho_q/3+2/(q+1)$. Bezeichne das Infimum der globalen Quote innerhalb M3 bei festem $q$ mit $g^*_q$. Damit

$$\boxed{\rho_q/3\le g^*_q\le\rho_q/3+2/(q+1),\qquad \gamma^*_{\rm M3}=\liminf_{q\to\infty}g^*_q=\tfrac13\liminf_{q\to\infty}\rho_q.}\tag{A6}$$

Es entsteht kein Uniformitätsproblem durch wechselnde Minimierer, weil die Rundungs- und Positivitätsabschätzungen in §1.3 uniform in $S$ sind. Dies schließt die in der Abnahme als C markierte Reduktion.

## 2. Teilfrage 2(a) — asymptotischer Wert der lokalen Quote

### 2.1 Drei Schranken für offene Zweikantenwege

**Status: Beweis.** Sei $S\subseteq[q]^3$ lochfrei, $s=q+k$ mit $k\ge1$. Im tripartiten Projektionsgraphen sind die Knoten die Koordinatenwerte in den drei Rollen, die Kanten die in $S$ vorkommenden Paare. Für einen Knoten $v$ seien $m_v$ die Zeilenzahl in seiner Ebene und $a_v,b_v$ die beiden Nachbarschaftsgrade. Dann

$$\sum_v(m_v-1)=3k,\quad m_v\le k+1,\quad a_v,b_v\le h:=\min(q,k+1).$$

Ferner $X_S=\sum_v(a_vb_v-m_v)$; alle Summanden sind nichtnegativ. Nach R1 ist $W_S=X_S-3T_S$ die Zahl offener Zweikantenwege (Weg mit Endknoten in verschiedenen Rollen, ohne Kante zwischen ihnen).

**Kleine Überschüsse.** Aus $a_v,b_v\le m_v$ folgt

$$W_S\le X_S\le\sum_v m_v(m_v-1)\le3k(k+1).\tag{L1}$$

**Große Überschüsse.** Für eine Kante $uv$ seien $A,B$ die Nachbarschaftsmengen in der dritten Rolle. $|A\triangle B|\le q$. Jeder offene Zweikantenweg wird von genau zwei seiner Kanten erfasst, während ein Dreieck keinen Beitrag leistet. Der Projektionsgraph hat höchstens $3s$ Kanten, also

$$W_S=\tfrac12\sum_{uv\text{ Kante}}|A\triangle B|\le\tfrac32 q(q+k).\tag{L2}$$

Hier wird über **verschiedene Graphkanten**, nicht über Zeileninzidenzen summiert. Damit sind $W_S\le2qk$ für $k\ge3q$ und, nach L1, für $k\le q/2$ bei $q\ge6$ gesichert.

**Mittlere Überschüsse — entscheidender Schritt.** Wähle eine ganze Schwelle $1\le L\le q$. Nenne $v$ hoch, falls **beide** Nachbarschaftsgrade größer als $L$ sind, sonst niedrig. Sei $H$ die Anzahl hoher Knoten. Weil jeder hohe Knoten $m_v-1\ge L$ erfüllt,

$$H\le H_0(L,k):=\min(3q,\lfloor3k/L\rfloor).\tag{L3}$$

Für einen niedrigen Knoten, o.B.d.A. $a_v\le L$, gilt $a_vb_v-m_v\le a_v(b_v-1)\le L(m_v-1)$. Die niedrigen Knoten tragen daher insgesamt höchstens $3Lk$ zu $X_S$ bei.

Für einen hohen Knoten gilt $a_vb_v-m_v\le a_vb_v\le h(a_v+b_v)/2$, weil beide Grade höchstens $h$ sind. Die Summe der beiden Grade über hohe Knoten ist genau die Anzahl der Hoch-Niedrig-Kanten plus zweimal die Anzahl der Hoch-Hoch-Kanten. Jede Kante des Graphen liegt in mindestens einem Zeilendreieck. Jedes Zeilendreieck enthält höchstens zwei Hoch-Niedrig-Kanten; also gibt es höchstens $2s$ **verschiedene** Hoch-Niedrig-Kanten. Die Zahl der Hoch-Hoch-Kanten ist höchstens $\binom H2$ (die tripartite Struktur könnte hier noch ausgenutzt werden). Folglich

$$\boxed{W_S\le X_S\le 3Lk+h(q+k)+\frac h2 H(H-1)\le3Lk+h(q+k)+\frac h2H_0(H_0-1).}\tag{L4}$$

Dies ist die neue Abschätzung. Sie behandelt auch mehrfach belegte Geraden: Die Kanten werden als Mengen gezählt, nicht mit ihrer Zeilenmultiplikität. Eine Zeile mit drei hohen Knoten hat gar keine Hoch-Niedrig-Kante; sämtliche Hoch-Hoch-Kanten sind im separaten, kleinen Fehlerbudget erfasst. Eine hohe Ebene mit vielen Geradenwiederholungen schadet daher nicht.

### 2.2 Uniformer asymptotischer Grenzwert

**Status: Beweis.** Im mittleren Bereich $q/2<k<3q$ gilt

$$\frac{h(q+k)}{qk}\le2+3/q.$$

Für $k\ge q$ folgt dies sogar ohne $3/q$ aus $h\le q$. Für $k<q$ benutze $h\le k+1$, $k(q+k)\le2qk$ und $(q+k)/(qk)=1/k+1/q\le3/q$. Weiter ergibt L3

$$\frac{hH(H-1)}{2qk}\le\frac{9k}{2L^2}\le\frac{27q}{2L^2}.$$

Mit $L=\lceil q^{2/3}\rceil\le q$ folgt für $q\ge6$ aus L4 und den äußeren Bereichen L1–L2 einheitlich

$$\boxed{\frac{W_S}{qk}\le 2+\frac{33}{2}q^{-1/3}+\frac6q.}\tag{L5}$$

Tatsächlich $3L/q\le3q^{-1/3}+3/q$, $27q/(2L^2)\le(27/2)q^{-1/3}$. Nun ist $Z_S+3T_S=3qk-W_S$ und $Z_S\ge0$. Deshalb

$$\begin{aligned}
\rho(S)&=\frac{Z_S+(3q/n)T_S}{qk}\ge\frac qn\left(3-\frac{W_S}{qk}\right)\\
&\ge\frac q{q+2}\left(1-\frac{33}{2}q^{-1/3}-\frac6q\right).
\end{aligned}\tag{L6}$$

Die rechte Seite ist $1-o(1)$, unabhängig von $S$. Zusammen mit dem expliziten $S_2$ (M3b) ist somit

$$\boxed{\rho_q=1-o(1)\ \text{im Sinne }\ \lim_{q\to\infty}\rho_q=1.}\tag{L7}$$

Keine Behauptung, dass $\rho_q=1$ für alle endlichen $q$ gilt. Die große Fehlerkonstante in L6 ist bewusst nicht optimiert; sie genügt für den Grenzwert. Insbesondere ist Teilfrage 2(a), nicht 2(b), erfüllt.

### 2.3 Endliche Formel analog M6

**Status: Beweis.** Um den asymptotischen Beweis endlich auszuwerten, ohne die Schwellenfehler zu vergröbern, definiere für $1\le k\le q^3-q$

$$\begin{aligned}
u_q(k)=\min\bigg\{&3k(k+1),\ \tfrac32 q(q+k),\\
&\min_{1\le L\le q}\left[3Lk+h(q+k)+\tfrac h2 H_0(L,k)(H_0(L,k)-1)\right]\bigg\},\\
b'_q=\min_{1\le k\le q^3-q}\max\left\{&\frac{1-q^{-2}}2,\ \frac q{q+2}\left(3-\frac{u_q(k)}{qk}\right)\right\}.
\end{aligned}\tag{L8}$$

Hier ist $h=\min(q,k+1)$. L1–L4 und M2 geben $\rho_q\ge b'_q$, und §2.2 gibt $b'_q\to1$. Die zusätzliche Maximumsbildung bewahrt die bisherige endliche Schranke.

Setze genau wie M5

$$\Gamma'_q=\left(1-\frac{2q}{(q+1)^2}\right)\frac{b'_q}{3}+\frac2{q+1}.$$

Dann liefert dieselbe Summation und dieselbe Verwendung von $Z\ge(q+1)^2(nd-P_1)/2$:

$$\boxed{d\ge\left\lceil\frac{(q-1)q^q+H_0}{qJ(1-\Gamma'_q)+q+1}\right\rceil.}\tag{L9}$$

In L9 bezeichnet $H_0$ wie in K4a die globale Zahl unüberdeckter Außenpunkte, nicht die Schwellenfunktion $H_0(L,k)$ aus L3. Der Nenner ist positiv, da $b'_q\le\rho_q\le1$ und $\Gamma'_q\le1/3+2/(q+1)<1$ für $q\ge3$. Für echte Arrays darf für eine universelle Untergrenze $H_0=0$ gesetzt werden.

| $q$ | $b'_q$ | $\Gamma'_q$ | $\Delta\ge$ | CAN $\ge$ |
|---:|---:|---:|---:|---:|
| 4 | 15/32 | 81/160 | 23 | 279 |
| 5 | 12/25 | 101/225 | 196 | 3321 |
| 6 | 35/72 | 617/1512 | 2192 | 48848 |
| 7 | 24/49 | 37/98 | 29973 | 853516 |

Diese exakten Werte (Rechnung §4) fallen mit M6 zusammen. Der Fortschritt liegt in der Asymptotik, nicht in diesen kleinen Tabellenzellen. Wegen $\Gamma'_q\to1/3$, $J\sim q^2/2$ folgt für echte Arrays

$$\boxed{\Delta(q,q+2,q)\ge(3-o(1))q^{q-2}.}\tag{L10}$$

## 3. Prüfpflicht, Zeugen und Konsequenz

**Status: Beweis (symbolische Prüfung und exakte Nachzählung).** Die folgenden Profile sind die der Lesebasis; $Q=q-1$, $k_2=q-2$. Der vorgeschriebene $q=3$-Zeuge besitzt eine natürliche Fortsetzung $S_3(q)=\{(0,b,b):b\in[q]\}\cup\{(a,0,a):a\ne0\}$ (Werte ab 0). Dies ist keine Familie unterhalb 1 im Grenzwert: Die beiden vollen Ebenen liefern $2qQ$ Kreuzungen, die $Q$ Zweierflächen weitere $2Q$. Genau die Punkte $(0,0,b)$ für $b\ne0$ sind zusätzliche Dreiecke, also $T_S=Q$. Damit

$$\rho(S_3(q))=1-2/q+3/(q+2)=1+(q-4)/(q(q+2)).$$

| Profil | $k$ | $X_S$ | $Z_S$ | $T_S$ | $W_S$ | $\rho$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $S_0$ | 0 | 0 | 0 | 0 | 0 | – |
| $S_1$ | $Q$ | $qQ$ | $2qQ$ | 0 | $qQ$ | 2 |
| $S_2$ | $k_2$ | $2qk_2$ | $qk_2$ | 0 | $2qk_2$ | 1 |
| Muster (6) | $Q$ | $(q+4)Q$ | $(2q-4)Q$ | $Q$ | $(q+1)Q$ | $2-4/q+3/(q+2)$ |
| $S_3(q)$ | $Q$ | $2(q+1)Q$ | $(q-2)Q$ | $Q$ | $(2q-1)Q$ | $1+(q-4)/(q(q+2))$ |
| K2 | $qQ$ | $3q^2Q$ | 0 | $q^2Q$ | 0 | $3q/(q+2)$ |

**Prüfung der neuen Ungleichungen:** L1 gilt direkt an den Tabellenwerten (für $S_2$: $2qk_2\le3k_2(k_2+1)$ ab $q=3$; für $S_3$: $2(q+1)Q\le3qQ$). L2 gilt durch Einsetzen der $W_S$-Spalte, einschließlich K2 mit $W=0$. Für L3/L4 sind die Profile der hohen Knoten explizit: In $S_0$ keine; in $S_1$ und Muster (6) bei $L\ge2$ nur der Knoten der vollen Ebene, in $S_2$ bei $2\le L<q-1$ die beiden Knoten der partiellen Permutationen, in $S_3$ bei $2\le L<q$ die beiden vollen Ebenen; in K2 alle $3q$ Knoten für $L<q$, sonst keine. Bei $L=1$ treten zusätzlich die Zweierflächen mit beiden Graden 2 hinzu; $S_1$ hat solche nicht (seine Zweierflächen liegen auf Geraden). Die exakte Prüfung unten zählt alle Grade und testet L3/L4 für **jede** Schwelle $1\le L\le q$ und alle vorgeschriebenen Profile für $q=3,\ldots,7$. L5–L6 sind Folgerungen derselben Ungleichungen (bei $q\ge6$); insbesondere wird der $q=3$-Zeuge durch keine endliche Schranke L8 verboten. $S_0$ erfüllt die unnormierten Aussagen mit $X=W=0$; seine Quote bleibt undefiniert. Die Anschlussidentitäten A1–A4 werden zusätzlich mit den genannten Profilen, einem Profil mit wiederholter Gerade und dem Vollwürfel direkt geprüft (siehe §4).

| $q$ | $\rho(S_1)$ | $\rho(S_2)$ | $\rho((6))$ | $\rho(S_3(q))$ | $\rho(K2)$ | bewiesene obere Schranke für $\rho_q$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 19/15 | **14/15** | 9/5 | 14/15 |
| 4 | 2 | 1 | 3/2 | 1 | 2 | 1 |
| 5 | 2 | 1 | 57/35 | 36/35 | 15/7 | 1 |
| 6 | 2 | 1 | 41/24 | 25/24 | 9/4 | 1 |

Die Tabelle behauptet keine vollständige Optimierung der endlichen $\rho_q$. Bei $q=3$ ist insbesondere nur die von Claude genannte Vollständigkeit bis $k=4$ bekannt.

**Status: Beweis (Methodengrenze).** A6 und L7 geben $\gamma^*_{\rm M3}=1/3$. In der Normierung der Lesebasis $c^*_{\rm M3}=2/(1-\gamma^*_{\rm M3})-2=1$. Das bereits abgenommene reine $S_2$-Konto allein hätte für die obere Seite ausgereicht; es liefert $d=(3+o(1))q^{q-2}$ und Quote $1/3+2/(q+1)$, weshalb kein universeller additiver M3-Beweis einen größeren asymptotischen Leitkoeffizienten als 3 erzwingen kann. Dies ist keine obere Schranke für echte Arrays.

## 4. Reproduzierbare Rechnung

**Status: Beweis (endliche exakte Prüfung, nicht Ersatz der allgemeinen Beweise).** Folgender Python-Code wurde lokal ausgeführt. Er prüft alle Schwellen in L3–L4, L1–L2, die lokalen Momentidentitäten, die endliche Formel L8–L9 sowie für $q=16,32,64$ die gemischten Konten einschließlich aller acht gerichteten Achsmengen, Ganzzahligkeit, K4a, Geradenwiederholungen und Positivität; außerdem das reine $S_2$-Konto. Für die asymptotische Zulässigkeit wird keine numerische Schwelle behauptet. Keine Repo-Dateien wurden angelegt.

```python
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb,ceil

def stats(q,S):
    n=q+2;k=len(S)-q
    P=[{tuple(x[j] for j in range(3) if j!=i) for x in S} for i in range(3)]
    X=Z=0;degrees=[]
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        for v in range(q):
            A=[x for x in S if x[i]==v];m=len(A)
            assert m
            a,b=(len({w[j] for w in A}) for j in js)
            X+=a*b-m;Z+=q*(m-1)-(a*b-m)
            degrees.append((a,b,m))
    hist=[0]*8
    for w in product(range(q),repeat=3):
        if w in S:continue
        mask=sum(1<<i for i in range(3) if tuple(w[j] for j in range(3) if j!=i) in P[i])
        hist[mask]+=1
    T=hist[7];W=X-3*T;ell=sum(map(len,P))-3*q
    assert X==sum(comb(i.bit_count(),2)*x for i,x in enumerate(hist))
    assert W>=0 and X+Z==3*q*k
    assert W<=F(3*q*(q+k),2) and X<=3*k*(k+1)
    h=min(q,k+1)
    for L in range(1,q+1):
        H=sum(min(a,b)>L for a,b,m in degrees)
        H0=min(3*q,3*k//L)
        assert H<=H0
        assert X<=3*L*k+h*(q+k)+F(h*H*(H-1),2)
        assert X<=3*L*k+h*(q+k)+F(h*H0*(H0-1),2)
    return k,X,Z,T,ell,hist

def patterns(q):
    R=range(q)
    return dict(S0={(a,a,a) for a in R},S1={(0,b,b) for b in R}|{(a,a,a) for a in R if a},S6={(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in R if a},S2={(0,b,b) for b in R if b}|{(a,0,(a+1)%q) for a in R if a},Q3={(0,b,b) for b in R}|{(a,0,a) for a in R if a},K2={(a,b,(-a-b)%q) for a,b in product(R,repeat=2)},Repeat={(a,a,a) for a in R}|{(0,0,1)},Full=set(product(R,repeat=3)))

def beta(q):
    def b(k):
        h=min(q,k+1)
        w=min(F(3*k*(k+1)),F(3*q*(q+k),2))
        for L in range(1,q+1):
            H=min(3*q,3*k//L)
            w=min(w,3*L*k+h*(q+k)+F(h*H*(H-1),2))
        return max(F(q*q-1,2*q*q),F(q,q+2)*(3-w/(q*k)))
    return min(b(k) for k in range(1,q**3-q+1))

def account(q,ss,weights,s0):
    n=q+2;J=comb(n,2);B=q**q;M=B//q
    D0=sum(w*s[0] for w,s in zip(weights,ss));a0=sum(weights)
    x,z,t,l=[sum(w*s[i] for w,s in zip(weights,ss)) for i in range(1,5)]
    Fq=q*J-F(J*z,3*D0)-F(q*J*t,n*D0)+q+1-F(q*n*l,3*D0)
    assert Fq>0
    b=ceil(F((q-1)*B,1)/(D0*Fq));d=b*D0;a=b*a0
    X=J*b*x//3;Z=J*b*z//3;R=n*b*(3*D0-l)//3;P=n*d-R
    Vn=b*t;V2=X-J*Vn;G=comb(n-1,2)*Vn;V0=Fq*d-(q-1)*B
    V=(q*q-1)*B-d;V1=V-V0-V2-Vn
    assert all(v>=0 and int(v)==v for v in (V0,V1,V2,Vn)) and a<=M and a%6==0
    V0,V1=int(V0),int(V1)
    assert V1%n==0 and V2%J==0
    assert V1+2*V2+n*Vn==q*(n*B+P)-n*(B+d)
    assert (q*J+q+1)*d==(q-1)*B+V0+Z+G+q*P
    assert 2*Z>=(q+1)**2*R
    # eight exact masks per orientation: uniform permutations of local axes
    for mask in range(8):
        j=mask.bit_count()
        count=F((M-a)*sum(v for m,v in enumerate(s0[5]) if m.bit_count()==j),comb(3,j))
        count+=sum(F(b*w*sum(v for m,v in enumerate(s[5]) if m.bit_count()==j),comb(3,j)) for w,s in zip(weights,ss))
        glob=(V0+(n-3)*(V1//n)+comb(n-3,2)*(V2//J) if j==0 else V1//n+(n-3)*(V2//J) if j==1 else V2//J if j==2 else Vn)
        assert count==glob,(q,mask,count,glob)
    rho=F(z,D0*q)+F(3*t,n*D0)
    assert F(Z+G+q*P,q*J*d)==rho/3+F(P,J*d)
    return Fq,d,a,M

if __name__=='__main__':
    for q in range(3,8):
        print('q',q)
        for name,S in patterns(q).items():
            k,X,Z,T,l,_=stats(q,S)
            print(name,k,X,Z,T,3*k-l,str(F(Z,q*k)+F(3*T,(q+2)*k)) if k else '-')
        b=beta(q);n=q+2;J=comb(n,2);B=q**q;g=(1-F(2*q,(q+1)**2))*b/3+F(2,q+1)
        d=ceil(F((q-1)*B)/(q*J*(1-g)+q+1))
        print('beta Gamma d CAN',b,g,d,B+d)
    for q in (16,32,64):
        ss={name:stats(q,S) for name,S in patterns(q).items()}
        for name,s in ss.items():
            if name=='S0':continue
            account(q,[s,ss['S2']],[6*q*(q-2),72*s[0]],ss['S0'])
        account(q,[ss['S2']],[6],ss['S0'])
        print('mixed accounts q',q,': 7/7; pure S2: 1/1; eight masks each')

```

**Rohausgabe (unverändert):** Spalten je Muster: Name, k, X, Z, T, r, rho.

```text
q 3
S0 0 0 0 0 0 -
S1 2 6 12 0 2 2
S6 2 14 4 2 0 19/15
S2 1 6 3 0 0 1
Q3 2 16 2 2 0 14/15
K2 6 54 0 18 0 9/5
Repeat 1 2 7 0 1 7/3
Full 24 0 216 0 54 3
beta Gamma d CAN 4/9 16/27 4 31
q 4
S0 0 0 0 0 0 -
S1 3 12 24 0 3 2
S6 3 24 12 3 0 3/2
S2 2 16 8 0 0 1
Q3 3 30 6 3 0 1
K2 12 144 0 48 0 2
Repeat 1 2 10 0 1 5/2
Full 60 0 720 0 144 3
beta Gamma d CAN 15/32 81/160 23 279
q 5
S0 0 0 0 0 0 -
S1 4 20 40 0 4 2
S6 4 36 24 4 0 57/35
S2 3 30 15 0 0 1
Q3 4 48 12 4 0 36/35
K2 20 300 0 100 0 15/7
Repeat 1 2 13 0 1 13/5
Full 120 0 1800 0 300 3
beta Gamma d CAN 12/25 101/225 196 3321
q 6
S0 0 0 0 0 0 -
S1 5 30 60 0 5 2
S6 5 50 40 5 0 41/24
S2 4 48 24 0 0 1
Q3 5 70 20 5 0 25/24
K2 30 540 0 180 0 9/4
Repeat 1 2 16 0 1 8/3
Full 210 0 3780 0 540 3
beta Gamma d CAN 35/72 617/1512 2192 48848
q 7
S0 0 0 0 0 0 -
S1 6 42 84 0 6 2
S6 6 66 60 6 0 37/21
S2 5 70 35 0 0 1
Q3 6 96 30 6 0 22/21
K2 42 882 0 294 0 7/3
Repeat 1 2 19 0 1 19/7
Full 336 0 7056 0 882 3
beta Gamma d CAN 24/49 37/98 29973 853516
mixed accounts q 16 : 7/7; pure S2: 1/1; eight masks each
mixed accounts q 32 : 7/7; pure S2: 1/1; eight masks each
mixed accounts q 64 : 7/7; pure S2: 1/1; eight masks each
```

## 5. Abbruch und Übergabe

**Status: Beweis zur Gegenlese.** Ein Durchgang abgeschlossen. Teilfrage 2(a) ist durch L1–L7 entschieden; kein zweiter Optimierungsdurchgang. Für die unabhängige Prüfung sind besonders die Zählung verschiedener Hoch-Niedrig-Kanten über Zeilendreiecke in L4, der Übergang L4→L5, die gerichteten acht Marginalen A2 und der Positivitätstrick für $V_2$ in der gemischten Konstruktion relevant. Offen bleibt nur die exakte endliche lokale Mindestquote; sie wird hier weder behauptet noch benötigt. Die neue endliche Schranke verbessert die Werte $q=4,\ldots,7$ nicht. Die reine Konstruktion für beliebige Profile mit $\rho$ nahe 3 wird nicht pauschal behauptet; für das allgemeine asymptotische Lemma genügt A5 mit Hilfsprofil, für die exakte Reduktion genügt die reine Konstruktion für alle Minimierer.

**Das Scheinkonto-Lemma aus Teilfrage 1 ist in der verlangten asymptotischen Quote bewiesen (rein für alle Minimierer, allgemein mit $O(1/q)$ Hilfsüberschussanteil); es gilt exakt $\rho_\infty=1$, $\gamma^*_{\rm M3}=1/3$ und $c^*_{\rm M3}=1$.**
