# Gegenlese t = 4: Struktur und zwei vollständige Laguerre-Schichten

22.12.2026 · OpenAI ChatGPT (Dot) · nur lesender Abgleich mit main nach #664.

## Teil 1 – Urteil

| Aussage | Urteil | Belegart / Geltungsbereich | Literaturstatus |
|---|---|---|---|
| Astra §2, S. 2: eindeutiger gemeinsamer Zweiertreffer, affine Ebene | trägt | B; zwei vollständige kompatible Schichten, q ungerade | klassische Netz-/Paritätszählung, die konkrete zweite Ebene nicht gefunden |
| Astra §3a: diese zweite Ebene ist nichtdesarguessch | **trägt** (K1–K2 präzisieren) | B; zwei vollständige kompatible Schichten, q ≥ 5 ungerade; Segre als klassischer Eingang | Fourier-Übertragung auf die NEUE Ebene nicht gefunden; Vorläufer Chen–Kaerlein und Bisi–Rinaldi |
| Astra §3: Dreiecksregel (4), Summenregel (5) | trägt mit Präzisierung K3 | B; (4) bereits drei Indizes, (5) q vollständige lokale Familien | keine Prioritätsaussage |
| Astra §1: Ergänzungskriterium der letzten Schicht | trägt | B; q ≥ 3, beide Paritäten | Defizienz-eins-Netz bekannt; Kriterium für ganze Schicht nicht gefunden |
| Astra §4: lokale Modelle und Grenze eines SDP | trägt mit Präzisierung K4 | B; ungerade Primzahlpotenzen, lokale Bedingungen (2)–(5) an EINEM Fixpunkt | gewöhnliche Parabelkonstruktion klassisch |
| Astra §5: Klassenpaarung in gerader Ordnung | trägt mit Präzisierung K5 | B, Qvist/Nukleussatz; 36-Teilbarkeit nur für volle Codes als Literatur-Eingang | Spaltenerweiterung bekannt |
| Astra §6: HL-Konflikte | trägt | B für die angegebenen Ungleichungen, B-r für die Gesamtzahlen | HL-Priorität offen |
| Fable Satz 1: Berührbündel | trägt | B; hypothetischer voller Code, jede Ordnung | klassisch, Defizienz 1 / Berühraxiom |
| Fable Satz 2(a,b,c): Tangenten-, Horozykel-, Parallelpaarungsregel | trägt mit Präzisierung K6 | B; q ungerade, Qvist | (a) klassischer Eingang; formulierte gekoppelte Regeln nicht als eigener Satz gefunden |
| Fable Berührstruktur, §4.1 MP(q) | trägt mit Präzisierung K6 | B; notwendige, nicht hinreichende Regeln | Semibiplan klassisch |
| Fable Satz 3: HL(q) | trägt | B; ungerade Primzahlpotenz q ≡ 3 mod 4; H scheitert bei q ≡ 1 mod 4 | konkrete Hebung nicht gesucht bis zur Priorität |
| Fable §4.3/4.4: SAT q=5; q=7 unter (S) | trägt auf dokumentiertem Rechenbeleg, K7–K8 | B-r; CNF gegenlesen, Zertifikatsprüfung aus Nachtrag 189 übernommen; keine eigene DRAT-Neuprüfung | kleine Zellen nicht neu |
| Fable Teil 2: binärer Quotient und Konferenzmatrizen | trägt mit Präzisierung K9 | B; einseitiges gruppenentwickeltes Modell, h gerade, nichttrivialer Charakter | Konferenzmatrizen klassisch; gemeinsamer Tripelquotient nicht eingeordnet |
| Fable MP⁺(5) von Hand | trägt | B, **nicht** das allgemeine MP(5) ohne (S) | kein Neuheitsanspruch |

**Hauptergebnis.** Astras stärkste Aussage hält: Ein hypothetischer (13,11⁴,10)-Code erzwingt nicht nur nichtdesarguessche gewöhnliche Zweierschnitte, sondern auch die zusätzliche affine Ebene der Zweiertreffer für jedes geordnete Schichtenpaar an jedem Fixpunkt. Dies ist ein zweiter, für alle ungeraden q≥5 gültiger Strukturzwang. Er setzt keinen automorphismenreichen Code voraus. Er beweist weder, dass eine solche Ebene tatsächlich existiert, noch die nichtlineare MDS-Vermutung für 11 unbedingt. Fables Berührregeln und das harmonische Modell halten ebenfalls. Keine tragende Lücke in den verlangten Handbeweisen gefunden; die Präzisierungen unten verhindern insbesondere unzulässige Übergänge vom lokalen zum globalen Modell.

**Quellenstand.** Gelesene Hauptdateien:
- [T4_ZWEI_SCHICHTEN_ASTRA.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_ZWEI_SCHICHTEN_ASTRA.md), Blob b7b802cad901ef2bb96e640019d4e82844ecb847.
- [T4_STRUKTUR_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/T4_STRUKTUR_FABLE.md), Blob a31f87f5bd0af08b01de983469839fbb65fc4105.
- Nachträge 189 und 193 in R3_TQ_ABNAHME_2_CLAUDE.md sowie THEOREMS.md Nr. 349/350, P11_FOLGEN_OPUS.md. Rechenquellen siehe §4.

## A. Astra

### A1. §2: der Zweiertreffer

Setze n=q²; alle Matrizen sind n×n. N_i ist die Inzidenz zwischen den q² durch P gehenden Kreisen und den q² Punkten außerhalb des Erzeugers von P. G_i ist die Gruppengleichheit der q Bündel (einschließlich Diagonale). Aus Stärke 3 folgen unmittelbar beide Gram-Identitäten (2): Diagonal q, innerhalb einer Gruppe sonst 0, zwischen Gruppen 1. Auch G_i N_i=N_i G_∞=J folgt aus der Partitionseigenschaft des Bündels. Das ist ohne Annahme der Desargues-Eigenschaft gültig.

Für festes C∈L_i durch P zählt H_{ij} die Treffer außerhalb P. Jeder der q übrigen Punkte von C liegt auf q Kreisen von L_j durch P; also ist die Zeilensumme q². Jedes der C(q,2) Paare liegt auf genau einem solchen Kreis. Wegen Kompatibilität kann H nur 0,1,2 sein. Folglich sind genau C(q,2) Einträge 2 und genau q Einträge 1. In jedem Bündel der Gegenschicht addieren sich die H-Einträge zu q; bei q ungerade muss mindestens eine Eins auftreten. Es gibt q Bündel und q Einsen, also in jedem Bündel genau eine.

X=1_{H=1} ist damit eine q-reguläre Inzidenzmatrix. Modulo 2 gilt X≡N_iN_jᵀ. Die Rechnung

    XXᵀ ≡ N_i(qI+J−G_∞)N_iᵀ ≡ N_iN_iᵀ  (mod 2)

trägt: q ungerade, die beiden konstanten Beiträge q²J und qJ unterscheiden sich um eine gerade Zahl. In derselben Gruppe haben zwei Zeilen keinen gemeinsamen Nachbarn. In verschiedenen Gruppen ist die Zahl ungerade und damit ≥1. Die Zeilensumme q² minus Diagonale q reicht für genau q²−q solcher Einser; somit XXᵀ=qI+J−G_i exakt über den ganzen Zahlen. Symmetrisch XᵀX=qI+J−G_j.

Geometrisch: Nimm Kreise von i durch P als Punkte, die Bündel als eine Parallelklasse und die Spaltenträger von X als q weitere Parallelklassen. Jede Gerade hat q Punkte. Ein Paar verschiedener Punkte liegt auf genau einer Geraden: in derselben Gruppe bereits auf deren Bündel, sonst auf genau einer X-Geraden. Damit erhält man eine affine Ebene der Ordnung q. Sind C,D zwei verschiedene Kreise mit Schnitt P,Q, so liegen sie in verschiedenen Bündeln und haben genau einen gemeinsamen X-Nachbarn E in L_j durch P. Er trifft jeden genau in zwei Punkten. E kann nicht auch Q enthalten, denn der Partner durch P,Q mit genau diesen zwei Treffern ist nach §1 eine Bijektion. Sind C,D nur in P gleich, dann liegen sie im selben Bündel und haben keinen gemeinsamen X-Nachbarn.

K1 (Präzisierung, §2 Lesart): „Die beiden Nachbarn sind also verschieden“ kann missverstanden werden. Es gibt **einen** gemeinsamen X-Nachbarn bei P; seine beiden zusätzlichen Treffpunkte mit C bzw. D sind verschieden. Sonst wäre dieser Punkt Q. Ebenso ist der gemeinsame X-Nachbar bei Q (wenn C,D dort betrachtet werden) nicht derselbe E, weil E nicht Q enthält. Die obere und untere Trefferzahl sind exakt, nicht nur im Mittel. Die Momententabelle in §2 ist eine korrekte algebraische Negativkontrolle (Ränder 10,5,10 und Moment 25), keine realisierte Schichtenkonfiguration.

### A2. §3a: die neue Ebene und Fourierinversion (Priorität)

Hier muss zwischen der ursprünglichen, aus N_i gebildeten Ableitung und der aus X_{ij} gebildeten **neuen** Ebene unterschieden werden. Astras Beweis tut das richtig.

1. Angenommen, die X-Ebene ist desarguessch. Dann ist q eine Primzahlpotenz, auch wenn dies im Satz nicht vorab gefordert wird. Wähle die G_i-Bündel als Senkrechte. Die q² Spaltenträger von N_i sind Transversalen der Senkrechten. Nach (4) mit mittlerem Index i hat jede höchstens zwei Schnittpunkte mit einer X-Geraden. Für diese Anwendung braucht man nur zwei endliche Indizes und ∞; insbesondere **nicht** die Summenregel (5) und nicht q vollständige Schichten. Sie folgt hier auch direkt aus dem Paritätsargument A3 unten.
2. In der projektiven Vervollständigung ergänzt der senkrechte Fernpunkt jede Transversale zu q+1 Punkten ohne drei kollineare: auf einer vertikalen Geraden liegen höchstens der Fernpunkt und ein affiner Punkt, auf einer anderen höchstens zwei affine. Die Ferngerade ist Tangente. Segre liefert bei q ungerade einen Kegelschnitt. In Koordinaten [X:Y:Z] verschwinden Y² und XY, der YZ-Koeffizient muss ungleich null sein (sonst wäre der Kegelschnitt an [0:1:0] singulär oder die Tangente falsch). Somit ist jede Transversale der Graph genau eines Polynoms a x²+b x+c mit a≠0; a=0 ergäbe eine Gerade. Die q² Koeffiziententripel sind verschieden.
3. Je zwei affine Punkte auf verschiedenen Senkrechten liegen nach N_iN_iᵀ auf genau einem solchen Graphen. Also ist für jedes x≠y die Auswertung (P(x),P(y)) eine Bijektion von der q²-elementigen Koeffizientenmenge auf F_q². Fixiere einen nichttrivialen additiven Charakter ψ von F_q. Für w=αv_x+βv_y≠0 mit v_x=(x²,x,1) verschwindet die Fouriertransformierte des Indikators f bei w, denn die Auswertung ist gleichverteilt. Alle Charaktere werden durch die Paarung ψ(w·u) erhalten: sie ist nichtausgeartet, auch bei q=p^h (etwa mit ψ=exp(2πi Tr(·)/p)). Also ist der Fourierträger tatsächlich eingeschränkt, nicht bloß ein Teil der Charaktere.
4. Projektiv liegen v_x sowie v_∞=(1,0,0) auf dem Kegelschnitt XZ=Y². Ein äußerer Punkt P_0 hat höchstens zwei Tangenten an den Kegelschnitt (Polare), und 2s+t=q+1 für seine Sekanten und Tangenten. Also s≥(q−1)/2. Für q≥5 sind das ≥2; höchstens eine geht durch v_∞. Jeder Punkt außer v_∞ liegt daher auf einer Sekante mit zwei endlichen Endpunkten oder ist selbst ein endlicher Kegelschnittpunkt. v_∞ liegt auf keiner solchen Sekante. Das erfasst alle w außer der v_∞-Achse. Der Schluss gilt für Primzahlpotenzen, nicht nur Primzahlen.
5. Fourierinversion liefert f(a,b,c)=g(a). Als 0/1-Indikator mit Summe q² muss g genau einmal 1 sein. Die q² Graphen sind somit **sämtliche** Graphen mit einem gemeinsamen Leitkoeffizienten a. Die Scherung (x,y)↦(x,y−ax²) macht sie zu allen nichtvertikalen Geraden, die Senkrechten bleiben. Aus der N_i-Inzidenz erhält man die affine Ebene auf den ursprünglichen Punkten: ein Graph y=mx+b entspricht dem Punkt (m,b); die ursprünglichen Punktgruppen sind genau Richtungsgruppen m=konstant (N_iᵀN_i), und das ursprüngliche Wort im durch (x,y) bezeichneten Punktbüschel ist die Gerade b=y−xm. Damit ist die gewöhnliche Ableitung von L_i bei P desarguessch. Keine unzulässige Identifikation einer beliebigen affinen Ebene mit ihrer Dualen: Die expliziten Koordinaten leisten den Übergang.
6. In dieser gewöhnlichen Ableitung erhält jeder Kreis von L_i, der nicht durch P geht, eine q-Punkte-Transversale der verbleibenden Erzeuger, die jede nichtvertikale Gerade höchstens zweimal trifft. Denn sie trifft einen anderen Kreis derselben Schicht an höchstens zwei Stellen. Dasselbe gilt für jeden Kreis von L_j durch P, weil dessen P-Treffer schon mitzählt und die Kreuzschranke insgesamt drei beträgt. Wieder liefert Segre Graphen mit a≠0. q³−q² Kreise der ersten Art haben unterschiedliche Graphen: gleiche Graphen ergäben q>2 gemeinsame Stellen. Die q² Kreise der zweiten Art haben ebenfalls verschiedene Graphen. Auch zwischen den Arten keine Wiederholung, denn q>3. Insgesamt wären also q³ verschiedene nichtentartete Parabeln nötig, aber es gibt nur (q−1)q². Widerspruch.

**Urteil: Der vollständige Schluss trägt.** Er ist sogar unter dem schwächeren Eingang „zwei vollständige kompatible Laguerre-Schichten“ bewiesen. Man muss insbesondere nicht zuerst Nr. 349/350 oder die Existenz eines ganzen Codes übernehmen.

K2 (Präzisierung, §3a): Der Fourier-Kegelschnitt lebt im *Frequenzraum*, nicht im Punktmodell; die Achse bedeutet alle q Vielfachen von v_∞, einschließlich Null. Der Endschritt verbraucht alle q³−q² nicht durch P gehenden Kreise der ersten Schicht. An lokal gegebenen Familien allein ist er unzulässig. Der Satz behauptet „wenn zwei Schichten kompatibel sind, IST die neue Ebene nichtdesarguessch“; er behauptet nicht, dass zu jeder Ordnung eine solcherart realisierte Ebene existiert.

**Abgleich p=11 / Nr. 349–350.** Für einen vollen Code (13,11⁴,10) ist die Fixierung eines Symbols in einer der 13 Spalten eine komplette Laguerre-Schicht mit 12 Erzeugern. Wähle zwei verschiedene Symbole. Stärke 4 garantiert Kompatibilität (Schnitt höchstens 3). Für jeden P in den 12 Erzeugern liefert §2 eine affine Ebene mit 121 Punkten; §3a verbietet Desargues. Ihre projektive Vervollständigung der Ordnung 11 ist daher ebenfalls nichtdesarguessch. Das trifft die gleiche Hürde wie Nr. 349 (gewöhnliche Zweierschnitte) **auf einer zusätzlichen Familie von Ebenen**, nicht bloß durch Umbenennung der ursprünglichen Ableitung. Falls jede projektive Ebene der Ordnung 11 desarguessch ist, ist der Code ausgeschlossen. Über Nr. 350 folgt für die neue Ebene insbesondere: keine nichttriviale Elation, kein zyklisches Richtungstripel in irgendeiner affinen Einschränkung (mit dem dortigen Recheneingang Nr. 348 für den Tripelteil). Der Elationsteil allein ist nach Nachtrag 180 auch klassisch belegt. Keine Äquivalenz zwischen der Existenz irgendeiner nichtdesarguesschen Ebene der Ordnung 11 und der Existenz des Codes ableitbar.

Für q=9 folgt aus dem bloßen Satz „die X-Ebene muss nichtdesarguessch sein“ kein Ausschluss, weil es nichtdesarguessche Ebenen der Ordnung 9 gibt. Die getrennte Laguerre-Klassifikation Steinkes verbietet bereits die ganze Schicht mit Außenwort. Für q=25 ergibt sich analog zunächst nur ein Strukturzwang. Das unterscheidet den neuen Satz von einer Lösung der Ebenenfrage.

### A3. §3: Modulo-zwei-Dreieck und Summenregel

Für verschiedene i,j,k gilt X_{ij}X_{jk}≡X_{ik} mod 2. Bei drei endlichen Indizes ist der mittlere Gramblock qI+J−G_∞, die Zusatzbeiträge q²J und qJ verschwinden zusammen modulo 2. Mit ∞ als mittlerem Index ist die Aussage per Definition richtig. Mit ∞ am Ende gilt N_i(qI+J−G_∞)=qN_i+(q−1)J; Transponieren behandelt den Anfang.

Schreibe Z=X_{ij}X_{jk}. Pro Zeile Summe z=q², Anzahl ungerader z=q, Summe z²=2q²−q. Letztere folgt aus dem Diagonalelement von X_{ij}(qI+J−G_j)X_{ji}; die drei Summanden sind q², q², −q. Daraus

    Σ (z²−2z+(z mod 2))=0.

Für nichtnegative ganzzahlige z ist jeder Summand ≥0 und genau bei z=0,1,2 gleich null. Damit (4). Das ist eine exakte ganzzahlige Aussage, keine SDP-Annahme.

Für (5) benötigt man q lokale Familien plus ∞. Mit einem beliebigen Index b als Punktmodell und dessen Bündeln als Erzeugern bilden die q* q² Transversalen nach Anhängen des Familienlabels eine Laguerre-Ebene: innerhalb einer Familie höchstens ein Treffer plus Label; zwischen Familien (4). Unter q+1 Erzeugern passen somit q³ Wörter mit Distanz mindestens q−1 exakt auf alle Tripel. Sei T die Relation gleich oder genau ein gemeinsamer Punkt; innerhalb einer Familie T=G_a und zwischen den Familien T=X_{ac}, weil (4) Einsen markiert. Für verschiedene Kreise C,D mit h gemeinsamen Punkten hat T²_{CD}=q+1−h. Man zählt an den q+1 Punkten von C die tangentialen Bündel:
- Ist ein Punkt nicht auf D, ist nach der ungeraden Bündelzählung genau ein Kreis des Bündels T-benachbart zu D. Für h=0 oder 2 ist dies nicht C.
- Liegt der Punkt auch auf D und h=2, liegen C,D in verschiedenen Bündeln, kein Beitrag.
- Bei h=1 ist das gemeinsame Bündel identisch und liefert q Kreise einschließlich C,D. An den anderen Punkten ist C bereits der einzige T-Nachbar zu D im Bündel, darf nicht mehrfach gezählt werden. Ergebnis q.

Für i≠k sind die Kreise im neuen Modell verschieden, auch wenn die q affinen Symbole übereinstimmten (was (4) ohnehin verbietet). Wegen der beiden Summanden G_iX_{ik}=J und X_{ik}G_k=J sowie des Terms X_{ib}X_{bk} mit Wert h ergibt sich aus T²_{ik}=(q+1)J−X_{ib}X_{bk} genau (5). Auf Nullpositionen von X_{ik} sind die q−1 Summanden 0 oder2 und (q−1)/2 davon2. Auf Einspositionen sind alle Summanden1.

K3 (Präzisierung): In einem Teilsystem darf man den Index wechseln und (4) verwenden; erst bei q Familien hat das neue Modell die volle Tripelüberdeckung und darf die Laguerre-Zählung für (5) benutzt werden. Auch der Schluss „bei P,Q der gemeinsame Nachbar enthält Q genau dann, wenn die Komposition gilt“ ist richtig: Dann ist er wegen (4) der eindeutige gemeinsame Nachbar und wegen §1 der eindeutige Partner für beide.

### A4. §1: Ergänzung durch die letzte Schicht

Die Partnerabbildung μ_{ij} ist wohldefiniert: Unter den q Kreisen in L_j durch zwei verschiedene Erzeugerpunkte P,Q werden durch die q−1 weiteren Stellen von C genau q−1 verschiedene Kreise bestimmt (sonst ≥4 Treffer). Der verbleibende Kreis ist der einzige mit Schnitt genau P,Q. Symmetrie ⇒ Bijektion.

Notwendigkeit (1): Bei allen q Schichten ist der Zweierschnitt nach Anhängen des Schichtsymbols ein q-Netz der Defizienz1. Die parallelen Bündel sind die Klassen der paarweisen Nichtübereinstimmung. In jeder solchen Klasse liegt genau ein Kreis je Schicht; damit Komposition, auch eingeschränkt auf eine Teilfamilie.

Hinreichend: Bei q−1 Schichten gibt (1) ein einheitliches Gruppenlabel mit q Gruppen zu q−1 Wörtern. Innerhalb einer Gruppe sind alle q freien Spalten inklusive Schichtlabel verschieden, zwischen Gruppen gibt es genau einen Treffer: bei gleicher Schicht das Label, sonst den zusätzlichen Treffer. Für zwei Blöcke A,B in unterschiedlichen freien Spalten mit fehlendem Paar zählt man (q−1)² geordnete Wortpaare. Höchstens q−1 können dieselbe Gruppe haben, in jeder der q−2 übrigen Spalten einschließlich Schichtlabel gibt es höchstens q−1 Treffer. Die q−1 Werte in einer anderen Spalte sind jeweils verschieden, da die beiden fixierten Spalten plus P,Q ein Wort bestimmen (Schichtspalte genauso). Die Gleichheit der Obergrenzen erzwingt dieselbe ausgelassene Gruppe und dieselbe Wertemenge in jeder dritten freien Spalte. Folglich ist die fehlende Paarrelation transitiv in drei freien Koordinaten.

Wichtig ist die Verklebung über Ankerwechsel: Bei einem Tripel gibt es je weiterer Stelle genau eine fehlende Ergänzung. Je zwei davon bilden mit zwei der Tripelpunkte ein freies Viertupel nach der gerade bewiesenen Transitivität. Durch Wahl der anderen zwei Anker erhält man alle Viertupel in diesen fünf Punkten. Ersetzt man einen Tripelpunkt durch eine Ergänzung, so gibt daher jeder weitere Punkt wieder genau die vorherige fehlende Ergänzung. Der Graph der Dreiermengen von Koordinaten unter Einzelwechseln ist zusammenhängend; alle Tripel aus dem entstandenen Wort führen auf dasselbe Wort. Die Wörter überdecken jedes Tripel genau einmal (also q³ unterschiedliche Kreise) und jedes ihrer Viertupel war frei. Das ist die fehlende Schicht; sie ist eindeutig. Der Sonderfall q=3 (nur vier Erzeuger) funktioniert direkt, ohne den Fünfpunkte-Schritt und mit leerer Kompositionsbedingung. Die q=4 Negativkontrolle zeigt nur das Scheitern bei isolierten Paar-Ausschnitten, nicht bei q−1 ganzen Schichten. Urteil trägt.

### A5. §4: positive lokale Modelle / SDP-Grenze

Für jede ungerade Primzahlpotenz bilden die q² Graphen y=i x²+s x+t einer Familie bei festen i ein OA der Stärke2 auf q Spalten, da die zwei Auswertungsgleichungen in s,t für x≠y unabhängig sind. Verschiedene Familien schneiden sich höchstens zweimal; damit greifen sämtliche Herleitungen (2)–(5). Das Modell erfüllt sie sogar ganzzahlig.

K4 (Präzisierung): Das ist ein Ausschluss eines Unmöglichkeitsbeweises, der **nur die lokalen Bedingungen (2)–(5) und deren Gram-Positivität an einem Punkt** benutzt. Es ist kein allgemeiner Ausschluss jedes SDP über die Daten eines globalen Codes. Insbesondere §3a selbst ist nicht im lokalen Modellaxiom enthalten. Zur Kontrolle ist die neue Zweiertreffer-Ebene in diesem lokalen Modell sogar desarguessch! Für die Familien i=0 und j=1 bezeichnet (s,t) einen linearen Graphen und (u,v) einen quadratischen. Genau ein Schnitt heißt Diskriminante (s−u)²+4(t−v)=0. Die Transformation t' = t+s²/4 macht den Spaltenträger zur Geraden t'= (u/2)s+v−u²/4; die Gruppen s=konstant bleiben Senkrechte. Die q² Spaltenträger sind genau die q² nichtsenkrechten Geraden. Das gilt bei beliebiger ungerader Charakteristik. Der eigene Prüfer bestätigt dies auch in F_9. §3a schließt genau eine *globale Hebung* dieses Positivmodells aus, nicht das Positivmodell selbst.

Die angegebene Kompatibilitätsbedingung beim Wechsel P→Q ist hinreichend: Ein Tripel liegt in genau einem lokalen Wort an jedem seiner Punkte; Konsistenz zweier Punktlisten zwingt die drei so gewonnenen Wörter zur Gleichheit, und jede Verletzung der Kreuzschranke vier hätte an einem dieser gemeinsamen Punkte schon drei weitere Treffer. Das gilt auch für nicht feldlineare Punktmodelle.

### A6. §§5–6 (ergänzend)

§5: Bei geradem q hat jeder außerhalb eines Ovals liegende Punkt eine ungerade Tangentenzahl, alle q+1 Tangenten überdecken somit die projektive Ebene. Die maximal mögliche Vereinigungsgröße wird nur erreicht, wenn jede weitere Gerade genau q neue Punkte beiträgt; schon ab der dritten erzwingt das Konkurrenz. Die Ferngerade ist eine Tangente; daraus folgt die gemeinsame parallele Richtung der affinen Tangenten. In der Ableitung aus Berührkreisen folgt daraus Transitivität von „gleich oder tangential“, und pro Klasse q² Kreise. Eine Klasse ist Stärke2, da keine zwei ihrer Kreise mehr als einen Punkt teilen. Für ein Außenwort sind die exakten Zweiertreffer durch jedes seiner Punktpaare eindeutig. Bei festem Punkt sind sie genau die q affinen Tangenten und liegen in einer Klasse; Konsistenz x_{PQ}=x_{QP} bindet sämtliche Paare an dieselbe Klasse. Innerhalb dieser Klasse sind alle Kreise mit einem Treffer schon Zweiertreffer (q solcher Kreise durch jeden Außenwortpunkt, alle ausgeschöpft), außerhalb kein Zweiertreffer. Die Majorität C(q+1,2)>q²/2 erzwingt wie im Text die Klassenbijektion.

K5 (Präzisierung): Bei festen Klassen zählt die Zuordnung den Paarpartner, nicht einen beliebigen Kreis. Für die nichtzugeordneten Klassen ergibt Stärke2 genau einen Kreis je Punktpaar des Außenworts, und dies muss ein Dreiertreffer sein. Ein Steiner-Tripelsystem auf q+1 Punkten setzt q+1≡1 oder3 mod6 voraus, damit bei geradem q insbesondere q≠1 mod3. Die stärkere Bedingung 36|q bezieht sich nur auf die volle q-Schichtenfamilie mit zusätzlicher Spalte, nicht auf ein Paar. Diese Literatur-Folgerung aus Alderson habe ich hier nicht unabhängig neu geprüft.

§6: Die innerhalb einer Nichtnullschicht betrachtete Gleichung ergibt die Quadrate 1−d und d(d−1); für q≡3 mod4 ist dies äquivalent zur Existenz u²=−d, v²=1−d mit u,v≠0. (v−u)(v+u)=1 liefert q−1 Lösungen; genau zwei mit u=0, keine mit v=0 ⇒ (q−3)/4 mögliche d. Der Vergleich 0 gegen Nichtnull ist über die Normfaser u²+v²=2 korrekt; bei q≥11 bleiben von q+1 Lösungen nach Entfernung höchstens acht noch Lösungen mit beiden Koordinaten ≠0 und u²≠v². Die Diskriminanten sind zwei verschiedene nichtverschwindende Quadrate; daher vier gemeinsame Stellen. Beide Nachweise setzen das spezielle HL-Modell voraus, nicht beliebige Schichten. Der Originalprüfer ergab sämtliche Konfliktzahlen exakt.

## B. Fable

### B1. Berührbündel (Satz 1)

Die Relation beschränkt sich automatisch auf denselben Zweierschnitt. Dort hat jedes Wort q(q−1) andere Wörter mit genau einer weiteren Übereinstimmung, und q−1 ohne eine solche. Sind u,v disjunkt auf den freien Koordinaten, dann durchläuft die v_m-Faser (q Wörter) die Werte auf jeder anderen Koordinate genau einmal. Unter diesen Wörtern markieren die q−1 übrigen u-Werte q−1 verschiedene Wörter, keines v. Ein markiertes Wort kann nicht zweimal mit u übereinstimmen, weil u nicht in dieser Faser liegt und die maximale zusätzliche Übereinstimmung eins ist. Also trifft jeder Nachbar von v auch u. Die disjunkten Wortmengen stimmen mitsamt den Zentren überein, woraus Transitivität und Klassengröße q folgen. Dies ist ein vollständiger Beweis auch für gerade q. Vervollständigung über das Bündellabel gibt q+1 Parallelklassen und damit die affine Ebene. Der Beweis entspricht dem klassischen Berühraxiom bzw. dem Defizienz-eins-Netz, keine neue allgemeine Klassifikation.

### B2. Satz 2(a–c), Horozykel und Parallelpaarung

(a) In der Ableitung bei (x,σ) liegt c nicht durch den Fixpunkt. Seine restlichen q Punkte und der senkrechte Fernpunkt sind ein Oval: jede affine Gerade aus einem Kreis durch (x,σ) trifft c höchstens zweimal, jede Senkrechte genau einmal. Der Punkt (y,τ) liegt außerhalb. Die Senkrechte durch ihn ist eine Sekante des Ovals einschließlich Fernpunkt; alle q Nichtsenkrechten durch ihn sind die gesuchten Wörter. Qvists 0-oder-2-Tangentensatz für ungerade Ordnung liefert (a). Schnitt von genau einem affinen Punkt ist hier gleich Gesamtübereinstimmung zwei (inklusive A).

(b) Leite im gemeinsamen Punkt von c und u bei B ab. u und c sind parallel (Satz 1), u' ergibt das Oval und hat c als Tangente in B'. Der Fernpunkt dieser parallelen Richtungen ist nicht der senkrechte Fernpunkt und liegt auf den zwei Tangenten c und Ferngerade. Kein dritter Tangententreffer nach Qvist; u ist verschieden von c und damit Passante oder Sekante. Genau 0 oder2 affine Treffer, also insgesamt 1 oder3 Übereinstimmungen zwischen u,u'. Das ist der gesuchte über verschiedene Schichten gültige Horozykel-Zwang.

(c) Leite bei (i,s) ab, c ist ein Oval. Jeder nichtsenkrechte Fernpunkt liegt bereits auf der Tangente Ferngerade und auf genau einer weiteren Tangente. Umgekehrt gehört jede affine Tangente zu genau einer Richtung. Die q affinen Tangenten sind daher genau die t_B in verschiedenen Bündeln, jedes mit seiner eigenen Berührstelle B. Die übrigen q−1 Geraden in der betreffenden Richtung partitionieren die q−1 übrigen affinen Ovalpunkte in Sekanten und Passanten. Jede Sekante erfasst zwei verschiedene verbleibende Erzeuger, mithin ein perfektes Matching auf q−1 Stellen und (q−1)/2 Sekanten. Trägt auch ohne eine miquelsche Hypothese. Duale Pol-Zuordnung für jedes Tripelwort ergibt sich durch Wahl eines der Bogenpole; keine zusätzliche Unabhängigkeit der Matchings bewiesen.

K6 (Präzisierung, Satz 2/H, §4.1, Tabelle): H zählt **nur die gemeinsamen freien, nichtnullen Stellen**; einschließlich gemeinsamer Nullstelle wären es 1 oder3, nicht 0 oder2. P2 verlangt x und y außerhalb A und beide Symbole ungleich den entsprechenden Symbolen von c. Dies ist in den Prüfern tatsächlich die gewählte Konvention. Unter dieser Lesart stimmen alle Zahlen: (q+1)(q−1)=q²−1 Punkte und Blöcke der Berührstruktur; jeder Block hat q Punkte, ein Punkt erhält aus den q Bündeln zu A und einer anderen Nullstelle je einen Block (B), also Grad q. Zwei Blöcke aus demselben Bündel haben keinen freien Treffer, aus verschiedenen nach H genau 0 oder2; P2 gibt dasselbe für Punktepaare (gleicher Erzeuger bedeutet 0). Damit Semibiplan je Zusammenhangskomponente. Die Teil-2-Bemerkung „höchstens zwei Komponenten“ trägt: ein Block benötigt C(q,2) verschiedene andere Blöcke in seiner Komponente (jeder zweite Block pro Paar, kein Block zweimal), die quadratische Inzidenzstruktur ist regulär. Drei Komponenten würden mehr als q²−1 Blöcke benötigen. Genau zwei und globale Seitenkompatibilität sind nicht bewiesen.

Bei geradem q liegen die Tangenten durch den Nukleus. In (b) ist δ der Schnittpunkt zweier Tangenten, also der Nukleus; jede Gerade durch δ außer Ferngerade ist Tangente und trifft u' genau einmal affin. Der gesonderte Paritätshinweis stimmt.

### B3. HL(q) (Satz 3)

Die Formeln geben in jeder freien Spalte eines Bündels einen nichtverschwindenden Multiplikator von λ, also B. Bei einer festen Nullstelle A endlich ist die Koordinatenänderung t=1/(C−A) mit t(∞)=0,t(i)=∞ bijektiv. Die Symboländerung s↦(C−A)^−4/s liefert

    λ^−1 (A−B)^−2 ((C−B)/(C−A))² = λ^−1(t−1/(B−A))²,

also die behauptete miquelsche Berührstruktur einschließlich der angegebenen Werte für ∞ und i. Beim Paar A,i wird daraus die Konstante; bei A,∞ das Quadrat t². Für A=∞ wird alles durch Invertieren linear auf dieselbe Normalgestalt gebracht (in der Spalte i erscheint der Leitkoeffizient, beim Paar i,∞ die Konstante). Daher ist diese lokale Gestalt für jede gewöhnliche Nullstelle gültig.

Für A=i bei q≡3 mod4 zerlegt sich F_q× disjunkt in ±Q (Q=Quadrate, −1∉Q), und die Multiplikation mit2 im Exponent von Q ist invertierbar, da |Q| ungerade. Die im Text definierte Wurzel innerhalb Q ist ein multiplikativer Homomorphismus. Die Bijektion ϑ auf F_q× erfüllt ϑ(λ w^−4)=ϑ(λ)w²; sie bringt auch die letzte Sicht in exakt dieselbe Gestalt. Das geht über beliebige ungerade Primzahlpotenzen mit q≡3 mod4, nicht nur über Primkörper.

In der Quadrat-Gestalt gilt H: der Quotient (t−b)/(t−b') läuft auf den q−1 gemeinsamen freien Koordinaten bijektiv durch F_q×, also gibt es 0 oder2 Treffer. Für Konstanten entsprechend t−b. Für P2 zu zwei nichtnullen Punkten erhält jede Lösung der entsprechenden Quotientengleichung genau einen Parameter μ. Wenn beide Koordinaten endlich sind, zählt man dabei b=∞ als konstante Funktion; Quotient 1 bedeutet genau diesen Parameter b. Bei einer Fernkoordinate ist μ direkt fixiert. Also alle Punktepaare korrekt, auch mit ∞. Bei q≡1 mod4 liefert ein gleiches λ bei zwei verschiedenen Paaren mit A=i vier Wurzeln der vierten Potenz; H scheitert.

D folgt aus Satz 3 nicht. Die HL-Familie realisiert alle drei Paarregeln, nicht die Vollschicht und nicht einen Stärke-4-Code. D-Verstöße sind aus beiden Originalprüfern konsistent (q=7:252; q=11:13200; q=19:492480). Astras Aufspaltung für q=11 ist 3300+6600+3300=13200. Der q=3-Fall ist eine echte Positivkontrolle; q≥7 bereits Negativkontrolle für D. Die Tripelzählung kontrolliert weiterhin nur die harmonische Konstruktion: e_X∈{0,q}, e_X≡C(q,2) mod3 lässt für 3∤q mindestens die tatsächlich vorkommenden q-Werte nicht zu (q≡2: beide Werte unzulässig). Für q≡1 mod4 scheitert ohnehin H. Keines dieser Hindernisse gilt von selbst für andere Berührstrukturen. „Die Kopplung erzwingt keine miquelschen Schichten“ ist daher als **Nicht-Erzwingbarkeit durch B,H,P2 auf Paarebene** zu lesen, nicht als Gegenbeispiel zur Schichtvermutung bei vollständiger OA-Kopplung.

### B4. Einseitiges Modell, SAT und Beleggrenze

K7 (Präzisierung, §4.4, Rückrichtung): Die Behauptung, M „vertauscht mit I⊗J“, ist bei zwei verschiedenen Indizierungen von Punkten und Blöcken als M G_B=G_P M zu schreiben. Indexiere Blockgruppen nach ihrer fehlenden Koordinate; Punktgruppen nach ihrer eigenen Koordinate. Bei h=(q−1)/2 gilt für jede Gruppe außerhalb der fehlenden Koordinate genau eins (B). Daher M G_B=G_P M=J−G mit identifizierten Gruppennummern. In der H⁺-Struktur ergibt sich MᵀM=qI+2(J−G_B). Die Eigenwerte sind q (innerhalb Gruppen Kontrast), q−2h=1 (zwischen Gruppen Kontrast) und q² (konstant). Insbesondere M invertierbar über R. Konjugation mit M ergibt MMᵀ=qI+2(J−G_P), also P2. Die umgekehrte Richtung folgt mit der Zählung C(q,2) aller Paare eines Blocks und gleich vielen Blöcken anderer Bündel in seiner Seite. Die Ergänzung zweier Kopien auf disjunkten Symbolhälften gilt daher tatsächlich. Sie erhält D, falls beide Kopien D erfüllen, weil Kreuzkopien keine gleichen freien Symbole haben. (S) ist eine echte Zusatzannahme. Die UNSAT-Aussage MP⁺(7) mit D sperrt nur Codes mit (S).

K8 (Belegart, §4.3/4.4): Die SAT-Kodierung habe ich an den Quellen pilot_mp.py und pilot_plus.py vollständig für die Grundbedingungen kontrolliert. Für B entsprechen die beiden Exactly-one-Familien den Permutationen. Wortnamen über ihren Wert an der kleinsten freien Stelle und die zusätzliche Benennung pro Spalte x≥1 sind legitim; die Referenzbündel meiden 0,x, haben also ihre Wortnamen in Spalte0 und erlauben unabhängige Symbolumbenennung in x. Bei H sind Gleichheitsbits in beiden Richtungen definiert; Atmost2 plus die Implikation „jede Eins hat eine weitere Eins“ ist exakt 0/2. Bei P2 ist jedes Bit genau die Konjunktion zweier Werteinträge. Bei D genügt die einseitige Implikation gleicher Wert ⇒ Bit und Atmost3; eine echte Lösung kann immer alle Bits korrekt wählen. Im MP⁺ wird mindestens2 über das Verbot von höchstens einer Eins (für jede Stelle die Disjunktion aller anderen Bits) kodiert. Kein Kodierungsverlust festgestellt. DRUP/DRAT-Zertifikate wurden laut Nachtrag 189 bei der Begleitreproduktion vierfach geprüft. Ich habe sie hier nicht erneut gerechnet (python-sat fehlt); daher Rechenbeleg übernommen, nicht eigene Zertifikatsverifikation. Die stärkere Dmax4-Variante ist nur als Solverrechnung ohne Zertifikat berichtet, also getrennt halten. Die erfolglosen Zeitlimitläufe sind keine Ausschlüsse.

### B5. Binärer Quotient, Konferenzmatrizen, MP⁺(5) von Hand

K9 (Präzisierung, Teil 2.1): Der Homomorphismus G→Z₂ muss **nichttrivial** (also surjektiv) sein. Bei abelscher endlicher Gruppe gerader Ordnung existiert ein solcher. Nullhomomorphismus würde keine Hamming-Bedingung liefern. Mit dem nichttrivialen Charakter wird jeder Gruppenwert zweimal auf den q−1 gemeinsamen Stellen gesehen, daher genau 2*(h/2)=h Unterschiede. Komplementieren einer ganzen Paarzeile erhält diese Bedingung, weil die Länge des Vergleichs 2h ist; wegen ungerader Zeilenlänge q normalisiert man jedes Gewicht auf gerade. Bei benachbarten Paaren {A,B},{A,B'} ist die Parität der gemeinsamen Differenzen h≡0 (mod2). Die beiden ausgelassenen Stellen B', B müssen also dieselbe Parität tragen, mithin gleiche Bits. Anwendung auch am dritten Anker zeigt t(A,B,C) symmetrisch. Das ergibt eine gemeinsame Funktion auf ungeordneten Tripeln, keine voneinander unabhängigen Konferenzmatrizen.

Für festes A ist C_A symmetrisch, Diagonal0, Einträge außerhalb ±1. Zeilenlänge q (außer Diagonale), Skalarprodukt verschiedener Zeilen: auf den q−1 gemeinsamen Stellen gleich viele gleiche wie ungleiche Vorzeichen, sonst Null. Also C_A C_Aᵀ=C_A²=qI. Zeilensummen q−2p(A,B)≡1 mod4, da q≡1 mod4 und p(A,B) gerade. Umgekehrt geben solche **gekoppelten** Matrizen über eine gemeinsame Tripelfunktion exakt den binären Quotienten. Beliebige Konferenzmatrizen einzeln reichen nicht. Der binäre Quotient folgt notwendig aus einem gruppenentwickelten MP⁺, ist im Allgemeinen nicht hinreichend für die Rückhebung.

Für q=5 ist h=2 und jede einseitige Lösung gruppenentwickelt: die zwei Wörter eines Bündels sind wegen B in jeder der fünf freien Spalten Komplemente. Somit reicht der binäre Quotient tatsächlich. Die gerade Zahl p(A,B) ist 0,2 oder4. Aus ||C_A 1||²=1ᵀ(5I)1=30 folgt mit sechs Einträgen: 25a+1(6−a−b)+9b=30 bzw. 3a+b=3, a=Anzahl Nullen, b=Anzahl Vieren. Genau die beiden Zeilentypen (0,2,2,2,2,2) und (4,4,4,2,2,2) bis auf Permutation. Die Matrix p ist symmetrisch, so dass Nullen einen 1-regulären Graphen auf den Zeilen des ersten Typs und Vieren einen 3-regulären Graphen auf jenen des zweiten Typs bilden. Beide Knotenzahlen gerade, zusammen aber q+2=7. Widerspruch, vollständiger Handbeweis. Er sperrt MP⁺(5) ohne Gruppenannahme, nicht MP(5) ohne Seitenannahme. Für q=9 würde man dagegen von einem binären Quotienten nicht auf ein MP⁺(9) schließen dürfen. Den q=9-Tripelzeugen habe ich hier nicht erneut erzeugt, die Aussage bleibt auf dem dokumentierten geprüften Zeugen.

## C. Kurzer Literaturabgleich zu §3a

**Urteil: teilweise bekannt.** Das gewöhnliche Desargues-Ableitungs-Hindernis ist klassisch. Den konkreten Satz über die aus zwei verschiedenen Schichten per Zweiertreffern konstruierte, davon verschiedene affine Ebene und die gemeinsame Leitkoeffizienten-Aussage in dieser Form habe ich nicht gefunden. Das ist eine begrenzte Wache, keine Neuheitsgarantie.

1. Chen, Y.; Kaerlein, G., *Eine Bemerkung über endliche Laguerre- und Minkowski-Ebenen*, Geom. Dedicata 2 (1973), 193–194, [DOI](https://doi.org/10.1007/BF00147856). Original nicht zugänglich im Suchlauf. Die Aussage wird explizit in Monzillo–Penttila–Siciliano, *Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order* (2024), [§1.3, Original im Volltext](https://link.springer.com/article/10.1007/s10623-024-01385-y), mit Literaturverweis [9] angegeben: eine desarguessche gewöhnliche Ableitung bei Ordnung 2,4 oder ungerader Ordnung erzwingt eine miquelsche Laguerre-Ebene. **Nicht** die neue X-Ebene. §3a kann also nach dem Fourier-Schritt auch durch diesen klassischen Satz und das folgende Bogenverbot beendet werden; Astra hat einen selbständigen Segre-Zählschritt gegeben.
2. Bisi, C.; Rinaldi, G., *Arcs in Laguerre planes*, P.U.M.A. 11 (2000), 23–32, [Autoren-PDF](https://docente.unife.it/cinzia.bisi/PUMA170.pdf), Prop. 2, S. 26–27 (Original). In einer miquelschen Laguerre-Ebene ungerader Ordnung q≥5 hat ein Bogen höchstens q Punkte. Jedes Außenwort einer zweiten kompatiblen Lage wäre ein Bogen der Größe q+1. Im Beweis wird bereits Segres Satz über Ovale in einer gewöhnlichen Ableitung eingesetzt. Das ist der unmittelbare Vorläufer von Astras letztem Schritt, aber die neu konstruierte Zweiertreffer-Ebene kommt dort nicht vor.
3. Steinke, G. F., *A remark on Benz planes of order 9*, Ars Combin. 34 (1992), 257–267. Original nicht neu gelesen. Expliziter Nachweis des Literaturstatus durch [Steinkes eigenen Vortrag 2012, S. 8 der PDF](https://www.math.auckland.ac.nz/~conder/SODO-2012/Steinke-SODO2012.pdf) und die vorgenannte Primärarbeit 2024 §1.3, Referenz [58]. Jede Laguerre-Ebene der Ordnung 9 ist miquelsch. Das ersetzt keine allgemeine Zweiertreffer-Aussage.
4. Steinke, G. F., *Finite Laguerre Near-planes of Odd Order Admitting Desarguesian Derivations*, Eur. J. Combin. 21 (2000), 543–554, [DOI](https://doi.org/10.1006/eujc.1999.0354). Nur bibliografische Treffer und Abstract, kein Volltext im Suchlauf. Naheliegender weiterer Vorläufer (Vervollständigung einer Near-plane; gewöhnliche innere Ableitung). Die zugängliche verwandte Eigenarbeit [Laguerre near-planes of order four, §1](https://ir.canterbury.ac.nz/server/api/core/bitstreams/ef72cbd9-7932-4abf-9641-165b546b2efc/content) erklärt die Ovalinterpretation der Kreise in der Ableitung. Eine Gleichsetzung mit §3a wäre ohne Original unzulässig.
5. Der klassische Zusammenhang zwischen Laguerre-Ebenen ungerader Ordnung, antiregulären Punkten und generalisierten Vierecken ist in [Laguerre geometry, Definition 4.1, S. 123](https://hub.hku.hk/bitstream/10722/144944/1/fulltext.pdf) ausgeführt. Er ist ein geometrisch verwandter Zugang, doch nicht direkt die X-Konstruktion aus zwei separat kompatiblen Schichten. Auch die gefundenen Arbeiten zu 2-intersecting families / Assoziationsschemata betreffen hauptsächlich Kreise einer *einzigen* Ebene, nicht diesen Zweischichten-Satz.

Empfohlene Formulierung für das Register: „Zusätzlich zum klassischen Ausschluss einer gewöhnlichen desarguesschen Ableitung bei einer kompatiblen Außenschicht zeigt das neue Argument, dass die aus Kreuz-Zweiertreffern erzeugte affine Ebene ebenfalls nichtdesarguessch ist (q ungerade, q≥5). Der Fourier-Schritt bindet beide Ebenen aneinander; Segre bzw. Chen–Kaerlein und Bisi–Rinaldi liefern die globale Obstruktion.“ Priorität des neuen Übergangs vorsichtig offenlassen.

## 4. Rechnungen (eigene Reproduktion, getrennt von Handbeweisen)

- Astra check.py, Blob cefa6dee504c94c7a708e375337dea2c7e0f16f7, output.txt 3ca6b35f5c4a22ca849a7dd70c0c5109f34e82dc: vollständiger Originallauf, diff leer, Exit 0. 14 Zeilen, inklusive q=3 Ergänzung, q=4 Negativkontrolle, RS-Außenwörter, lokale Matrizen und HL.
- Fable check.py, Blob d333f8ddf4d081f21fffb7d7bd5c362207ccaa0c, mp_model.py 97b37c8573be82534d1f127f1917b4f0ad073043, output.txt bbb662301d6fccaaa8c2812d190fbe4b2a261c78: kompletter Originallauf Standardbibliothek, erste 40 Zeilen nach Überschrift des output.txt exakt identisch, alle OK, Exit 0. SAT-Ausgaben nicht nachgelaufen (siehe K8). Beide Originalläufe reproduzieren lediglich die Programme der Autoren.
- Eigene Zusatzrechnung (Quelltext im Anhang, NumPy): einmal exakte Vereinigung der F_q-Spannen aller endlichen Sekanten im Frequenzraum. Zahl fehlender *Vektoren* bei q=3,5,7,9,11,13: 8,4,6,8,10,12. Bei q≥5 exakt die q−1 nichtnullen Achsenvektoren, bei q=3 weitere sechs; damit wird auch die Ausnahme q=3 sichtbar. Für q=9 wurde echte F_9-Arithmetik benutzt, nicht Z/9. Zum zweiten explizite unabhängige Kontrolle der Scherung der lokalen X-Ebene: alle q⁴ Einträge je Paar der Familien 0,1 bei q=3,5,7,9,11 stimmen mit den nichtvertikalen Geraden in neuen Koordinaten überein. Alle Kreispaarzahlen 0/1 stimmen mit (3), bei 11 insbesondere 605/6655. Das bestätigt K4 konkret. Es testet nicht die Existenz echter kompatibler Vollschichten.

## Teil 2 – Was sich ergibt (vermutet)

1. **Vermutet:** Für p=11 lohnt ein gezielter Zwang zu einem einzigen zyklischen Richtungstripel in der *neuen* X-Ebene. Nr. 350 würde dann §3a unmittelbar widersprechen. Die Eingänge sind zwei gekoppelte vollständige Schichten, nicht ein beliebiges 7-Netz; die N_i-Nebeninzidenz liefert zusätzliche Restriktionen. Keine Aussage, dass ein reiner lokaler Gram-Test diesen Zwang liefern könnte.
2. **Vermutet:** Beim nächsten Rechentest sollte man zwei Fixpunkte P,Q und die gemeinsame Wortliste durch P,Q zusammen mit den Zweiertreffer-Ebenen verwenden. Die explizit desarguessche lokale Positivkontrolle trennt sehr scharf zwischen einem bloßen Rang-/Paritätstest und einer tatsächlich globalen Obstruktion.
3. **Vermutet:** Fables H/P2 beruhen auf Semibiplanen, die X-Ebenen auf ganzen Schichtpaaren. Eine Inzidenzbedingung, die beide Objekte zugleich festhält, könnte entweder die Seitenannahme (S) erzwingen oder ersetzen. Ein SAT-Test ausschließlich für MP⁺(11) würde dagegen höchstens den bereits bedingten Seitenzweig erledigen.

## Anhang – eigener kleiner Prüfer

Auszuführen mit Python 3 und NumPy. Ausgabe unten. Keine Änderungen im Repository.

```python
from itertools import product,combinations
from collections import Counter
import numpy as np

def fld(q):
    if q!=9:
        return lambda x,y:(x+y)%q,lambda x,y:x*y%q,lambda x:(-x)%q
    # F_9 with z^2=-1, encode a+3*b.
    return (lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3),
            lambda x,y:((x%3)*(y%3)-(x//3)*(y//3))%3+3*(((x%3)*(y//3)+(x//3)*(y%3))%3),
            lambda x:(-x%3)+3*((- (x//3))%3))
def secants(q):
    add,mul,neg=fld(q)
    v=[(mul(x,x),x,1) for x in range(q)]
    covered={tuple(add(mul(a,u),mul(b,w)) for u,w in zip(x,y)) for x,y in combinations(v,2) for a,b in product(range(q),repeat=2)}
    miss=set(product(range(q),repeat=3))-covered
    axis={(a,0,0) for a in range(1,q)}
    assert axis<=miss
    if q>=5: assert miss==axis
    print('Fourier q=',q,'miss=',len(miss),'axis=',len(axis))

def local(q):
    add,mul,neg=fld(q); R=range(q); coeff=list(product(R,repeat=2))
    E=np.array([[add(add(mul(i,mul(x,x)),mul(s,x)),t) for x in R] for i in R for s,t in coeff]).reshape(q,q*q,q)
    X=(E[0,:,None,:]==E[1,None,:,:]).sum(axis=2)==1
    # slope-intercept transform of tangency plane; old s-group is vertical.
    inv4=next(a for a in R if mul(a,add(add(1,1),add(1,1)))==1)
    # E0-E1 has leading -1; double root iff discriminant =0:
    # (s-u)^2+4*(t-v)=0 -> t + s^2/4 = (u/2)*s+v-u^2/4
    half=add(inv4,inv4)
    for k,(s,t) in enumerate(coeff):
        newt=add(t,mul(inv4,mul(s,s)))
        for l,(u,v) in enumerate(coeff):
            assert bool(X[k,l])==(newt==add(add(mul(half,mul(u,s)),v),neg(mul(inv4,mul(u,u)))))
    B=Counter()
    for a,b in combinations(range(q*q),2):
        hit=int((E[0,a]==E[0,b]).sum())
        common=int((X[a]&X[b]).sum())
        B[hit,common]+=1
        assert common==hit
    print('local q=',q,'Desarguesian shear confirmed',sorted(B.items()))
for q in (3,5,7,9,11,13): secants(q)
for q in (3,5,7,9,11): local(q)

```

Ausgabe:

```text
Fourier q= 3 miss= 8 axis= 2
Fourier q= 5 miss= 4 axis= 4
Fourier q= 7 miss= 6 axis= 6
Fourier q= 9 miss= 8 axis= 8
Fourier q= 11 miss= 10 axis= 10
Fourier q= 13 miss= 12 axis= 12
local q= 3 Desarguesian shear confirmed [((0, 0), 9), ((1, 1), 27)]
local q= 5 Desarguesian shear confirmed [((0, 0), 50), ((1, 1), 250)]
local q= 7 Desarguesian shear confirmed [((0, 0), 147), ((1, 1), 1029)]
local q= 9 Desarguesian shear confirmed [((0, 0), 324), ((1, 1), 2916)]
local q= 11 Desarguesian shear confirmed [((0, 0), 605), ((1, 1), 6655)]
```
