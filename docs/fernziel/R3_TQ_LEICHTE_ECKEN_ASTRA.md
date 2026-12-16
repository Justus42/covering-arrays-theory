# Leichte Ecken und gemeinsame Mittelpunkte

R3/R4 · 16.12.2026 · `TQ-LEICHTE-ECKEN` · Codex (Astra) · Basis `3152355` ·
`CA(q^q+d; q,q+2,q)` · Handbeweis, keine Suche oder Messung.
**C** bezeichnet einen vollständigen Beweisvorschlag zur Gegenlese,
**Skizze** einen offenen Schritt. Kein Registerstatus.

## 1. Ergebnis und Voraussetzungen

**C (Satz unter der vollständigen Liste (V) unten).** Fall α ist
erzwungen, selbst wenn man sämtliche leichten Ecken ignoriert. Für
fast alle gewählten Tripel gibt es am **selben Punkt derselben Schicht**
weitere Tripel für dasselbe Paar $ij$ mit anderen Mittelpunkten.
Die Zahl der Mittelpunkte liegt mit beliebig hoher fester Wahrscheinlichkeit
über einem positiven Vielfachen von $q/h$. Damit scheidet die Sternwelt
von [Fable §4.4](claude/R3_TQ_EINKARTE_FABLE.md) als Beschreibung der
Tripel eines Fensterarrays aus. Die quantitative Fassung ist (1) unten.

**C (Reduktion unter (V)).** Für den Fensterausschluss genügt bereits
$A_\alpha=o((q/h)qR)$ für die in (8) definierten geordneten Paare.
Diese Summe enthält keinen Beitrag einer nur leicht bedienten Schicht.

**Skizze (Grenze).** Die punktweise Frage nach $u(P)$ bei γ bleibt
offen. Weder die obere Schranke für $A_\alpha$ noch Z-Eck oder Lemma Z
ist bewiesen.

### Vollständige Liste (V) für den Satz einschließlich aller Folgerungen

Wie in [Opus §9](R3_TQ_GEGENLESE_WINDSCHIEF_OPUS.md) und
[Orientierungen §2](R3_TQ_ORIENTIERUNGEN_ASTRA.md) gelten gleichzeitig

1. $q\to\infty$, $S\subseteq[q]^{q+2}$ trifft jede Koordinaten-2-Fläche.
   Jede Koordinatengerade enthält höchstens einen Punkt von $S$.
   Schreibe $m_G=|S\cap G|$, $d=|S|-q^q$, $J=\binom{q+2}2$ und
   $R=Jd=\sum_G(m_G-1)>0$.
2. $d\le Cq^{q-2}$ mit festem $C\ge6$ (darunter greift Nr. 237).
3. $0\le h=o(q)$ ganzzahlig, $H=\{G:m_G\ge q-h\}$.
4. $T=\max(1,R^{-1}\sum_{G\notin H}m_G(m_G-1))=o(q)$.
5. $N_1=o(qR)$. Über alle $F\in V$ und freien Außenrichtungen $k$
   zählt $N_1$ die Außenpunkte im Würfel $F+L_k$, deren Projektion
   auf $F$ dort auf genau einer belegten Geraden liegt, mit Vielfachheiten.
   Frei bedeutet, dass es im Würfel keine H-Querfläche gibt.
6. Festes $0<\varepsilon<2/C$, Auswahl $V$ nach
   [Orientierungen §2](R3_TQ_ORIENTIERUNGEN_ASTRA.md) aus den
   wertvollen H-Flächen mit $E_F<\sqrt{Tq}$ wie in
   [Nr. 215 §2](R3_TQ_UEBER_KLASSE_A_ASTRA.md).
   Die Tripel $\mathcal T$ stammen aus dem Auswahllemma mit **höchstens
   einer Wahl je $(F,k,\text{Außenschicht})$**.
   Es gelten $s=4(h+\lceil\sqrt q\rceil+1)$,
   $L=\lfloor\sqrt{q/(h+1)}\rfloor$ und
   $T_Q=\max(1,R^{-1}\sum_{L<m_G\le s}m_G(m_G-1))\le T$
   für große $q$.

**C (benutzte Eingaben zu (V)).** Nach Nr. 242, 245, 248 und dem
Auswahllemma gelten $w=|V|q/R\ge 2/C-\varepsilon-o(1)$,
$w\le1/3+o(1)$, $N=|\mathcal T|=(w+o(1))qR$ und $h\to\infty$.
Schon die Existenz eines Rechtecktripels erzwingt $h\ge1$.
Dann gibt $T_Q\ge(2w-o(1))q/h$ bei $T_Q\le T=o(q)$ die Divergenz von $h$.
Die Auswahl berücksichtigt $N_1$ ausdrücklich. Siehe
[Nachträge 69–73](R3_TQ_ABNAHME_2_CLAUDE.md),
[Windschief W8](R3_TQ_WINDSCHIEF_CHATGPT.md) und
[Gemini §1, K5–K6](R3_TQ_GEGENLESE_EINKARTE_GEMINI.md).

Für $(F,k,y)\in\mathcal T$ mit $F\parallel ij$ ist $F$ die einzige
H-Fläche in $F+L_k$. Der Punkt $y\in S$ liegt in einer anderen
$ij$-Schicht $P$ dieses Würfels, $m_P\le s$. Seine Projektion auf $F$
liegt im Rechteck der fehlenden Zeilen und Spalten. Beide Querflächen
durch $y$ in den Richtungen $ik,jk$ haben $L<m\le s$.
Hier bezeichnet $+L_k$ das Freigeben der Koordinate $k$. Die Lage einer
$ij$-Fläche ist der Vektor ihrer $q$ festen Werte. $u(P)$ zählt die
parallelen V-Flächen in Hamming-Abstand eins von der Lage von $P$.

### Genaue Aussage (C, gesamte Liste (V) aus §1)

Sei $r_{\mathcal A}(P,y)$ für $\mathcal A\subseteq\mathcal T$ die Zahl
der verschiedenen $k$, für die ein Tripel aus $\mathcal A$ den Punkt
$y\in S\cap P$ für das Paar $\operatorname{dir}P$ mit Mittelpunkt $k$
benutzt. Zu $(P,y,k)$ gibt es höchstens ein solches Tripel, denn
$P+L_k$ bestimmt die einzige H-Fläche. Setze $r=r_{\mathcal T}$.

Für jede Teilfamilie mit $r_{\mathcal A}(P,y)\le a$ überall gilt für
große $q$ und $1\le a\le q/h$

$$
\boxed{\displaystyle
\frac{|\mathcal A|}{qR}\le 14\left(\frac{ah}{q}\right)^{1/4}.}
\tag{1}
$$

Insbesondere können bei $a=o(q/h)$ auch durch freie Auswahl von bis zu
$a$ Tripeln **pro $(P,y)$** nur $o(qR)$ Tripel erhalten bleiben.
Der Beweis benötigt keine Gleichheit in G1, keine Schnittstruktur,
keine Annahme über Typ I oder II und keine Vorgabe für $u(P)$.

## 2. Beweis von (1) (C)

Die Rechnung ist endlich. Sie benutzt die oben genannten Eigenschaften
der Tripel, $q\ge4$, $L\ge1$, $h\ge1$ und $w\le1$.
Die entscheidende zweite Verwendung der Karte erfolgt in Schritt 3.
Dort entsteht aus zwei Querflächen eine Fläche ohne die bisherige
Mittelpunktrichtung. Auch deren Überschuss gehört zu $R$.

### Schritt 1. Höchstens $b$ Mittelpunkte je Punkt behalten

Für jedes $(y,k)$ sei $d_{yk}$ die Zahl der Richtungen $i$, die in
mindestens einem Paar eines Tripels aus $\mathcal A$ an $(y,k)$
vorkommen. Es gibt dort höchstens $\binom{d_{yk}}2$ Tripel.
Jedes gezählte $(y,k,i)$ liegt auf einer Querfläche mit mindestens
zwei Punkten. Weil jede Fläche zwei Möglichkeiten für $k$ hat, gilt

$$
\sum_{y,k}d_{yk}\le 2\sum_{G:m_G\ge2}m_G\le4R.                   \tag{2}
$$

Seien $b,D\ge1$ ganze Zahlen. Behalte je $y$ nur die $b$ Mittelpunkte
mit größtem $d_{yk}$, bei weniger alle. Schreibe $s_y=\sum_k d_{yk}$.
Jeder gestrichene Grad ist höchstens $s_y/b$. Die Zahl gestrichener
Tripel an $y$ ist also höchstens $s_y^2/(2b)$ und zugleich höchstens
$aJ$, weil es durch $y$ genau $J$ Flächen $P$ gibt. Das Minimum ist
höchstens das geometrische Mittel $s_y\sqrt{aJ/(2b)}$. Wegen (2) und
$J\le q^2$ gehen höchstens $4qR\sqrt{a/b}$ Tripel verloren.

### Schritt 2. Auf jeder Querfläche gleich viele Nachfolger und Vorgänger

Für jede Fläche $G\parallel ik$ und ausgezeichnete Richtung $k$
bilde die Menge $Y(G,k)$ der Punkte $y$, an denen ein nach Schritt 1
verbliebenes Tripel mit Mittelpunkt $k$ die Querfläche $G$ benutzt.
Jeder Punkt steht nur einmal in dieser Menge, unabhängig von der Zahl
seiner Tripel. Behalte die Gruppen $(G,k)$ mit $|Y(G,k)|\ge D+1$.

Verwirf für die Tripelzählung jedes Tripel, das eine der beiden
Querflächen in einer gestrichenen Gruppe benutzt. Für festes $(F,k)$
gibt es wegen des Rechtecks höchstens $h$ mögliche Querflächen je
Orientierung. Pro gestrichener Gruppe kommen höchstens $D$ Punkte
und je Punkt bei diesem $(F,k)$ höchstens ein Tripel vor. Die Zahl der
Verluste beträgt daher höchstens $2hD|V|q=2whDR$.

Sei $M$ die Zahl der übrigen Tripel. Die Mengen $Y(G,k)$ bleiben auf
dem Stand **vor** diesem letzten Verwerfen. In jeder behaltenen Gruppe
ordne ihre Punkte zyklisch an. Ziehe von jedem Punkt Pfeile zu seinen
nächsten $D$ Punkten. Jeder hat genau $D$ ausgehende und $D$ eingehende
Pfeile in dieser Gruppe. Schreibe $d'_{yk}$ für die Zahl der Richtungen
$i$ mit $y\in Y(G,k)$ in einer behaltenen Gruppe $G\parallel ik$. Dann

$$
\sum d'_{yk}\le4R,\qquad
M\le\sum_{y,k}\binom{d'_{yk}}2\le\tfrac12\sum_{y,k}(d'_{yk})^2.   \tag{3}
$$

Die Pfeile dürfen auch Punkte benutzen, deren letzte Tripel beim
Verwerfen verschwinden. Jeder Endpunkt hat für die Pfeile weiterhin
höchstens $b$ mögliche Mittelpunkte aus Schritt 1.

### Schritt 3. Zwei Pfeile erreichen dasselbe Niveau

Fixiere $(y,k)$. Die $Dd'_{yk}$ Pfeile von $y$ mit Mittelpunkt $k$
enden auf den $q-1$ möglichen Niveaus $x_k\ne y_k$. In jeder einzelnen
$ik$-Fläche sind die Endniveaus verschieden, denn zwei Punkte mit
gleichem $k$-Wert lägen auf derselben $i$-Geraden. Ebenso unterscheidet
sich jeder Endpunkt von $y$ in **beiden** freien Koordinaten.

Zähle geordnete Paare verschiedener Pfeile mit demselben Endniveau.
Für die Anzahlen $n_t$ je Niveau ist ihre Zahl $\sum_t n_t(n_t-1)$.
Cauchy und (3) geben für die Summe $K$ über alle $(y,k)$

$$
K\ge \frac{D^2}{q-1}\sum(d'_{yk})^2-D\sum d'_{yk}
 \ge \frac{2D^2}{q-1}M-4DR.                                     \tag{4}
$$

Seien $x,z$ die geordneten Endpunkte eines solchen Paares, die Pfeile
in den Richtungen $ik$ und $jk$. Dann ist $i\ne j$. Außerhalb von
$i,j,k$ stimmen $x,y,z$ überein, und $x_k=z_k$. Ferner gilt
$x_i\ne y_i=z_i$ und $z_j\ne y_j=x_j$. Also sind $x,z$ zwei
verschiedene Punkte derselben $ij$-Fläche $B$.

**Rückzählung.** Fixiere $(B,x,i)$ mit $x\in S\cap B$, $m_B\ge2$
und $i$ eine der beiden Richtungen von $B$. Damit steht $j$ fest.

* Für $k$ gibt es höchstens $b$ Möglichkeiten, weil $x$ als Endpunkt
  zu $Y(G,k)$ gehört.
* Bei festem $k$ ist $G$ die $ik$-Fläche durch $x$. Höchstens $D$
  Vorgänger $y$ haben in dieser Gruppe einen Pfeil nach $x$.
* Bei festem $y$ liegt $z$ in der $jk$-Fläche durch $y$ auf dem
  Niveau $x_k$. Das ist eine $j$-Gerade, also gibt es höchstens ein $z$.

Damit genügt es, die **Inzidenzen** $(B,x,i)$ zu bezahlen. Die Zahl
der Partner $z$ auf $B$ geht nicht als Faktor ein. Wie in (2) folgt

$$
 K\le bD\cdot 2\sum_{B:m_B\ge2}m_B\le4bDR.                    \tag{5}
$$

Insbesondere muss $B$ selbst keine gewählte Schicht sein. Die
Orientierung $ij$ kann auch zu einem Paar gehören, das an $y$ gar
kein Tripel trägt. Das ist der Grund, weshalb die Rechnung ohne eine
Annahme über vollständige Sterne funktioniert.

### Schritt 4. Wahl der Parameter

Aus (4) und (5) folgt $M\le 2(q-1)(1+b)R/D$. Zusammen mit den
beiden Verlusten erhalten wir

$$
\frac{|\mathcal A|}{qR}\le
4\sqrt{a/b}+2w\frac{hD}{q}+\frac{2(1+b)}D.                      \tag{6}
$$

Setze $t=(ah/q)^{1/4}\le1$, $b=\lceil a/t^2\rceil$ und
$D=\lceil(1+b)/t\rceil$. Wegen $a\ge1$ gilt $D\le4a/t^3$.
Die drei Summanden sind höchstens $4t,8wt,2t$. Dies beweist (1).

## 3. Was von Z-Eck übrig bleibt (C, Folgerungen desselben Satzes)

Hier gelten durchweg alle sechs Punkte von **(V)** aus §1, also echtes
geradeneinfaches Array, Fenster $d\le Cq^{q-2}$ mit festem $C\ge6$,
$H=\{m\ge q-h\}$ bei $0\le h=o(q)$, $T=o(q)$, $N_1=o(qR)$,
Auswahl $V,\mathcal T$ mit festem $0<\varepsilon<2/C$, eine Wahl
je Schicht und $s,L,T_Q$ wie in §1. Alle Summen über $P$ umfassen
sämtliche Orientierungen.

**Spezialfall Stern.** Gibt es in einer Teilfamilie an jedem Punkt nur
einen Mittelpunkt, so entfällt in (6) der erste Verlust bei $b=1$.
Mit $D=\lceil\sqrt{q/h}\rceil$ hat diese Teilfamilie höchstens
$8\sqrt{h/q}\,qR$ Tripel. Das gilt auch bei unvollständigen Sternen.

**α am selben Punkt.** Wählt man pro $(P,y)$ genau
$\min\{a,r(P,y)\}$ Tripel aus,
so gibt (1) für ganzzahliges $1\le a\le q/h$

$$
\sum_{P,y}\min\{a,r(P,y)\}\le14(ah/q)^{1/4}qR.                  \tag{7}
$$

Bei $a=1$ zählt das die benutzten Paare $(P,y)$. Selbst die größte
Teilfamilie, in der für jedes Paar $ij$ an jedem Punkt nur ein
Mittelpunkt vorkommt, hat also $o(N)$ Tripel. Das schließt auch einen
Stern nach Streichung von $o(N)$ Ausnahmen aus. Diese Folgerung
betrifft die Ein-Mittelpunkt-Forderung in Fables Sternwelt mit der
gemeinsamen Kostenrechnung eines Arrays. Sie entscheidet keine
isolierte Relaxation von (S1)–(S5) ohne diese Rechnung.

Setze $w_*=2/C-\varepsilon>0$. Zu jedem festen $0<\delta<1$ wähle
$c=(\delta w_*/28)^4$ und $a=\lfloor cq/h\rfloor$. Wegen
$N\ge (w_*/2)qR$ für große $q$ liegen nach (7) höchstens $\delta N$
Tripel bei $r(P,y)\le a$. Die Konstante $c$ hängt von $\delta$ ab.

**Einbettung in E2.** Zwei verschiedene Mittelpunkte $k,l$ am selben
$(P,y)$ liefern zwei V-Nachbarn $F,F'$ von $P$, deren Lagen sich
genau in $k,l$ unterscheiden. Das geordnete Bild $(P,F,F')$ bestimmt
die Mittelpunkte und wegen der einen Wahl je $(F,k,P)$ auch $y$.
Deshalb gilt mit $u(P)$ aus [E2](claude/R3_TQ_EINKARTE_FABLE.md)

$$
\begin{aligned}
 A_\alpha&:=\sum_{P,y}r(P,y)(r(P,y)-1)
           =\Omega_{C,\varepsilon}\big((q/h)qR\big),\\
 A_\alpha&\le |\mathcal D_2|\le\sum_P u(P)(u(P)-1).
\end{aligned}                                                    \tag{8}
$$

Hier ist $\mathcal D_2$ wie in E1 mit geordneten Außenrichtungen
definiert. Zum Bild $(P,F,F')$ gehört $(F,F',k,l)$, und umgekehrt
erhält man $P$ aus $F$ durch Ersetzen des $k$-Wertes durch den von
$F'$. Paare derselben Außenrichtung werden nicht benutzt (Gemini K5).
Die untere Schranke folgt mit $\delta=1/2$, denn jedes Tripel bei
$r>a$ hat mindestens $a$ Partner. Da $q/h\to\infty$ und
$L\le\sqrt{q/h}$, ist dies eine stärkere Skala als in E1.
Insbesondere gilt $\mathbb E b_2=\Omega_{C,\varepsilon}(q/h)$
nach Division durch $|V|q(q-1)$. Das bleibt unter der Größenordnung
$q$ der Kappe aus [Nr. 232](../THEOREMS.md) für typische wertgewichtete
Blöcke. Die Ziehung in E1 ist gleichverteilt über $(F,k,l)$.

**Eine Bedingung ohne Wahl der Punkte.** Betrachte alle Inzidenzen
$(F,P)$ mit $F\in V$ und $P$ einer parallelen Nachbarschicht im
Abstand eins, gleichverteilt. Von den $|V|q(q-1)=wR(q-1)$ Inzidenzen
fehlen nur $o(qR)$ in der Auswahl. Für $y\in S\cap P$ zähle in
$g(P,y)$ die Außenrichtungen $k$, für die

* $P+L_k$ genau eine H-Fläche $F$ enthält, mit $F\in V$,
  $F\parallel P$, $F\ne P$,
* $m_P\le s$, die Projektion von $y$ auf $F$ im fehlenden Rechteck
  liegt und beide Querflächen durch $y$ Größen in $(L,s]$ haben.

Setze $g(P)=\max_{y\in S\cap P}g(P,y)$. Diese Größe lässt sich
vor der Tripelwahl bestimmen. Für jede Wahl gilt
$r(P,y)\le g(P,y)\le g(P)\le u(P)$. Für beliebige nichtnegative
Schwellen $a_q=o(q/h)$ und $b_q=o(q)$ folgt

$$
\Pr_{(F,P)}\left[
 (m_P=1\ \land\ g(P)\le a_q)
 \ \lor\ (m_P\ge2\ \land\ g(P)\le b_q)
\right]=o(1).                                                   \tag{9}
$$

Im ersten Fall verwende (7) mit $\max(1,\lceil a_q\rceil)$.
Im zweiten Fall gibt es höchstens
$b_q\sum_{P:m_P\ge2}m_P\le2b_qR=o(qR)$ gewählte Tripel.
Addiere die fehlenden Inzidenzen und teile durch $wR(q-1)$.

Damit genügt zum Ausschluss unter (V) bereits ein positiver Limes
superior in (9) für eine zulässige Auswahl $V$ und ein einziges
solches Schwellenpaar. In Fall γ sind für jeden Nachbarn und jeden
Punkt beide Querflächen höchstens $L$ groß. Daher gilt $g(P)=0$.
Solche Schichten tragen unabhängig von $u(P)$ nichts zu $A_\alpha$ bei.
Die Beiträge von β und α können sich überlappen.
Mehrere Punkte in $P$ garantieren noch keine getrennte Bedienung.

## 4. Grenze des Schlusses (Skizze)

Bei der Rückzählung (5) bleibt der Faktor $b$ für die möglichen
Mittelpunkte am Endpunkt $x$. Für $b$ von Ordnung $q/h$ lässt sich
in (6) der Term $b/D$ nicht mehr gleichzeitig mit $hD/q$ zum
Verschwinden bringen. Ein Endpunkt kann in vielen verschiedenen
$ik$-Flächen Vorgänger haben. Die Geradeneinfachheit bestimmt den
zweiten Endpunkt erst **nach** der Wahl von $k$ und des Vorgängers.

Für den Ausschluss fehlt damit eine Einschränkung der gleichzeitigen
Bedienung am selben $(P,y)$ in vielen Richtungen. E3 verlangt unter
anderem alle Richtungen und Mindestabstand zwei. Weder diese
Vollständigkeit noch der Mindestabstand der ganzen Lagenfamilie folgt
aus der Rückzählung. Bei γ fehlt weiterhin eine Kontrolle der seltenen
nicht gewählten Inzidenzen mit dem Gewicht $u(P)-1$. (9) kontrolliert
deren Anteil ohne dieses Gewicht.

## 5. Offene Punkte

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| (1)–(7), Teilfamilien mit beschränkter Zahl von Mittelpunkten je Punkt und Paar, unter (V) aus §1 | C | Gegenlese der zyklischen Auswahl und der Faser in (5) |
| (8), erzwungene α-Paare auf Skala $q/h$ und Ausschluss der Ein-Mittelpunkt-Sternwelt unter (V) aus §1 | C | Gegenlese der Injektion in den Abstand-zwei-Teil von E2 |
| (9), hinreichendes Kriterium über $g(P)$ unter (V) aus §1 | C | Gegenlese der Gewichtung über $(F,P)$ |
| Positiver Ausnahmeanteil entgegen (9) unter (V) aus §1 | Skizze | Viele mögliche Mittelpunkte an demselben Punkt geometrisch beschränken |
| Punktweise γ-Schranke und Z-Eck unter (V) aus §1 | Skizze | Für die direkte Momentenbilanz fehlt die Kontrolle von $u(P)-1$ auf den ausgelassenen Inzidenzen. Für den Umweg über α genügt ein Widerspruch zu (8) |
| Lemma Z für geradeneinfache Arrays | Skizze | Fensterausschluss unter (V) und Behandlung der Folgen außerhalb von (V) |

---

**Hinweis der Abnahme (Nachtrag 75):** Gegengelesen von Claude Opus in [`R3_TQ_GEGENLESE_LEICHTE_ECKEN_OPUS.md`](R3_TQ_GEGENLESE_LEICHTE_ECKEN_OPUS.md). Nr. 252–254 tragen, Textkorrekturen K1–K8 dort. Die Konstante in (1) ist asymptotisch `26/3 + o(1)`; `w ≤ 1` gilt erst für große `q` (K4). Die Sternwelt ist als Tripelstruktur eines Arrays unter (V) ausgeschlossen, eine isolierte Relaxation von (S1)–(S5) nicht (K8).
