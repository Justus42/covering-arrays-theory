# Stärke 5 – reguläre Träger ohne vorgegebene gemeinsame Markierung

**Ergebnis zuerst:** Die Gleichheit der regulären Träger muss nicht mehr als Eingang vorgegeben werden. Zwei neue geometrische Sätze liefern eine Brücke: (i) Ein Klick von mehr als 2p Sternen, dessen Kanten nur in einem dreidimensionalen Matrixraum liegen, ist bereits ein gemeinsamer körperlinearer Block. (ii) Ein äußerer, nicht körperlinearer Stern eines solchen Blocks trifft **jede** reguläre Spreizung in höchstens 2p der Blockkomponenten, auch bei beliebig markierten (gebrochen-linearen) Trägern. Zusammen mit einer Inzidenzzählung erzwingt das einen gemeinsamen großen regulären Block bei hinreichend vielen Sternen, deren einzelne Spreizungen sich wenig von irgendeiner regulären Spreizung unterscheiden. Für alle Sterne mit höchstens zwei André-Wechseln ergibt sich so eine typ- und markierungsunabhängige Starrheit ab hinreichend großen Primzahlen (p≥29 ohne Achsenannahme). Ordnung 49 fällt damit nicht allgemein. Der verbliebene Eingang ist die Existenz genügend großer *einzelner* regulärer Teilspreizungen; aus G/CT/MR/W allein ist sie weiterhin nicht hergeleitet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz P: Matrix-Hyperraum-Klick mit b>2p ⇒ gemeinsamer K-linearer Block der b dualen Komponenten | H/N | h=2, p ungerade, echte (DD)/(T); ursprüngliche Achsen brauchen nicht K-linear zu sein |
| Satz R*: äußerer nicht-K-linearer Stern trifft beliebigen regulären Träger in ≤2p Blockkomponenten; bei enthaltenem W₀ sogar p+2 | H/N | jede Markierung; vollständige oder partielle additive Fastebene; kein Ebenentyp |
| Korollar R*: Block >2p+d ⇒ alle Sterne K-linear, wenn jeder Stern außerhalb des Blocks eine reguläre Spreizung mit ≤d sichtbaren Ausnahmen besitzt | H | Ersatz für die typ-/markierungsabhängige Normalisatorfolge, keine Normklassenannahme |
| Satz I: N lokal dichte reguläre Träger in einem gemeinsamen Chart ⇒ ein körperlinearer Block der Größe ≥N−p+2−7d, unter der angegebenen Schwelle | H/N | Träger dürfen anfangs sämtlich verschieden sein |
| Satz A*: adaptiver gemeinsamer Anker; bei höchstens r Reguluswechseln je Stern folgt gemeinsamer großer Träger für r=1,2 ab p≥13,23; vollständige Starrheit ab p≥17,29 | H/N | alle q Sterne, arbitrary marking; bedingt auf tatsächliche lokale Nähe zu regulärer Spreizung; für vorgegebenen geeigneten Anker schärfere Schwellen p≥11,19 bzw. p≥13,23 |
| Unbedingter gemeinsamer Körperträger und vollständiger André-Ausschluss bei Ordnung 49 | offen (V) | genaue Grenze §6 |

Lesestand: Merge [#900](https://github.com/Justus42/covering-arrays-theory/pull/900), `51c29756cf99daf298bb15cc366431822db28db1`, Mergezeit 30.12.2026 13:49:10 UTC vor Beginn geprüft. Repo nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf, neue Herleitungen noch nicht fremd gegengelesen. Keine André-Kappenregister, kein Kataloglauf.

## 0. Eingänge und Markierungen

[Ü] Ausgangspunkte sind [STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/51c29756cf99daf298bb15cc366431822db28db1/docs/fernziel/STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md) (Nachtrag 379, dort T/F/N/A49) sowie [STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/51c29756cf99daf298bb15cc366431822db28db1/docs/fernziel/STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md) (Nachtrag 380, G/CT/MR/W). Wir arbeiten mit h=2, q=p², einer wirklichen additiven Fastebene N, dual einem q-elementigen Pseudo-Bogen aus zweidimensionalen Fₚ-Unterräumen L_i eines 6D-Raums; je drei bilden eine direkte Summe. Die gemeinsame Stärke-5-Normalform G liefert diese Daten nach (MR) k=1; ihre drei Familien dürfen über die gemeinsamen Transporte gewählt und umgeankert werden. Die neuen Sätze benötigen bereits diese einzelnen wirklichen Fastebenen. Sie sind also Folgerungen aus G/CT/MR/W, nutzen aber die stärkeren gemischten Ränge k=2,3 nicht zusätzlich. Genau darin liegt auch ihre Grenze.

Der *Stern i* ist die durch Bruck vervollständigte Spreizung im dualen Quotienten N^*/L_i; die q−1 sichtbaren Komponenten sind die Bilder der anderen L_j. Regularität und die Anzahl gemeinsamer Komponenten zweier Spreizungen sind unter Dualität und Markierungswechsel invariant. Eine reguläre Spreizung ist eine von K-Linien einer F_{p²}-Struktur auf dem 4D-Raum. Bei zwei gemeinsamen markierten Achsen erscheinen ihre Graphmatrizen als 2D-Fₚ-linearer Teilraum L⊂M₂(Fₚ), dessen Nichtnullmatrizen invertierbar sind. Ist G∈L invertierbar, macht z.B. G⁻¹L daraus einen eingebetteten Körper: Er enthält I und einen Nichtskalar M; die Invertierbarkeit aller Nichtnullkombinationen erzwingt irreduzibles quadratisches Minimalpolynom von M.

[H] Nützliche elementare Schnittgrenze (auch Eingangslemma in Korollar A): Zwei verschiedene reguläre Spreizungen in PG(3,p) schneiden sich in höchstens p+1 Komponenten. Bei mindestens drei gemeinsamen Komponenten normiere zwei auf die Achsen und eine auf I. Die beiden Spreizungen werden dann zu verschiedenen 2D-Körpern in M₂, deren Schnitt genau Fₚ I ist, da ein gemeinsamer Nichtskalar den Körper erzeugt. Das ergibt p endliche Graphen einschließlich 0, plus die senkrechte Achse. Bei weniger als drei gemeinsamen Komponenten ist die Schranke trivial.

Fixiere zwei alte Anker und übernehme die zusammenhängende Matrixkarte aus T:

    H_j = {z=x A_j+y B_j},          j∈J, |J|=q−2,
    Q_ij = −(A_j−A_i)(B_j−B_i)⁻¹,
    DD: [ A_j−A_i  A_k−A_i ; B_j−B_i  B_k−B_i ] invertierbar.

Die Q sind symmetrisch in i,j, nicht notwendig als Matrizen symmetrisch. An jedem Stern sind alle sichtbaren Q_ij (j∈J\{i}) verschieden, nichtnullig und haben invertierbare Differenzen. Alle folgenden Änderungen an A/B oder Q betreffen die ganze Karte gemeinsam.

## 1. Satz P: ein dreidimensionaler Matrix-Hyperraum erzwingt einen K-Block

**Satz P [H].** Sei B⊆J mit b=|B|>2p. Liegen alle Q_ij, i,j∈B, in demselben 3D-linearen Matrixunterraum Π⊂M₂(Fₚ), dann sind die dualen Komponenten L_i, i∈B, bereits K-Linien bezüglich *einer gemeinsamen* F_{p²}-Struktur auf N^*. Insbesondere kann man bei Wahl zweier neuer Anker innerhalb B die übrigen b−2 Punkte in einer gemeinsamen Körperkarte darstellen. Die alten Anker a,b müssen dabei nicht K-linear sein.

### 1.1 Reduktion der Matrixebene auf Symmetrie

[H] Jede lineare Hyperfläche Π ist durch eine Matrix der dualen Bilinearform `tr(Rᵗ Q)=0` gegeben. Hat diese Matrix Rang 1, ist Π durch gemeinsame invertierbare Links-/Rechtsänderungen äquivalent zu q₂₂=0. In diesem Raum ist det Q=−q₁₂q₂₁. Die Nichtnullmatrizen eines Sterns in Π haben beide Koordinaten nichtnullig, und invertierbare Differenzen erzwingen verschiedene q₁₂-Werte. Höchstens p−1 solcher Kanten pro Stern, also b≤p. Dies widerspricht der Voraussetzung.

Hat R Rang 2, können wir Π in den Raum der symmetrischen 2×2-Matrizen verwandeln (Normalform q₁₂−q₂₁=0 mit invertierbarer Normalmatrix). Gemeinsame Änderungen Q↦PQR entsprechen in der T-Karte A↦PA, B↦R⁻¹B. Sie bewahren sämtliche DD-Eigenschaften. Daher sei Q_ijᵗ=Q_ij. Dies ist wegen der Invertierbarkeit von ΔB äquivalent zu

    (ΔB)ᵗ ΔA = (ΔA)ᵗ ΔB.

Schreibe X_j als gestapelte 4×2-Matrix [A_j;B_j], ihre zwei Spalten als (x_j,y_j). Auf W=Fₚ⁴ sei ⟨ , ⟩ die symplektische Form mit Matrix [0 I;−I 0]. Dann lautet die obige Gleichung

    Qform(X_j−X_i) = ⟨x_j−x_i, y_j−y_i⟩ = 0.               (P1)

Nach Verschiebung eines festen X_o auf Null folgt: Der Raum S=span{X_i−X_o:i∈B} ist total singulär für die quadratische Form `Qform(x,y)=⟨x,y⟩` auf W⊕W. Denn auch die Polarformen zwischen allen Erzeugern verschwinden. Die Form ist nichtentartet und gespalten, daher dim S≤4. Explizite Erweiterung auf 4D: Ist V die erste Projektion von S in W, so ist der Kern dieser Projektion in V^⊥ enthalten. Addiere {0}⊕V^⊥ zu S. Das ergibt eine total singuläre Erweiterung S' der Dimension dim V+dim V^⊥=4.

### 1.2 Kein singuläres Projektionsbüschel bei mehr als 2p Punkten

[H] Für jede Spaltenrichtung w≠0 ist X↦Xw eine lineare Abbildung S'→W. Die b Punkte X_i w bilden dort ein Kap: Verschiedenheit und Kollinearität von drei Punkten würden jeweils eine Rangverletzung in DD ergeben (bei einer Kollinearität `(X_j−X_i)w=λ(X_k−X_i)w`).

Hat eine solche Auswertung Rang ≤2, ist b≤p+1. Denn in einer affinen 2-Ebene über Fₚ hat ein Kap höchstens p+1 Punkte für p ungerade: p+2 Punkte hätten an jedem Punkt ausschließlich Sekanten, keine Tangente; durch einen Außenpunkt würden somit alle nichtleeren Schnittlinien je zwei Punkte enthalten, Widerspruch zur ungeraden Menge. Kleinere Ränge liefern noch schärfere Grenzen.

Angenommen eine Auswertung hat Rang 3. Mache sie durch gemeinsame Änderung der zwei Spaltenkoordinaten zur ersten Projektion. Die totale Singularität bleibt erhalten (Qform wird nur durch die Determinante der Spaltenänderung skaliert). Sei V ihre 3D-Bildmenge; der eindimensionale Kern ist {0}⊕⟨b₀⟩, mit V=b₀^⊥. Definiere die alternierende Bilinearform α auf V durch

    α(x,x')=⟨x,y'⟩ für (x',y')∈S'.

Die Wahl von y' ist modulo ⟨b₀⟩ eindeutig und α(x,x)=0. Falls α(b₀,·)=0 ist, steigt α auf V/⟨b₀⟩ ab. Dort sind alle alternierenden Formen proportional; daher gilt α=λ ⟨ , ⟩|_V. Folglich y'−λx'∈V^⊥, und eine andere Auswertung hat Rang höchstens 1. Dieser Fall scheitert bereits.

Andernfalls setze V₀=ker α(b₀,·), dim V₀=2. V₀ enthält b₀ und liegt in b₀^⊥, also ist V₀ eine lagrangesche Ebene (V₀^⊥=V₀). Auch α|_{V₀}=0, weil b₀ darin eine Radikalrichtung ist. Deshalb gilt für alle (x,y)∈S' mit x∈V₀: y∈V₀^⊥=V₀. Nähmen drei der b Punkte denselben Wert α(b₀,x_i)∈Fₚ an, lägen die beiden Differenzmatrizen mit **beiden** Spalten in V₀. Ihre zusammengefügte 4×4-DD-Matrix könnte nicht invertierbar sein. Höchstens zwei Punkte pro Wert, somit b≤2p.

**Folgerung:** Bei b>2p hat jede Auswertung des 4D-Raums S' Rang 4. Insbesondere gibt es keinen singulären Kronecker-Zweig; im Prüfer wird ein 4D-singuläres Gegenmodell mit allen Auswertungsrängen 3 und der expliziten Zweiraum-Grenze nachgerechnet.

### 1.3 Das reguläre Büschel ist ein Körper

[H] Jetzt ist S' Graph einer linearen Abbildung T:W→W, also y=T x. Die Total-Singularität ⟨x,T x⟩=0 bedeutet, dass T symplektisch selbstadjungiert ist. Die Matrizen J(T−tI) sind alternierende 4×4-Matrizen, deren Determinante das Quadrat ihres Pfaffians ist (direkte 4×4-Identität). Weil det J=1, hat das charakteristische Polynom von T die Form f(t)² mit f monisch quadratisch. Alle Auswertungen haben Rang4, insbesondere T−λI für jeden λ∈Fₚ. Somit ist f irreduzibel.

Das Minimalpolynom kann nicht f² sein: Dann gäbe es einen zyklischen Vektor v (wähle f(T)v≠0; sein Annullator hat notwendigerweise Grad4), und ⟨T^i v,T^j v⟩=⟨v,T^{i+j}v⟩=0 für alle i,j, weil T selbstadjungiert, die Form alternierend und p ungerade ist. Dies widerspricht der Nichtentartung auf W. Also f(T)=0. K=Fₚ[T] ist ein Körper von p² Elementen.

In N^*=Fₚ²⊕W sind die L_i nach der Verschiebung gerade die 2D-Räume mit Spalten `(e₁,x_i)ᵗ,(e₂,T x_i)ᵗ` (gemeinsame Vorzeichen im Dualchart unerheblich). Gib dem ersten Summanden den Begleitoperator T₀ von f mit T₀e₁=e₂; auf W wirkt T. Dann sind alle b Räume unter T₀⊕T invariant und sind also jeweils K-Linien. Das ist Satz P.

[N] Wichtiges Hindernis: Satz P macht den Block körperlinear, **nicht** automatisch die beiden alten Achsen. Das echte partielle Modell in §5.2 hat bei p=7 bereits b=21>2p, sämtliche Q in einer 3D-Ebene, aber die Q-Sterne selbst haben Rang3 und keinen regulären 2D-Gesamtträger im alten Chart. Die Neumarkierung innerhalb des Blocks ergibt wieder K-Matrizen. Deshalb ist die Achsensynchronisation in §3 kein bloß formaler Schönheitsfehler.

## 2. Satz R*: jeder äußere Stern hat einen universellen Preis in jedem regulären Träger

Dies ersetzt die Normklassen-Beschränkung von Satz N durch eine intrinsische geometrische Schranke, auch wenn ein regulärer Träger nach dem Achsenwechsel gebrochen-linear erscheint.

**Satz R* [H].** Sei V=K³ (als 6D-Fₚ-Raum) und B eine Teilmenge eines echten additiven Pseudo-Bogens, deren Elemente K-Linien sind. Sei u ein weiteres Element, das **keine** K-Linie ist. Im Quotienten V/L_u kann jede beliebige reguläre Spreizung R höchstens 2p der sichtbaren Komponenten aus B enthalten. Präziser:

* Falls R den ausgezeichneten Raum W₀=K L_u/L_u enthält, höchstens p+2.
* Falls R W₀ nicht enthält, höchstens 2p.

Da p≥3, gilt p+2≤2p. Somit ist **2p** die gemeinsame Schranke, unabhängig von der Lage von W₀.

### 2.1 Die ausgezeichnete Baer-Ebene im Quotienten

[H] Da L_u keine K-Linie ist, hat Z'=K L_u K-Dimension 2. Wähle eine Fₚ-Basis e₁,e₂ von L_u; sie ist K-linear unabhängig. Ergänze um e₀ zu einer K-Basis von V. Dann ist L_u=Fₚ e₁⊕Fₚ e₂. Schreibe K=Fₚ(θ), θ²=N nonsquare. Im Quotienten W=V/L_u gilt

    W = K e₀ ⊕ W₀,       W₀=Z'/L_u ≅ Fₚ².

Höchstens ein Element B kann in Z' liegen (sonst lägen drei 2D-Komponenten einschließlich L_u im selben 4D-Raum, gegen DD). Falls eines dort liegt, projiziert es genau auf W₀. Jedes andere j∈B entspricht einer affinen K-Koordinate (x,y)∈K² mit L_j=K(e₀+x e₁+y e₂). Die Projektionskomponente ist Graph der Fₚ-linearen Abbildung

    λ ↦ (Im(λx), Im(λy)),     λ∈K.

Da für x=a+bθ, λ=s+tθ der Ausdruck Im(λx)=sb+ta ist, ist die Abbildung

    (x,y) ↦ Graphmatrix M(x,y)

eine **Fₚ-lineare Bijektion K²≅M₂(Fₚ)**. Die affinen Punkte aus B sind ein K-Kap (keine drei K-kollinearen Punkte), da die ursprünglichen K-Linien beliebiger drei eine direkte Summe bilden.

### 2.2 Regulärer Träger mit W₀

[H] Enthält R den Raum W₀, so bilden die Graphmatrizen der übrigen R-Komponenten in dieser Karte eine affine Fₚ-Ebene der Dimension 2: wähle zunächst eine andere R-Komponente als Komplement, dann ist der Graphensatz eine 2D-Divisionsmatrixfamilie; bei beliebigem festen Komplement kommt eine Translation sowie eine Links-/Rechts-Basisänderung hinzu. Unter der obigen Bijektion liegen die entsprechenden j in einer affinen Fₚ-Ebene in AG(2,K). Diese hat höchstens p+1 Punkte des K-Kaps, denn jede Fₚ-Gerade liegt in einer K-Geraden; ist sie selbst eine K-Gerade, sogar höchstens zwei. Mögliches Element W₀ hinzu ergibt ≤p+2.

### 2.3 Regulärer Träger ohne W₀: der gebrochen-lineare Fall

[H] Identifiziere nun W mittels der **eigenen** Feldstruktur von R mit K'², K'=F_{p²}, nicht notwendigerweise identisch mit der ursprünglichen Feldstruktur K. W₀ ist keine R-Komponente. Deshalb ist jede Fₚ-Basis von W₀ K'-linear unabhängig; wähle diese als K'-Basis und schreibe W₀=Fₚ². Ein mögliches Komplement ist θ' Fₚ², (θ')²=N'. Die R-Komponenten disjunkt zu W₀ sind genau die K'-Geraden mit Steigung z=a+bθ', b≠0. Schreibe einen Punkt darauf als (u+vθ',z(u+vθ')). Die Imaginärkoordinaten sind (v,b u+a v); die Realanteile sind (u,a u+N'b v). Die entsprechende Graphmatrix lautet

             [ −a/b        1/b ]
    G(a,b) = [ bN'−a²/b    a/b ].                          (R*)

**Alle** diese Graphmatrizen liegen im selben linearen Hyperraum tr G=0 (sogar det G=−N'). Es sind q−p Graphen; die Rechnung setzt keine kanonischen André-Achsen voraus. Rückwechsel zur fest gewählten Graphkarte mit derselben senkrechten Komponente W₀ ist eine affine invertierbare Transformation der Matrizen: Änderung des horizontalen Komplements gibt einen additiven Term, Änderungen der Domänen-/Zielbasis geben Links-/Rechtsmultiplikation. Daher liegt die ganze gebrochen-lineare Familie in einem affinen Fₚ-Hyperraum.

Unter der Bijektion M(x,y)⁻¹ entsteht ein affiner 3D-Fₚ-Hyperraum in K². Jeder solche Hyperraum ist von der Form

    Tr_{K/Fp}(α x + β y)=c,    (α,β)≠(0,0).

Die Darstellung folgt aus der nichtentarteten Trace-Paarung. Er besteht damit aus genau p parallelen K-Geraden, je zwei Kap-Punkte. Also ≤2p Punkte. Ein B-Element, das auf W₀ abgebildet wird, kann hier nicht in R liegen. Damit ist R* vollständig hergeleitet.

[N] Die Formel (R*) wird unten sowohl als Inversionsrechnung der Imag-/Realblöcke als auch als Trace-Hyperraum nach 40 verschiedenen zulässigen Kartenänderungen nachgerechnet. Die Zerlegung in p K-Geraden wird durch die tatsächlichen K-Richtungen und Fasergrößen unabhängig kontrolliert.

### 2.4 Konsequenzen

[H] Ist bei jedem äußeren Stern u mindestens eine reguläre Spreizung R_u bekannt, die höchstens d seiner q−1 sichtbaren Komponenten verfehlt, so würde R_u mindestens |B|−d der B-Komponenten enthalten. Daher

    |B| > 2p+d  ⇒  kein äußerer nicht-K-linearer Stern.     (R*1)

Wenn bei jedem äußeren Stern die sichtbaren Komponenten in der Vereinigung von höchstens zwei regulären Spreizungen liegen (nicht notwendig beide durch die ausgezeichneten Achsen!), gilt nach der feineren Schranke

    |B| > 4p  ⇒  kein äußerer nicht-K-linearer Stern.         (R*2)

Für p≥3 enthält jeder der zwei Träger ≤2p B-Komponenten. Ein doppelt gezählter W₀-Punkt hilft nicht. Damit liefert R* einen neuen Ersatz für N, gerade für gebrochen-lineare Träger: Er verlangt weder gleiche Normalisatoren der Nachbarn noch kanonische Achsen. Der alte Satz N kann in seinen engeren Lagen zahlenmäßig schärfer sein; hier ist der Vorteil das geometrisch invariant formulierte Kriterium.

[H] Zusätzlich eine Typ-freie Grenze, ohne jede reguläre Annahme an Außenschnitten: Ist u nicht-K-linear, dann ist |B|≤q−p+1. In der affinen K-Ebene K² complementär zur K-Geraden im Unendlichen Z' dürfen die Sekanten der affinen B-Punkte keine der p+1 Baer-Richtungen treffen, die L_u schneiden. Sonst wäre L_j+L_k+L_u nicht direkt. Liegt ein weiterer B-Punkt im Unendlichen, verbietet er eine zusätzliche Richtung (er liegt außerhalb der Baer-Richtungen, da disjunkt zu L_u). Schreibe h=0 oder1 für diesen Punkt. An jedem der übrigen |B|−h Punkte sind also höchstens q−p−h Richtungen für andere Punkte frei, und jede wird höchstens einmal benutzt. Damit |B|−h−1≤q−p−h. Bei |B|≥q−p+2 ist der ganze Pseudo-Bogen notwendig K-linear, selbst ohne R*1/R*2.

## 3. Satz I: dichte reguläre Träger erzwingen einen gemeinsamen Körper

### 3.1 Lokale Trägerlage, ohne gleiche Träger anzunehmen

[H] Fixiere eine beliebige gemeinsame Ankerwahl a,b. Es gebe eine Teilmenge I₀⊆J mit N=|I₀| Sternen, jede mit einer regulären Spreizung, die beide Achsen enthält und höchstens d sichtbare Komponenten außerhalb besitzt. In der gemeinsamen Q-Karte ist der jeweilige reguläre Teilträger also ein 2D-Divisionsmatrixraum K_i, projektiv eine externe Gerade ℓ_i in PG(M₂(Fₚ)). Die Räume K_i können völlig verschieden sein. Definiere

    i ↔ j  :⇔  Q_ij ∈ K_i ∩ K_j.

Jede gerichtete Liste i hat höchstens d schlechte Kanten. Im ungerichteten Graphen sei b_i die Anzahl fehlender Nachbarn innerhalb I₀. Dann Σ b_i ≤ 2Nd. Solange N−1>2d, gibt es eine gegenseitig gute Kante ij mit b_i+b_j≤4d. Begründung: Der gewichtete Mittelwert der b_i mit Gewichten N−1−b_i ist höchstens ihr gewöhnlicher Mittelwert (negative Kovarianz, bzw. Σb_i²≥(Σb_i)²/N). Der mittlere Wert von b_i+b_j über die vorhandenen Kanten ist also ≤4d.

Sind K_i=K_j, ist das Ziel eines kohärent gleichen Trägers mit geerbter gemeinsamer Kante bereits erreicht. Nach Satz F aus Nachtrag 379 bilden i,j mit ihren gemeinsamen K-Nachbarn einen K-Klick; in der ganzen Menge J mindestens q−2−2d Punkte, und mit den beiden Ankern mindestens q−2d K-Linien.

Seien nun K_i≠K_j. Die beiden externen Geraden ℓ_i,ℓ_j schneiden sich in dem projektiven Punkt [Q_ij] und spannen eine Ebene Π. Jeder gemeinsame gegenseitig gute Nachbar k hat eine Gerade ℓ_k, die sowohl ℓ_i als auch ℓ_j trifft. Ist sie nicht in Π, muss sie beide im selben Schnittpunkt treffen (elementare Geradeninzidenz in PG(3,p)). Am Stern i sind die Q_ik verschieden. Auf der einen projektiven Matrixrichtung [Q_ij] gibt es p−1 Nichtnullmatrizen, eine davon bereits für j. Daher höchstens p−2 solche gemeinsamen Nachbarn außerhalb Π. Repetierte Träger stören dieses Argument nicht: Gleichheit mit ℓ_i oder ℓ_j bedeutet, dass der Träger in Π liegt.

Es bleiben somit einschließlich i,j mindestens

    N' ≥ N−p+2−b_i−b_j ≥ N−p+2−4d                        (I1)

Sterne, deren reguläre Träger in **derselben dreidimensionalen Matrixebene** Π liegen. Die beiden Ausgangssterne i,j sind mit allen diesen Sternen bereits gegenseitig gut verbunden. Eine Kante zwischen zwei dieser Sterne liegt in Π, sobald sie auch nur an einem der beiden Endpunkte in dessen Träger liegt. Folglich hat jeder Stern unter dieser Teilmenge höchstens d Kanten außerhalb Π (nicht 2d).

### 3.2 Von einem fast vollständigen Hyperraum-Klick zum Körperblock

[H] Für einen Rang-1-Hyperraum ist schon ein kompletter Klick >p unmöglich (vgl. §1). In der vorliegenden Lage hätte jeder Stern aber in Π mindestens N'−1−d paarweise komplementäre Nichtnullmatrizen, also N'−1−d≤p−1. Falls die untere Schranke

    B₀ = N−p+2−7d  > 2p                                  (I2)

gilt, widerspricht N'≥B₀+3d dieser Grenze; somit ist der Hyperraum Rang2 und kann wie in Satz P symmetrisch normiert werden.

Benutze i als Nullanker j als erste nichtnullige Differenz X_j−X_i. Alle N' Punkte sind mit beiden schon durch Π-Kanten verbunden. Halte eine wachsende Liste paarweise Π-verbundener Anker, deren Differenzen linear unabhängig sind. Falls unter den mit sämtlichen Ankern Π-verbundenen Punkten einer außerhalb des linearen Spanns liegt, füge ihn hinzu, verwerfe höchstens d weitere Punkte (seine fehlenden Π-Kanten). Die Unterschiede der Anker bilden nach P1 einen total singulären Raum, daher Dimension höchstens4. Vom Anfang mit zwei Ankern können höchstens drei neue unabhängige Anker hinzukommen. Danach liegen alle verbliebenen Punkte im Span (wenn dim4 erreicht ist, folgt dies auch aus Selbstorthogonalität). Weil der Span total singulär ist, haben **alle** Paare der verbliebenen Punkte Π-Kanten. Damit gibt es einen wirklichen Π-Klick mit mindestens

    b ≥ N'−3d ≥ B₀.

Unter I2 liefert Satz P daraus einen gemeinsamen körperlinearen Block, ohne die Hypothese gleicher Träger. Das ist Satz I. Es ist eine kurze Inzidenz-/Dimensionsargumentation; sie verlangt keine Aufzählung aller externen Geraden oder Ebenentypen.

### 3.3 Erzwingung der *ursprünglichen* gemeinsamen Achsen

[H] Wenn zusätzlich

    B₀ ≥ max(2p+1, d+p+3),                                 (I3)

gilt, ist sogar die ursprünglich verlangte Gleichheit eines Trägers in den **alten** kohärenten Achsenbasen erzwungen. Denn für jeden Stern i im neuen K-Block B liegen b−1 sichtbare Komponenten in dem vom K-Block induzierten regulären Träger. Sein ursprünglich gewählter regulärer Träger verfehlt höchstens d davon. Wegen b−1−d>p+1 müssen die beiden regulären Träger gleich sein (Schnittgrenze §0). Insbesondere enthält der induzierte Träger beide alten Achsen, also die Quotientenbilder von L_a,L_b.

Sei T' die gemeinsame K-Operation auf V=N^* aus P. Für i∈B bedeutet die Invarianz des Bildes von L_a modulo L_i, dass T'L_a⊆L_a+L_i. Für zwei verschiedene i,j∈B ist (L_a+L_i)∩(L_a+L_j)=L_a, nach der Dreierunabhängigkeit. Also T'L_a⊆L_a und genauso T'L_b⊆L_b. Die alten Anker sind selbst K-Linien. In der alten (A,B)-Karte kann die gesamte Basiswahl nun K-linear erfolgen; dies ändert Q nur durch gemeinsame invertierbare Links-/Rechtsmatrizen, da die Verschiebung des z-Abschnitts aus den Differenzen wegfällt. Alle Kanten innerhalb B gehören folglich zu **demselben wirklichen gemeinsamen 2D-Divisionsmatrixraum**; durch Normierung einer beliebigen Kante wird es ein Körper K.

Damit greifen die Eingänge F/N ohne weitere Vermutung über gleich markierte reguläre Träger. Für Korollar A bleibt dessen kanonische Zweitträgerbedingung erforderlich; R*1/R*2 umgehen sie auf einem anderen Weg.

Bemerkung: Im Zweig gleicher gegenseitig guter Träger liefert der alte F-Preis mindestens q−2d K-Linien, also noch mehr als I2/I3. In der Herleitung wurden keine globalen Familien von Ebenen als isomorph angenommen.

## 4. Satz A*: Ankerwahl ohne kanonische Markierung und Familienfolge

### 4.1 Adaptive Anker

[H] Angenommen, jeder der q Sterne der Fastebene besitzt eine reguläre Spreizung, die höchstens d der q−1 sichtbaren Komponenten verfehlt. Keine Achse ist vorgegeben. Für jeden Stern gibt es mindestens `C(q−1−d,2)` Paare sichtbarer Komponenten in seinem gewählten Träger. Summiere über alle q Sterne und mittlere über die `C(q,2)` möglichen Ankerpaare. Für mindestens ein Paar a,b tragen damit mindestens

    N ≥ ceil((q−1−d)(q−2−d)/(q−1))
      = q−2−2d + ceil(d(d+1)/(q−1))                       (A*1)

der übrigen Sterne reguläre Spreizungen, die diese beiden Achsen enthalten. Alle diese Träger erscheinen im selben T-Chart als lineare 2D-Matrixräume, egal wie ihre andere regularisierte Hälfte markiert wäre. Damit gilt Satz I.

Aus A*1 und I3 folgt eine explizite ausreichende Bedingung für das gesuchte Paar. Aus I2 und R*1 ergibt sich darüber hinaus:

    ceil((q−1−d)(q−2−d)/(q−1)) − p + 2 − 7d > 2p+d
        ⇒ die ganze Fastebene ist K-linear.               (A*2)

Denn der aus I erhaltene Block wird nach R*1 vollständig, wenn ein äußerer Stern seine reguläre Spreizung mit höchstens d Ausnahmen besitzt. Sollte ein Stern mit d kleiner als diese Schwelle ursprünglich nichtregulär sein, ist die angenommene Fastebene unmöglich. Die Voraussetzung N−1>2d und die >2p-Bedingung von P folgen aus der stärkeren Ungleichung A*2. Auch der direkte Zweig mit anfangs schon gleichem Träger ist durch denselben Preis gedeckt.

Die eigentliche hinreichende Annahme ist **nur** genügend viele lokal große reguläre Teilspreizungen in einem geeigneten Chart (für Satz I/I3), bzw. hierzu eine Außenbedingung nach R*1 oder R*2. Es wird keine globale Gleichheit, keine geerbte gemeinsame Kante und kein normalisierter Ebenentyp vorausgesetzt. A*1 ist eine Möglichkeit, sie aus einer rein markierungsfreien Annahme zu gewinnen. Ich beanspruche nicht, dass die numerischen Konstanten oder diese Annahme optimal/notwendig sind.

### 4.2 Konkrete Familien

[H/Ü] Bei einer André-Ebene (Ordnung p²) mit höchstens r gewechselten Normklassen gegenüber der dominanten regulären Spreizung gilt d≤r(p+1), unabhängig von der Wahl der markierten Achsen. Das gilt auch für Hall (r=1). Allgemeiner: Wird eine Spreizung aus einer regulären Spreizung durch höchstens r Regulus-Ersetzungen gebildet, sind nach r Schritten höchstens r(p+1) Komponenten außerhalb der ursprünglichen Spreizung vorhanden. Das reicht; es muss nicht dieselbe Ersatzfamilie bei verschiedenen Sternen sein. Es handelt sich somit auch um eine Aussage für subreguläre Spreizungen mit beschränkter tatsächlicher Änderung, nicht nur für die Standard-André-Schreibweise. Bei vielen Reguluswechseln geht der Preis nicht auf. Für Fastkörper mit ungefähr halbierten Normklassen ist d≈(q−1)/2, also ist diese generelle Schranke nicht ausreichend.

Bei d=r(p+1) ergibt sich die folgende **ausreichende** Schwellentafel (nur ungerade Primzahlen; keine Behauptung über die kleinste mögliche Schwelle):

| Alle betrachteten Sterne | gemeinsamer Träger/K-Klick nach I3 | vollständige Starrheit mit R*1 |
|---|---:|---:|
| r≤1, vorgegebenes Achsenpaar in allen gewählten Trägern | p≥11 | p≥13 |
| r≤2, vorgegebenes Achsenpaar in allen gewählten Trägern | p≥19 | p≥23 |
| r≤1, beliebige Markierungen, Ankerwahl über A*1 | p≥13 | p≥17 |
| r≤2, beliebige Markierungen, Ankerwahl über A*1 | p≥23 | p≥29 |

Herleitung der Schwellen ohne Rundungsannahme: Für vorgegebenes Achsenpaar N=q−2 ist B₀=q−p−7d. Für adaptive Anker genügt die schwächere Schranke B₀≥q−p−9d. Die Ungleichungen I3 bzw. B₀>2p+d folgen dann aus quadratischen Ungleichungen; z.B. im adaptiven Zweig für vollständige Starrheit genügt p²−(10r+3)p−10r>0, ab den angegebenen Primzahlen monoton erfüllt. Dieselbe Auswertung unter genauer Rundung wird im Prüfer ausgegeben (bei André kann man R*2 verwenden; die tabellierten Primzahlschwellen ändern sich dadurch nicht).

**Einordnung:** Für p≥29 ist jetzt die Lage ausgeschlossen, dass sämtliche Sternspreizungen einer additiven q-Fastebene jeweils durch höchstens zwei Regulus-Ersetzungen aus regulären Spreizungen entstehen und mindestens eine davon tatsächlich nichtregulär ist – **ohne irgendeine gemeinsame Ausgangsmarkierung**. Für Hall ist bei p≥7 ohnehin der stärkere repo-interne Ausschluss bekannt (Nr. 432); hier ist der Nutzen das verallgemeinerbare geometrische Werkzeug und die Erweiterung auf substanzielle schwach subreguläre Familien. Bei p=7 und André r=2 reichen die globalen d-Bilanzen leider noch nicht. Sind zwei kohärent markierte Ausgangsträger zufällig gleich, bleibt das alte konkrete A49 bei seinen kanonischen Voraussetzungen die stärkere spezielle Aussage.

[Ü/V] Für die ursprüngliche Stärke-5-Frage: Falls alle Dreierschnitt-Sternspreizungen in den jeweils drei Fastebenen eines Dreierschnitts die A*2-Voraussetzung erfüllen, macht der neue Satz alle drei Fastebenen körperlinear/regulär. Einmal reguläre Ableitung ⇒ ergänzbar nach Steinke (als Literatureingang aus `STAERKE5_ADDITIV_FABLE.md` §2.4, P25, dort über Penttila–Van de Voorde zitiert; hier nicht neu im Original geprüft). Zusammen mit S5/RA ergibt sich daraus bedingt auf diesen übernommenen Eingang ein Ausschluss solcher **Familien** vollständiger additiver Stärke-5-Codes. Das ist keine neue unbedingte (E)-Behauptung, und die allgemeinere (E)-Route wird in diesem Auftrag nicht fortgesetzt. Die neue intrinsische Starrheit selbst hängt nicht an Steinke.

### 4.3 Kern und Normalisator

[H] Der reguläre Fall (Kern F_{p²}) erfüllt d=0. Für ein rein einseitiges großes Feldskalaren-Untergrüppchen gibt es ebenfalls eine klare genügende lokale Bedingung: In einem Chart mit zwei fixierten Achsen wirke H≤K* durch Graphmatrix A↦h A. Dann ist für jede Nichtnullmatrix A der H-Orbit frei, liegt in der 2D-Divisionsmatrixfamilie K A und enthält |H| Komponenten; mit den Achsen besitzt der reguläre Träger mindestens |H|+2 Komponenten. Also d≤q−1−|H|. Insbesondere erzwingt die volle einseitige Gruppe K* bereits die Regularität.

Die Größe eines Kernnormalisators **allein** ist nicht ausreichend. Etwa im kanonischen André-Modell bleibt die gesamte lineare Gruppe der Feldkonjugationen A↦h A h⁻¹ für h∈K* erhalten (ihre effektive Wirkung auf Matrizen hat nur p+1 Elemente wegen zentraler Skalare). Die Halbierung nach Normklassen kann trotzdem ungefähr gleich viele Graphen auf zwei verschiedenen regulären Trägern verteilen. In dieser Lage existiert keine fast volle Teilspreizung vom Typ d=O(p): Ein dritter regulärer Träger trifft jeden der beiden alten Träger in höchstens p+1 Komponenten und kann daher nicht mehr als 2(p+1) haben. Ein großer abstrakter Normalisator muss also zusätzlich als genügend große Geometrie wirklicher Komponentenorbits ausgewiesen werden. Für beliebige Ebenen mit Kern Fₚ oder außergewöhnliche Fastkörper ist die erforderliche Annahme hier nicht automatisch nachgewiesen.

## 5. Exakte Tests bei p=5 und p=7

[N] `check.py` und der kleine eigene frühere Arithmetikkern `base.py`, nichts aus den André-Kappenregistern. Literal Gauß-Elimination über Fₚ. Die Größen der Zwischenobjekte sind höchstens q+1 reguläre Komponenten oder kleine direkt konstruierte Pseudo-Bögen.

### 5.1 Echte vollständige lokale Normalform und G/CT/W

Der alte reguläre Kegelschnitt-Chart A_j=t, B_j=t⁻¹ für t∈K*\{1}, q−2 sichtbare Sterne, zwei Anker: vollständiges q-langes lokales N. Alle DD-Tripel gerechnet und T von den ersten zwei Sternen rekonstruiert. Q_ij=t_i t_j, ihre Spanne ist der Körperraum Dimension 2. Zusätzlich drei wirklich gekoppelte Familien des verlängerten RS-Codes der Länge q+1, Dimension 5, mit den exakten C-Pfaden aus Nachtrag 380, §5.1. Die gemeinsame CT und alle Pivot-W-Vergleiche des gewählten Ankerpaars werden gerechnet; 100 reproduzierbare literal MR-Stichproben je k und sämtliche entsprechend markierten Familien (300/300/100). Die volle MR-Eigenschaft dieser positiven Kontrolle folgt analytisch aus Vandermonde. Sie hat drei und nicht zwei endliche Löcher je Stern; kein Zeuge für die vollständige hypothetische Länge q+2.

| p | DD-Tripel in echter q-Fastebene | CT in RS-Kontrolle | W-Pivot-Vergleiche |
|---:|---:|---:|---:|
|5|1771|1386|2520|
|7|16215|6210|11880|

### 5.2 Echte partielle Normalform mit falschen alten Achsen

K=Fₚ(θ), θ² nonsquare. Wähle t=a+bθ mit 1≤b≤(p−1)/2 und u(t)=(t,t²)∈K². Diese Punkte sind ein echtes K-Kap (Parabel); für verschiedene t,s ist die Sekantensteigung t+s nicht in Fₚ. Damit sind alle Sekanten von der Baer-Richtungsmenge Fₚ∪{∞} frei. Nimm als alte Achsen im 4D-Raum die beiden Baer-Teilräume Fₚ² und θFₚ². Aus den zwei Spalten u,θu baue die Matrizen A (Realteile), B (Imaginärteile, fest durch die alternierende 2×2-Form transformiert). Alle Paar-Inversionen und DD folgen bzw. werden direkt nachgerechnet. Diese liefern ein tatsächliches additives **partielles** N mit zwei zusätzlichen nicht-K-linearen Ankern, nicht eine Fastebene der vollen Länge q. Alle alten Q-Sterne spannen einen dreidimensionalen Hyperraum (symmetrische Matrizen), nicht den Körperraum. Die totale singuläre Differenzhülle hat Dimension 4; alle p+1 Auswertungen haben Rang4. Neue Koordinaten mit drei K-linearen Komponenten liefern die gemeinsame Körpermatrixfamilie direkt.

| p | sichtbare K-Punkte | DD-Tripel | alte Sternspannen | Rang nach Neumarkierung |
|---:|---:|---:|---|---|
|5|10|120|3|K-Matrizen für alle 7 übrigen Punkte|
|7|21|1330|3|K-Matrizen für alle 18 übrigen Punkte|

Der p=7-Block überschreitet 2p, ist also eine nichttriviale echte Kontrolle des Satzes P. Er zeigt gleichzeitig, dass die **alten** Anker nicht ohne den zusätzlichen Schritt I3 stabil sind. Es gibt keinen Widerspruch zum Satz I: Diese partiellen Sternregister erfüllen nicht dessen vollständige lokale große-Träger-/Dichteannahmen.

Ein zweiter, rein linearer singulärer Büschelzeuge (keine Behauptung eines vollständigen Pseudo-Bogens) setzt x=(a,c,0,d), y=(e,0,c,−a) in symplektischer Basis. Die total singuläre Hülle hat Dimension4, alle Auswertungen Rang3. Bei gleichem Wert c liegen beide Differenzspalten im festen Zweiraum; der 2p-Mechanismus aus P ist direkt sichtbar.

### 5.3 Tatsächlicher nicht-K-Stern

In K³ wähle den partiellen K-Bogen aus §5.2 mit affine Koordinaten (t,t²) und dazu L_u=Fₚe₁⊕Fₚe₂. Alle literal 6×6-Tripel mit und ohne u gerechnet: insgesamt C(11,3)=165 bzw. C(22,3)=1540, alle unabhängig. Der Quotient W/L_u hat genau die oben angegebenen Graphmatrixbilder.

Zwei reguläre Trägerkonstruktionen, mit bzw. ohne W₀, in je 40 echten Diagrammänderungen (invertierbare Links-/Rechtswechsel und Komplementtranslationsmatrix). Der Trace-Hyperraum der zweiten Art wird direkt und über den Rückwechsel nachgerechnet; sein Urbild teilt sich stets in p K-Geraden mit je p² Punkten. Alle Treffer in den echten partiellen Bogen erfüllen die Schranken.

| p | K-Blockgröße | maximaler Treffer bei R mit W₀ (Stichprobe) | bei R ohne W₀ (Stichprobe) | theoretische Schranken ohne Zusatzpunkt |
|---:|---:|---:|---:|---:|
|5|10|3|2|6 / 10|
|7|21|2|3|8 / 14|

Die Maxima sind **Stichprobenzahlen**, keine Behauptung ihrer Optimalität. Die Schranken p+1/2p für die affinen Punkte folgen aus der Geraden-/Trace-Rechnung, unabhängig davon. Der Satz R* ist deshalb kein Rückschluss aus diesen kleinen Treffern.

### 5.4 Konkrete André-Markierungen und Normalisator-Kontrolle

Für p=5,7 werden echte André-Spreizungen (ein und zwei Normklassen, außerdem halbierter Dickson-artiger Wechsel) konstruiert, alle Differenzen geprüft, dann vier Achsenlagen durch literale 4×4-Basiswechsel betrachtet: kanonische Achsen, beide inherited, gemischt, beide switched. Der dominierende alte reguläre Teilträger hat vor der Markierung bei p=7 für einen Wechsel 40 Nichtnullgraphen bzw. für zwei Wechsel 32; bei p=5 sind es 18 bzw. 12. Bei kanonischen Achsen und beiden inherited bleibt seine Graphspanne Dimension2. Gemischte oder zwei switched Achsen liefern Dimension3, bei p=5, r=1 im letzten Fall sogar Dimension4. Das widerspricht R* nicht: Wenn der senkrechte Raum dem regulären Träger fehlt, ist die Familie in einem **affinen** Hyperraum enthalten, dessen unverschobener linearer Spann Dimension4 haben kann. Wenn der senkrechte Raum dazugehört, aber der horizontale nicht, liegt eine affine 2D-Ebene vor, deren linearer Spann Dimension3 haben kann. Für R* zählt die affine Dimension, nicht der unverschobene lineare Spann.

Die volle Feldkonjugationsgruppe (q−1 invertierbare 2×2-Matrizen, projectiv kleinere effektive Wirkung) erhält auch die halbierten Normklassen. Dies ist eine echte Gegenprobe gegen „großer Normalisator ⇒ nahezu voller regulärer Träger“ in der unpräzisen Formulierung. Diese Spreizungen sind **keine** vollständigen gekoppelt markierten Sterne einer q-Fastebene; es werden aus ihnen keine hypothetischen Codes konstruiert.

## 6. Genaue offene Hürde, Abbruch

[H] Die gemeinsam nötige Trägergleichheit und die gebrochen-lineare Achsenfrage lassen sich jetzt unter einer lokalen Dichtebedingung aus der Matrixinzidenz und den wirklichen T/DD-Gleichungen herleiten. Unbedingt aus (MR) k≤3 und (W) ist diese Dichtebedingung nicht erreicht. Die Normalform garantiert zwar große partielle Spreizungen, aber wir besitzen noch keine Schranke, wie viele Komponenten dieser Spreizungen auf einem regulären Träger liegen müssen. Die hier benötigte Information ist quantitativ: entweder direkt zwei Sterne in kohärenter Achsenlage, oder genügend N und genügend kleines d nach I2/I3; danach ist die Ausrichtungsarbeit algebraisch. Für p=5,7 und r=2 ist die konservative globale Abschätzung N−p+2−7d zu klein; das ist keine Gegenprobe zur Zielaussage. Weder die echte partielle Baer-Anker-Probe noch die RS-Kontrolle haben die Länge und alle Lochzahlen des hypothetischen Stärke-5-Codes.

Keine weitere Aufzählung der 1347 Ebenen von Ordnung 49 und keine Kappenregister. Der unbedingte Ausschluss bei Ordnung 49 bleibt offen.

**Was sich ergibt (V):**

1. Priorität hat nun die lokale Dichtebedingung, nicht das separate Abgleichen ganzer Trägermatrizen. Für einen Stern mit großem regulären Teilträger kann man nach R*1 umgekehrt viele benachbarte Sternspreizungen ohne solche Teilträger erzwingen, sobald ein hinreichend großer K-Block vorliegt. Dafür eignen sich (MR) k=2,3 und (W), um die gleichzeitig auftretenden großen Defizite zu kontrollieren.
2. Die Konstanten in Satz I sind bewusst grob (4d für die zwei Ausgangssterne, 3d für drei zusätzliche unabhängige Anker). Für p=7 lohnt sich ein Beweis, der nur zwei weitere unabhängige Differenzen benötigt oder ihre fehlenden Kanten gemeinsam statt einzeln zählt. Die Dimension4 im symplektischen Modell ist jetzt der konkrete strukturelle Hebel; das wäre keine neue Aufzählung.
3. Der Preis R* für einen beliebig gebrochen-linear gecharteten regulären Träger ist der wichtigste übertragbare Baustein. Eine Erweiterung auf eine Spreizung mit zwei oder wenigen solchen Trägern braucht nur deren gemeinsame Markierung im Quotienten, nicht Normklassenformeln. Für r≥2 bei kleinen p fehlt nach wie vor ein größerer Anfangsblock.

## Reproduktion

ZIP mit `check.py`, `base.py`, POSIX-`run.sh`, `ref.txt` ohne Zeiten und SHA256SUMS. Das Skript kontrolliert die Hashes, setzt PYTHONSAFEPATH selbst, regeneriert die Referenz und vergleicht byteweise. Python 3 Standardbibliothek, kein Netzwerk, keine Katalogdatei.

[N] Ausgeführter vollständiger Abnahmelauf: `PYTHONSAFEPATH=1 sh run.sh`, **1,583 Sekunden**, Rückgabecode 0. SHA256-Prüfung bestanden, Referenz bytegleich, Ende `all checks OK`.
