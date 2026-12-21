# R4: Wie nah kommt man der nichtlinearen MDS-Vermutung im Inneren?

20.12.2026 · MDS-MOONSHOT · Fable (Claude-App, erweitertes Denken) · Basis `bbadf42` · Handbeweise, **nicht gegengelesen (C)**. Kontrollen gerechnet (§3.9). Literaturangaben sind als gelesen, zweite Hand oder Gedächtnis markiert (§3.10).

| Ergebnis | Belegart | Bereich |
|---|---|---|
| **Satz A.** Hat ein $OA(q^4;4,q+2,q)$ einen desarguesschen Zweierschnitt, so gibt es einen Widerspruch. | bewiesen (§3.2), benutzt Segres Satz | $q$ ungerade |
| **Folgerung.** Kein $OA(9^4;4,11,9)$, also $CAN(4,11,9)\ge 6562$. Neue Beweise für $q=5,7$. | bewiesen relativ zu Steinke 1992 (zweite Hand) | $(4,11,9)$, $(4,9,7)$, $(4,7,5)$ |
| **Satz A⁺.** $CAN(4,q+2,q)\ge q^4+q$, z. B. $6570$ für $q=9$ und $2408$ für $q=7$. | bewiesen (§3.5), gleiche Voraussetzung | $q$ ungerade, Laguerre-Ebenen der Ordnung $q$ miquelsch |
| **Satz A′.** Dieselbe Abzählung für $t\ge5$ mit Netzen der Defizienz $t-3$. | bewiesen unter (D′) und (S) (§3.4) | $t=5$: alle ungeraden $q\ge7$ |
| **Lemma T.** In jedem $(q+1,q^{q-2},4)_q$-Code lässt die Paarung der nächsten Codewörter genau 0 oder 2 Koordinaten frei ($q$ ungerade) bzw. 1 oder alle ($q$ gerade). | bewiesen (§3.6), an fünf Alphabeten gerechnet | jedes Alphabet, auch ohne Körper |
| Struktur eines hypothetischen $(q+2,q^{q-2},5)_q$-Codes: fast-Steiner-Tripelsysteme mit Kreisen als Rest, lateinische Hüllen, erste und zweite Momente. | bewiesen unter der Existenzannahme (§3.7) | $q$ ungerade |
| Füllgrad: Die beiden Kanten $t=4$ und $t=q-2$ sind fast starr, die Mitte nicht. | bewiesen (§3.1) | $3\le t\le q-1$ |

Die wichtigste Zeile ist die zweite. Sie widerspricht der Angabe im Gemini-Bericht, $(4,11,9)$ sei offen. Entweder ist der Fall mit diesem Dokument erledigt, oder er war Fachleuten für Laguerre-Ebenen schon klar und steht nur nicht in der MDS-Literatur. Beides habe ich nicht entschieden. Vor jeder Verwendung braucht es eine Gegenlese und einen Blick in Steinkes Originalarbeit (§4, Auftrag 1).

## 1. Einschätzung

- **Die Hürde ist fehlende Starrheit.** An den bewiesenen Rändern $t=3$ und $t=q-1$ bildet die Umgebung eines Worts ein perfektes Design, und ein Paritätsargument genügt (Bush, Bespalov). Direkt daneben, bei $t=4$ und $t=q-2$, fehlt genau ein Schritt. Dort entsteht eine fast-Steiner-Struktur, die für $q\ge7$ lokal realisierbar ist (Steiner-Tripelsysteme, 1-Faktorisierungen, Room-Quadrate existieren). In der Mitte des Streifens ist die lokale Struktur nur halb gefüllt (§3.1).
- **An der unteren Kante gibt es einen Ersatz für die Linearität:** Segres Satz, angewandt auf einen zweidimensionalen Schnitt. Er braucht nur, dass eine einzige affine Ebene, die im Code steckt, desarguessch ist. Linearität des Codes braucht er nicht. Damit fällt $t=4$ überall dort, wo die Laguerre-Ebenen der Ordnung $q$ klassifiziert sind ($q=5,7,9$), und bedingt für Primzahlen.
- **Ein unbedingter Beweis für alle $q$ ist schon bei $t=4$ nicht in Sicht.** Ein Gegenbeispiel verlangte $q(q+2)$ nicht-miquelsche Laguerre-Ebenen ungerader Ordnung. Keine einzige ist bekannt. Ein Beweis müsste aber exotische Ebenen ausschließen oder ohne Segre auskommen. Für Primzahlen $q\ge11$ folgt $t=4$ aus der Vermutung, dass Ebenen von Primzahlordnung desarguessch sind.
- **Realistisch erreichbar:** $(4,11,9)$ abschließen (Gegenlese). $(5,11,9)$ mit einer kleinen Rechnung über Bögen in den vier Ebenen der Ordnung 9. Eine Strukturtheorie an der oberen Kante $t=q-2$. Quantitativ: $\Delta(4,q+2,q)\ge q$ statt $\ge1$.
- **Nicht realistisch:** die Mitte des Streifens ($t\approx q/2$) und $t=6,7$ bei $q=9$. Dort greift weder Segre (vollständige 8-Bögen in $PG(2,9)$) noch ein Fast-Steiner-Argument.

## 2. Ansätze, nach Aussicht geordnet

### A1. Segre-Abzählung über einen desarguesschen Schnitt (untere Kante)

- **Idee.** Verkürze $t-2$ Spalten. Übrig bleibt ein Netz, bei $t=4$ eine affine Ebene der Ordnung $q$ ohne eine Parallelklasse. Zeilen, die in genau einer verkürzten Spalte abweichen, sind Bögen in dieser Ebene. Ist sie desarguessch, liegen die Bögen auf Kegelschnitten durch einen festen Punkt mit vorgegebener Tangente. Davon gibt es $(t-3)(q-1)q^2$. Der Code hätte $(t-2)(q-1)q^2$ solche Zeilen.
- **Warum das die Barrieren umgeht.** Es braucht keine Linearformen und keine Dualität. Die Körperstruktur kommt allein aus der Ebene, nicht aus dem Code. Die Abzählung sieht Tripel von Zeilen, also mehr als Delsartes LP.
- **Stand.** Satz A, A′, A⁺ (§3.2–3.5).
- **Erste Schritte.** Gegenlese. Steinke 1992 im Original. Rechnung für $(5,11,9)$ (Auftrag 2). Für $q=11,13$: Die Aussage ist bedingt auf die Eindeutigkeit der Ebene dieser Ordnung.
- **Hauptrisiko.** Für Primzahlpotenzen mit vielen Ebenen ($q=25,27,49$) hilft der Satz nur, wenn man Ovale in nicht-desarguesschen Ebenen zählen kann. Das ist nur für Ordnung 9 getan.

### A2. Exakte Schichten (CA-Seite, Stabilität)

- **Idee.** Ein $CA(q^t+\Delta;t,q+2,q)$ mit $\Delta<q$ hat in jeder Spalte mindestens $q-\Delta$ Symbole, deren Schicht ein exaktes $OA(q^{t-1};t-1,q+1,q)$ ist. Zwei exakte Schichten in verschiedenen Spalten erzwingen dieselbe Segre-Abzählung, nur mit Zeilen statt Abständen.
- **Stand.** Satz A⁺: $\Delta(4,q+2,q)\ge q$ unter der Miquel-Voraussetzung. Zwei Spalten mit exaktem Symbol kosten schon $(q-1)q^2$.
- **Erste Schritte.** Löschbarkeit bei $(3,q+1,q)$: Enthält jedes $CA(q^3+c;3,q+1,q)$ mit kleinem $c$ eine Laguerre-Ebene? Das ist die Phantomfrage aus Nr. 286–307, nur bei $t=3$. Eine positive Antwort für $c<c_0$ höbe die Schranke von $q$ in Richtung $\min\{c_0q,(q-1)q^2\}$.
- **Hauptrisiko.** Ohne exakte Schicht gibt es keine Ebene und keinen Segre. Über $q$ hinaus hängt alles an der Löschbarkeit.

### A3. Momentenmethode an der oberen Kante $t=q-2$

- **Idee.** Ein $(q+2,q^{q-2},5)$-Code korrigiert zwei Fehler mit Packungsdichte $\tfrac12(1+\tfrac1q-\dots)$. Die ersten und zweiten Momente der äußeren Verteilung sind durch die MDS-Eigenschaft festgelegt. Zusammen mit Ganzzahligkeit und Parität erzwingen sie Struktur.
- **Warum das die Barrieren umgeht.** Bespalovs Schritt bei $t=q-1$ ist genau dies: Das Mittel einer Paarungszahl erreicht ihr Maximum $n/2$. Eine Stufe tiefer erreicht das Mittel das Maximum nicht mehr, aber das zweite Moment legt die Verteilung trotzdem fest (Lemma T).
- **Stand.** Lemma T, lateinische Hülle, Kreisstruktur der Restgraphen, Momente (§3.6, §3.7). Kein Widerspruch für $q\ge7$. Für $q=5$ entsteht er aus einer Bedingung modulo 3.
- **Erste Schritte.** Der „duale Satz A“ (Vermutung V1, §3.8). Prüfen, ob die abgeleiteten Axiome für $q=7$ schon in beschränktem Radius unerfüllbar sind (SAT auf der Struktur, nicht auf dem Code).
- **Hauptrisiko.** Es fehlt das Gegenstück zu Segre. Die Struktur könnte bis zu den dritten Momenten widerspruchsfrei sein. Dritte Momente sind durch MDS nicht mehr festgelegt.

### A4. Eindeutigkeit bei $k=q+1$ erzwingt Nichtexistenz bei $k=q+2$

- **Idee.** Kokkala–Krotov–Östergård schließen bei $q=5,7$ so (nach dem Gemini-Bericht): Alle Schnitte sind linear, also ist der Code linear, also greift Ball. Satz A zeigt, dass man viel weniger braucht: einen desarguesschen Zweierschnitt.
- **Bedingte Sätze dieser Art.** „Aus (X) folgt die Vermutung bei $t$“ mit (X) = Ebenen der Ordnung $q$ desarguessch ($t=4,5$), oder (X) = Laguerre-Ebenen der Ordnung $q$ miquelsch ($t=4$), oder (X) = Laguerre-Fastebenen der Ordnung $q$ einbettbar ($t=5$).
- **Hauptrisiko.** (X) ist für $q\ge11$ selbst ein altes offenes Problem.

### A5. Vorzeichen als Schatten des Tangentenlemmas (Idee, ungeprüft)

- **Idee.** Segres Tangentenlemma ist eine Produktformel in $\mathbb F_q^\times$ und folgt aus Wilson. Ihr Bild unter dem quadratischen Charakter ist eine Aussage über Vorzeichen von Permutationen (Zolotarev). Vorzeichen von Permutationen gibt es in jedem MDS-Code: Jede Gerade (eine Zeilenmenge mit $t-1$ festen Spalten) liefert zwischen je zwei freien Spalten eine Bijektion der Alphabete. Quotienten solcher Vorzeichen sind Invarianten.
- **Warum das die Barrieren umgehen könnte.** Delsartes LP sieht keine Vorzeichen. Paritäten lateinischer Quadrate hängen von $q$ modulo 4 ab (aus dem Gedächtnis). Ob Bruen–Silvermans Bedingung $4\mid q$ so entsteht, habe ich nicht geprüft.
- **Erste Schritte.** Den Vorzeichen-Kozykel an Reed–Solomon und an den nichtlinearen Codes für $q=8$ ausrechnen. Prüfen, ob er an einem verlängerten RS-Code eine Identität erfüllt, die bei Länge $q+2$ kippt.
- **Hauptrisiko.** Die Identität könnte nur die Charakter-Hälfte von Segre sehen und für $k=q+2$ nichts verbieten.

### A6. LP- und SDP-Hierarchien

- **Einschätzung.** Die zweiten Momente der äußeren Verteilung sind die Information, die über Delsartes LP hinaus billig zu haben ist. Sie reichen genau an den beiden Kanten. Eine Drei-Punkt-SDP sähe Tripel. Satz A benutzt Tripel, aber zusammen mit einer Klassifikation (Segre), die keine SDP kennt. Für die Mitte erwarte ich Blindheit. Für $(4,11,9)$ ist die Rechnung nach Satz A überflüssig.

### A7. Was scheitern muss

1. **Parität und Teilbarkeit an einem einzelnen Wort** (Bush, Bespalov, Bruen–Silverman). Für $q\ge7$ sind die lokalen Bedingungen an beiden Kanten erfüllbar: Mittel und zweites Moment der Restgröße sind mit ganzzahligen Verteilungen verträglich (§3.7). Der einzige Widerspruch dieser Art ist $q=5$.
2. **Jede Methode, die nur die innere Abstandsverteilung benutzt.** Sie ist für MDS-Codes eindeutig und zulässig. Das ist die bekannte LP-Blindheit.
3. **Reduktion des Inneren auf die Ränder durch Verkürzen und Punktieren.** Verkürzen führt von $(t,k)$ nach $(t-1,k-1)$, Punktieren nach $(t,k-1)$. Keine Folge dieser Schritte bleibt auf $k=q+2$. Die Randbeweise sind Paritätsargumente bei Füllgrad 1 und haben bei Füllgrad $<1$ keinen Hebel.
4. **Ein Beweis für $t=4$, der nur Laguerre-Axiome benutzt,** müsste zeigen, dass keine Laguerre-Ebene ungerader Ordnung eine zweite, disjunkte Kreisfamilie über derselben abgeleiteten Ebene trägt. Dafür gibt es außerhalb der desarguesschen Ebene kein Werkzeug.

## 3. Was ausgearbeitet ist

Durchweg: $C\subseteq[q]^n$ ist ein $(n,q^t,d)_q$-MDS-Code mit $n=q+2$ und $d=q-t+3$, gleichwertig ein $OA(q^t;t,q+2,q)$. Je $t$ Spalten bestimmen das Codewort, zwei Codewörter stimmen an höchstens $t-1$ Stellen überein. Für ein Wort $x$ und ein Codewort $c$ sei $D_x(c)=\{i:c_i\ne x_i\}$. Ein hochgestelltes $(a)$ oder $(ab)$ heißt: diese Spalten gestrichen.

### 3.1 Füllgrad: zwei starre Kanten, weiche Mitte (bewiesen)

**Lemma F.** Seien $c_0\in C$, $i\ne j$ zwei Spalten, $\alpha\ne c_{0,i}$, $\beta\ne c_{0,j}$ und $P=[n]\setminus\{i,j\}$, also $|P|=q$. Sei $\mathcal R_{\alpha\beta}$ die Familie der $(t-1)$-Mengen $R\subseteq P$, zu denen es ein Codewort mit $c_i=\alpha$, $c_j=\beta$ und $c|_R=c_0|_R$ gibt.

1. Zwei Mengen aus $\mathcal R_{\alpha\beta}$ schneiden sich in höchstens $t-3$ Punkten. Ihre Komplemente in $P$ haben $d-2$ Punkte und schneiden sich in höchstens $d-4$.
2. Im Mittel über $(\alpha,\beta)$ gilt $|\mathcal R_{\alpha\beta}|=\binom q{t-1}/(q-1)$.
3. Die Packungsschranken sind $\binom q{t-2}/(t-1)$ und $\binom q{d-3}/(d-2)$. Das Mittel aus 2 beträgt davon den Anteil $(q+2-t)/(q-1)$ bzw. $t/(q-1)$.

*Beweis.* (1) Zwei verschiedene solche Codewörter stimmen auf $\{i,j\}\cup(R\cap R')$ überein, also $2+|R\cap R'|\le t-1$. Dasselbe Codewort für $R\ne R'$ stimmte mit $c_0$ auf $R\cup R'$ überein, das sind mindestens $t$ Stellen. (2) Zu festem $R$ gibt es außer $c_0$ genau $q-1$ Codewörter, die auf $R$ mit $c_0$ übereinstimmen. Sie weichen außerhalb von $R$ überall von $c_0$ und paarweise voneinander ab. Jedes $\alpha$ kommt also genau einmal vor. Summe über $R$ und Division durch $(q-1)^2$. (3) Jede $(t-2)$-Menge liegt in höchstens einem $R$, jede $(d-3)$-Menge in höchstens einem Komplement. $\square$

Der **Füllgrad** $\varphi(t)=\max\{q+2-t,\ t\}/(q-1)$ ist also

| $t$ | 3 | 4 | Mitte $\approx q/2$ | $q-2$ | $q-1$ |
|---|---|---|---|---|---|
| $\varphi$ | 1 | $1-\frac1{q-1}$ | $\approx\frac12$ | $1-\frac1{q-1}$ | 1 |

**Folgerung (Bush und Bespalov in einer Zeile).** Bei $\varphi=1$ erreicht das Mittel die Schranke, also ist jede Familie perfekt. Für $t=3$ ist $\mathcal R_{\alpha\beta}$ ein perfektes Matching von $P$, für $t=q-1$ sind es die Komplemente. Ein perfektes Matching von $q$ Punkten verlangt gerades $q$. Das sind die beiden bekannten Randbeweise.

Bei $t=4$ und $t=q-2$ sind die Familien partielle Steiner-Tripelsysteme auf $q$ Punkten mit im Mittel $q(q-2)/6$ Tripeln von höchstens $q(q-1)/6$. Der Rest (die nicht überdeckten Paare) hat im Mittel genau $q/2$ Kanten. In der Mitte ist die Familie halb leer.

### 3.2 Satz A (bewiesen, benutzt Segres Satz)

Sei $t=4$, also $C$ ein $(q+2,q^4,q-1)_q$-Code. Wähle zwei Spalten, hier 1 und 2, Symbole $a,b$, und setze $P=\{3,\dots,q+2\}$, $N=\{c\in C:c_1=a,\ c_2=b\}$. Dann $|N|=q^2$.

Die Inzidenzstruktur $\mathfrak A_{ab}$ habe die Punkte $P\times[q]$ und als Geraden die Graphen $\{(p,w_p):p\in P\}$ der $w\in N$ sowie die $q$ Senkrechten $\{p\}\times[q]$. Zwei Punkte mit verschiedenem $p$ liegen auf genau einem Graphen (Stärke 4 mit den Spalten 1, 2). Also ist $\mathfrak A_{ab}$ eine affine Ebene der Ordnung $q$.

**Satz A.** Sei $q\ge5$ ungerade. Ist $\mathfrak A_{ab}$ für ein Spaltenpaar und ein Symbolpaar desarguessch, so existiert $C$ nicht.

*Beweis.* Die Kollineationsgruppe von $AG(2,q)$ ist transitiv auf den Parallelklassen. Es gibt also Bijektionen $P\to\mathbb F_q$ und, je Spalte, $[q]\to\mathbb F_q$, unter denen die Senkrechten die Geraden $x=\text{const}$ werden und $N$ genau die Menge aller Funktionen $x\mapsto mx+k$.

Sei $c\in C$ mit $c_1=a$, $c_2\ne b$, und $f_c:\mathbb F_q\to\mathbb F_q$ seine Einschränkung auf $P$. Ein $w\in N$ stimmt mit $c$ in Spalte 1 überein und in Spalte 2 nicht, also auf $P$ an höchstens zwei Stellen. Der Graph von $f_c$ enthält somit keine drei kollinearen Punkte. Zusammen mit dem Fernpunkt $V$ der Senkrechten ist er ein $(q+1)$-Bogen in $PG(2,q)$: Jede Senkrechte trifft ihn in $V$ und einem Graphpunkt, die Ferngerade nur in $V$. Nach Segre ist er ein Kegelschnitt. Er geht durch $V$ und berührt dort die Ferngerade. Also $f_c(x)=ux^2+vx+w$ mit $u\ne0$.

Dasselbe gilt für jedes $c$ mit $c_1\ne a$, $c_2=b$. Von beiden Sorten gibt es je $(q-1)q^2$ Codewörter, zusammen $2(q-1)q^2$. Es gibt nur $(q-1)q^2$ Parabeln. Zwei verschiedene Codewörter haben also dieselbe Einschränkung auf $P$ und stimmen an $q\ge5$ Stellen überein. Erlaubt sind höchstens drei. $\square$

Die Abzählung ist scharf: Für den RS-Code der Länge $q+1$ hat das Netz eine Klasse weniger, es gibt eine zweite zulässige Tangente, und beide Seiten sind gleich (§3.9, Teil 2).

### 3.3 Folgerungen aus Satz A

Ein $OA(q^3;3,q+1,q)$ ist dasselbe wie eine endliche Laguerre-Ebene der Ordnung $q$: Punkte sind die Paare (Spalte, Symbol), Erzeugende die Spalten, Kreise die Zeilen. Das Berühraxiom folgt durch Abzählen. Die einfache Verkürzung $C_1^a=\{c:c_1=a\}$ eines $(q+2,q^4,q-1)$-Codes ist eine solche Ebene, und $\mathfrak A_{ab}$ ist ihre abgeleitete affine Ebene im Punkt $(2,b)$. Die miquelsche Laguerre-Ebene (Polynome vom Grad $\le2$ auf $\mathbb F_q\cup\{\infty\}$) hat nur desarguessche Ableitungen.

**Korollar A1 (bewiesen relativ zu den genannten Klassifikationen).** Für $q\in\{5,7,9\}$ gibt es kein $OA(q^4;4,q+2,q)$.
- $q=5,7$: Jede affine Ebene dieser Ordnung ist desarguessch.
- $q=9$: Die Laguerre-Ebene der Ordnung 9 ist eindeutig, also miquelsch (Steinke 1992; die Aussage stützt sich auf die Rechnerklassifikation der Ebenen der Ordnung 9 und ihrer Ovale).

Insbesondere $CAN(4,11,9)\ge6562$. Für $q=5,7$ ist das bekannt (Bespalov bzw. Kokkala–Krotov–Östergård), der Beweis hier kommt ohne Codeklassifikation aus.

**Korollar A2 (bedingter Satz).** Sei $q$ ungerade. Jede der folgenden Annahmen schließt ein $OA(q^4;4,q+2,q)$ aus:
1. Jede affine Ebene der Ordnung $q$ ist desarguessch (vermutet für Primzahlen).
2. Jede Laguerre-Ebene der Ordnung $q$ ist miquelsch (vermutet für alle ungeraden $q$; keine andere ist bekannt).

Unter jeder der beiden gilt durch Verkürzen $k\le q+t-3$ für alle $t\ge4$ statt Bushs $k\le q+t-2$.

**Korollar A3 (Kontraposition).** Ein Gegenbeispiel zur Vermutung bei $t=4$ und ungeradem $q$ enthält $q(q+2)$ Laguerre-Ebenen der Ordnung $q$, von denen keine in den beteiligten Punkten eine desarguessche Ableitung hat. Sie sind also nicht miquelsch. Nach Chen–Kaerlein hat eine nicht-miquelsche Laguerre-Ebene ungerader Ordnung überhaupt keine desarguessche Ableitung.

### 3.4 Satz A′ für $t\ge5$ (bewiesen unter den Annahmen (D′) und (S))

Sei $4\le t\le q-1$ und $C$ ein $(q+2,q^t,q-t+3)_q$-Code. Wähle eine Menge $S$ von $t-2$ Spalten mit Symbolen $a_s$, setze $P=[n]\setminus S$, also $|P|=q+4-t$, und $N=\{c:c_s=a_s\ \forall s\in S\}$. Auf $P$ bildet $N$ ein Netz vom Grad $q+4-t$, Defizienz $t-3$.

- **(D′)** Es gibt eine Injektion $P\to\mathbb F_q$ und Bijektionen der Alphabete auf $\mathbb F_q$, unter denen $N$ genau aus den Einschränkungen aller $x\mapsto mx+k$ besteht. (Das Netz liegt in $AG(2,q)$.)
- **(S)** Jeder $(q+5-t)$-Bogen in $PG(2,q)$ liegt auf einem Kegelschnitt.

**Satz A′.** Sei $q$ ungerade. Unter (D′) und (S) existiert $C$ nicht.

*Beweis.* Für $r\in S$ heiße $c$ vom Typ $r$, wenn $c_s=a_s$ für $s\ne r$ und $c_r\ne a_r$. Je Typ gibt es $(q-1)q^2$ Codewörter. Ein solches $c$ stimmt mit $w\in N$ auf $S\setminus\{r\}$ überein, also auf $P$ an höchstens $(t-1)-(t-3)=2$ Stellen. Sein Graph über $P$ ist mit $V$ ein $(q+5-t)$-Bogen, nach (S) auf einem Kegelschnitt $K_c$, der wegen $q+5-t\ge5$ eindeutig ist. Die Tangente an $K_c$ in $V$ ist eine Gerade durch $V$, die keinen Graphpunkt trägt: die Ferngerade oder eine der $t-4$ Senkrechten über $\mathbb F_q\setminus P$. Das sind $t-3$ Möglichkeiten, je $(q-1)q^2$ Kegelschnitte. $K_c$ bestimmt $c|_P$, denn jede Senkrechte über $P$ trifft $K_c$ außer in $V$ genau einmal. Es gibt $(t-2)(q-1)q^2$ Codewörter der $t-2$ Typen. Zwei von ihnen stimmen also auf $P$ überein, dazu auf mindestens $t-4$ Spalten von $S$, zusammen an mindestens $q\ge t$ Stellen. $\square$

**Wann gelten die Annahmen?**
- (S) gilt für $t=4$ (Segre) und für $t=5$ (jeder $q$-Bogen liegt für ungerades $q$ auf einem Kegelschnitt, Segre). Für $t=6$ gilt (S) genau dann, wenn es keine vollständigen $(q-1)$-Bögen gibt, nach meiner Erinnerung für ungerades $q\ge17$, nicht für $q\in\{7,9,11,13\}$. Allgemein genügt $q+5-t>m'(2,q)$; bekannt ist $m'(2,q)\le q-\sqrt q/4+25/16$ und für Primzahlen $m'(2,q)\le44q/45+8/9$ (Thas, Voloch; aus dem Gedächtnis).
- (D′) verlangt bei $t\ge5$ zweierlei. Erstens liegt das Netz nach Bruck in genau einer affinen Ebene, sobald $q>\tfrac12\delta^4+\delta^3+\delta^2+\tfrac32\delta$ mit $\delta=t-4$ (für $t=5$: $q>4$). Zweitens muss diese Ebene desarguessch sein.

**Korollar A′ (bedingt).** Ist jede affine Ebene der Primzahlordnung $p\ge7$ desarguessch, so gibt es kein $OA(p^t;t,p+2,p)$ für $t\in\{4,5\}$, und für weitere $t$, solange Brucks Schranke und (S) gelten (Größenordnung $t\lesssim p^{1/4}$).

**Zu $(5,11,9)$ (Beweisskizze, Rechnung fehlt).** Die dreifachen Verkürzungen eines $(11,9^5,7)_9$-Codes sind Netze vom Grad 8 und liegen in je genau einer affinen Ebene der Ordnung 9 (Bruck; es gibt vier projektive Ebenen dieser Ordnung). Nach Satz A′ ist keine davon desarguessch. In einer beliebigen projektiven Ebene $\Pi$ gilt dieselbe Abzählung mit Bögen statt Kegelschnitten: Der Code liefert $3\cdot8\cdot81=1944$ verschiedene 9-Bögen durch einen Punkt $V$, deren Tangenten in $V$ genau zwei feste Geraden sind. In $PG(2,9)$ gibt es davon $2\cdot648=1296$. Gibt es in den drei nicht-desarguesschen Ebenen der Ordnung 9 zu keinem Punkt und Geradenpaar 1944 solche Bögen, ist $(5,11,9)$ erledigt. Das ist Auftrag 2.

### 3.5 Satz A⁺: quantitativ (bewiesen unter derselben Voraussetzung)

**Satz A⁺.** Sei $q\ge5$ ungerade, und jede Laguerre-Ebene der Ordnung $q$ habe desarguessche Ableitungen (wahr für $q=5,7,9$). Dann gilt für jedes $CA(N;4,q+2,q)$:

$$N\ge q^4+q.$$

Hat das Array in zwei verschiedenen Spalten je ein Symbol, das genau $q^3$-mal vorkommt, so gilt sogar $N\ge q^4+(q-1)q^2$.

*Beweis.* Ein Symbol heiße exakt in seiner Spalte, wenn es genau $q^3$-mal vorkommt. Die Zeilen mit diesem Symbol bilden dann auf den übrigen $q+1$ Spalten ein $OA(q^3;3,q+1,q)$, eine Laguerre-Ebene.

Seien $a$ exakt in Spalte 1 und $b$ exakt in Spalte 2, $G$ und $G'$ die beiden Schichten, $N=G\cap G'$ die Zeilen mit $(a,b)$. Die Ebene $\mathfrak A_{ab}$ aus §3.2 ist eine Ableitung von $G$, also desarguessch. Wähle Koordinaten wie dort. Wie im Beweis von Satz A sind die $(q-1)q^2$ Zeilen von $G\setminus N$ auf $P$ paarweise verschiedene Parabeln, also alle. Damit ist $G|_P$ die Menge $\mathcal P_2$ aller Polynome vom Grad $\le2$. Ebenso sind die $(q-1)q^2$ Zeilen von $G'\setminus N$ Parabeln.

Fixiere vier Spalten in $P$. Ein Viertupel heiße quadratisch, wenn ein Polynom vom Grad $\le2$ es interpoliert. Es gibt $q^3$ quadratische und $q^4-q^3$ andere Viertupel. Die Zeilen von $G$ und von $G'\setminus N$ tragen nur quadratische. Die anderen Viertupel brauchen mindestens $q^4-q^3$ weitere Zeilen. Also

$$N\ge q^3+(q-1)q^2+(q^4-q^3)=q^4+(q-1)q^2.$$

Andernfalls hat höchstens eine Spalte ein exaktes Symbol. In jeder anderen Spalte kommt jedes Symbol mindestens $(q^3+1)$-mal vor, also $N\ge q^4+q$. $\square$

**Werte.** $CAN(4,11,9)\ge6570$, $CAN(4,9,7)\ge2408$. Durch Festhalten von Symbolen folgt $CAN(t,q+t-2,q)\ge q^t+q^{t-3}$ für $t\ge4$ und $q\in\{5,7,9\}$. Auf dieser Linie war nach unseren Unterlagen nur $q^t+1$ bekannt. Für $k\ge q+t-1$ ist die Kette über R1 (K4, [FERNZIEL](FERNZIEL.md) §3 Punkt 3) stärker.

Über $q$ hinaus fehlt eine Aussage über Arrays ohne exakte Schicht (§3.8, V3).

### 3.6 Lemma T: Tangentenlemma für Abstand 4 (bewiesen)

Sei $E$ ein $(q+1,q^{q-2},4)_q$-MDS-Code über einem beliebigen Alphabet der Größe $q\ge3$. Solche Codes existieren (Dual des doppelt erweiterten RS-Codes). Sei $Y$ die Menge der Wörter im Abstand $\ge2$ von $E$. Für $y\in Y$ sei $M(y)=\{D_y(e):e\in E,\ d(y,e)=2\}$. Wegen Abstand 4 sind diese Paare disjunkt. Sei $u(y)=q+1-2|M(y)|$ die Zahl der ungepaarten Koordinaten.

**Lemma T.**
1. $\mathbb E_Y[u]=\dfrac{q+1}q$ und $\mathbb E_Y[u(u-2)]=0$.
2. Für ungerades $q$ gilt $u(y)\in\{0,2\}$ für jedes $y\in Y$.
3. Für gerades $q$ gilt $u(y)\in\{1,\ q+1\}$, und genau $(q-1)|E|$ Wörter haben $u=q+1$. Das sind die Wörter im Abstand 3 von $E$.

*Beweis.* $|Y|=q^{q+1}-|E|(1+(q+1)(q-1))=|E|\,q^2(q-1)$.
Jedes Paar $(y,e)$ im Abstand 2 hat $y\in Y$, also $\sum_Y|M|=|E|\binom{q+1}2(q-1)^2$.
Zwei verschiedene Codewörter $e,e'$ im Abstand 2 von $y$ haben disjunkte Abweichungspaare, also Abstand genau 4 voneinander, und $y$ entsteht aus $e$ durch Übernahme zweier der vier Stellen von $e'$. Umgekehrt liefert jedes geordnete Paar im Abstand 4 genau $\binom42=6$ solche $y$. Mit $A_4=\binom{q+1}4(q-1)$ folgt $\sum_Y|M|(|M|-1)=6|E|\binom{q+1}4(q-1)$.
Division durch $|Y|$ gibt $\mathbb E|M|=\frac{(q+1)(q-1)}{2q}$ und $\mathbb E|M|^2=\frac{(q+1)(q-1)}4$. Einsetzen in $u=q+1-2|M|$ gibt (1).
(2) Für ungerades $q$ ist $u$ gerade, also $u(u-2)\ge0$ mit Gleichheit nur für $u\in\{0,2\}$.
(3) Für gerades $q$ ist $u\ge1$ ungerade. Aus (1) folgt $\mathbb E[(u-1)^2]=1=q\,\mathbb E[u-1]$. Wegen $0\le u-1\le q$ ist $(u-1)^2\le q(u-1)$ mit Gleichheit nur für $u-1\in\{0,q\}$. $\square$

Im linearen Modell ist $E$ das Dual eines Kegelschnitts, $y$ hat ein Syndrom, und $u(y)$ ist die Zahl der Tangenten durch den Syndrompunkt. (2) ist dann der klassische Satz „0 oder 2 Tangenten“. Lemma T zeigt ihn ohne Ebene und ohne Körper, nur aus zwei Momenten, Ganzzahligkeit und Parität. Bespalovs Schritt bei $t=q-1$ ist dieselbe Rechnung eine Stufe höher, dort genügt das erste Moment.

**Folgerung T1 (lateinische Hülle, bewiesen).** Sei $q$ ungerade, $b$ eine Spalte, $F=E^{(b)}$ der punktierte $(q,q^{q-2},3)$-Code und $H$ die Menge der Wörter im Abstand $\ge2$ von $F$. Dann ist $F\cup H$ ein $(q,q^{q-1},2)$-MDS-Code, also ein lateinischer Hyperwürfel, der $F$ enthält.

*Beweis.* $|H|=q^q-q^{q-2}(1+q(q-1))=(q-1)q^{q-2}$. Sei $w\in H$. Jede Fortsetzung $(w,s)$ liegt in $Y$, und $b$ ist dort ungepaart, sonst läge $w$ im Abstand 1 von $F$. Nach Lemma T ist $u=2$, also $|M(w,s)|=(q-1)/2$ für jedes $s$. Die Codewörter von $F$ im Abstand 2 von $w$ entsprechen den Paaren aller $M(w,s)$, das sind $q(q-1)/2$. Jedes deckt zwei Nachbarn von $w$, verschiedene Codewörter verschiedene Nachbarn. Alle $q(q-1)$ Nachbarn von $w$ liegen also im Abstand 1 von $F$ und sind keine Löcher. $F\cup H$ hat damit Mindestabstand 2 und $q^{q-1}$ Wörter. $\square$

**Folgerung T2.** Für ungerades $q$ hat jeder $(q+1,q^{q-2},4)_q$-Code Überdeckungsradius 2.

### 3.7 Die obere Kante $t=q-2$: Struktur (bewiesen unter der Annahme, dass der Code existiert)

Sei $q\ge5$ ungerade und $C$ ein $(q+2,q^{q-2},5)_q$-Code. $X_r$ sei die Menge der Wörter im Abstand genau $r$ von $C$.

1. **Dichte.** $|X_0|+|X_1|+|X_2|=|C|\cdot\tfrac12q(q^3+q^2-q+1)$. Die Kugeln vom Radius 2 füllen den Anteil $\tfrac12(1+\tfrac1q-\tfrac1{q^2}+\tfrac1{q^3})$ des Raums.
2. **Überdeckungsradius 3.** $X_4=\emptyset$ nach Folgerung T2 für die Punktierungen. $|X_3|=|C|\cdot\tfrac12q(q-1)(q^2+1)$.
3. **Tripelsysteme.** Für $x\in X_3$ ist $\mathcal T(x)=\{D_x(c):d(x,c)=3\}$ ein partielles Steiner-Tripelsystem auf den $q+2$ Spalten. Für $x\in X_2$ mit nächstem Codewort $c'$ ist $\mathcal T(x)$ eines auf den $q$ Spalten außerhalb von $D_x(c')$.
4. **Rest.** Der Restgraph $\Lambda(x)$ besteht aus den Paaren, die kein Tripel überdeckt. Es gilt $\{a,b\}\in\Lambda(x)$ genau dann, wenn $x^{(ab)}$ ein Loch von $C^{(ab)}$ ist. Der Grad von $a$ in $\Lambda(x)$ ist $u(x^{(a)})\in\{0,2\}$ (Lemma T für $C^{(a)}$). **$\Lambda(x)$ ist eine disjunkte Vereinigung von Kreisen.** Hat sie $\ell(x)$ Ecken, so $|\mathcal T(x)|=(\binom{q+2}2-\ell)/3$ auf $X_3$ und $(\binom q2-\ell)/3$ auf $X_2$.
5. **Momente.** Aus den Zahlen der Codewortpaare im Abstand 5 und 6 folgt
   - $\mathbb E_{X_2}[\ell]=\dfrac q2$, $\quad\mathbb E_{X_3}[\ell]=\dfrac{(q+2)(q+1)^2}{2(q^2+1)}$,
   - $\displaystyle\sum_{X_2\cup X_3}\ell^2=|C|\cdot\tfrac14\,q(q-1)(q+1)(q+2)(q^2+4q+1)$.

   Herleitung: Ein geordnetes Paar von Codewörtern im Abstand 5 erzeugt 10 Wörter $x\in X_2$ mit einem Tripel (2 + 3 Stellen). Ein ungeordnetes Paar im Abstand 5 erzeugt $30(q-2)$ Wörter mit zwei Tripeln durch einen gemeinsamen Punkt, eines im Abstand 6 erzeugt 20 Wörter mit zwei disjunkten Tripeln. $A_5=\binom n5(q-1)$, $A_6=\binom n6(q-1)(q-5)$.
6. **Modulo 3.** $\ell\equiv\binom q2$ auf $X_2$ und $\ell\equiv\binom{q+2}2$ auf $X_3$ modulo 3.
7. **Hüllen.** Für jedes Spaltenpaar ist $L_{ab}=C^{(ab)}\cup\{\text{Löcher}\}$ ein lateinischer Hyperwürfel (Folgerung T1). Um ein Loch $w$ liegen genau $\binom q2$ Codewörter im Abstand 2, eines je Spaltenpaar. Trägt man sie nach ihren Symbolen in den Spalten $a,b$ in ein $q\times q$-Feld ein, so ist jede Zeile und jede Spalte des Felds ein Matching der $q$ Koordinaten mit $(q-1)/2$ Kanten. Das ist die Gestalt eines Room-Quadrats ohne das Symbol $\infty$.

**$q=5$ (bewiesen).** Auf $X_2$ ist $\ell\equiv1\pmod3$ und $\ell\le5$, also $\ell=4$. Das Mittel müsste $5/2$ sein. Widerspruch. Das beweist Bushs Fall $(3,7,5)$ auf einem zweiten Weg.

**$q\ge7$ (gerechnet, §3.9 Teil 3).** Mittel und zweites Moment sind mit ganzzahligen Verteilungen verträglich. Beispiel $q=7$: $\ell\in\{0,3,6\}$ auf $X_2$ mit Mittel $3{,}5$, $\ell\in\{0,3,6,9\}$ auf $X_3$ mit Mittel $5{,}76$, zweites Moment $25{,}14$ im zulässigen Bereich $[22{,}6;\ 34{,}8]$. Die lokalen Designs existieren (Fano-Ebene, $K_7$ minus Dreieck, $K_7$ minus Sechseck). Zwei Dreiecke als Rest sind ausgeschlossen. Ein Widerspruch muss aus der Verträglichkeit benachbarter Wörter kommen.

Bei $t=4$ gilt dieselbe Zahlenlage in der Sprache der Übereinstimmungen (Lemma F): Die Graphen der Codewörter mit $(c_i,c_j)=(\alpha,\beta)$ treffen den Graphen von $c_0$ in einem partiellen Tripelsystem auf $q$ Spalten, der Rest hat im Mittel $q/2$ Kanten, und jede Spalte hat Restgrad 0 oder 2. Das Letzte ist dort klassisch (0 oder 2 Tangenten an ein Oval in einer Ebene ungerader Ordnung).

### 3.8 Vermutungen und Skizzen

- **V1 (dualer Satz A, Vermutung).** Ist für ein Spaltenpaar die Hülle $L_{ab}$ eines $(q+2,q^{q-2},5)_q$-Codes isotop zum Summen-Null-Code über $\mathbb Z_p$ ($q=p$ prim), so existiert der Code nicht. Begründung: Im linearen Fall ist $L_{ab}$ die Tangentialebene an die Sekante $ab$ des Bogens. Die Hülle spielt an der oberen Kante die Rolle, die $\mathfrak A_{ab}$ an der unteren spielt. Ein Beweis fehlt.
- **V2 (Vermutung).** Für ungerades $q$ zerfallen die Löcher von $F=E^{(b)}$ in $q-1$ Codes vom Abstand 3. Dann wäre $F$ ein verkürzter perfekter Code, und Lemma T lieferte eine echte Ebene der „Syndrome“.
- **V3 (Vermutung, Löschbarkeit bei $t=3$).** Jedes $CA(q^3+c;3,q+1,q)$ mit $c<c_0(q)$, $c_0\to\infty$, enthält ein $OA(q^3;3,q+1,q)$. Mit Satz A⁺ gäbe das $\Delta(4,q+2,q)\ge\min\{c_0q,\ (q-1)q^2\}$ unter der Miquel-Voraussetzung (Skizze; der Übertrag von A⁺ auf Schichten mit Zusatzzeilen ist nicht ausgeschrieben).
- **V4 (Idee).** Vorzeichen-Invarianten wie in A5.
- **Gerades $q$ (Skizze).** Nach Lemma T(3) hat jeder $(q+1,q^{q-2},4)_q$-Code genau $(q-1)|E|$ Wörter im Abstand 3. Vermutlich bilden sie mit $E$ einen perfekten $(q+1,q^{q-1},3)$-Code. Das wäre das Gegenstück zu Aldersons Erweiterungssatz an der oberen Kante. Nicht ausgeführt.

### 3.9 Kontrollen (gerechnet)

[`scripts/fernziel/mds_moonshot/check.py`](../../scripts/fernziel/mds_moonshot/check.py), nur Standardbibliothek, [Ausgabe](../../scripts/fernziel/mds_moonshot/output.txt), [Prüfsummen](../../scripts/fernziel/mds_moonshot/SHA256SUMS).

| Teil | Was geprüft wird | Ergebnis |
|---|---|---|
| 1 | Lemma T an $E=[q+1,q-2,4]_q$, $q=4,5,7,8,9$, über Syndrome; $q=5$ zusätzlich direkt über alle $5^6$ Wörter | $u\in\{0,2\}$ für $q=5,7,9$ (Anteile 2/5, 3/7, 4/9 mit $u=0$); $u\in\{1,q+1\}$ für $q=4,8$ (Anteil $1/q^2$ mit $u=q+1$); $\mathbb E[u]=(q+1)/q$, $\mathbb E[u(u-2)]=0$ exakt |
| 2 | Gleichheitsfall von Satz A′ am RS-Code $[q+1,4]_q$, $q=5,7$ | $2q^2(q-1)$ Typ-Zeilen, alle Bögen, Einschränkungen paarweise verschieden |
| 3 | Formeln aus §3.7 Punkt 5 in exakter Bruchrechnung, $q=5,\dots,25$; zulässiger Bereich des zweiten Moments für $q=7$ | Mittel $q/2$ und $(q+2)(q+1)^2/(2(q^2+1))$; zweites Moment über dem Cauchy–Schwarz-Minimum; $q=7$: $25{,}14\in[22{,}60;\ 34{,}80]$ |

Nur lineare Beispiele. Kein Suchlauf, kein Array. Python 3.13.18, ein Prozess, Laufzeit 0,09 s. Drei bytegleiche Läufe.

```bash
cd scripts/fernziel/mds_moonshot
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
```

Nicht gerechnet: Satz A selbst an einem Objekt der Länge $q+2$ (es gibt keines) und alle Aussagen aus §3.7 an einem echten Code.

### 3.10 Quellenlage und Neuheit

| Quelle | benutzt für | Lesestand |
|---|---|---|
| Segre 1955 (Ovale in $PG(2,q)$, $q$ ungerade, sind Kegelschnitte; $q$-Bögen liegen auf Kegelschnitten) | Satz A, A′ | Gedächtnis, Standardsatz |
| Steinke, *A remark on Benz planes of order 9*, Ars Combin. 34 (1992) | Korollar A1 für $q=9$, Satz A⁺ für $q=9$ | **nicht gelesen.** Aussage nach [arXiv:2402.19211](https://arxiv.org/abs/2402.19211), S. 6 (dort gelesen): Eindeutigkeit der Laguerre-Ebene der Ordnung 9 |
| Chen–Kaerlein 1973 (Laguerre-Ebene ungerader Ordnung mit desarguesscher Ableitung ist miquelsch) | Korollar A3, Einordnung | zweite Hand, dieselbe Stelle |
| Steinke, Laguerre-Fastebenen (ungerade Ordnung $\ge7$, desarguessche innere Struktur erzwingt Einbettung) | Einordnung von Satz A′ bei $t=5$ | nur Suchauszug zu arXiv:1512.04826 |
| Bruck 1963 (Vervollständigung von Netzen) | (D′) | wie in Nr. 294 benutzt |
| Thas, Voloch (zweitgrößte vollständige Bögen) | Reichweite von (S) | Gedächtnis |
| Gemini-Bericht vom 20.12. | Aussage „$(4,11,9)$ offen“ | ungeprüft |

**Neuheit: nicht geprüft.** Satz A ist kurz und liegt nahe an Steinkes und Chen–Kaerleins Technik. Gut möglich, dass er in der Literatur zu Laguerre-Ebenen oder bei Alderson–Bruen–Silverman (JCTA 2007, „sharply limit the possibilities for constructing long non-linear MDS codes“) steht. Den Volltext habe ich nicht gelesen. In den drei Suchläufen, die ich gemacht habe, fand sich keine Stelle, die $(4,11,9)$ oder Satz A nennt. Lemma T habe ich in dieser Form nicht gesucht.

## 4. Nächste Aufträge

| Nr. | Auftrag | Art | Abbruchkriterium |
|---|---|---|---|
| 1 | **Abnahme von Satz A, A⁺ und Lemma T; Quellenprüfung.** Steinke 1992 und Chen–Kaerlein 1973 im Original lesen. Volltext Alderson–Bruen–Silverman 2007, Alderson 2005 und Kokkalas Dissertation auf Satz A und auf den Stand von $(4,11,9)$ durchsehen. Danach entscheiden, ob $(4,11,9)$ als erledigt gilt. | Theorie und Literatur (ein Modell, das nicht entwickelt hat) | Ein Fehler in §3.2 oder eine Fundstelle, die Satz A vorwegnimmt |
| 2 | **Bögen je Fahne in den vier projektiven Ebenen der Ordnung 9.** (a) Zahl der Ovale durch einen Punkt $V$ mit gegebener Tangente; Schwelle $2\cdot8\cdot81=1296$. In $PG(2,9)$ sind es 648. Liegt die Zahl auch in den drei anderen Ebenen für jede Fahne darunter, ist $(4,11,9)$ ohne Steinke bestätigt. (b) Zahl der 9-Bögen durch $V$ mit zwei gegebenen Tangenten; Schwelle 1944. In $PG(2,9)$ sind es 1296. Liegt die Zahl überall darunter, ist $(5,11,9)$ erledigt. | Rechnung (klein: Ebenen aus Lam–Kolesova–Thiel, Bögen durch Backtracking) | Liegt eine Zahl über der Schwelle, entscheidet die Abzählung nicht; dann nur melden |
| 3 | **Obere Kante $t=q-2$.** Entweder V1 beweisen (Hülle affin $\Rightarrow$ kein Code) oder zeigen, dass die Axiome aus §3.7 für $q=7$ unerfüllbar sind. Für das Zweite genügt eine SAT-Kodierung der Struktur um ein Codewort (Tripelsysteme, Kreise, Hüllen), nicht des Codes. | zuerst Rechnung ($q=7$, Ausgang bekannt: der Code existiert nicht), dann Theorie | Sind die Axiome im Radius 3 erfüllbar, ist dieser Weg ohne neue Idee beendet |

Die laufende Rechnung zu $(4,11,9)$ würde ich bis zum Ergebnis von Auftrag 1 nicht ausbauen. Gilt Korollar A1, so ist jede Schicht eines $(11,9^4,8)_9$-Codes der RS-Code $[10,3]_9$, und Auftrag 2(a) prüft denselben Fall mit sehr viel weniger Aufwand.
