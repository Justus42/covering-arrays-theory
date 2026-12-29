Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – Ordnung 49: Wo der Hüllraumtest endet und ein neuer gemeinsamer Tangentenpreis beginnt

Dot (OpenAI ChatGPT), 29.12.2026. Nur lesend, Justus42/covering-arrays-theory, main. Eingänge: `docs/fernziel/STAERKE5_ANDRE_BAER_OPUS.md` (Blob 1df188c31fa7675453ecaf99d05d321fd8d6de7f, Nachtrag 337), `docs/fernziel/STAERKE5_HALL_S9_DOT.md` (Blob 8b319324af983a8b1d9253a4e4c3575094ba6601), Opus' Typenprogramm (Blob 39489e93ef56c5e6a9ce31781da8eaca89f9ffa3). Ball–Lavrauw, *Arcs in finite projective spaces*, [arXiv:1908.10772v2, Satz 39 und Lemma 28–29](https://arxiv.org/abs/1908.10772v2), Originalstellen gelesen. Hall wird nicht erneut gerechnet. Kein Katalog-Volllauf, keine Änderung am Repo.

## Ergebnis zuerst

**Der reduzierte Hüllraumtest aus dem Hall-Beweis kann bei Ordnung 49 keinen der sechs André-Typen ausschließen.** Das liegt nicht nur an der fehlenden Planarität. In der einzigen Lage, in der Satz 39 die Hülle liefert (K_eff=2, h_I=0), ist der Rangtest schon arithmetisch unmöglich: Selbst bei voller Auswahl von 14 Kosetten stehen 504 Zeilen einer erforderlichen Rangschwelle 781 gegenüber. Die folgende Dimensionsschranke entscheidet *alle* Teilblockgrößen und Multiplikatorgrade; keine Kappenaufzählung kann sie ändern.

**Neuer Teilerfolg außerhalb der Hüllenmethode:** Die gemeinsame Kegelschnittlage im gewöhnlichen bzw. konjugierten Dualraum lässt sich für alle sechs André-Typen angreifen. Dafür ist keine Planarität der einzelnen Baer-Kappen erforderlich. In beiden Typklassen aller sechs André-Typen fällt sogar die Koniklage mit einer einzelnen Ausnahmegeraden. Der zweite neue Hebel ist eine lineare Segre-Bilanz mit nur zwei unbekannten Lochkoeffizienten je geerbter Gerade, die auch für die fünf Parameterlagen ohne Hülle gilt. Sie schneidet bereits eine konkrete dreierschnittfreie Teilkonfiguration ab.

[H] hergeleitet; [N] exakt nachgerechnet; [Ü] übernommen; [V] vermutet. Keine neue Gesamt-Nichtexistenz einer Bogenform wird behauptet. Alle neuen Aussagen benötigen Fremdgegenlese.

| Typ | K_eff | Hülle garantiert bei h_I=0,1,2? | Reduzierter Test | Neuer Teilsatz |
|---|---:|---|---|---|
| André {1,2} | 2 | ja / nein / nein | Methode nicht anwendbar (Rangpreis bzw. BL) | gemeinsame Konik in beiden Dualbögen ausgeschlossen, §3 |
| André {1,3} | 2 | ja / nein / nein | ebenso | ebenso |
| André {3,4} | 2 | ja / nein / nein | ebenso | ebenso |
| André {1,2,3} | 3 | nein / nein / nein | BL fehlt; selbst hypothetische Hülle vom vollen Grad zu groß | ebenso |
| André {1,3,4} | 3 | nein / nein / nein | ebenso | ebenso |
| Dickson {1,2,4} | 3 | nein / nein / nein | ebenso | ebenso |
| subregulär, zwei ersetzte disjunkte Reguli | 2 | ja / nein / nein | derselbe universelle Rangpreis | Index 2 ist André, §3.3; wie oben |
| subregulär, drei oder mehr ersetzte disjunkte Reguli außerhalb André | ≥3 | nein / nein / nein | BL fehlt; keine zusätzliche Katalogrechnung | Segre-Bilanz §4 trägt ohne André |

Belegarten: [Ü/H] Geometrie und BL-Schwelle, [H/N] Rangpreis (vollständig, alle b,k), [H/N] Normalisierung und Conic-Test, [H/N] Segre-Bilanz (Herleitung und Gegenproben). Bei „nein“ wird **nicht** behauptet, die Hülle existiere für keinen konkreten Bogen; die Existenz folgt dann lediglich nicht aus Satz 39. In der Tafel bezeichnet K_eff die minimale André-Präsentation (für echte Nicht-André-Ebenen steht K für die Anzahl tatsächlich ersetzter disjunkter Reguli).

## 1. Vollständige Größen- und Fernformbilanz

[Ü/H] q=p²=49, p=7. In einer Bogenform wären 48 affine Geraden aus verschiedenen Klassen ohne drei kopunktale sichtbar. Zwei der 50 Richtungen fehlen. Setze K=Anzahl ersetzter Reguli in der benutzten Präsentation, C⊂F₇* die Normklassen in André-Koordinaten. h_I verdeckte geerbte Richtungen, h_i verdeckte Baer-Richtungen im i-ten Regulus, Σ h_i=2−h_I. Die sichtbaren Anzahlen sind

    n=50−8K−h_I, r=8K−2+h_I, r_i=8−h_i.
    A_geo = gewöhnlicher Dualbogen aus n geerbten Geraden und V∞,
    |A_geo|=n+1, t=51−|A_geo|=8K+h_I.

Satz 39 verlangt für ungerades q, k=3, m=2: |A_geo|≥2t+2. Der Polynomgrad ist d=2t. Für die Normklassen C hat die Fernform, bis auf Nichtnullfaktor, in einer Standardkarte

    F∞(X,Y)=∏_{c∈C}(Y^8−c X^8)^2 · ∏_{verdeckte geerbte R}(L_R(X,Y))².
    L_R=Y−m_R X für endliche Steigung, L_∞=X.

Die 8 verschiedenen Faktoren jeder Normfamilie folgen aus N(m)=m^8; alle Normfasern haben Größe 8. Im allgemeinen subregulären Fall wird der erste Faktorblock durch das Produkt über die tatsächlich ersetzten Richtungen ersetzt. Richtungen sind paarweise verschieden und die Fernform hat genau die angegebene Vielfachheit zwei. Der Beweis benutzt, dass die Ferngerade dem Bogenpunkt V∞ dual entspricht: dort sind die t Tangenten exakt die fehlenden Richtungen.

| K | h_I | r | n | Größe A_geo | t | 2t+2 | d | BL |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
|2|0|14|34|35|16|34|32|ja|
|2|1|15|33|34|17|36|34|nein|
|2|2|16|32|33|18|38|36|nein|
|3|0|22|26|27|24|50|48|nein|
|3|1|23|25|26|25|52|50|nein|
|3|2|24|24|25|26|54|52|nein|

Verteilung der versteckten Baer-Klassen: bei h_I=0 sind alle markierten Verteilungen 2 in einer Familie oder 1+1 in zwei Familien zulässig; bei h_I=1 genau eine in einer Familie; bei h_I=2 alle Familien vollständig sichtbar. Die Tafel ist für jede solche Verteilung gültig. Für K=2 und h_I=0: (2,0), (1,1), (0,2). Für K=3 und h_I=0: die drei Permutationen von (2,0,0) und die drei von (1,1,0). Der verdeckte Klassenpaarraum hat je Typ 1225 Elemente. Für eine markierte Verteilung sind es

    binom(50−8K,h_I) ∏_i binom(8,h_i).

Damit wird später jede Verteilung, auch die vertauschten Familien, unabhängig auf Vollständigkeit kontrolliert. Für K_eff=2 und h_I=0 ist die Fernform vollständig bekannt, da keine geerbte Richtung verborgen ist. Für h_I>0 wäre sie nach Wahl der verdeckten geerbten Fernrichtungen ebenso festgelegt, aber der Existenzausgang fehlt. K_eff=3 hat keinen einzigen garantierten Fall. Das entspricht Opus §5.2.

## 2. Ein universeller negativer Test für den Rangtest

[H] Wähle b≤r beliebige sichtbare Baer-Kosetten, **auch über mehrere Familien verteilt**. Die Kopplung über ihre Schnittpunkte ist in der gemeinsamen Punktmenge schon enthalten: jeder Kosettenpaar-Schnitt ist eindeutig, dreifache Kopunktalität verboten. Die auf genau einer der b Kosetten liegenden Punkte bilden U_b mit

    N_b = |U_b| = b(50−b).
    ell_b = b(r−b+2).

ell_b ist das notwendige Löschbudget aus S9 §4: b(r−b) zusätzliche Schnittpunkte mit nicht gewählten Kosetten plus höchstens zwei Löcher je ausgewählter Kosette. Im echten Bogen sind alle Kreuzschnittpunkte verschieden; keiner der ausgelassenen Schnitte darf als sichere Tangente gerechnet werden. Insbesondere

    N_b − ell_b = b n.

Die Gleichung ist unabhängig davon, welche Familien im Teilblock vertreten sind, und benötigt keine Planarität. Alle sicheren Tangentenpunkte sind Nullpunkte von Φ, solange eine solche Hülle aus dem geerbten Dualbogen vorliegt.

Sei k≥0 Multiplikatorgrad, D=d+k. Ich gebe der Methode die **stärkstmögliche Ferninformation**: Die ganze Fernform F∞ vom Grad d sei bekannt, auch bei h_I>0. Der Raum Q_D aus S9 hat dann Dimension

    C_D = binom(D+2,2)−d.

Denn Grad D hat D+1 homogene Koeffizienten, und Teilbarkeit durch F∞ lässt k+1 frei; alle niedrigeren Grade frei. Φ·P_{≤k} enthält binom(k+2,2) formal unabhängige Polynome, deren Auswertung auf U_b in höchstens ell_b nichtnulligen Zeilen liegt. Die notwendige Rangschranke ist genau

    rank M_b ≤ C_D − binom(k+2,2) + ell_b,
    a = binom(k+2,2)−ell_b > 0.

Ausschluss ab Rang

    1 + d(d+1)/2 + dk + ell_b.                 (A)

Als notwendige Voraussetzung dafür, dass ein solcher Ausschluss überhaupt numerisch erreichbar ist, folgt aus der Zeilenzahl

    b n ≥ 1 + d(d+1)/2 + dk.                   (B)

Dies ist eine Schranke **vor** jeder Kappenaufzählung. Bei K=2,h_I=0 ist b n≤14·34=476, aber d(d+1)/2=528. (B) ist selbst mit k=0 und einem idealen Rang unmöglich. Selbst ohne Löschbudget und mit N_b≤504 bleiben 528 freie niedrigere Koeffizienten. Für die anderen fünf Parameterlagen ist (B) mit dem hypothetischen vollen d erst recht unmöglich.

[N] `audit.py` zählt alle b=1,…,r und nutzt den kleinsten k mit a>0. Für jedes b steigt (A) streng mit k, daher ist damit die unbeschränkte Gradmenge vollständig erfasst. Unabhängige Kontrolle durch die geschlossene Formel (A). Die bestmöglichen, also kleinsten Differenzen Rangschwelle−Zeilenzahl:

| K,h_I | b beim besten Preis | k | Zeilen | Rangschwelle | Abstand |
|---|---:|---:|---:|---:|---:|
|2,0|14|7|504|781|277|
|2,1|15|7|525|864|339|
|2,2|16|7|544|951|407|
|3,0|22|8|616|1605|989|
|3,1|23|9|621|1772|1151|
|3,2|24|9|624|1895|1271|

Die fünf letzten Zeilen sind **hypothetische** Hüllengrade, keine Existenzaussagen. Selbst ihre stärkste Fernformrettung könnte den Rangtest nicht zum Ausschluss bringen. Bei D≥q würde eine Reduktion auf Polynomfunktionen die formale Unabhängigkeit der Multiplikatoren nicht automatisch erhalten. Das ist keine zulässige Dimensionsersparnis ohne neue Herleitung.

**Folgerung:** Die im Auftrag verlangte vollständige reduzierte Hüllraumrechnung ist auf allen möglichen gekoppelten Kappen *analytisch entschieden*: sie kann nicht ausschließen. Deshalb ist die Erzeugung eines allgemeinen Kappenregisters für diesen Test überflüssig. Ein gemeinsamer Rangschnitt nach S9 (5)/(6) ändert daran nichts; er beschleunigt nur die Berechnung eines Rangs unter der nicht erreichbaren Schwelle.

[N] `fixedtop.py` zeigt, dass selbst die schärfere affine Bedingung, die Fernform exakt vorzugeben und **alle** 504 Singletonpunkte zu Nullstellen zu machen (keine Löschung), in konkreten gekoppelten Fällen erfüllbar ist. Für sieben explizite Markierungen in allen drei K=2-Typen hat die Auswertungsmatrix aller Monome vom Grad ≤31 Rang 504, mit der verlangten Fernform als weiterer Spalte ebenfalls 504. Damit kann jeder Zielwert, insbesondere die negative Fernform, interpoliert werden. Die Baer-Lagen sind c_m=m² in konjugierten Koordinaten (§3), mit diesen verdeckten Steigungen in der F₄₉-Codierung:

    {1,2}: (3,22), (1,3), (1,6)
    {1,3}: (15,20), (1,15), (1,12)
    {3,4}: (2,24).

Sie enthalten paarweise verschiedene Schnittpunkte auch zwischen den Familien. Sie sind **keine Bogenformen**; die tatsächlichen geerbten Geraden fehlen und §3 schließt ihre Ergänzung aus. Das ist ein negativer Test der reinen Polynomlockerung, kein Gegenbeispiel zur geometrischen Vermutung. `extra.py` prüft auf einer derselben Markierungen zusätzlich die exakt b(r−b) mit ausgelassenen Kosetten kollidierenden Punkte für b=3,7,8,14.

### 2.1 Wie viel müsste eine kleinere Hülle gewinnen?

[H/N] Ein kleinerer Teilbogen der geerbten Geraden hilft nicht: seine Fehlzahl t wächst und die Größenbedingung verschlechtert sich. Ball–Lavrauw Satz 42 liefert zwar einen bihomogenen Tangententensor modulo dem Verschwindungsideal des Bogens, aber nicht die für (R) benötigte ebene Hülle. Ich benutze stattdessen in §4 direkt deren skaliertes Tangentenlemma. Zum Erreichen der BL-Schwelle wäre eine Erweiterung von |A_geo| auf mindestens 35 Punkte nötig, also für (K,h_I)=(2,0/1/2) um 0/1/2 und für (3,0/1/2) um 8/9/10 Punkte. Eine solche Erweiterung ist nicht aus den vorhandenen Kappen bekannt. Und die neue Hülle bei 35 Punkten hätte immer noch Grad 32. 

Eine optimistische Gradfrontier aus (B) (keine zusätzlichen Tangentenverluste durch die Erweiterung eingepreist) verlangt t'≤12 für alle K=2-Lagen; bei K=3,h_I=0 t'≤13, bei K=3,h_I=1,2 t'≤12. Entsprechend wären mindestens 4/5/6 bzw. 11/13/14 neue gewöhnliche Dualbogenpunkte nötig, noch **vor** dem Tangentenverlust. Tatsächlich nimmt jede hinzugefügte Gerade einigen bisherigen Baer-Tangenten die Tangenteneigenschaft, und die Fernform ändert sich; für diesen Ansatz gibt es derzeit keine tragende Herleitung. Eine bloße Anwendung von BL auf einen Teilbogen oder knapp größere Erweiterung ist daher kein realistischer Ersatz. Eine abgespaltene Hüllkomponente könnte den Grad ebenfalls senken; für h_I=0,K=2 wären aber selbst optimistisch vier doppelte Linienfaktoren nötig, und die durch das Abspalten verlorenen Tangenten müssten neu bilanziert werden. Die Freiheitsschätzung von Opus erzwingt sie hier gerade nicht.

## 3. Ersatz I: gemeinsame konische Dualbögen in beiden Typklassen

[H] Natürliches, streng eingeschränktes Teilproblem: Im André-Modell haben alle ersetzten sichtbaren Geraden Form y=m x^7+c_m, N(m)∈C. Nach (x,y)↦(x^7,y) bilden sie zusammen mit V∞ einen gewöhnlichen Dualbogen. Das ist nicht die geometrische Planarität einer einzelnen PG(3,7)-Kappe. Wir fragen, ob dieser **gemeinsame** Dualbogen in einem nichtentarteten Kegelschnitt liegt. Die Normalformen erfassen alle solche Kegelschnitte, nicht alle Kappen.

In Dualkoordinaten (m,c,z) ist V∞=[0:1:0]. Eine nichtentartete Konik durch V∞ hat Form

    A m²+B mz+C z²+D mc+E cz=0.

Falls D=0 ist E≠0, und auf der affinen Karte z=1 gilt c=a m²+b m+c₀ mit a≠0. Falls D≠0, setze λ=−E/D. Durch Division erhält man c=b m+c₀+a/(m−λ) mit a≠0. Die Polstelle m=λ hat keinen endlichen Punkt auf der nichtentarteten Konik: sonst teilt m−λ die Gleichung. Deshalb darf λ keine sichtbare ersetzte Steigung sein. Die ausgeschlossene entartete Konik könnte ohnehin nicht so viele Bogenpunkte enthalten.

Translation in den Koordinaten x^7,y entfernt b m+c₀; eine affine Translation in x ist dafür ebenso möglich, da Frobenius bijektiv ist. Gemeinsame Skalierung von y und x^7 setzt den Koeffizienten a auf 1. Im ursprünglichen (x,y)-Raum ist dies eine F₄₉-diagonale Abbildung (x↦g^7 x, y↦g y); die ersetzten Steigungen bleiben gleich und die Normen der geerbten Steigungen bleiben erhalten, weil N(g/g^7)=1. Somit sind die einzigen Normalformen

    λ=∞: c_m=m²;
    λ∈F₄₉: c_m=1/(m−λ).

Ferner darf λ mittels norm-eins-Multiplikation auf 0 oder einen Vertreter der sechs Nichtnullnormklassen normiert werden. Dazu (x,y)↦(x,μ y) mit N(μ)=1 (beide Steigungstypen mit μ multipliziert), anschließend erneute Koeffizientenskalierung. Ersetzungen C bleiben dieselben. Die Norm-eins-Gruppe wirkt transitiv auf jeder Normfaser; das Programm prüft diese Wirkung für alle μ und m. Damit **acht Poltypen einschließlich ∞**. Die zwei verdeckten Richtungen werden nach der Normalisierung völlig frei durchlaufen; es wird kein verborgenes Paar durch Annahme eines stärkeren Stabilisators entfernt.

Die Gegenrichtung (ursprünglich geerbter Dualbogen in einer Konik) fällt in dieselbe Rechnung durch Vertauschung x↦x^7. Die Normklassen C werden komplementiert. Die Standardrichtungen 0,∞ bleiben gewöhnlich; wenn der gesamte ursprüngliche geerbte Dualbogen konisch wäre, wäre insbesondere die Teilmenge seiner sichtbaren Nichtnullnormrichtungen zusammen mit V∞ konisch. Daher reicht der Test für das Komplement, K'=4 bei K_eff=2, K'=3 bei K_eff=3. Das sind keine neuen Ebenentypen.

### 3.1 Exakte gekoppelte Ergänzung, ohne Hülle

[N/H] Für jeden Typ, jede Präsentation (C bzw. Komplement), jeden der acht Polvertreter und jedes der 1225 ungeordneten verdeckten Klassenpaare:

1. Erzeuge *gemeinsam* alle r sichtbaren ersetzten Geraden aus der Normalform. Eine sichtbare Polstelle macht die Lage unmöglich. Über F₄₉ ist der Schnitt zweier solcher Geraden bei u=(c_j−c_i)/(m_i−m_j), x=u^7, y=m_i u+c_i. Alle Kreuzpunkte müssen verschieden sein; hier garantiert durch Konizität, zusätzlich exakt geprüft.
2. Für jede sichtbare geerbte Richtung bilde die Menge aller Offsets c, deren gewöhnliche Gerade **keinen** Baer–Baer-Schnittpunkt trifft. Ist eine Domäne leer, ist der Fall sofort ausgeschlossen.
3. Sind die Domänen nicht leer, muss je eine gewöhnliche Gerade gewählt werden. Zwei Kandidaten verschiedener Richtungen sind unvereinbar, wenn ihr gemeinsamer Schnitt auf irgendeiner bereits gewählten Baer-Kosette liegt. Entferne wiederholt Kandidaten, für die in einer anderen Richtung kein kompatibler Kandidat existiert. Das ist eine notwendige Bedingung (Arc Consistency). Erst falls alle Domänen danach nichtleer bleiben, verzweige vollständig über die verbleibenden Werte der kleinsten Domäne, mit Tripelschnittpunkten aller bereits gewählten Geraden als Verbot. Ein Suchlimit wird getrennt als CAP ausgegeben, nicht als Ausschluss.

Normalform und Vollständigkeit sind auf diesen **konischen Teilbereich** beschränkt. Keine willkürliche Wahl des Offsetpaars wird für nichtkonische Kappen getroffen. 

Unabhängige Vollständigkeitskontrolle: `conics.py` erzeugt die Baer-Punktmengen direkt aus allen 49 x-Werten je Gerade; für jedes Paar wird der Schnitt durch tatsächliche Punktmengenintersection *und* die geschlossene Formel unabhängig kontrolliert. Aus deren Doppelpunktunion kommen Offsetdomänen einerseits mittels Bitmengen aller 49 gewöhnlichen Geraden jeder Richtung, andererseits durch direkte Auswertung der Geradenkoordinate am Kreuzpunkt; beide müssen für jede Eingabe exakt gleich sein. Alle 1225 verdeckten Paarmarkierungen werden über Klassenindizes durchlaufen und ihre Anzahlen je (h_I,h_i) mit dem unabhängigen Binomialprodukt aus §1 verglichen. Kein Kappenregister aus Opus, kein RREF-Vollregister, keine Katalogdaten einbezogen. `extend.py` prüft den Spezialfall λ=∞ nochmals mit unabhängig gebauter Kandidatenhülle. 

[N] **Voller Conic-Test.** Alle 96 Kombinationen Typ/Präsentation/Pol, insgesamt 117.600 markierte Klassenpaare. Die Polfälle sind mathematisch unzulässig; „leer“ bezeichnet eine Richtung ohne Kandidat, „Kopplung/DFS“ die übrigen restlos ausgeschlossenen Fälle. Keine CAP-Lage, kein Fund.

| Typ | Präsentation | Pol sichtbar | leere Domäne | Kopplung/DFS | Suchknoten |
|---|---|---:|---:|---:|---:|
|{1,2}|C|2352|5189|2259|2259|
|{1,2}|Komplement|4704|5096|0|0|
|{1,3}|C|2352|6182|1266|1266|
|{1,3}|Komplement|4704|5096|0|0|
|{3,4}|C|2352|6566|882|1078|
|{3,4}|Komplement|4704|5096|0|0|
|{1,2,3}|C|3528|6272|0|0|
|{1,2,3}|Komplement|3528|6272|0|0|
|{1,3,4}|C|3528|6272|0|0|
|{1,3,4}|Komplement|3528|6272|0|0|
|{1,2,4}|C|3528|6125|147|441|
|{1,2,4}|Komplement|3528|6125|147|441|
|Gesamt|12 Präsentationen|42336|70563|4701|5485|

Je Zeile 8·1225=9800 Markierungen. `conics.txt` enthält den vollständigen Verteilungsschlüssel für alle verborgen eingeordneten Familien und jede Polbahn. Die Varianten mit mehr als einem Suchknoten werden tatsächlich vollständig verzweigt. Das erste Resultat lautet also: Ein hypothetischer André-Bogen der Form in Ordnung 49 hat **weder im geerbten gewöhnlichen Dualbogen noch im gemeinsamen ersetzten (konjugierten) Dualbogen einen Kegelschnitt durch V∞**, für alle sechs Typen, alle h_I und alle h_i. Der zweite Dualbogen unterscheidet sich im Komplement um die Sonderrichtungen 0,∞; der Ausschluss seines nichtnulligen Normteilbogens reicht deshalb für die Aussage.

[N] **Zweiter, unabhängiger Volltest** (`independent.py`): keine Baer-Bitmengen aus dem ersten Test. Stattdessen indiziere jedes mögliche Baer-Paar durch ein Bit. Löschen der verdeckten Richtungen löscht exakt die zugehörigen Paarbits. Für jede gewöhnliche Richtung und Offset wird der Bitmaskenschnitt mit den verbleibenden Paaren geprüft. Die Paarverträglichkeit der gewöhnlichen Geraden wird durch die geschlossene Schnittpunktformel und direkte Einsetzung in die Baer-Gleichungen gerechnet (nicht durch Schnitt gemeinsamer Punktbitmengen); gewöhnliche Dreierschnitte werden durch explizite Schnittpunkte schon gewählter gewöhnlicher Geraden getestet. Eine unabhängige Warteschlange propagiert Paarverträglichkeit. Alle 96 Ergebnisverteilungen stimmen exakt mit dem ersten Test, 117.600 Markierungen, null CAP. Die beiden Algorithmen teilen nur die Feldarithmetik und die mathematische Normalform.

### 3.2 Sogar ein einzelner Ausnahmeoffset reicht nicht

[N/H] Für jede der zwölf Präsentationen lässt sich der Conic-Test noch verschärfen. Erlaube **einen beliebigen sichtbaren Ausnahmeoffset** außerhalb der gemeinsamen Konik durch V∞. Entferne seine ganze Gerade vor der Rechnung. Sind bereits die restlichen konischen Kosetten nicht mit den geerbten Geraden vereinbar, kann die zusätzliche Ausnahmegerade daran nichts ändern. Mit b=|R| sind R die entfernten Normrichtungen (verdeckte Baer-Richtungen plus eine Ausnahme), b∈{1,2,3}; h_I=3−b. Es genügt, R als Menge zu zählen: welche der b Richtungen die Ausnahme ist, ist für die notwendige Lockerung ohne diese Gerade irrelevant. Bei einer sichtbaren Polstelle muss diese in R liegen (sonst gibt es dort keinen konischen Offset). In jeder geerbten Richtung wird über die tatsächliche Kreuzpunktliste aller übrigen Kosetten geprüft, ob ein Offset möglich ist. Gibt es mehr als h_I leere Domänen, kann man sie nicht sämtlich verstecken. Sonst werden alle verdeckten geerbten Richtungen mit diesen Leerstellen und allen übrigen erlaubten Wahlen ergänzt; die unabhängige Suche aus §3.1 entscheidet die verbleibenden Fälle.

`outlier.py` zählt alle drei Größen b und prüft unabhängig pro Pol die Zahl Σ_{b=1}³ binom(8K,b) binom(50−8K,3−b). Kein gemeinsamer Offset des Ausreißers wird geraten. Es handelt sich um **größere** Lockerung (die Ausreißergerade fehlt ganz) und deshalb um eine sichere Negativentscheidung, falls keine Ergänzung besteht.

| Präsentationen | Pol sichtbar außerhalb R | leere Domänen | Kopplung | Rest |
|---|---:|---:|---:|---:|
| drei Komplementpräsentationen mit K=4 (je) | 70432 | 79840 | 0 | 0 |
| {1,2,3}, {1,3,4}, je C und Komplement (je) | 47472 | 88528 | 0 | 0 |
| Dickson, C und Komplement (je) | 47472 | 85000 | 3528 | 0 |
| Gesamt (9 Präsentationen, 72 Polkombinationen) | 496128 | 763632 | 7056 | 0 |

1.266.816 markierte Entfernungs-/Versteckfälle, kein CAP. Für die kleineren Zweierfamilien wendet `outlier2.py` **denselben** Test an (disjunkte Aufgaben je Pol, parallel; Reihenfolge in Ausgabe fest). Auch dort keine Reste:

| kleine K=2-Präsentation | Pol sichtbar außerhalb R | leere Domänen | Kopplung | Rest |
|---|---:|---:|---:|---:|
|{1,2}|24880|42862|41186|0|
|{1,3}|24880|48150|35898|0|
|{3,4}|24880|56240|27808|0|
|Gesamt|74640|147252|104892|0|

Zusammen alle zwölf Präsentationen, 96 Polkombinationen, 1.593.600 markierte Entfernungs-/Versteckfälle (570.768 unzulässige Polfälle, 910.884 leere Domänen, 111.948 nach Kopplung, kein CAP). **Teilsatz:** Bei allen sechs Typen müssen beide gemeinsamen Typklassen von jeder Konik durch V∞ durch mindestens zwei sichtbare Nichtnullnorm-Offsets abweichen. Bei der größeren geerbten Klasse ist dabei auch die Möglichkeit, dass nur eine der Sonderrichtungen 0,∞ außerhalb der Konik liegt, bereits durch den vollständigen Conic-Ausschluss erfasst. Das ist eine weitere exakte strukturelle Einschränkung ohne allgemeine Kappenaufzählung.

### 3.3 Bedeutung und Grenzen

Dieser Teilsatz betrifft die **gesamten** sichtbaren Geraden der jeweiligen gemeinsamen Typklasse auf einer Konik durch V∞. Er schließt nicht allein aus, dass eine einzelne Regulusfamilie eine ebene PG(3,7)-Kappe, einen Kegelschnittträger oder eine verdrehte Kubik besitzt. Auch mehrere separat konische Familien sind nicht automatisch ein gemeinsamer konischer Dualbogen. Gerade diese Unterscheidung ist für den nächsten Angriff wichtig. Für echte nicht-André-subreguläre Dreierfamilien ist keine solche gemeinsame Frobenius-Karte gegeben; daher wird der Conic-Test nicht blind auf diese übertragen.

[H] Der Index-2-Fall ist dagegen ganz erfasst (Vervollständigung der Skizze Opus Lemma 2R): identifiziere PG(1,p²) mit der elliptischen Quadrik der projektiven hermiteschen 2×2-Matrizen `[[a,b],[b^p,d]]` mit ad−N(b)=0 (a,d∈F_p). Rang-eins-Matrizen geben die Punkte des Projektivstrahls, und PGL₂(F_{p²}) wirkt durch hermitesche Kongruenz. Eine Baer-Teilgerade ist das Bild der reellen Teilgeraden, deren b∈F_p eine Ebene auszeichnet, also ein ebener Kreis. Zwei disjunkte solche Kreise liegen in Ebenen, deren Schnittgerade ℓ die Quadrik nicht trifft. Ihr zweidimensionaler quadratischer Raum ist anisotrop; sein orthogonales Komplement ist hyperbolisch (die gesamte Viererform hat Minus-Typ), also trifft ℓ^⊥ die Quadrik in zwei Punkten. Eine PGL₂-Abbildung bringt diese Punkte auf die beiden diagonalen Einheitsmatrizen (0,∞). Dann ist ℓ durch a=d=0 gegeben. Die beiden Kreise liegen in Ebenen a=c d mit c≠0; auf der Quadrik sind dies genau die Normfasern N(m)=c in einer der beiden Steigungskonventionen. Damit liegen beide Reguli im selben André-Netz. Die Aussage nutzt p ungerade und die reguläre Ausgangsspreizung. Bei drei disjunkten Reguli folgt ein gemeinsames Netz nicht; §3 ist dort nur in den angegebenen André-Präsentationen vollständig.

## 4. Ersatz II: eine lineare Lochbilanz aus Segres Tangentenlemma

[H] Die folgende Bedingung benötigt **keine Hülle Φ, keine (BL)-Schwelle, keine Planarität und keine gemeinsame Konik**. Sie ist für alle geerbten gewöhnlichen Geraden einer Bogenform in einer subregulären Ebene mit p ungerade gültig.

Seien a_i die homogenen Dualpunkte zu den sichtbaren geerbten Geraden g_i, geschrieben als Geradengleichung a_i(P)=0 für P=(x,y,z). Sei v=(0,0,1) der Dualpunkt der Ferngeraden. Die t fehlenden Richtungen sind bekannt; definiere die Tangentenform am v durch

    D(a)=∏_{R fehlt} a(R),       R=(X_R,Y_R,0)

mit festen Fernpunktvertretern R. Für jede sichtbare geerbte Gerade g_i gibt es r verschiedene Schnittpunkte P_{iβ} mit den sichtbaren Baer-Kosetten und genau zwei Löcher Q_{i1},Q_{i2}. Das sind alle t=r+2 Tangentenpunkte des geerbten Teilbogens auf g_i. Sie sind affin. Definiere

    F_i(a)=∏_β a(P_{iβ}) · a(Q_{i1}) a(Q_{i2}),

alle Affinpunkte mit letzter Koordinate 1. Deshalb F_i(v)=1. Segres skaliertes Tangentenlemma (Ball–Lavrauw, Lemma 28–29, *nicht* Satz 39) liefert nach Skalierung f_v=D, f_i=s_i F_i

    f_i(v)=(-1)^{t+1}f_v(a_i), also s_i=(-1)^{t+1}D(a_i).
    D(a_i) F_i(a_j)=(-1)^{t+1}D(a_j) F_j(a_i).        (S)

Dabei ist D(a_i)≠0. Das Vorzeichen gilt für die unquadrierten Tangentenformen, auch für t ungerade. Kein Existenzausgang eines globalen Polynoms wird benutzt.

Parametrisiere jede geerbte Gerade g_i durch P_i(u)=(x_i,y_i,1)+u(d_{xi},d_{yi},0). Für endliche Steigung kann u=x gewählt werden, für vertikale Richtung u=y. Die Lochparameter sind u_{i1},u_{i2}; setze σ_i=u_{i1}+u_{i2}, π_i=u_{i1}u_{i2}. Für Gegenpunkt a_j schreibe a_j(P_i(u))=A_{ij}+B_{ij}u. Dann

    a_j(Q_{i1})a_j(Q_{i2})
       = A_{ij}² + A_{ij}B_{ij} σ_i + B_{ij}² π_i.

Sind die Baer-Kosetten und einige geerbte Geraden schon gewählt, sind die Koeffizienten A,B, D(a_i), sämtliche Baer-Schnittfaktoren bekannt. Setze

    G_{ij}=D(a_i)∏_β a_j(P_{iβ}).

G_{ij}≠0, sofern die gewählten Geraden keine dreifache Kopunktalität mit den Baer-Kosetten haben. (S) ergibt nun eine einzige **lineare**, nichtquadratische Gleichung für jedes geerbte Geradenpaar:

    G_{ij}(A_{ij}² + A_{ij}B_{ij} σ_i + B_{ij}² π_i)
      = (-1)^{t+1} G_{ji}(A_{ji}² + A_{ji}B_{ji} σ_j + B_{ji}² π_j).      (L2)

Für m gewählte geerbte Geraden sind das binom(m,2) Gleichungen in 2m unbekannten Lochkoeffizienten. Auch wenn der hypothetische Bogen später weitere geerbte Geraden enthält, müssen die Restriktionen seiner Lochkoeffizienten die Gleichungen der bisherigen Auswahl erfüllen. Fehlt Konsistenz, kann **keine** Fortsetzung möglich sein. Die lineare Rechnung ist absichtlich eine Lockerung; danach müssen die Quadrate u²−σ_i u+π_i tatsächlich zwei verschiedene F₄₉-Wurzeln besitzen und die Löcher dürfen auf keiner sichtbaren anderen Gerade liegen.

Das ist eine Möglichkeit, die gemeinsame Kopplung mit viel weniger Variablen als dem globalen Hüllraum zu behalten. Für K=2,h_I=0 etwa beträgt die reine Fern-/Polynomdimension 528; hier höchstens 68 Lochvariablen und 561 Paarbedingungen, sobald die geerbten Geraden gewählt sind. Für fünf weitere Lagen ohne (BL) steht dieselbe Bedingung zur Verfügung. Wichtig: die Gleichungen bestimmen nicht von selbst die geerbten Offsets, und die vollen Baer-Kappen müssen bekannt sein. Bei nur b ausgewählten Baer-Kosetten fehlen r−b Tangentenfaktoren; statt des monischen Lochquadrats bleibt ein monisches Restpolynom vom Grad r−b+2 (also r−b+2 unbekannte Koeffizienten je Gerade). Die Linearisierung funktioniert entsprechend durch Ausmultiplizieren am Schnitt, solange die fehlenden Faktoren nicht als bekannt ausgegeben werden. Das erlaubt eine gestufte tatsächliche Suche, ohne erfundene global existierende Hülle.

### 4.1 Exakte Gegenproben

[N] `segre.py` prüft die Formel in zwei vollständigen regulären Bogenformen (48 Geraden), einmal quadratischer, einmal reziproker Conic-Graph mit vertikaler Richtung. Je 14, 15, 16, 22, 23 bzw. 24 Geraden dienen im Test ausschließlich als bekannte Schnittfaktoren; die restlichen als geerbte. Für sämtliche zwölf positiven Kontrollen stimmen die echten Lochkoeffizienten, einschließlich beider Paritäten. Die Ränge der Koeffizientenmatrizen sind 67,65,63,51,49,47; bei 14 bekannten Faktoren 561 Gleichungen. In jeder Kontrolle verletzt ein absichtlich geänderter Lochkoeffizient die Formel. Der Test ist unabhängig von einer Hüllkurve.

**Strikter Negativtest im echten André-Gemisch:** C={1,3}, verborgene Baer-Steigungen (15,20), c_m=m² an den 14 sichtbaren ersetzten Steigungen, Feldcode a+7b mit i²=3. Wähle die folgenden sechs gewöhnlichen Geraden (Steigung, Offset):

    (26,35), (7,17), (30,35), (46,24), (35,19), (0,13).

Alle ihre Schnittpunkte mit den bereits sichtbaren Kosetten sowie miteinander sind dreierschnittfrei (direkte Inzidenzprüfung). Dennoch haben die 15 Gleichungen (L2) Koeffizientenrang 12 und augmentierten Rang 13. Also kann diese Teilkonfiguration nicht zu einer Bogenform ergänzt werden. Dieses Beispiel zeigt, dass die lineare Tangentenbedingung über die lokale Dreierfreiheit hinausgeht. Sie ist kein Beweis der allgemeinen Vermutung. In der Conic-Rechnung ist sie nicht nötig, da die einfache Kandidatenkopplung bereits ausreicht bzw. die Reste transparent ausgegeben werden.

## 5. Stand und weiterer Weg

[H] Die Hauptaufgabe „reduzierter Hüllraumtest“ ist pro Typ vollständig beurteilt: für K_eff=2,h_I=0 ist er nach (B) schon vor der ersten Rankberechnung ausgeschlossen als **Methode**, nicht als Bogenform; für alle anderen h_I fehlt die Existenzgarantie und selbst der volle hypothetische Grad ist zu groß. Es gibt keinen mathematischen Grund, dort eine riesige gekuppelte Kappenliste zu rechnen. Das spart die befürchteten CPU-Stunden und ist auch für größere s,K als Vorfilter nützlich.

[V] Der nächste aussichtsreiche Angriff ersetzt das Hüllpolynom durch (L2) mit ausgewählten geerbten Geraden und Resttangentenpolynomen. Die gemeinsamen Baer-Offsets, verborgenen Richtungen und die geerbten Offsets müssen gleichzeitig gewählt werden. Die lineare Konsistenz liefert eine monotone notwendige Bedingung, sofern der Grad des unbekannten Resttangentenpolynoms korrekt mitgeführt wird. Bei fertig gewählten Baer-Kappen kann zuerst die billige Kandidatenkopplung aus §3 greifen; die Lochbilanz ist die zweite, wesentlich stärkere Stufe bei steigender geerbter Auswahl. Eine allgemeine Schranke auf nichtkonische gemeinsame Dualbögen, oder ein endlicher vollständiger Test auf wenigen Familie-übergreifenden Baer- und geerbten Linien, fehlt. Nicht zu verwechseln mit dem Einzelnachbartest der Nr. 416/421. Für eine spätere Formalisierung bietet sich als Zertifikat eine Zeilenrelation der kleinen Tangentenmatrix an, die die Koeffizientenspalten annulliert, aber die rechte Seite nicht; damit wäre ein negativer Teilblock ohne globale Hüllkurve prüfbar. Die vorliegende Rechnung ist keine Lean-Formalisierung.

**Genaue Reststruktur:** die in §1 aufgelisteten markierten h_i-Verteilungen mit allgemeinen, nicht notwendig planaren PG(3,7)-Familienkappen, deren affine Offsets beide geerbte/ersetzte Dualbogenbedingungen und alle gemischten Kreuzschnittbedingungen erfüllen. Die gemeinsam konischen Fälle durch V∞ fallen vollständig; beide Typklassen dürfen nicht einmal bis auf einen Offset konisch sein (§3.2). Für den Rest gilt (L2) ohne BL. Keine Behauptung, dass dieser Rest leer sei; keine vollständige Liste nichtkonischer Kappen erzeugt. Die strukturelle Beschränkung über ersetzt/geerbte Typklasse ist spezifisch für André; der Rangpreis und (L2) gelten auch im echten subregulären Nicht-André-Fall.

## 6. Reproduktion

[N] ZIP mit eigener F₄₉-Arithmetik (F₇[i]/(i²−3)), Python 3, NumPy ausschließlich in `fixedtop.py` für exakte Tabellen-Gauß-Elimination ohne Fließkomma. Keine Netzabfrage durch die Programme. `run.sh` (POSIX sh) erzeugt jede Referenz neu und vergleicht byteweise, auch mit gesetztem PYTHONSAFEPATH. Keine Zeiten in Referenzausgaben. `SHA256SUMS` prüft sämtliche Paketdateien außer sich selbst. `audit.py` enthält die universelle Dimensionsrechnung, Geometrie- und Rohzählungen; `extend.py` den Spezialfall quadratische Conic; `conics.py` alle Polnormalformen und Komplementpräsentationen, `independent.py` deren unabhängige Vollrechnung, `outlier.py` und `outlier2.py` den Ein-Ausnahme-Test, `fixedtop.py` die exakten Interpolationsränge, `extra.py` den Lösch-/Gradtest, `segre.py` die lineare Bilanz mit positiven und negativen Kontrollen. Keine Repo-Prosa mitgeliefert. Der vollständige achtstufige Erst-Referenzlauf mit PYTHONSAFEPATH=1 endete in 4 min 43 s mit Code 0 und identischen Dateien. Danach wurden die Segre-Kontrollen auf beide Paritäten erweitert und separat mit denselben Umgebungsbedingungen nachgelaufen. Der zusätzliche kleine Ein-Ausnahme-Test wird parallel nach Pol gerechnet (JOBS, standardmäßig 4); der vollständige separate Wiederholungslauf mit JOBS=6 und PYTHONSAFEPATH=1 endete ebenfalls mit Code 0 und Identität der Referenz. Die finale Neun-Stufen-Fassung von run.sh vereint diese erfolgreich wiederholten Teile; sie wurde nicht nochmals als ein einziger Lauf ausgeführt.
