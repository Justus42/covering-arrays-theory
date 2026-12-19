Außerhalb der Stufen, ungeprüft, kein Status.

# CA-Nachtrag: Bei q=7 sind bis zu zwei Zusatzzeilen löschbar

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Der Ausschluss für eine Zeile stammt aus einem internen Nachlauf; hier geprüft und auf zwei Zeilen erweitert. Prosa, nicht extern gegengelesen, kein Lean, keine Repo-Änderung. Anschluss an chatgpt-ca-phantom-parallelschnitte-abstand.md.

| Aussage | Belegart | Grenze |
|---|---|---|
| Jedes exakte 6-Spalten-Array der Stärke 4 über 7 Symbolen lässt sich durch unabhängige Symbolumbenennungen linearisieren. | übernommen (Kokkala–Krotov–Östergård, Satz III.7; Kor. III.10) | Klassifikation nachgeschlagen, ihre Rechnung nicht reproduziert. |
| Jedes 7-Spalten-Covering-Array der Stärke 5 mit 7^5+c Zeilen, c=0,1,2, enthält ein exaktes OA mit 7^5 Zeilen. | hergeleitet | Keine Linearitätsannahme über das Eingabearray. |
| Dieselbe Rekonstruktion liefert für c=3 eine affine Referenz nach Symbolumbenennung; alle Abweichungen liegen in einem Teilprodukt mit höchstens drei Symbolen je Koordinate. | hergeleitet | Löschbarkeit bei c=3 nicht gezeigt. |

## 1. Überschussmarginalen

**Hergeleitet.** Sei S das Zeilenmultiset. Für jede Menge I von fünf Koordinaten setze E_I = Projektion(S) − 1. Alle E_I sind nichtnegativ und haben Masse c. Ihre Projektionen auf kleinere Koordinatenmengen sind konsistent, da die Projektion der abgezogenen Eins-Tabelle nur von der Zahl behaltener Koordinaten abhängt.

Für c≤3 sind diese Marginalen die Projektionen eines Zeilenmultisets P der Masse c. Wähle eine Koordinatenmenge A mit höchstens c−1 Koordinaten, die die maximale Zahl unterschiedlicher positiver Atome realisiert. Dazu starte leer und erweitere jeweils um eine Koordinate, die ein bisheriges Atom spaltet. Nach höchstens c−1 Erweiterungen ist keine Einzelkoordinate mehr spaltend. Jedes Atom von E_A bestimmt damit in jeder weiteren Koordinate einen eindeutigen Wert. Das ergibt P, gewichtet mit den Atommassen. Es stimmt mit E in allen Marginalen bis Stärke 5−|A| überein: Erst A und die gewünschte Koordinatenmenge gemeinsam betrachten, dann A verwerfen.

Auf einer Fünfermenge hat die Differenz E_I−P_I positive Masse höchstens c und alle Marginalen bis Stärke 5−|A| null. Eine nichtnull ganzzahlige Tabelle mit verschwindenden Marginalen bis Stärke t hat positive und negative Masse je mindestens 2^t. Bei t=0 ist dies die Nullsummenbedingung. Bei t>0 wähle eine Koordinate mit mindestens zwei nichtleeren Trägerschnitten und induziere in jedem über t−1. Hier ist 2^(5−|A|)>c. Also E_I=P_I. Der Fall c=0 ist direkt.

**Hergeleitet.** Sei D_i die Menge der in P auftretenden Symbole der Koordinate i. Ein Schnitt bei einem Wert außerhalb D_i ist *gut*: Er hat genau 7^4 Zeilen und ist ein exaktes OA der Stärke 4 auf den übrigen sechs Koordinaten. Das folgt unmittelbar aus den Fünfermarginalen, in denen i beibehalten wird. Es gibt je Achse mindestens vier gute Werte. P muss nicht in S liegen.

## 2. Linearisierungen der guten Schnitte synchronisieren

**Übernommen (Quelle).** [Kokkala–Krotov–Östergård, On the Classification of MDS Codes, Satz III.7 und Korollar III.10](https://arxiv.org/abs/1411.5822). Jeder (6,7^4,3)-Code ist äquivalent zu einem linearen. Das gilt damit für jeden guten Schnitt. Die Koordinatenpermutation der Äquivalenz kann im Zielcode absorbiert werden; übrig bleiben koordinatenweise Symbolumbenennungen.

**Hergeleitet.** Über einem Primkörper ist jede koordinatenweise Symbolpermutation zwischen zwei affinen Abstand-3-MDS-Codes der Dimension mindestens zwei selbst komponentenweise affin. Nimm eine systematische Darstellung mit Eingaben u_1,…,u_d und einem Ausgabewert b+Σ a_j u_j; alle a_j sind ungleich null, weil jeder d-Koordinaten-Schnitt bijektiv ist. Im Ziel gilt eine ebensolche Gleichung mit permutierten Eingaben. Variiere eine Eingabe um ein Inkrement und eine andere frei. Die entsprechende diskrete Differenz der Ausgabepermutation ist dann für alle Basiswerte konstant. Alle Inkremente sind möglich. Damit ist die Ausgabepermutation affin (die additive Gruppe des Primkörpers ist zyklisch), und nun sind es durch Variation je einer Eingabe auch deren Permutationen. Dasselbe Argument behandelt die zweite Ausgabe.

**Hergeleitet.** Wähle drei Achsen i,j,k und gute Schnitte J,K auf j,k. Linearisere J global. Sei g eine Linearisierung von K. Auf J∩K sind beide Darstellungen affine MDS-Codes der Länge fünf und Dimension drei; folglich ist g auf jeder Koordinate außerhalb j,k affin. Wende g_j global auf Koordinate j an. Das lässt J affin und macht K affin, denn g_k ist für den Schnitt K irrelevant und alle übrigen g-Komponenten sind schon affin. Die Schnittwerte werden bei der globalen Umbenennung mitgeführt.

Jeder gute Schnitt auf i ist nun in denselben globalen Symbolen affin: Vergleiche seine eigene Linearisierung nacheinander auf den Kreuzungen mit J und K. Der erste Vergleich erzwingt affine Komponenten außerhalb i,j, der zweite außerhalb i,k, zusammen überall außerhalb i. Jetzt gibt es auf drei verschiedenen Achsen je einen affinen guten Referenzschnitt. Für jeden weiteren guten Schnitt lassen sich zwei dieser Referenzen auf anderen Achsen wählen. Derselbe Vergleich macht **alle** guten Schnitte in gemeinsamen Symbolen affin.

## 3. Von gemeinsamen Symbolen zu einem einzigen exakten Array

**Hergeleitet.** Auf der Achse i sind die guten Schnitte parallel. Lösche in zwei von ihnen dieselbe weitere Koordinate r. Die Projektionen sind affine Hyperebenen in F_7^5 und können sich in höchstens c≤3 Punkten schneiden: Jeder gemeinsame Punkt muss ein Überschusstupel sein. Nichtparallele Hyperebenen schneiden sich aber in 7^3 Punkten, identische haben 7^4. Folglich sind sie parallel und verschieden. Ihre Normalen sind jeweils die Gerade im zweidimensionalen Prüfraum, auf der Koordinate r null ist. Für zwei verschiedene r sind diese Geraden verschieden (sonst gäbe es eine Prüfform mit zwei Nullen, im Widerspruch zu den paarweise unabhängigen Prüfspalten). Damit teilen die guten i-Schnitte den ganzen Prüfraum. Sei H eine gemeinsame 2×6-Matrix.

Auf J ist Hx_{−i} konstant auf jeder Faser eines guten i-Werts. Schon eine volle Faser zeigt, dass ihre Richtungen vom linearen Anteil vernichtet werden. Alle Fasern von J nach i sind parallel und nichtleer; daher hat das Syndrom auf J die affine Form ui+v, wobei i hier für den i-ten Eintrag steht. Für alle guten i-Werte ist dies das Syndrom des gesamten i-Schnitts. Der Vektor u kann in keinem der sechs Spaltenräume von H liegen: Sonst hätten zwei gute i-Schnitte nach Löschen von r identische Projektionen. Somit ist
\[
  C=\{x\in\mathbb F_7^7:H x_{-i}=u x_i+v\}
\]
ein affiner Abstand-3-MDS-Code. Er stimmt mit S in jedem guten i-Schnitt überein.

Auf jeder anderen Achse r und in jedem ihrer guten Schnitte sind S und C affine Flächen der Dimension vier. Ihr Schnitt enthält je die ganze Faser für zwei verschiedene gute i-Werte. Die Fasern haben Dimension drei und liegen auf verschiedenen i-Niveaus; ihre affine Hülle hat Dimension vier. Die beiden Flächen sind daher gleich. Insbesondere liegt die signierte Differenz
\[
  B = S-C-P
\]
ganz im Teilprodukt D=∏ D_i. Sie hat alle Marginalen bis Stärke 5 null.

## 4. Zwei Zeilen sind löschbar

**Hergeleitet.** Für c≤2 ist D ein binärer Teilwürfel mit d≤7 variablen Koordinaten. Der Schnitt C∩D hat Hamming-Abstand mindestens drei. Die Radius-eins-Kugeln darin, gerechnet im ganzen binären Teilwürfel, sind disjunkt; damit
\[
 |C\cap D| \le \left\lfloor \frac{2^d}{d+1}\right\rfloor \le 16 .
\]
Die negative Masse von B ist höchstens |C∩D|+c≤18, da S nichtnegativ ist. Wäre B nichtnull, hätte sie nach dem Nullmarginalen-Lemma mindestens 2^5=32 negative Masse. Also B=0, das heißt S=C+P als Multisets, und genau die c Korrekturzeilen können gelöscht werden. Insbesondere existiert das Ein-Zeilen-Phantom q=7 nicht.

**Offen.** Für c=3 liefert der entsprechende ternäre Kugeltest bis zu ⌊3^7/15⌋=145 statt 16. Die Rekonstruktion gilt, aber der letzte Ausschluss nicht. Der Befund ergibt weder Lemma Z noch eine Aussage für q≥8.

