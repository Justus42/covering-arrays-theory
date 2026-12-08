# R3-TQ-M4 (Auftrag E) – Vier-Schnitt-Realisierbarkeit des C-Kontos

**Arbeitsstand: Beweise und offene Restfälle zur unabhängigen Gegenlese; ein Durchgang, keine Statusänderung.**

**Ergebnis:** Teilfrage 1 ist **Ja** für jedes ungerade `q = 3r`, `r ≥ 3`. Die aktiven OOOO-Viererschnitte sind also keine Obstruktion. In Teilfrage 2 ist OAAA für hinreichend großes q vollständig realisierbar, auch mit sämtlichen 20 Ankern gleichzeitig. Dagegen scheitert OOOA für eine ausdrücklich zulässige Familie der in C frei wählbaren Funktionen `f` an einem Paritätswiderspruch. Für die in C beispielhaft angegebene Intervallfunktion ist OOOA bei q=9 unmöglich, aber die asymptotische Entscheidung bleibt offen; OOAA ist nur teilweise gelöst. Insbesondere keine allgemeine Ordnungsuntergrenze.

## 0. Lesebasis und Rahmen

**Status: Beweisgrundlage (dokumentierte Lesung).** Repo `Justus42/covering-arrays-theory`, Zweig `main`, Commit [`f340a8e8fd732933de3c27ec689caf6b5151afd5`](https://github.com/Justus42/covering-arrays-theory/commit/f340a8e8fd732933de3c27ec689caf6b5151afd5). Gelesen an diesem festen Commit unter `docs/fernziel/`:

- `AUFTRAG_R3_TQ_M4.md` vollständig (Blob `5ab448f5f75db297ec38d75d8b26685b88ad90f1`).
- `R3_TQ_ITERATION_CHATGPT.md` vollständig, insbesondere §§2–3 und §4 (Blob `1fa9c6374c9f8c4d91458ff32d997108de9e0690`).
- `R3_TQ_CD_ABNAHME_CLAUDE.md` (Einordnung C und M4).
- `R3_TQ_FLAECHENTREU_CHATGPT.md`, §1 und F1/F2 (Blob `dd64c95c69e0554b1207743eef4d21994deadf66`).

Keine Literaturrecherche, keine Repo-Änderung, keine Bearbeitung von F. Die Dateiaufrufe lieferten teilweise auch angrenzende Abschnitte; keine weiteren Repo-Dateien geöffnet. M4 wird exakt im Sinne des Auftrags verstanden: In jedem Viererschnitt müssen **nur die konkreten Flächenkennzahlen** durch eine eigene echte Menge realisiert werden, nicht die Punktmengen der ursprünglich gewählten P-, P₁-, 2.2- und P₃-Profile und nicht die konkrete Punktkopplung zwischen verschiedenen Viererschnitten. Eine zusätzliche Kopplung der Dreifachmomente der neuen Viererschnittmengen ist nicht Teil dieser Definition.

C legt die Häufigkeiten von f fest, nennt aber die Intervallfunktion nur als Beispiel. Die Wahl der Menge `A₂ = f⁻¹(2)` ist daher zu unterscheiden von einer fest vorgegebenen Intervallinstanz. Sie darf insbesondere nicht stillschweigend gewechselt werden, um eine negative Entscheidung über die Intervallinstanz vorzutäuschen. Die Zahlen q=9,15 sind lokale Prüfgrößen; das globale Konto mit 20 verschiedenen Ankern ist erst ab q≥21 definiert. Bei OAAA werden bei diesen Prüfgrößen ein bzw. zwei Anker gleichzeitig verwendet; die allgemeine Konstruktion deckt alle 20 für große q ab.

## 1. Teilfrage 1 – OOOO: Ja

### 1.1 Ternäre Außenschicht

**Status: Beweis.** Setze `q=3r` und identifiziere jedes Symbol mit einem Paar `(a,b) ∈ {0,1,2} × [r]`. Verwende die 18 Wörter

\[
R=\{(a_1,a_2,a_3,a_4):\text{genau zwei verschiedene Symbole, jedes genau zweimal}\}.
\]

Für beliebige zwei fixierte Positionen und beliebige zwei Werte auf diesen Positionen gibt es genau zwei Wörter in R. Sind die beiden Werte gleich a, so sind die beiden übrigen Werte gleich b, mit zwei Möglichkeiten für b≠a. Sind sie verschieden a,b, dann sind die übrigen Positionen mit a,b in einer der beiden Reihenfolgen zu belegen. Insbesondere unterscheiden sich die zwei Wörter in **beiden** übrigen Positionen.

Gesucht wird nun eine innere Menge `T ⊆ [r]^4` mit

\[
\ell=(3r+1)/2,
\qquad \#\{w\in T:w_i=x,w_j=y\}=\ell\quad(i\ne j),
\]

und voller Projektion auf jede Dreiermenge von Positionen. Dann ist `S = R × T` (koordinatenweises Produkt) die verlangte Menge: Nach Fixierung zweier q-Symbole bleiben genau zwei verschiedene Residuenwörter und je ℓ innere Wörter. Somit hat die Ebene `2ℓ=3r+1=q+1` Punkte. Jede der beiden freien Achsen erhält genau zwei verschiedene äußere Symbole und zu jedem alle r inneren Symbole (volle Dreierprojektion von T). Beide Projektionsgrößen sind 2r. Dies beweist sämtliche sechs Orientierungen und Lochfreiheit. Es gilt `|S|=18r²ℓ=q²(q+1)` und jeder Dreierschnitt hat `q(q+1)` Punkte, also `k=q²`.

**Status: Beweis (Korrektur eines ersten Ansatzes).** Zwei Nebenklassen eines ternären linearen OA(9,4,3,2) können nicht einfach als R verwendet werden: Dieses OA hat Minimalabstand 3; die neun Radius-1-Kugeln sind disjunkt und enthalten zusammen alle 81 Wörter. Jeder Nebenklassenvertreter stimmt daher in mindestens drei Positionen mit einem OA-Wort überein. Das oben verwendete R ist stattdessen die Menge aller Doppelpaare; keine Annahme der Translationsinvarianz oder einer Zerlegung in zwei OAs wird benötigt.

### 1.2 Innere Schicht: 3-adische Bewertung von r ungleich 1

**Status: Beweis.** Sei `r≥3` ungerade. Zunächst 3∤r oder 9|r. Schreibe `r=3^a s` mit `(s,6)=1`. Verwende als Alphabet den Ring `K=Z/sZ` für a=0, bzw. `K=F_(3^a) × Z/sZ` für a≥2 (triviale Faktoren weglassen). Es gibt ein Element c, so dass c, 1−c, 2−c Einheiten sind: im zyklischen Faktor c=3, im endlichen Körper irgendein Element außerhalb {0,1,2}. Außerdem ist 2 eine Einheit.

Die Menge

\[
H=\{(x,y,z,(1-c)x+(2-c)y+cz):x,y,z\in K\}
\]

hat auf jeder Dreierprojektion genau eine Hebung, da alle vier Koeffizienten der linearen Gleichung Einheiten sind. Auf jeder Zweierprojektion hat sie daher r Hebungen. Die Menge `J = {(x,y,x+y,x+2y)}` liegt in H und ist ein OA der Stärke 2 mit Index 1: Die Determinanten aller Zweierprojektionen sind Einheiten ±1 oder ±2. Für jedes `e∈K\{0}` ist die nur in der letzten Koordinate um e verschobene Menge J_e wieder ein solches OA, disjunkt von H. Verschiedene J_e sind disjunkt (erste zwei Koordinaten fixieren x,y).

Wähle (r+1)/2 verschiedene von null verschiedene e; dies ist für r≥3 möglich. Dann

\[
T=H\cup\bigcup_e J_e
\]

hat Paarindex `r+(r+1)/2=ℓ` und volle Dreierprojektionen. Die Wahl eines endlichen Körpers ist lediglich eine Alphabetkonstruktion; für q oder r selbst wird keine Primzahlpotenz vorausgesetzt.

### 1.3 Innere Schicht: r=3s, 3∤s

**Status: Beweis (endlicher Baustein plus allgemeines Produkt).** Auf drei Symbolen existiert eine Menge A₄ mit Paarindex 4, deren sämtliche Dreierfasern Größe 1 oder 2 haben. Die folgende vollständige Wortliste ist ein expliziter Zeuge; im Prüfcode werden sämtliche Paar- und Dreierprojektionen von A₄ und ihrem Komplement nachgezählt:

```
0001 0012 0020 0022 0100 0102 0111 0121 0200 0210 0211 0222
1000 1002 1011 1020 1101 1110 1112 1122 1201 1212 1220 1221
2002 2010 2011 2021 2101 2110 2120 2122 2200 2202 2212 2221
```

Das Komplement A₅ in `[3]^4` hat Paarindex 5 und ebenfalls volle Dreierprojektionen. Der Name A₄ hier bezeichnet nur diesen kleinen Hilfsbaustein, nicht eine frühere Projektstufe.

Auf dem Alphabet `Z/sZ` betrachte

\[
H_s=\{(x,y,z,-2x-y+3z)\}.
\]

Es ist eine Stärke-3-Menge mit Index 1 (2 und 3 sind invertierbar) und zerfällt disjunkt in s Stärke-2-OAs mit Index 1:

\[
J_d=\{(x,y,x+y+d,x+2y+3d):x,y\in\mathbb Z/s\mathbb Z\},\qquad d\in\mathbb Z/s\mathbb Z.
\]

Für s=1 gilt dieselbe Aussage mit der trivialen Einpunktmenge. Verwende als Alphabet der Größe r nun `{0,1,2} × Z/sZ`. Über jedes Wort b in H_s lege die Menge A₅ der ternären Koordinatentupel, wenn b zu einer ausgewählten der (s+1)/2 Klassen J_d gehört; andernfalls lege A₄ darüber. Für jedes festgelegte Paar innerer Symbole liegt je ein b-Wort in jeder Klasse J_d. Damit beträgt die Anzahl der Hebungen

\[
5(s+1)/2+4(s-1)/2=(9s+1)/2=(3r+1)/2.
\]

Für jedes festgelegte Tripel innerer Symbole gibt es genau eine Hebung der b-Koordinaten nach H_s; sowohl A₄ als auch A₅ haben volle Dreierprojektionen. Daher ist das geforderte T konstruiert. Zusammen mit §1.2 erfasst dies jedes ungerade r≥3, einschließlich aller 3-Potenzen.

**Status: Beweis.** Inaktive OOOO-Schnitte und alle sonstigen vollständig inaktiven Viererschnitte erhalten das einfache OA `{(x,y,x+y,x+2y)}` modulo q: jede 2-Ebene genau ein Punkt, alle Dreierschnittüberschüsse null. Die Konstruktion braucht q ungerade, wie im Auftrag vorausgesetzt.

**Teilfrage 1: Ja, für die gesamte verlangte Folge.**

## 2. Teilfrage 2 – Mischtypen

### 2.1 OOOA: exakte Reduktion und ein Paritätsausschluss

**Status: Beweis.** Seien x,y,w gewöhnlich, z besonders. Die zwei festen Sonderwerte seien derselbe Anker; andernfalls ist der Schnitt inaktiv. Normiere den freien Sonderanker auf z=0. Sei s die Summe der außerhalb festgehaltenen gewöhnlichen Koordinaten und `A₂=f⁻¹(2)` (Größe r+1). Alle aktiven OA-Flächen haben Größe 2, gewöhnliche Projektion 2 und Sonderprojektion 1 genau dann, wenn `s+x+y∈A₂` (entsprechend für die beiden anderen gewöhnlichen Paare).

Für z=0 müssen in jeder der drei Ebenenklassen q Ebenen der Größe q+1 und Projektionsgrößen 2r vorliegen. Für jedes z≠0 sind sämtliche Ebenen in jeder Klasse Singletons. Die Schnitte z≠0 sind also zwingend q-Punkt-Diagonalen (je jeder gewöhnliche Wert genau einmal).

Bei einem gewöhnlichen Paar mit `s+x+y∈A₂` liegen die zwei Punkte der OA-Fläche **beide** bei z=0: Sie müssen denselben z-Wert haben, aber bei z≠0 ist das Auftreten zweier Punkte schon durch die Singleton-Ebenen ausgeschlossen. Somit darf keine Nichtankerdiagonale ein solches gewöhnliches Paar enthalten. Das gilt gleichzeitig für alle drei Paare jeder Diagonale.

**Paritätslemma. Status: Beweis.** Ist `A₂` eine Menge, die eine vollständige Restklasse modulo 3 enthält, so ist kein aktiver OOOA-Schnitt realisierbar.

Beweis: Sei die enthaltene Restklasse c. Durch eine gleichzeitige Translation aller drei gewöhnlichen Koordinaten um h mit `s+2h≡c (mod 3)` lässt sich das Paarverbot auf `x+y≠0 (mod 3)` normieren. Es existiert h, weil 2 modulo 3 invertierbar ist. Eine Nichtankerdiagonale besteht aus q Tripeln. Jedes Tripel hat höchstens eine 0-Restklasse und kann nicht gleichzeitig einen Wert aus Klasse 1 und einen aus Klasse 2 enthalten. In einer Diagonale kommen über alle drei Koordinaten insgesamt genau 3r=q Vorkommen der 0-Restklasse vor. Deshalb hat **jedes** der q Tripel genau eine Nullrestklasse. Seine beiden anderen Restklassen sind beide 1 oder beide 2. Die Gesamtzahl der 1-Restklassen muss folglich gerade sein; tatsächlich beträgt sie 3r=q, ungerade. Widerspruch. Das Argument benötigt weder den inneren Aufbau von P noch den genauen Wert der großen OO-Projektionen, nur die angegebenen Singleton- und Sonderprojektionsbedingungen.

Folgerung: Für die in C zulässige Wahl

\[
 A_2=\{u:u\equiv0\pmod3\}\cup\{1\}
\]

und beliebige Aufteilung der restlichen Werte in r Null- und r−1 Einswerte von f, besteht das M3+-Gegenkonto aus C unverändert (die dortigen Beweise hängen nur von den Häufigkeiten von f ab), ist jedoch für jedes ungerade r≥3 nicht M4-realisierbar, sobald es einen aktiven OOOA-Schnitt enthält. Das ist bei C für jedes q≥21 der Fall. Der Ausschluss betrifft sogar eine einzige solche Diagonale. Er hängt ausdrücklich von der Wahl von A₂ ab; die Intervallinstanz von C enthält für r≥3 keine vollständige Restklasse modulo 3.

### 2.2 OOOA: Intervallinstanz und exakte offene Bedingung

**Status: Beweis (notwendige und hinreichende lokale Formulierung).** Durch gemeinsames Verschieben aller gewöhnlichen Werte (2 ist modulo q invertierbar) kann s auf 0 gesetzt werden. Schreibe `B₂=[q]\A₂`. Sei `P` eine Menge von gewöhnlichen Tripeln im Ankerschnitt, und `D_z` für z≠0 jeweils eine Diagonale, mit insgesamt q−1 solchen Diagonalen. Die folgenden Bedingungen sind äquivalent zur verlangten Realisierung:

1. In P besitzt jedes gewöhnliche Paar mit Summe in A₂ genau zwei Hebungen; jedes Paar mit Summe in B₂ null oder eine. Für jeden einzelnen fixierten gewöhnlichen Wert hat P q+1 Punkte (daraus folgen 2r Projektionswerte in jeder der beiden anderen Richtungen).
2. Jede D_z vermeidet alle Paare mit Summe in A₂. Für jedes gewöhnliche Paar mit Summe in B₂ ist die Gesamtzahl seiner Hebungen in P und allen D_z genau zwei. Die gewöhnlichen dritten Werte dieser zwei Hebungen müssen verschieden sein.
3. Jede D_z hat in jeder gewöhnlichen Koordinate alle q Werte genau einmal.

Notwendigkeit folgt aus den Flächenkennzahlen. Für Hinreichendheit: OO-Ebenen sind die Ankerebenen aus (1) bzw. Singletons aus (3). In einer Ankerebene entfallen auf die r+1 Doppelwerte genau 2(r+1) Punkte, so dass die übrigen r−1 Punkte unterschiedliche Einfachwerte der anderen Achse haben; dies gilt für beide Achsen. OA-Ebenen haben nach (1)–(3) genau die vorgeschriebenen Größen und Projektionen. Die Unterscheidung der gewöhnlichen dritten Werte in (2) ist wichtig: Die bloße Verschiedenheit der Sonderwerte reicht nicht aus.

**Status: Beweis (endlicher Ausschluss bei q=9, nicht asymptotisch).** Für die Intervallwahl A₂={0,1,2,3} bei q=9 kann man die gewöhnlichen Koordinaten um −3 verschieben; die zulässigen Paarsummen in den Nichtankerdiagonalen sind dann `B={−2,−1,0,1,2} mod 9`. Betrachte die Multimenge E aller gewöhnlichen Tripel über z≠0. Jeder gewöhnliche Wert kommt in E über die drei Positionen zusammen 24-mal vor (drei Positionen, acht Diagonalen). Für ein ungeordnetes Paar {u,v}, mit Wiederholung erlaubt, sei M_uv die Zahl seiner Vorkommen über alle drei Positionspaare in E. Jedes erlaubte geordnete Paar in einer festen Orientierung hat eine oder zwei E-Hebungen, weil es insgesamt zwei Hebungen und im Anker höchstens eine hat. Somit gilt bei zulässigen Paaren

- `3≤M_uu≤6` für gleiche Werte,
- `6≤M_uv≤12` für verschiedene Werte.

Definiere g auf den Werten 0,...,8 als `(-8,4,4,4,-2,-2,4,4,4)` und h auf ungeordneten Paaren, außerhalb der folgenden Liste null:

| Paar | h |
|---|---:|
| 11, 88 | −12 |
| 34, 56 | −6 |
| 00 | 8 |
| 45 | 3 |

Für jedes Tripel (u,v,w), dessen drei Paarsummen in B liegen, gilt

\[
 g(u)+g(v)+g(w)+h(uv)+h(uw)+h(vw)\le0.\tag{E9}
\]

Dies ist eine endliche, im Code vollständig verifizierte Ungleichung über 35 ungeordnete Tripel; da die Terme symmetrisch sind, erfasst sie alle Reihenfolgen. Alle sechs verwendeten Paararten sind zulässig. Summation über E liefert links mindestens

\[
24\cdot12-12\cdot6\cdot2-6\cdot12\cdot2+8\cdot3+3\cdot6=42>0,
\]

Widerspruch zu (E9). Dies ist ein ganzzahlig nachprüfbares Zertifikat, keine bloße Solver-Infeasibilitätsmeldung. q=9 ist noch keine Größe des C=20-Gesamtkontos; der Befund betrifft das lokale Intervallprofil.

**Status: Skizze/offen.** Für q=15 und größere q liegt kein entsprechendes Zertifikat bzw. keine vollständige Konstruktion vor. Ein begrenzter explorativer MILP-Lauf für q=15 auf einer Relaxation (Bedingungen (1)–(3), aber ohne Erzwingung verschiedener gewöhnlicher Drittwerte in (2)) endete nach 8 s ohne Lösung oder Unmöglichkeitsnachweis. Ein symmetrisierter, noch schwächerer LP-Test mit Paarbudgets, Vertexbudgets und der Kapazität der Ankertripel war bei q=15,21,27,33 zulässig. Daraus folgt keine Realisierbarkeit. Diese explorativen Rechnungen sind nicht Grundlage eines Beweises; der exakte Prüfcode unten enthält das verwendete q=9-Zertifikat, nicht die Optimierungssuche. Insbesondere ist die q=9-Obstruktion nicht als asymptotisch robust nachgewiesen.

### 2.3 OOAA: Teilkonstruktion, kein Ja

**Status: Beweis (Teilrealisierung).** Sei x,y gewöhnlich, u,v besonders. Der dritte Sonderwert fixiert einen Anker oder der ganze Schnitt ist inaktiv. Normiere beide freien Sonderanker auf 0; die AA-Mehrfachflächen liegen bei `x+y=t`, wobei t durch die außerhalb fixierten gewöhnlichen Koordinaten bestimmt wird. Sei zunächst `L={(x,y,x+y,x+2y)}` modulo q, ein OA der Stärke 2 mit Index 1. Die beiden gewöhnlichen Paarmengen in L mit u=0 bzw. v=0 sind perfekte Matchings, die genau eine gemeinsame Kante haben. Der bipartite Komplementgraph besitzt Mindestgrad q−2≥q/2, also ein perfektes Matching N: Für eine linke Teilmenge X der Größe höchstens q/2 hat ihr Nachbarverband mindestens q/2 Elemente; für eine größere Menge trifft jeder rechte Knoten X. Hall folgt. Durch eine Wertumbenennung in y kann N auf `y=t−x` gebracht werden; alle OA-Eigenschaften bleiben gültig.

Füge zu L die q Punkte `(x,t−x,0,0)` hinzu. Sie sind disjunkt von L, weil N beide Nullfasern vermeidet. Alle Flächengrößen entsprechen der C-Tabelle, alle AA-Flächen auf der Doppelgeraden haben Projektionsgrößen (2,2), alle inaktiven Flächen (1,1). Jede OA-Mehrfachfläche hat gewöhnliche Projektion 2. Die OA-Sonderprojektion ist allerdings nur in jeweils einer Fläche jeder der vier gemischten Fixierorientierungen gleich 1: Das ist die Fläche, in der der L-Punkt bereits u=v=0 hat. C verlangt r+1 solche Flächen in jeder gemischten Orientierung. Außerdem hat die OO-Ankerfläche `(q+1,q,q)` statt `(q+1,2r,2r)`. Diese beiden Abweichungen sind ausdrücklich **nicht** gelöst. Die Teilkonstruktion erfüllt alle Überschussbudgets: bei Fixierung von x oder y überall k=1, bei Fixierung einer Sonderachse am Anker k=q und sonst k=0. Sie ist eine echte lochfreie Menge, aber keine volle OOAA-Realisierung der C-Kennzahlen.

**Status: Skizze (offene Formulierung).** Die fehlende Operation ist eine Umverteilung der q+1 Punkte mit Sonderpaar (0,0) in einen einfachen bipartiten Graphen auf x,y mit Grad 2 auf genau den r+1 Werten, für die f(s+x)=2 bzw. f(s+y)=2, Grad 1 auf weiteren r−1 und Grad 0 auf r Werten; gleichzeitig müssen die verbleibenden Sonderpaare bijektiv belegt und die AA-Doppelflächen in beiden Sonderkoordinaten injektiv bleiben. Die Gradfolge allein ist nicht hinreichend. Keine Unmöglichkeitsaussage zu OOAA.

### 2.4 OAAA: Ja, auch mehrere Anker gleichzeitig

**Status: Beweis.** Hier sind drei Sonderachsen und eine gewöhnliche frei. Anders als bei OOOA und OOAA können **alle C=20 Anker im selben Viererschnitt** auftreten. Sei s die Summe der fixierten gewöhnlichen Werte, und `p_a=(a−s,a,a,a)` für jeden Anker a. Die aktive AA-Fläche entsteht durch Fixieren von x=a−s und einer Sonderachse auf a; die aktive OA-Fläche durch Fixieren von zwei Sonderachsen auf denselben Anker a. Alle übrigen Flächen sind Singletons. Das sind genau die sechs Paarprojektionen der p_a, ohne Wiederholungen in jeder Paarorientierung. Gesucht ist ein OA der Stärke 2 und Index 1 L, zu dem diese C Punkte hinzugefügt werden können. Für jeden betroffenen Fixierwert darf der bereits vorhandene L-Punkt je nach Fall in genau den richtigen freien Koordinaten mit p_a übereinstimmen.

Wir verwenden wieder `L₀={(x,y,x+y,x+2y)}` modulo q und unabhängige Wertpermutationen.

**Fall f(s)=2.** Wähle C Wörter in L₀, die in jeder Koordinate paarweise verschiedene Werte besitzen. Greedy ist dies möglich, sobald `q²>4(C−1)q`: Jedes gewählte Wort verbietet höchstens 4q Wörter. Benenne ihre Sonderkoordinaten um zu `(a,a,a)`. Benenne ihre gewöhnlichen Werte um zu C paarweise verschiedenen Werten b_a≠a−s (z.B. zyklisch verschobene gewöhnliche Ankerwerte bei C≥2; bei C=1 ein anderer Wert). Nach diesen unabhängigen Permutationen enthält L zu jedem Anker den Punkt `(b_a,a,a,a)`. Füge p_a hinzu. Für jede aktive OA-Fläche stimmt die freie Sonderkoordinate der beiden Punkte überein und die gewöhnliche unterscheidet sich. Bei jeder aktiven AA-Fläche unterscheiden sich beide freien Sonderwerte: Sonst enthielte L einen weiteren Punkt mit zwei der Sonderkoordinaten a, obwohl dieses Paar bereits eindeutig durch `(b_a,a,a,a)` belegt ist. Also sind exakt alle C-Kennzahlen erfüllt.

**Fall f(s)≠2.** Wähle C Vierertupel im Gesamtwürfel, die in keiner Dreierprojektion mit einem Wort von L₀ übereinstimmen, und in jeder Koordinate paarweise verschiedene Werte besitzen. Das ist greedy möglich für `q>4C`: Die vier verbotenen Dreierprojektionen sperren höchstens 4q³ Tupel, jedes bereits gewählte Tupel weitere höchstens 4q³. Benenne die vier Koordinaten unabhängig um, so dass die ausgewählten Tupel gerade die p_a werden. Kein p_a stimmt nun in drei Koordinaten mit einem L-Wort überein. In jeder der sechs aktiven Flächen unterscheiden sich daher die beiden Punkte in beiden freien Koordinaten. Alle Projektionen sind wie gefordert (2,2). Die Punktaddition ist in beiden Fällen disjunkt, und verschiedene p_a treffen nie dieselbe 2-Fläche.

Für C=20 genügt `q>80`, also für sämtliche hinreichend großen q der Folge. Das Ergebnis gilt unabhängig von der Wahl von f; es braucht keine Orthogonalität zwischen Punktmengen verschiedener Viererschnitte. Der Überschuss jedes Viererschnitts ist C, jeder der C ausgezeichneten Werte in jeder Fixierorientierung hat Dreierschnittüberschuss 1, alle anderen 0. Die Tests unten verwenden C=1,2 für q=9,15, da die globale 20-Anker-Instanz bei diesen q nicht definiert ist; die Greedy-Schwelle wird nicht als notwendige Bedingung behauptet.

## 3. Reichweite und Robustheit

**Status: Beweis (Reichweite des Ausschlusses).** Das C-Konto mit einer vollständigen Restklasse in f⁻¹(2) ist ein echtes Beispiel, bei dem M4 gegenüber M3+ neue Information hat. Die OOOO-Konstruktion zeigt zugleich, dass ein reiner lokaler Ausschluss des dichten gewöhnlichen Profils anhand seiner Flächenkennzahlen nicht möglich ist. Der OOOA-Paritätsbeweis setzt konkrete Sonderprojektionen und q−1 Singleton-Diagonalen voraus; diese Bedingungen werden aus der abstrakten Schranke `ρ̄≤λ<3` nicht abgeleitet. Insbesondere gilt der Beweis nicht schon für das allgemeine C-Konto mit beliebigem f. Für die Intervallwahl gibt es bei q=9,15 einzelne zulässige Nichtankerdiagonalen (eine bloße Diagonale zu finden ist schwächer als das Paarbudget für alle q−1 zu erfüllen); das q=9-Zertifikat betrifft gerade dieses gemeinsame Budget. Es wird nicht behauptet, dass alle Konten mit kleiner ρ̄ an M4 scheitern, und auch nicht, dass bereits ein anderes vollständiges M4-Gegenkonto existiert. Die Robustheit als universelle Methodenaussage ist offen.

**Status: Skizze (Hindernis in einem Satz).** Für die Intervallinstanz muss ein beinahe vollständiges, paarreguläres System von q−1 Diagonalen, das die durch f verbotenen Paare vermeidet, gleichzeitig mit einem einfachen Ankertripelhypergraphen und den geforderten OOAA-Gradprofilen realisiert werden; dafür fehlt eine allgemeine Konstruktion oder eine für große q tragende Obstruktion.

## 4. Prüfpflicht

**Status: Beweis (ausgeführte exakte endliche Prüfungen).** Der folgende eigene Code zählt bei q=9 und 15 jede der sechs Klassen von q² Flächen einschließlich aller leeren Ebenen, beide Projektionen in richtiger Achsenreihenfolge und sämtliche 4q Dreierschnittüberschüsse nach. Er prüft auch F1/F2 für jede dieser echten Mengen. Bei den vollständig realisierten Profilen prüft er Gleichheit mit der gesamten Solltabelle; bei OOAA prüft er die ausdrücklich genannten Teilbedingungen und meldet die Abweichungen. Für die inaktiven OA-Mengen ist die Paarbijektivität symbolisch gezeigt und wird im ergänzenden Test ebenfalls nachgezählt. K2 ist die echte Menge mit Koordinatensumme 0; die zweite Kontrollmenge entsteht durch Hinzunahme zufällig gewählter Würfelpunkte zu K2 (Seed 20261208+q, Wahrscheinlichkeit 0,35). Beide sind lochfrei. Bei beiden werden die Hypothesen des OOOA-Ausschlusses gegen sämtliche Flächen explizit geprüft; sie sind nicht erfüllt. E9 ist ausschließlich eine Aussage über zulässige Tripel und wird an allen solchen Tripeln geprüft, nicht auf beliebige echte Mengen ohne diese Voraussetzung angewandt. Die beiden K2- und Zufallszeugen werden dadurch nicht verboten. Der Beweis in §1 für r mit 9|r ist symbolisch; bei den verlangten Prüfgrößen r=3,5 sind die zwei anderen Fälle ausgeführt.

### 4.1 Code (Python 3, Standardbibliothek)

```python
from itertools import product, combinations, combinations_with_replacement
from collections import Counter, defaultdict
from random import Random

A4 = {tuple(map(int,w)) for w in '''0001 0012 0020 0022 0100 0102 0111 0121 0200 0210 0211 0222 1000 1002 1011 1020 1101 1110 1112 1122 1201 1212 1220 1221 2002 2010 2011 2021 2101 2110 2120 2122 2200 2202 2212 2221'''.split()}
A5 = set(product(range(3),repeat=4)) - A4
I2=list(combinations(range(4),2)); I3=list(combinations(range(4),3))
def pr(w,I): return tuple(w[i] for i in I)
def inner_check(T,r,t):
 assert len(T)==r*r*t
 for I in I2: assert Counter(pr(w,I) for w in T)==Counter({v:t for v in product(range(r),repeat=2)})
 for I in I3: assert len({pr(w,I) for w in T})==r**3
inner_check(A4,3,4);inner_check(A5,3,5)
print('A4/A5: pair indices 4/5, all triples covered')

def inner(r):
 # Implements the cases v_3(r)=0 or 1, sufficient for q=9,15.
 if r%3:
  H={(x,y,z,(-2*x-y+3*z)%r) for x,y,z in product(range(r),repeat=3)}
  J={(x,y,(x+y)%r,(x+2*y+d)%r) for x,y in product(range(r),repeat=2) for d in range(1,(r+1)//2+1)}
  assert not H&J
  return H|J
 s=r//3; assert s%3
 T=set()
 for d,x,y in product(range(s),repeat=3):
  b=(x,y,(x+y+d)%s,(x+2*y+3*d)%s)
  for a in A5 if d<(s+1)//2 else A4:
   T.add(tuple(a[i]*s+b[i] for i in range(4)))
 return T

def core(q):
 r=q//3;T=inner(r);inner_check(T,r,(3*r+1)//2)
 R={w for w in product(range(3),repeat=4) if sorted(Counter(w).values())==[2,2]}
 return {tuple(r*a[i]+b[i] for i in range(4)) for a in R for b in T}

def faces(q,S):
 D={}
 for I in I2:
  J=tuple(i for i in range(4) if i not in I); B=defaultdict(list)
  for w in S:B[pr(w,I)].append(pr(w,J))
  for v in product(range(q),repeat=2):
   L=B[v];D[I,v]=(len(L),len({x for x,y in L}),len({y for x,y in L}))
 return D

def inspect(q,S,tag,expected=None,ks=None):
 D=faces(q,S);assert len(D)==6*q*q and all(m>0 for m,a,b in D.values())
 K=[[Counter(w[i] for w in S)[v]-q for v in range(q)] for i in range(4)]
 for i in range(4):
  for j in range(4):
   if i==j:continue
   I=tuple(sorted((i,j)))
   for v in range(q):
    m=[D[I,(v,u) if i<j else (u,v)][0]-1 for u in range(q)]
    assert sum(m)==K[i][v]
    if K[i][v]>0: assert 1<=sum(z>0 for z in m)<=sum(z>0 for z in K[j])
 assert all(sum(x)==len(S)-q*q for x in K)
 if expected is not None:assert D==expected
 if ks is not None:assert K==ks
 print(q,tag,'N',len(S),'faces',len(D),'holes',sum(m==0 for m,a,b in D.values()),'k', [dict(sorted(Counter(x).items())) for x in K])
 return D

def oa(q):return {(x,y,(x+y)%q,(x+2*y)%q) for x,y in product(range(q),repeat=2)}
def relabel(S,rows,targets,q):
 maps=[]
 for i in range(4):
  m={p[i]:t[i] for p,t in zip(rows,targets)};assert len(m)==len(rows) and len(set(m.values()))==len(rows)
  m.update(zip(sorted(set(range(q))-set(m)),sorted(set(range(q))-set(m.values()))));maps.append(m)
 return {tuple(maps[i][w[i]] for i in range(4)) for w in S}

def oaaa(q,c,typ):
 # coords: x,z1,z2,z3; s=0; anchors a=0,...,c-1
 A=oa(q); anchors=list(range(c)); pts=[(a,a,a,a) for a in anchors];rows=[]
 if typ==2:
  for p in sorted(A):
   if all(all(p[i]!=u[i] for i in range(4)) for u in rows):rows.append(p)
   if len(rows)==c:break
  assert len(rows)==c
  # ordinary coordinate at selected OA row is not its anchor
  target=[(anchors[(j+1)%c] if c>1 else c,a,a,a) for j,a in enumerate(anchors)]
 else:
  for p in product(range(q),repeat=4):
   if any(sum(x==y for x,y in zip(p,u))>=3 for u in A):continue
   if all(all(p[i]!=u[i] for i in range(4)) for u in rows):rows.append(p)
   if len(rows)==c:break
  assert len(rows)==c;target=pts
 A=relabel(A,rows,target,q);S=A|set(pts);assert len(S)==q*q+c
 D={}
 for I in I2:
  J=[i for i in range(4) if i not in I]
  for v in product(range(q),repeat=2):
   if v[0]==v[1] and v[0] in anchors:
    D[I,v]=(2,2,1) if 0 not in I and typ==2 else (2,2,2)
   else:D[I,v]=(1,1,1)
 ks=[[int(v in anchors) for v in range(q)] for i in range(4)]
 inspect(q,S,f'OAAA c={c} f2={typ==2}',D,ks)

def ooaa_partial(q):
 # coords x,y,z1,z2; choose a transversal matching avoiding both zero-colour fibers
 A=oa(q); forbidden={(x,y) for x,y,u,v in A if u==0 or v==0}; mt={}
 def aug(x,seen):
  for y in range(q):
   if (x,y) in forbidden or y in seen:continue
   seen.add(y)
   if y not in mt or aug(mt[y],seen):mt[y]=x;return True
  return False
 assert all(aug(x,set()) for x in range(q));m={y:(-x)%q for y,x in mt.items()}
 A={(x,m[y],u,v) for x,y,u,v in A}
 S=A|{(x,-x%q,0,0) for x in range(q)};assert len(S)==q*q+q
 D=inspect(q,S,'OOAA partial',ks=[[1]*q,[1]*q,[q]+[0]*(q-1),[q]+[0]*(q-1)])
 # exact all sizes and all AA and inactive projections
 for (I,v),(m,a,b) in D.items():
  if I==(2,3):assert (m,a,b)==((q+1,q,q) if v==(0,0) else (1,1,1))
  elif I==(0,1):assert (m,a,b)==((2,2,2) if sum(v)%q==0 else (1,1,1))
  else:assert m==(2 if v[1]==0 else 1) and a==m and b in (1,m)
 print(q,'OOAA partial: OO anchor',D[(2,3),(0,0)],'OA special projection 1 among active faces',sum(m==2 and b==1 for (I,v),(m,a,b) in D.items() if I not in ((0,1),(2,3))))

def cert9():
 g=[-8,4,4,4,-2,-2,4,4,4];h={(1,1):-12,(8,8):-12,(3,4):-6,(5,6):-6,(0,0):8,(4,5):3}
 B={0,1,2,7,8};vals=[]
 for w in combinations_with_replacement(range(9),3):
  if all((w[i]+w[j])%9 in B for i,j in combinations(range(3),2)):
   vals.append(sum(g[x] for x in w)+sum(h.get((w[i],w[j]),0) for i,j in combinations(range(3),2)))
 assert max(vals)==0 and len(vals)==35
 lower=24*sum(g)-12*6*2-6*12*2+8*3+3*6;assert lower==42
 print('interval q=9 certificate: triples',len(vals),'max',max(vals),'required lower',lower)

def control(q,S,tag):
 D=inspect(q,S,tag)
 # Test the actual hypotheses of the special obstruction on the genuine set.
 A={x for x in range(q) if x%3==0}|{1};r=q//3
 bad=0
 for (I,v),(m,a,b) in D.items():
  if 3 in I:
   target=(q+1,2*r,2*r) if v[1]==0 else (1,1,1)
  else:target=(2,2,1 if sum(v)%q in A else 2)
  bad+=((m,a,b)!=target)
 assert bad>0
 print(q,tag,'OOOA hypotheses mismatches',bad)

for q in (9,15):
 inspect(q,oa(q),'inactive OA',{(I,v):(1,1,1) for I in I2 for v in product(range(q),repeat=2)},[[0]*q for i in range(4)])
 S=core(q);inspect(q,S,'OOOO',{(I,v):(q+1,2*q//3,2*q//3) for I in I2 for v in product(range(q),repeat=2)},[[q*q]*q for i in range(4)])
 for c in (1,2):
  for typ in (2,1):oaaa(q,c,typ)
 ooaa_partial(q)
 K={w for w in product(range(q),repeat=4) if sum(w)%q==0};control(q,K,'K2')
 rng=Random(20261208+q);R=K|{w for w in product(range(q),repeat=4) if rng.random()<0.35};control(q,R,'random dense')
 # Parity obstruction: no allowed triangle has two zero residues or both 1 and 2.
 A={x for x in range(q) if x%3==0}|{1}; allowed=[w for w in product(range(q),repeat=3) if all((w[i]+w[j])%q not in A for i,j in combinations(range(3),2))]
 assert all(sum(x%3==0 for x in w)<=1 and not ({1,2}<=set(x%3 for x in w)) for w in allowed)
 assert 3*(q//3)==q and (q%2)==1
 print(q,'residue obstruction: allowed ordered triples',len(allowed),'required 1/2 totals',q,q,'odd')
cert9()

```

### 4.2 Tatsächlicher Rohoutput

```text
A4/A5: pair indices 4/5, all triples covered
9 inactive OA N 81 faces 486 holes 0 k [{0: 9}, {0: 9}, {0: 9}, {0: 9}]
9 OOOO N 810 faces 486 holes 0 k [{81: 9}, {81: 9}, {81: 9}, {81: 9}]
9 OAAA c=1 f2=True N 82 faces 486 holes 0 k [{0: 8, 1: 1}, {0: 8, 1: 1}, {0: 8, 1: 1}, {0: 8, 1: 1}]
9 OAAA c=1 f2=False N 82 faces 486 holes 0 k [{0: 8, 1: 1}, {0: 8, 1: 1}, {0: 8, 1: 1}, {0: 8, 1: 1}]
9 OAAA c=2 f2=True N 83 faces 486 holes 0 k [{0: 7, 1: 2}, {0: 7, 1: 2}, {0: 7, 1: 2}, {0: 7, 1: 2}]
9 OAAA c=2 f2=False N 83 faces 486 holes 0 k [{0: 7, 1: 2}, {0: 7, 1: 2}, {0: 7, 1: 2}, {0: 7, 1: 2}]
9 OOAA partial N 90 faces 486 holes 0 k [{1: 9}, {1: 9}, {0: 8, 9: 1}, {0: 8, 9: 1}]
9 OOAA partial: OO anchor (10, 9, 9) OA special projection 1 among active faces 4
9 K2 N 729 faces 486 holes 0 k [{72: 9}, {72: 9}, {72: 9}, {72: 9}]
9 K2 OOOA hypotheses mismatches 486
9 random dense N 2750 faces 486 holes 0 k [{277: 1, 284: 1, 287: 1, 300: 2, 303: 2, 306: 1, 309: 1}, {285: 1, 288: 2, 293: 1, 296: 1, 298: 1, 299: 1, 305: 1, 317: 1}, {275: 1, 283: 1, 288: 1, 291: 1, 294: 1, 307: 1, 309: 1, 311: 2}, {271: 2, 282: 1, 291: 1, 296: 1, 306: 1, 308: 1, 315: 1, 329: 1}]
9 random dense OOOA hypotheses mismatches 486
9 residue obstruction: allowed ordered triples 125 required 1/2 totals 9 9 odd
15 inactive OA N 225 faces 1350 holes 0 k [{0: 15}, {0: 15}, {0: 15}, {0: 15}]
15 OOOO N 3600 faces 1350 holes 0 k [{225: 15}, {225: 15}, {225: 15}, {225: 15}]
15 OAAA c=1 f2=True N 226 faces 1350 holes 0 k [{0: 14, 1: 1}, {0: 14, 1: 1}, {0: 14, 1: 1}, {0: 14, 1: 1}]
15 OAAA c=1 f2=False N 226 faces 1350 holes 0 k [{0: 14, 1: 1}, {0: 14, 1: 1}, {0: 14, 1: 1}, {0: 14, 1: 1}]
15 OAAA c=2 f2=True N 227 faces 1350 holes 0 k [{0: 13, 1: 2}, {0: 13, 1: 2}, {0: 13, 1: 2}, {0: 13, 1: 2}]
15 OAAA c=2 f2=False N 227 faces 1350 holes 0 k [{0: 13, 1: 2}, {0: 13, 1: 2}, {0: 13, 1: 2}, {0: 13, 1: 2}]
15 OOAA partial N 240 faces 1350 holes 0 k [{1: 15}, {1: 15}, {0: 14, 15: 1}, {0: 14, 15: 1}]
15 OOAA partial: OO anchor (16, 15, 15) OA special projection 1 among active faces 4
15 K2 N 3375 faces 1350 holes 0 k [{210: 15}, {210: 15}, {210: 15}, {210: 15}]
15 K2 OOOA hypotheses mismatches 1350
15 random dense N 19798 faces 1350 holes 0 k [{1228: 1, 1250: 1, 1261: 1, 1287: 1, 1292: 1, 1310: 1, 1312: 1, 1313: 1, 1317: 1, 1322: 1, 1323: 1, 1332: 1, 1335: 1, 1340: 1, 1351: 1}, {1263: 1, 1275: 1, 1281: 1, 1286: 1, 1300: 1, 1305: 1, 1306: 1, 1308: 1, 1310: 1, 1313: 2, 1314: 2, 1328: 1, 1357: 1}, {1271: 1, 1276: 1, 1278: 1, 1287: 1, 1293: 1, 1304: 2, 1307: 1, 1308: 2, 1315: 1, 1325: 1, 1326: 1, 1333: 1, 1338: 1}, {1267: 1, 1273: 1, 1274: 1, 1292: 1, 1294: 1, 1297: 1, 1300: 1, 1301: 1, 1303: 1, 1309: 2, 1330: 1, 1336: 1, 1344: 2}]
15 random dense OOOA hypotheses mismatches 1350
15 residue obstruction: allowed ordered triples 729 required 1/2 totals 15 15 odd
interval q=9 certificate: triples 35 max 0 required lower 42
```

**Status: Beweis (Lesart des Outputs).** OOOO: 486 bzw. 1350 vollständig überprüfte Ebenen, 810 bzw. 3600 Punkte, keine Löcher, Überschuss 81 bzw. 225 in jedem Dreierschnitt. OAAA: jeweils beide f-Fälle und ein bzw. zwei Anker, alle Kennzahlen exakt. OOAA: kein Loch, sämtliche Größen stimmen, aber die in §2.3 benannten Projektionsabweichungen sind tatsächlich vorhanden. Die Kontrollmengen erfüllen F1/F2; sie erfüllen nicht die Prämissen des Paritätsausschlusses. Die erstmalige Ausführung des Codes hatte einen Indexierungsfehler beim Zugriff auf noch nicht angelegte k-Listen; dieser wurde korrigiert, und der hier dokumentierte vollständige Lauf einschließlich des inaktiven OA-Tests lief ohne Assertion-Fehler. Keine weiteren Suchläufe sind ausstehend.

## 5. Abbruch und Übergabe

**Status: Beweis / offene Restfrage.** Ein Durchgang beendet. Teilfrage 1 ist entschieden und vollständig geprüft. Teilfrage 2 ist für eine zulässige f-Familie negativ entschieden; die Aussage für die Beispiel-Intervallfunktion bleibt für große q offen. OAAA ist vollständig für hinreichend große q bewiesen, OOAA nur teilweise. Keine Änderung des Kontos in C wird als erledigte Aufgabe ausgegeben; die f-abhängige negative Aussage ist ausdrücklich bedingt. Die allgemeine Ordnungsfrage und die Robustheit gegen beliebige M3+-Konten bleiben offen. Gegenlesepriorität: (i) der Innenbaustein für r=3s, (ii) das Paritätslemma mit Singleton-Nichtankerschnitten, (iii) die Vollständigkeit des OOOA-Gleichungssystems einschließlich der verschiedenen Drittwerte, (iv) die simultane 20-Anker-Konstruktion bei OAAA.

**Ist das C-Konto M4-realisierbar? Offen für die Intervallinstanz und allgemein; Nein für die zulässige Wahl mit einer vollständigen Restklasse in f⁻¹(2), wobei eine universelle Robustheit dieses Hindernisses für alle M3+-Konten mit ρ̄≤λ<3 nicht bewiesen ist.**
