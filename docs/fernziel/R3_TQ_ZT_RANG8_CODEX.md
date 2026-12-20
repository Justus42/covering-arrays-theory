# Z-T über zwei gewählte Richtungen

20.12.2026 · Codex · `TQ-ZT-RANG8` · Beginn `fb9b786`, abgeglichen mit `7dc2d6d`. Belegart **C**, Beweisvorschlag ohne Gegenlese oder Lean. [Forschungsstand und Wahl des Ziels](STAND_CODEX_12-20.md).

**Ertrag.** Für Quotientenrang 7 ergibt sich ein Potenzgewinn. Für Rang 8 gelingt derselbe Schritt unter einer Bedingung an die Spalten, etwa für die Momentkurve. In beliebigem Rang gibt es eine notwendige Bedingung an die Anzahl kollisionsarmer Formen. Lemma Z allgemein, Z-T in ganz Rang 8 und KV-L bleiben offen. [Teilresultat mit Ausreißern](R3_TQ_ZT_AUSREISSER_CODEX.md).

**Herkunft.** Ausgangspunkte sind [FT, Nr. 71](R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md), [Fables Satz Z7, Nr. 92–96](claude/R3_TQ_RANG7_STRUKTUR_FABLE.md) mit der [Korrektur zu KR](R3_TQ_GEGENLESE_Z7_CHATGPT.md) und die [zwei Hürden ab Rang 8, Nr. 103](claude/R3_TQ_ZT_RANGUNABHAENGIG_FABLE.md) §§4–5. Die vierte Momentmethode steht in [Nr. 81](claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md) §3. Die Änderungen hier sind die gewichtete Wahl dreier Normalen, die Zählung **innerhalb** einer Schicht der Kodimension zwei und die zweite, von der ersten abhängige Richtungswahl. Letztere vermeidet eine Schranke für die Zahl aller Richtungen in einem großen Unterraum. Kein Prioritätsanspruch.

## 1. Aussage und Bezug zu Lemma Z

Sei $H=\mathbb F_q^d$, $d\ge6$, und $D$ ein aufspannendes System von $k\le q^2$ verschiedenen eindimensionalen Unterräumen. Jede Linearform auf $H$ annulliere mindestens eine dieser Richtungen. Die Annullierungsbedingung gilt nach dem Schubfachprinzip für die Sekanten von $q+1$ verschiedenen Punkten. Die Spannbedingung folgt, wenn diese Punkte $H$ affin aufspannen. Setze

$$
m(f)=\#\{v\in D:f(v)=0\},\qquad R=q^{d-3},\qquad L=q^{1/300}.
$$

Hier zählt jede Richtung einmal, unabhängig von der Anzahl ihrer Sekanten. $W\subseteq H$ treffe jede affine Gerade mit Richtung in $D$, $|W|=q^{d-1}+\delta$.

**Satz.** Für hinreichend großes $q$, gleichmäßig in $d$, gilt

$$
\delta\le LR\quad\Longrightarrow\quad
\#\{f\in H^*:m(f)\le4L\}>16Lq^5. \tag{1}
$$

Insbesondere gilt $\delta>q^{d-3+1/300}$ in folgenden Fällen.

1. $d=6$ ohne weitere Bedingung.
2. $d=7$, falls $D$ die Sekanten von mindestens $a q$ Punkten enthält, von denen je acht affin unabhängig sind ($a>0$ fest, Schwelle abhängig von $a$). Beispiel sind die $q$ Punkte $(t,t^2,\ldots,t^7)$ per Vandermonde, ergänzt um einen beliebigen weiteren Punkt. Die Sekanten der ersten $q$ Punkte genügen für die Momentabschätzung. Der Zusatzpunkt liefert das Schubfach.

**Rückübersetzung.** Sei $\Lambda:\mathbb F_q^n\to\mathbb F_q^r$ surjektiv, $r=d+1$, und der Träger im Quotienten liege nach Translation in einer Hyperebene $H$. Das Urbild $\Lambda^{-1}(W)$ treffe alle Koordinaten-2-Flächen. Höchstens eine Spalte liegt in $H$, sonst verfehlt eine Nebenklasse der Paarebene den Träger. Normiere die übrigen Spalten auf Höhe eins. Gleiche normierte Spalten erzwingen $W=H$, denn ihre Paarebene trifft $H$ je Nebenklasse in nur einem Punkt. Andernfalls geben die Differenzen die verlangten Geradenrichtungen. Eine einzelne Spalte in $H$ fügt ihre eigene Richtung hinzu, durch die Paare mit den übrigen Spalten. Eine Nullspalte erzwingt wiederum $W=H$. Das System spannt $H$ wegen der Surjektivität. Vergleiche [Nr. 61–62](R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md) §1.

- Für Z-T gilt $n=q+1$ mit allen Spalten außerhalb von $H$. Bei $b=q^{q-1}$ ist $s=|\Lambda^{-1}(W)|-b=q^{n-r}\delta$.
- Für die lange Diagonale gilt $n=q+2$ und $B=q^q$. Dann ist $d_{\rm lang}=|\Lambda^{-1}(W)|-B=q^{n-r}\delta$.

In beiden Fällen gibt es mindestens $q+1$ normierte Spalten und für große $q$ höchstens $q^2$ Richtungen. Der Quotient des Überschusses durch $b/q^2$ bzw. $B/q^2$ ist genau $\delta/R$. Damit gilt in den beiden Klassen oben auch die **lange** Schranke $d_{\rm lang}>q^{q-2+1/300}$. Die Hyperebenenannahme ist wesentlich für diese Anwendung. Es gibt keine Annahme der Nabenarmut.

## 2. Von wenigen Formen zu vielen Klassen

In §§2–5 sind die Konstanten in $\ll,\gg$ absolut. Angenommen, $\delta\le LR$ und die rechte Seite von (1) scheitert. Für $F=1_W-1/q$ schreibe $F(B')=\sum_{x\in B'}F(x)$ für Mengen. $E_v$ ist das nichtnegative Maß auf $H/v$ mit Gewicht $F(\ell)$ je Gerade, Gesamtmasse $\delta$ und Einzelgewichten höchstens $q-1$. Insbesondere ist $F$ auf Vereinigungen paralleler $v$-Geraden in der Summe monoton unter Inklusion, sofern beide Mengen solche Vereinigungen sind.

Für einen festen nichttrivialen additiven Charakter $\chi$ sei $X(f)=|\sum_x F(x)\chi(f(x))|^2$. Auf $v^\perp$ ist dies das Betragsquadrat der Transformierten von $E_v$. Parseval auf $H$ und $H/v$ liefert

$$
\sum_f X(f)=q^d[(1-1/q)q^{d-1}+(1-2/q)\delta]\ge q^5R^2/2,
\qquad
T_v=\sum_{f\in v^\perp}X(f)\le q^{d-1}(q-1)\delta\le Lq^3R^2.
$$

Also $k\ge q^2/(2L)$ wegen $m\ge1$. Die Nullform hat $m(0)=k>4L$. Wegen $\sum mX=\sum T_v$ tragen Formen mit $m>4L$ höchstens $q^5R^2/4$.

Bündele die übrigen Formen zu projektiven Klassen $[f]$ mit Gewicht $Y([f])=\sum_{t\ne0}X(tf)$. Nenne eine solche Klasse groß, wenn $Y\ge qR^2/(256L)$. Die kleinen tragen zusammen höchstens $16Lq^5\cdot qR^2/(256L(q-1))\le q^5R^2/8$. Folglich tragen große Klassen mindestens $q^5R^2/8$. Jede liegt in mindestens einem $v^\perp$. Streicht man Richtungen mit weniger als $q^3R^2/16$ solcher Energie, verliert man höchstens $q^5R^2/16$ an Inzidenzgewicht. Es bleiben

$$
g\ge q^2/(16L)\quad\text{Richtungen }v,\qquad
n_v\ge q^2/(16L^2)\quad\text{große Klassen je Richtung},
$$

denn $T_v\le Lq^3R^2$ und $Y\le q\delta^2$.

## 3. Drei unabhängige Normalen genügen

Fixiere eines dieser $v$. Für jede der $n_v$ Klassen wähle eine Hyperebene $M_f$ mit Normale $f$, auf der $F(M_f)\ge R/(256L^2)$. Das geht, denn $h_a=F(f^{-1}(a))\ge0$, $\sum h_a=\delta$ und $Y+\delta^2=q\sum h_a^2\le q\delta\max h_a$. Auch bei Erweiterungskörpern durchläuft $t a$ für festes $a\ne0$ und $t\in\mathbb F_q$ den Körper.

Arbeite im Quotienten $H/v$ mit Maß $E_v$. Setze $p=1/(256L^3)$. Der Anteil der gewählten Hyperebenen durch einen Punkt hat Mittel mindestens $p$ unter $E_v/\delta$. Punkte mit Anteil mindestens $p/2$ haben zusammen Masse mindestens $p\delta/2$. Beschränke auf diese Punkte. Wähle nacheinander drei Hyperebenen mit unabhängigen Normalen und schneide jeweils die aktuelle Menge damit. In den ersten drei Schritten sind höchstens $q+1$ Klassen im bisherigen Spann, also weniger als $pn_v/4$. Durch Mittelung behält eine zulässige Wahl jeweils mindestens $p/4$ der aktuellen Masse.

Die Restmenge $Z$ hat Masse $M\ge p^4\delta/128\gg R/L^{14}$, da $\delta\ge R/(256L^2)$. Eine vierte unabhängige Normale schneidet aus $Z$ höchstens $q^{d-5}(q-1)\le R/q$ heraus. Weil $R/q=o(pM)$, müssen mindestens $pn_v/4$ Klassen im Dreierspann liegen. Sonst wäre die Summe der Inzidenzmassen auf $Z$ höchstens $pn_v M/4+n_vR/q<pn_v M/2$.

Das Urbild des Schnitts der drei Hyperebenen ist ein affiner Raum $B_v=x_v+U_v$ der Kodimension drei. Wir haben für jede der $g$ Richtungen

$$
v\subset U_v,\quad F(B_v)\ge\beta R,\quad
U_v^\perp\text{ enthält }\gg q^2/L^5\text{ große Klassen},\quad
|D\cap U_v|\le4L,\qquad \beta=c L^{-14}. \tag{2}
$$

Hier und unten zählt $D\cap U$ die in $U$ enthaltenen Richtungen. Wähle $c>0$ absolut hinreichend klein. Die Schranke $4L$ folgt schon aus einer Klasse. Der Schnitt hat feste **Kodimension**, unabhängig von $d$.

## 4. Zwei Schranken für die ausgewählten Räume

**Hilfsrechnung.** Hat ein nichtnegatives Maß Masse $M_0$, jede von $n$ Mengen Masse mindestens $a_0$, jeder paarweise Schnitt höchstens $b_0$ und $M_0 b_0\le a_0^2/2$, dann $n\le2M_0/a_0$. Denn für die Summe $I$ der Einzelmassen gilt nach Cauchy $I^2\le M_0(I+n^2 b_0)\le M_0 I+I^2/2$.

**Obere Inklusion.** Für jeden festen linearen Raum $T$ der Kodimension zwei gilt

$$
\#\{v: U_v\subset T\}\ll L^{30}. \tag{3}
$$

Falls ein solches $v$ existiert, sind alle Nebenklassen von $T$ Vereinigungen von $v$-Geraden. Ihre $F$-Massen sind nichtnegativ und summieren sich zu $\delta$. Die Nebenklasse, die $B_v$ enthält, hat Masse mindestens $\beta R$, jeweils mit der zu $B_v$ gehörigen Richtung gerechnet. Daher gibt es höchstens $L/\beta$ relevante Nebenklassen. In ihrer **Vereinigung** hat das Zählmaß von $W$ Masse höchstens $(1+1/\beta)LR$, denn die Grundmasse je Nebenklasse ist $|T|/q=R$.

Verschiedene $B_v$ in der Vereinigung schneiden sich in höchstens $R/q$ Punkten. Die Hilfsrechnung mit $a_0=\beta R$ liefert $O(L/\beta^2)$ verschiedene Räume, denn $L/q=o(\beta^3)$. Jeder Raum kommt höchstens $4L$ Mal vor nach (2). Dies gibt (3). Entscheidend ist hier die Zählung mit $1_W$ auf den Schnitten. Für beliebige vorzeichenbehaftete Pseudolösungen gilt diese Rechnung nicht ohne Weiteres.

**Untere Inklusion.** Für jeden festen Raum $Q$ der Kodimension fünf gilt

$$
\#\{v: Q\subset U_v\}\ll L^9 q^{3/2}. \tag{4}
$$

Betrachte den fünfdimensionalen Raum $Q^\perp$. Liegt eine Richtung aus $D$ in $Q$, so ist die gesamte Energie dort höchstens ein $T_v$. Sonst sei $z$ die Anzahl der verschiedenen Bildrichtungen in $H/Q$. Für $z\le q^{3/2}$ reichen $z$ Schranken $T_v$, denn jede Form annulliert mindestens eine Richtung und die Einschränkung auf $Q^\perp$ hängt nur vom Bild ab. Für $z>q^{3/2}$ annulliert eine gleichverteilte Form auf $H/Q$ im Mittel $z/q$ Bildrichtungen, bei Varianz höchstens $z/q$ durch paarweise Unabhängigkeit. Höchstens $4q^6/z$ Formen annullieren höchstens $4L$ Bildrichtungen, nach Tschebyschow. Mit $X\le\delta^2$ erhält man in allen Fällen

$$
\sum_{f\in Q^\perp,\ m(f)\le4L} X(f)\ll L^2 q^{9/2}R^2.
$$

Jedes gezählte $v$ steuert nach (2) mindestens $\gg q^3R^2/L^6$ bei, jede Klasse wird höchstens $4L$ Mal gezählt. Das gibt (4).

## 5. Adaptive Kreuzung

Sei $\mathcal V$ eine Teilfamilie aus (2) mit $n\gg q^2/L^{61}$ Mitgliedern. Für **jede** Richtung $w\in D$ finden wir einen Raum $A$ der Kodimension drei mit $w\subset A$ und

$$
\dim(A\cap U_v)\ge d-4\quad\text{für }\gg n/L^{60}\text{ Mitglieder}. \tag{5}
$$

Projiziere $B_v$ nach $H/w$ auf $P_v$. Die Masse $E_w(P_v)=F(B_v+w)\ge F(B_v)$ folgt durch Zerlegung der Differenz in $v$-Geraden. Dies gilt auch für $v=w$. Nach Cauchy gilt

$$
\sum_{v,v'} E_w(P_v\cap P_{v'})\ge n^2\beta^2 R/L.
$$

Somit haben mindestens $n^2\beta^2/(2L^2)$ geordnete Paare Schnittmasse mindestens $a_0=\beta^2R/(2L)$, da jede Masse höchstens $LR$ ist. Die $P_v$ haben Kodimension zwei oder drei. Ein Schnitt der Kodimension mindestens vier trägt höchstens $R/q<a_0$. Kodimension zwei verlangt identische Räume der Kodimension zwei. Deren Urbild hat Richtungsraum $T=U_v+w$ der Kodimension zwei und enthält auch $U_{v'}$. Nach (3) entfallen darauf nur $O(n L^{30})=o(n^2\beta^2/L^2)$ Paare.

Es bleiben Schnitte der Kodimension drei. Verschiedene solche Schnitte über der Massenschwelle schneiden einander in Masse höchstens $R/q$. Die Hilfsrechnung mit $M_0=\delta$ liefert $O(L^2/\beta^2)$ Möglichkeiten, denn $L/q=o(\beta^4/L^2)$. Ein einziger Schnitt liegt also in beiden Projektionen für $\gg n^2\beta^4/L^4$ Paare. Durch Division durch $n$ erhält man genügend verschiedene erste Indizes. Der Richtungsraum $A$ seines Urbilds liegt in $U_v+w$, also gilt (5).

Wähle jetzt ein beliebiges $w_1\in D$ und wende (5) auf die ganze Familie an. **Erst nach Erhalt von $A_1$** wähle $w_2\in D$ außerhalb von $A_1$. Das geht wegen der Spannannahme. Wende (5) auf die bereits eingeschränkte Familie an. Es bleiben $\gg q^2/L^{121}$ Mitglieder für zwei verschiedene Räume $A_1,A_2$.

Im Dualraum haben $A_1^\perp,A_2^\perp,U_v^\perp$ Dimension drei. Der letzte Raum schneidet jeden der ersten beiden in mindestens einer Ebene. Die Ebenen haben eine gemeinsame Gerade. Ist $\dim(A_1^\perp\cap A_2^\perp)=1$, so liegt $U_v^\perp$ in der Summe der beiden Dreiräume von Dimension fünf. Bei Schnittdimension zwei spannen verschiedene Ebenen den letzten Dreiraum auf, der dann ebenfalls in der Summe liegt. Sind die Ebenen gleich, enthält $U_v^\perp$ den festen Zweierschnitt. Bei Inklusion in der Summe ergänze man diese bei Bedarf auf Dimension fünf. Damit gelten (4) bzw. (3) für feste Räume. Insgesamt bleiben höchstens $O(L^9 q^{3/2}+L^{30})$ Mitglieder. Das widerspricht der unteren Schranke, weil $L^{130}=o(q^{1/2})$. Damit ist (1) gezeigt.

## 6. Anwendungen und Grenze

Für $d=6$ gilt bei $\delta\le LR$ nach §2 bereits $k\ge q^2/(2L)$. Wie in (4) liefern Mittel $k/q$ und Varianz höchstens $k/q$ höchstens $4q^7/k\le8Lq^5$ Formen mit $m\le4L$. Widerspruch.

Für $d=7$ genügt allgemeiner eine Teilmenge von $\gg q^2$ Richtungen, für welche die Zahl $Z$ annullierter Richtungen bei gleichverteilter Form viertes zentrales Moment $O(q^2)$ hat. Denn $\mathbb E Z\gg q$ und $m\ge Z$, also ist $\Pr(m\le4L)=O(q^{-2})$. Das gibt $O(q^5)$ Formen, ab großem $q$ im Widerspruch zu (1).

Für die Punktbedingung in §1 nehme man die Sekanten von $\lceil a q\rceil$ ausgewählten Punkten (gegebenenfalls $a$ auf eins verkleinern). Alle sind verschieden durch affine Unabhängigkeit von vier Punkten. Addiere zur zufälligen Form eine unabhängige gleichverteilte Konstante. Das ändert keine Kollision und macht die Werte an je bis zu acht Punkten unabhängig gleichverteilt. Daher stimmen alle Momente bis Ordnung vier mit dem Modell unabhängiger Farben überein.

Zur Kontrolle für $s_0$ Punkte, $h=\binom{s_0}2$ und $p_0=1/q$ gilt mit $u=p_0(1-p_0)$
$$
\mathbb E(Z-hp_0)^4 =
h u(1-3u)+6\binom h2 u^2
+36\binom{s_0}3(1-2p_0)p_0^2(1-p_0)
+72\binom{s_0}4 p_0^3(1-p_0).
$$
Im Produkt der vier zentrierten Kantenindikatoren verschwindet jeder Term mit einem Blatt durch Bedingen auf die anderen Farben. Es bleiben die vierfache Kante, zwei Doppelkanten, das Dreieck mit einer Doppelkante und der Vierkreis. Für den Dreiecksterm benutze $(I-p_0)^2=(1-2p_0)(I-p_0)+u$. Auf jedem echten Teilwald eines Kreises sind die Gleichheitsindikatoren unabhängig. Der zentrierte Kreisbeitrag ist daher $p_0^{j-1}-p_0^j$ bei Länge $j$. Die Formel ist $O(q^2)$ für $s_0\le q+2$.

**Offen.** Im vollen Rang ist $q^5$ als absolute Zählschwelle zu klein. Schon die Anordnungen aller $q$ Werte mit einem doppelt, modulo Konstanten, liefern $(q+1)!/2$ Formen mit einer Kollision in der Standardlage. Der Beweis schließt im Fenster eine Energie von mindestens $q^5R^2/8$ auf Klassen mit $m\le4L$, $Y\ge qR^2/(256L)$ aus, auch ohne Zählannahme. Für die Fortsetzung braucht man Kontrolle der vielen Klassen **unter** dieser Schwelle. Ein konkreter Test für Rang 8 ist, ob sich die kollisionsarmen Formen bis auf $O(q^5)$ Ausnahmen mit wenigen niedrigdimensionalen Richtungsräumen gemäß [Lemma S](claude/R3_TQ_RANG7_GEWICHTET_FABLE.md) §1 erfassen lassen. Weder die Unabhängigkeitsannahme noch das vierte Moment gelten automatisch für beliebige Spalten.
