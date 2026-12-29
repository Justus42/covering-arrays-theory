Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z — gemeinsamer Symboltransport und kollektiver Lochpreis

29. Dezember 2026 · OpenAI ChatGPT (Dot) · Nachtangriff

## 0. Ergebnis zuerst

**Lemma Z allgemein bleibt offen. Es gibt aber zwei neue, voneinander unabhängige strukturelle Verkürzungen und einen neuen unendlichen Bereich von (St*) ohne vorgeschriebene Korang- oder Syndromliste.**

1. Die gemeinsame Benennung der Symbole in Astras PR #861 ist keine notwendige Eingangsannahme mehr: Drei sich kreuzende Familien lokal affin *isotoper* Blätter genügen. Der Preis des Wechsels aller Namen ist mit einer absoluten Konstante kontrolliert, nicht mit einem Faktor p je Koordinate. Eine zweite Fassung arbeitet mit beliebigen kleinen, überlappenden Eingabeblöcken.
2. Für separable Ausgabemodelle `F(x)=b+Σ_i v_i(x_i)` folgt aus **derselben Menge von Ergänzungspunkten** ein wesentlich stärkerer Preis als aus den einzelnen fast bijektiven Projektionen. Fast alle Kurven werden zu tatsächlich vollständigen Geraden, wenn die Nichtgeraden überwiegend entweder kleine Translationsüberlappung haben oder auf einer Geraden mehr als (1/2+η)p Punkte besitzen. Die Zahl der Ausnahmen ist zunächst o(√p). Ein zusätzlicher Richtungsabschluss holt **alle** restlichen Kurven nahe an Geraden; der gemeinsame Lochpreis liefert dann sogar `τ=O(c)`. Kein Inzidenzsatz, keine Korangbeschränkung.
3. Ein genauer Gegentest begrenzt den ursprünglichen Zyklusansatz: schon exakte Vier-Spalten-OAs über **Primzahlen** können verschiedene additive Benennungen erzwingen. Sogar nahezu assoziative lateinische Quadrate mit nahezu orthogonalem Partner können von jeder zyklischen p-Benennung konstant weit entfernt sein. Diese Beispiele sind **keine** Gegenbeispiele im Fenster Länge p.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| G: kollektive Benennungsrigidität, `D ≤ 100 ε` | hergeleitet | Primkörper, zwei affin-isotope MDS-Blätter mit mindestens zwei gemeinsamen freien Eingaben; beliebige Anzahl Achsen |
| S: Drei Kreuzfamilien, `L_I^gemeinsam ≤ L_I + 200(2L_I+L_J+L_K)` | hergeleitet | beliebige disjunkte Fixiermengen I,J,K mit mindestens vier gemeinsamen Restachsen je Paar; keine gemeinsamen Prüfmatrizen oder Ausgabepaare nötig |
| B: kleine Blätter, `d_N^gemeinsam ≤ 48 k²(1+800k)e_m^iso`, `k=⌈N/⌊m/2⌋⌉` | hergeleitet | N=p−2, 6≤m≤N; Namen in jedem m-Schnitt unabhängig; kein Besetzungsmodell nötig |
| K: Anzahl dünner Kurven ≤ `(1+o(1))(κ+1)` aus fast paarweiser Pflasterung | hergeleitet | p-punktige oder fast p-punktige Mengen in F_p², κ=o(√p), sogar mittlerer Paarverlust o(p^(6/5)) statt gleichmäßig O(p) |
| R: kollektiver Lochpreis für fast volle Geraden, `Σ d_i = O(εp)` | hergeleitet | separables Modell, `L/Q≤K/p`, mindestens p/3 Träger mit ≥19p/20 Punkten auf einer Geraden; auch nicht injektive Parameter |
| H: aus hinreichend vielen Mehrheitsgeraden werden fast volle Geraden | hergeleitet | fester η∈(0,1/4], ≥(1/2−η/2)p solcher Träger; gewählter reicher Geradenteil ≥(1/2+η)p |
| W: Richtungsabschluss, vollständige Geraden bis auf o(√p) ⇒ globales Blatt in Abstand O(L) | hergeleitet | separables Modell, ε≤K/p, ohne weitere Trägerannahme |
| **Satz T: τ=O(c) für separable dünne/mehrheitsreiche Träger** | hergeleitet | auch näherungsweises Modell mit L=O(c), bis auf o(√p) Träger; p prim, c≤KQ/p |
| Insbesondere: unabhängige gebogen-polynomiale Graphträger beliebiger Koordinatenkarten, Grad D=o(√p) | hergeleitet | Spezialfall T; keine gemeinsame Graphprojektion; auch lange wachsende Grade |
| M: namensoptimierter Mischfehler-Pilot | hergeleitet | Reduktion aus Mischrechtecken nach geeigneter Umbenennung; bleibt konditional an der Fehlerobergrenze |
| Keine Folgerung allein aus lokalen bijektiven Projektionen/kleinem Assoziator | widerlegt in den genannten lokalen Reichweiten | explizite OA4 und Prolongationsfamilie; p prim, nicht die Gesamtlänge p |

**Abgrenzung:** Keine Änderung am Repo, kein Lean-Lauf, keine Prioritätsbehauptung. Astras Bericht `docs/fernziel/LEMMA_Z_ALLGEMEIN2_ASTRA.md` aus [PR #861](https://github.com/Justus42/covering-arrays-theory/pull/861), Blob `fa89f98ffb50479b1977ad3a6bca3371bd19bced`, §§1–14 gelesen; insbesondere §§8–13. Der Anschluss an (V) in §2 unten benutzt (V) als noch nicht gegengelesenen Eingang. Die eigentliche neue T-Aussage und ihre Löschbilanz leite ich dagegen vollständig her. Die Rechnungen sind eigene Kontrollen, nicht die Grundlage der asymptotischen Herleitungen. Der neue Hexagon-Text von Hiro Nakanishi, [*Rigidity and Stability in Tilings of Finite Abelian Groups*, 2612.07307v1](https://hexagonmath.org/pdf/2612.07307v1), Abstract, §§2.1, 8 im PDF gelesen: setzt exakte paarweise Pflasterungen symmetrischer Faktoren voraus; keine Anwendung oder Gleichsetzung mit unserem approximativen K/R. Zu den kleinen MDS-Ordnungen siehe [Kokkala–Krotov–Östergård, arXiv:1411.5822](https://arxiv.org/abs/1411.5822); nicht als Eingang benutzt. Alle neuen Argumente hier sind kombinatorisch; kein externer Stabilitätssatz und kein Weil/Bézout-Eingang.

### Notation

`p` ungerade prim, `N=p−2`, `Q=p^N`. T⊂[p]^p trifft jede Fläche mit zwei freien Koordinaten. c=|T|−Q≥0, Fenster c≤KQ/p mit festem K. Konflikt: Hammingabstand 1 oder 2. M die größte Paarungszahl, τ die kleinste Knotenüberdeckung. Gewählt werden zwei Ausgabekoordinaten, die übrigen N sind Eingaben. Jede Eingabe hat mindestens einen Ausgabewert in T. Ein Graph G hat Q Punkte (nicht zwingend G⊂T), L=|T∖G|=c+|G∖T|. Jede Projektion von G (zwei beliebige Koordinaten weglassen) hat höchstens L Lücken, und **dieselben L Punkte** müssen alle Lücken treffen. Letztgenannte gemeinsame Überdeckungsbedingung ist entscheidend. Für c=0 sind alle Projektionen injektiv, also M=0. Im Folgenden c>0. Die gesuchte schwache Form (St*) lautet M=o(pc) gleichmäßig im Fenster; unsere T-Aussage liefert sogar τ=o(pc) in ihrer Trägerklasse.

## 1. Ein robuster Test für Benennungen

**Lemma A (hergeleitet).** Für endliche abelsche Gruppen U,V und g:U→V bezeichnet ρ die Fehlerwahrscheinlichkeit von

    g(z+s+t)−g(z+s)−g(z+t)+g(z)=0

bei unabhängigen gleichverteilten z,s,t. Der Abstand zu einer verschobenen Gruppenhomomorphie ist ≤12ρ. Bei ρ≤1/12 gilt die stärkere Grenze ρ/(1−2ρ).

Herleitung (auch Astras §8 benutzt dieses Argument): Fixiere z mit bedingter Quote ≤ρ, setze b(s)=g(z+s)−g(z). Der Additivitätsfehler von b ist ≤ρ. Für jedes x sind die Werte b(x+u)−b(u) und b(x+v)−b(v) mit Wahrscheinlichkeit ≥1−2ρ gleich: benutze b(x+u+v)=b(x+u)+b(v)=b(x+v)+b(u). Daher hat der häufigste Wert L(x) Masse ≥1−2ρ. Die drei Differenzen zu x,y,x+y teleskopieren. Für 6ρ<1 gibt es ein u, bei dem alle drei ihre häufigsten Werte haben, also L(x+y)=L(x)+L(y). Für zufällige x,u lautet die richtige Additionsgleichung b(x+u)−b(u)=b(x). Ist b(x)≠L(x), scheitert sie mit Wahrscheinlichkeit ≥1−2ρ. Somit Abstand ≤ρ/(1−2ρ). Für ρ≥1/12 ist die grobe Schranke automatisch. Über F_p ist L linear (Vektorraumversion).

Benennung einer Symbolmenge heißt eine Bijektion λ:[p]→F_p. Die natürliche identifizierungsunabhängige Operation ist der ternäre Ausdruck

    H_λ(u,v,w)=λ^{-1}(λ(u)−λ(v)+λ(w)).                     (1)

Er ist unverändert unter nachträglichen invertierbaren affinen Änderungen von λ. Definiere die Distanz der Benennungen

    Δ(λ,μ)= min_{a≠0,b} Pr_x[ μ(x)≠aλ(x)+b ],
    D_S(λ,μ)=min(1, Σ_{i∈S}Δ(λ_i,μ_i)).                  (2)

Diese Größen sind symmetrisch und erfüllen die Dreiecksungleichung: komponiere die optimalen invertierbaren affinen Änderungen und benutze die Vereinigungsschranke. Die Kappung bei 1 ist subadditiv. Die Symbolnamen selbst müssen nicht identisch sein; nur ihre affine Klasse ist relevant.

### 1.1 Stabilität eines einzelnen Ausgabekanals

Zwei vollständige affin-isotope MDS-Blätter P,P' auf gleichen Achsen haben (nach ihren **je eigenen** Benennungen) affine Graphdarstellungen über demselben Ausgabepaar. Jede Eingabespalte hat in beiden Ausgabekomponenten einen von null verschiedenen Koeffizienten (Unabhängigkeit von beiden Ausgabespalten). Graphabstand ε: Anteil der Eingabewörter, bei denen die Ausgabepaare differieren. Er ist gleich der halben normierten symmetrischen Differenz der Punktmengen.

Fixiere mindestens zwei freie Eingaben i,j. Wähle die übrigen Eingaben sowie ein zufälliges Rechteck auf i,j. Die Werte u,v,w in drei Ecken des ersten skalaren Ausgabekanals von P sind unabhängig gleichverteilt: auf jeder Basiszeile und -spalte ist die Abbildung eine Permutation. Der vierte Wert ist H_λ(v,u,w). Stimmen die beiden Blätter an allen vier Ecken überein, ist dies zugleich H_μ(v,u,w). Also

    Pr_{u,v,w}[H_λ(u,v,w)≠H_μ(u,v,w)]≤4ε.                (3)

Auch wenn der übrige Kontext variiert, bleibt dieselbe Heap-Operation (1) gültig. Lemma A für μ∘λ^{-1} liefert für ε≤1/100 eine affine Approximation mit Fehler ≤5ε. Diese Approximation ist invertierbar: μ∘λ^{-1} ist eine Permutation, und eine konstante Abbildung könnte auf höchstens 1/p Anteil stimmen. Dasselbe gilt für den zweiten Ausgabekanal.

### 1.2 Der kollektive Benennungspreis (Satz G)

**Satz G (hergeleitet).** Unter obigen Bedingungen, mindestens zwei Eingaben, gilt über alle gemeinsamen Achsen einschließlich beider Ausgaben

    D_all(λ,μ) ≤ 100 ε.                                  (G)

Für ε≤1/100 gilt sogar **ohne Kappung** `Σ Δ ≤ 18 ε`. Insbesondere hängt der Preis nicht von der Zahl der Achsen ab.

Beweis. Es genügt eine skalare Ausgabekomponente zur Kopplung aller Eingaben. Nach §1.1 ist die Umbenennung des Ausgabesymbols bis auf 5ε durch `a λ_o+b` beschrieben. Auf mindestens 1−6ε der Eingabewörter stimmen außerdem die Ausgaben von P und P' überein. Nach Einsetzen in die beiden linearen Gleichungen erhalten wir

    Σ_i W_i(x_i)=const,
    W_i(t)=γ_i μ_i(t)−a β_i λ_i(t),                      (4)

mit Wahrscheinlichkeit ≥1−ζ, ζ=6ε≤1/16. Die γ_i,β_i sind ungleich null. Die W_i sind unabhängige Zufallsgrößen.

Elementare Konzentrationsbehauptung: Ist die Summe unabhängiger diskreter Größen mit Wahrscheinlichkeit ≥1−ζ gleich einem festen Wert, und ζ≤1/16, dann hat jede Größe einen Modalwert mit Masse 1−α_i, `Σ_i α_i ≤ 4ζ/3`. Tatsächlich hat jede Einzelverteilung, auch jede Teilsumme, maximale Masse ≥1−ζ (konditioniere auf den Rest). Also α_i≤ζ. Wäre Σα_i≥1/4, wähle eine Teilmenge mit Summe in [1/4,5/16]. Ihre Teilsumme ist mit Wahrscheinlichkeit ≥11/16 die Summe ihrer Modi (kein Fehler), aber mit Wahrscheinlichkeit ≥(11/16)(1/4)>ζ verschieden (genau ein Fehler, durch Unabhängigkeit). Kein anderer Wert kann Masse≥1−ζ haben, Widerspruch. Somit Σα_i<1/4. Die Summe aller Modi muss der Zielwert sein, weil sie Masse≥3/4 hat. Genau ein Fehler hat Wahrscheinlichkeit ≥(3/4)Σα_i und trifft den Zielwert nie. Behauptung.

In (4) macht ein Modalwert die Benennung μ_i zu einer invertierbaren affinen Funktion von λ_i. Also Σ Eingabe-Δ≤4ζ/3=8ε. Beide Ausgabe-Δ≤5ε, insgesamt ≤18ε. Für ε>1/100 genügt die Kappung in (2). ∎

**Umbenennungslemma (hergeleitet).** Sind auf allen Achsen eines Blatts P neue globale Labels λ vorgegeben, gibt es ein in λ affin dargestelltes Blatt P' mit

    |P∖P'|/|P| ≤ D_all(μ,λ).                              (5)

Wähle je Achse ein optimales μ≈aλ+b. Setze diese affinen Funktionen in die Gleichungen des Blatts ein. Der neue Zeilenraum hat weiterhin paarweise unabhängige Prüfspalten, denn nur nichtverschwindende Skalierungen der Spalten und invertierbare Zeilenoperationen ändern sich. Ein Wort aus P bleibt in P', sofern alle seine Symbolbenennungen stimmen. Alle Randverteilungen auf einer einzelnen Achse sind gleichverteilt. Vereinigungsschranke, nötigenfalls Kappung. **Die kollektive Schranke (G) ist der Grund dafür, dass in (5) kein Faktor p entsteht.** Eine separate Anwendung des Heapsatzes auf alle Eingaben hätte einen solchen Faktor.

## 2. Drei Kreuzfamilien (Satz S): keine gemeinsame Symbolwahl nötig

Seien I,J,K paarweise disjunkte Fixiermengen von Achsen, so dass nach Fixieren je zweier Mengen mindestens vier Achsen frei bleiben. Für jede Teilmenge A∈{I,J,K} und jedes Wort w auf A gebe man ein vollständiges lokal affin-isotopes Blatt P_{A,w} (Korang 2, nichtentartet) im Schnitt T_{A=w} vor. Die Prüfmatrizen, Ausgabepaare und **sämtliche Symbolnamen** dürfen mit A,w wechseln. Setze

    L_A=Σ_w |T_{A=w}∖P_{A,w}|.

**Satz S (hergeleitet).** Es gibt eine gemeinsame Benennung der Symbole aller Achsen und in dieser Benennung affine Blätter P'_{I,w} mit

    L_I^gemeinsam := Σ_w |T_{I=w}∖P'_{I,w}|
                    ≤ L_I + 200(2L_I+L_J+L_K).           (S)

Die Konstanten sind unabhängig von p, |I|, |J|, |K|.

**Herleitung.** Für disjunkte A,B betrachte die Einschränkungen P_{A,w}|_{B=v} und P_{B,v}|_{A=w}. Sie sind wiederum affin-isotope nichtentartete vollständige Blätter auf dem gemeinsamen Rest, da jede Zweierspaltenprojektion bijektiv war. Wähle auf diesem Rest für beide dasselbe beliebige Ausgabepaar. Der Graphabstand ε_{w,v} ist die halbe symmetrische Differenz, geteilt durch Q/p^{|A|+|B|}. Dreiecksungleichung über T_{A=w,B=v}. Nach Mittelung über w,v:

    E ε_{w,v} ≤ (L_A+L_B)/Q.                             (6)

Denn in jedem A-Schnitt hat T mindestens |P| Punkte, also |T△P| = 2|T∖P|−(|T|−|P|) ≤2|T∖P|. Die Summation der Einschränkungen über v zerlegt diese symmetrische Differenz exakt. Dasselbe für B. Durch (G) ist der mittlere kollektive Namensabstand auf allen gemeinsamen Restachsen ≤100(L_A+L_B)/Q.

Wähle zufällig Referenzen w₀,v₀,u₀ in I,J,K. Die globalen Labels auf dem Komplement von I seien diejenigen von P_{I,w₀}; auf I beliebig. Für jedes w vergleiche P_{I,w} mit P_{J,v₀} und von dort mit P_{I,w₀}; dies koppelt alle freien Achsen außer J. Die noch ungekoppelten Achsen in J koppelt P_{K,u₀}, weil K disjunkt von J ist. Dreiecksungleichung (2) und Aufteilen der Achsenmengen (keine erneute Multiplikation mit deren Größe) zeigen, dass der gesamte gekappte Namensabstand höchstens die Summe dieser vier Kantenabstände ist. Mittlere Summe je w nach (6) ≤200(2L_I+L_J+L_K)/Q. Mindestens eine Referenzwahl erreicht das Mittel. (5) kostet dann insgesamt höchstens 200(2L_I+L_J+L_K) Punkte bei Reparatur der I-Blätter; die schon vorher fehlenden T-Punkte kosten höchstens L_I. ∎

**Anschluss an Astra (übernommen: Satz V aus PR #861, noch nicht als Ganzes gegengelesen).** Wähle |I|=1. Für ein Gegenbeispiel M≥θpc muss bereits die Summe der drei **namenfrei optimierten** Abstände L_I+L_J+L_K mindestens Ω_{θ,K}(min(pc,p^0,51·Q/p)) sein, selbst wenn alle Namen und Ausgabepaare pro Schnitt völlig unabhängig gewählt werden. Andernfalls liefert (S) passende gemeinsame Labels und die Ein-Achsen-Fassung V liefert τ≪L_I^gemeinsam+√p c=o(pc). Bei |I|=r=o(√p) gilt entsprechend V mit `r p^0,49 L_I^gemeinsam`; J,K können Einzelachsen sein, sofern disjunkt. Das eliminiert eine ganze Voraussetzung der alten Route, **nicht** das Auffinden der lokalen Blätter. Es ist nicht erforderlich, die Benennung selbst über eine Suchliste zu erraten.

## 3. Kleinschnittfassung mit wechselnden freien Achsen (Satz B)

Hier sei ein Graph f auf N Eingaben mit festem Ausgabepaar gewählt. `e_m^iso` bezeichne den mittleren Abstand in einem zufälligen m-Eingabenschnitt zur besten **affin-isotopen nichtentarteten** Graphabbildung (individuelle Benennungen aller freien Eingaben und Ausgaben pro Schnitt, einschließlich beliebiger Prüfmatrix). Für s≤m gilt `e_s^iso≤e_m^iso`: erweitere zufällig die freien s Achsen auf m, wähle ein optimales m-Modell und beschränke es. Die gemittelten zusätzlichen festen Werte sind gleichverteilt.

**Satz B (hergeleitet).** Für 6≤m≤N setze b=⌊m/2⌋ und k=⌈N/b⌉. Nach **einer** globalen geeigneten Symbolbenennung gibt es eine affine Abbildung auf allen N Eingaben mit Abstand

    d_N^gemeinsam ≤ 48 k² (1+800 k) e_m^iso.              (B)

Die globale Abbildung ist zunächst nicht notwendig nichtentartet. Die Blockierung erzwingt sie, wenn `d_N^gemeinsam+c/Q<1−1/p` (sonst hätte die Projektion eines entarteten Spaltenpaars höchstens Q/p Punkte). In diesem Fall gilt M≤τ≤c+Q d_N^gemeinsam.

**Herleitung.** Ziehe zufällig eine geordnete Partition der N Eingaben in k Blöcke von möglichst gleicher Größe, je 2 bis b (m≥6; N≥m; die untere Grenze folgt aus k=⌈N/b⌉). Jedes einzelne Modell auf einem Block oder auf der Vereinigung zweier Blöcke wird individuell optimal gewählt. Bei zufälliger Partition und gleichverteiltem festen Kontext hat jedes dieser Modelle mittleren Fehler ≤e=e_m^iso. Dazu braucht es keine Independence der Fehler.

Fixiere einen zufälligen vollständigen Referenzvektor z⁰. Für jeden Block B_r seien die globalen Eingabenamen diejenigen des B_r-Modells mit Kontext z⁰ außerhalb des Blocks. Die beiden globalen Ausgabenamen stammen aus dem Referenzmodell von B₁.

* **Transport derselben Blocknamen:** Für einen anderen Kontext z außerhalb von B_r, ändere die anderen Blöcke nacheinander vom Referenzkontext zu z. In einem Schritt, der B_j ändert, ist die Vereinigung B_r∪B_j das gemeinsame Modell, jeweils auf die beiden Endkontexte eingeschränkt. Die Namen auf B_r und den Ausgaben sind entlang dieser beiden Einschränkungen dieselben. (G) und die Dreiecksungleichung über f auf den beiden Endflächen kosten im Mittel ≤400e je Schritt (vier Fehlerterme). Alle Zwischenkontexte sind gleichverteilt, weil z⁰ und z unabhängig gleichverteilt sind und in disjunkten Blöcken gemischt werden. Die Summe über k−1 Schritte kostet ≤400(k−1)e.
* **Ausgabenamen:** Kopple das Referenzmodell von B_r mit dem von B₁ über B_r∪B₁ beim Referenzvektor. Der mittlere Preis auf den beiden Ausgaben ist ≤400e.
* **Vereinigung zweier Blöcke:** Vergleiche deren optimales Modell jeweils mit dem Einzelblockmodell nach einer zufälligen Einschränkung des anderen Blocks. Da die Namensdistanz nicht von dieser Einschränkung abhängt, gelten die Mittelabschätzungen ≤200e pro Kante. Transportiere beide Einzelblockmodelle zum Referenzkontext, die Ausgaben über eines von beiden. Summe ≤800 k e. Für einen Einzelblock ≤400 k e.

Mit (5) ist daher in den so gewählten globalen Namen der mittlere lokale affine Fehler auf jedem Block oder Blockpaar ≤(1+800k)e (gemittelt über Partition, Referenz, Kontext). Jetzt zerlege zwei unabhängige volle gleichverteilte Schritte in die jeweiligen k Teilschritte. Die Vierpunktdifferenz ist die teleskopierte Summe der k² gemischten Differenzen auf Einzelblöcken beziehungsweise Blockpaaren. Nach Wahl der Benennungen sind die Vollschritte in **diesen** Namen gleichverteilt, und jeder verschobene Basispunkt ist gleichverteilt. Pro gemischter Differenz scheitert der Test höchstens auf vier Fehlerereignissen zum lokalen affinen Modell. Anders als bei der rohen Näherung muss dieses nur auf dem betreffenden Schnitt gelten. Mittlere Fehlerquote ρ_N≤4k²(1+800k)e. Mindestens eine Partition/Referenz erreicht diese Grenze. Lemma A mit Faktor 12 liefert (B). ∎

**Quantitative Folge.** Bei m linear in p genügt ein namenfrei optimierter Kleinschnittfehler `e_m^iso=o(pc/Q)`, auch ohne konsistente Ausgabemodelle zwischen Schnitten (das Ausgabepaar in dieser Graphdarstellung bleibt fest). Allgemeiner genügt `e_m^iso=o((m/p)^3 pc/Q)`. Die Potenz 3 ist ein Preis der Transportkette und anschließend des Teleskopierens; nicht als scharf behauptet. Für kleine m ist das schwächer als Astras R mit **bereits festen** Namen, aber hier entfällt die vorherige Benennungsvoraussetzung. Umgekehrt muss ein Gegenbeispiel im Fenster die entsprechenden namenfreien Fehler aufweisen (auch wenn die globale affine Abbildung entartet wäre, ist ihr Fehler ≥1−1/p−c/Q). Kein Schluss auf einen kleinen Fehler aus Blockierung allein.

## 4. Grenze des Zyklusansatzes: zwei ernsthafte Gegenproben

### 4.1 Exakte OA4 über Primzahlen

Für p≥7 prim gibt es zwei verschiedene a,b∈F_p∖{0,1} mit gleichen quadratischen Charakteren für a,b und für a−1,b−1 (p−2≥5 Werte, vier Klassen). Definiere h(0)=0, h(t)=a t für Quadratreste t≠0, h(t)=b t sonst. Dann sind h und h−id Permutationen: die Faktoren a,b (bzw. a−1,b−1) haben jeweils gleichen Charakter, daher bleiben die beiden Klassen disjunkt und werden vollständig abgebildet. h ist nicht affin.

    C={(x,y, x+y, x+h(y)): x,y∈F_p}.                    (7)

Alle sechs Zweierspaltenprojektionen bijektiv, also exakt. Dennoch nicht affin-isotop: die Beziehung x+y zwingt in jeder angeblichen affinen Darstellung die drei zugehörigen Benennungen affin bezüglich der ursprünglichen Zahlen zu sein. Das folgt direkt durch Fixieren eines Arguments und Subtrahieren des Wertes bei null (Pexider-Identität ⇒ additiv). Die zweite Beziehung x+h(y) würde dann auch h affin erzwingen: Fixiere y und variiere x, daraus ist die zweite Ausgabebenennung affin, danach variiere y. Widerspruch. Somit können sogar die gemeinsamen symbolfreien Umschaltkarten zwischen den sechs Zweierprojektionen exakt schließen (jede ist eine bijektive Karte desselben C, ihre Übergänge komponieren trivial) und trotzdem erzwingen die zwei Ausgabekanäle **verschiedene** Heaps auf y. Nicht die abstrakten Kartenzyklen, sondern die Heap-Kompatibilität aus (G) ist das zusätzliche mathematische Glied.

**Nachgerechnet:** p=7,11,13,17, sämtliche sechs Projektionen; bei p=7 h=(0,3,6,1,5,4,2) und genau 228 von 343 Heap-Tripeln stimmen zwischen h und id nicht überein. Bei p=17 sind es 3712 von 4913. `gauge.py`.

### 4.2 Kleiner Assoziator allein reicht auch asymptotisch nicht

**Herleitung.** Für Primzahlen p≡5 mod 8 sei g=p−1=4m (m ungerade). Benutze die additive Gruppe U=F₂²×Z_m. Es gibt eine Automorphie α mit α−id ebenfalls invertierbar: auf F₂² ein Zyklus der drei Nichtnullvektoren, auf Z_m Multiplikation mit 2. Zwei orthogonale lateinische Quadrate auf U sind x+y und x+αy. Beide besitzen einen Transversalzug: für x+y wähle y=τ₁x, auf F₂² τ₁=α und auf Z_m τ₁=id; für x+αy wähle τ₂=id auf F₂² und α^{-1} auf Z_m. In beiden Fällen sind τ und id+βτ invertierbar, β der Koeffizient der zweiten Variablen.

Verlängere jedes Quadrat auf p Symbole, indem entlang seines Transversals die g Einträge durch ∞ ersetzt werden; die entfernten Werte werden in einer neuen letzten Zeile und Spalte genau an den entsprechenden Stellen eingetragen, ∞∞=∞. Jede Zeile und Spalte enthält jedes Symbol einmal. Die beiden Quadrate sind jetzt möglicherweise nicht orthogonal, aber mindestens g²−2g Ausgabepaare sind erhalten. Also fehlen höchstens 4p−3 Ausgabepaare. Ergänze für jedes fehlende Ausgabepaar genau eine neue Zeile mit festem Eingabepaar; T ist ein echtes blockierendes Vier-Spalten-Array mit c≤4p−3.

Der rohe Assoziator des verlängerten ersten Quadrats scheitert bei gleichverteilten Tripeln mit Wahrscheinlichkeit ≤3/p+4/g: falls alle Argumente alt sind und keine der vier ursprünglichen Gruppentafeleinträge auf dem Transversal liegt, gelten beide Auswertungen im alten U und stimmen. Jeder der vier Einträge hat gleichverteilte Argumente. Der Fehler ist O(1/p).

Trotzdem ist das verlängerte Quadrat von jeder zyklischen p-isotopen Addition mindestens einen konstanten Anteil entfernt. Wenn sein Abstand ε wäre, dann erfüllen auf U×U die Injektionen A,B,C:U→F_p die Pexider-Gleichung `C(x+y)=A(x)+B(y)+b` bis auf höchstens δ=`ε(p/g)^2+1/g` Fehler. Vier Pexider-Gleichungen auf einem Rechteck liefern den Heap-Test für C mit Fehler ≤4δ; die drei frei variierenden Argumente sind gleichverteilt über U. Für δ<1/48 folgt aus Lemma A eine verschobene Homomorphie U→F_p mit Fehler ≤1/10. Aber wegen |U|=p−1 ist jede solche Homomorphie trivial, und die Injektion C kann mit einer Konstanten auf höchstens 1/g Anteil übereinstimmen. Widerspruch für g≥2 bei der strikten Schwelle. Also

    ε ≥ (g/p)² (1/48−1/g).                              (8)

Dies ist für p→∞ eine positive Konstante (Primzahlen p≡5 mod 8 sind unbeschränkt). Der scheinbar natürliche „Assoziator O(c/Q) ⇒ affine Namen O(c/Q)“ ist **bereits im lokalen Zwei-Eingabenschnitt falsch**, selbst mit einem zweiten lateinischen Kanal und wenigen gemeinsamen Ergänzungszeilen. Die Reparatur kann eine Gruppe einer *anderen* Ordnung approximieren. Das ist keine Aussage über Länge p; insbesondere erlaubt das Beispiel keinen Schluss gegen Lemma Z. 

**Nachgerechnet:** p=5,13,29,53,101,149, beide verlängerten Quadrate exakt lateinisch, alle Projektionen von T geprüft; p=101 hat c=274, Assoziatorfehler 68976/1030301. Ein Transport zwischen zwei Zeilen hat Zykellängen 2,24,25,25,25 statt eines p-Zyklus. `loop.py`.

## 5. Zweiter Angriff: separables Modell ohne lineare Einzelkurven

Sei jetzt G Graph eines Modells

    F(x)=b+Σ_{i=1}^N v_i(x_i),       A_i=Im(v_i)⊂F_p²,   (9)

mit **beliebigen** Abbildungen v_i:[p]→F_p². Konstanten in v_i sind unschädlich. Keine Injektivität vorausgesetzt, keine Polynomialität, kein vorgegebener Korang. Definiere ε=L/Q. Die Projektion von G beim Weglassen zweier Eingaben i,j hat genau `Q/p²·(p²−|A_i+A_j|)` Lücken: für alle festen anderen Eingaben ist die Bildmenge eine Translation derselben Summe. Beim Weglassen einer Eingabe und einer Ausgabe zählen die fehlenden Elemente der jeweiligen skalaren Projektion von A_i. Daher zwingt die Blockierung

    d_{ij}=p²−|A_i+A_j|≤εp²,
    jede skalare Projektion von A_i hat mindestens (1−ε)p Werte,
    (1−ε)p≤|A_i|≤p.                                    (10)

Die erste Aussage verwendet nur die einzelne Projektion; §§7–8 werden auch die gemeinsamen Ergänzungspunkte ausnutzen. Bei L=O(c) gilt im Fenster ε≤K'/p mit festem K'.

## 6. Dünne nichtlineare Träger: ein allgemeiner gemeinsamer Differenzenpreis (Satz K)

Dieser Teil ist ein selbständiger Satz über Mengen. Wähle m der A_i, und schreibe zur Vereinfachung die Indizes 1,…,m. m hier ist Anzahl der Kurven, nicht die Kleinschnittdimension aus §3. Sie seien alle **dünn unter Translation** im Sinn

    n_i(a)=|A_i∩(A_i+a)|≤κ für a≠0,   |A_i|≤p.          (11)

Wir nehmen zunächst keine gemeinsame Polynomialdarstellung an und benutzen nicht, dass die A_i jeweils Graphen sind. 

### 6.1 Exakter Paarpreis

Sei r_{ij}(z) die Zahl der Darstellungen z=a+b, a∈A_i,b∈A_j, und E_{ij}=Σ_z binom(r_{ij}(z),2). Dann

    2 E_{ij}=Σ_{a≠0} n_i(a)n_j(a),
    Σ_z (r_{ij}(z)−1)_+ = |A_i||A_j|−|A_i+A_j| ≤ d_{ij}.

Setze ν=min_i |A_i|(|A_i|−1). Aus Cauchy-Schwarz über die p²−1 Nichtnullvektoren folgt

    Σ_{i<j} E_{ij} ≥ (m²ν²/(p²−1)−mκp(p−1))/4.         (12)

Denn Σ n_i=|A_i|(|A_i|−1), und Σ n_i²≤κp(p−1). Der Preis ist in jedem Faktor gemeinsam und nicht an eine ausgewählte Richtung gebunden.

### 6.2 Große Summenfasern ohne Gradannahme

Die Versuchsidee „jede Faser hat wenige Darstellungen“ ist falsch: die Parabel A={(x,x²)} und −A haben für p ungerade genau p−1 Lücken, aber r(0)=p; alle anderen besetzten Summen sind einfach. **Nachgerechnet** p=7,11,17,31,61. Genau solche großen Fasern ruinieren eine bloße zweite-Moment-Abschätzung mit Faktor κ. Wir zählen sie gemeinsam.

Für einen festen i und alle j≠i,z mit `r_{ij}(z)≥t` betrachte die Teilmengen

    S_{j,z}=A_i∩(z−A_j).                                (13)

Zwei solche Mengen zum selben j und verschiedenen z schneiden sich in höchstens κ Punkten nach (11). Für j≠k gilt dagegen

    binom(|S_{j,z}∩S_{k,w}|,2) ≤ d_{jk}.                 (14)

Denn aus einem Schnitt der Größe u erhalten A_j,A_k zwei zueinander verschobene u-elementige Teilmengen. Für jede ungeordnete Zweierwahl im gemeinsamen verschobenen Teil liefern dessen zwei Reihenfolgen eine doppelte Summe. Diese Paare von Darstellungen sind sämtlich disjunkt, auch wenn mehrere dieselbe Summe treffen. In einer Faser der Größe r kann man höchstens floor(r/2) disjunkte Paarungen bilden, und dies ist ≤r−1 für r≥2. Also folgt (14) aus dem zweiten Paarpreis in §6.1. Setze

    μ_{jk}=(1+√(1+8d_{jk}))/2 ≤ 1+√(2 d_{jk}),
    U=Σ_{j<k} μ_{jk}.

Für einen festen j sei W_{ij} die Summe der Größen seiner reichen Teilmengen (13), q_{ij} deren Zahl. Paarweise Inzidenz Cauchy-Schwarz auf A_i, mit |A_i|≤p und q_{ij}≤W_{ij}/t, ergibt

    W_{ij}² ≤ p(W_{ij}+κ q_{ij}²),
    W_{ij} ≤ p/(1−κ p/t²),  falls κp/t²<1.

Schreibe a=p/[t(1−κp/t²)], also q_{ij}≤a. Für die gesamte reiche Familie bei festem i, W_i=Σ_j W_ij, benutze (14). Die Summe der **geordneten** paarweisen Schnitte ist höchstens `a²((m−1)κ+2U)` (wir dürfen auch Paare mit Index i in U mitzählen). Nochmals Cauchy-Schwarz:

    W_i²≤p(W_i+a²((m−1)κ+2U));
    W_i≤p+√(p a²((m−1)κ+2U)).                          (15)

Dies beherrscht alle großen Fasern gleichzeitig, sogar bei verschiedenen Paarverlusten; keine Behauptung, sie seien alle klein. Für r<t gilt `binom(r,2)≤(t/2)(r−1)_+`; für reiche Fasern gilt `binom(r,2)≤(p−1)r/2`. Summiere erst über j bei i, dann über i, wobei jede reiche Faser zweimal erscheint. Somit

    Σ E_ij ≤ (t/2)Σ d_ij + (p−1)/4 Σ_i W_i.             (16)

### 6.3 Folgerung über alle dünnen Träger (auch mittlerer Fehler)

**Satz K (hergeleitet).** Wenn m≥2 und t²>κp, setze `bar d=Σ_{i<j}d_ij/binom(m,2)`. Aus (12),(15),(16), dividiert durch mp(p−1)/4, folgt exakt

    m ν²/[(p²−1)p(p−1)] − κ
      ≤ [t bar d/(p(p−1))](m−1) + 1
         + [√p/(t(1−κp/t²))]√[(m−1)κ+2U].            (K)

Jensen: `U≤binom(m,2)(1+√(2 bar d))`. Insbesondere für p→∞, |A_i|≥(1−o(1))p gleichmäßig, κ=o(√p) und `bar d=o(p^(6/5))`, setze t=⌈p^(4/5)⌉. Der Koeffizient ν²/…=1−o(1), der erste Term rechts ist o(m), ebenso der letzte (κ=o(√p), √p/t=p^−3/10, bar d^(1/4)=o(p^3/10)). Also

    m ≤ (1+o(1))(κ+1).                                 (17)

m≤1 ist automatisch. In unserem separablen Problem genügen schon (10): bar d≤εp²=O(p), |A_i|≥p−O(1). Wichtig: Für die dünnen Kurven darf man **eine beliebige Unterfamilie** der N Träger benutzen. Kein Vollkatalog und keine gemeinsamen Karten. Beispielsweise wenn κ=p^0,4, gibt es höchstens (1+o(1))p^0,4 solcher Träger. 

**Anwendung auf gebogene polynomial beschriebene Graphen.** Sei A Teilmenge eines Graphen `(t,h(t))` nach beliebigem invertierbarem affinem Koordinatenwechsel in F_p², h nichtaffin, Grad d<p. Die Teilmenge darf wiederholte Parameterbilder im ursprünglichen v_i haben. Jeder von null verschiedene Translationsvektor hat in Graphkoordinaten Form (a,b). Für a=0, b≠0 kein Schnitt. Für a≠0 ist `h(t+a)−h(t)−b` ein nichtnull Polynom vom Grad d−1 (Leitkoeffizient da≠0). Also κ≤d−1. Verschiedene Kurven können völlig verschiedene Graphprojektionen besitzen; kein Bézout nötig. Damit deckt (17) auch Grade D=o(√p), nicht nur feste Grade ab.

**Gegenprobe auf falsche Verstärkung:** Dieselbe Parabel mit zwei verschiedenen Negativ-Translationsnachbarn ist nicht möglich in einer Familie fast pflasternder Kurven: diese Nachbarn sind Verschiebungen voneinander; ihre Summe hat höchstens p(p+1)/2 Punkte. `curves.py` vergleicht außerdem (12) und (16) anhand expliziter Konvolutionen und einer unabhängigen Differenzenbilanz, einschließlich teilweiser Graphen und großer Fasern, p bis 101.

## 7. Der kollektive Lochpreis für fast volle Geraden (Satz R)

Jetzt benutzen wir wieder die gemeinsame Ergänzung E=T∖G, L=|E|, nicht bloß die Projektionseigenschaften (10). Seien unter den N Eingabekurven s≥p/3 Kurven A_i mit je einer Geraden ℓ_i, so dass

    P_i=A_i∩ℓ_i, d_i=p−|P_i| ≤ p/20,  O_i=A_i∖ℓ_i,
    a_i=|O_i|≤d_i,  D=Σ_{i=1}^s d_i.

**Satz R (hergeleitet).** Für ε=L/Q≤K'/p mit festem K' gilt gleichmäßig für großes p

    D=O(ε p)=O_{K'}(1).                       (R)

Also sind bis auf O(1) dieser Kurven nicht nur *fast* Geraden, sondern vollständige p-Punkt-Geraden, und ihre Parametrisierungen bijektiv. Die anderen N−s Kurven bleiben beliebig. Voraussetzung s≥p/3, nicht s=p−2. 

### 7.1 Erste Preisstufe: unabhängig Pairs ⇒ D≤εp²

Alle Richtungen der ℓ_i sind verschieden, denn bei parallelen Geraden decken die Hauptteile zusammen höchstens p Punkte, und die Restprodukte höchstens p(a_i+a_j)≤p²/10. Das widerspricht (10) für großes p. Keine Richtung ist eine Ausgabeachse: Projektion des Hauptteils auf den anderen Ausgabekanal wäre dann konstant und der ganze Träger hätte dort höchstens 1+a_i Werte. Schreibe ℓ_i=b_i+F_p u_i und bezeichne die fehlenden Skalare des Hauptteils durch M_i, |M_i|=d_i. Für i≠j deckt P_i+P_j exakt `(p−d_i)(p−d_j)` Punkte, denn u_i,u_j Basis. Betrachtet man nur Hauptteile, fehlen p(d_i+d_j)−d_id_j Punkte.

Was können die restlichen Produkte ergänzen? Für a∈O_i schreibe relativ zu (u_i,u_j)

    a−b_i=α_i(j)u_i+β_i(j)u_j.

Weil a nicht auf ℓ_i liegt, ist j↦α_i(j) injektiv: bei gleicher Zahl zweier verschiedener j müsste der nichtnull Rest in zwei verschiedenen Richtungen liegen. Also kann a die fehlende i-Koordinate für höchstens d_i Nachbarindizes j treffen, je mit höchstens p Ergänzungen. Ist die i-Koordinate nicht fehlend, können höchstens d_j Produkte mit P_j die andere Lücke treffen (j-Koordinate läuft injektiv). Der über alle geordneten i,j summierte Preis der Produkte O_i+P_j ist höchstens `p Σ a_i d_i + Σ a_i(D−d_i)`. Die O_i+O_j-Produkte können höchstens Σ_{i<j}a_i a_j Lücken füllen. Folglich

    Σ_{i<j} d_{ij}
      ≥ p(s−1)D − Σ_{i<j}d_id_j
                 − pΣ_i a_id_i − Σ_i a_i(D−d_i) − Σ_{i<j}a_i a_j
      ≥ p(s−1)D − (p²/20)D − 2D²
      ≥ (p s/2) D.                                    (18)

Letzte Stufe für s≥p/3, D≤ps/20, s≥4: der mittlere Klammerfaktor mindestens 0,75s−1≥s/2. Aus der einzelnen Schranke d_ij≤εp² folgt D≤εp(s−1)≤εp². Bislang **keine** gemeinsame E-Bilanz; die Grenze erlaubt für ε∼1/p noch D=Θ(p).

### 7.2 Zweite Preisstufe: dieselben L Zusatzpunkte ⇒ D=O(εp)

Für einen Punkt e∈E mit Eingabewort x und Ausgabe y definiere R_e=y−F(x)≠0. Projiziert man e unter Verlust des Eingabepaars i,j, fehlt der getroffene Slot in G genau dann, wenn `R_e+v_i(x_i)+v_j(x_j) ∉ A_i+A_j`. Wenn v_i(x_i) und v_j(x_j) auf den jeweiligen Hauptgeraden liegen, muss insbesondere dessen Hauptteil-Darstellung fehlen. Decompose R_e=α_i u_i+α_j u_j. Für festen i mit R_e nicht parallel u_i ist j↦α_i wiederum injektiv, also Δi trifft M_i bei höchstens d_i Nachbarn. Für höchstens **einen** i ist R_e parallel u_i; dieser kann für alle s−1 Nachbarn zahlen. Daher deckt e insgesamt höchstens

    s−1 + D + s b(x)                                    (19)

fehlende Projektionen unter diesen Paaren, wobei `b(x)=# {i≤s: v_i(x_i)∉ℓ_i}`. Die letzten sb(x) zahlen großzügig alle Paare mit mindestens einer Eingabe außerhalb ihrer Hauptgeraden. Hier ist die gemeinsame E-Menge unersetzlich. 

Für gleichverteiltes x sind diese Ereignisse unabhängig. Ihr Mittel λ≤D/p≤εp: pro i gibt es mindestens p−d_i verschiedene Hauptteilbilder und damit mindestens p−d_i Symbole auf der Hauptgeraden, selbst wenn v_i nicht injektiv ist. Deshalb

    Pr[b(x)≥t] ≤ E binom(b(x),t) ≤ λ^t/t!               (20)

(Fakultätsmoment und Unabhängigkeit). Über jedem Eingabewort können höchstens p²−1 zusätzliche Punkte liegen. Seltene E-Punkte mit b≥t zahlen höchstens binom(s,2)≤p²/2 Paare je Punkt. Gesamter seltener Beitrag also ≤ `Q p⁴ (εp)^t/(2t!)`. Für t=⌈10 log p⌉, festes K', relativ zu Lp=ε Q p höchstens `p⁴(K')^(t−1)/(2t!)=o(1)` **gleichmäßig für jedes ε>0** mit εp≤K'. Der Fakultätssatz genügt, keine Konzentrationsannahme über E nötig. Die Punkte von E dürfen absichtlich in extremen Eingabewörtern konzentriert werden; (20) begrenzt dennoch ihre Gesamtzahl. 

Aus (18) folgt: mindestens `Q/p² Σ d_ij ≥ Q sD/(2p)≥QD/6` Slots müssen erfüllt werden. (19),(20) ergeben gemeinsam

    QD/6 ≤ L[p(t+1)+D] + o(Lp).

Für ε klein genug liefert das D≤12 εp(t+2). **Jetzt der entscheidende zweite Durchgang:** Wegen dieses verbesserten D gilt λ≤D/p=O(ε log p), statt O(εp). Benutze (20) erneut, diesmal mit der festen Grenze t=6. Der relative seltene Beitrag, geteilt durch Lp, ist höchstens

    p³ (C ε log p)^6/(2·6! ε)
       = O(p³ ε^5 log^6 p) = O_{K'}(p^−2 log^6 p)=o(1).

Dies gilt gleichmäßig bis zu beliebig kleinem ε>0. Die Mehrheit der E-Punkte kostet damit in (19) nur `7p+D`; dieselbe Lochungleichung liefert D/6≤ε(7p+D)+o(εp), somit beispielsweise **D≤96 εp** für großes p (ε≤1/12, relativer Rest höchstens 1). D ganzzahlig; bei εp→0 folgt sogar D=0. Der logarithmische Verlust der ersten Runde verschwindet vollständig. ∎

**Spezialpreis für nur Geradenbilder, eventuell nicht injektive Parameter (hergeleitet).** Wenn alle A_i in den gewählten Geraden liegen und daher b(x)=0, gilt sogar ohne Seltenheitsteil

    D[(1−ε/2)(s−1)−ε p] ≤ ε p(s−1),

weil `d_i≤εp` (Projektion auf einen anderen Ausgabekanal) und die Summe der genau `p(d_i+d_j)−d_id_j` Paarlücken mindestens `(1−ε/2)p(s−1)D` ist. Also D=O(εp), nicht bloß logarithmisch, wenn s≥p/3. Dieser Preis zeigt, warum „fast jede einzelne Projektion ist bijektiv“ nicht hinreicht: andernfalls könnten alle Koordinaten je einen fehlenden Symbolwert haben.

**Exakte Gegenproben:**

* `repair.py`: alle s=p−2 Geradenparameter mit einem fehlenden Wert 0 (0 wird auf 1 abgebildet). Jedes einzelne Eingabepaar hat nur 2p−1 Lücken von p². Trotzdem ist aus dem Spezialpreis `L/Q≥binom(s,2)(2p−1)/(p²(2s−1))→1/2`, also kein gemeinsamer Überschuss O(Q/p). Direkte Auszählung aller Eingabewörter und Nichtnullresiduen p=5,7: maximale Punktkapazität 3 bzw. 8 (allgemeine Obergrenze 5 bzw. 9); zusätzlich tatsächliches blockierendes T=G∪C (C linear) und sämtliche Lücken unabhängig geprüft. Bei p=7 Q=16807, L=9031, insgesamt 44590 fehlende Paar-Slots, maximal acht je tatsächlichem Ergänzungspunkt.
* `nearlines.py`: jeder Träger ist eine Gerade ohne den Ursprung plus der Punkt (0,1). Bei den verschiedenen nichtnull Steigungen i,j fehlen pro Paar **exakt 2p−3** Punkte: die Ausgangslücken sind 2p−1, die zwei gemischten Restprodukte füllen je genau eine, und 2(0,1) ist schon im Hauptprodukt (p ungerade). Trotzdem muss L sehr groß sein. Der Prüfer löst eine exakte ganzzahlige Kapazitätsrelaxation: Verteilung b ist binomial(s,1/p), je Eingabewort p²−1 mögliche Zusatzpunkte; belege in absteigender Reihenfolge der Kapazität (19) die Slots bis die gesamte Lückenmasse erreicht ist. Das ist eine **untere Schranke**, kein Suchlauf nach einem echten T. Für p=101 ergibt die Relaxation L/Q≥0,097387; für p=1009 ≥0,082099, d.h. pL/Q≥82,838. Bei p=5,7 alle tatsächlichen Residualkapazitäten unabhängig von der groben Schranke ausgerechnet, inklusive der extrem seltenen Wörter, die viele Paare treffen (p=7 exakt ein Zusatzpunkt mit Kapazität 10). Diese Probe verhindert den falschen Ersatz der gemeinsamen Kapazität durch eine konstante Punktgrenze.

## 8. Mehrheitsgeraden genügen (Satz H)

**Herleitung.** Fixiere η∈(0,1/4]. Angenommen s≥(1/2−η/2)p der Träger A_i besitzen eine Gerade ℓ_i mit m_i≥(1/2+η)p Punkten. Unter (10), ε≤K'/p, sind alle diese s Geradenrichtungen verschieden: bei gleicher Richtung haben die m_i m_j Produkte auf einer Geraden höchstens p verschiedene Summen, also d_ij≥m_i m_j−p, zu groß. Keine Ausgabeachsenrichtung wegen (10).

Für jeden j mit solcher Geraden, jeden anderen i, partitioniere A_i nach den Parallelen zu ℓ_j. D_{i,j}=|A_i| minus Zahl besetzter Klassen. In einer Klasse wähle einen Vertreter. Die Translatierten des reichen Teils P_j durch jeden weiteren Punkt derselben Klasse schneiden die Translation zum Vertreter in mindestens `2m_j−p≥2ηp` Punkten, weil zwei Teilmengen einer p-Punkt-Geraden mit je m_j Elementen so viele gemeinsame Punkte haben. Jede solche Überlappung ist ein Verlust an verschiedenen Summen, konditioniert auf den Vertreter: unterschiedliche Klassen liefern disjunkte Geraden; innerhalb einer Klasse zählen wir pro zusätzlichem Darstellungspunkt genau einmal gegenüber dem Vertreter. Also

    2ηp D_{i,j} ≤ d_{ij} ≤ εp²,  D_{i,j}≤εp/(2η).      (21)

Für i selbst reich: Jeder Punkt außerhalb ℓ_i sieht die m_i Geradenpunkte in verschiedenen projektiven Richtungen. Mindestens m_i+s−(p+1)≥ηp/2−1≥ηp/3 dieser Richtungen stammen von anderen reichen Trägern. Für festes j hat jede ℓ_j-Parallele höchstens einen Punkt auf ℓ_i; die Zahl der Außenpunkte, die solch einen Treffer haben, ist somit höchstens D_{i,j}, weil man den Hauptpunkt als Vertreter behalten kann. Summiere (21):

    |A_i∖ℓ_i| ≤ [s ε p/(2η)]/(ηp/3)=O(εp/η²).

Daraus `d_i=p−m_i = (p−|A_i|)+|A_i∖ℓ_i|=O(εp/η²)=O_{K',η}(1)`. Für großes p ist d_i≤p/20 und s≥p/3. Satz R greift. **Ergebnis H:** Die ganze Mehrheitsfamilie hat nur O_{K',η}(1) fehlende Geradenpunkte. Das gilt auch wenn die übrigen Kurven keine Geraden sind. ∎

`rich.py` prüft (21) unabhängig über direkte Summenmengen für zufällige Paare p=7,17,31,61. Es liefert auch dicke Gegenproben gegen einen zu einfachen Strukturansatz: zwei lange Parallelstreifen, `(x, x+1_{x≥(p+1)/2})`, haben Translationspreis p−2, größte Gerade (p+1)/2, erste skalare Projektion voll, zweite p−1. Sie sind also weder dünn noch mehrheitsreich (festes η>0), obwohl die Einzelachsenprojektionen fast bijektiv sind. Sie bestehen **nicht** als vollständige Gesamtkonstruktion; zeigen nur die genaue verbleibende Trägerklasse.

## 9. Der neue unendliche Bereich von (St*) (Satz T)

### 9.1 Gemeinsames Löschlemma ohne weitere Inzidenztheorie

**Herleitung.** Sei G wie in (9). Wenn bis auf r=o(√p) Träger alle A_i vollständige Geraden sind, dann liefert eine unabhängige Umbenennung jedes der betreffenden Eingabesymbole eine lineare Parametrisierung der Geraden. Deren Richtungen sind paarweise verschieden und verschieden von den Ausgabeachsen (aus (10), ε<1−1/p). Fixiere die r anderen Eingaben, I. Jede der p^r G-Zellen ist nun ein vollständiges affin-lineares Blatt der Kodimension zwei bezüglich **derselben** Prüfmatrix auf den p−r übrigen Achsen. Sei B=Q/p^r. Wir zeigen hier direkt

    τ(T) ≪ (r+1)L + (r√p+r²)c.                          (Lösch)

Verwandt ist (G) in Astras früherem [LEMMA_Z_STRUKTUR_ASTRA.md §4](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LEMMA_Z_STRUKTUR_ASTRA.md), mit stärkerer Feinabstimmung; im Folgenden die vollständige kurze Argumentation für r=o(√p).

Entferne E=T∖G (Kosten L). In einer Zelle, in der von G weniger als 3B/4 Punkte tatsächlich in T liegen, entferne alle verbleibenden Punkte; das kostet höchstens das Dreifache der Zahl fehlender G-Punkte (insgesamt ≤3(L−c)). Die übrigen Zellen sind dicht.

Betrachte eine Zeile Z, indem bei festgehaltenen anderen I-Werten genau ein Index i∈I variiert. Der Überschuss c_Z=|T_Z|−pB≥0. Sei L_Z=|T_Z∖G_Z|. Für jede freie Spaltenrichtung h_j sind die Bilder der einzelnen Zellen beim Weglassen von i,j parallele Hyperebenen, also entweder identisch oder disjunkt; je Zelle B Punkte. Die Klasse von u≥2 dichten Zellen mit gleichem Bild enthält mindestens 3uB/4 tatsächliche Punkte, also mindestens (u−1)B/2 überzählige Einträge. Da das Original T_Z beim Weglassen von i,j alles trifft, ist die Zahl überzähliger Einträge exakt c_Z. Folglich für jede zulässige Richtung j

    D_j:=Σ_{Bildklassen}(u−1)≤2c_Z/B.                   (22)

Entferne zunächst doppelte Syndrome bis auf einen Vertreter, mit Kosten ≤2c_Z (jede solche Wiederholung ist eine Wiederholung für eine beliebige freie Richtung). Es bleiben s verschiedene ebene Syndrompunkte, s≤p. Falls s<p/2, waren mindestens p/2 Zellen dünn oder wiederholt. Eine dünne Zelle kostete mindestens B/4 fehlende Punkte, eine Wiederholung verbraucht mindestens B/2 Überschussbudget in (22); folglich pB≤12L_Z. Wir dürfen die ganze Restzeile löschen.

Andernfalls setze t=⌈√p⌉. Bei keiner Geraden mit ≥t Syndrompunkten ist die Zahl der Paare in den r+1 fehlenden projektiven Richtungen höchstens `(r+1)st/2=o(p²)`. In den übrigen Richtungen tragen die Klassen zusammen ≤t D_j/2 Paare; (22) und `binom(s,2)≳p²` liefern c_Z≳√p B. Wir dürfen für Kosten O(√p c_Z) die ganze Zeile löschen. Gibt es dagegen eine lange Gerade, sieht jeder Außenpunkt ihre ≥t Punkte in verschiedenen Richtungen, davon ≥t/2 zulässige wegen r=o(√p). Je Richtung kann der getroffene Geradenpunkt als Vertreter behalten werden. Also Anzahl Außenpunkte ≤(2/t)Σ D_j=O(√p c_Z/B). Entferne sie; falls die Gerade selbst eine zulässige Richtung hat, entferne auch alle bis auf einen ihrer Punkte (≤2c_Z Kosten). Danach sind die Bilder in allen j-Projektionen disjunkt, womit auch Konflikte allein auf i ausgeschlossen sind. Damit wurden in dieser Zeile nur O(L_Z+√p c_Z) Punkte entfernt.

Für jeden i∈I summieren sich L_Z zu L und c_Z zu c. Die Löschungen können auf dem ursprünglichen T geplant und dann vereinigt werden. Konflikte mit zwei geänderten I-Achsen kosten zusätzlich höchstens `binom(r,2)c`: je Paar bis auf einen Punkt je Projektionsfaser löschen. Innerhalb eines Blatts kein Konflikt. Das beweist (Lösch), auch bei wiederholten Syndromen oder G∖T≠∅. Für r=0 genügt L. ∎

### 9.2 Richtungsabschluss: viele vollständige Geraden erzwingen alle übrigen nahe an Geraden

**Lemma W (hergeleitet).** Unter (10), ε≤K'/p, seien bereits s₀=p−o(√p) Träger vollständige Geraden. Dann liegt jeder übrige Träger A_i bis auf O_{K'}(√p) seiner Punkte auf einer affinen Geraden. Insbesondere R ist danach auf die *gesamte* Familie anwendbar, und nach einer globalen Symbolbenennung erhält man ein vollständiges affin-lineares Blatt P mit

    |G∖P| ≤ Q D/p = O(L),   D = Σ_i (p−|A_i∩ℓ_i|),
    τ(T) ≤ |T∖P| = O(L).                          (W)

**Beweis.** Sei A_i noch keine vollständige Gerade. Für jede vollständige Gerade A_j mit Richtung v_j gilt: die Projektion von A_i modulo v_j hat mindestens (1−ε)p Klassen, denn A_i+A_j ist eine Vereinigung voller p-Punkt-Geraden, |A_i+A_j|≥(1−ε)p². Also Projektionsverlust `D_{i,j}=|A_i|−#Klassen≤εp`. Dasselbe gilt in den beiden Ausgabeachsenrichtungen nach (10). Die s₀+2 Richtungen sind paarweise verschieden. Nur r₀=p+1−(s₀+2)=o(√p) Richtungen sind nicht bekannt.

Setze t=⌈√p⌉. Wäre keine Gerade mit mindestens t Punkten von A_i vorhanden, wäre die Zahl der Paare von A_i höchstens

    (t/2)[(s₀+2) εp + r₀ p]=o(p²),

denn bekannte Richtungen zählen je höchstens tD_{i,j}/2 Paare, unbekannte höchstens tp/2. Das widerspricht `|A_i|≥(1−ε)p`. Also existiert eine lange Gerade ℓ_i. Jeder Außenpunkt sieht deren ≥t Punkte in verschiedenen Richtungen, mindestens t−r₀≥t/2 bekannt. Wie in §8 darf bei jeder solchen Richtung der getroffene Geradenpunkt als Klassenvertreter behalten werden; die Zahl der Außenpunkte mit Treffer ist ≤D_{i,j}. Summiere:

    |A_i∖ℓ_i| ≤ 2(s₀+2) εp/t = O_{K'}(√p).

Damit fehlen auf ℓ_i höchstens εp+O(√p) Punkte. Für großes p hat jeder Träger also eine Gerade mit mindestens 19p/20 Punkten. Satz R auf alle N Träger liefert D=O(εp). Deren Hauptrichtungen sind nach §7.1 paarweise verschieden und verschieden von beiden Ausgaben. Für jeden i wähle für **jede** der p−d_i verschiedenen Hauptteilpositionen genau ein ursprüngliches Eingabesymbol, das dorthin abbildet. Weise die restlichen d_i Symbole bijektiv den fehlenden d_i Geradenpositionen zu. Dies ändert v_i an höchstens d_i Symbolen und erzeugt eine vollständige Geradenparametrisierung, gegebenenfalls nach unabhängiger Umbenennung. Die Vereinigungsschranke über Eingabewörter ändert G an höchstens QD/p Positionen. Das neue Blatt P ist affin-linear und nichtentartet; alle Konfliktkanten von T haben mindestens einen Endpunkt außerhalb P. Also τ(T)≤L+QD/p=O(L). ∎

`repair.py` prüft die abschließende Geradenrundung auch an einem tatsächlichen T mit einem einzigen gebogenen Ausreißer auf einer sonst vollen Geraden und vier weiteren kompletten Geraden (p=7): exakt Q/p geänderte Graphpunkte, und die gerundete OA ist exakt.

Dies ist die stärkere zweite Stufe des Nachtangriffs. Das Löschlemma §9.1 ist bereits ausreichend für (St*), aber W beseitigt sogar den Faktor √p und die Notwendigkeit, die Ausnahmeachsen festzuhalten.

### 9.3 Zusammenbau

**Satz T (hergeleitet).** Fixiere K,C<∞ und η>0 (o.B.d.A. η≤1/4). Sei T im Fenster c≤KQ/p, und besitze ein separables Modell (9) mit `L≤C c`. Sei κ(p)=o(√p). Bis auf r_bad=o(√p) Eingabeträger seien alle A_i von mindestens einem der beiden Typen:

* **dünn:** jede nichtnull Translation hat Überlappung ≤κ(p), oder
* **mehrheitsreich:** eine affine Gerade enthält mindestens (1/2+η)p verschiedene Punkte des Trägers.

Dann gilt sogar τ(T)=O_{K,C,η}(c)=o(pc), gleichmäßig für solche Familien. Keine globale affine Form einzelner Eingaben wird vorausgesetzt, keine Forderung an deren Symbolreihenfolge, keine Korangbeschränkung. Die Typenklassifikation ist eine geometrische Bedingung an die **individuellen Ausgabefasern**, nicht an einen gemeinsamen Quotienten.

Beweis. Nach (10) haben die A_i fast p Punkte. Auf die dünne Unterfamilie angewandt liefert Satz K höchstens (1+o(1))(κ+1)=o(√p) Träger. Damit gibt es p−o(√p) mehrheitsreiche Träger. Satz H und R liefern, dass unter ihnen nur O(1) unvollständige Geraden bleiben. Vollständige Geraden haben genau p verschiedene Werte, sind also automatisch injektiv parametrisiert. Ihre Restzahl ist `r≤r_bad+O(κ+1)=o(√p)`. Somit gibt es s₀=N−r=p−o(√p) vollständige Geraden, und Lemma W greift. Es liefert die behauptete stärkere Schranke O(L)=O(c). ∎

**Korollar (hergeleitet).** Sind alle Nichtgeraden, bis auf o(√p) Ausnahmen, Teilmengen polynomialer Graphen vom Grad D=o(√p) in beliebigen, individuell gewählten affinen Koordinatenkarten, so gilt T. Denn κ≤D−1 aus §6.3. Insbesondere beliebiges festes D, ohne Gemeinsame-Summenraum-Annahme. Die Argumente vor W liefern bereits das gröbere τ≪(D+1)√p c bei exakt injektiven Geradenparametern und O(D) nichtlinearen Trägern. W verbessert dies unabhängig von D zu O(c). Das ist eine neue Klasse jenseits der zwei/drei/arithmetischen Syndromlisten: die nichtlinearen Kurven können verschieden sein, viele Grade besitzen und aus völlig unterschiedlichen Graphkarten kommen. Sie werden nicht aufgezählt.

Eine noch einfachere Lernprobe für den Preis: Ist das erste Ausgabepolynom genau x₁+…+x_N und das zweite Σ h_i(x_i), kann man für Grad D fest bei exakten p-Punkt-Trägern eine endliche schärfere Zählung machen. Jede nichtkonstante Faser von h_i(x)+h_j(z−x) hat höchstens D Elemente. Eine konstante Faser bedeutet A_j=(z,c')−A_i; bei nichtlinearem Graph gibt es pro Paar höchstens eine solche Faser, und kein Träger kann zwei solche Nachbarn haben (die beiden wären Translaten voneinander, Paarverlust ≥p(p−1)/2). Der untere gerichtete Differenzenpreis bei fester Nichtnulländerung a ist `Σ_{i<j,δ}n_i(a,δ)n_j(a,δ)≥(p/2)m(m−D+1)`, da die nichtlinearen Differenzpolynome Grad ≤D−1 haben. Summation über a und Halbierung (ungeordnete Paare) liefert `E_tot≥p(p−1)m(m−D+1)/4`. Oben liegt `E_tot≤D ε p² m(m−1)/4 + m p(p−1)/4`. Also `m−D≤D ε p/(p−1)(m−1)`. Für festes D und großes p heißt dies m≤D. Satz K ist breiter (ohne diese gemeinsame Graphkarte); der Spezialbeweis erklärt die Hebelwirkung der großen Fasern noch deutlicher.

## 10. Tatsächlicher Transportpilot für beliebige Graphen

Hier wieder nicht angenommen, dass T ein separables Modell hat. Sei f ein aus T gewählter Graph mit beliebigen geeigneten Namen. Teste **nur gemischte** Rechtecke in verschiedenen Eingaben, nicht die Affinität einer einzelnen Eingabelinie. Für i≠j sei ρ_ij die Fehlerquote von

    f(x mit i=s,j=t) − f(x mit i=s) − f(x mit j=t)+f(x)=0

bei gleichverteiltem x,s,t. Setze `E_×=Σ_{i<j} ρ_ij` (nicht der Mittelwert!). Für einen Anker a definiere das exakte separable Modell

    G_a(x)=f(a)+Σ_i [ f(a mit i=x_i)−f(a) ].            (23)

**Lemma M (hergeleitet).** `E_a d(f,G_a)≤E_×`. Beweis: Teleskopiere f vom Anker a nach x entlang der Eingaben in fester Reihenfolge. Die Abweichung jeder Teildifferenz von der entsprechenden Differenz am Anker ist die Summe gemischter Rechteckdifferenzen mit den vorangegangenen Variablen (jedes ungeordnete Paar genau einmal). Bei unabhängigen gleichverteilten a,x ist jedes solche gemischte Rechteck gleichverteilt. Wenn keines scheitert, ist die Teleskopsumme exakt (23). Vereinigungsschranke. ∎

**Neuer genügender Pilot für (St*):** Nach einer geeigneten Benennung gelte E_×=O(c/Q). Für einen Anteil ≥δ>0 der Anker a erfülle die tatsächliche kleine p-Punkte-Kurvenfamilie

    A_i(a)={ f(a mit i=t)−f(a) : t∈[p] }

die Bedingung aus Satz T (dünn oder mehrheitsreich, o(√p) Ausnahmen). Dann gibt es unter diesen Ankern einen mit `d(f,G_a)≤E_×/δ=O(c/Q)`; sein L≤c+Q d=O(c), und T liefert τ=O(c). Dieser Test verlangt keine Affinität entlang einer Eingabe (die Kurven dürfen etwa beliebig hohen, aber o(√p) Grad haben), keine gemeinsame Prüfmatrix und keine vorgegebene Syndromliste. Er ist **nicht** das Gesuchte für alle f: die obere Schranke für E_× und der dicke Rest sind noch nicht gefunden. Es gibt auch keine Aussage, dass kleine E_× aus allen Projektionen allein folgt. Er ist jedoch ein konkretes, leicht überprüfbares alternatives Eingangsmodell, das mehr Struktur nutzt als einzelne additive Fehler pro Schnitt.

**Nachgerechnet:** `mixed.py` bestimmt an p=5,N=3 alle gemischten Rechtecke und die exakten Fehler zu G_a für alle Anker unabhängig; (M) gilt identisch. Für ein nichtaffines separables Modell sind sämtliche Fehler null. Bei einem reinen bivariaten Mischterm x₀x₂ ist die Fehlerquote 16/25, obwohl beide „innerhalb eines Blocks“-Tests null sind. Das verhindert ein stilles Weglassen gemischter Koordinatenpaare. Für fünf geänderte Punkte beträgt der mittlere G_a-Fehler 2368/15625 bei zulässigem E_×=(56/625+284/3125+64/625). `blocks.py` prüft zudem alle Kontexte dreier Blöcke und ihrer Vereinigungen bei p=7,N=6 (Q=117649), mit kontextabhängiger Umbenennung; es testet 60 tatsächliche Transportwege und nicht bloß eine abstrakte Dreiecksungleichung.

### Lokale dünne-Träger-Aussage auch ohne globales separables Modell

Die mittlere Fassung (K) hat eine weitere direkte Anwendung an einem beliebigen Graphen f. An jedem a sind die obigen A_i(a) gleich groß wie die Bildmenge der entsprechenden Koordinatenlinie. Für i,j sei ℓ_ij(a) die Lochzahl des **wirklichen** zweidimensionalen Schnittbildes (unabhängig von a_i,a_j) und ρ_ij(a) die dortige bedingte Mischfehlerquote am Anker. Dann exakt

    p²−|A_i(a)+A_j(a)| ≤ ℓ_ij(a)+p² ρ_ij(a).          (24)

Denn jedes passende Rechteck stellt den wirklichen Ausgabewert als Summe der beiden Einzeländerungen dar; höchstens p²ρ Werte können dadurch verloren gehen. Nach Mittelung ist E_a(ℓ_ij/p²)≤c/Q (Projektion i,j im Graph, f aus T), und E_aρ_ij(a)=ρ_ij. Insbesondere wenn der mittlere Mischfehler über alle Paare O(1/p) ist, dann ist die gemittelte Paarsummen-Lücke auch O(p). Für eine feste positive Dichte δ der Eingabeträger mit |A_i(a)|≥(1−o(1))p und κ=o√p würde (K) an solchen Ankern einen mittleren Paarsummenverlust Ω(p^(6/5)) verlangen (wähle eine hinreichend kleine konstante Schwelle statt o in der Herleitung von (17)); die dünne Unterfamilie hat dann Ω(p²) Paare. Durch Markov über a folgt, dass der Anteil der Anker mit solcher positiver Dichte gegen null geht. Dies ist ein **notwendiger lokaler Strukturhinweis**, kein globaler Ausschluss: die O(1/p)-Schranke für den mittleren Mischfehler ist gerade noch zu gewinnen und die Zahl o(p) dünner Träger am Anker ist schwächer als o(√p).

## 11. Genaue offene Stelle und sinnvoller Anschluss

Zwei grundsätzlich verschiedene Lücken bleiben; sie dürfen nicht vermischt werden.

* **Additive Kopplung:** Blockierung liefert nahe Bijektivität, nicht die geringe gemischte Fehlerquote noch das Auffinden der lokalen affin-isotopen Blätter. §4 zeigt, weshalb eine bloße Zyklenprüfung der Projektionskarten oder ein kleiner Assoziator keine solche Folgerung rechtfertigt. Die S/B-Sätze entfernen die *Benennungskopplung* vollständig aus der Familie von lokalen Modellen, nicht deren Existenz. Der T/M-Weg braucht weniger: die gemischte Fehlerquote und einfache lokale Kurvendiagnosen statt voller affiner Modelle. Für einen allgemeinen Angriff sollte zuerst die Reichweite der zusätzlichen, fast p Randrichtungen gegenüber den lokalen OA4-Gegenproben untersucht werden. Vielleicht erzwingen diese, dass eine nahe Gruppenstruktur tatsächlich Ordnung p hat und nicht p−O(1). Das ist vermutet, kein Satz.
* **Dicke Kurven:** Selbst für (9) fehlt der Ausschluss einer Familie mit vielen Kurven, die weder kleine Translationsüberlappung noch eine Mehrheitsgerade haben. Aus T folgt: ein separables Gegenbeispiel im Fenster muss, für jede feste η>0 und jede κ=o√p, nicht o(√p) solcher Träger besitzen, sofern ein separables Modell mit L=O(c) vorliegt. Die Parallelstreifenprobe aus §8 erklärt die Lücke. Zwei Sektoren mit jeweils etwa p/2 Punkten und Translationspreis p−2 sind lokale Hindernisse. Geeigneter nächster Hebel: die hohen Translationsüberlappungen der dicken Kurven und die **gemeinsamen** fehlenden Summenfasern koppeln, nicht die Dicke einer Kurve separat klassifizieren. Satz K behandelt schon hohe Summenfasern zwischen verschiedenen Kurven; für deren hohe Selbstüberlappungen braucht man einen zusätzlichen Satz. Ein Gegenbeispiel für Lemma Z liegt nicht vor.

Insbesondere ist eine Fortsetzung von #861, die lediglich weitere kleine Primzahlen oder weitere Syndromlisten abarbeitet, nicht mehr meine Empfehlung. Zuerst die beiden neuen Transferwerkzeuge an bestehenden Modellfamilien gegenlesen, dann den dicken separablen Rest als klar abgegrenzten Prüfstein für eine allgemeinere gemeinsame Lochbilanz angreifen. Die eigentliche allgemeine Benennung liegt jetzt in (3)–(5) und dem Trägertest (23), statt in einer Suche über p! Symbolnamen.

## 12. Reproduktion und Kontrollen

Paket `LEMMA_Z_SYMBOLTRANSPORT_DOT.zip`. Nur Python 3 (Standardbibliothek), POSIX-shell. `sh run.sh` erzeugt alle Referenzausgaben frisch in einem temporären Verzeichnis, prüft SHA256SUMS und vergleicht **alle Ausgaben bytegenau**. `PYTHONSAFEPATH=1` wird unterstützt. Einzelheiten und vollständige Ausgaben in `ref/*.txt`. Die Programme prüfen die niedrigen endlichen Identitäten und Kontrollmodelle; die asymptotischen Schlüsse sind die obigen Herleitungen. Kein Lean-Beweis, keine Änderung am Projekt.

| Skript | Prüfinhalt |
|---|---|
| `gauge.py` | unabhängige affine Umbenennungs-Minima, p=257 im nichttrivialen Kleinfehlerbereich, 3-Kreuzfamilien, exakte nichtlineare OA4 mit Heap-Gegenprobe |
| `blocks.py` | vollständige Fehlerzählung in Blöcken und Blockvereinigungen, 60 tatsächliche Kontextwege |
| `curves.py` | Differenzen vs. Summenkonvolution, exakte Gegenprobe ±Parabel, große Faserbilanz, teilgefüllte Graphen |
| `repair.py` | exakte gemeinsame Reparaturkapazität und echtes blockierendes T=G∪C, nichtinjizierende Geradenparameter |
| `nearlines.py` | ein Ausreißer je Gerade, exakte Lücken/Residuen und Kapazitätsrelaxation bis p=1009 |
| `rich.py` | 200 direkte Paarprüfungen der Mehrheitsgeraden-Schranke; dicke Zwei-Streifen-Gegenprobe |
| `mixed.py` | alle Anker und gemischten Rechtecke im kleinen Beispiel, bewusst fehlender Blocktest |
| `loop.py` | Prolongations-Gegenprobe, p=5 bis 149; exakte Assoziator- und Lochzahlen |

Die Paketprobe enthält mehrere voneinander unabhängige positive und negative Kontrollen. Keine der künstlichen kleinen/vierachsigen negativen Kontrollen wird als Gegenbeispiel für (St*) bei Länge p ausgegeben.

Voller Lauf des endgültigen Pakets mit `PYTHONSAFEPATH=1 sh run.sh`: **10,997 s** (ein Prozess, Shell-Zeit; alle acht Referenzen identisch, Code 0). Die Referenzen enthalten bewusst keine Laufzeiten.
