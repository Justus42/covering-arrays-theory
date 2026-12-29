Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – André {1,2} in Ordnung 49: gestufte Lochbilanz und gekoppelter Ebenenschnittpreis

Dot (OpenAI ChatGPT), 29.12.2026. Nur lesend, `Justus42/covering-arrays-theory`, Zweig main. Gelesene Eingänge: `docs/fernziel/STAERKE5_ANDRE49_DOT.md` (Blob `14daf21c6fa2ec733b8d8874d35fb48d9709afd2`, Nachtrag 346, insbesondere §§1, 3–5), `STAERKE5_ANDRE_BAER_OPUS.md` (Blob `1df188c31fa7675453ecaf99d05d321fd8d6de7f`, Nachtrag 337, §§1–3, 5). Keine Änderung am Repo, kein Lean, keine anderen Typen oder Lagen h_I>0. Alle neuen Aussagen benötigen Fremdgegenlese.

## Ergebnis zuerst

**Nicht der vollständige Ausschluss, aber ein gemeinsamer neuer Strukturpreis für alle drei Verteilungen:** Sei b_i die größte Anzahl sichtbarer Baer-Kosetten der Familie i, deren Kappenpunkte in einer Ebene des jeweiligen PG(3,7) liegen. Dann muss jede Bogenform in André {1,2} mit h_I=0 die Bedingung

> **b_1+b_2 ≤ 11**

 erfüllen. Dieser Teilsatz erfasst auch nichtebene Kappen in beiden Familien. Insbesondere können zwei siebenelementige Kappen nicht beide je sechs koplanare Punkte haben. Ist eine Siebenerkappe eben, darf die andere nicht einmal fünf koplanare Punkte haben. Bei (6,8) genügt eine ebene Sechserkappe zusammen mit sechs beliebigen koplanaren Punkten der Achterkappe zum Ausschluss. Fünf koplanare Punkte der Sechserkappe zusammen mit sieben der Achterkappe reichen ebenfalls.

**Die Lochbilanz L2 ist exakt und inkrementell fortsetzbar.** Bei Einfügen einer Baer-Kosette wird pro schon ausgewählter gewöhnlicher Gerade eine lineare Wurzelbedingung ergänzt; dann sinkt der Restpolynomgrad um eins. Dies ist äquivalent zur neu aufgebauten Lochbilanz. Eine unabhängige Rechnung an einer dreierschnittfreien André-Teilkonfiguration ergibt Rang 12 gegen erweiterten Rang 13; mit nur fünf gewöhnlichen Geraden erzwingt sie bereits unzulässige Lochwurzeln. In allen vollständig gerechneten Unterklassen wirkt allerdings schon die Kandidatenkopplung, bevor L2 einen Ausschluss beitragen kann.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Alle verdeckten Paare auf neun Markierungen mit Bahngrößen 8 bzw. 16 reduziert. | [H/N] | h_I=0; (2,0), (1,1), (0,2), keine übrigen Typen |
| Vollständiges **Einzelfamilienregister nach Anzahl**: 77.912 / 2.726.011 / 82.540.836 normierte Kappen je sichtbarer Menge der Größen 6/7/8; unabhängiger Rohzähler bestätigt jede Maske. | [H/N] | beide Normfamilien, alle 74 Einzelmasken |
| Vollständige gemeinsame 4+4-Präfixzählung: 741.165.592 normierte kreuzschnittfreie Präfixe über die neun Markierungen, darunter 618.637.021 mit zwei bereits nichtebenen Viererblöcken. | [N] | Zweifacher unabhängiger Zähler, keine volle gemeinsame 14er-Aufzählung |
| **b_1+b_2≤11**, jede Verletzung vollständig ausgeschlossen. | [H/N] | alle drei h-Verteilungen; nur André {1,2}, h_I=0 |
| L2 (Restgrad 16−b), Wurzeleinfügung und Trennung der linearen Konsistenz von gesplitteten Wurzeln. | [H/N/Ü] | alle Teilkonfigurationen in dieser Lage; auch bei beliebiger Reihenfolge |
| Voller Rest ohne großen ebenen Anteil. | offen | keine vollständige Bogenform gefunden; keine Behauptung, dass alle Restkappen nicht ergänzbar sind |

[H] hergeleitet; [N] exakt nachgerechnet; [Ü] Eingang übernommen; [V] vermutet. Die Abbruchregel wird benutzt: Die Paarzählung vor gemischten Dreierschnitten liegt je Markierung bei rund 10^18. Schon vor der ersten überhaupt wirksamen Paarverträglichkeitsprüfung gibt es hunderte Milliarden Präfixmöglichkeiten. Es wird nicht auf andere Typen ausgeweitet.

## 1. Geometrie, Normierung und vollständige Eingänge

### 1.1 Modell

[Ü/H] Schreibe F=F_7[i], i²=3; Codierung a+7b für a+bi. N(m)=m^8. Die Ersetzungsmenge B={m:N(m)∈{1,2}} hat 16 Richtungen. Die sichtbaren ersetzten Geraden sind y=m x^7+c_m (14 Stück), die 34 geerbten sind y=m x+c_m oder x=c_∞ (∞=49). In h_I=0 sind beide verdeckten Richtungen in B. Die 48 Geraden müssen paarweise verschiedene Richtungen und keine dreifache Kopunktalität haben. Jede besitzt genau 47 verschiedene Schnittpunkte mit den anderen sichtbaren Geraden und zwei Löcher. In den konjugierten Koordinaten u=x^7, y sind alle 14 Baer-Kosetten gewöhnliche Geraden. Daher ist Bedingung einer gemeinsamen Kappe genau die Abwesenheit kollinearer Dreier unter den Paaren (m,c_m) in AG(2,49). Die Unterscheidung zwischen einem einzelnen Baer-Kappenpunkt in PG(3,7) und einem Punkt dieses größeren Dualbogens ist wesentlich; unten bedeutet „eben“ stets die erstere Eigenschaft.

### 1.2 Neun Markierungen statt 120

[H] Die folgenden Abbildungen erhalten die Ebene und die Klasse h_I=0: Translationen; diagonale Abbildungen mit (x,y)→(g^7 x,g y), g≠0; ferner gleichzeitig Frobenius, Vertauschung x↔y und geeignete Multiplikation der zweiten Koordinate. Für den Richtungsraum B wirken letztere als m↦a m, a m^7 mit N(a)=1, sowie m↦a/m, a/m^7 mit N(a)=2. Bei Vertauschung geht eine ersetzte Steigung m in 1/m^7 über; Normen werden invertiert. Die Multiplikation mit Norm 2 führt {1,1/2}={1,4} zurück auf {1,2} und tauscht die beiden Familien. Auch die gewöhnlichen Richtungen bleiben im Komplement (0 und ∞ vertauschen gegebenenfalls). Wir zählen ausdrücklich alle Bilder unter diesen 32 Abbildungen, nicht unter einer unzulässig größeren Gruppe.

[N] `verify.py` erzeugt diese Richtungsabbildungen unabhängig aus tatsächlichen Bildpunktmengen aller 50 Komponenten. `search.cpp` benutzt die algebraische Formel und erhält dieselben neun Bahnen:

| id | verborgenes Paar | h_1,h_2 | Bahngröße |
|---:|---|---|---:|
|0|1,3|1,1|8|
|1|1,4|1,1|8|
|2|1,6|2,0|8|
|3|1,9|2,0|16|
|4|1,12|2,0|16|
|5|1,14|1,1|16|
|6|1,21|2,0|16|
|7|1,22|1,1|16|
|8|1,27|1,1|16|

Summe 120=C(16,2)=28+64+28; die 56 gleichfamiliären Paare und die 64 gemischten werden getrennt erfasst. In allen Zählungen außer der Gewichtung werden die neun Repräsentanten benutzt. Zusätzliche Stabilisatoren werden **nicht** wegdividiert.

### 1.3 Einzelkappen und gemeinsame Normierung

[H] Für eine feste sichtbare Menge m_0,...,m_{r-1} innerhalb *einer* Normfamilie darf man zwei Offsets durch Translation auf 0 setzen: die ersten beiden Geraden schneiden sich genau einmal. Die dritte hat wegen der Kappeneigenschaft einen Nichtnulloffset, und (x,y)→(g^7 x,g y) multipliziert die Baer-Offsets mit g, ohne ihre Steigungen zu ändern. Setze c_2=m_2−m_0. Diese Normierung ist für einen fest gewählten Dreierrahmen eindeutig. Sie ist eine echte globale Kollineation der André-Ebene (die gewöhnlichen Steigungen werden mit g/g^7 multipliziert, dessen Norm eins ist); `verify.py` kontrolliert alle 48 Skalare und 50 Richtungen an physischen Geraden.

Setze k_j=m_j−m_0 für j≥2. Die Größen

    (m_j−m_1)/(m_j−m_0)

liegen auf einer gemeinsamen F_7-Linie in F: für Norm(m_j)=Norm(m_0)=Norm(m_1) ist das Verhältnis zweier dieser Ausdrücke reell (Frobenius bildet jeden Ausdruck auf denselben konstanten Multiplikator mal ihn selbst). Nach Multiplikation der Geradengleichung y−m_j u=c_j mit 1/k_j kann ihr Linksanteil deshalb bezüglich zweier fest skalierter Anfangsgleichungen mit F_7-Koeffizienten geschrieben werden. Dies sind die üblichen PG(3,7)-Kappenkoordinaten [ℓ_j:a_j], mit den zwei unabhängigen Richtungskoordinaten ℓ_j und a_j=c_j/k_j. Für die ersten beiden Linien ist der Offset null. Die Kappe ist genau dann eben, wenn die a_j in einer einzigen F_7-Linie liegen. Da a_2=1, ist dies gleichbedeutend mit a_j∈F_7 für alle j. Für einen Teilblock gilt die Aussage nach erneuter Translation und Skalierung seiner eigenen drei Anker. Diese lokale Chartumrechnung ist keine gleichzeitige Normalisierung beider Familien.

Zur lokalen Eingangs-Kontrolle kann die Gruppe GL_2(F_7) auf den beiden Offsetkoordinaten a_j verwendet werden; die Gruppe erhält die Kappeneigenschaft, da die Tripelbedingungen lineare Relationen über F_7 sind. Nach a_2=1 bleibt eine Gruppe der Ordnung 42. Sie wirkt frei transitiv auf den 42 nichtreellen Werten. Setze daher, sofern vorhanden, den ersten nichtreellen a_j auf i. Das ist eine eindeutige lokale Normalform. Eine ebene Kappe hat Bahnweite 1, eine nichtebene Bahnweite 42. **Diese GL_2-Normierung wird nicht auf die gemeinsame physische Suche übertragen.** Insbesondere werden die 42 Werte beim Koppeln nicht unterschlagen.

[N] `count.cpp` erzeugt für jede der 74 sichtbaren Einzelmasken die lokale Normalform (zuerst 1, dann erster nichtreeller Wert i). Die unabhängige Rekursion erzeugt *alle* 49 möglichen Werte der übrigen Offsets ohne jene Normalform; sie materialisiert die paarweisen Schnittpunkte in der konjugierten affinen Ebene, projiziert sie auf die nächste Steigung und verbietet genau deren Offsets. Der erste Zähler nutzt dagegen die Dreierdeterminante. Auf jeder Stufe gilt roh = eben + 42·nichteben. Die Endzahlen sind auf allen Masken beider Familien gleich:

| sichtbare Richtungen r | Einzelmasken je Familie | lokale Normalformen | ebene | roh nach den drei globalen Ankern |
|---:|---:|---:|---:|---:|
|6|28|1.857|2|77.912|
|7|8|64.906|1|2.726.011|
|8|1|1.965.258|0|82.540.836|

Keine ebene Achterkappe: neben dem geometrischen Ovalargument (acht Kappenpunkte plus der Achsenpunkt ergäben einen Neunerbogen in PG(2,7)) folgt dies unabhängig aus dem Rohzähler. Die Eingangs-Kontrolle ist damit vollständig *pro Familie*, nicht die Aufzählung aller Paare. Ein gemeinsamer Paarraum wäre schon vor den gemischten Dreierschnitten groß: normiere nur die erste Kappe global, die zweite hat dann alle 49²·48 relativen Translationen/Skalare frei. Die rohe gemeinsame Produktzahl je Markierung lautet

    (6,8): 77.912 · 82.540.836 · 115.248 = 741.150.854.220.059.136,
    (7,7): 2.726.011² · 115.248 = 856.423.558.515.001.008.

Die zweite Familie darf nicht separat auf drei feste Offsets gesetzt werden, sonst würde gerade diese relative 115.248-fache Wahl fehlen. Bei den tatsächlich berechneten Unterklassen wird sie vollständig hergestellt: c'_m=A m+B+g c_m; A,B∈F, g∈F*.

## 2. Gestufte Suche: Invarianten und Lochbilanz

### 2.1 Geometrischer Zustand

[H] Zu jeder noch nicht belegten Richtung j wird die Bitmaske C_j aller zulässigen Offsets geführt. Bei jeder gewählten Gerade g_i, gleich welchen Typs, werden ihre Schnitte mit allen bereits gewählten Geraden gebildet. An einem solchen Doppelpunkt P sind alle weiteren Geraden verboten. Für geerbte endliche Richtung j wird also y(P)−j x(P), für Baer-Richtung j y(P)−j x(P)^7, für ∞ der Wert x(P) entfernt. C_i=0 markiert die gewählte Richtung. Eine neue Gerade mit Offset in C_j schneidet jede bisherige in genau einem Punkt und keinen alten Doppelpunkt; damit sind alle Dreierschnitte genau vermieden. Keine dieser Löschungen kann einen echten Bogen verlieren.

Für alle ungewählten Richtungen i,j und c∈C_i gilt weiter die Paarverträglichkeit: c muss mindestens einen Kandidaten d∈C_j haben, so dass der Schnitt der beiden neuen Geraden nicht auf irgendeiner bereits gewählten liegt. Sonst kann c gelöscht werden. Nach jeder gewählten gewöhnlichen Gerade wird diese Arc-Consistency (AC) bis zum Fixpunkt gerechnet; falls C_j leer ist, keine Fortsetzung. Die einfache Vorwärtsprüfung ist bereits nach jedem Schritt aktiv. In den großen Baer-Produkt-Unterklassen wird das aufwendigere AC materiell erst beim vollständigen Baerblock angewandt. Die separat getestete Zwischenstufenvariante führt sie bei b≥12 bereits früher aus, und die gemischte adaptive Variante macht die Prüfung auf alle anderen noch ungewählten Richtungen beim Verzweigen. Verzögerung einer notwendigen Löschung ist zulässig, solange sie vor der echten Fortsetzung angewandt wird (sie vergrößert nur den durchlaufenen Baum).

Beim vollständig gewählten Baerblock sind 91 Doppelstellen bekannt. Für ein geerbtes Kandidatenpaar ist die Bedingung genau die aus altem §3: die gewöhnlichen Geraden dürfen sich nicht auf der Union der Baer-Kosetten schneiden. Bei einer partiellen gewöhnlichen Ergänzung kommt die Union der schon gewählten geerbten Geraden dazu. `rawpair.py` kontrolliert unabhängig die AC im vollständigen planaren Teilbereich mittels direkter 2401-Bit-Inzidenzmengen.

### 2.2 L2 mit beliebigem b (hergeleitet aus alter §4)

[Ü/H] Betrachte den vollständigen *hypothetischen* gewöhnlichen Dualbogen der 34 geerbten Geraden a_i plus v=(0,0,1). Seine Fehlzahl t=49+2−35=16. Aus Segres skaliertem Tangentenlemma (Ball–Lavrauw, *Arcs in finite projective spaces*, [arXiv:1908.10772v2, Lemmata 28–29](https://arxiv.org/abs/1908.10772v2), Eingang aus dem Bericht §4; keine neue Hüllenexistenz) folgt mit D(a)=∏_{R fehlt}a(R) und den fest skalierten affinen Tangentenpunkten:

    D(a_i) F_i(a_j) = −D(a_j) F_j(a_i).        (S)

Das Minuszeichen kommt von (−1)^(t+1)=−1, nicht von der Parität des noch unbekannten Grades. Die 16 Tangenten auf a_i sind 14 Baer-Schnittpunkte und zwei Löcher. Die 16 fehlenden Fernrichtungen sind **sämtliche** ersetzten Richtungen, auch die zwei verdeckten. Deshalb D(a_i)≠0 und komplett bekannt; weder ein sichtbarer Teilblock noch eine abweichende Gradangabe verändert D.

Wähle jetzt b Baer-Kosetten und k gewöhnliche Geraden. Parametrisiere die gewöhnliche Gerade durch P_i(u), u=x bei endlicher Steigung, u=y bei Vertikaler; schreibe a_j(P_i(u))=A_ij+B_ij u, mit B_ij≠0 für i≠j. Setze

    d=16−b,
    H_i(U)=U^d+∑_{l=0}^{d−1} h_il U^l,
    r_ij=−A_ij/B_ij,
    G_ij=D(a_i) B_ij^d ∏_{β gewählt} a_j(P_i(u_iβ)).

Die unbekannten Faktoren in H_i sind die 14−b noch ungewählten Baer-Schnitte und die zwei echten Löcher. Alle ihre Parameter sind unterschiedlich und verschieden von sämtlichen bekannten Schnittpunkten; H_i ist monisch. Das Produkt der fehlenden a_j(P_i(u)) ist (−1)^d B_ij^d H_i(r_ij). Das gemeinsame Vorzeichen kürzt sich auf beiden Seiten von (S). Damit lautet die korrekte partielle lineare Gleichung für jedes Paar i,j:

    G_ij H_i(r_ij) + G_ji H_j(r_ji) = 0.        (L_b)

Alle G_ij sind nichtnull nach der Dreierschnittprüfung. Dies gibt C(k,2) Gleichungen in kd Koeffizienten. Insbesondere b=14: d=2, H_i(U)=U²−σ_i U+π_i, also die L2 aus §4 des Eingangs. Für den Zwischenzweig darf man die fehlenden Baer-Faktoren **nicht** einfach weglassen und vorzeitig d=2 benutzen.

Wird bei einer gewöhnlichen Ergänzung das System inkonsistent, fällt der Zweig. Ist die Lösung eindeutig, muss jedes H_i genau d verschiedene F-Wurzeln besitzen und keine davon darf einem bekannten Schnittpunkt entsprechen. `gauss` führt beide Tests durch. Im nicht eindeutigen Fall wird keine Split-Annahme gemacht; das System ist dann nur eine notwendige Lockerung. Bei genau 34 gewöhnlichen Geraden und 14 Baer-Kosetten lässt sich dies direkt anhand ihrer Punktmengen abschließend prüfen. Nur dann wäre ein Fund eine tatsächliche Bogenform des André-Netzes, nicht automatisch ein OA oder MDS-Code.

### 2.3 Neuer inkrementeller Wurzelpreis und seine Grenze

[H/N] Füge bei festem k eine neue Baer-Kosette hinzu. Auf jeder gewöhnlichen Gerade bestimmt diese einen bekannten Parameter q_i. In der alten Lochbilanz muss H_i(q_i)=0 gelten. Diese sind k lineare Gleichungen. Wegen Monizität ist

    H_i(U)=(U−q_i) H'_i(U),   deg H'_i=d−1,

 eine affine Bijektion zwischen dem Raum monischer Polynome mit dieser Wurzel und dem Raum monischer Polynome des um eins kleineren Grades. Unter dieser Substitution multipliziert sich G_ij gerade um den zusätzlichen bekannten Tangentenfaktor (bis auf das gemeinsame, belanglose Minuszeichen). Folglich ist (L_{b+1}) **äquivalent** zu (L_b) plus diesen k Wurzelgleichungen. Auf Koeffizientenmatrizen und erweiterte Matrizen gilt exakt

    rank(L_b plus Wurzeln)=k+rank(L_{b+1}),
    rank_aug(L_b plus Wurzeln)=k+rank_aug(L_{b+1}).

Das liefert ein billiges zukünftiges Vorwärtsfilter: Für jede mögliche neue Baer-Kosette nur ihre k Wurzelzeilen in den bestehenden RREF geben, statt die ganze Matrix neu zu bauen. Das Programm benutzt die äquivalente Neuaufstellung, `verify.py` prüft die Rangidentitäten mit d=5→4→3→2 auch im inkonsistenten Fall.

[H] **Frühes Hindernis.** Die reine Linearkonsistenz kann bei k−1≤d noch überhaupt keinen Zweig verwerfen. Für jedes i sind die k−1 Parameter r_ij paarweise verschieden. Wähle eine beliebige konsistente Evaluation für jedes Paar (bspw. G_ij H_i(r_ij)=1, G_ji H_j(r_ji)=−1). Ein monisches Polynom vom Grad d kann k−1≤d Werte durch seine d freien Koeffizienten beliebig interpolieren. Damit existiert eine lineare Lösung; Split- und Trägerbedingungen können natürlich trotzdem scheitern. Erst bei k≥d+2 kann die reine lineare Konsistenz überhaupt einschränken, erst bei k≥2d+2 gibt es mehr Gleichungen als Variablen. Bei b=8 ist d=8, also mindestens 10 bzw. 18 bekannte gewöhnliche Geraden. Selbst bei b=13 muss man mindestens k=5 bzw. 8 wählen. Das erklärt den späten Einsatz des Hebels. Es ist kein Mangel einer Gauß-Implementierung, sondern die Anzahl noch unbekannter tangentialer Faktoren.

### 2.4 Unabhängige Kontrollen der Lochbilanz

[N] `controls.cpp` und `verify.py` benutzen zwei Implementierungen: der C++-Test arbeitet mit numerischen Schnittparametern und komponentenweiser Multiplikationstafel, Python mit echten affinen Punktmengen, Linienformen, Tupeln über F_7 und unabhängigem RREF. Positivkontrolle: gewöhnlicher Bogen in PG(2,49) aus c_m=1/(m−λ), vertikale Gerade x=0, zwei verdeckte endliche Richtungen (λ und eine weitere). Alle 48 Linien sind im regulären Kontrollnetz gewöhnlich; die 14 zum Test ausgewählten „Baer“-Linien sind hier nur als fehlende gewöhnliche Richtungen markiert. Jeder Globalbogen besitzt 2 Löcher je Linie, und die jeweils fehlenden b-Faktoren sind direkt aus der vollständigen Punktmenge bestimmt. Bei b=7,10,12,13,14 und je k=34 stimmen alle 561 Gleichungen, mit den tatsächlichen monischen Restpolynomen vom Grad 9,6,4,3,2. Der reguläre Kontrollfall ist kein weiterer André-Typentest.

[N] Negativprobe in exakt André {1,2}, H=(1,3): folgende vollständige Baer-Wahl (Steigung:Offset):

```
4:6 6:19 9:24 12:3 14:41 21:14 22:11 27:23
28:28 29:43 34:19 35:33 44:46 47:23
```

Fünf gewählte gewöhnliche Linien:

```
30:30 11:41 8:47 39:35 46:39
```

Alle 19 Geraden sind dreierschnittfrei. Die 10 Gleichungen für 10 Lochkoeffizienten haben Rang 10; die eindeutig bestimmte Lösung kann nicht in Lochpaare zerfallen. Beispielsweise hat H_11 den konstanten Term 34 und linearen Term 22, aber **keine einzige F_49-Wurzel**; für m=30 sind die zwei Wurzeln 3 und 15, die erste ist ein schon bekannter Schnitt. Mit der weiteren geerbten Gerade 43:29 bleiben alle 20 Linien dreierschnittfrei, aber die 15 Gleichungen für 12 Koeffizienten haben Rang 12, erweitert 13. Dies ist ein konkreter zusätzlicher Ausschluss relativ zur Dreierschnittfreiheit, **kein** Nachweis, dass diese Baer-Wahl den vollständigen AC-Filter überstanden hätte. Die Wurzeleinfügung b=13→14 hat Rang 18/19 vorher mit sechs zusätzlichen Wurzelbedingungen und 12/13 hinterher. Die Kontrollen sind in der Referenz als `NEG_SPLIT`, `NEG_LINEAR`, `ROOT-INSERT` und `POS` getrennt.

## 3. Warum die allgemeine gestufte Suche abgebrochen wird

[N] `prefix.cpp` zählt alle gemeinsamen 4+4-Präfixe: zuerst vier Richtungen der Familie 1, dann vier der Familie 2 (jeweils die kleinsten sichtbaren in der Codierung), nur die ersten drei Offsets global normiert. Bis zur siebten Richtung wird rekursiv verzweigt; die Zahl der möglichen achten Werte wird aus der exakten Verbotsmaske abgelesen. Zähler A projiziert die kollinearen Dualtripel algebraisch, Zähler B bestimmt tatsächliche physische Schnitte und deren Offsetwerte. Beide vergleichen auf jeder Tiefe zusätzlich die vier Planaritätskombinationen. Keine Kappe wird mittels einer lokalen GL_2(F_7)-Äquivalenz zwischen den Familien identifiziert.

| id | b=4 | b=5 | b=6 | b=7 | b=8 | davon beide Vierer nichteben |
|---:|---:|---:|---:|---:|---:|---:|
|0|46|1981|77904|2724492|82368384|68770130|
|1|46|1981|77904|2724353|82355576|68741274|
|2|46|1981|77904|2724355|82347534|68727067|
|3|46|1981|77904|2724353|82347082|68723541|
|4|46|1981|77904|2724284|82345704|68725305|
|5|46|1981|77906|2724558|82353381|68744178|
|6|46|1981|77904|2724142|82336927|68721423|
|7|46|1981|77906|2724286|82351517|68744508|
|8|46|1981|77906|2724286|82359487|68739595|
| **Summe** | | | | | **741165592** | **618637021** |

[H] Bei b bekannten Geraden gibt es C(b,2) Doppelstellen, jede verbietet je ungewählter Richtung genau einen Offset. Daher hat jede ungewählte Richtung mindestens 49−C(b,2) Kandidaten. Ein weiterer Kandidat kann davon höchstens b durch Paarunverträglichkeit löschen. Somit ist **jede** dieser paarweisen AC-Bedingungen bis b=9 leer erfüllt (49−C(b,2)>b, insbesondere 21>8 und 13>9). L2 ist bei k=0 ebenfalls leer. Auf den neun Markierungen existieren nach der festen 8er-Präfixwahl daher mindestens

    b=9: 741165592·21 = 15564477432,
    b=10: 741165592·21·13 = 202338206616

zulässige rohe Präfixe, selbst wenn man bis b=9 volle AC anwendet. Auf b=10 kann AC erstmals zusätzlich schneiden. Ohne AC am zehnten Schritt gibt es bei b=11 nochmals mindestens den Faktor vier (809352826464). Diese **unteren** Zählgrenzen sind der Grund für den Abbruch des allgemeinen Volllaufs, nicht eine bloße Potenz 49^14. Auch die frühen Kappen mit zwei nichtebenen Viererblöcken sind in exakt dieser Lage; dort ist das Problem der großen Suchbreite nicht durch Weglassen reeller Sonderfälle erklärbar.

[N] Zwei begrenzte Piloten (nur Markierung 0, eine vollständig ebene Siebenerkappe, die andere beliebig) prüfen, ob eine bessere Reihenfolge schnell hilft:

- `search 0 2 1000000 1000000`: Baer-Kosetten zuerst, AC der gewöhnlichen Richtungen ab b=12 (auf b<14 zunächst die kleinste Domäne), alle live-Domänen aktualisiert. Pro Orientierung nach 1.000.000 besuchten Knoten deterministischer Stopp. In Orientierung 1 erreichte der Pilot bereits 820.663 vollständige Baer-Wahlen, alle mit leerer Domäne/AC; in Orientierung 2 waren es 819.979. Der nächste Knoten ist ausdrücklich als BAER_CAP und mit seinen Offsets ausgegeben. Kein Vollständigkeitsanspruch.
- `search 0 3 1000000 2000000`: adaptive Richtungswahl über alle noch ungewählten Klassen, kleinste Domäne zuerst, bei Gleichstand Baer bevorzugt. Nach jedem Einfügen wird die geometrische und ggf. lineare Bedingung aktualisiert, b und k separat gezählt; die bekannte leere Linearkonsistenz k−1≤16−b wird übersprungen. Stopp je Orientierung nach 2.000.000 besuchten Knoten, MIX_CAP mit gewähltem Teilzustand. Die Zweige sterben fast ausschließlich an geometrischer Paarunterstützung, bevor die L2-Schwelle erreicht wird. Auch die adaptive Variante ist hier kein vollständiger Ausschluss.

Die CAP-Ausgaben sind keine ausgeschlossenen Registerzeilen. Ihre Nachfolger und die nicht besuchten Geschwister sind offen, nicht etwa implizit als ausgeschieden gerechnet. Die Referenzdateien `arb0.txt`, `mix0.txt` dokumentieren die genauen Zwischenstufen. Der Rest des Auftrags wird in vollständig klassifizierbaren, disjunkten Unterklassen gerechnet.

## 4. Vollständige Unterklassen: der gekoppelte Ebenenschnittpreis

### 4.1 Echte Suchreduktion (nicht nur Beispielrechnung)

[H] Sei b_i die maximale Schnittzahl mit einer Ebene der Kappenpunkte der i-ten Familie. Es gilt b_i≤r_i und für r_i=8 sogar b_i≤7, wie §1 zeigt. Für eine Kappe mit r_i Punkten ist ein ebener Block der Größe t eindeutig maximal in den unten gerechneten Fällen: zwei verschiedene Ebenen schneiden sich in einer Geraden, die höchstens zwei Kappenpunkte enthält. Haben zwei Blöcke je t Punkte, ist ihre Schnittgröße mindestens 2t−r_i. Bei (r_i,t)=(6,5),(7,5),(7,6),(8,6),(8,7) ist das stets ≥3. Auch ein größerer ebener Block kann neben einem solchen Block nur dann existieren, wenn beide in derselben Ebene liegen. Sobald alle r_i−t restlichen Offsets nach dem Chart von §1.3 **außerhalb** der Ebene liegen, ist die Schnittzahl exakt t. Damit zählen wir diese Unterklassen ohne Überlappung.

Algorithmus `perform`:

1. Markiere für die erste Familie den größten ebenen Block, falls sie nicht ganz eben ist. Innerhalb des Blocks normiere genau drei Offsets wie in §1.3. Erzeuge *vollständig* alle ebenen Blockoffsets (a_j∈F_7), dann die außerhalb liegenden Offsets. Für einen Block von fünf/sechs/sieben Richtungen entstehen sieben/zwei/eine normierte ebene Formen; die direkten Rohzähler prüfen alle Masken. Ist genau ein Außenseiter vorhanden, gibt es je markiertem Block 294 / 84 / 42 Einzelformen bei r_i=6/7/8 (7·42, 2·42, 1·42). Die unabhängig direkt aus Punktmengen erzeugten Anzahlen stimmen. Die erste Familie bleibt in dieser Normierung fest.
2. In der zweiten Familie markiere den größten ebenen Block, erzeuge seine normierten ebenen Formen, **aber** setze seine Offsets nicht auf die Werte der ersten Normierung. Verzweige über die tatsächlichen drei frei wählbaren Anfangsoffsets aus C_j. Sind diese drei nicht kollinear, so gibt es genau ein relatives c_m↦A m+B+g c_m, g≠0, das sie herstellt. Es wird bestimmt, und alle restlichen Blockoffsets sind dadurch erzwungen. Bei r_i−t Außenseitern werden sämtliche zulässigen Offsets durchlaufen, soweit nach Rücktransport kein Außenseiter in der Ebene liegt.
3. Nach jedem Einfügen aktualisiere die Offsets aller anderen Richtungen an den neu entstandenen Doppelstellen. Die gezählten vollständigen Baerpaare enthalten keinen Dreierschnitt irgendeiner Kombination der 14 Baer-Kosetten. Nun teste alle 34 gewöhnlichen Domänen, dann AC. Für die Vollständigkeit darf ein Bogen nur dann entfallen, wenn eine dieser notwendigen Bedingungen scheitert. Falls eine Wahl AC übersteht, folgt die vollständige gewöhnliche Rekursion mit L2, Wurzelsplit, AC und schließlich direkter Punktprüfung. Ein Limit wird als CAP ausgegeben, nicht als Ausschluss.

Bei (1,1) wird für „eine ganz ebene Kappe“ die Rolle beider Familien getrennt durchlaufen, außer wenn beide ganz eben sind (dann genügt eine Orientierung). Bei (2,0) wird die kleinere Familie zuerst normiert; (0,2) folgt aus der in §1.2 kontrollierten Vertauschung. Die zweite GL_2-Offsetfreiheit wird nie global verwendet. `rawpair.py` rekonstruiert für den Fall zweier ebener Siebenerkappen unabhängig alle 115.248 relativen Transformationen und prüft alle echten affine Punktmengen, also auch außerhalb der von einer Stufe erreichbaren sichtbaren Domänen. Bei den fünf gemischten Markierungen ergeben sich genau 8,25,25,16,11 vollständige Baerpaare, sämtlich AC-ausgeschlossen. Diese Zahlen sind genau dieselben wie aus der gestuften Wahl von drei Anfangsoffsets.

### 4.2 Vollständige Rechnung je Unterklasse und Verteilung

[N] Das Programm hat **274.535.603 vollständige, dreierschnittfreie, global normierte Baerpaare** in den Strukturunterklassen geprüft. 74.897.186 hatten eine anfänglich leere gewöhnliche Domäne; die übrigen 199.638.417 wurden beim Fixpunkt der Paarunterstützung ausgeschlossen. Keine einzige Wahl gelangte zu einer gewöhnlichen Verzweigung mit k≥1. Nach Gewichtung der neun verborgenen Markierungsbahnen entspricht dies 3.672.593.048 Wahlen (nicht nach allen Kollineationen reduziert). 

| Sichtbare Größen | maximale Schnittzahlen (bis auf Vertauschung bei 7,7) | Jobs | FULL | anfänglich leer | AC leer |
|---|---|---:|---:|---:|---:|
|7,7|7,7|5|85|39|46|
|7,7|7,6|140|152.950|47.970|104.980|
|7,7|7,5|1470|75.480.840|21.546.958|53.933.882|
|7,7|6,6|490|69.962.718|17.528.540|52.434.178|
|6,8|6,7|32|85.828|27.330|58.498|
|6,8|6,6|224|31.620.144|7.933.910|23.686.234|
|6,8|5,7|192|97.233.038|27.812.439|69.420.599|
| **Gesamt** | Summe mindestens 12 | **2553** | **274.535.603** | **74.897.186** | **199.638.417** |

Die Gesamtgrößen je Verteilung sind 128.939.010 für (6,8), mit den vertauschten Markierungen ebenfalls (8,6), und 145.596.593 für (7,7). `summary.txt` enthält auch alle aggregierten Baer-Stufenzahlen. Beispielsweise wurden bei (6,8), Schnittzahlen (5,7), 1.479.610.334 Neunerzustände, 649.492.524 Zehnerzustände, 230.792.283 Elferzustände, 62.127.818 Zwölferzustände und 11.349.338 Dreizehnerzustände besucht; die erzwungenen Blockergänzungen und der Außenseiter verursachen die nicht monotone Folge. Das sind Suchzustände pro Job, keine Präfix-Isomorphieklassen.

Die Zählung „FULL“ meint *normierte vollständige 14er-Wahlen*, die alle Baer-Dreierschnittprüfungen passiert haben; nicht „Bogenformen“. Kleinere Stufen zählen Aufrufe innerhalb eines bestimmten markierten Block-/Kappenjobs. Solche Präfixe können in verschiedenen Jobs mehrfach vorkommen; die Endwahlen fallen wegen der Eindeutigkeit der maximalen Blöcke nicht in zwei der hier gerechneten Unterklassen. Die gewichtete Endzahl multipliziert nur mit der Bahnweite der verborgenen Markierung. Sie behauptet keine Inäquivalenz unter sämtlichen Kollineationen. Für jede vollständige Wahl wurde die Möglichkeit einer geerbten Fortsetzung exakt geprüft. **Keine CAP- oder FOUND-Lage in diesen Unterklassen.** Die komplette Zeilenliste der Größen 6 bis 14, je H, markierter Blockwahl und normierter Form, steht in den Referenzdateien. 

[H/N] **Satz AS11.** In jeder Bogenform von André {1,2} der Ordnung 49 mit h_I=0 gilt b_1+b_2≤11.

*Herleitung aus der vollständigen Rechnung:* Bei (r_1,r_2)=(7,7) kann b_1+b_2≥12 nur durch (7,7), (7,6), (7,5) oder (6,6), jeweils bis auf Vertauschung, zustande kommen. Genau diese Fälle sind vollständig gerechnet. Bei (6,8) gilt b_2≤7; Summe ≥12 erfordert (6,7), (6,6) oder (5,7). Genau diese fallen in den drei entsprechenden vollständigen Jobs. Für (8,6) benutzt man die bewertete Vertauschung der Normfamilien. Die Aussage betrifft **jede** Bogenform, ohne Additivität, nicht nur den Codefall. Sie ersetzt nicht die Hüllenexistenz und behauptet nicht, dass die Kappen selbst niemals diese großen ebenen Blöcke haben; im Gegenteil existieren sehr viele vollständige Baerpaare, die erst im geerbten Fortsetzungstest fallen. □

## 5. Genauer offener Rest und stärkste zusätzliche Beobachtung

[H] Die restliche Suchklasse lässt sich in Normalform **präzise parametrieren**, nicht als vollständige endliche Liste ausgeben: die neun H in §1.2; je die beiden sichtbaren Normfamilien; in der ersten c_0=c_1=0, c_2=m_2−m_0, alle übrigen Offsets in F; in der zweiten alle Offsets frei. Beide Einzelkappentests und alle gemischten Baer-Dreierschnittbedingungen müssen gelten. Nach AS11 bleiben bei beiden 7er-Kappen die maximalen Ebenenschnitte b_1,b_2≥3 mit b_1+b_2≤11; bei (6,8) dieselbe Summenschranke plus b_1≤6, b_2≤7. Die beiden gewöhnlichen 34er-Domänen müssen den AC-Fixpunkt überleben, und für partielle Ergänzungen gilt (L_b). Dies ist eine nötige Parametrisierung des **nicht entschiedenen** Bereichs; wir behaupten weder, dass darin alle Kappenkombinationen realisierbar sind, noch dass wir alle schon ausgeschlossen haben. Die 618.637.021 Viererpräfixe mit zwei nichtebenen Vierern zeigen, warum die Klasse nicht naiv als Liste fortgeschrieben wird. Es gibt keinen gefundenen vollständigen Bogen, also auch keinen Gegenbeispiel-Kandidaten für (Z₂).

[N] Zusätzliche Stichprobe unabhängig von den Ebenenblock-Voraussetzungen: `sample.cpp` erzeugt je H genau 10.000 vollständige gemeinsame Baerpaare durch zufällige zulässige fortschreitende Wahl, fester Seed. Keine Verteilungsgleichheit behauptet; es ist keine exhaustive Rechnung und kein probabilistischer Ausschluss. Alle 90.000 Kandidaten haben eine leere geerbte Domäne oder fallen bei AC. Kein Beispiel passiert AC und erzwingt tatsächlich die L2-Phase.

[N] Gegenprobe zu einer verführerischen weiteren Vereinfachung: Reicht bereits ein einzelnes Paar gewöhnlicher Richtungen ohne irgendein kompatibles Kandidatenpaar? `diagnose.cpp` prüft je H weitere 1.000 Kappenpaare. 1.631 hatten leere Anfangsdomäne, 4.882 ein einzelnes unvereinbares Richtungspaar, 2.487 erst einen Mehrfach-AC-Widerspruch, 0 passierten AC. Das negative Beispiel `PAIR_PASS_AC_FAIL` in Markierung 0 besitzt für **alle 561 Richtungspaare** mindestens eine kompatible Wahl; trotzdem leert der volle AC-Fixpunkt eine Domäne. `rawpair.py` kontrolliert dies unabhängig mit physischen Punktmengen. Also ist es nicht zulässig, AC allgemein durch die Existenz eines festen widersprüchlichen Richtungspaares zu ersetzen. Der notwendige Mehrfach-Kopplungspreis ist echt, auch ohne L2.

[V] **Was sich ergibt (ein nächster Angriff).** Der empirisch und in den vollständig gerechneten Klassen stärkste Filter ist die Kandidatenkopplung, nicht die Lochbilanz. Eine geeignete strukturelle Form wäre: Für jeden kappenverträglichen 14er-Baerblock existiert schon eine kleine Menge gewöhnlicher Richtungen, deren paarweise Unterstützung beim wiederholten Löschen leer wird. Der Zweirichtungsfall ist durch obige Gegenprobe nicht allgemein ausreichend; mehrere Richtungen oder ein gemeinsamer Matchingpreis sind erforderlich. Das wäre wesentlich billiger als alle Offsets der 14 Baer-Kosetten zu enumerieren. AS11 gibt dem Angreifer dabei die genaue obere Ebene-Schnittgrenze, auf der ein geometrisches Argument arbeiten muss. Die inkrementelle Wurzelbilanz ist als zweiter Filter sinnvoll, sobald genügend gewöhnliche Teilgeraden gewählt wurden. Ohne eine früh wirkende strukturelle Beschränkung erreicht man den Rangtest aber schlicht zu spät.

## 6. Reproduktion und Abgrenzung

C++17 (g++ -O3), Python 3, nur Standardbibliothek; sämtliche mathematischen Rechnungen exakt über F_49 oder mit Ganzzahlen. Kein Solver, kein anderer Ebenentyp, kein Katalog. `run.sh` ist POSIX-sh-kompatibel; es prüft SHA256SUMS, kompiliert und rechnet in einem temporären Verzeichnis, vergleicht jeden Text gegen die jeweilige Referenz byteweise. Referenzen enthalten keine Laufzeiten. `JOBS` begrenzt die parallelen unabhängigen Markierungsjobs (Standard 4); `QUICK=1` wiederholt nur Kontrollen und die kleinen Prüfungen, **nicht** den vollständigen hier berichteten Unterklassenlauf. Standardschalter ohne QUICK führt alles einschließlich der zwei ausdrücklich limitierten Piloten aus.

| Datei | Inhalt |
|---|---|
|`count.cpp`| vollständige lokale Kappen-Normalformen und unabhängige rohe Einzelkappenrekursion, alle 74 Masken |
|`prefix.cpp`| unabhängige vollständige 4+4-Präfixzählung, alle 9 Markierungen und Planaritätstypen |
|`search.cpp`| geometrische Kandidatenmasken, AC, L2, gesplittete Wurzeln, vollständige strukturierte Unterklassen; Baer-zuerst und gemischter Pilot |
|`controls.cpp`, `verify.py`| positive reguläre Kontrolle, negative konkrete André-Teilwahl, unabhängige Rang- und Wurzelkontrolle, Symmetrie- und Inzidenzprüfung |
|`rawpair.py`| direkte unabhängige Paarrechnung für beide vollständig ebenen Kappen, Rohprüfung der nah-ebenen Einzelformen, diagnostische Gegenprobe |
|`sample.cpp`, `diagnose.cpp`| fest gesäte Stichproben ohne Vollständigkeitsanspruch; Diagnose Paar- vs. Mehrfachkopplung |
|`summarize.py`| exakte Summen der Stufenreferenzen, Vollständigkeit der Markierungen, keine Statussetzung |
|`ref/`| alle exakten Ausgaben, ohne Zeitstempel; CAP-Zeilen nur für ausdrücklich begrenzte Piloten |

Alle 2553 Strukturjobs wurden vollständig separat ausgeführt, ohne Suchlimit. Die beiden ausdrücklich begrenzten Piloten wurden separat ausgeführt. Der vollständige Wiederholungslauf `JOBS=6 PYTHONSAFEPATH=1 sh run.sh` endete mit Rückgabecode 0 nach 815 Sekunden (13 min 35 s); alle 30 Referenzdateien bytegleich. Der kleine QUICK-Lauf endete ebenfalls mit Code 0 (46 Sekunden). Nur die beschreibende Markdown-Datei und ihre Prüfsumme wurden anschließend um diese Laufzeitangabe ergänzt.

Kein unabhängiger mathematischer Fremdprüfer der gesamten neuen Aussage; die Roh- und Kontrollrechnungen sind zwei Implementierungen desselben Teams und ersetzen keine Gegenlese anderer Modellfamilie. Die offene Restklasse wird ausdrücklich nicht als ausgeschlossen ausgegeben.
