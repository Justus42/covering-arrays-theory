# Stärke 5, q = 49: Körperblock aus MR – exakte Grenze und Gegenmodelle

**Ergebnis zuerst.** Die Schwelle des vorgegebenen Auftrags ist durch den Scholze-Piloten zu korrigieren: **26**, nicht 36, Komponenten einer gemeinsamen Körperstruktur in einer der 49er-Fastebenen genügen. Die unbedingte Erzwingung gelingt mir noch nicht. Allerdings kann man jetzt drei naheliegende Abkürzungen präzise ausschließen. Insbesondere gibt es bei p=7 ein *echtes*, additives Stärke-5-System mit 29 Spalten, in dem alle drei tatsächlichen 27er-Fastebenen bezüglich **jeder** Körperstruktur höchstens **sechs** gute Komponenten haben. Es erfüllt CT und MR aller Ordnungen für alle seine Indizes; es ist nur nicht lang genug für den Zielcode. Das erklärt, warum eine längenunabhängige Starrheitsfolgerung aus MR nicht greift.

**Wesentliche Korrektur des Gegenmodellauftrags:** Volle 48 sichtbare Indizes, CT und sämtliche MR(k=1,2,3) an allen Referenzen sind aufgrund Satz G bereits *genau der vollständige hypothetische 51er-Code*. Ein Gegenmodell mit diesen Eingängen und kleinen K-Blöcken wäre also nicht bloß ein lokales Gegenmodell, sondern ein Gegenbeispiel zur additiven MDS-Vermutung. Keine weitere Information außerhalb des festen Dreierschnitts fehlt logisch. Was fehlt, ist ein geometrisches Argument aus der gleichzeitigen vollständigen Kopplung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Korrekte Zielschwelle 26; voller MR-Auftrag ↔ kompletter Code | Ü/H | nach Körperabstiegspilot, Satz G Nr. 452 |
| Satz R0: CT aller Transporte am Referenzanker und **jedes** MR(k≤3) mit diesem festen gewöhnlichen Referenzanker sind mit beliebiger Basis-Spreizung erfüllbar | H/N | volle 48 sichtbare Indizes bei p=7 (p=5 Kontrolle); nicht alle MR ohne Referenzanker |
| Echte 50er-Stärke-4-Paarbasis; drei volle MR1 und zwei der drei vollen MR2-Paarfamilien möglich, drittes Paar/MR3 scheitern exakt | H/N | q=49, p=5 Kontrolle; reguläre Basis |
| Echte additive MR-Systeme mit 25 Spalten (Twist), drei 23er-Fastebenen je max K-Block 10 | H/N | p=7, vollständige kurze Liste; **keine** Aussage bei n=51 |
| Echte 29-Spalten-Systeme (Hermite), drei 27er-Fastebenen je max K-Block **6** | Ü/H/N | p=7, vollständige kurze Liste; für die Konstruktion P.-S. 2026 verwandte bekannte Quelle; analytische Schranke §4.3 |
| Satz HL: exakter letzter Lift = projektive Gerade im guten Skalarraum; bereits ein regulärer 2er-Quotient der Paarbasis verhindert jede Skalarerweiterung | H/Ü | alle Typen, volle Paarbasis |
| Satz M2-L: 19 600 gekoppelte quadratische Lochmoment-Formen und linearer Test der zweiten Zeile | H | q=49, gegeben echte Stärke-4-Paarbasis, keine Typannahme |
| **Gegenmodell M2-I:** Für *jede* echte Paarbasis bei p=7 existiert eine zweidimensionale falsche Liftfamilie, die alle ersten und zweiten Lochmomente inklusive komplementärer Lochmatrizen in allen 19 600 Schnitten erfüllt | H/N | exaktes Relaxierungsgegenmodell bei voller Länge; dritte Momente und MR scheitern |
| Volle 51er-Körperdichte-Erzwingung / Gegenbeispiel mit sämtlichen MR | offen (V) | genaue Restfrage §7 |

Lesestand: Merge [#923](https://github.com/Justus42/covering-arrays-theory/pull/923) auf main, [cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119](https://github.com/Justus42/covering-arrays-theory/commit/cdc3fe9d1b03b0ab53f47a2e1625f100bd37e119), 31.12.2026 13:02:38 UTC. Ausschließlich gelesen. Grundlage: Nr. 452–454, 458, STAERKE5_ADDITIV49_KETTE_DOT.md, STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md, STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md sowie der gerade gelieferte eigene Bericht STAERKE5_KOERPERABSTIEG_DOT.md (Korollar 26, J5, noch ohne Gegenlese). Keine homogenen DL-Tests von Opus gedoppelt; keine Ebenen- oder Kappenregister. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet/offen. Keine Lean-Ausführung, keine unabhängige Gegenlese der neuen Aussagen.

## 1. Eine logische und quantitative Präzisierung

[Ü/H] Fixiere T={a,b,c}. In der Normalform von Satz G stehen für die q−1=48 sichtbaren Spalten j Matrizen σ_j und C^r_j∈M₂(F₇), r=a,b,c. Die Nullbedingung in gemeinsamen Koordinaten lautet

    y = x σ_j + Σ_r t_r C^r_j.

Die drei T-Spalten sind t_r. Die σ_j sind invertierbar und haben invertierbare Differenzen. Schreibe

    U^r_ij = (C_i^r−C_j^r)(σ_j−σ_i)^(-1).

Für R⊂T, |R|=k, und k+2 verschiedene sichtbare Indizes i,j₀,…,j_k lautet MR:

    [ U^r_i,j_l − U^r_i,j₀ ]_{r∈R, l=1,…,k}

invertierbar als 2k×2k-Matrix. Die Identität CT ergibt sich für diese Definition algebraisch immer, *sofern* die betreffenden Umkehrmatrizen existieren.

Warum das die volle Bedingung ist: Eine mögliche Nichtnullrelation/Nullung auf fünf Spalten hat 3−k T-Nullen und k+2 sichtbare Nullen. Elimination von y über i, von x über j₀ ergibt genau MR. Der Fall k=0 ist die Spreizbedingung für σ. Umgekehrt schließen diese Bedingungen jede mögliche Nullung auf fünf Stellen aus. Das ist der schon gegengelesene Satz G (Nr. 452), nicht bloß ein in einer Richtung gültiges Kriterium. Insbesondere kann man jede andere Wahl des gewöhnlichen Bezugs i innerhalb derselben ausgewählten Menge nehmen: Es sind lediglich verschiedene Eliminationsschritte am selben Blockrang.

[H] Ein tatsächlicher 48er-Eingang mit vollständigem MR wäre damit ein (51,49⁵,47)_49-Code. Nach dem neuen Korollar 26 und N3 würde er in *jeder* Fastebene höchstens 25 gleichzeitig K-lineare Komponenten haben müssen. Die alternative Aufgabe, einen echten vollständigen lokalen Eingang mit b≤32 herzustellen, ist also (unter diesen bereits hergeleiteten Ausschlussbausteinen) gerade das Finden eines **ganzen** Gegenbeispiels. Das möchte ich nicht durch Umdeuten von „lokal“ scheinbar erfüllen.

**Suchraumabschätzung vor der Rechnung.** Selbst bei gegebener vollständiger Basis-Spreizung und fester Beschriftung σ bleiben für drei Folgen bis zu 3·48·4=576 F₇-Einträge; affine Normierungen sparen einige, nicht die Größenordnung. Die vollen MR-Tests bei n=48 sichtbaren Indizes, gezählt ohne redundante Referenzwahl, sind:

|k|Zahl der Tests|
|---:|---:|
|1|3 binom(48,3)=51 888|
|2|3 binom(48,4)=583 740|
|3|binom(48,5)=1 712 304|

Eine **einzelne** vollständige Belegung lässt sich also gut prüfen, die Suche über alle Belegungen nicht. Die folgenden Tests sind gezielte Konstruktionen, keine Durchforstung solcher 576-dimensionalen Räume.

## 2. Satz R0: MR an einer Referenz allein erzwingt keinerlei Spreizungstyp

[H] Sei p ungerade, K=Fₚ², q=p². In M₂(Fₚ) sei σ_j, j=0,…,q−2, eine beliebige Liste von q−1 invertierbaren Matrizen mit paarweise invertierbaren Differenzen (z. B. aus irgendeiner vollen markierten Spreizung mit zwei Achsen). Der gewöhnliche Index 0 ist fest.

Die übrigen q−2 Labels identifiziere beliebig mit K\{0,1}. Betrachtet als Multiplikationsmatrizen eines beliebig gewählten K seien

    D^a(t)= t,
    D^b(t)= 1/t,
    D^c(t)= 1/(t−1).

Definiere C_0^r=0 und

    C_j^r = −D^r(t_j)(σ_j−σ_0).                    (R0)

Dann gilt U^r_0j=D^r(t_j). Alle MR(k=1,2,3) mit i=0 sind erfüllt, **für jede ursprüngliche Spreizung**.

*Herleitung.* Für eine Auswahl R von k dieser rationalen Funktionen und k+1 Labelpunkte ist die Differenzenmatrix invertierbar genau dann, wenn die k+1 Wertefunktionen 1 und D^r auf diesen Punkten eine invertierbare Quadratmatrix ergeben. Eine nichtnullige lineare Relation über K wäre eine rationale Funktion mit diesen k+1 Nullstellen. Multipliziert man mit dem Produkt ihrer höchstens zwei ausgewählten endlichen Pole, erhält man ein Polynom vom Grad ≤k. Es ist nicht identisch null: die unterschiedlichen Pole und gegebenenfalls der lineare Term machen die Funktionen zusammen mit 1 unabhängig. Widerspruch. Der K-Rang ergibt den doppelten Fₚ-Rang. □

[H] Sogar **sämtliche CT-Transportidentitäten mit dem festen Basisindex 0** sind dabei definiert und korrekt. Aus (R0) ergibt sich

    (U^r_0j−U^r_ij)(σ_j−σ_0)
       = (U^r_0i−U^r_ij)(σ_i−σ_0).

Die Differenzen links/rechts sind invertierbar, denn beispielsweise

    U^r_0j−U^r_ij = (U^r_0i−U^r_0j)(σ_i−σ_0)(σ_j−σ_i)^(-1).

Also ergeben die rationalen Referenzdaten exakt denselben Differenzentransport in allen drei Familien. Die MR-Bedingungen mit einem anderen gewöhnlichen Anker i werden dadurch aber nicht erzwungen.

[N] Test in local.py mit der halbierten André/Dickson-Spreizung (nur als echte **beliebige** Beispielspreizung, kein DL-Typtest). Graf σ_j = Multiplikation mit a bzw. Multiplikation mit a nach Frobenius je nach quadratischem Charakter der Norm N(a). Paarweise invertierbare Differenzen unabhängig geprüft. Bei p=7:

- Alle 3 243 CT-Prüfungen (drei Farben, Paare abseits von 0) bestehen.
- Alle 3 243 / 48 645 / 178 365 MR1/2/3-Prüfungen mit Referenz 0 bestehen. Zusätzlich stichprobenartig direkte F₇-Blockränge statt bloßer Umrechnung des K-Rangs.
- Bei den 17 296 globalen MR1-Dreiermengen scheitern dagegen je Farbe 2 254 / 2 120 / 9 513. Erste explizite MR2-Gegenprobe ohne den Anker: Indizes (1,2,3,4), Farben (a,c), Rang 2 statt 4; MR3 bei (1,2,3,4,5), Rang 4 statt 6.

Das widerlegt eine Reduktion auf „CT vollständig + volle gemischte Ränge in einem Stern“ zur Erzwingung eines Typs der Grundspreizung. Es ist **kein** echtes globales DD-Modell der drei Familien, insbesondere tragen die daraus rekonstruierten Listen nicht automatisch Fastebenen. Benötigt werden die Ränge der Mengen, die den Referenzindex nicht enthalten. Die Aussage gilt unabhängig von der Wahl des Beispieltyps.

## 3. Zwei echte vollständige Familien, dritte falsch: eine weitere klare Grenze

[H] Für q=p² sei σ_t=t, t∈K*, als Multiplikationsmatrix. Wähle

    C_t^a=t²,    C_t^b=t^(-1),    C_t^c=t²+t.

Alle drei MR1-Familien sind vollständig zulässig. Die ersten beiden bilden eine echte additive, sogar K-lineare Stärke-4-Paarbasis auf q+1 Koordinaten einschließlich der beiden Achsen a,b: Die Spalten (1,t,t²,t^(-1)) sind nach Skalierung mit t genau die affine normale rationale Kurve (in anderer Koordinatenreihenfolge), a,b ihre fehlenden Punkte bei 0 und unendlich. Dieselbe Begründung gilt für b,c, da C^c−C^a=t einer Zeilenoperation entspricht. Für a,c sind hingegen die Differenzen der U-Matrizen gleich (U^c_ij=U^a_ij−I), sodass MR2 dort immer scheitert, ebenso MR3.

[N] p=7: MR1 vollständig; MR2 bei (a,b) und (b,c) je 194 580 gültige Viererwahlen, bei (a,c) alle 194 580 negativ. MR3 scheitert bei sämtlichen 1 712 304 Fünfermengen. p=5 als Gegenprobe ebenfalls. Dies ist ein konstruktiver Prüfstein gegen die irrtümliche Quotientenerweiterung einer einzelnen schon gelungenen Paarfamilie. Keine neue Behauptung über die reguläre Ebene (N3 erledigt diese längst).

## 4. Echte MR-Gegenmodelle in kürzerer Länge: geringe Körperdichte trotz aller Kopplungen

### 4.1 Ein 25-Spalten-Twist

[H/N] Auf K=F₄₉ nehme A={0}∪{t≠0 : N(t) Quadrat in F₇*}, Länge 25. Wähle η mit nichtquadratischer Norm und polynomielle Auswertung

    f(t) = c₀ + c₁ t + c₂ t² + c₃ t³ + c₄ t⁴ + η c₀^p t⁵.

Dies ist k-linear der Dimension 10. Hat ein Nichtnullpolynom fünf verschiedene Nullstellen aus A, dann kann 0 nicht darunter sein (c₀=0 würde den Grad auf ≤4 senken). Andernfalls wäre f=η c₀^p ∏(X−t_i), und aus dem konstanten Koeffizienten folgt nach Normbildung 1=N(η)∏N(t_i), unmöglich. Daher ein echtes additives MDS-System der Stärke 5.

Kürzung an zwei nichtnulligen Stellen s,t: dividiere durch (X−s)(X−t), die verbleibende Auswertungsmenge hat 23 Punkte. Das neue Polynom hat Form d₀+d₁X+d₂X²+ξd₀^p X³ mit ξ=η(st)^p. Die entsprechenden Hamming-Koordinaten werden nur durch nichtnullige Skalare umbenannt.

[N] twist.cpp prüft alle 53 130 Fünfertupel direkt im 10D-k-Raum. Bei T={1,2,3} sind alle drei 23er-Fastebenen vollständig DD (je 1 771 Dreiertupel); je alle 8 855 Viererrahmen geben **Maximalgröße 10** eines K-Blocks, über alle K-Strukturen. p=5: Länge 13, Maxima 7,6,6 bei den drei 11er-Fastebenen. Die kurze Liste ist eine echte MR-Realisierung, kein bloßes Chartprodukt.

[N] Ein eng begrenzter Verlängerungstest (extension.py): zusätzliche Koordinate c₄+u c₀+v c₀^p, u,v∈K. Bei vier alten nichtnulligen Wurzeln muss deren linearisierter Rest invertierbar sein; Bedingung N(1/∏t_i+u)≠N(v−ηΣt_i), bei 0 ist sie automatisch erfüllt. Bei p=7 alle 2 401 Kandidaten gegen 1 176 verschiedene Bedingungen, kein Treffer. Das ist **kein** Ausschluss anderer Verlängerungen.

### 4.2 Der deutlich bessere Hermite-Gegenzeuge mit 29 Spalten

[Ü/H] Die folgende Konstruktion entspricht der polynomiellen/osculierenden Familie von Pavese–Santonastaso, [arXiv:2602.23130v1, Definition 4.10 und Satz 4.11](https://arxiv.org/html/2602.23130v1#S4.SS3). Gelesen: Abschnitt 4.3 und die konkrete polynomielle Konstruktion. Wir benötigen für p=7 keine geometrische Größenvoraussetzung q≥hk−1 aus ihrer Darstellung, da der Rang direkt aus Hermite-Interpolation folgt:

Nimm Polynome f∈Fₚ[X] vom Grad <10. Für jede der (p²−p)/2 nichtreellen Konjugatklassen in K ein Paarwert f(α)∈K (ein Vertreter α aus {α,α^p}); für jedes t∈Fₚ das Wertepaar (f(t),f'(t)); bei ∞ die beiden höchsten Koeffizienten (f₈,f₉). Jede Nullung an einer endlichen Koordinate erzwingt Teilbarkeit durch ein anderes monisches Polynom vom Grad 2 (Minimalpolynom von α oder (X−t)²). Bei der Fernkoordinate ist der Grad ≤7. Fünf Nullungen sind daher für f≠0 unmöglich: fünf verschiedene Faktoren vom Grad 2 oder vier bei Grad≤7.

Länge n=(p²−p)/2+p+1: **29** bei p=7, 16 bei p=5. Für zwei zu nullende nichtreelle Koordinaten dividiere durch das Produkt ihrer beiden Minimalpolynome vom Grad 4. Es entsteht dieselbe Hermite-Familie für Polynome vom Grad <6, mit zwei Koordinaten weniger. Die verbleibenden Werte ändern sich nur um invertierbare Koordinatenabbildungen (bei Ableitungen eine Dreiecksmatrix mit Diagonale dem jeweiligen Produktwert, bei ∞ die entsprechende Dreiecksmatrix der oberen Koeffizienten).

[N] Wähle T als die ersten drei kanonisch aufgezählten nichtreellen Vertreter, bei p=7 in der Paarcodierung 7,8,9. Für den vollen Code wurden alle 118 755 Fünfertupel direkt geprüft. Bei allen drei 27er-Fastebenen sind je 2 925 Dreiertupel DD und die **maximale K-Blockgröße beträgt jeweils 6**. p=5: Länge 16, drei 14er-Fastebenen, Maximalgröße jeweils 5. 

Der Blocktest ist vollständig **in diesen konkreten kurzen Modellen**: Pro Fastebene alle binom(n−2,4) Viererrahmen (p=7: je 17 550). Drei Komponenten sind die Achsen, die vierte wird diagonal normiert. Jeder gemeinsame Körper muss dann von diag(J,J,J) mit einem irreduziblen quadratischen J∈M₂(Fₚ) erzeugt werden. Der Zentralisator eines nichtskalaren 2×2-Blocks ist genau kI+kA; nur bei irreduziblem charakteristischem Polynom kann dieser ein solcher Körper sein. Deshalb identifiziert jeder geeignete nichtskalare Block den einzigen möglichen Körper. Skalare Graphen passen zu allen. Es wird nicht über alle Körperbasen aufgezählt, sondern je Rahmen über diese endlich vielen Körperkennungen gezählt. Jeder Block von mindestens vier Komponenten enthält einen geprüften Rahmen. Dieser Test gibt damit ein exaktes Maximum, keine untere Schätzung aus einer Stichprobe.

[N] **Explizite gemeinsame Normalformen** befinden sich in short-models.json (shortchart.py rekonstruiert sie deterministisch). Bei p=7, Hermite: T=[7,8,9], 26 sichtbare Indizes. Zwei tatsächlich komplementäre versteckte Achsen wurden unter höchstens p⁴=2 401 Graphmatrizen gesucht (gefunden), sämtliche sichtbaren σ sind invertierbar mit invertierbaren Differenzen. Alle **900** CT-Prüfungen und alle **7 800 / 44 850 / 65 780** MR1/2/3-Prüfungen in dieser kurzen Liste sind direkt über F₇ gerechnet. Twist analog 22 sichtbare, 630 CT und 4 620 / 21 945 / 26 334 MR. Die Suche betrifft weder einen Ebenentypkatalog noch die unbekannte volle Länge.

**Wichtig:** 27 Komponenten pro Fastebene sind bereits größer als die neue Zielschwelle 26, aber der Block hat nur Größe 6. Korollar 26 setzt eine Fastebene aus q=49 Komponenten voraus; es sagt nicht, dass die kürzere 27er-Fastebene linear sein müsse. Gerade diese echte Kopplung zeigt, dass eine allein auf der Rangordnung oder Zahl der Familien beruhende Starrheitsfolgerung unmöglich ist. Der fehlende Eingang ist die nahezu *zweifache* Ausfüllung der endlichen Richtungen.

### 4.3 Warum sechs? Eine analytische Schranke für das Hermite-Modell

[H] Tatsächlich erklärt die Geometrie der **Rationalnormalkurve vom Grad 5** die kleine Körperdichte, ohne Viererrahmenrechnung. Dies ist eine eigene Hilfsaussage, nicht als Ergebnis von P.-S. übernommen.

Sei p≥5 ungerade prim. Betrachte die Fₚ-linear dualisierte Hermite-Fastebene der Polynome vom Grad <6 (auch eine beliebige Teilliste). Nach Skalarerweiterung auf K entsprechen die 2D-Komponenten entweder den Sekanten, welche zwei konjugierte nichtreelle Punkte v(t),v(t^p) der Rationalnormalkurve v(t)=(1,t,…,t⁵) verbinden, oder den Tangenten in den reellen Parameterpunkten einschließlich ∞. Denn die Auswertungspaare liefern die realen und imaginären Koeffizienten von v(t) bzw. v(t),v'(t).

Eine beliebige quadratische Körperstruktur auf Fₚ⁶ gibt nach K-Erweiterung zwei komplementäre konjugierte Eigenräume E,E^p von je Dimension 3 (projektiv Ebenen). Eine invariante 2D-Komponente trifft beide in je einer K-Geraden: der Eigenwert und sein Konjugierter treten wegen der Fₚ-Struktur je einmal auf. Insbesondere trifft ihre Sekante/Tangente die Ebene E. Projiziere die Kurve von E auf eine projektive Ebene. Diese Projektion wird auf P¹ durch drei linear unabhängige homogene Formen vom Grad 5 definiert. Kürze ihren gemeinsamen Faktor vom Grad d; d≤3, da der Raum der übrigen Formen mindestens Dimension 3 hat. Es bleiben drei Formen ohne Basispunkt und Grad e=5−d. Kein reeller Kurvenpunkt liegt in E (sonst auch E^p, entgegen Komplementarität). 

Jede gute nichtreelle Sekante, deren Endpunkte keine Basispunkte sind, liefert zwei verschiedene konjugierte Parameter mit *gleichem* Projektionsbild. Jede gute reelle Tangente liefert verschwindenden projektiven Differentialrang am Parameter. Sekanten mit einem Basispunkt kosten je mindestens einen der d Basispunkte; ihre Zahl ≤d.

**Birationaler Fall.** Ist die induzierte Abbildung auf ihre Bildkurve birational, so hat diese Grad e. Für große m ist der Raum der auf das Bild eingeschränkten ternären Formen vom Grad m von Dimension

    binom(m+2,2) − binom(m−e+2,2)
      = em+1 − (e−1)(e−2)/2.

(Die ebene Bildkurve hat eine irreduzible Gleichung vom Grad e; die verschwindenden Formen sind deren Vielfache.) Sein Rückzug besteht aus binären Formen vom Grad em. Jede kollabierende konjugierte Parameterpaarung erzwingt eine lineare Bedingung der Form „zwei Auswertungen proportional“; jeder reelle Rangnullpunkt eine lineare Differentialbedingung „Ableitung proportional zum Wert“. Diese Bedingungen sind im gesamten binären Formenraum für genügend großes m unabhängig: alle beteiligten Parameterpunkte sind verschieden (die Konjugatpaare sind disjunkt von den reellen Punkten), und Werte/Hermite-Daten können dort unabhängig interpoliert werden. Also können insgesamt höchstens (e−1)(e−2)/2 solche gute Sekanten oder Tangenten abseits der Basispunkte existieren. Mit Basispunkten ist die Zahl ≤ d+(4−d)(3−d)/2 ≤6.

**Nichtbirationaler Fall.** Die Bildkurve ist nicht in einer Geraden (drei unabhängige Projektionsformen). Der Grad e ist das Produkt aus Bildgrad und generischem Abbildungsgrad. Bei e≤5 ist die einzige Möglichkeit für generischen Grad >1 der Fall d=1, e=4, Bildgrad 2, Abbildungsgrad 2. Diese zweifache Überlagerung ist separabel (char p≥5) und besitzt eine Deckinvolution φ der projektiven Parametergeraden über K (das Bild ist ein Kegelschnitt mit K-Punkt, also rational). Gute konjugierte Sekanten abseits des einen Basispunkts erfüllen φ(α)=α^p, und reelle gute Tangenten sind Fixpunkte von φ.

- Falls φ≠φ^p, sind die beiden Projektivitäten an höchstens zwei Punkten gleich. Ein konjugiertes Paar mit φ(α)=α^p liefert zwei solche Punkte, da φ involutiv ist und die Gleichung auch konjugiert werden kann. Also höchstens ein solches Paar; höchstens zwei reelle Fixpunkte; plus ein Basispunkt. Insgesamt ≤4.
- Falls φ=φ^p (als Projektivität), ist sie über Fₚ definiert. Die Gleichung φ(t)=t^p hat höchstens p+1 projektive Lösungen (in affinem Parameter Grad ≤p+1; falls ∞ Lösung, fällt der führende Term weg). Unter diesen sind die reellen Fixpunkte, Anzahl r≤2. Die übrigen kommen in Konjugatpaaren. Also gute Komponenten ≤ 1+(p+1−r)/2+r ≤ (p+5)/2.

Damit haben sämtliche Körperblöcke in diesen Hermite-Fastebenen Größe höchstens max(6,(p+5)/2). Bei p=7 also höchstens 6, ohne Fall-/Rahmenrechnung. Das stimmt mit den drei 27er-Prüfungen überein; bei p=5 ist die Rechnung (5) stärker als die gröbere generelle Schranke (6).

**Abgrenzung:** Dies ist die Dichteobergrenze für diese reduzierte Hermite-Familie, keine obere Schranke für die Länge aller additiven MDS-Codes. Die Konstruktion demonstriert eine wirkliche Schranke der Methode „MR direkt ⇒ gemeinsamer Körper“, nicht das Scheitern des längenabhängigen Ziels q=49.

## 5. Der typfreie letzte Lift: genaue globale Restbedingung und kleinerer algebraischer Angriff

### 5.1 Satz HL – eine projektive Gerade guter Skalarerweiterungen

[H] Setze zwei der drei Familien a,b aus einem vollen G-Eingang voraus, mit sämtlichen zu ihnen gehörenden MR. Sie ergeben einen additives Stärke-4-System D auf 50 Koordinaten (a,b und 48 gewöhnliche), also eine Blockspaltenmatrix H: k^{100}→k^8, deren je vier 2D-Spalten direkt sind. Sei R=ker H, Dimension 92. Pro Fünfermenge S⊂[50] ist der Relationsraum

    R_S = R ∩ (⊕_{i∈S} k²_i)

2-dimensional. Alle Nichtnullrelationen darauf haben genau diesen Fünferträger, daher sind die R_S für verschiedene S paarweise disjunkt außer 0. Es gibt binom(50,5)=2 118 760 solche Räume.

Die Zusatzfamilie c (mit neuer Achse c) ist ein linearer Lift L:R→k², weil Zusatzzeilen, die sich um Zeilen der alten 8×100 Matrix unterscheiden, auf R dieselbe Wirkung haben. Jede solche Abbildung lässt sich auf k^{100} erweitern. Der volle 51er ist genau dann erreicht, wenn

    L|R_S ist invertierbar für jede Fünfermenge S.   (EXT)

Fünferauswahlen mit neuer Achse c sind automatisch gültig aus dem alten Rang-4-Eingang, jede andere ist genau eine dieser Prüfungen. Die noch fehlenden MR1/2/3 mit c sind hierin enthalten (je nachdem wie viele der alten Achsen a,b in S liegen). Keine zusätzliche Bedingung aus einem fremden Dreierschnitt wird ausgelassen.

Definiere die gute Skalarmenge

    X = { [ℓ]∈PG(R*,k) : ℓ|R_S ≠ 0 für alle S }.

Dann ist ein 2D-Lift möglich **genau dann**, wenn X eine ganze projektive Gerade enthält. Denn zwei Zeilen ℓ,m bilden einen solchen Lift genau dann, wenn jede von Null verschiedene k-Linearkombination auf jedem R_S nicht identisch null ist. Dies ist äquivalent zu vollem Rang des lokalen 2×2-Blocks.

Diese Formulierung ist typenfrei, hat allerdings sehr große rohe Dimension: (7^92−1)/6 Skalarpunkte; die Zahl der projektiven Geraden ist ((7^92−1)(7^91−1))/((7²−1)(7−1)). Keine Brute-force-Suche danach vertretbar.

[H] **Quantitative Suchabschätzung über Relationsräume:** Für einen gleichverteilten Skalar ℓ∈R* ist die Wahrscheinlichkeit des Scheiterns am einzelnen R_S gleich 1/p². Bei zwei verschiedenen S sind diese Ereignisse paarweise unabhängig (R_S⊕R_S' ist direkt). Für die Zahl der schlechten S ist der Erwartungswert N₅/p² und die Varianz N₅·p^(-2)(1−p^(-2)). Durch Chebyshev ist die Quote aller Skalare ohne einen einzigen Fehler höchstens (p²−1)/N₅ = 48/2 118 760. Analog bei einem gleichverteilten 2D-Lift: lokale Erfüllungswahrscheinlichkeit |GL₂(p)|/p⁴, Ereignisse paarweise unabhängig, bei p=7 Quote vollständig gültiger L höchstens 288/(55 N₅). Das schließt die Existenz **nicht** aus; es erklärt nur, warum eine ungerichtete Lift-Suche ineffizient ist. Kein probabilistischer Ausschluss.

[H/Ü] **Ein regulärer Zweierquotient der alten Stärke-4-Paarbasis verhindert schon jede Skalarerweiterung.** Fixiere die beiden verkürzten Koordinaten der Paarbasis. Sie geben Z, eine 4D-k-Ebene mit q−1 sichtbaren Klassen, in der die beiden vorhandenen Familien a,b genau zwei verschiedene Bögen der Form über jedem nichtkopunktalen Tripel liefern. (Wie Fable Lemma 2: vier alte Koordinaten frei.) Ein guter Skalar ℓ würde eine 9D-k-Erweiterung liefern, in der jede Projektion auf vier alte Koordinaten surjektiv und jede auf fünf injektiv ist. Nimm einen Wortvektor mit a=b=0 und neuem Skalarparameter s≠0. Seine Schnittgeraden in Z ergeben einen dritten Bogen der Form: ein Dreifachschnittpunkt würde fünf gleichzeitige Nullen der Differenz zu einem Z-Wort liefern. Dieser Bogen ist von den beiden vorhandenen verschieden (Übereinstimmung an allen 48 gewöhnlichen Koordinaten widerspricht der Fünferinjektivität für zwei verschiedene Parametervektoren). Im desarguesschen Fall gestattet Satz D (Nr. 360/364) über seinem nichtkopunktalen Tripel höchstens zwei. Widerspruch. Hier braucht es nicht einmal einen zweidimensionalen vollständigen letzten Lift.

### 5.2 Satz M2-L – die gekoppelte Momentenvarietät

[H] Für jedes Tripel S von alten Komponenten (50 choose 3 = 19 600 Tripel) quotientiere V=k^8 nach ihrer Summe (Dimension 6). Alle übrigen 47 U_j sind Isomorphismen auf denselben 2D-Quotienten Q_S. Schreibe einen Skalarlift in diesem Quotienten nach Löschung seiner Werte auf S als Liste von Kovektoren ℓ_{S,j}∈k²*. Für einen Lift x∈R* hängen diese Kovektoren k-linear von x ab (feste gemeinsame Gauge). Ein Wechsel der linearen Fortsetzung beim Löschen von S addiert überall denselben Kovektor. 

x ist genau dann gut, wenn für jeden S die 47 Kovektoren paarweise verschieden sind. Denn die Differenz zweier normalisierter Quotientenanhebungen liefert genau die Fünferrelation R_{S∪{j,l}}, und x|R_{...}=0 bedeutet Gleichheit der Kovektoren. Eine Skalarerweiterung kann damit über 19 600 Listen statt über unabhängige 2 118 760 Relationen repräsentiert werden; die Aussage ist dieselbe.

Die zwei fehlenden Vektoren h,h' müssen wegen der Fₚ²-Vollverteilung erfüllen (p≥5)

    s_S(x) = −Σ_j ℓ_{S,j}(x) = h+h',
    B_S(x) = −Σ_j ℓ_{S,j}(x) ℓ_{S,j}(x)^t = hh^t + h'h'^t,
    D_S(x) = 2 B_S(x) − s_S(x)s_S(x)^t = (h−h')(h−h')^t.    (D2)

(Vektoren in der letzten Formel als Spalten schreiben.) D_S(x) ist eine symmetrische 2×2-Matrix quadratischer Formen in den 92 Variablen. Für einen guten Skalar muss sie ein nichtnulliges signiertes Quadrat sein, insbesondere det D_S(x)=0. Alle Formeln sind gegenüber einer gemeinsamen Verschiebung der Kovektorliste verträglich, da die ergänzte Gesamtgröße p² und die Vollsumme 0 sind.

Für eine ganze gute Projektivgerade mit Basis x,y muss in jedem Quotienten die **gemeinsame** Form D_S auf diesem 2D-Raum ein tatsächliches äußeres Quadrat einer linearen Abbildung sein. Das folgt aus den zwei echten Lochmatrizen der zugehörigen partiellen Spreizung (Defizienz-2-Ergänzung/Bruck): ihre Differenz ist invertierbar. Setze bei gegebenem x h_x zu einem der zwei möglichen Vorzeichen von h−h'. Dann muss

    D_S(x+y)−D_S(x)−D_S(y) = h_x h_y^t + h_y h_x^t

gelten, wobei h_x,h_y unabhängig. Die linke Seite ist **linear in y**; die rechte Seite liegt in einem 2D-Unterraum der 3D-symmetrischen Matrizen. Die Abbildung h_y↦sym(h_x,h_y) ist injektiv (in einer Basis h_x=e₁: 2h_{y,1}, h_{y,2}). Somit erhält man je S eine lineare Bedingung auf y, mit nachfolgend eindeutig rekonstruiertem h_y. Wenn die gemeinsamen linearen Bedingungen nur span(x) übrig lassen, ist dieser x als Ausgangspunkt eines vollen Lifts ausgeschlossen. Nach Konsistenz bleiben die Quadrate D_S(y)=h_yh_y^t, die Invertierbarkeitsbedingungen und schließlich die echten Kollisionstests. Das ist ein neuer kleiner Algebra-Ersatz für die Wahl vieler unabhängiger Lochpaare; keine hinreichende Relaxierung behauptet.

### 5.3 M2-I – ein universelles falsches Momentenmodell bei p=7

[H] **Die ersten und zweiten Momente samt Komplementarität können nicht genügen, sogar über alle Quotiententripel gleichzeitig.** Für jede echte volle Stärke-4-Paarbasis D, gleich welchen Typs, wähle eine alte Koordinate j*. Füge als zweizeilige „Liftfamilie“ ausschließlich auf j* eine invertierbare 2×2-Matrix M hinzu, sonst überall Null. (Der Zeilenraum modulo D hat Dimension 2, da keine nichtnullige Zeile von D nur an j* gestützt ist.)

Für S ohne j* kann man die Quotientengauge mit dem Lift Null auf S lassen. Dann sind die 47 Graphmatrizen 46-mal 0 und einmal eine invertierbare Matrix A (M kombiniert mit dem Quotientenisomorphismus von U_j*). MR3 ist offensichtlich verletzt. Trotzdem sind die beiden vorgeschlagenen „Lochmatrizen“

    2A, 4A

komplementär (invertierbare Differenz), und für jedes w erfüllen die 49 Werte der formal ergänzten Liste exakt die Momente:

    1+2+4=0 mod 7,
    1²+2²+4²=0 mod 7.

Insbesondere jede Skalarlinie x in dem 2D-Impulsraum und alle polarisierten quadratischen Identitäten von M2-L bestehen. Die algebraischen Lochdifferenzen sind echte lineare Formen in x, nicht voneinander unabhängige Vorzeichenwahlen.

Für S mit j* wähle die Liftlöschung auf S. Die resultierenden 47 Matrizen haben wirklich invertierbare Differenzen: gäbe es zwei gleiche Werte auf einem Nichtnullvektor des 2D-Quotienten, dann wäre die entsprechende Differenzrelation aus U_i,U_l und S im Koeffizienten von U_j* Null (da M invertierbar). Sie läge also in den vier Komponenten U_i,U_l,S\{j*}. Das ist durch den alten Stärke-4-Rang verboten. Deshalb bilden diese 47 Matrizen plus die senkrechte Achse eine partielle Spreizung der Defizienz 2. Ihre beiden tatsächlichen Ergänzungsmatrizen erfüllen die Momentengleichungen und sind komplementär. 

Damit besitzt die gemeinsame quadratische Momentenvarietät für **beliebige** Paarbasis D bei p=7 immer eine ganze gute aussehende projektive Linie, die in 18 424 der 19 600 Quotienten gar keine echte Liste liefert. Der Grund ist der kleine modulare Koeffizient: −3 ist ein Quadrat in F₇. Bei p=5 ist −3 kein Quadrat, und dieses spezielle Falschmodell fällt schon dort (kein Schluss auf andere Relaxierungen).

[N] moments.py prüft an einer tatsächlichen projektiven RS-Paarbasis jeden Quotiententripel unabhängig: p=7 1 176 wirkliche Sternlisten (Tripel mit Impuls) und 18 424 exakte falsche Zweitmomentlisten. Alle geprüften ersten/zweiten Momente und Lochkomplementaritäten tragen, aber die dritten Momente fallen genau bei den Nicht-Impuls-Tripeln beim geeigneten Kovektor (etwa 1³+2³+4³=3 mod 7). p=5: 300 wirkliche und 2 300 schon im Zweitmoment unpassende Tripel. Keine Vollständigkeitsbehauptung aus RS über beliebige D; die vorangehende Herleitung ist dafür allgemein.

**Konsequenz für den nächsten Weg:** Ein Angriff allein über Quadriken der Lochpaare bzw. ihre Tangentialräume kann gar nicht funktionieren, selbst wenn alle Quotienten gleichzeitig benutzt werden. Man muss wenigstens die Kollisionen bzw. höhere Momente mitführen. Diese Hürde ist nicht bloß ein falscher numerischer Schwellenwert.

## 6. Wo höhere Momente tatsächlich reichen, und wo nicht

[H] Bei einem vorgegebenen Skalar x und zwei vorgeschlagenen fehlenden Kovektoren je Tripel ist ein exakter Momententest möglich: Für die formal ergänzte Multimenge von p² Vektoren in Fₚ² müssen alle Monome X^aY^b, 0≤a,b≤p−1, dieselben Summen wie auf Fₚ² haben. Diese Monome spannen sämtliche Funktionen auf Fₚ² (tensorierte Lagrange-Interpolation). Daher sind die Multiplizitäten modulo p sämtlich 1. Ihre Nichtnegativität und die Gesamtzahl p² erzwingen jede exakt 1. Dies ist also äquivalent zur Kollisionfreiheit. Die ersten/zweiten Momente allein sind daraus nur eine kleine Relaxierung (M2-I). Bei p=7 tötet ein dritter Moment M2-I, aber ein allgemeiner suffizienter Drittmoment-Schluss ist nicht hergeleitet.

[N] Noch eine unabhängige Größenkontrolle: Ein vermeintlicher Skalar-Lift hätte k-Dimension 9 auf n=q+1 Koordinaten, Projektion auf je vier surjektiv, je fünf injektiv. Seine exakten Nullstellenmomente bis Grad 4 bestimmen die Gewichtsverteilung eindeutig. Die errechneten Verteilungen bei p=5 und 7 sind nichtnegativ; die vollständige MacWilliams-Transformation hat ebenfalls nur nichtnegative ganzzahlige Einträge. Somit liefert diese radiale Gewichtsverteilung **keinen** Ausschluss. Der Vollrang-Preis steckt in den lokal mitgetragenen Relationen, nicht in der bloßen Anzahl von Wörtern jedes Gewichts.

## 7. Präzise offene Aussage und Beleggrenzen

[V] Die nötige Dichteaussage nach dem Scholze-Piloten lautet:

> Für jede vollständige 48er-Normalform mit allen MR existiert in einer der drei Fastebenen eine irreduzible quadratische Körperstruktur J mit Σ δ_J(U)≤46 (also mindestens 26 invariante Codekomponenten), oder ein regulärer/Hall-Stern.

Unter Korollar 26 und N3 würde dies zum Widerspruch führen. Die Aussage wurde hier nicht hergeleitet. Da volles MR bereits exakt äquivalent zum hypothetischen 51er-Code ist, ist sie in diesem Sinn eine Form der eigentlichen offenen Frage, nicht ein bloß lokaler Zusatzschritt. Das angeforderte volle Gegenmodell ist nicht gefunden; seine Existenz zu melden wäre eine wesentlich stärkere mathematische Behauptung als eine Methoden-Gegenprobe.

[V/H] Der alternative exakte Angriffspunkt aus §5.1 ist: Für jede echte volle Stärke-4-Paarbasis D, deren zugehörige Fastebenen/Dreierschnitte die bisherigen Ausschlüsse und die neue Körperblockschranke erfüllen, besitzt X (die Skalarmenge guter Restriktionen auf *allen* 2D-Fünferrelationen) **keine** ganze projektive Gerade. Schon der stärkere Ausschluss X=∅ wäre ausreichend, ist aber für beliebige D offen. Hier ist jetzt präzise, in welchem Raum und an welcher Kopplung gesucht werden müsste. M2-L gibt kleine lineare Bedingungen auf die zweite Zeile nach Wahl der ersten, aber M2-I erzwingt das Mitführen mindestens höherer Momente bzw. echter Kollisionen. Eine reine Erst-/Zweitmoment-Methode scheitert an jeder Paarbasis bei p=7, nicht nur an einem der bekannten Typen.

[V] Es fehlt logisch **nichts außerhalb eines festen T**; aber es ist sinnvoll, dieselben vollständigen Ränge nach Bezugspunktwechseln und anders quotientierten Koordinaten gemeinsam auszuwerten (etwa J5 des Scholze-Piloten). Insbesondere genügen CT plus sämtliche MR eines gewöhnlichen Referenzsterns nicht; R0 erklärt warum. Die kürzeren echten Systeme zeigen ferner, dass die *fast vollständige* 48er-Belegung und nicht allein die Ordnung der gemischten Ränge für eine künftige Dichteherleitung essenziell ist.

## 8. Prüfung und Lieferung

[N] Kleine, begrenzte Rechenläufe:
- local.py: voller Referenztest, alle CT-Beziehungen am Referenzanker, globale MR1-Negativkontrollen, explizite MR2/3-Fehler, regulärer echter Paarlift.
- twist.cpp: vollständige konkrete Fünf- und Dreier-Rangtests der kürzeren Konstruktionen und vollständige K-Blockzählung in drei ausgewählten Fastebenen je Modell. Kein Katalog. Analytisch unabhängige Kontrolle der Hermite-Körperblockgrenze in §4.3.
- shortchart.py: baut die tatsächlichen gemeinsamen Normalformen dieser Modelle und rechnet **alle** ihre CT/MR-Ränge direkt nach; kurze json-Referenz enthalten.
- extension.py: enger zusätzlicher Ein-Koordinaten-Test zur Twist-Familie, keine allgemeine Erweiterungssuche.
- moments.py: alle Quotiententripel am regulären Paarcode für die falsche Momenten-Linie; zusätzliche unabhängige Gewichts-/MacWilliams-Rechnung.
- Zwei echte Feldautomorphismen liegen den Gegenmodellen nicht stillschweigend gemeinsam zugrunde; der vollständige CK-Test über die Viererrahmen umfasst alle eingebetteten Fₚ²-Körper, nicht nur das mit den Alphabetkoordinaten ausgezeichnete K.

Ich habe die Herleitungen und diese Rechnungen selbst ausgeführt. Aus dem Repo übernommen sind Satz G, Bruck/N3 und die jüngste Körperblockschwelle (diese noch eigener C-Befund vor Gegenlese); keine erneute Fremdgegenlese der Eingänge, keine Lean-Ausführung. Bei P.-S. wurde die betreffende Originalstelle gelesen, die Hermite-Interpolation hier vollständig selbst hergeleitet. Der Twist wird nicht als neu beansprucht (verwandte twisted additive RS-Konstruktionen); externe Prioritätswache nicht Auftrag. Der Prüfer enthält Referenzen ohne Zeiten, POSIX-run.sh und SHA256SUMS. Vollständiger Lauf aus dem erneut entpackten ZIP mit PYTHONSAFEPATH=1 und sh run.sh: Rückgabecode 0; alle Prüfsummen, fünf Referenzausgaben und die JSON-Modellreferenz identisch.
