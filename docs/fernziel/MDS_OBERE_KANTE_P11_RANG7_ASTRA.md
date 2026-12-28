# Obere MDS-Kante bei 11 – Rang 7 und Breite in Rang 8

**Rang 7 bleibt offen.** Teil (a) ist vollständig. In jedem Siebenerraum über einem ungeraden Raum O sind je zwei aktive Richtungen in O orthogonal. Das erfasst alle 50 Ankerbahnen, einschließlich 5, 7 und 9. Für (b) fällt Anker 3 in **11 159 091 verschiedenen Siebenerräumen** durch das normierte Paar, darunter alle mit einer zusätzlichen Gleichung auf drei Stellen und alle mit mindestens sechsdimensionalem Schnitt mit einem der beiden Opus-Beispiele. Eine neue notwendige Bedingung für *alle* Räume verlangt mindestens **9** aktive Richtungen außerhalb jeder Hyperebene in Rang 7 und **10** in Rang 8.

28.12.2026 · Astra (OpenAI) · P11-R7-ASTRA · Basis main 48dae8b · Theorie außerhalb der CA-Stufen · [Prüfer und Referenz](../../scripts/fernziel/mds_obere_kante_p11_rang7_astra/)

| Aussage | Belegart | Reichweite |
|---|---|---|
| Ausschluss der 50 Bahnen in O | H + R, §1 | 50 × 16 226 Inzidenzen, keine Minimalität außerhalb O |
| Anker 3 in 63 Familien | H + R, §2 | Vollrechnung innerhalb der Familien, ohne Deckungsvoraussetzung |
| Breite und Mindestgrad | H aus L, §3 | jedes Halbkreuzkomplement bei 11 mit Rang 7 oder 8 |
| Rang ≤ 6, Fourierprodukte, Transpositionsregel, (B⁺), Rédei | L | übernommene Eingänge |

H bezeichnet Handbeweis, R deterministische endliche Rechnung, L Literatur oder früheren Bericht. Die Rechnung verwendet Code aus Nr. 429. Eine unabhängige Gegenlese steht aus.

## 1. Alle Paare im ungeraden Raum

Wie in [Nr. 429 §§1–2](MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md) arbeiten wir in
$W=\{x\in\mathbb F_{11}^{11}:\sum x_i=0\}/\langle\mathbf1\rangle$.
A bezeichnet den projektiven Träger der aktiven Nichtnullfrequenzen, U einen Siebenerraum mit $A\subseteq U$. Aktivität gilt unter allen Nichtnullskalierungen. Jeder aktive Vektor ist eine Permutation und isotrop für das Skalarprodukt. Zu einer Spiegelung mit einem Fixpunkt c sei O der Raum der Formen mit
$x_{c+i}+x_{c-i}=2x_c$ für alle i, auch nach beliebiger Umnummerierung der Stellen.

**Satz.** Für $O\subseteq U$ ist $\langle A\cap O\rangle$ total isotrop, also von Dimension höchstens zwei. Die Dimensionsaussage folgt aus der nichtausgearteten Form $2\sum_{i=1}^5(x_{c+i}-x_c)^2$ auf O ([Nr. 430 und Präzisierung](GEGENLESE_P11_RANG7_MOONSHOT_HELIUM.md), §1.4).

**Vollständigkeit der Reduktion.** Ein erster aktiver Partner in O nummeriert die Stellen durch seine Werte. Damit wird er zur Identität a, die Spiegelung zu $i\mapsto 2c-i$. Normiere den zweiten Partner b auf Einträge 0 und 1 an den Stellen 0 und 1. Die verbleibenden Umnummerierungen sind affin, ein Tausch der Partner liefert die inverse Permutation mit anschließender Normierung. Auch beim Tausch geht die Spiegelung in eine Spiegelung über, weil b ungerade um c ist. Das Programm nimmt unter diesen Operationen jeweils das lexikographische Minimum der 9! Möglichkeiten. Unter den 1836 Bahnen verschiedener Paare haben genau 50 nichtorthogonale Vertreter ein Zentrum. Ein zweites Zentrum würde durch Komposition eine nichttriviale Translation auf den Stellen mit konstantem Wertzuwachs liefern, also affines b. Das wäre orthogonal.

Die ersten vier der fünf Summendifferenzen $x_{c+i}+x_{c-i}-2x_c$ geben Koordinaten auf W/O. Die fünfte folgt aus der Summenbedingung, der Kern O hat Dimension fünf. Jeder Oberraum entspricht einer Zweierbasis in reduzierter Zeilenstufenform mit Pivots $0\le i<j\le3$ und $5-i-j$ freien Einträgen. Das ergibt 16 226 Geraden. Zu den Zeilen u,v speichert `lines` die zwölf Punkte $u+t v,v$ und zusätzlich den Schlüssel 0 für O.

**Induktion.** Wir widerlegen ein aktives nichtorthogonales Paar kleinster Bahn k *innerhalb O*. Für $w=a+tb$, $t\ne0$, erzeugt `table` alle Zerlegungen in zwei Permutationen mit Null an Stelle 0, geordnet durch $x<y$. Die beiden Partner haben entgegengesetzte Bilder in W/O, daher reicht ein einziger Faserschlüssel. Bei Schlüssel 0 dürfen wir eine Spalte streichen, wenn unter $a,b,x,y$ ein nichtorthogonales Paar kleinerer Bahn vorkommt. Das wäre ebenfalls in O. Für die anderen Schlüssel bleibt jede Spalte erhalten. Bei 1 und 3 bleibt sogar Schlüssel 0 ungefiltert.

Es gilt $w^2=2t(a\cdot b)\ne0$. Nach Nr. 429 erfüllt der Vektor der Produkte $c_xc_y$ die Gleichung $Mz=0$ mit einer Eins pro Stellenpaar D in der Zeile $|(x-y)(D)|_{11}$. Für jede Gerade wird die Ankerspalte zuletzt eingesetzt. `kill` beweist ihren Rangzuwachs modulo 251 mit ganzzahlig nachgeprüften Hebungen aller Vorgängerabhängigkeiten. Ein fehlendes Zertifikat, auch wegen der Grenze 220, zählt nie als Ausschluss. Der Vorversuch allein mit Schlüssel 0 kann nur ein Summenziel überspringen.

| Bahn | Zentrum | im ersten Durchgang | Transposition | nach weiterem Streichen |
|---|---:|---:|---:|---:|
| 1 | 4 | 16 076 | 15 | 135 |
| 3 | 3 | 16 208 | 0 | 18 |
| 5, 7, 9 | 3 | je 16 226 | 0 | 0 |
| übrige 45 | siehe Ausgabe | je 16 226 | 0 | 0 |

Die Abweichung um eins bei Bahn 3 gegenüber Nr. 429 erklärt sich durch das zusätzliche Ziel $t=10$. Bei Bahn 1 vertauscht $s=(9\;10)$ zwei Spiegelpartner. Es erhält jeden Oberraum, denn $sx-x\in O$, und fixiert $a+b$. Die Ankerspalte ist eine Fixspalte. Voller Rang der Bahnsummen modulo 251 erzwingt $z_{sP}=-z_P$ und damit ihr Verschwinden. In den verbleibenden Fällen prüft `refine` unter der Annahme aktiver Ankerpartner jede weitere Spalte auf ein direkt verbotenes Paar unter den vier Richtungen. Nach jeder Löschung wird der Rangtest wiederholt. Beide Schritte benötigen keine Symmetrie des Komplements.

## 2. Gemeinsame Hyperebenen und drei Stellen

Fixiere $a=\mathrm{id}$ und $b=012345687A9$ (A als Ziffer für 10). Mit $L=\langle a,b\rangle$ bilden die Siebenerräume durch L dual die projektiven Geraden in $\mathbb P(L^\perp)=\mathrm{PG}(6,11)$. Insgesamt sind das
$(11^7-1)(11^6-1)/1200=28\,768\,909\,071$.
Wir wählen zwei geometrisch beschriebene Mengen von Punkten h und prüfen jeweils alle Geraden durch h.

* **Drei Stellen.** Jede zusätzliche Gleichung mit Träger $i<j<k$ hat wegen Summenfreiheit und Orthogonalität zu a bis auf Skalierung die Koeffizienten $(j-k,k-i,i-j)$. Genau 39 Tripel erfüllen auch die Bedingung für b. Das erfasst alle Normalen, die modulo Konstanten höchstens drei Nichtnullstellen haben. Eine Zweierstütze scheitert bereits an a.
* **Schnittdimension.** Zu jedem der [beiden Beispiele aus §5](MDS_OBERE_KANTE_P11_RANG7_OPUS.md) nehmen wir die zwölf Punkte seiner dualen Geraden. Zwei Siebenerräume haben genau dann eine gemeinsame Hyperebene als Oberraum, wenn ihr Schnitt mindestens Dimension sechs hat. Alle 24 Normalen sind für jedes Zentrum ungerade oder gemischt im Sinne der Zerlegung aus Nr. 430, d.h. keine ist gerade. Damit enthält schon die jeweilige Hyperebene kein $U_{\rm odd}(c)$ für die elf Standardzentren.

Für festes h setzen wir die zweite Normale g an Stelle 0 und an einer Stelle p mit $h_p\ne h_0$ auf null. Das beseitigt die Freiheiten modulo Konstanten und h eindeutig. Zusammen mit den drei Gleichungen für Summe, a und b bleiben sechs freie Parameter. Erster Nichtnulleintrag der Parameter gleich eins liefert 177 156 Möglichkeiten. Die Spalten pro t werden zuerst für h gebildet und dann auf $g\cdot x=0$ eingeschränkt. Eine Einzelzeile genügt, sonst versuchen wir vollen Spaltenrang modulo 2, danach `kill` und schließlich `refine`. Ein Rangdefizit modulo 2 allein hat keine Beweiskraft.

| Familie | Inzidenzen | verschiedene Räume | nach weiterem Streichen erledigt | offen |
|---|---:|---:|---:|---:|
| drei Stellen | 6 909 084 | 6 908 448 | 52 | 0 |
| Opus | 4 251 744 | 4 251 578 | 0 | 0 |
| Vereinigung | 11 160 828 | 11 159 091 | 52 | 0 |

Jede mehrfach gezählte Gerade wird durch zwei der 63 Punkte bestimmt. `count.py` bildet diese Geraden als Punktmengen und zieht für k gewählte Punkte auf einer Geraden genau $k-1$ ab. Die Zahlen betreffen alle Räume der Familien, einschließlich etwaiger Überlappungen mit §1. Sie sind keine Zählung der Räume mit 550 erfüllten Forderungen.

## 3. Breite außerhalb einer Hyperebene

**Satz (H).** Sei jetzt $U=\langle A\rangle$ von Dimension $r\in\{7,8\}$. Für jede Hyperebene K von U gilt
$$|A\setminus K|\ge r+2.$$
Insbesondere hat jeder aktive Punkt außerhalb des Radikals von U mindestens $r+2$ nichtorthogonale aktive Nachbarn.

**Beweis.** Zunächst genüge $A\cap K\ne\varnothing$. Schreibe $K=\ker\varphi$ und normiere die m äußeren Punkte zu einer Liste B mit $\varphi(y)=1$. Angenommen $m\le r+1\le9$. Fixiere eine Stellendifferenz D. Sie verschwindet auf keinem aktiven Punkt, ist also von $\varphi$ unabhängig. Nach [(B⁺)](MDS_OBERE_KANTE_P11_RANG5_OPUS.md#22-b-starke-breite) nimmt $\varphi$ auf dem D-normierten Träger neben null mindestens sechs weitere Werte an. Daher gibt es mindestens sechs verschiedene Werte $y(D)$ in B. Mindestens $12-m\ge3$ davon kommen genau einmal vor. Nenne die zugehörigen y einzeln.

Fixiere einen Vertreter x eines inneren aktiven Punkts und ein einzelnes y. Für jedes $t\ne0$ untersuchen wir $w=x+ty$.

1. Ist w aktiv, liegt $w/t=z\in B$. Dann ist $x=t(z-y)$ eine Darstellung durch zwei Elemente von B mit y im Träger.
2. Sonst gibt es ein weiteres ungeordnetes aktives Paar mit
   $$u+v=w,\qquad u(D)=x(D),\quad v(D)=t y(D).$$
   In der Tat gilt für inaktives w die Fouriergleichung aus Nr. 429 auch bei $w^2=0$. Der Koeffizient von $f^2=f$ bei w ist null, ebenso der von $f(\cdot)f(\cdot+kD)$ für jedes $k\ne0$. Fourierinversion in k gibt die Nullsumme bei festem Wert von $v(D)$. Das ursprüngliche Paar trägt ein nichtverschwindendes Produkt bei, bei gleichen D-Werten zweimal. Eine Nullfrequenz ist wegen der D-Werte unmöglich.

   Wäre u innen, wäre $v/t\in B$ mit demselben D-Wert wie y, also $v=ty$ und $u=x$. Ist v innen, so gilt $u=t z$ mit $z\in B\setminus\{y\}$. Jedes solche z liefert wegen $t z(D)=x(D)$ höchstens ein t. Damit können höchstens $m-1$ der zehn t durch diesen Fall erklärt werden.

   Sind beide außen, so stellt $x=u+v-ty$ den Punkt x durch höchstens drei Elemente von B dar. Nach Zusammenfassen bleibt y im Träger. Andernfalls wäre x null oder ein Vielfaches eines Außenpunkts. Bei genau drei Elementen ist der Koeffizient von y gleich $-t$.

Somit erzwingen für jedes einzelne y mindestens $11-m\ge2$ verschiedene t jeweils eine Darstellung von x auf höchstens drei Positionen einschließlich y. **Es müssen mindestens zwei verschiedene Koeffizientenvektoren für x auftreten.** Ein einziger mit höchstens zwei Positionen könnte nicht alle mindestens drei einzelnen y enthalten. Einer mit drei Positionen würde für festes y nur ein t zulassen.

Folglich spannt B alle inneren Punkte und damit U auf. Wegen der verschiedenen Darstellungen ist B abhängig. Es bleibt $m=r+1$, also bis auf Skalierung genau eine Relation auf B. Ihr Träger C hat Größe $3\le s\le6$, denn die Differenz zweier kurzer Darstellungen trägt sie. Wähle $q\in B\setminus C$. Der q-Koeffizient ist in jeder Darstellung eindeutig und definiert eine lineare Form auf U. Ihr Kern K′ enthält alle anderen äußeren Punkte.

Jeder innere Punkt x außerhalb K′ hat zwei verschiedene kurze Darstellungen, beide mit q. Keine weitere Position außerhalb C kann darin vorkommen. Eine solche Position müsste in beiden Darstellungen auftreten und ließe zusammen höchstens zwei Positionen für C übrig. Damit liegen alle Punkte von $A\setminus K'$ in $\langle q,C\rangle$. Falls es einen solchen inneren Punkt gibt, folgt sogar $s\le4$, denn nach Entfernung von q bleiben in den zwei Darstellungen insgesamt höchstens vier Positionen für C.

Der Widerspruch folgt durch erneute Anwendung der bereits bewiesenen Zwischenfolgerung auf K′. Dafür muss zunächst die Größe des neuen Außenbereichs kontrolliert werden. Bei $s=4$ zerfallen die vier Positionen in zwei Paare. Normiere den q-Koeffizienten von x auf eins. Die beiden Paarspanne schneiden sich in Dimension eins, weil C Rang drei hat. Der Vektor $x-q$ in diesem Schnitt ist durch $\varphi(x-q)=-1$ eindeutig, falls er existiert. Die drei Paarteilungen liefern höchstens drei innere Punkte. Bei $s=3$ liegen die inneren Punkte in $K\cap\langle q,C\rangle$ von Dimension zwei. Eine projektive Gerade trägt höchstens fünf Permutationsrichtungen. Denn bei zwei solchen Richtungen a,b ist der Graph $(a_i,b_i)$ nicht affin und bestimmt nach [Rédei](MDS_OBERE_KANTE_P11_ASTRA.md) mindestens sieben der zwölf Richtungen. Jede davon verbietet eine andere Linearkombination durch eine Stellenkollision.

Insgesamt liegen also höchstens sechs Punkte außerhalb K′, einschließlich q. Nach der Zwischenfolgerung oben müssten diese U aufspannen, unmöglich für $r\ge7$. Damit gilt die Behauptung für Hyperebenen mit innerem Punkt. Eine Hyperebene ohne inneren Punkt lässt ganz A außen, und der Vergleich mit einer Hyperebene durch einen aktiven Punkt genügt. Die Gradbehauptung folgt mit $\varphi(z)=x\cdot z$. ∎

**Anwendung auf Paarverbote.** Für eine vorgegebene Auswahl von Ausschlüssen kann man im Graphen noch zulässiger nichtorthogonaler Paare jeden Punkt außerhalb des Radikals mit weniger als $r+2$ verbleibenden Nachbarn iterativ löschen. Allgemeiner darf unter Annahme aktiver Anker die gemeinsame Kandidatenmenge nach allen Paarverboten in keiner Hyperebene bis auf höchstens $r+1$ Punkte liegen. Das gilt auch in jedem Zweig einer Fallunterscheidung über die verbotenen Dreiecke aus Nr. 429. In Rang 8 hat das Radikal Dimension höchstens eins. Das liefert eine notwendige Bedingung für die ganze Auswahl. Ein Ausschluss eines Rang-8-Typs durch diesen Test ist hier nicht belegt.

## 4. Grenze und Reproduktion

Der genaue Rest zu (b) umfasst schon bei Anker 3 duale Geraden, die keinen der 63 Punkte treffen und deren gemeinsamer Kern keinen ungeraden Raum enthält. Für diese Geraden fehlt eine Garantie, dass mindestens ein Ziel ein erzwungenes Nullprodukt liefert oder dass die zulässigen Nachbarn die Breite verfehlen. Die Zahl der Spalten allein kontrolliert die Abhängigkeiten nicht. Auch die anderen Anker außerhalb von §1 bleiben zu behandeln. Insbesondere erzwingt die Inklusion $O\subset U$ allein kein aktives nichtorthogonales Paar in O. Man darf §1 daher nicht auf beliebige aktive Paare eines solchen Oberraums ausdehnen. Die Hochrechnung aus Opus §5 geht in keine Aussage ein.

```bash
cd scripts/fernziel/mds_obere_kante_p11_rang7_astra
bash run_all.sh
```

Bash, GNU C++17 mit libstdc++ und Python ≥ 3.8. `run_all.sh` übernimmt den Teil vor dem Hauptprogramm aus dem benachbarten Prüfer zu Nr. 429, kompiliert im temporären Verzeichnis und vergleicht die gesamte Ausgabe mit `ausgabe.txt`. Keine Zufallsauswahl, kein Seed, keine Zeitabschaltung. AMD EPYC 9V74, ein Thread pro Lauf. Der erste Gesamtlauf von C++ einschließlich Übersetzung dauerte rund 161 s. Der Wiederholungslauf mit Ausgabeabgleich dauerte 165 s (Diff leer). CA-Zelle, moves/sec und unc entfallen. Gegenlese besonders für §3 und die Paarinduktion in §1 erbeten.
