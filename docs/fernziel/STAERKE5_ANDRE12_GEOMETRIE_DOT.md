Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 · André {1,2}, Ordnung 49 · Geometrie statt großer Kappenaufzählung

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). 30.12.2026. Nur gelesen, keine Änderung am Repo, kein Lean-Lauf. Lesestand `1d001dcdfd592fab4febffdd0b577a4f1a59ae9a` (Merge #879). Eingänge: [Nachtrag 350](https://github.com/Justus42/covering-arrays-theory/blob/1d001dcdfd592fab4febffdd0b577a4f1a59ae9a/docs/fernziel/STAERKE5_ANDRE12_L2_DOT.md), [Nachtrag 365](https://github.com/Justus42/covering-arrays-theory/blob/1d001dcdfd592fab4febffdd0b577a4f1a59ae9a/docs/fernziel/STAERKE5_ANDRE12_LISTEN_DOT.md), [Nr. 439](https://github.com/Justus42/covering-arrays-theory/blob/1d001dcdfd592fab4febffdd0b577a4f1a59ae9a/docs/THEOREMS.md), [Astra](https://github.com/Justus42/covering-arrays-theory/blob/1d001dcdfd592fab4febffdd0b577a4f1a59ae9a/docs/fernziel/STAERKE5_Z2_ASTRA.md). [H] selbst hergeleitet; [N] exakt nachgerechnet; [Ü] übernommen; [V] vermutet. Ausschließlich dieser André-Typ und h_I=0.

## Ergebnis zuerst

**Der erhoffte Schluss allein aus der Nichtebenheit der ersten Kappe ist in der naheliegenden Form falsch.** Nicht nur besteht AH für jede erste 6er-, 7er- und 8er-Kappe von selbst: Nichtebenheit erzeugt in Summe über die außerhalb ihrer Familie liegenden Richtungen notwendigerweise Kollisionen der Doppelstellenprojektionen. Sie *vergrößert* damit die frühen Offsetlisten gegenüber einer ebenen Kappe. Die geometrische Ursache der späteren Widersprüche ist die Kopplung der beiden Familien mit mehreren gewöhnlichen Ankern, nicht eine besonders starke Sperrlast einer einzelnen nichtebenen Kappe.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz A (frühe AH-Leere unmöglich).** Für n gewählte dreierschnittfreie Geraden trägt das rohe Matching an jeder von ihnen automatisch, sofern (n−1)²≤q und q−1 sichtbare Richtungen vorliegen. Strikte Ungleichung: jede einzelne Kante ist unterstützt. | H | Jede affine Ebene; q=49, n≤8. Insbesondere keine alleinige AH-Unverträglichkeit der ersten Kappe. |
| **Satz D (Doppelstellen-Kollisionsidentität).** Die Kollisionsenergie außerhalb einer Baerfamilie ist genau das Dreifache der Zahl nichtebener Vierer ihrer Kappe. | H/N | Eine Baerfamilie im André-Modell über F_{p²}; keine Planaritäts- oder Additivitätsannahme. |
| **Satz L (projektiver Ebenenpreis).** Über einer F_p-Geraden eines Offsetraums außerhalb der Familie liegen höchstens ⌊r(b_i−1)/2⌋ Doppelstellen der r gewählten Familienlinien, mit Vielfachheiten der Projektion. | H/N | Jede Einzelkappe; insbesondere b_i≤5. |
| **Ordnung 49: notwendige Auflockerung auf gewöhnlichen Richtungen.** Bei r=7 und b_i≤5 wenigstens sieben zusätzliche erlaubte Offsets in der Summe über die 34 gewöhnlichen Richtungen gegenüber dem ebenen Referenzwert; bei b_i≤4 wenigstens 13. | H/N | Alle Kappen dieser Klasse, durch kleine vollständige Viererrechnung, nicht 7er-Aufzählung. |
| **Konkrete Gegenproben zum direkten ersten-Kappen-Angriff:** Alle neun ersten Kappen der alten Achterpräfixe, b_i≤4, tragen AH und einen tatsächlichen Pfad von vier gewöhnlichen Ankern (BAH4). | N | Alle neun Markierungsbahnen als Stichprobe. Kein vollständiger Bogen; kein Gegenbeispiel zu Z₂. |
| **Satz KAH (gemeinsame Baer-Schlüssel):** Nach bedingter Ankerwahl müssen die auf den verschiedenen Ankern durch Matchings unterstützten *physischen* Offsets der fehlenden Baer-Kosetten einen gemeinsamen Schlüssel haben; nach dessen Einsetzen muss AH gemeinsam bestehen. | H | Jede Teilwahl; rein geometrisch; keine Hüllkurve. |
| KAH streicht alle 29 bei der alten BAH noch bestehenden Ankerpfade auf 432 ausgewählten 11er-/12er-Präfixen der vorhandenen Teilbäume. | N | Alle Ankerpfade dieser ausgewählten Präfixe vollständig geprüft; insgesamt 186 gemeinsame Schlüssel, null tragfähige. Kein großer Baerlauf. |
| (7,7), (6,8) vollständig ausgeschlossen? **Nein.** AS11, P7 und die neuen notwendigen Bedingungen beschränken den Rest; kein Ausschluss der ganzen Klasse b_i≤5. | H/Ü | Die genaue Hürde steht in §6. |

## 1. Geometrie der frühen und späten Anker

[Ü] Notation aus 350 und 365: F=F₄₉=F₇[i], i²=3, a+7b codiert a+bi; die 16 ersetzten Richtungen haben Norm 1 oder 2. Zwei davon sind verborgen, also 14 ersetzte und 34 gewöhnliche sichtbare Richtungen, zusammen 48. Eine Bogenform ist eine Wahl je sichtbarer Richtung ohne dreifache Kopunktalität. Eine gewählte Gerade hat genau zwei endgültige Löcher.

[H] Bezeichne allgemeiner mit S eine dreierschnittfreie Wahl von n Geraden in einer affinen Ebene der Ordnung q mit q−1 sichtbaren Richtungen, mit D(S) ihre C(n,2) paarweise verschiedenen Doppelstellen. Für jede offene Richtung j ist der Offsetraum die Menge der q Parallelgeraden. Die Menge F_j={Offset_j(P):P∈D(S)} ist exakt die verbotene Menge aus reiner Geometrie. Schreibe C_j für ihr Komplement (bei späterer notwendiger Propagation darf C_j nochmals schrumpfen).

Fixiere g∈S. Die auf g noch freien Punkte U sind g\D(S), |U|=q−n+1; die Menge J_o der offenen Richtungen hat L=q−1−n Elemente. Es gilt |U|=L+2. Der rohe Graph hat die Kante (j,P), falls die j-Parallele durch P keinen Doppelpunkt enthält.

**Satz A.** AH ist im rohen Graphen an jedem g automatisch erfüllt, falls (n−1)²≤q. Bei echter Ungleichung gehört sogar jede Kante zu einem linksvollständigen Matching.

[H] Beweis. Der Grad jeder offenen Richtung im Graphen ist ≥q−C(n,2), weil die Projektion eines Doppelpunktes je Richtung höchstens einen Offset verbietet und jede Parallelgerade g genau einmal trifft. Auf einem freien Punkt P liegen keiner der anderen gewählten Geraden und kein Doppelpunkt. Jeder Doppelpunkt außerhalb g kann höchstens eine offene Richtung durch P sperren. Doppelstellen auf g sperren hier keine offene Richtung, denn ihre Verbindungsgerade mit P ist g. Somit hat jeder P Grad ≥L−C(n−1,2). Für einen bipartiten Graphen mit |Links|=L≤|Rechts| und Mindestgraden d_l,d_r ist d_l+d_r≥L hinreichend: Andernfalls hätte ein Hall-widriges I links |I|≥d_l+1 und ein Punkt außerhalb seiner Nachbarschaft Grad ≤L−|I|<L−d_l≤d_r. Unsere beiden Schranken addieren sich zu mindestens L+q−(n−1)². Bei strikter ganzzahliger Ungleichung wähle eine beliebige Kante, entferne ihre Endpunkte und wende denselben Gradtest an: auf jeder verbleibenden Seite geht der Mindestgrad um höchstens eins zurück, links bleiben L−1. Also ist die gewählte Kante unterstützt. □

Bei q=49 heißt dies n≤8; für n≤7 löscht der rohe Anker-Hall-Fixpunkt überhaupt keine Kanten. Für eine erste 7er-Kappe führt auch jede zulässige erste gewöhnliche Ankerwahl zu n=8 und zunächst zu einem erfüllten AH auf allen gewählten Geraden (notwendige Kantenlöschungen können danach weitere Bedingungen auslösen). Für die 6er-Kappe gilt die Existenz roher Matchings sogar bis zwei gewöhnliche Anker. Diese Aussage hängt weder vom Ebenenschnitt b_i noch von der Art der Spaltensymmetrie ab.

### 1.1 Die späte Belastung ist eine Richtungsfrage auf dem Anker

[H] Sei A(P)={j∈J_o: die j-Parallele durch P ist noch zulässig}. Ohne vorherige Löschungen gilt die exakte geometrische Formel

    A(P) = J_o \ {dir(P,Q) : Q∈D(S)\g},                    (R)

wobei die Richtungen im André-Netz, nicht notwendig als gewöhnliche Quotientensteigungen, zu lesen sind. Die Umkehrform des Hall-Tests lautet

    |⋃_{P∈T} A(P)| ≥ |T|−2       für jedes T⊆U.            (RH)

Beweis: Ergänze links zwei Loch-Dummys, die mit jedem Punkt verbunden sind. Dann entspricht ein vollständiges Matching im quadratischen Graphen genau der Ergänzung der Anker-Injektion durch zwei Löcher. Der rechte Hall-Test im quadratischen Graphen ist (RH). Nach notwendigen Löschungen gilt (RH) weiterhin, die explizite Formel (R) dann als Obermenge der verbleibenden A(P).

Daraus folgt ein geometrischer Ausschluss für beliebige Kappenlagen, auch b_i≤5: Sind für mindestens t+3 freie Punkte alle offenen Richtungen bis auf dieselbe t-elementige Menge durch Doppelstrahlen gesperrt, ist g unmöglich. Bei t=0 sind dies drei erzwungene Löcher, bei t=1 vier Punkte, die höchstens eine gemeinsame offene Richtung besitzen. Umgekehrt kann eine große rechte Hall-Menge eine kleine linke Offsetlast sein: Hat ein Zeugnis T Größe s und Nachbarschaft s−3, so müssen L−s+3=|U|−s+1 offene Richtungen ihre Schnitte in nur |U|−s Punkten finden. Das ist ein konkreter gemeinsamer Überlastungspreis weniger Richtungslinien; es geht nicht allein um die Zahl verbotener Offsets *je* Richtung.

Für ein einzelnes j erhält man den degenerierten Projektionspreis: Setze Δ_j=|D(S)|−|F_j|. Ist Δ_j≤C(n,2)−49, so ist |F_j|=49 und kein Offset möglich. Bei n=15 sind bereits 105 Doppelstellen vorhanden; der Mindestpreis Δ_j≥57 für eine nichtleere Richtung und (RH) auf 35 freien Punkten bei 33 Richtungen erklären die kritische 15er-Gesamtstufe. Aus den bloßen Mengenstärken von D(S) oder einem maximalen Ebenenschnitt allein folgt dieser Preis noch nicht.

## 2. Satz D und Satz L: was der Ebenenschnitt der ersten Kappe tatsächlich kontrolliert

[H] Betrachte zunächst *eine* Familie C der p+1 Baerrichtungen mit gemeinsamer Norm. In den Koordinaten u=x^p sind ihre Gleichungen y=m u+c_m. Wie in 350 §1.3 kann man sie bezüglich zweier Richtungen m₀,m₁ so umskalieren, dass die Richtungskoordinaten ℓ_m∈F_p² (projektiv genau P¹(F_p)) und die Offsets a_m∈F_{p²}, als F_p² gelesen, sind. Ausführlich: fixiere m₂≠m₀,m₁ und R=(m₂−m₁)/(m₂−m₀). Für m≠m₀,m₁ ist ℓ_m=((m−m₁)/((m−m₀)R),1) mit erstem Eintrag in F_p, da alle m dieselbe Norm besitzen. Setze a_m=c_m/(m−m₀). An m₀,m₁ sind ℓ=(1,0),(0,1), a₀=c₀R/(m₀−m₁), a₁=−c₁/(m₀−m₁). Die beiden physischen Koordinaten des Auswertungsmodells sind U=R(y−m₀u)/(m₀−m₁), V=−(y−m₁u)/(m₀−m₁). Somit lautet die Gleichung a_m=ℓ_{m,1}U+ℓ_{m,2}V. Jeder Punkt P definiert in PG(3,p) die Gerade

    E_P = { [ℓ : E_P(ℓ)] : ℓ∈F_p²\{0} },
    E_P(ℓ)=ℓ₁ U(P)+ℓ₂ V(P).

Das ist die Projektivierung des Graphen einer F_p-linearen Abbildung. E_P ist disjunkt von der Achsengeraden ℓ=0. Ein ausgewählter Kappenpunkt K_m=[ℓ_m:a_m] liegt genau dann auf E_P, wenn P auf der physischen Baer-Kosette m liegt. Für den Doppelpunkt P_{ij} ist E_{P_{ij}} die Sekante K_iK_j, weil die ersten beiden Koordinaten der zwei Punkte unabhängig sind. Daher gilt für P≠Q:

    E_P ∩ E_Q ≠ ∅    ⇔    dir(P,Q) gehört zu C.             (B)

Denn ein Schnittpunkt kodiert eine (nicht notwendig gewählte) Baer-Kosette der Familie, die P,Q enthält, und umgekehrt. Daraus folgt nebenbei: Auf einer physischen gewöhnlichen Gerade g sind die E_P (P∈g) paarweise disjunkt. Zusammen mit der Achsengeraden bilden sie eine Spreizung von PG(3,p). Nur diese Disjunktheit, keinerlei Desargues-Annahme, wird hier gebraucht.

### 2.1 Exakte Kollisionsenergie

Sei K eine r-Punkte-Kappe der Familie, D_C ihre C(r,2) Doppelstellen, m_j(c)=|{P∈D_C:Offset_j(P)=c}|. Für j außerhalb C setze E_j=Σ_c C(m_j(c),2), Δ_j=Σ_{m_j(c)>0}(m_j(c)−1). Sei N₄(K) die Zahl nichtkoplanarer Vierermengen.

**Satz D.** Es gilt

    Σ_{j∉C} E_j = 3 N₄(K),
    0≤ E_j ≤ (⌊r/2⌋/2) Δ_j.                              (D)

[H] Beweis. Zwei verschiedene Doppelpunkte mit gemeinsamem gewählten Linienindex liegen auf derselben Baerlinie, können also außerhalb C nicht kollidieren. Für vier verschiedene Indizes und eine ihrer drei Paarungen sind K_iK_j und K_kK_l Sekanten. Sie schneiden sich genau dann, wenn die vier Kappenpunkte koplanar sind (keine drei kollinear). Nach (B) gehört die Verbindungsrichtung der beiden Doppelpunkte genau dann zu C. Eine nichtkoplanare Vierermenge produziert somit für jede der drei Paarungen genau eine Kollision in einer Richtung außerhalb C; jede solche Kollision ist eindeutig auf diese Weise gezählt. Für die zweite Formel kann eine Parallelgerade außerhalb C jeden gewählten Familienindex nur einmal treffen. Ihre Doppelstellen sind deshalb paarweise disjunkte Indexpaare, also höchstens ⌊r/2⌋ Stück. Für m>0 gilt C(m,2)≤⌊r/2⌋(m−1)/2. Summe ergibt (D). □

Die Anfänger-Offsetzahl lautet |C_j|=q−C(r,2)+Δ_j. Bei einer ebenen Kappe sind außerhalb C sämtliche Δ_j null; bei Nichtebenheit ist wenigstens eines strikt positiv. **Bei gleichem r kann Nichtebenheit deshalb nie weniger rohe Offsets je externer Richtung liefern als Ebenheit.** Diese Monotonie wäre gerade umgekehrt, wenn die erste Kappe durch ihre Nichtebenheit auf solchen Richtungen von selbst deutlich mehr sperren sollte. Spätere gemeinsame Offsets können natürlich viel schlechter sein.

### 2.2 Ebenenschnittpreis L und quantitative Folge

Sei b=max_π |K∩π|. Fixiere K_i. Die Sekanten durch K_i, deren Richtungsprojektion Rang zwei hat, entsprechen den physischen Punkten auf der gewählten Baerlinie i. Im Stern bei K_i ist dies die affine Ebene des Quotienten PG(F_p⁴/⟨K_i⟩): E_P/⟨K_i⟩ ist der zugehörige Punkt, die übrigen Sternpunkte liegen auf der Geraden an Unendlich (Projektionsrang eins). Die Abbildung P↦E_P/⟨K_i⟩ ist eine affine Bijektion: Ergänze ℓ_i durch eine feste unabhängige ℓ′ und benutze in diesem affinen Chart den Vertreter (ℓ′,E_P(ℓ′)). Auf Linie i ist E_P(ℓ_i) fest; E_P(ℓ′) läuft bijektiv über F_p², da die beiden zugehörigen Baerrichtungen komplementär sind. Eine affine F_p-Gerade im Stern liegt somit in einer Ebene durch K_i. Die r−1 Doppelstellen auf i haben auf jeder solchen Geraden höchstens b−1 Punkte. Für jede Richtung j∉C ist die Offsetprojektion von Linie i auf F_p² eine affine Bijektion, weil ihre beiden Parallelkomponenten komplementär sind. Für jede affine F_p-Gerade e im Offsetraum gilt daher

    Σ_{c∈e} m_j(c) ≤ ⌊r(b−1)/2⌋.                          (L)

Jede Doppelstelle zählt genau zweimal im Summieren über die Familienindizes. Insbesondere können vollständige Doppelprojektionen einer nichtebenen Kappe nicht in einer einzigen F_p-Geraden liegen. Dies ist ein geometrisch belegter Preis der kleinen Ebenenschnitte, aber kein Preis der Richtungssättigung.

[H] Jeder koplanare Vierer liegt in genau einer Ebene (Tripel nicht kollinear), und jede Ebene enthält höchstens b Kappenpunkte. Weil C(s,4)=C(s,3)(s−3)/4 für s≥3 und jede Dreiermenge genau eine Ebene festlegt, folgt

    N₄(K) ≥ C(r,4) − ⌊(b−3) C(r,3)/4⌋.

Mit (D) liefert dies für r=7,b≤5 N₄≥18, Σ_{j∉C} E_j≥54 und Σ_{j∉C} Δ_j≥36, bei b≤4 sogar N₄≥27, E≥81, Δ≥54. Die Summe über die 42 Richtungen außerhalb C beträgt somit bei r=7,b≤5 mindestens 42·28+36=1212 erlaubte Offsets; eine ebene Siebenerkappe liefert exakt 1176. Für diese Ordnung ist die Frage, wie viele der Kollisionen in die andere ersetzte Familie statt in die gewöhnlichen Richtungen fallen, entscheidend.

### 2.3 Kleine vollständige Viererrechnung statt Kappenaufzählung

[N/H] Für p=7 genügt zur unteren Schranke auf die 34 gewöhnlichen Richtungen eine vollständige Rechnung an je C(8,4)=70 Richtungsquartetten: global zwei Offsets 0, dritter m₂−m₀ (wie 350), dann alle 49 vierten Offsets außer drei Dreiersperren. Pro Familie 3220 Lagen, davon 280 eben, 2940 nichteben. Für die drei Verbindungsrichtungen der Doppelpunktpaarungen zählt man, wie viele in der anderen Normfamilie liegen:

| Anzahl in anderer Familie (nichtebener Vierer) | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| je Familie | 1532 | 1152 | 240 | 16 |

Alle ebenen Vierer haben drei Richtungen in der eigenen Familie (keine außerhalb). Die 16 ganz in die andere Familie weisenden Fälle belegen 16 verschiedene Viererrichtungsmasken. Jede 7er-Richtungsmaske enthält höchstens acht, jede 6er-Maske höchstens vier davon. Aus (D) folgt für jede volle Kappe die folgende untere Schranke auf die gewöhnliche Kollisionsenergie E_J, allein aus der Zahl nichtkoplanarer Vierer. Im Programm wird genauer das Minimum der Summe der billigsten N₄-Viererpreise je Richtungsmaske gezogen; die kleine Tafel liefert:

| r | obere Schranke b | N₄ mindestens | E_J mindestens | Δ_J mindestens |
|---:|---:|---:|---:|---:|
|6|3|15|11|8|
|6|4|10|6|4|
|6|5|5|1|1|
|7|3|35|27|18|
|7|4|27|19|13|
|7|5|18|10|7|
|7|6|9|1|1|
|8|4|56|40|20|
|8|5|42|26|13|
|8|6|28|12|6|
|8|7|14|0|0|

**Universeller Teilsatz:** für r=7, b≤5 steigt die Gesamtzahl roher gewöhnlicher Offsets gegenüber der ebenen Form von 34·28=952 auf mindestens 959, bei b≤4 auf mindestens 965. Das gilt für *alle* solchen Kappen, nicht nur die alten Teilbäume. Für r=7 und b≤6 entsteht wenigstens eine gewöhnliche Kollision. Dies liefert einen strukturellen Grund, warum die kleine Ebenenschnittklasse nicht über einen verstärkten reinen Projektionssättigungspreis auf nur einer Kappe ausgeschlossen werden kann. Die richtige Sperrgröße muss die beiden Normfamilien gleichzeitig sehen.

Unabhängige Kontrolle: `quad.cpp` ermittelt die Richtung durch die algebraische Komponentenformel; `auditgeo.py` verwendet die tatsächlichen 49-Punkt-Geraden, scannt ihre 50 Richtungen und bestimmt für die vier Kappenpunkte den Rang über F₇ unabhängig. Beide zählen die 6440 Lagen, die 16 problematischen Masken pro Familie und die daraus folgenden Minima separat. Die gesamte Rechnung enthält **keine** 6er-, 7er- oder 8er-Kappenaufzählung.

## 3. Gegenrechnung an den vorhandenen Teilbäumen

[N] Ich verwende exakt die neun Achterwurzeln aus `ref/look38_0.txt` bis `look38_8.txt` von 365 (§4.2), in `roots.txt` unverändert dokumentiert. Die erste Normfamilie ist in jeder Wurzel vollständig und nichteben. `auditgeo.py` bestimmt maximale Ebenen, nichtkoplanare Vierer, die exakten paarweisen Doppelprojektionen, den Ebenenpreis (L) sowie die in §1.1 genannten konkreten Zertifikate ohne die C++-Matchingkonstruktion.

| H-Index | (r,b) erste Kappe | N₄ | E außerhalb | E gewöhnlich | Δ gewöhnlich | maximaler Linienwert in (L) |
|---:|---|---:|---:|---:|---:|---:|
|0|(7,4)|33|99|78|77|8|
|1|(7,4)|31|93|78|76|8|
|2|(6,4)|13|39|31|30|7|
|3|(6,4)|14|42|29|29|6|
|4|(6,3)|15|45|36|35|6|
|5|(7,4)|31|93|76|73|8|
|6|(6,4)|14|42|34|34|6|
|7|(7,4)|33|99|75|73|8|
|8|(7,4)|32|96|78|76|7|

Der konkrete Zuwachs in den fünf (7,7)-Fällen ist 73–77 gewöhnliche Offsets; der theoretische uniforme Mindestzuwachs 13 ist entsprechend konservativ. Das ist kein Indiz für ein schon am Anfang besonders starres Matching.

[N] Von jeder ersten Kappe allein (das zweite Familienpräfix entfernt) sucht `geo.cpp` einen tatsächlichen adaptiven BAH4-Pfad, stoppt bei dem ersten vollständigen Zeugen, nicht bei einer künstlichen Sucheinschränkung. Alle neun bestehen. Unter anderem H=(1,3):

    erste Kappe: 6:0 9:0 12:13 21:33 28:43 44:44 47:29
    vier gewöhnliche Anker: 7:3 18:2 26:3 20:2

Die übrigen acht Pfade stehen in der Referenz als `FIRST`. Für jede dieser neun Kappen bestätigt eine zweite Implementierung aus den physischen Punktmengen die rohen Matchings auf **allen** gewählten Linien nach jedem der vier Anker (nicht bloß auf den zuletzt gewählten). Die erste Kappe ist nichteben, b=4 (ID 4 sogar b=3). Das widerlegt eine pauschale Behauptung, AH oder bereits BAH4 müsse bei solchen ersten Kappen ohne zweite Familie leer werden. Es widerlegt **nicht** die Hoffnung, dass alle *möglichen Fortsetzungen* jeder solchen Kappe später sterben.

## 4. Woher die späten Widersprüche kommen

[N] Je der neun alten Achterwurzeln sind mit festem Seed 20261230+id je 24 dreierschnittfreie 11er- und 12er-Präfixe fortgeschrieben. Es sind 432 ausgewählte Präfixe, keine gleichverteilte Stichprobe und keine Aufzählung aller Fortsetzungen der Wurzeln. Paare ohne anfänglich nichtleere Domänen werden vor der Auswahl neu gezogen; Wiederholungen sind nicht ausgeschlossen. Für **jedes** ausgewählte Präfix werden sämtliche Pfade der früheren adaptiven BAH4 (b=11) bzw. BAH3 (b=12) vollständig geprüft. Der Trace vergleicht seine Ankerpfade genau mit der alten `lookdeep`-Operation; die Zählungen der Versuche und bestehenden Pfade sowie Ja/Nein stimmen. Vorne geprüfte AH, rohe Einankerprüfung, danach bedingte Verzweigung sind getrennt.

| b | 11 | 12 |
|---|---:|---:|
| ausgewählte Präfixe |216|216|
| davon AH-leer |0|0|
| zulässige Offsets des ersten gewöhnlichen Ankers |1719|1057|
| rohes Einanker-AH-Leer (nach Ausschluss leerer Richtungen) |0|0|
| davon vor AH leere Richtung nach Anker |0|2|
| Präfixe durch BAH bis 2 Anker ausgeschieden |0|0|
| Präfixe durch 3 Anker zusätzlich ausgeschieden |0|212|
| Präfixe durch 4 Anker zusätzlich ausgeschieden |194|–|
| Präfixe mit wenigstens einem bestehenden BAH-Pfad |22|4|
| tatsächlich bestehende Ankerpfade |24|5|

Die Ursachen auf allen in diesen Prüfungen verworfenen temporären Ankeroffset-Einfügungen (jeweils erster Widerspruch; durch vorausgehende Propagation ausgesparte Einfügungen werden nicht doppelt gezählt):

| erster Grund | b=11 | b=12 |
|---|---:|---:|
| Einfügungsversuche insgesamt |70.666|7.961|
| rohe Projektion füllt eine ganze Richtung |20.862|2.546|
| erst durch vorige notwendige Löschungen leere Richtung |1.054|71|
| Hall scheitert bereits mit rohen Projektionslisten |11.604|1.305|
| erst nach notwendiger Listenpropagation Hall-leer |4.363|317|
| Summe verworfener Einfügungen |37.883|4.239|
| davon bei insgesamt n=15 gewählten Geraden |33.496|3.904|

Also sind 37.400 von 42.122 unmittelbaren Widersprüchen (88,8 %) an der gemeinsamen 15er-Gesamtstufe verortet. 36.317 (86,2 %) der Widersprüche haben in diesem diagnostischen Sample schon ein **rohes** Projektions- oder Hall-Zertifikat am gewählten Zustand. Die Auswahl der Zustände ist natürlich durch die frühere Propagation beeinflusst. Besonders bemerkenswert sind die tatsächlichen RH-Zeugnisse:

| geometrischer Zeugnistyp auf einem AH-leeren Anker (ggf. nach Propagation) | b=11 | b=12 |
|---|---:|---:|
| drei erzwungene Löcher (t=0) |6500|689|
| sonst vier Punkte, höchstens eine Richtung (t=1) |1761|202|
| sonst fünf Punkte, höchstens zwei Richtungen (t=2) |990|96|
| keines dieser drei kleinen rechten Zeugnisse |6716|635|

Der RH-Kleinzeugnistest ist exakt durch einfaches Zählen der Richtungsmengen der Größe 0,1,2; er findet unter den 17.589 AH-Widersprüchen 10.238 kleine rechte Zertifikate (58,2 %). Er ersetzt AH jedoch nicht allgemein. Einige verbleibende große rechte Zeugnisse sind kleine linke Überlastungen weniger Richtungen (§1.1). Ich behaupte keine vollständige Einteilung in bloße 3–5-Punkte-Formen.

[N] Drei tatsächliche rohe Beispiele aus demselben Teilbaum H=(1,3), mit einem gemeinsamen anfänglichen Baer-Präfix

    6:0 9:0 12:13 21:33 28:43 44:44 47:29
    4:3 14:11 22:4 29:47

- Ankerwahl 24:9,25:9,26:11,31:36: Auf 24:9 sind die physischen Punkte mit Code 49x+y=538,1597,1621 frei, jedoch besitzt keiner eine zulässige offene Richtung. Alle offenen Richtungen haben mindestens einen Offset. Drei erzwungene Löcher, Widerspruch.
- Ankerwahl 24:9,25:9,26:13,42:17: Auf 25:9 weist `CERT_LARGE` im Referenztext 31 freie Punkte aus, deren zulässige Richtungsmengen zusammen genau 28 Richtungen enthalten. Das entspricht links fünf offenen Richtungen mit nur vier möglichen Schnittpunkten; auf dem betroffenen Anker gibt es kein kleines rechtes 3–5-Zeugnis. Alle rohen Einzelrichtungen nichtleer. Ein echtes Mehrfachlastphänomen.
- Ankerwahl 24:9,25:9,26:28,36:11: Die 105 Doppelstellen projizieren auf **alle 49** Offsets der gewöhnlichen Richtung 10. Hier ist bereits die Einzelrichtung unmöglich.

Diese drei Zertifikate sind in `auditgeo.py` aus tatsächlichen Punkten, ohne die Propagationsmasken des C++-Programms, nachgerechnet. Sie zeigen konkret, was den späteren Widerspruch erzeugt: die nahezu vollständige Überdeckung der jeweiligen Richtungspencils durch Doppelstellen der **gesamten** gemischten Wahl. Kein Einzelkappen-Parameter bestimmt diese Menge.

## 5. Ein neuer geometrischer Kopplungstest für die tatsächlich bestehenden Ankerpfade

[H] **Satz KAH (gemeinsame Baer-Schlüssel).** Gegeben S mit b fest gewählten Baer-Kosetten und k gewöhnlichen Ankern (hier b+k=15). Bezeichne die noch fehlenden Baerrichtungen mit V, |V|=14−b, die anderen offenen gewöhnlichen Richtungen mit J'. Nach bisherigen notwendigen Löschungen sei C_j die jeweilige Liste physischer Offsets. Definiere K_g für einen gewählten Anker g als die Menge der Tupel

    ξ=(c_v)_{v∈V}, c_v∈C_v,

mit folgenden zwei Eigenschaften:

1. Die Schnittpunkte der entsprechenden V-Kosetten mit g sind paarweise verschieden und frei.
2. Nach Reservieren dieser |V| Punkte besitzt der bipartite Ankergraph für J' ein linksvollständiges Matching in den verbleibenden freien Punkten.

Dann verlangt jede echte Fortsetzung ein einziges ξ∈⋂_g K_g. Für jedes solche ξ müssen nach tatsächlicher Einfügung der V-Geraden alle Dreierschnitt- und AH-Bedingungen auf sämtlichen gewählten Geraden gelten.

Beweis: Eine Fortsetzung bestimmt in jeder fehlenden Baerrichtung v eine physische Kosette, also dasselbe Offset c_v auf allen Ankern. Deren Schnitte sind verschieden, und die restlichen gewöhnlichen Geraden ergeben das in (2) verlangte Matching. Weder bei der Wahl der Koordinaten auf g noch beim Matching darf c_v unabhängig umnormiert werden. Reservieren und Löschen notwendiger Kanten erhalten eine echte Fortsetzung. Nach tatsächlicher Einfügung gelten wieder §1 und RH. □

Das ist die geometrische Variante von Astras **gemeinsamer Unterstützung ganzer Listen** (Nr. 439): nicht die Dreiparameterfamilie der Lochquadriken, sondern die Projektion der Anker-Transversalmatroide auf die *fehlenden Baer-Offsets*. Sie verlangt keine Enumeration der verbleibenden gewöhnlichen Linien und keinen Gradschwellwert für L2. Die Eingangsgröße ist 14−b, also gerade in der kritischen Stufe zwei oder drei, unabhängig von der Zahl gewöhnlicher Richtungen. In der kurzen Implementierung werden nur die lokalen Schlüssel je Anker und ihre Schnittmenge getestet. Die anschließende Einfügung durchläuft ausschließlich diese gemeinsamen Schlüssel; keine neue große Kappenaufzählung. Ein leerer Schnitt ist ein neues gemeinsames Ankerzeugnis, selbst wenn alle einzelnen Anker ein Matching besitzen.

[N] Vollständige Rechnung für die **29** bestehenden Ankerpfade aus §4:

| | b=11 | b=12 |
|---|---:|---:|
| alte BAH-Pfade |24|5|
| bei erneuter gemeinsamer Unterstützung lokal leer |11|1|
| jede lokale Liste nichtleer, ihr Schnitt leer |3|0|
| übrige Pfade mit Schnitt nichtleer |10|4|
| Summe der lokalen Schlüssel (bis zur ersten leeren Liste) |1334|127|
| Anzahl gemeinsamer Schlüssel über alle Pfade |149|37|
| Schlüssel nach Einfügung der fehlenden Baerlinien und AH aller gewählten Linien |**0**|**0**|

Damit fallen mit KAH rein geometrisch **alle** 432 ausgewählten Teilpräfixe (einschließlich der 26 Präfixe mit früherem BAH-Überleben). Das ist eine vollständige Fortsetzungsaussage für diese Präfixe, aber nicht für die 9 ursprünglichen Wurzeln allein in diesem neuen Prüfer. Deren vollständige Fortsetzungsrechnung aus 365 bleibt als Eingang bestehen. Es gibt keine Suchkappung im KAH-Lauf. Der Gewinn ist ein gemeinsames Ausschlusszeugnis für die kritisch kleinen Restschlüssel, kein neuer Satz, der beliebige nichtebene erste Kappen insgesamt verbietet.

### 5.1 Zweite, algebraisch-geometrische Kontrolle (nicht für den obigen Ausschluss nötig)

[H/Ü] Alternativ kann man in jedem K_g zusätzlich die zwei unbesetzten freien Punkte als tatsächliches Lochpaar wählen. Ein lokaler Eintrag besteht dann aus dem physischen Schlüssel und den zwei Löchern, mit Matching der verbleibenden J'-Richtungen. Ist d=16−b, liefert dieser Eintrag das monische Restpolynom H_g vom Grad d mit diesen zwei Löchern und 14−b Baer-Schnittstellen als Wurzeln. Für ein Paar gewählter gewöhnlicher Anker g,h gilt die aus 350 §2.2 übernommene notwendige Lochbilanz

    G_gh H_g(r_gh) + G_hg H_h(r_hg) = 0.

Die G_gh werden dort als D(g) B_gh^16 mal das Produkt der b bekannten Baerschnittfaktoren geschrieben (mit dem gemeinsamen Vorzeichen auf beiden Seiten). In `tangfac` ist genau dieses Gewicht verwendet. Kein vorzeitiges Einsetzen von d=2. Für jedes lokale Lochpaar werden die Werte von H_g an allen anderen Ankern aus tatsächlichen Wurzeln berechnet; Stichproben verifizieren unabhängig die Auswertung über explizit ausmultiplizierte Koeffizienten. Eine gemeinsame Wahl muss denselben Schlüssel und alle paarweisen Lochbilanzen besitzen. Anschließend dürfen keine noch offenen gewöhnlichen Kandidaten durch eines der ausgewählten Löcher gehen; erneut Matching auf jedem Anker.

[N] Auch dieser unabhängige stärkere Filter (ohne den KAH-Ausschluss als Eingang) bestätigt null Rest: Bei b=11 fallen 11 Pfade an einer lokalen leeren Liste, drei am fehlenden gemeinsamen Schlüssel, acht an der paarweisen Lochbilanz, zwei erst an der tatsächlichen Schlüssel-/Loch-Einfügung mit anschließendem AH. Bei b=12 entsprechend 1,0,3,1. Insgesamt 128.741 lokale Einträge betrachtet, 5.296 Knoten des letzten gemeinsamen Lochpaartests, drei dort vollständig kombinierte Loch-/Baerzuordnungen; null Rest. Der dort vorsorglich programmierte Höchstwert von 50.000 Knoten je Pfad wurde nie erreicht (0 CAP). Dieser Zusatz dient der Anschlussfähigkeit an Nr. 439, der neue geometrische Ausschluss KAH benutzt ihn nicht.

Positivkontrolle: der gewöhnliche reguläre 48-Geraden-Kegelschnitt-Kontrollbogen aus 350/365; künstlich dieselben 14 Richtungen als Baerfaktoren markiert, aber nicht abgeleitet. Bei b=11 und b=12 werden jeweils 32 bzw. 30 der offenen Richtungen mit zwei Kandidaten (einer davon der wirkliche) statt bloßer Einerlisten geführt. Beide Tests bewahren die wirkliche Fortsetzung und liefern je einen gemeinsamen Schlüssel. Keine zusätzliche Untersuchung eines anderen André-Typs.

## 6. Was (7,7) und (6,8) jetzt noch brauchen

[Ü/H] Für (7,7) bleiben nach AS11 und P7 bis auf Vertauschung die Ebenenschnitt-Paare (3,3),(3,4),(3,5),(3,6),(4,4),(4,5),(4,6),(5,5),(5,6). Diese Liste ist nur eine notwendige Größenbeschreibung, keine Behauptung, dass alle Paare realisierbar sind. Für (6,8) bleiben 3≤b_small≤6, 3≤b_large≤7 und Summe ≤11. Beide Klassen werden durch KAH zusätzlich eingeschränkt. Die ersten Kappen der fünf gemischten Markierungen unserer Teilbäume sind alle b=4 und besitzen echte Vierankerpfade ohne zweite Familie. Für (6,8) ist das analog bei b=3 oder 4. Die erste Kappe allein kann die frühe Sperrwirkung nicht liefern.

**Exakte Hürde:** Satz D erklärt und quantifiziert die Kollisionen *innerhalb* einer Normfamilie. Die Widersprüche auf den gewöhnlichen Ankern entstehen aber hauptsächlich durch die gemeinsame Projektion der drei Doppelstellenmengen D₁₁, D₂₂ und D₁₂ (gemischte Schnittpunkte) nach Hinzunahme weiterer gewöhnlicher Anker. Die gemischten Luft-/Kollisionsmengen hängen von der relativen physischen Lage der Offsets ab; sie sind nicht durch die beiden maximalen Ebenenschnitte, die Energiegleichungen der Einzelkappen oder die Normrichtungen allein festgelegt. Selbst in der kleinen Vierertafel liegen nichtkoplanare Vierer mit null, einer, zwei oder drei Verbindungsrichtungen in der anderen Familie vor. Die notwendige Zusatzkopplung wäre eine **uniforme** Schranke, die für jeden relativen Offset der zweiten Familie eine der (RH)-Sperrmengen oder einen leeren gemeinsamen KAH-Schlüssel erzwingt. Das ist hier nicht erreicht.

[V] Der nächste strukturelle Schritt wäre eine geometrische Kontrolle der gemischten Doppelprojektion D₁₂ in den Quotienten-Spreizungen E_P: nicht mehr jede lokale Kappe zählen, sondern untersuchen, wann zwei Normfamilien gleichzeitig dieselben freien Ankerpunkte und Baer-Schlüssel stützen können. Die expliziten RH-Zeugnisse (drei Löcher bzw. fünf Richtungen auf vier Punkten) geben dafür zwei prüfbare Zieltypen. Eine Gleichsetzung „nichteben ⇒ schon bei der ersten Kappe AH-leer“ sollte dagegen aufgegeben werden.

## 7. Prüfer und Reproduktion

Quellen `geo.cpp` (kleine Stichprobe, exakte Trace-Zerlegung, vollständige Ankerpfade, KAH und Zusatzfilter), `quad.cpp` (vollständige Viererrechnung), `auditgeo.py` (unabhängige F₄₉-Arithmetik, echte Punktmengen, Ränge, Matchings, RH-Zertifikate, Viererrechnungen), `roots.txt` (neun konkrete vorhandene Achterwurzeln), `listtest.cpp`, `search.cpp`, `count.cpp` (unveränderte mathematische Hilfsfunktionen aus den früheren Prüfern; alter Programmeinstieg in `listtest.cpp` umbenannt). `ref/` mit exakten Ausgaben, ohne Zeiten. Die Referenzen unterscheiden ausdrücklich einen gezogenen Präfix von allen möglichen Fortsetzungen. Keine neue große Aufzählung, kein anderer Ebenentyp im Ausschluss, keine Repo-Änderung. Das reguläre Positivobjekt kontrolliert die Richtung der notwendigen Bedingungen.

Der vollständige Lauf `PYTHONSAFEPATH=1 sh run.sh` endete mit Rückgabecode 0. Alle vier Referenztexte waren bytegleich, einschließlich des unabhängigen Vergleichs der beiden Vierergrenzen. SHA256SUMS wird vor dem Lauf geprüft; die Ausgaben haben keine Laufzeitangaben.
