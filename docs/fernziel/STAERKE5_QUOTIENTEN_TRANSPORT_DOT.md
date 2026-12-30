# Stärke 5 – gemeinsamer Transport der Dreierschnitte, Körperblöcke und (E)

**Urteil zuerst.** Eine typunabhängige exakte Kopplung liegt vor: Zwei passend markierte Dreierschnitte einer additiven Fastebene bestimmen bereits alle anderen. Es gibt eine quadratische Anzahl kleiner Transportgleichungen als Vollständigkeitskriterium. Daraus folgt zusätzlich eine Starrheit großer gemeinsamer Körperblöcke und ein Ausschluss einer breiten, aber **markierungsabhängigen** André-Familie auch bei Ordnung 49. Ein Ausschluss aller Translationsebenen mit Kern Fₚ oder aller André-Ebenen ohne Zusatzbedingung ist nicht erreicht.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| (E) ist bereits im Repo definiert, nicht neu. Additiv: dünner 2h-Raum bzw. Ergänzung des Pseudo-Bogens zu einem Pseudo-Oval. | Ü | Nr. 358, 359; STAERKE5_ADDITIV_FABLE §3.1–2. |
| **Satz T (Transport):** zwei Sterne bestimmen alle weiteren Dreierschnitte, mit exakter Gleichung für jeden Viererrahmen. Die symmetrische Spreizungs- und Transportbedingung ist sogar hinreichend für die lokale additive Fastebene. | H/N | Jedes h, jede Translationsebene; Test p=5,7. Keine Behauptung über eine vollständige Stärke-5-Erweiterung. |
| **Satz F (Körperblock):** Kohärente Körperkanten sind unter gemeinsamer Nachbarschaft abgeschlossen; bei gemeinsamem Mehrheitskörper werden alle Quotienten regulär. | H | h=2; p ungerade. Kein Typ vorausgesetzt. |
| **Satz N (Normalisatorpreis):** Außerhalb eines maximalen gemeinsamen Körperblocks S hat jeder weitere Schnitt mindestens \(|S|-2p+3\) Verbindungen außerhalb des gemeinsamen Körpernormalisators. | H/N | h=2, beliebige Spreizungen; scharfer lokaler Teilzeuge mit 10 regulären Blockpunkten + einem Fremdpunkt bei p=7. |
| **Korollar A49:** Zwei kanonisch markierte André-Schnitte mit gleichem regulärem Träger (Q₀₁ darin), je höchstens zwei gewechselte Normklassen, erzwingen entweder ausschließlich reguläre Schnitte oder mindestens vier Schnitte im gemeinsamen Block, die nicht kanonisch markiert André/regulär sind. Sind alle Schnitte in dieser Lage kanonisch markiert André/regulär, fällt das Paket ganz, sobald einer der beiden nichtregulär ist. | H/N | p=7; allgemein Schwelle in §3.3. |
| **Weitere universelle Sperre:** Bei jedem gemeinsamen kovektoriellen Schnitt ist die Labelpermutation ein Kapgraph; höchstens p+1 Übereinstimmungen mit einer beliebigen affinen Abbildung. Gemeinsame affine Normparameter bei zwei André-Schnitten sind ausgeschlossen. | H/N | p≥7 für André-Folgerung; ohne Typ allgemein. |
| Explizite Lochpaar-Rekonstruktion aus drei quadratischen Momenten; Paritätsgraph der Lochwerte, Kandidatentransport für (E). | H/N | p ungerade, h=2; E-Kriterium exakt für die lokale Fastebene; keine Annahme (E) für den Code. |
| Unbedingter Familien-Ausschluss ohne Markierung | offen (V) | genaue Hürde §7. |

Lesestand: main `1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3` (Merge #888, Nachträge 372–376). Ausschließlich gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Alle neuen Herleitungen noch ohne unabhängige Fremdgegenlese; keine Lean-Ausführung. Die Rechnung benötigt keine Kappenregister.

## 1. Was heißt (E) genau?

[Ü] **(E)** in [STAERKE5_FABLE.md §1 und Satz S5](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_FABLE.md), Nr. 358: Jede Laguerre-Fastebene ungerader Ordnung q, d. h. ein Index-1-OA(q³;3,q,q), lässt sich durch **eine** zusätzliche q-niveaustufige Spalte zu einem OA(q³;3,q+1,q) ergänzen. Das ist genau die durch zweimaliges Verkürzen eines hypothetischen Stärke-5-Codes entstehende Fastebene N(X,Y); es ist **nicht** die Behauptung, den ursprünglichen Stärke-5-Code selbst zu verlängern. Nr. 359 ([STAERKE5_DREIECK_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_DREIECK_FABLE.md), PR/U/SY/SY′) gibt Eindeutigkeit und Synchronisationskriterium. (E) ist also dort schon explizit definiert. Für q≥15 genügt Ergänzbarkeit aller drei Fastebenen an einem Dreierschnitt nach Satz S5 zum Widerspruch.

[Ü] Im additiven Fall q=pʰ, siehe [STAERKE5_ADDITIV_FABLE.md §3](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_ADDITIV_FABLE.md), Lemma D, Satz RA: N hat Fₚ-Dimension 3h; (E) für N bedeutet äquivalent, dass N einen 2h-dimensionalen Teilraum D enthält, in dem jedes Nichtnullwort höchstens eine der vorhandenen q Nullstellen hat (das ist die „dünne“ Bedingung). D wird der Kern der Ergänzungsspalte. Die additive und die nicht zwingend additive Ergänzbarkeit sind hier wegen Lemma U gleichwertig: Translationen permutieren die eindeutig bestimmten Ergänzungsklassen, die Faser durch 0 ist eine additive Untergruppe. Dual: Der q-elementige Pseudo-Bogen in PG(3h−1,p) ist zu einem Pseudo-Oval ergänzbar. Die allgemeine Behauptung (PE) über alle solchen Pseudo-Bögen ist in §3.2 ausdrücklich offen.

**Wichtig:** Im Folgenden wird (E) nicht als Eingang verwendet. Wir suchen Bedingungen an einer hypothetisch existierenden Fastebene, auch einer nicht ergänzbaren.

## 2. Zwei Sterne statt unabhängiger Spreizungslisten

### 2.1 Die gemeinsame Karte

[Ü/H] Fixiere zwei Spalten X,Y des ursprünglichen Codes auf Null. N=C_{XY} ist ein 3h-dimensionaler Raum über Fₚ mit q übrigen Spalten. Für eine dieser Spalten i sei H_i=N∩K_i, dim H_i=2h; je drei H_i haben trivialen Schnitt, und dim(H_i∩H_j)=h. Die affine Ebene des ursprünglichen Dreierschnitts Z_{XYi} ist die Bruck-Ergänzung der durch die H_i∩H_j bestimmten partiellen Spreizung (Lemma 1 in STAERKE5_ADDITIV_FABLE).

Fixiere zwei weitere verschiedene Spalten a,b. Schreibe E₀=H_a∩H_b, N=E₀⊕U⊕V mit H_a=E₀⊕U, H_b=E₀⊕V. Alle drei Summanden haben Dimension h. Wähle je eine Basis und Zeilenkoordinaten (z,x,y). Sei J die Menge der q−2 übrigen Indizes. Für j∈J sind H_a∩H_j und H_b∩H_j zu E₀ komplementäre Graphen in ihren jeweiligen H. Da ihr Schnitt trivial ist (drei Nullstellen) und ihre Dimensionssumme 2h beträgt, gilt

    H_j = {(z,x,y): z=x A_j+y B_j},                 (1)

mit A_j,B_j ∈ M_h(Fₚ). Die beiden Dreierschnitte a,b enthalten also in gemeinsamen Achsenbasen die Matrizen A_j bzw. B_j; die gemeinsame Komponente E₀ ist die Ferngerade der Graphdarstellung. Jede der beiden Matrixmengen hat paarweise invertierbare Differenzen. Die beiden fehlenden endlichen Matrizen je Spreizung sind die beiden Zusatzklassen.

Für i,j∈J, i≠j, setze

    Q_ij = −(A_j−A_i)(B_j−B_i)^(−1).              (2)

Dann ist Q_ij=Q_ji. In H_i mit Koordinaten x,y werden die Komponenten zu a,b durch y=0 bzw. x=0 dargestellt. Die zu j hat Graph y=x Q_ij. Für jeden i besteht die vollständige Spreizung folglich aus x=0, y=0, den q−3 sichtbaren Q_ij und den beiden noch fehlenden Graphen M_i,N_i (beide invertierbar). Q_ij−Q_ik muss für j≠k invertierbar sein. Das ist genau DD in der Zweichartform: die 2h×2h-Matrix

    [ A_j−A_i   A_k−A_i ]
    [ B_j−B_i   B_k−B_i ]                           (3)

ist invertierbar. Denn die Gleichungen für x,y beim gemeinsamen Schnitt der drei H sind gerade die homogene Gleichung mit dieser Matrix. Dasselbe folgt durch Schurkomplement aus den Differenzen der Q. Diese Kartenform ist bekannt aus den früheren Quotientenarbeiten (DD, [MDS_QUOTIENTEN_KOPPLUNG_DOT.md §2](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/MDS_QUOTIENTEN_KOPPLUNG_DOT.md), Nr. 411). Der nächste Schritt ist die zusätzliche Differenzen-Transport-Kopplung.

### 2.2 Satz T: Differenzen-Holonomie, notwendiges und hinreichendes lokales Kriterium

[H] **Satz T.** Gegeben seien für n=q−2 Indizes kohärent markierte Matrizen Q_ij (nicht getrennt umnormierte Ebenenvertreter). Vorausgesetzt:

1. Q_ij=Q_ji invertierbar, und an jedem i haben die Q_ij paarweise invertierbare Differenzen.
2. Für einen festen Basisindex 0∈J und i,j≠0, i≠j definiere

       T_ij = (Q_0j−Q_ij)^(−1)(Q_0i−Q_ij).       (T)

   Dann gilt für alle verschiedenen i,j,k≠0

       T_jk T_ij = T_ik.                           (TH)

Diese Bedingungen sind notwendig und hinreichend für die Existenz einer additiven Fastebene N mit diesen markierten Dreierschnitten (zusätzlich den zwei Schnitten a,b). Die Matrizen A_i,B_i sind, bis auf separate additive Verschiebungen und eine gemeinsame rechte Basisänderung, eindeutig bestimmt.

*Herleitung.* Aus (2), nach Subtraktion der Gleichung für 0, folgt

    (Q_0j−Q_ij)(B_j−B_0) = (Q_0i−Q_ij)(B_i−B_0).

Beide Koeffizienten sind invertierbar nach 1, und B_i−B_0 ist ebenfalls invertierbar. Man erhält B_j−B_0=T_ij(B_i−B_0), und nach Komposition (TH). Die Gleichungen sind nicht unabhängig je Farbe oder Ebene. Sie sind wesentlich eine Bedingung von vier Indizes 0,i,j,k.

Umgekehrt wähle 1≠0 und normiere B_0=A_0=0, B_1=I. Setze

    B_j = T_1j,    A_j = −Q_0j B_j              (j≠0,1),
    A_1 = −Q_01.                                (4)

Aus (TH) folgt Q_ij(B_j−B_i)=−(A_j−A_i) für alle Paare. Für i,j≠0 liefert

    T_ij−I = (Q_0j−Q_ij)^(−1)(Q_0i−Q_0j)

die Invertierbarkeit von B_j−B_i=(T_ij−I)B_i. Für i=0 ist dies schon B_j invertierbar. Daraus folgt über Q_ij dasselbe für A_j−A_i. (3) ist invertierbar wegen 1; mit H_a={y=0}, H_b={x=0} und (1) haben somit je drei H trivialen Schnitt. Die Quotienten N/H_i sind die q Koordinaten, jede Projektion auf drei ist bijektiv. Es entsteht tatsächlich ein additiver OA(q³;3,q,q). Damit sind auch die beiden ursprünglichen zusätzlichen Schnitte rekonstruierbar; die Bruck-Ergänzungen sind nach deren eindeutiger Klasse festgelegt.

[Einschränkung] Dies konstruiert **keinen** Stärke-5-Code der Länge q+2. Dazu müssten die Fastebenen für verschiedene X,Y selbst kohärent in einem 5h-Raum liegen.

[H] **Zwei-Sterne-Verfahren:** Man benötigt von den vielen Quotienten nur die Sterne Q_0j und Q_1j, mit der gleichen Beschriftung j, gemeinsamer Kante Q_01 und markierten Achsen. Q_0j−Q_1j muss invertierbar sein. (4) berechnet alle A_j,B_j und damit alle weiteren Q_ij. Falls die neuen A/B-Differenzen oder DD scheitern, stirbt das ganze Paket, ohne irgendeine Klassifikation des dritten Quotienten. Bei gegebenem dritten Stern sind seine Werte nicht frei; sie müssen exakt die vorhergesagten Werte sein. Bei gegebener vollständiger Kantenmatrix genügt O(q²) Prüfungen von (TH), indem man den inneren Referenzindex 1 festhält. Das ist schärfer als die einzeln invertierbaren Differenzen oder bloße gemeinsame Determinantenprodukte.

[N] Die Stichproben (§6) trennen ein tatsächliches lokales Kegelschnittmodell und künstlich erzeugte symmetrische Pakete, in denen *jeder* einzelne Stern ein gültiger Spreizsatz ist und die Holonomie trotzdem scheitert.

## 3. Universelle geometrische Reduktion: gemeinsamer Körperblock

Ab jetzt h=2, q=p², p ungerade. K bezeichnet eine eingebettete Kopie F_{p²} in M₂(Fₚ) mit I. Eine vorherige gemeinsame Links-/Rechts-Änderung der Q-Graphmatrizen ist erlaubt, muss aber für **alle** Sterne dieselbe sein. Nicht erlaubt ist es, jede Ebene getrennt so zu normieren, dass ihre guten Matrizen in K liegen.

### 3.1 Körperkanten

[H] **Satz F.** Im Graphen auf J sei ij eine K-Kante genau dann, wenn Q_ij∈K*. Zwei gemeinsame K-Nachbarn einer K-Kante sind ebenfalls durch eine K-Kante verbunden. Somit hat jeder maximale K-Klick S mit |S|≥2 die Eigenschaft: Jeder äußere Punkt hat höchstens eine K-Kante zu S.

Beweis: Verwende die beiden Endpunkte der K-Kante als Basis 0,1 in (4), ohne die Q zu ändern. Für jeden gemeinsamen K-Nachbarn j liegen die drei notwendigen Q-Matrizen in K. Der Körper ist unter Differenz und Inversion geschlossen, daher A_j,B_j∈K; dasselbe gilt für 0,1. Zwischen zwei solchen Nachbarn liefert (2) wieder eine K-Matrix. Für einen äußeren Punkt mit zwei K-Nachbarn in S ergibt dies K-Kanten zu jedem anderen Punkt des Klicks, Widerspruch zur Maximalität. □

[H] **Mehrheitskorollar ohne Ebenentyp:** Bei n=q−2≥5 genügt, dass jeder Stern mindestens (n+1)/2=(q−1)/2 seiner sichtbaren Graphen im *selben* K hat, um alle Kanten in K zu erzwingen.

Beweis: Der K-Graph hat Mindestgrad δ≥(n+1)/2 und daher ein Dreieck (jede K-Kante hat gemeinsamen Nachbarn). Sei S ein maximaler Klick, s≥3. Von jedem Außenpunkt geht höchstens eine K-Kante nach S. Zählt man aus S heraus, folgt s(δ−s+1)≤n−s, also s(δ−s+2)≤n. Falls 3≤s≤δ, ist die linke Seite mindestens min(3δ−3,2δ)>n (Konkavität). Also s≥δ+1. Jeder Außenpunkt hätte Grad höchstens n−s<δ, ausgeschlossen. □

Damit liegen auch die rekonstruierten A_j,B_j in K und alle q Dreierschnitte sind regulär. Zudem ist N selbst nach der Koordinatenidentifikation F_q-linear. Jede Familie mit gemeinsamem Mehrheitskörper und auch nur einem tatsächlich nichtregulären Mitglied fällt. Das setzt keinerlei Klassifikation eines beliebigen Sterns voraus.

### 3.2 Satz N: Preis für einen äußeren Punkt

[H] Sei S ein maximaler K-Klick. Normiere über zwei Punkte in S wie in (4). Dann A_j,B_j∈K für alle j∈S. Schreibe M₂(Fₚ)=K⊕KF mit F²=I und Fz=\bar zF, wobei F die Frobeniusabbildung auf dem Körper K ist. Der Normalisator K*⋊⟨F⟩ besteht aus K* und K*F.

Für u∉S schreibe A_u=a+bF, B_u=c+dF. Ist j∈S und Q_uj=eF (e∈K*), folgt aus A_j−A_u=−Q_uj(B_j−B_u)

    A_j−a=e \bar d,     b=e \overline{B_j−c}.       (5)

Falls b=0 oder d=0 gibt es höchstens einen solchen j, da die A- und B-Matrizen jeweils verschieden sind. Sonst folgt

    (A_j−a) \overline{(B_j−c)}=b \bar d,
    B_j−c= (\bar b d)/\overline{(A_j−a)}.          (6)

Setze x=A_j−a≠0. Für feste Norm ν=x\bar x∈Fₚ* ist (6) eine gewöhnliche K-Gerade in AG(2,K):

    B_j−c=(\bar b d/ν)(A_j−a).

Die Punkte (A_j,B_j) des Klicks bilden einen Bogen dieser affinen Ebene, denn (3) in K wäre bei drei kollinearen Punkten singulär. Es gibt also höchstens zwei solche j je Normklasse. **Eine Normklasse ist zudem verboten:** A_j−A_u=x−bF ist genau dann singulär, wenn Norm(x)=Norm(b), da x/b=v^p/v für ein v≠0 genau dann lösbar ist, wenn die Norm 1 ist. Gleichwertig fällt dann auch die B-Differenz aus. Daher bleiben nur p−2 Normklassen.

Zusammen höchstens 2(p−2) Verbindungen von u zu S in K*F. Nach Satz F höchstens eine in K*. Also gilt

    # {j∈S : Q_uj ∉ K*⋊⟨F⟩} ≥ |S|−2p+3.         (N)

Das ist eine Forderung an viele *andere* Quotienten, nicht eine Schranke für eine einzelne Ebene. Die Rechnung mit dem Frobenius ist nur in diesem Beweis eine Hilfskoordinate im gemeinsamen regulären Block; außerhalb des K-Blocks wird keinerlei Körperstruktur vorausgesetzt.

[N] Beispiel p=7: A_u=B_u=F. Alle Kandidaten A_j=x, B_j=1/\bar x mit Norm(x)≠1 erfüllen Q_uj=xF; die verbotene Normklasse hat 8 Elemente. Die 5 übrigen haben je 8; alle 280 Tripel gleicher Norm scheitern im echten 4×4-Test. Eine kleine gierige Auswahl findet tatsächlich 10 Punkte mit allen DD-Tripeln inklusive u. Damit ist der Preis 2(p−2)=10 für switched links als lokale Schranke scharf, nicht bloß eine schwache Abschätzung. Bei p=5 findet dieselbe Gegenprobe 6+1.

### 3.3 Korollar A: André-Pakete und konkrete Reduktion bei 49

[Ü/H] Unabhängig vom Typ der anderen Sterne: Angenommen, zwei Sterne haben einen gleich markierten regulären Träger K, die gemeinsame Kante darin, und höchstens r₀(p+1), r₁(p+1) sichtbare Graphen außerhalb K. Dann gehören mindestens

    s₀ = q−2 − (r₀+r₁)(p+1)                     (7)

Punkte zu einem gemeinsamen K-Klick (beide Zentren plus gemeinsame K-Nachbarn). Das folgt durch Abziehen der beiden Ausnahmemengen und Satz F. Bei p=7 und r₀,r₁≤2 ist s₀≥15.

Für einen **kanonisch markierten André-Stern** gilt folgendes genau: In seinen beiden Achsenbasen sind die Komponenten Teil von zwei regulären Trägerspreizungen, die beide diese beiden Achsen enthalten. Eine geeignete simultane Links-/Rechts-Normierung gibt die Matrizen λ∈K₀ bzw. F₀λ∈F₀K₀ je nach Normklasse; r gewechselte Normklassen enthalten r(p+1) Graphen. Diese Form schließt die Dickson-Lage ein, soweit tatsächlich mit diesen Achsen markiert; sie ist ausdrücklich *keine* Aussage für beliebige Achsen eines isomorphen Ebenenvertreters.

Zwei verschiedene reguläre Spreizungen in PG(3,p) mit gemeinsamen Achsen schneiden sich in höchstens p+1 Komponenten: Falls sie zusätzlich eine gemeinsame Graphkomponente haben, normiere diese zu I; die beiden regulären Träger werden eingebettete Körper. Verschiedene Körper schneiden sich nur in Fₚ I, also ergeben sich höchstens p Graphmatrizen (inkl.0) und die senkrechte Achse. Ohne gemeinsamen von den Achsen verschiedenen Graphen ist es noch weniger. Folglich hat die Vereinigung zweier regulärer Träger, die beide nicht der K-Spreizung entsprechen, aber beide die K-Achsen enthalten, höchstens 2(p+1)−2=2p Komponenten gemeinsam mit K.

Ist s₀≥2p, hat jeder Stern im maximalen Klick S mindestens |S|−1 sichtbare K-Graphen plus die zwei Achsen, also >2p Komponenten gemeinsam mit K. **Falls** dieser Stern kanonisch markiert André oder regulär ist, muss K einer seiner Träger sein. In diesem Fall liegen *alle* seine sichtbaren Q im Normalisator K*⋊⟨F⟩. Dazu braucht es keine erneute Klassifikation: Bei einer Links-/Rechts-Änderung P·A·R der kanonischen Träger verwandeln sich K₀ und F₀K₀ in P K₀R und P F₀K₀R. Falls einer gleich K ist, folgt aus I∈K, dass die beiden Bilder genau K und dessen nichttriviale Normalisator-Klasse KF sind. Ist z. B. P K₀ R=K, so ist R=k₀⁻¹P⁻¹ für ein k₀∈K₀*, und P K₀ P⁻¹=K; damit ist P F₀ K₀ R=KF. Für den anderen Fall ist es dieselbe Rechnung mit vertauschten Trägern.

**Korollar A.** Unter s₀≥2p gilt:

- Ist jeder Stern im K-Klick kanonisch markiert André oder regulär, sind Außenpunkte unmöglich: nach (N) müsste einer mindestens s₀−2p+3≥3 Verbindungen außerhalb des Normalisators in den Klick haben. Folglich sind alle Sterne regulär (und die Fastebene F_q-linear).
- Gibt es Außenpunkte, müssen mindestens s₀−2p+3 Sterne im Klick *nicht* kanonisch markiert André/regulär sein. Die Aussage gilt auch dann, wenn die Typen der übrigen Sterne ganz unbekannt sind.

Bei p=7, r₀+r₁≤4, s₀≥15>14 liefert das mindestens 4 solche Sterne. Ein Paket ausschließlich kanonischer André-Sterne (unabhängig von ihrer jeweiligen Anzahl weiterer Wechsel), in dem die beiden Ausgangssterne kohärent denselben dominanten regulären Träger mit je ≤2 Wechseln haben und die Basiskante geerbt ist, ist unmöglich sobald einer davon nichtregulär ist. Dies schließt insbesondere solche Pakete von André {1,2}, {1,3}, {3,4} bei Ordnung 49 aus, **mit beliebiger gemeinsamer Labelzuordnung**, nicht nur bei gleichlaufenden Normparametern.

[V] Die fehlende Brücke ist die Erzwingung zweier solcher kohärent markierter Träger, insbesondere darf ihre Gleichheit nicht aus Gleichheit der unmarkierten Ebenentypen gefolgert werden. Ebenso kann die gemeinsame Achse beim Umnormieren eine abgeleitete Komponente sein; dann gilt die Normalisator-Beschreibung nicht automatisch. Die vorliegende Aussage schließt diese Lücke bewusst nicht durch eine Vermutung.

## 4. Weitere typfreie Schranken für Labelzuordnungen

### 4.1 Kapprojektion und affine Parameter

[H] Für jedes w≠0 in Fₚ² (Spaltenvektor, gemeinsame Ziel-Kovektorrichtung) bilde

    P_w = {(A_j w, B_j w): j∈J} ⊂ AG(4,p).

Beide Projektionen sind injektiv und haben je genau zwei Löcher in Fₚ². P_w ist ein Kap (keine drei kollinear): drei kollineare Punkte mit Verhältnis λ∈Fₚ würden (3) mit dem Nichtnullvektor (w,−λw) annihilieren. Das ist für beliebige Ebenentypen nötig.

Insbesondere kann die partielle Permutation A_jw↦B_jw auf höchstens p+1 Punkten mit *irgendeiner* affinen Abbildung Fₚ²→Fₚ² übereinstimmen, denn deren Graph ist ein affiner 2-Raum. Ein Kap in AG(2,p) hat höchstens p+1 Punkte (sonst p+2 jeder Punkt liegt auf p+1 Sekanten, keine Tangente; ein Außenpunkt widerspricht der ungeraden Punktzahl durch 0/2-Schnittparität). Bei p=7 müssen somit wenigstens 39 der 47 Labels von **jeder** affinen Abbildung abweichen, in jeder der acht Kovektorrichtungen. Allgemeiner benötigt eine Überdeckung der Paare (A_j,B_j) durch affine 2-Räume mindestens ⌈(p²−2)/(p+1)⌉=p−1 Stück; deren Bilder unter jeder Kovektorprojektion sind wieder höchstens zweidimensional.

[H] **Anwendung:** Zwei kanonisch gechartete André-Spreizungen mit affinem Fₚ-Transport ihrer natürlichen Normparameter λ↦Lλ+b (L invertierbar) würden die Matrixpaare in höchstens vier affine 2-Räume zerlegen (je zwei Frobenius-Typen in den beiden Sternen). Das ist ab p≥7 unzulässig: 4(p+1)<p²−2. Das betrifft alle Wechselmengen, solange diese Markierung und der affine Transport gelten; es ist nicht auf {1,2} begrenzt. Bereits eine beliebige gemeinsame affine stückweise Parametrisierung mit höchstens p−2 zweidimensionalen Stücken ist ausgeschlossen.

[H] **Lokaler Linientest.** Für eine Kovektorrichtung hat die Eingangsseite p²−2 von p² Werten, daher sind p²+p−(2(p+1)−1)=p²−p−1 affine Linien ganz belegt. Keine dieser Linien darf unter der Kopplung auf eine Linie abgebildet werden: p Punkte in einem Paar affiner Linien bilden dann einen Kapgraphen in AG(2,p) mit beiden Achsenrichtungen frei, an den die beiden Fernpunkte anfügbar wären, ein unmögliches (p+2)-Kap. Bei p−1 Übereinstimmungen eines Paars von Linien erhält man durch Hinzufügen der beiden Fernpunkte ein Oval. Segres Ovalsatz (Ü; wie im linearen MDS-Eingang) gibt einen Kegelschnitt; in Koordinaten der beiden Linien ist er eine verschobene Hyperbel (u−u₀)(v−v₀)=c≠0. Der noch fehlende u-Wert und v-Wert sind u₀,v₀; sie dürfen nicht als zusätzliche gemeinsame Koordinate gepaart werden. Das liefert eine frühe Sperre für (E)-Kandidaten.

**Grenze:** Diese Kapprojektionen sind nicht hinreichend für DD. Die Dreierprobe mit (A,B)=(0,0),(I,I),(R,R) und irreduziblem R besteht alle p+1 Kaptests, da w,Rw unabhängig sind, aber (3) ist singulär. Sie verhindert nur proportionale Kovektoren; DD verlangt alle.

### 4.2 Annäherung an einen gemeinsamen markierten Isomorphismus

[H] Falls auf einer Teilmenge L der gemeinsamen sichtbaren Labels

    B_j=P A_j R+C,

mit P,R invertierbar gilt, normiere B durch P⁻¹ und entferne C; es genügt B_j=A_jR. Für i∈L sind die Schur-Quotienten der DD-Matrix nun (bis zu einer einheitlichen Vorzeichen-/Inversionswahl) die Konjugierten (A_j−A_i)R(A_j−A_i)⁻¹. Sie müssen paarweise invertierbare Differenzen haben.

Ist R skalar, folgt |L|≤2. Besitzt R einen Fₚ-Eigenwert und ist nicht skalar, so haben alle Konjugierten zu einem festen Eigenwert je eine Eigenlinie, höchstens p+1 verschiedene; zwei mit derselben Eigenlinie hätten singuläre Differenz. Also |L|≤p+2. Ist R irreduzibel, hat sein Zentralisator K=Fₚ[R] die Körperform. Gleichheit zweier Konjugierter entspricht (A_j−A_i)⁻¹(A_k−A_i)∈K*, also Kollinearität in M₂ als zweidimensionalem **rechten** K-Raum. Die A-Punkte in L sind dort ein Kap. Wegen invertierbarer A-Differenzen sind p+1 Richtungen frei von Sekanten: genau die singulären K-Geraden, in Koordinaten der zwei Zeilen die Baer-Teilgerade der Richtungsverhältnisse Fₚ∪{∞}. Elementare Sekantenzählung mit höchstens ⌊|L|/2⌋ Sekanten pro Richtung liefert |L|≤p²−p. Für p≥7 verbessert **der vorhandene Satz G** ([STAERKE5_HALL_HH_OPUS.md §3](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_HALL_HH_OPUS.md), Nr. 413, Ü) dies auf |L|≤p²−p−2.

Eine lineare Äquivalenz der markierten Spreizungen, die ihre gemeinsame Komponente E₀ und die Labels erhält, hat genau die Form A↦PAR+C: In den Graphkoordinaten ist sie blockdreieckig, (x,z)↦(xL,xM+zR), L,R invertierbar. Damit kann eine gemeinsame markierte Äquivalenz bei p=7 nicht einmal auf 41 der 47 Labels halten. Dies ist ein „Abstandssatz für Labeltransport“ und keine Aussage über den Abstand unbeschrifteter Ebenentypen.

## 5. Die beiden Zusatzklassen und (E): Momente und gemeinsamer Lochgraph

### 5.1 Explizite Paarrekonstruktion

[H] Ist Σ die vollständige Menge der q endlichen h=2-Spreizmatrizen im festen Graphchart und V die q−2 sichtbaren Matrizen (ggf. inkl.0), so läuft für jeden w≠0 die Auswertung Aw, A∈Σ, bijektiv durch Fₚ². Daher sind ΣA=0 und Σ(Aw)(Aw)^t=0 über Fₚ. Für die zwei fehlenden Matrizen M,N (p ungerade) ergibt sich

    S=M+N=−Σ_{A∈V} A,
    T(w)=−2Σ_{A∈V}(Aw)(Aw)^t−(Sw)(Sw)^t
        = ((M−N)w)((M−N)w)^t.                    (8)

M−N ist invertierbar. T(e₁) und T(e₂) geben ihre zwei Nichtnullspalten bis auf Vorzeichen; T(e₁+e₂) bestimmt das relative Vorzeichen eindeutig, weil die Kreuzmatrix d₁d₂^t+d₂d₁^t bei unabhängigen Spalten nicht null ist. So erhält man M,N=(S±(M−N))/2. Man prüft abschließend die fehlenden Differenzen. Das ist ein kompletter kleiner Rekonstruktionsalgorithmus für ein Lochpaar; bei gültigen Defizienz-2-Spreizungen folgt seine Existenz bereits aus Bruck (Ü). In gekoppelten Charts darf dasselbe Lochpaar nicht unabhängig gewählt werden.

### 5.2 Globaler Lochgraph und Ergänzungstransport

[H] Für die Sterne i∈J definiere je festem w≠0 einen Multigraphen auf den q−1 Nichtnullwerten Fₚ²: die Kante zu i hat die zwei Endpunkte M_iw,N_iw. Die sichtbaren Kanten Q_ijw sind eine kantenrichtige Färbung des vollständigen Graphen auf den n=q−2 Indizes durch q−1 Farben. Die Färbung ist symmetrisch. Jede Farbe kommt in einem Matching vor, deshalb fehlt sie an einer **ungeraden** Anzahl von Indizes (n ungerade). Der Lochgraph hat also alle Grade ungerade und mindestens 1. Seine Gradzahl ist insgesamt 2(q−2); mindestens (q+1)/2 seiner q−1 Knoten haben Grad 1 (andernfalls sind die übrigen Grade ≥3). Dies ist eine gemeinsame Bedingung an die Lochpaare sämtlicher Sterne, verwandt mit Fables Paritätszählung §3.3, hier in denselben Matrixkoordinaten.

[H] Insbesondere muss die Menge der gemeinsamen Lochmatrizen auf jeden festen Nichtnullkovektor alle Nichtnullwerte liefern; sie darf z. B. nicht in einem gemeinsamen Untergruppenorbit liegen, der eine Gerade invariant lässt. Bei Lochpaaren ausschließlich in einem gemeinsamen semilinearen Normalisator muss jede Normklasse der Multiplikatoren mindestens p+1-mal (mit gerader Gesamtzahl) auftreten. Das schließt eine ganze Reihe einzeln gültiger, aber inkompatibel markierter Lochpakete aus.

[H] **Brücke zu (E), ohne (E) vorauszusetzen:** Wenn N ergänzbar ist, wählt der dünne D in jedem Stern genau eine fehlende Matrix. Für jedes w müssen deren Werte für verschiedene j unterschiedlich sein (im neuen Schnitt entsteht eine partielle Spreizung). Der Lochmultigraph muss also in jedem w eine Wahl verschiedener Endpunkte seiner Kanten besitzen. Dies gilt genau dann, wenn jede Zusammenhangskomponente e≤v hat (Hall bzw. jede Komponente ist Baum oder unizyklisch, parallele Kanten mitzählen). Insgesamt hat der Lochgraph v=q−1 und e=q−2; im positiven Fall gibt es genau eine Baumkomponente. Ein dichterer Bestandteil schließt (E) aus, **nicht** notwendigerweise die Existenz des ursprünglichen Codes.

Ein exaktes Ergänzungskriterium ergibt sich bereits von den zwei Ankercharts a,b. Rekonstruiere deren fehlende Paare mit (8), wähle eine von vier Paarungen A_*,B_*. Der Kandidat D ist der Graph z=xA_*+yB_*. Für jedes i∈J muss die aus (2) errechnete zusätzliche Graphmatrix Q_i* eine der zwei fehlenden Matrizen M_i,N_i sein. Dies ist auch hinreichend: sämtliche Differenzen zu den sichtbaren Q_ij sind dann invertierbar, somit D∩H_i∩H_j=0 für i,j∈J; die Fälle mit a,b sind schon durch die beiden gewählten fehlenden Graphen abgedeckt. Also D dünn, Lemma D liefert die Ergänzung. Das ist Lemma D in einer expliziten gemeinsamen Matrixform, mit den obigen schnellen Filtern und ohne voneinander unabhängige Wahlen der Lochpaarlabels.

[N] Der Kontrollkegelschnitt (A_j=t_j,B_j=t_j⁻¹ für t_j∈K*\{1}) hat Q_ij=t_it_j. Seine fehlenden Graphen im Stern i sind t_i,t_i². Der Lochgraph ist die gerichtungslose Kantenmenge {t,t²} (nach dem einheitlichen w-Wechsel); bei p=7 hat er eine Baumkomponente (16 Knoten,15 Kanten) und eine unizyklische (32,32), mit exakt 25 Blättern. Alle vier Ankerpaarungen werden versucht; genau (1,1) trägt.

Gegenprobe: Die künstlichen symmetrischen Sternpakete in §6 bestehen die Lochparität durch echte kantenrichtige Färbungen, haben aber im Fall p=7 eine Komponente (44,45). Sie sind nicht als additive Fastebene rekonstruierbar, gerade weil (TH) ausfällt. Man kann daraus weder ein Gegenbeispiel zu (E) noch einen MDS-Code folgern.

## 6. Kleine unabhängige Rechnung

[N] `check.py` benutzt nur die Python-Standardbibliothek, modulare 2×2-Operationen und unabhängig literal 4×4-Gauß-Elimination für DD. Keine fremden Suchkataloge, keine Kappenlisten. p=5 mit N=2, p=7 mit N=3 (θ²=N). Die normklassengesteuerten Spreizungen sind direkt konstruiert und alle Differenzen geprüft, nicht aus einem unbekannten Katalog übernommen.

| Test | p=5 | p=7 |
|---|---:|---:|
| alle kanonischen Normwechselmengen (inkl. regulär) |16|64|
| korrekte Lochpaar-Rekonstruktionen (je 3 pro Spreizung) |48|192|
| affine Normparameter-Transporte (6×6 Typen, je 6 Stichproben) mit explizitem singulären DD-Tripel in einem affinen Stück |216/216|216/216|
| beliebige Labeltransporte: zwei selbst gültige Sterne mit paarweise invertierbaren Differenzen auf den gemeinsamen Labels (augmentierende Paarung, je 3 pro Typenpaar) |108/108 rekonstruierte Ankerspreizung negativ|108/108 negativ|
| speziell zwei Sterne mit kohärent K und geerbter Basiskante, Typen {1,2},{1,3},{3,4} |–|36/36 negativ; kleinste gemeinsame K-Kandidatenmenge 20, über der garantierten 15|
| legitimer inverser Kegelschnitt: DD-Tripel |1.771|16.215|
| legitimes Beispiel zur Schranke (N): DD-Teilkonfiguration |6+1|10+1|
| künstlicher symmetrischer Graph mit individuell gültigen Sternen, Parität stimmt, Transport/Hall scheitern |ein expliziter Gegenzeuge|ein expliziter Gegenzeuge|

Die 108/36 sind Stichproben, keine exhaustive Liste aller Labelzuordnungen. Die bedingten Sätze F,N,A stehen auf ihrer Herleitung, nicht auf den Stichproben.

Negativkontrolle: Der künstliche proper-coloring-Kempe-Graph wird mit den regulären Multiplikationsmatrizen gefärbt. Jeder Stern mit 0 ergibt einen echten Defizienz-2-Spreizsatz, die Lochpaarrekonstruktion stimmt. Die erste transportinkonsistente Kante im normalisierten Paket ist (2,3) (beide p). Als Rechenmutant wird die gemeinsame Holonomie weggelassen; dann würde man dieses Paket fälschlich zulassen. Separater Mutant im Kaptest: das irreduzible Tripel aus §4.1 ist bei jedem w ein Kap, aber DD-singulär. Die großen konischen Modelle dienen als positive Kontrolle. Alle Rechnungen verwenden exakte Ganzzahlarithmetik mod p.

## 7. Genaue offene Grenze, Empfehlung

1. **Typunabhängig weiter:** Die Transportformel ist ein exakter Gluing-Test, keine neue Behauptung, dass zwei beliebig vorgegebene Ebenen zusammenpassen. Die fehlenden Informationen sind die kohärenten Markierungen/Labels zweier Sterne. Der dritte Stern und alle folgenden sind danach keine unabhängigen Suchvariablen mehr.
2. **Für die André-Linie:** Man braucht eine Garantie für einen großen regulären Klick in den gemeinsamen Matrixbasen, insbesondere für zwei Sterne mit *wirklich* gleichem K-Träger und geerbter gemeinsamer Kante. Oder man braucht einen Ersatz für (N) bei reparametrisierten gebrochen-linearen Trägern (kanonische Achsen können fehlen). Die Existenz von zwei isomorphen Ebenen oder eines gleich großen Schnittes mit einer regulären Spreizung allein reicht ausdrücklich nicht. Auch eine einzelne André-Ebene ohne Aussage über ihre Nachbarn ist hier nicht ausgeschlossen.
3. **Für (E):** Lochgraph und die Vier-Kandidaten-Gleichung sind exakte bzw. notwendige kleine Tests. Eine allgemeine Erzwingung einer passenden Kandidatenpaarung aus (TH) und den drei Pfadfamilien desselben Stärke-5-Codes wäre ein wirklicher nächster Hebel. Die künstlichen Pakete zeigen, weshalb Parität und lokale Spreizungsbedingungen allein nicht reichen; sie sind keine echten nicht ergänzbaren Fastebenen.

**Abbruch wie beauftragt.** Kein Ausbau der André-Kappenregister, keine vollständige Aufzählung der Ebenen von Ordnung 49. Der typfreie Holonomie- und Normalisatorpreis ist der stärkste hergeleitete Teil; die unbedingte Erzwingung der Trägerlage bleibt offen.

## Reproduktion

ZIP: `check.py`, POSIX-`run.sh`, `ref.txt` ohne Zeitangaben, SHA256SUMS. `run.sh` prüft die Dateihashes, erzeugt die Ausgabe neu und vergleicht byteweise. Vollständiger Lauf mit gesetzt­em PYTHONSAFEPATH: 2,83 Sekunden, Rückgabecode 0; Referenzausgabe byteidentisch. Keine Fremdberichte, keine Netzverbindung beim Lauf, keine Änderungen am Repo. Die Repo-Eingänge (E)/Lemma D, Bruck, DD und ggf. Satz G sind als Ü gekennzeichnet; alle zusätzlichen Transport- und Preislemmata stehen oben unabhängig von einer Katalogliste.

Weitere Fundstellen: [STAERKE5_HALL_OPUS](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_HALL_OPUS.md), [STAERKE5_ANDRE_BAER_OPUS](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/STAERKE5_ANDRE_BAER_OPUS.md), [MDS_QUOTIENTEN_KOPPLUNG_DOT](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/MDS_QUOTIENTEN_KOPPLUNG_DOT.md), [Abnahme 2](https://github.com/Justus42/covering-arrays-theory/blob/1eba26f8ecd66f5aa373dedfd88c43ca3b3ff4a3/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) Nachträge 365, 371, 376. Neuheit in der externen Literatur nicht beansprucht.
