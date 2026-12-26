# Lokaler Test bei p = 11 — Symmetrien einer Zeile und Ausschluss für Gruppen

26.12.2026 · ASTRA-P11 · Ausgangspunkt [Dot, §3](MDS_OBERE_KANTE_PACKUNGEN_DOT.md)
auf main bei `2e1899a8`. [Prüfer und Zertifikate](../../scripts/fernziel/mds_lokaltest_p11/).
Eigene Herleitungen und Rechnungen, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die Gruppe der Punktpermutationen, die eine ungeordnete Zeile erhalten, hat Ordnung **1, 2 oder 5**. Für Ordnung 5 gibt es genau **550** Typen. | Zählbeweis und vollständige Enumeration, §§3–4 | Jede einzelne Zeile oder Spalte des lokalen Modells |
| **Keine Gruppenmatrix mit einer auf den elf Punkten induzierten Symmetrie der Ordnung 5** besteht Dots Test. Damit hat die induzierte Symmetriegruppe einer zulässigen Gruppenmatrix Ordnung höchstens 2. | Herleitung und vollständige Fallprüfung, §§2, 5–6 | Beide Gruppen der Ordnung 10, beliebige Umbenennungen. Die Färbungen selbst dürfen asymmetrisch sein. |
| Eine gemeinsame Matrix mit sechs gefärbten Positionen existiert. Zwei weitere Codebedingungen scheitern an den gewählten Farben. | Positivzertifikat, direkte Prüfung und konkrete Verletzungen, §7 | Teilmodell, keine vollständige Lösung |
| Allgemeines lokales Modell und Nichtexistenz eines \((13,11^9,5)_{11}\)-Codes **offen** | Reichweitengrenze, §8 | Auch Gruppenmatrizen ohne die genannte Symmetrie bleiben offen. |

Eine **Gruppenmatrix** bedeutet hier nach Wahl der beiden Symbolbeschriftungen
\(t=s\cdot g(T)\) in einer Gruppe der Ordnung zehn. Eine induzierte Symmetrie
ist eine Permutation der elf Punkte, die durch je eine feste Umbenennung
der Zeilen und Spalten die Matrix erhält. Wir lassen auch Transposition zu.
In einer Gruppenmatrix haben alle Zeilen und Spalten dieselbe ungeordnete
Partition in die Fasern von g. Eine Symmetrie der Partition allein muss sich
nicht auf die Matrix fortsetzen.

## 1. Vom Code zur Matrix

Wie in [Dot, §3](MDS_OBERE_KANTE_PACKUNGEN_DOT.md) sei ein Codewort durch
Symbolumbenennungen auf Null gebracht. Auf je neun Positionen ist die Projektion
injektiv wegen Abstand fünf, also bijektiv wegen der Größe. Fixieren wir acht
Positionen auf Null, erhalten wir elf Wörter, davon zehn mit genau den übrigen
fünf Positionen als Träger. Dort durchlaufen sie in jeder Position alle zehn
Nichtnullsymbole. Im Folgenden sind diese mit **0 bis 9** beschriftet, die
Null des Codealphabets liegt außerhalb dieser Liste.

Fixiere Positionen a,b und nummeriere die übrigen durch P = {0,…,10}.
Zu jedem Tripel T aus P und jedem a-Symbol s gibt es also genau ein Wort
auf dem Träger {a,b} ∪ T. Sein b-Symbol t ist für festes T eine Permutation
von s. Damit partitionieren sowohl die Zeilen als auch die Spalten der Matrix
\(M_{st}=\{T:t(T,s)=t\}\) alle Tripel. Zwei Tripel einer Zelle mit gemeinsamem
Paar wären unmöglich. Die beiden Wörter hätten im vereinigten Träger der Größe
sechs schon zwei Übereinstimmungen.

Für die Gradbedingung hier die Momentrechnung mit den konkreten Zahlen.
Punktiere in \(i\in P\). Der Code E der Länge zwölf hat Abstand mindestens vier.
Auf der Menge Y der Wörter mit Abstand mindestens zwei von E sei m die Anzahl
der Nachbarn in E im Abstand zwei. Deren Abweichungspaare sind disjunkt.
Pro Codewort ergeben sich

\[
 |Y|/|E|=11^3-1-120=1210,\qquad
 \sum_Y m/|E|=66\cdot100=6600,\qquad
 \sum_Y m(m-1)/|E|=6\cdot495\cdot10=29700.
\]

Die Kugeln vom Radius eins sind disjunkt, jede Zweieränderung liegt in Y,
und geordnete Nachbarpaare entstehen genau aus Wörtern im Abstand vier
mit sechs Zwischenwörtern. Pro Viererträger gibt es zehn solche Nachbarn
durch Fixieren der acht übrigen Positionen. Damit summiert sich
\((12-2m)(10-2m)=120-40m+4m(m-1)\) zu Null. Wegen \(m\le6\)
sind alle Summanden nichtnegativ, also ist m stets fünf oder sechs.

Ändere am Nullwort nur a,b auf s,t und punktiere in i. Neben dem Paar
{a,b} zum Nullwort kommen nur Paare disjunkt davon vor. Die zugehörigen
Originalwörter müssen in i vom Nullwort abweichen, um Gewicht fünf zu
erreichen. Sie entsprechen bijektiv den Tripeln der Zelle durch i.
Also gilt \(\deg_{M_{st}}(i)=m-1\in\{4,5\}\).

Das i-Symbol liefert auf den 450 Knoten \((T,s), i\in T\) eine Farbe.
Für festes T sind die zehn Farben verschieden. Bei festem \(j\ne i\)
aus P und festem s müssen die neun Tripel durch i,j verschiedene Farben
tragen, sonst stimmen zwei Wörter im Sechserträger in a und i überein.
Dasselbe gilt mit t und b. Das sind genau Dots drei Cliquenarten.

## 2. Eine Farbklasse reicht bei zyklischen Matrizen

Für die Konstruktion wählen wir \(t=s+d(T)\) in \(\mathbb Z/10\).
Die Wahl ist eine Einschränkung der Suche. Für einen beliebigen Code
ist sie nicht begründet. Ein d genügt für alle 100 Zellen, wenn seine
zehn Fasern die Paar- und Gradbedingungen erfüllen, denn
\(M_{st}=d^{-1}(t-s)\).

Fixiere i und identifiziere T mit der Kante \(T\setminus\{i\}\) des
\(K_{10}\) auf den übrigen Punkten. **Äquivalenz:** Die Färbung existiert
genau dann, wenn es Kantenwerte \(e_i(T)\) gibt, für die beide Funktionen

\[
 e_i,\qquad e_i-d
\]

an jedem Stern injektiv sind. Denn eine einzige Farbe einer Lösung trifft
jedes T einmal. Schreibe den dort ausgewählten s-Wert als \(-e_i(T)\).
Die ausgewählten s- und t-Werte müssen am Stern jeweils verschieden sein,
also gilt die Behauptung. Umgekehrt färbe durch

\[
 c_i(T,s)=s+e_i(T)=t+(e_i(T)-d(T)).
\]

Dies prüft alle drei Cliquenarten unmittelbar. Insbesondere liegen die zehn
Translate der ausgewählten Klasse paarweise disjunkt und überdecken den Graphen.
Der Beweis benötigt keine Symmetrie der ursprünglich gegebenen Färbung.

Allgemein wähle für eine Farbe auf jeder Kante einen Wert \(s_T\), so dass
\(s_T\) und \(t_T=s_T\cdot g(T)\) jeweils an jedem Stern injektiv sind.
Simultane Linksmultiplikation beider Größen mit einem beliebigen Gruppenelement
erhält dies. Die zehn Bilder treffen jeden Knoten genau einmal, weil die
Linksoperation regulär ist. Daher ist auch im nichtkommutativen Fall **eine**
solche Auswahl notwendig und hinreichend. Auf der ersten Kante können wir
\(s_T=1_G\) setzen.

## 3. Mögliche Symmetrien einer beliebigen Zeile

Schreibe die zehn Teile einer ungeordneten Partition als Farben der Tripel.
Die Leave-Kanten einer Farbe sind die nicht überdeckten Paare. Ihr Grad ist
\(10-2\deg(i)\), also null oder zwei. Für die Blockzahl n einer Farbe gilt
\(44\le 3n\le55\), aber bei n = 18 bliebe genau eine Kante, unmöglich.
Also ist \(15\le n\le17\). Jede Farbe kommt vor. Daher wirkt eine
Punktsymmetrie eindeutig auch auf den Farben.

Sei H der Stabilisator der ungeordneten Partition in \(S_{11}\). Betrachte
ein Element von Primzahlordnung l mit f Fixpunkten und F festen Farben.
Durch jedes Paar gehen neun verschiedenfarbige Tripel. Ist das Paar als
Menge invariant, so haben genau die feststehenden dieser neun Tripel feste
Farben. Die fehlende zehnte Farbe ist ebenfalls fest. Bei zwei festen Punkten
folgt deshalb \(F=f-1\).

* Bei l = 11 müsste jede Farbe fest sein und jede Blockzahl durch elf teilbar sein. Zwischen 15 und 17 liegt kein Vielfaches von elf.
* Bei l = 7 gibt es vier Fixpunkte und eine feste Farbe (sogar drei).
  An einem Fixpunkt können in dieser Farbe nur feste Tripel auftreten,
  weil eine Siebenerbahn den Grad sprengt. Auf vier Fixpunkten ist der
  Grad höchstens eins.
* Bei l = 3 ist \(f=2,5,8\). Für f = 2 hat eine feste Farbe am Fixpunkt
  Grad durch drei teilbar, denn kein festes Tripel enthält ihn. Für f = 5
  liegen die zehn Tripel der Fixpunkte in vier festen Farben. Auf fünf
  Punkten passen pro Farbe höchstens zwei Tripel, da bei dreien genau eine
  Kante mit ungeraden Endgraden übrig bliebe. Für f = 8 betrachte einen
  festen und einen bewegten Punkt. Die sieben weiteren Fixpunkte geben
  sieben verschiedene bewegte Farben (jeweils zwei Fixpunkte und ein
  bewegter Punkt), verfügbar sind nur drei.
* Bei l = 5 und f = 6 gilt F = 5. Durch einen festen und einen bewegten
  Punkt ergeben die fünf weiteren Fixpunkte schon alle fünf bewegten Farben.
  Damit hat jedes Tripel aus zwei bewegten und einem festen Punkt eine
  feste Farbe. Bei festem bewegtem Paar bräuchte man sechs solche Farben.
  Es bleibt f = 1. Kein Tripel steht fest. Jede feste Farbe hätte daher
  Größe 15. Schon fünf solche Farben erlaubten höchstens
  \(5\cdot15+5\cdot17=160\) Tripel. Folglich ist F = 0. Die zwei
  Farbbahnen haben Teilgrößen 16 und 17, da ihre Summe 33 ist.
* Bei l = 2 nehme ein vertauschtes Paar. Unter seinen neun Tripeln sind f
  fest, also \(F=f+1\). Zwei Fixpunkte würden zugleich \(F=f-1\) liefern.
  Somit ist f = 1.

Jedes nichttriviale Element von H hat genau einen Fixpunkt. Eine Potenz
von Primzahlordnung hat genau einen, und das Element selbst erhält dessen
einelementige Fixpunktmenge. Nach dem Bahnzähllemma ist die Bahnzahl
\(1+10/|H|\), also teilt \(|H|\) die Zahl zehn. Ordnung zehn hätte nach
Sylow eine eindeutige normale Untergruppe der Ordnung fünf. Damit genügt
zur Entscheidung dieses letzten Falls der Normalisator in §4.

## 4. Enumeration mit einer Fünferrotation

Schreibe die Punkte als \((j,u)\leftrightarrow 2j+u\) mit
\(j\in\mathbb F_5, u\in\{0,1\}\), dazu 10. Normalisiere den Erzeuger R
auf \(j\mapsto j+1\), Punkt 10 fest. Die Farben lassen sich nach §3 mit
\(d(RT)=d(T)+2\pmod {10}\) bezeichnen. Wir setzen \(d(\{0,1,2\})=0\)
durch Translation. Es gibt 33 freie Tripelbahnen der Länge fünf.

`rows.cpp` speichert Mengen als Bitmasken. Es wählt die noch offene Bahn,
deren kleinstes Tripel die wenigsten anhand belegter Paare erlaubten Farben
hat (anfangs wegen Gleichstand das Tripel mit Maske 7). Jede Wahl legt die
ganze Bahn fest. Bei jedem Eintrag werden alle drei Paare geprüft, auch auf
Konflikte innerhalb der Bahn. Jede Kollision ist endgültig. Am Blatt wird
der Mindestgrad vier geprüft, der Höchstgrad fünf folgt aus den Paaren.
Damit wird jede normierte Zuordnung genau einmal erreicht.

Der Normalisator von \(\langle R\rangle\) hat die Form
\((j,u)\mapsto(aj+b_u,u\oplus f)\), weil R auf eine gemeinsame Potenz
\(R^a\) konjugiert wird. Hier ist a eine Einheit modulo fünf, die beiden
Translationen sind frei, f vertauscht optional die Bahnen. Nach einer
gemeinsamen Rotation bleibt \(b_0=0\). Für jede dieser 40 Abbildungen P
vergleicht der Prüfer d mit
\[
 T\longmapsto a^{-1}(d(PT)-d(PT_0))\pmod {10},\qquad T_0=\{0,1,2\}.
\]
Dabei steht a für den eindeutigen ungeraden Lift modulo zehn, sein Inverses
ist \(a^3\). Die gemeinsame Rotation verschwindet in der Differenz. Die
Transformationen bilden eine Gruppenwirkung (Vorverkettung mit erneuter
Normierung). Das lexikographische Minimum jeder Bahn bleibt erhalten.

**Ergebnis:** 110 000 normierte Zuordnungen, 2 750 Minima.
`partitions.py` prüft alle Minima erneut als Tripellisten und vergisst
Farbnamen durch Nummerierung nach erstem Auftreten. Bei jedem Minimum sind
alle 40 umbenannten Partitionen verschieden. Im Normalisator stabilisieren
also genau die fünf Rotationen die Partition. Das schließt Ordnung zehn
nach §3 aus. Zwei isomorphe Partitionen mit R müssen durch den Normalisator
verbunden sein, da ihre Symmetriegruppe dann jeweils genau
\(\langle R\rangle\) ist. So ergeben sich exakt **550** ungeordnete
Isomorphietypen, jeder fünfmal unter den 2 750 Minima. Zur Kontrolle gibt
es für jede R-invariante Partition fünf normierte Beschriftungen. Nach der
Vorgabe bei \(T_0\) bleibt noch der Anfang der zweiten Farbbahn frei.

## 5. Warum drei Gruppenfälle genügen

Nach Sylow besitzt jede Gruppe der Ordnung zehn eine normale zyklische
Fünfergruppe und ein Komplement der Ordnung zwei. Dessen Aktion ist trivial
oder Inversion. Das gibt die zyklische Gruppe und die Diedergruppe. Wir
identifizieren die zehn Zahlen per chinesischem Restsatz mit
\((\delta,y)\in\mathbb F_2\times\mathbb F_5\). In der Diedergruppe gilt
\[
 (\delta,y)(\epsilon,z)=(\delta+\epsilon,y+(-1)^\delta z).
\]

Sei R wie in §4 auf den Punkten durch eine Matrixsymmetrie induziert.
Falls diese transponiert, induziert ihre sechste Potenz dasselbe R ohne
Transposition. Da alle zehn Gruppenwerte vorkommen und verschiedene
Rechtstranslationen verschieden sind, permutiert R diese Werte durch eine
Permutation h mit \(h^5=1\). Nach §3 hat sie zwei Fünferbahnen.
Die Umbenennungen A,B von Zeilen und Spalten erfüllen
\(B(sg)=A(s)h(g)\) für alle s,g. Mit der Einheit 1 folgt
\[
 B(s)=A(s)h(1)=A(1)h(s),\qquad
 h(sg)=h(s)h(1)^{-1}h(g).
\]
Also ist \(h(1)^{-1}h(\cdot)\) ein Automorphismus. Umgekehrt lässt
sich jede Änderung \(g\mapsto L\varphi(g)K\) mit einem Automorphismus
\(\varphi\) durch \(s\mapsto\varphi(s)L^{-1}\),
\(t\mapsto\varphi(t)K\) verwirklichen. Inversion von g ist durch
Tausch von s und t erlaubt. Diese Operationen erhalten auch die Existenz
einer Einzelfarbklasse.

Im zyklischen Fall ist h affin, sein Multiplikator wegen der Ordnung fünf
trivial (die Einheitengruppe hat Ordnung vier). Eine Skalierung normiert
die von null verschiedene gerade Verschiebung auf 2. Das ist Modus 0.

In der Diedergruppe lässt jeder Automorphismus die normale Fünfergruppe
invariant. Er skaliert dort mit einer Einheit m und sendet die Spiegelung
\((1,0)\) auf \((1,c)\). Somit hat er die Form
\((\delta,y)\mapsto(\delta,my+c\delta)\). Die zusätzliche Linkstranslation
in h erhält die Parität, da die induzierte Permutation der zwei Nebenklassen
Ordnung eins oder fünf hat. Wieder ist der gemeinsame Multiplikator eins.
Es bleiben zwei nichtverschwindende Verschiebungen \(v_0,v_1\) in
\(\mathbb F_5\). Skaliere beide so, dass \(v_0=2\). Inversion von g
negiert die zweite Koordinate nur in der geraden Klasse, kann also das
Vorzeichen des Quotienten \(v_1/v_0\) wechseln. Bis auf Vorzeichen bleiben
1 und 2. Damit sind alle Fälle durch die folgenden Tabellenwerte abgedeckt,
wobei d stets die Normierung aus §4 hat.

| Modus | Gruppe | \(g(T)\) bei geradem d | bei ungeradem d |
|---|---|---|---|
| 0 | zyklisch | d | d |
| 1 | Dieder | d | d |
| 2 | Dieder | d | \(7d\bmod10\) |

Hier ist \(7\equiv2\pmod5\) ungerade. Umgekehrt erhält man d aus
der jeweiligen g-Beschriftung durch die inverse Tabelle.

**Kontrolle der Reduktion bei Modus 2.** Die Normalisierung von \(T_0\)
und die Minima aus §4 benutzen affine Änderungen \(d\mapsto ad+b\)
mit ungeradem, zu zehn teilerfremdem a. Bei der Diedergruppe sind beliebige
Verschiebungen der zweiten Koordinate je Parität erlaubt. Links- und
Rechtsmultiplikation mit Rotationen liefern \(y\mapsto y+l+(-1)^\delta r\),
und zwei ist invertierbar modulo fünf. Zudem ist Paritätswechsel ohne
Änderung von y durch Rechtsmultiplikation mit \((1,0)\) erlaubt.
Ein gerades b gibt einen gemeinsamen Multiplikator auf y. Bei ungeradem b
vertauschen sich die Paritäten. Sind die beiden Tabellenfaktoren modulo
fünf \(1,\lambda\), werden die Multiplikatoren auf y damit
\(a\lambda,a/\lambda\). Ihr Verhältnis ist \(\lambda^2=1\) oder
\(-1\) in \(\mathbb F_5\). Das lässt sich durch gemeinsame Skalierung
und gegebenenfalls Inversion realisieren. Damit sind sämtliche benutzten
Umbenennungen zulässig, auch wenn zur Realisierung s und t vertauscht werden.
Im zyklischen Fall genügen unmittelbar Skalierung und Translation.

## 6. Exakter Test der Einzelfarbklassen

Wegen R genügen die Positionen 10, 0, 1. Für jede wird unabhängig die
Existenz einer Auswahl aus §2 entschieden. Die Rotation wirkt durch
Punkt- und Symbolpermutationen, daher transportiert sie eine Auswahl zu
jeder Position in derselben Bahn.

`links.cpp` hält je Kante die möglichen s als Zehnbitmaske. Die erste
Kante hat anfangs nur die Identität 0. Bei Wahl von s auf T streicht der
Prüfer an jeder benachbarten offenen Kante U genau
\[
 s,\qquad s\cdot g(T)\cdot g(U)^{-1}.
\]
Dies sind die Gleichheiten in s bzw. t. Die kleinste Domäne wird zuerst
behandelt, bei Gleichstand die erste Kante in Bitmaskenfolge. Eine leere
Domäne verwirft den Zweig. Alle übrigen Werte werden bis zum ersten Erfolg
oder bis zur Erschöpfung versucht. Eine Auswahl von 45 Werten ist Erfolg.
Die oberen sechs Bits markieren erledigte Einträge und Füllplätze und
werden nie gelöscht. Der SIMD-Pfad zählt Bits und addiert für markierte
Einträge einen Wert über zehn. Er wählt damit dieselbe Kante wie die
skalare Schleife.

Nur für Position 10 wird das Ergebnis über Matrizen hinweg gespeichert.
Der Schlüssel ist das Minimum der 45 d-Werte unter denselben 40 Abbildungen
wie in §4, nun mit Bezugstripel {0,1,10}. Alle Abbildungen fixieren 10.
Gleiche Schlüssel geben isomorphe Tests nach §5, auch wenn die übrigen
120 Tripel verschieden sind. Pro Modus entstehen 59 Schlüssel.

| Modus | Start | nach 10 | zusätzlich 0 | zusätzlich 1 | Rekursionsaufrufe |
|---|---:|---:|---:|---:|---:|
| 0 | 2750 | 804 | 9 | 0 | 3 639 154 738 |
| 1 | 2750 | 720 | 12 | 0 | 2 985 316 599 |
| 2 | 2750 | 0 | 0 | 0 | 234 921 227 |

Damit scheitern alle drei Fälle. Die Zahlen sind Anzahlen von Vertretern
in der angegebenen Reihenfolge der Tests. Insbesondere zählen die Spalten
0 und 1 keine invariant ausgezeichneten Bahnen. Die induzierte Gruppe
einer Gruppenmatrix ist eine Untergruppe des Stabilisators ihrer gemeinsamen
Partition. Nach §3–4 bleibt für ein vollständiges lokales Gruppenmodell
höchstens Ordnung zwei.

## 7. Positivkontrolle und zusätzliche Kopplungen

`teilmodell.txt` gibt d und die beiden Listen \(e_0,e_{10}\) in aufsteigender
Tripelmaskenfolge an (jeweils nur einschlägige Tripel). Für
\(h=0,\ldots,4\) setze \(e_{2h}(R^hT)=e_0(T)\). Das funktioniert, weil
sich d dabei um eine Konstante ändert. `python3 expand.py` schreibt alle
1650 Zeilen im Format `i j k s t c_i c_j c_k`, mit −1 für fehlende Farben.
`check.py` prüft die expandierten Daten unabhängig von der Gruppenrechnung
auf beide Partitionen, Permutationen, alle Paare und Grade sowie 270
Zehner- und 1200 Neunercliquen. Die Zellen haben je 50-mal Größe 16 und 17.
Weglassen, Verdoppeln und Farbfehler werden als Negativkontrollen verworfen.

Zwei Zusatzbedingungen gelten ohne jede Gruppenannahme für echte Codes.

1. **Häufigkeiten in jeder Farbklasse.** Fixiere i und sein Symbol c.
   In den 45 ausgewählten Knoten muss jedes s vier- oder fünfmal vorkommen.
   Die Häufigkeit ist genau der Grad von b in der Zelle \((s,c)\) für das
   neue ausgezeichnete Paar a,i. Die übrigen beiden Trägerpunkte laufen
   über dieselben Kanten wie in §2. Vertauschen von a und b gibt dieselbe
   Aussage für t. Damit müssen jeweils fünf Symbole viermal und fünf
   fünfmal auftreten. Im Teilmodell bei i = 0 und c = 0 treten s = 9 und
   t = 9 jeweils nur dreimal auf.
2. **Gemeinsame Symbole.** Für feste i,j müssen in den 90 Knoten auf
   Tripeln durch beide Punkte alle Paare \((c_i,c_j)\) verschieden sein.
   Auf demselben Träger folgt das aus den Permutationen, sonst hätten zwei
   Wörter im Sechserträger zwei Übereinstimmungen. Im Teilmodell haben
   `0 2 3 0 1 3 8 -1` und `0 2 8 8 0 3 8 7` beide das Paar (3,8).

Diese Verletzungen betreffen die angegebenen Färbungen. Der Ausschluss in
§6 verwendet keine dieser Zusatzbedingungen.

## 8. Grenze und Reproduktion

Die offene Stelle ist bereits die Zuordnung der 165 Permutationen
\(s\mapsto t\). Die zehn Fasern einer Zeile müssen für andere Zeilen
nicht dieselben bleiben. Selbst eine gemeinsame Partition liefert zunächst
nur ein lateinisches Quadrat, denn jede Faser definiert dann eine Permutation
und jede Zeile verwendet jeden Wert einmal. Eine Gruppenoperation oder
eine Rotation folgt daraus bisher nicht. Ohne reguläre Gruppenwirkung kann
eine einzelne Farbklasse die übrigen neun nicht durch Verschieben erzeugen.
Für eine Fortsetzung lässt sich Bedingung 1 schon beim Enumerieren der
Klassen prüfen und Bedingung 2 beim gemeinsamen Auswählen der Färbungen.
Ein Schluss auf Nichtexistenz des Codes wäre derzeit unbegründet.

Aus dem Repository genügt mit Bash, g++ (C++20), Python ab 3.10 und GNU coreutils der folgende Aufruf.

```sh
scripts/fernziel/mds_lokaltest_p11/run_all.sh
```

Der Lauf prüft SHA-256, erzeugt die Liste der 2750 Vertreter neu, prüft die
Partitionen und vergleicht alle Resultate mit `reference.txt`. Die Listenfolge
ist durch `rows.cpp` festgelegt. SHA-256 der Liste einschließlich Zeilenenden
ist `91ab070f2e16b6c8bc865ddbc3ff15d3135e68b4251ea356dbc48f67c3d5ae96`.
Als endlicher Nachweis dient die vollständig wiederholbare Enumeration mit
den beschriebenen Reduktionen. Kein SAT-Aufruf und kein DRAT-Beweis.
Die Rechnung hat kein Suchlimit und keinen Zufallsanteil. Die Positivkontrolle
ist ein expliziter Zeuge für die sechs angegebenen Spalten. Laufdaten stehen
in `laufzeit.txt`.
