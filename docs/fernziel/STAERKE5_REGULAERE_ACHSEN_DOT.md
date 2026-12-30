# Stärke 5 – Achsenbüschel statt Normkreis-Aufzählung (Ordnung 49)

**Ergebnis zuerst:** Weg (b) trägt. Alle drei Restfälle **b = 17, 18, 19** nach einem kompatiblen dominanten Paar aus Nachtrag 391 fallen durch einen gemeinsamen geometrischen Satz. Zwei geeignete alternative Sterne lassen höchstens 2p−2 = 12 äußere K-Spannebenen durch einen festen passenden Anker zu. Tatsächlich braucht dieser Anker mindestens 16, 15 bzw. 14. Damit genügt bei Ordnung 49 und höchstens zwei Regulus-Ersetzungen je Stern bereits **ein kompatibles dominantes Paar**, ohne weitere Untergrenze an gemeinsame Nachbarn. Die Existenz eines solchen Paars bleibt offen. Kein Kappenregister, kein Ebenenkatalog.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz AB (Achsenbüschel): höchstens 2p−2 gemeinsame äußere K-Spannebenen durch einen Anker | H/N | p ungerade, zwei nichtskalare K-lineare Quotientenoperatoren, Verbindungsgerade keine ihrer Eigenachsen |
| Satz KQ: reale Zweiräume erzwingen konjugiert vertauschte Achsenpunkte in jedem der beiden Quotienten | H/N | echte duale Pseudobögen; keine MR-/W-Zusatzannahme |
| b = 17, 18, 19 ausgeschlossen | H, N (lokaler Satz und Zählung), Ü (Eingänge) | p=7, kompatibles dominantes Paar, ≤2 Reguluswechsel je Stern |
| Korollar 49′: kompatibles dominantes Paar ⇒ alle Sterne K-linear/alle Sternspreizungen regulär | H/Ü | p=7, dieselben Voraussetzungen; Korollar 49 aus Nachtrag 391 um den ganzen Rest erweitert |
| AB ist scharf als lokale Zweipaarbedingung; ohne Nichtachsen-Annahme gilt die Schranke nicht | H/N | p=5,7; Gegenprobe mit echten partiellen DD-Normalformen; keine globale Maximalitätsaussage |
| Unbedingter Hall-/André-übergreifender Ausschluss bei Ordnung 49 | offen (V) | noch kompatibles Paar erzwingen; kein Anspruch für beliebige Ebenen |

Lesestand: Merge [#906](https://github.com/Justus42/covering-arrays-theory/pull/906), `2b0b20e6cc7e40bab05754270503331528fe52bd`, 30.12.2026 16:54:56 UTC. Vor Beginn bestätigt. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Ausschließlich gelesen. Kein Lean-Lauf, keine fremde Gegenlese dieser neuen Herleitung. Die in Nr. 452 akzeptierten Kernsätze und die noch nicht fremd gegengelesenen Sätze des Nachtrags 391 werden als Eingänge getrennt geführt; (M3) wird nicht benutzt.

## 1. Eingang und geometrisches Modell [Ü]

Verwendet wird [STAERKE5_REGULAERE_DICHTE_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/2b0b20e6cc7e40bab05754270503331528fe52bd/docs/fernziel/STAERKE5_REGULAERE_DICHTE_DOT.md), insbesondere §1.1, D2, S2/S3 und §6, ferner Nr. 452 für die Einordnung. Aus einem echten additiven Stärke-5-Code entsteht für die betroffene Fastebene ein System von q Zweiräumen L_i in V=F_p^6, bei dem je drei direkt sind (DD). Hier q=p². Im Stern i liegen q−1 sichtbare Komponenten (Bilder der anderen L_j) in einer Spreizung von V/L_i mit q+1 Komponenten, zwei davon versteckt. Die gewählten **dominanten** regulären Spreizungen R_i sind diejenigen, von denen aus je höchstens zwei Reguluswechsel die wirkliche Sternspreizung erzeugen; d_i≤2(p+1) sichtbare Komponenten sind nicht in R_i. Der Ausdruck „gut“ ohne Zusatz bezieht sich auf diesen dominanten Träger.

Ein kompatibles dominantes Paar a,b' (zweiter Anker b', nicht die Blockgröße b) erzeugt nach §1.1 einen gemeinsamen Körper K=F_(p²) auf V. Schreibe B für **alle** K-linearen L_i, b=|B|. Diese werden zu Punkten eines Bogens in PG(2,K): je drei unabhängig über K, denn ihre F_p-Summe ist direkt.

Für einen Außenpunkt u∉B ist der K-Spann H_u=K L_u ein K-Zweiraum. Ist u an einem K-passenden Stern a gut, so gilt H_u=L_a+L_u: Der Quotientenoperator von K lässt das Bild von L_u invariant, daher ist L_a+L_u K-invariant. Es ist vierdimensional über F_p und enthält den ebenfalls vierdimensionalen K-Spann H_u. (Dimensionsargument auch: L_u ist nicht K-linear, sein K-Spann ist genau vierdimensional.) Verschiedene äußere u, die an a gut sind, ergeben **verschiedene** projektive Geraden H_u durch a, da sonst L_a+L_u+L_v nicht direkt wäre. Jede solche Gerade enthält keinen weiteren Punkt i∈B, da andernfalls L_i+L_a=H_u und DD verletzt wäre.

In der Restlage §6 ist p=7, b=17,18,19. Genau zwei Sterne a,b' passen dominant zum gemeinsamen K. Für jeden anderen Stern i∈B ist die tatsächliche Spreizung zweifach gewechselt; der durch K induzierte reguläre Träger ist ihr alternativer regulärer Träger (S3; mindestens b−1≥16 sichtbare K-Komponenten, aber Drittträger höchstens p+5=12). Diese Träger haben in der vollständigen Spreizung genau 2p+4=18 Komponenten. Die dominanten und alternativen regulären Träger passen in dieselbe Koaxialmarkierung (S2/S3).

**Entscheidende zusätzliche Lesart von S2:** Der ursprüngliche dominante Körper und der alternative Körper kommutieren in diesem Quotienten. Denn in den ursprünglichen K₀-Koordinaten ist der alternative Generator K₀-linear (S2); folglich ist auch der ursprüngliche Generator linear über dem alternativen Körper. Mit dem jetzt globalen K auf V/L_i hat der dominante Generator T_i²=ηI, η ein fester Nonsquare in F_p. Er ist K-linear und nicht K-skalar; sonst wären beide Träger identisch. Seine K-Eigenwerte sind ±θ, θ²=η. Er hat genau zwei K-Eigenlinien, die den beiden gemeinsamen Komponenten entsprechen. Im projektiven K-Raum PG(2,K) sind die Urbilder der Eigenlinien zwei Geraden I_+,I_- durch i. Diese nenne ich Achsen des Sterns i. Sie sind nicht die zwei Löcher. Der Beweis unten benutzt nicht, welche Normkreise konkret gewechselt wurden.

## 2. Satz KQ: konjugierte Achsen auf einem Außenbüschel [H]

Allgemeiner: Sei p ungerade, K=F_(p²), V=K³. Es gebe ein DD-System von F_p-Zweiräumen, einen K-linearen Anker a und zwei weitere K-lineare Sterne i,j. Seien T_i,T_j nichtskalare K-lineare Operatoren auf V/L_i bzw. V/L_j mit Quadrat ηI und den Eigenlinien ±θ wie oben. Für einen nicht K-linearen L_u gelte:

1. H_u=L_a+L_u ist K-linear.
2. Die Bilder von L_u in beiden Quotienten sind unter T_i bzw. T_j invariant.

Dann schneidet H_u die Achsen von i und j je in zwei verschiedenen projektiven Punkten, und ein und dieselbe semilineare Konjugation von H_u vertauscht beide Punktpaare.

**Herleitung.** Wegen DD und a∈H_u gilt i,j∉H_u. Daher sind die Projektionen H_u→V/L_i und H_u→V/L_j K-lineare Isomorphismen. Wähle eine F_p-Basis x,y von L_u. Sie ist eine K-Basis von H_u (anderenfalls L_u eine K-Linie). Die K-antilineare Abbildung

```
σ_u(α x + β y) = bar(α) x + bar(β) y
```

ist eine Involution und unabhängig von der F_p-Basis. Ihre projektive Wirkung ist eine Baer-Konjugation. Jeder der beiden zurücktransportierten Operatoren T_i,T_j ist K-linear und bewahrt L_u. Seine Matrix in x,y hat also Einträge in F_p, kommutiert mit σ_u, und hat Eigenwerte ±θ. Ist v ein θ-Eigenvektor, so ist σ_u(v) ein −θ-Eigenvektor. Die beiden Eigenpunkte werden vertauscht. Die Eigenpunkte im H_u entsprechen genau den Schnittpunkten mit den Urbildachsen. Damit folgt die gemeinsame Konjugation, ohne Forderung nach einer identischen Normkreisfarbe.

## 3. Satz AB: das Achsenbüschel hat höchstens 2p−2 zulässige Geraden [H]

**Voraussetzungen.** In PG(2,K), K=F_(p²) mit p ungerade, seien a,i,j nichtkollinear. Durch i bzw. j gehen je zwei verschiedene Geraden I_+, I_- bzw. J_+, J_-. Die Verbindungsgerade ij ist weder eine I- noch eine J-Achse. Betrachte Geraden H durch a, die i und j nicht enthalten. Auf H sollen I_+∩H, I_-∩H einerseits und J_+∩H, J_-∩H andererseits durch **dieselbe** Baer-Konjugation von H jeweils vertauscht werden. Dann gibt es höchstens 2p−2 solcher H.

### 3.1 Zwei gemeinsam vertauschte Paare

Auf H sind die I-Punkte untereinander verschieden und ebenso die J-Punkte. Falls die beiden Paare einen Punkt teilen, teilen sie beide: das Bild des gemeinsamen Punkts unter derselben Konjugation ist eindeutig. Identische ungeordnete Paare sind also zulässig, ein einzelner gemeinsamer Punkt nicht.

Da ij keine Achse ist, können I- und J-Achsen nicht identisch sein; ihre vier kreuzweisen Schnittpunkte X_{st}=I_s∩J_t sind alle verschieden. Identität beider Paare auf H erfordert entweder die Gerade X_{++}X_{--} oder X_{+-}X_{-+}. Es gibt daher höchstens zwei solche H. Ist a selbst einer der vier X_{st}, teilen alle zulässigen H den entsprechenden gemeinsamen Punkt a. Nur die Diagonalgerade durch a und den gegenüberliegenden X-Punkt kann dann zulässig sein. In dieser Lage folgt AB unmittelbar, mit Schranke 1.

Im verbleibenden Fall vier verschiedener Punkte ist ihr geordnetes Doppelverhältnis f unter simultaner Vertauschung beider Paare unverändert. Eine projektive σ_u mit F_p-Koeffizientenkonjugation konjugiert das Doppelverhältnis. Daher f=bar(f), also f∈F_p∖{0,1}; weder 0,1 noch ∞ kommen bei vier verschiedenen Punkten vor. Die notwendige algebraische Aussage genügt.

### 3.2 Nichtkonstanz und Grad

Normiere die drei K-Punkte a,i,j auf die Koordinatenvektoren. Eine Gerade H des Büschels wird durch a und x i+y j erzeugt, [x:y]∈PG(1,K), xy≠0. Schreibe die Achsen als Linearformen

```
I_s = (α_s,0,γ_s),   J_t = (β_t,δ_t,0),    s,t ∈ {+,-}.
```

Wegen der Nichtachsen-Annahme sind γ_+,γ_-,δ_+,δ_- sämtlich von null verschieden. Auf H (Basis a, x i+y j) werden diese zu (α_s,γ_s y) bzw. (β_t,δ_t x). Setze

```
D_st = α_s δ_t x − γ_s β_t y,
P = D_++ D_--,   Q = D_+- D_-+.
```

Bis auf eine Doppelverhältniskonvention gilt f=P/Q. Die Determinante zweier Schnittpunktvektoren stimmt bis auf Skalare mit der Determinante ihrer definierenden Linearformen überein; daher ist genau dieses Verhältnis zulässig. Keine der D_st ist identisch null: Andernfalls α_s=β_t=0 und a wäre X_st, den Fall haben wir schon erledigt.

Die 2×2-Determinantenidentität ergibt

```
P − Q = (α_+γ_- − α_-γ_+) (β_+δ_- − β_-δ_+) xy.
```

Das Vorzeichen hängt von der Reihenfolge der β/δ-Determinante ab (mit obiger Definition genau wie geschrieben); der Koeffizient ist ungleich null, da die beiden I-Achsen und die beiden J-Achsen verschieden sind. Insbesondere f ist nicht identisch 0,1,∞.

Könnte f=c konstant mit c≠0,1 sein (auch nach Kürzung), so wären P=cQ als homogene Polynome und damit P,Q beide nichtnullige Vielfache von xy. Aus P(1,0)=0 folgt α_+α_-=0; aus P(0,1)=0 folgt β_+β_-=0. Also liegt a auf einer I- und einer J-Achse, gegen den ausgeschlossenen X-Fall. Das beweist Nichtkonstanz, auch bei gemeinsamen Faktoren.

Für jedes der p−2 zulässigen endlichen f-Werte ist P−fQ ein nichtnulliges homogenes Polynom zweiten Grades, besitzt also höchstens zwei projektive Nullstellen. Folglich höchstens 2(p−2) Geraden mit vier verschiedenen Punkten. Die höchstens zwei identischen ungeordneten Paarungen aus §3.1 dazu ergeben **2p−2**. Das ist der ganze Satz; keine Aufzählung der möglichen normierten Kappen ist erforderlich.

### 3.3 Schärfe und Voraussetzung [H/N]

In derselben Büschelkarte können die zwei Punktpaare als {1,r}, {z,zs} mit z∈K* und r,s∈(K*∖{1})∪{∞} dargestellt werden (∞ skaliert nicht). Die Nichtachsen-Annahme verbietet 0 als festen Paarpunkt; jede Paarung besitzt einen endlichen Nichtnullpunkt, der durch unabhängige Skalierungen von i und j auf 1 gebracht werden kann. Dies ist genau die Normalisierung des Prüfers.

Für r=s=−1 ist das Doppelverhältnis ((1−z)/(1+z))². Bei z=±1 sind die Paare identisch; sonst ist die nötige Bedingung äquivalent zu t²∈F_p für t=(1−z)/(1+z). Diese t liegen in F_p oder im spurfreien F_p-Raum, unter Ausschluss der Werte 0,±1,∞ insgesamt 2p−4. Die Bedingung ist auch hinreichend auf der **einzelnen projektiven Geraden**: Nach Versenden des ersten Paars auf 0,∞ hat eine vertauschende Baer-Konjugation die Form w↦c/bar(w) für c∈F_p* (Involution, mit p+1 Fixpunkten Norm(w)=c). Für das zweite Paar u,v, beide nichtnullig und endlich, lautet die Bedingung v bar(u)∈F_p*, genau dann ist die gesuchte Abbildung vorhanden. Identische Paare sind immer möglich. Somit ist 2p−2 als lokaler Zweipaartest scharf. Das besagt nicht, dass die zugehörigen äußeren L_u gemeinsam DD erfüllen.

Wenn die Nichtachsen-Annahme fortgelassen wird, können das erste Paar {0,∞} und das zweite {z,2z} für jedes z∈K* gemeinsam vertauscht werden. Hier c=2 Norm(z). Dann sind q−1>2p−2 Richtungen möglich. Der Prüfer konstruiert dafür sogar echte individuelle DD-Vierer (a,i,j,L_u). Dies erklärt, weshalb man das alternative Sternpaar wirklich wählen muss.

## 4. Anwendung auf b=17,18,19: Satz 49′ [H/Ü]

Wir verwenden §6 aus Nachtrag 391 und die jetzt explizite Geometrie. Schreibe A_a für die Außenpunkte, die am passenden dominanten Stern a gut sind, A_b' analog. Diese Mengen sind disjunkt; nach D2 kann ein Außenpunkt an höchstens einem zum K passenden Träger gut sein (dies gilt auch dann, wenn der passende Träger lokal der alternative ist: dieselbe K-Spann-Begründung). Setze n=q−b. Beide Anker haben je mindestens n−16 Außenanschlüsse, also

```
|A_a|, |A_b'| ≥ n−16,
# übrige Außenpunkte ≤ n−2(n−16)=32−n.
```

Jeder alternative Stern i∈B∖{a,b'} sieht im durch K induzierten alternativen Träger die b−1 anderen Blockpunkte. Die gesamte Spreizung ist in der Vereinigung des dominanten und alternativen Trägers enthalten (S). Deshalb sind alle Außenpunkte außer den nur im alternativen Träger liegenden dominant gut. Die Zahl der alternativen Sterne mit wenigstens einem solchen Außenpunkt ist höchstens die Zahl der noch verfügbaren Außenpunkte 32−n, weil die K-passenden Anschlüsse disjunkt sind. Zusätzlich hat der alternative Träger nur 18 Komponenten in der tatsächlichen Spreizung; bei b=19 sind sie schon sämtlich durch den Block belegt, daher gar kein äußerer alternativer Anschluss.

Nenne einen alternativen Stern **sauber**, wenn alle Außenpunkte dominant gut sind. Es ergeben sich exakt folgende Mindestzahlen:

| b | Außenpunkte n | Anzahl A_a mindestens | nichtsaubere alternative Sterne höchstens | saubere alternative Sterne mindestens |
|---:|---:|---:|---:|---:|
| 17 | 32 | 16 | 0 | 15 |
| 18 | 31 | 15 | 1 | 15 |
| 19 | 30 | 14 | 0 | 17 |

Jede der zwei Eigenachsen eines sauberen Sterns kann neben diesem höchstens einen weiteren K-Blockpunkt enthalten, weil B ein K-Bogen ist (DD). Unter m≥15 sauberen Sternen sind daher **höchstens 2m** ungeordnete Paare durch die Eigenschaft „Verbindungsgerade ist an mindestens einem Ende Eigenachse“ verboten. Wegen C(m,2)>2m lassen sich zwei saubere alternative Sterne i,j so wählen, dass ij an keinem Ende Eigenachse ist. Die Mindestanzahl solcher Paare beträgt für m=15 schon 75, für m=17 mindestens 102. Eine gemeinsame K-Struktur der beiden dominanten Träger wird gerade nicht vorausgesetzt.

Nun liefert jeder u∈A_a eine eigene Gerade H_u=K L_u durch a. Sie enthält weder i noch j; a,i,j sind nichtkollinear. Da beide sauberen Sterne u in ihrem dominanten Träger sehen, erfüllt H_u Satz KQ, also die Bedingungen von AB. Es folgt

```
|A_a| ≤ 2p−2 = 12.
```

In allen drei Zeilen steht links aber ≥16, ≥15, ≥14. Widerspruch. Das sind sämtliche Restfälle, ohne weitere Rechnungs- oder Klassifikationsvoraussetzung.

**Korollar 49′.** Unter den Voraussetzungen des Korollars 49 aus Nachtrag 391 (echte additive Fastebene, Ordnung 49, je Stern höchstens zwei Regulus-Ersetzungen) genügt jedes kompatible dominante Paar. D2 liefert b≥17. Ist b≥20, trägt unverändert das dortige Argument: S3 macht alle Blocksterne passend, D2 ergibt b(34−b)≤49, somit b≥33; R⁺ mit d≤16 schließt alle Außenpunkte aus. Die Fälle b=17,18,19 fallen wie gerade gezeigt. Damit sind alle 49 Zweiräume K-linear. Die tatsächliche Sternspreizung ist dann jeweils regulär: sie hat 48 sichtbare K-Linien, jede andere Komponente würde alle 48 vermeiden müssen. In PG(3,p) trifft eine nicht K-lineare Gerade p+1 verschiedene K-Komponenten (jedem ihrer p+1 Punkte entspricht eine andere, denn zwei gemeinsame Punkte würden Gleichheit erzwingen). Sie kann nicht allein die zwei fehlenden K-Linien treffen. Auch die beiden fehlenden Komponenten sind deshalb K-Linien. Somit folgt volle lokale Starrheit. Die Annahmen des Korollars müssen in allen nötigen Fastebenen erfüllt sein, um über S5/RA einen Stärke-5-Code auszuschließen.

**Abgrenzung:** Die S2/S3/R⁺-Herleitungen von Nachtrag 391 sind hier als übernommene Eingänge behandelt (C, Gegenlesung noch nicht in Nr. 452 enthalten), insbesondere ist dieses Korollar zusammen mit ihnen gegenzulesen. AB/KQ sind davon unabhängige neue Handherleitungen.

## 5. Exakte Tests [N]

Eigenes Programm, ohne Repo-Code als Vorlage, ohne Kappenregister. Es benutzt elementare F_(p²)-Arithmetik und unabhängige F_p-Gauß-Elimination. Die Normalisierung der Achsenpaare §3.3 lässt genau (q−1)² geordnete Parameterpaare r,s übrig; die Wahl z≠0,∞ entspricht den zulässigen Geraden des Büschels. Der Doppelverhältnistest wird für jeden Fall gegen die unabhängige direkte semilineare Vertauschung w↦c/bar(w) für alle c∈F_p* geprüft. Das ist eine lokale zweidimensionale Rechnung, keine Suche nach Spreizungstypen.

| Test | p=5 | p=7 |
|---|---:|---:|
| Normalisierte Achsenpaarwerte | 576 | 2304 |
| Paarwerte × Büschelrichtungen | 13.824 | 110.592 |
| Maximal zulässige Richtungen | 8 | 12 |
| Parameter mit Maximum | (−1,−1), genau einer | (−1,−1), genau einer |
| Maximale Zahl bei genau einer ∞-Achse | 3 | 5 |
| Maximale Zahl bei zwei ∞-Achsen | 1 | 1 |
| Literal nachgeprüfte Achsenpaar-Richtungsproben | 288 | 576 |
| Reguläre volle q-Stern-Kontrolle: DD-Dreier | 2.300 | 18.424 |
| Gegenprobe ij als Achse: zulässige Richtungen | 24 | 48 |

Die **echten lokalen Normalformen** werden unabhängig vom Doppelverhältnis erzeugt: In der H-Karte mit den beiden Eigenvektoren e,f des ersten Operators bilden alle nicht K-linearen invariant zweidimensionalen F_p-Räume die Graphen x e + c bar(x) f, c∈K*. Die F_p-Basis ist (e+cf, θ(e−cf)). Die Invarianz unter dem zweiten Operator wird mit literalem Gauß-Rang kontrolliert. Dann wird der Raum nach V=K³ zurückgehoben und jedes der vier DD-Tripel in (a,i,j,L_u) durch 6×6-Rang geprüft. Einige realen Ebenen fallen hierbei weg (etwa bei H-Schnitt mit ij); dies wird in der Referenz separat ausgewiesen. Es wurde gerade nicht angenommen, dass algebraische Zulässigkeit schon volles DD bedeutet.

Für je einen echten Viererzeugen (unten) konstruieren wir noch zwei tatsächliche zweifach abgeleitete Spreizungen in den Eigenkarten. Der dominante Frobenius-Träger y=c bar(x) mit den beiden Achsen wird an zwei Normklassen in den K-linearen Träger y=mx gewechselt. Die beiden sichtbaren K-Linien liegen dann im alternativen Teil; die äußere Komponente bleibt dominant. Alle 325 bzw. 1225 Komponentenpaare haben literal vollen Rang. Für p=5 sind die gewechselten Normen 1,2 und die äußere Norm 4; für p=7 die Normen 1,2 und außen 5. Das sind partielle, aber echte gekoppelte Vierer, keine fiktiven Graphkanten.

Einzelzeuge p=7, η=3, a,i,j Koordinatenachsen, z=1, Achsenpaarparameter r=s=−1, L_u mit F_7-Basis (Realteil, Imaginärteil je K-Koordinate):
```
(2,1, 0,6, 0,6)
(4,0, 3,2, 3,2)
```
Für p=5 analog im Referenzprotokoll. Die Vollkontrolle verwendet außerdem die q echten K-Linien (1,t,t²), t∈K und alle DD-Dreier. Diese Kontrolle ist eine zulässige reguläre Fastebene, kein Stärke-5-Code der hypothetischen Länge q+2.

Gegenproben: (i) ij ist eine Eigenachse, dann volle q−1 Richtungen und 144 bzw. 384 realisierte Einzelräume, alle individuell DD; (ii) nur ein gemeinsamer Eigenpunkt wird verworfen; (iii) numerischer Unterschied zwischen semilinearer Zulässigkeit und literalem DD, siehe Referenz. Die Restzahlrechnung §4 wird im selben Programm nachvollzogen.

Die exakten lokalen Prüfungen stützen die Herleitung, sie ersetzen nicht den Schluss von DD auf KQ oder die Nichtkonstanzidentität. Keine gemeinsame Aufzählung von 15–17 Sternen nötig.

## 6. Was sich ergibt / genaue verbleibende Hürde [V]

* Der Rest nach einem kompatiblen Paar ist vollständig beseitigt; die Suche nach einem dominanten Paar braucht nicht länger zugleich einen 18er-Nachbarschaftsblock erzwingen. Es genügt irgendein kompatibles Paar. D1–D3 liefern bei p≥11 mit zwei Wechseln schon die volle Starrheit; p=7 hat jetzt nur noch **eine** lokale Existenzhürde.
* Der AB-Mechanismus ist typfrei, sobald ein globaler K-Block und ein kommutierender, nichtskalarer Quotiententräger vorliegen. Die Normkreis-Lochlagen sind nur noch dazu nötig, genügend saubere Sterne zu garantieren. Aussichtsvoll ist, für eine größere Familie solche zwei Sterne mithilfe gemeinsamer Körper auf einem kleineren Block zu bekommen.
* Für die noch offene Erzwingung des ersten kompatiblen dominanten Paars ist AB allein kein Beleg: es benötigt bereits den globalen K-Träger. Die Graphrelaxierung aus Nachtrag 391 bleibt ein Gegenargument gegen die reine Dichtezählung, nicht gegen die echte DD-Geometrie. Eine nächste Runde müsste den gemeinsamen Körper aus drei oder mehr lokalen (auch alternativen) regulären Trägern gewinnen. MR und W wurden hier nicht als zusätzliche Einschränkung gebraucht oder angegriffen.

Reproduktion: `sh run.sh`, POSIX, Python3-Standardbibliothek, kein Netzwerk. SHA256SUMS und byteweiser Vergleich mit Referenzausgabe ohne Zeiten. 

Eigener Vollreplay mit gesetztem PYTHONSAFEPATH: Rückgabecode 0, sämtliche Referenzvergleiche und SHA256SUMS identisch.
