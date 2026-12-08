# R3-TQ-ORDNUNG — Lokale Starrheit voller Permutationsflächen

**Arbeitsstand:** ein Durchgang, eigene Herleitungen, ungeprüft; keine Statusänderung im Repo.

**Ergebnis (Beweis):** Teilfrage 2 ist vollständig beantwortet, sogar durch eine exakte Starrheitsaussage. Für $q\ge3$ gilt: Ist $A\subseteq[q]^{q+2}$ ein echtes Array, dessen sämtliche Mehrfachflächen volle Permutationsmuster sind, so ist

$$\boxed{|A|=q^{q+1},\qquad d=(q-1)q^q.}$$

Der Paritätszeuge K2 ist damit hinsichtlich der Größe nicht nur ein mögliches, sondern das einzig mögliche Profil in dieser Klasse. Eine Klassifikation der Arrays selbst wird nicht behauptet. Insbesondere gibt es in dieser Klasse für festes $K$ und hinreichend großes $q$ kein Array mit $d\le Kq^{q-2}$. Das allgemeine Ziel (Teilfrage 1) bleibt offen; Teilfrage 3 entfällt gemäß Abbruchregel.

## 0. Lesebasis und Notation

Repo `Justus42/covering-arrays-theory`, Zweig `main`. Abruf am 08.12.2026. Die folgenden Blob-SHAs identifizieren die verwendeten Dateifassungen; ein gemeinsamer HEAD-Commit wurde bei diesem Abruf nicht fixiert.

| Datei unter `docs/fernziel/` | Stellen | Blob-SHA |
|---|---|---|
| `AUFTRAG_R3_TQ_ORDNUNG.md` | vollständig | `6da63ebfb291cdbbe629b50ef6e095666af4ba4c` |
| `R3_TQ_UNTEN_CHATGPT.md` | vollständig | `0cd68f73a90da09c17b8f257960e9f4f79089671` |
| `R3_TQ_KOPPLUNG_CHATGPT.md` | vollständig | `e0ccca8bb59698ff4dcc37cc1c2d5a1770f17526` |
| `R3_TQ_KOPPLUNG_ABNAHME_CLAUDE.md` | vollständig | `b2931e15403da0c81855eb3c5ecef28a33ed8789` |
| `IDEEN_R3R4_FERN.md` | ausschließlich §4.2 (Satz H) verwendet | `08551eaa1bc1c7fb592469fe913a1bc8eae9be15` |

Die letzte Datei wurde technisch als Ganzes abgerufen, aber auf §4.2 gefiltert; nur dieser Abschnitt wurde inhaltlich verwendet. Keine andere Repo-Datei, keine Literaturrecherche, keine Repo-Änderung. Die endlichen Prüfungen benutzen die berichteten Aggregatdaten, nicht die ursprünglichen Arrays.

Notation: $n=q+2$, $B=q^q$, $J=\binom n2$, $d=|A|-B$. Eine 2-Fläche lässt genau zwei Koordinaten frei, ihre Orientierung ist das Paar dieser Koordinaten. $m_F=|F\cap A|$, $M_F=(m_F-1)_+$, $E$ ist die Zahl leerer 2-Flächen, $H_0$ die Zahl der Außenpunkte ohne Nachbarn auf Koordinatengeraden. Für $1\le L<q$ seien $R_L=\sum_{m_F>L}M_F$, $r_p$ der Anteil in Orientierung $p$, $s=|\{p:r_p>0\}|$. Ein echtes Array trifft **jede** 2-Fläche, also $E=0$.

Volles Permutationsmuster bedeutet genau $q$ Punkte, je einer in jeder Zeile und Spalte der 2-Fläche. In Teilfrage 2 gilt daher für jede Fläche $m_F\in\{1,q\}$, und jede Fläche mit $q$ Punkten ist ein solches Muster. Das ist stärker als die Forderung, dass bloß die schweren Flächen voll sind.

## 1. Teilfrage 1 — allgemeines Ziel

**Status: Beweis (übernommene Ausgangsungleichungen).** Unter der Projektionsvoraussetzung von Satz H gelten aus den beiden Vorgängerlieferungen

$$
(LJ+q+1)d+LE+(q-L)R_L\ge(q-1)B+H_0,\tag{S}
$$

$$ R_L\le sd+E_S\le sd+E,\qquad E_S=\sum_{p:r_p>0}e_p.\tag{K}
$$

Für echte Arrays und $d\le K B/q^2$ mit festem $K>0$ folgt für $L=o(q)$ (mit $L\ge1$ ganzzahlig):

$$ (1-o(1))B\le R_L\le sd\le Jd\le(K/2+o(1))B,\quad s\ge(1/K-o(1))q^2.\tag{1}$$

Das präzisiert die Formulierung „gesamter Überschuss auf schweren Flächen“ in der Auftragsdatei: Ohne eine Zusatzannahme wie $K=2+o(1)$ folgt aus (1) nur eine untere Grenze für den schweren Anteil, nicht $R_L=(1-o(1))Jd$ für jedes feste $K>2$. Die folgende Herleitung setzt eine solche Sättigung nicht voraus.

### 1.1 Ein Durchgang über 3-Flächen

**Status: Beweis.** Sei $G$ eine 3-Fläche, also ein Teilwürfel mit drei freien Koordinaten $i,j,k$. Setze $e_G=|A\cap G|-q$. Für $p\subset\{i,j,k\}$ mit $|p|=2$ zerfällt $G$ in $q$ parallele 2-Flächen. Mit $z_{G,p}$ als Zahl der leeren Flächen dieser Zerlegung gilt exakt

$$\sum_{F\subset G,\ \mathrm{or}(F)=p}M_F=e_G+z_{G,p}.\tag{2}$$

Beweis: Die Zahl der nichtleeren Fasern ist $q-z_{G,p}$; subtrahiere diese von $|A\cap G|$. Dies benutzt ganzzahlige Belegungen, ist aber keine neue globale Kopplung.

Für echte Arrays ist $z_{G,p}=0$, also $e_G\ge0$. Definiere $r_{G,p}$ als schweren Überschuss dieser Zerlegung. Dann gilt

$$0\le r_{G,p}\le e_G,\qquad \sum_{p\subset\{i,j,k\},\ |p|=2}r_{G,p}\le3e_G.\tag{3}$$

Für festes Tripel freier Koordinaten gibt es $B/q$ verschiedene 3-Flächen; sie partitionieren den Würfel. Daher

$$\sum_{G\text{ mit diesem Tripel}}e_G=d.\tag{4}$$

Insbesondere beträgt ihr mittlerer Überschuss im kritischen Regime höchstens $K/q$. Jede schwere 2-Fläche enthält mindestens $L+1$ Punkte, so dass jede sie enthaltende 3-Fläche in einem echten Array mindestens $L$ Überschuss hat. Pro Tripel gibt es damit höchstens $d/L$ 3-Flächen mit irgendeiner schweren 2-Fläche. Ihr Anteil ist höchstens $K/(qL)$.

Das ist eine Konzentration in 3-Flächen, aber noch keine Kopplung: Über alle Tripel enthält jede 2-Fläche genau $n-2=q$ Erweiterungen. Summation von (3) und (4) ergibt

$$q R_L\le 3\binom n3 d=qJd,\tag{5}$$

also wiederum nur $R_L\le Jd$. Bei Löchern ergibt dieselbe Rechnung mit (2) den robusten Zusatz $qE$ rechts. Kein Gewinn gegenüber (K).

### 1.2 Warum die lokale Fortpflanzung nicht ohne Zusatzannahme gilt

**Status: Beweis (lokales Gegenbeispiel, kein globales Array).** Für jedes $q\ge3$ betrachte im dreidimensionalen Würfel über $\mathbb Z/q\mathbb Z$ die Menge

$$ S=\{(0,b,b):b\in\mathbb Z/q\mathbb Z\}\ \cup\ \{(a,a,a+1):a\ne0\}.\tag{6}$$

Hier und nur hier ist Addition modulo $q$ gemeint. Alle Fasern nach Fixieren einer Koordinate sind nichtleer. Keine zwei Punkte stimmen in zwei Koordinaten überein: Innerhalb beider Teilmengen folgt das aus den verschiedenen Parametern; zwischen den Teilmengen unterscheiden sich die ersten Koordinaten, und Gleichheit der letzten beiden würde $a=a+1$ erzwingen. Es gibt also keine Koordinatengerade mit mehreren Punkten.

Die Faser bei erster Koordinate 0 ist eine volle Permutationsfläche, die übrigen $q-1$ parallelen Fasern sind Singletons. Bei Fixierung der zweiten Koordinate gibt es eine Singleton-Faser und $q-1$ Doppelfasern; bei Fixierung der dritten ebenfalls. Der lokale Überschuss ist $e_G=q-1$. Bei $L=2$ liegt die ganze schwere Masse in der ersten Orientierung: $r_{G,p}=q-1,0,0$. Damit erfüllen (2) und (3) die erforderlichen Bedingungen, ohne dass die volle Fläche fortgepflanzt würde. Das Beispiel hat bereits vollständige lokale Überdeckung, keine Löcher und keine mehrfach belegten Geraden; das bloße Verbot solcher Geraden schließt den Übergang also nicht.

**Status: Skizze (offener Schritt).** Die Seltenheit der 3-Flächen mit hohem $e_G$ in (4) könnte einen Beweis tragen, wenn sich die vielen seltenen Ausnahmen in verschiedenen Tripeln nicht gleichzeitig realisieren ließen. Die Rechnung (5) zeigt jedoch, dass das bloße Aufsummieren der lokalen Budgets nichts verbessert. Das Muster (6) zeigt außerdem, dass volle Flächen ohne die Zusatzbedingung aus Teilfrage 2 in einzelnen 3-Flächen enden können. Nicht bewiesen ist eine globale Schranke dafür, wie oft dieses oder ein ähnliches Übergangsmuster bei kleinem $d$ auftreten kann. Daher kein Beweis von (i) oder (ii).

**Urteil zu Teilfrage 1:** offen. Der kleine Überschuss ist in (1) und (4) berücksichtigt; eine allgemeine strukturelle Unmöglichkeit wurde nicht hergeleitet.

## 2. Teilfrage 2 — exakte Starrheit bei vollen Permutationsmustern

### 2.1 Dreidimensionales Lemma

**Lemma O1 (Beweis).** Sei $q\ge3$ und $S\subseteq[q]^3$. Jede der $3q$ durch Fixieren einer Koordinate gegebenen 2-Flächen sei entweder ein Singleton oder ein volles Permutationsmuster. Dann gibt es genau zwei Möglichkeiten für das Belegungsprofil:

- Alle $3q$ Fasern sind Singletons, und $|S|=q$.
- Alle $3q$ Fasern sind volle Permutationsmuster, und $|S|=q^2$.

**Beweis.** Bezeichne die Zahl voller Fasern nach Fixieren der ersten, zweiten bzw. dritten Koordinate mit $h_1,h_2,h_3$. Da die Fasern jeder Richtung eine Partition von $S$ bilden,

$$ |S|=q+(q-1)h_i\quad(i=1,2,3).\tag{7}$$

Folglich $h_1=h_2=h_3=:h\in\{0,1,\ldots,q\}$. Für $h=0$ oder $q$ folgt die Behauptung unmittelbar. Die Zwischenfälle werden wie folgt ausgeschlossen.

**Fall $2\le h\le q-1$.** Wähle eine Singleton-Faser der zweiten Richtung, d. h. einen Wert $b$ der zweiten Koordinate mit genau einem Punkt in $S$. Jede volle Faser der ersten Richtung enthält einen Punkt mit zweiter Koordinate $b$, da sie ein volles Permutationsmuster ist. Diese $h$ Punkte sind wegen ihrer verschiedenen ersten Koordinaten verschieden. Das widerspricht der Singleton-Eigenschaft.

**Fall $h=1$.** Seien $a_*,b_*,c_*$ die jeweiligen Werte der drei vollen Fasern. Für jeden $a\ne a_*$ enthält die Faser mit erster Koordinate $a$ genau einen Punkt. Die volle Faser bei $b_*$ enthält einen Punkt mit erster Koordinate $a$, und die volle Faser bei $c_*$ ebenfalls. Wegen Eindeutigkeit in der $a$-Faser müssen diese Punkte übereinstimmen. Also gehört

$$ (a,b_*,c_*)\in S\qquad\text{für jedes }a\ne a_* .\tag{8}$$

Da $q\ge3$, gibt es mindestens zwei solche Werte $a$. Die volle Faser bei $b_*$ enthält somit mindestens zwei Punkte mit derselben dritten Koordinate $c_*$; das widerspricht ihrer Permutationseigenschaft.

Damit bleiben nur $h=0$ und $h=q$. ∎

**Bemerkung (Beweis):** Die Ganzzahligkeit ist hier nicht nur die Ganzzahligkeit des Überschusses. Entscheidend ist, dass die tatsächlichen Singleton-Fasern eindeutige Punkte besitzen und diese mit den Punkten aus anderen Fasern identifiziert werden müssen. Die Rechnung (7) allein würde $h=1$ oder $h=2$ nicht ausschließen. Eine fraktionale Relaxierung der Belegungen besitzt diese Eindeutigkeit nicht automatisch. Die Beschränkung $q\ge3$ ist wesentlich für den letzten Widerspruch; bei $q=2$ funktioniert die Aussage in dieser Form nicht (drei Punkte aus dem binären geraden Paritätsmuster liefern $h=1$).

### 2.2 Fortpflanzung über den ganzen Würfel

**Lemma O2 (Beweis).** Sei $q\ge3$, $n\ge3$, $A\subseteq[q]^n$. Jede 2-Fläche sei entweder ein Singleton oder ein volles Permutationsmuster. Existiert eine volle Fläche einer Orientierung $p=\{i,j\}$, so sind alle Flächen dieser Orientierung voll.

**Beweis.** Eine Fläche der Orientierung $p$ ist eindeutig durch die Werte der $n-2$ übrigen Koordinaten beschrieben. Betrachte zwei solcher Beschreibungen, die sich nur in Koordinate $k\notin p$ unterscheiden. Ihre Flächen liegen in derselben 3-Fläche $G$ mit freien Koordinaten $i,j,k$. Sämtliche 2-Flächen innerhalb $G$ erfüllen die Voraussetzung von O1. Ist eine der beiden betrachteten Flächen voll, dann liegt $G$ im zweiten Fall von O1, also ist auch die andere voll.

Der Graph auf $[q]^{n-2}$ mit Kanten zwischen Beschreibungen, die sich in genau einer Koordinate unterscheiden, ist zusammenhängend: Zwei Beschreibungen lassen sich durch sukzessives Ändern der unterschiedlichen Koordinaten verbinden. Die Vollheit pflanzt sich daher von einer Fläche auf alle Flächen ihrer Orientierung fort. ∎

**Korollar O3 (Beweis).** Unter den Voraussetzungen von O2 gilt die Dichotomie

$$ |A|\in\{q^{n-2},q^{n-1}\}.\tag{9}$$

Im ersten Fall ist jede 2-Fläche ein Singleton; im zweiten Fall ist jede 2-Fläche ein volles Permutationsmuster, unabhängig von der Orientierung.

**Beweis.** Gibt es keine volle Fläche, sind alle Flächen Singletons. Zähle in einer beliebigen Orientierung. Gibt es eine volle Fläche, sind nach O2 alle $q^{n-2}$ Flächen dieser Orientierung voll, also $|A|=q^{n-1}$. In jeder anderen Orientierung gibt es ebenfalls $q^{n-2}$ Fasern mit höchstens $q$ Punkten. Die erreichte Gesamtsumme erzwingt $q$ Punkte in jeder dieser Fasern; nach Voraussetzung sind sie volle Permutationen. ∎

### 2.3 Anwendung auf die Diagonale

**Satz O4 (Beweis).** Für jedes ganzzahlige $q\ge3$ und jedes echte Array $A\subseteq[q]^{q+2}$, in dem alle Mehrfachflächen volle Permutationsmuster sind, gilt

$$ |A|=q^{q+1},\qquad d=(q-1)B.\tag{10}$$

**Beweis.** Wegen $E=0$ ist jede 2-Fläche ein Singleton oder eine volle Permutationsfläche. O3 gilt mit $n=q+2$. Der erste Fall $|A|=B$ ist ausgeschlossen: Bei $d=E=0$ liefert H1 aus der Lesebasis $0\ge(q-1)B+H_0>0$. Also gilt der zweite Fall, wie behauptet. ∎

In der Terminologie des Auftrags folgt für jede feste Konstante $K>0$:

$$ d\le Kq^{q-2}\quad\Longrightarrow\quad q^2(q-1)\le K.\tag{11}$$

Da $q^2(q-1)$ gegen unendlich wächst, gibt es in der betrachteten Klasse bei hinreichend großem $q$ kein Array mit kleinem Überschuss. Sogar der exakte Wert von $d$ in dieser Klasse ist bestimmt: Der Paritätszeuge K2 erreicht (10) für jedes $q\ge3$.

**Status: Beweis (Rolle der drei vorgegebenen Anforderungen).**

- **Kleinheit von $d$:** Sie wird genau am Ende, in (11), eingesetzt. Der Paritätszeuge widerspricht dem Satz nicht, sondern zeigt seine Schärfe. Die lokale Starrheit selbst gilt ohne kleine-$d$-Hypothese.
- **Alle Orientierungen und $E=0$:** O1 verlangt alle drei Orientierungen einer 3-Fläche und vollständige Überdeckung. O2 benötigt für jede feste Orientierung sämtliche Erweiterungen um eine dritte Koordinate. Der Ausschluss des ersten Falls von O3 bei $n=q+2$ benutzt H1 mit allen Orientierungen. Der Beweis darf somit nicht auf den von H2 ausgeschlossenen Teilgraphen übertragen werden.
- **Ganzzahligkeit:** Die beiden Fälle in O1 benutzen konkrete Punkte in tatsächlich existierenden Fasern, deren Eindeutigkeit und die volle Permutationsstruktur. Insbesondere ist O1 keine Folgerung allein aus H1, (S) oder einem fraktionalen Profil.

**Reichweite:** O4 schließt genau die in Teilfrage 2 bezeichnete Klasse aus dem kleinen Überschussregime aus. Es ist nicht gezeigt, dass ein hypothetisches Extremalarray in dieser Klasse liegt oder ohne Kosten dorthin überführt werden kann. Insbesondere darf „alle Mehrfachflächen voll“ nicht durch „alle schweren Mehrfachflächen voll“ oder „fast alle Mehrfachflächen voll“ ersetzt werden. (6) illustriert die fehlende Stabilität auf lokaler Ebene.

## 3. Prüfungen an den vorgeschriebenen Kalibrierungen

**Status: Beweis (analytische bzw. arithmetische Kontrolle).** Die asymptotischen Aussagen (1) und (11) werden über ihre endlichen Ausgangsformeln geprüft. Die Abnahmedaten enthalten keine 3-Flächenhistogramme; wo eine direkte Prüfung einzelner 3-Flächen nicht möglich ist, wird nur die nachprüfbare Aggregatidentität kontrolliert.

### 3.1 C_lin und Paritätszeuge

Für $C_{\rm lin}$ aus H3 gilt bei $L<q$: $d=H_0=0$, $s=1$, $R_L=E=(q-1)B/q$. (S) und (K) sind Gleichheiten. Jede 3-Fläche hat genau $q$ Punkte, da unter den drei zugehörigen Prüfmatrixspalten mindestens zwei unabhängig sind. Also ist $e_G=0$ in (2) und (4). Enthält das Tripel die doppelte Farbe, so hat genau eine der drei Zerlegungen eine volle Faser und $q-1$ leere Fasern; die anderen Zerlegungen haben nur Singletons. In (2) ist der Überschuss dieser Orientierung genau $q-1=z_{G,p}$, ansonsten null. Enthält das Tripel die doppelte Farbe nicht, sind alle Fasern Singletons. Die lochfreie Fassung (3) gilt nicht für die erstgenannten 3-Flächen; die robuste Fassung ist exakt. Auch die robuste Summenfassung von (5), $qR_L\le qJd+qE$, ist eine Gleichheit. O1–O4 sind wegen der leeren Fasern nicht auf $C_{\rm lin}$ anwendbar. Damit bleibt die Kalibrierung aus H4 erhalten.

Für den Paritätszeugen $P$ aus K2 gilt $d=(q-1)B$, $E=H_0=0$, $R_L=Jd$, $s=J$. Jede 3-Fläche hat $q^2$ Punkte, da die Gleichung für drei freie Koordinaten nach Fixierung von zwei davon genau eine Lösung hat. Deshalb $e_G=q(q-1)$ und $r_{G,p}=e_G$ in jeder der drei Zerlegungen. (2), (3), (4), (5) sowie (K) sind exakt erfüllt; (7) gilt mit $h=q$. (8) betrifft nur den ausgeschlossenen Zwischenfall, tritt also nicht auf. (9) und (10) gelten im zweiten Zweig mit Gleichheit. Der Zeuge liegt bei festem $K$ für große $q$ außerhalb der kleinen-$d$-Klasse, genau wie (11) verlangt.

Für $L=2$ bezeichne $T_2$ die linke Seite von (S) und $U=(q-1)B+H_0$ deren rechte Seite. Die endlichen Werte lauten:

| q | B | J | E bzw. R₂ bei C_lin | T₂ = U bei C_lin | d bei P | R₂ bei P | T₂ bei P | U bei P |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 10 | 18 | 54 | 54 | 540 | 1836 | 54 |
| 4 | 256 | 15 | 192 | 768 | 768 | 11520 | 49920 | 768 |
| 5 | 3125 | 21 | 2500 | 12500 | 12500 | 262500 | 1387500 | 12500 |

Die erforderliche Mindestkonstante $K$ in (11) ist für den Paritätszeugen bei $q=3,4,5$ jeweils 18, 48, 100; dies stimmt mit $d/(B/q^2)$ exakt überein. Das lokale Muster (6) besitzt bei denselben $q$ die Belegungsprofile $(q,1^{q-1})$, $(2^{q-1},1)$ und $(2^{q-1},1)$ in den drei Richtungen; seine Überschüsse $e_G$ sind 2, 3, 4. Es erfüllt (2) und (3), verletzt aber die Hypothese von O1. Die globalen Formeln werden nicht auf dieses bloß lokale Muster angewandt.

### 3.2 Gemessene Arrays aus der Abnahme

Die Abnahme liefert den tatsächlichen Orientierungs-Support für $L=2$. Ergänzt um die Histogramme und $H_0$ aus `R3_TQ_UNTEN_CHATGPT.md` ergibt sich:

| q | N | d | H₀ | s | R₂ | sd | Jd | T₂ | U |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 340 | 84 | 6 | 15 | 201 | 1260 | 1260 | 3342 | 774 |
| 5 | 4250 | 1125 | 0 | 19 | 11250 | 21375 | 23625 | 87750 | 12500 |

Damit sind (S), (K) und die aggregierte Form (5) erfüllt. Insbesondere $qR_2=804,56250$ gegenüber $qJd=5040,118125$. Die aus (S) und (K) kombinierte linke Seite $(2J+q+1+(q-2)s)d$ ist 5460 bzw. 118125, also ebenfalls größer als $U$. Die Abnahme nennt für $q=4$ Werte $6\le r_p\le26$, sämtlich kleiner als $d=84$; für $q=5$ liegt das Maximum bei 750, kleiner als $d=1125$. Die Vorgängerformel $r_p\le d$ ist somit auch orientierungsweise bestätigt. Wegen der fehlenden lokalen Rohdaten kann (3) nicht für jede einzelne 3-Fläche numerisch nachgezählt werden; (2) und (3) sind unabhängig davon elementar bewiesen. In (4) ist die Summenidentität für jedes Tripel aufgrund der gemessenen Gesamtgröße zwingend, der mittlere Überschuss ist $84/64=1.3125$ bzw. $1125/625=1.8$. Die Schranke auf die Zahl der 3-Flächen mit irgendeiner schweren Faser beträgt pro Tripel 42 bzw. 562 (abgerundet); ihre tatsächliche Zahl ist nicht berichtet.

Die Ordnungsannahme hat an den zwei kleinen Arrays die Quotienten $d/(B/q^2)=5.25$ bzw. $9$. Die asymptotischen Folgerungen in (1) sind keine punktweisen Ungleichungen für diese zwei kleinen Alphabete. Die tatsächlichen Supports 15/15 und 19/21 zeigen jedenfalls, dass der kleine-Support-Ansatz nicht schon aus den vorliegenden Tabellen abgeleitet werden kann.

Die Anwendung von O1–O4 auf diese Arrays ist unzulässig: Beim $q=4$-Array existieren 1059 Flächen mit $m_F=2$ und 99 mit $m_F=3$; beim $q=5$-Array existieren 12375 mit $m_F=2$, 5250 mit $m_F=3$ und 250 mit $m_F=4$. Damit ist die Voraussetzung „jede Mehrfachfläche voll“ in beiden Fällen ausdrücklich widerlegt. Schon $d=1125$ ist bei $q=5$ nicht durch $q-1=4$ teilbar, während die Voraussetzung nach (7) bzw. dem analogen orientierungsweisen Abzählen diese Teilbarkeit erzwingen würde. Dass beide gemessenen Überschüsse deutlich kleiner als $(q-1)B$ sind, ist kein Gegenbeispiel zu O4. Die Hypothese des Satzes wird vielmehr korrekt ausgeschlossen. Die Abnahme enthält keinen zusätzlichen realen Messwert für $q=3$.

## 4. Abbruch und Übergabe

**Status: Beweis.** Der neue Hebel ist O1: ein lokaler Ganzzahligkeits- und Eindeutigkeitsschluss in drei statt zwei freien Koordinaten. O2 überträgt ihn durch Zusammenhang des Hamming-Graphen auf den ganzen Würfel. Das Ergebnis ist eine Größen-Dichotomie, die für beliebige ganzzahlige Alphabete $q\ge3$ und beliebige $n\ge3$ gilt; auf der Diagonale eliminiert H1 den dünnen Zweig. Das exakte Extremalprofil der Spezialklasse ist der dichte Zweig, nicht bloß eine schwache Untergrenze.

**Status: Skizze (offen):** Ein Stabilitätssatz für gemischte Flächenprofile wäre zur Erweiterung auf das Hauptziel erforderlich; die lokalen Budgetgleichungen allein reichen dafür nicht. Es wurde keine solche Erweiterung behauptet. Keine weiteren Versuche, keine Ausführung von Teilfrage 3, kein Vorgriff auf den parallelen Auftrag zur Konstante.

**Teilfrage 2 ist vollständig beantwortet (Beweis: sogar $d=(q-1)q^q$ in der angegebenen Spezialklasse); Teilfrage 1 bleibt offen und Teilfrage 3 entfällt gemäß Abbruchregel.**
