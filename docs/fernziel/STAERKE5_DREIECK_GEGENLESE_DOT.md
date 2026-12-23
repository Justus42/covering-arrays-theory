# Fremdgegenlese: Stärke 5 – ergänzbares Dreieck, Synchronisation

23.12.2026 · Dot · Repo nur gelesen · Grundlage: main nach Merge #687. Gelesener Blob von `STAERKE5_DREIECK_FABLE.md`: 2e97ebdf295aa53f65c00c710f83033c54adabd2.

## Teil 1 – Urteil zuerst

**Lemma PR, Lemma U, Satz SY, Folgerung SY′ und die mathematischen Schlüsse aus §5 tragen.** Ich finde keine ergebnisändernde Lücke. Insbesondere trägt der Schritt von sämtlichen flachen Paaren zur Dreierkettenbedingung. Die Bruck-Voraussetzung ist im Original von 1963 verifiziert: Defizienz **2**, Schranke **q > 4**. Es ist keinerlei Körperannahme nötig.

| Aussage | Urteil | Belegart und Bereich |
|---|---|---|
| PR (§2) | trägt; der Zusatz „genau ein flaches Paar“ erst ab q ≥ 5 und bei vorhandener Ergänzung | hergeleitet aus F1, F2, Qvist und Index 1; q ungerade; unabhängig nachgerechnet q=3,5,7,11 |
| U (§3) | trägt, Eindeutigkeit bis auf Umbenennung der neuen Symbole | hergeleitet; q ungerade ≥5 |
| SY (a),(b), alle vier Schritte (§4) | trägt | hergeleitet; q≥4, sofern die gewählten Klassen existieren; kein Einsatz von Bruck |
| SY′ (§4) | trägt | Original von Bruck geprüft; FL ⇒ SY für jedes q≥5, Eindeutigkeit/PR nur für ungerades q≥5 |
| Tangentenform TB (§4) | trägt; „q−1 Tangenten“ präzisieren: gemeint sind Nicht-V-Tangenten | hergeleitet; geometrische Lesart bei vorhandener Ableitungsebene |
| §5, Punkte 1–5 | tragen; in Punkt 5 müssen die drei Punkte in verschiedenen Spalten liegen | hergeleitet aus U, PR, NC, S5; q ungerade ≥15 |
| Stand des Fernziels | **keine allgemeine Lösung von (E)**, kein neuer CAN-Ausschluss | bislang nur Kriterium und bedingter Ausschluss |

Keine Behauptung über Neuheit von PR/U/SY; keine Lean-Formalisierung, kein neuer Tabellenwert. Die Quellen der Gegenlese sind [STAERKE5_DREIECK_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_DREIECK_FABLE.md), [STAERKE5_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_FABLE.md) (Nr. 358), [STAERKE5_GEGENLESE_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/STAERKE5_GEGENLESE_DOT.md) sowie Nr. 357, [T4_X_EBENE_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_X_EBENE_FABLE.md), §1 für F1/F2 und Qvist. Zeilennummern beziehen sich auf das beauftragte Dreieck-Dokument.

### 1. Rahmen (§1, Z. 36–43)

Ein Index-1-OA(q³;3,q,q) liefert q² Punkte und q³ Kreise mit jeweils einem Punkt von jedem Erzeuger. Zwei verschiedene Kreise haben maximal zwei Punkte gemein. Durch P gehen genau q² Kreise. Fixiert man P und zwei weitere Spalten, liefert Index 1 genau einen Kreis mit jedem vorgegebenen Paar von Symbolen; das verkürzte Z_P ist also ein OA(q²;2,q−1,q). Eine Linie an P, q nur in P zusammenstoßende Kreise, enthält auf jedem anderen Erzeuger alle q Symbole genau einmal. Eine Klasse ist eine Partition in q solche Linien. Alle Begriffe haben damit die benutzten Inzidenzeigenschaften.

Ist eine Spalte ω ergänzt, zerlegt sie Z_P in q Linien. Die Berührbüschel der vollständigen Laguerre-Ebene sind eine zweite Partition; verschiedene Klassenlinien beider Partitionen schneiden sich in einem Kreis. Lemma Z2 der Nr. 358 (bereits gegengelesen) sagt genau, dass es keine dritte Partition gibt. Das ist bei PR/U **ohne** Bruck verfügbar, weil dort eine Ergänzung schon vorausgesetzt ist. Ohne vorhandene Ergänzung siehe Abschnitt 5 unten.

Auch die Farbformulierung (Z. 41) stimmt: Eine q-Färbung, in der Kreise mit zwei gemeinsamen Punkten verschiedene Farben tragen, ist auf jeder q-elementigen Faser eines nichtparallelen Punktpaars bijektiv. Genau das sichert alle Tripelprojektionen, die die neue Koordinate benutzen. Die alten Tripel sind bereits eindeutig. Damit keine stillschweigende Zusatzbedingung auf die Größen der Farbklassen.

### 2. Lemma PR (§2, Z. 47–59)

**Herleitung der Grundgleichung.** Fixiere c, verschiedene P,P' auf c und c_1≠c in der gewählten Linie L bei P. Der Kreis c_1 überschneidet sich mit c nur in P. Seine q−2 alten Punkte außerhalb von P und des Erzeugers von P' liegen jeweils auf genau einem Kreis c_2 der Linie L' bei P'; keiner dieser Kreise ist c. Umgekehrt sind dies genau die erfassten gemeinsamen Punkte, mit 0,1 oder 2 pro c_2. Deshalb

    n₂+n₁+n₀=q−1
    2n₂+n₁=q−2.

Insbesondere ist flach gleichbedeutend mit Profil (0,q−2,1). Das Argument gilt schon in einer Fastebene.

**Alle vier Fälle in der ergänzten Ebene:**

- **(ω,ω)** (Z. 53): c, c_1, c_2 enthalten denselben neuen Punkt Ω. Da verschiedene vollständige Kreise höchstens zwei Schnittpunkte besitzen, haben c_1,c_2 nach Entfernen von Ω höchstens einen alten Schnittpunkt. Die Grundgleichung gibt das flache Profil.

- **(Büschel,Büschel)** (Z. 55): c_1 berührt c in P; P' liegt deshalb nicht auf c_1. In dem Berührbüschel an P' ist nach F2 genau ein Berührer von c_1, nämlich c. Die q Punkte von c_1 außerhalb des Erzeugers von P' werden von diesem Büschel einfach überdeckt. c verbraucht P; die restlichen q−1 Punkte liegen paarweise auf (q−1)/2 Kreisen. Genau einer dieser Paare enthält den neuen ω-Punkt von c_1. Beim Rückgang zu N fällt genau dieser Schnitt weg, sodass n₂=(q−3)/2, n₁=1, n₀=(q−1)/2. Kein Fall mit einem weiteren Berührer fehlt.

- **(Büschel,ω)** (Z. 57): c_1 berührt c in P, liegt weder auf P' noch Ω=ω(c). In der **projektiv vervollständigten Ableitung bei P'** ist c_1 ohne seinen Punkt auf dem Erzeuger von P' zusammen mit dem Fernpunkt V ein Oval. Dies gilt, weil eine Kreisgerade maximal zwei Ovalpunkte außerhalb von V besitzt, eine Erzeugergerade genau einen solchen Punkt plus V und die Ferngerade nur V. Der Punkt Ω außerhalb des Ovals besitzt eine Tangente c; Qvist liefert genau eine weitere. Die Erzeugergerade durch Ω ist Sekante, keine Tangente, also ist die zweite Tangente ein Kreis aus L' minus c. Die q−1 zu P' und Ω nichtparallelen Punkte von c_1 werden von den q Kreisen durch P',Ω jeweils genau einmal getroffen (Index 1); c verbraucht P, der andere Berührer einen Punkt. Es bleiben q−3, aufgeteilt in Zweiergruppen. Auf dem neuen Erzeuger gibt es keinen Schnitt von c_1 mit einem Kreis aus L'. Das ergibt das geforderte Profil.

- **(ω,Büschel)** (Z. 59): c_1 enthält P und Ω, aber nicht P'. c schneidet c_1 genau in P,Ω und ist folglich kein Berührer. Nach F2 enthält L' genau einen Berührer d≠c. Die q zu P' nichtparallelen Punkte von c_1 werden einfach überdeckt; zwei davon liegen auf c, einer auf d, q−3 liegen paarweise auf übrigen Kreisen. Der einzige neue Punkt von c_1 liegt auf c, daher gehen keine der übrigen Schnittpunkte beim Entfernen von ω verloren. Wieder genau das geforderte Profil.

In den letzten drei Fällen ist n₂=(q−3)/2; für q≥5 ungerade positiv. Somit ist **bei jeder Wahl von c und jedem zulässigen c_1** genau (ω,ω) flach. Insbesondere für jedes Paar nichtparalleler Punkte P,P' ist genau das Paar der ω-Klassen flach (die Klassenprüfung verlangt alle q gemeinsamen Kreise). Bei q=3 dagegen sind alle vier Paare flach. F2 ist bereits als feldfreie Folgerung der ungeraden Bündelzählung verifiziert; Qvist wird ausschließlich in einer tatsächlich vorhandenen projektiven Ebene ungerader Ordnung benutzt. Weder Miquel noch Desargues noch eine bisher nicht existierende Ergänzung vorausgesetzt.

### 3. Lemma U (§3, Z. 65–69)

**Geprüft:** Angenommen, zwei Ergänzungen ω und ω' existieren. In der zunächst gewählten Ebene N+ω ist die lokale ω'-Partition entweder die ω- oder die Büschelklasse (Z2). Würde sie an einem Punkt P vom Büscheltyp sein, wähle einen Kreis c durch P und einen anderen Punkt P' auf c. Die beiden ω'-Linien durch c an P,P' teilen global denselben ω'-Wert, also sind sie flach. Nach PR ist das unmöglich, weil die erste eine Büschellinie ist. Damit ist an **jedem** P die ω'-Partition gerade die ω-Partition.

Der letzte Schluss von lokalen Partitionen auf globale Farben ist nicht zirkulär: Die q² Kreise einer ω-Faser sind in der affinen Ableitung an Ω nichtvertikale Geraden. Man wähle c und c_1 mit demselben ω-Wert und einem alten gemeinsamen Punkt; dies ist möglich, weil durch Ω und einen alten Punkt von c weitere q−1 Kreise gehen. Die beiden sind in der Ableitung zwei sich schneidende, also nichtparallele Geraden. Jede weitere Kreisgerade dieser Faser trifft mindestens eine der beiden. Diese Schnitte liegen an alten Punkten. Die lokale ω'-Partition zeigt dort jeweils denselben ω'-Wert, also besitzt die ganze ω-Faser einen gemeinsamen ω'-Wert. Beide Fasern umfassen q² Kreise, folglich sind sie identisch. Nur die Benennung der neuen Symbole bleibt frei. 

**Schärfe:** Für q=3 bestätigt mein unabhängiger Prüfer vier Ergänzungen bis auf Umbenennung (siehe §7); q=4 entnehme ich die zwei Ergänzungen der geprüften Repo-Rechnung, nicht einem neuen Vollsuchlauf. Die Einschränkung q ungerade ≥5 ist in U wesentlich. Keine Bruck-Anwendung und keine Annahme der Eindeutigkeit der Laguerre-Erweiterung selbst.

### 4. Satz SY (§4, Z. 73–97): alle Schritte

**Notwendigkeit (a), Z. 82:** Alle drei Kreise einer Kette c_1∼_P c∼_{P'}c_2 tragen dieselbe Zusatzfarbe. Daher können c_1,c_2 sich alt höchstens einmal treffen, und im Treffpunkt Q liegen sie in derselben dortigen Farbklasse. P≠P' schließt c_1=c_2 automatisch aus: Ein Kreis in beiden Linien würde zwei Punkte mit dem Zentrum gemeinsam haben.

**Hinrichtung (b):**

1. Z. 84–86: S⁺(c) umfasst c und an seinen q Punkten jeweils q−1 verschiedene andere Kreise; sie können nicht doppelt vorkommen, da sie c nur einmal treffen. Seine Größe ist q²−q+1. Innerhalb desselben Bündels gilt die geforderte Eigenschaft definitorisch; bei verschiedenen Bündeln genau nach SY. Also treffen sich zwei verschiedene Kreise von S⁺(c) höchstens einmal und, wenn sie sich treffen, gehören sie im Schnittpunkt zur gleichen gewählten Linie.

2. Z. 88–90: Sei c_1∼_P c und Q∈c_1 ∖ {P}. Q liegt nicht auf c. Von den q Punkten von c ist genau einer zu Q parallel, für jeden der übrigen q−1 gibt es genau einen Kreis der betreffenden Linie von c durch Q. Diese Kreise sind verschieden, da jeder c nur in einem Punkt trifft. Einer davon ist c_1. Aus Schritt 1 sind sie paarweise in der gewählten Linie M_Q an Q. Diese enthält genau einen weiteren Kreis d_Q. Die q−1 gefundenen Kreise erschöpfen sämtliche Punkte von c, die nicht zu Q parallel sind. d_Q kann keinen davon treffen, weil er die anderen Kreise der M_Q nur in Q trifft; den zu Q parallelen Punkt von c kann er ebenfalls nicht treffen. Somit d_Q∩c=∅. Die q−1 so gefundenen d_Q sind verschieden, weil jeder c_1 genau in Q trifft. An P stimmen die Linien von c und c_1 überein; an allen anderen Punkten von c_1 gibt es genau diesen einen neuen Kreis. Folglich S⁺(c_1) ∖ S⁺(c)={d_Q}, Größe q−1, und die Vereinigung F hat q² Elemente. Der spiegelbildliche Schluss gibt die Kreise p_{P'} von S⁺(c) ∖ S⁺(c_1), alle disjunkt zu c_1. Die Rollen von d_Q und p_{P'} sind damit separat festgelegt.

3. Z. 92–95: Es bleibt nur der Vergleich d_Q gegen p_{P'}. Wenn Q nicht zu P' parallel ist, enthält die Linie von c an P' genau einen Kreis e durch Q. e∈M_Q (Schritt 2). Er ist weder p_{P'} (der c_1 nicht trifft) noch d_Q (der c nicht trifft). Die Kette p_{P'}∼_{P'}e∼_Qd_Q hat zwei verschiedene Scharnierpunkte. SY erzwingt die Eigenschaft.

   **Parallelfall nachgeprüft:** Wenn Q zu P' parallel ist, liegt auf der gewählten Linie von c an P' außer c und p_{P'} zu jedem Q'∈c_1 ∖ {P,Q} genau ein e_{Q'}. Der Fall P' parallel P kommt nicht vor, weil beide verschiedene Punkte auf c sind. Diese q−2 Kreise sind paarweise verschieden und gehören zu S⁺(c_1), weil sie in M_{Q'} liegen. Jeder trifft d_Q also höchstens einmal. Die q−1 zu P' nichtparallelen Punkte von d_Q werden von der Linie von c an P' einfach überdeckt, und keiner liegt auf c. Der Kreis p_{P'} kann höchstens zwei verbrauchen, also bleibt mindestens q−3≥1 bei q≥4. Es gibt ein e_{Q'} und einen gemeinsamen Punkt R mit d_Q. Nach Schritt 1 sind e_{Q'}∼_R d_Q. R≠P' wegen d_Q∩c=∅. Auf die Kette p_{P'}∼_{P'}e_{Q'}∼_R d_Q ist SY anwendbar. Damit ist auch dieser kritische Fall vollständig abgedeckt. Genau hier geht q≥4 ein.

4. Z. 97: Durch einen Punkt Q laufen höchstens q Kreise von F, denn sind mehrere vorhanden, besitzen sie paarweise dieselbe σ_Q-Linie nach den Schritten 1 und 3. Andererseits umfasst F genau q² Kreise zu je q Punkten, also q³ Punkt-Kreis-Inzidenzen über insgesamt q² Punkten. Jeder Punkt hat folglich genau q dieser Kreise, und sie bilden die gesamte gewählte σ_Q-Linie. Jede weitere Relation ∼ vom Ausgangskreis eines solchen Bündels bleibt daher in F. Da F aus zwei verbundenen Sternen besteht, ist F genau eine Zusammenhangskomponente des ∼-Graphen auf Kreisen. **Für jeden Kreis** kann man einen Nachbarn c_1 wählen, weil eine Linie q≥4 Elemente besitzt. Der Konstruktion entsprechend haben also alle Komponenten q² Kreise; damit gibt es q Komponenten und jede ist paarweise höchstens einmal schneidend. Deren Nummer ist eine Ergänzung. An jedem Punkt ergibt die Komponentenpartition die gewählte Klasse σ_Q. Weder Transitivität von ∼ noch eine schon existierende globale Farbe ist vorausgesetzt.

**Urteil:** SY trägt vollständig. Der Beweis hängt nicht an ungeradem q, nicht an Bruck und nicht an Nr. 358 außer der Terminologie. Der Klassensatz für q=3 wird hier nicht als allgemein bewiesen; die dortige volle Berechnung des Modells stimmt mit der Quelle.

### 5. Folgerung SY′ (§4, Z. 99–103) und Bruck 1963

**Bruck im Original geprüft, nicht nur aus Referaten.** R. H. Bruck, *Finite nets. II. Uniqueness and imbedding*, Pacific J. Math. 13 (1963), 421–457, [Original-PDF](https://msp.org/pjm/1963/13-2/pjm-v13-n2-p05-s.pdf), [DOI](https://doi.org/10.2140/pjm.1963.13.421). Die einschlägigen Stellen sind §4, die Definition (4.1) des pseudo-net graph, (4.17) mit p(x)=x⁴/2+x³+x²+3x/2 (S. 441), Theorem 4.3 und insbesondere das anschließende Korollar auf S. 446–447. Die letztere Aussage liefert eine eindeutige Einbettung des ursprünglichen Netzes in die affine Ebene der gleichen Ordnung, wenn n>p(d−1), wobei d die **Defizienz des ursprünglichen Netzes** ist; im Satz selbst ist d der Grad seines Komplementgraphen.

Anwendung, ohne irgendeine Zahlentheorie:

| Parameter | hier |
|---|---:|
| Netzknoten = Kreise durch festen P | q² |
| Ordnung n | q |
| Grad k (alte Parallelklassen) | q−1 |
| Defizienz d=n+1−k | 2 |
| p(d−1)=p(1) | 4 |
| Bedingung n>p(d−1) | q>4 |

Die Linien des ursprünglichen Netzes entstehen aus den q−1 nicht zu P parallelen Erzeugern. In jedem sind q disjunkte Symbolfasern, jede mit q Kreisen. Zwei Fasern aus verschiedenen Erzeugern schneiden sich in genau einem Kreis (OA-Axiom). Somit handelt es sich wirklich um das von Bruck geforderte Netz, nicht bloß ein Teilnetz. Nach Bruck gibt es die zwei fehlenden Parallelklassen; jeder alte Netz-unkonnektierte Paarpunkt liegt auf genau einer ihrer Linien. Die Komplementstruktur ist daher ein **q×q-Gitter**: Linien derselben Parallelklasse sind disjunkt, Linien verschiedener Klassen besitzen genau einen Knoten gemeinsam. Jede Menge von wenigstens drei gegenseitig unverbundenen Kreisen liegt in einer der Gitterlinien; jede q-elementige unverbundene Menge ist eine volle solche Linie. Zerlegungen in q solcher Linien sind genau die beiden Parallelklassen. Daher insbesondere gibt es bei jedem Punkt **genau zwei** Klassen ohne bereits vorhandene Laguerre-Ergänzung.

Keine Primzahlpotenz nötig; der Satz ist für jedes ganzzahlige q≥5 anwendbar, auch gerade q≥6, falls ein solches OA existiert. Für q=4 gilt die strikte Schranke nicht; Bruck erwähnt selbst am Ende §6 (S. 455) die zwei unterschiedlichen komplementären Graphen für Ordnung 4, darunter die zyklische Lateinquadrat-Ableitung, die nicht dieser Netztyp ist. Brucks Eindeutigkeit betrifft die **lokale affine Netzeinbettung**, nicht die Ergänzung der Fastebene insgesamt. Folgerung SY′ plus PR und U leisten erst diese globale Aussage.

**FL ⇒ SY.** Z. 103: Angenommen, alle nichtparallelen gewählten Klassenpaare sind flach. Eine Kette mit P≠P' hat dadurch höchstens einen Schnittpunkt Q zwischen ihren Endkreisen. Ist Q vorhanden, liegt er nicht auf c: Sonst hätte wenigstens ein Endkreis einen zweiten Punkt auf c. Die q−1 Kreise von S⁺(c) durch Q stammen aus den q−1 zu Q nichtparallelen Punkten von c. Sie sind verschieden und dank FL paarweise unverbunden im Netz bei Q. Mit q−1≥3 gehören sie zu einer einzigen Gitterlinie L. Falls L die gewählte Parallelklasse ist, ist die zweite SY-Bedingung erfüllt.

Andernfalls trifft L genau die q gewählten Linien an Q jeweils einmal. Insbesondere liegen die q−1 betrachteten Kreise e in verschiedenen gewählten Linien M_e. Jede M_e liefert q−1 weitere Kreise f, alle außerhalb L und in verschiedenen M_e disjunkt gezählt. FL an den zwei Punkten von e, nämlich Q und seinem Schnittpunkt mit c, erzwingt |f∩c|≤1, denn c und f sind in den beiden gewählten Linien von e. Es gäbe also mindestens (q−1)² Kreise außerhalb L durch Q, die c höchstens einmal treffen.

Die Gesamtzahl der Kreise durch Q, die c zweimal treffen, ist exakt C(q−1,2): Man wählt zwei der q−1 nichtparallelen Punkte von c und nutzt Index 1, und kein Kreis durch Q kann c dreimal schneiden. Außerdem liegen auf L mindestens q−1 Kreise, die c genau einmal treffen (die e). Folglich sind höchstens

    q² − C(q−1,2) − (q−1) = (q²+q)/2

Kreise außerhalb L verfügbar, die c höchstens einmal treffen. Das widerspricht (q−1)²>(q²+q)/2 äquivalent q²−5q+2>0; bei q=5 ist 16>15, ab dann wächst die Differenz. Die Wahl muss daher L sein. **Der gesamte FL⇒SY-Schluss ist feldfrei und paritätsfrei.** Umgekehrt folgt FL schon definitorisch aus SY. Zusammen mit Satz SY, PR und U folgt die formulierte Äquivalenz für ungerade q≥5 samt Eindeutigkeit. Es gibt keine Lücke bei q=5 und kein implizites Rechnen im Körper.

**Wo genau Bruck nötig ist:** im Rahmen §1 Z. 40 nur für die Aussage „ohne vorhandene Ergänzung zwei Klassen“; in §4 Z. 99–103 für die Gitterstruktur (aus der der entscheidende Zählwiderspruch folgt); in Z. 113 optional für die geometrische Interpretation TB im noch nicht ergänzten Fall; ebenso für die unbedingte Definition des flachen Graphen in Z. 115–117. PR/U/SY und die Z2-Anwendung in NC/S5 brauchen keine Bruck-Einbettung. Die lokale Bruck-Einbettung darf nicht mit dem offenen (E) verwechselt werden.

**Tangentenform TB (Z. 107–113).** SY ⇒ TB ergibt sich durch die q−1 Kreise c_U über den verschiedenen Punkten U∈K, die sich über Q=W treffen. Umkehrung: In der σ_W-Linie von c_U sind genau diese q−1 Kreise plus ein zusätzlicher d. Die q−1 Kreise erschöpfen die zu W nichtparallelen Punkte von K. Der zusätzliche d darf keinen davon treffen und ist daher zu K disjunkt. Jeder andere Kreis der Linie ist ein anderes c_{U'}, womit die SY-Kettenbedingung gilt. Damit trägt TB auch hier. Bei geometrischer Lesart: Die projektive Dualvervollständigung des Netzes identifiziert die zwei fehlenden Parallelklassen mit den beiden zusätzlichen Geraden durch den ausgezeichneten Fernpunkt V (wie bereits in der Gegenlese zu Nr. 358 erläutert). Die q−1 Punkte des Außenkreises auf den verbleibenden Erzeugern plus V bilden einen q-Bogen. Der Vollpunkt R ist außerhalb des Bogens. Alle ursprünglichen Erzeugergeraden durch V sind Sekanten; also liegt R auf einer der zwei verbleibenden Geraden. Beim Hinzufügen von R entstehen keine Dreiersekanten, wenn die q−1 Nicht-V-Tangenten des Bogens durch R laufen: zusammen mit der Tangente in V sind dies q Tangenten durch R, die sämtlichen q Bogenpunkten entsprechen. Ein zweiter solcher Punkt R' hätte nach Hinzufügen von R mindestens q−2 Tangenten des Ovals, weil höchstens die Verbindungsgerade durch beide den Status wechselt. Qvist schließt q−2>2 aus für q≥5 ungerade.

**Präzisierung K1 (niedrig):** Z. 113 sollte ausdrücklich „q−1 Tangenten, deren Berührpunkt nicht V ist“ sagen. Einschließlich der Tangente in V sind es q Tangenten; „q−1 Tangenten“ wörtlich als Gesamtzahl wäre irreführend. Die benutzte Zählung und Eindeutigkeit bleiben unverändert.

### 6. §5 – Folgerungen im Code (Z. 119–127)

1. **Kanonische Spalten:** U macht jede vorhandene Ergänzung auf N(X,Y) eindeutig bis auf Umbenennung. PR und Z2 zeigen, dass entlang aller nichtparallelen Punktpaare nur ihre Klassenzuordnung flach ist. Über Z(X,Y,W) ist also die markierte Klasse eindeutig, nicht notwendig ein kanonischer Zahlenname für ein einzelnes Symbol.

2. **Schubfach:** Wenn die drei entsprechenden Schichten ergänzbar sind, markiert D_X auf demselben Z die zwei verschieden ausgezeichneten Klassen von N(X,Y) und N(X,W). D_Y muss nach NC die von N(X,Y) und N(Y,W) verschieden markieren. Damit tragen N(X,W) und N(Y,W) dieselbe Klasse, was in D_W nach NC unmöglich ist. Genau die drei Anwendungen von NC haben Stärke 4, q+1 Spalten, gültige vollständige lokale Ergänzungen und q≥15 ungerade. Kein zusätzlicher Einsatz von RS, und RS-Artigkeit aller drei D würde als hinreichende Voraussetzung die Ergänzbarkeit sichern. Die Formulierung ist als Konditional zu lesen, nicht als unbedingter Struktursatz über beliebige D.

3. **Nur Schichten:** N(X,Y) ist in der Tat gleichzeitig Schicht von D_X und D_Y; D_X hat q⁴ Kreise und relativ zum vollen C gibt es (q−1)q⁴ äußere Wörter, entsprechend für D_Y. Die Vermutung, dass solche Schichten ergänzbar seien, genügt für drei Fastebenen eines Dreierschnitts. Sie ist eine Einschränkung der allgemeinen (E)-Vermutung, nicht bewiesen; „schwächer“ bedeutet hier logisch durch (E) impliziert, nicht Nachweis *echt* schwächer.

4. **Mantel:** Die Vertices des Graphen sind m=q(q+2) Punkt-Symbol-Paare. Zwischen Punkten desselben Erzeugers gibt es per Definition keine Kante, also hat jedes Dreieck drei verschiedene Spalten. Satz S5 aus Nr. 358 schließt genau solche Dreiecke aus. Somit ist die Zahl ergänzbarer Fastebenen ≤floor(m²/4), und die Gesamtzahl (je Spaltenpaar q²) ist

       T=q²·C(q+2,2)=q²(q+2)(q+1)/2.

   Bei ungeradem q ergibt Subtraktion exakt

       T−floor(q²(q+2)²/4)=(q³(q+2)+1)/4.

   Division durch T gibt q/[2(q+1)] plus einen positiven Korrekturterm. Für q=15 ist T=30.600, floor(m²/4)=16.256, Differenz 14.344, **korrekt**. Es ist eine notwendige Bedingung an einen *hypothetischen* Code, kein Existenzbeweis nicht ergänzbarer Fastebenen ohne die Codeannahme. Um durch Mantel ein ergänzbares Dreieck zu erzwingen, braucht man mehr als floor(m²/4) Kanten, genauer mindestens floor(m²/4)+1.

5. **Nachbarschaften:** Dreiecksfreiheit gibt unabhängige Nachbarschaften. Die behauptete Vollständigkeit des q-Bogens von N(Y,W) außerhalb X ist die Folgerung 4 von Nr. 358 mit entsprechend vertauschten Namen. Dort wurde die gemeinsame projektive Ebene über Z in meiner Gegenlese expliziert und die beiden möglichen Erweiterungspunkte-Geraden wurden durch K″ ausgeschlossen. Damit trägt der übernommene Schluss, wenn X,Y,W in drei verschiedenen Spalten liegen. **Präzisierung K2 (niedrig):** Zwei Nachbarn Y,W von X können auf demselben Erzeuger liegen. Dann sind sie zwar nicht benachbart, aber N(Y,W) bzw. Z(X,Y,W) ist gar nicht als zweifach bzw. dreifach verkürzte Fastebene definiert. In Z. 127 daher nach „Sind … ergänzbar“ ergänzen: „und liegen Y und W in verschiedenen Spalten“. Keine Auswirkung auf Dreiecksfreiheit oder Mantel.

**Weitere kleine Redaktionspräzisierung K3:** In Z. 51 und Übersicht die Aussage „genau ein flaches Paar“ immer mit q≥5 ungerade und vorhandener Ergänzung lesen. Die Profilformel selbst stimmt auch bei q=3. In der Codeform von Z. 117 sind die beiden nichtzentralen Wörter gemeint; „genau vier“ Übereinstimmungen ist korrekt (verschiedene Wörter treffen höchstens viermal). Weder die trivialen zentralen Paare noch eine Aussage „mindestens vier einschließlich des Zentrums“ sind beabsichtigt.

### 7. Unabhängiger kleiner Prüfer

Eigener Python-Code, ohne die Repo-Prüfer zu lesen oder aufzurufen: Die Fastebene besteht aus den Werten aller Quadrate aX²+bX+c über F_q (einschließlich der Polynome kleineren Grades) an q Stellen; die erste Zusatzklasse ist durch gleichen Leitkoeffizienten, die zweite durch gleiche Ableitung am Fixpunkt gegeben. Die Unverbundenheit, Liniengrößen und ihre Kreuzungen werden unmittelbar an den Wortarrays nachgerechnet. Das Modell ist miquelsch und dient nur zur Kontrolle der feldfreien Argumentation.

Für q=3,5,7 prüft das Programm sämtliche c, sämtliche ungeordneten Paare von Punkten darauf und sämtliche c₁≠c in jeder der vier Linienpaarungen. Für q=11 prüft es c=0, aufgrund Polynomtranslationssymmetrie ein Vertreter aller Kreise, und zusätzlich wie bei den übrigen q alle nichtparallelen Punktpaare und alle q gemeinsamen Kreise für FL. Die umgekehrte Reihenfolge der beiden Punkte wird durch die beiden gemischten Fälle mitgetestet (in dieser Modellfamilie auch Symmetrie durch affinen Koordinatenwechsel). Die Zahl der geprüften Profile ist q³·C(q,2)·(q−1) je Typ für q=3,5,7.

| q | Profil (ω,ω) | Profil jedes übrigen Typs | Anzahl Einzelprofile je Typ | FL-Paare je nichtparallelem Punktpaar |
|---:|---|---|---:|---|
| 3 | (0,1,1) | (0,1,1) | 162 | alle 4 |
| 5 | (0,3,1) | (1,1,2) | 5.000 | nur ω,ω |
| 7 | (0,5,1) | (2,1,3) | 43.218 | nur ω,ω |
| 11 | (0,9,1) | (4,1,5) | 550 (Nullkreis) | nur ω,ω |

Vollständiger FL-Test über 27, 250, 1.029 bzw. 6.655 nichtparallele Punktpaare. Für q=3 zusätzlich alle 2⁹=512 Klassenwahlen: FL besteht bei 512, SY bei genau 4, und alle 4 liefern tatsächlich drei q²-elementige Komponenten, paarweise nur in höchstens einem Punkt schneidend. Für q=5,7,11 erzwingt die nachgerechnete FL-Tabelle bereits eindeutig nur die ω-Wahl. Für Mantel bestätigte der Prüfer bei q=15,17,19,21 die exakten Aufrundungen. Kein zufälliges Sampling.

Der Prüfer kann kein nichtmiquelsches oder nicht ergänzbares ungerades Objekt ausschließen; dies ist eine Modellkontrolle, keine Alternative zum obigen Handbeweis. Die ursprüngliche Eigen-Gegenlese und ihre bekannten negativen Zusatzchecks wurden hier nicht erneut gegen alle Ausgaben ausgeführt.

## Teil 2 – Was sich ergibt (drei Ansatzpunkte, keine weiteren Beweise)

1. **SY′ macht den CSP-Test für eine vollständig gegebene Fastebene wesentlich kleiner.** Meine Empfehlung wäre, nicht erneut q³ Kreisfarben aus einem q-elementigen Alphabet zu erraten: Jedes P erhält ein Bit x_P für die zwei durch Bruck gegebenen Klassen. Jede nichtflache Wahl (a,b) verbietet in 2-SAT genau (x_P=a UND x_{P'}=b). Das ist eine direkte operationalisierte Lesart von SY′; ein Implikationsgraph auf 2q² Literalen entscheidet das Problem exakt, einmal die FL-Tabelle aufgebaut. Das passt auch zur [Notiz 141, §1.1–1.2](https://github.com/anthropics/crypto-notes/blob/main/notes/000141-simple-tractable-csp-algorithm/tex/intro.tex): dort werden konsistente lokale Tabellen modulo Primzahlen geprüft; der Text nennt ausdrücklich die Traktabilität der Mehrheitsrelationen wie 2-SAT und Stufe 3 für Boolesche tractable languages von Stelligkeit höchstens 3. Ich sehe daher **keinen Grund, für vollständige ungerade q den modularen q-Färbungs-Test zu bevorzugen**. Das komprimierte System hat überall nur zwei Werte und binäre Bedingungen; Stufe 3 modulo 2 bietet eine alternative Kontrolle, 2-SAT vermeidet die großen Tabellen. Nicht behauptet wird, dass Stufe 3 in der ursprünglichen q-wertigen Kreisfärbung alle ungeraden Gegenbeispiele ausschließt.

2. **Für einen nur teilweise bekannten OA könnten die Tabellen aus Notiz 141 weiterhin einen echten Zusatznutzen haben (vermutet).** Dort ist die FL-Tabelle noch nicht vollständig, unter Umständen sind nicht einmal alle Z_P bekannt. Ein Forschungsansatz wären gekoppelte Variablen für partielle Kreisbelegungen und die Klassenbits der bereits vollständigen Ableitungen. Ein erzwungenes widersprüchliches Paar von Implikationspfaden wäre ein informatives Zertifikat gegen jede Laguerre-Ergänzung; marginale Konsistenz könnte schon Kandidaten für nicht aufgelöste Relationen beseitigen. Bezug zu [CSP_KONSISTENZ_Q4_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/CSP_KONSISTENZ_Q4_OPUS.md), §§2–5: Dort wirkt der q-wertige Test, weil die lokalen Klassen teilweise fehlen – genau das kann die auf Bruck beruhende Bool-Kompression nicht für q=4 leisten. Nicht erwiesen ist ein einheitliches kleines k für die gekoppelten *unbekannten* Geometrien.

3. **Testobjekt: von zwei oder drei vollständigen Ableitungen ausgehen, nicht von q³ beliebigen Kreisen (vermutet).** In kleiner Ordnung zunächst zwei kompatibel verklebte OA(q²;2,q−1,q)-Fasern an nichtparallelen Punkten P,P' suchen (q gemeinsame Kreise, alle sonstigen Kreise höchstens zwei gemeinsame Punkte). Die lokalen Gitter sind dann fest. Als Suchfilter im Teilobjekt entweder alle vier Klassenpaare für P,P' durch (1,1,2)-Tripel ausschließen oder mit mehreren solchen Fasern eine unerfüllbare 2-SAT-Instanz herstellen. Weitere OA-Tripelbedingungen auf der Teilmenge strikt überprüfen. Falls das gelingt, wäre es ein echtes partielles Nicht-Ergänzbarkeitszertifikat für eine volle Laguerre-Ebene. **Nicht automatisch** wäre es ein vollständiges nicht ergänzbares OA(q³;3,q,q); dazu müsste das Teilobjekt noch zu einer vollen Fastebene vervollständigbar sein. Ein Suchstart in Ordnung 25 oder 27 mit nichtdesarguesschen lokalen Ebenen ist plausibel. Unterhalb dessen liefern die bekannten miquelschen Beispiele nur Positivkontrollen; künstlich an einem Punkt die falsche Klasse festzuschreiben ergibt ein widersprüchliches Klassen-CSP, aber kein nicht ergänzbares Geometrieobjekt. Ich habe keinen solchen echten ungeraden Kandidaten konstruiert.

---

### Anlage: eigener Prüfer (Python, Standardbibliothek)

Ausführung: den folgenden Code als `check.py` speichern und `python3 check.py` aufrufen. Die kompakte Ausgabe oben wurde selbst erzeugt.

```python
from itertools import product, combinations
from collections import Counter
def run(q, orbit_only=False):
    coeff=list(product(range(q),repeat=3))
    rows=[tuple((a*x*x+b*x+c)%q for x in range(q)) for a,b,c in coeff]
    n=len(rows)
    I=[[sum(x==y for x,y in zip(r,s)) for s in rows] for r in rows]
    assert len(set(rows))==q**3 and all(I[i][j]<=2 for i in range(n) for j in range(i))
    # Derive two partitions independently directly from polynomial coordinates.
    # c in row = polynomial constant, not circle label in the prose.
    blocks={(x,y,kind):{} for x in range(q) for y in range(q) for kind in (0,1)}
    for i,(a,b,c) in enumerate(coeff):
        for x,y in enumerate(rows[i]):
            for k,val in enumerate((a,(2*a*x+b)%q)):
                blocks[x,y,k].setdefault(val,[]).append(i)
    for d in blocks.values():
        assert len(d)==q and all(len(L)==q and all(I[i][j]==1 for i,j in combinations(L,2)) for L in d.values())
    for x,y in product(range(q),repeat=2):
        for L in blocks[x,y,0].values():
            for M in blocks[x,y,1].values():
                assert len(set(L)&set(M))==1
    def line(i,x,k):
        a,b,_=coeff[i]; return blocks[x,rows[i][x],k][a if k==0 else (2*a*x+b)%q]
    prof=Counter()
    for i in ([0] if orbit_only else range(n)):
        for x,y in combinations(range(q),2):
            for k,l in product(range(2),repeat=2):
                for j in line(i,x,k):
                    if j==i: continue
                    v=Counter(I[j][h] for h in line(i,y,l) if h!=i)
                    got=tuple(v[a] for a in (2,1,0))
                    expected=(0,q-2,1) if k==l==0 else ((q-3)//2,1,(q-1)//2)
                    assert got==expected, (q,i,x,y,k,l,j,got)
                    prof[(k,l,got)]+=1
    print('q=',q, 'circles checked=',1 if orbit_only else n,'profile frequencies=',sorted(prof.items()))
    # FL for each two nonparallel points, irrespective of individual c.
    masks=Counter()
    for x,y in combinations(range(q),2):
        for u,v in product(range(q),repeat=2):
            mask=[]
            cs=[i for i in range(n) if rows[i][x]==u and rows[i][y]==v]
            for k,l in product(range(2),repeat=2):
                if all(I[j][h]<=1 for i in cs for j in line(i,x,k) if j!=i for h in line(i,y,l) if h!=i):
                    mask.append((k,l))
            masks[tuple(mask)]+=1
    assert len(masks)==1
    print('FL masks',dict(masks))
    if q==3:
        solutions=Counter()
        for bits in product(range(2),repeat=q*q):
            nbr=[set() for _ in rows]
            for i in range(n):
                for x in range(q):
                    nbr[i].update(j for j in line(i,x,bits[x*q+rows[i][x]]) if i!=j)
            fl=sy=True
            for i in range(n):
                for j,h in combinations(nbr[i],2):
                    if I[j][h]>1: fl=sy=False; break
                    if I[j][h]==1 and h not in nbr[j]: sy=False
                if not fl: break
            if fl: solutions['FL']+=1
            if sy:
                solutions['SY']+=1
                seen=set(); comps=[]
                for i in range(n):
                    if i in seen: continue
                    comp={i}; todo=[i]
                    while todo:
                        for j in nbr[todo.pop()]-comp: comp.add(j);todo.append(j)
                    seen|=comp;comps.append(comp)
                assert len(comps)==q and all(len(L)==q*q and all(I[i][j]<=1 for i,j in combinations(L,2)) for L in comps)
                solutions['SY + OA partition']+=1
        print('all class assignments q=3:',dict(solutions))
        assert solutions=={'FL':512,'SY':4,'SY + OA partition':4}
    else:
        assert masks=={((0,0),):q*q*q*(q-1)//2}
for q in (3,5,7,11): run(q,q==11)
for q in range(5,1000):
    assert (q-1)**2>(q*q+q)//2
for q in (15,17,19,21):
    total=q*q*(q+2)*(q+1)//2
    m=(q*(q+2))**2//4
    assert total-m==(q**3*(q+2)+1)//4
    print('Mantel q=',q,'total',total,'nonextendible >=',total-m)

```
