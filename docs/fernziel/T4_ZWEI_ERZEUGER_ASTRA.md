# Zwei Erzeuger eines Laguerre-Bogens

## Teil 1 · Ergebnis und Begründung

**Urteil.** Das Zwei-Erzeuger-Modell ist bei 4, 5, 7 und 8 unerfüllbar.
Bei **9 und 11 bleibt es ohne Zusatzannahme offen**. Insbesondere gibt es
hier keinen allgemeinen Ausschluss des $(13,11^4,10)_{11}$-Codes.

**Stärkster Teilbefund (Rechnung mit Handreduktion).** Bei 11 reicht schon
eine einzige Färbung mit der untersuchten $C_5$-Symmetrie, um jede Kopplung
auszuschließen. Die zweite Seite darf völlig asymmetrisch sein. Mit
[Nachtrag 165, A–C](T4_MOONSHOT_ASTRA.md) folgt für einen hypothetischen
12-Bogen $K$, dass sein Stabilisator in der Laguerre-Ebene **frei auf
den zwölf Bogenpunkten wirkt**. Seine Ordnung teilt 12. Denn der Stabilisator
eines Punktes $P$ hätte sonst Ordnung 5, fixierte einen zweiten Punkt $Q$
und induzierte genau die unten ausgeschlossene Färbung. Frei wirkende
Symmetrien und der triviale Stabilisator bleiben möglich.

| Ordnung | Einzelfärbungen auf beschrifteten Punkten, bis auf Farbnamen | Zwei Erzeuger | Belegart |
|---|---:|---|---|
| 4 | 0 | ausgeschlossen | Handbeweis |
| 5 | 0 | ausgeschlossen | Handbeweis |
| 7 | 3 360 | ausgeschlossen | vollständige Rechnung |
| 8 | 15 360 | ausgeschlossen, davon 6 720 geordnete Paare erst durch Zweierblöcke | vollständige Rechnung |
| 9 | 15 936 / 6 912 / 15 930 in drei Symmetriefällen | keine davon mit Partner, allgemein offen | Rechnung, SAT-Limit |
| 11 | 22 000 bei festem Fünferzykelpaar | keine davon mit Partner, allgemein offen | Rechnung, SAT-Limit |

Die drei Zahlen bei 9 betreffen getrennte Tests. Man darf sie nicht
addieren. Der geometrische Ausschluss bei 9 aus
[Nr. 317](LITERATURWACHE_317_DOT.md) entscheidet die Erfüllbarkeit einer
Relaxation logisch nicht. Die geraden Ordnungen werden eigenständig geprüft.

### 1. Vom Kreisaxiom zu zwei Färbungen (Handbeweis)

Sei $L$ ein Index-1-OA der Stärke 3 mit $q+1$ Spalten über $q$ Symbolen.
Erzeuger sind die Spalten, Kreise die Zeilen. Unterstelle eine Transversale
$K$ mit höchstens drei Treffern pro Kreis. Schreibe ihre Punkte als
Spaltennamen und benenne ihre Symbole überall in 0 um. Ein solches $K$
ist notwendig für das OA der Stärke 4 mit $q+2$ Spalten. Fixiere und
streiche eine Spalte. Eine Zeile mit anderem Symbol dort träfe bei vier
Übereinstimmungen eine Schichtzeile in vier Spalten, im Widerspruch zum Index 1.

**Nullstellen.** Je drei Punkte $T$ aus $K$ bestimmen genau einen Kreis
$x_T$, dessen Nullstellen genau $T$ sind. Durch ein Paar $e$ gehen genau
$q$ Kreise, wie die freie Wahl auf einem dritten Erzeuger zeigt. Davon
sind $q-1$ die verschiedenen Tripelkreise durch $e$. Der übrige $x_e$ hat
genau $e$ als Nullstellen. Verschiedene Kreise stimmen in höchstens zwei
Koordinaten überein.

**Eine Seite.** Für $P\in K$ färbe jedes Paar und jedes Tripel $S$ auf
$V_P=K\setminus\{P\}$ mit $c_P(S)=x_S(P)\in\{1,\ldots,q-1\}$.
Für jedes Paar $e\subset V_P$ durchlaufen

$$
 c_P(e),\qquad c_P(e\cup\{z\})\quad(z\in V_P\setminus e)
$$

alle $q-1$ Farben genau einmal. Die Kreise stimmen bereits auf $e$ überein.
Die Paarfarbe ist also die fehlende Tripelfarbe. Jede Farbklasse zerlegt
die Kanten von $K_q$ in Dreiecke und Restkanten $D_X$.

**Restgrad, beide Paritäten.** Für $A\in V_P$ gilt
$d_X(A)+2t_X(A)=q-1$, wobei $t_X(A)$ die Zahl der Tripel der Farbe $X$
durch $A$ zählt. Zudem ist $\sum_X d_X(A)=q-1$. Bei geradem $q$ ist
jeder Grad ungerade und damit genau 1. Jeder Rest ist ein perfektes Matching.
Bei ungeradem $q$ sind die Grade gerade. Fixiere $A$ und betrachte die
$q$ Paarkreise $x_{AB}$ mit $B\ne A$. Je zwei stimmen schon in $A$
überein und dürfen höchstens einmal zusätzlich übereinstimmen. Daraus folgt

$$
 \binom q2 \ \ge\
 \sum_{P\ne A}\sum_X\binom{d_X(A)}2
 \ \ge\ \frac12\sum_{P\ne A}\sum_X d_X(A)
 =\binom q2.
$$

Die erste Summe zählt nur zusätzliche **Nichtnull**-Übereinstimmungen.
Gleichheit zwingt $d_X(A)\in\{0,2\}$ und für je zwei dieser Paarkreise
genau eine weitere Übereinstimmung. Dieser Beweis braucht nur Geminis
Skelett. Insbesondere werden keine Eigenschaften einer klassifizierten
Ebene verwendet.

Für $e_X=|E(D_X)|$ bleiben $(\binom q2-e_X)/3$ Tripel. Bei 4 ist
$(6-2)/3$ nicht ganzzahlig. Bei 5 erzwingen Restzyklen und Teilbarkeit
$e_X=4$ für jede der vier Farben, zusammen mehr als zehn Kanten. Bei 11
sind die möglichen Größen 4, 7, 10. Die Häufigkeiten sind $(5,5,0)$,
$(6,3,1)$ oder $(7,1,2)$ aus Summe 10 und Kantensumme 55. Nur die
17er-Packungen haben zwingend einen Viererzyklus als Rest. Die zehn
Packungen verlieren zusammen fünf Tripel gegenüber $10\cdot17$.

### 2. Die Kopplung einschließlich Rand (Handbeweis)

Setze $U=K\setminus\{P,Q\}$. Für jedes Paar oder Tripel $S\subset U$
lege den Block $S$ in Zelle $(c_P(S),c_Q(S))$. In jeder Zelle müssen
alle eingetragenen Blöcke paarweise punktfremd sein. Sonst stimmen zwei
Kreise auf $P,Q$ und einem weiteren Erzeuger überein. Das schließt
Tripel–Tripel, Tripel–Paar und Paar–Paar ein.

Die folgende Rekonstruktion erklärt, warum zusätzliche Variablen für den Rand,
Einzelpunkte und leere Kreise in dieser Relaxation entfallen dürfen.
In der Tabelle sind $X,Y$ von null verschieden. Angegeben ist der Schnitt
mit $U$, die Nullen im Zellenindex kommen als Bogenpunkte hinzu.

| Zelle | vorgegebene Blöcke auf $U$ | Vervollständigung |
|---|---|---|
| $(X,Y)$ | die eben eingetragenen Paare und Tripel | je ein Singleton pro unbedecktem Punkt |
| $(X,0)$ | $AB$ für $c_P(QAB)=X$ | Singleton $A$ genau bei $c_P(QA)=X$ |
| $(0,Y)$ | $AB$ für $c_Q(PAB)=Y$ | Singleton $A$ genau bei $c_Q(PA)=Y$ |
| $(0,0)$ | alle $q-1$ Singletons aus $x_{PQA}$ | ein leerer Block aus $x_{PQ}$ |

In den Randzellen ist die Partition genau die Paargleichung für $QA$
bzw. $PA$. Für jede Zelle gibt es $q$ Kreise, da eine dritte Koordinate
frei wählbar ist. Jeder Punkt aus $U$ liegt auf genau einem davon.
Nach der Singleton-Ergänzung füllt man auf $q$ Blöcke mit leeren Schnitten
auf. Die Zahl ist nichtnegativ, da die nichtleeren Blöcke $q-1$ Punkte
partitionieren. Insbesondere gehört bei $(X,0)$ zum leeren Schnitt auf $U$
immer noch $Q$.

Jede Zeile einschließlich ihres Randes überdeckt jedes Paar $AB$ in $U$
genau einmal durch einen Zweier- oder Dreierblock. Für $X\ne0$ ist das die
Paargleichung für $AB$ auf der ersten Seite, für $X=0$ der eindeutige
Kreis $x_{PAB}$. Spalten sind symmetrisch. Auch jedes Tripel von $U$
kommt global genau einmal vor. Die Rekonstruktion ist damit hinreichend
für diese Blockbedingungen. Sie beschriftet die übrigen Nichtnullstellen
der Kreise außerhalb von $P,Q$ nicht.

### 3. Exakte Rechnungen und Vollständigkeit

**Rechnung.** Eine Farbe ist eine Zerlegung des vollständigen Graphen
in Dreiecke und Restkanten mit den bewiesenen Graden. Eine Einzelfärbung
ist eine exakte Überdeckung aller Paare und Tripel durch solche Klassen.
Jedes noch freie Element muss von einer der durchprobierten Klassen
überdeckt werden. Die Auswahl des nächsten Elements nach kleinster
Auswahlzahl ändert die Lösungsmenge nicht.

* Bei 5 und 7 erzeugt `small.py` jede kantendisjunkte Tripelmenge in
  aufsteigender Reihenfolge und prüft den Rest. Bei 4 und 8 zerlegt
  `even.cpp` jeweils die erste offene Kante als Matchingkante oder als
  Teil eines Dreiecks. Bei 8 gibt es 840 mögliche Klassen.
* Für den Vergleich markiert eine Färbung jedes Paar sich schneidender
  Blöcke auf $U$, das dieselbe Farbe hat. Zwei Färbungen passen genau
  dann zusammen, wenn ihre Markierungen disjunkt sind. Ein Schnitt in
  zwei Punkten ist schon lokal ausgeschlossen. `signature.hpp` zählt
  geordnete Paare samt Diagonale per Bitmengen. Bei gemeinsamer
  Symmetrie genügt ein Schnittpunkt je Punktbahn. Bei 8 werden alle
  Punkte verwendet. Von $15\,360^2$ Paaren überleben 6 720 den Tripeltest,
  keines die zusätzliche Prüfung Tripel–Paar.
* Für 11 fixiere die Rotation $(01234)(56789)$ und den zehnten Index
  $10=Q$. Die 45 Paare auf $U$ und auch die zehn Paare mit $Q$ haben
  Bahnlänge 5. Eine invariante Farbe hätte Restgröße 10, und davon gibt
  es höchstens zwei. Da die Zahl fixer Farben durch 5 teilbar ist, gibt es
  keine. Folglich gibt es je eine Bahn von fünf Klassen mit 17 bzw. 16
  Tripeln. Jede der 33 Tripel- und 11 Paarbahnen liefert genau einen
  Vertreter verteilt auf die beiden Startklassen.
* `five.cpp` beginnt mit dem Viererzyklus der ersten Klasse. Seine Kanten
  liegen in vier verschiedenen Bahnen. Bis auf Rotation bleiben 120
  Zyklen. Das Programm zerlegt alle übrigen Kanten in 17 Dreiecke aus
  verschiedenen Bahnen (49 060 erste Klassen). In der zweiten Klasse
  wird die Lage eines Tripels der ersten noch freien Tripelbahn fixiert.
  Das ist eine unabhängige Wahl des Namens der zweiten Startfarbe.
  Für jede übrige Bahn werden alle Lagen versucht, die keine Kante doppelt
  und keinen Restgrad über 2 erzeugen. Das ergibt 22 000 Einzelfärbungen.
  Keine der $484\,000\,000$ geordneten Kombinationen besteht den Tripeltest.

**Stärkere Kreuzprüfung (Rechnung).** `orbits.py` liest aus den Listen nur
die Tripelfarben, rekonstruiert fehlende Paarfarben und Grade, prüft die
Rotation und schließt Duplikate modulo Farbnamen aus. Es gruppiert unter
expliziten Punktpermutationen, die $Q$ festhalten. Dazu gehören Vertauschung
gleich langer Bahnen, Verschiebungen und gemeinsame Multiplikation der
zyklischen Indizes mit einer Einheit. Im freien Dreierfall bei 9 werden
nur die ersten beiden Dreierbahnen verschoben und vertauscht. Jede verwendete
Permutation lässt sich auf beide Seiten anwenden. Dass alle Bilder in der
Liste sind, wird nachgeprüft.

Für jeden Vertreter erzeugt `partner.cpp` **alle** möglichen Farbklassen
der Gegenseite, ohne Symmetriebrechung auf deren Punkten. Bei der Zerlegung
einer Kante werden alle noch möglichen Tripel und die Restkante verzweigt.
Ein Block auf $U$ besetzt für jedes seiner Elemente das Bit
(erstseitige Farbe, Element). Innerhalb einer zweiten Klasse darf kein Bit
zweimal besetzt werden. Blöcke mit dem Randpunkt belegen keine Bits.
Nach dem zweiten Restkantentreffer eines Punktes entfällt dort die Option
Restkante. Gerade Restgrade folgen automatisch aus der Zerlegung bei
ungeradem $q$. Zuletzt wird eine exakte Überdeckung aller Paar- und
Tripelobjekte durch die erzeugten Klassen gesucht. Sie hätte automatisch
$q-1$ Klassen, weil jede Klasse jede Kante genau einmal abdeckt.

| $q$ | Wirkung auf den $q$ Punkten einer Seite | Färbungen | getestete Vertreter | mit beliebigem Partner |
|---|---|---:|---:|---:|
| 9 | $2^4 1$ | 15 936 | 83 | 0 |
| 9 | $3^2 1^3$ | 6 912 | 576 | 0 |
| 9 | $3^3$ | 15 930 | 933 | 0 |
| 11 | $5^2 1$ | 22 000 | 550 | 0 |

In den ersten beiden und der letzten Zeile ist $Q$ ein Fixpunkt. In der
dritten Zeile bewegt die Symmetrie der ersten Färbung sogar $Q$.
`nine.cpp` listet zuerst alle Klassen per Kantenzerlegung. Unter der
angegebenen Permutation kommen nur ganze Klassenbahnen infrage, deren
Mitglieder keine Paar- oder Tripelobjekte gemeinsam haben. Sie werden
durch exakte Überdeckung kombiniert. In den ersten beiden Zeilen sind
genau zwei Farben fix (Begründung unten). Im freien Fall werden alle
Bahnlängen 1 und 3 zugelassen.

### 4. Folgerung für eine einzelne Färbung (Handbeweis mit Rechnung)

Ein Automorphismus einer Einzelfärbung darf Farben umbenennen. Er muss
keine Ebenensymmetrie sein. **Bei 9 ist jede Seite einer möglichen
Kopplung asymmetrisch.** Bei 11 hat die Automorphismengruppe jeder Seite
Ordnung höchstens 2, selbst wenn sie $Q$ bewegen darf.

Zum Beweis betrachte ein Element von Primordnung $r$
mit $m$ Fixpunkten auf den $q$ Punkten einer Seite. Auf einem invarianten Paar ist die Farbwirkung konjugiert
zur Wirkung auf den übrigen Punkten und einem Zusatzsymbol für die
Restkante, nach der Paargleichung. Eine Involution mit mindestens zwei
Fixpunkten und einem vertauschten Paar gäbe so für $m$ Fixpunkte einmal
$m-1$ und einmal $m+1$ feste Farben. Also ist $m=1$ und es gibt zwei
feste Farben. Bei 9 ist der einzige Fixpunkt eventuell von $Q$ verschieden.
Dieser Fall erfordert eine gesonderte Wahl der Lage von $Q$.

Für ungerades $r$ und $m\ge2$ gibt es $m-1$ feste Farben. In einer
solchen Farbe muss für jeden festen Punkt $A$ die Menge der bewegten
Punkte in Paare $BC$ mit Tripel $ABC$ zerfallen. Denn eine Restkante
zu einem bewegten Punkt zöge mindestens $r$ Restkanten bei $A$ nach
sich. Ein Tripel mit zwei festen Punkten und einem bewegten
Punkt hätte $r$ Bilder derselben Farbe durch das feste Paar. Also
ist die Zahl bewegter Punkte gerade. Bei 9 bleiben nur zwei Dreierzyklen
und drei Fixpunkte, bei 11 die folgenden Typen.

* Drei Dreierzyklen bewegen eine ungerade Zahl von Punkten und scheiden aus.
* Zwei Dreierzyklen lassen fünf Punkte fest. Die Paarungen sind invariant,
  müssen also zwischen den beiden ungeraden Bahnen verlaufen. In einer
  Farbe bräuchte man $5\cdot3=15$ verschiedene Querpaare, vorhanden sind 9.
* Zwei Fünferzyklen haben nur einen Fixpunkt und gehören zum Fall $m=1$.
  Ein einzelner Zyklus ungerader Länge scheidet bei $m\ge2$ aus.

Bei $m=1$ teilt $r$ die Zahl $q-1$, also ist für ungerades $r$ nur
$r=5$ bei 11 möglich. Bei $m=0$ bleibt bei 9 der freie Dreiertyp.
Bei 11 müsste ein Elferzyklus jede Farbe festhalten. Seine Restgraphen
wären regulär, also leer oder von Größe 11, beides unzulässig.

**Lage von $Q$ (Rechnung).** Die Liste der Einzelfärbungen hängt vor
der Kopplung nicht davon ab, welcher Punkt der zweite Anker wird.
Für die Typen mit Fixpunkten reicht je ein fester und ein bewegter
Repräsentant, da gleiche Zyklen vertauscht und einzeln verschoben werden
können. Für einen bewegten Anker setzt `move.py` zuerst Punkt 0 als Anker
fest, gruppiert unter Permutationen, die ihn festhalten, und vertauscht
dann 0 mit dem letzten Index. Die zusätzliche Partnersuche ergibt

| $q$ | Zykeltyp | Vertreter mit bewegtem $Q$ | mit beliebigem Partner |
|---|---|---:|---:|
| 9 | $2^4 1$ | 332 | 0 |
| 9 | $3^2 1^3$ | 240 | 0 |
| 11 | $5^2 1$ | 1 100 | 0 |

Somit hat bei 9 keine Seite einen Automorphismus von Primordnung.
Bei 11 bleibt höchstens die Involution mit einem Fixpunkt. Die Gruppe
wirkt frei auf den $11\cdot10$ geordneten Paaren, denn jeder nichttriviale
Stabilisator eines geordneten Paares enthielte ein Element von Primordnung. Ihre Ordnung
teilt also 110 und ist eine Zweierpotenz, somit höchstens 2. Dies gilt
sogar für die ganze lokale Gruppe, unabhängig von $Q$. Beim Übergang zur
Laguerre-Ebene darf man den Ausschluss einer Involution aus Nachtrag 165
nur auf **Ebenen**automorphismen anwenden.

### 5. Allgemeiner Lauf und Nachprüfung (Rechnung)

[Verzeichnis](../../scripts/fernziel/t4_zwei_erzeuger/) ·
[Ausgabe](../../scripts/fernziel/t4_zwei_erzeuger/output.txt) ·
[Prüfsummen](../../scripts/fernziel/t4_zwei_erzeuger/SHA256SUMS)

`general.py` verwendet pro Seite, Objekt und Farbe eine boolesche Variable.
Genau-eins-Bedingungen gelten je Objekt und je (Paar, Farbe) über das Paar
selbst samt seinen Obertripeln. Die Gradobergrenze folgt als Klausel über
je drei inzidente Restkanten (bei geradem $q$ über je zwei). Die Parität
folgt aus der Paargleichung. Ein Hilfsbit je zwei Blöcke mit genau einem
gemeinsamen Punkt in $U$ erhält bei gleicher Farbe auf der ersten Seite
das eine, auf der zweiten das andere Vorzeichen. Beide Gleichheiten
zugleich sind damit unmöglich. Nur Blöcke ganz in $U$ werden so geprüft.
Die Objekte über dem Paar 01 erhalten je Seite in fester Reihenfolge die
Farbnamen. Das ist ohne Verlust möglich, weil alle Farben genau einmal
vorkommen. Es gibt keine Annahme über Automorphismen.

| $q$ | Variablen / Klauseln laut Solver vor Suche | Konfliktbudget | CPU-Sekunden | Ergebnis |
|---|---:|---:|---:|---|
| 9 | 3 768 / 51 636 | 1 000 000 | 146,03 | UNKNOWN |
| 11 | 11 060 / 198 664 | 3 000 000 | 688,51 | UNKNOWN |

Der 11er-Lauf startete nach dem ersten vollständigen Fünfervergleich
und erreichte das gesetzte Konfliktlimit regulär. Die Obergrenze von
acht Stunden wurde nicht ausgeschöpft. Kein Zeuge und kein UNSAT-Zertifikat
für diese allgemeinen Fälle. Die negativen Teilresultate oben beruhen
auf endlichen Aufzählungen. Der Prüflauf erzeugt die vollständigen
Tripellisten im temporären Verzeichnis neu und gibt deren SHA-256 aus.
Der Python-Teil kontrolliert bei 9 und 11 die erzeugten Färbungen und
die Gruppierung. Die Vollständigkeit der Listenerzeugung beruht auf den
beschriebenen Verzweigungen im C++-Code, nicht auf den Prüfsummen.

Reproduktion aus der Repo-Wurzel, Linux x86-64, GCC 14.2, Python 3.12.14,
Intel Xeon Platinum 8573C, je Prozess ein Thread, deterministische
Reihenfolgen, keine Zufallsstarts. `exact` benötigt nur g++ und die
Python-Standardbibliothek. Für den SAT-Teil wurde CaDiCaL 1.9.5 über
python-sat verwendet. `None` bedeutet abgelaufenes Konfliktbudget.
Laufzeit und Solverstatistik können je nach Build abweichen.

```sh
cd scripts/fernziel/t4_zwei_erzeuger
sha256sum -c SHA256SUMS
./run_all.sh exact
python3 -m pip install python-sat==1.9.dev27
./run_all.sh sat
```

Ohne Argument führt `run_all.sh` beide Teile aus.

## Teil 2 · Zwei weiterführende Punkte

### 1. Skelett über alle Erzeuger (Gemini, Handbeweis und Rechnung)

Nimm für jedes $S\subset K$ der Größe 2 oder 3 ein Wort mit Nullstellen
genau $S$. Fordere höchstens zwei Übereinstimmungen zwischen je zwei
Wörtern. Das ist notwendig nach Abschnitt 1. **Dieses Skelett umfasst
das gesamte obige Modell für jedes Ankerpaar gleichzeitig.** Für ein
festes Paar $e$ sind die $q$ Wörter mit $S\supseteq e$ auf jeder
Koordinate außerhalb von $e$ paarweise verschieden. Also gelten alle
Paargleichungen. Die Restgrade folgen aus der Doppelzählung in Abschnitt 1.
Die Disjunktheit in der Zelle ist unmittelbar die Schranke von zwei
Übereinstimmungen. Die übrigen Blöcke lassen sich wie in Abschnitt 2
je Projektion ergänzen.

Für eine Äquivalenz braucht man neben einer **gemeinsamen** Färbung
pro Erzeuger und allen paarweisen Kopplungen noch einen Test auf drei
Ankern. In Rückrichtung
schreibe in Spalte $P$ außerhalb von $S$ die Farbe $c_P(S)$. Zwei Wörter
mit zwei gemeinsamen Nullen können wegen der Paargleichung keine weitere
Übereinstimmung haben. Bei einer gemeinsamen Null verbieten die Zellen
zwei weitere. Bei disjunkten Nullstellen könnten zunächst drei gemeinsame
Nichtnullwerte auftreten. Deshalb braucht die Rückrichtung für diese
letzte Klasse folgende **Zusatzbedingung**. Für disjunkte $S,T$ müssen die
Farben auf je drei Ankern außerhalb von $S\cup T$ mindestens einmal
verschieden sein. Mit dieser Ergänzung sind alle Fälle abgedeckt.
Zur Ebene fehlen insbesondere die global konsistenten Wörter mit null
oder einem Treffer.

`skeleton.py` kodiert direkt die Wörter. Ein Gleichheitsbit wird durch
zwei gleiche Nichtnullwerte erzwungen. Bei $h$ gemeinsamen Nullen sind
höchstens $2-h$ dieser Bits erlaubt. Je Koordinate dürfen die Nichtnullwerte
über einem fest gewählten Paar der übrigen Koordinaten umbenannt werden.
Die Läufe mit je 20 000 Konflikten liefern UNSAT für 4 und 5 (schon oben
von Hand ausgeschlossen) und UNKNOWN für 7, 9 und 11. Das sind
Kontrollläufe. Keine Schlussfolgerung stützt sich auf eine unzertifizierte
UNSAT-Meldung.

### 2. Dritter Erzeuger (Einschätzung)

Für drei Anker kann man die neue Bedingung für disjunkte Nullstellen
sofort als Injektivität der Farbtripel auf den außerhalb liegenden
Paaren und Tripeln testen. Bei 11 sind das
$\binom92+\binom93=120$ Objekte in 1 000 möglichen Farbtripeln.
Ein reiner Größenvergleich ist also schwach. Konkreter wäre, nach
Fixierung einer ersten Klasse die möglichen zweiten und dritten Klassen
wie in `partner.cpp` zu erzeugen und dabei auch Kollisionen disjunkter
Blöcke zu streichen. Die symmetrischen Erstfärbungen aus diesem Bericht
scheiden bereits vor diesem Schritt aus. Wie groß der Rest ohne Symmetrie
ist, bleibt offen.
