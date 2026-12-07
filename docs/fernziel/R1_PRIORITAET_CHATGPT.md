# Prioritätsprüfung zu \(CA(N;3,q+2,q)\) und verwandten Aussagen

## Ergebnisübersicht

Stand der Recherche ist **7. Dezember 2026**; als Prioritätsstichtag habe ich **6. Dezember 2026 einschließlich** verwendet. Ich habe neben Zeitschriftenliteratur gezielt arXiv, GitHub einschließlich Commit-/Release-Historien, Zenodo, OpenReview, MathOverflow, Dissertationen sowie Literatur zu endlichen Geometrien, Überdeckungsdesigns, MDS-Codes, Bögen und Odd-Secant-Problemen durchsucht. Wo eine Aussage nur durch Kombination älterer Ergebnisse folgt, kennzeichne ich das ausdrücklich als **eigene Ableitung**, nicht als bereits publizierte Formulierung.

Die Kurzfassung ist:

| Aussage | Prioritätsbefund vor 06.12.2026 |
|---|---|
| **1. \(\Delta_q\to\infty\), etwa \(\Delta_q\ge c q^{3/2}\)** | **Keinen früheren direkten Treffer gefunden.** Die unmittelbar einschlägige publizierte Untergrenze bleibt CKRS 2010 mit konstantem Überschuss \(12\) für ungerades \(q\ge11\). Bush liefert nur den Nichtgleichheits-Schritt \(>q^3\). Die Gardiner-Paritätsmethode vom 25.10.2026 liefert einen neuen geometrischen Baustein, aber ich fand vor dem Stichtag keine veröffentlichte Umsetzung zu einer unbeschränkten CA-Untergrenze. |
| **2. Symbolschnitte + Paarüberdeckung + Parität, insbesondere \(H+S/2\ge\dots\)** | **Die exakte Ungleichung nicht gefunden.** Der erste, strukturelle Teil des Arguments ist bereits sehr deutlich in CKRS 2010 vorhanden. Das entscheidende Paritätsprinzip für \((q+2)\)-Mengen in einer projektiven Ebene ist spätestens bei Gardiner, 25.10.2026, öffentlich. Die Kombination beider Zutaten liegt daher nahe, aber die konkrete \(H,S\)-Ungleichung fand ich nicht publiziert. |
| **3. \(CAN(t,k,q)-q^t>q^{t-3/2}/3\) für \(k\ge q+t-1\)** | **Keinen Treffer gefunden.** CKRS 2010 nennt an exakt der Schwelle \(q+t-1\) für ungerades \(q\), \(3\le t<q\), nur \(CAN(t,q+t-1,q)\ge q^t+1\). |
| **4. lineare kleine-\(q\)-Untergrenze mit \(L=\lceil q/4\rceil\)** | **Das geometrische Lemma ist seit 25.10.2026 öffentlich bei Gardiner.** Eine **direkte CA-Anwendung mit Ihrer Formel** habe ich nicht gefunden. CKRS 2010 führt bereits exakt denselben CA→Projektive-Ebene→Tripelüberschuss-Mechanismus mit der schwächeren Zahl \(1\), anschließend \(2\), aus. |
| **5a. \(\Delta_q\le3q^2+3q-1\), \(q=2^h-1\)** | **Als explizite Formel nicht gefunden, aber bereits aus älteren publizierten Standardresultaten unmittelbar ableitbar.** Hyperoval/OA bei Ordnung \(q+1=2^h\) + Fusion um ein Symbol + Spaltenlöschung ergibt genau diese Zahl. Daher als mathematische Prioritätsbehauptung kaum als neu zu behandeln. |
| **5b. \(\Delta_q\le q^{5/2}-q^{3/2}\), \(q=s^2\)** | **Keinen früheren Treffer gefunden.** Auch keine Quelle gefunden, aus der genau diese Schranke ohne zusätzliche neue Konstruktion sofort folgt. |
| **6. voller Reed–Solomon-Kern: \(\Delta\ge q(q-1)^2/(q+1)\)** | **Keinen Treffer gefunden.** Es gibt ältere und sehr neue Arbeiten über das Erweitern von RS/Bush-OAs um Spalten, aber ich fand diese notwendige Überschussuntergrenze weder explizit noch als klar äquivalente bekannte Aussage. |

Die stärksten Prioritätsrisiken sehe ich damit bei **Aussage 2 als Methode**, bei **Aussage 4 hinsichtlich des \(\lceil q/4\rceil\)-Lemmas**, und bei **Aussage 5a**, die als Kombination bekannter Konstruktionen schon vor Ihrem Manuskript verfügbar war. Die Aussagen **1, 3, 5b und 6** habe ich in der von Ihnen angegebenen Stärke nicht gefunden.

## Die etablierte Ausgangslage bei Covering Arrays

### CKRS 2010: der unmittelbar einschlägige Vorläufer

Die zentrale Quelle ist C. J. Colbourn, G. Kéri, P. P. Rivas Soriano und J.-C. Schlage-Puchta, *Covering and radius-covering arrays: Constructions and classification*, Discrete Applied Mathematics 158 (2010), 1158–1180. Eine Autorenfassung trägt das Datum **3. März 2010**. URL der gelesenen Autorenfassung: `https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf`. citeturn811841view1turn919023view0

**Status: gelesen, Volltext.**

Theorem 8.1 lautet wörtlich in den für Sie relevanten Zeilen:

> “\(CAN(3,q+2,q)\ge q^3+\dots+12\) if \(q\equiv1\pmod2,\ q\ge11\).” citeturn556582view4

Genauer geben die Autoren
\[
q^3+6,\quad q^3+10,\quad q^3+11,\quad q^3+12
\]
für \(q=3\), \(q=5\), \(q\in\{7,9\}\), beziehungsweise alle ungeraden \(q\ge11\). citeturn919023view0

Das für Ihre Aussagen 2 und 4 wichtigere Detail steckt im **Beweis**. CKRS wählen in einer Spalte ein Symbol \(\sigma\), dessen Symbolklasse \(q^2\) oder \(q^2+1\) Zeilen enthält, löschen diese Spalte und interpretieren die verbleibenden Zeilen als Blöcke einer Paarüberdeckung auf \(q^2+q+1\) Punkten:

> “Then we have formed \(q^2+q+1\) or \(q^2+q+2\) lines on \(q^2+q+1\) points in which every pair of points lies on at least one line.” citeturn556582view4

Im Fall \(q^2+q+2\) benutzen sie Füredis Satz, um eine projektive Ebene nach Löschen einer Linie zu erhalten. Jede Nicht-Ebenenzeile bestimmt anschließend eine \((q+2)\)-Punktmenge \(S\). Der Tripelverlust wird dann zur Lower-Bound-Zählung benutzt. citeturn556582view4

Zunächst erhalten sie mit mindestens **einem** kollinearen Tripel:
\[
CAN(3,q+2,q)\ge q^2+
\left\lceil
\frac{\binom{q+1}{3}q^2(q-1)}
{\binom{q+1}{3}-1}
\right\rceil ,
\]
und ausdrücklich

> “Then \(CAN(3,q+2,q)\ge q^3+\min(2q,6)\) follows directly.” citeturn525405view0

Für \(q\ge5\) verbessern sie den geometrischen Teil auf mindestens zwei Tripel:

> “any set of \(q+2\) points must either have a line intersect it in four or more points, or at least two lines each intersect it in three points.” citeturn525405view0

Daraus folgt bei ihnen der Nenner \(\binom{q+1}{3}-2\). citeturn525405view0

**Verhältnis zu Ihren Aussagen:**  
Zu **1**: schwächer; der Überschuss ist asymptotisch konstant.  
Zu **2**: **sehr eng verwandt und methodisch ein klarer Vorläufer**. Der Symbolschnitttyp und die Paarüberdeckung auf \(q^2+q+1\) Punkten sind bereits da. Die von Ihnen genannte Paritäts-Ungleichung in \(H,S\) ist dort aber nicht vorhanden.  
Zu **4**: derselbe Zählrahmen, nur mit \(L=1\) bzw. \(L=2\) statt \(\lceil q/4\rceil\).

Eine weitere relevante CKRS-Zeile betrifft Ihre Aussage 3. In ihrer Sammlung grundlegender Lower Bounds steht:

> “\(CAN(s,q+s-1,q)\ge q^s+1\) if \(q\equiv1\pmod2,\ 3\le s<q\).” citeturn919023view0

**Verhältnis zu Aussage 3:** gleicher kritischer Spaltenwert \(k=q+t-1\), aber **wesentlich schwächer** als \(q^{t-3/2}/3\) zusätzlicher Überschuss.

### Bush 1952 und die Index-1-Schwelle

Bushs Index-1-Schranke ist korrekt der klassische Ausgangspunkt. Eine spätere Darstellung zitiert Bushs Resultat so:

> “In an \(OA(s^t,k,s,t)\) … \(k\le s+t-2\), if \(s>t\ge3\) and \(s\) is odd.” citeturn919023view4turn185208view1

Für \(t=3\), \(s=q\) ungerade und \(q>3\) schließt dies \(OA(q^3,q+2,q,3)\) aus. Für allgemeines \(3\le t<q\) schließt es ein Index-1-OA bei \(k=q+t-1\) aus. Die ursprüngliche Referenz ist K. A. Bush, *Orthogonal Arrays of Index Unity*, Annals of Mathematical Statistics 23 (1952), 426–434. CKRS führen sie ausdrücklich als Referenz [8]. citeturn525405view0

**Status: Aussage im späteren Volltext gelesen; Bush-Originalbibliographie verifiziert, Originalartikel selbst in dieser Recherche nicht vollständig ausgelesen.**

**Verhältnis zu 1 und 3:** nur die schwache Aussage „mehr als \(q^t\)“, nicht irgendein wachsender Überschuss.

## Parität, projektive Ebenen und das Gardiner-Resultat

### Gardiner, GitHub und Zenodo: öffentliche Datierung

Rob Gardiners Repository `renidrag/covering` ist für Ihre Prioritätsfrage besonders wichtig, weil die Projektseite selbst die mathematischen Releases mit „First public date“ dokumentiert. Die Release-Historie nennt für **v1.7.0 den 25. Oktober 2026** und den archivierten Zenodo-Snapshot mit DOI **10.5281/zenodo.23652462**. URL: `https://github.com/renidrag/covering/blob/main/RELEASE_HISTORY.md`. citeturn556582view2

Dort heißt es:

> “Dates use Europe/London time. Historical links identify each public snapshot’s mathematical account and Lean verification run.” citeturn556582view2

und

> “v1.6.0 and v1.7.0 were published and archived on 25 October 2026.” citeturn556582view2

Damit ist die öffentliche Verfügbarkeit **vor Ihrem Stichtag** gut belegt; sie beruht nicht nur auf einem heutigen Dateisystem-Zeitstempel.

**Status: GitHub-Inhalt und Release-Historie gelesen; Zenodo-DOI über die Release-Historie verifiziert.**

### Das \(\lceil q/4\rceil\)-Lemma

Die README des einschlägigen Verzeichnisses lautet:

`https://github.com/renidrag/covering/blob/main/coverings/q2-plus-q-plus-2-q-plus-2-3/README.md`

Dort steht:

> “Parity forces every \((q+2)\)-set in this plane to contain at least \(\lceil q/4\rceil\) collinear triples.” citeturn556582view3

Der Vollbeweis ist unter

`https://github.com/renidrag/covering/blob/main/coverings/q2-plus-q-plus-2-q-plus-2-3/proof.md`

öffentlich. Gardiner setzt
\[
h=\left\lceil\frac{q^2-1}{4q-2}\right\rceil=\lceil q/4\rceil
\]
und beweist für jede \(A\) mit \(|A|=q+2\) in einer **abstrakten** projektiven Ebene ungerader Ordnung:

\[
(4q-2)T(A)\ge q^2-1,\qquad T(A)\ge h.
\]

Das steht ausdrücklich in Gleichung (6). citeturn556582view0turn556582view1

Die eigentliche Paritätsidee ist ebenfalls klar ausgeschrieben:

> “Since \(|A|=q+2\) is odd, at least one intersection is odd.” citeturn556582view1

Danach werden Paare \((y,L)\) aus Außenpunkt und ungerader Sekante gezählt. Gardiner betont:

> “The argument uses only exact pair incidence, never a finite field, prime-power hypothesis or Desarguesianity.” citeturn556582view1

Das ist für Ihre Voraussetzungen wichtig: **Das lokale Lemma gilt für jede projektive Ebene ungerader Ordnung, nicht nur für \(PG(2,q)\)**. Sein globales Covering-Design-Theorem wird sogar für **jeden ungeraden Integer \(q\ge3\)** formuliert, ohne die Existenz einer Ebene vorauszusetzen, weil die Ebene nur als erzwungener Link in einem hypothetischen Cover auftritt. citeturn556582view0turn556582view3

### Das daraus publizierte Überdeckungsdesign

Gardiners Theorem lautet:

\[
C(q^2+q+2,q+2,3)\ge
n+\left\lceil\frac{N}{M}\right\rceil
\]
mit
\[
n=q^2+q+1,\qquad
N=\frac{nq^3(q+1)}6,\qquad
M=\binom{q+2}{3}-\lceil q/4\rceil .
\]

Der genaue Wortlaut im README:

> “These follow from a general bound for every odd integer \(q\ge3\).” citeturn556582view3

und im formalen mathematischen Account:

> “Every indexed \((n+1,q+2,3)\) covering satisfies \(b\ge n+\lceil N/M\rceil\).” citeturn556582view0

**Verhältnis zu Ihrer Aussage 4:** Das geometrische Herzstück ist **gleich**. Das veröffentlichte globale Resultat betrifft aber \(C(q^2+q+2,q+2,3)\), nicht unmittelbar \(CAN(3,q+2,q)\). Ihre CA-Formel
\[
\Delta_q\ge
\min\!\left\{2q,\,
\left\lceil
\frac{q^2(q-1)L}{\binom{q+1}{3}-L}
\right\rceil
\right\},
\qquad L=\lceil q/4\rceil,
\]
habe ich **nicht** in Gardiners Repository oder einer anderen Quelle gefunden.

Es gibt allerdings eine sehr starke Prioritätsnähe: CKRS 2010 haben exakt die CA-Reduktion und den Nenner \(\binom{q+1}{3}-L\) bereits für \(L=1\) und \(L=2\); Gardiner hat vor dem Stichtag \(L=\lceil q/4\rceil\) bewiesen. Die Einsetzung des neueren Lemmas in den älteren CKRS-Rahmen ist daher eine **naheliegende eigene Ableitung aus zwei öffentlich bekannten Zutaten**. Ich fand keinen Beleg, dass Gardiner oder jemand anderes diese Einsetzung vor dem 06.12.2026 tatsächlich öffentlich ausgeschrieben hat. citeturn525405view0turn556582view1

Das ist ein wichtiger Unterschied für eine Prioritätsformulierung im Manuskript: „erstmals publizierte CA-Folgerung“ könnte noch vertretbar sein; „neues geometrisches Lemma“ wäre es nicht.

### Frühere Odd-Secant-Literatur

Für die Frage, ob Gardiners \(\lceil q/4\rceil\)-Lemma selbst eine ältere Form hat, gibt es relevante, aber nicht identische Literatur.

Ball und Csajbók, *On sets of points with few odd secants*, arXiv **29. November 2017**, später CPC 2019, beweisen für \(PG(2,q)\), also **Desarguesische Ebenen über \(\mathbb F_q\)**:

> “for \(q\) odd, a set of \(q+2\) points … has at least \(2q-c\) odd secants”. citeturn919023view8

URL: `https://arxiv.org/abs/1711.10876`.

Sie referieren zugleich Balister–Bollobás–Füredi–Thompson 2014 mit der früheren Schranke

> “if \(q\) is odd and \(|S|=q+2\) then \(o(S)\ge \frac32(q+1)\).” citeturn919023view8

Diese Resultate sind **verwandt**, aber sie zählen **ungerade Sekanten**, nicht direkt kollineare Tripel. Außerdem gelten sie in \(PG(2,q)\), nicht ohne Weiteres in einer beliebigen nichtdesarguesschen projektiven Ebene. Deshalb kann ich daraus Gardiners universelles abstraktes-Ebenen-Lemma nicht als bereits veröffentlicht ableiten.

Ball–Csajbók weisen zudem auf eine Literatur bis 1982 zu \((q+2)\)-Punktmengen mit „internal nuclei“ und auf Kakeya-Dualität hin. citeturn919023view8 Das erhöht die Wahrscheinlichkeit älterer verwandter Paritätsargumente, aber ich habe in dieser Recherche **keine frühere Quelle gefunden, die exakt**
\[
T(A)\ge\lceil q/4\rceil
\]
für jede projektive Ebene ungerader Ordnung ausspricht oder beweist.

Gardiners eigener Source-Account ist in dieser Hinsicht vorsichtig und weist die historische Priorität des allgemeinen Paritätsschritts nicht als geklärt aus. Das ist mit meiner Suche konsistent; ich würde daher auch im Manuskript keine stärkere historische Behauptung machen.

## Prüfung der sechs Aussagen im Einzelnen

### Aussage 1: unbeschränkter Überschuss \(\Delta_q\)

**Befund: kein direkter Vorläufer gefunden.**

Die stärkste unmittelbar einschlägige allgemeine Lower Bound, die ich in der klassischen CA-Literatur gefunden habe, ist CKRS 2010:
\[
\Delta_q\ge12\qquad(q\ge11\text{ ungerade}),
\]
mit den kleineren Sonderwerten \(6,10,11\). citeturn919023view0

Bushs Index-1-Schranke liefert nur \(\Delta_q\ge1\), nicht Wachstum. citeturn919023view4

Ich fand weder
\[
\Delta_q=\Omega(q^\alpha)\quad(\alpha>0),
\]
noch auch nur eine explizite Aussage \(\Delta_q\to\infty\) für **alle ungeraden \(q\)** vor dem Stichtag.

Das Gardiner-Lemma vom Oktober 2026 macht eine lineare Verbesserung des CKRS-Zählarguments plausibel, aber eine solche CA-Schlussfolgerung war in den von mir gefundenen öffentlichen Quellen nicht ausgeschrieben. citeturn556582view3turn525405view0

**Verhältnis:** Ihre Aussage \(\Delta_q\ge c q^{3/2}\) wäre **stärker** als alles direkt Gefundene. Selbst eine universelle lineare oder sonstige unbeschränkte Lower Bound wäre gegenüber dem gefundenen CA-Stand neu.

**Benutzte Negativ-Suchanfragen, Auswahl:**  
`"CAN(3,q+2,q)" lower bound`;  
`"CAN(3, q+2, q)" "q^3 +"`;  
`covering array q+2 odd q excess lower bound`;  
`"CAN(3" "q+2" odd q lower bound`;  
`site:arxiv.org "CAN(3,q+2,q)"`;  
`site:github.com "CAN(3,q+2,q)"`;  
`site:zenodo.org covering array q+2 q odd`;  
`covering arrays unbounded excess orthogonal array odd q`;  
`transversal cover q+2 odd q lower bound`;  
`MDS near code q+2 odd q covering`.

### Aussage 2: Symbolschnitte und die Ungleichung \(H+S/2\)

**Befund: teilweise vorweggenommen, exakte Aussage nicht gefunden.**

Der erste Strukturteil ist in CKRS praktisch bereits vorhanden: Symbolklasse in einer Spalte, Löschung dieser Spalte, \(q+1\) Spaltenblöcke, Ergänzung um \(\infty\), Paarüberdeckung auf \(q^2+q+1\) Punkten und Extraktion einer projektiven Ebene. citeturn556582view4

Der zweite, paritätstechnische Teil hat einen klaren öffentlich datierten Vorläufer bei Gardiner: Außenpunkte sehen wegen \(|A|=q+2\) ungerade mindestens eine ungerade Sekante, was zu
\[
(4q-2)T(A)\ge q^2-1
\]
führt. citeturn556582view1

**Nicht gefunden** habe ich jedoch Ihre konkrete Tripel-Überschuss-Formulierung
\[
H+\frac S2\ge \frac{(q-1)(q^2-1)}{4q},
\]
auch nicht in anderer Notation.

**Verhältnis:**  
CKRS: **verwandt, wesentlicher Strukturteil gleich**.  
Gardiner: **verwandt bis sehr nah beim Paritätskern**.  
Exakte \(H,S\)-Ungleichung: **kein Treffer**.

Wenn Ihr Beweis die CKRS-Symbolschnitt-Konstruktion mit Gardiners Außenpunktparität kombiniert und dabei eine neue globale Summation in \(H,S\) liefert, sollte die Neuheitsbehauptung genau auf dieser **Summation/Verknüpfung und ihrer CA-Folge**, nicht auf „Parität in projektiven Ebenen“ oder „Symbolschnitt erzeugt eine Ebene“, liegen.

**Negativ-Suchanfragen:**  
`"H + S/2" covering array`;  
`"H+S/2" projective plane`;  
`"triples" "symbol slice" covering array`;  
`covering array parity symbol class projective plane`;  
`pair covering q^2+q+1 points covering array parity`;  
`odd secants covering array q+2`;  
`surjective code projective plane parity triples`.

### Aussage 3: höhere Stärke

**Befund: kein Treffer für die quantitative Schranke.**

CKRS 2010 dokumentieren:
\[
CAN(s,q+s-1,q)\ge q^s+1
\]
für **ungerades \(q\)** und **\(3\le s<q\)**. citeturn919023view0 Das ist gerade der Spaltenwert \(k=q+t-1\), den Sie betrachten.

Bushs Schranke erklärt diesen \(+1\)-Effekt bei Index 1: für ungerades \(q>t\ge3\) ist maximal \(k\le q+t-2\). citeturn919023view4

Ich fand dagegen weder
\[
CAN(t,k,q)-q^t>\frac13q^{t-3/2}
\]
noch eine asymptotisch vergleichbare Lower Bound an \(k\ge q+t-1\).

Die Voraussetzungen müssen hier sorgfältig getrennt werden. Der von CKRS zitierte Lower Bound gilt in der angegebenen Form für **ungerades \(q\), \(3\le t<q\)**. Für \(t\ge q\) greift ein anderer Zweig von Bushs Schranke; daraus folgt nicht automatisch Ihre quantitative Formel.

**Verhältnis:** CKRS/Bush **gleicher Schwellenmechanismus, wesentlich schwächer**.

**Negativ-Suchanfragen:**  
`"q^{t-3/2}" "covering array"`;  
`"q^(t-3/2)" CAN`;  
`"CAN(t,q+t-1,q)"`;  
`"q+t-1" "q^t+1" covering array`;  
`"q+t-1" "covering array" lower bound`;  
`MDS covering radius near MDS q+t-1 orthogonal array`;  
`surjective code q+t-1 lower bound`.

### Aussage 4: die lineare Lower Bound aus \(L=\lceil q/4\rceil\)

Hier ist die Lage am klarsten zu differenzieren.

**Publiziert vor dem Stichtag:** Gardiners Lemma
\[
T(A)\ge \lceil q/4\rceil
\]
für eine \((q+2)\)-Menge in einer projektiven Ebene ungerader Ordnung, öffentlich seit **25.10.2026**. citeturn556582view1turn556582view2

**Publiziert seit 2010:** CKRS verwenden im Covering-Array exakt das Schema
\[
\text{unbedeckte Tripel}/
\bigl(\binom{q+1}{3}-L\bigr)
\]
mit \(L=1\) und für \(q\ge5\) mit \(L=2\). citeturn525405view0

**Nicht gefunden:** Ihre konkrete CA-Formel mit \(L=\lceil q/4\rceil\). Das heißt: Die Formel ist, soweit diese Recherche reicht, **nicht als vorher publizierte Aussage nachgewiesen**, aber sie ist eine recht direkte Substitution eines am 25.10.2026 veröffentlichten geometrischen Lemmas in ein 2010 veröffentlichtes CA-Zählschema.

Die frühere finite-geometrische Literatur liefert starke verwandte Aussagen über Odd Secants. Ball–Csajbók 2017/2019 beweisen \(2q-O(1)\) ungerade Sekanten in \(PG(2,q)\); Balister et al. hatten zuvor mindestens \(3(q+1)/2\) für \((q+2)\)-Mengen. citeturn919023view8 Ich habe daraus aber **keine publizierte, allgemein für abstrakte Ebenen gültige \(\lceil q/4\rceil\)-Tripelzahl** identifiziert.

**Verhältnis:**  
Gardiner-Lemma: **gleich** beim lokalen geometrischen Lemma.  
CKRS: **gleicher CA-Mechanismus, schwächer**.  
Ihre explizite CA-Folge: **kein direkter Treffer**.

### Aussage 5: Obergrenzen

#### Hyperoval-Fusion, \(q=2^h-1\)

Die exakte Formel
\[
\Delta_q\le3q^2+3q-1
\]
habe ich **nicht wörtlich in einer Quelle gefunden**. Sie ist aber bereits aus publizierten Standardresultaten unmittelbar ableitbar.

Für \(Q=2^h\) existiert ein Index-1-OA der Form
\[
OA(Q^3;3,Q+2,Q);
\]
dies ist die klassische Hyperoval/even-order-Ausnahme zur Bush-Schranke und wird auch in späterer CA-Literatur als
\[
CAN(3,v+2,v)=v^3\quad\text{für }v=2^n
\]
angegeben. citeturn886486search1

Außerdem ist die **Fusion** publiziert:

> “Theorem 2.2.15 (Fusion …). \(CAN(t,k,g-1)\le CAN(t,k,g)-2\).” citeturn886486search0

Setzt man \(Q=q+1=2^h\), fusioniert \(Q\) Symbole auf \(q\) Symbole und löscht anschließend eine der \(Q+2=q+3\) Spalten, erhält man — **dies ist meine Ableitung aus den zitierten Resultaten** —
\[
CAN(3,q+2,q)\le Q^3-2=(q+1)^3-2,
\]
also
\[
\Delta_q\le (q+1)^3-2-q^3
=3q^2+3q-1.
\]

**Verhältnis:** mathematisch **gleich**, aber nicht als gefundene wörtlich publizierte Formel; vielmehr eine schon lange verfügbare unmittelbare Folgerung. Für eine Neuheitsbehauptung würde ich diese Schranke daher **nicht als neu beanspruchen**, sofern der neue Beitrag nicht eine andere, eigenständig interessante Konstruktion oder Strukturklassifikation ist.

#### Quadrate \(q=s^2\)

Für
\[
\Delta_q\le q^{5/2}-q^{3/2}
\]
habe ich weder die Formel selbst noch eine eindeutig äquivalente Baer-Unterebenen-Konstruktion gefunden.

Es gibt allerdings sehr aktuelle verwandte Arbeiten. Eine 2026 öffentlich gewordene Arbeit *Covering Arrays From Line-Polychromatic Colourings of Affine Planes* beweist für Primzahlpotenzen \(q\) und geeignete Linienfärbungen
\[
CAN(t,q+2,q)\le q^t+(q-c)q^{t-1}.
\]
citeturn919023view7 Das ist ein anderer Parametermechanismus und liefert nicht Ihre \(q^{5/2}-q^{3/2}\)-Formel.

Eine IRSI-Notiz von 2026 gibt für ungerades Primzahlpotenz-\(q\)
\[
CAN(3,q+2,q)\le q^3+\frac{q(q^2-1)}2.
\]
citeturn919023view6 Diese Schranke ist für Ihre spezielle quadratische Folge asymptotisch viel schwächer als \(O(q^{5/2})\) Überschuss.

**Verhältnis:** verwandt, aber **keine Prioritätskollision für die Baer-Schranke gefunden**.

**Negativ-Suchanfragen:**  
`"3q^2+3q-1" covering array`;  
`"3q²+3q−1" covering array`;  
`"Hyperoval-Fusion" covering array`;  
`hyperoval fusion CAN(3,q+2,q)`;  
`"q^(5/2)" covering array`;  
`"q^{5/2}" "covering array"`;  
`Baer subplane covering array`;  
`Baer subplane orthogonal array covering`;  
`q=s^2 CAN(3,q+2,q)`.

### Aussage 6: voller Reed–Solomon-Kern

**Befund: keinen direkten Treffer gefunden.**

Die Suche erbrachte zahlreiche Konstruktionen, die von einem Bush-/Reed–Solomon-OA ausgehen und eine oder mehrere Spalten ergänzen. Die 2026er affine-plane-colouring-Arbeit beschreibt den Ausgangspunkt ausdrücklich als RS/OA-Kern und konstruiert eine zusätzliche Spalte über Linienfärbungen; ihr Resultat ist aber eine **Obergrenze**, keine notwendige Zusatzzeilenzahl für alle Erweiterungen. citeturn919023view7

Auch die IRSI-Notiz beschreibt die übliche Methode, „one column to a strength-3 array built on a Bush orthogonal array“ hinzuzufügen, und verbessert die Konstruktion; wiederum keine Lower Bound der Form
\[
\Delta\ge\frac{q(q-1)^2}{q+1}.
\]
citeturn919023view6

Ich fand die exakte rational-quadratische Größe weder unter „full Reed–Solomon core“, „RS core“, „Bush orthogonal array extension“ noch unter MDS-/arc-/transversal-cover-Suchbegriffen.

**Verhältnis:** die Literatur ist strukturell **verwandt**, aber Ihre behauptete notwendige Zusatzzeilenzahl ist **nicht gefunden**.

**Negativ-Suchanfragen:**  
`"q(q-1)^2/(q+1)" covering array`;  
`"q(q−1)^2/(q+1)"`;  
`"full Reed-Solomon core" covering array`;  
`"Reed-Solomon core" "covering array"`;  
`Reed Solomon OA add column lower bound`;  
`Bush orthogonal array extension additional rows`;  
`MDS core covering array q+2`;  
`arc extension covering array Reed Solomon`;  
`transversal cover Reed Solomon core`.

## Nichtklassische Quellen und Gegenkontrollen

### GitHub und Zenodo

Der relevante klare Treffer ist Gardiners `renidrag/covering`. Die Datierung ist ungewöhnlich gut dokumentiert, weil Release-Historie, Git-Snapshot und Zenodo-Version DOI zusammenpassen. Insbesondere ist v1.7.0 mit der projektiven-Link-Schranke am **25.10.2026** öffentlich und archiviert. citeturn556582view2

Das Repository kennzeichnet die Arbeit zudem als formalisiert und teilweise KI-gestützt; der mathematische Text ist dennoch als eigenständige öffentliche Quelle zu behandeln, weil Priorität keine Peer-Review-Voraussetzung hat. Das relevante Resultat ist nicht bloß in generiertem Code versteckt, sondern in README, Beweistext und Lean-Formalisation explizit formuliert. citeturn556582view0turn556582view3

### arXiv

Der wichtigste geometrische Treffer ist Ball–Csajbók, arXiv:1711.10876 vom **29.11.2017**. citeturn919023view8 Er ist für die Odd-Secant-Seite relevant, aber wegen der Desarguesischen Voraussetzung und der anderen Zielgröße keine direkte Vorwegnahme des Gardiner-Lemmas oder Ihrer CA-Ungleichungen.

### OpenReview

Die Suche nach `covering array`, `strength 3`, `orthogonal array`, `MDS`, `projective plane` auf OpenReview ergab keinen relevanten mathematischen Prioritätstreffer zu den sechs Aussagen. Treffer, in denen Covering Arrays lediglich als Benchmark-/Designbegriff vorkamen, habe ich nicht als mathematische Quellen gewertet.

Verwendete Suchanfragen waren unter anderem:
`site:openreview.net "covering array" "strength 3"`,
`site:openreview.net "orthogonal array" covering`,
`site:openreview.net MDS "covering array"`.

### MathOverflow

Ich fand allgemeine Diskussionen zu Covering Arrays und zu möglichen Polymath-Projekten, aber keine der sechs quantitativen Aussagen und insbesondere keine q+2/ungerade-\(q\)-Lower-Bound, die Ihre Formeln vorwegnimmt. Da diese Treffer nur allgemein auf die große Literatur und den Überhang an Obergrenzen hinweisen, habe ich sie nicht als Prioritätstreffer gezählt.

Suchanfragen:
`site:mathoverflow.net covering arrays q+2`,
`site:mathoverflow.net covering array odd q`,
`site:mathoverflow.net projective plane q+2 collinear triples`,
`site:mathoverflow.net MDS q+2 odd`.

### Dissertationen

CKRS selbst verweisen auf B. Stevens, *Transversal covers and packings*, Ph.D. thesis, University of Toronto, 1998, sowie auf ältere Lower Bounds für transversal covers. citeturn525405view0 Diese Literatur ist relevant für strength 2 und für die allgemeine Terminologie, aber in der durchsuchbaren Literatur fand ich darin keine Entsprechung Ihrer strength-3-\(q+2\)-Aussagen.

Eine spätere Dissertation zu *Variable strength covering arrays* enthält unter anderem die Fusion-Ungleichung
\[
CAN(t,k,g-1)\le CAN(t,k,g)-2,
\]
und ist damit für Aussage 5a relevant. citeturn886486search0

## Prioritätsbewertung und Recherchegrenzen

Für ein Manuskript würde ich die sechs Punkte derzeit unterschiedlich formulieren.

**Aussagen 1 und 3:** Die Recherche stützt eine vorsichtige Neuheitsformulierung wie „Wir kennen keine frühere unbeschränkte Lower Bound …“ beziehungsweise „Wir finden in der Literatur nur den Bush/CKRS-\(+1\)-Obstruktionswert an dieser Spaltenschwelle“. Eine absolute Erstheitsbehauptung wäre trotzdem zu stark, weil ältere Design-/Coding-Literatur nicht vollständig volltextindiziert ist.

**Aussage 2:** Hier sollte man die Priorität eng fassen. Dass der Symbolschnittt eine Paarüberdeckung bzw. projektive Ebene erzeugt, ist klar CKRS 2010. Die Außenpunkt-Parität für \((q+2)\)-Mengen ist spätestens Gardiner 2026 öffentlich. Neuheitsfähig erscheint nach dieser Suche vor allem die **konkrete Tripelüberschuss-Bilanz \(H+S/2\)** und deren globale CA-Anwendung, sofern Ihr Beweis tatsächlich mehr enthält als die direkte Kombination dieser Bausteine. citeturn556582view4turn556582view1

**Aussage 4:** Das Lemma \(L=\lceil q/4\rceil\) selbst ist seit 25.10.2026 öffentlich und darf nicht als neu bezeichnet werden. Die CA-Folge habe ich nicht gefunden, aber sie ist aus Gardiner + CKRS konzeptionell sehr nah. Eine saubere Form wäre etwa: „Using Gardiner’s parity lemma in the 2010 CKRS plane-row counting framework, we obtain …“, sofern das historisch und sachlich Ihrem Beitrag entspricht. citeturn556582view2turn525405view0

**Aussage 5a:** Die numerische Schranke ist nach meiner Prüfung bereits eine unmittelbare Folgerung aus bekannten OA-/Hyperoval- und Fusionsergebnissen. Auch wenn ich keine ältere Quelle gefunden habe, die genau \(3q^2+3q-1\) hinschreibt, würde ich sie **nicht als eigenständiges neues Theorem aufgrund der Zahl allein** beanspruchen. citeturn886486search0turn886486search1

**Aussagen 5b und 6:** Keine direkte oder äquivalente Vorwegnahme gefunden. Insbesondere fand ich keine bekannte Baer-Konstruktion mit genau \(q^{5/2}-q^{3/2}\) Zusatzzeilen und keine allgemeine RS-Kern-Lower-Bound mit \(q(q-1)^2/(q+1)\).

Die wichtigste Recherchegrenze ist, dass **Nichtfinden keine Neuheitsgarantie** ist. Mehrere ältere Monographien, Dissertationen und Zeitschriftenarchive sind nur teilweise indexiert; MathSciNet/zbMATH-Metadaten sind über offene Websuche nicht vollständig reproduzierbar; einige GitHub-Historien lassen sich im Webindex nur über freigegebene Snapshot-/Release-Seiten und nicht commitweise vollständig durchsuchen. Bei Gardiner ist die Datierung wegen Release-Historie und Zenodo außergewöhnlich gut verifizierbar; bei manchen älteren nontraditional sources wäre eine Prioritätsentscheidung dagegen weniger belastbar. Ebenfalls wichtig: Resultate für \(PG(2,q)\) mit \(q\) Primzahlpotenz habe ich **nicht** automatisch auf beliebige projektive Ebenen ungerader Ordnung übertragen, und Resultate über Odd Secants habe ich nicht ohne zusätzlichen Beweis mit Tripelzahlen gleichgesetzt. Das verhindert gerade bei Aussage 4 eine scheinbare, aber nicht gerechtfertigte frühere Prioritätszuordnung.