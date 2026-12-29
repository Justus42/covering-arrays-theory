Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 · André {1,2}, Ordnung 49 · gemeinsame Parameterlisten und Anker-Hall-Filter

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). Lesestand main `d997fffc4efb52250e19fb4e2694c67103ba4d4a` am 29.12.2026. Nur lesend, keine Repo-Änderung, kein Lean-Lauf. Eingänge: `docs/fernziel/STAERKE5_ANDRE12_L2_DOT.md` (Nachtrag 350), `STAERKE5_Z2_ASTRA.md` (Nachtrag 355, Blob `15f2640454dd068305e1c46d8dfdb96cb99a4308`), `STAERKE5_ANDRE49_DOT.md`, `STAERKE5_ANDRE_BAER_OPUS.md`. [H] selbst hergeleitet, [N] exakt nachgerechnet, [Ü] übernommen, [V] vermutet. Ausschließlich André {1,2}, h_I=0.

## Ergebnis zuerst

**Ein neuer vollständiger Strukturausschluss, nicht der ganze Rest:** Bei der Verteilung (7,7) darf keine der beiden sichtbaren Siebener-Baer-Kappen eben sein. Dies gilt für sämtliche fünf gemischten Markierungsbahnen. Damit verschärft sich AS11 zu

> **(7,7): b₁,b₂≤6 und b₁+b₂≤11.**

Der Gewinn kommt aus einer *vor* dem vollständigen Baerblock einsetzbaren notwendigen Matchingbedingung auf gewöhnlichen Ankern; Astras Listentest ist korrekt umgesetzt und sehr wirksam auf vollständigen Blöcken, aber für den obigen Teilsatz kommt man nicht einmal mehr bis zu seiner Einsatzschwelle. Die nun verbleibenden nichtebenen Familien lassen sich nicht mit vertretbarem Aufwand vollständig aufzählen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Astras Satz 2 korrekt als exakte affine Dreiparameterprüfung implementiert, einschließlich der Vereinigung affiner Lösungsräume; stärker mit gemeinsamen Split- und Paarbedingungen. | H/N/Ü | vollständiger Baerblock; beliebige Teilmenge gewöhnlicher Richtungen; auch nach AC-Löschungen |
| Astra-Sechserzeuge: fünf geometrische Wahlen, null linear konsistente; reine globale Parameterunterstützung ebenfalls leer. | N | unabhängige Punktmengen/Gauß-Kontrolle |
| 9.000 Sechsrichtungsstichproben mit je einer echten geometrischen Wahl: 8.962 lineare Listen leer, 38 weitere durch Lochbedingungen leer. | N | neun Markierungen; fester Seed, nicht vollständig |
| 18 vollständige normierte Neunerpräfix-Teilbäume: 3.232.919 Baerblöcke mit nichtleeren Anfangsdomänen; alle fallen. | N | unabhängig sämtliche Eingänge gezählt; keine Kappung |
| **Anker-Hall-Lemma:** exakte notwendige All-different-Bedingung an jeder gewählten Gerade, unterstützt durch alternierende Wege. Bedingte Abfrage von zwei bis vier gewöhnlichen Ankern kann sichere Löschungen schon bei b=11,12 erzeugen. | H/N | jeder tatsächlich noch nicht vollständige Baerblock in diesem Netz |
| Neun vollständige Achterpräfix-Teilbäume: unabhängig gezählte 53.545.776 dreierschnittfreie 14er-Wahlen, davon 43.475.981 mit nichtleeren Anfangsdomänen; kein 14er erreicht unter dem Dreian­kertest. | N | je ein global normiertes Präfix der neun Markierungen; kein neuer 14er-Rest |
| **Satz P7 (neuer Teil):** in (7,7) fallen alle ebenen ersten oder zweiten Siebenerkappen. | H/N | alle fünf gemischten Markierungen, vollständige Normformen und alle relativen Offsets. Details §5 |
| Gesamt (6,8),(8,6),(7,7) | offen | genauere Restparametrisierung §6, kein vollständiger Bogen gefunden |

Die Berechnungen oben beziehen sich auf teils ineinanderliegende Präfixklassen; ihre Größen dürfen nicht zu einer einzigen Anzahl verschiedener Kappenpaare addiert werden.

## 1. Geometrischer Eingang, Normalisierung und unabhängige Kontrolle

[Ü] F=F₄₉=F₇[i], i²=3, Code a+7b, Norm N(m)=m⁸. Ersetzte Richtungen B={m:N(m)∈{1,2}}, 16 Stück; die beiden verborgenen Richtungen H liegen darin. Sichtbar 14 Baer-Kosetten y=m x⁷+c und 34 gewöhnliche Geraden y=m x+c bzw. x=c. Die 48 Geraden haben genau eine pro sichtbarer Richtung und keine dreifache Kopunktalität. Eine echte Bogenform wird zuletzt direkt über 2401 affine Punkte geprüft: 1128 Doppelstellen, 96 Einzelstellen (je Gerade zwei Löcher).

[Ü/H] Die in Nachtrag 350 §1.2 verwendeten 32 Abbildungen auf der ersetzten Richtungsmenge sind m↦a m, a m⁷ (Norm a=1), a/m, a/m⁷ (Norm a=2). Sie dürfen nur zusammen mit den tatsächlichen affinen Abbildungen und der unten dokumentierten Gesamtnormierung benutzt werden. Die neun verborgenen Paare und ihre Bahngrößen:

| id | H | sichtbare Kappen | Bahnweite |
|---:|---|---|---:|
|0|1,3|7,7|8|
|1|1,4|7,7|8|
|2|1,6|6,8|8|
|3|1,9|6,8|16|
|4|1,12|6,8|16|
|5|1,14|7,7|16|
|6|1,21|6,8|16|
|7|1,22|7,7|16|
|8|1,27|7,7|16|

[N] `audit.py` bildet die wirklichen 50 Komponenten als Punktmengen ab und erhält unabhängig dieselben neun Bahnen, Summe 120. Es normiert **nur eine Familie**: Für ihre ersten drei sichtbaren Richtungen m₀,m₁,m₂ setze c₀=c₁=0, c₂=m₂−m₀ durch Translation und eine globale Multiplikation (x,y)↦(g⁷x,gy). Alle anderen Offsets der ersten Familie und sämtliche Offsets der zweiten sind physische F₄₉-Werte; keine zusätzliche GL₂(F₇)-Normierung der zweiten Familie. In einer ebenen ersten Kappe sind die normierten a_j=c_j/(m_j−m₀) reell, also in F₇ (Chart aus 350 §1.3). Dazu prüft `audit.py` alle 7^(r−3) Möglichkeiten der verbleibenden a_j rein über Orts-Punktmengen und zählt für r=7 je genau eine ebene Normalform, für r=6 je zwei. `count.cpp` im ersten Bericht benutzte dagegen die Dreierdeterminante; die Resultate stimmen in den benötigten Masken überein.

Alle Präfix-Eingänge hier sind exakt dokumentiert (`PREFIX_JOB ... ROOT ...` in den Referenzen); gewöhnliche Kandidatenlisten werden aus diesen Punktwahlen berechnet, nicht als beliebige Listen losgelöst von der Ebene. `rawinput.cpp` ist ein unabhängiger Eingangs- und Volumenzähler ohne Import von `search.cpp` oder `count.cpp`, in der konjugierten Karte u=x⁷. Er benutzt feste Richtungsreihenfolge statt MRV und bildet alle Baer-Doppelstellen direkt: x=u⁷, y=m u+c. Die verbotenen Offsets einer gewöhnlichen Richtung j sind y−jx bzw. x. Er zählt die vollständige geometrische Wahlenzahl, die Zahl mit allen 34 gewöhnlichen Domänen nichtleer, und wenn nötig AS11 (alle 400 PG(3,7)-Ebenennormalen im passenden Chart). Dadurch werden auch vollständige Baerblöcke gezählt, die die eigentliche Suche bereits im Präfix verwirft.

## 2. Astras Test: drei Parameter statt Einzelwahl

### 2.1 Herleitung der Implementierung [H/Ü]

Seien alle 14 Baer-Kosetten gewählt, zwei verträgliche gewöhnliche Anker a,b fixiert. Ihre Schnittparameter seien u_ab,u_ba. Die Gewichte G_ij aus 350 §2 sind vollständig bekannt und für geometrisch verträgliche Paare ungleich null; sie enthalten die 16 fehlenden Richtungen, auch die zwei verborgenen. In meiner Implementierung werden sie neu durch D(a_i), die 16 Potenzen des linearen Koeffizienten und die 14 Baer-Schnittfaktoren berechnet; Vorzeichen zu t=16 wie zuvor. Der notwendige L2-Test lautet:

    G_ij H_i(r_ij)+G_ji H_j(r_ji)=0,
    H_i(U)=U²+l_i U+c_i.

Wähle die drei freien Parameter (z,α,β) mit z=H_a(u_ab), α=l_a, β=l_b und ρ=−G_ab/G_ba. Dann

    H_a(U)=z+α(U−u_ab)+U²−u_ab²,
    H_b(U)=ρ z+β(U−u_ba)+U²−u_ba².

Für jeden zulässigen weiteren Kandidaten i=(Richtung,Offset) wird aus den beiden Ankerzeilen der Wert von H_i an zwei verschiedenen Schnittparametern bestimmt. Nach Subtraktion von U² ist das eine Gerade; beide Koeffizienten sind deshalb affine Funktionen von (z,α,β). Die Division erfolgt nur durch den Unterschied der beiden Parameter (wegen Dreierschnittfreiheit nicht null) und die Nichtnullgewichte. Für jedes Kandidatenpaar (i,j), das die geometrische Paarbedingung erfüllt, wird somit genau eine affine Gleichung E_ij(z,α,β)=0 erzeugt.

Für zwei offene Richtungen J,K ist die notwendige Bedingung die Vereinigung der Lösungsräume dieser E_ij über alle zulässigen Offsets der beiden Richtungen. **Derselbe** Parameter muss in der Schnittmenge all dieser Vereinigungen liegen. AC-Löschungen sind zulässig: Eine echte Fortsetzung wählt ein tatsächliches Paar in jedem Block, daher bleiben E_ij und ihr Parameter auch nach jeder notwendigen Kandidatenlöschung in der Menge enthalten. Verschiedene Paarblöcke dürfen hier noch verschiedene Offsets für dieselbe Richtung verwenden. Daher ist es nur ein notwendiger Test und nicht schon eine Bogenrekonstruktion.

`AnchorTest.tree_params` verwendet einen kurzen Dimensionsbaum: Auf einem affinen Raum T reduziert es jede Gleichung modulo dessen kanonische RREF. Eine identisch null werdende Gleichung lässt den ganzen Raum für diesen Paarblock bestehen; inkonsistente Gleichungen entfallen. Andernfalls schneidet jede mögliche Gleichung die Dimension um eins. Verzweigt wird über die verschiedenen kanonischen Schnitte, der jeweils kleinste passende Paarblock zuerst. Wenn in jedem Block eine Gleichung den Raum ganz enthält, sind dessen Punkte tatsächlich erlaubt. Falls eine Vereinigung einen ganzen Raum nur kollektiv überdeckt, ohne eine einzelne enthaltene identische Gleichung, wird verzweigt: **kein** falscher Überdeckungsschluss über endlichen Körpern. Tiefe höchstens drei. Als unabhängige Kontrolle erzeugt `scan_params` die komplette Parameterunion des ersten Paarblocks und prüft die übrigen Paarblöcke durch direkte F₄₉-Auswertung. Bei den Kontrollen und den ersten 20 lokalen Fällen je Markierung wird die exakte Menge der Parameter auf Gleichheit verglichen.

### 2.2 Split und gemeinsames Parameter-AC [H]

Für jeden gefundenen Parameter wird die tatsächliche L2-Quadrik beider Anker und aller noch möglichen Kandidaten ausgewertet. Die beiden Wurzeln müssen verschieden, affin, rational und frei von allen bisherigen Schnittpunkten sein. Nach dem Split wird für jeden Parameter eine *eigene* Kandidatenmaske je Richtung geführt. Die Paarunterstützung verlangt nun gemeinsam: (i) geometrisch verträglicher Schnitt, (ii) E_ij=0, (iii) der neue Schnitt ist in keinem der beiden Lochpaare. Jede notwendige AC-Löschung wird bis zum Fixpunkt wiederholt. Ein positives Ergebnis hier erlaubt erst danach eine echte Verzweigung über Kandidaten mit denselben Parametern; die vollständige Suche hält zusätzlich die ursprünglichen Punkt-Dreier-Sperren aufrecht und prüft im Vollzustand die physischen Punktzahlen. Das ist der eigentliche neue Listentest vor weiterer einzelner gewöhnlicher Verzweigung.

### 2.3 Kontrollen und Stichprobe [N]

- Astra-Zeuge (355 §4) mit 14 Baer-Kosetten, H=(1,3), den sechs Richtungen 30,11,8,39,46,43: ursprüngliche Listengrößen 4,2,6,6,6,5. Sieben zulässige Ankerpaare vor Vorwärtsprüfung, sechs mit nichtleeren übrigen Listen, 6·49³=705.894 Parameter. Die reine Schnittmenge der Paarvereinigungen ist für jedes Ankerpaar leer. Unabhängige vollständige Offset-Aufzählung ergibt fünf geometrisch verträgliche Wahlen, null linear konsistente. `audit.py` bestätigt das direkt über wirkliche affine Punktmengen, schnittweise Gewichte und gewöhnliche Gauß-Elimination.
- Positivkontrolle im regulären Vergleichsnetz: alle 48 gewählten Geraden eines Dualkegelschnitts, 14 markierte Faktoren + 34 gewöhnliche, echte Offsets als Einerlisten. Reine lineare Parameterzahl 49, nach den zulässigen Lochwurzeln exakt ein Parameter. Die vollständige Rekonstruktion liefert die erwarteten 1128 Doppel- und 96 Einzelstellen. Die generische Gradgrenze wird nicht durch eine falsche Eindeutigkeitsannahme ersetzt.
- Neun Markierungen, je 10.000 global normierte zufällig fortgeschrittene Baer-Wahlen (90.000 insgesamt): 16.373 anfänglich leere gewöhnliche Domäne, 62.667 durch den unten eingeführten Hall-Filter ausgeschieden, 10.960 danach durch geometrische Paar-AC, null am vollständigen globalen Listentest angekommen. Bei 900 zuvor ausgewählten Diagnoseläufen ohne Hall/AC, alle ursprünglichen Domänen nichtleer, erreichen lediglich fünf Ankerpaare überhaupt den vollen Dreiparametertest; alle fünf fallen linear. Diese Auswahl ist gezielt, **keine Stichprobenaussage über die Gleichverteilung der Kappen**.
- Weitere **9.000** Sechsrichtungsversuche (je 1.000 je Markierung): Nach voller Baerwahl mit nichtleeren Domänen ermittle ich gierig sechs *geometrisch miteinander verträgliche* gewöhnliche Geraden, werfe deren Offsets wieder weg und prüfe die vollständigen Kandidatenlisten dieser sechs Richtungen. Jede der 9.000 Prüfungen besitzt so mindestens eine echte geometrische Wahl. 8.962 der 9.000 scheitern rein linear; die verbleibenden 38 Blöcke (zusammen 42 lineare Parameter in den Ankerzweigen) an zulässigen Lochpaaren. Nach dem Split kein verbleibender Parameter. Das zeigt, dass der Filter auch dort greift, wo tatsächlich ein nichttrivialer geometrischer Teilblock existiert.

Gegenprobe zur Stärke der **reinen** Listenrelaxation: Eine Baerwahl in H=(1,3) mit den sechs Richtungen 39,15,7,17,2,5 hat einen zulässigen reinen Listenparameter; trotzdem gibt es nur eine vollständige geometrische Sechserwahl, deren lineares System inkonsistent ist. Die wechselnden Offsets der Paarunion sind also ein echtes Hindernis. Der gemeinsame Lochpreis streicht das Modell. Normalform und direkte Prüfung stehen in §6 und `audit.py`.

## 3. Ein früherer Filter, der vor dem vollständigen Baerblock wirksam wird

### 3.1 Anker-Hall-Lemma (AH) [H]

Für eine Teilwahl S geometrisch verträglicher sichtbarer Geraden und eine darin gewählte Gerade g sei A_j(g) die Menge ihrer Schnittpunkte mit allen noch zulässigen Kandidaten der nichtgewählten sichtbaren Richtung j. Eine echte Ergänzung besetzt auf g die Schnittpunkte der verbleibenden Richtungen paarweise verschieden. Also muss jede Teilfamilie I der offenen Richtungen erfüllen

    |⋃_{j∈I} A_j(g)| ≥ |I|.                            (AH)

Das gilt für Baer- wie gewöhnliche Richtungen und alle gewählten Anker, ohne eine Hüllkurve oder die vollständige Baerwahl. Im vorliegenden Netz ist zwischen den 49 Parametern auf g und den Offsets einer beliebigen anderen Richtung ein bijektiver Zusammenhang. Bekannte Doppelstellen wurden schon gelöscht. Der Bipartitgraph hat links höchstens 47 offene Richtungen, rechts 49 Punkte. Ein linksvollständiges Matching ist eine notwendige Bedingung durch Hall. Nicht nur dessen Existenz lässt sich nutzen: Jede Offsetkante, die in **keinem** linksvollständigen Matching vorkommt, darf gelöscht werden.

**Exakte Kantenunterstützung:** Sei ein Matching gewählt. Jedem linken j ist ein rechter Punkt r_j zugeordnet. Auf der rechten Seite zeichne gerichtete Pfeile r_j→p für sämtliche möglichen p∈A_j(g). Eine Kante (j,p) hat eine Matchingunterstützung genau dann, wenn p den alten r_j oder einen freien rechten Punkt erreicht (alternierender Kreis bzw. Weg), einschließlich p=r_j. Denn auf einem solchen Weg kann man die Zuordnungen zyklisch bzw. zum freien Punkt verschieben. Umgekehrt unterscheidet sich ein alternatives vollständiges Matching vom gewählten durch alternierende Wege und Kreise; die Kante muss in einem solchen liegen. Die Implementierung berechnet die Erreichbarkeit mit 49 Bitmasken. Kein heuristisches Kantendeletieren. `supports` wird an 500 unabhängigen kleinen bipartiten Graphen gegen **alle** Injektionen getestet, einschließlich unvollständig matchbarer Graphen; sämtliche erlaubten Kanten stimmen.

[N] Die 90.000 vollständigen Zufallsblöcke in §2.3 ergeben nach Abzug der anfänglich leeren Domänen 73.627: Matching streicht davon 62.667 (85,11 %). Es ist kein bloßer Ersatz der Paar-AC, da es bei 10.960 weiteren erst die alte AC ist, die zu leeren Listen führt. Beide notwendigen Bedingungen dürfen nacheinander benutzt werden.

### 3.2 Bedingte Anker-Unterstützung (BAH) [H]

Das eigentliche Problem ist die späte Aktivierung von L2. Deshalb wird AH jetzt *bedingt* angewendet: Noch **vor** einer vollständigen Baerwahl wähle k gewöhnliche Anker, verteile die tatsächlichen Offsets aus ihren aktuellen Domänen und berechne in jedem Teilzweig dieselben Punkt-Dreier-Sperren und die Kantenunterstützung auf allen neu gewählten Ankern. Im stärkeren `lookdeep` werden die Richtungen adaptiv nach kleinster Domäne bestimmt; eine echte Fortsetzung besitzt in **jedem** so erreichten Zustand einen seiner zulässigen Nachfolger. Zweige mit leerer Domäne oder fehlendem Matching fallen.

Für jede ursprünglich offene Richtung wird anschließend die Vereinigung ihrer Offsets über die noch bestehenden Ankerzweige gebildet: Bei einer als Anker benutzten Richtung ist dies genau der fest gewählte Offset, bei einer sonstigen die im betreffenden Zweig verbliebene Liste. Fehlt ein Offset in dieser ganzen Vereinigung, ist er unmöglich. Ist überhaupt kein Zweig übrig, fällt die Baer-Teilwahl. Das ist **gemeinsame Unterstützung** für ganze Kandidatenlisten wie bei Astra, jedoch geometrisch statt polynomial und bereits bei b<14 gültig. Eine andere Ankerwahl für unterschiedliche überlebende Zweige ist erlaubt; es wird keine Existenz einer gemeinsamen vollständigen Zuordnung aus der Relaxation gefolgert.

Für k=2 gibt es eine feste Kleinstdomänen-Ankerwahl und alle Paare (`lookahead`), k=3 oder4 nutzt die adaptive Version. In der Baersuche wird danach ausschließlich die nächste Baer-Richtung verzweigt. Am vollständigen Baerblock tritt der L2-Test hinzu, zunächst auf sechs kleineren Richtungen (als billiger notwendiger Filter), bei Bedarf mit allen 34 und echter weiterer Verzweigung. Eine echte Lösung überlebt somit sowohl den geometrischen als auch den polynomialen Kopplungsfilter; keiner wird auf den anderen reduziert.

[Kontrolle N] Im regulären Positivbogen, mit **nicht auf Einerlisten** festgelegten offenen Kandidaten, werden die exakten tatsächlichen Offsets unter dem vollständigen Matching und BAH nach b=11,12,13 und k=4,3,2 gewöhnlichen Ankern bewahrt. Letzte Teilzweige genau je einer; Zahl der tatsächlichen Löschungen 382,217,113. Das ist ein Test gegen eine falsche Matchingrichtung oder unzulässige Anker-Normierung.

## 4. Größe der vollständigen Teilrechnungen

### 4.1 Vergleich auf genau denselben 18 Neunerpräfixen [N]

Je H zwei normierte feste 9er-Präfixe (vollständige erste Familie, zwei/drei weitere Baer-Offsets), deterministischer Seed 1272026+id. Die Normalformen stehen in `ref/base9_*.txt`, `p9_*.txt`, `look9_*.txt`. Das sind endliche Teilklassen und **keine** Aussage, dass ihre Wahl die gesamte Familie repräsentiert. Drei Suchvarianten auf denselben Wurzeln, jeweils ohne Limitierung, unabhängig kontrolliert durch `raw9_*.txt`:

| Variante | b=9 | b=10 | b=11 | b=12 | b=13 | b=14 besucht | vollständige nichtleer eingetroffen | Ergebnis |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Baer-geometrisch, L2 lokal zuerst |18|324|4.826|55.764|509.388|3.947.563|3.232.919|alle fallen|
| Dazu AH an jedem gewählten Baer ab b=11 |18|324|4.826|55.764|509.286|3.646.897|3.060.438|alle fallen|
| Dazu BAH, zwei Anker ab b=12 |18|324|4.826|55.764|499.922|33.443|**1.630**|alle fallen|

Die unabhängige geometrische Zählung ohne frühzeitige Domänenlöschung ergibt **3.974.490** vollständige dreierschnittfreie Baerblöcke, davon 3.232.919 mit sämtlichen ursprünglichen gewöhnlichen Domänen nichtleer. Genau diese 3.232.919 erreicht die erste Variante; AS11 ist in dieser konkreten Teilklasse automatisch erfüllt. Die erste Variantenprüfung scheidet davon tatsächlich durch den Sechser-Listentest 3.230.693 aus (99,931 %): 3.219.769 rein linear, 10.888 durch Split/Lochbedingungen und 36 durch gemeinsames Parameter-AC. Die 2.226 ohne gefundenen gierigen Sechser-Teilblock fallen durch AH (2.021) bzw. vollständiges geometrisches AC (205). Null globaler Rest. Damit ist der **neue Listentest** nicht nur auf geratenen Beispielen, sondern auf einer vollständig durchlaufenen endlichen Teilklasse geprüft.

AH allein im Präfix spart 172.481 der sonst eintreffenden vollständigen Blöcke, der bedingte Zweian­kertest spart 3.231.289 der 3.232.919. Bei letzterem fallen auf b=13 schon 443.924 von 458.393 geprüften Ankerpaar-Unterstützungssystemen leer. Nur 1.630 vollständige geometrische Blöcke kommen durch, davon 1.612 bereits durch reine Sechs-Listen und 18 durch AH ausgeschlossen. Der Gewinn ist damit vor allem die **Verlagerung des endgültigen Tests nach vorn**, nicht nur schnellere gewöhnliche Verzweigung.

### 4.2 Neun Achterpräfixe, Dreian­kertest [N]

Je H ein global normiertes 8er-Präfix (gleicher erster Seed; genaue Richtungen in `look38_*.txt`), alle vollständigen Fortsetzungen. Die jeweilige erste Kappe hat größten Ebenenblock höchstens vier, daher alle ihre Fortsetzungen im AS11-Rest. Unabhängiges `raw38_*.txt` zählt:

| H | dreierschnittfreie vollständige Baerwahl | gewöhnliche Anfangslisten alle nichtleer |
|---|---:|---:|
|1,3|6.344.643|5.140.681|
|1,4|4.112.220|3.363.491|
|1,6|6.195.251|5.042.029|
|1,9|5.966.710|4.835.119|
|1,12|7.025.048|5.702.331|
|1,14|5.810.142|4.758.465|
|1,21|5.018.911|4.059.379|
|1,22|7.413.773|5.938.040|
|1,27|5.659.078|4.636.446|
|**Gesamt**|**53.545.776**|**43.475.981**|

Mit AH ab b=11 und BAH (3 Anker) ab b=12 gibt es **keinen einzigen erreichten vollständigen Baerblock**, keine Kappung. Tatsächliche Zustände (gewählt = Zahl Baer-Kosetten, die gewöhnlichen Anker sind dabei Lookahead und bleiben nicht dauerhaft gewählt):

| Baerzahl | Besucher | leere Domäne | AH leer | bedingte Ankerlösung leer |
|---:|---:|---:|---:|---:|
|8|9|0|0|–|
|9|211|0|0|–|
|10|4.052|0|0|–|
|11|61.539|0|0|–|
|12|728.978|14|31|704.267|
|13|48.037|42.295|5.719|23|
|14|0|0|0|–|

In der 12er-Stufe wurden insgesamt 26.070.076 temporäre Ankeroffset-Einfügungen geprüft; 25.741 vollständige Drei-Anker-Pfade lieferten Unterstützung (darunter mehrere für ein Präfix). Der bedingte Ankerfilter löscht dort außer den ganz ausgeschiedenen Knoten auch über sechs Millionen Kandidatenoffsets. 23 ansonsten verbliebene Dreizehner fallen durch denselben frühen Test. **Alle neun Achterpräfixe sind damit vollständig abgearbeitet**, und für die große Rohzahl musste nicht ein einziger kompletter Block materiell durch L2 getestet werden. Diese Rechnung ist nicht unabhängig von der mathematischen AH/BAH-Herleitung, deren Kantenunterstützung aber exakt durch die eigenen Brute-Force-Kontrollen geprüft ist. Die Rohanzahlen stammen aus dem unabhängigen Konjugationszähler.

### 4.3 Weitere strukturierte Neunerpräfixe [N]

Für jede normierte ebene erste Familie (alle fünf 7er- und acht 6er-Formen) wird zusätzlich je ein festes Neunerpräfix bis zur Erschöpfung gerechnet, mit AH ab b=11 und dem Sechser-L2-Filter bei b=14. Unabhängige Rohanzahlen: insgesamt 2.305.909 geometrische volle Wahlen, 1.729.446 mit nichtleeren gewöhnlichen Domänen, davon 45.478 außerhalb AS11. Im Rest 1.683.968. Nach der frühen Propagation gelangen 1.571.346 vollständige Blöcke zur letzten Stufe, 40.077 davon außerhalb AS11; von den übrig gebliebenen 1.531.269 erledigt der lokale L2-Test 1.529.479 (1.526.118 linear, 3.345 durch Lochbedingungen, 16 durch Parameter-AC). Die übrigen 1.790 werden AH/AC verworfen. Auch hier kein Rest. Dies schließt ausgewählte große Teilbäume der (6,8)-Verteilung ein, nicht alle 6er-Ebenenfälle. Bei den 7,7-Fällen ergibt der nachfolgende vollständige Satz §5 ohnehin mehr.

## 5. Vollständiger neuer Teil: eine ebene Siebenerkappe unmöglich

**[H/N] Satz P7.** In André {1,2}, Ordnung 49, h_I=0, bei sieben sichtbaren Baer-Kosetten in jeder Normfamilie, sind beide Kappen nichteben. Keine weitere Annahme (Additivität, gemeinsame Hüllkurve oder die Rangklasse von L2) wird gebraucht.

Begründung der globalen Abdeckung:

1. (7,7) heißt: jeweils eine verborgene Richtung in den beiden Normfamilien. Die fünf Markierungen H={1,h}, h∈{3,4,14,22,27}, sind nach den unabhängig überprüften Bahnen vollständig. Wenn die ebene Familie Norm 2 statt Norm 1 hat, vertauscht die zugelassene Abbildung auf Richtungen m↦h/m die Familien und lässt das verborgene Paar als Menge fest (Norm h=2). Somit genügt es, die ebene Norm-1-Kappe zu betrachten. Das ist eine echte globale Symmetrie, keine separate Umbenennung der Offsets.
2. Nach Gesamttranslation und -skalierung sind die ersten beiden Offsets der Norm-1-Siebenerkappe null, der dritte m₂−m₀. In dieser Normierung gibt es genau **eine** ebene Form. `audit.py` errechnet sie aus allen direkten F₇-Offsetmöglichkeiten. Bei allen fünf gemischten H ist die Form dieselbe:

       6:0 9:0 12:13 21:17 28:9 44:15 47:24

3. Alle Offsets sämtlicher Norm-2-Geraden bleiben frei. Zuerst wird deren kleinste sichtbare Richtung gewählt, für H=(1,3) die Richtung 4, sonst 3. Ihr Offset läuft über *alle* 49 Möglichkeiten. Genau 28 vermeiden die Dreierverbote mit der ersten Familie; die übrigen 21 werden bereits am Eingang gestrichen. Die 28er-Maske stammt aus den **tatsächlichen** Doppelpunktmengen und wird unabhängig von `audit.py` berechnet. Für jede dieser Wahlen sind alle sechs übrigen Offsets der anderen Familie frei; sie werden in der exakten Suche (mit notwendigen Löschungen) vollständig abgedeckt. Keine getrennte Normierung der zweiten Familie, kein Quotieren der 28 Wahlen.
4. Jede verbleibende Baer-Teilwahl wird vollständig durch die Strategie AH ab b=11 und BAH mit 4 gewöhnlichen Ankern bei b=11, 3 bei b=12, 2 bei b=13 behandelt. Jede noch mögliche Ankerwahl wird in der bedingten Unterstützung verfolgt; nach der Vereinigung verzweigt man nur in einer verbleibenden Baer-Richtung. Schrittweise ist keine Bogenfortsetzung verloren (AH/BAH §3). Falls ein vollständiger Block eintrifft, folgen der Sechser- und ggf. globale Astra-Test. Kein Rechenbudget wird in diesen 140 Jobs gesetzt.

| H | Jobs | b=8 | b=9 | b=10 | b=11 | davon BAH-aus | b=12 | volle Blöcke |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| {1,3} | 28 | 28 | 621 | 10.885 | 149.685 | 148.825 | 1.512 | 0 |
| {1,4} | 28 | 28 | 619 | 10.829 | 149.050 | 148.243 | 1.417 | 0 |
| {1,14} | 28 | 28 | 619 | 10.877 | 150.261 | 149.452 | 1.387 | 0 |
| {1,22} | 28 | 28 | 619 | 10.905 | 150.926 | 150.082 | 1.497 | 0 |
| {1,27} | 28 | 28 | 623 | 10.938 | 150.731 | 149.913 | 1.467 | 0 |

Damit sind alle 140 tatsächlich zulässigen Einstiegsoffsets geprüft; sämtliche 105 verbotenen Einstiegsoffsets sind durch direkte Dreierverbote erfasst. Die Roh-Eingangsmaske und die konkrete ebene Form werden in `summarize_new.py` für jeden Job gegen die unabhängig aus den physischen Inzidenzen abgeleiteten Daten verglichen. Da kein vollständiger Baerblock mehr bis zur gewöhnlichen Suche durchkommt, benötigt Satz P7 in diesen Jobs nicht einmal AS11. Der Astra-Listentest war für die Methodik der Anstoß, nicht das tragende Ausschlussglied dieses neuen Satzes.

## 6. Offener Rest, genaue Normalformen, Überlebende einer Lockerung

[H/Ü] Für die neun H in §1 bleiben folgende physische Normalformen. Ordne die sichtbaren Richtungen jeder Normfamilie aufsteigend. In der ersten c₀=c₁=0, c₂=m₂−m₀; weitere Offsets in F₄₉ frei. In der zweiten sind **alle** Offsets frei. Die beiden Einzelfamilien und deren Gesamtwahl dürfen keine drei sich schneidenden Geraden haben. Dazu AS11 und der neue Satz P7:

- (7,7): 3≤b₁,b₂≤6, b₁+b₂≤11; insbesondere (6,5),(6,4),(5,5) und kleinere Summen möglich in der Restbeschreibung. Ebenheit beider Siebener ausgeschlossen.
- (6,8) bzw. (8,6): 3≤b_small≤6, 3≤b_large≤7, b_small+b_large≤11. In diesen Verteilungen wurden durch §4 große feste Präfix-Teilklassen gestrichen, keine ganze Ebenheitsklasse für die 6er-Kappe.

Zusätzlich entferne alle durch `PREFIX_JOB ... ROOT ...` in den Referenzen `look38_*`, `base9_*` und `struct_*` ausgeschlossenen Präfixe samt ihren Fortsetzungen. Das ist eine exakte, kompakte Parametrisierung der vom vorliegenden Bericht nicht vollständig behandelten Normalformen, kein Register von Modellen, die den kompletten Matching-/L2-Test tatsächlich bestanden hätten. In den restlichen Normalformen gelten beim weiteren Test die gemeinsamen AH-, BAH- und L2-Listen. Die jeweiligen acht/neun festen Präfixe sind nicht zueinander disjunkt; ich gewichte sie nicht zur globalen Bogenanzahl. Keine der getesteten vollständigen Kappenwahlen hat alle Tests bestanden.

[N] **Konkreter scheinbarer Überlebender reiner linearer Listen, direkt geprüft:** H=(1,3), Baerblock

```
6:0 9:0 12:13 21:35 28:28 44:9 47:21
4:38 14:11 22:39 27:29 29:28 34:6 35:20
```

Für die sechs Richtungen 39,15,7,17,2,5 sind die Listengrößen 2,5,3,5,4,6. Der reine Astra-Test hat über ein geometrisch mögliches Ankerpaar einen Parameter. Aber die unabhängige physische Vollaufzählung `audit.py` liefert genau eine dreierschnittfreie Sechserwahl und **keine** linear konsistente vollständige Wahl. Hier wechseln die Offsets zwischen Paarlisten, genau wie die Relaxation es erlaubt. Der Split-Test streicht den Parameter ebenfalls. Für alle 34 gewöhnlichen Richtungen des Baerblocks leert eine einzige gleichzeitige Runde der direkten Paar-AC eine Domäne (74 Löschungen). Anfangs existiert sogar für jede gewählte Baer-Linie ein isoliertes Hall-Matching, wie die unabhängige Punktmengenrechnung feststellt. Die Konfiguration ist also keine Bogenform; Matching an einzelnen Linien allein genügt nicht. Das ist kein globaler Überlebender aller Tests und kein Gegenbeispiel zu Z₂.

**Grenze / Abbruch:** Die neue lineare Prüfung setzt einen vollständigen 14er-Baerblock voraus; der alte Suchbaum hatte schon bei b=8 rund 741 Millionen 4+4-Präfixe, b=10 mehr als 2·10¹¹. Die 9 Achterpräfixe hier sind bewusst vollständig gerechnete *einzelne* Normalform-Teilbäume, keine Abdeckung dieser Gesamtheit. Das neue BAH verschiebt den entscheidenden Filter auf b=11/12; es gibt aber bisher keine uniforme Aussage, dass alle denkbaren solchen Präfixe bereits dort sterben, die ohne deren große Eingangsaufzählung tragfähig wäre. So wäre auch ein gewöhnlicher Volllauf über alle nichtebenen ersten Kappen (2.726.010 Normalformen bei sieben Sichtbaren) mal alle zweiten Offsets unverhältnismäßig. Deswegen keine behauptete vollständige Entscheidung des Typs. Besonders aussichtsreich wäre jetzt ein geometrischer Satz, der die beobachtete Hall- oder k-Anker-Unverträglichkeit für *jede* nichtebene erste Kappe direkt erzwingt; nur den Parameter-Test von Astra weiter zu beschleunigen beseitigt das erste Aufzählungsproblem nicht.

## 7. Reproduktion

Quelltexte im ZIP: `listtest.cpp` neue F₄₉-Listenschnittsuche, Matchingsupport und BAH; `search.cpp`, `count.cpp` aus dem früheren 350-Prüfer als reproduzierbarer Grundbaukasten; `rawinput.cpp` unabhängiger Eingangszähler; `audit.py` unabhängige physische Orbits, Ebenennormformen, Sechser-Gaußprüfung und direkter AC-Zeuge; `summarize_new.py` überprüft alle Rohzählvergleiche und die Vollständigkeit des Planar-Eingangs. Alle Rechnungen exakt, C++17 und Python 3, ohne Solver und ohne Netz. `run.sh` mit POSIX-sh, SHA256SUMS, Parameter JOBS für unabhängige Markierungsjobs; `QUICK=1` wiederholt kleine vollständige und positive/negative Kontrollen, **nicht** die 140 großen Präfixjobs. Standardlauf vergleicht alle vollständigen Referenzen einschließlich Suchstufen, ohne Zeitstempel in den Ausgaben. `PYTHONSAFEPATH=1` unterstützt. Die vollständige Suche und Referenzausgaben wurden in den dokumentierten Einzelaufrufen erzeugt; der POSIX-Quicklauf `QUICK=1 PYTHONSAFEPATH=1 sh run.sh` verglich alle sechs Ausgaben identisch (Code 0); der vollständige Standardlauf wurde nicht ein zweites Mal am Stück wiederholt.
