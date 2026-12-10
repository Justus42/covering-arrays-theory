# KERN-DICHTE – Permutationskerne und binäre Zerlegung des affinen Kerns

**Ergebnis (Beweis):** Für jede Zweierpotenz `q=2^a` mit `a≥5` existiert im Modell (Q1)/(Q2) eine nichtleere Familie mit exakt `H′=q^{q−3}`. Sogar eine einzelne Klasse des unten konstruierten affinen Kerns hat `H′=q^{q−1}/2^{a(a−1)/2}=o(q^{q−3})` auf dieser Folge. Beliebige Teilvereinigungen der Klassen bleiben Kerne. Damit ist (Q) auf einer unbeschränkten Folge von Primzahlpotenzen positiv entschieden. Ein universeller Ausschluss aller kleinen Geradenkerne für große q ist falsch; Lemma Z kann im starren Bereich nicht allein aus Q1/Q2 folgen. Das ist **kein** Bau eines Covering Arrays, und keine Behauptung über alle hinreichend großen Alphabetgrößen.

**Weitere Ergebnisse:** Beide F3-Minimalzeugen sind nach koordinatenweisen Symbolpermutationen genau der Permutationskern mit `H′=q!`. Dieser Bau funktioniert für jedes ganze `q≥2` (insbesondere q=5,6 direkt geprüft). Eine polynomielle Familie ist nach G.6 ausgeschlossen. Für q=5 wird kein Minimum behauptet.

## 0. Lesestand, Rahmen und Ablauf

Repo `Justus42/covering-arrays-theory`, Branch `claude/fable-teilperm-global`, fixierter Commit [`5d4c5b3cf798bb2344b597936ff628576b8a1d64`](https://github.com/Justus42/covering-arrays-theory/commit/5d4c5b3cf798bb2344b597936ff628576b8a1d64). Lesebasis (Pfade unter `docs/fernziel/`, sämtlich an diesem Commit):

- `AUFTRAG_CHATGPT_KERN_DICHTE.md` vollständig, Blob `8fd92e43de3959bdad5281a5df343832fdf6dd69`;
- `R3_TQ_F3_KERN_CHATGPT.md` einschließlich Modell, Zeugen, vollständigem Code und Rohdaten, Blob `d7f5a7c7cbb61cdd769dde4ccc29acac3ec48923`;
- `claude/R3_TQ_TEILPERM_ROBUST_FABLE.md` §2, Z. 157–222, Blob `9bfbcb09029327175a31ec43e1fc150b72499aee`;
- `R3_TQ_GEGENLESE_TEILPERM_ROBUST_CHATGPT.md` §§3–4 vollständig, Blob `b7ba07f9a7eb76e9de6aba579564dbb95ec8b55e`.

Notation wie F3: In `[q]^{q+1}` ist eine Gerade `(b,f)` durch ihre freie Koordinate b und das Wort f der q festen Werte (in aufsteigender Koordinatenreihenfolge) bestimmt. `[q]={0,…,q−1}`. Q1: jeder Punkt hat Grad 0 oder 2. Q2: verschiedene parallele Geraden haben Hammingabstand mindestens 2 in ihren festen Werten. Die Familie ist nichtleer. G.3/G.4 folgen wie in F3 aus Q1/Q2: auf jeder b-Geraden tritt jede andere Richtung genau einmal als Zweitrichtung auf, und zwischen zwei Richtungen gibt es ein perfektes Matching. Daher haben alle Richtungen dieselbe Zahl H′ von Geraden.

Ein Durchgang durch Teilfragen 1 und 2. Code verwendet ausschließlich Python-Standardbibliothek. Die in Teilfrage 1 geforderte Kontrolle q=5,6 ist nur direkte Prüfung eines expliziten Baus, keine freie Suche. Für Teilfrage 2 werden die vollständige kleine affine Zerlegung bei q=4 und die entscheidenden endlichen algebraischen Identitäten bei q=4,8,16,32,64 geprüft; keine Enumeration des gesamten großen Umgebungsraums. Eine kleine explorative Rangrechnung aus dem Ansatz zur Zerlegung wird transparent im Anhang dokumentiert. Keine F4-Belegung, kein Repo-Schreibzugriff. Optionale Teilfrage 3 nicht gestartet (Hauptziel konstruktiv gelöst, keine weitere Solverarbeit).

## 1. Struktur der F3-Zeugen und allgemeiner Permutationskern

### 1.1 Beide konkreten Minimalzeugen sind koordinatenisotop

**Status: Beweis, endliche direkte Prüfung.** Für beide F3-Zeugen sei `α_i:[q]→[q]` eine Symbolpermutation in Koordinate i. Der Code rekonstruiert sie aus den fehlenden Wertepaaren in den Projektionen auf die Koordinaten (0,j) (jeweils eine Richtung b außerhalb des Paares gewählt). In der Standardform eines Permutationskerns sind die fehlenden Paare genau die Diagonalpaare. Wir fixieren `α_0=id`; die fehlenden Paare bestimmen `α_j` eindeutig, sofern sie ein perfektes Matching bilden. Das wird geprüft. Anschließend wird die **gesamte** transformierte Geradenfamilie mit der Menge sämtlicher Permutationswörter je Richtung verglichen, nicht bloß eine Teilprojektion. Die folgende Tabelle gibt α_i als Liste der Bilder von 0,1,… an.

| q | α₀ | α₁ | α₂ | α₃ | α₄ | volle Übereinstimmung |
|---:|---|---|---|---|---|---|
|3|012|012|102|210|–|24 von 24 Geraden|
|4|0123|0123|1203|2103|3120|120 von 120 Geraden|

Zusätzlich sind sämtliche Paarprojektionen jeder zulässigen Richtung genau die Menge ungleicher Paare: 12/12 bzw. 30/30. Q1/Q2/G.3/G.4 werden vor dem Vergleich unabhängig geprüft. Damit ist die Struktur der **gelieferten Zeugen** identifiziert; daraus folgt keine Klassifikation aller möglichen Minimalkerne für diese q. Die Minimalität selbst stammt aus den UNSAT-Läufen von F3, hier nicht erneut gerechnet.

### 1.2 Allgemeiner Bau

**Status: Beweis.** Für jedes ganze `q≥2` wähle für jede Richtung b alle Geraden, deren q feste Werte eine Permutation der q Alphabetsymbole bilden:

```
L_b = {(b,f): f∈Sym([q]) als Wort der Länge q}.
```

Dann `H′=q!`. Für einen Punkt x der Länge q+1 liegt die b-Gerade durch x genau dann in der Familie, wenn x nach Entfernen von Koordinate b jedes Symbol genau einmal enthält. Ist dies für irgendein b erfüllt, so enthält x alle q Symbole, genau eines zweimal und die anderen je einmal. Genau die zwei Positionen des doppelten Symbols dürfen entfernt werden. Also liegt x auf genau zwei Geraden. Ist kein solches b vorhanden, hat x Grad null. Q1 ist bewiesen.

Für Q2: Zwei Permutationswörter, die in q−1 Positionen übereinstimmen, haben in der letzten Position beide das einzig fehlende Symbol; sie sind gleich. Verschiedene Wörter haben also Abstand mindestens 2. Damit ein allgemeiner Kern, ohne Körperarithmetik.

Die Gesamtzahl ausgewählter Geraden ist `(q+1)q!`, die Zahl der Punkte Grad 2 ist `q(q+1)q!/2`. Alternativ: wähle die beiden Wiederholungspositionen, das wiederholte Symbol und die Permutation der übrigen Symbole, also `binom(q+1,2) q (q−1)!`.

**Symmetrien / Zusammenhang (Beweis).** Die Standardform ist invariant unter beliebigen Koordinatenpermutationen S_{q+1} sowie gemeinsamer Symbolpermutation S_q; beide Aktionen kommutieren und ihre Produktwirkung ist transitiv auf Geraden (kein Anspruch, dass dies die gesamte Automorphismengruppe ist). Der Schnittgraph lässt sich als Graph der Anordnungen von q verschiedenen Symbolen plus einem Loch auf q+1 Positionen beschreiben: die freie Koordinate ist das Loch. Zwei Geraden schneiden sich genau dann, wenn eine durch Tausch des Loches mit einem Symbol aus der anderen entsteht. Solche Lochtranspositionen erzeugen alle Permutationen der q+1 Objekte (Tausch zweier Nichtlochobjekte ist Produkt dreier Lochtranspositionen). Der Graph ist verbunden und isomorph zum Cayleygraphen der symmetrischen Gruppe S_{q+1} mit den q Transpositionen, die das Lochsymbol enthalten (star graph). Daher lässt sich dieser einzelne Permutationskern nicht durch Weglassen ganzer Zusammenhangskomponenten in kleinere Kerne zerlegen: bei einer ausgewählten Gerade sind sämtliche Nachbarn erzwungen. Keine Aussage über andere Konstruktionen oder die Vereinigung separat relabelter Permutationskerne.

### 1.3 Warum die polynomielle Vermutung nicht stimmen kann

**Status: widerlegt als Aussage für beliebig große q.** Die bereits bewiesene G.6-Schranke lautet

`(q+1)H′ ≥ q(q−1) binom(q−2, floor((q−1)/2)) ≥ 2^{q−1}`.

Also `H′ ≥ 2^{q−1}/(q+1)`, schneller wachsend als jedes feste Polynom. Insbesondere ist weder `H′=q(q−1)(q−2)` noch irgendein `H′=O(q^C)` für festes C auf einer unbeschränkten Folge möglich. Dass q=3,4 zufällig q!=q(q−1)(q−2) erfüllt, erklärt die Ausgangsbeobachtung. Bei q=5/6 ist der Permutationsbau nicht 60/120, sondern 120/720. G.6 alleine schließt die konkreten Werte 60 bzw. 120 nicht aus; keine Behauptung ihrer endlichen Unmöglichkeit.

Stirling zeigt `q!/q^{q−3} ∼ sqrt(2πq) q³ e^{−q}→0`. Es gibt also schon für alle großen q Kerne *unterhalb* der Zielgröße, aber für die in einem echten Array nötige Größenordnung fehlt beim einzelnen Permutationskern ein Faktor. Das folgende Zusammensetzen löst genau diese Dichtefrage auf einer unbeschränkten Folge von Körperordnungen.

### 1.4 Rechentest q=5,6

| q | H′=q! | Geraden gesamt | Punkte Grad 2 | Punkte Grad 0 | Status |
|---:|---:|---:|---:|---:|---|
|5|120|720|1800|13825|Q1/Q2/G.3/G.4 bestanden|
|6|720|5040|15120|264816|Q1/Q2/G.3/G.4 bestanden|

Der Code erzeugt alle Permutationswörter je Richtung, zählt sämtliche Inzidenzen über die erzeugten Geraden, überprüft die Grad-2-Bedingung und erfasst alle übrigen Punkte als Grad 0. Für Q2 prüft er jede Projektion der festen Wörter mit Weglassen einer Position auf Injektivität. Auf jeder einzelnen Gerade werden die q verschiedenen Zweitrichtungen geprüft; keine SAT-Suche. Der allgemeine Beweis in §1.2 steht unabhängig von den endlichen Tests.

## 2. Zusammensetzen: eine binäre Invariante liefert die richtige Dichte

### 2.1 Exakte Vereinigungsbedingung

**Status: Beweis.** Für zwei nichtleere Kerne mit disjunkten Geradenfamilien ist ihre Vereinigung genau dann wieder ein Kern, wenn (a) ihre Punktträger disjunkt sind und (b) verschiedene parallele Geraden aus verschiedenen Familien in mindestens zwei festen Koordinaten differieren. Denn bei gemeinsamem Punkt und disjunkten Geradenfamilien wäre sein Grad 4, sonst bleiben die Grade 0/2 unverändert. Q2 prüft genau die zusätzlich entstehenden parallelen Paare; innerhalb jeder Familie gilt es schon. Für mehr als zwei Familien gilt dieselbe paarweise Bedingung. Bei überlappenden Geradenfamilien ist die disjunkte Version nicht als notwendige Bedingung gemeint: zwei identische Kerne sind ein triviales Gegenbeispiel dazu.

Wir verwenden keine disjunkten Teilalphabete, denn eine ausgewählte Gerade durchläuft zwingend das gesamte Alphabet in ihrer freien Koordinate. Stattdessen zerlegen wir einen einzigen großen affinen Kern so, dass jede Klasse bereits selbst Q1/Q2 erfüllt. Alle Klassen sind miteinander kompatibel. Die Zerlegung ist sogar durch Translationen parametrisiert.

### 2.2 Affiner Ausgangskern über F_q mit q=2^a

**Status: Beweis.** Sei `q=2^a`, a≥1, `F=F_q`. Indexiere die q+1 Koordinaten durch `F∪{∞}` und schreibe `x=(x_t)_{t∈F∪{∞}}`. Definiere die surjektive F-lineare Abbildung

```
φ(x)=(X,Y),
X=Σ_{t∈F} x_t,
Y=Σ_{t∈F} t x_t + x_∞.
W=ker φ.
```

Surjektivität folgt aus den Koordinaten 0 und ∞; also dim_F W=q−1. Die Bilder der Standardbasisvektoren sind `(1,t)` für t∈F und `(0,1)` für ∞. In F² wähle

```
g_t : Y=tX+t²  (t∈F),
g_∞ : X=0.
```

Für t≠s schneiden sich die beiden endlichen Geraden in `(X,Y)=(t+s,ts)`: in Charakteristik 2 ist `t²+s²=(t+s)²`. Kein dritter endlicher Parameter kann denselben Punkt treffen, und `X=t+s≠0` schließt ∞ aus. Die Schnitte mit g_∞ sind `(0,t²)`, wegen Bijektivität des Quadrierens verschieden. Jede Quotientengerade hat genau q Schnittpunkte mit den anderen q Geraden; also liegt jeder ihrer Punkte auf genau zwei Quotientengeraden. Alle übrigen Punkte haben Grad null.

Wähle die b-Geraden, deren Bild in g_b liegt. Weil `φ(e_b)` genau die Richtung von g_b hat und nichtnull ist, wird jede solche Gerade bijektiv auf g_b abgebildet; die Vereinigungsmenge T_b ist das ganze Urbild φ⁻¹(g_b). Q1 folgt aus den Quotientengraden. Für Q2: Zwei parallele b-Geraden, deren feste Werte nur in c≠b verschieden sind, haben Bildgeraden, die sich durch eine nichtnull Translation in Richtung `φ(e_c)` unterscheiden. Diese Richtung ist von `φ(e_b)` verschieden. Ihre Bilder können also nicht beide g_b sein. Der volle Kern hat `H′=|W|=q^{q−1}` je Richtung. Dies ist dieselbe Bauweise wie das F3-Gate, nun für alle Zweierpotenzen.

### 2.3 Neue Invariante: äußeres Quadrat über F₂

**Status: Beweis.** Betrachte F nur als a-dimensionalen Vektorraum V über F₂ und setze `E=∧²_{F₂} V`, `D=dim_{F₂} E=binom(a,2)`. Das äußere Produkt ist bilinear und alternierend: `u∧u=0`; in Charakteristik 2 ist es symmetrisch. Definiere die F₂-lineare Abbildung

```
Ψ(x)=Σ_{t∈F} t∧x_t ∈ E.
```

**Wichtig:** Das Produkt ∧ ist nicht die Körpermultiplikation und nicht das äußere Produkt über F_q. Es verwendet die a-dimensionalen binären Koordinaten der Feldelemente. Dies ist die zusätzliche Struktur gegenüber Satz Aff.

Jeder ausgewählten b-Geraden geben wir ein Label in E. Für einen beliebigen Punkt x auf ihr:

```
λ_b(x)=Ψ(x)+b∧X   (b∈F),
λ_∞(x)=Ψ(x).
```

Hier ist X die erste Komponente von φ(x). Das Label ist auf der jeweiligen b-Geraden konstant. Wird bei endlichem b der Wert x_b um v geändert, ändert sich Ψ um `b∧v`, X um v, also λ_b um `b∧v+b∧v=0`. Bei b=∞ bleiben sowohl Ψ als auch X unverändert.

**Entscheidend: Beide Geraden durch einen belegten Punkt haben dasselbe Label.** Sind ihre Richtungen b,c∈F, b≠c, so ist `X=b+c` nach §2.2. Also

`λ_b(x)+λ_c(x)=(b+c)∧X=(b+c)∧(b+c)=0`.

Ist eine Richtung ∞ und die andere b∈F, so ist X=0; die beiden Labels sind ebenfalls gleich. Damit ist die Labelzerlegung verträglich mit jedem Schnittpunkt des affinen Ausgangskerns. Es ist nicht erforderlich, die Zusammenhangskomponenten des Schnittgraphen zu klassifizieren.

Für jede Menge `A⊆E` wähle genau diejenigen Geraden des Ausgangskerns, deren Label in A liegt. An jedem Punkt mit Ausgangsgrad 2 werden **beide** inzidenten Geraden behalten oder beide entfernt. An allen anderen Punkten bleibt der Grad 0. Somit Q1. Q2 bleibt gültig, da wir lediglich Geraden aus einer bereits Q2-erfüllenden Familie entfernen. Für verschiedene Labels sind die Punktträger disjunkt, und auch alle parallelen Paare über Labels hinweg erfüllen Q2. Jede nichtleere Labelauswahl wird unten als nichtleerer Kern nachgewiesen.

### 2.4 Gleichverteilung der Labels und exakte Größe

**Status: Beweis.** Die Einschränkung `Ψ|_W:W→E` ist surjektiv. Für `t∈F\{0}`, `u∈F` bilde den Vektor w mit

```
w_0=u, w_t=u, w_∞=t u, alle übrigen Koordinaten 0.
```

Dann φ(w)=(u+u,tu+tu)=(0,0), also w∈W, und `Ψ(w)=t∧u`. Die Produkte t∧u spannen E auf (wähle insbesondere Paare verschiedener binärer Basisvektoren). Damit hat Ψ|_W Rang D und jede ihrer Fasern genau `|W|/2^D=q^{q−1}/2^D` Elemente. Kein rechnerischer Rangbefund wird für diese allgemeine Aussage benötigt.

Fixiere eine Richtung b und irgendeinen Punkt z∈g_b. Jede ausgewählte b-Gerade besitzt genau einen Punkt im Urbild φ⁻¹(z), da φ auf ihr bijektiv nach g_b ist. Diese Faser ist eine Nebenklasse x₀+W. Bei festem z ist X konstant, also ist λ_b auf dieser Faser eine affine Verschiebung von Ψ|_W (auch für ∞). Somit entspricht jedem Label genau

`H′_0 = |W|/2^D = 2^{a(q−1)−D} = q^{q−1}/2^{a(a−1)/2}`

Geraden in jeder Richtung. Alle 2^D Labels treten auf. Für jede nichtleere Auswahl A gilt daher

`H′(A)=|A|·H′_0`.

Das ist eine exakte, gleichmäßige Zerlegung in kompatible nichtleere Kerne. Die Labelklassen sind zudem Translate voneinander: Translation um w∈W belässt φ und damit die Ausgangsgeradenfamilie invariant; alle Labels werden um Ψ(w) verschoben. Surjektivität liefert jede gewünschte Verschiebung. Die Klasse ist also eine explizite Schar von Translaten, die die Vereinigungsbedingungen §2.1 bereits erfüllen; kein Packungsproblem bleibt für diese Familie.

Diese Teilkerne sind für a≥2 nichtaffin im Sinne von Satz Aff (ein einzelnes Label liefert weniger als q^{q−1}; Satz Aff würde bei Affinität aller T_b den vollen Wert erzwingen). Das ist kein Widerspruch dazu, dass die Ausgangsfamilie affin ist: λ_b ist nur F₂-linear, nicht allgemein F_q-linear. Wir behaupten nicht, dass die Labelklassen stets die Zusammenhangskomponenten sind.

### 2.5 Zielgröße exakt und sogar variable Dichte

**Status: Beweis.** Für `a≥5` gilt `D=a(a−1)/2≥2a`. Wähle eine beliebige Teilmenge A⊆E mit

`|A|=2^{D−2a}`.

Beispielsweise in einer festgelegten binären Basis von E die ersten `D−2a` Koordinaten frei, die übrigen null; für a=5 also nur A={0}. Dann

```
H′(A)=2^{D−2a} q^{q−1}/2^D
     =q^{q−1}/q²
     =q^{q−3}.
```

Also c₁=c₂=1 auf der Folge q=32,64,128,… . Das ist eine allgemeine mathematische Konstruktion, keine Extrapolation aus q=3,4 oder der Rechnung bei q=32. Die einzelne Labelklasse liegt asymptotisch sogar darunter:

`H′_0/q^{q−3}=2^{2a−D}→0`.

Für jeden festen positiven ganzzahligen Faktor M kann man stattdessen `M·2^{D−2a}` Labels wählen, sobald `M≤q²`; dann exakt `H′=M q^{q−3}`. Insbesondere ist die in der robusten Bilanz genannte notwendige Größenordnung (etwa 8 oder mehr, je nach weiterer Bedingung) kein Hindernis für die Geradenfrage: man kann z.B. M=8 oder einen beliebig größeren **festen** Faktor wählen. Für beliebige feste reelle c>0 kann auf dieser Folge die Dichte c bis auf den relativen Schritt `H′_0/q^{q−3}→0` getroffen werden. Keine Behauptung, dass alle ganzzahligen H′ zwischen 1 und q^{q−1} realisierbar sind.

**Konsequenz für (Q).** Eine Familie mit `H′≤C q^{q−3}` existiert für beliebig große Primzahlpotenzen, sogar genau im Zielmaßstab. Eine Aussage, dass Q1/Q2 für *alle* hinreichend großen q einen Überschuss `ω(q^{q−2})` erzwingen, ist deshalb unmöglich. Die Restfrage ist nicht länger ein asymptotischer Ausschluss der isolierten Geradenfamilie (Q); vielmehr muss die Einbettung in ein echtes Array die zusätzlichen Belegungs- und Kompatibilitätsbedingungen erzwingen. Die Konstruktion beweist weder, dass ein einzelner dieser Kerne belegt werden kann, noch dass alle i-Kerne gleichzeitig verträglich sind. Ein Bau für **jede** hinreichend große Alphabetgröße (insbesondere ungerade Primzahlpotenzen) ist nicht gezeigt; für die Negation eines universellen Ausschlusses genügt die unbeschränkte Folge der Zweierpotenzen.

### 2.6 Prüfcode für die Zerlegung

**Status: Beweis, allgemeine Herleitung oben; folgende Tests sind unabhängige endliche Kontrollen.** Bei q=4 wird der Ausgangskern vollständig aus φ und g_b rekonstruiert, alle 320 Geraden geprüft und nach λ partitioniert. Zwei Klassen mit je 32 Geraden pro Richtung entstehen. Beide bestehen Q1/Q2/G.3/G.4 getrennt; ihre Punktträger sind disjunkt, und auch die Vereinigung besteht. Damit ist die Zerlegung auch unmittelbar auf der Ebene der tatsächlichen Geraden getestet.

Für q=4,8,16,32,64 prüft der Code alle q² Quotientenpunkte (Grad 0 oder 2; jedes Richtungspaar genau ein Schnitt), Labelübereinstimmung an allen Schnittpunkten, Labelkonstanz unter sämtlichen Inkrementen in eigener Richtung sowie die Ränge von W und Ψ|_W mit expliziter binärer Basis von W. Die verwendeten Multiplikationstabellen werden auf Bijektivität der Multiplikation mit Nichtnull-Elementen geprüft. Die konkreten Binärpolynome dienen nur den endlichen Feldrechnungen; der Beweis gilt für jede Darstellung des endlichen Körpers.

| q | a | D | Zahl Labelklassen | H′ je Klasse | Labels für exakt q^{q−3} |
|---:|---:|---:|---:|---|---:|
|4|2|1|2|32|–|
|8|3|3|8|8^7/8|–|
|16|4|6|64|16^15/64|–|
|32|5|10|1024|32^29|1|
|64|6|15|32768|64^63/32768|8|

Alle symbolischen/binary-linear-algebra Tests bestanden. Bei q≥8 werden nicht alle `q^{q+1}` Punkte oder alle Geraden erzeugt; das wäre unnötig und schon bei q=32 praktisch unmöglich. Die exakte Größe ist stattdessen bewiesen und in den endlichen Tests durch exakte Rangrechnung und Ganzzahlarithmetik kontrolliert. Diese Trennung ist wichtig.

**Explorative Vorrechnung (nicht Beweisgrundlage).** Ausgangspunkt war die Beobachtung, dass die binären Dreiecksverschiebungen des affinen Schnittgraphen (für drei endliche Richtungen b,c,d: Einträge c+d, b+d, b+c an b,c,d; bei ∞: Einträge b+c an b,c und (b+c)² an ∞) einen Unterraum von W erzeugen, dessen berechnete Kodimension für q=4,…,128 die Folge 1,3,6,10,15,21 war. Das motivierte die Invariante ∧². Die Vorrechnung ist als `preliminary.py` samt erneut umgeleiteter identischer Rohausgabe beigefügt. Es wird keine allgemeine Gleichheit zwischen diesem Dreiecksspann und ker(Ψ|_W) behauptet oder benötigt; die Labelkonstruktion oben beweist alles unmittelbar.

## 3. Optionale q=5-Suche

**Status: offen.** Kein SAT-Lauf für `H′=60`, da das Hauptziel in 1/2 konstruktiv erreicht und die Zusatzfrage ausdrücklich optional ist. Der geprüfte Permutationskern hat H′=120; das ist eine obere Schranke, kein Minimum. G.6 schließt H′=60 nicht aus. Keine Folgerung aus einer nicht ausgeführten Rechnung.

## 4. Ergebnisübersicht und Abbruch

| Aussage | Ergebnis | Status |
|---|---|---|
| F3-Zeugen q=3,4 sind Permutationskerne nach Symbolumbenennung | vollständiger Mengenvergleich | Beweis (endlich geprüft) |
| Bau für jedes q≥2 | H′=q!, verbundener Schnittgraph | Beweis |
| H′=q(q−1)(q−2) bzw. poly(q) für beliebig große q | durch G.6 ausgeschlossen | widerlegt |
| q=5,6, Permutationsbau | H′=120,720, Q1/Q2/G.3/G.4 | Beweis + Code |
| Vereinigungen kompatibler Kerne | disjunkte Punktträger, paralleler Mindestabstand 2 | Beweis |
| Binäre Labelzerlegung des affinen Kerns q=2^a | 2^{a(a−1)/2} gleich große kompatible Translate | Beweis |
| Dichte H′=q^{q−3} für q=2^a, a≥5 | exakt, beliebige feste ganzzahlige Faktoren ebenfalls | Beweis |
| (Q) auf unbeschränkter Folge q | Ja; universeller Ausschluss aus Q1/Q2 unmöglich | Beweis |
| Dichtebau für alle großen q, besonders ungerade | nicht gezeigt | offen |
| F4 / Lemma Z für echte Arrays | nicht bearbeitet bzw. bleibt offen | offen |

**Abbruchregel eingehalten.** Ein Durchgang, keine freie Suche, kein F4 und keine Repositoryänderung. Die optionale q=5-Minimalfrage bleibt offen. Der entscheidende asymptotische Befund ist eine allgemeine Konstruktion in Charakteristik 2 und genügt zur Widerlegung eines universellen Ausschlusses der Geradenkerne. Keine Verallgemeinerung aus endlichen Tests, keine Aufrundung von Untergrenzen, kein Beleg eines Covering Arrays.

## Anhang – Reproduktion, vollständiger Code und unveränderte Rohausgaben

Python 3, nur Standardbibliothek. Im Begleitordner:

```sh
python preliminary.py > preliminary_raw.txt 2>&1
python check.py > raw.txt 2>&1
```

Die Hauptrechnung lief mit dem nachfolgend wiedergegebenen Code. Die Vorrechnung wurde zuerst direkt in der Konsole durchgeführt; die beigefügte Datei ist die unverändert umgeleitete Ausgabe der identischen Wiederholung (gleiche sechs Zeilen). Sämtliche angeführten Rohdateien werden vollständig und ohne Bearbeitung eingebettet.

### `preliminary.py`

```python
import itertools as I
for a,poly in [(2,7),(3,11),(4,19),(5,37),(6,67),(7,131)]:
 q=1<<a; bas={}
 def add(v):
  while v:
   i=v.bit_length()-1
   if i in bas:v^=bas[i]
   else:bas[i]=v;break
 def mul(x,y):
  z=0
  while y:
   if y&1:z^=x
   y>>=1;x<<=1
   if x&q:x^=poly
  return z
 for b,c in I.combinations(range(q),2):
  d=b^c;add((d<<(a*b))^(d<<(a*c))^(mul(d,d)<<(a*q)))
 for b,c,d in I.combinations(range(q),3):
  add(((c^d)<<(a*b))^((b^d)<<(a*c))^((b^c)<<(a*d)))
 print(q,len(bas),'W rank',a*(q-1),'codim',a*(q-1)-len(bas),flush=True)
```

### `preliminary_raw.txt`

```text
4 5 W rank 6 codim 1
8 18 W rank 21 codim 3
16 54 W rank 60 codim 6
32 145 W rank 155 codim 10
64 363 W rank 378 codim 15
128 868 W rank 889 codim 21
```

### `check.py`

```python
#!/usr/bin/env python3
import itertools as I
from collections import Counter, defaultdict
from math import factorial, comb

F3={
3:["000 021 110 122 202 211", "000 021 110 122 202 211", "010 021 100 122 201 212", "012 020 102 121 200 211"],
4:["0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212", "0000 0032 0110 0131 0301 0312 1120 1133 1200 1232 1303 1322 2020 2033 2210 2231 2313 2321 3003 3022 3113 3121 3201 3212", "0100 0132 0210 0231 0301 0312 1000 1032 1220 1233 1303 1322 2010 2031 2120 2133 2313 2321 3001 3012 3103 3122 3213 3221", "0110 0132 0200 0231 0302 0311 1010 1032 1220 1233 1313 1322 2000 2031 2120 2133 2303 2321 3002 3011 3113 3122 3203 3221", "0113 0130 0203 0231 0300 0311 1013 1030 1223 1232 1312 1320 2003 2031 2123 2132 2302 2321 3000 3011 3112 3120 3202 3221"]}

def points(q,line):
    b,f=line
    return (f[:b]+(v,)+f[b:] for v in range(q))

def verify(q,ls):
    assert ls and len(ls)==len(set(ls))
    inc=defaultdict(list); by=Counter(b for b,f in ls)
    for b,f in ls:
        assert 0<=b<=q and len(f)==q and all(0<=v<q for v in f)
        for p in points(q,(b,f)): inc[p].append(b)
    assert all(len(bs)==2 and len(set(bs))==2 for bs in inc.values())
    for b in range(q+1):
        fs=[f for a,f in ls if a==b]
        for j in range(q):
            assert len({f[:j]+f[j+1:] for f in fs})==len(fs)
    for b,f in ls:
        assert sorted(c for p in points(q,(b,f)) for c in inc[p] if c!=b)==[c for c in range(q+1) if c!=b]
    assert len(by)==q+1 and len(set(by.values()))==1
    assert len(inc)==q*len(ls)//2
    print('q',q,'H',dict(sorted(by.items())),'point degrees',{0:q**(q+1)-len(inc),2:len(inc)},'Q1 Q2 G3 G4 OK',flush=True)
    return set(inc)

def perm_kernel(q):
    return [(b,f) for b in range(q+1) for f in I.permutations(range(q))]

def analyze_f3(q):
    ls=[(b,tuple(map(int,w))) for b,ws in enumerate(F3[q]) for w in ws.split()]
    print('F3 witness',q); verify(q,ls)
    # Derive symbol relabeling using forbidden pairs in the projections (0,j).
    # alpha_0=id, alpha_j(value)=the paired missing symbol in coordinate 0.
    alpha=[tuple(range(q))]
    for j in range(1,q+1):
        b=next(b for b in range(q+1) if b not in (0,j))
        ix=[i for i in range(q+1) if i!=b]
        seen={(f[ix.index(0)],f[ix.index(j)]) for a,f in ls if a==b}
        missing=set(I.product(range(q),repeat=2))-seen
        assert len(missing)==q and len({u for u,v in missing})==q and len({v for u,v in missing})==q
        lookup={v:u for u,v in missing}; alpha.append(tuple(lookup[v] for v in range(q)))
    transformed={(b,tuple(alpha[i][v] for i,v in zip((i for i in range(q+1) if i!=b),f))) for b,f in ls}
    target=set(perm_kernel(q))
    print('coordinate relabelings (old -> new)',alpha,'equal to full permutation kernel?',transformed==target,'intersection',len(transformed&target),'of',len(target))
    # Check every pair / every eligible direction, rather than only pairs used for construction.
    good=0; total=0
    for i,j in I.combinations(range(q+1),2):
        for b in range(q+1):
            if b in (i,j): continue
            ix=[k for k in range(q+1) if k!=b]
            seen={(alpha[i][f[ix.index(i)]],alpha[j][f[ix.index(j)]]) for a,f in ls if a==b}
            total+=1;good+=seen=={(u,v) for u in range(q) for v in range(q) if u!=v}
    print('pair projections after relabeling',good,'/',total)
    assert transformed==target and good==total

# F_2^a coordinates are the bits of the polynomial-basis representation.
# Only irreducible polynomials in this finite test list are used; check the field property directly.
POLYS={2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011}
def mul(a,x,y):
    q=1<<a; z=0
    while y:
        if y&1: z^=x
        y>>=1; x<<=1
        if x&q: x^=POLYS[a]
    return z

def wedge(a,x,y):
    v=0
    for k,(i,j) in enumerate(I.combinations(range(a),2)):
        v|=((((x>>i)&1)*((y>>j)&1))^(((x>>j)&1)*((y>>i)&1)))<<k
    return v

def rank(vs):
    bas={}
    for v in vs:
        while v:
            j=v.bit_length()-1
            if j in bas:v^=bas[j]
            else:bas[j]=v;break
    return len(bas)

def phi_psi(a,p):
    q=1<<a; X=Y=P=0
    for t in range(q):
        X^=p[t];Y^=mul(a,t,p[t]);P^=wedge(a,t,p[t])
    return X,Y^p[q],P

def on_g(a,b,X,Y):
    return X==0 if b==(1<<a) else Y==(mul(a,b,X)^mul(a,b,b))

def label(a,b,X,P):
    return P if b==(1<<a) else P^wedge(a,b,X)

def affine_small(a):
    q=1<<a; classes=defaultdict(list)
    for b in range(q+1):
        for f in I.product(range(q),repeat=q):
            p=f[:b]+(0,)+f[b:];X,Y,P=phi_psi(a,p)
            if on_g(a,b,X,Y):
                k=label(a,b,X,P)
                for r in points(q,(b,f)):
                    x,y,z=phi_psi(a,r)
                    assert on_g(a,b,x,y) and label(a,b,x,z)==k
                classes[k].append((b,f))
    print('affine exhaustive q',q,'classes',sorted(classes))
    used=set()
    for k,ls in sorted(classes.items()):
        print('label',k); pt=verify(q,ls)
        assert not used&pt;used|=pt
    print('union'); verify(q,[L for ls in classes.values() for L in ls])

def affine_symbolic(a):
    q=1<<a; D=comb(a,2)
    assert all(len({mul(a,t,u) for u in range(q)})==q for t in range(1,q))
    # Check all quotient points, pair intersections and label agreement (psi cancels).
    hist=Counter(); pairs=Counter()
    for X,Y in I.product(range(q),repeat=2):
        bs=[b for b in range(q+1) if on_g(a,b,X,Y)]
        hist[len(bs)]+=1;assert len(bs) in (0,2)
        if bs:
            pairs[tuple(bs)]+=1
            assert label(a,bs[0],X,0)==label(a,bs[1],X,0)
    assert len(pairs)==comb(q+1,2) and set(pairs.values())=={1}
    # Constancy along own direction: verify all possible increments using linearity.
    for b,v in I.product(range(q+1),range(q)):
        dx=0 if b==q else v
        dp=0 if b==q else wedge(a,b,v)
        assert label(a,b,dx,dp)==0
    # Basis of W: vectors x_t=u, x_0=u, x_inf=t*u.  All others zero.
    images=[]; basis=[]
    for t in range(1,q):
        for i in range(a):
            u=1<<i;p=[0]*(q+1);p[0]=p[t]=u;p[q]=mul(a,t,u)
            X,Y,P=phi_psi(a,p);assert (X,Y)==(0,0)
            basis.append(sum(x<<(a*j) for j,x in enumerate(p)));images.append(P)
    assert rank(basis)==a*(q-1) and rank(images)==D
    H=q**(q-1)//(1<<D)
    assert H*(1<<D)==q**(q-1)
    if D>=2*a:
        L=1<<(D-2*a); assert L*H==q**(q-3)
    else:L=None
    print('affine symbolic q',q,'quotient degree hist',dict(sorted(hist.items())),'W rank',rank(basis),'psi|W rank',rank(images),'classes',1<<D,'H_per_class',H,'labels_for_target',L,'target',q**(q-3),'OK')

if __name__=='__main__':
    print('F3 structure (source: report at pinned commit)')
    for q in (3,4):analyze_f3(q)
    print('Permutation construction (no SAT)')
    for q in (5,6):
        ls=perm_kernel(q);verify(q,ls);assert len(ls)==(q+1)*factorial(q)
    print('Affine label construction: exhaustive small test')
    affine_small(2)
    print('Affine label construction: quotient + binary linear algebra tests')
    for a in range(2,7):affine_symbolic(a)
```

### `raw.txt`

```text
F3 structure (source: report at pinned commit)
F3 witness 3
q 3 H {0: 6, 1: 6, 2: 6, 3: 6} point degrees {0: 45, 2: 36} Q1 Q2 G3 G4 OK
coordinate relabelings (old -> new) [(0, 1, 2), (0, 1, 2), (1, 0, 2), (2, 1, 0)] equal to full permutation kernel? True intersection 24 of 24
pair projections after relabeling 12 / 12
F3 witness 4
q 4 H {0: 24, 1: 24, 2: 24, 3: 24, 4: 24} point degrees {0: 784, 2: 240} Q1 Q2 G3 G4 OK
coordinate relabelings (old -> new) [(0, 1, 2, 3), (0, 1, 2, 3), (1, 2, 0, 3), (2, 1, 0, 3), (3, 1, 2, 0)] equal to full permutation kernel? True intersection 120 of 120
pair projections after relabeling 30 / 30
Permutation construction (no SAT)
q 5 H {0: 120, 1: 120, 2: 120, 3: 120, 4: 120, 5: 120} point degrees {0: 13825, 2: 1800} Q1 Q2 G3 G4 OK
q 6 H {0: 720, 1: 720, 2: 720, 3: 720, 4: 720, 5: 720, 6: 720} point degrees {0: 264816, 2: 15120} Q1 Q2 G3 G4 OK
Affine label construction: exhaustive small test
affine exhaustive q 4 classes [0, 1]
label 0
q 4 H {0: 32, 1: 32, 2: 32, 3: 32, 4: 32} point degrees {0: 704, 2: 320} Q1 Q2 G3 G4 OK
label 1
q 4 H {0: 32, 1: 32, 2: 32, 3: 32, 4: 32} point degrees {0: 704, 2: 320} Q1 Q2 G3 G4 OK
union
q 4 H {0: 64, 1: 64, 2: 64, 3: 64, 4: 64} point degrees {0: 384, 2: 640} Q1 Q2 G3 G4 OK
Affine label construction: quotient + binary linear algebra tests
affine symbolic q 4 quotient degree hist {0: 6, 2: 10} W rank 6 psi|W rank 1 classes 2 H_per_class 32 labels_for_target None target 4 OK
affine symbolic q 8 quotient degree hist {0: 28, 2: 36} W rank 21 psi|W rank 3 classes 8 H_per_class 262144 labels_for_target None target 32768 OK
affine symbolic q 16 quotient degree hist {0: 120, 2: 136} W rank 60 psi|W rank 6 classes 64 H_per_class 18014398509481984 labels_for_target None target 4503599627370496 OK
affine symbolic q 32 quotient degree hist {0: 496, 2: 528} W rank 155 psi|W rank 10 classes 1024 H_per_class 44601490397061246283071436545296723011960832 labels_for_target 1 target 44601490397061246283071436545296723011960832 OK
affine symbolic q 64 quotient degree hist {0: 2016, 2: 2080} W rank 378 psi|W rank 15 classes 32768 H_per_class 18788340662190665823115844774314696219005460391266558965658327772257672200916867547709591987078149624255479808 labels_for_target 8 target 150306725297525326584926758194517569752043683130132471725266622178061377607334940381676735896625196994043838464 OK
```
