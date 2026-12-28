Außerhalb der Stufen, ungeprüft, kein Status.

# Lemma Z — schwerer Kern im Raummodell (Korang 3)

28.12.2026 · OpenAI ChatGPT (Dot)

## 0. Ergebnis zuerst

**Der allgemeine Restfall ist noch offen.** Die Reduktion lässt sich aber wesentlich verschärfen. Insbesondere erweist sich das sporadische Beispiel bei p=17 als harmlos: Für dieses konkrete K gilt für **jede** W-Schicht mit d=1 oder 2 exakt τ_W=d. Dafür ist keine Aufzählung aller W nötig. Außerdem verschwindet die gesamte zugehörige unendliche Vierstrahlfamilie asymptotisch aus dem schweren Rest.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz KH:** iterativer (1−ε)p-Kern statt einmaliger p/4-Schwelle; der echte Richtungsrest ist ein Fixpunkt-Unterkern | hergeleitet | ε>0 fest, d fest, großes primes p; alle bisherigen Restvoraussetzungen |
| **Dreierkomponenten:** falls sämtliche Zusammenhangskomponenten des Kerndreier-Hypergraphen kollinear sind, τ_W=d; insbesondere genügt die Abwesenheit zweier verschiedener Dreiergeraden mit gemeinsamem Kernpunkt | hergeleitet | derselbe Geltungsbereich; beliebig viele Komponenten |
| **Satz AK:** liegt der iterative schwere Kern auf einer Kurve festen Grades, so τ_W=d, außer einem präzisen Ebenenbüschel-Rest (mehrere lineare Komponenten durch eine tatsächlich verwendete schwere Richtung) | hergeleitet, Standard-Bézout | beliebiger fester Grad, beliebiges festes d; insbesondere jede Kurve ohne Geradenkomponenten und jede endliche Geradenüberdeckung mit leichten Schnittpunkten |
| **Satz J:** zwei volle multiplikative Nebenklassen auf verschiedenen Strahlen eliminieren alle affinen Kernpunkte außerhalb der Strahlen | hergeleitet, Jacobi-Summen selbst begründet | fester Index r, p hinreichend groß; für r=4 schon p≥61 |
| Vierstrahlfamilie f=x^{(3p+1)/4}+c x^{(p+3)/4}: für p≡1 mod 4, p≥13, einzige affinen Kern-Ausnahmen p=17, c=6,11 | hergeleitet + endlich vollständig nachgerechnet | sämtliche c; p=5 bewusst nicht eingeschlossen |
| **p=17, f=x¹³+6x⁵: τ_W=d für d=1 und 2, für alle W** | hergeleitet + vollständige endliche Diskriminantenrechnung + zwei ganzzahlige Dualzeugnisse | konkret p=17; d=3 nicht entschieden |
| **Satz AΔ:** Abschälung außerhalb einer Vereinigung fester affiner Unterräume, zugleich Zerfall des Überschusspolynoms nach deren Trägern | hergeleitet | t≥s(d+r), d,t<p, s Träger, r Außenpunkte |
| **Drei-Strahl-Satz:** W fast auf höchstens drei konkurrenten affinen Geraden mit sicheren Richtungen ⇒ τ_W=d | hergeleitet + exakte Cyclotomie-Kontrollen | beliebiges festes d, großes primes p, O_d(√p) Außenpunkte |
| **Momenten-Dualität:** jeder nichtlineare Faktor von G im allgemeinen Rest erzeugt eine *planare* duale Kurve mit ≫√p tatsächlichen W-Punkten; wenn E=o(t²), folgt τ=d oder G zerfällt linear | hergeleitet, Standard-Bézout/Noether-Normalisierung | festes d, großes primes p; insbesondere E=o(t²) bei |Sec K|≥p^{5/3+δ}, δ>0 fest |
| Vollständige schwache Form für alle K | offen | der iterative nichtkollineare, dreier-gekoppelte Kern bleibt; auch bei linearem G fehlt ein universelles Radialzeugnis |

**Kein Gegenbeispiel-Kandidat zu (St*)** gefunden. Insbesondere ist der p=17-Kern weder ein asymptotischer Gegenbeleg noch bei d≤2 ein endlicher Gegenbeleg.

### Lesestand und Beleggrenzen

[main bei 48dae8bcbc306eb9509af3ebdb0e82af36280d59](https://github.com/Justus42/covering-arrays-theory/tree/48dae8bcbc306eb9509af3ebdb0e82af36280d59), Merge #838, THEOREMS Nr. 418, 419, 422, 423, 426. Gelesen: LEMMA_Z_KERN_STRUKTUR_OPUS.md, GEGENLESE_KERN_STRUKTUR_DOT.md, LEMMA_Z_ST_STERN_RESTFALL_DOT.md, LEMMA_Z_ST_STERN_RAUM_OPUS.md, LEMMA_Z_ST_STERN_KORANG_ASTRA.md. Blobs im Prüfer. Die Eingänge P, I, E, der ebene Satz 419 und die bereits gegengelesenen reichen Fälle werden übernommen. Gács–Sziklai–Szőnyi, [Two remarks on blocking sets and nuclei in planes of prime order](https://www.academia.edu/69422683/Two_Remarks_on_Blocking_Sets_and_Nuclei_in_Planes_of_Prime_Order), Cor. 3.5, erneut im Artikeltext gelesen. Rédei–Megyesi-Richtungsschranke für p Punkte wie in Nr. 419; ferner Ball–Gács–Sziklai, [On the number of directions determined by a pair of functions over a prime field](https://web.mat.upc.edu/simeon.michael.ball/thegacsway.pdf), Einleitung und Satz 2.1, im Volltext eingesehen; nur die klassische ebene Schranke benutzt, nicht deren 3D-Schranke. Standard-Bézout und Noether-Normalisierung werden in §§3,7 ausdrücklich als klassische algebraische Eingänge benutzt, nicht neu hergeleitet. Keine Prioritätsbehauptung, keine Lean-Formalisierung, nichts im Repo geändert.

Notation: K⊂PG(2,p), |K|=p, spannend; S=Sec(K), Z=Z(K) die Punkte auf keiner Sekante. W⊂F_p³, |W|=n=p+d, (B) trifft jede Sekantennebenklasse, (G) keine Differenz auf einer K-Richtung. Konflikt ist eine Differenz auf einer Sekante; sonst sicher. E Anzahl Konfliktpaare, B_d=C(d+1,2). Für jede einzelne Konfliktrichtung e(z)≤B_d. Eingänge:

    E ≤ 6B_d p^{3/2},    E ≤ B_d |S|,
    E ≤ B_d (4p (p²+p+1)²/((p+1)² |S|) + 2(p²+p+1)/(p+1)).

Im Restfall (keine reiche Spalte, K nicht p−1 kollinear plus eine) gilt (M) bis t=⌊p^0,51⌋; t/√p→∞. Die Formulierung „großes p“ meint die asymptotische Schwelle aus I/E, nicht eine effektive kleine Primzahl. G ist das monische obere Überschusspolynom vom Grad d. An jeder Sekantennormalen u gilt exakt

    R_W(T,u) = (T^p−T) G(T,u).

Für alle Formen gilt im Momentenfenster (M) Gleichheit der Potenzsummen der W-Werte und der G-Wurzeln, über F̄_p. Satz E: eine affine Ebene mit höchstens t−d Außenpunkten führt τ_W=d herbei. Aus GSS |Z|≤2(p−1).

## 1. Satz KH — iterativer, tatsächlich benötigter schwerer Kern

**Hergeleitet.** Für D⊂Z schreibe

    ρ_D(z) = Σ_{Λ∋z} (|D∩Λ|−1)(|D∩Λ|−2).

Für 0<ε<1 fest definiere C_ε(Z) als den maximalen Fixpunkt der monotonen Abschälung

    Z_0=Z,
    Z_{j+1}={z∈Z_j : ρ_{Z_j}(z)>(1−ε)p}.

Dies ist eine endliche, von der Reihenfolge unabhängige Definition: jede Teilmenge, deren sämtliche ρ-Werte die strikte Schwelle überschreiten, liegt induktiv in jeder Stufe, und der Endkern selbst hat genau diese Eigenschaft. Kein Parameter hängt von der Anzahl der Stufen ab.

**Satz KH.** Falls im Restfall für festes d und hinreichend großes p eine W-Schicht mit τ_W>d existiert, so gibt es U⊂W mit |W∖U|=O_{d,ε}(√p), deren *sämtliche sicheren Differenzrichtungen* D_U in C_ε(Z) liegen. Sogar ρ_{D_U}(z)>(1−ε)p für jedes z∈D_U. Ferner besitzt der Hypergraph der kollinearen Dreier von C_ε(Z) mindestens eine nichtkollineare Zusammenhangskomponente.

### 1.1 Gemeinsame Nachbarn statt Abschälung der ganzen Punktmenge

Setze η=ε/8 und streiche aus W alle Punkte mit Konfliktgrad >ηp. Durch das Paarbudget P bleiben

    |W∖U| ≤ 2E/(ηp) ≤ (12 B_d/η)√p.

Für jedes u∈U ist der Konfliktgrad innerhalb U ≤ηp. Im unterstellten Fall τ>d ist U nicht in einer Ebene enthalten, denn sonst würde E (der Ebenenabschälsatz) bei großem p bereits greifen. Setze D=D_U.

Sei z∈D, realisiert durch a,b∈U; g=ab die affine Gerade, m=|U∩g|. Angenommen ρ_D(z)≤(1−ε)p. Dann enthält jede Projektivgerade Λ durch z höchstens 2+√p Punkte von D: für s≥2 folgt (s−2)²≤(s−1)(s−2)≤ρ_D(z). Ein beliebiger Außenpunkt c∈U∖g sieht die sicheren Partner auf g in verschiedenen Richtungen auf genau einer solchen Λ, ohne z; also höchstens 1+√p sichere Partner. Weil es wegen U nicht eben mindestens einen Außenpunkt gibt, folgt

    m ≤ ηp+1+√p.                                           (1)

Jetzt zählen wir die **gemeinsamen sicheren Partner** von a und b außerhalb g. Es gibt mindestens |U|−m−2ηp solche Punkte. Jeder davon bestimmt ein **geordnetes** Paar z₁=[c−a], z₂=[c−b] aus D, verschieden voneinander und von z, auf derselben Projektivgeraden durch z. Umgekehrt schneiden sich die entsprechenden affinen Strahlen ab a bzw. b höchstens einmal. Also

    ρ_D(z) ≥ |U|−m−2ηp
           ≥ (1−3η)p−(12B_d/η+1)√p−1+d.

Bei großem p ist dies > (1−ε)p, Widerspruch. Hier ist die Ungleichung mit dem Faktor 3η der entscheidende Unterschied zur vorigen ρ-Schwelle p/4. Die Größe von g wurde nur im angenommenen *leichten* Fall abgeschätzt; es gibt keine allgemeine Behauptung, dass lange sichere affine Geraden fehlen.

Damit liegt D in **jeder** Abschälstufe. Insbesondere darf man den Endkern direkt berechnen; auch Millionen Stufen würden nicht das Fehlerbudget vergrößern. Es ist möglich, ε beispielsweise als 1/4 oder 1/10 festzulegen. Die Schwelle p₀ hängt dann auch von ε ab.

### 1.2 Dreierkomponenten

Verbinde in C=C_ε(Z) zwei Punkte, wenn sie in einem kollinearen Dreier aus C liegen; isolierte Punkte sind Komponenten. Wähle a∈U mit Konfliktgrad innerhalb U höchstens 2E/|U|=O_d(√p). Seine N=|U|−1−deg(a)=p+O_{d,ε}(√p) sicheren Partner werden gemäß [b−a] nach den Komponenten von C gruppiert, mit Größen n_i.

Sind zwei Partner b,c in verschiedenen Komponenten, dann sind ihre Richtungen z,z′ verschieden. Wäre b−c sicher, so wäre [b−c]∈D⊂C ein dritter, von z,z′ verschiedener Punkt auf zz′. Damit wären die Komponenten durch ein Dreier verbunden. Folglich sind **sämtliche Kreuzpaare verschiedener Gruppen Konflikte**:

    E ≥ Σ_{i<j} n_i n_j = (N²−Σ_i n_i²)/2.

Da Σ_i n_i²≤N max_i n_i, folgt max_i n_i≥N−2E/N. Liegt diese Komponente auf einer Projektivgeraden, erhält die entsprechende affine Ebene durch a alle bis auf O_{d,ε}(√p) Punkte von W. Satz E schließt den Fall. Also muss im Rest eine tatsächlich groß belegte Komponente nichtkollinear sein.

Insbesondere würde schon die geometrische Aussage genügen:

> C_ε(Z) besitzt keine zwei verschiedenen Geraden mit je mindestens drei Punkten aus C_ε(Z) und einem gemeinsamen Punkt in C_ε(Z).

Denn jeder Übergang zwischen nichtidentischen Dreiergeraden innerhalb einer Komponente muss genau einen gemeinsamen Kernpunkt haben. Die Komponenten dürfen auf beliebig vielen unterschiedlichen Geraden liegen; Zahl und Größe sind nicht beschränkt. Dieses ist wesentlich schwächer als Kollinearität aller schweren Punkte.

**Wichtig:** Das ist kein Beweis, dass H_ρ der vorigen Arbeit kollinear ist. Eine nichtkollineare Vereinigung vieler disjunkter Vierer kann weiterhin hohe ρ-Werte haben. Sie ist jetzt nur als Hindernis für W ausgeschlossen. Für p=17 hat selbst der alte p/4-Kern genau drei kollineare Viererkomponenten, und C_{1/4}(Z) ist leer (§5). Der frühere Restfall enthält also dieses Beispiel nicht mehr in seinem asymptotischen strukturellen Sinn.

## 2. Satz J — warum das p=17-Muster nicht fortbesteht

**Hergeleitet.** Sei H eine Untergruppe von F_p* vom festen Index r. K enthalte auf zwei verschiedenen affinen Geraden durch einen Ursprung O je eine vollständige Nebenklasse:

    {a v : a∈A},  {b w : b∈B},   A,B Nebenklassen von H, v,w unabhängig.

Für genügend großes p (r fest) liegt kein affiner Kernpunkt außerhalb dieser beiden Geraden. Sobald die Nebenklassen mindestens zwei Punkte besitzen, sind auch beide Geraden selbst Sekanten. Also Z(K)⊂der Ferngeraden, **unabhängig von den weiteren K-Punkten**.

Schreibe einen Außenpunkt in der Basis v,w als (x,y) mit xy≠0. Die Sekante zwischen (a,0) und (0,b) enthält ihn genau dann, wenn

    x/a + y/b = 1.

Mit u=x/a ist dies u∈x/A und 1−u∈y/B. Beide sind wieder Nebenklassen von H. Es genügt also, dass jede Paarung zweier Nebenklassen durch eine Darstellung von 1 getroffen wird.

Sei χ ein multiplikativer Charakter der Ordnung r, trivialen wie nichttrivialen Charakter bei 0 auf 0 fortgesetzt. Die Indikatorfunktion einer Nebenklasse ist die übliche r-gliedrige Charaktersumme. Für zwei Nebenklassen ist die Zahl N der Darstellungen daher eine mit Einheitswurzeln gewichtete Summe von Jacobi-Summen, geteilt durch r². Für den Hauptterm erhält man p−2. Genau 2(r−1) Terme haben einen trivialen Charakter; Betrag 1. Genau r−1 weitere nichttriviale Paare haben triviales Produkt; Betrag 1. Die übrigen (r−1)(r−2) Terme haben Betrag √p. Folglich

    r² N ≥ p−2−3(r−1)−(r−1)(r−2)√p.                    (J)

Zur Selbstkontrolle der benötigten Standardidentität: für nichttriviales ψ hat die Gaußsumme τ(ψ)=Σ ψ(a) exp(2πia/p) Betrag √p (Quadrat ausmultiplizieren, Verhältnis der zwei Nichtnullargumente bilden, additive Orthogonalität). Bei χ,ψ,χψ nichttrivial ergibt Gruppierung von τ(χ)τ(ψ) nach der Summe der Argumente die Identität τ(χ)τ(ψ)=J(χ,ψ)τ(χψ). Bei inversen nichttrivialen Charakteren ergibt die Substitution u/(1−u) die Summe −χ(−1). Bei genau einem trivialen Charakter ergibt Ausschluss von u=0,1 den Wert −1. Damit sind sämtliche in (J) verwendeten Beträge begründet. Positivität von (J) liefert eine tatsächliche Sekante durch jeden Außenpunkt.

### 2.1 Die ganze Einbettungsfamilie des sporadischen Beispiels

Für p≡1 mod 4, j=(p−1)/4, betrachte

    f_c(x)=x^{3j+1}+c x^{j+1}.

Für x≠0, ω=x^j∈μ₄, gilt f_c(x)/x=ω(ω²+c). Auf jeder quartischen Nebenklasse hat der Graph feste Steigung: K enthält vier volle quartische Strahlen, zusammen mit O. Mindestens zwei der Steigungen sind verschieden (wenn die Werte für ω=±1 sowie ±i alle gleich wären, müssten sowohl c+1 als auch c−1 null sein). Für r=4 wird (J) zu

    16 N ≥ p−11−6√p > 0             (p≥61).

Also Z kollinear für alle diese Graphen und alle p≥61. Tatsächlich entscheidet der eigene Volltest für p=13,17,29,37,41,53 und alle c die restliche Strecke: nur bei p=17, c=6 oder 11 entstehen affine Kernpunkte; jeweils acht. Bei p=5 gibt es weitere kleine Ausnahmen (ein Strahl hat dort erst einen Punkt). Der Test enumeriert die exakten 16 Nebenklassensummen, bei p=29 und 41 zusätzlich alle Graphen, denn dort hat die Nebenklassentafel noch eine Null. Er prüft dieselben Nebenklassensummen unabhängig durch direkte kartesische Addition.

| p | 13 | 17 | 29 | 37 | 41 | 53 | 61 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Minimale Anzahl u in einer der 16 Klassenpaarungen | 0 | 0 | 0 | 1 | 0 | 2 | 2 |
| Anzahl c mit affinen Nuklei | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Damit wird das Beispiel aus Nr. 426 nicht nur erprobt, sondern sein naheliegender allgemeiner Versuchsraum **vollständig asymptotisch** ausgeschlossen. Für die Schlussfolgerung τ=d nehme man weiterhin die Eingänge I/E im Restfall (bei reichen Spalten gelten die bereits bekannten separaten Sätze). Satz J selbst benötigt keine W-Annahmen und gilt allgemeiner für einen beliebigen festen Index r. Bei zwei Strahlen mit verschiedenen Untergruppen festen Indexes kann man auf Nebenklassen einer gemeinsamen Untergruppe übergehen. Keine Klassifikation aller hochgradigen Graphen wird behauptet.

## 3. Satz AK — algebraische Überdeckung des tatsächlich schweren Kerns

**Hergeleitet mit Bézout.** Fixiere einen Grad b unabhängig von p. Sei der iterative Kern C_ε(Z) in der Nullmenge einer nichtnull homogenen Form F vom Grad ≤b über F̄_p enthalten. F darf reduzibel sein; ersetze es durch das Produkt verschiedener absolut irreduzibler Faktoren. Für p>b gilt:

Entweder τ=d, oder es gibt eine schwere Richtung z∈C_ε(Z) auf mindestens zwei *verschiedenen Geradenkomponenten von F*, und eine affine Gerade g der Richtung z, so dass W bis auf O_{d,ε,b}(√p) Punkte in der Vereinigung der affinen Ebenen durch g liegt, die zu genau diesen Geradenkomponenten parallel sind. Ferner hat g mindestens c_b p W-Punkte für eine feste positive Konstante c_b (bei hinreichend großem p).

Folgerung: Ohne Geradenkomponenten, oder wenn deren paarweise Schnittpunkte nicht im Endkern liegen, folgt stets τ=d. Dies umfasst allgemein einen Kern auf einer beliebigen Kurve festen Grades ohne Geradenbestandteile, nicht bloß Bogenkerne.

### 3.1 Bilateraler Nullstellenträger

Unterstelle τ>d und verwende U aus §1. Weil jede sichere Differenz aus U in C liegt, ist F(w−x)=0 für sämtliche sicheren Paare. Wähle B⊂U, bestehend aus Punkten mit Konfliktgrad ≤48B_d√p. Bei p groß ist |B|≥|U|/2, nach P. Die Polynome F(X−w), w∈B, liegen im Polynomraum von Grad ≤b (in drei affinen Variablen); seine Dimension ist C(b+3,3). Wähle eine Basis aus ihnen. Jedes Basispolynom ist auf höchstens 48B_d√p Punkten von U nichtnull; streiche deren Vereinigungsmenge und nenne das Ergebnis U′. Dann |W∖U′|=O_{d,ε,b}(√p), und F(u−w)=0 für jedes u∈U′, w∈B. Setze V=B∩U′; |V|≫p, und V×U′ erfüllt diese Identitäten. Hier ist kein Schluss von einer nur heuristisch dichten Graphstruktur auf einen exakten vollständigen Graphen: die Vereinigung der **Basissupporte** macht den Schritt exakt.

Über dem algebraischen Abschluss sei X die gemeinsame affine Nullmenge der F(X−v), v∈V. Es gilt U′⊂X, insbesondere V⊂X. Eine gemeinsame irreduzible Flächenkomponente verschiedener Translate kann nur eine Ebene sein: bei gleichen irreduziblen Faktoren (bis Skalar) stimmen die höchsten homogenen Teile überein; zwei verschiedene Faktoren von F können daher nicht eine gemeinsame übersetzte Komponente haben. Ein nichtlinearer homogener irreduzibler Faktor f wäre invariant unter der nichtnull Verschiebung v−v′. Iteration über t∈F_p und Grad b<p implizieren f(X+t(v−v′))=f(X) als Polynom in t. Koordinatenwechsel macht f unabhängig von einer Variablen. Eine homogene binäre Form zerfällt über dem Abschluss linear. Das widerspricht der Nichtlinearität.

Ist eine Ebene Π Komponente von X, müssen alle v∈V in Π liegen: sonst projiziert Π−v projektiv auf eine dichte offene Menge von PG(2), auf der F verschwinden müsste. Liegt U′ ganz in Π, greift Satz E. Sonst wähle u∈U′∖Π; V liegt auf der ebenen Kurve F(u−X)|_Π=0, nicht identisch null. Sie hat Grad ≤b.

Hat X keine Flächenkomponente, schneide ein F(X−v) mit einer generischen Linearkombination der übrigen Polynome, die keinen irreduziblen Faktor des ersten enthält (freie Wahl über unendlichem Abschluss, endlich viele zu vermeidende lineare Bedingungen). Nach Bézout ist die Summe der Grade der Kurvenkomponenten des Schnittes höchstens b². Der Schnitt zweier koprimer Flächengleichungen im projektiven 3-Raum ist rein eindimensional; Beschränkung auf den affinen Chart ändert das für nichtleere Komponenten nicht.

In beiden Fällen enthält eine irreduzible affine Kurve Y vom Grad ≤b² mindestens |V|/b² Punkte von V. Insbesondere mehr als b·deg Y für großes p. Für jedes u∈U′ (und jedes v∈V) verschwindet F(u−X) auf V∩Y, also nach Bezout auf ganz Y. Für jedes y∈Y folgt durch dasselbe Argument nochmals F(y−y′)=0 für alle y′∈Y: zunächst F(y−v)=0 für v∈V, dann Verschwindung auf Y. Das projektive Differenzbild von Y×Y liegt damit auf einer einzigen irreduziblen Komponente von F (Irreduzibilität des Bildabschlusses).

### 3.2 Tangentenlemma für eine nichtlineare Kegelkomponente

Für eine absolut irreduzible nichtlineare homogene ternäre Form f vom Grad <p können ihre Tangenten **nicht** alle durch einen festen Projektivpunkt Q gehen. Denn nach Q=(0:0:1) müsste ∂f/∂X₃ auf f=0 verschwinden. Der Grad ist kleiner, also ist die Ableitung identisch null. Grad <p macht f unabhängig von X₃, im Widerspruch zur absoluten Irreduzibilität einer nichtlinearen binären Form.

Sei Y eine nichtlineare affine irreduzible Kurve mit allen Differenzrichtungen auf f=0. Fixiere einen glatten Punkt y mit nichtnull Tangentenvektor v_y. Die Richtungen [y−y′] für variable y′∈Y bilden eine dichte Teilmenge von f=0: sonst wäre die Projektion konstant, d.h. Y läge auf einer Geraden durch y. Differenzieren von f(y−y′)=0 in der Tangentenrichtung v_y zeigt, dass jede Tangente dieser ebenen Richtungskurve durch [v_y] geht. Widerspruch nach vorigem Absatz. Dies ist eine geometrische Anwendung des Gradlimits, keine Annahme über separable Gaussabbildungen hoher Grade.

Noch allgemeiner: Für eine feste irreduzible nichtlineare affine Kurve Y und festes nichtlineares f wie oben ist

    X_f(Y)={a : f(y−a)=0 für alle y∈Y}

endlich. Hätte diese Menge eine positivdimensionale Komponente A, wähle generisches glattes y auf Y. Die Richtungen [y−a] für a∈A sind nicht konstant: sonst läge A auf einer Geraden durch jedes solche y, was unmöglich ist (Y ist nichtlinear). Folglich sind sie dicht auf f=0; wieder erzwingt die Ableitung in y eine gemeinsame Tangente. Die Zahl der Zentren ist höchstens (deg f)^3: die Bedingung lässt sich als endlich viele Polynomgleichungen in a vom Grad ≤deg f ausdrücken (Koeffizienten bezüglich einer Basis des endlichen Funktionenraums auf Y). Bei endlich vielen gemeinsamen Nullstellen wähle drei generische Linearkombinationen, die nacheinander jede positivdimensionale Komponente vermeiden; affine Bézout-Schranke in drei Variablen. Es genügt eine O_b(1)-Schranke, und sämtliches Argument gilt über dem algebraischen Abschluss.

### 3.3 Schluss

Ist Y nichtlinear, muss das Differenzbild nach 3.2 auf einer Geradenkomponente von F liegen. Dann liegt Y in einer affinen Ebene Π. Ein u∈U′∖Π projiziert Y auf eine nichtlineare irreduzible Kurve (Projektivität von Π auf die Richtungen), also in einer nichtlinearen Komponente von F. Nach 3.2 sind höchstens O_b(1) solche u möglich. Die Ebene Π enthält damit fast ganz W. Sie ist über F_p wählbar, weil sie mindestens drei nichtkollineare F_p-Punkte aus V∩Y enthält (jede Gerade trifft nichtlineares Y in höchstens deg Y Punkten).

Ist Y eine Gerade g, enthält sie ≫p F_p-Punkte, ist also selbst über F_p. Ihre Richtung z ist sicher: andernfalls hätten die vielen inneren Paare in dieser einen Konfliktrichtung e(z)>B_d. Weil die Punkte zu U gehören, ist z∈D_U⊂C. Jeder u∈U′∖g sieht g in einer ganzen projektiven Geraden von Richtungen (bis auf einen Punkt; Zariski-dicht), die wegen F(u−Y)=0 eine Geradenkomponente von F sein muss. Sie enthält z. Also liegen sämtliche solchen u in den Ebenen des beschriebenen Büschels. Bei höchstens einer Geradenkomponente durch z enthält eine Ebene U′, folglich τ=d. Bei mindestens zwei bleibt genau das genannte Büschelproblem. Der asymptotische Anschluss ist wieder r+d≤t aus Nr. 423.

Dieser Satz ist vor allem dann brauchbar, wenn für eine Familie von K ein algebraisches Trägerpolynom des Kernes kleinen Grades vorliegt. Es wird hier **nicht** behauptet, dass jeder Kern ein Trägerpolynom festen Grades besitzt. Eine beliebige Punktmenge von O(p) Punkten lässt sich nur trivial mit Grad O(√p) überdecken; das reicht für diesen Schluss nicht.

## 4. Ein allgemeines Radialzeugnis für lineares G

**Hergeleitet.** Falls G global linear zerfällt, schreibe G=∏_{i=1}^d(T−u(z_i)), mit z_i∈F_p³ einschließlich Vielfachheiten. Sind die Wurzeln zunächst nur über F̄_p bekannt, folgt Rationalität, weil an jeder Sekantennormalen die Wurzeln in F_p liegen und die Sekantennormalen den Dualraum spannen (drei unabhängige Spalten genügen). Setze die ganzzahlige Gewichtung μ=1_W−Σ δ_{z_i}. An jeder Sekantennebenklasse hat μ Gewicht genau 1 durch die Produktidentität (B). Insgesamt hat μ Gewicht p. Ist μ nichtnegativ, so ist sie Indikator von p konfliktfreien W-Punkten und τ=d.

Sei also x ein negativer Punkt mit μ(x)=−a (a≥1), und n_P die Anzahl tatsächlicher W-Punkte y≠x mit [y−x]=P. Nach Übersetzung x=0 gilt für jede Sekante Λ die **genaue**, nicht nur untere, Gleichung

    Σ_{P∈Λ} n_P = 1−1_W(x)+ multiplicity of ghosts in Λ
                = 1+a+ Σ_{z_i≠x} 1_{[z_i−x]∈Λ}.             (R)

Für ein beliebiges rationales oder ganzzahliges Gewicht λ_L je Sekante setze h(P)=Σ_{L∋P} λ_L, c=max_P h(P)>0. Dann zwingend

    (1+a) Σ_L λ_L + Σ_{z_i≠x} h([z_i−x])
      = Σ_P n_P h(P)
      ≤ c (p+d−1_W(x)).                                     (RD)

Auch **negative** λ_L sind erlaubt, weil (R) eine genaue Gleichung ist. Dies ist ein rein projektiver Dualtest gegen negative Geisterpunkte; keine radialen Faktoren müssen gesucht werden. Man kann mehrere Zertifikate für verschiedene Klassen des zweiten Geisterpunkts verwenden. Für d fest und große p würde bereits eine geeignete Familie von Gewichten mit Σ λ_L > c p/2 + O_d(c) und beschränktem negativem h/c die ganze lineare G-Linie schließen. Ich habe keinen universellen Satz über solche Gewichte gefunden. Der Nutzen ist aber am p=17-Beispiel unmittelbar testbar.

## 5. Vollständiges endliches Ergebnis für den sporadischen p=17-Kern, d≤2

### 5.1 Geometrie (nachgerechnet)

K=Graph(x¹³+6x⁵) im Chart (1,x,y). Der eigenständige Prüfer berechnet sämtliche Sekanten und gegenprüft Z durch die Verschiedenheit aller p Strahlen von jedem Kandidaten aus. Er ergibt:

* 60 Sekanten: 48 mit zwei, 8 mit vier, 4 mit fünf K-Punkten.
* m_k=9 für 16 Punkte, m_k=4 für k₀=(1,0,0); M₀=5. Momentenfenster t=8 durch Nr. 422 Lemma 4 (nicht über asymptotische I-Schwelle).
* |Z|=12, alle ρ=6; Z besteht aus je vier Punkten auf den drei Geraden mit Normalen (1,0,0), (0,1,2), (0,1,15). Keine weiteren Kerndreiergeraden. Die drei paarweisen Schnittpunkte (0,1,8),(0,1,9),(1,0,0) sind nicht in Z. Also drei kollineare Dreierkomponenten. Der alte p/4-Kern bleibt ganz, der neue 3p/4-Kern ist nach einer Stufe leer.
* Das ist kein Nachweis irgendeiner asymptotischen Schwelle bei p=17. Daher der nachfolgende eigene endliche Schluss.

### 5.2 Für d=2 zerfällt G immer (vollständig nachgerechnet)

G=T²+a(u)T+b(u) monisch, Δ=a²−4b eine homogene ternäre Quadrik. An jeder der 60 Normalen muss Δ ein Quadrat (auch 0 erlaubt) sein, weil R_W=(T^17−T)G. Nullquadrik liefert sofort Zerfall. Bei Δ≠0 genügt projektive Enumeration: normiere den ersten nichtnull der sechs Koeffizienten von X²,Y²,Z²,XY,XZ,YZ auf 1. Ein skalares Vielfaches kann genau dann an allen Normalen quadratisch sein, wenn alle Nichtnullauswertungen gleichen quadratischen Charakter besitzen. Somit:

    (17^6−1)/16 = 1.508.598 normierte Formen;
    307 Kandidaten; alle 307 haben Rang 1; Rang 2 und 3: null.

Rang wird durch sämtliche 2×2-Minoren der symmetrischen Matrix geprüft (halber Kreuzkoeffizient, 2⁻¹=9). Alle Rang-1-Formen sind in der Liste, keine andere. Eine Rang-1-Quadrik ist c l²; eine Sekantennormale mit l≠0 existiert wegen der spannenden Normalen. Da die tatsächliche Δ dort quadratisch ist, ist c ein Quadrat. Also G zerfällt über F_17. Für d=1 gilt Zerfall ohne Rechnung. Der Prüfer disc.c enumeriert alle Formen, kein Suchcap, und verwendet die unabhängig erzeugten 60 Normalen. Gegenprobe: mit nur zwei Normalen überleben 840.123 Formen von Rang ≥2. Der Test hat damit nicht bloß von vornherein auf Rang 1 eingeschränkt.

### 5.3 Zwei exakte ganzzahlige Radialzeugnisse

Die folgenden Gewichte sind unabhängig von der Wahl des negativ angenommenen Geisterpunktes x, da nur die Richtung relativ zu x eine Rolle spielt. Sie wurden per LP exploriert und danach als kleine **rein ganzzahlige** Zertifikate extrahiert; kein LP-Solver ist im Reproduktionslauf erforderlich.

* Zertifikat A: λ=1 auf den 48 Zweiersekanten, 0 auf den 8 Vierern, −2 auf den 4 Fünfern.
* Zertifikat B: λ=1 auf den 48 Zweiern, 0 auf allen Fünfern, −2 auf genau den vier Vierern mit Normalen (1,1,15),(1,4,9),(1,13,8),(1,16,2), 0 auf den übrigen vier.

Für beide gilt Σλ=40, c=max h=4. Für A gilt h(k₀)=−8, h(P)≥−1 für P≠k₀. Für B gilt h(k₀)=0. Beide Lastverteilungen lauten exakt

    h       −8  −1   0   1   2    4
    Anzahl    1  16  46  32  68  144.

Der Prüfer validiert beide Gewichte gegen **alle 307 Projektivpunkte**, und auch, dass B wirklich vier Sekanten des Typs 4 negativ gewichtet.

Ist d=1 und ein negativer Geist vorhanden, ist x∉W. Gleichung (RD) liefert 80≤4·18=72, Widerspruch.

Für d=2:
* Zwei Geister am selben fehlenden x: a=2, also 120≤4·19, unmöglich.
* Zwei Geister am selben x∈W: a=1, kein weiterer Geist, also 80≤4·18, unmöglich.
* Ein Geist am fehlenden x und zweiter Geist y≠x: a=1. Für Richtung P=[y−x]≠k₀ liefert A 80+h(P)≥79>76. Für P=k₀ liefert B 80+h(P)=80>76. Somit ebenfalls unmöglich.

Die Fälle sind vollständig (wenn ein einfach belegter Geisterpunkt in W liegt, hat er Gewicht null und ist nicht negativ). **Folglich μ≥0, also τ=d für d=1,2.** Dies ist ein Schluss für sämtliche W an diesem K, nicht nur für die in Nr. 426 gefundenen ebenen W. Für d=3 gibt es hier keine vollständige Zerfalls- oder Radialprüfung. Die Kontroll-W im ZIP (d=1,2,3) erfüllen B/G und enthalten eine volle sichere Gerade; ihre τ=d folgt elementar. A allein würde bei der zweiten Geisterrichtung k₀ nicht genügen (72≤76); diese Gegenprobe ist wichtig.

## 6. Mehrträger-Abschälung und Drei-Strahl-Satz

Die Büschelausnahme in §3 motiviert die folgende Erweiterung des Werkzeugs E. Sie liefert einen Weg für beliebiges festes d, statt die irreduziblen Faktoren jedes Grades einzeln zu untersuchen.

### 6.1 Satz AΔ (hergeleitet)

Seien A₁,…,A_s feste eigentliche affine Unterräume von F̄_p³ (für die Anwendungen F_p-Geraden bzw. Ebenen). Es seien r Punkte von W außerhalb ihrer Vereinigung, r+d≤p−1, und s<p. Gelte (M) bis t<p−1 mit

    s(d+r) ≤ t.                                             (AΔ)

Dann gehören sämtliche r äußeren W-Punkte als tatsächliche Linearfaktoren zu G; insbesondere r≤d. Nach Abziehen dieser Faktoren lassen sich alle irreduziblen Faktoren des Restpolynoms jeweils einem A_i zuordnen. In Koordinaten A_i=a_i+V_i, Basis v_{i,j} von V_i, hängen sie nur von

    T−u(a_i), u(v_{i,1}), …, u(v_{i,dim V_i})

ab. Sind alle A_i Geraden, so zerfällt G vollständig in Linearfaktoren, deren Punkte auf diesen Geraden oder unter den wirklichen Außenpunkten liegen.

**Beweis als rationale Identität.** Schreibe L_w=T−u(w), R=∏ L_w. Eine konstante Richtungsableitung D_i in den vier Variablen (T,u) sei so gewählt, dass D_i L_w=0 für alle w∈A_i. Der Raum solcher D_i hat Dimension 3−dim A_i: die Bedingungen sind D_i=(b,v) mit b=u_v(a_i), v annihiliert V_i. Für x∉A_i gibt es dort eine Ableitung mit D_i L_x≠0. Über dem unendlichen Abschluss kann man daher D_i wählen, die gleichzeitig an allen r Außenpunkten nichtnull sind.

Bezeichne Q=∏_{w außen} L_w und D=D_1…D_s. Für einen Linearfaktor gilt

    D log L_w = (−1)^{s−1}(s−1)! (∏ D_i L_w) / L_w^s.       (6.1)

Hier ist log rein formal gemeint: die erste Ableitung ist eine rationale logarithmische Ableitung, alle weiteren sind gewöhnliche Ableitungen. Also D log R=D log Q.

Aus (M) folgt für log R−log G, nach dem führenden Logarithmus p log T, Verschwinden der Laurentkoeffizienten von T^(−1) bis T^(−t). Das ist exakt die Entwicklung log(1−a/T)=−Σ_{j≤t}a^j/(jT^j) modulo T^(−t−1); alle Nenner j sind invertierbar. Der führende Term p log T trägt in Charakteristik p zu keiner Ableitung positiver Ordnung bei. Jede der konstanten Ableitungen bewahrt Ordnung ≥t+1 am Unendlichen (∂_u bewahrt, ∂_T erhöht sie). Somit

    D log G − D log Q = O(T^(−t−1)).

Die linke Seite ist rational mit Nenner, der G^s Q^s teilt, also T-Grad höchstens s(d+r). Unter (AΔ) muss sie identisch null sein: ein nichtnull rationaler Zähler hätte Ordnung am Unendlichen höchstens den Grad des Nenners. Ein äußerer Punkt x liefert wegen der Wahl aller D_i in D log Q einen nichtnull Pol der Ordnung s an L_x, getrennt von allen anderen L_w. Daher L_x|G. Das zeigt r≤d und Q|G.

Sei G₀=G/Q. Derselbe Schluss ohne die Nichtnullforderung an Außenpunkten gilt für **jede** Wahl von D_i in ihren jeweiligen Räumen: D log G₀=0. Sei F ein absolut irreduzibler Faktor von G₀ mit Vielfachheit μ. Am Divisor F ist der höchste mögliche Pol der Ordnung s proportional zu

    μ (−1)^{s−1}(s−1)! ∏ D_i F   (mod F).

Alle Terme mit niedrigerem Polgrad und alle anderen Faktoren können diesen höchsten Pol nicht aufheben; μ≤d<p und s<p. (Induktion: jede weitere Ableitung erhöht die Polordnung genau durch Ableitung des Nenners, solange der führende Term nicht null ist.) Wenn für jedes i eine erlaubte Ableitung mit D_i F≠0 existierte, so wählte man diese s Ableitungen; keine der D_i F mit kleinerem Grad wäre durch F teilbar, das Produkt also nicht null mod F. Widerspruch. Somit gibt es ein i, für das F von sämtlichen Ableitungen im Annullatorraum von A_i vernichtet wird. Nach linearem Koordinatenwechsel ist F von den dazugehörenden Koordinaten unabhängig, da Grad F≤d<p. Das ist genau die behauptete Trägerform. Für Geraden verbleiben zwei homogene Variablen, und die Form zerfällt über dem Abschluss linear. Rationalität der Wurzelpunkte folgt aus dem bereits bei §4 geprüften Normalenspann. ∎

**Anschluss:** Wenn s fest und r=O(√p), gilt (AΔ) im Momentenfenster I für alle großen p. Anders als beim ursprünglichen Ein-Ebenen-Satz E kann man aber nicht sofort behaupten, dass jede einzelne der Ebenenkomponenten B für sich erfüllt; ihre Beiträge können sich ergänzen. Das ist gerade eine Hürde des allgemeinen Büschels.

Eine zweite einfache Folgerung (hergeleitet): Wenn fast alle W-Punkte auf s parallelen affinen Geraden mit s fest liegen, gibt es eine Form u, die auf jeder dieser Geraden konstant ist (eine nichtnull Form im Annullator der gemeinsamen Richtung). Die W-Projektion hat dann höchstens s+r verschiedene Werte. Vergleiche mit d Wurzeln von G an u. Sobald s+r+d≤t+1, erzwingt die Vandermonde-Matrix der Momente 0,…,t Gleichheit aller Vielfachheiten modulo p, auch am Wert 0. Weil die W-Multimenge p+d Elemente und die Wurzelmultimenge d Elemente hat, liegt in mindestens einer Niveau-Ebene ≥p Punkte von W (jeder nichtnegative Zähler ist die Wurzelvielfachheit plus ein nichtnegatives Vielfaches von p, und diese Vielfachen summieren sich zu p). Mit E folgt τ=d. Dafür ist kein Zerfall von G nötig.

### 6.2 Satz Drei-Strahl (hergeleitet)

Im Restfall für festes d und große Primzahlen p gelte: alle bis auf O_d(√p) W-Punkte liegen auf höchstens drei konkurrenten affinen Geraden **sicherer Richtungen** v_i. Dann τ=d. Die Geraden dürfen verschieden liegen; kein Mindestabstand, keine Annahme über Multiplikativität ihrer Punktmengen.

Nach 6.1, Übersetzung des gemeinsamen Treffpunkts nach 0 und Entfernung der wirklichen Außenfaktoren existiert die Gewichtung μ aus §4, die nur auf diesen Geraden getragen ist (die tatsächlichen Außenpunkte sind durch ihre Geisterfaktoren genau abgezogen; zusätzliche Restgeister liegen auf den Geraden). An allen Sekantenklassen ist μ weiterhin exakt 1. Da alle v_i sicher sind, enthält die Nullklasse der Sekantennormalen u ausschließlich den Ursprung: μ(0)=1.

Seien nun s≤3 die verschiedenen Geraden. Definiere ganzzahlige Funktionen f_i(a)=μ(a v_i) auf F_p*. Für jedes u mit Sekantenkernel und jedes t≠0 gilt

    Σ_i f_i(t/u(v_i)) = 1.                                 (6.2)

Nehmen wir einen nichttrivialen komplexen multiplikativen Charakter χ der Ordnung h. Setze F_i(χ)=Σ_{a∈F_p*} f_i(a)χ(a). Multiplikation von (6.2) mit χ(t) und Summation gibt

    Σ_i F_i(χ)χ(u(v_i)) = 0                              (6.3)

an **jeder** Sekantennormalen. Ist genau ein Koeffizient nichtnull, ist dies unmöglich. Bei genau zwei nichtnull Koeffizienten ist das Verhältnis der beiden χ-Werte fest. Bei drei nichtnull Koeffizienten gibt es für die zwei relativen Phasen höchstens zwei Möglichkeiten: nach Division durch die erste Phase löst man a+bX+cY=0 mit |X|=|Y|=1 und festem abc≠0; die beiden Kreise |bX|=|b| und |a+bX|=|c| haben unterschiedliche Zentren und höchstens zwei Schnittpunkte. Für jedes gewählte Paar aktiver Indizes nimmt das entsprechende Phasenverhältnis folglich höchstens zwei Werte an.

Nun der geometrische Hebel. Für zwei sichere Richtungen v_i,v_j enthält ihre Projektivgerade Λ höchstens eine Spalte von K, sonst wäre v_i nicht sicher. Bei einer K-freien Λ liefert die klassische ebene Rédei-Schranke mindestens (p+3)/2 Sekantenschnittpunkte mit Λ. Bei genau einer K-Spalte auf Λ betrachten wir die p−1 affinen K-Punkte. Sie sind nicht kollinear (ausgeschlossener Sondertyp). Die beiden sicheren Richtungen auf Λ sind unbestimmte Richtungen. Man kann die p−1 Punkte durch **einen** Punkt p₀=−Σ K_aff ergänzen und dabei alle unbestimmten Richtungen erhalten: in jeder solchen Richtung sind die p−1 Projektionen verschieden, und der fehlende Wert ist die negative Summe der vorhandenen. p₀ besitzt diesen Wert simultan in jeder unbestimmten Richtung und ist neu. Damit hat auch K_aff schon mindestens (p+3)/2 bestimmte Richtungen (die Ergänzung kann keine bisher unbestimmte Richtung bestimmen). Diese sind ebenfalls Sekantenschnittpunkte mit Λ.

Das Verhältnis u(v_i)/u(v_j) parametrisiert diese Sekantenschnittpunkte injektiv durch F_p*; beide Auswertungen sind nichtnull. Hat χ Ordnung h≥4, so entsprechen höchstens zwei Phasenwerten höchstens 2(p−1)/h≤(p−1)/2 verschiedene Verhältnisse. Widerspruch. Also verschwinden **sämtliche** Fourierkoeffizienten F_i(χ) für h≥4.

Folglich haben die f_i nur die trivialen und Charaktere der Ordnungen 2 oder 3 im Spektrum. Sie sind auf Nebenklassen der Untergruppe vom Index gcd(6,p−1) konstant (Fourierinversion). Eine negative ganzzahlige Belegung würde auf mindestens (p−1)/6 Punkten eines Strahls negativ auftreten. Das kann bei höchstens d Geisterpunkten und p>6d+1 nicht geschehen. Da auch μ(0)=1 und die Außenpunkte beseitigt sind, ist μ≥0. Damit τ=d. ∎

Das neue Argument für drei Strahlen benutzt aus der komplexen Fourierstruktur nur die starre Dreiecksgeometrie. Bei vier aktiven Koeffizienten in (6.3) hat das Phasenviereck im Allgemeinen Bewegungsfreiheit; die Zweiphasenschranke ist dann nicht hergeleitet. Genau dort hängt eine direkte Verallgemeinerung. Ein Ebenenbüschel mit drei Ebenen ist außerdem **nicht** automatisch drei konkurrente affine Geraden. §3 liefert zunächst Ebenen, nicht deren Reduktion auf Strahlen.

## 7. Allgemeiner Momenten-Dualitätssatz (alternative Route im Rest)

Dieser Abschnitt ist unabhängig von der Annahme einer Kurve festen Grades für C. Er grenzt den rein algebraischen Teil des Restes ein und gibt einen neuen Zugang zu den früheren hochgradigen Faktoren in Nr. 422, ohne deren falsche Vermutung N zu benutzen.

### 7.1 Differentieller Annullator (hergeleitet)

Setze s=⌊t/d⌋ (hier d≥1 und p groß). Sei H(X₀,X₁,X₂,X₃) eine homogene Form vom Grad s, für die H(1,w)=0 für alle w∈W. Bezeichne den Differentialoperator

    H(∂_T, −∂_u).

Für jeden Linearfaktor L_w ergibt die verallgemeinerte Formel (6.1) den Wert (−1)^{s−1}(s−1)! H(1,w)/L_w^s. Somit H(∂)log R_W=0. Aus (M) und ds≤t, wie in 6.1, folgt identisch H(∂)log G=0. Für jeden irreduziblen Faktor F von G ergibt sein höchster Pol der Ordnung s deshalb

    F | H(∂_T F, −∂_u F).                                  (7.1)

Mit anderen Worten: jede solche Form H verschwindet auf der dualen Varietät Y_F, dem Bild der Gaussabbildung (mit Vorzeichenwechsel in den drei letzten Koordinaten). Wichtig: ∂_T F≠0, weil F monisch in T vom positiven Grad ≤d<p ist; der Grad ist kleiner als F, also trifft die duale Varietät den affinen Chart X₀≠0. Vielfachheiten der irreduziblen Faktoren sind <p und daher im Polargument harmlos.

**Dimensionsschluss.** Hätten die dualen Bilder Dimension ≥2, so hätte ihr homogener Koordinatenraum im Grad s Dimension ≥C(s+2,2). Begründung: drei algebraisch unabhängige Linearformen in ihrem homogenen Koordinatenring (Noether-Normalisierung bzw. generische lineare Projektion), deren homogene Grad-s-Monomiale unabhängig sind. Dagegen hat die Menge der H, die auf W verschwinden, Kodimension ≤|W|=p+d, und liegt nach (7.1) im Verschwindungsraum von Y_F. Weil s/√p→∞, Widerspruch. Ein nulldimensionales duales Bild bedeutet F linear: die Gradientenrichtung ist konstant, also annihilieren drei unabhängige Richtungsableitungen F modulo F und wegen Grades identisch; Grad <p erzwingt Abhängigkeit von nur einer Linearform. Ebenso kann das duale Bild eines *nichtlinearen* irreduziblen F keine projektive Gerade sein (zwei solche Ableitungen, binäre Form zerfällt).

Daher erzeugt jeder nichtlineare Faktor eine irreduzible **nichtlineare Kurve** Y in der affinen Punktewelt. Ihr Grad ist durch d beschränkt: der Grad des Bildes einer rationalen Abbildung eines Grades ≤d−1 auf einer Fläche vom Grad ≤d ist beschränkt durch Bezout (z.B. generischer ebener Schnitt der Fläche, der die Kurve dominant überdeckt, und ein generischer Hyperebenenschnitt im Bild; Schranke d(d−1), die gröbere d³ genügt hier). Generische Schnitte werden über dem algebraischen Abschluss vorgenommen; die generische Faser der Gaussabbildung hat Dimension 1. Pole an der Basis des rationalen Bildes können die Zahl der Schnittpunkte nur vermindern. Dies benutzt keine Klassifikation von entwickelbaren algebraischen Flächen.

### 7.2 Viele wirkliche W-Punkte auf der dualen Kurve

Sei m=|W∩Y|. Wähle eine generische affine lineare Projektion nach A² über F̄_p, injektiv auf W und so, dass die Bilder aller W∖Y außerhalb der projizierten Kurve liegen. Möglich, da für jeden betreffenden Punkt w die Richtungen von w nach Y lediglich eine höchstens eindimensionale Menge in PG(2) bilden; endlich viele solche Richtungsbedingungen und die endlich vielen W-Differenzen sind zu vermeiden. Die projizierte Kurve ist irreduzibel. Wähle h₀=O(√p) mit C(h₀+2,2)>p+d. Ein nichtnull ebenes Polynom dieses Grades verschwindet auf dem projizierten W. Entferne, falls vorhanden, alle Faktoren der projizierten Y-Gleichung; das lässt die übrigen W-Punkte weiterhin Nullstellen sein und das verbleibende Polynom verschwindet nicht identisch auf Y. Multipliziere für jeden noch nicht getroffenen der m Punkte auf Y mit einer linearen Gleichung durch ihn, die nicht ganz Y enthält. Hochheben in A³ ergibt ein Polynom vom Grad ≤h₀+m, das W enthält, nicht aber Y.

Falls h₀+m≤s, widerspricht seine Homogenisierung in Grad s unmittelbar (7.1). Also

    m > s−h₀; insbesondere m≫√p,  m=(Ω_d(t)).             (7.2)

Hier ist der Gewinn der differentiellen Identität: es wird kein theoretischer Annullator der gewählten irreduziblen Funktionalverteilung postuliert, sondern man benutzt sämtliche Interpolationspolynome des *tatsächlichen* W.

### 7.3 Die duale Kurve ist planar; quantitative Ebenenkonzentration

Schreibe D₀ für eine obere Schranke des Kurvengrades aus 7.1. Für einen Punkt w∈W nennen wir seine Projektion der Kurve Y vom Zentrum w auf die Richtungsebene C_w. Wenn Y nichtplanar ist, ist C_w eine nichtlineare irreduzible Kurve vom Grad ≤D₀ für jedes w. Wenn Y planar ist, gilt dies zumindest für alle w außerhalb ihrer Ebene Π (dort ist die Projektion eine Projektivität).

Es gibt höchstens 4E/m Punkte w∈W, die mehr als m/2 Konfliktpartner in W∩Y besitzen, durch orientierte Paarzählung. Bei den übrigen projizieren sich mindestens m/2−1 sichere Partner auf mindestens k=(m/2−1)/D₀ verschiedene sichere Richtungen auf C_w (jede affine Gerade enthält höchstens D₀ Punkte der nichtlinearen Y). Wegen (7.2) gilt k²≫p.

Zwei verschiedene irreduzible Richtungskurven vom Grad ≤D₀ treffen sich in höchstens D₀² Punkten. Für N verschiedene solcher Kurven, die jeweils ≥k Punkte in Z tragen, bezeichne I₀ die Gesamtheit der Inzidenzen. Cauchy–Schwarz über den |Z|≤2(p−1) Kernpunkten ergibt

    I₀²/|Z| ≤ I₀ + D₀² N(N−1) ≤ I₀+D₀² I₀²/k².

Da k²≥2D₀²|Z| bei großem p, folgt I₀≤2|Z| und N≤2|Z|/k. Nach dem Zentrenlemma 3.2 können höchstens D₀³ Zentren dieselbe nichtlineare Kurve C_w ergeben. Somit gibt es nur O_d(p/m) solche guten Zentren. Falls Y nichtplanar wäre, müssten jedoch nahezu p gute Zentren existieren: 4E/m=O_d(p^{3/2}/m)=o(p). Widerspruch. **Y ist planar.**

In der planaren Lage ist die Ebene über F_p wählbar, weil sie m≫√p F_p-Punkte der nichtlinearen Y enthält. Für w außerhalb Π zählt das Argument unverändert:

    |W∖Π| = O_d((E+p)/m) = O_d((E+p)/t).                  (7.3)

Hat man E=o(t²), so greift damit Satz E: jeder solche nichtlineare Faktor führt bereits zu τ=d. Folglich muss in diesem Bereich ein tatsächlicher Rest τ>d **linear zerfallendes G** besitzen.

Ein konkreter asymptotischer Bereich: Setze L=|S|. Ist n(t)≤t, so

    2L ≤ Σ_k m_k ≤ (p−t)t+t(p−1) < 2pt.

Also erlaubt t mindestens ⌊L/p⌋−1 (zusätzlich zum Eingang I). Für L≥p^{5/3+δ} mit festem δ>0 gilt aus P, E=O_d(p³/L+p), und deshalb E/t²=o(1). Ähnlich am sehr dünnen Ende, falls L=o(p^{1,02}), direkt über I und E≤B_d L. Dies sind **Zerfallsreduktionen**, kein allgemeiner Löschschluss für lineares G. In der Mitte zwischen diesen Bereichen kann (7.3) noch O(p^{0,99}) Außenpunkte erlauben; für E wäre O(t) nötig. Diese genaue Lücke ist nicht dadurch zu reparieren, dass man bloß die Kurvendimension des dualen Bildes abschätzt.

## 8. Was bleibt und was als Nächstes lohnt

Für festes d und p hinreichend groß muss **jedes** Restmodell mit τ>d jetzt mindestens die folgenden Bedingungen gleichzeitig erfüllen.

1. Es ist im bisherigen Keine-Reich-Linie-Rest. Für jedes feste ε∈(0,1) trägt der iterative C_ε(Z) einen nichtkollinearen, dreier-gekoppelten Kern. Nach O_{d,ε}(√p) Löschungen besitzt jede sichere Differenz diesen **inneren** ρ-Preis, gemessen nur an den tatsächlich realisierten sicheren Richtungen. Es genügt nicht mehr, hohe Tripelzählungen mit unbenutzten Kernpunkten zu erzeugen.
2. Insbesondere müssen zwei echte Dreiergeraden des Endkerns einen gemeinsamen Punkt im Endkern haben. Die bekannte p=17-Struktur, die gesamte Vierstrahlfamilie und alle nichtlinearen Kurventräger festen Grades ohne Geradenbestandteile fallen als Hürde weg. Bei einer Kurvenüberdeckung festen Grades kann ein Rest nur in einem Ebenenbüschel durch eine gemeinsame lange affine Gerade liegen (Richtung am Schnitt von mindestens zwei linearen Komponenten des Trägers). Drei konkurrente Geraden oder finit viele parallele Geraden sind dort bereits erledigt.
3. Für ein nichtlinear zerfallendes G muss ein Faktor eine planare duale Kurve mit Ω_d(t) **tatsächlichen** W-Punkten haben und das Paarbudget muss groß genug sein, um die Auflösung in (7.3) zu verhindern. Bei E=o(t²) bleibt ausschließlich die Linie des vollständig linear zerfallenden G. Dort ist ein negativer Geist erforderlich, der die Radialgleichungen (R) und jede zulässige Dualbilanz (RD) besteht.

**Was sich ergibt (vermutet, höchstens drei Punkte):**

* Die gezieltere geometrische Zielaussage lautet jetzt: C_ε(Z) hat keine nichtkollineare Dreierkomponente für große p, nicht bloß „H_ρ kollinear“. Ein erster Test sollte auf die minimale echte Kopplung zweier Kerndreiergeraden im selben schweren Punkt z zielen. Gerade die Abhängigkeit von den p verschiedenen K-Strahlen durch z fehlt in künstlichen zweigeradigen Kernen. Der p=17-Fall ist als Prüfstein dafür jetzt analytisch eingegrenzt und endlich entschieden.
* Für die algebraische Linie lohnt sich eine Abschätzung des Radial-Dualoptimums Σ λ_L unter beschränkten Spitzen und negativen Lasten. Die p=17-Zertifikate benötigen nur die Sekantengrößen 2,4,5 und eine zweite Auswahl von vier Geraden. Sie sollten an nichttrivialen weiteren K erprobt, dann nach Sekantentypen gruppiert werden. Ein solcher Satz würde die lineare G-Linie ohne große Momentenschwelle und ohne Phantomsuche erfassen.
* Im Büschel-Rest sollte man zuerst die vielen Punkte auf der gemeinsamen Geraden und (AΔ) gleichzeitig benutzen. Wenn die nichtzentralen Ebenen auf Einzelstrahlen oder parallele Geraden kollabieren, ist der neue Fourier-/Projektionsschluss verfügbar. Bei ≥4 Strahlen fehlt eine geometrische Einschränkung der komplexen Mehrphasenrelation (6.3); der bloße Drei-Summen-Kreistest reicht nicht.

Die geometrische Gesamtaussage für beliebiges K und die uniform in p beschränkte schwache Form bleiben offen. Ich behaupte insbesondere nicht, dass die in den Sektionen 3 oder 7 verwendeten zusätzlichen algebraischen Träger in jedem Restmodell ausreichen, um ein solches Büschel oder einen negativen Geist allgemein auszuschließen.

## 9. Reproduzierbarkeit

ZIP enthält ausschließlich unabhängige Prüfer, Quellstand, POSIX-run.sh und Referenzen. Python 3 Standardbibliothek und C99-Compiler; kein Solver, keine Fremdbibliothek. Exakt gerechnet:

* geometry.py: direkter und unabhängiger Strahltest für p=17, 60 Sekanten, 307 Lastwerte je Zertifikat, sämtliche 307 anderen Geisterrichtungen, Dreierkomponenten und Fixpunkt-Abschälung. Gegenprobe: ein gekreuzter künstlicher Kern von 17 Punkten mit ρ_min=56 überlebt; er ist **nicht** als tatsächlicher Kern von K behauptet. Sondertyp p−1 plus eine für p=11,13,17,31: zwei disjunkte kollineare Komponenten, aber I ist hier nicht zulässig. Explizite W für d=1,2,3.
* disc.c: vollständige 1.508.598 projektive Quadriken am tatsächlichen p=17-Sekantenregister; der gekürzte Lauf mit zwei Normalen als Nicht-Ausschluss-Kontrolle.
* families.py: quartische Nebenklassentafeln mit zwei exakten Zählwegen (u+v=1), alle c für p≤61 mit p≡1 mod4; weitere Tabellen bis 137. Keine Hochrechnung: die unendliche Aussage hat den Jacobi-Summen-Beleg.
* algebra.py: exakte Cyclotomie (Polynomdivision modulo Φ_h) für die Dreiphasenrelation, alle normalisierten Tripel für h=4,5,6,7,8,9,10,12,15. Degenerierte Konfigurationen (erster Koeffizient null) werden erkannt und gerade nicht als Widerspruch gezählt. Momenten-Positivtests an drei konkurrenten Strahlen plus zwei echten Außenfaktoren p=13,19,31,61; nächster Momentengrad scheitert jeweils. Diese sind bewusst **Momentenbeispiele**, nicht behauptete B/G-Schichten eines K. Gegenprobe kurzer Momentenbereich: t=1 erlaubt drei Außenpunkte bei d=1, also darf die Gradbedingung in AΔ nicht weggelassen werden.

Die algebraisch-geometrischen Beweise der Abschnitte 3 und 7 sind Handbeweise mit den angegebenen Standardlemmata; die Programme sind keine vollständige Aufzählung aller algebraischen Kurven oder aller K. Abschnitt 5 dagegen ist für sein konkretes K und d≤2 vollständig; weder eine Optimierungstoleranz noch eine heuristische Suche nach W ist darin tragend.

Zum Wiederholen im entpackten ZIP: `PYTHONSAFEPATH=1 sh run.sh`. Das Skript berechnet das Sekantenregister neu, kompiliert C in ein temporäres Verzeichnis, führt alle vier Prüfer aus und vergleicht jede Ausgabe exakt mit den Referenzen. Keine Änderungen an einem Repository.

**Vollständiger eigener Referenzlauf:** 2,73 s Wandzeit, Rückgabecode 0, alle fünf Referenzvergleiche identisch (inklusive neu erzeugtem Sekantenregister).
