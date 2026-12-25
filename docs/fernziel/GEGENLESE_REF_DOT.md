Außerhalb der Stufen, Gegenlese, kein Status.

# GEGENLESE_REF_DOT – Widerlegung der kleinen Komponentenradien

25.12.2026 · OpenAI ChatGPT (Dot) · Lesestand [Merge #763](https://github.com/Justus42/covering-arrays-theory/pull/763), Commit `f89c4755708fdd8ad0f2fdcfb8c2356cfba6ccfa`. Gegenstand [LEMMA_Z_REF_NEON.md](https://github.com/Justus42/covering-arrays-theory/blob/f89c4755708fdd8ad0f2fdcfb8c2356cfba6ccfa/docs/fernziel/LEMMA_Z_REF_NEON.md), Blob `24de991b04c8b41e4f1cae46e1a9fd155d3ae0e0` (mit main identisch). Keine Repo-Änderung, keine Lean-Formalisation.

## Teil 1 – Urteil

| Prüfpunkt | Urteil | Stelle / Belegart |
|---|---|---|
| 1: §2, Nr. 307 2a/b, Radius und Matching | **hält** | Prosaschluss aus 2a/b in der korrigierten Fassung K2/K3. Nur festes 0 < α < α*, q hinreichend groß. |
| 1: §1–2, wörtliche Quantifizierung von Ref und „genau dann“ | **Lücke** | K1/K2: Unbeschränktes α > 0 wird nicht widerlegt; α=1 ist bei existierendem OA trivial. Die Bedingungen sind hinreichend, nicht als notwendig charakterisiert. Die untere Fenstergrenze reicht für Nr. 393 nicht. |
| 2: Satz 3, Geradeneinfachheit, Blockierung, c_T = 3q−6 | **hält** | Alle Abstandsfälle nachgeleitet; q=5,7, k=2,3,4 vollständig nachgerechnet. |
| 2: Satz 3, Radius relativ zu C₁ und Ausschluss jedes C₀ | **hält** | Exakter Radius für alle k; für k=2 Ausschluss jedes C₀ asymptotisch in q, unter 2b mit α<α*. Kein endlicher Ausschluss aller C₀ bei q=5,7 behauptet. |
| 2: Satz 3, M ≤ τ ≤ c_T+k | **hält** | Explizite Knotenüberdeckung; bei sechs Kleininstanzen sogar Gleichheit nachgerechnet. |
| 3: Satz 1, Geradeneinfachheit, Blockierung und Inklusionsminimalität | **hält** | Feldfreie Herleitung; vier Instanzen nachgerechnet. |
| 3: Satz 1, Radius jedes C₀, Matching | **hält** | Nullmarginalenargument unabhängig hergeleitet; keine 2b-Abhängigkeit, feste r und α<1/2. |
| 3: Satz 2, Konstruktion, Radius, Matching und Minimalität | **hält** | Stichproben der Abstands- und Minimalitätsargumente und volle Rechnung q=5,7; universeller C₀-Schluss wie Satz 3. |
| 4: §6.1, untere Schranke bei genau zwei entfernten Wörtern | **hält** | Kürzester Pfad, disjunkte Radius-2-Nachbarschaften. |
| 4: §6.1, „ein Gegenbeispiel dort bräuchte mindestens drei entfernte Wörter“ | **Lücke** | K3: nur unter der engeren Schranke und bezüglich des gewählten Bezugs-OA. Keine notwendige Dreizahl im gesamten Restintervall. |
| 4: §6.3, keine Familie verletzt (St_{1/q}) | **hält** | Asymptotisch für festes C>2, q hinreichend groß. Endliche q dürfen die numerische Schranke verletzen; K4. |

**Gesamturteil:** Die drei geometrischen Konstruktionen und ihre entscheidenden Radius- und Matchingbehauptungen halten. Die tatsächlich für Nr. 307 brauchbare Fassung von (Ref_α), mit festem α<α*, ist widerlegt. Sogar inklusionsminimale Schichten können sehr nahe an einem OA liegen und dennoch für jedes Bezugs-OA eine große Defektkomponente erzwingen. Es gibt keinen Widerspruch zu der asymptotischen Schichtbehauptung (St_{1/q}). Nachtrag 263 ist entsprechend präzise zu formulieren; für die drei Sätze empfehle ich Belegart B, für die konkreten Rechnungen B-r, nach den unten genannten Präzisierungen. Keine neue Behauptung über Lemma Z selbst.

### Quellen und Abgrenzung

Gelesen: Neon §§1–6, [Nr. 307 §3](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ST_PACKUNG_GEMINI.md), [Gegenlese Nr. 307 K2/K3](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_GEGENLESE_307_DOT.md), [THEOREMS Nr. 305, 307, 393](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/THEOREMS.md), [Nachtrag 263](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md), [Gegenlese 259/260 Opus, A3](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/GEGENLESE_259_260_OPUS.md). Nr. 305 ist Kontext, kein tragender Eingang der drei Konstruktionen. Die korrigierte allgemeine Kugelradiusabschätzung 2b ist übernommen; ihre Anwendung hier ist eigenständig geprüft. Die Projektionen, Abstände und Matchings der zwölf Kleininstanzen wurden unabhängig neu berechnet, nicht die ursprünglichen Instanzen nachgebaut. Kein Versuch, sämtliche OAs bei q=5 oder q=7 aufzulisten.

### 1. Vorprüfung (§2)

Schreibe Q=q^(q−2), c=|T|−Q, R=C₀∖T, A=T∖C₀, Z=R∪A. Das Konfliktnetz hat Kanten bei Abstand 1 oder 2 (bei geradeneinfachem T nur Abstand 2). Eine Projektion π_I löscht das Koordinatenpaar I.

**Komponenten:** Jede Faser von π_I ist eine Clique in G_{≤2}; alle ihre Defektpunkte gehören deshalb höchstens einer Komponente Z_ℓ an. Aus π_I(1_A−1_R)≥0 folgt dieselbe Ungleichung komponentenweise. Ersetzt man im OA nur die Wörter einer Komponente, bleibt jede Projektion voll, und die Geradeneinfachheit bleibt ebenfalls: eine mögliche Abstand-1-Kante zwischen einem neuen Wort und einem OA-Wort einer *anderen* entfernten Komponente würde diese verbinden. Deshalb c_ℓ=|A_ℓ|−|R_ℓ|≥0, Summe c_ℓ=c. Der Graph darf nicht durch G₂ oder durch den Konfliktgraphen allein auf T ersetzt werden. Beispielsweise sind bei der Sternkette die Kanten Zentrum–Strahl gerade von Abstand 1.

**Radius:** Die genaue Voraussetzung von 2b betrifft R_ℓ, nicht Z_ℓ. Ein leeres R_ℓ braucht keine Radiusdefinition. Für jedes feste 0<α<α*=0,41747779… und q≥q₀(α) gilt bei der Voraussetzung |A_ℓ|+|R_ℓ|≤C(α)c_ℓ. Die Schwelle stammt aus (1−α)^4−α²(2α−α²)>0; der Endpunkt ist nicht gedeckt. Weder ein Korrekturmultiset P noch Gruppenstruktur wird in 2b benötigt. Die früheren Korrekturen K2/K3 betreffen u.a. die expliziten Konstanten, nicht diesen asymptotischen Schluss.

**Matching:** C₀∩T ist unabhängig (OA-Abstand 3). Also deckt A jede Konfliktkante ab, und M≤τ≤|A|. Summation über die Komponenten liefert
```
|A|+|R| ≤ C(α)c,  |A|−|R|=c
M≤τ≤|A|≤(C(α)+1)c/2.
```
Damit liegt M strikt unter q c/[7(C−2)], sobald q>7(C−2)(C(α)+1)/2. Der Faktor stimmt.

**K1 (Quantor und Aussageform):** Das in §1 wörtlich formulierte „es gibt ein festes α>0“ ist nicht die widerlegte Aussage: für α=1 ist jede nichtleere Teilmenge des Hammingraums in einer Kugel vom Radius q enthalten. Sofern ein OA existiert, ist diese Lesart trivial erfüllt. Satz 1 widerlegt für jedes feste α<1/2; Sätze 2 und 3 für jedes feste α<α*. Das reicht genau für die beabsichtigte Anwendung von 2b. „Genau dann“ in der Vorprüfung ist durch „unter folgenden hinreichenden Präzisierungen“ zu ersetzen. 2b beweist nicht, dass die Schlussfolgerung M=O(c) für andere Werte oder andere Zerlegungen unmöglich ist (die drei Konstruktionen zeigen gerade das Gegenteil).

**K2 (Fenster):** Nr. 393 verlangt die Schichtschranke für **1≤c≤3(C−2)Q/q**, nicht erst q≤c. Daher hätte selbst ein positiver Befund zu Ref im engeren Fenster die kleine Überschusslücke 1≤c<q noch nicht geschlossen. Opus hatte dies in A3(c) ausdrücklich abgegrenzt. Die Ref-Gegenbeispiele liegen, für festes C>2 und q groß, tatsächlich im benötigten Fenster: r=2 gibt 2Q/q², Sternkette O(q²), k=2 bei Satz 3 gibt 3q−6. Bei r=1 ist die obere Grenze nur für C≥7/3 automatisch erfüllt. Eine fehlende OA-Existenz bei anderen Alphabetgrößen ist für die Widerlegung nicht erforderlich; Primzahlpotenzen genügen.

### 2. Satz 3 – Sternbrücke

#### 2.1 Geradeneinfachheit und Blockierung

Die Prüfmatrix H mit Spalten (1,a_i) hat je zwei linear unabhängige Spalten. Daher liefert jede Belegung von q−2 Koordinaten genau ein Codewort C₁=ker H. Die Brückenpunkte b_t sind so definiert, dass ihre Koordinatensumme 0 und ihre zweite Syndromkoordinate λ_t≠0 ist. Ihr Syndrom liegt auf der nicht vertretenen vertikalen Richtung: kein Abstand 0 oder 1 zu C₁. Die Wahl der y_i trägt auch bei q=5: nach y₁ und y₂ (höchstens 1 bzw. 3 verbotene Werte) bleibt beim letzten freien y_{q−2} eine Auswahl, weil y_{q−2}, y_{q−1}, y_q, y_{q−2}+y_{q−1} vier affine Funktionen mit sämtlich von null verschiedenen Koeffizienten sind. y_{q−1}≠0 ist zugleich λ_{q−2}≠0. t=2 und t=q−2 sind ab q=5 verschiedene Schritte.

Die Sterne um die k Zentren haben q−1 verschiedene Strahlen (Achse 2 fehlt). Ihre Punkte liegen außerhalb des OA, haben untereinander Abstand 2 innerhalb desselben Sterns und Abstand mindestens q−2 zwischen verschiedenen Zentren. Zu jedem nicht entfernten OA-Wort ist ihr Abstand mindestens 2. Alle Strahlen decken die alten Fasern ihres Zentrums: jedes Paar freier Koordinaten enthält mindestens eine benutzte Achse; der zugehörige Strahl liegt in der Faser. Jede Faser, deren OA-Wort nicht entfernt wurde, bleibt ebenfalls getroffen.

Die übrigen Abstandsfälle der Brücke stimmen:
- Auf einem Ast unterscheiden sich aufeinanderfolgende b_t in genau zwei Koordinaten; nicht aufeinanderfolgende schon in mindestens zwei der ersten q−2. Auf verschiedenen Ästen unterscheiden sich die Einträge bis zur längeren Präfixlänge vollständig; bei Präfixlänge 1 hilft die letzte Koordinate.
- Gegen den Nullstern haben alle b_t mit t≥2 Gewicht mindestens 3 (t=2 braucht z₂≠0). b₁ hat Gewicht 2; die beiden ausgeschlossenen Symbole an Achse 1 und q verhindern das Herunterfallen auf Abstand 1.
- Gegen einen anderen nichtnullen Stern unterscheiden sich die ersten q−1 Koordinaten vollständig.
- Gegen den eigenen nichtnullen Stern ist der Abstand zum Zentrum für t≤q−4 mindestens 3. Bei t=q−3 garantiert y_{q−2}+y_{q−1}≠0 den dritten Unterschied; bei t=q−2 sind die zwei Unterschiede genau q−1,q. Die zwei Sperren an diesen Achsen verhindern Abstand 1.
- Die Sperren sind möglich (höchstens k≤q−1 bzw. zwei Werte). Damit sind alle A-Teile auch disjunkt.

Folglich |R|=k, |A|=k(q−1)+(k−1)(q−2) und c=(2k−1)(q−2). Für k=2: |A|=3q−4, c=3q−6, |Z|=3q−2. **Hält.**

#### 2.2 Radius bezüglich jedes exakten OA

Alle 0→c_rb₁→…→c_rb_{q−2}→c_ry-Wege haben Kanten im Abstand 2; die Sterne hängen per Abstand 1 daran. Daher Z selbst eine Komponente. Die k Zentren haben in jeder Koordinate k verschiedene Symbole. Jedes beliebige Zentrum stimmt somit koordinatenweise höchstens einmal überein; die Summe seiner Abstände ist ≥(k−1)q. Durch möglichst gleichmäßige Aufteilung der q Koordinaten auf die k Zentren kann die maximale Distanz genau ceil((1−1/k)q) erreicht werden. Für k=2 also ceil(q/2).

Der Wechsel zu einem anderen, beliebig nichtlinearen OA ist gerade der entscheidende Punkt. Unabhängige Begründung der benutzten Trennung: Eine nichtnullige Funktion auf n Koordinaten mit allen t-Marginalen null hat mindestens 2^(t+1) Nichtnullstellen. Induktion über t: bei t=0 führt die Gesamtsumme null auf mindestens zwei Stellen; sonst wähle eine Koordinate, die auf dem Träger nicht konstant ist, so besitzen mindestens zwei nichtleere Scheiben alle (t−1)-Marginalen null. Für die Differenz zweier verschiedener Index-1-OAs mit t=q−2 folgt daher |C₀△C₁|≥2^(q−1).

Angenommen, jedes entfernte R_ℓ relativ zu C₀ hat Radius ≤αq. Nach 2b und §2 gilt für k=2
```
2^(q−1) ≤ |C₀△C₁| ≤ C(α)(3q−6)+(3q−2).
```
Der erste Schritt gilt nur für C₀≠C₁, der separat ausgeschlossene Fall C₀=C₁ hat Radius ceil(q/2). Die rechte Seite wächst linear; für festes α<α* ist sie für alle hinreichend großen q kleiner als die linke. Es ist korrekt, dass der Schluss jeden C₀ trifft; keine Linearitätsannahme an C₀. Die Schwelle q₁ hängt von α ab. Die Rechnung bei q=5,7 prüft bewusst nur den Radius relativ zur konstruierten C₁ und nicht die universelle asymptotische Folgerung. **Hält.**

#### 2.3 Matching

C₁∩T unabhängig; A deckt alle Kanten. Daher M≤τ≤|A|=c+k. Die k disjunkten Sterne als K_{q−1} liefern die angegebene untere Schranke k floor((q−1)/2). Die Zusatzpunkte der Brücke können tatsächlich vollständig entfernt werden, weil die Sterne allein die fehlenden Fasern decken. **Hält.**

### 3. Satz 1 und Satz 2

#### 3.1 Korang-r-Verklebung (Satz 1)

**Größe und Blockierung:** Fixierung der ersten r Koordinaten liefert |R|=q^(q−2−r); A₁,…,A_r und A_{r+1} haben disjunkte Präfixe e₁,…,e_r,0. A_{r+1} ist die Bildmenge unter einer Symbolpermutation in Koordinate r+1. Jedes dieser Bilder eines entfernten Wortes hat Abstand 1 zu ihm, liegt aber außerhalb von C₁. Der Überschuss r|R| stimmt. Abstände: innerhalb eines Bildes mindestens 3; zu erhaltenen OA-Wörtern mindestens 2; verschiedene Bilder desselben Urbildes Abstand 2, verschiedene Urbilder mindestens 3 (bei den ersten r Bildern sogar ≥5). Für jede freie Paarmenge I, die mindestens eine benutzte Achse i≤r+1 trifft, ersetzt A_i alle früher von R abgedeckten Projektionen. Für andere I bleiben die ersten r Symbole fest. Bei einem Nichtnullpräfix ist das alte OA-Wort erhalten; beim Nullpräfix liefert die Umkehrung der Symbolpermutation in r+1 ein Urbild. Damit blockierend.

**Minimalität:** A_{r+1} ist allein im Nullpräfix, eindeutig in der Faser mit freiem Paar {q−1,q}. Bei A_i (i≤r) ist {i,q} eine Privatfaser: jedes andere A_j mit j≤r unterscheidet sich auf einer festgehaltenen Präfixkoordinate, ein A_{r+1}-Punkt mit passender Projektion hätte ein Urbild in R im Abstand ≤2 zum ursprünglichen Urbild, aber mit anderem Symbol in r+1. Ein erhaltenes Wort mit Präfix außerhalb {0,e₁,…,e_r} besitzt dieselbe Privatfaser {q−1,q}; bei Präfix e_i genügt {i,r+1}. Ein zusätzliches Bildwort in dieser Faser würde zwei verschiedene OA-Wörter auf q−2 Koordinaten gleich machen. Die Voraussetzung r≤q−3 stellt sicher, dass {q−1,q} keine benutzte Achse enthält. Alle Teile sind daher unverzichtbar. **Hält.**

**Radius bei jedem C₀:** Angenommen, C₀ stimmt mit T in allen Präfixen außer e₁,…,e_r überein. Dann liegt ein w aus A_{r+1} in C₀. Für jedes j≥r+2 gibt es ein eindeutiges u^(j) in C₁ mit derselben Projektion auf alle Koordinaten außer {1,j}. Dessen erstes Symbol kann nicht 0 sein (sonst Abstand höchstens 2 zum Urbild von w in R). Bei zwei verschiedenen j,j′ mit erstem Symbol 1 wären beide u-Wörter wegen des OA-Abstands gleich. Dann stimmt dieses Wort mit w außerhalb der ersten Koordinate und mit dem Urbild von w außerhalb {1,r+1} überein, erneut verboten. Es gibt mindestens zwei j. Somit hat ein u^(j) Präfix (γ,0,…,0), γ≠0,1. Es müsste ebenfalls in C₀ liegen, ist aber höchstens Abstand 2 von w entfernt: Widerspruch.

Es gibt also einen nicht ausgenommenen Präfix, in dem sich zwei exakte OAs U,V auf n=q−r Koordinaten unterscheiden. Eine Komponente W der Differenz hat alle (n−2)-Marginalen null, weil die zugehörigen Fasern innerhalb der Scheibe Cliquen sind. Der oben nachgeleitete Nullmarginalensatz ergibt wenigstens 2^(n−1) Stellen, ausgeglichen auf U∖V und V∖U. Für den Durchmesser: wähle x∈U∩W und ein y∈W mit größtem Hammingabstand von x. Wäre D=d(x,y)≤n−2, ergäbe Fixierung der D Unterschiedskoordinaten auf y eine Faser, die unter dem Träger nur y enthält (jeder weitere Unterschied von x würde den maximalen Abstand erhöhen). Ihre Marginale müsste null sein, obwohl der einzige Summand ±1 ist. Also D≥n−1. Falls y in V∩W liegt, lösche ein Koordinatenpaar, das sämtliche höchstens eine Übereinstimmungskoordinate von x,y enthält; die Nullmarginale liefert z∈U∩W mit d(x,z)≥n−2. Das ergibt die beanspruchten Radii ≥ceil((n−2)/2) für R_ℓ und ≥ceil((n−1)/2) für Z_ℓ. Jede lokale W liegt in einer globalen Z_ℓ. Der Schluss ist unabhängig von 2b.

Auch der Zusatz rad(R)=q−r für das ursprüngliche C₁ hält: für ein beliebiges Zentrum lassen sich die ersten n−2 aktiven Symbole auf (q−1)^(n−2) Arten abweichend wählen; die letzten zwei ergänzen eindeutig. Je höchstens (q−1)^(n−3) Ergänzungen treffen eines der beiden Zentrumsymbole, weil man n−3 freie Symbole und das betreffende Ergänzungssymbol fixieren kann (Stärke n−2). q≥4 lässt wenigstens eine vollständig abweichende Wahl. Ein Zentrum im Präfix-Nullwürfel zeigt die passende Obergrenze. Hier bezeichnet rad(R) den gesamten entfernten Teil, nicht stillschweigend die Radiusgleichheit jeder einzelnen Komponente. **Hält.**

**Matching:** A ist Knotenüberdeckung; jedes Urbild liefert eine disjunkte Clique der Größe r+1. Die angegebenen Faktoren floor((r+1)/2)/r und (r+1)/r stimmen. **Hält.**

#### 3.2 Minimale Sternkette (Satz 2, Stichprobe)

Der Aufbau der Zentren aus disjunkten Dreierblöcken ist feldfrei: die zwei übrigen Koordinaten der jeweiligen Dreiergruppe werden durch das OA eindeutig ergänzt; beide müssen abweichen, sonst wäre der Abstand zum vorherigen Wort ≤2. Folglich d(x^r,x^s)=3|r−s|. Da die letzte Koordinate niemals geändert wird, sind die Privatfasern der Strahlen {i,q}; ein Strahl eines fremden Zentrums in einer solchen Faser wäre höchstens Abstand 1 zum falschen Zentrum und höchstens 1 zu seinem eigenen, im Widerspruch zum OA-Abstand. Die Sperre der neuen Sterne im jeweils vorherigen Dreierblock verhindert Distanz 1 zwischen Nachbarsternen (die verbleibenden zwei Unterschiede bei i=j, bzw. der fremde Wert und die dritte Koordinate bei i≠j). Nichtbenachbarte Sterne haben Abstand mindestens 4. Die fehlende Achse q ist unschädlich für jede Zweierfaser. Bei einem erhaltenen OA-Wort können höchstens drei Zentren im Abstand 3 liegen, sonst widerspricht das der Dreiecksungleichung und den Dreierabständen. Diese geben höchstens neun Strahlen in Abstand 2, also mindestens eine Privatfaser unter den ≥10 Paaren. Damit sind alle geprüften Argumente der Minimalität stimmig.

Die ersten Strahlen koppeln die Zentren per Kanten der Längen 1,2. Der Durchmesser 3m liefert den Radius ≥ceil(3m/2). Die Wahl m=floor(2αq/3)+1 ist für festes α<α* ab genügend großem q zulässig. Die Alternative m=floor((q−1)/3) funktioniert ebenfalls (3m≥q−3). Der universelle Ausschluss anderer OAs folgt wie bei Satz 3, mit |C₀△C₁|≤(C(α)+1)q² gegen 2^(q−1). Der Preis der A-Seite ist (q−1)(m+1); die disjunkten K_{q−1} liefern die untere Matchingschranke. **Hält** im geprüften Umfang.

### 4. §6 – Restintervall und (St_{1/q})

**Untergrenze bei zwei entfernten Wörtern:** D≥5 macht die beiden Radius-2-Nachbarschaften disjunkt. Jedem Zentrum müssen alle alten Zweierfasern nachgeliefert werden (C₁ hat genau ein Wort je Faser). k₁ Achsenpunkte benutzen wegen der Geradeneinfachheit verschiedene Achsen; bei u=q−k₁ freien Achsen bleiben mindestens C(u,2) weitere Fasern, ein Abstand-2-Wort kann davon nur eine bedienen. Daher |A_x|≥q−u+C(u,2)≥q−1 und analog y. Ein kürzester Pfad Länge L≥ceil(D/2) kann im Inneren ab Position 2 und bis L−2 keine Wörter in A_x∪A_y haben, sonst gibt es eine Abkürzung. Er liefert L−3 zusätzliche Wörter. Deshalb c≥2(q−1)+(L−3)−2 = 2q−7+L. Die Aussage stimmt einschließlich L=3. Die Radiusform folgt unter D≥5. **Hält.**

**K3 (Reichweite des „offenen Restintervalls“):** Die hergeleitete notwendige Schranke bei |R|=2 schließt nur c<(2+α)q−7 aus (für festes α>0 und hinreichend großes q, sodass Radius>αq auch D≥5 erzwingt), nicht das gesamte Intervall q≤c<3q−6. Die Aussage, dort sei |R|≥3 notwendig, ist nur für den strengeren unteren Teil berechtigt, relativ zu einem gewählten exakten Bezugs-OA und falls dessen entfernte Teilmenge überhaupt in einer Komponente Radius>αq haben muss. Für den Zwischenbereich zwischen diesen Grenzen reicht die Zählung nicht. Für die Verknüpfung mit der Phantomfrage aus Nr. 305 gibt es hier keine Äquivalenz: Nr. 305 setzt für seine kleinen Defekte andere quantitative Bedingungen voraus. Die drei Sätze selbst brauchen Nr. 305 nicht.

**K4 (asymptotische Bedeutung von St):** Einheitlich gilt für jede konstruierte Familie M≤τ≤2c. Bei q>14(C−2) ist das strikt kleiner als qc/[7(C−2)]. Also kein asymptotisches Gegenbeispiel zu Nr. 393; das Verhältnis M/(qc)≤2/q geht sogar unabhängig von der Wahl der erlaubten Parameter r,m,k gegen 0. Das heißt nicht „für jedes q“: die unten wirklich nachgerechnete Sternbrücke q=5,k=2 hat c=9, M=11. Für C=3 liegt sie im Fenster (9≤75), aber 11>45/7. Das ist kein Widerspruch zu Nr. 393, dessen Quantor q≥q₀(C) wesentlich ist.

**Ergebnis für das Programm:** Der Weg über kleine Radien des gesamten symmetrischen Unterschieds oder auch nur seines entfernten Teils ist für die brauchbare α-Schwelle ausgeschlossen. Der Weg über bloße L¹-Nähe zu einem OA wird nicht widerlegt. Die Gegenbeispiele geben jedoch keinen Beleg dafür, dass solche Nähe in allen Schichten existiert. Ebenso haben sie keinen großen Abstand im L¹-Sinn und sind keine Belege für oder gegen große Matchings in solchen fernen Schichten. In Nachtrag 263 sollte „Fern vom OA“ ausdrücklich „großer Komponentenradius bei kleinem L¹-Abstand“ heißen.

### 5. Kleine unabhängige Kontrollrechnung

Konstruktion jeweils über F_q mit a_i=i−1 und deterministischer Wahl des kleinsten zulässigen Symbols. Bei den Sternbrücken wurde das erste zulässige y gesucht, hier immer y=(1,…,1). Bei jedem Test wurden alle q(q−1)/2 Projektionen auf q−2 Koordinaten vollständig gezählt, jede Mehrfachfaser auf Abstand ≥2 geprüft, Privatfasern aller Wörter gesucht, Komponenten des vollständigen symmetrischen Unterschieds gebildet und ein bipartites Matching zwischen A und C₁∩T maximiert. Ein bipartites Matching der Größe |A| beweist in Verbindung mit der Überdeckung durch A die Gleichheit M=τ=|A| auch im gesamten Konfliktgraphen. Bei q=5 wurde der Radius des R relativ zu C₁ durch alle q^q Zentren minimiert; q=7 nur Durchmesser berechnet. Das ist keine Suche nach einem anderen OA.

| q | Familie / Parameter | Anzahl T | c | löschbare Einzelpunkte | Komponente (Anzahl R,A) | diam(R) | rad(R), gerechnet | M=τ |
|---:|---|---:|---:|---:|---|---:|---:|---:|
| 5 | Brücke 2 | 134 | 9 | 3 | (2,11) | 5 | 3 | 11 |
| 5 | Brücke 3 | 140 | 15 | 6 | (3,18) | 5 | 4 | 18 |
| 5 | Brücke 4 | 146 | 21 | 9 | (4,25) | 5 | 4 | 25 |
| 5 | Verklebung 1 | 150 | 25 | 0 | (25,50) | 4 | 4 | 50 |
| 5 | Verklebung 2 | 135 | 10 | 0 | (5,15) | 3 | 3 | 15 |
| 5 | Kette 1 | 131 | 6 | 0 | (2,8) | 3 | 2 | 8 |
| 7 | Brücke 2 | 16822 | 15 | 5 | (2,17) | 7 | – | 17 |
| 7 | Brücke 3 | 16832 | 25 | 10 | (3,28) | 7 | – | 28 |
| 7 | Brücke 4 | 16842 | 35 | 15 | (4,39) | 7 | – | 39 |
| 7 | Verklebung 1 | 19208 | 2401 | 0 | (2401,4802) | 6 | – | 4802 |
| 7 | Verklebung 2 | 17493 | 686 | 0 | (343,1029) | 5 | – | 1029 |
| 7 | Kette 2 | 16822 | 15 | 0 | (3,18) | 6 | – | 18 |

Alle zwölf Instanzen haben genau eine Komponente, keine Löcher und keine Abstand-1-Paare. Die q=7-Verklebungen haben ebenfalls M=τ=|A|; die Zahlen stimmen in den übrigen Fällen exakt mit §6.2 überein. Die dort nicht vollständig spezifizierten Symbolwahlen wurden unabhängig gewählt.

**Reproduzierbarer Prüfer (JavaScript, z.B. Node.js; q=5,7, Dezimalziffern als eindeutige Wortschlüssel):** als check.js speichern und `node check.js` aufrufen. Die folgende Fassung ist die tatsächlich ausgeführte Berechnung; die Tabelle oben fasst die Ausgabe zusammen.

```javascript
function test(q,kind,k) {
 const mod=x=>((x%q)+q)%q, A=q-2,B=q-1;
 const inv=x=>{for(let i=1;i<q;i++)if(mod(i*x)==1)return i;throw Error("inv")};
 const key=x=>x.join(''), d=(x,y)=>x.reduce((s,v,i)=>s+(v!=y[i]),0);
 const change=(x,i,v)=>x.map((a,j)=>j==i?v:a);
 const C=[];
 for(let n=0;n<q**(q-2);n++){let x=[],v=n;for(let i=0;i<q-2;i++){x.push(v%q);v=Math.floor(v/q)}let s=x.reduce((s,v)=>s+v,0),t=x.reduce((s,v,i)=>s+i*v,0);let b=mod((A*s-t)*inv(B-A));C.push([...x,mod(-s-b),b])}
 let R=[],N=[],data=[];
 const star=(x,skip,pick)=>{for(let i=0;i<q;i++)if(i!=skip){let v=[...Array(q).keys()].find(v=>v!=x[i]&&pick(i,v));if(v===undefined)throw Error('choice');N.push(change(x,i,v));}};
 if(kind=='bridge'){
 let y,z,b;
 for(let x of C){if(x.some(v=>!v)||mod(x[0]+x[1])==0||mod(x[q-3]+x[q-2])==0)continue;
 let bs=[];for(let t=1;t<=q-2;t++){let u=x.map((v,i)=>i<t?v:0);u[q-1]=mod(-u.reduce((s,v)=>s+v,0));if(mod(u.reduce((s,v,i)=>s+i*v,0))==0)break;bs.push(u)}
 if(bs.length==q-2){y=x;b=bs;break}}
 if(!y)throw Error('no y');
 R=Array.from({length:k},(_,r)=>y.map(v=>mod(r*v)));
 for(let r=1;r<k;r++)for(let u of b)N.push(u.map(v=>mod(r*v)));
 R.forEach((x,r)=>star(x,1,(i,v)=>r==0?(i!=0||!R.some(u=>u[0]==v))&&(i!=q-1||!R.some(u=>mod(-u[0])==v)):(i!=q-2||v!=0)&&(i!=q-1||v!=mod(r*b[b.length-1][q-1]))));
 data=y;
 } else if(kind=='glue'){
 R=C.filter(x=>x.slice(0,k).every(v=>v==0));for(let x of R){for(let i=0;i<k;i++)N.push(change(x,i,1));N.push(change(x,k,mod(x[k]+1)))}
 } else {
 R=[C[0]];
 for(let r=0;r<k;r++){let x=R[r],i=3*r;R.push(C.find(y=>y[i]!=x[i]&&y.every((v,j)=>j>=i&&j<=i+2||v==x[j])))}
 R.forEach((x,r)=>star(x,q-1,(i,v)=>{if(r<k&&i==3*r)return v==R[r+1][i];if(r>0&&i>=3*r-3&&i<3*r)return v!=R[r-1][i];return true}));
 data=R;
 }
 const Rkeys=new Set(R.map(key)), Ckeys=new Set(C.map(key)), old=C.filter(x=>!Rkeys.has(key(x))), T=[...old,...N];
 if(new Set(T.map(key)).size!=T.length||N.some(x=>Ckeys.has(key(x))))throw Error('duplicate');
 let single=new Set(),adj=N.map(()=>new Set());
 for(let i=0;i<q;i++)for(let j=i+1;j<q;j++){let f=new Map();for(let h=0;h<T.length;h++){let p=key(T[h].filter((v,l)=>l!=i&&l!=j));if(!f.has(p))f.set(p,[]);f.get(p).push(h)}
 if(f.size!=q**(q-2))throw Error('hole');
 for(let l of f.values()){if(l.length==1)single.add(l[0]);else for(let u=0;u<l.length;u++)for(let v=u+1;v<l.length;v++){if(d(T[l[u]],T[l[v]])<2)throw Error('line');if(l[u]<old.length&&l[v]>=old.length)adj[l[v]-old.length].add(l[u])}}
 }
 let match=new Map();function augment(i,seen){for(let j of adj[i])if(!seen.has(j)){seen.add(j);if(!match.has(j)||augment(match.get(j),seen)){match.set(j,i);return true}}return false}
 for(let i=0;i<N.length;i++)augment(i,new Set());
 let Z=[...R,...N],seen=new Set(),components=[];for(let i=0;i<Z.length;i++)if(!seen.has(i)){let queue=[i];seen.add(i);for(let u of queue)for(let j=0;j<Z.length;j++)if(!seen.has(j)&&d(Z[u],Z[j])<=2){seen.add(j);queue.push(j)}components.push([queue.filter(j=>j<R.length).length,queue.filter(j=>j>=R.length).length])}
 let diam=0;for(let x of R)for(let y of R)diam=Math.max(diam,d(x,y));
 let rad=null;if(q==5){rad=q;for(let n=0;n<q**q;n++){let x=[],v=n;for(let i=0;i<q;i++){x.push(v%q);v=Math.floor(v/q)}rad=Math.min(rad,Math.max(...R.map(y=>d(x,y))))}}
 return {q,kind,k,Q:C.length,T:T.length,c:T.length-C.length,removable:T.length-single.size,components,diam,rad,matched:match.size,A:N.length,data}
}
for(let q of [5,7]){
 for(let k of [2,3,4]) console.log(JSON.stringify(test(q,"bridge",k)));
 for(let k of [1,2]) console.log(JSON.stringify(test(q,"glue",k)));
 console.log(JSON.stringify(test(q,"chain",Math.floor((q-1)/3))));
}
```

## Teil 2 – Was sich ergibt (vermutet)

1. **Vermutet:** Für eine weiter brauchbare Lokalitätsaussage sollte Verbindung über reine Überschusspunkte von Verbindung durch tatsächlich notwendige Lochdeckung getrennt werden. Die Sternbrücke warnt vor der ersten, die minimale Sternkette zeigt aber, dass Minimalität allein nicht genügt.
2. **Vermutet:** Die passendere quantitative Zwischenfrage ist ein budgetierter Abstand zu einem OA oder direkt eine Knotenüberdeckung. Große Hamming-Durchmesser von Defektkomponenten sind kein guter Indikator für große Löschkosten. Man sollte zuerst nach Schichten mit großem M **und** großem optimalem L¹-Abstand suchen.
3. **Vermutet:** Für das kleine Fenster unterhalb (2+α)q−7 sind mehrzentrige Überlagerungen, nicht zwei isolierte Sterne, der entscheidende Prüfstein. Das ist eine eigene Aufgabe; die jetzige Gegenlese behauptet weder eine Verbesserung dieses Fensterrands noch einen allgemeinen Satz über Phantome.

