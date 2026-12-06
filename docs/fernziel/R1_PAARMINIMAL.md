# R1-PAARMINIMAL – Übersteht G4 das Zusammenlegen von Zeilen?

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude · **Status C**, ein Durchgang, keine Selbstabnahme.

## 0. Ergebnis und Quellenstand

**Ergebnis:** Das G4-Ersetzungslemma schützt private Tripel gegen Löschen, aber nicht gegen Zusammenlegen. Im unmittelbar nach G4 vorliegenden Array sind **alle** Ersatzpaare kompatibel, unabhängig vom Schnitt ihrer Dreiermengen. Es gibt sogar auf der unendlichen echten U2a-Fusionsfamilie einen vollständigen Reduktionsweg zu paarminimalen Arrays, bei dem das gesamte zweite Moment relativ zu `T(d')²` gegen null geht. Für unverändert überlebende Ersatzwörter gibt es zusätzlich eine reihenfolgeunabhängige Schranke. Das reicht nicht zum Ausschluss von konzentrierter Masse in veränderten Nachfahren oder zum Gegenbeweis gegen globales (G) in der paarminimalen Klasse. Diese Frage und die globale gewichtete Form Z'_θ bleiben offen (D).

**Rechnung:** q=7, v=5, alle zehn Ersatzwörter zunächst privat. Zwei feste Greedy-Reihenfolgen ergeben beide N=486, d=143, aber verschiedene zweite Momente. Jeweils bleibt nur 1/324 der gezielt erzeugten Masse in den Zellen außerhalb V. Vollständige Endprüfung aller 117855 Paare pro Ergebnis über kritische Tripel bestanden.

Nur lesend: `Justus42/covering-arrays-theory`, `main @ 140097c03e25e73382272af249cfc5e2ce18cae5` ([Merge PR #169](https://github.com/Justus42/covering-arrays-theory/commit/140097c03e25e73382272af249cfc5e2ce18cae5)). Gelesen, alle Dateien unter `docs/fernziel/`:

- [R1_G_PRIVATE_TRIPEL.md](https://github.com/Justus42/covering-arrays-theory/blob/140097c03e25e73382272af249cfc5e2ce18cae5/docs/fernziel/R1_G_PRIVATE_TRIPEL.md#L46-L125), G3–G5, Kontext G6; Blob `04b8260b959ff6ac73fa03938c40b8b96a5d3925`.
- [R1_G_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/140097c03e25e73382272af249cfc5e2ce18cae5/docs/fernziel/R1_G_GEGENLESE_CLAUDE.md), vollständig; Blob `774e6daf4c845e1de4ba43e187bcd8ae4486d679`.
- [GEGENLESE_R1G_GLOBAL_CHATGPT.md](https://github.com/Justus42/covering-arrays-theory/blob/140097c03e25e73382272af249cfc5e2ce18cae5/docs/fernziel/GEGENLESE_R1G_GLOBAL_CHATGPT.md), vollständig; Blob `5857371baaf48d0bfa84c5b095c0c6d3d22104ce`.
- [R1_OBEN.md](https://github.com/Justus42/covering-arrays-theory/blob/140097c03e25e73382272af249cfc5e2ce18cae5/docs/fernziel/R1_OBEN.md#L104-L134), U2a und unmittelbar anschließendes U2b; Blob `e021a207078a3942f4f9a0fd2e0ba2eb4396470b`.
- [FERNZIEL.md](https://github.com/Justus42/covering-arrays-theory/blob/140097c03e25e73382272af249cfc5e2ce18cae5/docs/fernziel/FERNZIEL.md#L22-L40), R1, insbesondere Methodengrenze Streuung; Blob `9806f56b6925ba8dd1a6815913b6b9bc74992958`.

Der Anlass ca-tools #181 ist aus dem Auftrag übernommen; geprüft wird genau die dort im Auftrag definierte mathematische Paarreduktion, nicht die konkrete Fremdimplementierung. Keine externe Neuheitsrecherche. F1a (P ≥ μ, exakt) wird als bereits abgenommener Eingang aus der globalen Gegenlese übernommen, nicht F1c außerhalb seines Regimes.

**Belegarten:** B = bereits abgenommene Eingänge; Herleitung C = neue hier ausgeschriebene Argumentation; Rechnung = ausgeführter Python-Lauf; D = offene Reichweite. Keine Änderung der Tafel oder des Repo.

## 1. Exakte Paarbedingung (Herleitung C)

Schreibe `n_J(u)` für die Zeilenanzahl in der Dreierzelle, `m_J(u)=n_J(u)-1`, `T=binom(k,3)`. Zeilen vor Minimalisierung sind indiziert, gegebenenfalls mit Vielfachheiten. Für eine Zeile a definiere die Menge ihrer privat erzwungenen Koordinaten

$$S_A(a)=\bigcup_{J:\,n_J(a|_J)=1}J.$$

Für zwei verschiedene Zeilenindizes a,b lautet die **notwendige und hinreichende** Paarbedingung

$$\boxed{a_i=b_i\quad\text{für alle }i\in S_A(a)\cap S_A(b).}\tag{PM1}$$

Begründung: Eine kritische Zelle des Paares ist entweder eine nur von a bzw. b belegte Zelle (Belegung 1), oder eine von beiden belegte Zelle mit Belegung genau 2. Die ersten beiden Arten erzwingen die jeweiligen Werte auf `S_A(a)` bzw. `S_A(b)`. Die dritte Art erzwingt nur Werte an Koordinaten, an denen a und b ohnehin übereinstimmen. Sie kann daher keinen weiteren Widerspruch erzeugen. Falls (PM1) gilt, setze w auf `S_A(a)` gleich a, auf `S_A(b)` gleich b, und an allen gemeinsamen Koordinaten gleich dem gemeinsamen Wert. Die Vorgaben sind konsistent; alle anderen Koordinaten sind frei. Dann trifft w alle kritischen Zellen. Umgekehrt müssen die beiden privaten Vorgaben an jeder gemeinsamen erzwungenen Koordinate gleichzeitig erfüllt werden. Dies beweist (PM1), ohne eine Suche in `Q^k`.

Ein Array ist also paarminimal genau dann, wenn `S_A(a)` für jede Zeile nichtleer ist und für jedes Paar a,b wenigstens eine Koordinate im Schnitt der beiden S-Mengen verschiedene Werte trägt. Dies berücksichtigt ausdrücklich auch die gemeinsam kritischen Zellen. Bei zeilenminimalen Arrays sind doppelte Wörter ausgeschlossen; die Multimengenversion erlaubt auch die Zwischenzustände.

### 1.1 Ersatzpaare im unmittelbaren G4-Array (Herleitung C)

Sei A0 der Ausgangsbestand, r die ersetzte Zeile, V die v-elementige Spaltenmenge, L=binom(v,3), E die L Ersatzwörter `w^I`. Setze `B=(A0 ohne r) + E`. Es bleiben zunächst alle alten Zeilen außer r erhalten. Jedes Tripel, das nicht `r|_J` ist, wird von wenigstens einer alten Zeile getroffen. Jede private Zelle eines Ersatzworts muss also `r|_J` sein. Für `h=|J∩V|≤2` wird diese Zelle von mindestens `binom(v-h,3-h)≥2` Ersatzwörtern getroffen. Bei h=3 gibt es genau ein Ersatzwort mit `r|_J`, nämlich `w^J`. Also exakt:

$$S_B(w^I)=\begin{cases}I,&n^{A_0}_I(r|_I)=1,\\\varnothing,&\text{sonst}.\end{cases}\tag{PM2}$$

Zwei private Ersatzwörter stimmen auf `I∩I'` überein (Wert r). Mithin ist nach PM1 jedes Paar kompatibel. Noch direkter: Das Wort r selbst trifft jede möglicherweise durch Entfernen der beiden Ersatzwörter verlorene Zelle, weil keine andere Zelle ausschließlich von Ersatzwörtern getroffen wird.

| `|I∩I'|` | Abweichungspositionen | Im vollständigen B zusammenlegbar? |
|---:|---|---|
| 0 | 6 | ja, sofern v≥6 |
| 1 | 4 | ja, sofern v≥5 |
| 2 | 2 | ja |

Die privaten Tripel I und I' werden nicht verloren; ein Wort kann sie **gleichzeitig** erben, indem es auf `I∪I'` den Wert r annimmt. Genau dies ist der Unterschied zur reinen Löschminimalisierung in G4.

### 1.2 Alte Zeile und Ersatzwort (Herleitung C)

Für eine alte Zeile a und ein Ersatzwort `w^I` ist (PM1) im vollständigen B äquivalent zu

- falls I ursprünglich privat für r war: `a_i=r_i` für alle `i∈S_B(a)∩I`;
- falls I nicht ursprünglich privat war: keine Konfliktbedingung (das Ersatzwort ist bereits löschbar).

Dies ist ein exakter Test am tatsächlich vorliegenden B, nicht am alten A0. `S_B(a)` muss nach der G4-Operation aus den neuen Zellzahlen gebildet werden. Es ist möglich, dass ein privates I ein gemischtes Paar blockiert, aber dies geschieht nur, wenn auf wenigstens einer Koordinate dieses I auch die alte Zeile einen **privat erzwungenen** abweichenden Wert besitzt. Die Übereinstimmung auf I allein bzw. die Distanz der beiden Wörter allein ist nicht das Kriterium.

### 1.3 Nach weiteren Löschungen und Zusammenlegungen (Herleitung C)

PM1 bleibt unverändert notwendig und hinreichend. PM2 hingegen ist nur eine Beschreibung des vollständigen B. Werden alte Zeilen gelöscht oder verändert, können vormals nichtprivate b-haltige Zellen privat werden; frühere private Zellen können durch ein neues Wort zusätzliche Zeugen erhalten. Bei zwei unveränderten Ersatzwörtern ist die exakte Konfliktmenge

$$ (I\triangle I')\cap S_A(w^I)\cap S_A(w^{I'}).$$

Sie muss leer sein. Für gemischte Paare ist es entsprechend `S_A(a)∩S_A(w^I)∩{i:a_i≠w^I_i}`. Nur die Größe von `I∩I'` reicht nach Änderungen des Bestands nicht aus. Insbesondere wäre es falsch, PM2 ohne Neuberechnung der privaten Zellen in jeden späteren Schritt zu übernehmen.

## 2. Was von der schweren Masse bleibt (Herleitung C)

### 2.1 Ein unbedingter vollständiger Abbauweg auf der Fusionsfamilie

Bereits in B darf man zwei Ersatzwörter durch r ersetzen (PM2 bzw. direkte kritische-Zellen-Prüfung). Danach enthält der Bestand das gesamte A0 wieder. Alle übrigen Ersatzwörter können einzeln gelöscht werden. Falls r durch zusätzliche Kopien bereits vorhanden gewesen sein sollte, genügt es, den Bestand mit der ursprünglichen Zeilenmultiplizität wiederherzustellen. Dies ist ein legaler Reduktionsweg, kein Rückgriff auf ein hypothetisches kleines Array. Er setzt nicht voraus, dass erst alle möglichen Einzelstreichungen durchgeführt werden; solche Priorität verlangt die Definition der Paarminimalität nicht. Die konkrete Greedy-Rechnung in §4 priorisiert dagegen Einzelstreichungen.

Um nicht bei einem möglicherweise noch reduzierbaren A0 zu enden, betrachten wir genau U2a: `Q=2^h=q+1`, q=2^h−1, k=Q+1. Ausgangs-OA: alle Polynome f(X)=aX²+bX+c über GF(Q), die Q Auswertungsspalten und die Spalte a. Fusion 0 und 1, alle anderen Symbole einzeln; aus den beiden Nullwortpolynomen 0 und 1 zunächst eine Kopie löschen. Nach Rückbau von G4 ist dieser Bestand A0 wieder da, mit N=Q³−1 und d=3q²+3q. Lösche nun auch die verbliebene Nullwortzeile. Das ist zulässig: Auf jeder Dreierprojektion besitzt die Nullzelle im ursprünglichen fusionierten OA genau 2³=8 Quellzeilen (OA-Index 1 und zwei Urbilder je Symbol). Die beiden gelöschten Zeilen sind darunter, es bleiben sechs Zeugen. Alle anderen Zellen bleiben unverändert.

**Paarminimalität des verbleibenden Bestands F für Q≥16:** Jede nichtkonstante Quellpolynomzeile besitzt höchstens vier Auswertungspositionen mit f(x)∈{0,1}, da f(X)=0 und f(X)=1 jeweils höchstens zwei Lösungen haben. Eine konstante Zeile außer 0,1 besitzt gar keine solchen Positionen. Damit besitzt jede verbleibende Zeile mindestens Q−4 Auswertungsspalten mit nicht fusioniertem Einzelursprung. Jede Dreiermenge aus diesen Spalten liefert ein privates Tripel, denn das ursprüngliche OA hat Index 1 und alle drei Zielwerte haben nur je ein Urbild. Also ist jede dieser mindestens Q−4 Auswertungspositionen privat erzwungen (mindestens drei stehen zur Verfügung). Das zeigt insbesondere Zeilenminimalität.

Zwei verschiedene verbleibende Quellpolynome haben mindestens Q−8 gemeinsam nicht fusionierte Auswertungspositionen. Für Q≥16 sind das mehr als zwei. Zwei verschiedene Polynome vom Grad höchstens zwei können an höchstens zwei Stellen übereinstimmen. Daher gibt es auf mindestens einer der gemeinsam nicht fusionierten, für beide privat erzwungenen Koordinaten verschiedene Werte (Fusion ist dort injektiv). PM1 verbietet das Zusammenlegen. Auch eine mögliche Gleichheit zweier fusionierter Wörter ist damit ausgeschlossen. Somit ist F tatsächlich paarminimal, nicht nur bezüglich einer fest vorgegebenen Liste von Paaren.

Der Reduktionsweg kann auf jeden G4-Bestand aus diesem A0 mit zulässigem v angewendet werden, insbesondere auf die asymptotische Wahl aus der globalen Gegenlese. Für seinen Endbestand gilt exakt

$$N_F=(q+1)^3-2,\qquad d_F=3q^2+3q-1.$$

Jede Dreierzelle hat höchstens acht Zeugen, da jede Zielzuordnung höchstens acht Quelltripel hat und das OA Index 1 besitzt. Folglich `0≤m_J(u)≤7`, und wegen `Σ_u m_J(u)=d_F` je J gilt

$$\boxed{M_F:=\sum_{J,u}m_J(u)^2\le7T d_F=o(Td_F^2).}\tag{PM3}$$

Auf den speziell von G4 belasteten Zellen `r|_J`, `J⊂[k]∖V`, ist der Beitrag sogar höchstens `49 binom(k-v,3)` statt der G4-Garantie `binom(k-v,3)(g-1)^2`, mit g→∞. Daher bleibt entlang dieses Weges ein verschwindender Anteil dieser G4-Masse. Der Beleg verwendet echte Fusionsarrays für alle h≥4; keine asymptotische Schlussfolgerung aus q=7. Insbesondere ist eine **reihenfolgeunabhängige** positive konstante Untergarantie wie G4 nach Paarminimalisierung falsch. PM3 ist ausdrücklich **ein** vollständiger Reduktionsweg und keine universelle obere Abschätzung für alle erreichbaren Endbestände.

### 2.2 Reihenfolgeunabhängige Teilaussage: unveränderte Ersatzwörter

Sei A* irgendein paarminimaler Endbestand und `F0` die Familie der I⊂V, |I|=3, für die das ursprüngliche `w^I` unverändert in A* vorhanden ist (unabhängig von Herkunft oder Historie). Für ein Paar P⊂V setze `c(P)=#{I∈F0:P⊂I}`. Dann gilt

$$\boxed{|F_0|\le 4\binom v2+1.}\tag{PM4}$$

Begründung: Nenne ein I gut, wenn `w^I` keine private Koordinate in `V∖I` hat. Zwei gute Ersatzwörter sind kompatibel, weil sie sich nur auf `I△I'` unterscheiden und dort jeweils eine der beiden Zeilen keinen privat erzwungenen Wert hat. Es gibt daher in einem paarminimalen Bestand höchstens ein gutes I.

Für ein nicht gutes I existiert ein privates Tripel J mit mindestens einer b-Position aus `V∖I`. Setze `R=J∩I`, `B_0=J∩(V∖I)`, wobei `|R|≤2`, `1≤|B_0|≤3`. Wähle eine Zweiermenge P⊂I, die R enthält. Jedes I'∈F0 mit P⊂I' und `I'∩B_0=∅` liefert auf J dieselbe Zuordnung wie I: alle r-Positionen in V sind enthalten, alle b-Positionen ausgeschlossen, alle Außenpositionen stimmen ohnehin überein. Unter den c(P) Dreiermengen mit P können höchstens |B_0| wegen einer B_0-Position ausgeschlossen werden (jede solche Dreiermenge ist P plus genau eine Koordinate). Da J privat ist, folgt `c(P)≤|B_0|+1≤4`. Jedes nicht gute I enthält also wenigstens ein Paar mit Grad höchstens vier. Summation über die höchstens binom(v,2) Paare liefert höchstens `4 binom(v,2)` nicht gute I. Mit dem höchstens einen guten I ergibt sich PM4.

Für die G5-Wahl `v=Θ(d^{1/3})` mit d→∞ ist die Zahl unveränderter Ersatzwörter also `O(v²)=o(d)`. Ihre reine quadratische Masse (nur die Beiträge dieser Wörter untereinander, ohne Altzeilen oder veränderte Nachfahren) auf den Zellen außerhalb V ist höchstens `binom(k-v,3)·O(v^4)=o(Td²)`. Diese letzte Normierung benutzt **den Ausgangsüberschuss d**, nicht ungeprüft den Endüberschuss d'. PM4 kontrolliert weder veränderte Wörter, deren r-Stützmenge in V nicht mehr Größe drei hat, noch neue schwere Zellen an anderen Zuordnungen. Eine Schranke für das gesamte Endmoment folgt daraus nicht. Ebenso wenig folgt ohne weitere Abrechnung d'≍d für beliebige Reduktionswege.

## 3. Konsequenz für globales (G), Z'_θ und Abbruch (D)

- **Zeilenminimalität:** Der globale Gegenbefund aus GEGENLESE-R1G-GLOBAL bleibt B, unverändert. Er darf nicht als paarminimaler Gegenbefund ausgegeben werden.
- **Paarminimalität:** Der unmittelbar konstruierte G4-Bestand hat zahlreiche kompatible Paare. Ein legaler vollständiger Abbau auf der echten Fusionsfamilie führt zu PM3. Auch die Zahl unveränderter Ersatzwörter ist in jedem paarminimalen Endbestand durch PM4 beschränkt. Aber es fehlt eine Abrechnung für veränderte Nachfahren von Ersatzwörtern und gemischten Paaren: Neue Wörter können gleichzeitig private Tripel verschiedener Vorfahren erben, und andere private Zellen können entstehen oder verschwinden. Ohne Kontrolle aller dieser Änderungen und von d' lässt sich weder ein paarminimaler Gegenzeuge mit ausreichend großem Moment noch eine universelle Streuungsabschätzung für paarminimale Arrays aus G4 folgern.
- **Exakte offene Frage:** Für festes θ>0 und C>0 (insbesondere den in R1 relevanten Bereich θ>4/5) ist offen, ob eine echte Folge paarminimaler R1-Arrays mit `M/(T d'^2/q^θ)` unbeschränkt durch G4 und weitere Paarreduktionen erzeugt werden kann, bzw. ob eine universelle obere Schranke für diese Klasse gilt. Der Nachweis eines verschwindenden normierten Moments M/(T d'^2) entlang eines Weges schließt eine Verletzung eines stärkeren q^{-θ}-Ziels nicht logisch aus. Die exakte F1a `P≥M/(Td')` liefert die Implikation eines Momentengegenbeispiels auf Z'_θ; sie erlaubt nicht die Umkehrung von PM3 zu einer oberen P-Schranke. Die getrimmte Form G6 und Kardinalitätsoptimalität bleiben ebenfalls offen.

**Abbruch:** Ein Durchgang. Keine Exponentenjagd, keine weitere Konstruktionssuche. Tafelzeile „Methodengrenze, Streuung“ nicht ändern; bei späterer Abnahme können PM1/PM3/PM4 als getrennte methodische Befunde ergänzt werden, nicht als universeller Satz über paarminimale Arrays. R1-Untergrenze unverändert. Der Kleinregime-Äquivalenztest wird nicht verwendet.

## 4. Endliche Kontrolle (Rechnung)

GF(8)=GF(2)[X]/(X³+X+1), Körperlabels 0,…,7; Polynome (a,b,c) in lexikographischer Reihenfolge. U2a-Fusion mit genau einer entfernten Nullwortkopie. Wahl v=5 (eine der zwei freigegebenen Optionen), r mit minimaler Zahl nichtprivater Tripel, bei Gleichstand erster Index. V maximiert g unter allen Fünfermengen, erster lexikographischer Maximierer. Ersatzsymbol b_i=(r_i+1) mod q. Keine externe Eingabedatei: das Array wird im ausgeführten Code konstruiert.

Die Rechenprüfung zählt jede der T=84 Projektionen vollständig. Der Zeilenindex 139 (0-basiert) besitzt R=0, V=(0,1,2,3,4), L=g=10. Alle 45 Ersatzpaare sind kompatibel (30 mit Schnittgröße 2, 15 mit Schnittgröße 1). 250 von 5100 gemischten Paaren sind im Rohbestand kompatibel. Die Rechnungen starten jeweils vom selben G4-Rohbestand; die zweite feste Reihenfolge ist eine Sensitivitätskontrolle, keine Suche nach einem besten Endarray.

Definiere `H_out=Σ_{J⊂[k]∖V, |J|=3}(n_J(r|_J)−1)^2`. Es sind vier Außentripel, r war an allen privat; deshalb H_out=0 im Fusionsarray und H_out=4·9²=324 nach G4. Dies ist genau die in G4 erzeugte schwere Masse, nicht die Summe über sämtliche Zellen der Außenprojektionen.

| Zustand | N | d | M=Σm² | H_out | M/(T d²) | Anteil H_out/G4 | Zusammenlegungen | einzelne Streichungen |
|---|---:|---:|---:|---:|---|---|---:|---:|
| Fusion | 511 | 168 | 25704 | 0 | 17/1568 | – | – | – |
| G4 roh | 520 | 177 | 28790 | 324 | 14395/1315818 | 1 | 0 | 0 |
| Ersatzwörter zuerst | 486 | 143 | 17060 | 1 | 4265/429429 | 1/324 | 26 | 8 |
| Altzeilen zuerst | 486 | 143 | 17026 | 1 | 8513/858858 | 1/324 | 28 | 6 |

Reihenfolge: Nach jeder Änderung zunächst erste löschbare Zeile (kein privates Tripel); andernfalls erstes kompatibles Paar in lexikographischer Indexreihenfolge. Neue Zeile wird an der ersten Position eingefügt und die zweite gelöscht. Wahl auf freien Positionen: Wert der ersten Zeile; auf privat erzwungenen Positionen der zweiten deren Wert. Gemeinsame Werte bleiben stets erhalten. Kein Durchsuchen von Q^k. Die Endprüfung wiederholt die direkte kritische-Tripel-Prüfung unabhängig vom Maskentest für jedes einzelne der 117855 Paare pro Ergebnis; jede Projektion ist vollständig abgedeckt, keine Zeile ist löschbar. Verschiedene Endhashes und Momente zeigen, dass diese zwei konkreten Reihenfolgen nicht zum gleichen Array führen; keine Behauptung über alle Reihenfolgen oder CAN-Optimalität. Die geringe verbleibende Masse ist ausschließlich ein Befund an diesen zwei kleinen Instanzen.

SHA-256 des kanonisch ausgerollten Fusionsarrays (eine Zeile pro Wort, Ziffern mit Leerzeichen, LF): `fb54c2ae748c14e56296908a2ad9ca7410c0478dadc8ce90e954b33c300b4789`.

**SHA-256 der vollständigen Rohausgabe (UTF-8, LF, abschließender Zeilenumbruch):** `f53bfd8838588730a4aa6a38da2f0ffbe25dc501280a78666535229b5f05e6af`.

## 5. Prüfliste für Claude

1. PM1: genau drei Arten kritischer Zellen; prüfen, dass gemeinsam kritische Zellen mit Belegung zwei keine neuen Konflikte verursachen und dass die konstruierten Werte alle diese Zellen treffen.
2. PM2: im vollständigen G4-Bestand müssen nicht-r-Zellen noch alte Zeugen haben; für h≤2 ist die Anzahl der r-passenden Ersatzwörter mindestens zwei. Nicht auf spätere Bestände übertragen. Exakte gemischte Paarbedingung prüfen.
3. PM3: Wiederherstellung A0 mittels einer zulässigen Paarreduktion und anschließenden Löschungen; danach zweite Nullwortzeile löschen. Überprüfe Paarminimalität mittels mindestens Q−4 nicht fusionierten Auswertungen je Polynom und mehr als zwei gemeinsamen solchen Positionen für Q≥16; keine Anwendung der Behauptung für q=7. Prüfe Obergrenze von acht Quelltripeln je Zelle und die Normierung mit d_F.
4. PM4: private b-haltige Zelle, Wahl P mit R⊂P⊂I, höchstens |B_0| ausgeschlossene Dreiermengen pro P; mindestens zwei Treffer würden Privatheit verletzen. Nur unveränderte Ersatzwörter, keine Aussage über deren veränderte Nachfahren. Ausgangs- und Endüberschuss auseinanderhalten.
5. Reproduziere den Code samt Ausgabe und Hash. Insbesondere 45 Ersatzpaare, 250 gemischte Paare, je 117855 direkt geprüfte Endpaare, N=486 und H_out=1 für beide Reihenfolgen. Kein q=7-Wert als asymptotischen Beleg ausgeben.
6. Reichweite: PM3 widerlegt eine universelle G4-Untergarantie nach beliebiger Paarminimalisierung, nicht (G) selbst in der neuen Klasse. Prüfe die offene Lücke aus §3 und die unveränderte R1-Tafelzeile.

## Anhang A – ausgeführter Python-Code

Aufruf: `python r1_paarminimal_run.py > r1_paarminimal_raw.txt` (Python-Standardbibliothek; keine Zufallszahlen). Die Datei mit dem Code ist hier vollständig enthalten.

```python
from itertools import product, combinations
from fractions import Fraction
from collections import Counter
from hashlib import sha256

q=7; Q=8; k=9; v=5
J=list(combinations(range(k),3)); T=len(J)

def mul(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&8: a^=0b1011 # X^3+X+1
    return z

def fuse(a): return max(0,a-1)
def fusion():
    raw=[tuple(fuse(c^mul(b,x)^mul(a,mul(x,x))) for x in range(Q))+(fuse(a),)
         for a,b,c in product(range(Q),repeat=3)]
    assert raw[0]==raw[1]==(0,)*k
    del raw[1] # exactly one duplicate from U2a
    assert len(raw)==511
    return raw

def codes(a): return tuple(a[i]*q*q+a[j]*q+a[l] for i,j,l in J)
def count(A):
    C=[[0]*(q**3) for _ in J]
    for a in A:
        for p,c in enumerate(codes(a)): C[p][c]+=1
    return C

def verify(A):
    C=count(A)
    assert all(min(c)>=1 and sum(c)==len(A) for c in C)
    return C

def mask(a,C):
    m=0
    for p,c in enumerate(codes(a)):
        if C[p][c]==1: m|=JM[p]
    return m
JM=[sum(1<<i for i in j) for j in J]

def diff(a,b): return sum(1<<i for i in range(k) if a[i]!=b[i])

def direct(a,b,C):
    # Full critical-triplet test, independent of private-mask criterion.
    demands={}
    for p,j in enumerate(J):
        x=tuple(a[i] for i in j); y=tuple(b[i] for i in j)
        for u in set((x,y)):
            c=u[0]*q*q+u[1]*q+u[2]
            if C[p][c] != int(x==u)+int(y==u): continue
            for i,s in zip(j,u):
                if i in demands and demands[i]!=s: return False
                demands[i]=s
    return True

def stats(label,A,r,V,base=None):
    C=verify(A); d=len(A)-q**3
    M=sum((x-1)**2 for row in C for x in row)
    rc=codes(r)
    H=sum((C[p][rc[p]]-1)**2 for p,j in enumerate(J) if not set(j)&V)
    print(label,'N',len(A),'d',d,'M',M,'H_out',H,
          'ratio_M',Fraction(M,T*d*d), 'H_out/G4', '-' if base is None else Fraction(H,base))
    return H

A=fusion(); C=verify(A)
R=[sum(C[p][c]!=1 for p,c in enumerate(codes(a))) for a in A]
ridx=min(range(len(A)),key=lambda i:(R[i],i)); r=A[ridx]; rc=codes(r)
VV=list(combinations(range(k),v))
Vt=max(VV,key=lambda V:sum(C[p][rc[p]]==1 for p,j in enumerate(J) if set(j)<=set(V)))
V=set(Vt); Is=list(combinations(Vt,3)); g=sum(C[J.index(I)][rc[J.index(I)]]==1 for I in Is)
b={i:(r[i]+1)%q for i in V}
E=[tuple(b[i] if i in V and i not in I else r[i] for i in range(k)) for I in Is]
old=A[:ridx]+A[ridx+1:]
B=old+E
print('q',q,'k',k,'T',T,'v',v,'ridx',ridx,'r',r,'R',R[ridx],'V',Vt,'L',len(E),'g',g)
print('source_sha256',sha256(''.join(' '.join(map(str,a))+'\n' for a in A).encode()).hexdigest())
H0=stats('Fusion',A,r,V); H1=stats('G4 raw',B,r,V)
C=verify(B)
print('initial replacement pair checks',Counter((len(set(Is[i])&set(Is[j])), direct(E[i],E[j],C)) for i,j in combinations(range(len(E)),2)))
print('initial mixed compatible',sum(direct(a,e,C) for a in old for e in E),'of',len(old)*len(E))

def reduce(order):
    A1=(E+old if order=='replacement-first' else old+E).copy()
    merges=deletes=0
    while True:
        C=verify(A1); masks=[mask(a,C) for a in A1]
        if 0 in masks:
            i=masks.index(0); del A1[i]; deletes+=1; continue
        hit=None
        for i,j in combinations(range(len(A1)),2):
            a,c=A1[i],A1[j]
            if not (diff(a,c)&masks[i]&masks[j]):
                hit=(i,j);break
        if hit is None: break
        i,j=hit; a,c=A1[i],A1[j]
        assert direct(a,c,C)
        # preserve all common coordinates; on other positions, b if forced,
        # otherwise a. Special case not needed; no search over Q^k.
        w=tuple(c[l] if (masks[j]>>l)&1 else a[l] for l in range(k))
        A1[i]=w; del A1[j]; merges+=1
        print(order,'merge',merges,'indices',i,j,'a',a,'b',c,'w',w)
    C=verify(A1); masks=[mask(a,C) for a in A1]
    assert all(masks) and len(set(A1))==len(A1)
    assert all(diff(A1[i],A1[j])&masks[i]&masks[j] for i,j in combinations(range(len(A1)),2))
    # Independent exhaustive pair verification by direct critical triplets.
    checks=0
    for a,b in combinations(A1,2):
        assert not direct(a,b,C);checks+=1
    H=stats(order+' final',A1,r,V,H1)
    print(order,'merges',merges,'deletes',deletes,'pairs_final_checked',checks,
          'G4_extra_retained',Fraction(H-H0,H1-H0),
          'sha256',sha256(''.join(' '.join(map(str,a))+'\n' for a in A1).encode()).hexdigest())

reduce('replacement-first')
reduce('old-first')

```

## Anhang B – vollständige Rohausgabe

```text
q 7 k 9 T 84 v 5 ridx 139 r (3, 6, 4, 5, 6, 3, 5, 4, 1) R 0 V (0, 1, 2, 3, 4) L 10 g 10
source_sha256 fb54c2ae748c14e56296908a2ad9ca7410c0478dadc8ce90e954b33c300b4789
Fusion N 511 d 168 M 25704 H_out 0 ratio_M 17/1568 H_out/G4 -
G4 raw N 520 d 177 M 28790 H_out 324 ratio_M 14395/1315818 H_out/G4 -
initial replacement pair checks Counter({(2, True): 30, (1, True): 15})
initial mixed compatible 250 of 5100
replacement-first merge 1 indices 0 1 a (3, 6, 4, 6, 0, 3, 5, 4, 1) b (3, 6, 5, 5, 0, 3, 5, 4, 1) w (3, 6, 4, 5, 0, 3, 5, 4, 1)
replacement-first merge 2 indices 0 1 a (3, 6, 4, 5, 0, 3, 5, 4, 1) b (3, 6, 5, 6, 6, 3, 5, 4, 1) w (3, 6, 4, 5, 6, 3, 5, 4, 1)
replacement-first merge 3 indices 7 154 a (0, 0, 1, 2, 3, 4, 5, 6, 0) b (3, 4, 0, 0, 3, 4, 0, 0, 1) w (3, 4, 1, 2, 3, 4, 5, 6, 1)
replacement-first merge 4 indices 8 154 a (0, 0, 2, 1, 4, 3, 6, 5, 0) b (4, 3, 0, 0, 4, 3, 0, 0, 1) w (4, 3, 2, 1, 4, 3, 6, 5, 1)
replacement-first merge 5 indices 9 151 a (1, 2, 0, 0, 5, 6, 3, 4, 0) b (0, 0, 3, 4, 0, 0, 3, 4, 1) w (1, 2, 3, 4, 5, 6, 3, 4, 1)
replacement-first merge 6 indices 10 150 a (2, 1, 0, 0, 6, 5, 4, 3, 0) b (0, 0, 4, 3, 0, 0, 4, 3, 1) w (2, 1, 4, 3, 6, 5, 4, 3, 1)
replacement-first merge 7 indices 11 291 a (3, 4, 5, 6, 0, 0, 1, 2, 0) b (0, 0, 5, 6, 5, 6, 0, 0, 3) w (3, 4, 5, 6, 5, 6, 1, 2, 3)
replacement-first merge 8 indices 12 290 a (4, 3, 6, 5, 0, 0, 2, 1, 0) b (0, 0, 6, 5, 6, 5, 0, 0, 3) w (4, 3, 6, 5, 6, 5, 2, 1, 3)
replacement-first merge 9 indices 13 294 a (5, 6, 3, 4, 1, 2, 0, 0, 0) b (5, 6, 0, 0, 0, 0, 5, 6, 3) w (5, 6, 3, 4, 1, 2, 5, 6, 3)
replacement-first merge 10 indices 14 294 a (6, 5, 4, 3, 2, 1, 0, 0, 0) b (6, 5, 0, 0, 0, 0, 6, 5, 3) w (6, 5, 4, 3, 2, 1, 6, 5, 3)
replacement-first merge 11 indices 23 107 a (0, 2, 5, 4, 6, 3, 0, 1, 0) b (3, 0, 0, 4, 0, 3, 4, 0, 0) w (3, 2, 5, 4, 6, 3, 4, 1, 0)
replacement-first merge 12 indices 24 107 a (0, 1, 6, 3, 5, 4, 0, 2, 0) b (4, 0, 0, 3, 0, 4, 3, 0, 0) w (4, 1, 6, 3, 5, 4, 3, 2, 0)
replacement-first merge 13 indices 25 104 a (1, 0, 3, 6, 4, 5, 2, 0, 0) b (0, 4, 3, 0, 4, 0, 0, 3, 0) w (1, 4, 3, 6, 4, 5, 2, 3, 0)
replacement-first merge 14 indices 26 103 a (2, 0, 4, 5, 3, 6, 1, 0, 0) b (0, 3, 4, 0, 3, 0, 0, 4, 0) w (2, 3, 4, 5, 3, 6, 1, 4, 0)
replacement-first merge 15 indices 27 151 a (3, 6, 1, 0, 2, 0, 4, 5, 0) b (0, 6, 0, 6, 0, 5, 0, 5, 1) w (3, 6, 1, 6, 2, 5, 4, 5, 1)
replacement-first merge 16 indices 29 155 a (5, 4, 0, 2, 0, 1, 6, 3, 0) b (5, 0, 5, 0, 6, 0, 6, 0, 1) w (5, 4, 5, 2, 6, 1, 6, 3, 1)
replacement-first merge 17 indices 39 121 a (0, 4, 0, 3, 1, 6, 2, 5, 0) b (5, 0, 6, 0, 0, 6, 0, 5, 0) w (5, 4, 6, 3, 1, 6, 2, 5, 0)
replacement-first merge 18 indices 40 121 a (0, 3, 0, 4, 2, 5, 1, 6, 0) b (6, 0, 5, 0, 0, 5, 0, 6, 0) w (6, 3, 5, 4, 2, 5, 1, 6, 0)
replacement-first merge 19 indices 41 116 a (1, 6, 2, 5, 0, 4, 0, 3, 0) b (0, 6, 0, 5, 5, 0, 6, 0, 0) w (1, 6, 2, 5, 5, 4, 6, 3, 0)
replacement-first merge 20 indices 42 115 a (2, 5, 1, 6, 0, 3, 0, 4, 0) b (0, 5, 0, 6, 6, 0, 5, 0, 0) w (2, 5, 1, 6, 6, 3, 5, 4, 0)
replacement-first merge 21 indices 56 90 a (0, 5, 3, 2, 0, 6, 4, 1, 0) b (2, 0, 0, 2, 1, 0, 0, 1, 0) w (2, 5, 3, 2, 1, 6, 4, 1, 0)
replacement-first merge 22 indices 57 89 a (1, 4, 6, 0, 2, 3, 5, 0, 0) b (1, 0, 0, 1, 2, 0, 0, 2, 0) w (1, 4, 6, 1, 2, 3, 5, 2, 0)
replacement-first merge 23 indices 59 88 a (3, 2, 0, 5, 4, 1, 0, 6, 0) b (0, 2, 2, 0, 0, 1, 1, 0, 0) w (3, 2, 2, 5, 4, 1, 1, 6, 0)
replacement-first merge 24 indices 62 87 a (6, 0, 1, 4, 5, 0, 2, 3, 0) b (0, 1, 1, 0, 0, 2, 2, 0, 0) w (6, 1, 1, 4, 5, 2, 2, 3, 0)
replacement-first merge 25 indices 416 418 a (0, 0, 0, 0, 2, 1, 2, 1, 5) b (1, 2, 1, 2, 0, 0, 0, 0, 5) w (1, 2, 1, 2, 2, 1, 2, 1, 5)
replacement-first merge 26 indices 417 418 a (0, 0, 0, 0, 1, 2, 1, 2, 5) b (2, 1, 2, 1, 0, 0, 0, 0, 5) w (2, 1, 2, 1, 1, 2, 1, 2, 5)
replacement-first final N 486 d 143 M 17060 H_out 1 ratio_M 4265/429429 H_out/G4 1/324
replacement-first merges 26 deletes 8 pairs_final_checked 117855 G4_extra_retained 1/324 sha256 4640ae86c1f56f561fefdcf3db8df38594a23da4f3697b9a1f9f316a4f0c576b
old-first merge 1 indices 6 153 a (0, 0, 1, 2, 3, 4, 5, 6, 0) b (3, 4, 0, 0, 3, 4, 0, 0, 1) w (3, 4, 1, 2, 3, 4, 5, 6, 1)
old-first merge 2 indices 7 153 a (0, 0, 2, 1, 4, 3, 6, 5, 0) b (4, 3, 0, 0, 4, 3, 0, 0, 1) w (4, 3, 2, 1, 4, 3, 6, 5, 1)
old-first merge 3 indices 8 150 a (1, 2, 0, 0, 5, 6, 3, 4, 0) b (0, 0, 3, 4, 0, 0, 3, 4, 1) w (1, 2, 3, 4, 5, 6, 3, 4, 1)
old-first merge 4 indices 9 149 a (2, 1, 0, 0, 6, 5, 4, 3, 0) b (0, 0, 4, 3, 0, 0, 4, 3, 1) w (2, 1, 4, 3, 6, 5, 4, 3, 1)
old-first merge 5 indices 10 290 a (3, 4, 5, 6, 0, 0, 1, 2, 0) b (0, 0, 5, 6, 5, 6, 0, 0, 3) w (3, 4, 5, 6, 5, 6, 1, 2, 3)
old-first merge 6 indices 11 289 a (4, 3, 6, 5, 0, 0, 2, 1, 0) b (0, 0, 6, 5, 6, 5, 0, 0, 3) w (4, 3, 6, 5, 6, 5, 2, 1, 3)
old-first merge 7 indices 12 293 a (5, 6, 3, 4, 1, 2, 0, 0, 0) b (5, 6, 0, 0, 0, 0, 5, 6, 3) w (5, 6, 3, 4, 1, 2, 5, 6, 3)
old-first merge 8 indices 13 293 a (6, 5, 4, 3, 2, 1, 0, 0, 0) b (6, 5, 0, 0, 0, 0, 6, 5, 3) w (6, 5, 4, 3, 2, 1, 6, 5, 3)
old-first merge 9 indices 22 106 a (0, 2, 5, 4, 6, 3, 0, 1, 0) b (3, 0, 0, 4, 0, 3, 4, 0, 0) w (3, 2, 5, 4, 6, 3, 4, 1, 0)
old-first merge 10 indices 23 106 a (0, 1, 6, 3, 5, 4, 0, 2, 0) b (4, 0, 0, 3, 0, 4, 3, 0, 0) w (4, 1, 6, 3, 5, 4, 3, 2, 0)
old-first merge 11 indices 24 103 a (1, 0, 3, 6, 4, 5, 2, 0, 0) b (0, 4, 3, 0, 4, 0, 0, 3, 0) w (1, 4, 3, 6, 4, 5, 2, 3, 0)
old-first merge 12 indices 25 102 a (2, 0, 4, 5, 3, 6, 1, 0, 0) b (0, 3, 4, 0, 3, 0, 0, 4, 0) w (2, 3, 4, 5, 3, 6, 1, 4, 0)
old-first merge 13 indices 26 150 a (3, 6, 1, 0, 2, 0, 4, 5, 0) b (0, 6, 0, 6, 0, 5, 0, 5, 1) w (3, 6, 1, 6, 2, 5, 4, 5, 1)
old-first merge 14 indices 28 154 a (5, 4, 0, 2, 0, 1, 6, 3, 0) b (5, 0, 5, 0, 6, 0, 6, 0, 1) w (5, 4, 5, 2, 6, 1, 6, 3, 1)
old-first merge 15 indices 38 120 a (0, 4, 0, 3, 1, 6, 2, 5, 0) b (5, 0, 6, 0, 0, 6, 0, 5, 0) w (5, 4, 6, 3, 1, 6, 2, 5, 0)
old-first merge 16 indices 39 120 a (0, 3, 0, 4, 2, 5, 1, 6, 0) b (6, 0, 5, 0, 0, 5, 0, 6, 0) w (6, 3, 5, 4, 2, 5, 1, 6, 0)
old-first merge 17 indices 40 115 a (1, 6, 2, 5, 0, 4, 0, 3, 0) b (0, 6, 0, 5, 5, 0, 6, 0, 0) w (1, 6, 2, 5, 5, 4, 6, 3, 0)
old-first merge 18 indices 41 114 a (2, 5, 1, 6, 0, 3, 0, 4, 0) b (0, 5, 0, 6, 6, 0, 5, 0, 0) w (2, 5, 1, 6, 6, 3, 5, 4, 0)
old-first merge 19 indices 42 491 a (3, 0, 4, 0, 5, 2, 6, 1, 0) b (3, 6, 4, 6, 0, 3, 5, 4, 1) w (3, 6, 4, 0, 5, 2, 6, 1, 0)
old-first merge 20 indices 42 491 a (3, 6, 4, 0, 5, 2, 6, 1, 0) b (3, 6, 5, 5, 0, 3, 5, 4, 1) w (3, 6, 4, 5, 5, 2, 6, 1, 0)
old-first merge 21 indices 55 89 a (0, 5, 3, 2, 0, 6, 4, 1, 0) b (2, 0, 0, 2, 1, 0, 0, 1, 0) w (2, 5, 3, 2, 1, 6, 4, 1, 0)
old-first merge 22 indices 56 88 a (1, 4, 6, 0, 2, 3, 5, 0, 0) b (1, 0, 0, 1, 2, 0, 0, 2, 0) w (1, 4, 6, 1, 2, 3, 5, 2, 0)
old-first merge 23 indices 58 87 a (3, 2, 0, 5, 4, 1, 0, 6, 0) b (0, 2, 2, 0, 0, 1, 1, 0, 0) w (3, 2, 2, 5, 4, 1, 1, 6, 0)
old-first merge 24 indices 61 86 a (6, 0, 1, 4, 5, 0, 2, 3, 0) b (0, 1, 1, 0, 0, 2, 2, 0, 0) w (6, 1, 1, 4, 5, 2, 2, 3, 0)
old-first merge 25 indices 415 417 a (0, 0, 0, 0, 2, 1, 2, 1, 5) b (1, 2, 1, 2, 0, 0, 0, 0, 5) w (1, 2, 1, 2, 2, 1, 2, 1, 5)
old-first merge 26 indices 416 417 a (0, 0, 0, 0, 1, 2, 1, 2, 5) b (2, 1, 2, 1, 0, 0, 0, 0, 5) w (2, 1, 2, 1, 1, 2, 1, 2, 5)
old-first merge 27 indices 485 486 a (3, 6, 5, 6, 6, 3, 5, 4, 1) b (3, 0, 4, 6, 6, 3, 5, 4, 1) w (3, 6, 4, 6, 6, 3, 5, 4, 1)
old-first merge 28 indices 485 486 a (3, 6, 4, 6, 6, 3, 5, 4, 1) b (3, 0, 5, 5, 6, 3, 5, 4, 1) w (3, 6, 4, 5, 6, 3, 5, 4, 1)
old-first final N 486 d 143 M 17026 H_out 1 ratio_M 8513/858858 H_out/G4 1/324
old-first merges 28 deletes 6 pairs_final_checked 117855 G4_extra_retained 1/324 sha256 a4bfbc548e0fac2a7d455edd14d999618b8aad55d6d297acee73657d688e1ddd
```
