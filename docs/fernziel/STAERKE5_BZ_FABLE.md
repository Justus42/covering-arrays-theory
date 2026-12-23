# Stärke 5: Zählschranke (BZ) für Bögen der Form — Negativbefund mit Paritätsschranke, fehlender Zählinformation und den Zusatzbedingungen der Lokalform

23.12.2026 · STAERKE5-BZ · Fable (Claude Code) · Basis `160a1ef` (main nach Merge #706) · Handbeweise **nicht von einer anderen Modellfamilie gegengelesen (C)**, eigenfamiliär gegengelesen (§9), Rechnungen mit Befehl in §9.

Grundlage: [Stärke 5 ohne (E)](STAERKE5_OHNE_E_FABLE.md) (Satz L, Stufenleiter, Nachtrag 224), [THEOREMS](../THEOREMS.md) Nr. 360, 362, 363, Nachtrag 208 in [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md).
Code: [`scripts/fernziel/staerke5_bz/`](../../scripts/fernziel/staerke5_bz/), [Ausgabe](../../scripts/fernziel/staerke5_bz/output.txt), [Prüfsummen](../../scripts/fernziel/staerke5_bz/SHA256SUMS).

## Teil 1 · Ergebnis und Urteil

**Urteil.** (BZ), (BZ3) und (PU3) sind **nicht bewiesen und nicht widerlegt**. Ich habe keinen Beweisansatz, der in unbekannten Ebenen trägt. Der Code-Ausschluss ohne (E) ist damit nicht erreicht. Geliefert ist ein begründeter Negativbefund in vier Teilen und ein exakter Befund in Ordnung 8.

1. **Paritätsschranke (§2).** Für gerades $q\ge8$ sind (BZ), (BZ3) und (PU3) in $PG(2,q)$ falsch: Jede Lage hat mindestens $(q+2)q^2(q-1)$ Bögen der Form, und durch jedes Punktpaar gehen mindestens $(q+2)(q-1)$. Jeder Beweis einer der drei Aussagen muss die Ungeradheit von $q$ wesentlich benutzen. Jedes Argument, das für gerades $q$ wörtlich gleich läuft, scheidet aus; dazu gehören Spektrum und Inzidenzschranken.
2. **Die Parität allein liefert keine Bedingung (§3).** Die Tangenten-Parität (Qvist) gilt für **jede** der $q^{q-1}$ Transversalen, nicht nur für Bögen; über $\mathbb F_2$ ist die Tangentenmenge eine lineare Funktion der Transversale. Bögen sind genau die Transversalen mit der kleinsten Zahl ungerader Geraden. Was daraus folgt, ist eine Abstandslücke und „höchstens zwei Fortsetzungen des letzten Punkts“, keine polynomiale Schranke.
3. **Welche Zählinformation fehlt (§4).** Die Zahl der Teilbögen der Form mit $m$ Punkten ist für $m\le5$ in jeder Lage jeder Ebene dieselbe. Bei $m=6$ hängt sie exakt von zwei Viereckszahlen der Lage ab (Diagonalpunkte auf den Zusatzgeraden, Diagonalpunkte auf gemeinsamen sichtbaren Geraden; darin stecken die Fano-Konfigurationen an $V$). Für $m=q-1$ bräuchte man nach Glynn die Zahlen aller Superfigurationen bis $q$ Punkte. In Ordnung 9 haben 12 190 der 12 285 nicht desarguesschen Lagen **mehr** Teilbögen mit 7 Punkten als $PG(2,9)$, aber jede hat weniger Bögen (8 Punkte). Die Schranke entsteht erst im letzten Schritt.
4. **Keine lokale Schranke (§5).** In Hall(9) gibt es Punktpaare mit 48 Bögen der Form (verlangt 24, $PG$: 16), Fahnen mit 96 berührenden Bögen (verlangt 48, $PG$: 32) und sichtbare Punkte, durch die alle 432 Bögen der Lage gehen (verlangt 216, $PG$: 144). Nach Nachtrag 224 scheitert eine Schranke je Tripel; hier scheitert sie auch je Paar, je Fahne und je Punkt. Ein Beweis von (PU3) kann in Ordnung 9 nicht über eine Schranke je Paar laufen; er muss über die Lage mitteln oder das leere Paar finden.
5. **Die Lokalform verlangt mehr als die Anzahl (§2, §6).** $PG(2,8)$ erfüllt alle Stufen der Leiter: 4480 Bögen (verlangt 1344), 70 je Paar (verlangt 21), je Tripel vier Bögen mit paarweisem Schnitt genau $\tau$. Trotzdem trägt $PG(2,8)$ keine Lokalform: Unter den 5950 Netzen von Bögen liegen nur 70 in einer Familie, es gibt genau 10 Familien und genau ein über Kreuz verträgliches Familienpaar. Die Schichtstruktur und die Kreuzbedingung entscheiden dort, nicht die Zählung. Die Gegenlese hat alle Zahlen dieses Berichts mit eigenen Programmen bestätigt (§9).

| Aussage | Belegart | Bereich |
|---|---|---|
| **Lemma P.** In $PG(2,q)$, $q=2^h\ge8$, hat jede Lage mindestens $(q+2)q^2(q-1)$ Bögen der Form; durch jedes Paar gehen mindestens $(q+2)(q-1)$, durch jedes $\tau$ mindestens $q+2$. | Handbeweis (C); Rechnung $q=8$ (Gleichheit, zwei Programme und Formel), $q=16$ (Familien einzeln geprüft) | $q$ gerade |
| **Satz 8.** $PG(2,8)$: 4480 Bögen der Form, 5950 Netze, 10 Familien, ein verträgliches Paar, keine Lokalform. Mit der Eindeutigkeit der Ebene der Ordnung 8 gilt (D3) für $q=8$. | Rechnung, vollständig, zwei Programme (Netze hier als exakte Überdeckung, in der Gegenlese als Cliquensuche), Literatur für die Eindeutigkeit | $q=8$ |
| **Lemma T.** Für jede Transversale $K$ erfüllt die Menge $T(K)$ der Geraden mit ungeradem Schnitt die Qvist-Paritäten; $T(K)$ ist durch sie eindeutig bestimmt; $\lvert T(K)\rvert\ge2(q-1)$ mit Gleichheit genau für Bögen. | Handbeweis (C); Rang über $\mathbb F_2$ gerechnet in Ordnung 9 | $q$ ungerade ((a) jedes $q$) |
| **Lemma D.** Zwei Bögen der Form unterscheiden sich an $j$ Stellen mit $j(q-2j+2)\le2(q-1)$; für ungerades $q\ge13$ stimmen sie an höchstens $(q-1)/2$ oder an mindestens $q-3$ Stellen überein. Ein Teilbogen mit $q-2$ Punkten hat höchstens zwei Fortsetzungen. | Handbeweis (C) | (a) jedes $q$, (b) $q$ ungerade |
| **Lemma G.** $M_1,\dots,M_5$ sind universell. $6M_6=U(q)+2F_2-2G$ und $F_2=F_2^{\rm u}(q)+H-2\Psi+\Phi_a+\Phi_b$. | Handbeweis (C); Rechnung an $PG(2,q)$, $q=5,7,8,9,11,13$ (bei $q=5$ nur (a), (c)), und allen 25 Lagenbahnen der Ordnung 9, zwei Programme | jede Ebene |
| **Befund Profil.** Ordnung 9: $M_7>M_7(PG)$ in 12 190 von 12 285 nicht desarguesschen Lagen, $M_6>M_6(PG)$ in 78, $M_8<M_8(PG)$ in allen. | Rechnung, vollständig je Lagenbahn; in der Gegenlese alle 12 285 Lagen einzeln | $q=9$ |
| **Befund lokal.** Ordnung 9: Paare mit $\ge24$ Bögen in 8055 Lagen, Fahnen mit $\ge48$ in 3600, sichtbare Punkte mit $\ge216$ in 360 Lagen. | Rechnung, vollständig je Lagenbahn; in der Gegenlese alle 12 285 Lagen einzeln | $q=9$ |
| **Lemma B.** In einer Lokalform hat jede Fahne $(u,t)$ je Familie genau $2(q-1)$ berührende Bögen, zerlegt in zwei Berührbüschel mit je einem Bogen je Schicht. Stufe (SF): $T(u,t)\ge6(q-1)$. | Handbeweis (C) aus Satz L und Bruck | $q\ge5$ |
| **Befund Büschel.** $PG(2,q)$, $q=7,9,11,13$: jede Fahne hat genau $4(q-1)$ berührende Bögen und genau 6 Berührbüschel. | Rechnung, vollständig, zwei Programme | $q\le13$ |
| **Befund Familien.** $PG(2,7)$, $PG(2,9)$: 12 bzw. 16 Netze, genau 2 Familien, verträglich. Nicht desarguessche Lagen der Ordnung 9: kein Netz. | Rechnung, vollständig; das zweite bestätigt „keine Schicht“ aus Nachtrag 224 mit anderem Programm | $q=7,9$ |
| **Negativbefund.** Kein Weg aus der Liste des Auftrags trägt (§7). | Einordnung (C) mit den Lemmata und Zeugen oben | — |

Keine Aussage über Neuheit. Kein Tabellenwert, kein CAN-Wert. Nichts davon ist eingetragen.

**Was das Ergebnis nicht ist.** Kein Beweis und keine Widerlegung von (BZ), (BZ3), (PU3) oder (D3) für ein ungerades $q\ge11$. Lemma P widerlegt die Aussagen nur für gerades $q$, wo sie nicht behauptet waren. Satz 8 betrifft $q=8$; ein $OA(8^5;5,10,8)$ war ohnehin nicht zu erwarten. Die Befunde in Ordnung 9 betreffen drei Ebenen einer Ordnung.

### 1. Rahmen und drei Umformulierungen

Bezeichnungen wie in [ohne (E)](STAERKE5_OHNE_E_FABLE.md) §1. Eine Lage ist $(\Pi,V,\{a,b\})$, $q$ die Ordnung, $q-1$ sichtbare Geraden durch $V$, $q(q-1)$ sichtbare Punkte. $Z$ ist die Menge der $q^2$ Geraden außerhalb von $V$. Eine **Transversale** ist eine Wahl je eines Punkts $\ne V$ auf jeder sichtbaren Geraden; ein **Bogen der Form** ist eine Transversale ohne drei kollineare Punkte. Ein **Teilbogen der Form** mit $m$ Punkten besteht aus $m$ sichtbaren Punkten auf $m$ verschiedenen sichtbaren Geraden, keine drei kollinear; $M_m$ ist ihre Zahl, $M_{q-1}=N_{\rm Form}$. Eine **Fahne** ist ein Paar $(u,t)$ aus einem sichtbaren Punkt und einer Geraden $t\in Z$ durch ihn; $T(u,t)$ ist die Zahl der Bögen der Form durch $u$, die $t$ nur in $u$ treffen.

- **(U1) Wörter im größten Abstand.** Liest man die Geraden von $Z$ als Wörter über den sichtbaren Geraden, so ist $Z$ ein $(q-1,q^2,q-2)_q$-MDS-Code. Jedes Wort stimmt mit einem Codewort an mindestens zwei Stellen überein, der Überdeckungsradius ist also höchstens $q-3$, und die Bögen der Form sind genau die Wörter im Abstand $q-3$. Gibt es Bögen der Form, so sind sie die tiefen Löcher von $Z$; gibt es keine (in Ordnung 9 in 240 Lagen), so ist der Radius kleiner und die tiefen Löcher sind andere Wörter. In $PG(2,q)$ ist $Z$ der Reed–Solomon-Code der Dimension 2 auf $\mathbb F_q^*$; seine tiefen Löcher sind für ungerades $q$ die Auswertungen von $a+bx+cx^2$ und $a+bx+c/x$, für gerades $q$ die der o-Polynome (Literatur, §8). (BZ) sagt für ungerades $q$: Kein MDS-Code mit diesen Parametern hat mehr Wörter im Abstand $q-3$ als der Reed–Solomon-Code.
- **(U2) Zahl der $q$-Bögen.** Jeder $q$-Bogen ist an jedem seiner $q$ Punkte ein Bogen der Form einer Lage. Die Summe von $N_{\rm Form}$ über alle Lagen ist also $q$ mal die Zahl der $q$-Bögen. (BZ) in allen Lagen gibt höchstens $(q^5-q^2)(q+1)$ $q$-Bögen und damit höchstens $q^5-q^2$ Ovale, die Werte von $PG(2,q)$. (BZ) enthält also eine obere Schranke für die Zahl der Ovale einer beliebigen Ebene ungerader Ordnung. Eine solche Schranke habe ich in der Literatur nicht gefunden (§8).
- **(U3) Tangentenmengen.** Nach Lemma T sind die Bögen der Form genau die Transversalen $K$, deren Menge $T(K)$ ungerader Geraden die kleinste mögliche Größe $2(q-1)$ hat. Für ungerades $q$ ist $T$ eine injektive, über $\mathbb F_2$ lineare Abbildung der Transversalen in die geraden Teilgraphen von $K_{q,q}$ (Kanten sind die Geraden von $Z$, Ecken die Punkte von $a$ und $b$).

### 2. Gerade Ordnung: Lemma P und Satz 8

**Lemma P.** Sei $q=2^h\ge8$, $V$ der Fernpunkt der Senkrechten, $b$ die Ferngerade, $a$ die Gerade $x=0$. Für $g\in\{x^2,\ x^{q/2}\}\cup\{(x+x_0)^{q-2}:x_0\in\mathbb F_q\}$, $c\ne0$ und beliebige $a_0,b_0$ ist das Wort $x\mapsto a_0+b_0x+c\,g(x)$, $x\in\mathbb F_q^*$, ein Bogen der Form. Die $(q+2)q^2(q-1)$ Wörter sind verschieden. Jede der $q+2$ Mengen zu festem $g$ ist eine Familie im Sinn von (L-i): $q-1$ Schichten (Wert von $c$), und sie überdeckt jedes Punktpaar $(q-1)$-mal und jedes $\tau$ genau einmal.

*Beweis.* Die Kollineationsgruppe ist auf den Lagen transitiv, es genügt diese Lage. Zu zeigen ist, dass $a_0+b_0x+c\,g(x)=mx+t$ höchstens zwei Lösungen in $\mathbb F_q^*$ hat. Alle auftretenden Polynome sind wegen $c\ne0$ nicht null. Für $g=x^2$ ist das klar. Für $g=x^{q/2}$ setze $x=s^2$; die Gleichung wird quadratisch in $s$. Für $g=(x+x_0)^{q-2}$ ist $g(x)=1/(x+x_0)$ außerhalb von $x_0$ und $g(x_0)=0$. Außerhalb von $x_0$ gibt Multiplikation mit $x+x_0$ eine quadratische Gleichung. Ist $x_0$ selbst eine Übereinstimmung, so ist $(a_0-t)+(b_0-m)x=(b_0-m)(x+x_0)$, und die Gleichung außerhalb von $x_0$ wird $(b_0-m)(x+x_0)^2=c$ mit höchstens einer Lösung. Zwei Wörter derselben Menge stimmen aus demselben Grund an höchstens zwei Stellen überein, bei gleichem $c$ an höchstens einer. Zwei Wörter zu verschiedenem $g$ stimmen an höchstens fünf Stellen überein (Gradzählung: höchstens 4 für $x^2$ gegen $x^{q/2}$ und gegen $1/(x+x_0)$, höchstens 5 sonst), sind also für $q-1\ge7$ verschieden. Zu zwei sichtbaren Punkten und festem $c$ gibt es genau ein $(a_0,b_0)$; zu einem nicht kollinearen $\tau$ genau ein $(a_0,b_0,c)$ mit $c\ne0$, weil der Graph von $g$ mit $V$ ein Bogen ist. $\square$

Geometrisch sind das die regulären Hyperovale durch $V$: $V$ auf dem Kegelschnitt mit Tangente $b$, $a$ oder einer sichtbaren Geraden ($q+1$ Typen), oder $V$ als Nukleus. In ungerader Ordnung gibt es nur die ersten beiden Typen.

**Folgerung.** Für gerades $q\ge8$ ist in $PG(2,q)$ in jeder Lage $N_{\rm Form}\ge(q+2)q^2(q-1)>3q^2(q-1)$, und jedes Paar liegt in mindestens $(q+2)(q-1)>3(q-1)$ Bögen. (BZ), (BZ3), (PU3) und die Zählstufen (S0), (S1) unterscheiden gerade und ungerade Ordnung. Ein Argument, das für gerades $q$ wörtlich gleich läuft, kann keine der drei Aussagen beweisen. Dazu gehören:

- jede Abschätzung über die Eigenwerte $q+1,\ \pm\sqrt q$ des Inzidenzgraphen (Mischungslemma, Hoffman, Inzidenzschranken);
- jede Doppelzählung, in die die Parität von $q$ nicht eingeht (Qvist und Lemma T (b) sind Doppelzählungen **mit** Parität; zu ihnen §3);
- die Container-Methode (§8); sie gibt in jeder Ebene eine exponentielle Schranke, und besser als etwa $q^4$ kann ein paritätsblindes Argument nach Lemma P nicht werden.

**Rechnung $q=8$.** [`profil.c`](../../scripts/fernziel/staerke5_bz/profil.c) und `boegen.c` zählen unabhängig 4480 Bögen der Form, das ist $(q+2)q^2(q-1)$; jedes der 1344 Paare liegt in genau 70. Jedes der 15 680 Tripel $\tau$ liegt in 10 Bögen (Lemma P und die Gesamtzahl; in der Gegenlese direkt gezählt), und die größte Menge paarweise genau in $\tau$ schneidender Bögen hat überall die Größe 4. (S0), die Zahl in (S1) und (S2) sind erfüllt. Für $q=16$ sind die 18 Familien einzeln als Bögen geprüft: 69 120 verschiedene, verlangt wären 11 520.

**Satz 8 (Rechnung).** In $PG(2,8)$ gibt es in jeder Lage

- genau 5950 **Netze** (64 Bögen der Form, paarweise höchstens ein gemeinsamer sichtbarer Punkt): die 70 Schichten der 10 Familien aus Lemma P und 5880 gemischte;
- genau 10 **Familien** (7 Netze, Bögen verschiedener Netze höchstens zwei gemeinsame Punkte): die aus Lemma P. 5880 Netze sind mit keinem anderen Netz verträglich, die übrigen 70 mit je sechs; die Gegenlese hat direkt verglichen, dass die 5880 genau die gemischten sind;
- genau ein Paar von Familien, deren Bögen über Kreuz höchstens drei Punkte teilen: $x^2$ und $1/x$, die beiden Familien des Reed–Solomon-Modells. Jedes andere Paar von Familien enthält zwei Bögen mit mindestens vier gemeinsamen Punkten.

Also trägt $PG(2,8)$ keine Lokalform L3. Die Ebene der Ordnung 8 ist eindeutig (Hall–Swift–Walker 1956, Literatur, hier nicht geprüft); damit gilt (D3) für $q=8$.

Die Netze sind als exakte Überdeckungen der 1344 Punktpaare durch die 4480 Bögen vollständig aufgezählt ([`ueberdeckung.c`](../../scripts/fernziel/staerke5_bz/ueberdeckung.c), 738 478 Knoten), die Familien als 7-Cliquen im Graphen der verträglichen Netze.

**Was Satz 8 zeigt.** Die Anzahl ist nicht das, was eine Lokalform ausschließt, sobald sie reicht. In $PG(2,8)$ gibt es Familien, aber keine drei paarweise verträglichen: (L-i) lässt von 5950 Netzen 70 und damit 10 Familien übrig, und (L-ii) erfüllt eines der 45 Familienpaare. Die Leiter aus Nachtrag 224 misst nur die notwendige Menge. Die Aussage „höchstens zwei paarweise verträgliche Familien je Lage“ ist für ungerades $q$ (D3) selbst; sie gilt in jeder gerechneten Lage ($q=7,8,9$, §6), auch in der geraden Ordnung 8, wo die Zählaussagen falsch sind. Für gerades $q\ge16$ ist sie nicht gerechnet.

### 3. Was die Parität gibt: Lemma T und Lemma D

Für eine Transversale $K$ sei $T(K)$ die Menge der Geraden von $Z$, die $K$ in einer ungeraden Zahl von Punkten treffen.

**Lemma T.**

- (a) $\lvert T(K)\rvert\ge2(q-1)$, mit Gleichheit genau dann, wenn $K$ ein Bogen der Form ist. Dann ist $T(K)$ die Menge der Tangenten in den Punkten von $K$, zwei je Punkt. (Jedes $q$.)
- (b) Sei $q$ ungerade. Jeder Punkt von $a\cup b$ außer $V$ liegt auf einer geraden Zahl von Geraden aus $T(K)$. Ein sichtbarer Punkt liegt auf einer geraden Zahl genau dann, wenn er zu $K$ gehört.
- (c) Sei $q$ ungerade. $T(K)$ ist die einzige Teilmenge von $Z$ mit der Eigenschaft (b). Die Abbildung $K\mapsto T(K)$ ist injektiv.

*Beweis.* (a) Sei $i_z=\lvert z\cap K\rvert$. Jeder sichtbare Punkt liegt auf $q$ Geraden von $Z$, je zwei Punkte von $K$ auf genau einer. Also $\sum_z i_z=q(q-1)$, $\sum_z i_z(i_z-1)=(q-1)(q-2)$ und $\sum_z i_z(2-i_z)=2(q-1)$. Der Summand ist 1 für $i_z=1$, 0 für $i_z\in\{0,2\}$ und negativ für $i_z\ge3$. Die Zahl der Geraden mit $i_z=1$ ist also mindestens $2(q-1)$, mit Gleichheit genau ohne $i_z\ge3$.

(b) Sei $p\ne V$. Liegt $p$ auf $a\cup b$, so zerlegen die $q$ Geraden von $Z$ durch $p$ die $q-1$ Punkte von $K$; die Summe ist gerade, also die Zahl der ungeraden Summanden auch. Ist $p$ sichtbar und nicht in $K$, so liegt ein Punkt von $K$ auf $pV$, die übrigen $q-2$ verteilen sich auf die $q$ Geraden; die Zahl der ungeraden ist ungerade. Ist $p\in K$, so tragen die $q$ Geraden durch $p$ außer $p$ zusammen $q-2$ Punkte; ungerade viele tragen ungerade viele weitere, also sind $q$ minus ungerade viele, eine gerade Zahl, in $T(K)$.

(c) Zu zeigen: Eine Menge $S\subseteq Z$, auf der jeder Punkt $\ne V$ gerade oft liegt, ist leer. Sei $z\in S$. Jeder der $q+1$ Punkte von $z$ liegt auf ungerade vielen anderen Geraden von $S$, und jede andere trifft $z$ genau einmal. Also ist $\lvert S\rvert-1$ gerade. Jede Gerade von $S$ trifft eine feste sichtbare Gerade in genau einem Punkt $\ne V$; also ist $\lvert S\rvert$ gerade. Widerspruch. Die Injektivität folgt aus (b): $K$ ist die Menge der sichtbaren Punkte, die auf einer geraden Zahl von Geraden aus $T(K)$ liegen. $\square$

Die Rechnung bestätigt den Rang $q^2$ der Matrix „Geraden außerhalb von $V$ gegen Punkte $\ne V$“ über $\mathbb F_2$ in allen vier Ebenen der Ordnung 9 (in $PG(2,8)$ ist er 27 statt 64).

**Was das heißt.** Die Paritätsbedingungen, aus denen Qvists Sätze folgen, sind keine Eigenschaft von Bögen. Sie gelten für alle $q^{q-1}$ Transversalen und bestimmen $T(K)$ linear aus $K$. In Ordnung 9 ist der $\mathbb F_2$-Code der Ebene der Code aller Wörter geraden Gewichts (Rang 90, gerechnet) und trägt keine Information über die Ebene; allgemein ist das Literatur (§8). Bogen zu sein heißt, dass ein linear bestimmter Vektor das kleinste Gewicht hat. Die Frage nach $N_{\rm Form}$ ist die Frage nach der Zahl der Wörter kleinsten Gewichts in der nichtlinearen Bildmenge von $T$; dafür gibt die Parität zwei Folgerungen, beide weit von (BZ3).

**Lemma D.**

- (a) Unterscheiden sich zwei Bögen der Form an genau $j\ge1$ sichtbaren Geraden, so ist $j(q-2j+2)\le2(q-1)$. Für ungerades $q\ge13$ heißt das $j\le2$ oder $j\ge(q-1)/2$: Zwei Bögen der Form stimmen an mindestens $q-3$ oder an höchstens $(q-1)/2$ sichtbaren Punkten überein.
- (b) Sei $q$ ungerade. Ein Teilbogen der Form mit $q-2$ Punkten liegt in höchstens zwei Bögen der Form. Also $N_{\rm Form}\le2M_{q-2}/(q-1)$.

*Beweis.* (a) $D=K\,\triangle\,K'$ hat $2j$ Punkte, zwei auf jeder von $j$ sichtbaren Geraden. Wie in Lemma T (a) ist $\sum_z i_z=2jq$ und $\sum_z i_z(i_z-1)=4j(j-1)$, also hat $D$ mindestens $2j(q-2j+2)$ ungerade Geraden. Die Menge der ungeraden Geraden von $D$ ist $T(K)\,\triangle\,T(K')$ und hat höchstens $4(q-1)$ Elemente. Die Funktion $j(q-2j+2)$ ist konkav in $j$. Bei $j=3$ ist sie $3(q-4)>2(q-1)$ für $q>10$, bei $j=(q-3)/2$ ist sie $5(q-3)/2>2(q-1)$ für $q>11$, bei $j=(q-1)/2$ ist sie $3(q-1)/2$.

(b) Sei $\ell$ die freie sichtbare Gerade und $s_p$ die Zahl der Sekanten des Teilbogens durch $p\in\ell\setminus\{V\}$. Dann ist $\sum_ps_p=\binom{q-2}2$ und $s_p\le(q-3)/2$. Mindestens $q-2$ Punkte haben $s_p\ge1$, höchstens zwei haben $s_p=0$. $\square$

In $PG(2,q)$, $q$ ungerade, teilen zwei Bögen der Form höchstens drei Punkte; Lemma D lässt bis zu $(q-1)/2$ zu, und in Ordnung 9 kommen Paare mit mehr als drei gemeinsamen Punkten vor (Nachtrag 224). Aus (a) folgt nur eine exponentielle Schranke (Singleton zum Abstand $(q-1)/2$), aus (b) nur $N_{\rm Form}\le2M_{q-2}/(q-1)$; in $PG(2,9)$ ist $M_7=46\,656$ und $N_{\rm Form}=1296$.

### 4. Welche Zählinformation fehlt: Lemma G

Ein **Formviereck** ist ein Teilbogen der Form mit vier Punkten. Seine drei Diagonalpunkte sind verschieden, keiner ist $V$, keiner liegt auf einer der vier sichtbaren Geraden des Vierecks. Für eine Lage seien

- $F_2$ die Zahl der Paare (Formviereck, zwei seiner Diagonalpunkte), bei denen beide Diagonalpunkte auf $a\cup b$ liegen;
- $G$ die Zahl der Paare (Formviereck, zwei seiner Diagonalpunkte), bei denen beide auf derselben sichtbaren Geraden liegen;
- $H$ die Zahl der Vierecke mit Diagonaldreieck $\{V,A,B\}$, $A\in a$, $B\in b$;
- $\Phi_a$ die Zahl der Vierecke mit sichtbaren Ecken, deren Diagonalpunkte $V$ und zwei Punkte von $a$ sind (Fano-Konfigurationen an der Fahne $(V,a)$), $\Phi_b$ entsprechend;
- $\Psi$ die Zahl der Vierecke mit zwei Ecken auf $a$ und zwei auf $b$, deren beide Diagonalpunkte außer $V$ mit $V$ kollinear sind.

**Lemma G.** In jeder Lage jeder projektiven Ebene der Ordnung $q$ gilt:

- (a) $M_1=q(q-1)$, $M_2=\binom{q-1}2q^2$, $M_3=\binom{q-1}3(q^3-q^2)$, $M_4=M_3(q-3)(q-4)/4$, $5M_5=M_4\bigl((q-5)(q-6)+3\bigr)-E_4$ mit $E_4=2q\binom q2\binom{q-1}2\binom{q-3}2$.
- (b) $6M_6=M_5\bigl((q-6)(q-10)+15\bigr)-\bigl((q-5)(q-6)+2\bigr)E_4-(q-5)(3M_4-E_4)+2F_2-2G$.
- (c) $F_2=q^2\binom{q-1}2^2-q^2(q-1)\binom{q-1}2+2\Bigl[\binom q2^2\binom{q-2}2-(q-1)\binom q2^2+q(q-1)\binom q2\Bigr]+H-2\Psi+\Phi_a+\Phi_b$.

*Beweis.* (a) Ein vierter Punkt auf einer neuen sichtbaren Geraden muss drei Verbindungsgeraden meiden; ihre Schnittpunkte mit der Geraden sind verschieden. Ein fünfter Punkt auf $\ell$ muss sechs Verbindungsgeraden meiden; zwei davon treffen sich auf $\ell$ genau in einem Diagonalpunkt. Die Zahl der Fortsetzungen eines Formvierecks $Q$ ist also $(q-5)(q-6)+3-e(Q)$, wobei $e(Q)$ die Zahl der Diagonalpunkte auf $a\cup b$ ist. $E_4=\sum_Qe(Q)$ zählt man vom Diagonalpunkt aus: ein Punkt auf $a$ oder $b$, zwei Geraden von $Z$ durch ihn, je zwei sichtbare Punkte darauf, auf vier verschiedenen sichtbaren Geraden.

(b) Ein sechster Punkt auf $\ell$ muss zehn Verbindungsgeraden meiden. Die 15 Schnittpunkte disjunkter Seitenpaare eines Teilbogens $P$ mit fünf Punkten sind verschieden, und jeder liegt auf genau zwei der zehn Geraden. Sie liegen auf $a\cup b$ ($e(P)$ Stück), auf der sichtbaren Geraden des jeweils fünften Punkts ($e'(P)$ Stück) oder auf einer der $q-6$ freien sichtbaren Geraden. Also $6M_6=\sum_P\bigl[(q-6)(q-10)+15-e(P)-e'(P)\bigr]$. Jeder dieser Schnittpunkte ist ein Diagonalpunkt $D$ eines Formvierecks $Q\subset P$. $\sum_Pe(P)$ zählt die Fortsetzungen aller $(Q,D)$ mit $D\in a\cup b$, das ist $\sum_Qe(Q)\bigl[(q-5)(q-6)+3-e(Q)\bigr]$ mit $\sum_Qe(Q)^2=E_4+2F_2$. $\sum_Pe'(P)$ zählt zu jedem $(Q,D)$ mit $D$ auf einer sichtbaren Geraden $\ell$ die erlaubten fünften Punkte auf $\ell$, das sind $q-6$ plus die Zahl der Diagonalpunkte von $Q$ auf $\ell$; die Summe ist $(q-5)(3M_4-E_4)+2G$.

(c) Ein Formviereck mit Diagonalpunkten $A\in a$, $B\in b$ entsteht aus zwei Geraden durch $A$ und zwei durch $B$ (keine gleich $AB$); die vier Schnittpunkte sind sichtbar, und sie liegen auf vier verschiedenen sichtbaren Geraden genau dann, wenn keine der beiden Diagonalen durch $V$ geht. Eine Diagonale durch $V$ wählt man als sichtbare Gerade mit zwei Punkten; gehen beide durch $V$, ist das Diagonaldreieck $\{V,A,B\}$. Das gibt die ersten beiden Terme und $H$. (Die Geraden durch $A$ sind von $a$ und $AB$ verschieden, und die beiden Punkte auf der sichtbaren Geraden meiden deren Schnitt mit $AB$; daher $\binom{q-1}2$.) Für zwei Diagonalpunkte $A,A'$ auf $a$ kommt die Bedingung hinzu, dass kein Schnittpunkt auf $b$ liegt; Ein- und Ausschluss über „Diagonale durch $V$“ und „Ecke auf $b$“ gibt die eckige Klammer, $\Phi_a$ (beide Diagonalen durch $V$) und einen Term $-\Psi'$: die Zahl der Vierecke $\{P_1,P_2,B,B'\}$ mit $P_1,P_2$ auf einer sichtbaren Geraden $d$, $B,B'\in b$ und Diagonalpunkten $A=P_1B\cap P_2B'$, $A'=P_1B'\cap P_2B$ auf $a$. Es ist $\Psi'=\Psi$: Ein solches Viereck ist dasselbe wie das Viereck $\{A,A',B,B'\}$ mit den Diagonalpunkten $V$, $P_1=AB\cap A'B'$, $P_2=AB'\cap A'B$, die auf $d$ kollinear sind (beide Male die Fano-Konfiguration auf $V,A,A',B,B',P_1,P_2$ mit den Geraden $a$, $b$, $d$ durch $V$). $\square$

In $PG(2,q)$, $q$ ungerade, ist $\Psi=\Phi_a=\Phi_b=0$ und $H=q^2(q-1)^2/4$. Geprüft sind (a), (b), (c) an $PG(2,q)$ für $q=7,8,9,11,13$ (bei $q=8$ mit $H=0$, $\Psi=784$, $\Phi=2352$), (a) und (c) auch für $q=5$, und an den Vertretern aller 25 Lagenbahnen der nicht desarguesschen Ebenen der Ordnung 9, mit direkter Zählung von $M_m$ einerseits und der Viereckszahlen andererseits.

**Einordnung nach Glynn.** Die Zahl der $n$-Bögen einer Ebene ist ein festes Polynom in $q$ plus eine Kombination der Zahlen starker Realisierungen aller Superfigurationen mit höchstens $n$ Punkten (Glynn 1988; §8). Bis $n=6$ gibt es keine, bei $n=7$ nur die Fano-Ebene. Lemma G ist das Gegenstück für Teilbögen der Form einer Lage: Mit $V$ ist ein Teilbogen mit sechs Punkten ein 7-Bogen, und die Abweichung zwischen Lagen ist $(F_2-G)/3$. Glynns Satz zählt Bögen der ganzen Ebene; für die Zahlen je Lage ist er hier nicht übertragen, und $H$, $G$ sind keine Realisierungszahlen von Superfigurationen, sondern Zahlen von Konfigurationen in vorgegebener Stellung zu $(V,a,b)$. Summiert über alle Lagen gibt $N_{\rm Form}$ die Zahl der $q$-Bögen (U2), in die nach Glynn alle Superfigurationen bis $q$ Punkte eingehen. **Die fehlende Zählinformation ist also benennbar und nicht klein: bei sechs Punkten die Verteilung der Diagonalpunkte von Vierecken relativ zur Lage, für die Bögen selbst Konfigurationszahlen bis $q$ Punkte.** (BZ) ist eine Ungleichung zwischen diesen Zahlen, für die ich in den Axiomen der Ebene keinen Zugang sehe.

**Befund Profil (Ordnung 9).** $PG(2,9)$ hat $M_6=528\,768$, $M_7=46\,656$, $M_8=1296$.

| Ebene, Lage | Lagen | $M_6-M_6(PG)$ | $M_7$ | $M_8=N_{\rm Form}$ |
|---|---|---|---|---|
| Hall(9), bogenreichste | 90 | $-1728$ | 43 200 | 1080 |
| Hall(9), übrige | 4005 | $-1152$ bis $-432$ | 50 112 bis 59 184 | 192 bis 432 |
| dual, Translationspunkt | 45 | 0 | 36 288 (5 Lagen), 67 392 (40 Lagen) | 0 |
| dual, übrige | 4050 | $-624$, $-192$ | 52 032, 55 152 | 384, 408 |
| Hughes(9), Lage (0,4,5) | 78 | $+432$ | 54 000 | 0 |
| Hughes(9), übrige | 4017 | $-720$ bis $-288$ | 50 832 bis 52 920 | 0 bis 324 |

- In 12 190 der 12 285 nicht desarguesschen Lagen ist $M_7$ größer als in $PG(2,9)$, um bis zu 44 %. Die Ausnahmen sind die 90 bogenreichsten Lagen von Hall(9) und 5 Lagen der dualen Ebene.
- In keiner ist $M_8$ so groß wie in $PG(2,9)$. Es gibt Lagen mit mehr Teilbögen als $PG$ bei $m=6$ und $m=7$ und ohne einen einzigen Bogen.
- Die 90 Lagen mit den meisten Bögen unter den nicht desarguesschen gehören zu den 95 Lagen mit weniger Teilbögen mit 7 Punkten als $PG(2,9)$.

Die Überlegenheit von $PG(2,q)$ ist an Teilbögen nicht sichtbar. Sie entsteht beim Schließen: In $PG(2,9)$ setzt sich ein Teilbogen mit 7 Punkten im Mittel zu $8\cdot1296/46\,656=0{,}22$ Bögen fort, in den 78 Lagen von Hughes(9) zu keinem. Ein Beweis von (BZ), der Punkte nacheinander zählt, müsste genau diesen letzten Schritt beherrschen, und dort gibt es nur Lemma D (b).

### 5. Keine lokale Schranke

Eine Lokalform verlangt je Tripel 3 Bögen, je Paar $3(q-1)$, je Fahne $6(q-1)$ (Lemma B) und je sichtbarem Punkt $3q(q-1)$. $PG(2,q)$ hat $2$, $2(q-1)$, $4(q-1)$ und $2q(q-1)$, überall konstant. In den nicht desarguesschen Ebenen der Ordnung 9 ([Ausgabe](../../scripts/fernziel/staerke5_bz/output.txt), Abschnitt „Paare, Punkte, Fahnen“):

| | verlangt ($q=9$) | $PG(2,9)$ | größter Wert Hall / dual / Hughes | Lagen mit einem Objekt, das den verlangten Wert erreicht |
|---|---|---|---|---|
| Bögen je $\tau$ | 3 | 2 | $\ge6$ / 4 / 4 ([Ausgabe ohne (E)](../../scripts/fernziel/staerke5_ohne_e/output.txt), Teil A) | 3690 / 4050 / 3120 mit „genau“ = 3 |
| Bögen je Paar | 24 | 16 | 48 / 24 / 15 | 8055 von 12 285 |
| Bögen je Fahne | 48 | 32 | 96 / 48 / 24 | 3600 |
| Bögen je sichtbarem Punkt | 216 | 144 | 432 / 48 / 42 | 360 |
| Bögen je Lage | 1944 | 1296 | 1080 / 408 / 324 | 0 |

In 360 Lagen von Hall(9) gehen **alle** 432 Bögen der Lage durch denselben sichtbaren Punkt. In jeder dieser Lagen gibt es zugleich Paare ohne Bogen. Die Bögen nicht desarguesscher Ebenen sind nicht dünn verteilt, sondern geklumpt. Daraus folgt:

- Eine Schranke je Tripel, je Paar, je Fahne oder je Punkt, auch eine mit dem verlangten Wert der Lokalform statt dem von $PG$, ist in Ordnung 9 falsch.
- (PU3) ist in Ordnung 9 wahr, weil andere Paare leer sind. Ein Beweis muss eine Mittelung über die ganze Lage sein, also (BZ3) selbst, oder er muss das leere Paar finden.
- Echt über dem verlangten Wert liegen nur Lagen von Hall(9) (4005 mit einem Paar, 360 mit einer Fahne, 360 mit einem Punkt); in der dualen Ebene wird er bei Paaren und Fahnen genau erreicht. Dass eine lokale Stufe erfüllt ist, sagt in Ordnung 9 nichts über die globale.

### 6. Was die Lokalform über die Anzahl hinaus verlangt

**Lemma B (Berührbüschel).** Sei $\mathcal A_1,\mathcal A_2,\mathcal A_3$ eine Lokalform, $q\ge5$, und $(u,t)$ eine Fahne. Für jede Familie $\mathcal A_f$ gilt: Genau $2(q-1)$ Bögen von $\mathcal A_f$ gehen durch $u$ und treffen $t$ nur in $u$. Sie zerfallen in zwei **Berührbüschel**: je $q-1$ Bögen, genau einer aus jeder Schicht, die sich paarweise nur in $u$ treffen. Ein Berührbüschel überdeckt zusammen mit $t$ jeden sichtbaren Punkt außerhalb der Geraden $Vu$ genau einmal.

*Beweis.* $N_f=Z\cup\mathcal A_f$ mit der Schichtspalte $c_f$ ist ein $OA(q^3;3,q,q)$. Die $q^2$ Wörter durch $u$, gelesen auf den übrigen $q-1$ Spalten (die sichtbaren außer der von $u$, und $c_f$), bilden ein $OA(q^2;2,q-1,q)$. Jedes Wort ist zu genau $q^2-1-(q-1)^2=2(q-1)$ anderen disjunkt. Nach Bruck ($q>4$) gibt es zwei weitere Parallelklassen von je $q$ „Geraden“ zu je $q$ Wörtern: Zwei Wörter sind genau dann auf den $q-1$ Spalten disjunkt, wenn sie auf einer gemeinsamen Geraden einer der beiden neuen Klassen liegen, und jedes Wort hat auf jeder seiner beiden Geraden $q-1$ Partner. Ein zu $t$ disjunktes Wort hat in $c_f$ ein anderes Symbol als $t$, ist also ein Bogen aus $\mathcal A_f$, und teilt mit $t$ keinen sichtbaren Punkt außer $u$. Umgekehrt ist jeder Bogen von $\mathcal A_f$ durch $u$, der $t$ nur in $u$ trifft, zu $t$ disjunkt. Die $q-1$ Partner auf einer Geraden sind paarweise disjunkt, haben also verschiedene Symbole in $c_f$ und teilen nur $u$. Die $q$ Wörter einer Geraden ($t$ und die $q-1$ Bögen) tragen in jeder der $q-1$ Spalten jedes Symbol genau einmal. $\square$

**Stufe (SF).** $T(u,t)\ge6(q-1)$ für jede Fahne, und es gibt sechs Berührbüschel, zwei je Familie. Die Aussage **(FU3)** „in jeder Lage gibt es eine Fahne mit $T(u,t)<6(q-1)$“ folgt aus (BZ3), weil das Mittel von $T$ über die $q^2(q-1)$ Fahnen $2N_{\rm Form}/q^2$ ist, und impliziert (D3). $PG(2,q)$ hat $T=4(q-1)$ an jeder Fahne. Die Zahl der Berührbüschel unterscheidet dagegen nicht: $PG(2,q)$ hat für $q=7,9,11,13$ an jeder Fahne genau sechs (Rechnung). In den nicht desarguesschen Lagen der Ordnung 9 haben mindestens 576 der 648 Fahnen keines.

Die Bedingungen einer Lokalform, die keine Anzahl sind:

- **(Z1) Jede Schicht ist ein Netz.** Sie ist selbst die Geradenmenge einer Ebene $\Pi(S)$ auf denselben sichtbaren Punkten (Bruck), und in $\Pi(S)$ sind $Z$ und die übrigen Schichten der Familie Netze von Bögen. Die Beziehung „Wörter von $S$ und $S'$ stimmen an höchstens zwei Stellen überein“ ist symmetrisch.
- **(Z2) Eine Familie sind $q$ paarweise so verträgliche Netze** ($Z$ und die $q-1$ Schichten). In $PG(2,8)$ erfüllen das 70 von 5950 Netzen; in den nicht desarguesschen Lagen der Ordnung 9 gibt es kein einziges Netz.
- **(Z3) Berührbüschel** an jeder Fahne (Lemma B), Büschel an jedem Paar ((S1) aus Nachtrag 224).
- **(Z4) Die Kreuzbedingung (L-ii).** In $PG(2,8)$ erfüllt sie eines von 45 Familienpaaren.

**Befund Familien** ([Ausgabe](../../scripts/fernziel/staerke5_bz/output.txt), Abschnitt „Netze, Familien, Lokalformen“):

| Ebene | Bögen (verlangt) | Netze | Familien | verträgliche Paare | Lokalformen |
|---|---|---|---|---|---|
| $PG(2,7)$ | 588 (882) | 12 | 2 | 1 | 0 |
| $PG(2,8)$ | 4480 (1344) | 5950 | 10 | 1 | 0 |
| $PG(2,9)$ | 1296 (1944) | 16 | 2 | 1 | 0 |
| Hall(9), dual, Hughes(9), alle 25 Lagenbahnen | $\le1080$ (1944) | 0 | 0 | 0 | 0 |

In $PG(2,7)$ und $PG(2,9)$ gibt es keine gemischten Netze. In jeder gerechneten Lage gibt es höchstens **ein** verträgliches Familienpaar.

**Antwort auf die zweite Frage des Auftrags.** Ja, die Lokalform liefert Bedingungen jenseits der Anzahl, und sie sind stark: In dem einzigen gerechneten Fall, in dem die Anzahl reicht, schließen (Z2) und (Z4) die Lokalform aus. Eine Zählfolgerung für ungerades $q$ habe ich aus (Z1) bis (Z4) nicht gewonnen. Der Grund ist derselbe wie in Nachtrag 224, §7 Punkt 1: Jede Bedingung an **eine** Familie ist in $PG(2,q)$ erfüllt, und (Z4) an **zwei** Familien ebenfalls (Reed–Solomon-Modell). Jede Identität, die über die Familien additiv ist, unterscheidet zwei Familien nicht von dreien. Ein Widerspruch muss alle drei Familien koppeln, oder er ist eine Aussage über die Kapazität der Ebene, also wieder eine Zählschranke.

### 7. Die Wege des Auftrags, einzeln

1. **Zählung über Punktpaare und Ergänzungspunkte.** Je Paar gibt es keine Schranke (§5: 48 statt 16). Ergänzungspunkte sind Punkte von $a\cup b$, durch die $q-1$ Tangenten gehen; ihre Zählung ist Lemma T (b), und das gilt für alle Transversalen. Die Zahl der auf $a$ ergänzbaren Bögen ist die Zahl der Ovale durch $V$ mit Tangente $b$; (BZ) für diese Klasse ist eine Schranke für Ovale mit vorgegebener Fahne, wofür es kein Werkzeug gibt (U2).
2. **Doppelzählung mit den Schichten.** Gibt Satz L (d), (S1) und Lemma B. Alle sind je Familie formuliert und in $PG(2,q)$ für zwei Familien erfüllt (§6).
3. **Inzidenzschranken und Spektrum.** Paritätsblind, nach Lemma P ausgeschlossen. Das Beste aus dieser Richtung ist eine exponentielle Container-Schranke (§8).
4. **Schichtstruktur.** Sie ist nach Satz 8 der Teil, der in $PG(2,8)$ entscheidet, und in Ordnung 9 der Teil, der am gründlichsten fehlt (kein Netz). Sie gibt aber Aussagen über Lokalformen, nicht über $N_{\rm Form}$: (BZ), (BZ3), (PU3) handeln von Ebenen ohne jede Schicht.
5. **Parität (nicht im Auftrag genannt, nach Lemma P nötig).** Lemma T und D: keine lineare Bedingung, nur Abstandslücke und zwei Fortsetzungen.
6. **Ein- und Ausschluss über kollineare Tripel.** Lemma G und Glynn: universell bis fünf Punkte, danach Konfigurationszahlen der Ebene. Die erwartete Zahl kollinearer Tripel einer zufälligen Transversale ist etwa $q^2/6$; Bonferroni-Abschätzungen sind erst bei Tiefe dieser Größenordnung brauchbar.

**Wo ein Beweis ansetzen müsste.** Er muss (i) ungerades $q$ benutzen, und zwar anders als durch die Paritätsgleichungen allein; (ii) global über die Lage mitteln; (iii) den Schritt vom $(q-2)$-ten zum $(q-1)$-ten Punkt beherrschen. In $PG(2,q)$ leistet das Segres Tangentenlemma, das die Multiplikation des Körpers benutzt (Produkt aller Elemente von $\mathbb F_q^*$). Ein Ersatz in einem planaren Ternärring ohne Assoziativität ist mir nicht bekannt. Ich halte (BZ3) für wahr (alle Daten, Heuristik aus Nachtrag 224) und mit den vorhandenen Mitteln für nicht angreifbar; das ist eine Einschätzung.

### 8. Literatur (geprüft und nicht geprüft)

Am Volltext (arXiv) nachgesehen:

- **Glynn 1988**, Rings of geometries II, J. Combin. Theory A 49: Formel für die Zahl der $n$-Bögen über Superfigurationen; polynomial für $n\le6$. Zitiert nach Isham, arXiv:2108.01024, Theorem 1.6 und Tabelle 1 (1, 1, 10, 151, 16 234 Superfigurationen auf 7 bis 11 Punkten); dort auch Kaplan–Kimport–Lawrence–Peilen–Weinreich 2017 (9-Bögen in beliebigen Ebenen). Glynn selbst nicht eingesehen.
- **Bhowmick–Roche-Newton**, Counting arcs in $\mathbb F_q^2$: höchstens $2^{(1+o(1))q}$ Bögen, höchstens $\binom{(1+o(1))q}{m}$ Bögen der Größe $m\in[q^{2/3+o(1)},q]$. Zitiert nach Mattheus–Van de Voorde, arXiv:2404.05305, Theorem 1.1 und der Bemerkung danach. Die Gültigkeit in allgemeinen affinen und projektiven Ebenen ist dort ausdrücklich nur für die erste Schranke gesagt; die zweite (für $m=q$ wäre das $2^{o(q)}$) steht dort für $\mathbb F_q^2$. Die Originalarbeit nicht eingesehen.
- **Tiefe Löcher.** Fan, arXiv:2610.31460, Theorem 1.1.1 (primitive Reed–Solomon-Codes, $k=2$: für ungerades $q$ genau $aX^2+\ell$ und $a/X+\ell$, für gerades $q$ die o-Polynome) und Lemma 1.2.1 (tiefe Löcher und MDS-Erweiterungen, nach Kaipa 2017). Stützt (U1).

Nicht gefunden: eine obere Schranke für die Zahl der Ovale oder $q$-Bögen in beliebigen projektiven Ebenen, oder ein Satz „$PG(2,q)$ hat die meisten Ovale“. Die Suche war eine Abfrage im arXiv-Index (alphaXiv), keine Literaturwache; Zeitschriften vor 1995 sind so kaum erfasst.

Aus dem Gedächtnis, nicht nachgeschlagen: Hall–Swift–Walker 1956 (Eindeutigkeit der Ebene der Ordnung 8); Segre (Ovale und $q$-Bögen in $PG(2,q)$, $q$ ungerade); dass der $\mathbb F_p$-Code einer Ebene der Ordnung $q$ für $p\nmid q$ trivial ist (Lemma T (c) beweist nur, was gebraucht wird: $p=2$, $q$ ungerade, Geraden außerhalb von $V$); dass alle Hyperovale von $PG(2,8)$ regulär sind (durch die Zählung 4480 bestätigt).

### 9. Rechnungen und Reproduktion

```sh
cd scripts/fernziel/staerke5_bz
sha256sum -c SHA256SUMS
./run_all.sh | diff -u output.txt -       # etwa 40 s auf einem Kern
```

- [`profil.c`](../../scripts/fernziel/staerke5_bz/profil.c): Tiefensuche über die sichtbaren Geraden (auslassen oder Punkt wählen), zählt $M_0,\dots,M_{q-1}$, die Viereckszahlen $F_2,G,H,\Psi,\Phi_a,\Phi_b$ direkt, Bögen je Paar, je Punkt und je Fahne, Berührbüschel als Cliquen. Liest die Ebene als Geradenliste und prüft sie beim Einlesen. Eigenes Programm.
- [`ueberdeckung.c`](../../scripts/fernziel/staerke5_bz/ueberdeckung.c): alle exakten Überdeckungen (tanzende Zeiger).
- [`bz.py`](../../scripts/fernziel/staerke5_bz/bz.py): Treiber; $PG(2,q)$ für $q=4,5,7,8,9,11,13,16$; Netze, Familien, verträgliche Paare, Lokalformen über Bitmasken.
- Ebenen und Lagenbahnen der Ordnung 9 und `boegen.c` kommen unverändert aus [`staerke5_ohne_e`](../../scripts/fernziel/staerke5_ohne_e/) (dort mit eigenen Prüfsummen).

**Kontrollen.** $M_8$ in allen 25 Lagenbahnen und $PG(2,9)$ stimmt mit Nr. 363 überein; `profil.c` und `boegen.c` liefern in jeder Lage dieselbe Bogenzahl (im Lauf geprüft). $PG(2,q)$, $q=7,9,11,13$: $N_{\rm Form}=2q^2(q-1)$, je Paar $2(q-1)$, je Punkt $2q(q-1)$, je Fahne $4(q-1)$; die Summe von $T$ über alle Fahnen ist $2(q-1)N_{\rm Form}$ (im Programm geprüft). Lemma G verbindet zwei getrennte Zählungen. $PG(2,7)$, $PG(2,9)$: genau zwei Familien. Jeder Abschnitt der Ausgabe endet mit „Fehler 0“.

**Was die Rechnung nicht prüft.** Dass `ebenen.py` die Hall-, die duale und die Hughes-Ebene liefert, steht wie in Nachtrag 224 auf der Bauart. Die Formel in Lemma G ist an 31 Lagen geprüft, für allgemeines $q$ steht sie auf dem Handbeweis. Lemma B, D und P für allgemeines $q$ sind Handbeweise; gerechnet sind nur die genannten $q$.

Lauf `STAERKE5-BZ`, 23.12.2026. Zielzelle $CA(q^5;5,q+2,q)$, hier Modellrechnung zur Stufenleiter (Nachtrag 224) für $q=7,8,9,11,13,16$, kein Suchlauf. Vollständige Aufzählung, deterministisch, kein Startwert. Python 3.13.18, gcc 13.3.0, Intel Xeon 2,10 GHz, 1 Thread. Zeitlimit: keine Einzelrechnung über 1 h; der längste Aufruf (Netze und Familien) läuft 23 s, der Gesamtlauf 38 s. Reproduktion: `run_all.sh` dreimal, byte-gleich (einmal durch den Gegenleser). Durchsatz: `profil.c` etwa $10^8$ Teilbögen je Sekunde (bei $q=13$ $7{,}4\cdot10^8$ Teilbögen bis $m=6$); `ueberdeckung.c` 738 478 Knoten in etwa 20 s. Kein Bestwert. Belegart: vollständige Aufzählung mit Kontrollen; Handbeweise C. Laut Auftrag kein Eintrag in RUN_LOG, STATUS, THEOREMS, FERNZIEL.

**Gegenlese bisher.** Ein frischer Agent derselben Modellfamilie hat die Beweise Schritt für Schritt gelesen und alle Rechnungen mit eigenen Programmen wiederholt, ohne `profil.c`, `ueberdeckung.c` und die Funktionen von `bz.py` ([`gegenlese/`](../../scripts/fernziel/staerke5_bz/gegenlese/), `run.sh` etwa 18 s, [Ausgabe](../../scripts/fernziel/staerke5_bz/gegenlese/output.txt); `run_alle.sh` alle 12 285 Lagen der Ordnung 9 einzeln, etwa 4 min mit 4 Prozessen, [Ausgabe](../../scripts/fernziel/staerke5_bz/gegenlese/alle_lagen_output.txt)). $PG(2,q)$ ist dort neu gebaut, die Netze von $PG(2,8)$ sind als Cliquen gesucht statt als exakte Überdeckungen.

- **Zahlen:** keine Abweichung. Bestätigt sind 4480 Bögen und 70 je Paar, 5950 Netze, 10 Familien (genau die aus Lemma P), das eine verträgliche Paar ($x^2$, $1/x$), die Viereckszahlen und $M_5$ bis $M_8$ in allen 31 Lagen, die Zeilen zu Paaren, Punkten, Fahnen und Büscheln in allen 25 Lagenbahnen, sechs Berührbüschel je Fahne für $q=5$ bis 13. Über alle Lagen einzeln: 78 / 12 190 / 0 und 8055 / 3600 / 360.
- **Eingearbeitete Korrekturen:** Die Injektivität in Lemma T (c) war mit Lemma D begründet, das trägt nur für kleine $j$; jetzt folgt sie aus (b). In Lemma G (c) fehlte der Satz, warum der Abzugsterm gleich $\Psi$ ist. (U1) hatte „tiefe Löcher“ auch für Lagen ohne Bogen gesagt; dort sind die tiefen Löcher andere Wörter. Mehrere Formulierungen waren stärker als belegt und sind zurückgenommen: „Doppelzählungen scheiden aus“, „einzige Fassung ohne Parität“, „(PU3) nur als Mittelung“, die Übertragung von Glynns Satz auf Lagen, die Container-Schranke für allgemeine Ebenen, der Tabellenkopf in §5.
- **Nebenbefunde des Gegenlesers:** In Ordnung 9 haben 240 der 12 285 nicht desarguesschen Lagen keinen Bogen der Form. Die Schranke „zwei Fortsetzungen“ aus Lemma D (b) wird in keinem gerechneten Fall angenommen, das Maximum ist 1.
- **Nicht geprüft hat er:** `profil.c`, `ueberdeckung.c` und `bz.py` Zeile für Zeile; die Identität der Ebenen aus `ebenen.py`; die Literatur außer den drei arXiv-Quellen; §7 und Teil 2 nur gelesen.

Das ist eigenfamiliär und ersetzt keine Gegenlese durch Dot, Sol oder Gemini.

## Teil 2 · Was sich ergibt (Vorschläge, nicht ausgeführt)

1. **Gegenlese.** Lemma P, T, D, B sind kurz. Lemma G (b), (c) ist Ein- und Ausschluss mit vielen Fällen und nur durch die Rechnung an 31 Lagen abgesichert; eine Fremdgegenlese sollte dort ansetzen. Satz 8 lässt sich mit einem zweiten Programm in Minuten wiederholen.
2. **Wo die Daten hinzeigen.** In allen gerechneten Lagen scheitert die Lokalform entweder an der Menge (nicht desarguessch: Paare ohne Bogen, kein Netz) oder, wo die Menge reicht ($PG(2,8)$), an Familienstruktur und Kreuzbedingung. Die Aussage, die beide Fälle fasst, ist (D3) selbst: höchstens zwei paarweise verträgliche Familien je Lage. Einen Beweisansatz dafür habe ich nicht. Die schwächste gemeinsame Beobachtung in nicht desarguesschen Lagen ist **(N0): kein Netz von Bögen der Form.** (N0) impliziert, dass keine nicht desarguessche Ebene Ableitung einer Fastebene ist (eine Familie enthält Netze), also (M′). Sie ist damit mindestens so schwer wie die Miquel-Vermutung und kein Zwischenziel. Sie handelt aber nur von zwei Netzen ($Z$ und einer Schicht) statt von $q$ und ist in jeder Lage mit einem Paar ohne Bogen trivial erfüllt, also in allen bisher gerechneten.
3. **Familienzählung in $PG(2,16)$.** Dort gibt es außer den 18 regulären Familien die Lunelli–Sce-Hyperovale. Die Frage, ob drei paarweise verträgliche Familien existieren, ist endlich; mit `ueberdeckung.c` vermutlich nicht direkt (mindestens 69 120 Bögen), über die Typen der Familien aber vielleicht. Das wäre der erste Test von (D3) in einer Lage mit vielen Familien.
4. **Literaturwache zu (U2).** Obere Schranken für die Zahl der Ovale oder $q$-Bögen in beliebigen Ebenen; Charakterisierungen von $PG(2,q)$ durch die Zahl der Ovale. Meine Suche war flach.
5. **Lemma G als Messgröße.** $F_2-G$ ist in jeder Ebene in Sekunden zählbar (Vierecke) und trennt in Ordnung 9 die Lagenbahnen. Ob $M_6$ oder $M_7$ mit $N_{\rm Form}$ in Ordnung 25, 27 zusammenhängt, ist offen; in Ordnung 9 ist der Zusammenhang eher gegenläufig.

## Credit

Lokalform, Stufenleiter und die Aussagen (BZ), (BZ3), (PU3), (D3): Fable (Nachtrag 224), auf Sol (Nr. 360) und Opus (Nr. 362). Die Angabe, dass die Qvist–Martin-Zählung je Bogen ab $q=9$ versagt: Gemini (Nachtrag 208). Glynns Formel, die Container-Schranke und die Klassifikation der tiefen Löcher sind Literatur (§8). Hier neu (Fable): Lemma P und die Paritätsschranke, Satz 8 mit der Zählung der Netze und Familien, Lemma T, D, G, B, die Stufe (SF), die Profile $M_m$ und die Befunde zu Paaren, Fahnen und Punkten in Ordnung 9.

## HANDOVER

```text
branch: claude/upbeat-bell-y5nb5t (von main 160a1ef)
commit: siehe PR
target: CA(q^5;5,q+2,q), q ungerade: Zaehlschranke (BZ)/(BZ3)/(PU3) fuer Boegen der Form; Theorie und Modellrechnung, kein Suchlauf
ergebnis: (BZ), (BZ3), (PU3) weder bewiesen noch widerlegt; kein Beweisansatz. Negativbefund:
  Lemma P: q gerade >= 8, PG(2,q): >= (q+2)q^2(q-1) Boegen je Lage, >= (q+2)(q-1) je Paar -> Beweis muss q ungerade benutzen.
  Lemma T: Qvist-Paritaet gilt fuer jede Transversale. Lemma D: Abstandsluecke, <= 2 Fortsetzungen.
  Lemma G: M_1..M_5 universell, 6 M_6 = U(q) + 2 F2 - 2 G. Ordnung 9: M_7 > M_7(PG) in 12190 von 12285 Lagen, M_8 < M_8(PG) in allen.
  Ordnung 9 lokal: Paar 48 (verlangt 24), Fahne 96 (48), Punkt 432 (216); je Lage <= 1080 (1944).
  Satz 8: PG(2,8) 4480 Boegen, 5950 Netze, 10 Familien, 1 vertraegliches Paar, keine Lokalform.
live_record: keiner
run_log (letzte 3, unveraendert): STAERKE5-HALL25 | LEMMA-Z-ZWEIG-B | STAERKE5-OHNE-E
gate_status: verifiers SHA 3/3, test_verifiers 23/23, git diff main -- verifiers/ leer; run_all.sh "Fehler 0" in allen 5 Abschnitten;
  Gegenlese (eigenfamiliaer, eigene Programme): 0 Abweichungen
files: 16 neu (1 Bericht, 6 unter scripts/fernziel/staerke5_bz/, 9 unter gegenlese/) / 1 geaendert (docs/ANSAETZE.md, Zeile STAERKE5) /
  geschuetzte Pfade leer
deviations: THEOREMS, RUN_LOG, STATUS, FERNZIEL laut Auftrag nicht geaendert (weicht von AGENTS.md §2 ab); kein Beweis einer der drei
  Aussagen; Ordnung 25/27 nicht gerechnet; Literatur nur eine arXiv-Abfrage; Budget: Erstlaeufe und Vorlaeufe zusammen unter 10 min
  Rechenzeit, run_all.sh 38 s, Repro 3x bytegleich, Gegenlese run.sh 18 s und run_alle.sh 4 min
unverified: Lemma P, T, D, G, B (Handbeweis C, nur eigenfamiliaer gegengelesen); Negativbefund §7 und "(BZ3) wahr, nicht angreifbar"
  (Einschaetzung); Glynn, Bhowmick-Roche-Newton, Hall-Swift-Walker, Bruck, Segre (Literatur, teils nur aus Sekundaerquelle);
  Namen der Ebenen (Bauart); Familienzaehlung fuer gerades q >= 16 nicht gerechnet
repro: cd scripts/fernziel/staerke5_bz && sha256sum -c SHA256SUMS && ./run_all.sh | diff -u output.txt -
sha256 (output.txt): 8473f0a72cd4d9276af08d80dbe446633a7c5be43d674a6fea0f9016ae9674ce
decision_question: Was zuerst?
  A: Fremdgegenlese von Lemma G (c), Lemma B und Satz 8 (Dot/Sol); keine Formel, kein Tabellenwert.
  B: Familienzaehlung in PG(2,16) (mindestens 69120 Boegen, 18 regulaere Familien, dazu Lunelli-Sce); Vorhersage: hoechstens zwei
     paarweise vertraegliche Familien; kein Tabellenwert.
  C: Literaturwache: obere Schranken fuer die Zahl der Ovale oder q-Boegen in beliebigen Ebenen; kein Tabellenwert.
```
