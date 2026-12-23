# Stärke 5 ohne (E): Lokalform, Stufenleiter und Rechnung an nicht desarguesschen Ebenen

23.12.2026 · STAERKE5-OHNE-E · Fable (Claude Code) · Basis `f4e4e54` (main nach Merge #703) · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, eigenfamiliär gegengelesen (§9), Rechnungen mit Befehl in §9.

Grundlage: [THEOREMS](../THEOREMS.md) Nr. 357–360, 362, [Stärke 5](STAERKE5_FABLE.md), [Dreieck](STAERKE5_DREIECK_FABLE.md), [Sternkriterium (Sol)](STAERKE5_2SAT_ASTRA.md), [Gegenlese Opus, Teil 2](STAERKE5_2SAT_GEGENLESE_OPUS.md#teil-2--was-sich-ergibt-vermutet-keine-ausgeführten-beweise), [Hall(25) (Opus)](STAERKE5_HALL25_OPUS.md), Nachträge 208–216, 220, 222 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md).
Code: [`scripts/fernziel/staerke5_ohne_e/`](../../scripts/fernziel/staerke5_ohne_e/), [Ausgabe](../../scripts/fernziel/staerke5_ohne_e/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_ohne_e/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** Der Code ist **ohne (E) nicht ausgeschlossen**. Es gibt weiterhin keinen Beweis, dass für ungerades $q$ kein $(q+2,q^5,q-2)_q$-Code existiert. Der Bericht liefert drei Dinge.

1. **Eine Reduktion.** (E) lässt sich durch eine rein lokale Aussage ersetzen: (D3), „keine projektive Ebene ungerader Ordnung trägt drei Fastebenen-Familien von Bögen mit Kreuzbedingung“ (§2, §4). Aus (D3) folgt der Code-Ausschluss für alle ungeraden $q\ge5$. Für $q\ge15$ folgt (D3) aus (E); die Umkehrung ist nicht bekannt. (D3) folgt außerdem aus jeder von vier Aussagen, die nur noch von projektiven Ebenen handeln (§3).
2. **Einen Negativbefund mit Zeugen.** Die Drei-Bögen-Bedingung für ein einzelnes Tripel $\tau$ ist in einer nicht desarguesschen Ebene **kein Widerspruch**; belegt ist das in Ordnung 9. In allen drei nicht desarguesschen Ebenen der Ordnung 9 gibt es Tripel mit drei Bögen der Form, die sich paarweise genau in $\{V\}\cup\tau$ schneiden. Es gibt dort vollständige 9-Bögen und Tripel von Ovalen mit fünf gemeinsamen Punkten und gemeinsamer Tangente. Die Starrheit, die in $PG(2,q)$ Segre liefert, ist also keine Eigenschaft aller projektiven Ebenen ungerader Ordnung. Ein Beweis über die Lokalform kann nicht an einem einzelnen $\tau$ arbeiten (§5, §7). Für $q\ge25$ ist kein solcher Zeuge bekannt.
3. **Eine vollständige Rechnung in Ordnung 9 und Stichproben in Ordnung 25 und 27.** In jeder Lage jeder nicht desarguesschen Ebene der Ordnung 9 scheitert schon die Bedingung für eine einzelne Familie an Paaren: Es gibt zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden, durch die überhaupt kein Bogen der Form geht. In der Hughes-Ebene der Ordnung 25, der Ebene des regulären Fastkörpers der Ordnung 25 und einer Halbkörper-Ebene der Ordnung 27, je mit dualer Ebene, liegt in den Stichproben fast jedes Tripel in keinem Bogen (§5, §6).

| Aussage | Belegart | Bereich |
|---|---|---|
| **Satz L (Lokalform).** In der Ebene über einem Dreierschnitt bilden die Außenwörter drei Familien von je $q^2(q-1)$ Bögen der Form. Jede Familie zerfällt in $q-1$ Schichten (Netze). Bögen einer Schicht teilen höchstens einen sichtbaren Punkt, einer Familie höchstens zwei, verschiedener Familien höchstens drei. | Handbeweis (C). (c) ist Nr. 360 §4 (B), neu ist die Schichtung | jedes $OA(q^5;5,q+2,q)$, $q\ge5$ |
| **Folgerung S (Stufenleiter).** Notwendig für eine Lage $(\Pi,V,a,b)$: (S0) mindestens $3q^2(q-1)$ Bögen der Form, (S1) durch je zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden mindestens $3(q-1)$, (S2) durch jedes $\tau$ drei paarweise genau in $\tau$ schneidende. Jede der Ebenenaussagen (BZ), (BZ3), (PU3), (PU) impliziert (D3); (PU) impliziert zusätzlich (E). | Handbeweis (C), Abzählung | wie oben |
| **Satz T (Typensatz, lokal).** In einer Lokalform sind höchstens zwei der drei Fastebenen ergänzbar. Eine ergänzte Familie mit ω-Gerade $a$ verbietet in den beiden anderen jeden Ergänzungspunkt auf $a$. Sind zwei ergänzbar, besteht die dritte aus $q^2(q-1)$ vollständigen $q$-Bögen. | Handbeweis (C) aus K″, Z2 (Nr. 358, B) und Nr. 360 (B). Die Aussagen stehen als Skizze bei Opus (Teil 2, Punkt 1); neu ist, dass nur die Lokalform gebraucht wird | $q$ ungerade, $q\ge15$ |
| **Folgerung R.** (E) $\Rightarrow$ (D3) für $q\ge15$. (M′) $\Rightarrow$ (D3) für $q\ge7$. (D3) $\Rightarrow$ kein Code. | Handbeweis (C) | $q$ ungerade |
| **Befund 9a.** In Hall(9), der dualen Ebene und Hughes(9) hat jede der 4095 Lagen höchstens 1080, 408 bzw. 324 Bögen der Form (verlangt 1944, $PG(2,9)$: 1296). In jeder Lage gibt es zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden ohne Bogen und mindestens 4608 Tripel ohne Bogen. | Rechnung, vollständig (alle Lagen einzeln), zweites Verfahren an allen Lagenbahnen, drittes Programm (Gegenlese) an allen Lagen | $q=9$ |
| **Befund 9b.** In jeder der drei Ebenen gibt es Tripel $\tau$ mit drei Bögen der Form, paarweiser Schnitt genau $\{V\}\cup\tau$; nie vier. Alle solchen Dreier sind klassenrein (drei auf derselben Zusatzgeraden ergänzbare oder drei vollständige); die drei Ergänzungspunkte sind gleich oder paarweise verschieden. Vollständige 9-Bögen gibt es in allen drei Ebenen. | Rechnung, vollständig; Zeugen in der Ausgabe, direkt an der Ebene geprüft | $q=9$ |
| **Folgerung 9.** Keine nicht desarguessche Ebene der Ordnung 9 ist Ableitung einer Laguerre-Fastebene oder Ebene über einem Dreierschnitt. Mit Steinke 2000: jede Fastebene der Ordnung 9 ist miquelsch; kein $OA(9^5;5,11,9)$. Zweiter Weg zu Nr. 324 und zur Zeile $q=9$. | Rechnung (zwei Verfahren, Belegart nach Abnahme) plus Literatur (Lam–Kolesova–Thiel 1991, Steinke 2000, Bruck 1963) | $q=9$ |
| **Befund 25/27.** Hughes(25), die Ebene des regulären Fastkörpers der Ordnung 25 und die Halbkörper-Ebene `tw27`, je mit dualer Ebene: In jeder Lagenbahn liegen mindestens 92 % der gezogenen $\tau$ in keinem Bogen; geschätztes Mittel je $\tau$ in jeder Bahn unter 0,09 (verlangt 3, $PG$: 2). Kein $\tau$ mit drei Bögen gefunden. Jede dieser Ebenen ist als Ebene über einem Dreierschnitt ausgeschlossen. | Rechnung, **Stichprobe** je Lagenbahn; der Ausschluss ist exakt (ein $\tau$ mit weniger als drei Bögen je Bahn genügt) | $q=25,27$ |
| **Negativbefund.** Jeder Weg, der nur die Lokalform benutzt, muss eine Aussage über beliebige nicht desarguessche Ebenen beweisen; die drei naheliegenden lokalen Hebel (zwei Familien, ein Tripel, Momente) tragen nicht. Ein Weg über die globale Struktur des Codes ist damit nicht ausgeschlossen, ich sehe aber keinen. | Einordnung (C) mit den Zeugen aus Befund 9b | — |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Nichts davon ist eingetragen.

**Was das Ergebnis nicht ist.** Kein Fortschritt bei $q=11,13$ und kein unbedingter Ausschluss für ein $q\ge11$. (D3) ist eine Umformulierung dessen, was der Code lokal braucht; für $q\ge15$ folgt sie aus (E), aber ich kann sie nicht beweisen. Die Rechnungen betreffen einzelne Ebenen. Die Ebenen der Ordnungen 25 und 27 sind nicht klassifiziert, für die Ordnungen 11 und 13 ist keine nicht desarguessche Ebene bekannt.

### 1. Rahmen

Wie in [Stärke 5](STAERKE5_FABLE.md) §1 und [Sternkriterium](STAERKE5_2SAT_ASTRA.md) §1, §4. $C$ ist ein $OA(q^5;5,q+2,q)$ vom Index 1, $q\ge5$. Für drei Punkte $X,Y,W$ in verschiedenen Spalten $x,y,w$ ist $J$ die Menge der übrigen $q-1$ Spalten und $Z=Z(X,Y,W)$ das Netz der $q^2$ Wörter durch alle drei, gelesen auf $J$. Bruck (Defizienz 2, $q>4$) ergänzt $Z$ eindeutig zu einer affinen Ebene. $\Pi=\Pi(Z)$ ist die duale Ebene ihres projektiven Abschlusses:

- $V$ ist ein Punkt, durch ihn gehen die $q-1$ **sichtbaren Geraden** (die Spalten von $J$; ihre Punkte $\ne V$ sind die Paare (Spalte, Symbol), die **sichtbaren Punkte**) und die beiden **Zusatzgeraden** $a,b$.
- Die Geraden außerhalb von $V$ sind die Wörter von $Z$.
- Ein **Bogen der Form** ist eine Wahl je eines Punkts $\ne V$ auf jeder sichtbaren Geraden, keine drei kollinear. Mit $V$ ist das ein $q$-Bogen mit den Tangenten $a,b$ in $V$.
- Ein Bogen der Form heißt **$a$-ergänzbar**, wenn ein Punkt von $a$ ihn zu einem Oval ergänzt, entsprechend $b$-ergänzbar, sonst **vollständig**. Für ungerades $q\ge5$ gibt es höchstens einen Ergänzungspunkt (Qvist, Nr. 360 §1). Die Klasse eines Bogens ist $a$, $b$ oder $v$.
- Ein **Tripel** $\tau$ besteht aus drei nicht kollinearen sichtbaren Punkten auf drei verschiedenen sichtbaren Geraden. Es gibt $\binom{q-1}3(q^3-q^2)$ davon.

Eine **Lage** ist ein Tripel $(\Pi,V,\{a,b\})$ aus einer projektiven Ebene, einem Punkt und zwei Geraden durch ihn. $N_{\mathrm{Form}}$ bezeichnet die Zahl der Bögen der Form einer Lage. In $PG(2,q)$, $q$ ungerade, ist $N_{\mathrm{Form}}=2q^2(q-1)$, und jedes $\tau$ liegt in genau zwei Bögen, einem je Klasse (Segre; Nr. 360 §4).

**(E)**: jede Laguerre-Fastebene ungerader Ordnung $q$ ist ergänzbar. **(M′)**: jede Laguerre-Fastebene ungerader Ordnung $q\ge7$ hat eine desarguessche Ableitung. Nach Steinke 2000 ist (M′) gleichwertig dazu, dass jede solche Fastebene miquelsch ist, und (M′) impliziert (E) (Nachtrag 208).

### 2. Satz L: die Lokalform

**Satz L.** Sei $C$ ein $OA(q^5;5,q+2,q)$ vom Index 1, $q\ge5$, und $\Pi=\Pi(Z(X,Y,W))$. Für $f\in\{X,Y,W\}$ sei $\mathcal A_f$ die Menge der Wörter durch die beiden anderen Punkte, nicht durch $f$, gelesen auf $J$.

- (a) Jedes Wort aus $\mathcal A_f$ ist ein Bogen der Form. $\lvert\mathcal A_f\rvert=q^2(q-1)$, und die drei Mengen sind paarweise disjunkt.
- (b) $\mathcal A_f$ zerfällt in $q-1$ **Schichten** zu je $q^2$ Bögen, eine je Symbol $\ne f$ in der Spalte von $f$. Zwei Bögen derselben Schicht haben höchstens einen sichtbaren Punkt gemeinsam, zwei Bögen derselben Familie höchstens zwei. Jede Schicht ist ein Netz: Durch je zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden geht genau ein Bogen der Schicht.
- (c) Zwei Bögen verschiedener Familien haben höchstens drei sichtbare Punkte gemeinsam. Jedes Tripel $\tau$ liegt in genau einem Bogen jeder Familie, und die drei Bögen schneiden sich paarweise genau in $\{V\}\cup\tau$.
- (d) Für $K\in\mathcal A_f$ und $g\ne f$ ist die Zahl der $K'\in\mathcal A_g$ mit genau $3,2,1,0$ gemeinsamen sichtbaren Punkten gleich $\binom{q-1}3$, $(q-1)(q-2)$, $(q-1)(q^2-q+2)/2$, $(q-1)q(q+1)/3$.

*Beweis.* (a) Ein Wort $K$ durch $X,Y$, nicht durch $W$, und ein Wort aus $Z$ stimmen an $x,y$ überein, also an höchstens zwei Stellen von $J$. Keine Gerade außerhalb von $V$ trägt drei Punkte von $K$. Jede sichtbare Gerade trägt $V$ und einen Punkt. Durch $X,Y$ gehen $q^3$ Wörter, $q^2$ davon durch $W$. Wörter verschiedener Familien unterscheiden sich in einer der Spalten $x,y,w$; dass sie auch auf $J$ verschieden sind, folgt aus (c).

(b) Die Wörter durch $X,Y$ mit Symbol $w'\ne W$ in der Spalte $w$ sind der Dreierschnitt $Z(X,Y,W')$ mit $W'=(w,w')$, auf $J$ ein $OA(q^2;2,q-1,q)$. Zwei davon stimmen an $x,y,w$ überein, also an höchstens einer Stelle von $J$. Zwei Wörter durch $X,Y$ mit verschiedenem Symbol in $w$ stimmen an höchstens zwei Stellen von $J$ überein.

(c) ist Nr. 360 §4: Wörter verschiedener Familien teilen genau einen der drei Fixpunkte. Zu $\tau$ auf den Spalten $T\subset J$ und zwei Fixpunkten gibt Stärke 5 genau ein Wort; es liegt nicht in $Z$, weil $\tau$ nicht kollinear ist.

(d) Sei $n_i$ die Zahl der $K'$ mit $i$ gemeinsamen Punkten. Nach (c) ist $n_3=\binom{q-1}3$. Durch zwei Punkte von $K$ gehen $q-1$ Bögen von $\mathcal A_g$ (einer je Schicht), also $n_2+3n_3=\binom{q-1}2(q-1)$. Durch einen Punkt gehen $q(q-1)$, also $n_1+2n_2+3n_3=(q-1)\cdot q(q-1)$. Dazu $n_0+n_1+n_2+n_3=q^2(q-1)$. $\square$

**Lokalform.** Eine **Lokalform L3** auf einer Lage $(\Pi,V,\{a,b\})$ der Ordnung $q$ besteht aus drei Mengen $\mathcal A_1,\mathcal A_2,\mathcal A_3$ von Bögen der Form mit

- **(L-i)** jedes $\mathcal A_f$ ist in $q-1$ Schichten zu je $q^2$ Bögen zerlegt; Bögen einer Schicht teilen höchstens einen sichtbaren Punkt, Bögen einer Familie höchstens zwei;
- **(L-ii)** Bögen verschiedener Familien teilen höchstens drei sichtbare Punkte.

Aus (L-i) folgt durch Abzählen, dass jede Schicht jedes Punktpaar und jede Familie jedes Tripel $\tau$ genau einmal überdeckt ($q^2\binom{q-1}2$ Paare, $q^2(q-1)\binom{q-1}3$ Tripel, keines doppelt). Aus (L-ii) folgt, dass die drei Familien disjunkt sind ($q-1\ge4$). Gleichwertig, ohne Ebene: drei Laguerre-Fastebenen $N_1,N_2,N_3$ der Ordnung $q$ mit je einem Punkt $P_f$, deren Ableitungen in $P_f$ dasselbe Netz $Z$ auf denselben $q-1$ Spalten sind, und deren Kreise außerhalb von $P_f$ über Kreuz an höchstens drei dieser Spalten übereinstimmen. $N_f$ ist $Z$ zusammen mit $\mathcal A_f$, die Schichten sind die Symbole der Spalte von $P_f$.

Nach Satz L trägt jeder Dreierschnitt eines Codes eine Lokalform. Der Code liefert sie gleichzeitig auf allen $q^3\binom{q+2}3$ Dreierschnitten.

> **(D3)** Für ungerades $q\ge5$ trägt keine Lage einer projektiven Ebene der Ordnung $q$ eine Lokalform L3.

(D3) impliziert, dass es keinen $(q+2,q^5,q-2)_q$-Code gibt. Die Umkehrung ist nicht behauptet.

### 3. Die Stufenleiter

**Folgerung S.** Trägt die Lage $(\Pi,V,\{a,b\})$ eine Lokalform, so gilt:

- **(S0)** $N_{\mathrm{Form}}\ge3q^2(q-1)$. Das Mittel der Bogenzahl je $\tau$ ist $N_{\mathrm{Form}}/(q^2(q-1))\ge3$.
- **(S1)** Durch je zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden gehen mindestens $3(q-1)$ Bögen der Form. Je Familie sind es $q-1$, die sich paarweise genau in dem Paar treffen und alle sichtbaren Punkte der übrigen $q-3$ sichtbaren Geraden außerhalb der Verbindungsgeraden überdecken (ein **Büschel**).
- **(S2)** Jedes $\tau$ liegt in drei Bögen der Form, die sich paarweise genau in $\{V\}\cup\tau$ schneiden.

Für **eine** Familie allein, also für die Ableitung einer einzelnen Fastebene, gilt entsprechend: durch jedes Paar ein Büschel aus $q-1$ Bögen, durch jedes $\tau$ ein Bogen, und es gibt eine Schicht.

*Beweis.* (S0): Die drei Familien sind disjunkt und haben je $q^2(q-1)$ Bögen. (S2): Jede Familie überdeckt $\tau$ genau einmal, und nach (L-ii) teilen die drei Bögen keinen vierten sichtbaren Punkt. (S1): Je Schicht geht genau ein Bogen durch das Paar $u,u'$. Die $q-1$ Bögen einer Familie durch das Paar teilen nach (L-i) keinen weiteren Punkt. Ein Punkt $p$ einer dritten sichtbaren Geraden außerhalb der Geraden $uu'$ bildet mit $u,u'$ ein Tripel und liegt in genau einem Bogen der Familie. $\square$

Die Leiter gibt Aussagen, die nur von projektiven Ebenen handeln und (D3) implizieren. Drei davon bilden eine Kette, von stark nach schwach:

- **(BZ)** In jeder Lage einer projektiven Ebene ungerader Ordnung $q$ ist $N_{\mathrm{Form}}\le2q^2(q-1)$.
- **(BZ3)** In jeder solchen Lage ist $N_{\mathrm{Form}}<3q^2(q-1)$.
- **(PU3)** In jeder solchen Lage gibt es zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden mit weniger als $3(q-1)$ Bögen der Form durch beide.

Daneben steht, von anderer Art:

- **(PU)** In jeder Lage einer **nicht desarguesschen** Ebene ungerader Ordnung gibt es zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden mit weniger als $q-1$ Bögen der Form durch beide.

(BZ) $\Rightarrow$ (BZ3) $\Rightarrow$ (PU3) $\Rightarrow$ (D3): Die ersten beiden Schritte sind Abzählung ($N_{\mathrm{Form}}\binom{q-1}2$ ist die Summe der Bogenzahlen über die $q^2\binom{q-1}2$ Paare), der dritte ist (S1). (PU) impliziert mit Satz A′ ebenfalls (D3), denn in $PG(2,q)$ gibt es je Paar nur $2(q-1)$ Bögen. (PU) ist viel stärker als nötig: Sie besagt, dass keine nicht desarguessche Ebene Ableitung einer Fastebene ist, also (M′), und damit (E). (PU) ist mindestens so schwer wie die Vermutung, dass alle Laguerre-Ebenen ungerader Ordnung miquelsch sind. (BZ3) und (PU3) handeln dagegen nur vom Faktor 3 gegenüber dem Wert 2 von $PG(2,q)$; eine Beziehung zu (E) ist mir in keiner Richtung bekannt. Ich kenne für keine der vier Aussagen einen Beweisansatz in unbekannten Ebenen.

**Heuristik (Einschätzung, kein Beleg).** Für eine „zufällige“ Wahl je eines Punkts auf $q-1$ Geraden ist die erwartete Zahl kollinearer Tripel etwa $q^2/6$. Ohne algebraischen Grund sind Bögen der Form für große $q$ deshalb selten. Ein Gegenbeispiel zu (BZ3) müsste eine stark strukturierte Ebene sein.

**Was in bekannten Ebenen gilt.** In Ordnung $\le9$ gelten alle vier Aussagen: (BZ) nach der Zählung in Befund 9a (höchstens 1080 gegen 1296), (PU) nach den Paaren ohne Bogen; die Ordnungen 5 und 7 haben nur $PG$. In Hall(25) und der dualen Ebene gibt es je Lage höchstens 600 Bögen der Form ([Opus](STAERKE5_HALL25_OPUS.md), vollständig), also weniger als $q^2(q-1)=15\,000$, und damit zwei Punkte mit weniger als $q-1$. Für die Ebenen aus §6 ist das Mittel geschätzt, nicht gezählt.

### 4. Satz T: der Typensatz ist lokal

Sei $q\ge15$ ungerade und $\mathcal A_1,\mathcal A_2,\mathcal A_3$ eine Lokalform auf $(\Pi,V,\{a,b\})$ mit den Fastebenen $N_1,N_2,N_3$.

**Satz T.**

- (a) Ist $N_1$ ergänzbar, mit Ergänzung $\omega$, so bilden die Fasern von $\omega$ auf $Z$ eine der beiden Zusatzklassen, etwa die zu $a$. Jeder Bogen aus $\mathcal A_1$ ist $a$-ergänzbar. **Kein Bogen aus $\mathcal A_2\cup\mathcal A_3$ ist $a$-ergänzbar.**
- (b) Höchstens zwei der drei Fastebenen sind ergänzbar. Sind $N_1$ und $N_2$ ergänzbar, so gehören zu ihnen verschiedene Zusatzgeraden, und $\mathcal A_3$ besteht aus $q^2(q-1)$ vollständigen $q$-Bögen.
- (c) Ist genau $N_1$ ergänzbar, mit Gerade $a$, so ist jeder Bogen aus $\mathcal A_2\cup\mathcal A_3$ $b$-ergänzbar oder vollständig, und der Stern von $P_2$ in $N_2$ und der von $P_3$ in $N_3$ enthalten je eine leere Paartabelle. Ein Zeuge der Leere ist ein vollständiger Bogen oder ein Paar von Bögen durch einen sichtbaren Punkt $U$, beide $b$-ergänzbar, mit verschiedener Klasse an $U$.

*Beweis.* (a) Die Fasern von $\omega$ auf den Kreisen durch $P_1$ sind nach Lemma Z2 (a) (Nr. 358) eine Zerlegung von $Z$ in $q$ Mengen paarweise unverbundener Kreise, nach Z2 (c) also eine der beiden Zusatzklassen der Bruck-Ergänzung. Der projektive Abschluss der Ableitung von $\mathfrak L=N_1+\omega$ in $P_1$ ist deshalb $\Pi$: Der neue Erzeuger ist $a\setminus\{V\}$, die Ferngerade ist $b$, und der Punkt $\omega(z)$ eines Kreises $z\in Z$ ist der Schnitt der Geraden $z$ mit $a$. Ein Kreis $d$ außerhalb von $P_1$ ist in der Ableitung mit dem Fernpunkt $V$ der Erzeuger ein Oval. In $\Pi$ heißt das: Der Punkt $\omega(d)$ von $a$ ergänzt den Bogen $d$.

Sei nun $F\in\mathcal A_2$ und $A\in a$ ein Punkt, der $F$ ergänzt. Setze $K=F\cup\{P_1\}\cup\{A\}$. Das ist eine Transversale der $q+1$ Erzeuger von $\mathfrak L$ (die $q-1$ gemeinsamen Spalten, die Spalte von $P_1$, die Spalte $\omega$). Es gilt:

- $K\setminus\{A\}$ ist ein $q$-Bogen der Fastebene $N_1$. Ein Kreis durch $P_1$ ist ein Wort $z\in Z$; er trifft $F$ höchstens zweimal, weil $F$ ein Bogen ist. Ein Kreis außerhalb von $P_1$ ist ein Bogen aus $\mathcal A_1$ und trifft $F$ nach (L-ii) höchstens dreimal.
- Bedingung (i) von Satz K′ in $P_1$: Ein Kreis von $\mathfrak L$ durch $P_1$ ist ein $z\in Z$ mit dem Punkt $\omega(z)$, das ist der Schnitt der Geraden $z$ mit $a$. Er trifft $K\setminus\{P_1\}$ in den Punkten der Geraden $z$ auf $F\cup\{A\}$. Weil $F\cup\{V,A\}$ ein Oval ist, sind das höchstens zwei.

Folgerung K″ (Nr. 358), angewandt auf $\mathfrak L$, den Erzeuger $\omega$ und den Punkt $P_1$, gibt $q\le13$. Widerspruch. Für $\mathcal A_3$ genauso.

(b) Sind $N_1,N_2$ ergänzbar mit den Geraden $a_1,a_2$, so ist jeder Bogen aus $\mathcal A_2$ $a_2$-ergänzbar und nach (a) nicht $a_1$-ergänzbar, also $a_1\ne a_2$. Ein Bogen aus $\mathcal A_3$ ist nach (a), angewandt auf $N_1$ und auf $N_2$, auf keiner der beiden Geraden ergänzbar. Wäre auch $N_3$ ergänzbar, wären seine Bögen ergänzbar. (Das ist Satz S5 mit Folgerung 4 aus [Stärke 5](STAERKE5_FABLE.md) §5.)

(c) Der erste Teil ist (a). $N_2$ ist nicht ergänzbar, nach dem Sternkriterium (Nr. 360) hat dann der Stern jedes Punkts eine leere Tabelle, insbesondere der von $P_2$. Nach Nr. 360 §2 ist der Zeuge ein vollständiger Bogen oder ein Paar von Bögen mit verschiedenem Klassenpaar. Ein Ergänzungspunkt auf $a$ kommt nicht vor, es bleibt die Klasse an $U$. $\square$

Die Aussagen stehen als Skizze in der [Gegenlese Opus](STAERKE5_2SAT_GEGENLESE_OPUS.md), Teil 2, Punkt 1, dort für einen Dreierschnitt im Code. Neu ist nur die Beobachtung, dass der Beweis außer (L-i), (L-ii) nichts vom Code benutzt.

**Folgerung R.**

1. **(E) $\Rightarrow$ (D3) für $q\ge15$.** Unter (E) wären in einer Lokalform alle drei Fastebenen ergänzbar, gegen (b). Für $q\ge15$ ist (D3) also höchstens so stark wie (E), und Nr. 358 gilt mit (D3) an Stelle von (E). Ob (D3) echt schwächer ist, ist offen; für $q=11,13$ ist keine Beziehung gezeigt.
2. **(M′) $\Rightarrow$ (D3) für $q\ge7$.** Unter (M′) ist die Ebene jeder Lokalform desarguessch (jede Ableitung einer miquelschen Fastebene liegt in $AG(2,q)$), und dort gibt es je $\tau$ nur zwei Bögen.
3. **In einer Lokalform ist $\Pi$ nicht desarguessch** ($q\ge5$; Satz A′ in der punktweisen Form von Nr. 360 §4). Jede der drei Fastebenen $N_f$ hat also eine nicht desarguessche Ableitung. Eine solche Fastebene ungerader Ordnung ist nach meiner Kenntnis nicht bekannt (alle bekannten sind miquelsch; nicht nachgeschlagen).
4. **Klassenmuster je $\tau$.** In einem Code mit $q\ge15$ sei $(k_W,k_X,k_Y)\in\{a,b,v\}^3$ das Muster der Klassen der drei Bögen durch $\tau$. Ist $N(X,Y)$ ergänzbar mit Gerade $a$, so ist $k_W=a$ und $k_X,k_Y\in\{b,v\}$. Ist zusätzlich $N(Y,W)$ ergänzbar, so ist das Muster $(a,b,v)$ für jedes $\tau$. Ein klassenreiner Dreier $(a,a,a)$, $(b,b,b)$ oder $(v,v,v)$ kommt nur vor, wenn keine der drei Fastebenen ergänzbar ist.

| $q$ | (D3) | Grund |
|---|---|---|
| 5, 7 | gilt | nur $PG(2,q)$, je $\tau$ zwei Bögen |
| 9 | gilt | Befund 9a mit Lam–Kolesova–Thiel |
| 11, 13 | offen | gilt genau dann nicht, wenn es eine nicht desarguessche Ebene dieser Ordnung mit Lokalform gibt; keine nicht desarguessche Ebene bekannt |
| $\ge15$ | offen; unter (E) ja | Satz T |

### 5. Ordnung 9, vollständig

Es gibt genau vier projektive Ebenen der Ordnung 9: $PG(2,9)$, die Hall-Ebene, ihre duale Ebene und die Hughes-Ebene (Lam–Kolesova–Thiel 1991, rechnergestützt; im Repo schon für [MDS q = 9](MDS_4_11_9_OPUS.md) benutzt). Gebaut sind sie hier neu ([`ebenen.py`](../../scripts/fernziel/staerke5_ohne_e/ebenen.py)): Hall(9) als Translationsebene des regulären Fastkörpers der Ordnung 9, Hughes(9) über Fastkörper-Koordinaten und einen Singer-Zyklus. Alle Axiome sind vollständig geprüft. Die drei nicht desarguesschen Ebenen verletzen Desargues, und ihre Kennzeilen unten sind paarweise verschieden, sie sind also paarweise nicht isomorph.

Für jede der $91\cdot45=4095$ Lagen jeder Ebene zählt [`boegen.c`](../../scripts/fernziel/staerke5_ohne_e/boegen.c) alle Bögen der Form auf, bestimmt die Klasse jedes Bogens und für jedes der $36\,288$ Tripel $\tau$ die Zahl der Bögen und die größte Menge paarweise genau in $\tau$ schneidender Bögen („genau“).

| Ebene | Lagen | Bögen (verlangt 1944) | Klassen: eine / andere Zusatzgerade / vollständig | $\tau$ ohne Bogen | $\tau$ mit ≥ 3 Bögen | $\tau$ mit „genau“ = 3 |
|---|---|---|---|---|---|---|
| $PG(2,9)$ | 4095 | 1296 | 648 / 648 / 0 | 0 | 0 | 0 |
| Hall(9) | 90 | 1080 | 216 / 0 / 864 | 4 608 | 5 760 | 2 304 |
| | 360 | 432 | 216 / 216 / 0 | 23 688 | 2 232 | 432 |
| | 3240 | 384 | 96 / 96 / 192 | 20 208 | 960 | 144 |
| | 405 | 192 | 96 / 96 / 0 | 28 032 | 576 | 0 |
| Hall(9) dual | 810 | 408 | 216 / 96 / 96 | 18 816 | 960 | 192 |
| | 3240 | 384 | 96 / 96 / 192 | 19 776 | 720 | 192 |
| | 45 | 0 | — | 36 288 | 0 | 0 |
| Hughes(9) | 78 | 324 | 54 / 54 / 216 | 24 084 | 648 | 0 |
| | 312 | 270 | 54 / 0 / 216 | 24 012 | 126 | 18 |
| | 2808 | 192 | 36 / 36 / 120 | 27 135 | 150 | 18 |
| | 702 | 84 | 36 / 0 / 48 | 32 688 | 288 | 0 |
| | 195 | 0 | — | 36 288 | 0 | 0 |

„Genau“ = 4 kommt nirgends vor. Bögen mit zwei Ergänzungspunkten gibt es nicht (Qvist).

**Befund 9a (Leiter).** In keiner Lage einer nicht desarguesschen Ebene der Ordnung 9 gilt eine der Stufen, auch nicht die Fassung für eine einzelne Familie:

- (S0): höchstens 1080 Bögen, Mittel je $\tau$ höchstens $1{,}67$ (Hall), $0{,}63$ (dual), $0{,}50$ (Hughes). $PG(2,9)$ hat mit 1296 mehr Bögen der Form als jede Lage der drei anderen Ebenen. (BZ) gilt in Ordnung 9, mit Gleichheit nur in $PG(2,9)$.
- (S1): In jeder Lage gibt es Paare sichtbarer Punkte ohne Bogen, mindestens 25 (Hall), 24 (dual), 108 (Hughes) der 2268 Paare. Büschel gibt es in Hall(9) und der dualen Ebene an einzelnen Paaren (höchstens 216 von 2268), in Hughes(9) an keinem. Eine Schicht gibt es in keiner Lage. In $PG(2,9)$ hat jedes Paar ein Büschel, und eine Schicht wird gefunden (Positivkontrolle).
- (S2): In jeder Lage liegen mindestens 4608 Tripel in keinem Bogen.

**Befund 9b (keine punktweise Starrheit).**

- In 3690 der 4095 Lagen von Hall(9), in 4050 Lagen der dualen Ebene und in 3120 Lagen von Hughes(9) gibt es ein $\tau$ mit drei Bögen der Form, die sich paarweise genau in $\{V\}\cup\tau$ schneiden. In den 90 bogenreichsten Lagen von Hall(9) gilt das für $2304$ der $36\,288$ Tripel. Die Schranke „höchstens zwei je $\tau$“ aus $PG(2,q)$ und aus Hall(25) (Nr. 362) ist also kein Satz über projektive Ebenen ungerader Ordnung.
- Alle diese Dreier sind **klassenrein**: drei $a$-ergänzbare, drei $b$-ergänzbare oder drei vollständige Bögen (Ausgabe, Teil B). Bei drei ergänzbaren ist der Ergänzungspunkt entweder für alle drei derselbe oder für alle drei verschieden (Ausgabe, `dreier9.py`). Drei Ovale können also $V$, die Tangente in $V$ und vier weitere Punkte teilen. In $PG(2,q)$ legen schon $V$, die Tangente und drei weitere Punkte den Kegelschnitt fest. Paare von Bögen mit Schnitt genau $\{V\}\cup\tau$ gibt es dagegen in allen Klassenmustern, auch mit Ergänzungspunkten auf verschiedenen Zusatzgeraden.
- Vollständige 9-Bögen gibt es in allen drei Ebenen, in 3330, 4050 und 3900 der 4095 Lagen. Das bestätigt die Angabe der Literaturwache (Nachtrag 208) durch Rechnung.
- Paare von Bögen durch dasselbe $\tau$ mit mehr als drei gemeinsamen Punkten und Paare mit Ergänzungspunkt auf derselben Zusatzgeraden kommen in jeder Lage mit Bögen vor.

Ein Zeuge aus Hall(9) (Punktnummern wie in `ebenen.py`; $V=0$, Zusatzgeraden 0 und 2, $\tau=(9,88,86)$), alle drei $a$-ergänzbar, mit demselben Ergänzungspunkt (Gegenlese):

```text
9 52 53 38 88 43 86 17
9 11 55 26 88 21 86 37
9 68 12 59 88 56 86 66
```

**Folgerung 9.** Sei $N$ eine Laguerre-Fastebene der Ordnung 9 und $P$ ein Punkt. Die Ableitung in $P$ liegt nach Bruck in einer Ebene der Ordnung 9, und die $q-1=8$ Kreise durch zwei weitere Punkte außerhalb von $P$ sind acht Bögen der Form durch dieses Paar. In jeder Lage einer nicht desarguesschen Ebene der Ordnung 9 gibt es ein Paar ohne Bogen. Also ist jede Ableitung desarguessch, und nach Steinke 2000 ist $N$ miquelsch. Das ist die Aussage von Nr. 324 ($(9,9^3,7)_9$ eindeutig), auf einem zweiten Weg: dort über die Klassifikation der Codes, hier über die vier Ebenen und Steinke. Ebenso folgt aus (S2) oder (S1) mit Satz A′, dass es kein $OA(9^5;5,11,9)$ gibt. Beides ist bekannt; neu ist nur der Weg und dass er in Ordnung 9 schon an den Paaren einer einzelnen Familie endet.

### 6. Ordnung 25 und 27, Stichproben

Gebaut und vollständig auf die Axiome geprüft sind:

- `hughes25`: die Hughes-Ebene der Ordnung 25 (selbstdual);
- `nf25`, `nf25d`: die Translationsebene des regulären Fastkörpers der Ordnung 25 und ihre duale Ebene;
- `tw27`, `tw27d`: die Halbkörper-Ebene zum verallgemeinerten getwisteten Körper $x\circ m=xm+x^3m^9$ über $\mathbb F_{27}$ und ihre duale Ebene. 27 ist kein Quadrat, die Ebene entsteht nicht durch Ableitung aus $PG(2,27)$.

Alle fünf verletzen Desargues. Die Lagenbahnen werden unter einer Gruppe geprüfter Kollineationen gebildet ([`bahnen.py`](../../scripts/fernziel/staerke5_ohne_e/bahnen.py)); die Bahnlängen summieren sich zur Zahl aller Lagen. Je Bahn werden für den Vertreter $M$ zufällige $\tau$ gezogen (fester Startwert), und `boegen` zählt alle Bögen der Form durch $\{V\}\cup\tau$ vollständig auf. Die volle Aufzählung einer Lage wie in Ordnung 9 oder bei Hall(25) ist hier nicht gerechnet.

| Ebene | Lagenbahnen | $M$ je Bahn | Bahnen mit einem Bogen in der Stichprobe | größtes Mittel je $\tau$ in einer Bahn (Schätzung) | entspricht Bögen je Lage (verlangt / $PG$) | gefundene Bögen: ergänzbar / vollständig | $\tau$ mit 2 / mit ≥ 3 Bögen |
|---|---|---|---|---|---|---|---|
| `hughes25` | 8 | 600 | 2 | 0,015 | 225 (45 000 / 30 000) | 11 / 0 | 0 / 0 |
| `nf25` | 12 | 300 | 7 | 0,087 | 1300 (45 000 / 30 000) | 51 / 0 | 2 / 0 |
| `nf25d` | 12 | 300 | 1 | 0,030 | 450 (45 000 / 30 000) | 9 / 0 | 0 / 0 |
| `tw27` | 6 | 150 | 1 | 0,073 | 1390 (56 862 / 37 908) | 11 / 0 | 0 / 0 |
| `tw27d` | 6 | 150 | 1 | 0,080 | 1516 (56 862 / 37 908) | 12 / 0 | 0 / 0 |
| $PG(2,25)$, $PG(2,27)$ (Kontrolle) | 4 zufällige Lagen | 5 bzw. 2 | alle | 2 | 30 000 bzw. 37 908 | je $\tau$ einer je Zusatzgerade | alle / 0 |

Die Zeilen je Bahn stehen in der [Ausgabe](../../scripts/fernziel/staerke5_ohne_e/output.txt). Zusammen sind das $12\,000$ Tripel in Ordnung 25 und $1800$ in Ordnung 27.

**Befund 25/27.**

- In jeder der 44 Lagenbahnen liegen mindestens 92 % der gezogenen $\tau$ in keinem Bogen der Form; in 32 Bahnen alle. Damit ist jede der fünf Ebenen in jeder Lage als Ebene über einem Dreierschnitt eines $OA(q^5;5,q+2,q)$ ausgeschlossen (Satz L (c)), und als Ableitung einer Laguerre-Fastebene (dort müsste jedes $\tau$ in einem Bogen liegen).
- Das geschätzte Mittel je $\tau$ liegt in jeder Bahn unter $0{,}09$, gewichtet über alle Lagen unter $0{,}005$. Verlangt sind 3, $PG(2,q)$ hat 2. Am dichtesten sind kurze Bahnen: bei Hughes(25) die Lagen mit $V$ in der Baer-Unterebene und einer Geraden der Unterebene als Zusatzgerade (nur dort wurden Bögen gefunden), bei `nf25` die Lagen an einem Fernpunkt. In `nf25` kommen einzelne Bögen auch in langen Bahnen vor.
- Kein $\tau$ mit drei Bögen, zwei $\tau$ mit zwei Bögen (beide in `nf25`, mindestens eines mit Schnitt genau $\{V\}\cup\tau$). Alle 94 gefundenen Bögen sind zu einem Oval ergänzbar; ein vollständiger $q$-Bogen kam in der Stichprobe nicht vor.

**Was die Stichprobe trägt und was nicht.** Der Ausschluss als Ebene über einem Dreierschnitt ist exakt: Die Bahnen überdecken alle Lagen, und für jede Bahn ist ein $\tau$ mit weniger als drei Bögen ausgewiesen, die Aufzählung durch ein festes $\tau$ ist vollständig. Die Mittelwerte und Bogenzahlen je Lage sind Schätzungen. „Kein $\tau$ mit drei Bögen“ heißt nur: nicht gefunden. Ob es in diesen Ebenen vollständige $q$-Bögen oder klassenreine Dreier wie in Ordnung 9 gibt, entscheidet die Stichprobe nicht.

### 7. Negativbefund: wo ein Weg über die Lokalform hängt

Die Frage des Auftrags war, ob die Drei-Bögen-Bedingung über alle Tripel und Sterne mit der Kopplung im Viererschnitt zum Widerspruch führt, oder ob eine lokale Ebene mit drei Bögen je Tripel kombinatorisch unmöglich ist. Ich habe beides versucht und keinen Widerspruch gefunden. Die Gründe sind benennbar. Sie betreffen Wege, die nur die Lokalform eines Dreierschnitts oder Zählungen im Code benutzen; dass es keinen anderen Weg gibt, ist nicht gezeigt.

1. **Zwei Familien geben nie einen Widerspruch.** Je zwei der drei Familien liegen in einem $D=OA(q^4;4,q+1,q)$ und sind im Reed–Solomon-Modell in $PG(2,q)$ verwirklicht: $y=a+bx+cx^2$ und $y=a+bx+c/x$ (Nr. 360 §5, N5). Jede Aussage über zwei Familien, auch jede Zählung nach Satz L (d), gilt dort. Ein Argument muss alle drei Familien zugleich benutzen. In $PG(2,q)$ tut das Segre: Die dritte Familie hätte keine dritte Tangente in $V$.
2. **Ein Tripel gibt keinen Widerspruch.** Nach Befund 9b gibt es in nicht desarguesschen Ebenen Tripel mit drei Bögen, paarweiser Schnitt genau $\{V\}\cup\tau$, auch mit drei Ovalen auf derselben Zusatzgeraden und mit drei vollständigen Bögen. (S2) ist an einem einzelnen $\tau$ erfüllbar. Opus’ Vermutung (Teil 2, Punkt 2), das Hindernis sei die fehlende Starrheit von Ovalen außerhalb von $PG(2,q)$, ist damit in Ordnung 9 an Objekten belegt. In Hall(25) gilt die Schranke 2 (Nr. 362, dort durch geerbte Kegelschnitte erklärt), und die Stichproben aus §6 finden kein $\tau$ mit drei Bögen. Für $q\ge25$ ist also kein Zeuge bekannt.
3. **Was in den Beispielen scheitert, ist die Menge.** In jeder gerechneten nicht desarguesschen Lage fehlen Bögen in großer Zahl: Paare und Tripel ohne jeden Bogen, Mittel je $\tau$ höchstens $1{,}67$ in Ordnung 9 und unter $0{,}1$ in den Stichproben. Ein Beweis über die Lokalform müsste also eine **Anzahl**aussage über Bögen in beliebigen projektiven Ebenen sein, etwa (BZ3) oder (PU3). Dafür gibt es kein Werkzeug: Für $q$-Bögen in unbekannten Ebenen kenne ich nur Qvist und die Tangentenzählung von Lemma Λ (Nr. 358), beide lassen die Zahl der Bögen frei. Segres Tangentenlemma ist algebraisch.
4. **Die Zählgleichungen des Codes bestimmen die zweiten Momente nicht.** Für ein unverbundenes Paar $c,c'\in Z$ und jede der drei Fastebenen ist die Zahl $N_4$ der Kreise, die $c$ und $c'$ je zweimal treffen, die einzige freie Größe (Nr. 358 §6.3). In einer ergänzten Fastebene nimmt sie die beiden Werte $(q-1)(q-3)^2/4$ (ω-Klasse) und $(q-1)(q-3)(q-4)/4$ (Büschelklasse) an. Für zwei Fastebenen in einem $D_X$ gilt exakt

   $$N_4^{XY}(c,c')+N_4^{XW}(c,c')=\binom{q-1}2\binom{q-3}2-\nu_X(c,c'),$$

   wobei $\nu_X$ die mit $\binom i2\binom j2$ gewichtete Zahl der Wörter durch $X$, nicht durch $Y$ oder $W$, mit $i$ Übereinstimmungen mit $c$ und $j$ mit $c'$ auf $J$ ist (Stärke 4 von $D_X$: fünf vorgegebene Stellen, davon $X$; Abzug der beiden Fastebenen). Lemma NC ist im ergänzten Fall die Aussage, dass die linke Seite für jedes Paar gleich der Summe der beiden Werte ist. Im Reed–Solomon-Modell ist die Identität mit beiden Werten für $q=5,7,9,11$ nachgerechnet (`n4_rs.py`). Ohne Ergänzung müsste man $\nu_X$ auf $O(q^2)$ genau kennen, bei einer Größe der Ordnung $q^4/4$. Nach Abzählen der Freiheitsgrade legen die Momentgleichungen $\nu_X$ nicht fest: Bestimmt sind nur die Summen $\sum\binom i{\alpha}\binom j{\beta}$ mit $\alpha+\beta\le4$, und die mit $(\alpha,\beta)=(2,2)$ ist gerade die Identität (kein Beweis der Unbestimmtheit). Lemma Λ gibt nur eine obere Schranke für den Mittelwert von $N_4$. Das ist derselbe Befund wie N1, N2 im [Dreieck](STAERKE5_DREIECK_FABLE.md) §6, jetzt für drei Familien: Die Technik kann Konzentration ausschließen, nicht herstellen.
5. **Die Kopplung im Viererschnitt ist eine Identifikation von Zusatzklassen, kein Zwang.** Eine nicht leere Tabelle $F_{XY}(W,U)=\{(\kappa,\kappa')\}$ identifiziert die Zusatzgerade $\kappa$ von $\Pi(X,Y,W)$ mit der Zusatzklasse $\kappa'$ von $\Pi(X,Y,U)$: Die Bögen durch $U$ mit Ergänzungspunkt $R\in\kappa$ sind genau die $\kappa'$-Linie der Geraden $RU$. Opus’ lokale Fassung von NC (zwei nicht leere Tabellen an derselben Ecke nennen verschiedene Klassen) wäre ein Satz K′ für die $q(q-1)$ Bögen durch einen sichtbaren Punkt. Die Lemmata V (b), (c) aus Nr. 357, auf denen K′ steht, zählen Berührer von zwei und drei Kreisen und brauchen dafür die ganze Laguerre-Ebene. Für die Bögen durch einen Punkt gibt es keine entsprechende Struktur. Ich habe keinen Ersatz gefunden. Die Beobachtung aus Befund 9b, dass alle Dreier in Ordnung 9 klassenrein sind, spricht eher gegen eine rein lokale Fassung: Dort teilen sich gerade Bögen **gleicher** Zusatzgerade ein Tripel.

**Wo ein Gegenbeispiel sitzen müsste.** Ein Code mit $q\ge15$ verlangt eine Ebene $\Pi$ ungerader Ordnung mit: nicht desarguessch; mindestens $3q^2(q-1)$ Bögen der Form in einer Lage, anderthalbmal so viele wie in $PG(2,q)$; drei Fastebenen mit dieser Ableitung, von denen mindestens eine nicht ergänzbar ist; bei zwei ergänzbaren $q^2(q-1)$ vollständige $q$-Bögen, die mit $Z$ eine Fastebene bilden. In den gerechneten Ebenen kommt keine dieser Eigenschaften vor, außer „nicht desarguessch“ und, in Ordnung 9, „es gibt vollständige $q$-Bögen“. Ausschließen kann ich keine davon für unbekannte Ebenen.

### 8. Kandidaten zum Rechnen

Der Test einer gegebenen Ebene ist billig. Für den Ausschluss als Ebene über einem Dreierschnitt genügt je Lagenbahn ein $\tau$ mit weniger als drei Bögen. Eine Aufzählung durch ein festes $\tau$ kostet bei $q=25$ etwa 0,6 s, bei $q=27$ etwa 2,5 s (ein Kern). `boegen.c` ist ebenenunabhängig; nötig sind die Geradenliste und, für die Bahnen, einige Kollineationen.

- **Gerechnet:** alle Ebenen der Ordnung 9 (vollständig); Hall(25) und dual (Opus, vollständig); Hughes(25), `nf25`, `nf25d`, `tw27`, `tw27d` (Stichprobe, Ausschluss exakt).
- **Offen und machbar:** die übrigen bekannten Ebenen der Ordnungen 25 und 27 (Translationsebenen nach Czerwinski–Oakden und Dempwolff, Figueroa-Ebene der Ordnung 27, abgeleitete Hughes-Ebenen) und die Ordnung 49. Die Listen habe ich nicht abgerufen; Zahlen und Namen hier aus dem Gedächtnis, ungeprüft.
- **Kein Kandidat:** Ordnung 11 und 13. Dort ist keine nicht desarguessche Ebene bekannt. Die ersten offenen Fälle des Codes hängen an Ebenen, von denen man nicht weiß, ob es sie gibt.

Erwartung nach den bisherigen Rechnungen: Jede bekannte Ebene fällt schon an (S1). Ein Kandidat mit Mittel über 2 wäre eine Überraschung und selbst ein Ergebnis über Ovale.

### 9. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5_ohne_e
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -       # etwa 55 min mit 4 Prozessen
```

- [`ebenen.py`](../../scripts/fernziel/staerke5_ohne_e/ebenen.py): Körper $\mathbb F_9,\mathbb F_{25},\mathbb F_{27}$, regulärer Fastkörper, $PG(2,q)$, Translationsebenen, Hughes-Ebenen, duale Ebenen; vollständiger Axiomtest, Desargues-Test.
- [`bahnen.py`](../../scripts/fernziel/staerke5_ohne_e/bahnen.py): Kollineationen (jede als solche geprüft) und Lagenbahnen durch Vereinigungssuche über alle Lagen. Die Gruppe ist eine Untergruppe der vollen Kollineationsgruppe; die Bahnen sind höchstens feiner, die Abdeckung bleibt vollständig.
- [`boegen.c`](../../scripts/fernziel/staerke5_ohne_e/boegen.c): eigene Aufzählung (Bitmasken je sichtbarer Geraden, kleinster Bereich zuerst), Klassen, Statistik je $\tau$. Liest die Ebene als Geradenliste und prüft sie beim Einlesen.
- [`ordnung9.py`](../../scripts/fernziel/staerke5_ohne_e/ordnung9.py): §5. Teil A alle Lagen einzeln, Teil B je Lagenbahn Punktpaare, Büschel und Schicht (exakte Überdeckung), Klassenmuster, Zeugen.
- [`stichprobe.py`](../../scripts/fernziel/staerke5_ohne_e/stichprobe.py): §6.
- [`dreier9.py`](../../scripts/fernziel/staerke5_ohne_e/dreier9.py): Ergänzungspunkte in Paaren und Dreiern (§5), [`n4_rs.py`](../../scripts/fernziel/staerke5_ohne_e/n4_rs.py): die Identität aus §7, Punkt 4, im Reed–Solomon-Modell.
- [`gegenprobe.py`](../../scripts/fernziel/staerke5_ohne_e/gegenprobe.py): zweites Verfahren in Python für alle 25 Lagenbahnen der Ordnung 9 und eine Lage von $PG(2,9)$ (eigene Aufzählung, jeder Punkt der Ebene als Ergänzungspunkt getestet, Statistik über Wörterbuch): alle Kennzeilen gleich. Für Ordnung 25 und 27 Vergleich der Bogenmengen durch einzelne $\tau$ mit `arcs.c` aus [`staerke5_hall25`](../../scripts/fernziel/staerke5_hall25/) (Opus, unverändert).

**Kontrollen.** $PG(2,9)$: alle 4095 Lagen, je 1296 Bögen, jedes $\tau$ in genau zwei, einer je Zusatzgerade. $PG(2,25)$, $PG(2,27)$: zufällige Lagen und Tripel, je genau zwei. Schicht und Büschel in $PG(2,9)$ gefunden. Die Zeugen aus Befund 9b sind direkt an der Geradenliste geprüft (Bogen, Form, Schnitt).

**Was die Rechnung nicht prüft.** Die Zuordnung „Code → Lokalform“ steht auf Satz L (C) und Nr. 360 §4 (B). Dass `hall9` die Hall-Ebene und `hughes9` die Hughes-Ebene ist, steht auf der Bauart und darauf, dass es nur drei nicht desarguessche Ebenen der Ordnung 9 gibt; geprüft ist: Axiome, Desargues verletzt, paarweise verschiedene Kennzeilen. Die Vollständigkeit der Liste der Ebenen der Ordnung 9 und Steinke 2000 sind Literatur. In Ordnung 25 und 27 ist die Abdeckung aller $\tau$ einer Lage nicht geprüft (Stichprobe).

Lauf `STAERKE5-OHNE-E`, 23.12.2026. Zielzelle $CA(q^5;5,q+2,q)$, hier Modellrechnung zu Nr. 360 §4 für $q=9,25,27$, kein Suchlauf. Vollständige Aufzählung (Ordnung 9) und Stichprobe mit festem Startwert `20261223` (Ordnung 25, 27; Gegenprobe `4711`), deterministisch. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,30 GHz, 4 Threads. Zeitlimit: keine Einzelrechnung über 1 h; der längste Aufruf (`hughes25`) lief 15 min. Erstlauf von `run_all.sh` 4768 s; währenddessen lief die Gegenlese auf denselben Kernen, ungestört sind etwa 60 min zu erwarten. Die beiden letzten Schritte (`dreier9.py`, `n4_rs.py`, zusammen unter 2 min) sind nach dem Lauf an `run_all.sh` angehängt und ihre Ausgabe an `output.txt`; ein vollständiger zweiter Lauf des Skripts in dieser Form steht aus. Reproduktion: Ordnung 9 dreimal zeilengleich (Vorlauf, Hauptlauf, nach der Verschärfung der Zeugenkontrolle), `hughes25` und `nf25` zeilengleich aus einem Vorlauf, `dreier9.py` zweimal; `nf25d`, `tw27`, `tw27d` und die Gegenprobe nur einmal gelaufen. Durchsatz etwa $4{,}3\cdot10^6$ Suchknoten/s je Kern; je $\tau$ rund $2{,}3\cdot10^6$ Knoten ($q=25$) und $1{,}05\cdot10^7$ ($q=27$), zusammen etwa $4{,}7\cdot10^{10}$. Kein Bestwert. Belegart: vollständige Aufzählung mit zweitem Verfahren und Positivkontrollen (Ordnung 9); Stichprobe mit exaktem Ausschluss je Bahn (Ordnung 25, 27); Handbeweise C. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat §1 bis §5 und §7 Schritt für Schritt gelesen und mit eigenen Programmen geprüft, ohne `boegen.c` und `gegenprobe.py` zu benutzen ([`gegenlese/`](../../scripts/fernziel/staerke5_ohne_e/gegenlese/), `gegenlese/run.sh`, etwa 1 min; mit `ALLE=1` etwa 30 min). Urteil: kein Fehler in Satz L, Folgerung S, Satz T, Folgerung R und der Identität für $N_4$; die Voraussetzungen von K″ sind einzeln geprüft. Sein Programm hat alle 4095 Lagen von Hall(9), der dualen Ebene und Hughes(9) in reinem Python neu aufgezählt ([Ausgabe](../../scripts/fernziel/staerke5_ohne_e/gegenlese/alle_lagen_output.txt)): Lagenzahlen, Bogenzahlen, Klassen, beide Histogramme über $\tau$ und die Klassenreinheit der Dreier stimmen mit §5 überein. Satz L (d) ist im Reed–Solomon-Modell für $q=5,7,11,13$ gezählt. Eingearbeitet sind seine Präzisierungen: (PU) steht nicht in der Kette „stark nach schwach“; (BZ) folgt in Ordnung 9 aus der Zählung, nicht aus (PU); Z2 (c) im Beweis von Satz T; die Zeugenkontrolle prüft jetzt die Form wirklich; mehrere Formulierungen in Teil 1 und §7 waren zu stark („jeder Weg ohne (E)“, „außerhalb von $PG(2,q)$“) und sind auf das Belegte zurückgenommen. Sein Nebenbefund, dass die drei Zeugen aus Hall(9) denselben Ergänzungspunkt haben, steht in §5. Nicht geprüft hat er die Schichtsuche, `bahnen.py`, `gegenprobe.py` und alles zu Ordnung 25 und 27. Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Sol oder Gemini.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Gegenlese.** Satz L, Folgerung S und Satz T sind kurz und hängen an Nr. 358 und Nr. 360. Eine Fremdgegenlese kann sich auf den Schritt „K″ braucht nur (L-ii)“ in Satz T (a) und auf die Abzählung in (S1) beschränken. Die Rechnung in Ordnung 9 lässt sich mit einem dritten Programm in Minuten wiederholen.
2. **Screening der bekannten Ebenen.** Die übrigen bekannten Ebenen der Ordnungen 25 und 27 mit `boegen` durchgehen (§8). Das schließt jede einzeln als Ableitung einer Fastebene und als Ebene über einem Dreierschnitt aus. Für (E) heißt das: Ein nicht ergänzbares Testobjekt (Dots Vorschlag, Nachtrag 213) kann keine dieser Ebenen als Ableitung haben, sobald dort ein Paar mit weniger als $q-1$ Bögen gefunden ist.
3. **Die eigentliche Frage ist jetzt eine über Ovale.** (BZ3) und (PU3) sind Aussagen über die Zahl der $q$-Bögen mit vorgegebenem Tangentenpaar in beliebigen Ebenen ungerader Ordnung. Eine Literaturwache dazu (obere Schranken für die Zahl der Ovale oder $q$-Bögen in nicht desarguesschen Ebenen; Charakterisierungen von $PG(2,q)$ durch viele Ovale) wäre der nächste billige Schritt. Ich habe dazu nichts nachgeschlagen.
4. **Klassenreine Dreier.** In Ordnung 9 sind alle Dreier klassenrein. Ob das ein Satz ist (zwei Bögen der Form durch $\tau$ mit paarweisem Schnitt genau $\tau$, einer $a$- und einer $b$-ergänzbar, schließen einen dritten aus), ist offen. Wäre es so, hätte nach Folgerung R.4 in einem Code keine Lokalform eine ergänzbare Fastebene mit einem ergänzbaren Bogen der anderen Zusatzgerade in einer zweiten Familie. Das ist eine Vermutung aus drei Ebenen einer Ordnung, mehr nicht.

## Credit

Paartabellen, Sternkriterium und die Drei-Bögen-Bedingung: Sol (Nr. 360). Typenbild eines Dreierschnitts, die Hindernisse ⊥ und $\kappa_U$ und der Vorschlag, Bögen in nicht desarguesschen Ebenen zu zählen: Opus (Gegenlese, Teil 2; Hall(25), Nr. 362). Satz K′, K″, Lemma NC, Satz S5, Satz A′: Fable (Nr. 358), gegengelesen von Dot. Hier neu (Fable): die Schichtung und die Lokalform, die Stufenleiter mit (D3), (BZ3), (PU3), (PU), die lokale Fassung des Typensatzes, die Rechnung in Ordnung 9 mit den Zeugen und die Stichproben in Ordnung 25 und 27.

## HANDOVER

```text
branch: claude/admiring-lovelace-pac0i4 (von main f4e4e54)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: Ausschluss ohne (E); Theorie und Modellrechnung q = 9, 25, 27, kein Suchlauf
ergebnis: nicht ausgeschlossen. Lokalform L3 (Satz L), Stufenleiter (S0)-(S2), Typensatz lokal (Satz T), (E) => (D3) fuer q >= 15.
  Ordnung 9 (alle 4 Ebenen, alle 4095 Lagen): nicht desarguessch <= 1080 Boegen (verlangt 1944, PG 1296), stets Paar ohne Bogen;
  tau mit drei Boegen, Schnitt genau {V}+tau, in Hall, dual, Hughes (klassenrein), vollstaendige 9-Boegen.
  Ordnung 25/27 (Hughes25, nf25, nf25d, tw27, tw27d): Stichprobe, Mittel je tau < 0,09 je Bahn, kein tau mit 3 Boegen.
live_record: keiner
run_log (letzte 3, unveraendert): GDR-METHODEN-A-B | ZT-KVL-MITTELUNG | STAERKE5-HALL25
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; gegenprobe Fehler 0;
  PG(2,9), PG(2,25), PG(2,27) je tau genau 2; eigenfamiliaere Gegenlese mit drittem Programm (alle Lagen Ordnung 9) gleich
files: 20 neu (1 Bericht, 11 unter scripts/fernziel/staerke5_ohne_e/, 8 unter gegenlese/) / 1 geaendert (docs/ANSAETZE.md,
  Zeile STAERKE5) / geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); kein Beweis und
  keine Reduktion auf eine beweisbare Aussage; Ordnung 25/27 nur Stichprobe (keine volle Aufzaehlung einer Lage);
  run_all.sh einmal gelaufen (4768 s, parallel zur Gegenlese), zwei Schlussschritte nachtraeglich angehaengt, kein zweiter
  Gesamtlauf; Teil-Repro: Ordnung 9, hughes25, nf25 zeilengleich; Budget Erstlauf 79 min, Vorlaeufe ca. 45 min
unverified: Satz L, Folgerung S, Satz T, Folgerung R (Handbeweis C, nur eigenfamiliaer gegengelesen); Negativbefund §7 (Einordnung);
  Schaetzungen Ordnung 25/27 (Stichprobe); Lam-Kolesova-Thiel, Steinke 2000, Bruck (Literatur); Namen der Ebenen (Bauart);
  Listen bekannter Ebenen der Ordnung 25, 27 (Gedaechtnis); Heuristik in §3
repro: cd scripts/fernziel/staerke5_ohne_e && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 8dcec24e68db17239d7ada8a9aa9f9fe8f333625dd15ec7f6b724e73166e59b8
decision_question: Was zuerst?
  A: Fremdgegenlese von Satz L, S, T und Wiederholung der Ordnung-9-Rechnung (Dot/Sol); keine Formel, kein Tabellenwert.
  B: uebrige bekannte Ebenen der Ordnung 25, 27 mit boegen durchgehen (je Lagenbahn ein tau); Vorhersage: alle fallen an (S1);
     kein Tabellenwert.
  C: Literaturwache zu (BZ3): Schranken fuer die Zahl der q-Boegen/Ovale in nicht desarguesschen Ebenen; kein Tabellenwert.
```
