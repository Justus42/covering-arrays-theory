Außerhalb der Stufen, ungeprüft, kein Status.

# Falsifikationstest: beliebig wechselnde affine Schnitte auf einer Steuerachse

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Prosabeweis, nicht unabhängig gegengelesen. Anschluss an Nr. 293 und chatgpt-ca-falsifikation-wechselnde-pruefraeume.md. Keine Repo-Änderung, kein Lean und keine numerische Suche.

| Aussage | Belegart | Grenze |
|---|---|---|
| Fast deckende Hyperflächenanordnungen haben bis auf O_C(1) Ausnahmen eine Parallelklasse oder ein Büschel der Kodimension zwei. | hergeleitet | Geometrischer Kern feldfrei in affinen Räumen; hier über F_q angewandt. |
| Im Ein-Steuerachsen-Modell mit einem exakten affinen Abstand-3-Code je Steuerwert ist kein Zeuge mit τ≥εqc möglich, auch bei beliebig wechselnden Prüfräumen. | hergeleitet relativ zum robusten Löschlemma Nr. 293 | q→∞ durch Primzahlpotenzen, c≤Cq^(q−3), C fest; alle Ausgangsschnitte exakt und affin. |
| Im echten Viererfall werden die Prüfräume zu Transversalen einer Regelschar. Eine zweidimensionale Inzidenzbilanz widerlegt die erforderliche Deckung durch c Zusatzzeilen. | hergeleitet | Kein Invers-Theorem für beliebige Schichten. |
| Schichten ohne exakten affinen Ausgangscode und Modelle mit vielen Steuerkoordinaten. | offen | Lemma Z nicht bewiesen. |

## 1. Modell und Hyperebenenlemma

Nach Fixieren der zwei äußeren Anker sei S eine Schicht mit q alten Spalten, Stärke q−2 und Q+c Zeilen, Q=q^(q−2). Eine der alten Spalten wird als Steuerachse gewählt. Auf jedem der q Steuerwerte enthält S einen affinen Abstand-3-Code C_a in n=q−1 Datenkoordinaten der Größe F=q^(q−3). Die restlichen c≤CF Zeilen sind frei. Der 2-dimensionale Prüfraum D_a der jeweiligen Klasse darf beliebig wechseln.

Bei Weglassen der Steuerachse und einer Datenkoordinate j erzeugt jeder C_a eine affine Hyperebene mit F Punkten in einem Raum von qF Punkten. Ihre Normalgerade ist die eindimensionale Schnittgerade des Prüfraums D_a mit P_j={w:w_j=0}, identifiziert durch Weglassen des Nullkoeffizienten j. Keine D_a liegt in P_j; und für zwei verschiedene j,k besitzt D_a keine nichtnullige Form, die in beiden Koordinaten verschwindet. Das ist die übliche Zweispalten-Bedingung für Abstand 3.

**Hergeleitet (dominante Familie).** Wir betrachten den tatsächlich auftretenden affinen Raum der Dimension q−2 (q hinreichend groß). Eine Anordnung von q Hyperebenen mit qF Inzidenzen und höchstens CF fehlenden Punkten besitzt bis auf O_C(1) Ausnahmen entweder eine Parallelfamilie oder ein Büschel durch denselben affinen Unterraum der Kodimension zwei. Wiederholungsüberschuss und Zahl fehlender Punkte sind gleich; nenne sie R. Höchstens 2R Inzidenzen sind nichtprivat. Eine Basis-Hyperebene B enthält damit höchstens 2CF/q nichtprivate Punkte. Für q>2C gibt es keine zweite Kopie von B. Nichtparallele Hyperebenen schneiden B in Spuren der Größe F/q, und verschiedene Spuren überlappen in höchstens F/q² Punkten. Sind es k verschiedene Spuren, liefert Inklusion–Exklusion mindestens kF/(2q) nichtprivate Punkte auf B, da k≤q. Also k≤4C.

Gruppiere nach Spuren auf B und zusätzlich in die eine Parallelgruppe. Mehrfachkopien gleicher Hyperebenen gibt es insgesamt höchstens C. Wähle aus der größten Gruppe A verschiedene Mitglieder, wobei A≥a_C q für ein festes a_C>0 und q groß. Wähle in einer anderen Gruppe b verschiedene Mitglieder. Höchstens q Paare sind parallel, da sich Richtungen in einem Büschel nicht wiederholen. Jede übrige Kreuzung besitzt mindestens (1−1/q)F/q Punkte **außerhalb** B; ihre Schnittmenge kann nicht ganz in B liegen, da die Spuren verschieden sind. Außerhalb B liegt jeder Punkt höchstens in einem Mitglied jeder Gruppe. Damit
\[
 R\ge(Ab-q)(1-1/q)F/q.
\]
Also b=O_C(1), und alle bis auf O_C(1) Hyperebenen liegen in der größten Gruppe samt gegebenenfalls B. Die Argumentation benötigt nur affine Inzidenzen und Schnittgrößen, nicht Koordinatenrechnung.

Im Modell gilt das Lemma für jedes j, weil fehlende Resttupel von den c freien Zeilen getroffen werden müssen. Schreibe K=K(C) für eine einheitliche Konstante für Ausnahmen und eventuelle Mehrfachkopien. Im Parallelfall haben q−O_C(1) der D_a eine feste Schnittgerade in P_j. Im Büschelfall liegen ihre Schnittgeraden in einem festen 2-Raum U_j⊂P_j und belegen q−O_C(1) **verschiedene** projektive Punkte: Hyperebenen derselben Richtung im selben Büschel sind identisch.

## 2. Mindestens eine parallele Projektion

**Hergeleitet.** Für c<F/2 hat die Basis-Hyperebene in jeder Projektion weniger als F/q gemeinsame Punkte; alle Mitglieder sind also parallel. Zwei parallele Projektionen j,k zwingen fast alle D_a gleich: Ihre beiden Schnittgeraden sind verschieden und spannen D_a auf. Daher genügt Nr. 293 sofort, für c<F/2 sogar ohne Ausnahme. Im Folgenden darf c≥F/2 vorausgesetzt werden, sodass O_C(F)=O_C(c).

Angenommen, genau eine Projektion j ist parallel. Auf den meisten D_a liegt dann eine feste Form u, die genau bei j eine Null hat (zwei Nullen verbietet der Abstand). Wähle eine andere Projektion k. Deren dominantes Büschel liefert den 3-Raum E'=span(u,U_k), der q−O_C(1) verschiedene D_a enthält: Der Schnitt in P_k zusammen mit u spannt D_a auf.

Streiche die Koordinate j aus E'. Hat der Restriktionsraum Dimension 3, skaliere die verbleibenden Koordinaten, damit u dort aus Einsen besteht. Schreibe eine Basis als (1,v,w). Die q−2 Spaltenpunkte (v_i,w_i) sind paarweise verschieden und nicht kollinear. Sie bestimmen mindestens √(q−3) Richtungen: Bei maximal m Punkten auf einer Geraden sieht ein äußerer Punkt m Richtungen, und von einem festen Punkt aus sind es mindestens (q−3)/(m−1). Jede Richtung verbietet eine zweite Prüfform durch u (die Form nimmt gleiche Werte auf dem entsprechenden Spaltenpaar an). Von q+1 möglichen Formen bleiben also weniger als q−O_C(1), ein Widerspruch.

Hat der Restriktionsraum Dimension 2, wird j wirklich zur zweiten Steuerkoordinate. Für alle dominanten D_a ist ihre Restriktion die gleiche 2-dimensionale Prüffläche: Rangverlust würde auf zwei verbleibenden Spalten den Mindestabstand verletzen. Bei festem j-Wert ist deshalb jeder verkürzte affine Schnitt eine Nebenklasse dieser einen Prüfmatrix. Das Modell aus den dominanten Ausgangsschnitten ist in S enthalten und hat h=0, η≤c+O_C(F)=O_C(c). Nr. 293 mit zwei Steuerkoordinaten liefert τ=O_C(√q c log q). Die Verschiebung ist hier durch die gemeinsame **lineare Restriktion** legitim; es wird nicht die im feldfreien Bericht gestrichene Behauptung über beliebige Färbungen benutzt. Bei mindestens zwei parallelen Projektionen ist bereits das gemeinsame Ein-Steuer-Modell gewonnen.

## 3. Nur Büschel: schneidende Richtungsgeraden sind unmöglich

**Hergeleitet.** Wir verwenden nun projektive Sprache: Ein 2-Raum U_j oder D_a ist eine projektive Gerade. Die U_j sind paarweise verschieden. Wären zwei gleich, so träfen fast alle D_a dieselbe Gerade in zwei verschiedenen Punkten (zwei Nullen für eine nichtnullige Form sind ausgeschlossen); dann wäre D_a=U_j⊂P_j, ebenfalls unmöglich.

Schneiden sich zwei U_j,U_k, so liegen q−O_C(1) verschiedene D_a in der gemeinsamen projektiven Ebene E'=span(U_j,U_k), weil jede dieser Geraden beide in verschiedenen Punkten trifft. Dualisiere in dieser Ebene. Jede Koordinate i liefert einen Punkt p_i dual zu E'∩P_i. Keine Koordinate ist auf E' identisch null; zwei p_i sind nicht gleich, da auf jedem darin liegenden D_a die entsprechenden beiden Koordinaten unabhängig sind. Die dominanten D_a liefern eine Punktmenge T von Größe q−O_C(1). Keine Verbindungsgerade von zwei p_i enthält einen T-Punkt (das ist wieder das Verbot zweier Nullen). Für jedes feste i liegen aber q−O_C(1) Punkte aus T auf **verschiedenen** Geraden durch p_i. Das folgt aus der dominanten Büschelfamilie für i, deren Schnittpunkte auf der primalen E'∩P_i bis auf O_C(1) alle verschieden sind.

Damit bleiben von den q+1 Geraden durch p_i nur O_C(1), auf denen andere p-Punkte liegen können. Bei q−1 p-Punkten ergibt das eine Gerade mit Ω_C(q) p-Punkten. Ein p-Punkt abseits davon sähe Ω_C(q) verschiedene Geraden, Widerspruch. Also lägen alle p-Punkte auf einer Geraden. Dann gäbe es in E' eine nichtnullige Form, die auf **allen** Koordinaten verschwindet, ebenfalls unmöglich.

## 4. Paarweise windschief: der Viererfall und seine Löcher

**Hergeleitet.** Seien nun die U_i paarweise windschief. Setze E=U_1⊕U_2 (Vektordimension 4). Die dominanten D_a zu 1 und 2 liegen in E und sind q−O_C(1) verschieden. Für jedes weitere j trifft U_j mindestens zwei dieser D_a in verschiedenen Punkten und gehört damit ebenso zu E. Wähle U_3. Sie ist der Graph eines Isomorphismus von U_1 nach U_2, weil sie zu beiden windschief ist. Identifiziere die beiden 2-Räume durch diesen Isomorphismus. Die Geraden, die alle drei treffen, sind genau D_t=t⊕t, t ein 1-Raum in U_1. In der Darstellung als 2×2-Matrizen ist ihre Vereinigung die projektive Rang-eins-Quadrik. Die q−O_C(1) Ausgangsschnitte, die zu 1,2,3 gleichzeitig dominant sind, heißen Kern.

Jede U_j trifft mindestens drei verschiedene D_t des Kerns. Die Determinante auf der 2-Raum-Geraden U_j ist ein homogenes quadratisches Polynom und daher identisch null, wenn sie auf drei projektiven Punkten verschwindet. Eine Gerade aus Rang-eins-Matrizen besitzt einen festen linken oder einen festen rechten Faktor (zwei unabhängige Rang-eins-Matrizen mit beiden Faktoren unabhängig hätten Rang-zwei-Summe). Weil U_j mehrere D_t trifft, liegt sie in der **gegenüberliegenden** Schar. Jede Hyperfläche P_j∩E enthält U_j und genau eine der D_t, nenne sie D_{\delta_j}. Denn eine lineare Form auf 2×2-Matrizen, die eine ganze Gerade mit festem Faktor vernichtet, entspricht einer nichtnulligen Paarung vom Rang eins; sie vernichtet auf der anderen Seite genau einen Faktor. Kein D_t des Kerns ist in P_j enthalten. Es bleiben also nur O_C(1) mögliche δ_j. Für eine feste verbotene Gerade D_* gibt es m=Ω_C(q) Koordinaten j mit δ_j=*.

Für jedes solche j fehlt im dominanten affinen Büschel der Hyperebene der Richtung U_j∩D_*: Kein geometrisch zulässiger Kerncode kann D_* benutzen. Bis auf O_C(1) dieser j kann auch kein Ausgangscode außerhalb des Kerns diese Hyperebene füllen. Ein solcher D_a ist nicht D_* und kann daher höchstens einen Punkt von D_* enthalten; die Punkte U_j∩D_* sind verschieden. Wir streichen diese höchstens O_C(1) Ausnahmen. Nenne die fehlende Hyperebene A_j (die eindeutige Hyperebene der fehlenden Richtung durch das Zentrum des dominanten Büschels). Sie enthält F Resttupel. Alle dominanten Hyperebenen zusammen treffen sie nur im gemeinsamen Zentrum, die O_C(1) übrigen können je höchstens F/q Tupel liefern. Auf jedem A_j fehlen daher mindestens F−O_C(F/q) Resttupel.

**Hergeleitet (letzter Schritt).** Werte eine Basis von D_* auf den freien c Zusatzzeilen aus. Beide Formen haben Koeffizient null in jedem der m gewählten Datenplätze j. In dieser gemeinsamen zweidimensionalen Syndromebene entspricht A_j einer Geraden L_j, und die L_j haben verschiedene Richtungen. Ein einzelnes Punktsyndrom auf L_j kann nach der Projektion auf die Restwörter höchstens F/q verschiedene Tupel beitragen. Setze für einen Syndrompunkt s das Gewicht w_s=min(Zahl der Zusatzzeilen mit Syndrom s /F,1/q). Es gilt Σ_s w_s≤C. Für jede L_j muss
\[
 \sum_{s\in L_j} w_s \ge 1-O_C(1/q)
\]
gelten. Schreibe d(s) für die Zahl dieser m Geraden durch s und I=Σ_s w_s d(s). Zwei Geraden schneiden sich höchstens einmal. Deshalb
\[
 \sum_s w_s d(s)(d(s)-1)\le m(m-1)/q,\qquad
 I^2\le C\sum_s w_s d(s)^2\le C\bigl(I+m(m-1)/q\bigr).
\]
Das ist mit I≥m(1−O_C(1/q)) und m=Ω_C(q) unvereinbar. Der allseitige Büschelfall fällt.

## Ergebnis und Grenzen

Damit kann kein Zeuge mit τ≥εqc aus **einem exakten affinen Abstand-3-Ausgangscode pro Wert einer Steuerachse** gewonnen werden, selbst mit frei wechselnden Prüfräumen beliebiger Gesamtdimension. Die maximale behandelte Löschschranke ist O_C(√q c log q). Die Vierdimensionalität musste nicht als Eingang angenommen werden: Zwei windschiefe dominante Büschel zwingen den Kern bereits in vier Dimensionen.

Feldfrei sind das anfängliche Hyperebenenlemma und die letzte gewichtete Inzidenzbilanz. Die Reduktion auf Prüfräume, Regelschar und die gemeinsame Syndromebene nutzt die linearen Ausgangscodes. Nicht behauptet wird eine entsprechende Struktur für nichtlineare exakte Schnitte oder für allgemein unvollständige Schnitte. Diese sind der nächste echte Falsifikationsversuch; das bloße Erhöhen der Dimension der wechselnden Prüfräume reicht im getesteten Bau nicht mehr.

