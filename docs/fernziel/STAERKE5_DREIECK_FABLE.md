# Stärke 5, q + 2 Spalten: das ergänzbare Dreieck. Synchronisationssatz und Negativbefunde

22.12.2026 · STAERKE5-DREIECK · Fable (Claude Code) · Basis `842d66b` · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, eigenfamiliär gegengelesen (§8), Rechnungen mit Befehl in §8.

Grundlage: [Stärke 5 (Fable)](STAERKE5_FABLE.md), [Gegenlese (Dot)](STAERKE5_GEGENLESE_DOT.md), [Satz K](T4_X_EBENE_FABLE.md), [THEOREMS](../THEOREMS.md) Nr. 357, 358, [Literaturwache zu (E)](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf).
Code: [`scripts/fernziel/staerke5_dreieck/`](../../scripts/fernziel/staerke5_dreieck/), [Ausgabe](../../scripts/fernziel/staerke5_dreieck/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_dreieck/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Das Ziel ist **nicht erreicht**. Es gibt weiterhin keinen Beweis, dass ein $(q+2,q^5,q-2)_q$-Code ein ergänzbares Dreieck enthält, und keinen Widerspruch, der (E) umgeht. Der Ausschluss bleibt bedingt wie in Nr. 358.

Erreicht ist zweierlei.

1. **Die Ergänzbarkeit einer Fastebene ist jetzt eine Tripel-Bedingung mit binären Unbekannten** (Satz SY, §4). An jedem der $q^2$ Punkte wählt man eine der zwei Zusatzklassen. Die Wahl gibt genau dann eine Ergänzung, wenn sie längs aller Ketten $c_1,c,c_2$ aus drei Kreisen verträglich ist. Für ungerades $q\ge5$ genügt die Paarbedingung „flach“ (Folgerung SY′), die Wahl ist dann eindeutig (Lemma U), und in einer ergänzbaren Fastebene ist von den vier Klassenpaaren zweier Punkte genau eines flach (Lemma PR). Das ist Dots Synchronisationslemma (Teil 2, Punkt 1), bewiesen, und es ist die Sorte Invariante, die die Literaturwache verlangt: Tripel statt Paarabstände, global über alle $q^2$ Ableitungen.
2. **Ein benennbarer Grund, warum die vorhandene Zähltechnik kein Dreieck erzwingt** (§6). Ein ergänzbares Dreieck verlangt, dass sich die Tangenten jedes Kreises in einem Punkt häufen (ein Punkt mit $q-1$ Tangenten). Satz K′ **verbietet** die Häufung der Tangenten eines Außenworts auf der ω-Geraden. Die Gleichungen aus Lemma V **erzwingen keine** Häufung auf der Büschelgeraden: Eine exakte Gleichung misst sie (Lemma M), die Momentgleichungen sind aber für jede Häufung zwischen „keine“ und „voll“ erfüllbar (exaktes LP mit Zeugen, $q=11$ bis $25$). Die Technik aus Nr. 357, 358 kann Konzentration ausschließen, nicht herstellen.

| Aussage | Belegart | Bereich |
|---|---|---|
| **Lemma PR.** In einer Laguerre-Ebene $N+\omega$: Für einen Kreis $c$ und zwei Punkte $P\ne P'$ auf $c$ hat das Paar (ω-Linie an $P$, ω-Linie an $P'$) das Profil $(0,q-2,1)$, jedes der drei anderen Paare das Profil $(\tfrac{q-3}2,1,\tfrac{q-1}2)$. | Handbeweis (C). Gerechnet: miquelsch $q=5,7$ vollständig, $q=11$ Stichprobe | $q$ ungerade |
| **Lemma U.** Eine Laguerre-Fastebene hat höchstens eine Ergänzung. | Handbeweis (C) aus Lemma PR. Gerechnet $q=5$ (genau 1), Gegenprobe $q=3$ (4) und $q=4$ (2) | $q$ ungerade, $q\ge5$ |
| **Satz SY.** Eine Klassenwahl $\sigma$ kommt genau dann von einer Ergänzung, wenn sie (SY) erfüllt: Aus $c_1\sim_Pc\sim_{P'}c_2$ mit $P\ne P'$ folgt $\lvert c_1\cap c_2\rvert\le1$, und ein gemeinsamer Punkt $Q$ gibt $c_1\sim_Qc_2$. | Handbeweis (C). Gerechnet: Zahl der (SY)-Wahlen = Zahl der Ergänzungen für $q=3$ (4), alle 64 reduzierten Würfel bei $q=4$ (2 bzw. 0), $q=5$ (1), $q=7$ (1 Wahl) | $q\ge4$; $q=3$ nur gerechnet |
| **Folgerung SY′.** Mit zwei Zusatzklassen an jedem Punkt (Bruck) genügt die Paarbedingung (FL). (E) für $N$ ist gleichwertig zu: Im flachen Graphen auf den $2q^2$ Paaren (Punkt, Klasse) gibt es eine Auswahl, die alle nicht parallelen Punktpaare verbindet. | Handbeweis (C), benutzt Bruck 1963 (Literatur, nicht geprüft). Gerechnet $q=5,7$ | $q\ge5$ |
| **Lemma M.** In einer ergänzten Ebene gilt für ein Außenwort $F$ durch $W$: $\sum_E(t-k)^2=4(q-1)^3-2(q-1)\Lambda_b(F)$. | Handbeweis (C) aus Lemma V (Nr. 357). Gerechnet im RS-Modell $q=7,11,13$ | $q$ ungerade |
| **Negativ N1.** Die Gleichungen aus Lemma V, die Parität und die Ränder sind für jede Häufung $\Lambda_b$ zwischen $q-1$ und dem Höchstwert erfüllbar. | Rechnung (exaktes LP über Brüchen, Zeugen in der Ausgabe). Verteilungen, keine Geometrien | $q=11,13,15,17,19,25$ |
| **Negativ N2.** Die Berührzahl $z_p(A,B)$ ist in Fastebenen nicht starr: Die Parität gilt, der Mittelwert liegt fest, die Werte nicht. | Handrechnung (C) | $q$ ungerade |
| **Negativ N3.** Der Extremalgraphenweg braucht mehr als die Hälfte aller Fastebenen ergänzbar. Unbedingt: mindestens $(q^3(q+2)+1)/4$ der $q^2\binom{q+2}2$ Fastebenen eines Codes sind nicht ergänzbar. | Folgerung aus S5 (Nr. 358, B) und Mantel; Arithmetik gerechnet | $q$ ungerade, $q\ge15$ |
| **Negativ N4.** Bei $q=4$ scheitern alle 63 nicht ergänzbaren reduzierten Würfel schon daran, dass an mindestens 8 Punkten keine Zusatzklasse existiert. Ein Objekt, an dem erst die Synchronisation scheitert, ist nicht bekannt. | Rechnung, vollständig ($q=4$) | $q=4$ |
| **Negativ N5.** Zwei ergänzbare Fastebenen mit gemeinsamem Punkt liegen in einem $D_Y$ und sind dort im RS-Modell verwirklicht. Ein Widerspruch aus einem Weg der Länge 2 muss die dritte Familie benutzen und für sie Konzentration erzwingen. | Einordnung (C) | — |

Keine dieser Aussagen ist eingetragen. Neuheit nicht geprüft (§9).

**Was das Ergebnis nicht ist.** Kein Fortschritt bei (E) für ein konkretes $q\ge11$, kein ergänzbares Paar in einem Code, keine neue Schranke für $q=11,13$. Satz SY ist eine Umformulierung von (E) mit einem echten, aber kleinen Gewinn: geprüft werden müssen nur Dreierketten, und die Unbekannten sind $q^2$ Bits.

### 1. Rahmen und Bezeichnungen

Wie in [Stärke 5](STAERKE5_FABLE.md) §1. $N$ ist eine Laguerre-Fastebene der Ordnung $q$, also ein $OA(q^3;3,q,q)$ vom Index 1: $q$ Erzeuger (Spalten), $q^2$ Punkte, $q^3$ Kreise. Zwei verschiedene Kreise haben höchstens zwei gemeinsame Punkte. $Z_P$ ist die Menge der $q^2$ Kreise durch $P$. Zwei Kreise aus $Z_P$ heißen **unverbunden an $P$**, wenn $P$ ihr einziger gemeinsamer Punkt ist.

- Eine **Linie an $P$** ist eine Menge von $q$ Kreisen durch $P$, paarweise unverbunden an $P$. Die $q$ Kreise einer Linie überdecken jeden zu $P$ nicht parallelen Punkt genau einmal (Abzählung: $q(q-1)$ verschiedene Punkte).
- Eine **Klasse an $P$** ist eine Zerlegung von $Z_P$ in $q$ Linien. Eine **Klassenwahl** $\sigma$ gibt jedem Punkt $P$ eine Klasse $\sigma_P$. Schreibe $c\sim_Pd$, wenn $c\ne d$ in derselben Linie von $\sigma_P$ liegen, und $c\approx d$, wenn $c=d$ oder $c\sim_Pd$ für einen Punkt $P$.
- Ist $N+\omega$ eine Ergänzung, so hat jeder Punkt zwei Klassen, die **ω-Klasse** (Fasern von $\omega$) und die **Büschelklasse**, und keine weitere (Lemma Z2, Nr. 358). Ohne Ergänzung hat für $q\ge5$ jeder Punkt genau zwei Klassen, und die Unverbundenheit an $P$ ist das Gitter $q\times q$ aus beiden (Bruck 1963; Literatur, hier nur für SY′ benutzt).
- **Farbform von (E).** $N$ ist genau dann ergänzbar, wenn sich die Kreise mit $q$ Farben so färben lassen, dass zwei Kreise mit zwei gemeinsamen Punkten verschiedene Farben haben. (Jede Farbklasse hat dann höchstens $q^2$ Kreise, weil ihre Kreise paarweise disjunkte Punktpaare tragen, also genau $q^2$; das ist die Kennzeichnung aus Stärke 5 §1.)

Im Code $C$ ist $N=N(X,Y)$, ein Punkt $W$ von $N$ ist ein Punkt des Codes in einer dritten Spalte, und $Z_W=Z(X,Y,W)$. Eine Linie an $W$ ist eine Menge von $q$ Wörtern, die paarweise genau an $X,Y,W$ übereinstimmen.

### 2. Lemma PR: Profile

Seien $c$ ein Kreis, $P\ne P'$ zwei Punkte auf $c$, $L$ eine Linie an $P$ durch $c$ und $L'$ eine Linie an $P'$ durch $c$. Für $c_1\in L\setminus\{c\}$ sei $(n_2,n_1,n_0)$ die Zahl der $c_2\in L'\setminus\{c\}$ mit 2, 1, 0 gemeinsamen Punkten mit $c_1$. Das Paar $(L,L')$ heißt **flach**, wenn stets $n_2=0$ ist.

In jeder Fastebene gilt $2n_2+n_1=q-2$: $c_1$ hat außer $P$ noch $q-2$ zu $P'$ nicht parallele Punkte, jeder liegt auf genau einem Kreis von $L'$, keiner auf $c$. Flach heißt also Profil $(0,q-2,1)$.

**Lemma PR.** Sei $q$ ungerade und $\mathfrak L=N+\omega$ eine Ergänzung. Dann hat für jedes $c_1$ das Paar (ω-Linie, ω-Linie) das Profil $(0,q-2,1)$ und jedes der Paare (Büschel, Büschel), (Büschel, ω), (ω, Büschel) das Profil $\bigl(\tfrac{q-3}2,1,\tfrac{q-1}2\bigr)$. Für $q\ge5$ ist also genau das Paar (ω, ω) flach.

*Beweis.* *(ω, ω).* $c,c_1,c_2$ gehen durch den Punkt $\Omega$ des neuen Erzeugers. Zwei Kreise durch $\Omega$ haben in $N$ höchstens einen gemeinsamen Punkt.

*(Büschel, Büschel).* $c_1$ berührt $c$ in $P$, also $P'\notin c_1$. Nach (F2) enthält das Büschel $L'$ genau einen Kreis, der $c_1$ berührt, und das ist $c$. Jeder andere Kreis von $L'$ trifft $c_1$ in $\mathfrak L$ in 0 oder 2 Punkten. $L'$ überdeckt die $q$ zu $P'$ nicht parallelen Punkte von $c_1$ genau einmal, $c$ nimmt $P$, die übrigen $q-1$ Punkte liegen paarweise auf $(q-1)/2$ Kreisen. Genau eines dieser Paare enthält den ω-Punkt von $c_1$. Der zugehörige Kreis hat in $N$ einen gemeinsamen Punkt mit $c_1$, die anderen $(q-3)/2$ haben zwei.

*(Büschel, ω).* $c_1$ berührt $c$ in $P$, die Kreise $c_2\in L'$ gehen durch $P'$ und $\Omega=\omega(c)$, und $\Omega\notin c_1$. Die $q-1$ zu $P'$ und $\Omega$ nicht parallelen Punkte von $c_1$ liegen auf je einem Kreis durch $P',\Omega$. $c$ nimmt $P$. In der Ableitung bei $P'$ ist $c_1$ mit dem Fernpunkt ein Oval und $\Omega$ ein Punkt außerhalb, durch den die Tangente $c$ geht. Nach Qvist geht genau eine weitere Tangente durch $\Omega$. Sie ist ein Kreis, denn der neue Erzeuger durch $\Omega$ ist eine Sekante ($V$ und der ω-Punkt von $c_1$). Sie trägt einen Punkt, die übrigen $q-3$ Punkte liegen paarweise auf $(q-3)/2$ Kreisen. Kein Schnittpunkt liegt auf dem neuen Erzeuger.

*(ω, Büschel).* $c_1$ geht durch $P$ und $\Omega$, also $P'\notin c_1$. Nach (F2) berührt genau ein Kreis $d$ des Büschels $L'$ den Kreis $c_1$, und $d\ne c$ wegen $c\cap c_1=\{P,\Omega\}$. $L'$ überdeckt die $q$ zu $P'$ nicht parallelen Punkte von $c_1$ genau einmal: $c$ nimmt $P$ und $\Omega$, $d$ einen, die übrigen $q-3$ liegen paarweise. Alle liegen in $N$, weil der ω-Punkt von $c_1$ auf $c$ liegt. $\square$

Gerechnet: an allen $(c,P,P')$ der miquelschen Fastebene für $q=5$ (1 250 Fälle) und $q=7$ (7 203), Stichprobe $q=11$.

### 3. Lemma U: Eindeutigkeit der Ergänzung

**Lemma U.** Sei $q\ge5$ ungerade. Eine Laguerre-Fastebene der Ordnung $q$ hat höchstens eine Ergänzung (bis auf Umbenennung der Symbole der neuen Spalte).

*Beweis.* Seien $\omega,\omega'$ zwei Ergänzungen und $\mathfrak L=N+\omega$. Nach Lemma Z2 (c) sind die Fasern von $\omega'$ auf $Z_P$ an jedem Punkt die ω-Klasse oder die Büschelklasse von $\mathfrak L$. Angenommen, an einem Punkt $P$ ist es die Büschelklasse. Wähle $c\ni P$ und $P'\in c$, $P'\ne P$. Die Kreise des Büschels von $c$ in $P$ und die Kreise der ω′-Faser von $c$ durch $P'$ haben alle denselben ω′-Wert, also paarweise höchstens einen gemeinsamen Punkt. Das Paar (Büschel an $P$, Linie an $P'$) wäre flach, gegen Lemma PR. Also stimmen die Fasern von $\omega'$ an jedem Punkt mit der ω-Klasse überein. Sei $c$ ein Kreis und $c_1\ne c$ mit $\omega(c_1)=\omega(c)$ und einem gemeinsamen Punkt. Die ω-Faser von $c$ besteht aus den Kreisen gleichen ω-Werts, die $c$ oder $c_1$ treffen (affine Ebene der Ableitung im ω-Punkt). Alle diese haben den ω′-Wert von $c$. Die ω′-Faser enthält also die ω-Faser, beide haben $q^2$ Kreise. $\square$

Die Schranke ist scharf: $[3]^3$ hat 4 Ergänzungen, die ergänzbare Fastebene der Ordnung 4 hat 2 (die Laguerre-Ebene der Ordnung 4 trägt ein Hyperoval). Folge für den Code: Zu jedem ergänzbaren $N(X,Y)$ gibt es **die** Spalte $\omega_{XY}$. Die Zuordnung „ergänzbares Paar $\{X,Y\}$, dritter Punkt $W$ $\mapsto$ ausgezeichnete Klasse von $Z(X,Y,W)$“ ist wohldefiniert, die Wahlfreiheit in Satz S5 entfällt.

### 4. Satz SY: Synchronisation längs Dreierketten

**Bedingung (SY)** für eine Klassenwahl $\sigma$: Sind $c_1\sim_Pc$ und $c\sim_{P'}c_2$ mit $P\ne P'$, so ist $\lvert c_1\cap c_2\rvert\le1$, und haben $c_1,c_2$ einen gemeinsamen Punkt $Q$, so ist $c_1\sim_Qc_2$.

Ein Paar aus einer Klasse $\kappa$ an $P$ und einer Klasse $\kappa'$ an einem nicht parallelen Punkt $P'$ heißt **flach**, wenn für jeden der $q$ Kreise $c$ durch $P$ und $P'$ das Paar (κ-Linie von $c$, κ′-Linie von $c$) flach im Sinn von §2 ist. Der erste Teil von (SY) ist die Flachheit aller Paare $(\sigma_P,\sigma_{P'})$, kurz **(FL)**. Der zweite Teil sagt: Ein Dreieck aus drei Kreisen, die sich paarweise in genau einem Punkt treffen (drei verschiedene Punkte), hat nie genau zwei σ-Ecken.

**Satz SY.** Sei $q\ge4$ und $N$ eine Fastebene der Ordnung $q$.

- (a) Ist $N+\omega$ eine Ergänzung, so erfüllt die Wahl der ω-Klassen (SY).
- (b) Erfüllt eine Klassenwahl $\sigma$ die Bedingung (SY), so gibt es eine Ergänzung $\omega$ von $N$, deren Fasern an jedem Punkt $P$ die Klasse $\sigma_P$ sind.

*Beweis.* (a) $c_1,c,c_2$ haben denselben ω-Wert, also paarweise höchstens einen gemeinsamen Punkt, und zwei Kreise gleichen ω-Werts durch $Q$ liegen in derselben ω-Linie an $Q$.

(b) Für einen Kreis $c$ sei $S^+(c)=\{d:d\approx c\}$. Zwei Linien durch $c$ an verschiedenen Punkten haben nur $c$ gemeinsam, also $\lvert S^+(c)\rvert=q^2-q+1$.

*Schritt 1.* Zwei Kreise aus $S^+(c)$ haben höchstens einen gemeinsamen Punkt, und haben sie einen, so sind sie $\approx$. Das ist (SY), für zwei Kreise derselben Linie die Definition.

*Schritt 2.* Sei $c_1\sim_Pc$ und $\mathfrak F=S^+(c)\cup S^+(c_1)$. Sei $Q\in c_1$, $Q\ne P$, und $M_Q$ die $\sigma_Q$-Linie von $c_1$. Durch $Q$ gehen genau $q-1$ Kreise von $S^+(c)$: für jeden zu $Q$ nicht parallelen Punkt $P'$ von $c$ der Kreis der $\sigma_{P'}$-Linie von $c$ durch $Q$. Einer davon ist $c_1$. Nach Schritt 1 treffen sie sich paarweise nur in $Q$ und sind $\approx$, also paarweise $\sim_Q$. Sie liegen damit alle in $M_Q$, und $M_Q$ enthält genau einen weiteren Kreis $d_Q\notin S^+(c)$. Der Kreis $d_Q$ ist disjunkt zu $c$: Er trifft die $q-1$ genannten Kreise nur in $Q$, und diese überdecken alle zu $Q$ nicht parallelen Punkte von $c$. Für $Q\ne Q'$ ist $d_Q\ne d_{Q'}$, weil ein Kreis von $M_Q$ den Kreis $c_1$ nur in $Q$ trifft. Also
$$S^+(c_1)\setminus S^+(c)=\{d_Q:Q\in c_1\setminus\{P\}\},\qquad\lvert\mathfrak F\rvert=q^2.$$
Mit vertauschten Rollen: $S^+(c)\setminus S^+(c_1)=\{p_{P'}:P'\in c\setminus\{P\}\}$, wobei $p_{P'}$ der Kreis der $\sigma_{P'}$-Linie von $c$ ist, der $c_1$ nicht trifft.

*Schritt 3.* Je zwei Kreise von $\mathfrak F$ haben höchstens einen gemeinsamen Punkt, und haben sie einen, so sind sie $\approx$. Innerhalb von $S^+(c)$ und innerhalb von $S^+(c_1)$ ist das Schritt 1. Bleibt $d_Q$ gegen $p_{P'}$.

- *$Q$ nicht parallel zu $P'$.* Sei $e$ der Kreis der $\sigma_{P'}$-Linie von $c$ durch $Q$. Er liegt in $M_Q$. Dann ist $p_{P'}\sim_{P'}e\sim_Qd_Q$ mit $P'\ne Q$, und (SY) gibt die Behauptung.
- *$Q$ parallel zu $P'$.* Die $\sigma_{P'}$-Linie von $c$ besteht aus $c$, $p_{P'}$ und den Kreisen $e_{Q'}$ durch $Q'\in c_1\setminus\{P,Q\}$. Jeder liegt in $M_{Q'}\subset S^+(c_1)$ und hat nach Schritt 1 höchstens einen Punkt mit $d_Q$ gemeinsam. Die $q-1$ zu $P'$ nicht parallelen Punkte von $d_Q$ liegen auf je einem Kreis der Linie, keiner auf $c$. Sei $x=\lvert d_Q\cap p_{P'}\rvert\le2$. Wegen $q-1-x\ge1$ gibt es ein $Q'$ und einen Punkt $R\in e_{Q'}\cap d_Q$, und nach Schritt 1 ist $e_{Q'}\sim_Rd_Q$. Es ist $R\ne P'$, weil $d_Q$ den Kreis $c$ nicht trifft. Also $p_{P'}\sim_{P'}e_{Q'}\sim_Rd_Q$, und (SY) gibt die Behauptung.

*Schritt 4.* Durch jeden Punkt $Q$ gehen höchstens $q$ Kreise von $\mathfrak F$, denn sie sind paarweise $\sim_Q$ und liegen in einer Linie. Die Zahl der Inzidenzen ist $q^2\cdot q$ bei $q^2$ Punkten, also sind es genau $q$, eine volle $\sigma_Q$-Linie. Damit ist $\mathfrak F$ unter $\approx$ abgeschlossen und die Klasse von $c$ in der transitiven Hülle. Die Klassen zerlegen die $q^3$ Kreise in $q$ Mengen von je $q^2$ Kreisen, die sich paarweise in höchstens einem Punkt treffen. Das ist eine Ergänzung, und ihre Fasern an $Q$ sind $\sigma_Q$. $\square$

**Folgerung SY′.** Sei $q\ge5$, und an jedem Punkt sei die Unverbundenheit das Gitter aus genau zwei Klassen (Bruck). Dann folgt (SY) aus (FL). Für ungerades $q\ge5$ gilt also:

> $N$ ist genau dann ergänzbar, wenn man an jedem Punkt eine der zwei Klassen so wählen kann, dass für je zwei nicht parallele Punkte das Paar der gewählten Klassen flach ist. Die Wahl ist dann eindeutig, und kein anderes Klassenpaar zweier Punkte ist flach.

*Beweis.* Seien $c_1\sim_Pc\sim_{P'}c_2$ mit $c_1\cap c_2=\{Q\}$. Die $q-1\ge3$ Kreise von $S^+(c)$ durch $Q$ sind nach (FL) paarweise unverbunden an $Q$, liegen also in einer Gitterlinie $L$. Ist $L$ keine $\sigma_Q$-Linie, so liegen sie in $q-1$ verschiedenen $\sigma_Q$-Linien $M_e$. Für $f\in M_e$, $f\ne e$, gibt (FL), angewandt auf $e$ mit den Punkten $e\cap c$ und $Q$, dass $f$ den Kreis $c$ in höchstens einem Punkt trifft. Das sind $(q-1)^2$ Kreise durch $Q$ außerhalb von $L$. Durch $Q$ gehen aber $\binom{q-1}2$ Kreise mit zwei Punkten auf $c$, also höchstens $q^2-\binom{q-1}2-(q-1)=(q^2+q)/2$ solche Kreise außerhalb von $L$. Für $q\ge5$ ist $(q-1)^2>(q^2+q)/2$. Eindeutigkeit und der letzte Satz sind Lemma U und Lemma PR. $\square$

Für $q=3$ ist (FL) leer (512 Wahlen), (SY) lässt genau die 4 Ergänzungen übrig.

**Tangentenform.** (SY) ist gleichwertig zu:

> **(TB)** Für jeden Kreis $K$ und jeden Punkt $W\notin K$ liegen die $q-1$ Kreise durch $W$, die $K$ in einem Punkt $U$ treffen und dort in der $\sigma_U$-Linie von $K$ liegen, in einer gemeinsamen $\sigma_W$-Linie.

*Beweis.* Zu jedem der $q-1$ zu $W$ nicht parallelen Punkte $U$ von $K$ enthält die $\sigma_U$-Linie von $K$ genau einen Kreis $c_U$ durch $W$. (SY) $\Rightarrow$ (TB): $c_U\sim_UK\sim_{U'}c_{U'}$, die beiden haben $W$ gemeinsam, also $c_U\sim_Wc_{U'}$. (TB) $\Rightarrow$ (SY): Sei $c_1\sim_Wc\sim_UK$. Dann ist $c=c_U$, und die $\sigma_W$-Linie von $c$ besteht aus den $q-1$ Kreisen $c_{U'}$ und einem weiteren Kreis $d$. Die $c_{U'}$ überdecken die $q-1$ zu $W$ nicht parallelen Punkte von $K$, also trifft $d$ den Kreis $K$ nicht. Der Kreis $c_1$ ist ein $c_{U'}$ mit $U'\ne U$ (ein gemeinsamer Punkt, und $c_1\sim_{U'}K$) oder $d$ (keiner). $\square$

In der Ebene über $Z_W$ ist $K$ mit dem Fernpunkt $V$ ein $q$-Bogen. (TB) sagt, dass er einen Punkt $R$ mit $q-1$ Tangenten hat, dass $R$ auf der Geraden der Klasse $\sigma_W$ liegt und dass diese Tangenten gerade die σ-Tangenten sind. Die Ebene über $Z_W$ gibt es mit einer Ergänzung oder nach Bruck. Für ungerades $q\ge5$ ist ein solcher Punkt eindeutig: Ein Punkt mit $q-1$ Tangenten liegt auf einer der beiden Zusatzgeraden durch $V$ (sonst läge er mit $V$ und einem Punkt von $K$ auf einem Erzeuger), und $K\cup\{V,R\}$ ist ein Oval. Durch einen zweiten solchen Punkt $R'$ gingen mindestens $q-2>2$ Tangenten dieses Ovals, gegen Qvist. Bei $q=4$ gibt es zwei, passend zu den zwei Ergänzungen. Lemma Λ (Nr. 358) ist die über $K$ gemittelte, notwendige Fassung.

**Lesart.** Der **flache Graph** $\mathfrak G(N)$ hat die $2q^2$ Paare (Punkt, Klasse) als Ecken und die flachen Paare an nicht parallelen Punkten als Kanten. Ob $((P,\kappa),(P',\kappa'))$ flach ist, entscheidet die Abwesenheit eines Tripels $(c,c_1,c_2)$ mit den Schnittzahlen $(1,1,2)$: $c_1$ auf der κ-Linie von $c$ an $P$, $c_2$ auf der κ′-Linie von $c$ an $P'$. In einer ergänzbaren Fastebene ist $\mathfrak G$ der vollständige $q$-partite Graph auf den $q^2$ ω-Ecken und sonst leer. Eine nicht ergänzbare Fastebene ungerader Ordnung hat nach Steinke 2000 lauter nicht desarguessche Ableitungen, und nach SY′ hat ihr flacher Graph keine volle Auswahl. Das ist prüfbar, sobald jemand einen Kandidaten hat, mit $O(q^7)$ Vergleichen.

**Im Code.** Für $N=N(X,Y)$ und Punkte $W,U$ in zwei weiteren Spalten: Eine Linie $\ell$ von $Z(X,Y,W)$ und eine Linie $m$ von $Z(X,Y,U)$ durch ein gemeinsames Wort sind flach, wenn kein $w_1\in\ell$ mit einem $w_2\in m$ an vier Stellen übereinstimmt. Ein Verstoß ist ein Tripel $(w,w_1,w_2)$ von Codewörtern mit den Übereinstimmungszahlen $(3,3,4)$, wobei $w\cap w_1=\{X,Y,W\}$, $w\cap w_2=\{X,Y,U\}$ und $w_1\cap w_2\supset\{X,Y\}$. (E) für $N(X,Y)$ heißt: Unter den $2^{q^2}$ Auswahlen einer Linienklasse je drittem Punkt gibt es eine ohne $(3,3,4)$-Tripel.

### 5. Was im Code daraus folgt

Sei $q\ge15$ ungerade und $C$ ein $(q+2,q^5,q-2)_q$-Code. $\mathcal G$ sei der Graph auf den $q(q+2)$ Punkten mit den Kanten $\{X,Y\}$, für die $N(X,Y)$ ergänzbar ist.

1. **Kanonische Spalten.** Nach Lemma U gehört zu jeder Kante von $\mathcal G$ genau eine Spalte $\omega_{XY}$. Für jeden dritten Punkt $W$ zeichnet sie eine der zwei Klassen von $Z(X,Y,W)$ aus, und nach Lemma PR ist sie die einzige Klassenwahl auf $N(X,Y)$, deren Paare flach sind.
2. **Schubfach in beschrifteter Form.** In einem Code, in dem $D_X$ sich wie der RS-Code der Länge $q+1$ verhielte, trüge jede Klasse von $Z(X,Y,W)$ einen der Namen $Y$, $W$ (in $D_X$ heißt die Klasse $\omega_{XY}$ „$Y$“, die Klasse $\omega_{XW}$ „$W$“). Die drei Beschriftungen aus $D_X$, $D_Y$, $D_W$ sind nach Lemma NC unverträglich: $D_X$ gibt $Y\mapsto\kappa_1$, $W\mapsto\kappa_2\ne\kappa_1$; $D_Y$ gibt $X\mapsto\kappa_1$, also $W\mapsto\kappa_2$; $D_W$ müsste $X\mapsto\kappa_2$ und $Y\mapsto\kappa_2$ geben. Das ist Satz S5. Es zeigt, woran ein Code scheitern muss: an der RS-Artigkeit mindestens eines der drei $D$.
3. **Es genügt (E) für Schichten.** Satz S5 braucht (E) nur für Fastebenen, die Schicht eines $OA(q^4;4,q+1,q)$ sind, sogar zweier solcher, die selbst je $(q-1)q^4$ Außenwörter tragen. Die Vermutung „jede Schicht eines $OA(q^4;4,q+1,q)$ ungerader Ordnung ist ergänzbar“ ist schwächer als (E) und reicht.
4. **Dichte (Mantel).** $\mathcal G$ ist dreiecksfrei, hat also höchstens $\lfloor q^2(q+2)^2/4\rfloor$ Kanten. Mindestens $(q^3(q+2)+1)/4$ der $q^2\binom{q+2}2$ Fastebenen des Codes sind nicht ergänzbar, das ist mehr als der Anteil $q/(2q+2)$. Für $q=15$: mindestens 14 344 von 30 600.
5. **Nachbarschaften.** Die Nachbarn eines Punkts $X$ in $\mathcal G$ sind paarweise nicht benachbart. Sind $N(X,Y)$ und $N(X,W)$ ergänzbar, so ist $N(Y,W)$ es nicht, und seine Kreise außerhalb von $X$ sind vollständige $q$-Bögen der Ebene über $Z(X,Y,W)$ (Stärke 5, Folgerung 4).

### 6. Warum die vier Wege des Auftrags nicht tragen

#### 6.1 Λ-Gleichheit für die Außenwortfamilien (Negativ N1)

Sei $N(X,Y)$ ergänzt zu $\mathfrak L$, $W$ ein dritter Punkt und $F$ ein Außenwort durch $W$ (durch $X$, nicht durch $Y$, oder umgekehrt). In der Ableitung von $\mathfrak L$ bei $W$ ist $F_J\cup\{V\}$ ein $q$-Bogen mit den Tangenten $a$ (ω-Gerade) und $b$ (Ferngerade, Büschelklasse) in $V$. Sei $T$ die Menge seiner $2(q-1)$ übrigen Tangenten, $e_R$ die Zahl der Tangenten durch einen Punkt $R$ von $a\cup b$, und $\Lambda_a=\sum_{R\in a}\binom{e_R}2$, $\Lambda_b=\sum_{R\in b}\binom{e_R}2$. Für einen Kreis $E$ von $\mathfrak L$ außerhalb von $W$ sei $k(E)=\lvert E\cap F_J\rvert\le3$ und $t(E)$ die Zahl der Kreise aus $T$, die $E$ in $\mathfrak L$ berühren.

**Lemma M.** $t\equiv k\pmod2$, $\sum t=2q(q-1)^2$, $\sum tk=2(q-1)^3$, $\sum\binom t2=(q-1)\bigl(\binom{2q-2}2-\Lambda_b\bigr)$, und
$$\sum_E(t-k)^2=4(q-1)^3-2(q-1)\,\Lambda_b .$$
Die Zahl $\sum\binom t3$ ist die Zahl der Dreiecke aus $T$ in der affinen Ebene ohne $b$, nämlich $\binom{2q-2}3-S_3-(2q-4)\Lambda_b+2T_b$ mit $S_3=\sum_{Q\notin b}\binom{m(Q)}3$, $T_b=\sum_{R\in b}\binom{e_R}3$, wobei $m(Q)$ die Zahl der Tangenten durch $Q$ ist.

*Beweis.* Parität wie Lemma P: $\sum_Ca_Cb_C=q\,k(E)+(q-1)^2$ über die Kreise $C$ durch $W$, und $a_C$ ist genau für $C\in T$ ungerade. Lemma V (a) gibt $\sum t$, (d) gibt $\sum tk$. Zwei Tangenten mit einem zweiten gemeinsamen Punkt haben $q-1$ gemeinsame Berührer außerhalb von $W$ (V (b)), zwei mit gemeinsamem Punkt auf $b$ berühren sich in $W$ und haben nach (F2) keinen. Drei Tangenten haben genau dann einen gemeinsamen Berührer, wenn sie paarweise einen zweiten Punkt gemeinsam haben und nicht alle drei denselben (V (c), Qvist). Die Momente von $k$ sind $\sum k=q(q-1)^2$, $\sum\binom k2=\binom{q-1}2(q-1)$. Einsetzen. $\square$

Im RS-Modell (kubische Polynome, $q=7,11,13$) ist $\Lambda_b=\binom{q-1}2+\tfrac{q-1}2$, $\Lambda_a=q-1$: Alle Häufung liegt auf $b$, in einem Punkt mit $q-1$ Tangenten.

Was eine ergänzte Ebene über ein Außenwort sagt, ist damit:

- **Auf $a$ ist Häufung verboten** (Folgerung K″, Nr. 358): kein Punkt von $a$ trägt $q-1$ Tangenten, $q\ge15$.
- **Auf $b$ ist Häufung gemessen, nicht erzwungen.** Das LP mit den Unbekannten „gemeinsame Verteilung von $(k,t)$“ und allen Gleichungen aus Lemma M ist zulässig für die Parameterfamilie „ein Punkt von $b$ mit $2j$ Tangenten, alle anderen Punkte von $a\cup b$ mit je 2, die übrigen Punkte mit 1, 3 oder 5“, für **jedes** $j$ von 1 (keine Häufung, $\Lambda_b=q-1$) bis $(q-1)/2$ (volle Häufung), $q=11,13,15,17,19,25$. Für $q=11$, $j=1$ ist der Zeuge ganzzahlig: $(k,t)$ mit Vielfachheiten $(0,0){:}125$, $(0,2){:}240$, $(0,4){:}75$, $(1,1){:}360$, $(1,3){:}200$, $(2,0){:}5$, $(2,4){:}85$, $(3,1){:}120$.

Das sind Verteilungen, keine Geometrien. In $PG(2,q)$ erzwingt Segre volle Häufung, in beliebigen Ebenen nichts (vollständige 9-Bögen in der Hall- und der Hughes-Ebene, [Literaturwache](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf)). Der Weg „Λ-Gleichheit im Code“ bräuchte eine Zählung, die $\Lambda$ von unten beschränkt. Lemma Λ beschränkt von oben, Lemma M ist eine Gleichung, und die Summe der Vierecke $N_4$, an der $\theta$ hängt (Stärke 5 §6.3), ist über die drei Familien nur durch „jedes Viereck liegt auf höchstens einem Kreis einer der drei Sorten“ gekoppelt. Das gibt wieder eine obere Schranke.

#### 6.2 Direkt (E): keine Starrheit bei Defizienz 2 (Negativ N2)

Satz K lebt von (F2) und (F3): Parität plus Mittelwert legen die Berührzahlen fest. In einer Fastebene gilt die Parität weiter. Für $p\ne p'$ auf einem Erzeuger $g$, Kreise $A,B$ durch $p'$ und $z_p(A,B)$ = Zahl der Kreise durch $p$, die mit $A$ und mit $B$ genau einen Punkt gemeinsam haben:

$$z_p(A,B)\equiv\lvert A\cap B\setminus g\rvert\pmod2,\qquad\sum_{B\ne A}z_p(A,B)=2(q-1)(2q-3).$$

In der Laguerre-Ebene steht rechts $q(q-1)$ bei $q(q-1)$ Kreisen $B$ mit ungeradem $z$, also $z\in\{0,1\}$ (Regel 3). In der Fastebene stehen $(q-1)^2$ Kreise mit ungeradem $z$ gegen die Summe $2(q-1)(2q-3)$, es bleibt ein Überschuss von $(q-1)(3q-5)$, und nichts legt seine Verteilung fest. In der miquelschen Fastebene ist $z=q-1$ für ω-gleiche $B$. Für berührende $B$ ist $z=2$ bei $q=7,11$ und $z\in\{0,4\}$ bei $q=5,13$ (nach der Gegenlese allgemein 2 für $q\equiv3$, $\{0,4\}$ für $q\equiv1\pmod4$). Für verbundene $B$ ist $z\in\{1,3\}$ bei $q=5,7,11$ und $z\in\{1,3,5\}$ bei $q=13$ (gerechnet). Der Überschuss **ist** die Information „welche der zwei Klassen ist die ω-Klasse“. Bei Stärke 4 mit $q+2$ Spalten hat der Zweierschnitt Defizienz 1 und keine Wahl, deshalb trägt dort die Zählung. Bei Stärke 5 ist jede Zählung in einer Fastebene so lange unbestimmt, bis die $q^2$ Bits gesetzt sind. Das ist die Stelle, an der (E) sitzt, und Satz SY sagt, dass dort **nur** diese Bits sitzen.

#### 6.3 Extremalgraph (Negativ N3)

$\mathcal G$ ist dreiecksfrei auf $q(q+2)$ Ecken. Ein Dreieck ist erzwungen, sobald mehr als $q^2(q+2)^2/4$ Fastebenen ergänzbar sind, das ist mehr als die Hälfte. Zwei Hindernisse:

- **Symmetrie.** Ein Beweis aus den Codeaxiomen, dass ein benanntes $N(X,Y)$ ergänzbar ist, gilt für jedes Paar und ist schon der ganze Satz. Der Graphenweg gewinnt nur, wenn Ergänzbarkeit als **Summe** über Paare von unten beschränkt wird.
- **Es gibt keine solche Summe.** Die verfügbaren Summen (Lemma Λ, $\theta$, $N_4$) sind nach oben beschränkt und werden bei Ergänzbarkeit mit Gleichheit erreicht. Aus „Mittelwert höchstens $M$, ergänzbar bei Gleichheit“ folgt keine untere Dichte.

Bewiesen ist die Gegenrichtung (§5, Punkt 4): Mindestens $(q^3(q+2)+1)/4$ Fastebenen eines Codes sind nicht ergänzbar.

#### 6.4 Synchronisation (Dots Punkt 1): bewiesen, aber ohne Objekt (Negativ N4)

Satz SY ist das lokale Synchronisationslemma. Es reduziert (E) auf die Existenz einer flachen Auswahl, entscheidet sie aber nicht. Ein Zyklus mit Widerspruch „ließe unmittelbar erkennen, warum (E) scheitert“ (Dot). Gesucht wäre ein Objekt, an dem die Klassen existieren und erst die Synchronisation scheitert. Bei $q=4$ gibt es das nicht: Von den 64 reduzierten lateinischen Würfeln ist einer ergänzbar (zwei Ergänzungen, zwei (SY)-Wahlen). 42 haben an 8 Punkten keine Klasse, 21 an allen 16 (die Ableitung ist dort $\mathbb Z_4$, ohne Transversale). Für ungerades $q\ge5$ ist kein nicht ergänzbares Objekt bekannt. Der flache Graph ist also an keinem Gegenbeispiel geeicht, nur an den ergänzbaren Fällen $q=3,4,5,7,11$.

#### 6.5 Widerspruch ohne (E): der Weg der Länge 2 (Negativ N5)

Das Nächstliegende nach S5 wäre: Schon zwei ergänzbare Fastebenen $N(X,Y)$, $N(Y,W)$ mit gemeinsamem Punkt geben einen Widerspruch. Dann lägen alle Nachbarn eines Punkts in $\mathcal G$ in einer Spalte, und höchstens der Anteil $1/(q+1)$ der Fastebenen wäre ergänzbar. Das scheitert an folgender Struktur:

- $N(X,Y)$ und $N(Y,W)$ liegen beide in $D_Y$. Im RS-Code der Länge $q+1$ sind zwei solche Schichten ergänzbar, mit verschiedenen Klassen auf $Z$. Innerhalb eines $D$ gibt es keinen Widerspruch.
- Die dritte Familie, die Wörter $F$ durch $X,W$ außerhalb von $Y$, liegt außerhalb von $D_Y$. Über sie ist bewiesen: Kein Punkt von $a\cup b$ trägt $q-1$ ihrer Tangenten (Folgerung 4). Das ist Nicht-Konzentration.
- Für einen Widerspruch müsste man zeigen, dass $F$ doch einen solchen Punkt hat. Die beiden ergänzten Ebenen liefern dafür nur Lemma M mit vertauschten Rollen von $a$ und $b$, zusammen $\sum_1(t-k)^2+\sum_2(t-k)^2=8(q-1)^3-2(q-1)\Lambda$, und Lemma Λ gibt $\Lambda\le(q^2-1)/2$. Beide Seiten sind verträglich mit $\Lambda=2(q-1)$.

Ein Gegenmodell wäre eine projektive Ebene ungerader Ordnung mit einem Punkt $V$, zwei Geraden $a,b$ durch $V$, zwei Laguerre-Ebenen über den Geraden außerhalb von $V$ (Ovale mit Tangente $b$ durch je einen Punkt von $a$, und umgekehrt) und dazu $(q-1)q^2$ vollständigen $q$-Bögen mit den Tangenten $a,b$ in $V$, die mit den Geraden eine Fastebene bilden. In $PG(2,q)$ gibt es das nicht (Segre). Ob es das in einer nicht desarguesschen Ebene gibt, ist mit den vorhandenen Mitteln nicht zu entscheiden.

### 7. Was fehlt, genau

Um S5 zum Schluss zu bringen, genügt eines der folgenden Lemmata für ungerades $q\ge15$. Keines ist bewiesen.

- **(K1) Vollpunkt aus zwei Familien.** In einem Code hat jeder Kreis $K$ von $N(X,Y)$ außerhalb von $W$ in der Ebene über $Z(X,Y,W)$ einen Punkt mit $q-1$ Tangenten. Mit (TB) fehlte dann noch, dass die Punkte für alle $K$ auf derselben Geraden liegen und dass die Tangenten die σ-Tangenten sind (zwei weitere Bits je Punktpaar).
- **(K2) Schicht-(E).** Jede Schicht eines $OA(q^4;4,q+1,q)$ ist ergänzbar.
- **(K3) Konzentration der dritten Familie.** Sind $N(X,Y)$, $N(Y,W)$ ergänzt, so hat ein Wort durch $X,W$ außerhalb von $Y$ einen Punkt mit $q-1$ Tangenten. (Zusammen mit Folgerung 4 ein Widerspruch schon aus zwei ergänzbaren Fastebenen.)

Allen dreien fehlt dieselbe Zutat: eine Aussage, die Tangenten **sammelt**. Die Zusatzstruktur des Codes (zwei Außenwortfamilien, Ableitungen $D_X$, gemeinsame Zweierschnitte) geht in §4 als $(3,3,4)$-Tripel ein. Eine Zählung dieser Tripel über die drei Fastebenen eines Dreierschnitts wäre der nächste Versuch. Nach §6.1 muss sie mehr benutzen als Lemma V.

### 8. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5_dreieck
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -
gegenlese/run.sh | diff -u gegenlese/output.txt -     # Exit-Code 1 von ref.py ist erwartet, siehe unten
```

- [`fastebene.py`](../../scripts/fernziel/staerke5_dreieck/fastebene.py): Fastebenen als Wortlisten; Linien und Klassen durch Suche (Cliquen, exakte Überdeckung), (FL), (SY), alle Klassenwahlen, Ergänzungen durch Färbung des Zweipunkt-Graphen; miquelsche Fastebene; reduzierte lateinische Würfel.
- [`check.py`](../../scripts/fernziel/staerke5_dreieck/check.py), [`momente.py`](../../scripts/fernziel/staerke5_dreieck/momente.py), nur Standardbibliothek, zusammen 5 s.
  - Teil A: Klassen je Punkt, Zahl der Ergänzungen, der (FL)- und der (SY)-Wahlen für $[3]^3$, alle 64 reduzierten Würfel der Ordnung 4, die miquelsche Fastebene bei $q=5,7$.
  - Teil B: Profile aus Lemma PR und „genau ein flaches Paar“ für alle Punktpaare bei $q=5,7$, Stichprobe $q=11$.
  - Teil C: $(q-1)^2>(q^2+q)/2$ ab $q=5$; Mantel-Zahlen.
  - Teil D: Lemma M im RS-Modell ($q=7,11,13$); die Gleichungen aus Lemma V für beliebige Geraden- und Punktmengen ($q=7,11$).
  - Teil E: exaktes LP (Simplex über Brüchen, Blands Regel) mit Zeugen.
  - Teil F: $z_p(A,B)$ in der miquelschen Fastebene, $q=5,7,11$.

Lauf STAERKE5-DREIECK, 22.12.2026. Ziel: $OA(q^5;5,q+2,q)$, hier Prüfung von Lemmata an Modellen, kein Suchlauf. Deterministisch, kein Seed. Python 3.13.18, Intel Xeon 2,10 GHz, 4 Kerne, ein Thread. Laufzeit 5 s. Keine Moves, kein Bestwert. Belegart: Rechnung für die Modelle und das LP; Handbeweis ohne fremde Gegenlese (C) für Lemma PR, U, M, Satz SY, SY′, (TB).

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat §1 bis §4, §6.1 und §6.2 Schritt für Schritt gelesen und mit einem eigenen Programm geprüft, ohne `check.py`, `fastebene.py`, `momente.py` zu lesen ([`gegenlese/ref.py`](../../scripts/fernziel/staerke5_dreieck/gegenlese/ref.py), [Ausgabe](../../scripts/fernziel/staerke5_dreieck/gegenlese/output.txt), 3 s). Urteil: kein Fehler gefunden; Lemma PR, U, M, Satz SY (beide Teile, alle vier Schritte), SY′ und (SY) ⇔ (TB) tragen. Eingearbeitet sind seine drei Befunde: der Fall (ω, Büschel) in Lemma PR war nur durch Rollentausch begründet, der die transponierte Zählung gibt, jetzt direkt bewiesen; die Eindeutigkeit des Vollpunkts braucht ungerades $q$ (bei $q=4$ gibt es zwei); die Werte von $z$ in §6.2 hängen von $q$ modulo 4 ab. Sein Programm: 74 Prüfungen bestanden, 2 als FAIL gemeldet, Exit-Code 1. Die zwei sind seine eigenen Zusatzprüfungen der $z$-Werte bei $q=5$ und $q=13$, also der Aussage, die hier jetzt berichtigt ist. Sie bleiben im Programm unverändert stehen. Es prüft zusätzlich (SY) ⇔ (TB) an allen 512 Klassenwahlen von $[3]^3$ und allen 65 536 des ergänzbaren Würfels der Ordnung 4, Lemma M für alle 294 kubischen $F$ bei $q=7$, und dass in der miquelschen Fastebene ($q=5,7$) zu jedem Paar (Kreis, Punkt außerhalb) genau eine Linie $q-1$ Tangenten trägt, eine ω-Linie. Nicht geprüft hat er F1 bis F3, Lemma V, Lemma Z2, Bruck, §5, §6.3 bis §6.5 und das LP. Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Astra oder Gemini.

**Was die Rechnungen nicht prüfen.** Satz SY (b) ist nur an Objekten geprüft, an denen eine Ergänzung existiert oder schon die Klassen fehlen. Die Richtung „(SY) gibt eine Ergänzung“ steht allein auf dem Handbeweis. Der Abgleich bei $q=4$ stimmt mit der [Literaturwache](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf) überein (64 reduzierte Würfel, einer ergänzbar; Ableitungsprofile 16 V, 8 V + 8 C, 16 C mit 1, 42, 21 Würfeln).

### 9. Literatur

| Quelle | benutzt für | Lesestand |
|---|---|---|
| [Literaturwache zu (E)](GDR_LITERATURWACHE_ERGAENZBARKEIT_E.pdf) (GDR, Nachtrag 208) | Stand von (E); Warnung vor Paar-Momenten und lokaler Bogen-Zählung; $q=4$-Tabelle; vollständige 9-Bögen | Repo, selbst gelesen (Auszüge) |
| R. H. Bruck, *Finite nets II*, Pacific J. Math. 13 (1963) | zwei Klassen und Gitter an jedem Punkt, $q\ge5$ (nur Folgerung SY′) | Gedächtnis und Literaturwache; nicht geprüft |
| Qvist 1952 | Lemma PR, Eindeutigkeit des Vollpunkts | Standardsatz |
| G. F. Steinke 2000 (Eur. J. Combin. 21) | Einordnung: nicht ergänzbar nur mit lauter nicht desarguesschen Ableitungen | zweite Hand ([Stärke 5](STAERKE5_FABLE.md) §9) |
| Mantel 1907 | §5, Punkt 4 | Standardsatz |

**Neuheit.** Nicht geprüft. Die Eindeutigkeit der Ergänzung (Lemma U) ist in den bekannten Fällen (miquelsch, Steinke 2000) Teil der dortigen Sätze. Ob sie feldfrei für alle ungeraden $q\ge5$ in der Literatur steht, weiß ich nicht. Satz SY ist eine elementare Umformulierung und kann bekannt sein.

## Teil 2 · Drei weiterführende Punkte

### 1. Gegenlese

Satz SY (b), Schritte 2 und 3, und Folgerung SY′ sind die Stellen, an denen ein Fehler am ehesten säße: die Rollen von $d_Q$ und $p_{P'}$, der Fall „$Q$ parallel zu $P'$“, und in SY′ die Benutzung des Gitters. Lemma PR benutzt (F2) und Qvist wie Nr. 357. Vorschlag: Dot oder Gemini, mit eigenem Programm für die (SY)-Wahlen.

### 2. $(3,3,4)$-Tripel über einem Dreierschnitt

Für ein Wort $w$ durch $X,Y,W,U$ sind sechs Fastebenen beteiligt und vier Dreierschnitte mit je zwei Klassen. Die Flachheit in $N(X,Y)$ vergleicht Klassen von $Z(X,Y,W)$ und $Z(X,Y,U)$, die in $N(X,W)$ Klassen von $Z(X,W,Y)$ und $Z(X,W,U)$. Dieselbe Klasse von $Z(X,Y,W)$ tritt in drei Fastebenen auf. Die Frage: Gibt es eine Gleichung für die Zahl der $(3,3,4)$-Tripel, summiert über die Paare von Dreierschnitten eines Viererschnitts? Sie wäre die erste Kopplung, die alle drei $D$ zugleich benutzt. Ich habe keine gefunden. Im RS-Modell der Länge $q+1$ (Defizienz 3, drei Klassen je Dreierschnitt, benannt nach den Punkten) ist ein Paar genau dann flach, wenn beide Klassen denselben Namen tragen und dieser Punkt im gemeinsamen Paar liegt (Handrechnung, nicht gerechnet).

### 3. Testobjekt

Alles hier ist an ergänzbaren Fastebenen geeicht. Ein einziges nicht ergänzbares Objekt ungerader Ordnung, oder ein $OA(q^4;4,q+1,q)$, das nicht zum RS-Code gleichwertig ist, würde (K1) bis (K3) prüfbar machen. Für $q=11,13$ verlangt beides eine nicht desarguessche Ebene dieser Ordnung. Für $q=25,27$ gibt es solche Ebenen; eine Fastebene bräuchte dort $q^2$ verträgliche Ableitungen. Das ist ein Suchproblem ohne bekannten Einstieg.

## Credit

Synchronisation der zwei Zusatzklassen längs Dreierzyklen, „(E) nur für ein Dreieck“, Extremalgraph: Vorschläge von Dot ([Gegenlese](STAERKE5_GEGENLESE_DOT.md), Teil 2). Warnung vor Paar-Momenten und lokaler Bogen-Zählung, $q=4$-Tabelle: Literaturwache (GDR). Laguerre-Fastebenen: Steinke. Satz K′, Lemma NC, Satz S5, Lemma Λ: Fable (Nr. 358). Lemma PR, U, M, Satz SY, SY′, (TB), die Negativbefunde und die Rechnungen hier: Fable.

## HANDOVER

~~~
branch: claude/kind-tesla-qlvdw0 (von main 842d66b)
commit: siehe PR
target: OA(q^5; 5, q+2, q), q ungerade; ergaenzbares Dreieck N(X,Y), N(X,W), N(Y,W)
ergebnis: Ziel nicht erreicht. Kein ergaenzbares Dreieck erzwungen, (E) nicht umgangen. Satz SY: (E) <=> Klassenwahl mit
  Dreierketten-Bedingung; q ungerade >= 5: "flach" genuegt, Ergaenzung eindeutig (Lemma U, PR). Lemma M (exakte Gleichung
  fuer Lambda_b). Negativ: Momentgleichungen erzwingen keine Konzentration (LP), keine Starrheit bei Defizienz 2,
  Mantel braucht ueber die Haelfte, q = 4 scheitert schon an den Klassen, Weg der Laenge 2 nicht ausschliessbar.
live_record: keiner
run_log (letzte 3, unveraendert): LIT-SATZ-K-DOT | LIT-SATZ-K-DOT-2 | LIT-E-GDR
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer, Repro-SHA 8/8, kein CA-Kandidat
files: 10 neu (1 Bericht, 9 unter scripts/fernziel/staerke5_dreieck/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab);
  Sitzungsbranch statt eigenem Branchnamen; kein Suchlauf; Budget 5 s + 3 s Erstlauf, gleiche Zeit Repro, keine Rechnung ueber 1 h;
  gegenlese/ref.py endet mit Exit-Code 1 (2 Zusatzpruefungen ausserhalb der Behauptung, unveraendert belassen);
  Weg "direkt (E) fuer q >= 11" nur umformuliert, nicht angegriffen; (3,3,4)-Tripel ueber Viererschnitt nicht ausgefuehrt
unverified: Lemma PR, U, M, Satz SY, Folgerung SY', (TB), Mantel-Folgerung, Negativ N2, N5 (Handbeweis C, nur eigenfamiliaer
  gegengelesen); alles haengt an Nr. 357, 358 (B); Satz SY (b) rechnerisch nur an ergaenzbaren Objekten und an q = 4
  (dort fehlen schon Klassen); Folgerung SY' benutzt Bruck 1963 (Gedaechtnis); N1 sind Verteilungen, keine Geometrien;
  RS-Flachheit bei Defizienz 3 (Teil 2, Handrechnung, nicht gerechnet); Neuheit nicht geprueft
repro: cd scripts/fernziel/staerke5_dreieck && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt - && gegenlese/run.sh | diff -u gegenlese/output.txt -
sha256 (output.txt): 3ac20c56974ff5508cbed2c4bcedbb79241430bdd68e74042b2dc2b46ad5503e
decision_question: Was zuerst?
  Option A (Gegenlese Satz SY, Lemma U, PR, M durch Dot): bei Bestand "(E) <=> flache Auswahl im Graphen auf 2 q^2 Ecken,
    Ergaenzung eindeutig"; keine Formel fuer CAN, kein Tabellenwert betroffen (nicht abgerufen).
  Option B ((3,3,4)-Tripel ueber einem Viererschnitt zaehlen, Teil 2 Punkt 2): einzige offene Kopplung ueber alle drei D;
    Vorhersage keine; bei Erfolg (K1) oder (K3) und damit CAN(5, q+2, q) >= q^5 + 1 fuer ungerades q >= 15.
  Option C (Testobjekt suchen: nicht RS-artiges OA(q^4; 4, q+1, q) oder nicht ergaenzbare Fastebene ungerader Ordnung):
    kein bekannter Einstieg unter q = 25.
~~~
