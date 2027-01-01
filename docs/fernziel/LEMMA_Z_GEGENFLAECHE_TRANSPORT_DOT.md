# Lemma Z, Rand 4 – gemeinsame Gegenfläche: Doppel-Kern, Portpaarpreis und Fortsetzungsbarriere

**Ergebnis zuerst.** (K4) bleibt offen; ein Modell, das alle B-Eingänge erfüllt, ist nicht gefunden. Die verschärfte Hürde aus Nachtrag 441 lässt sich aber auf **zwei verschiedene, echte Portzeilen derselben Gegenfläche** reduzieren. Es genügt, einen gewichteten Preis für deren *gemeinsame Orientierungslisten* zu zeigen. Die betreffenden Ersatzmarken lassen sich dabei in allen vier Darstellungen gleichzeitig mit paarweise verschiedenen Änderungsrichtungen wählen. Der Transport in den tatsächlichen Wortraum ist jetzt exakt; ausgerechnet die ausgewählten Fremdwortzeugen haben jedoch paarweise Abstand mindestens drei. Ihre Einheitskugeln können also keinen unmittelbaren Kugelpreis liefern.

In der Gegenrichtung schließe ich die gesamte Klasse der in 441 verwendeten kleinen Achsenblöcke sogar nach einer beliebigen globalen Auffüllung aus, **sofern ein positiver Anteil der vorgesehenen markierten Pfade erhalten bleiben soll**. Der Widerspruch folgt bereits aus der vollständigen Portfortsetzung und dem Flächenbudget. Zur Kontrolle konstruiere ich auch neue echte Wortmengen: dieselbe Gegenfläche hat alle q regulären Erweiterungen und viele echte Doppellochmarken mit disjunkten realen Zeugen. Optional erhalten auch die ersten gegenüberliegenden Pfadflächen q−2 reguläre Erweiterungen. Ein weiterer Mehrpfadbau macht den *ungefilterten* gewichteten Preis pro festem Gegenflächen-Portpaar unbeschränkt. Diese Modelle passieren ausdrücklich nicht den vollständigen Viergraph-Kern aus 441 und sind keine B-Gegenmodelle.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz DK:** gemeinsame Streichung zusätzlich nach realem Zeugenregister und Orientierungslisten der Portzeilen; Kosten O(qB) | H aus Ü | alle B-Eingänge, echte Markierungen, feste Schwellen |
| **Satz HM:** gleichzeitig in vier Graphen trägt mindestens die Hälfte der Restmarken eine wachsende Matching-Familie von Alternativen, auf beiden Seiten der Markierung zum größeren Grad hin orientiert; j- und v-Symbole sowie dritte Portachsen paarweise verschieden | H | Restkern von 441, keine Lockerung von Nr. 460 |
| **Satz PT:** gewichtete Zählung nur von hoch→hoch-Ersatzpaaren über einem Gegenflächen-Portpaar; mindestens konstanter Anteil der alten Restmasse; O(qB) mögliche Portpaar-Schlüssel | H | äquivalente hinreichende Resthürde, nicht die fehlende obere Schranke |
| **Satz WT:** projizierte Fremdwortzeugen der Matching-Familie sind verschieden, ihre Abstände sind 3 oder 4; keine Einheitsball-Überlappung zwischen ihnen | H/N | echte Doppellöcher, feste Gegenfläche |
| **Korollar AP:** kein Erhalt von Ω(B) Pfaden mit einem Nachbarn in einem datenabhängigen o(q)-Richtungsregister, das durch o(q) feste Wächterachsen gelesen werden kann; speziell alle kleinen Achsenblockmodelle | H aus Ü (UC) | vollständige globale Portfortsetzung und Flächenbudget; auch nach Auffüllungen |
| **G-Stern, GE-Stern, G-Mehrpfad**: tatsächliche Gegenproben mit vielen echten Markierungen am selben G, realen Fremdwortzeugen; im Mehrpfadbau divergiert der ungefilterte Portpaarpreis | H/N | volle Länge q+2, geradeneinfach; scheitern an globaler Blockierung, Randdichte bzw. Viergraph-Kern und vollständiger Fortsetzung aller Pfadflächen |
| (K4) allgemein, fester Abstand über 4, Lemma Z | V | nicht erreicht; §6 nennt genau den fehlenden Preis |

H = hergeleitet; N = nachgerechnet; Ü = übernommen; V = offen/vermutet. Kein Repo-Eingriff, kein Lean-Lauf, keine Fremdgegenlese der neuen Aussagen.

**Lesestand.** [Merge #954](https://github.com/Justus42/covering-arrays-theory/pull/954) wurde am 01.01.2027, 21:16:14 UTC als [f58d769d8209d7835c10c16f5e4b4712290c99e4](https://github.com/Justus42/covering-arrays-theory/tree/f58d769d8209d7835c10c16f5e4b4712290c99e4) vollzogen; erst danach begonnen. Gelesen: THEOREMS Nr. 455, 457, 460, 465, 466, 469, 471, 472; WIEDERVERWENDUNG §§1–4 (Nachtrag 441); GEGENLESE_STREUUNG_K4_HELIUM; STREUUNG, K4, METHODENPILOT §§8–9, GITTER_KOPPLUNG §§2–3, 5.3, DOPPELLOCH_WAECHTER, GLOBAL, HAEUFUNG, AGREEMENT/UC, KONTEXT_SCHATTEN, RC_DOPPELLOCH, PORTKOPPLUNG und ABGLEICH. Links am Ende.

## 1. Rahmen und genaue Objekte (Ü)

Wie in 441: n=q+2, B=q^q, Q=B/q², S geradeneinfach, blockierend, |S|=B+(4+o(1))Q. Die behaltenen schweren Flächen heißen 𝓗. Wir verwenden insbesondere

    |𝓗| = O(B/q),  Σ_L a_L² = O(B),
    Σ_F m_F(m_F−1) = O(qB),
    |{h=0}| + Σ_{h≥3}h² = o(qB).

Außerdem alle B-Eingänge der genannten Nummern, ausdrücklich die q−o(q) sauberen Fortsetzungen der ausgewählten Pfadflächen und den globalen Portgraphen R. Der gerichtete Portverlust Δ_Port über beide Ankerkopien aller behaltenen Flächen ist o(B) (Nr. 460 §3.2 und Nr. 457).

Nach den Streichungen ST und TA-Z (Nr. 469 in korrigierter Fassung) arbeiten wir mit einer markierten Familie echter Z-Kreuzungen. Paare mit gemeinsamer Achse werden durch AS bezahlt; Ecken ohne echten Zeugen durch die Korrektur zu ÄQ in Helium. Auf jedem betrachteten Pfad L_i sind Δ_L die Defekte nach FW; Σ_L |Δ_L|=o(qB). Jede wahre Marke hat einen vorab fest gewählten wirklichen Fremdwortzeugen z, der sich in den beiden Endachsen vom virtuellen Punkt y unterscheidet. MP ist injektiv auf die entsprechend markierten Zeugentupel. Keine unmarkierte Rückrechnung aus Abstand vier.

Schreibe N für die Anzahl der geordneten Markierungen in einer der vier Darstellungen (es ist dieselbe Anzahl in jeder Darstellung). Wir testen eine Teilfolge mit N/(qB)→∞, wenn der Z-Preis nicht trägt. Das Ziel ist N=O(qB), nicht bloß eine obere Schranke o(q²B).

Für ein gerichtetes Doppelpaar schreibe seine Mitten i,j, seine Enden a,b bzw. c,d, mit disjunkten Tripeln. Wähle eine der vier Darstellungen (u,v)∈{a,b}×{c,d}. Im Vierwürfel mit freien Paaren I={i,u}, J={j,v} ist E die I-Pfadfläche und G die J-Pfadfläche. Graphindizes, Stellung der Mitten, einfache Kanten, Streichungen und b(E) sind genau wie in 441 §2. Insbesondere zählt b(E) potentielle andere Knoten derselben Seite mit einer Abweichung oder bei zwei Abweichungen wenigstens einer Mischung niedrigen R_X. Diese Zahlen werden vor der Streichung festgelegt. Für feste K,ℓ gilt

    Σ_E(1+b(E)) = O_K(qB),     d(E)>ℓ(1+b(E))                 (1)

im nichtleeren Restkern, nachdem insgesamt O_{K,ℓ}(qB) Markierungen entfernt wurden (in allen vier Graphkopien gleichzeitig).

R_X ist die Last D_X²/(e_X²+Σ_j r_j(X)²) aus 441. Wir verändern diese Definition und die vorausgesetzten B-Eingänge nicht.

## 2. Angriff in positiver Richtung: tatsächliche Portzeilen

### 2.1 Doppel-Kern (DK) mit zusätzlichen Registern (H)

Für eine feste Gegenfläche G mit freiem Paar {j,v} und der markierten Mitte j ist eine **Portzeile** ein leeres L_j in G aus M. Der zweite Pfadnachbar H_jd (d≠j,v) ist eindeutig; d ist die Portfarbe in der Kopie mit Anker j. Die beiden schweren Flächen bilden einen regulären Dreierschnitt. Verschiedene solche j-Geraden in G haben verschiedene d: je d gibt es nur eine schwere jd-Fläche im gemeinsamen regulären Schnitt, und ihre Schnittgerade mit G ist eindeutig. Dies benutzt ausschließlich die bereits vorhandenen sauberen und behaltenen Pfade.

Für eine Portzeile bezeichne λ=|Δ_L|. Es gibt höchstens λ zulässige echte Mittensymbole α. Für einen markierten Punkt y auf ihr sei

    record = (j,G,d,α,z_j)

mit dem festen wirklichen Zeugen z_j der j-Inzidenz (α=y_j). Dieses Register enthält in jeder Darstellung und für jede Endpunktrolle höchstens Σ_L|Δ_L| Einträge bis auf einen konstanten Faktor: jede j-Gerade aus M hat exakt zwei markierte schwere Nachbarflächen. Insbesondere sind es o(qB) Einträge. Ein Record kann viele Markierungen mit verschiedenen anderen Pfaden tragen; z_j bleibt dabei derselbe.

Fixiere noch eine ganze Schwelle L≥1. Zusätzlich zum Streichschritt (1) sind zwei weitere Schritte zulässig:

- Lösche alle Markierungen eines Records, wenn er aktuell höchstens L davon trägt.
- Für eine Portzeile (j,G,d) nenne den entgegengesetzten Orientierungs-Schlüssel (i,u) aktiv, wenn mindestens eine ihrer Markierungen diesen Schlüssel benutzt. Lösche sämtliche Markierungen auf dieser Portzeile, wenn aktuell höchstens L verschiedene Schlüssel aktiv sind. Bei festem Schlüssel gibt es höchstens λ Markierungen, denn G, j, d und α bestimmen y, und i bestimmt den anderen Pfad; die ausgewählte Darstellung bestimmt u. Der Löschpreis ist höchstens Lλ.

Lösche immer gleichzeitig in sämtlichen vier graphischen Darstellungen und beiden Rollen. Jeder zahlende Record bzw. jede zahlende Portzeile wird endgültig leer, genau wie der zahlende Knoten aus 441. Deshalb sind die beiden Zusatzpreise zusammen höchstens C L Σ|Δ_L|=o_L(qB); die alte Zahlung O_{K,ℓ}(qB) bleibt unverändert. **DK:** Bei unbeschränkt wachsender Paarmasse bleibt also für beliebige feste K, ℓ, L ein gemeinsamer Kern erhalten, in dem (1) gilt, jeder benutzte Record mehr als L markierte Partner und jede benutzte Portzeile mehr als L verschiedene Gegenschlüssel besitzt.

Die Aussage ist nicht bloß eine hohe mittlere Gradzahl. Sie gilt auch nach jeder weiteren der drei deletionsbedingten Streichungen, wenn man bis zu ihrem gemeinsamen Fixpunkt streicht. Sie benutzt die echte feste Zeugenwahl, nicht eine numerische Zusammenfassung der Kugeltreffer.

### 2.2 Hoch–hoch-Matching an derselben Gegenfläche (HM) (H)

Orientiere in jedem der vier Restgraphen jede markierte Kante zum Endknoten mit größerem aktuellem Grad, bei Gleichstand deterministisch. Für einen Knoten G setze

    D_G = d(G),       A_G = Zahl der zu G orientierten Kanten.

Über alle Graphen einer Darstellung gilt exakt Σ_G A_G=N, Σ_G D_G=2N. Für 0<ε<1/8 kosten die Kanten mit Ziel A_G<ε D_G insgesamt höchstens 2εN. In den vier Darstellungen zusammen scheiden damit höchstens 8εN Markierungen aus. Dies ist eine statistische Teilwahl des gemeinsamen Kerns, keine Behauptung, sie sei selbst ein neuer Fixpunkt.

Betrachte eine übrige Marke EG mit Orientierung zu G. Betrachte nur alternative Nachbarn E' von G, deren Kanten ebenfalls nach G orientiert sind. E' muss mit E in beiden festen J-Symbolen differieren und beide Mischungen müssen R_X>K haben. Abzug des Ausgangsknotens und von höchstens b(E) Ausnahmen lässt

    mindestens A_G−1−b(E) > (ε−1/ℓ)D_G                  (2)

Alternativen, da D_G≥d(E)>ℓ(1+b(E)).

Jeder dieser alternativen Knoten E' hat d(E')≤D_G. Alle Nachbarn von G mit demselben j-Wert (bzw. v-Wert) wie E' sind entweder E' selbst oder haben nur eine Abweichung von E'. Deshalb gibt es in einer solchen Zeile/Spalte weniger als D_G/ℓ Nachbarn: ihre Zahl ist ≤1+b(E')<d(E')/ℓ. Das ist gerade der Nutzen der zweiten, gleichsinnig hoch orientierten Marke, den 441 noch nicht ausdrücklich verwertet.

Bilde jetzt aus den Alternativen ein bipartites Inzidenzdiagramm auf den tatsächlichen j- und v-Symbolen im Gegenflächenquadrat. Keine Doppelkanten (E' ist durch beide Symbole bestimmt). Nach (2) hat es mehr als (ε−1/ℓ)D_G Kanten, jede Zeile und Spalte Grad <D_G/ℓ. Greedy löscht mit jeder gewählten Kante weniger als 2D_G/ℓ Kanten. Ein Matching der Größe mindestens

    floor((εℓ−1)/2)                                             (HM)

ist daher möglich. Für ε=1/16 bleiben mindestens N/2 Originalmarken in **allen vier** Darstellungen übrig. Für ℓ beliebig groß, N/(qB)→∞, ist die Zahl in HM beliebig groß. Jede Alternative ist selbst eine Markierung des gemeinsamen DK-Kerns. Insbesondere besitzt sie weiterhin die großen Listen aus §2.1.

Die v-Werte dieses Matchings gehören zu verschiedenen j-Geraden in G. Nach §2.1 sind ihre dritten Portfarben d' paarweise verschieden; j-Werte α' sind ebenfalls paarweise verschieden. Da E' zudem bezüglich E zwei Abweichungen hat, sind d' verschieden vom d der Ausgangsmarke. Das gilt bei Vertauschung der Seiten analog.

**Gewinn gegenüber 441:** Nicht nur viele geänderte Punkte am selben G; wir können die Alternativen zu einem Matching auf zwei echten Symbolklassen und damit auf verschiedenen realen Portzeilen und verschiedenen Mittenwerten ausdünnen. Beliebig große Mehrfachheit einer einzigen Richtung bzw. eines einzigen Symbolwerts ist für diese Alternative ausgeschlossen. Unsichere Parallelfasern bleiben im b-Preis enthalten, werden nicht wegidealisiert.

### 2.3 Gewichteter Portpaarpreis (PT) (H)

Für G,j und einen anderen Orientierungs-Schlüssel ξ=(i,u) definiere
m_{G,d,ξ} als Zahl der Markierungen auf Portzeile d in dieser Graphkopie. Der Vierwürfel ist durch G und ξ bestimmt (alle anderen festen Koordinaten bleiben erhalten). Sein Grad an G ist D_{G,ξ}=Σ_d m_{G,d,ξ}. Wahl der Mitte ist Teil des Schlüssels. Setze m^+ analog nur für Kanten, die zu G orientiert sind.

Für zwei verschiedene Portzeilen d,d' summiere über die gemeinsamen Schlüssel und über zwei zu G orientierte Markierungen auf diesen Zeilen, die auch verschiedene j-Werte haben und deren Mischungen beide R_X>K besitzen. Jede solche geordnete Paarung trägt 1/D_{G,ξ}. Nenne den Beitrag V_{G,j;d,d'}.

Für eine Darstellung gilt aus (2) und mindestens (1−2ε)N guten Originalmarken:

    Σ_{G,j} Σ_{d≠d'} V_{G,j;d,d'}
        ≥ (1−2ε)(ε−1/ℓ) N.                                    (PT1)

Für ℓ≥32, ε=1/16 ist der Faktor mindestens 7/256. Umgekehrt ist diese Summe höchstens N, weil jede Originalmarke höchstens D_{G,ξ} Alternativen in ihrem Graphen besitzt. Der Summenbereich der *Schlüssel* (G,j,d,d') hat Größe höchstens 2 q² |𝓗|=O(qB), denn G hat zwei mögliche Anker und höchstens q Ports je Anker. Daher reicht eine obere Schranke O(1) im Mittel je Portpaar, und sogar **nur in einer der vier Darstellungen**.

Wir haben jetzt die präzise Antwort auf die Frage nach einer Zählung über Gegenflächen und Richtungen: die richtige Skala entsteht bei *zwei* Portzeilen derselben Gegenfläche. Für den verlangten Preis ist weder eine Zählung aller Vierwürfel noch der bisherige ungewichtete Quadratpreis der Zwischenflächen nötig.

Die vorhandene obere Schranke ist jedoch nur

    V_{G,j;d,d'} ≤ Σ_ξ (m^+_{G,d,ξ} m^+_{G,d',ξ}) / D_{G,ξ}     (PT2)
                  ≤ Σ_ξ min(m^+_{G,d,ξ},m^+_{G,d',ξ})/ℓ.

Die letzte Ungleichung benutzt den obigen Zeilenpreis m_{G,d,ξ}<D_{G,ξ}/ℓ bei einem hoch orientierten Eintrag; symmetrisch d'. In der Summe stehen nur tatsächlich gemeinsame Orientierungs-Schlüssel. Der ungewichtete Ausdruck kann von der Anzahl dieser Schlüssel und von beiden Defektmengen wachsen. Weder |𝓗| noch Σ a_L² kontrollieren dieses Listenprodukt. (PT1) verkleinert die zu kontrollierende Familie, aber (PT2) ist noch nicht O(qB) summierbar.

Für Klarheit: Ein **hinreichender neuer Zwischensatz** wäre z.B. eine O(qB)-Schranke auf die rechte Seite von PT2 vor dem Faktor 1/ℓ, für eine Darstellung und feste K,ℓ. Die schwächere, wirklich benötigte Behauptung ist die mittlere O(1)-Schranke für V selbst, nur nach allen DK-Streichungen und nur für die zwei hoch orientierten, hochlastig mischbaren Portzeilen. Gerade das ist die offene Stelle. Sie darf nicht aus Injektivität der Schlüssel abgeleitet werden: der Schlüssel (G,j,d,d') bestimmt nicht ξ und nicht die beiden Mittensymbole.

### 2.4 Transport im wirklichen Wortraum (WT) (H)

Seien y,y' die Punkte zweier in HM ausgewählter Markierungen an G. Ihr j-Wert ist verschieden, ihr v-Wert verschieden, alle außerhalb J festgelegten Werte sind gleich. Die beiden G-Pfade benutzen die verschiedenen dritten Achsen d,d'. Ihre festen echten Fremdwortzeugen z_G(y),z_G(y') weichen von y bzw. y' genau auf {v,d} bzw. {v,d'} ab. Das ist ZG/FW, nicht eine frei gewählte Surrogatmarkierung.

Also unterscheiden sich die **realen Zeugen** in j, d und d' sicher. Sie können sich noch in v unterscheiden. Ihr Abstand ist genau 3 oder 4. Setzt man d bzw. d' wieder auf das G-Symbol, erhält man zwei virtuelle Projektionen auf G mit den zwei verschiedenen ursprünglichen j-Werten; sie sind verschieden. Sogar aus G, d und dem realen Zeugen lässt sich die v-Koordinate von y aus dem inversen Port ablesen und α=z_j; es geht innerhalb des festen Schlüssels keine Information verloren.

Folglich sind die Einheitskugeln der Zeugen der HM-Auswahl paarweise disjunkt, unabhängig von deren Anzahl. Hier trifft der alte virtuelle-zu-reale Transport aus 438 §9 einen echten zusätzlichen Eingang, aber zeigt zugleich eine scharfe Grenze: der direkte Kugelpreis für *diese* Zeugenpaare ist null. Das globale Kugelgesetz kann weiterhin bei anderen, durch Fortsetzungen erzeugten Wörtern zuschlagen. Es wird nicht bestritten, dass es einen mittelbaren Preis gibt.

Die gleiche Gegenfläche besitzt an jeder benutzten Portzeile nach DK viele weitere echte Partner derselben festen Fremdwortmarke. Auch hier reicht die erste Bilanz nicht: das Register aller (G,j,d,α,z) hat nur o(qB) Einträge, aber man braucht die zweite Bilanz seiner Orientierungsnachbarschaften. Genau diese kann in PT2 unbeschränkt wachsen.

**Abbruch des positiven Versuchs.** Ich habe die Paarbuchung in beide Richtungen (über Änderung der festen Symbole und über tatsächliche Zeugen samt inverser Portfarbe) ausgeführt. Eine obere Schranke folgt daraus nicht. Ein reines Abstand-zwei- oder Projektormoment greift bei WT aus strukturellem Grund nicht; eine unmarkierte Abstand-vier-Zählung wäre erneut der Fehlschluss aus Nr. 471. Ich versuche daher nicht, die fehlende Schranke durch ein höheres unmarkiertes Moment zu ersetzen.

## 3. Richtung Gegenmodell: robuste globale Auffüllungsbarriere für kleine Achsenblöcke (AP)

[Ü] Aus AGREEMENT §2.3 (UC, Nr. 465) folgt die folgende konditionale Orientierungsbilanz. In der Portgraphkopie mit Anker i fixiere eine beliebige, auch in Kenntnis des Arrays wählbare Menge R_i von höchstens r Wächterachsen außerhalb i und deren Symbolvektor s. Für j außerhalb R_i∪{i} sei M_{i,j,s} die Zahl der Knoten dieser Farbe und dieses Wächterwerts. Bei Wechsel zwischen zwei solchen Farben bleibt s unverändert, und die Kanten bilden ein Matching; die Differenz der Klassenstärken wird durch fehlende Ports bezahlt.

Summiert über i,s und j gilt (M=2|𝓗|)

    Σ_{i,s,j} |M_{i,j,s} − M_{i,s}/|J_i|| ≤ 2 Δ_Port/(q+1−r),

wobei J_i die q+1−|R_i| übrigen Farben sind.

[H] Speziell für beliebige, von i und s abhängige Listen A_i(s)⊆J_i mit höchstens t Farben können höchstens

    t M/(q+1−r) + 2 Δ_Port/(q+1−r)

Portknoten ihre Farbe in ihrer Liste haben. Für Farben in R_i beträgt der analoge Preis (UC ohne Wächter) höchstens rM/(q+1)+2Δ_Port/(q+1).

Ein Portknoten (i,F_ij) enthält höchstens q verschiedene i-Geraden. Daher gilt der neue, direkt auf Pfade formulierte Ausschluss:

**AP.** Ist r+t=o(q), können nur o(B) ausgewählte Pfade auch nur einen schweren Nachbarn mit einer solchen vorhergesagten Farbe haben. Dasselbe gilt für jede Auswahl von M nach den Streichungen. Im Beweis wird das Eingabe-Array nicht geändert. Wächter und Listen dürfen von der gesamten Geometrie abhängen, nur der einzelne gelesene Schlüssel s verwendet ≤r feste Achsen und die Liste hat ≤t Elemente.

Insbesondere für jede feste oder nachträglich gewählte Achsenblockpartition mit maximaler Blockgröße s=o(q) setze r=0 und A_i gleich dem Rest von i's Block. Kein positiver Anteil von M kann einen intern orientierten Nachbarn haben.

**Anwendung auf 441 §3.** Die ursprünglichen Pfadflächen verbinden zwei der drei Listen desselben 3p-Blocks. Alle ursprünglich markierten Pfade haben intern orientierte Nachbarn, q+2=3mp, m=p², also 3p=o(q). Wenn eine Auffüllung auf die wirkliche Randfolge die markierten Pfade weiterhin in M hält, müssen die zugehörigen ursprünglichen schweren Flächen in 𝓗 enthalten bleiben. AP verbietet dann |M_alt∩M|=Ω(B), ganz unabhängig davon, welche zusätzlichen Wörter und zusätzlichen cross-block-Flächen man einschiebt.

Das ist stärker als die bloße Rechnung F_*/N≈3/p im ursprünglichen Modell: **keine Auffüllung, auch keine gezielte mit beliebigen Kreuzblock-Erweiterungen, kann seine intern markierten Pfade mit positiver Dichte erhalten und gleichzeitig das B-Flächenbudget samt globaler Fortsetzung erfüllen.** Überlagerte Kopien mit gleicher Achsenpartition sind ebenfalls erfasst. Eine Mischung verschieden orientierter Kopien ist nur erfasst, soweit deren erlaubte Nachbarn durch die kleinen Wächterlisten lesbar sind. Für beliebige Datenabhängigkeit von q−O(1) Koordinaten gibt AP keine Schranke.

434 §3 ist ebenfalls von der einfachen Variante betroffen: die m=o(q) vorgesehenen Mitten sind ein kleines festes Achsenregister. Jede ihrer ausgewählten Pfadflächen hat ein freies Achsenpaar aus einer vorgesehenen Mitte und einer Endachse. In der Portkopie mit der Endachse als Anker liegt die Farbe in der kleinen Mittenliste. Ein solcher Knoten zählt höchstens q zugehörige Mittengeraden in derselben Fläche. UC mit r=0 liefert daher auch hier nur o(B) solcher erhaltbarer Pfade. Auch dort ist der fehlende Faktor nicht durch private Ergänzung zu reparieren.

## 4. Neue wirkliche Gegenproben: G-Stern, GE-Stern und G-Mehrpfad (H/N)

Diese Konstruktionen illustrieren, warum der Portpaar-Schlüssel ohne die echte gleichzeitige globale Kernbedingung noch nicht bezahlt ist. Sie sind positive endliche geometrische Kontrollen, **kein** behaupteter Rand-4-Gegenbeweis. Die Wortmengen liegen von Anfang an in Länge q+2; die B-Bedingung wird nicht für einen verkürzten Raum umdefiniert.

### 4.1 Ein Gegenflächensystem mit q regulären Erweiterungen (H)

q=2r gerade, δ=max(3,floor(sqrt(r))), r>2δ+1. Alphabet {0,…,q−1}; A={0,…,r−1}, C={r,…,q−1}. Achsen j,v und k_t für jedes t im Alphabet (also q+2 Achsen). G ist die jv-Fläche mit allen k=0. Setze in G alle (a,a), a∈A (r Wörter).

Für jedes t baue den Dreierschnitt U_t mit freien Achsen j,v,k_t, alle anderen k=0. Es werden nur die folgenden Wörter mit k_t≠0 ergänzt.

- t∈A: zwei Matchings (j∈C,v=t,k∈{1,…,r}) und (j=t,v∈C,k∈{r,…,2r−1}), jeweils monoton gepaart. Sie teilen genau ein k-Symbol. Die drei schweren Flächen haben r,r+1,r+1 Wörter; |U_t∩S|=3r.
- t∈C: schreibe C zyklisch modulo r und D_t={t+1,…,t+δ} darin. Setze C_t=C∖({t}∪D_t), c=r−δ−1. Zwei Matchings j∈C_t,v=t,k=1,…,c und j=t,v∈C_t,k=c+1,…,2c. Die restlichen 2δ+1 von null verschiedenen k-Werte werden mit paarweise verschiedenen (j,v)-Paaren gepaart:
  
      (D_t × {t+1}) ∪ ({t+1} × (D_t∖{t+1}))
       ∪ {(t+3,t+2),(t+2,t+3)}.

  Diese Paare sind verschieden und liegen in D_t². Es entstehen |U_t∩S|=3r−1 Wörter, schwere Flächen r,c,c, alle anderen Belegungen O(δ). Alle Werte auf jeder der drei Achsen kommen vor. Damit ist jede Zweifläche des jeweiligen U_t blockiert.

Geradeneinfachheit innerhalb U_t folgt aus den Matchings, den disjunkten k-Listen (ein gemeinsamer Wert im ersten Typ kostet zwei andere Unterschiede), den disjunkten j-/v-Projektionen wo nötig und den verschiedenen Fremdpaaren. Zwischen verschiedenen U_t außerhalb G unterscheiden sich zwei k-Stellen. Die einzige gemeinsame G-Schicht ist genau G. Somit sind die U_t sämtlich regulär in der asymptotischen Toleranz O(δ/q); die Portwerte an G sind t, jeweils einmal pro Anker. Kein isolierter 4-Würfel: alle q Ergänzungsachsen von G sind vorhanden.

Für t∈C ist der Punkt y_t=(t+1,t,0,…,0) ein echtes Doppelloch des j-Pfads im U_t. Die beiden Endgeraden v,k_t sind leer, die Mittengerade j ebenfalls leer, und der j-Wert t+1 fehlt in den beiden j-Projektionen. Als Zeuge wähle das Fremdwort aus dem Paar (t+1,t+1) mit k≠0. Dessen Projektion auf G ist gerade (t+1,t+1), verschieden für verschiedene t. Sie erhält genau einen Treffer aus dem gesamten G-Stern: keine gewöhnliche Paarung mit gleichem C-Wert, und Differenz null tritt unter den angegebenen Fremdpaaren nur einmal auf (die zwei Zusatzpaare haben Differenzen ±1). Alle gewählten projizierten Zeugen haben h=1.

### 4.2 Gegenüberliegender wirklicher Pfad und optionale Erweiterungen (H/N)

Wähle die drei Achsen (i,u,b) aus den k_t mit t∈A, etwa k_0,k_1,k_2. Für jedes ausgewählte y_t (j,v wie oben, sonst null) setze in seinem Dreierschnitt mit diesen drei freien Achsen die drei Matchings und ein Wort ein:

    (i,u,b) ∈ (x,x,0), x=2,…,r;
                (x,0,x−(r−1)), x=r+1,…,2r−1;
                (1,x,x), x=r+1,…,2r−1;
                (0,1,1).

Alle Koordinatenwerte treten auf; die drei schweren Flächen haben je r−1 Wörter, der Überschuss ist r−2. Das letzte Wort ist echter Zeuge zur Mitte i. Alle neuen Wörter haben mindestens zwei nichtnull k-Koordinaten, die drei freien Achsen sind disjunkt von {j,v,k_t}. Zwei verschiedene y_t ändern beide j,v-Werte, so dass ihre Einbauten geradeneinfach bleiben. Alte G-Stern-Wörter mit einem nichtnull k∈{i,u,b} können mit den neuen nicht auf Einheitsabstand kommen: ihre j,v-Werte liegen nicht beide in C. Bei k außerhalb der drei Achsen sind schon die äußeren Unterschiede ausreichend. Die tatsächlich gewählten j-/i-Mittengeraden besitzen genau zwei schwere Nachbarn (für große q; die Prüfinstanzen verwenden die Schwelle r−δ−1).

Für I={i,u}, J={j,v} haben wir am selben G je ein echtes Markierungspaar mit disjunkten Tripeln in jeder der r gewählten Zeilen und Spalten des jv-Quadrats. Die G-Zeugen projizieren injektiv auf G, h=1 an den Projektionen. Die Kugeln dieser echten Zeugen sind disjunkt.

**GE-Variante:** Auch E=iu bei b=0 erhält q−2 reguläre Erweiterungen (alle bis auf j,v). Die ursprüngliche b-Erweiterung benutzt die Portwerte (i=1,u=0). Den q−3 übrigen k außerhalb {j,v,i,u,b} ordnen wir verschiedene gemeinsame i,u-Portwerte ω aus {2,…,q−1} zu. Die Grundschicht E ist das Diagonalmatching auf A_E={2,…,r}. Für jede dieser k-Erweiterungen wählen wir wie in §4.1 zwei Matchings in den Ebenen i=ω, u=ω:

- ω∈A_E: freie i- bzw. u-Werte aus dem Komplement von A_E (r+1 Werte); zwei k-Listen der Größe r+1 aus den q−1 Nichtnullwerten, mit Schnitt drei.
- ω∉A_E: wähle δ Nichtnullwerte D im Komplement von A_E außer ω, benutze für beide Matchings das übrige Komplement außer ω,D (r−δ Werte). Die letzten 2δ−1 k-Werte erhalten die Fremdpaare aus D×{d₀} ∪ {d₀}×(D∖{d₀}).

E ist bei k=0, die Größen sind r−1 bzw. r+1 / r−δ, damit regulär bis O(δ/q). Durch den vorhandenen G-Stern kann im jeweiligen U_E,k auf der k-Geraden durch y_t höchstens ein zusätzliches Wort mit i=u=0 liegen. Vermeide seinen k-Wert für die maximal zwei neuen Wörter mit i=0 oder u=0 (durch Umtauschen zweier k-Werte in ihrem Matching). Alle dabei eingefügten Wörter haben mindestens zwei nichtnull k-Koordinaten; diejenigen mit nur einer nichtnull i/u-Koordinate unterscheiden sich nun von dem alten Wort mindestens zweimal. Fremdpaare sind auf Nichtnullsymbolen. Die übrigen Geradeneinfachheitsprüfungen sind die der ersten Variante und zwei nichtnull verschiedene neue Erweiterungsachsen.

In U_E,k kann nur die erwähnte G-Stern-Zeile hinzukommen; andere Pflanzen haben einen anderen j,v-Fixpunkt oder eine andere äußere k-Achse. Der ursprüngliche G-Stern bleibt vollständig unverändert, weil die hinzugekommenen Wörter mindestens zwei nichtnull k-Achsen haben. E benutzt die verschiedenen Portwerte wie beschrieben. Die endlichen Instanzen prüfen tatsächliche Grade zwei der Portgeraden in der gesamten Wortmenge und die Mindestzahl brauchbarer besetzter Geraden aller beteiligten schweren Flächen bei der expliziten Prüfschwelle; s. §5. Ich behaupte nicht die q−o(q)-Fortsetzung der *anderen beiden* Pfadflächen des jeweiligen Markierungspaars.

### 4.3 Mehrpfadbau: der ungefilterte Portpaarpreis divergiert (H/N)

Verstärke die erste Variante ohne GE-Erweiterung. Unter den r Achsen k_t, t∈A, wähle m=floor(r/3) disjunkte Dreiergruppen I_s. An denselben d₀=max(3,floor(sqrt(r))) verschiedenen Punkten y_t (t∈C) setze für **jede** Gruppe die Konstruktion des ersten Absatzes von §4.2 ein. Verschiedene Gruppen haben disjunkte k-Träger von je mindestens zwei Nichtnullwerten und damit Abstand mindestens vier zwischen ihren neuen Wörtern. Innerhalb einer Gruppe sind die y_t-Punkte paarweise in j,v verschieden. Der G-Stern bleibt derselbe; Geradeneinfachheit wie oben.

Die Markierungen bezeichnen die m verschiedenen i-Pfade gegen den festen j-Pfad am jeweiligen y_t. Für jede Gruppe gibt es in der Darstellung I={i,u},J={j,v} genau d₀ Markierungen am selben G, für jede Zeile genau eine. G hat also Grad d₀, die ausgewählten E-Knoten je Grad eins. Der rohe, nach Gegenflächengrad gewichtete Beitrag eines **festen Paars von zwei verschiedenen G-Portzeilen** ist über die m verschiedenen Orientierungs-Schlüssel

    m/d₀ → ∞.

Das ist ein konkreter, geometrischer Gegenbefund zu einer O(1)-Schranke für den ungefilterten Preis pro (G,d,d'), auch mit q regulären Erweiterungen des Gegen-G und mit echten fest gewählten Zeugen. Der Beitrag entsteht nicht aus mehrfachen Kopien desselben Orientierungs-Schlüssels.

**Exakte Grenzen aller drei Konstruktionen.** Der Gesamtwürfel bleibt nicht blockierend: man fixiere drei der nicht zu den benutzten Dreiergruppen gehörenden Außenstellen auf Nichtnullwerte (in der Mehrpfadvariante genügen auch drei Stellen in drei verschiedenen Gruppen), und lasse j,v frei. Kein konstruiertes Wort kann diese Außenbelegung haben. Die Wortanzahl wächst nur polynomial in q, nicht wie B. Die alternativen E-Knoten haben bei der vorgegebenen Markierungsfamilie Grad eins im I,J-Graphen; also sterben sie bereits im ersten Schritt des gemeinsamen Kerns, selbst bevor die hohe R_X-Last beider Mischungen geprüft ist. Zudem fehlen den zweiten Pfadflächen die fast vollständigen Fortsetzungen. Die GE-Variante stellt lediglich die erste E- und G-Richtung nahezu vollständig her und testet den Transport; auch sie ist kein Gegenbeispiel zur gewichteten Resthürde nach DK und HM. Eine monotone Ergänzung, die alle B-Eingänge gleichzeitig erhält, ist nicht konstruiert.

Bei der Überprüfung auf globalen Kugelpreis muss man die Normierung beachten. Die endlichen Werte in §5 sind echte Summen in der ganzen Wortmenge (einschließlich nicht betrachteter Punkte); **nicht** als Kugelgesetz mit B eines Randarrays interpretiert. Ein Einpflanzen als seltene Keime in kleinere blockierende Hintergrundwürfel aus Nr. 460 §5.3 würde diese fehlenden globalen Voraussetzungen nicht ersetzen.

## 5. Gegenproben und Reproduktion

[Ü/H] Die positiven Sätze DK, HM, PT, WT verwenden die echten Z-Marken samt vorab gewähltem Zeugen und die volle Streichung sowie in AP den globalen Portverlust. Jeder bekannte Gegenversuch wurde hieran als Prüfstein geprüft; keine künstliche Gleichsetzung ihrer Modellmarken mit belegten echten Geraden.

| Prüfstein | Konkreter Befund für diesen Angriff |
|---|---|
| GK / GP, Nr. 466 | Lokale schwere Parallelflächen, injektive Ports, echte lokale Doppellöcher. Nur zwei äußere Änderungsachsen je Orientierung im Vierwürfel: R_X≤2 (auch bei dicken Fasern); die beiden vollständigen disjunkten Tripel / q−o(q) globalen Fortsetzungen fehlen. Der Kern HM greift nicht, und WT behauptet dort keinen lokalen Doppellochpreis. |
| V4 / V6+, Nr. 460 §5.3 | Voll blockierende lokale Würfel mit Kreuzungen. Einpflanzung in asymptotisch lokal extremale Hintergründe bleibt erlaubt. Geänderte Dimension und seltene Keime geben weder den globalen Kern noch echte dichte M. AP würde eine positive M-Masse auf den festen o(q) Keimachsegruppen abschneiden; kein lokaler Widerspruch behauptet. |
| TW / R, Nr. 466 | Echte Koordinatenflächen mit vielen Ports, bzw. Überlagerung an einem Anker. Keine realisierten Zeugenregister für ein gemeinsames Wort-S. DK/WT sind daher nicht anwendbar; AP allein muss diese Familien nicht ausschließen (keine feste kleine Orientierungsliste). |
| KM | Kompatible Marginalen und spektrale Bilanzen sind kein Array. Der Portverlust ist im Modell groß bzw. Nr. 457 nicht erfüllt. AP benötigt echten Portgraphen mit Δ_Port=o(B); kein Fehlschluss aus Marginalen. |
| Schicht 416 | Gemeinsames Zeugenregister / fester Koordinatenabgleich fehlt. Das Inzidenzmatching aus HM kann formal bestehen, aber die Rekonstruktion des wirklichen Portzeilen-Schlüssels nicht. |
| Schicht 425 | Echte Rückkoordinaten, jedoch modellweise Blocker/Besetzungen; die besetzten Geraden häufen sich und das globale Kugelgesetz scheitert. Keine Anwendung von WT als wirklicher Worttransport allein aufgrund der Geometrie. |
| Astra 434 §3 | Private Pfadflächen; keine Ersatzalternativen. Der vierfache Kern stirbt. Zusätzlich kann eine Auffüllung die ursprünglich auf o(q) Mitten konzentrierten Pfade nicht in Ω(B) Dichte erhalten (AP). |
| Astra 441 §3 | Voller Wiederverwendungstest in der Wortmenge, hohe R_X (auch bei Mischung). Portzeilen-Matching ist mit den rp Ersatzmöglichkeiten verträglich; daher kein Ausschluss durch die neue lokale Bedingung allein. Strukturbarriere AP: alle ursprünglichen Pfade intern in Blöcken 3p=o(q), daher unmöglich in Ω(B) Masse bei B-Flächenbudget und vollständigem Porttransport, auch wenn kreuzblockige schwere Flächen ergänzt werden. |
| Neuer G-/GE-/Mehrpfadbau | Echte Zeugen, viele verschiedene Portzeilen; konkreter divergierender unbereinigter Portpaarpreis in §4.3. Kernpruning löscht ihn wegen Grad eins. Alle fehlenden B-Eingänge sind in §4.3 aufgezählt. |

[N] Eigener endlicher Prüfer, Standard-Python, keine Solver: Er erzeugt die Wortmengen, kontrolliert alle deklarierten Dreierschnitte anhand der *vollen* Wortmenge, sämtliche zugehörigen j-/v-Portgrade, die wirklichen leeren Mittel- und Endgeraden, Fremdwortabstände und Projektionen, volle Geradeneinfachheit und eine konkrete globale ungetroffene Fläche. Er berechnet die Kugelbilanz exakt aus sämtlichen Abstand-zwei-Paaren; jeder Punkt mit h≥2 erscheint genau C(h,2) Mal. Zweite unabhängige Routine über Zweierprojektionen und Linienkonflikte, bei q=16 gegen direkten Paarvergleich getestet. Auch der Greedy-Matching-Preis ist über 511 nichtleere 3×3-Masken nachgerechnet. Das ist eine Kontrolle der elementaren Ungleichung, keine Verifikation des asymptotischen vollständigen Kerns.

Die genauen endlichen Referenzen stehen in der beiliegenden Datei referenz.txt. Die Ausgabe nennt q, Wortzahl, markierte echte Paare, Anzahl regulärer G-Fortsetzungen, Grad-2-Portquote, Minimum brauchbarer besetzter Geraden an den deklarierten schweren Flächen (hier operative endliche Schwere m_F≥r−δ−1), exaktes hohes Kugelmoment, maximale Trefferzahl und im Mehrpfadbau den **rohen** Preis m/d₀. Die Schwelle 0,49q in B ist asymptotisch; die kleinen Prüfinstanzen sind deshalb nicht als B-Fälle zu lesen.


**Auszug der Referenzausgabe (N):**

| q | Variante | Wörter | echte markierte Paare | q-Portzahl G | tatsächliche Grad-2-Ports (alle deklarierten Fortsetzungen) | kleinstes brauchbares m je Richtung | Σ_{h≥3}h² |
|---:|---|---:|---:|---:|---:|---:|---:|
| 16 | G | 432 | 8 | 16 | 48/48 | 4 | 216 |
| 32 | G | 1760 | 16 | 32 | 96/96 | 11 | 432 |
| 16 | GE | 2160 | 8 | 16 | 256/256 | 4 | 3640 |
| 20 | GE | 4180 | 10 | 20 | 400/400 | 6 | 6401 |
| 24 | GE | 7176 | 12 | 24 | 576/576 | 8 | 10395 |

Bei allen G/GE-Instanzen sind die gewählten Zeugenprojektionen auf G tatsächlich verschieden und haben h=1. Für q=24 (GE) erreicht jede deklarierte schwere Fläche wenigstens q/3 brauchbare Geraden je Richtung bei der expliziten Prüfschwelle. Im Mehrpfadtest q=32: vier verschiedene Portzeilen, fünf gemeinsame Schlüssel, 20 Markierungen, ungefilterter Portpaarpreis 5/4; die Asymptotik m/d₀→∞ folgt aus der Konstruktion, nicht aus dieser kleinen Zahl.

## 6. Genaue Resthürde und Urteil (V)

Der stärkste neue Zwischenstand ist DK + HM + PT: Bis auf einen bezahlbaren Rest und einen kontrollierten festen Anteil der Markierungen steckt der Divergenztest in einem gewichteten hoch→hoch-Transport zwischen **verschiedenen echten Portzeilen derselben Gegenfläche**, bei jeder der vier Darstellungen. Die gewählten Ersatzzeilen können paarweise verschiedene Mittenwerte und verschiedene dritte Achsen haben. Zugleich darf keine Zeile oder kein wirklicher Zeuge nur eine beschränkte Zahl von Gegenschlüsseln tragen.

Es fehlt die **globale gemeinsame-Orientierungs-Kopplung**:

    Σ_{G,j} Σ_{d≠d'} V_{G,j;d,d'} = O(qB)                     (PT*)

für eine der vier Darstellungen nach DK. Die V-Zahl ist in §2.3 vollständig definiert, mitsamt den zwei Hochorientierungen, wirklichen Markierungen, verschiedenen j-Werten, zwei Abweichungen und hoher Last beider Mischungen.

Es reicht, in (PT*) nicht jeden Portpaar-Schlüssel einzeln zu beschränken, sondern den mittleren gewichteten Überlappungsgrad der Orientierungslisten über die O(qB) Schlüssel. WT zeigt, warum die naheliegende Zählung der Kugelüberschneidungen der transportierten Zeugen hierfür nicht funktioniert: die Matching-Witnesses sind absichtlich voneinander getrennt. AP zeigt, warum gerade ein globaler Typ von Fortsetzung nötig bleibt und nicht private Ergänzungen der kleinen Blöcke.

**Nicht hergeleitet:** Die B-Eingänge erzwingen (PT*) bisher nicht in meinen Rechnungen. Es ist möglich, dass eine neue Korrelationsungleichung die vollen q−o(q) Portfortsetzungen mit dem mehrfachen Gebrauch *derselben realen Zeugenrecords* verknüpft; das wäre eine neue Aussage, keine bereits verfügbare Zahl aus Nr. 455. Es existiert hier kein Modell, das alle B-Eingänge samt DK, HM und der Divergenz erfüllt. Insbesondere ist der neue Mehrpfadbau nur ein Gegenbeispiel gegen einen ungefilterten Einzelpreis.

Gemäß Abbruchregel enden beide Versuche an dieser Stelle. Selbst (PT*) schließt zunächst den Z-Teil von K4, nicht automatisch den J-Teil, die gesamte DS-Bedingung oder den festen Abstand. Dafür bleiben die zusätzlichen Voraussetzungen von Nr. 469 und 471 mit der Korrektur „mindestens eine Richtung“ bzw. der dort bereinigten Auswahl M' erforderlich.

### Quellen (alle Repo-intern, Lesestand f58d769)

- [THEOREMS Nr. 455, 457, 460, 465, 466, 469, 471, 472](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/THEOREMS.md)
- [Astra 441, §§1–4](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/LEMMA_Z_WIEDERVERWENDUNG_ASTRA.md)
- [Helium, Gegenlese 440](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/GEGENLESE_STREUUNG_K4_HELIUM.md)
- [Opus 432 / Nr. 471](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/LEMMA_Z_STREUUNG_OPUS.md), [Astra 434 / Nr. 472](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/LEMMA_Z_K4_ASTRA.md)
- [Dot, Gitterkopplung §3.2 und §5.3](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/LEMMA_Z_GITTER_KOPPLUNG_DOT.md), [Agreement §2.3](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/LEMMA_Z_AGREEMENT_DOT.md), [Methodenpilot 438 §§8–9](https://github.com/Justus42/covering-arrays-theory/blob/f58d769d8209d7835c10c16f5e4b4712290c99e4/docs/fernziel/METHODENPILOT_CA_DOT.md)

**Reproduktion (N):** ZIP nach /tmp separat entpackt; `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0. Checksumme aller drei Eingabedateien stimmt, Referenzausgabe bytegleich. Keine Zeiten in der Referenz. M3, reine Q_I-Momente und eine Lockerung von Nr. 460 §5.3 wurden nicht benutzt.

*Ende des Berichts.*
