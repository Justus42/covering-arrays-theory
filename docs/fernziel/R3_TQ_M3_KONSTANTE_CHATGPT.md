# R3-TQ-M3-KONSTANTE — Verengung beider Seiten des Methodenintervalls

**Arbeitsstand:** ein Durchgang, eigene Beweise zur Gegenlese, keine Repo-Statusänderung.

**Ergebnis (Beweis):** Für alle ganzzahligen $q\ge3$ gilt

$$\boxed{(1-q^{-2})/2\le\rho_q\le1.}$$

Die asymptotische lokale Untergrenze steigt von 0,418861 auf 0,5 (+19,37 %). Ein neuer Zeuge mit Quote 1 und $T_S=0$ trägt zugleich ein verbessertes additives Scheinkonto. Damit

$$\boxed{\Delta(q,q+2,q)\ge (12/5-o(1))q^{q-2},\qquad 1/6\le\gamma^*_{\rm M3}\le1/3,\qquad 2/5\le c^*_{\rm M3}\le1.}$$

Das Scheinkonto ist kein echtes Array; die obere Schranke gilt ausschließlich für M3 mit Verteilungsmarginalen wie in der abgenommenen Lesebasis.

## 0. Lesebasis

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, `main`, fixierter Commit [`fd5f4d26822543bc595408120d23f8a14f20bde7`](https://github.com/Justus42/covering-arrays-theory/commit/fd5f4d26822543bc595408120d23f8a14f20bde7).

| Datei unter `docs/fernziel/` | Lesung | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_M3_KONSTANTE.md` | vollständig | `240e7601d52368fe00ba02605c0a660f7aa788e1` |
| `R3_TQ_3D_REICHWEITE_CHATGPT.md` | vollständig, R1–R9 | `8f5c7f8b3df6cfeb52cf8c6061f06031e5effc06` |
| `R3_TQ_3D_REICHWEITE_ABNAHME_CLAUDE.md` | vollständig | `e7a9e546dd62b1bb1c1e4494abd49f62d66244a0` |
| `R3_TQ_SCHEINKONTO_PRUEFUNG_CLAUDE.md` | vollständig | `4aa42e17b9c39e4d9d709b454e539074f8453b9d` |
| `R3_TQ_ORDNUNG_CHATGPT.md` | Muster (6) samt Beschreibung gemäß Prüfpflicht | `73de8c00b21b6fce2fb52f51cfdb53ba77abaefe` |

Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung von Auftrag B. Eigene exakte Nachzählung in §4.

## 1. Teilfrage 1: lokales Minimum

Notation: $n=q+2$, $Q=q-1$, $S\subseteq[q]^3$, $k=|S|-q$, $e_i$ leere Ebenen in Klasse $i$, $e=\sum_i e_i$. Eine nichtleere Ebene mit $m$ Punkten und Projektionsgrößen $a,b$ hat $\delta=q(m-1)-(ab-m)$. $Z_S$ summiert die $\delta$, $X_S$ die $ab-m$, $T_S$ zählt Außenpunkte mit drei lokalen Achsen. Nach R1 gilt für die offenen Zweikantenwege im Projektionsgraphen $W_S=X_S-3T_S=q(3k+e)-Z_S-3T_S$.

$$\rho_q:=\min_{e=0,\ k\ge1}\frac{Z_S+(3q/n)T_S}{qk}.$$

### 1.1 M1: verkleinerter Preis einer gemischt markierten Kante

**Status: Beweis.** Setze $C_q=(q+1)/(q-1)$, $h=\min(Q,k+\max_i e_i)$. Dann gilt sogar mit Löchern

$$\boxed{W_S\le h|S|+C_qZ_S.}\tag{M1}$$

Für $e=0$ ist $h=\min(Q,k)$. In jeder Ebenenklasse ist $\sum_{F\text{ nichtleer}}(m_F-1)=k+e_i\ge0$. Daher hat jede nichtleere Ebene $m_F\le k+e_i+1$. Jeder Nachbarschaftsgrad eines nichtisolierten Knotens ist höchstens $m_F$ und höchstens $q$, also höchstens $h+1$.

Übernimm exakt die binäre Markierung und Fehler $\eta$ aus R2: niedrig für $m\le(q+1)/2$ mit $\eta=a-1,b-1$; hoch sonst mit $\eta=q-a,q-b$. Isolierte Knoten spielen keine Rolle. Für eine Graphkante $uv$ seien $A,B$ die Nachbarschaftsmengen im dritten Teil. Da jede Kante zu einer Zeile gehört, ist $A\cap B\ne\varnothing$.

- Beide Markierungen niedrig: $|A\triangle B|\le |A|+|B|-2=\eta_{u,c}+\eta_{v,c}$.
- Beide hoch: $|A\triangle B|\le2q-|A|-|B|=\eta_{u,c}+\eta_{v,c}$.
- Verschieden, o.B.d.A. $u$ niedrig und $v$ hoch: $|A\triangle B|\le |A|+|B|-2\le(|A|-1)+h\le h+\eta_{u,c}+\eta_{v,c}$.

Damit ersetzt man (5) in R2 durch

$$|A\triangle B|\le h\,\mathbf1_{\{u,v\text{ verschieden markiert}\}}+\eta_{u,c}+\eta_{v,c}.\tag{M1a}$$

Summiere über alle drei Kanten jeder Zeile (jede Graphkante wird mindestens einmal gezählt, alle Terme sind nichtnegativ). Jede Zeile besitzt höchstens zwei verschieden markierte Paare. Durch R1 (3) und die bereits abgenommene Ebenenabschätzung R2 (7) folgt

$$W_S\le h|S|+\tfrac12\sum_v m_v(\eta_{v,a}+\eta_{v,b})\le h|S|+C_qZ_S.$$

Dies beweist M1. Der Gewinn ist die Nutzung von $m_F\le k+1$ auf der Kante statt nur im Flächendefizit (10). ∎

### 1.2 M2: gleichmäßige Untergrenze

**Status: Beweis.** Sei $e=0$, $k>0$, $s=Q/q$, $L_q=1+C_q=2/s$. Aus R1 und M1 folgt

$$L_qZ_S+3T_S\ge 3qk-\min(Q,k)(q+k).\tag{M2a}$$

Wegen $L_q\ge n/q$ und $T_S\ge0$ gilt für $r=k/q$

$$\frac{Z_S+(3q/n)T_S}{qk}\ge\frac{s}{2}\begin{cases}2-r,&0<r\le s,\\ 3-s-s/r,&r\ge s.\end{cases}\tag{M2b}$$

Der erste Ast ist fallend, der zweite steigend. Beide treffen sich bei $r=s$; dieser Wert ist auch für ganzzahliges $k$ zugelassen. Somit

$$\boxed{\rho_q\ge b_q:=\frac{s(2-s)}2=\frac12(1-q^{-2}).}\tag{M2}$$

Für $k=0,e=0$ gilt die unnormierte Form trivial, mit $Z_S=T_S=0$. ∎

**Status: Beweis.** Die Verbesserung gilt auch endlich: Der alte zweite Ast aus (12) ist bei $r=s$ bereits strikt größer als beim alten Schnittpunkt $r_q<s$, und der neue Mindestwert ist genau sein Wert bei $s$. Der asymptotische relative Gewinn ist $0.5/((4-\sqrt{10})/2)-1=19.37\ldots\%$. Damit ist die 10-%-Abbruchschwelle überschritten. Nicht optimalisiert sind weiterhin die mehrfache Zählung derselben Graphkante über Zeilen und die Fehlerkosten $C_q$.

### 1.3 Neuer Zeuge S2: zwei fast volle, disjunkte Permutationsflächen

**Status: Beweis.** Für jedes ganzzahlige $q\ge3$ verwende Werte in $\mathbb Z/q\mathbb Z$ und definiere

$$S_2=\{(0,b,b):b\ne0\}\ \cup\ \{(a,0,a+1):a\ne0\}.\tag{M3a}$$

Addition modulo $q$. Beide Teile sind disjunkt und enthalten je $q-1$ Punkte. Alle $x$- und $y$-Ebenen sind getroffen; der erste Teil hat $z$-Werte außer 0, der zweite außer 1. Daher $k_*=q-2\ge1$ und $e=0$.

Die $x=0$- und $y=0$-Ebenen sind partielle Permutationen mit $q-1$ Punkten; die übrigen Ebenen der beiden Klassen sind Singletons. Die $z$-Klasse besitzt $q-2$ Zweierflächen mit verschiedenen Werten in beiden freien Koordinaten und zwei Singletons. Also

$$X_{S_2}=2(q-1)(q-2)+2(q-2)=2qk_*,\qquad Z_{S_2}=qk_*.$$

Alle Paarprojektionen sind injektiv: innerhalb der Teile durch die verschiedenen Parameter; zwischen den Teilen durch $x=0,y\ne0$ gegenüber $x\ne0,y=0$. Jede Projektion hat $q+k_*$ Paare. Der Projektionsgraph hat keine Kante $xy=(0,0)$ und keine $xy$-Kante mit zwei von null verschiedenen Werten. Bei einer Kante $(0,b)$ mit $b\ne0$ bestimmt $y=b$ den eindeutigen $z=b$; bei einer Kante $(a,0)$ mit $a\ne0$ bestimmt $x=a$ den eindeutigen $z=a+1$. Somit sind alle Dreiecke belegte Punkte selbst. Daher

$$\boxed{T_{S_2}=0,\quad D_S(w)\le2\ (w\notin S_2),\quad Z_{S_2}/(qk_*)=1.}\tag{M3b}$$

Das beweist $\rho_q\le1$ und aktiviert Teilfrage 3. ∎

### 1.4 Zeugentabelle und Prüfpflicht

**Status: Beweis (symbolische Prüfung).** In der Tabelle ist $k_*=q-2$. Beide lokalen Typen von $C_{\rm lin}$ aus §5.1 der Lesebasis sind berücksichtigt.

| Muster | $k$ | $e$ | $X_S$ | $Z_S$ | $T_S$ | $W_S$ | Quote bei $e=0,k>0$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $S_0$ (diagonal) | 0 | 0 | 0 | 0 | 0 | 0 | undefiniert |
| $S_1$ (R8) | $Q$ | 0 | $qQ$ | $2qQ$ | 0 | $qQ$ | 2 |
| Muster (6) | $Q$ | 0 | $(q+4)Q$ | $(2q-4)Q$ | $Q$ | $(q+1)Q$ | $2-4/q+3/(q+2)$ |
| $S_2$ | $k_*$ | 0 | $2qk_*$ | $qk_*$ | 0 | $2qk_*$ | **1** |
| $C_{\rm lin}$, doppelte Farbe | 0 | $Q$ | $qQ$ | 0 | 0 | $qQ$ | nicht anwendbar |
| $C_{\rm lin}$, verschiedene Farben | 0 | 0 | 0 | 0 | 0 | 0 | undefiniert |
| K2 | $qQ$ | 0 | $3q^2Q$ | 0 | $q^2Q$ | 0 | $3q/(q+2)$ |

Muster (6) ist $\{(0,b,b):b\in[q]\}\cup\{(a,a,a+1):a\ne0\}$ mit zyklischen Werten. Seine $2Q$ Zweierflächen tragen je 2 zu $X_S$ bei. Seine zusätzlichen Dreiecke sind genau $(0,a,a+1)$ für $a\ne0$: bei $x=0$ sind beide Nachbarschaften vollständig und $yz$ enthält die Diagonale sowie diese $Q$ Zusatzkanten. Bei $x\ne0$ gibt es nur die vorhandenen Punkte. Daher $T_S=Q$. Auch dieser Zeuge liegt unter 2, hat aber positive Dreifachanschlusszahl.

**Prüfung M1a:** Für $S_0$ sind alle Knoten niedrig, alle Fehler und Differenzen null. Für $S_1$, Muster (6) und K2 ist $h=Q$, M1a identisch mit der abgenommenen R2-Kantenschranke; bei K2 sind alle Fehler und Differenzen null. Für $S_2$ ist $h=q-2$; alle Knotengrade sind höchstens $q-1=h+1$, und jede Kante hat eine gemeinsame dritte Nachbarschaft, daher gilt die explizite Mischkantenrechnung in §1.1 auch hier. Bei $C_{\rm lin}$ sind alle Markierungsfehler null: Im Typ mit doppelter Farbe entstehen alle offenen Wege durch Kanten zwischen einem vollen und einem Singleton-Knoten, Differenz $Q=h$; im anderen Typ ist alles diagonal und null.

**Prüfung M1:** Mit $C=C_q$ ergeben sich die folgenden nichtnegativen Reserven (rechte minus linke Seite).

| Muster | $h|S|+CZ_S-W_S$ |
|---|---:|
| $S_0$ | 0 |
| $S_1$ | $Q^2+2CqQ$ |
| (6) | $(q-2)Q+C(2q-4)Q$ |
| $S_2$ | $k_*(Cq-2)$ |
| $C_{\rm lin}$, beide Typen | 0 |
| K2 | $Qq^2$ |

**Prüfung M2a, M2b, M2:** M2a hat exakt dieselbe Reserve wie M1 bei $e=0$ (R1-Identität), auch bei $k=0$. Bei $C_{\rm lin}$ mit Löchern gilt nur die robuste Fassung $L_qZ_S+3T_S\ge q(3k+e)-h|S|$, dort mit Gleichheit. M2b gilt ausschließlich für $e=0,k>0$. Für $S_1$ und (6) ist $r=s$, die rechte Seite genau $b_q<1/2$; die tatsächlichen Quoten 2 und $2-4/q+3/(q+2)\ge19/15$ sind größer. Für $S_2$ ist $r=(q-2)/q$, die rechte Seite $(q-1)(q+2)/(2q^2)<1$; für K2 ist $r=Q$ und die rechte Seite $s\le3q/n$. Damit insbesondere M2 in allen zulässigen Fällen. $S_0$ und $C_{\rm lin}$ ohne Löcher erfüllen die unnormierte Aussage mit Gleichheit; beim lochhaltigen Typ wird keine lochfreie Quote behauptet. Die globalen lochfreien Folgerungen sind für $C_{\rm lin}$ nicht anwendbar.

**Status: Beweis (direkte endliche Zählung, §4).**

| q | Quote (6) | Quote S1 | Quote S2 | Quote K2 | neue Untergrenze $b_q$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 19/15 | 2 | 1 | 9/5 | 4/9 |
| 4 | 3/2 | 2 | 1 | 2 | 15/32 |
| 5 | 57/35 | 2 | 1 | 15/7 | 12/25 |
| 6 | 41/24 | 2 | 1 | 9/4 | 35/72 |
| 7 | 37/21 | 2 | 1 | 7/3 | 24/49 |
| 8 | 9/5 | 2 | 1 | 12/5 | 63/128 |

## 2. Teilfrage 2: globale Folgerung

**Status: Beweis.** Mit $B=q^q$, $J=\binom n2$, $N=B+d$ und den globalen Konten der Lesebasis: Ein echtes Array hat $E=0$ und jeder 3-Schnitt $e=0,k\ge0$. Da $\widetilde T_S\ge(3q/n)T_S$, liefert M2 $Z_S+\widetilde T_S\ge b_q qk$. Wie in R4 gilt

$$\sum_S Z_S=qZ,\qquad\sum_S\widetilde T_S=qG,\qquad\sum_S k=\binom n3d=\frac{qJ}3d.$$

Daraus

$$Z+G\ge g_q qJd,\qquad g_q=\frac{b_q}3=\frac{q^2-1}{6q^2}.\tag{M4}$$

Aus der abgenommenen Abschätzung (18), $Z\ge A_q(nd-P_1)$ mit $A_q=(q+1)^2/2$, folgt wie in R7 (ohne neue Aussage zu Geradenwiederholung)

$$Z+G+qP_1\ge\theta_q(Z+G)+qnd\ge\widehat\Gamma_q qJd,$$

$$\theta_q=1-\frac{2q}{(q+1)^2},\qquad\widehat\Gamma_q=\theta_q g_q+\frac2{q+1}.\tag{M5}$$

K4a mit $E=0$ ergibt analog zu (20)

$$\boxed{d\ge\left\lceil\frac{(q-1)q^q+H_0}{qJ(1-\widehat\Gamma_q)+q+1}\right\rceil.}\tag{M6}$$

Der Nenner ist positiv, da $0<\widehat\Gamma_q<1/6+2/(q+1)\le2/3$. Die Formel gilt ohne Zusatzannahme ab $q=3$. Für die Schranke an $\Delta$ ist $H_0=0$ zulässig. Da $\widehat\Gamma_q\to1/6$ und $J\sim q^2/2$, folgt die asymptotische Untergrenze $(12/5-o(1))q^{q-2}$; also $\gamma_\infty=1/6$ und $c=2/5$.

**Status: Beweis (exakte Arithmetik, $H_0=0$).**

| q | $g_q$ | $\widehat\Gamma_q$ | Nenner M6 | bisher R7 | neu $\Delta\ge$ | $\mathrm{CAN}\ge$ |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 5/32 | 81/160 | 277/8 | 22 | **23** | 279 |
| 5 | 4/25 | 101/225 | 958/15 | 190 | **196** | 3321 |
| 6 | 35/216 | 617/1512 | 958/9 | 2124 | **2192** | 48848 |
| 7 | 8/49 | 37/98 | 1154/7 | 29037 | **29973** | 853516 |

Für $q=3$ bleibt der Wert 4. Die Schwelle $q\ge3$ bezieht sich auf die exakte endliche Formel, nicht auf eine Behauptung ohne $o(1)$ mit Koeffizient $12/5$.

## 3. Teilfrage 3: verbessertes Scheinkonto

### 3.1 Analoga zu (25) und (26)

**Status: Beweis für M3 mit Verteilungsmarginalen.** $S_2$ erfüllt beide Voraussetzungen ($T_S=0$, $D_S\le2$ an Außenpunkten) und hat Quote 1. Verwende $S_0$ als neutrales Profil. Die Zahl der Schnitte je Dreierorientierung ist $M=B/q$. Setze

$$F'_q=\frac{2qJ}{3}+q+1-qn=\frac{q^3-q+3}{3},\qquad k_*=q-2,$$

$$\boxed{d=3k_*\left\lceil\frac{(q-1)B}{3k_*F'_q}\right\rceil,\quad a_*=d/k_*,\quad h_*=F'_qd-(q-1)B.}\tag{M25}$$

$F'_q$ ist eine positive ganze Zahl, $a_*$ ein Vielfaches von 3, $0\le h_*<3k_*F'_q$. Weiter $d=(3+o(1))B/q^2$, $a_*/M=(3+o(1))/q^2$, somit $a_*\le M$ für hinreichend große $q$.

Für jede Dreierorientierung verwende $a_*$ aktive Schnitte mit $S_2$ und $M-a_*$ Schnitte mit $S_0$. Je $a_*/3$ aktive Schnitte haben die Klasse der Zweierflächen in jeder der drei möglichen Rollen; die anderen zwei Klassen enthalten jeweils eine partielle Permutation. Symmetrisiere über Koordinatenwerte und Rollen wie in R9. Die beiden Rollen mit partieller Permutation sind nach Umbenennung der Werte gleichartig; die Symmetrisierung kann über sämtliche Rollenpermutationen erfolgen, ohne die ganzzahligen aggregierten Häufigkeiten zu ändern.

- Die Überschusssumme je Orientierung ist $a_*k_*=d$.
- Je fester 2-Flächenorientierung gibt es $2a_*/3$ partielle Permutationen der Größe $q-1$, $a_*k_*/3=d/3$ Zweierflächen in Permutationslage, sonst Singletons. Bei $q=3$ fallen die beiden Nichtsingleton-Typen zusammen; sie werden addiert. Die Summe der Überschüsse ist $(2a_*/3)k_*+d/3=d$. Die Flächenprofile stimmen in der Verteilung aus allen $q$ Erweiterungsorientierungen überein. Jede partielle Permutation hat $k_*(q-1)$ Kreuzungen, jede Zweierfläche 2. Daraus $X/J=(2a_*/3)k_*(q-1)+2d/3=2qd/3$.
- Jede lokale Projektion von $S_2$ ist injektiv und hat $q+k_*$ Paare, bei $S_0$ sind es $q$. Somit $|\pi_i|=B+d=N$ in jeder Richtung, die belegten Geraden sind in der Verteilung alle Singletons. Das ist eine Eigenschaft des expliziten Zeugen, kein neuer Satz über Wiederholungen in echten Arrays. Linien- und Zellenmarginale sind durch Symmetrisierung in der Verteilung konsistent.

Das gibt genau

$$\boxed{E=0,\quad X=\frac{2qJd}{3},\quad Z=\frac{qJd}{3},\quad U_3=0,\quad P_1=nd.}\tag{M26}$$

Die lokalen Mehrfachzählungen $\sum_S X_S=qX$, $\sum_S Z_S=qZ$, $\sum_S T_S=U_3$ sind erfüllt, ebenso (18) mit rechter Seite null. Dies fordert keine flächentreue oder punktweise gemeinsame Realisierung.

### 3.2 Analoga zu (27) und (28): Anschlusskonto, auch gerichtet

**Status: Beweis.** Mit $V=(q^2-1)B-d$ wähle

$$\boxed{V_0=h_*,\quad V_2=X,\quad V_1=V-h_*-X,\quad V_j=0\ (j\ge3).}\tag{M27}$$

Alle Zahlen sind ganzzahlig; $V_1\ge0$ für große $q$, weil $V\sim q^2 B$, $X=O(qB)$, $h_*=O(q^4)$. Das Konto besitzt $H_0=h_*$, $G=U_3=0$, $\sum_j\binom j2V_j=X$. Der erste Anschlussmoment ist

$$\sum_j j V_j=V-h_*+X=q\sum_i|\pi_i|-nN=n(q-1)N.$$

Die mittlere Gleichheit folgt durch Einsetzen von M25 und M26; sie ist äquivalent zu $h_*=F'_qd-(q-1)B$. Genau dieselbe Gleichung ist K4a bei M26 und M27. Auch M4 gilt, da $Z/(qJd)=1/3\ge g_q$.

Die lokalen Anschlussmomente sind

$$\begin{aligned}
\sum_S\sum_{w\notin S}1&=\binom n3V,\\
\sum_S\sum_{w\notin S}D_S(w)&=\binom{n-1}{2}(V-h_*+X),\\
\sum_S\sum_{w\notin S}\binom{D_S(w)}2&=qX,\\
\sum_S\sum_{w\notin S}\binom{D_S(w)}3&=0.
\end{aligned}\tag{M28}$$

Die erste folgt aus der Punktzahlsumme je Orientierung. Für die zweite gilt je lokale Richtung $\sum_{w\notin S}\mathbf1_{\{i\text{ belegt}\}}=q|\pi_i(S)|-|S|=(q-1)|S|$ (Projektionen injektiv); daher ist die Richtungszahl je Dreierorientierung $(q-1)N=(V_1+2V_2)/n$. Die dritte und vierte Gleichung folgen aus M26 bzw. $T_S=0$; lokal zählt $X_S=\sum_{w\notin S}\binom{D_S(w)}2$.

Auch gerichtet ist das Konto konsistent: Für ein festes Achspaar in einer Dreierorientierung sind die Beiträge aus den drei Rollen im aktiven Profil $k_*(q-1),k_*(q-1),2k_*$. Ihre ausgeglichene Summe ergibt $2qd/3=X/J$ je Achspaar. Diese ganze Zahl ist die gewählte globale Anzahl von Außenpunkten mit genau diesem Paar als belegten Achsen. Für jede einzelne globale Richtung ist die Anzahl mit genau dieser Richtung $(q-1)N-(n-1)X/J=V_1/n$, ganzzahlig und nichtnegativ für große $q$. Damit kann man die globalen Richtungssets gleichmäßig je Paar bzw. Einzelrichtung wählen. Die Einschränkung auf jedes Tripel hat genau dieselben gerichteten Randhäufigkeiten (Paar- und Einzelindikatoren plus Gesamtzahl bestimmen bei höchstens zwei belegten Richtungen alle Häufigkeiten). Dies ist die Verteilungskonsistenz von R9 und dessen Abnahme, nicht die simultane Realisierung im Würfel.

Alle gewichteten Dreifachanschlusskonten sind null. Alle intrinsischen lokalen Ungleichungen, die für jeden lochfreien 3-Schnitt gelten, gelten in jedem der verwendeten Profile. Ihre Summen gelten für M25–M28. Insbesondere beträgt die gesamte Defizitquote

$$\frac{Z+G+qP_1}{qJd}=\frac13+\frac2{q+1}\longrightarrow\frac13.\tag{M29}$$

Folglich $\gamma^*_{\rm M3}\le1/3$ und $c^*_{\rm M3}\le2/(1-1/3)-2=1$. Äquivalent hat das Konto $d=(3+o(1))q^{q-2}$. Die alte obere Schranke 4 wird durch 1 ersetzt. ∎

### 3.3 Endliche Kontrollen

**Status: Beweis (exakte Rechnung).** Neben den symbolischen Identitäten prüft der Code in §4 die lokalen Größen, ganzzahlige Rundung, Nichtnegativität, Orientierungsbudgets und gerichtete erste und zweite Momente. Für $q=3,\ldots,8$ bestanden alle dort implementierten Assertions.

| q | $F'_q$ | $d$ | $a_*$ | $M$ | $h_*$ | $X=V_2$ | $Z$ | $V_1$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 6 | 6 | 9 | 0 | 120 | 60 | 90 |
| 4 | 21 | 42 | 21 | 64 | 114 | 1680 | 840 | 2004 |
| 5 | 41 | 306 | 102 | 625 | 46 | 21420 | 10710 | 53228 |
| 6 | 71 | 3288 | 822 | 7776 | 168 | 368256 | 184128 | 1261248 |
| 7 | 113 | 43740 | 8748 | 117649 | 1362 | 7348320 | 3674160 | 32136642 |
| 8 | 169 | 694926 | 115821 | 2097152 | 1982 | 166782240 | 83391120 | 889485460 |

**Status: Skizze/offen.** Die genaue lokale Mindestquote und die genaue Methodenbarriere bleiben offen; weder $\rho_q=1$ noch die Optimalität der globalen Scheinkontogrenze werden behauptet. Die Grenze beruht auf derselben Definition von Verteilungsmarginalen wie die bereits abgenommene R9-Grenze. Eine unabhängige Gegenlese der neuen Profile und ihrer M3-Konsistenz steht aus.

## 4. Reproduzierbare exakte Prüfungen

**Status: Beweis (endliche direkte Zählung, nicht Ersatz des allgemeinen Beweises).** Das folgende Skript wurde lokal ausgeführt. Es benutzt nur die Python-Standardbibliothek und erstellt keine Repo-Dateien. Die Ausgabe enthält pro Muster `(k,e,X,Z,T,W,Projektionsgrößen,D-Histogramm,gerichtete Einzelindikatoren,gerichtete Paarindikatoren)`, die Quote, danach die endliche Untergrenze und das Scheinkonto. Die Paarindikatoren sind durch die jeweils fehlende dritte Koordinate indexiert. Alle Berechnungen und Assertions verwenden ganze Zahlen oder `Fraction`. Der Code prüft keine gemeinsame Realisierung eines globalen Arrays (diese wird nicht beansprucht).

```python
from fractions import Fraction as F
from itertools import product, combinations
from math import comb,ceil

def stats(q,S):
    n=q+2;k=len(S)-q
    P=[{tuple(x[j] for j in range(3) if j!=i) for x in S} for i in range(3)]
    e=Z=X=0
    for i in range(3):
        js=[j for j in range(3) if j!=i]
        for v in range(q):
            A=[x for x in S if x[i]==v];m=len(A)
            if not m:e+=1;continue
            x=len({w[js[0]] for w in A})*len({w[js[1]] for w in A})-m
            X+=x;Z+=q*(m-1)-x
    hist=[0]*4;single=[0]*3;pair=[0]*3
    for w in product(range(q),repeat=3):
        if w in S:continue
        inds=[i for i in range(3) if tuple(w[j] for j in range(3) if j!=i) in P[i]]
        hist[len(inds)]+=1
        for i in inds:single[i]+=1
        for i,j in combinations(inds,2):pair[3-i-j]+=1
    T=hist[3];W=X-3*T
    es=[q-len({x[i] for x in S}) for i in range(3)]
    h=min(q-1,k+max(es));C=F(q+1,q-1);L=1+C
    assert W<=h*len(S)+C*Z
    if e==0:
        assert L*Z+3*T>=3*q*k-h*len(S)
        assert Z+F(3*q,n)*T>=F(q*q-1,2*q*q)*q*k
    return (k,e,X,Z,T,W,tuple(map(len,P)),tuple(hist),tuple(single),tuple(pair))

for q in range(3,9):
    R=range(q);S0={(a,a,a) for a in R};S1={(0,b,b) for b in R}|{(a,a,a) for a in R if a};S6={(0,b,b) for b in R}|{(a,a,(a+1)%q) for a in R if a};S2={(0,b,b) for b in R if b}|{(a,0,(a+1)%q) for a in R if a};C={(0,b,b) for b in R};K={(a,b,(-a-b)%q) for a,b in product(R,repeat=2)}
    print('q',q)
    for name,S in [('S0',S0),('S1',S1),('S6',S6),('S2',S2),('Clin',C),('K2',K)]:
        s=stats(q,S);k,e,X,Z,T,W,*_=s
        ratio=F(Z+F(3*q,q+2)*T,q*k) if k else '-'
        print(name,s,'rho',ratio)
    n=q+2;J=comb(n,2);B=q**q;beta=F(q*q-1,2*q*q);gamma=beta/3;theta=1-F(2*q,(q+1)**2);Gamma=theta*gamma+F(2,q+1);den=q*J*(1-Gamma)+q+1
    print('lower',str(beta),str(gamma),str(Gamma),str(den),ceil(F((q-1)*B,den)))
    k=q-2;M=B//q;Fq=F(2*q*J,3)+q+1-q*n;d=3*k*ceil(F((q-1)*B,3*k*Fq));a=d//k;h=Fq*d-(q-1)*B;X=F(2*q*J*d,3);Z=F(q*J*d,3);V=(q*q-1)*B-d;V1=V-h-X
    print('fake',Fq,d,a,M,h,X,Z,V1, 'a/M',F(a,M),'d*q²/B',F(d*q*q,B))
    # oriented moments, each orientation mixes a/3 copies per role
    s0=stats(q,S0);s2=stats(q,S2)
    assert a%3==0 and a<=M and h>=0 and V1>=0
    assert (M-a)*s0[0]+a*s2[0]==d
    assert (M-a)*s0[2]+a*s2[2]==X/J*3
    assert (M-a)*s0[3]+a*s2[3]==Z/J*3
    assert sum(s2[6])==3*(q+k)
    for i in range(3):
        assert (M-a)*s0[9][i]+F(a,3)*sum(s2[9])==X/J
        assert (M-a)*s0[8][i]+F(a,3)*sum(s2[8])==F(V1+2*X,n)
    assert (q*J+q+1)*d==(q-1)*B+h+q*n*d+Z
    assert V-h+X==q*n*(B+d)-n*(B+d)
```

## 5. Abbruch und Übergabe

**Status: Beweis (zur Gegenlese).** Ein Durchgang abgeschlossen. Die 10-%-Schwelle wird mit 19,37 % übertroffen. Kerngewinn ist der verkleinerte Kantenpreis in M1, nicht eine neue globale Kopplung. S2 hat exakt Quote 1 und trägt M25–M29. Keine weitere Optimierungsrunde, keine Literaturrecherche, keine Repo-Änderung. Für die Gegenlese sind insbesondere M1a, M3a–b, die Orientierungsmarginale M26 und die gerichteten Anschlusszahlen M28 relevant. Optimalität bleibt offen; die obere Schranke wird nur für M3 mit Verteilungsmarginalen, nicht für M3+ oder echte Arrays beansprucht.

**Neues bewiesenes $\gamma_\infty=1/6$, neues $c=2/5$, endliche Formel ab $q=3$; die bisherige obere Methodengrenze 4 wird für M3 durch 1 ersetzt.**
