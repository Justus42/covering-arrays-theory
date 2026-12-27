# Gegenlese: (St*) im Raummodell
Außerhalb der Stufen · 27.12.2026 · OpenAI ChatGPT (Dot)

## Teil 1 — Urteil

| Aussage | Urteil | Belegart und Geltungsbereich |
|---|---|---|
| Satz 3 und Folgerung 3a | hält | Eigenständige Konstruktion und exakte Graphrechnung; alle angegebenen p,d |
| Lemma 1(a)–(e) | hält | Inzidenzzählung |
| Satz 2(i), (ii), (iii) | hält | Je einzeln hergeleitet, unter Satz 6 von Nr. 418 |
| Lemma 3 | hält | Herleitung einschließlich Reichtum der Außenspalten |
| Lemma 4 | hält mit Präzisierung | Formelles Faktorisierungsargument, d klein wie im Auftrag; allgemeiner reicht der Vergleich der obersten Koeffizienten |
| Lemma 6(a),(b) | hält | Eigene Momentenrechnung und Nichtausartungsargument; Rang 3 |
| Lemma 7 | hält | Cauchy-Paarung, eigene Rangrechnung; Rang 2 |
| Satz 5, Schritte 1–5 | hält mit Korrektur | Der Satz und beide Schwellen 47/127 tragen; zwei arithmetische Textpräzisierungen unten |
| Satz 5′ | hält mit Korrektur als asymptotische Skizze | Zielabhängige Wahl des Annullators ergänzen; keine expliziten Konstanten |
| Vermutung N, wörtliche Fassung | falsch | Verschobener irreduzibler Zylinder vom Grad 3; affine Nichtzylindrizität fehlt |
| F₆: Irreduzibilität und Sekantenzerfall | hält | Über algebraischem Abschluss für p>3; eigener Test p=11,13,17 |

**Gesamturteil:** Die starke Form ist tatsächlich falsch, sogar über beliebig großen Primkörpern. Satz 6 ist scharf. Der Reparaturweg ohne Kleben für d≤2 trägt einschließlich der angegebenen großen Primzahlbereiche. Die Vermutung N muss dagegen vor einer weiteren Verwendung anders formuliert werden. Mein Gegenbeispiel betrifft N, nicht Satz 5 oder (St*) selbst.

**Prüfumfang.** Gelesen: Hauptbericht §§1–5, Nachträge 311 und 314, THEOREMS 417–419, Astras Raumargument §§4–5 und seine Gegenlese, Satz 6 der Phantom-Arbeit. Der geprüfte Haupttext stimmt bytegenau mit [main, 00cd508a0e0b1e220161fe87aee1e6afa7b2c469](https://github.com/Justus42/covering-arrays-theory/blob/00cd508a0e0b1e220161fe87aee1e6afa7b2c469/docs/fernziel/LEMMA_Z_ST_STERN_RAUM_OPUS.md) überein (SHA256 11f38784d0d242cd0e349d29e4ffbd055781e7c1404b8435bab09afd391ff601). Originalprogramme liefen mit Referenzvergleich und SHA-Prüfung ohne Abweichung. Eigene Programme siehe ZIP; kein Code aus dem Repo übernommen. Blokhuis' Schranke 3(p+1)/2 für nichttriviale blockierende Mengen wurde anhand des [Originalartikels/Autorenreferats](https://research.tue.nl/en/publications/on-the-size-of-a-blocking-set-in-pg2p/) abgeglichen (Referat, kein Volltextbeweis); der Matroid-Partitionssatz wird als Standardresultat benutzt. Keine Lean-Ausführung, keine Repo-Änderung.

### 1. Satz 3: unabhängige Konstruktion

**Herleitung.** Sei A die Ferngerade z=0, K∩A={(1,t,0):0≤t≤p−3}, x₁=(0,0,1), x₂=(1,−1,1). Die drei fehlenden Punkte auf A sind n₁=(1,−1,0), n₂=(0,1,0), n₃=(1,−2,0). Die Gerade x₁x₂ trifft A in n₁. Die Sekanten sind A, die 2(p−2) Verbindungen der Außenspalten mit K∩A und x₁x₂; mithin 2p−2, und beide Außenspalten haben m=p−1. Ein sicherer Projektivpunkt außerhalb A muss sowohl von x₁ als auch von x₂ in Richtung einer der beiden fehlenden Richtungen n₂,n₃ gesehen werden. Die zwei verschiedenen Kreuzungen ergeben genau Z={P₁=(0,1,1),P₂=(1,−2,1)}. Kein Punkt von A ist sicher.

Nimm g=FₚP₁, eine beliebige d-Menge C⊂Fₚ und eine zyklische Permutation σ von C. Für c∈C setze
w₁(c)=cP₁+(σ(c)−c)x₁,
w₂(c)=cP₁+λ_c x₂.
W besteht aus g ohne C und den 2d Zusatzpunkten. Für λ_c≠0 ist die Deckung (B) unabhängig von den noch zu treffenden Wahlen: jede Sekante durch x_i erhält ihren fehlenden c-Wert über w_i(c), und die z-Koordinate von w₁(c) ist σ(c), also ist auch A abgedeckt.

Für (G) gilt: innerhalb einer Familie liegen Differenzen auf P₁x_i, aber nie in x_i, da c≠c′; auf dieser Projektivgeraden liegt sonst kein K-Punkt. Beim Vergleich mit einem verbleibenden g-Punkt entsteht x_i nur am gerade fehlenden Punkt cP₁. Beim Paar w₁(c),w₂(c) liegt die Richtung auf x₁x₂, mit beiden Koeffizienten ungleich null. Beim Paar verschiedener c,c′ sei v=(c−c′)P₁+(σ(c)−c)x₁. Dann liegt v nicht im Spann x₁,x₂. Die Richtungen [v−λ x₂] sind injektiv in λ und liegen auf einer Geraden, die x₂, nicht x₁ und höchstens einen Punkt von K∩A enthält. Also verbietet jedes w₁(c) höchstens einen λ_{c′}; d−1<p−1. Alle λ lassen sich unabhängig nichtnull wählen. Die Kardinalität ist p+d.

Für d=2,j=1 nimm stattdessen an einem einzigen fehlenden y∈g die drei Punkte y+x₁,y+x₂,y+a₀ mit a₀∈K∩A. Die drei Verbindungsgeraden der zugehörigen Achsen enthalten jeweils nur ihre zwei Endspalten (entscheidend für x₁a₀ und x₂a₀ ist n₁∉K). (B) und (G) folgen wie zuvor; a₀ deckt die fehlende A-Klasse.

Für beide Konstruktionen schreibe j=d bzw. j=1. Jeder Außenpunkt ist mit höchstens einem g-Punkt konfliktfrei, weil Z nur aus P₁,P₂ besteht und P₁ dort nicht als Differenzrichtung vorkommt. Jede unabhängige Menge mit Außenpunkt hat daher höchstens d+j+1≤p−j Punkte. g∩W ist unabhängig mit p−j Punkten. Somit τ=p+d−(p−j)=d+j. Jeder der d+j Außenpunkte hat mindestens p−j−1≥d+j Nachbarn auf g∩W; Hall liefert ein sie sättigendes Matching; M≤τ liefert Gleichheit. Für j=d ist gerade p≥3d+1 hinreichend. Beide Außenspalten sind reich, weil p≥2d+2. Der j=1-Zweig hat die enger angegebene Voraussetzung d=2,p≥7. Damit ist auch die Lift-Folgerung aus Nr. 418 korrekt: M(T)/c_T=2 in der j=d-Konstruktion, denn untere und obere Liftschranke treffen sich.

**Nachgerechnet:** geometry.py konstruiert selbst (auch zufällig gewählte fehlende Mengen, fester Seed), bestimmt alle Projektivsekanten und Z, prüft jede Klasse und jede Differenz und rechnet die Unabhängigkeitszahl exakt durch Teilmengen auf R sowie ein bipartites Matching. Keine SAT-Annahme.

| p | d | j | α | τ=M |
|---:|---:|---:|---:|---:|
|7|2|2|5|4|
|11|3|3|8|6|
|13|4|4|9|8|
|17|5|5|12|10|
|19|6|6|13|12|
|23|7|7|16|14|
|31|10|10|21|20|
|7|2|1|6|3|
|31|2|1|30|3|

20 Tests insgesamt. Expliziter kleiner Zeuge p=7,d=j=2:
W={(0,2,2),(0,3,3),(0,4,4),(0,5,5),(0,6,6),(0,0,1),(0,1,0),(1,6,1),(1,0,2)}.
Die Randlage mit x₁x₂∩A∈K ist für Satz 3 nicht benötigt; die Originalrechnung dazu wurde reproduziert, nicht zusätzlich vollständig selbst aufgezählt.

### 2. Satz 2 und Lemma 3

**Herleitung Lemma 1:** Wegen z₀∈Z(K) liefert g für jede Sekante alle p Klassen genau einmal. Jeder fehlende g-Punkt y erfordert also für jede Sekante einen Deckungspunkt w außerhalb g. Die Richtungen [w−y] für festes w sind injektiv in y und liegen auf einer Geraden durch z₀; diese enthält höchstens einen K-Punkt. Für mehr als d+j Sekanten durch k reichen die |R|=d+j Punkte nur dann, wenn einer die gemeinsame Richtung k hat: jede andere Richtung deckt höchstens eine dieser Sekanten. Ein w kann nur einem Paar (k,y) mit dieser Eigenschaft dienen. Also j n(d+j)≤d+j. Und je w sind höchstens einmal p−1 Sekanten inzident, sonst jeweils höchstens (p−1)/2, da durch einen fremden Punkt verschiedene Sekanten disjunkte Teilmengen von K enthalten. Damit j|Sec|≤(d+j)(j+1)(p−1)/2.

**Satz 2:** Satz 6 in LEMMA_Z_GROSS_PHANTOME.md §6 bzw. Nr. 418 liefert g mit 0≤j≤d und z₀∈Z(K). Die Eingangsvoraussetzungen stimmen: zwei reiche Spalten implizieren bereits p≥2d+2. Wenn j=0, ist τ=d; sonst:

- (i) |Sec|≤(j+d+1+d/j)(p−1)/2. Die konvexe Funktion hat ihr Maximum auf [1,d] an einem Ende, jeweils (d+1)(p−1).
- (ii) j n(d+j)≤d+j steht im direkten Widerspruch zur Bedingung; insbesondere n(2d)≥d+2 genügt, weil n monoton fällt und 1+d/j≤1+d.
- (iii) Für ein einziges y bilden die ≤2d Richtungen [w−y] eine Treffermenge aller Sekanten, Widerspruch zu β>2d.

Alle drei sind unabhängig hinreichend. Bei d=0 besteht bereits Konfliktfreiheit. Für Kegelschnittspalten gilt die behauptete Grenze p>2d+2.

**Lemma 3:** Unter n(2d)≤d+1 gibt es mindestens p−d−1 kleine Spalten. Durch eine kleine Spalte gibt es höchstens 2d Sekanten; eine davon A enthält mindestens 1+(p−1)/(2d)>2d Spalten. Eine kleine Spalte außerhalb A hätte bereits mehr als 2d verschiedene Sekanten zu A. Also liegen alle kleinen auf A, b≤d+1. Punkte auf A haben m≤1+b≤d+2 und sind nicht reich (p>4). Die zwei reichen liegen außerhalb, daher b≥2. Die Außenspalten haben m≥p−d−1>d+j; für d≥2 folgt aus der p-Voraussetzung auch 2(p−d−1)≥p+2d. Für d=1 ist b=2 und beide sind ohnehin reich. Damit stimmt auch die stärkere Tabellenform „genau diese sind reich“. j b≤d+j liefert j≤⌊d/(b−1)⌋, und Löschen aller Außenpunkte von g genügt. Die obere und untere Schranke stimmen.

**Nachgerechnet:** budgets.py prüft die drei Bedingungen an 30 zufälligen reichen Konfigurationen (p=11,13,17) einschließlich exakter Treffermengenentscheidung bis 2d, neun fast kollinearen Mengen (p=17,37,59), und das volle inzidente Paarbudget an vier expliziten W-Schichten. Das sind Stichproben, keine Exhaustion aller K. Die universellen Aussagen beruhen auf obiger Herleitung.

**Präzisierung zur Einordnung:** Lemma 3 klassifiziert nur die Verletzung des einfachen Kriteriums n(2d)≥d+2 unter der p-Schranke. Es zeigt nicht, dass die starke Form für jede andere Konfiguration ohne zwei reiche Spalten gilt. Auch „scheitert genau an fast kollinearen“ sollte auf den betrachteten Zweig beschränkt werden.

### 3. Satz 5: ternäre Momente, Annullatoren und Zusammenbau

#### 3.1 Lemma 4

Für einen Sekantennormalen u folgt aus (B) die Teilbarkeit des Produktes ∏(T−u(w)) durch T^p−T; der monische Quotient hat Grad d. Seine ersten d Koeffizienten stimmen mit denen des Produkts überein, sofern d<p−1 (wie bei d≤2). Die Koeffizienten mit d<j≤p−2 sind darum null. Für allgemeines d≥p−1 kann man die volle Quotientenidentität mit dem aus obersten Koeffizienten definierten G nicht so schreiben; aber dann ist der fragliche Bereich leer, und die folgende Newton-Identität bis t≤p−2 folgt direkt aus den ersten t Koeffizienten. Also kein Schaden am Lemma.

Auf einer dualen Geraden k* mit m_k>t enthält die Restriktion einer homogenen Form vom Grad j≤t mehr als j verschiedene Nullstellen, also verschwindet sie identisch. Bei mindestens t+1 solchen Geraden muss die ternäre Form null sein, weil die entsprechenden paarweise nichtassoziierten linearen Faktoren sie teilen würden. Newton-Identitäten übertragen dies auf Potenzsummen bis Grad t; Grad 0 stimmt in Fₚ, da |W|=p+d≡d. Multinomialkoeffizienten sind für n<p invertierbar, daher ist die Übertragung auf alle Polynome korrekt.

**Nachgerechnet:** ternary.py hat an Kegelschnitt und Kubik (mit konkreten W-Schichten aus sicherer Geradenrichtung) alle 1331, 2197 bzw. 4913 Formen für p=11,13,17 geprüft; ohne reichhaltige Voraussetzung hat e₃ in den Gegenbeispielen tatsächlich nichtnull Werte (1000,1728,4096).

#### 3.2 Lemma 6: Rang 3

**Herleitung.** Nach Translation und linearem Wechsel über dem algebraischen Abschluss ist die Diskriminante /4 gleich v₁²+v₂²+v₃². Die normierte Momentenfunktion Λ hat für einen Monomindex a mit |a|=2k den Wert null, sobald ein a_i ungerade ist, sonst

Λ(y^a)= [k!/( (a₁/2)! (a₂/2)! (a₃/2)!)] · a!/(2k)!.

Dies folgt aus dem Multinomialvergleich. Äquivalent Λ(F)=Δ^kF/(2k)! für homogene F vom Grad 2k (ungerade null). Für r²=y·y liefert der zweite Laplace-Operator im v-Raum die radiale Identität

Λ(r^{2b}F)= (L+1+2b)/(L+1) Λ(F),  L=deg F.

Zur Kontrolle: Δ_v cosh(r)=cosh(r)+2 sinh(r)/r und Δ_v(sinh(r)/r)=sinh(r)/r; die beiden Beziehungen gelten als formale Reihen. Wiederholte Anwendung gibt cosh+2b sinh/r. Bis L+2b≤t≤p−2 sind sämtliche verwendeten Nenner Einheiten, daher darf die rationale Rechnung reduziert werden. Folglich Λ((r²−1)²F)=0, jedoch Λ(r²−1)=2≠0. Der Quadratannullator ist wesentlich.

Für die Rückrichtung sei 2σ+2≤t. Die Fischer-Zerlegung folgt induktiv mittels
Δ(r^{2b}H_l)=2b(2b+2l+1)r^{2b−2}H_l.
Alle Faktoren sind hier ungleich null mod p. Auf einem homogenen Grad gibt die Formel, induktiv aus der Zerlegung des zwei Grade kleineren Raums, eine direkte Aufspaltung in harmonische Formen und r²-Vielfache. Modulo Q², Q=r²−1, schreibt man h=H₀+QH₁ mit H_i Summen harmonischer Formen vom Grad ≤σ.

Das Fischer-Produkt [H,G]=Σ a!H_aG_a ist auf dem gesamten homogenen Raum nichtausgeartet, und der harmonische Raum steht orthogonal zum direkten Komplement r²P. Somit ist es dort ebenfalls nichtausgeartet. Leibniz liefert für harmonische H_l,G_{l′} die allein verbleibenden gemischten Ableitungen: bei l≠l′ null in der für Λ erforderlichen Ordnung; bei l=l′ ist Δ^l(H_lG_l)=2^l l![H_l,G_l]. Daher

Λ(Q H_l G_{l′})=0 für l≠l′,
Λ(Q H_l G_l)=2^{l+1}l!/(2l+1)! [H_l,G_l].

Teste zuerst mit QG (Grad≤σ+2). Q² annulliert, also H₀=0. Teste danach mit G, also H₁=0. Dies ist genau Q²|h; alle Produkte liegen im erlaubten Momentenfenster. Satz und Beweis stimmen.

**Nachgerechnet:** moments.py berechnet aus dem Multinomialkoeffizienten eigene Momentenmatrizen über Fₚ, in Paritätsblöcken. p=11,13,17,23,31,47; σ bis 11 soweit 2σ+2≤p−2. Nullität ist stets C(σ−1,3) (null für σ<4), z.B. p=47, σ=11: 120. Radiale Identität zusätzlich direkt auf Monomen und mehreren Potenzen; bei p=47 4015 Vergleiche. Q selbst hat Moment 2.

#### 3.3 Lemma 7: Rang 2

**Herleitung.** Nach Zentrierung liegt die Momentenfamilie in y₃=0, und L⁰/2(y₁^iy₂^j)=δ_{ij}/C(2i,i). Ein gewichtshomogener Teil von h auf dieser Ebene ist (bis Vertauschung) x^w P(xy), w≥0. Mit z=xy und s=deg(z^wP)≤σ testen wir durch y^w(4xy−1)^c, c≤s. Dann ist die relevante Matrix in der Basis Q^i die Hankelmatrix A_{i+j}=(-1)^{i+j+1}/(2(i+j)−1), wie aus Nr. 419 folgt. Zur Kontrolle ergibt sich diese Formel auch direkt durch binomiale Expansion und die Werte 1/C(2i,i). Die Cauchy-Determinante ist nichtnull: alle Nenner 2(i+j)−1≠0 und die Unterschiede der 2i bzw. 2j ebenfalls, wenn 4s+2<p. Testgrad ≤w+2s≤3σ, Gesamtgrad ≤4σ. Somit verschwindet jeder gewichtshomogene Teil; h ist durch y₃ teilbar. Bei diesem linearen Annullator ist die Umkehrung unmittelbar. Keine Rang-3-Form stillschweigend benutzt.

**Nachgerechnet:** moments.py, p=11,13,17,23,31,47,127, σ≤12 im zulässigen Fenster; Nullität C(σ+2,3) in allen Fällen, z.B. 364 bei σ=12,p=127.

#### 3.4 Satz 5, Schritt 2 und ganzzahlige Gewichtung

Bei d=1 zerfällt G automatisch. Bei d=2 und irreduziblem G gilt die Gleichheit ∑_W f=L_G(f) im ganzen Momentenfenster. Die Kodimension des Verschwindungsideals von W in Grad≤σ ist höchstens p+2. Für Rang 3 hat dagegen das Ideal (Q_G²) Kodimension C(σ+3,3)−C(σ−1,3)>p+2 bei σ=σ₃. Wähle h∈I(W) außerhalb dieses Ideals; Lemma 6 erzwingt das Gegenteil. Im Rang 2 ist die Kodimension des Ebenenideals C(σ+2,2)>p+2; Lemma 7 macht dieselbe Wahl unmöglich. Die Voraussetzung 4σ₂+2<p folgt aus 4σ₂≤t≤p−2 und p ungerade. Also lineare Wurzeln.

Die Wurzelvektoren z_i sind über Fₚ definiert: an jeder Sekantennormalen u sind sämtliche Wurzeln u(z_i) in Fₚ, und diese Normalen spannen den Dualraum (drei nichtkollineare K-Punkte liefern drei unabhängige Normalen). Das gilt auch bei mehrfachen Wurzeln. Die gekürzte Begründung in Schritt 3 ist somit korrekt.

Die ganzzahlige Maßfunktion μ=1_W−Σ δ_{z_i} hat Summe p, positive Gewichte höchstens 1, negatives Gesamtgewicht höchstens d, auf jeder Sekantennebenklasse Summe 1. Modulo p sind alle nichtnull Trägergewichte Einheiten. Nach Lemma 4 gilt Σ μ f=0 mod p für Grad≤t. Der Träger S hat höchstens p+2d≤3t Punkte. Ferner t+1>2d.

#### 3.5 Satz 5, Schritte 4 und 5: Kontrolle der Astra-Eingänge

**Matroid-Schritt.** Fixiere einen Trägerpunkt x. Könnten die Differenzvektoren y−x (y≠x) in t linear unabhängige Gruppen partitioniert werden, ließe sich x mit einem Produkt aus t affinen Linearformen von allen anderen Punkten trennen: je Gruppe gibt es eine Hyperebene durch die anderen Punkte, die x meidet. Das widerspricht der Momentengleichheit. Edmonds' Partitionskriterium gibt eine Teilmenge mit mehr als t·rang Punkten. Da |S|≤3t ist Rang 3 unmöglich, also eine Gerade mit mindestens t+2 oder Ebene mit mindestens 2t+2 Punkten. Im Ebenenfall lassen sich durch Multiplikation mit ihrer Gleichung die höchstens t−2 anderen Punkte jeweils trennen, also gibt es keine. Im Geradenfall schneidet eine Ebene über dem algebraischen Abschluss nur diese Gerade aus S heraus. Für die höchstens 2t−2 Restpunkte fällt das Momentenfenster auf t−1. Das gleiche Kriterium liefert, wenn Rest nichtleer, eine zweite Gerade mit ≥t+1 Restpunkten. Nach erneutem Schnitt bleibt wegen der Gradgrenze nichts übrig. Bei windschiefen Geraden gibt es eine affine Funktion, die auf ihnen 0 bzw. 1 ist. Ihre beiden Gewichtssummen wären Vielfache von p. Jede Summe ist positiv (mehr als 2d Trägerpunkte bei höchstens d negativen Gewichtseinheiten), zusammen aber p. Widerspruch. Daher S planar; die Ebene kann über Fₚ gewählt werden.

**Ebener Schritt.** Enthält die Ferngerade dieser Ebene zwei K-Punkte, wäre die Gesamtmasse p in einer einzigen Sekantenklasse mit Gewicht 1, unmöglich. Bei genau einem K-Punkt begrenzt (G) die W-Punkte in der Ebene auf p; negatives Gewicht ist unmöglich. Andernfalls liegt K affin. Es bestimmt m≥(p+3)/2 Richtungen: K plus die bestimmten Fernpunkte blockiert, und bei fehlender Richtung enthält es keine ganze Gerade (K spannend). Hier wird Blokhuis' Primkörperresultat benutzt. Hat K alle Richtungen, gilt die Schranke direkt. Die Sekantennebenklassen schneiden alle diese Parallelklassen der Trägerebene mit Masse 1. In diesen Richtungen verschwinden die Potenzmomente bis Grad p−2. Binärer Koeffizientenvergleich ergibt daher alle Momente bis t_E=min(m−1,p−2)≥(p+1)/2.

Wähle eine Kurve minimalen Grades s durch S. Sie ist reduziert; jede Komponente vom Grad e besitzt n_e>0 ausschließlich auf ihr liegende Trägerpunkte, die nach Abschneiden der anderen Komponenten Restmomente bis t_E−s+e erfüllen. Eine Kurve vom Grad j=⌊n_e/e⌋+e durch diese Punkte und ohne die Komponente als Teiler existiert: C(j+2,2)−C(j−e+2,2)>n_e. Schnittpunkte der beiden Kurven können einzeln in Grad e+j−2 interpoliert werden, indem man (über dem Abschluss) eine Ferngerade ohne Schnittpunkt wählt. Die höchsten binären Formen sind dann teilerfremd; ihre Vielfachen spannen ab Grad e+j−1 alle Formen (Dimensionszählung). Reduktion beliebiger Interpolationspolynome und Homogenisierung liefern die nötigen Trenner auch in ursprünglichen Koordinaten. Also e+j−2>t_E−s+e. Daraus n_e>e(t_E−2s) und |S|>s(t_E−2s). Dies bestätigt Astras benutzten Teil ohne den ungültigen früheren Klebeschritt.

**Schwelle für s≤2 vollständig:** Setze a als kleinste ganze Zahl mit C(a+2,2)>p+2d. Dann s≤a. Für d≤2,p≥47 genügt s((p+1)/2−2s)≥p+4 für alle 3≤s≤a. Ist a≤9, genügen wegen Konkavität die Endpunkte 3 und 9; beide ergeben bei p=47 den Wert 54≥51, und wachsen schneller als p+4. Ist a≥10, gilt p≥a(a+1)/2−4; am Endpunkt a ist die gewünschte Ungleichung äquivalent zu (a−2)p−(4a²−a+8)≥0. Durch Einsetzen folgt die Untergrenze a(a²−9a−8)/2≥0. Also reichen die beiden Endpunkte wiederum. Ein negativer Punkt hätte in jeder der m Richtungen mindestens zwei weitere positive Punkte auf der Geraden durch ihn; jede solche Gerade wäre aufgrund der mindestens drei Schnittpunkte Komponente der Kurve vom Grad≤2. Widerspruch zu m>2. Damit ist μ nichtnegativ und wegen μ≤1 ein p-Punkte-Indikator in W, konfliktfrei.

#### 3.6 Schwellen und kleine Textkorrekturen

Konvention: Binomialkoeffizienten mit zu kleinem oberen Index sind null. Für σ≥1 ist C(σ+3,3)−C(σ−1,3)=2σ²+2; somit σ₃=⌊√(p/2)⌋+1. Es gilt σ₂≤√(2p+4), σ₃≤σ₂. t₀(p)≤p−2 für p≥47, denn 4√(2p+4)≤p−2 in diesem Bereich, und auch der lineare Term reicht.

Für p>257 ist t₀=⌈(p+4)/3⌉. Die im Text genannte grobe Wurzelabschätzung liefert dies allerdings erst ab p≥283: 4√(2p+4)≤(p+4)/3. Die fünf dazwischen liegenden Primzahlen 263,269,271,277,281 sind direkt zu prüfen (t₀=89,91,92,94,95); sie erfüllen die Gleichheit. Das ist eine Ergänzung der Argumentation, keine Änderung der Schwelle.

Für die Kubik K={(1,a,a³)} bei p>3 sind die Steigungen ab a durch s²+as+a², s≠a, parametrisiert. Quadratische Ergänzung ergibt (p−1)/2 Werte bei a=0, (p+1)/2 ansonsten (der eventuell entfernte Wert bei s=a wird dann auch bei s=−2a angenommen). Somit n((p−3)/2)=p. Für p127,131 liefert die direkte Rechnung σ₂=15 und t₀=60, also t=62 bzw.64 hinreichend. Für p≥137 gilt (p−3)/2≥4√(2p+4), und auch (p−3)/2≥⌈(p+4)/3⌉. Die angegebene Schwelle p≥127 trägt.

**Textfehler:** §4 sagt nebenbei „allgemein t₀(p)>p−2 für p≤43“. Schon p=43 widerlegt dies: σ₃=5, σ₂=9, t₀=36≤41. Dies ändert nicht die Annahme p≥47 in Satz 5, die auch aus dem ebenen Kurvenschritt stammt. Den Klammerzusatz streichen bzw. durch „Satz 5 hier nicht angewandt“ ersetzen. Der eigentliche kleine Kubikfall p=11,13 bleibt offen.

**Nachgerechnet:** budgets.py prüft sämtliche relevanten Primzahlen von 47 bis 20000, die fünf Brückenwerte und Kubik-Sekantenzahlen direkt für p=7,11,13,17,127,131. Die universellen Schranken folgen aus den vorigen Ungleichungen, nicht aus dieser endlichen Stichprobe.

### 4. Satz 5′ und Vermutung N

**Satz 5′ (Skizze):** Die Richtung trägt, aber die Wahl von h muss explizit zielgerichtet sein. Für jeden Zielquadrikfaktor vom Rang 3 wähle h∈I(W∪{z_i}) außerhalb (Q_i²), oder für eine Zielgruppe von ebenen Faktoren h außerhalb des gemeinsamen Ebenenideals. Die Kodimensionen dieser Zielideale wachsen quadratisch in σ; bei σ=O_D(√p) übersteigen sie p+2D. Die zentrierten normierten dualen Quadriken sind irreduzibel; gleiche Quadrik bis Skalar identifiziert auch den monischen Quadrikfaktor (Zentrum und Matrix sind dadurch bestimmt). Verschiedene Quadriken haben keine gemeinsamen Teiler, keine enthält eine Ebene. Multiplikation mit den Annullatoren der anderen Gruppen erhält folglich das Nichtverschwindungskriterium im Ziel. Wiederholungen eines Faktors wirken nur als nichtnull Vielfachheiten (d<p). Bei mehreren Faktoren auf exakt derselben Ebene muss die in Nr.419 benutzte ebene Trennung eingesetzt werden; ihr Gradverlust bleibt O_D(√p). Das ist kompatibel mit dem Momentenfenster t≈p/3 und mit der anschließenden ebenen Kurvenrechnung für festes D und genügend großes p. Keine neue endliche Schranke für p₁(D) abgeleitet. Die Skizze ist ohne Kleben plausibel und nach dieser Ergänzung konsistent; nicht als vollständig ausgeführter quantitativer Satz abnehmen.

**N in §3.7 (in der Anfrage §3.6): wörtlich falsch.** Für p>3 betrachte
F(T,u)=(T−u₃)^3−u₁²u₂.
Das homogene, monische F ist über dem algebraischen Abschluss irreduzibel als Polynom in T,u: im Funktionenkörper hat u₁²u₂ bei u₂ Bewertung 1, ist also keine dritte Potenz; ein kubisches Polynom ohne Wurzel ist irreduzibel. F hängt tatsächlich von drei Linearformen in u ab, wenn T unverändert bleibt. Denn eine Richtung v, in der alle Koeffizienten unabhängig sein sollen, muss wegen des T²-Koeffizienten v₃=0 haben und wegen der Ableitung des konstanten Terms 2v₁u₁u₂+v₂u₁²=0 auch v₁=v₂=0.

Aber die Wurzeln sind u₃+die drei Kubikwurzeln von u₁²u₂. Multinomialvergleich in Grad <p gibt
L_F(x₁^i x₂^j x₃^k)=3 i!j!/(i+j)! falls i=2j, sonst 0.
Insbesondere ist dieser Wert unabhängig von k. Daher L_F((x₃−1)f)=0 für sämtliche zulässigen f; Grad des Annullators ist 1. Dieser Gegenbeweis funktioniert auch für beliebig große p. moments.py prüft die Identität an Monomen für p=11,17,101.

**Reparatur:** Nichtzylindrizität muss invariant unter T↦T+ℓ(u) und linearen Koordinatenwechseln in u gefordert werden: kein solcher Wechsel darf F auf zwei u-Koordinaten reduzieren. Andernfalls beschreibt das Funktional lediglich eine affine Ebene (hier x₃=1). Ferner den zulässigen Gradbereich ausdrücklich vorgeben, etwa 3σ+c_e<p, da die Multinomialmomente nur bis zur Charakteristik definiert sind. Erst diese geänderte N ist eine tragfähige Forschungsfrage; die Behauptung über Summen verschiedener Funktionale bleibt zusätzlich offen. Wenn Opus die Nichtzylindrizität von Anfang an *modulo Translation* meinte, ist das keine Widerlegung der beabsichtigten stärkeren Fassung.

**F₆-Kontrolle:** Über k=algebraischem Abschluss von Fₚ für p>3 hat T³+aT+b über k(a,b) die Galoisgruppe S₃: das Polynom ist irreduzibel (linear monisch in b im Polynomring, Gauss), seine Diskriminante −4a³−27b² ist keine Quadratzahl im Funktionenkörper (einfache Nullstellen in b). Die sechs gerichteten Wurzeldifferenzen sind verschieden; Gleichheit zweier verschiedener gerichteter Differenzen würde eine doppelte Wurzel oder eine Wurzel 0 bei Summe der drei Wurzeln null erzwingen, nicht generisch. Die S₃-Bahn einer Differenz hat also Größe 6. Homogenisierung mit a=u₂/u₃,b=u₁/u₃ und Skalierung um u₃ gibt genau F₆; über k(u) weiterhin irreduzibel und wegen Monizität auch im Polynomring. Bei einer Sekantennormalen u₃≠0 sind zwei Kubikwurzeln in Fₚ und damit auch die dritte; die sechs Differenzen geben die angegebene Faktorisierung, bei u₃=0 ist F₆=T⁶. Unabhängige Prüfung der Formel bei p=11,13,17 (25,34,56 Sekantennormalen). Das ist kein Beleg für die korrigierte N; lediglich der vorliegende ernsthafte Testfall ist tatsächlich irreduzibel. Das Originalresultat p=101 mit σ≤9 ist durch den Originalprüfer reproduziert, nicht als universeller Satz behauptet.

## Teil 2 — Was sich ergibt

1. **Vermutet:** Die affine Nichtzylindrizität ist die richtige erste notwendige Bedingung für N. Ein nächster Test wäre F₆ bei wachsendem p und Grad σ nahe p^(1/3), anschließend paarweise Summen mit unterschiedlichen Zentren; nicht nur zufällige Kubiken.
2. **Vermutet:** Die Gewichtspaarung im Rang-2-Fall lässt sich mit kürzeren Tests als 3σ durchführen. Das wäre besonders wertvoll für die Kubikspalten unter p=127 und würde nicht in den ungültigen Klebeschritt zurückfallen.
3. **Vermutet:** Beim dünnen Rest ohne zwei reiche Spalten sollte die Grammatik der tatsächlich bestimmten Richtungen und der Träger minimaler Momentenrelationen stärker sein als eine bloße Zahl n(t). Allein die Existenz eines sicheren g kann wegen Satz 3 aber keine universelle starke Form erzwingen.

## Reproduktion

ZIP: geometry.py (Konstruktion und exakte Graphrechnung), budgets.py (Inzidenzen/Schwellen), moments.py (unabhängige Multinomialmatrizen, Annullatoren), ternary.py (exakte Formtests und F₆), ref/*.txt und POSIX-run.sh. Python 3 Standardbibliothek; run.sh vergleicht jede Ausgabe und endet bei Abweichung ungleich null.
Vollständiger eigener Referenzlauf: erfolgreich (Code 0, PYTHONSAFEPATH=1, 2,85 s).
