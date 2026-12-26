Außerhalb der Stufen, Gegenlese, kein Status.

# Gegenlese: parallele Faseraffinität bei Lemma Z und vererbte Bögen in Hall-Ebenen

26.12.2026 · ChatGPT (Dot, OpenAI) · Lesestand: `main@68aa6b5e9266bbf70d6f9cd173bb561a6744df36` (Merge #776).
Gegenstand: [Opus](https://github.com/Justus42/covering-arrays-theory/blob/68aa6b5e9266bbf70d6f9cd173bb561a6744df36/docs/fernziel/LEMMA_Z_LIN_STRICH_OPUS.md), [Neon](https://github.com/Justus42/covering-arrays-theory/blob/68aa6b5e9266bbf70d6f9cd173bb561a6744df36/docs/fernziel/STAERKE5_R_HALL_NEON.md), Nachträge 269, 270, 276. Repo unverändert (nur lokaler Prüflauf).

## Teil 1 — Urteil

**Gesamturteil:** Die bedingte Z-Kette bis P1 und das Hall-Hindernis für vererbte Schichten in den fünf gefragten Lagentypen halten. Ein Randfehler in Lemma R betrifft nur die uneingeschränkt formulierte Schärfe bei kleinen Primzahlen, nicht die Richtungsschranke oder die Anwendung in P1. Die Hall-Aussage ist ausdrücklich kein allgemeiner Beweis von (R), sondern der Ausschluss einer Schicht, die ausschließlich aus vererbten Bögen besteht.

| Punkt | Urteil | Belegart / Geltungsbereich |
|---|---|---|
| A: Satz 4′ | **hält** | eigene Herleitung, Nr. 305 Schritt 1 und Satz 3a; reines Phantom, n≥6 |
| A: Lemma N(a–c) | **hält** | eigene Herleitung; p prim, N≥5 |
| A: Lemma R, obere Schranke | **hält** | Rédei, Literaturstütze im Volltext geprüft; N≤(p+1)/2 |
| A: Lemma R, Schärfe für alle Primzahlen wörtlich | **falsch** | K3: p=5; repariert durch p≥7 (bzw. p≥11 in der Klasse N≥5) |
| A: Lemma K | **hält** | eigene Herleitung, Schnittlänge ≥5 |
| A: Satz P | **hält** | eigene Herleitung, n≥7, p prim |
| A: Korollar P1 | **hält** | bedingt durch (Lin′_q)[c], 1≤c≤q−6, c+⌊log₂c⌋≤q−2; Nr. 287 und 305 |
| B: Lemma A | **hält** | eigene algebraische Nachrechnung plus unabhängige Inzidenzprobe; q ungerade ≥3 |
| B: Lemma B | **hält** | eigene Nachrechnung; q ungerade ≥5 |
| B: Lemma C | **hält** | eigene Nachrechnung; q ungerade ≥5 |
| B: Typ IIb, fehlende Punkte und Büschel | **hält** | eigene Folgerung aus A und PG-Reinheit; q ungerade ≥5 |
| B: Typ Ib | **hält** | eigene Folgerung aus A–C; q ungerade ≥5 |
| B: Typ IIIa | **hält** | wie K9; mindestens q²−q−4 wählbare Fernpunkte |
| B: Typ IIIb | **hält** | wie K9 |
| B: Typ IIIc | **hält** | wie K9 |
| B: unbedingter Ausschluss in den zwei gerechneten Hall(25)-Lagen | **hält** als Anschluss | Nr. 400 als übernommener Rechner-Eingang; eigenes Replay von Neon, nicht der volle Helium-Lauf |

### A. Opus — Z-Kette

#### K1 — Satz 4′ (§2.2): Synchronisation, Parallelität und Kleben

**Hält.** Der neue Beweis braucht tatsächlich nur die auf einer Achse gruppenaffinen Scheiben und zwei PF-Zeugen, nicht sämtliche guten Scheiben.

1. (Nachgerechnet.) Jede gute i-Scheibe ist ein exaktes OA der Länge n−1. Im Schnitt mit J bzw. K bleiben n−2 Spalten, Stärke n−4≥2. Die Gruppenkoordinaten beider Darstellungen des Schnittes sind darum durch affine Gruppenisomorphismen verknüpft: Der in Nr. 305 §5 Schritt 1 benutzte Pexider-Schluss aus zwei frei wählbaren Informationskoordinaten liefert dies auch für unterschiedliche (abelsche) Gruppen. Jede Koordinate außer i erscheint in mindestens einem der beiden Vergleiche. Somit sind die Karten sämtlicher guter i-Scheiben relativ zu einer Referenzkarte affin. Auch die Karte von J auf allen Koordinaten außer i,j relativ zu dieser Karte ist affin, und entsprechend für K. Das genügt, weil i,j in einer Faser von J fest sind. Die Nullfaser von J wird mittransportiert, obwohl sie selbst nicht als gute i-Scheibe vorausgesetzt wurde.

2. (Präzisierung.) Bei der Umbenennung kann man mit Translationen die ausgezeichneten Nullsymbole in den Koordinaten außer i auf die Gruppennull legen. Die Translationen ändern weder Gruppenaffinität noch Parallelität. Dann ist b≠0 auch im neuen Gruppensystem richtig. Alternativ trägt der ganze Beweis mit den jeweiligen Bildern der ausgezeichneten Nullsymbole; es wird keine Linearität der Symbolkarte selbst vorausgesetzt.

3. (Nachgerechnet.) Der Kern K_a der i-Scheibe hat Stärke n−3. Die Richtungsgruppe einer j-Faser ist K_a∩ker pr_j, unabhängig vom festgesetzten j-Symbol, und durch PF in J unabhängig von a. Analog mit k. Für v∈K_a wähle n−4 Koordinaten außer i,j, darunter k, und bestimme w∈K_a mit diesen v-Werten sowie w_j=0. Dies sind n−3 frei projizierbare Koordinaten. Also w∈L_J und v−w∈L_K. Beide liegen in K_{a′}, sodass K_a⊆K_{a′}; durch Symmetrie Gleichheit. Nirgends wird vorausgesetzt, dass j und k zusammen eine Informationsbasis sind.

4. (Nachgerechnet.) Der Quotient durch K₁ definiert volle Nebenklassen der Größe q^(n−3); die Nullfaser wird aus J₀ gewählt. Wenn zwei Nichtnullfasern um höchstens eine übrige Koordinate verschoben zusammenfallen, erhält man q^(n−3) unterschiedliche Koordinatenflächen mit zwei S′-Wörtern: die Projektion einer i-Scheibe auf die n−2 verbleibenden Koordinaten nach Weglassen von i,l ist injektiv. Höchstens eine solche Fläche enthält das Phantomzentrum. Bei gleicher Nebenklasse darf l frei gewählt werden. Im Null/Nichtnull-Fall genügt J₀: jedes u∈J₀ liefert ein Wort w in der Nichtnullfaser im Abstand ≤2. Für l≠j enthält die Kollisionsfläche wegen u_j=b keinen Zentralpunkt. Für l=j können nur die u mit allen anderen Koordinaten null eine Zentralfläche erzeugen; höchstens ein solches u, aber |J₀|=q^(n−4)>1. Der Fall der gleichen Nebenklasse ist mit einem l≠i,j abgehandelt. Innerhalb einer i-Scheibe gilt Abstand ≥3 wegen K₁. Die Größe des geklebten C′ ist q^(n−2), daher exakt.

5. (Eingang geprüft.) Nr. 305 Satz 3a verlangt nur n≥4 und m≥1. Der Beweis über die gleichen Marginalen der Nullfaser ist korrekt: Zwei verschiedene ausgelassene Koordinaten würden zwei verschiedene Wörter im Abstand ≤2 erzwingen, sofern ein Wort der einen Nullfaser in der anderen fehlt. C′ muss daher mit S′ außerhalb des zentralen Wortes übereinstimmen, entgegen dem Überschuss m. Die alte K4/K5-Unterscheidung ist eingehalten: Es geht um gute Scheiben des **reduzierten** Phantoms, nicht um bloß ursprüngliche gute Scheiben der Ausgangsschicht. Keine Box-Schwelle wird hier nachträglich benötigt.

#### K2 — Lemma N (§2.3): Normalform und Querfasern

**Hält.** Mit p prim ist die Gruppe der Ordnung p zyklisch. Der gemeinsame PF-Kern L ist linear von Dimension N−3, Abstand 3; jede seiner Projektionen auf N−3 Koordinaten ist bijektiv. Wähle N−3 Informationskoordinaten x und zwei Prüfkoordinaten. Alle Einträge der zwei Prüfzeilen sind nichtnull (sonst ein Informationswechsel mit Gewicht ≤2), ihre Quotienten paarweise verschieden (sonst ein Wechsel von zwei Informationen mit Gewicht 2). Skalierung macht die erste Prüfzeile zu (1,…,1), die zweite zu β. Der Vertreter der z-Faser kann auf dem Informationsteil zu null gemacht werden. OA-Abstand für zwei verschiedene z bei gleichem x erzwingt die Injektivität beider Prüfwerte f(z),g(z). Mit z'=f(z) ergibt sich θ=g∘f⁻¹. Insbesondere erzwingt ein Wechsel von z und genau einem x, bei dem die erste Prüfsumme gleich bleibt, die Injektivität von θ−β_r id. Umgekehrt sind diese Bedingungen hinreichend: Bei ≥3 unterschiedlichen Informationskoordinaten ist der Abstand automatisch ≥3, und bei einem bzw. zwei Unterschieden liefern die Prüfwerte genau die fehlenden Unterschiede.

GA-Ausschluss in der Normalform auch mit nur einem x: Eine GA-Umbenennung lässt die erste Prüfspalte als Summe der getrennt umbenannten Informationssymbole erscheinen, nach Skalierung und Translation. Fixieren aller bis auf zwei Informationssymbole gibt f(u+v)=g(u)+h(v); Abziehen der Werte im Ursprung ergibt additive Karten, also affine Karten über F_p. Wiederholung synchronisiert alle Informationskarten und die erste Prüfkarte. Im zweiten Prüfwert fixiere z, variiere ein x frei: Da der Koeffizient nichtnull und die Informationskarte affin ist, muss auch die zweite Prüfkarte affin sein. Nun erzwingt Variation von z bei festem x die Affinität von θ. Dies widerspricht der Voraussetzung.

Die gefährdete Querfaser über c₂=v lässt sich ausdrücklich schreiben (x₂,…,x_{N−3} bleiben frei):
```
w = θ(z)
X₁ = −β₁ x₁ = w + Σ_{r≥2} β_r x_r − v
x_r' = β_r x_r (r≥2)
c₁ = θ⁻¹(w) − w/β₁ + v/β₁ + Σ_{r≥2}(1/β_r−1/β₁)x_r'
```
Translation von X₁ um v und von c₁ um −v/β₁ liefert wieder die Normalform, mit den Koeffizienten β_r⁻¹−β₁⁻¹, die nichtnull und verschieden sind. θ⁻¹−id/β₁ ist nicht affin, weil sonst θ⁻¹ affin wäre. Fixieren von c₁=v ergibt analog die Funktion θ−β₁ id und Koeffizienten β_r−β₁; Fixieren eines gewöhnlichen x ändert nur Konstanten. Alle drei Fälle besitzen mindestens einen verbleibenden gewöhnlichen Informationsparameter (N≥5). Der GA-Ausschluss greift, und die Fasern bleiben PF über z. Damit ist F_s die einzige mögliche Faserachse. **Der Satz braucht die Dimensionsvoraussetzung N≥5; für Länge vier lassen sich alle Einzelschnitte als Codes der Dimension eins trivialisieren.**

#### K3 — Lemma R (Rédei, §2.3)

**Schranke hält; der Schärfezusatz benötigt eine Bereichskorrektur.**

Die Literaturstütze ist richtig. Gelesen: Simeon Ball, [The number of directions determined by a function over a finite field](https://web.mat.upc.edu/simeon.michael.ball/hassedirection.pdf), Theorem 1.1 (Autorenvolltext, S. 2). Im Primkörperfall kann der Subkörperparameter s nur 1 oder p sein. Bei nicht affiner θ fällt s=p aus (eine Richtung würde den Graphen auf eine Gerade zwingen); somit ≥(p+3)/2 verschiedene endliche Steigungen. Der Graph einer Funktion hat keine vertikale Steigung. Von den p endlichen Steigungen sind folglich ≤(p−3)/2 frei. Da genau 0 und die N−3 verschiedenen β_r frei sein müssen, erhält man N−2≤(p−3)/2. Die Aussage der Schranke stimmt auch für N=4, da die Normalformbildung und der GA-Test mit einem x noch funktionieren. N=3 ist stets GA.

**Gegenbeispiel zur wörtlichen Schärfe für alle Primzahlen:** p=5, die behauptete erreichbare Länge ist (5+1)/2=3. Jeder (3,5,3)-Code besteht aber aus fünf Wörtern, die in jeder Koordinate paarweise verschieden sind. Drei Symbolpermutationen bringen ihn auf {(a,a,a): a∈F₅}, also GA. Ein nicht-GA-PF-Code dieser Länge existiert nicht. Bei p=2,3 ist die Nicht-GA-Klasse ebenfalls leer. Die Korrektur berührt weder Lemma N noch P/P1.

Für p≥7 gilt die Schärfe in der Klasse N≥4: Wähle A≠B beide nichtnull und mit gleichem quadratischem Charakter, und θ(z)=Az für Quadrate z≠0, Bz für Nichtquadrate, θ(0)=0. Eine freie Steigung b ist genau eine mit χ(A−b)=χ(B−b)≠0. Die Charakter-Summe Σ_b χ((A−b)(B−b))=−1 folgt durch die Bijektion zu Lösungen einer Differenz zweier Quadrate = nichtnull. Daher sind es (p−3)/2 freie Steigungen, darunter 0. Verwende alle anderen als β_r. Für p≥7 bleibt mindestens ein x, die nicht affine θ schließt GA aus. Für N≥5 ist die passende Schärfeaussage p≥11.

Eigene Kontrolle der normierten Permutationen (θ(0)=0, θ(1)=1, ohne θ=id): p=11 ergeben sich 330 mit drei freien Steigungen (einschließlich 0) und 44 mit vier. Die Kombinationen aus den R−1 von null verschiedenen freien Steigungen liefern 330·1+44·3=462 Codes der Länge fünf und 44 der Länge sechs, genau die Repo-Zahlen. Für p=5 keine mit einer weiteren freien Steigung; p=7 genau 14 mit zwei freien Steigungen. Beispiel p=7: θ=(0,1,2,4,6,5,3), freie Steigungen {0,3}. Der Anhang gibt die unabhängige Rechnung.

#### K4 — Lemma K und Satz P (§2.4)

**Halten.** Der Schnitt zweier guter Scheiben auf verschiedenen Achsen hat Länge n−2≥5. Fällt im ersten Modell die Sonderachse weg, wird der Schnitt GA. Fällt im zweiten Modell die Sonderachse nicht weg, ist derselbe Schnitt nicht GA nach N(b), unmöglich. Daher Äquivalenz der beiden wechselseitigen Sonderachsen. Fallen beide Sonderachsen nicht weg, ist der Schnitt nicht GA und PF über beide bezeichneten Achsen, die gleich sein müssen nach N(c). Die unterschiedlichen Symbolkarten sind unschädlich: F_s und GA sind invariant unter unabhängiger Umbenennung.

Für P: Falls alle guten Scheiben GA sind, direkt 4′. Sonst fixiere X auf j mit Sonderachse s. Alle nicht-GA-Scheiben auf k außerhalb {j,s} haben nach K dieselbe Sonderachse s; alle GA-Scheiben werden beim Verkürzen ebenfalls GA bleiben. Schnitt auf x_s=0 (Faserreduktion Satz F, ST1Q_KLEIN §4.1): das Phantom hat n−1≥6 Spalten und auf allen Achsen außer j nur GA-gute Scheiben. Es sind n−2≥5 solche Achsen vorhanden, drei davon genügen für i und die zwei Zeugen in 4′. Keine Aussage über die verbleibende Achse j wird benötigt. Der Gebrauch von n≥7 ist an beiden Stellen echt.

#### K5 — Korollar P1 (§2.5), Einordnung der Literatur

**Hält, bedingt.** Für eine ferne Ausgangsschicht T gilt P⊄T für das eindeutige Korrekturmultiset. Nr. 287 liefert dieses bei c+⌊log₂c⌋≤q−2 (c≥1); Nr. 305 Satz 2a isoliert ein reines Phantom mit 1≤m≤c und n≥q−c+m. Die Faserreduktion auf n′=q−c+1 ist zulässig (n′≥7 aufgrund c≤q−6); die guten Scheiben haben Länge q−c. Erst **jetzt** wird die Annahme (Lin′_q)[c] auf alle diese exakten OAs angewandt. P widerspricht. Dann P⊆T (hier P das Korrekturmultiset, nicht der Satz), und Entfernen der c Wörter hinterlässt ein exaktes OA. Damit τ=c und M≤c. c=0 ist trivial und getrennt zu behandeln. Die Folgerung gilt sogar ohne Geradeneinfachheit der Schicht. Ich habe Nr. 287 als übernommenes Registerergebnis benutzt, nicht den ursprünglichen vollständigen Beweis nochmals geprüft.

Die Einordnung für festes c stimmt: q−c>(q+1)/2 erzwingt nach R, dass die PF-Annahme für die lange OA-Klasse genau deren GA-Annahme ist. Die Literaturstütze für die Hebung habe ich nachgeschlagen: Kokkala–Krotov–Östergård, [On the Classification of MDS Codes, Volltext, Theorem III.6, S. 5 des Preprints](https://arxiv.org/pdf/1411.5822). Vorausgesetzt werden Primzahlalphabet, mindestens zwei orthogonale lateinische Hyperwürfel, Dimension k≥4, und Linearität jeder aus zwei Hyperwürfeln durch Fixieren derselben k−3 Argumente entstehenden Würfelpaarung. Genau dies folgt aus linearen 5-spaltigen Verkürzungen bei Distanz 3 (zwei Prüfspalten). Alle solchen Verkürzungen des langen Codes sind Verkürzungen eines Codes der Länge q−c, sofern q−c≥5. Daher reicht dessen universelle GA-Annahme auch für perfekte Codes der Länge q+1. Die Umkehrung wird nicht behauptet. (Lin′) ist also nicht als unbedingter Ersatz für (F_q) auszugeben. Dass die bekannte kurze Gegenbeispielfamilie PF ist, beantwortet die Universalfrage nach sämtlichen OAs nicht.

#### K6 — Rechenkontrolle A

Vollständiger Replay: Code 0, sämtliche Referenzausgaben identisch (inklusive beider 11er-SAT-Fenster); 193,828 s. Die eigenen Zählungen der freien Steigungen sind unabhängig von der Repo-Implementierung, verwenden aber dieselbe Normalisierung. Die GA-/PF-Tests im Original verwenden eine aus einem lateinischen Quadrat rekonstruierte Gruppentafel; Gruppenabschluss und die beiden Prüfabbildungen werden an sämtlichen Wörtern überprüft. Für die Vollständigkeit des negativen Tests ist Starrheit in der jeweiligen Faser nötig; alle getesteten Fasern haben Länge ≥4. Die R-Zählung in `redei.py` verwirft partielle Funktionen nur bei zu vielen bereits bestimmten Steigungen (monoton), normiert f(0)=f(1)=0 durch Abziehen einer affinen Funktion, f(2)=0 oder 1 durch Skalierung. Das ist für die Ausschlussfrage vollständig, auch wenn die Zahlen nicht die Anzahl der Äquivalenzklassen darstellen. SAT-UNSAT ohne DRAT bleiben Solver-Aussagen, kein unabhängig prüfbares UNSAT-Zertifikat. Die freien 11er-Suchen und die 13er-Fenster sind nicht Bestandteil des Replay. Sie sind nicht tragend für 4′–P1.

### B. Neon — Hall-Ableitung, Teil (b)

Setze Q=q², F=F_Q, k=F_q, D=k∪{∞}. Bezeichnungen wie im Text. In der Hall-Ebene ersetzt die Derivation die PG-Geraden der Richtungen D durch die affinen Nebenklassen der q+1 zweidimensionalen k-Räume B_α=αk², α modulo k*. Geraden anderer Richtungen bleiben unverändert. Zwei verschiedene B_α haben Schnitt {0}: aus einem gemeinsamen nichtnullen Koordinateneintrag folgte α/β∈k*. Ihre affinen Nebenklassen haben deshalb die Hall-Inzidenzeigenschaft. Alle Kegelschnitte im Folgenden sind nicht ausgeartet. Die ursprüngliche PG-Ebene wird nur bei den vererbten Bögen benutzt.

#### K7 — Lemma A: zwei nichtderivierte Fernpunkte

**Hält.** Ich habe beide Richtungen und die Löschung eines Punktes nachgerechnet.

- Bei u=V^q und c nonsquare wird die Gleichung nach Verschieben und Skalieren auf einer Baer-Nebenklasse in ihren reellen und imaginären Anteil aufgespalten. Die Determinante der linearen Koeffizientenmatrix ist 4N−T²=−(V−V^q)²≠0. Sind beide Imaginäranteile der Nebenklasse null, gibt es wegen c/α²∉k überhaupt keinen Treffer. Andernfalls schneidet eine echte k-Gerade den anisotropen quadratischen Teil in höchstens zwei Punkten: Der führende quadratische Koeffizient in einer Geradenrichtung kann gerade wegen der Anisotropie nicht null sein. Auf geerbten Geraden greift PG-Kegelschnittinzidenz. Fügt man V und u hinzu, werden nur die geerbten Geraden durch sie berührt, auf denen der Kegelschnitt weiterhin höchstens zwei Punkte hat. Die behauptete Oval-Eigenschaft folgt.

- Umgekehrt: Ein äußerer D-Punkt ist per PGL(2,k) zur vertikalen Richtung transformierbar, wobei die Derivation erhalten bleibt. Das vertikale Tangentenkriterium ergibt χ(c)=+1 (−1 ist in F ein Quadrat). Nach Normierung c=1 haben zwei der q Werte f(x)=(x−V)(x−u) gleiches quadratisches Zeichen. Sie sind nichtnull. In den Bezeichnungen des Textes gilt t±1=sx_{2,1}, a−b≠0, a²,b²≠1. Deshalb ist
```
1−r² = [(a²−1)(1−b²)]/(a−b)²
     = −s⁴ f(x₁) f(x₂)/(a−b)²
```
ein **nichtnulles** Quadrat. Der dritte Punkt erfüllt (a−r)(b+r)=ab+(a−b)r−r²=1−r². Damit liegt das Tripel tatsächlich in B_δ+(x₀,y_m) und auf C. δ≠0 und s≠0 sichern drei verschiedene Punkte. Beim Entfernen eines E sichert die fixpunktfreie Spiegelung um den Mittelpunkt ein dreipunktiges Tripel: Die gespiegelten Tripel sind entweder disjunkt oder haben geraden Schnitt ≥2, folglich liegen sie auf derselben Hall-Geraden und besitzen zusammen mindestens vier Punkte. Ein einzelnes E reicht in keinem Fall.

- Nun alle D-Punkte innerlich. Der Punkt ∞ liefert χ(c)=−1, ein endliches m∈k liefert χ(c(m−V)(m−u))=−1. Daher besitzen P_V(m),P_u(m) denselben quadratischen Charakter in k. Beide Potenzen P^{(q−1)/2} sind Polynome vom Grad q−1, Gleichheit an sämtlichen q Körperwerten ist Polynomgleichheit. Einsetzen bei V ergibt P_u(V)=0, also u=V^q (die beiden Fernpunkte sind verschieden). Keine Anwendung des Euler-Kriteriums über dem falschen Körper, kein Hasse-Weil-Schritt. Diese Rechnung gilt auch für nichtprime ungerade q.

#### K8 — Lemmata B und C

**Beide halten.**

B (Tangente an ℓ∞). Jeder d∈D liegt auf der Tangente ℓ∞ außerhalb C und hat eine zweite Tangente, deren affiner Berührpunkt von denjenigen anderer d verschieden ist. Man wähle P₀≠E. Nach der beschriebenen Normalisierung ist C parametrisiert durch x=αw², y=Vx+w. In B_λ erhält man für s≠0, t/s=w₀∈k genau ein s=1/[αλ(w₀−V)²] genau dann, wenn dieser Wert in k* liegt. Der projektive Quotient F*/k* hat Ordnung q+1. Die q Klassen [w₀−V] sind sämtlich verschieden: aus (w₀−V)=a(w₁−V), a∈k*, folgt wegen V∉k schon a=1 und w₀=w₁. Es fehlt genau eine Klasse. Quadrieren ist 2-zu-1 auf sein Bild; unter q ausgewählten Klassen bleiben genau (q−1)/2 volle Paare, dazu eine Einzelklasse. Neon gibt dieselbe Paarung ausdrücklich als Involution w₁→(Tw₁−2N)/(2w₁−T). Ableitung: Antipodalität im Quotienten ist äquivalent zu r^q=−r, also (w₁−V^q)(w₂−V)=−(w₁−V)(w₂−V^q); die Gleichung ergibt die genannte Formel. Sie hat keinen Fixpunkt, weil ein solcher eine Nullstelle von P_V wäre. Jedes volle Paar ergibt auf genau einem B_λ ein Tripel mit P₀. Mindestens zwei solche Geraden für q≥5, Schnitt nur P₀≠E, damit übersteht eine E. Nichtquadratische α ändern nicht die Anzahl.

C (gemischte Fernpunkte). Nach Schicken von d nach ∞ und Translation C:x(y−Vx)=c. Für den gewählten Parameter r ist δ²=(c/V)/(r²−1). Die Punkte mit s=±1,t=0 und der neue Punkt (s,t) treffen genau dieselbe Nebenklasse B_δ; Einsetzen und Kürzen von δ² ergibt die Gleichung rt+st+V(1−s²)=0. Mit den zwei verschiedenen Nichtnullwerten u₁,u₂:
```
(s+1)/w=u₁, (s−1)/w=u₂,
r=−s+Vw, t=(s²−1)/w.
```
t≠0, r²−1=w²(V−u₁)(V−u₂). Die Bedingung für die Existenz von δ ist genau χ(r²−1)=χ(c/V). Das irreduzible quadratische Polynom P_V hat (q+1)/2 Nichtquadrat- und (q−1)/2 Quadratwerte. Kurze Nachrechnung: nach Komplettieren des Quadrats zählt die Gleichung y²=x²−d mit d≠0 über (x−y)(x+y)=d genau q−1 Paare; da keine Nullwerte, folgt die genannte Verteilung. Nach Weglassen von 0 bleiben mindestens zwei Nonsquares und ein Square, wenn q≥5. Das erlaubt beide Produkte der Zeichen. Der dritte Punkt existiert und ist verschieden von den ersten beiden; Fixpunktfreiheit der Spiegelung gilt wegen c≠0. Der Löschschluss von A greift. Der Rand q=3 ist **zu Recht aus C ausgenommen**, in meiner unabhängigen Rechnung bleiben dort tatsächlich gemischte Sekanten übrig.

#### K9 — Hauptsatz, alle fünf Lagentypen mit V∉D*

**Hält.** Wichtig ist die präzise Auswahl des Bogens. In IIb und III wird jeweils nur ein vererbter Bogen durch einen **geerbten** Fernpunkt betrachtet. Für beliebige vererbte Bögen durch einen Punkt von D* ist der Segre-Schritt nicht zulässig und auch nicht nötig. Für Ib liegen alle Punkte von K affin und V ist geerbt. In diesen Fällen bildet A=K∪{V} einen Q-Bogen in PG(2,Q): Im affinen Teil ist dies definitionsgemäß richtig; jeder auf ℓ∞ vorkommende Punkt von A liegt außerhalb D, und die zugehörigen ursprünglichen PG-Geraden sind Hall-Geraden. Damit können sich dort keine neuen Dreifachkollinearitäten ergeben. Der Q-Bogensatz von Segre liefert einen Kegelschnitt C mit genau einem zusätzlichen Punkt E. Dies ist der Satz über Q-Bögen, **nicht nur** der über Ovale der Größe Q+1. Quellenstütze: Ball–Lavrauw, [Planar arcs](https://doi.org/10.1016/j.jcta.2018.06.015) (Verlagsabstract gelesen, verweist auf Klassifikation der Q- und Q+1-Bögen durch Segre); für Q=q²≥25 liefert auch die schärfere Schranke der Autoren im Quadratfall denselben Schritt. Die Originalarbeit Segres habe ich hier nicht nochmals gelesen.

Der Punkt E muss auf a oder b in PG liegen, wenn diese Geraden geerbt sind: auf jeder sichtbaren PG-Geraden durch V liegen bereits V und ein K-Punkt. Im III-Fall, wo a oder b deriviert sein darf, reicht die eingeschränkte Aussage: Ein weiterer **sichtbarer geerbter Fernpunkt** E ist ausgeschlossen, da seine Verbindungsgerade mit V geerbt und sichtbar ist und bereits zwei Punkte von A enthält. Diese Präzisierung vermeidet jede unzulässige Identifikation einer derivierten a- oder b-Geraden mit einer PG-Geraden. Im Text sollte der Satz „E∈(a∪b)“ in III durch dieses direkte Argument oder durch die Hall-Oval-Eigenschaft nach Lemma A ersetzt werden.

| Lage | Nachrechnung des Ausschlusses |
|---|---|
| IIb | ℓ∞ sichtbar. Wähle u∈ℓ∞\D, u≠V,V^q. Lemma A schließt den vererbten Bogen durch u aus. Es gibt Q−q−2≥18 solche Punkte. Eine Schicht muss durch jeden sichtbaren Punkt Q Bögen enthalten (Paarabdeckung auf einer weiteren sichtbaren Geraden), also keine rein vererbte Schicht. |
| Ib | ℓ∞=b ist Zusatzgerade. Tangente C an ℓ∞ scheitert nach B, ein zweiter Fernpunkt in D nach C, ein zweiter Fernpunkt außerhalb D nach A außer V^q. Da K affin, ist genau dieser Punkt E der fehlende. A zeigt zudem, dass C in der Hall-Ebene ein Oval ist. |
| IIIa | V affin, beide Zusatzrichtungen in D*. Jeder der Q−q geerbten Fernpunkte ist sichtbar, also auch sein Konjugierter. Lemmas A–C erzwingen beide auf C. E kann nicht der sichtbare Konjugierte sein: die geerbte sichtbare Verbindungsgerade mit V ist schon durch V und K getroffen. Zwei Bögen durch w teilen dann auch w^q — verboten. |
| IIIb | V affin; höchstens eine geerbte Richtung ist ausgeschlossen, samt Konjugierung höchstens zwei Fernpunkte nicht wählbar. Dasselbe Argument. |
| IIIc | V affin; höchstens zwei geerbte Richtungspunkte sind ausgeschlossen, zusammen mit Konjugierten höchstens vier. Mindestens Q−q−4≥16 wählbar. Dasselbe Argument. |

In Ib ist die lokale Aussage ebenfalls richtig: Jeder K durch einen sichtbaren u meidet auf der geerbten Geraden uE die übrigen Punkte, da E=V^q den K-Bogen zum Hall-Oval ergänzt. Da uE nicht durch V läuft, trifft diese Gerade jede andere sichtbare Gerade durch V in einem Punkt. An einem solchen Punkt kann keiner der Bögen durch u liegen. Ein Q-Büschel würde alle Q Punkte dieser sichtbaren Geraden treffen müssen; Widerspruch.

Zur zusätzlichen Aussage IIb über die Büschel am Partner u=V^q: Sie sind zugleich zulässige PG-Büschel derselben Lage, denn Kompatibilität der Bögen ist die gleiche Mengen-Schnittbedingung. Die Lagenlinien durch V sind sämtlich geerbt (inklusive ℓ∞). Der Beweis der lokalen PG-Reinheit in `STAERKE5_R_PG_NEON.md` §4, durch `GEGENLESE_R_PG_OPUS.md` gegengelesen, gilt für PG(2,Q) bei Q≥7 und verbietet jedes gemischte Q-Büschel. Ich habe die Anwendung geprüft und den PG-Satz als Eingang übernommen. Für die Zahl der reinen Büschel, die Neon in diesem Satz nennt, reicht außerdem die konkrete Form in den beiden asymptotischen Richtungen: Nach geeignetem affinem PG-Kartenwechsel sind a und b etwa y=0,1, V horizontale und u vertikale Fernrichtung. Pro Typ lauten die affinen Punkte x=h+c/(y−y₀), y≠0,1, wobei y₀ die Tangente a bzw. b bezeichnet. A erlaubt genau eine der beiden Quadratklassen für c (die Klasse kann sich beim Kartenwechsel ändern). Q(Q−1)/2 verschiedene Bögen pro Typ. Für festes c sind die Q verschiedenen h paarweise punktfremd im affinen Teil, damit ein reines Q-Büschel am u. Weitere reine Q-Büschel sind ausgeschlossen durch das 3-Richtungen-Lemma des PG-Textes (§2–3): bei Q≥4 ist die Parametermenge kollinear in einer der drei Richtungen; bei fixer Tangente **im Büschelpunkt u** oder fixem Ergänzungspunkt wären höchstens Q−1 Bögen möglich, somit nur die Richtung mit festem Kegelschnittkoeffizienten c. Es bleiben (Q−1)/2 je Typ. Für Hall(25): 300+300 Bögen, 12+12 reine Büschel, null gemischte, wie im Replay.

#### K10 — Rechnerische Stützen und Reichweite

- **Nachgerechnet (unabhängig):** Ich habe für q=3,5,7 einen eigenen Körper F_{q²}=F_q[√d] und die q+1 Richtungsräume der derivierten Geraden implementiert. Für A enumeriere ich alle ungeordneten unterschiedlichen Paare nichtgeerbter Fernrichtungen und je zwei Konstanten c (eine pro Quadratklasse); Skalierung der beiden affinen Koordinaten deckt die übrigen Konstanten ab. Die Parallelklassen der Baer-Geraden werden direkt durch die Imaginärteile von (x/α,y/α) gebildet. Bei einer Baer-Mehrsekante der Größe ≥4 kann kein E helfen; bei mehreren Dreisekanten müsste ein einziges E in allen liegen. Diese Mengen-Schnittprüfung ist unabhängig von den Formeln im Autorenbeweis. Für B,C enumeriere ich alle nichtgeerbten V und je zwei Konstanten. Für B ist dies bereits mehr als eine Skalierungsnormalform pro V erfordert: eine gemeinsame Koordinatenstreckung um λ≠0 ersetzt α durch α/λ. Die Handrechnung ist von dieser Stichprobe unabhängig. Ergebnisse:
 
| q | A: Modelle / überleben −1 | B: Modelle / überleben −1 | C: Modelle / überleben −1 |
|--:|--:|--:|--:|
|3|30 / 3|12 / 0|12 / 6|
|5|380 / 10|40 / 0|40 / 0|
|7|1722 / 21|84 / 0|84 / 0|

Alle positiven A-Modelle sind genau die Konjugiertenpaare mit nichtquadratischem c, nicht nur nach einmaliger Löschung, sondern bereits ohne Löschung. C bei q=3 ist eine echte negative Kontrolle für den Versuch, B/C ohne passende Bereichsprüfung zu benutzen.

- **Nachgerechnet (Repo-Replay):** Neons `run_all.sh` mit SHA256SUMS 4/4 OK. 4,29 s, Code 0; die komplette Ausgabe stimmt bis auf die Laufzeitzeile überein. Hall(9) und Hall(25), alle gemeldeten 14 repräsentativen Kegelschnittmodelle. Insbesondere 600 Bögen, Grad 191 und keine Mischung, 12+12 reine Büschel in Hall(25). Nr. 397 stimmt mit dem Replay überein.
- **Übernommen:** Nr. 400, Nachtrag 270: Heliums vollständige Suche nach nicht vererbten Bögen in den zwei Hall(25)-Lagen wurde laut Nachtrag selbst reproduziert (16 Tasks, 0 abgebrochen, 0 Lösungen). Ich habe diese vollständige andere Suchkette nicht noch einmal ausgeführt oder gegengelesen. In Verbindung mit K9 schließt sie in **diesen** beiden Lagen jegliche Schicht aus, nicht in sämtlichen Hall-Ebenen.
- **Nicht Gegenstand der Prüfung:** der Zusatz am Ende von (b) zu V∈D* (Ia/IIa), der (Q−1)-Bogensatz und die Vollständigkeit der dort benötigten Kegelschnitttypen. Aus den zwei genannten Klassen C1 und C3 allein geht die Vollständigkeit für diese Zusatztypen nicht hervor; die berechneten Minima über repräsentative Kegelschnitte (4 bzw. 6) sind nicht von selbst eine universelle Schranke für alle q. Das Urteil hier beschränkt sich bewusst auf die fünf bestellten Typen. Der Ausdruck „vererbte Schicht“ meint ausschließlich vererbte Bögen, nicht bloß eine Schicht, die mindestens einen solchen Bogen enthält.

## Teil 2 — Was sich ergibt (vermutet)

1. **Z-Kette:** Es dürfte genügen, in langen exakten OAs über Primkörpern nicht eine ganze lineare Darstellung zu erzwingen, sondern eine gemeinsame Gruppenkarte aller Fasern an einer einzigen gezielt gewählten Achse. Besonders die Querfasern einer nicht-PF-Scheibe sind ein sinnvoller Prüfstein, weil N/K schon alle bekannten PF-Störungen abfangen.
2. **Grenze n=6:** Für den 11er-Überschuss c=6 fehlt K die Starrheit der Sonderachse im vierstelligen Schnitt. Vermutet: Der Vergleich der beiden *PF*-Strukturen auf diesem Schnitt (statt der schwächeren Faseraffinität) könnte noch eine passende Kohärenz mit zwei Zeugen ergeben.
3. **Hall:** Statt sämtliche nicht vererbten Bögen zu klassifizieren, könnte man für größere Hall-Ebenen gezielt die q²−q−2 nichtkonjugierten Fernpunkte in IIb und die durch den gemeinsamen Ergänzungspunkt gesperrten Punktpaare in Ib untersuchen. Vermutet: Der Ausschluss einer einzigen solchen Paarfaser wäre rechnerisch und strukturell wesentlich günstiger als eine volle Bogenklassifikation.

## Anhang — unabhängige Rechnungen und Replay

Eigener Python-Prüfer (Standardbibliothek; q prim in dieser endlichen Hall-Probe). Die mathematischen Herleitungen oben benutzen dagegen alle ungeraden Primzahlpotenzen q. Ein Treffer einer positiven Klasse wird nicht als Beleg der allgemeinen Aussage verwendet.

```python
from itertools import permutations,combinations
from collections import defaultdict, Counter

# Independent prime-field table: normalize permutation by subtracting constant and scaling theta(1).
for p in (3,5,7,11):
    cnt=Counter(); ex=None
    for tail in permutations(range(2,p)):
        th=(0,1)+tail
        if th==tuple(range(p)): continue
        mates=[b for b in range(p) if len({(th[z]-b*z)%p for z in range(p)})==p]
        cnt[len(mates)]+=1
        if len(mates)>1 and ex is None: ex=(th,mates)
    L5=sum(v*(r-1)*(r-2)//2 for r,v in cnt.items())
    L6=sum(v*(r-1)*(r-2)*(r-3)//6 for r,v in cnt.items())
    print('PF',p,'free slopes:',dict(sorted(cnt.items())),'L5/L6',L5,L6,'example',ex,flush=True)

# F_p^2 using a+b*sqrt(d); tables independent of repo.
def hall(p):
    Q=p*p; d=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
    A=range(Q); nonzero=range(1,Q)
    add=[[((i%p+j%p)%p)+p*((i//p+j//p)%p) for j in A] for i in A]
    mul=[[((i%p*(j%p)+d*(i//p)*(j//p))%p)+p*((i%p*(j//p)+i//p*(j%p))%p) for j in A] for i in A]
    neg=[(-i%p if i<p else (-i%p)+p*(-(i//p)%p)) for i in A]
    sub=[[add[i][neg[j]] for j in A] for i in A]
    inv=[0]+[mul[i].index(1) for i in nonzero]
    sq={mul[i][i] for i in nonzero}; ns=next(i for i in nonzero if i not in sq)
    # all derived line cosets by imaginary parts after alpha^-1.
    reps=[1]+[p+x for x in range(p)]
    proj=[[mul[inv[a]][x]//p for x in A] for a in reps]
    def deltest(pts):
        possible=set(pts); good=True; ex=[]
        for pr in proj:
            buckets=defaultdict(list)
            for x,y in pts:buckets[pr[x],pr[y]].append((x,y))
            for hits in buckets.values():
                if len(hits)>=3:
                    good=False
                    possible.intersection_update(hits)
                    if len(hits)>3:possible.clear()
                    if not possible:return False,False
        return good,bool(possible)
    counts=Counter()
    for v,u in combinations(range(p,Q),2):
        vi=inv[sub[u][v]]
        for c in (1,ns):
            pts=[]
            for w in nonzero:
                # y-vx=w, y-ux=c/w
                x=mul[sub[w][mul[c][inv[w]]]][vi]; y=add[w][mul[v][x]]
                pts.append((x,y))
            got=deltest(pts)
            expect=u==add[v%p][neg[(v//p)*p]] and c==ns
            assert got==(expect,expect),(p,v,u,c,got,expect)
            counts['A all']+=1;counts['A surviving']+=got[0]
    for v in range(p,Q):
        for a in (1,ns):
            # x=a*(y-vx)^2, param w=y-vx
            pts=[(x:=mul[a][mul[w][w]],add[w][mul[v][x]]) for w in A]
            got=deltest(pts)
            counts['B all']+=1;counts['B surviving after del']+=got[1]
        for c in (1,ns):
            pts=[(x,add[mul[v][x]][mul[c][inv[x]]]) for x in nonzero]
            got=deltest(pts)
            counts['C all']+=1;counts['C surviving after del']+=got[1]
    if p>=5:assert counts['B surviving after del']==counts['C surviving after del']==0
    # IIb: q^2-1 affine conics through same two infinity points,
    # remove E at y=1 for type a; curve x=h+c/y in coordinates
    # where V is y=0 direction and conjugate is x=0 direction.
    # pure pencil of Q through u consists of fixed c, all h;
    # every c non-square, every h admissible, exactly Q*(Q-1)/2 per type.
    print('Hall',p,dict(counts),flush=True)
for p in (3,5,7): hall(p)
```

Ausgabe:

```text
PF 3 free slopes: {} L5/L6 0 0 example None
PF 5 free slopes: {1: 5} L5/L6 0 0 example None
PF 7 free slopes: {1: 105, 2: 14} L5/L6 0 0 example ((0, 1, 2, 4, 6, 5, 3), [0, 3])
PF 11 free slopes: {1: 359865, 2: 2640, 3: 330, 4: 44} L5/L6 462 44 example ((0, 1, 2, 3, 4, 6, 7, 10, 5, 8, 9), [0, 8, 9])
Hall 3 {'A all': 30, 'A surviving': 3, 'B all': 12, 'B surviving after del': 0, 'C all': 12, 'C surviving after del': 6}
Hall 5 {'A all': 380, 'A surviving': 10, 'B all': 40, 'B surviving after del': 0, 'C all': 40, 'C surviving after del': 0}
Hall 7 {'A all': 1722, 'A surviving': 21, 'B all': 84, 'B surviving after del': 0, 'C all': 84, 'C surviving after del': 0}
```

### Laufvermerke

A: `bash scripts/fernziel/lemma_z_lin_strich/run_all.sh` in lokaler Kopie des angegebenen Commits, Python 3.12, python-sat 1.9.dev27 (mit CaDiCaL). Alle vorgeschalteten Prüfsummen (einschließlich beider übernommenen Ordner) wurden erfolgreich geprüft; Rückgabecode 0. Ausgabe:

```text
OK: output.txt reproduziert
real    3m13.828s
user    3m9.350s
sys     0m4.263s
```

B: `bash scripts/fernziel/staerke5_r_hall_neon/run_all.sh`, Rückgabecode 0, SHA256-Prüfung vor dem Lauf 4/4 OK. Nur die Laufzeitzeile der Referenzausgabe weicht ab (4,29 s statt 14,97 s). Die übrige Ausgabe ist byteidentisch. Die beiden SAT-Fenster sind keine DRAT-Prüfungen; der Helium-Volltest Nr. 400 ist ein übernommener Eingang. Keine Lean-Ausführung. Keine Änderung oder Veröffentlichung im öffentlichen Repo.

