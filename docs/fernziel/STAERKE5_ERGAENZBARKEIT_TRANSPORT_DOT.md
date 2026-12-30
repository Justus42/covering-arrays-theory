# Stärke 5 – gemeinsame Transportgleichungen, Lochpaar-Linearisierung und Defektgraphen

**Urteil zuerst.** Die Erzwingung von (E) für mindestens eine der drei Fastebenen eines Dreierschnitts gelingt nicht. Erreicht ist eine **exakte gemeinsame Normalform** mit identischen Transporten und einer zusätzlichen Ankerwechselgleichung, ein kleiner linear-quadratischer Test für (E) und ein neuer Mischpreis für die Defektgraphen erfolgloser Kandidaten. Der Mischpreis gilt für beliebige Ebenentypen, nicht nur für André oder Hall.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz G:** Alle drei Fastebenen haben dieselben Differenzen-Transporte (TH). Gemeinsame Transporte plus gemischte Blockränge 1, 2, 3 charakterisieren sogar die volle additive Stärke-5-Realisierung in der Normalform. | H/Ü/N | allgemeines h, q=pʰ, alle Ebenentypen; H/G aus Nr. 411 als Eingänge präzisiert |
| **Satz W:** Beim Wechsel eines gewöhnlichen Ankers ist ein bestimmter Quotientendifferenz-Transport unabhängig von der Zählerfamilie; vier gekoppelte Quotienten erfüllen dieselbe kleine Gleichung. | H/N | alle h, gemischte Ränge aus G |
| **Satz L:** (E) einer Fastebene ⇔ eine der zwei gemeinsamen Achsen hat eine *konstante* Lochmatrix über alle Sterne. Bei h=2 entscheidet je Achse ein lineares System mit vier Unbekannten, dann ein einziger quadratischer Resttest; Rang des linearen Systems 0 oder 4. | H/Ü/N | p ungerade, echte Defizienz-2-Lochpaare; keine Typannahme |
| **Satz P:** Ein nichtglobaler Kandidat scheitert entweder auf disjunkten exakten Defektpaaren oder zusätzlich an mindestens p „partiellen“ Sternen, dort an je mindestens p−1 Richtungen. | H/N | h=2; kein Typ |
| **Satz M:** Für zwei verschiedene Familien und eine gemeinsame Kovektorrichtung kann es höchstens eine gemeinsame Defektkante geben. Jede Komponente des gemeinsamen (richtungsvergessenen) Defektgraphen hat ≤3 Knoten. Zwei minimale partielle Defektmengen (je p Knoten) schneiden sich in höchstens 3 Knoten. | H/N | h=2, gemischte 4×4-Blockränge; gilt für beide Achsen |
| **Grenze:** Lochprodukttest, richtige Spurparitäten, lokal gültige Spreizungen und sogar die isolierten Defekt-Matchingbedingungen erzwingen (E) nicht als Relaxierungen. Auch eine global injektive Auswahl im alten Lochgraphen muss zusätzlich den erweiterten Transport erfüllen. | N (explizite Gegenproben) | p=5,7; **keine** Gegenbeispiele zum tatsächlichen Code oder zur vollen (E)-Vermutung |
| Erzwingung eines dünnen Raums aus sämtlichen G/W-Bedingungen | offen (V) | genaue Hürde §6 |

Lesestand: main `4e087756db95245fada162a86aaa56233f460f1b`, nach dem [Merge von #891](https://github.com/Justus42/covering-arrays-theory/pull/891) (Nachtrag 379); vor Arbeitsbeginn ausdrücklich geprüft. Nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Keine Lean-Ausführung; Fremdgegenlese der neuen Herleitungen steht aus.

**Logischer Hinweis:** Satz S5 (Nr. 358) verlangt die Ergänzbarkeit *aller drei* Fastebenen eines Dreierschnitts für den Widerspruch; mindestens eine ergänzbare Fastebene wäre ein wichtiger Zwischenschritt, noch nicht S5. Eine Erzwingung für alle additiven Fastebenen beträfe zunächst additive Codes. Die allgemeine nichtadditive (E)-Vermutung geht darüber hinaus.

## 1. Gemeinsame Normalform und exakte Kopplung der drei Pfadfamilien

[Ü] Ausgangspunkte: [STAERKE5_FABLE](https://github.com/Justus42/covering-arrays-theory/blob/4e087756db95245fada162a86aaa56233f460f1b/docs/fernziel/STAERKE5_FABLE.md) §1, Satz S5 (Nr. 358); [STAERKE5_DREIECK_FABLE](https://github.com/Justus42/covering-arrays-theory/blob/4e087756db95245fada162a86aaa56233f460f1b/docs/fernziel/STAERKE5_DREIECK_FABLE.md) PR/U/SY (Nr. 359); [STAERKE5_ADDITIV_FABLE](https://github.com/Justus42/covering-arrays-theory/blob/4e087756db95245fada162a86aaa56233f460f1b/docs/fernziel/STAERKE5_ADDITIV_FABLE.md) Lemma 1, Lemma D, RA, Lemma WS/DT; [MDS_QUOTIENTEN_KOPPLUNG_DOT](https://github.com/Justus42/covering-arrays-theory/blob/4e087756db95245fada162a86aaa56233f460f1b/docs/fernziel/MDS_QUOTIENTEN_KOPPLUNG_DOT.md) Lemma Q, (H), (G); [STAERKE5_QUOTIENTEN_TRANSPORT_DOT](https://github.com/Justus42/covering-arrays-theory/blob/4e087756db95245fada162a86aaa56233f460f1b/docs/fernziel/STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md) Satz T/TH, (8), §5.2.

[H] Sei C ein hypothetischer Fₚ-linearer (q+2,q⁵,q−2)_q-MDS-Code, q=pʰ ungerade (q>4). Fixiere T={a,b,c}, Z=C_T, dim Z=2h. Die drei Fastebenen sind N_r=C_{T\{r}}, r∈T, jeweils dim 3h; alle enthalten Z. Wähle die beiden Bruck-Lochkomponenten in Z als Achsen x=0,y=0 und eine feste Zeilenbasis pro h-Summand. Mit J den q−1 sichtbaren Koordinaten hat C gemeinsame Koordinaten (x,y,t_a,t_b,t_c) in Fₚ^{5h}, und die j-te sichtbare Nullbedingung lautet

    y = x σ_j + Σ_r t_r C^r_j.                         (1)

Dabei σ_j∈GL_h(Fₚ), paarweise invertierbare Differenzen; C^r_j∈M_h(Fₚ). Die t-Koordinaten sind die Werte in den drei T-Spalten. Die drei Schnitte des t-Quotienten sind modulo Z direkt, daher kann man alle drei Abschnitte unabhängig wählen; sämtliche σ_j sind aber dieselben. Die j-Symbolbasis ist so gewählt, dass der y-Koeffizient I ist (über Z invertierbar).

### 1.1 Gemeinsamer Differenzentransport (Satz G, erster Teil)

Für verschiedene i,j∈J setze

    U^r_ij = (C^r_i−C^r_j)(σ_j−σ_i)^(−1),
    V^r_ij = C^r_i + U^r_ij σ_i.                        (2)

Beide sind symmetrisch in i,j. Für eine Nullung der beiden sichtbaren Koordinaten i,j gilt in C genau

    x = Σ_r t_r U^r_ij ,   y = Σ_r t_r V^r_ij.

Auf N_r sind dies die beiden symmetrischen Sternarrays relativ zu den zwei verborgenen Achsen des gemeinsamen Z. Jedes Sternarray hat an einem fixen i genau q−2 endliche Matrizen, deren Differenzen invertierbar sind. Für U folgt dies durch drei sichtbare Nullungen in N_r; für V ebenso nach Vertauschung der beiden alten Achsen. Zur vollständigen Spreizmenge im Chart fehlen genau zwei endliche Matrizen. Die gemeinsame Ferngerade ist bereits dabei.

Für einen festen sichtbaren Basisindex o gilt aus (2) für i,j≠o

    (U^r_oj−U^r_ij)(σ_j−σ_o) = (U^r_oi−U^r_ij)(σ_i−σ_o).

Folglich **dieselbe** Transportmatrix für alle r:

    T^a_ij = T^b_ij = T^c_ij
       = (σ_j−σ_o)(σ_i−σ_o)^(−1),
    T^r_ij := (U^r_oj−U^r_ij)^(−1)(U^r_oi−U^r_ij).    (CT)

Die Inversionen sind sämtliche zulässig. Die lokale (TH) jedes N_r ist damit tatsächlich nur ein Teil der Bedingung; drei separat gültige Holonomien können unterschiedliche σ rekonstruieren. (CT) verbietet das. Analog gilt in den V-Sternen

    T^{r,y}_ij = (σ_j^(−1)−σ_o^(−1))
                  (σ_i^(−1)−σ_o^(−1))^(−1),

denn (1) umgeschrieben mit x und y vertauscht enthält σ_j⁻¹ und −C^r_jσ_j⁻¹. Und (2) bindet beide Achsen desselben N_r direkt aneinander.

Umgekehrt: Bei vorgegebenem gemeinsamen σ und (CT) rekonstruiert man C^r_j=C^r_o−U^r_oj(σ_j−σ_o). Die Sterntransportgleichung ergibt sämtliche anderen U^r_ij genau zurück. Wenn die einzelnen Sterndifferenzen invertierbar sind, erhält man damit jeweils die additive Fastebene N_r, alle drei auf demselben Z. Das ist noch keine vollständige Stärke-5-Realisierung.

### 1.2 Gemischte Ränge (Satz G, vollständige Bedingung)

[H] Wähle R⊆{a,b,c}, k=|R|∈{1,2,3}, setze die übrigen 3−k T-Koordinaten null. In einer möglichen Verletzung des MDS-Abstands müssten nun k+2 sichtbare Koordinaten null sein. Wähle sie als i,j₀,j₁,…,j_k. Eliminiere y über i, x über j₀. Die verbleibende Gleichung ist genau die homogene Gleichung für die k aktiven t-Richtungen mit der kh×kh-Matrix

    M(R;i,j₀,…,j_k) = [ U^r_{i j_l}−U^r_{i j₀} ]
                          r∈R, l=1,…,k.                 (MR)

Jede dieser Matrizen muss invertierbar sein. Umgekehrt, wenn σ paarweise invertierbare Differenzen hat und alle (MR) für k=1,2,3 gelten, enthält (1) kein Nichtnullwort mit fünf Nullstellen. Die q+2 Koordinaten werden durch die h-dimensionalen Quotienten der Nullbedingung definiert. Der 5h-dimensionale Parameterraum ist dann injektiv und jede Auswahl von fünf Koordinaten bijektiv; es ist genau ein additiver Stärke-5-Code. Dies ist eine **exakte** Normalform, keine hinreichende Teilbedingung als Ausschluss benutzt.

k=1 ist die örtliche Fastebene. k=2,3 sind die zusätzliche Paar-/Dreifamilienbedingung (in enger Beziehung zu Lemma Q und (G) aus der früheren Kopplungsarbeit). Entscheidend: Die Sterndifferenzen in (MR) werden stets aus (CT) mit demselben σ und denselben C^r gebildet. Separate Prüfungen in unbeschrifteten Ebenen oder unabhängig geänderten Ankerbasen verlieren diese Bedingung.

### 1.3 Satz W: Quotientendifferenz-Transport beim Ankerwechsel

[H] Fixiere zwei sichtbare Anker i,k, und subtrahiere die affine Interpolation der r-Familie zwischen ihnen:

    R^r_l = C^r_l − C^r_i
             −(C^r_k−C^r_i)(σ_k−σ_i)^(−1)(σ_l−σ_i).

Für l≠i,k sind die R^r_l invertierbar. In den gekoppelten Nachbarquotienten mit sichtbaren Ankern i,k und einer T-Spalte null liegen die Graphmatrizen

    Q^{rs}_l = R^r_l(R^s_l)^(−1).

(Das Vorzeichen in der Graphgleichung ist wie in Lemma Q eine feste Achsenwahl.) (H) ist Q^{rs}_l Q^{st}_l=Q^{rt}_l. Aus (MR) folgt die Spreizbedingung für jedes Q^{rs}.

Wechsle nun i,k zu i,j, für j,l verschieden und außerhalb {i,k}. Bezeichne neu normalisierte Größen mit Strich, setze E_l=(σ_j−σ_i)⁻¹(σ_l−σ_i). Dann

    R'^r_l = R^r_l − R^r_j E_l.

Durch Einsetzen folgt für jede Zählerfamilie r≠s

    Q'^{rs}_l
      = Q^{rs}_l + (Q^{rs}_l−Q^{rs}_j) W^s_{jl},
    W^s_{jl} = R^s_j E_l (R'^s_l)^(−1).

Also gilt die zusätzliche gemeinsame Gleichung

    (Q^{rs}_l−Q^{rs}_j)^(−1)(Q'^{rs}_l−Q^{rs}_l)
      = (Q^{ts}_l−Q^{ts}_j)^(−1)(Q'^{ts}_l−Q^{ts}_l)   (W)

für die beiden Zähler r,t zur selben Nennerfamilie s. Alle verwendeten Differenzen sind invertierbar. Auch W^s_{jl} und I+W^s_{jl}=R^s_l(R'^s_l)⁻¹ sind invertierbar. Insbesondere sind Q'^{rs}_l−Q^{rs}_l und Q'^{rs}_l−Q^{rs}_j invertierbar.

Die Gleichung ist ein kleiner Test zwischen vier verschiedenen Quotienten und benötigt keine Klassifikation der Ebenen. Aus einer der Ankerwechselkarten ergibt sich die entsprechende Karte für die zweite Familie. Das ist die „Kopplung zwischen verschiedenen Paaren“ zusätzlich zur (H)-Multiplikativität innerhalb derselben Ankerwahl. (W) ist direkt aus dem gemeinsamen (1) abgeleitet, nicht als neues unabhängiges hinreichendes Axiom ausgegeben.

## 2. (E) als gemeinsamer Lochmatrixwert und linearisierter Test

### 2.1 Die vier Kandidaten am ursprünglichen Dreierschnitt

[H/Ü] Im festen N_r schreibe einen Kandidaten für den dünnen Raum über der verborgenen x=0-Komponente in Z als

    D_x^r(L) = {(x,y,t_r): x=t_r L}.

Nach Lemma D muss ein dünner 2h-Raum genau eine der beiden h-dimensionalen Lochkomponenten des gemeinsamen Z enthalten. Sein Schnitt mit Z hat Dimension h und die t_r-Projektion ist surjektiv. Darum ist über x=0 die obige Graphform exakt, und über y=0 entsprechend D_y^r(L)={y=t_r L}. In anderen Farben bleiben t=0.

D_x^r(L) ist dünn genau dann, wenn für alle i≠j∈J

    det(L−U^r_ij) ≠ 0,                                (3x)

weil eine Nichtnulllösung t_r die zwei sichtbaren Nullungen und den neuen Kandidaten vereinen würde. Paar aus t_r=0 und einer sichtbaren Koordinate ist ohnehin komplementär. Entsprechend gilt (3y) mit V. Wegen eindeutiger Bruck-Ergänzung der Defizienz-2-Spreizung ist (3x) äquivalent dazu, dass L **in jedem** x-Stern zu den zwei fehlenden Matrizen gehört. Tatsächlich: jede neue endlich gechartete Matrix, die zu allen q−2 sichtbaren Matrizen komplementär ist, liefert einen Defizienz-1-Teilspread (plus Ferngerade), dessen eindeutige Ergänzung auch eine Ergänzung des ursprünglichen Teilspreads ist. Also ist sie eine der beiden ursprünglichen Lochmatrizen. Die Richtung (3y) funktioniert gleich.

Insbesondere muss man nur an **einem** sichtbaren i₀ genau zwei x-Lochmatrizen und zwei y-Lochmatrizen wählen. Das sind exakt die vier Kandidaten von Lemma D / Nachtrag 379 §5.2, nun bezogen auf den *gleichen* Dreierschnitt T über alle drei Familien.

Die beiden fehlenden Matrixpaare eines fixen i sind nicht unabhängig:

    Löcher_y(i) = C^r_i + Löcher_x(i)·σ_i.              (LY)

Dies folgt aus der bijektiven Transformation (2), welche den ganzen Satz endlicher Matrizen und deren Komplementarität erhält.

### 2.2 Satz L: der lineare Ergänzungstest

[H] Sei h=2 und p ungerade. Für eine Familie und eine Achse (U oder V) bezeichne S_i die Summe der beiden fehlenden Matrizen, und für w≠0 einen gemeinsamen **Spalten**kovektor

    P_i(w)=−Σ_{j≠i}(U_ij w)(U_ij w)^t.

(Im y-Fall V statt U.) Die Formeln kommen aus den vollen Spreizungswerten, wie in (8) von Nachtrag 379. Für ein gemeinsames fehlendes L muss genau gelten

    (Lw)(Lw)^t+((S_i−L)w)((S_i−L)w)^t = P_i(w).       (5)

Für w=e₁,e₂,e₁+e₂ charakterisiert (5) bereits ungeordnet das jeweilige Lochpaar: Der Differenzvektor (2L−S_i)w hat dieselbe äußere Quadratmatrix wie der wirkliche Lochdifferenzvektor. Die beiden Spalten der wirklichen Differenz sind unabhängig, weil die zwei fehlenden Matrizen komplementär sind. Die ersten beiden w bestimmen sie je bis auf Vorzeichen, das dritte bestimmt die relative Wahl.

Subtrahiere (5) am Referenzindex o. Die Quadrate in L fallen heraus. Mit Sym(d,x)=dx^t+xd^t ergibt sich das lineare System

    Sym((S_i−S_o)w,Lw)
      = (S_iw)(S_iw)^t − (S_ow)(S_ow)^t − (P_i(w)−P_o(w)).     (LL)

Es hat nur vier Unbekannte, die Einträge von L. Prüfe das System für alle i und die drei w, dann (5) nur noch am Referenzindex. Das ist ein exakter E-Test, ohne große Lochlisten und ohne unabhängige Wahl je Stern.

**Dichotomie:** Sobald S_i−S_o≠0 für einen Index, hat die linke Seite von (LL) schon bei diesem Paar Rang 4. Denn zwei der drei Projektivrichtungen w liegen nicht im Kern der Differenz, sie sind unabhängig; für d≠0 ist x↦Sym(d,x) injektiv (in einer Basis d=e₁ folgt aus 2x₁=x₂=0 sofort x=0). Sind alle S_i gleich, hat das System Rang 0. Bei Konsistenz wären alle Lochpaare identisch und beide Kandidaten würden ergänzen; nach Lemma U für eine wirkliche q-Fastebene ungerader Ordnung ist das unmöglich. Im konsistenten Rang-4-Fall bleibt der einzige Kandidat für den quadratischen Basistest. Im inkonsistenten Fall genügen maximal fünf Zeilen als lineares Inkonsistenzzeugnis.

Das ist auch rechnerisch ein kleiner Filter: Der gemeinsame L-Kandidat, falls vorhanden, ist durch **zwei Sterne** eindeutig bestimmt, sofern deren Fehlersummen verschieden sind. Die Frage ist nun, ob aus (G)/(CT)/(W) mindestens einer der sechs Achsentests (2 je r) erfolgreich sein muss. Das ist mir nicht gelungen. Insbesondere geben (G) und (W) keine unmittelbar sichtbare Ranggleichheit für die rechte Seite in (LL); die Quadrate von Pfadmatrizen in P_i sind nicht bloß lineare Transporte.

## 3. Neue strukturelle Konsequenzen für misslungene Kandidaten

Hier werden keine Körper- oder Ebenentypannahmen gemacht. Wir behandeln einen festen Achsentyp (z. B. x) gleichzeitig für die drei Familien. Der y-Fall ist durch gemeinsamen Achsentausch identisch.

### 3.1 Satz P: partielle Defekte kommen in großen Blöcken

[H] Fixiere eine Matrix L (nicht notwendig einen guten Kandidaten) für eine Familie r. Ein Stern i ist gut, wenn L dort eine der zwei fehlenden Matrizen ist. Ein exakter Defekt ist ein Stern i, an dem L=U^r_ij für ein j; diese Kante ij ist eindeutig und symmetrisch. Ein partieller Defekt ist ein Stern i, an dem L weder sichtbar noch fehlend ist. Für eine Kovektorrichtung [w] ist die Defektkante ij definiert durch

    (U^r_ij−L) w=0.                                   (D_w)

Für jedes feste w bilden diese Kanten ein Matching. Denn die q vollständigen endlichen Spreizmatrizen werten bijektiv auf Fₚ² aus. Ein guter Stern hat keine solche Kante, ein exakter Defektstern genau eine Kante, die für alle w dieselbe ist; diese exakten Kanten sind voneinander disjunkt.

Bei einem partiellen Defektstern kann Lw an höchstens zwei Projektivrichtungen einen der fehlenden Werte annehmen, da L−M und L−N zwei nichtnullige Matrizen mit jeweils höchstens eindimensionalem Kern sind. Also ist er an wenigstens p−1 der p+1 Projektivrichtungen über eine sichtbare Kante getroffen. Keine dieser Kanten kann zu einem guten oder exakten Stern führen. Jede Kante hier ist eine Rang-1-Differenz und kann nur eine Projektivrichtung bedienen. Folglich hat der Graph auf den partiellen Defektsternen Mindestgrad p−1; ist er nichtleer, umfasst er mindestens p Sterne. Dies ergibt die Dichotomie:

- Entweder alle Defekte sind die Endpunkte einer gewöhnlichen exakten Paarung,
- oder zusätzlich existiert ein großer partieller Defektblock von mindestens p Sternen.

Dies schärft die Aussage „irgendwann scheitert einer der vier Kandidaten“ zu einem gerichteten Kopplungsproblem, unabhängig vom Typ der Translationsebene. Die Zahl q−1 der sichtbaren Sterne ist gerade; jede über w projizierte Defektmenge ist wegen Matching ebenfalls gerade. Die beiden aus der vorherigen Arbeit vorhandenen Lochgraphen (q−2 Sterne mit zwei fixierten Ankern) sind anders normiert; die neue Paritätsaussage betrifft diese Darstellung am gemeinsamen Z.

### 3.2 Satz M: gemeinsamer Defektpreis der gemischten Familien

[H] Wähle zwei verschiedene Familien r,s und einen Kandidaten L_r,L_s am selben Achsentyp; auch hier müssen diese keine guten Kandidaten sein. Schreibe

    α^r_j = C^r_j+L_r σ_j,
    α^s_j = C^s_j+L_s σ_j.

Die Vier-Block-Spalten (I,σ_j,α^r_j,α^s_j)^t sind auf je vier j gemeinsam unabhängig (MR, k=2; die Verschiebung der Koeffizienten ist eine invertierbare Blockzeilenoperation).

Setze für jede Kante ij

    K_ij = ker(U^r_ij−L_r) ∩ ker(U^s_ij−L_s) ⊆ Fₚ².

Eine gemeinsame Defektkante heißt K_ij≠0. Für w∈K_ij, w≠0, setze v=(σ_j−σ_i)⁻¹w. Dann bildet dieselbe Differenz der Vier-Block-Spalten auf den gemeinsamen Vektor ab:

    (H_j−H_i)v = (0,w,0,0)^t,
    H_j=(I,σ_j,α^r_j,α^s_j)^t.                        (6)

Das folgt aus α_j−α_i=(L−U_ij)(σ_j−σ_i).

**(M1)** Für verschiedene Kanten ij und kl gilt K_ij∩K_kl=0. Denn bei gemeinsamem w ergäbe (6) eine Nichtnullrelation in den höchstens vier beteiligten Blockspalten (bei voneinander verschiedenen Kanten gibt es Endpunkte mit nicht gestrichenem Koeffizienten). Also ist für jede Projektivrichtung w höchstens eine Kante gleichzeitig in beiden Familien defekt. Insbesondere wirken zwei exakte Defektpaarungen für zwei Familien nur auf höchstens einer gemeinsamen Kante. Wenn diese existiert (K_ij=Fₚ²), gibt es überhaupt keine weitere gemeinsame Defektkante.

**(M2)** Der gemeinsame Defektgraph (ohne Richtungsmarkierung) hat Komponenten von Größe höchstens drei. Sonst existiert in einer Komponente ein Wald aus drei Kanten auf vier Punkten (ein Baum auf vier Punkten). Wähle je Kante einen Nichtnullvektor w_e in K_e; drei Vektoren in Fₚ² sind abhängig. Die entsprechenden Kombinationen (6) liefern eine Nichtnullrelation auf den vier Blockspalten: In dem von den Nichtnullkoeffizienten getragenen Wald gibt es ein Blatt, dessen einziger Koeffizient v_e≠0 nicht wegfällt. Widerspruch zur gemischten Rangbedingung. Dies ist eine echte Einschränkung jenseits der zwei unabhängigen Matchingtests.

**(M3)** Seien B_r,B_s die Mengen *partieller* Defektsterne der beiden Kandidaten. Mit a=|B_r|, b=|B_s|, t=|B_r∩B_s| gilt bei t>0

    t ≤ a+b−2p+3.                                     (7)

Für jeden gemeinsamen Knoten sind in der Schnittmenge mindestens (p−1)−(a−t) Nachbarn in der r-Familie, entsprechend (p−1)−(b−t) in der s-Familie. Da es t−1 andere Knoten gibt, gibt es mindestens 2p−1−a−b+t gemeinsame Nachbarn; nach (M2) höchstens 2. Das ergibt (7).

**Konsequenz:** Zwei minimale partielle Defektblöcke der Größe p aus verschiedenen Familien teilen höchstens drei Sterne. Das erlaubt keine großen gleichlaufenden, fast minimalen partiellen Fehlerblöcke. Für ein festes w bilden bei drei Kandidaten alle Kanten, die in mindestens zwei Farben gleichzeitig defekt sind, ein Matching aus höchstens drei Kanten (je zwei Farben mindestens eine gemeinsame Farbe; M1). Bei den zwei Kandidaten je Farbe gibt es damit höchstens vier gemeinsame Kanten pro Familienpaar und w.

Diese Schranke ist stärker als die bloße Parität des Lochgraphen, aber sie erzwingt nicht von selbst, dass ein einzelner Kandidat überhaupt keine Defektkanten hat. Disjunkte oder stark verteilte Defektpaarungen bleiben möglich. Wir haben noch keinen Widerspruch aus (MR) k=3 an derartigen verteilten Konfigurationen.

### 3.3 Kleiner Zeuge einer *nicht* ergänzbaren Fastebene

[H] Wenn alle drei Fastebenen an T nicht ergänzbar wären, so kann man das im echten Lochregister mit einem festen gemeinsamen sichtbaren i₀ und höchstens zwölf weiteren Sternen bezeugen: Es gibt vier Kandidaten pro Familie, für jeden genügt ein Stern, dessen Lochpaar ihn nicht enthält. Wegen der eindeutigen Defizienz-2-Ergänzung gibt es dort sogar mindestens eine kollidierende sichtbare Matrix. Also genügen zwölf reale Kanten (jeweils eine pro Kandidat), maximal 25 sichtbare Indizes inklusive i₀, als Zeugnis der drei Nichtergänzbarkeiten *wenn* die Lochpaare am Ansatz tatsächlich die vollständigen Lochpaare sind. (LL) liefert daneben kleine lineare Inkonsistenzzeugnisse.

Das ist eine mögliche endliche lokale Schablone für die nächste Stufe. Die Gegenprobe in §5 zeigt aber, warum ein bloßer Rangtest auf den Zeugnisindizes mit nur lokal gültigen Lochmatrizen nicht reicht. Die zwei echten Löcher müssen global als fehlend ausgewiesen werden.

## 4. Lochgraphen und erweiterter Transport

[H/Ü] Der Lochgraph in Nachtrag 379 §5.2 betrachtet innerhalb einer Fastebene zwei zusätzliche Anker a',b', also q−2 verbleibende Sternindizes, q−1 Nichtnullfarben. Eine Erweiterung verlangt für jeden Kovektor ein System verschiedener Endpunkte in diesem Graphen: genau eine Baumkomponente und sonst unizyklische Komponenten. Das ist notwendig, aber pro Kovektor **getrennt** zu wählen ist schon schwächer als eine gemeinsame Matrixwahl (dieselben Bits für alle Kovektoren).

Noch stärker: Auch bei einer Auswahl Q_{i,*} aus jedem Lochpaar, deren Differenzen paarweise invertierbar sind und die somit *alle* kovektoriellen Matchings gleichzeitig erfüllt, muss die neu hinzugefügte Sternkante den **erweiterten Transport** erfüllen. Rekonstruiere A_*,B_* aus zwei Basisindizes nach Satz T in Nachtrag 379, mit Q_{i,*} statt eines alten sichtbaren Index. Alle weiteren Q_{j,*} müssen genau den daraus vorhergesagten entsprechen. Das ist äquivalent zur dünnen Ergänzung aus dem Vier-Kandidaten-Test.

[N] Ein scharfes kleines Hindernis gegen Verwechslung dieser Stufen: Im echten lokalen inversen Kegelschnittmodell A_j=t_j,B_j=t_j⁻¹ für t_j∈F_q*\{1}, Q_{ij}=t_i t_j. Löcher im i-Stern sind {t_i,t_i²}. Wähle zunächst Q_{i,*}=t_i an allen i; dies ist die tatsächliche Erweiterung. Wähle alternativ an der Stelle t_i=−1 den Wert 1, sonst wiederum t_i. Auch die alternative Wahl hat paarweise invertierbare Differenzen und liefert daher gleichzeitig sämtliche Lochgraph-Matchings. Sie ist aber nicht die tatsächliche Ergänzung: Die aus zwei anderen Ankern rekonstruierte neue Matrix sagt an dieser Stelle −1 voraus, nicht 1. Der erweiterte Transport scheitert. Dies gilt bei p=5 und 7 und wird mit dem wirklichen Matrixverfahren nachgerechnet.

Daher: Selbst wenn man aus den gemischten Bedingungen G/W zeigen könnte, dass jeder alte Lochgraph eine Baumkomponente + unizyklische Komponenten hat, bliebe zunächst die Synchronisationsfrage der Bits über die Kovektoren und der erweiterte Transport. Der vorliegende Gegenzeuge widerlegt nicht die mögliche Existenz *einer* passenden Auswahl, er widerlegt nur die voreilige Gleichsetzung einer injektiven Lochwahl mit einer wirklichen Ergänzung.

## 5. Kleine Tests bei p=5,7

[N] `check.py` verwendet Fₚ²-Arithmetik mit θ²=2 bzw. 3 und literal blockweise Fₚ-Gauß-Elimination. Eingänge werden konstruiert, keine André-Register, kein Katalog. Tests:

| Probe | p=5 | p=7 |
|---|---:|---:|
| Zwei echte Familien auf q−1 sichtbaren Parametern, plus dritte skalierte Dublette | 1518 gemeinsame CT-Vergleiche, 924 Pivotidentitäten für die zwei echten Familien | 6486, 4140 |
| Gemischte 4×4-Ränge: echte Paarung besteht, Dublette fällt | je 1000 Stichproben | je 1000 |
| (LL): korrekter Achsenkandidat bei den echten Familien, falsche Achse inkonsistent (4,5) | ja | ja |
| Teildefekt-Gegenproben mit 8 Nichtkörpermatrizen | ≥24 partielle Sterne, min Grad 4 | ≥48, min Grad 6 |
| Gemeinsamer Defektgraph bei 8 nichtskalaren Kandidatenpaaren | max 4 Kanten, 3 Knoten je Komponente, Grad 2 | max 7 Kanten, 3 Knoten je Komponente, Grad 2 |
| RS q+1, 3 gemeinsame Familien, CT/Pivot | 1386 / 2520 | 6210 / 11880 |
| RS q+1: literal gemischte Ränge k=1/2/3 | 1500/1500/500 | 1500/1500/500 |
| RS q mit **scheinbaren** Zweier-Lochpaaren statt wirklicher Vierer-Löcher: alle zwölf Kandidaten negativ; vollständige gemischte Rangtests auf den Zeugnisindizes | 11 Indizes, 495/990/462 Tests | 13 Indizes, 858/2145/1287 Tests |
| Produkt/Einzelspreizungs-Mutant auf drei Zeilen: kein einziges fehlendes Produktdreieck; G scheitert | 56/1540 Tripel | 247/15180 Tripel |
| Volle Stern- und Matchingrelaxation: sechs disjunkte Defektpaarungen | je 11 Kanten | je 23 Kanten |
| Wirklicher alter Lochgraph (inverses Modell), zwei globale injektive Wahlen | (8,7),(16,16); TH nur für eine Wahl | (16,15),(32,32); TH nur für eine Wahl |

### 5.1 Was die Gegenproben genau bedeuten

1. **Echte fast volle Fastebenen:** σ=s∈F_q*, C^a=s², C^b=s⁻¹, C^c=2s². Die ersten zwei Familien bilden zusammen eine echte MDS-Normalform der Dimension 4 und Länge q+1 (Multiplikation mit s gibt Grad-≤3-Polynome). Alle drei Einzel-Fastebenen und die gemeinsame CT halten; die dritte teilt jedoch den Quadratikpfad mit der ersten, daher scheitern die gemischten Ränge für a,c. (E) der echten Familien tritt, wie erwartet, über verschiedene alte Achsen ein. Die falsche Achse liefert im linearen Test Rang (4,5). Echte falsche Achsenkandidaten im Quadrat-/Inversmodell haben je (q−3)/2 exakte Defektpaare, also 11 bzw. 23. Gemeinsame exakte Defektkanten der zwei Familien sind höchstens eine, bestätigt einschließlich aller Projektivrichtungen. Diese Probe zeigt nicht, dass die CT-Identität unnütz ist, sondern dass die gemischten Ränge darüber hinaus unerlässlich sind.

2. **Vollständig gemeinsame positive Kontrolle in verkürzter Länge:** RS-Dimension 5, T={0,1,∞}. Nach Wahl der Abschnitte 1−s, s, s⁴−s sowie des Z-Teils s(s−1)(−y+xs) sind die drei Pfade
   C⁰=−1/s, C¹=1/(s−1), C^∞=s²+s+1. Die Normalform erfüllt alle gemischten Ränge aus der Vandermonde-Eigenschaft. Der tatsächliche Test nimmt q+1 statt q+2 Spalten; daher sind hier drei statt zwei Lochmatrizen je Stern vorhanden. Die Transportgleichungen gelten unabhängig davon und sind direkt bestätigt.

3. **Lokale Fake-Löcher mit allen gemischten Rängen:** Lösche im letzten Modell eine weitere sichtbare Koordinate s=2 (Länge q). In jedem Ansatzstern bleiben vier echte Löcher. Wähle daraus zwei, welche keine der tatsächlich über die betreffende Achse ergänzenden Kandidaten enthalten; die y-Wahl wird mittels (LY) aus derselben x-Wahl berechnet. Beide künstlichen Zweierpaare sind innerhalb des Ansatzsterns mit den sichtbaren Matrizen komplementär. Alle zwölf scheinbaren Kandidaten scheitern an wirklichen sichtbaren Paaren. Die vollständig überprüften 11 bzw. 13 Zeugnisindizes erfüllen *sämtliche* gemischten Rangtests. Das ist eine Gegenprobe zu einem rein **lokalen** Nichtergänzbarkeitszeugnis ohne globales Ausfüllen des Spreizregisters; keine q-Fastebene mit echten Defizienz-2-Löchern.

4. **Drei volle Paarregister ohne Produktdreieck:** In der zyklischen Exponentengruppe F_q* der Ordnung n=q−1 konstruiere n−2 Paare (x,y) mit verschiedenen x, y, x+y. Die drei Quotienten sind Multiplikationen mit g^x,g^y,g^{x+y}; sie erfüllen (H), ihre drei Spreizmengen ergänzen sich exakt um zwei Graphen (Momententest), und sogar der Wilson-Determinantenproduktschatten stimmt. Die drei fehlenden Paare besitzen aber kein Produktdreieck:
   - p=5, mod 24: {21,22}, {12,23}, {19,23};
   - p=7, mod 48: {28,46}, {16,23}, {9,32}.
   Kein erster + zweiter Exponent liegt in der dritten Menge (auch auf Nichtnullkovektoren keine Lochdreiecke). Die literal 6×6-G-Tripel fallen in den angegebenen Zahlen. Dies ist **kein** echtes gemeinsames N, sondern zeigt exakt, weshalb allein (H), die vollständigen Paarregister und Lemma DT keinen Ergänzungskandidaten erzwingen. Es braucht gemischte höhere Minoren / Pivottransporte.

5. **Matching-only-Mutant:** Auf q−1 geraden sichtbaren Indizes nehme eine 1-Faktorisierung des vollständigen Graphen. Wähle für drei Familien sechs verschiedene Faktorfarben (zwei je Familie) und färbe die zwei an einem gemeinsamen o gelegenen Kanten in die zwei bislang freien Farben um. Die q Farben werden durch die q Matrizen eines regulären endlichen Spreizsatzes repräsentiert. Jeder lokale Stern hat exakt q−2 gültige Graphmatrizen und zwei vollständig rekonstruierbare Löcher. Die sechs am Ansatz fehlenden Matrizen sind jeweils an q−3 anderen Vertizes defekt, ausschließlich entlang disjunkter exakter Paarungen. Die gemeinsamen projizierten Defektgraphen sind leer, somit gelten selbst die Matching-Bedingungen von Satz M für diese sechs Kandidaten. Dennoch gibt es keinen gemeinsamen konstanten x-Kandidaten. Der Test findet in **jeder** dieser drei symmetrischen Kantenmatrizen eine Verletzung von (TH). Das ist eine genaue Grenze der Matching-Relaxierung, nicht eines echten N.

6. **Alter Lochgraph, echtes Modell:** §4 liefert zwei gleichzeitig über alle Kovektoren injektive Lochwahlen. Die eine hat wirkliche TH, die andere verletzt die erweiterte TH. Damit wird ein **globaler** Matchingtest (nicht nur Einzelkovektoren) als alleiniges Zertifikat zu (E) widerlegt.

[N] Alle Zahlen in `ref.txt`. Ein gezielter kurzer heuristischer Versuch, die bloßen Paarrahmen auf fünf Zeilen zu erweitern, ergab keinen belastbaren neuen Zeugen; daraus wird keinerlei Nichtexistenz behauptet. Die reproduzierbaren obigen Zeugen sind die einzigen verwendeten Rechnungen. Keine große Aufzählung.

## 6. Was an (E) konkret noch fehlt

[H] Die folgenden Dinge reichen jeweils nicht als *alleiniges* Beweisglied: separate lokale Holonomie, gemeinsame CT ohne gemischte Ränge, vollständige Paarspreizungen samt Multiplikativität und Determinantenschatten, ein über jeden Kovektor gültiger Lochgraph, oder Konfliktzeugnisse auf wenigen sichtbaren Indizes ohne vollständige Lochpaare.

Die vollständige neue Formulierung ist:

- gemeinsamer Nenner σ, gemeinsame CT, und alle (MR) für k≤3;
- aus jedem Stern echte Lochpaare (8), gekoppelte Achsen (LY);
- zu zeigen: mindestens eines der sechs Systeme (LL) ist konsistent und sein nach Lemma U eindeutiger Kandidat erfüllt den quadratischen Basistest.

Die Matrixdimension dieses Tests ist unabhängig vom q. Bei einem misslungenen System gibt Satz P entweder eine exakte Fehlerpaarung oder einen mindestens p-elementigen partiellen Fehlerblock. Satz M begrenzt die Gleichzeitigkeit solcher Fehlerblöcke über die Familien. Das ist ein spezifisches neues Hindernis, an dem sich die drei Familien tatsächlich *begegnen*, statt nur drei unabhängige (PE)-Probleme zu lösen.

[V] Ein möglicher nächster strukturtheoretischer Schritt wäre, aus den **gemeinsamen** Σ-/Pfadgleichungen (MR) und (W) zu erzwingen, dass zwei fehlgeschlagene Kandidaten mehr als eine gemeinsame Defektkante in derselben Kovektorrichtung haben (oder dass ihre partiellen Defektblöcke fast minimal sind und zu stark überlappen). Dann führt Satz M unmittelbar zum Widerspruch. Derzeit erzwingt keine unserer Gleichungen eine solche Überlappung. Das reine Matchingmodell in Probe 5 zeigt genau, dass man sie nicht aus Grad- und Paritätsbilanzen allein bekommt.

[V] Alternativ könnte man die Inkonsistenzzeugen der sechs linearen Systeme (LL) polarisiert koppeln: linke Koeffizienten sind linear in den gemeinsamen Pfaden, rechte Seiten bestehen aus quadratischen Momenten. Hier ist gezielt eine *gemischte* Quadrikidentität aus (MR) k=2,3 nötig; eine reine Determinantenprodukt-Identität ist nach Probe 4 zu schwach. Keine dieser Ideen ist bisher zu einer Herleitung ausgereift.

**Abbruch:** Keine Erzwingung (E) erreicht. Kein unbedingter Gegenbeweis zu (E), und kein neuer MDS-Ausschluss. Stärkste neue Ergebnisse sind (CT)/(W), der exakte klein-dimensionale Test (LL) und der gemeinsame Defektpreis (M). Sieben kleine positive/negative Kontrollen in p=5,7 belegen die Unterscheidung zwischen tatsächlicher und nur scheinbarer Kopplung; sie ersetzen den fehlenden allgemeinen Schluss nicht.

## 7. Reproduktion

ZIP enthält `check.py`, POSIX-`run.sh`, `ref.txt` ohne Zeitangaben und SHA256SUMS. `PYTHONSAFEPATH=1 sh run.sh` setzt den Pfad ohnehin selbst, regeneriert die Referenz und vergleicht byteweise. Vollständiger Lauf mit gesetztem PYTHONSAFEPATH: 2,69 Sekunden, Rückgabecode 0, Referenz byteidentisch. Python 3 Standardbibliothek, kein Netzwerk, kein Katalog. Repo-Stand wie oben. Alle neuen Rechnungen und Herleitungen sind als N bzw. H kenntlich; eine externe Prioritätsprüfung ist nicht Gegenstand dieses Auftrags.
