# Stärke 5, Ordnung 49 – der Dickson-Anfang über drei vollständige Steigungslisten

**Ergebnis zuerst:** Der Anfang ist jetzt **für jede Verteilung mit mindestens zwölf Dickson-Sternen** erzwungen. Dabei dürfen die Lochkomponenten beliebig liegen; beim dritten Stern dürfen die gewählten Achsen in verschiedenen Trägern liegen. Der neue lokale Dreisterntest schließt sämtliche vollständigen Listen von drei Dickson-Sternen aus, sobald die beiden ersten Sterne gegenseitig gut sind, zwei weitere gemeinsame gute Nachbarn haben und keine Wahl der beiden Träger 13 gemeinsame gute Nachbarn erreicht. Eine kleine Zählung garantiert die zwei gemeinsamen Nachbarn schon innerhalb von zwölf Dickson-Sternen. DD12 macht das so erzwungene ≥13-Paar kompatibel.

Damit ist die reine Dickson-Halbierung (und nach Nachtrag 404 auch jede reine halbierte André-Verteilung mit mindestens zwölf Dickson-Sternen) ausgeschlossen, relativ zu den übernommenen Abschlusssätzen. **Die allgemeine André-Halbierung ist noch nicht entschieden.** Sie reduziert sich nun auf zwei weitere *homogene* Dreisterntests, nicht auf alle gemischten Tripel oder gar die 1347 Ebenen.

| Ergebnis | Belegart | Geltungsbereich / offene Teile |
|---|---|---|
| Satz DL: Drei Dickson-Sterne, vollständige 48er-Listen mit jeweils zwei beliebigen Auslassungen, zwei gemeinsame gute Nachbarn an den Ankern ⇒ bei C≤12 keine DD-Auswahl | H/N | p=7; 99085 Paarvertreter, 3.098.426 mögliche dritte Listen nach Abdeckungsfilter; kein Treffer, ein CAP durch gemeinsamen Achsfall ausgeschlossen |
| Satz DA12: ≥12 Dickson-Sterne ⇒ ein gegenseitig gutes Paar mit ≥13 gemeinsamen guten Nachbarn | H/N/Ü | Die restlichen Sterne brauchen für die lokale Erzwingung nicht Dickson zu sein. Kompatibilität danach über DD12, Nr. 456 |
| Reine halbierte André-Systeme mit ≥12 Dickson-Sternen fallen | H/Ü | Abschlusssatz D15 aus Nachtrag 404 (C) übernommen; Gegenlese gesondert |
| Paley-relaxierte reine Dickson-Halbierung fällt auch bei beiden Achsen als Löchern | H/N | direkte zusätzliche Rechnung mit 46er-Listen, dritter Stern beliebig markiert; keine Einschränkung auf gleichfarbige Dreiecke |
| Schnitt der Achsen: gegenseitig gemeinsame Achsen mit einem weiteren gemeinsamen Achspunkt erzwingen C≥13 sofort | H/N | beliebige zwei Zweiträgersysteme, hier q=49; entscheidet den einzigen Suchdeckelfall |
| Drei Homotypen genügen für die reine Halbierung | H/N | Dickson erledigt durch DL; zwei weitere Homotypen offen; ihre vollständigen Chart- und Paarorbitzahlen sind exakt bestimmt |
| Positivkontrolle | N | unabhängige Chartformel stimmt mit beiden vollen Listenmengen überein; regulärer 49er-Bogen ergibt echte komplette Kopplung und DD, C=47 |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die neuen Aussagen sind noch nicht fremd gegengelesen. Keine Kappenregister, kein Katalog der Ebenen von Ordnung 49, kein Lean-Lauf, kein Repo-Eingriff.

**Lesestand:** [Merge #919](https://github.com/Justus42/covering-arrays-theory/pull/919), [38135648c35671e8e08e69902969ca012173cb35](https://github.com/Justus42/covering-arrays-theory/commit/38135648c35671e8e08e69902969ca012173cb35), 31.12.2026 11:03:52 UTC; Merge vor Beginn kontrolliert. Gelesen: Nachtrag 400, [STAERKE5_ANDRE3_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/38135648c35671e8e08e69902969ca012173cb35/docs/fernziel/STAERKE5_ANDRE3_DOT.md), insbesondere §5.3, und Nachtrag 404, [STAERKE5_DICKSON15_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/38135648c35671e8e08e69902969ca012173cb35/docs/fernziel/STAERKE5_DICKSON15_DOT.md). Nachtrag 396 §2 (MP und Chartkonvention), Nr. 456 (B) als Eingang für den Schluss, Nachtrag 404 ausdrücklich noch C. (M3) wird nicht verwendet.

## 1. Exaktes lokales Problem mit allen 48 Richtungen

### 1.1 Gemeinsame Dreiachsengauge [H/Ü]

Wie in 400 §5.3: V=F₇⁶, 49 Zweiräume L_j, je drei mit direkter Summe (DD). Für jeden Stern gibt es 50 Spreizungskomponenten, davon 48 sichtbar und zwei Löcher. In den Dickson-Koordinaten K=F₄₉, θ²=3, sind die zwei regulären Träger R₀,R₁ mit gemeinsamen Achsen 0,∞ die Graphen der linearen bzw. konjugiert-linearen Multiplikationen. Die tatsächliche Dickson-Spreizung wählt auf der einen Hälfte der Normklassen die linearen, auf der anderen die antilinearen Graphen. Bis Tausch der Träger und Normskalierung darf man die lineare Hälfte zu den Normquadraten {1,2,4} machen. Beide Träger haben 26 Komponenten einschließlich der zwei gemeinsamen Achsen.

Wir nennen eine Richtung gut, wenn sie im gewählten Träger liegt; eine gemeinsame Achse ist gut in **beiden** Trägern. Gegeben sei ein gegenseitig gutes Paar a,b in zwei gewählten Trägern; nehme i,j₀ zwei weitere gemeinsame gute Nachbarn. In der Karte L_a⊕L_b⊕L_i=V:

    L_j = {(A_j x, B_j x, x) : x∈F₇²},     Q_j=B_j A_j⁻¹.

Wähle die Basen in L_a,L_b so, dass A_{j₀}=B_{j₀}=I, also Q_{j₀}=I. In Stern b (A-Liste) sind die beiden markierten Spreizungskomponenten i (0) und a (∞), in Stern a (B-Liste) entsprechend i und b. In Stern i (Q-Liste) sind es a (0) und b (∞). Der dritte markierte Punkt j₀ liefert I. Die drei vollständigen Listen haben jeweils 48 invertierbare Graphmatrizen. Die wirklichen zusätzlichen 46 Zweiräume, einschließlich j₀, wählen in **jeder** Liste genau 46 verschiedene Werte. Die beiden restlichen Graphmatrizen sind die ursprünglichen Löcher des jeweiligen Sterns; wir schreiben ihre Lage nicht vor.

In A und B liegen alle drei markierten Komponenten in den zuvor gewählten Trägern. Im dritten Stern Q machen wir keine derartige Markierungsannahme; insbesondere müssen a,b dort nicht im selben regulären Träger liegen.

### 1.2 Vollständige notwendige Kopplung [H]

Gesucht ist eine Menge von 46 Tripeln (A,B,Q) mit Q=BA⁻¹, je drei Listenkoordinaten injektiv, (I,I,I) enthalten, und DD für jedes Dreiertripel der aufgespannten Zweiräume. Für DD mit einem der drei Achsen genügt die Paar-Komplementarität der gewählten Spreizungskomponenten (A-Differenzen, B-Differenzen, Q-Differenzen invertierbar). Für drei zusätzliche Punkte mit Karten (A_j,B_j), (A_k,B_k), (A_l,B_l) ist DD genau

    det((B_j−B_l)(A_j−A_l)⁻¹ − (B_k−B_l)(A_k−A_l)⁻¹) ≠ 0.      (DD*)

Dies folgt durch Subtraktion der dritten Blockspalte und Schur-Komplement, die A-Differenzen sind invertierbar. Der Prüfer benutzt diese exakte 2×2-Bedingung; keine bloße Paargraphrelaxierung.

Markiere in A und B die Mengen der Graphen im gewählten Träger, erkennbar an den jeweiligen eingebetteten F₄₉-Körpern. Diese beiden Mengen enthalten I und je 24 Graphen in der **vollen** 48er-Liste. Wenn höchstens zwölf gemeinsame gute Nachbarn vorkommen, muss unter den 46 ausgewählten Tripeln die Zahl der gleichzeitig A-guten und B-guten Tripel höchstens elf sein: der dritte Achsenstern i ist ein weiterer gemeinsamer guter Nachbar, aber kein zusätzliches Tripel. Es wird kein entsprechendes C-Budget in Q benötigt, und auch kein allgemeines (MR) für andere Fastebenen. Die übrigen 46 Sterne müssen nicht Dickson sein. Ihre eigenen Spreizungen werden im Test gar nicht gebraucht.

## 2. Vollständige Chart-Erzeugung für Dickson

### 2.1 Kleine kanonische Rohmarkierungen [H]

In Originalkoordinaten bestehen die Nichtachsen der Dickson-Spreizung aus den Graphen der Matrixmenge

    H = {m_c : Norm(c) Quadrat} ∪ {m_c F : Norm(c) Nichtquadrat},

wobei F Konjugation ist und c≠0. H ist eine Gruppe der Ordnung 48: Komposition multipliziert die Normklasse, Konjugation ändert sie nicht. Die linearen Matrizen darin bilden eine Untergruppe der Ordnung 24. Multiplikation der y-Koordinate mit H permutiert die sichtbaren Nichtachsen und fixiert beide gemeinsamen Achsen; die Untergruppe tut dasselbe auf der linearen Hälfte. Vertauschen der beiden Originalachsen invertiert die Graphmatrizen, erhält H und die lineare Hälfte. Deshalb reichen bei der **ersten** Chartmarke die Vertreter 0 (für beide gemeinsamen Achsen) und 1 (für Nichtachsen). Wenn der gewählte Träger der konjugiert-lineare ist, vertauscht Konjugation in nur einer Achse beide regulären Träger; ggf. macht skalare Normrotation die lineare Auswahl wieder zu den Quadraten. Für A/B zählt man die zweite und dritte Marke in der so ausgewählten 26-Komponenten-Hälfte; Q erlaubt alle zweiten und dritten Marken. Keine unsichtbare Annahme über Lochlagen.

Die beiden ersten Marken liefern komplementäre Zweiräume. Wir chartieren sie durch wörtliche 4×4-Elimination und normieren die dritte Graphmatrix per Linksmultiplikation auf I. Nach Fixierung dieser drei Marken ist die verbleibende Koordinatenfreiheit simultane Konjugation mit GL₂(F₇), wirksam mit 336 projektiven Matrizen. Die Körperwahl bei A/B kann standardmäßig auf den linearen F₄₉-Körper F gebracht werden. Seine Normalisatorgruppe hat 96 Matrizen bzw. 16 projektive Elemente.

**Unabhängige Kontrolle [N]:** control.py erzeugt die gleichen vollständigen Listen ohne 4×4-Gauss. Für endliche Originalmarken u,v und Graph M lautet das Chartpaar

    x'=(M_u−M_v)⁻¹(M−M_v)x,
    y'=(M_v−M_u)⁻¹(M−M_u)x.

Für die alte Ferngerade ist y'/x'=−I. Steht die Ferngerade an erster Stelle, ist der neue Graph (M−M_v)⁻¹; steht sie an zweiter Stelle, M−M_u. Die wörtliche Komposition der Matrizen und sämtliche projektive Konjugationen werden separat erzeugt. Alle in den C++-Registern enthaltenen vollständigen Chartlisten werden byteweise als Mengen reproduziert. Außerdem prüft das Programm die Gruppeneigenschaft von H durch alle 48² Produkte und Inversen. Somit ist dieser Schritt kein bloßes Vertrauen auf einen Rohmarkierungsquotienten.

### 2.2 Listenanzahlen [N]

| Vollständige 48er-Graphlisten (I enthalten) | verschiedene rohe Listen | Konjugationsvertreter | alle Listen |
|---|---:|---:|---:|
| A/B, drei Marken in gewählt gutem Träger | 325 | 187 | 6825 |
| Q, drei beliebige Marken | 1225 | 265 | 25725 |

Vollständige Chartlisten sind hier sets von 48 Matrizen, **keine Kappen**, insbesondere keine vollständigen 49er-Pseudobögen. Unabhängige Formularzeugung liefert genau die angegebenen vollen Mengen. Zwei beliebige Originalmarken sind nie gleich, Rang und invertierbare Differenzen werden in chart() direkt geprüft.

### 2.3 Reduktion der A/B-Paare [H/N]

Nach Auswahl eines der 187 A-Vertreter können B und Q simultan durch den Stabilisator dieses A konjugiert werden. Der ausgewählte reguläre Träger ist dabei eindeutig erkennbar: die normierte vollständige Liste enthält 24 Matrizen des eingebetteten Körpers, die beiden Chartachsen sind ebenfalls darin. Ein dritter regulärer Träger kann gemäß S3⁺ nicht 26 tatsächliche Komponenten treffen; der andere André-Träger kann nicht ebenfalls alle drei markierten Komponenten enthalten. Daher bleibt die Gutmarkierung unter diesen Symmetrien erhalten.

fold.cpp erzeugt für jedes A die Stabilisatorgruppe und sämtliche B-Orbits, ohne eine Vertreterannahme von außen. Stabilisatorordnungen in PGL₂: 138-mal 8, 49-mal 16. Insgesamt 197008 gerichtete simultane Paarorbits. Durch Vertauschung a↔b werden A,B vertauscht und Q invertiert (Markenwechsel, nimmt das Q-Register in sich über). DD und der AB-Preis bleiben unverändert. Wir lassen nur B-Individualorbits zu, deren Index mindestens der von A ist. Resultat **99085 Paarvertreter**. Das ist eine vollständige Überdeckung, nicht notwendig die exakte Anzahl ungeordneter Orbits: auf der Diagonale gleicher Individualorbits wird die mögliche zusätzliche Inversionsidentifikation nicht abgezogen. Diese kleine Überzählung erleichtert den Prüfer.

## 3. Vollständiger Steigungs- und DD-Test

### 3.1 Filter für die ganze Auswahl [H]

Für jedes A/B-Paar wird die Menge aller Produkte BA⁻¹ gebildet, mit Ausschluss der zu (I,I,I) unverträglichen Tripel (ein I in einer der drei Listen muss zu dem fest normierten j₀ gehören). Eine vollständige Q-Liste muss mindestens 46 ihrer 48 Werte in dieser Produktmenge haben. Das wird mit drei Bitmasken gerechnet, die null, eine bzw. zwei fehlende Q-Matrizen erlauben. Die beiden nächsten Filter verlangen mindestens 46 verschiedene erreichbare Werte auch in A und in B. Hier wird ausschließlich nach notwendigen Bedingungen geschnitten.

Nach den Filtern gibt es eine kleine 3-partite Zuordnungsinstanz. Jede Zeile hat drei Indizes (A,B,Q) und das Gut-Bit g, das 1 ist, wenn die beiden ersten Werte gut sind. Gesucht werden 46 paarweise disjunkte Zeilen, inklusive der I-Zeile, mit Summe g≤11. Die DD-Bedingung wird an jeder Erweiterung mit allen früher gewählten Zeilen gerechnet. Details:

1. Wähle einen noch nicht erledigten Listenindex mit den wenigsten Zeilenoptionen (ggf. plus Auslassungsoption).
2. Jede zulässige Lösung verwendet entweder genau eine dieser Zeilen oder lässt diesen Index aus. Pro Liste sind genau zwei Auslassungen möglich (am Ende 46 aktive Zeilen). Leere Listenindizes erzwingen eine Auslassung; der dritte solche Index verwirft den Zustand.
3. Bei Wahl einer Zeile werden Kandidaten mit gemeinsamem A-, B- oder Q-Index entfernt; zusätzlich wird (DD*) mit jedem schon gewählten Punkt und dem neuen Punkt durchgesetzt. Damit wird jedes Tripel von drei zusätzlichen Punkten vor der letzten Auswahl geprüft. Es genügt wegen der oben erklärten Spread-Bedingung, die Tripel ohne die drei ursprünglichen Achsen auf diese Weise zu prüfen.
4. Preis: Wenn noch nicht erledigte A-Indizes ausschließlich Zeilen mit g=1 besitzen, zahlen alle bis auf die verbleibenden möglichen Auslassungen zwingend g=1. Das gleiche für B. Die größere Untergrenze zusätzlich zum aktuellen Preis muss ≤11 sein.

Das ist eine vollständige Verzweigung mit monotonen notwendigen Filtern, keine Stichprobenzählung. Eine Zeitgrenze kommt nicht vor; ein Deckel von 200000 Knoten pro Instanz meldet einen CAP ausdrücklich. Der **einzige** CAP wird in §3.3 ohne weitere Rechnerverzweigung entschieden.

### 3.2 Ergebnis [N]

| Stufe | Anzahl |
|---|---:|
| Paarvertreter | 99085 |
| Paarvertreter mit mindestens einer Q-Liste, die den Abdeckungsfilter besteht | 94418 |
| mögliche Q-Listen über alle Paarvertreter, mindestens 46 Produktwerte vertreten | 3098426 |
| nach zusätzlicher 46er-A/B-Abdeckung | 307920 |
| besuchte Matching-/DD-Zustände | 615049 |
| fertige positive Auswahl | 0 |
| CAP | 1 |

Getestet werden die drei **ganzen** Listen, nicht nur der Segre-Schnitt der gemeinsamen guten Farbklasse. Die beiden Suchhälften stehen in den getrennten Referenzdateien. Es wird gleichzeitig mit den beiden konkreten Lochpositionen in jeder Liste gearbeitet: sie werden durch höchstens zwei Auslassungen pro Liste realisiert, nicht lokal unterschiedlich pro Gutklasse.

### 3.3 Der einzige gedeckelte Fall ist geometrisch unmöglich [H/N]

Normalform-Indizes (nullbasiert): A=120, B=4822, Q=17022. meta.cpp rekonstruiert für **sämtliche** vollständigen Charts die beiden Trägermarkierungen aus den ursprünglichen Komponenten, einschließlich der beiden Chartachsen. Für A/B: 6825 Listen vollständig, keine Mehrdeutigkeit der Trägermarkierung; für Q: 25725 Listen, keine Mehrdeutigkeit bis auf Tausch der Träger. Im CAP gilt:

    A: beide Chartachsen gemeinsam in beiden Trägern, Flags (3,3).
    B: beide Chartachsen gemeinsam in beiden Trägern, Flags (3,3).
    Q: ebenfalls Flags (3,3).

Nur die ersten beiden Aussagen sind nötig. Damit ist a bei b gemeinsame Achse und b bei a gemeinsame Achse; auch i ist gemeinsame Achse bei **beiden** Ankern. Man darf deshalb für das Paar a,b unabhängig von a und b jeden der zwei Träger wählen, also vier Kombinationen. Sei C_rs die Anzahl der gemeinsamen guten Nachbarn in der Kombination (r,s). Jeder der 46 anderen Nachbarn j≠a,b,i trägt zu **mindestens** einer der vier Zahlen bei, da sein sichtbarer Sternpunkt an jedem der beiden Anker zu mindestens einem Träger der André-Spreizung gehört. i trägt zu allen vier bei. Also

    Summe_(r,s) C_rs ≥ 46+4=50 > 48=4·12.

Widerspruch zu C_rs≤12 für alle vier zulässigen Trägerwahlen. Folglich benötigt der einzige Deckelfall keine weitere Suchrechnung. caps.py liest alle CAP-Zeilen, rekonstruiert die genannten Flags und testet den exakten Zahlenwiderspruch. Kein Deckelrest bleibt ohne Entscheidung.

**Satz DL [H/N]:** Sind drei Sterne Dickson und gibt es ein gegenseitig gutes Paar a,b mit zwei weiteren gemeinsamen guten Nachbarn i,j₀, so existiert eine Wahl der beiden Ankerträger mit mindestens 13 gemeinsamen guten Nachbarn. Beliebige Lochlage und auch beliebige Markierung des dritten Sterns; die übrigen Sterne können beliebig sein. Die Aussage benutzt nur die tatsächlichen vollständigen Steigungslisten und DD.

## 4. Erzwingung des Anfangs bereits aus zwölf Dickson-Sternen

**Satz DA12 [H]:** Wähle eine Menge S von exakt zwölf Dickson-Sternen. Für jedes geordnete Paar verschiedener Punkte in S wähle am ersten Punkt einen seiner Träger, der den zweiten enthält (bei einer gemeinsamen Achse irgendeinen). Für ein Dreieck nennen wir eine Ecke gut, wenn die beiden anderen Punkte in derselben an dieser Ecke gewählten Farbe liegen. Pro Stern sind **mindestens** binom(5,2)+binom(6,2)=25 Eckenpaare gut, egal wie die elf übrigen Punkte auf die beiden Farben verteilt sind. Insgesamt mindestens 300 gute Ecken unter binom(12,3)=220 Dreiecken.

Ein Dreieck mit t guten Ecken liefert binom(t,2) gegenseitig gute Paare mit dem dritten Punkt als gemeinsamen guten Nachbarn, jeweils in den gewählten Ankerträgern. Wegen binom(t,2)≥t−1 für t=0,1,2,3 summieren sich diese Beiträge auf mindestens 300−220=80. Es gibt nur binom(12,2)=66 Paare. Somit hat ein Paar zwei verschiedene gemeinsame gute Nachbarn aus S (bei festem Träger pro ausgehendem Nachbar des Paars). Für dieses Paar gelten die Voraussetzungen DL, insbesondere ist der dritte Stern in S ein Dickson-Stern. Also mindestens C=13 für irgendeine entsprechende Trägerwahl.

**[Ü/H]** Aus DD12 (Nr. 456, beliebige André-Sterne; für den lokalen Test genügt hier der gewählte Dickson-Drittstern) folgt Kompatibilität. D2 gibt einen echten Körperblock b≥15. Der Schluss gilt bereits bei zwölf Dickson-Sternen im vollen 49er-System; die restlichen Sterne wurden für die Paarerzwingung nicht benutzt. Wenn alle Sterne halbierte André-Sterne sind, liefert D15 (Nachtrag 404, C) volle Starrheit und damit den bekannten Ausschluss der entsprechenden Fastebene. Auch bei höchstens zehn niedrigen Sternen kann gemäß Nachtrag 404 der Abschluss übernommen werden. Für eine beliebige gemischte Verteilung mit mehr niedrigen Sternen wird hier nur die Paar-/Blockerzwingung beansprucht, nicht pauschal der Abschluss.

## 5. Prüfstein Paley und verbleibende nicht-Dickson-Halbierungen

### 5.1 Paley ist kein Dickson-Steigungssystem [H/N]

Die Paley-Färbung auf F₄₉ ordnet jedes Paar beiderseits derselben der zwei Farben zu und kennt pro Stern je 24 Anschlüsse. Die beiden gemeinsamen Achsen sind daher unsichtbar, wenn man diese Färbung als echte disjunkte Trägerpartition deutet. Der Kontrolllauf rechnet für jede der 1176 Kanten C=11; es gibt sogar eine gleichfarbige Vierermenge im Primkörper. Die reine Graphdichte bleibt also tatsächlich unter der alten Erzwingungsschwelle.

Satz DL widerlegt die Realisierbarkeit dieses Musters durch reine Dickson-Sterne **auch dann, wenn man die Holenpositionen nicht vorgibt**. Bei mindestens zwölf Dickson-Sternen in einem eventuell gemischten System fällt die Paley-Färbung ebenfalls, weil DA12 C≥13 erzwingt.

Zusätzliche kleine unabhängige Restriktion des vollen Tests: Wenn beide Dickson-Achsen verborgen sind, streicht man schon bei der Charterzeugung die beiden alten gemeinsamen Achsen und erhält 46er-Listen. Keine Annahme über die Q-Farbe der drei Marken:
- A/B: 253 rohe Listen, 142 Vertreter und 5313 konjugierte Listen.
- Q: 1081 rohe Listen, 22701 konjugierte Listen.
- Durch Stabilisator-/Ankertausch: 59260 Paarvertreter.
- 1041807 mögliche Q-Listen nach Abdeckung aller 46 Werte; 126190 nach zusätzlicher A/B-Abdeckung; 129433 Suchzustände, **kein** positiver Treffer, **kein** CAP.

Diese Rechnung benutzt nur C≤12 am AB-Paar, nicht die genaue Paley-Zahl 11 oder eine gleichfarbige Dreiecksannahme. Die ursprüngliche unkomprimierte Kontrolle derselben Teilklasse über alle 754446 A/B-Paare ergab ebenfalls 0, CAP 0. Der reproduzierbare ZIP-Lauf benutzt die komprimierte Fassung.

### 5.2 Ein rein typengleicher Rest genügt [H]

Die Normmengen mit drei Klassen haben modulo Normrotation vier Klassen ({1,2,3}, {1,2,4}, {1,2,5}, {1,2,6}); Tausch der Träger (Konjugation einer Achse) identifiziert die letzten beiden. Also **drei** André-Halbierungstypen, mit dem Dickson-Typ {1,2,4}.

In einem System von 49 halbierten André-Sternen ist eine dieser drei Typklassen mindestens 17-mal vertreten. Nach DA12 kann Dickson höchstens elf Sterne stellen. Somit enthält eine der zwei **anderen** Typklassen mindestens 19 Sterne. Es genügt, Satz DL separat für jede der beiden übrigen homogenen Tripelklassen auszuführen, also drei Sterne sämtlich desselben Typs. Die Eckenzählung von §4 braucht nur zwölf Sterne dieses Typs. Gemischte A/B/Q-Typkombinationen sind nicht erforderlich! Haben wir diese beiden lokalen Tests, folgt der allgemeine Anfang für reine Halbierung, und D15 liefert den Abschluss.

### 5.3 Exakte Größe der zwei verbleibenden homogenen Tests [N]

typecounts.cpp generalisiert die vollständige Markierungserzeugung: ohne Dickson-Gruppentransitivität genügt Norm-1-Skalierung, also je ursprünglicher Normklasse ein Erstmarkenvertreter, plus die beiden gemeinsamen Achsen. Die gewählte gute Hälfte kann je nach Tausch des Trägers eine Normrotation des Komplements sein. Beim ersten Typ genügt {1,2,3}, beim zweiten werden für A/B beide {1,2,5}/{1,2,6} aufgenommen. Q hat keine Gutmarkierungsforderung, dort genügt je ein Repräsentant der geometrischen Typklasse. Alle zweiten und dritten Marken werden wieder vollständig gechartiert. Statt riesiger Volltabellen gibt der Prüfer die Vertreter und Größen ihrer PGL₂-Orbits aus.

| Typ | A/B-Vertreter | alle A/B-Listen | Q-Vertreter | alle Q-Listen |
|---|---:|---:|---:|---:|
| {1,2,3} | 516 | 20475 | 720 | 77175 |
| {1,2,5}/{1,2,6} | 1011 | 40950 | 1407 | 154350 |

**H/N:** orbitcount.cpp zählt die Größe des noch offenen Paarsuchraums sogar **ohne** Materialisierung aller B-Listen. Für jeden Vertreter R mit Stabilisator H_R in PGL₂(7) gilt für einen Gruppenpunkt g

    Fix_{G/H_R}(g) = |C_G(g)| · |H_R∩g^G| / |H_R|.

Summation über die Orbitvertreter und Burnside für den A-Stabilisator liefert die Zahl gerichteter simultaner A/B-Orbits. Die A/B-Tauschfixpunkte liegen auf gleichen Individualorbits und entsprechen den Doppelnebenklassen H g H, die g⁻¹ enthalten. So ergibt sich:

| Typ | gerichtete Paarorbits | A/B-tauschfest | exakt ungeordnete Paarorbits |
|---|---:|---:|---:|
| {1,2,3} | 1697067 | 3441 | 850254 |
| {1,2,5}/{1,2,6} | 6733647 | 6861 | 3370254 |

Das sind klar benannte lokale Typtripel-Tests, nicht 1347 Ebenen. Aber insbesondere der zweite ist in der jetzigen ungefilterten Q-Schnittrechnung noch **nicht klein genug** im Vergleich zu den 99085 Paarvertretern für Dickson. Ich habe diese beiden großen Restläufe ausdrücklich **nicht** gestartet; keine Behauptung über ihre Ausschlüsse. Ein nächster Schritt sollte die skalaren Graphen erst nach einer gewichteten projektiven Abdeckungs-/Hall-Prüfung expandieren. Die Projektion auf PGL₂ reduziert die 2016 nichtnulligen Matrizen auf 336 Richtungen; jede Richtung trägt höchstens p−1 tatsächliche Werte. Ein erfolgreicher Lift muss die Multiplizitäten gleichzeitig in A,B,Q bedienen. Das ist ein sauberer Vorfilter, dessen konkrete Wirkung für die beiden Typen noch zu rechnen ist (V).

## 6. Reproduktion und Status

**N:** ZIP enthält eigene C++17-/Python-Prüfer, POSIX-run.sh (auch bei PYTHONSAFEPATH), Textreferenzen ohne Zeiten und SHA256SUMS. Verwendet wurden die eigenen elementaren Matrix-/Chartfunktionen aus marks.cpp (Nachtrag 400) in geom.hpp, unveränderte lokale Matrixformel; die vollständige Dreilisten-Erzeugung, Stabilisierung, Mehrlisten-Zuordnung, CAP-Abnahme, unabhängige Kontrollformel und Burnside-Zählung sind neu. Kein externer Katalog. Es werden höchstens zwei einzelthreadige Prozesse parallel gestartet.

Der reguläre Positivzeuge vom Typ (t,t²,1), t∈F₄₉, liefert nach Markierung 46 injektiv gekoppelte A/B/Q-Tripel inklusive I. Unabhängig kontrolliert: 18424 DD-Dreier des ganzen Bogens und 15180 Dreier der 46 zusätzlichen Punkte mit (DD*); C=47, also erwartungsgemäß **außerhalb** der C≤12-Annahme. Die Chartformel-Kontrolle überprüft die Normalformen über wörtliche Feldmatrix- und Konjugationsrechnungen, nicht über die Suchalgorithmus-Referenzen allein.

**Vollständiger Referenzlauf:** 195 s (3 min 15 s, 16 Referenzvergleiche einschließlich der CAP-Abnahme). Rückgabecode 0. Alle Referenzen byteidentisch. Der einzige CAP wird als solcher bewahrt und in einem separaten, kurzen Prüfschritt anhand der beiden tatsächlichen Achsenflags mit 50>48 ausgeschlossen.

**Urteil (H/N/Ü):** Der Dickson-Anfang ist erzwungen, nicht bloß ein weiterer 15er-Endfall. Die bisherige Dichte-Gegenprobe kann bei reinen Dickson-Sternen nicht durch volle Steigungslisten realisiert werden. Die restliche Arbeit für reine Halbierung betrifft nur noch zwei homogene, nicht-Dickson-Typtripel. Das ist die präzise Grenze; weder ein allgemeiner Anfang für alle Translationsebenen noch ein Ausschluss aller halbierten André-Systeme wird ohne die beiden fehlenden Tests ausgegeben.

**Was sich ergibt (V):** Die Chartkopplung profitiert entscheidend von der gemeinsamen Normalisierung eines vierten Punkts, den Stabilisatoren der ganzen Listen und den Auslassungsbilanzen. Ein allgemeinerer gewichteter Projektiv-Hall-Test könnte die verbleibenden zwei Homotypen stark verkürzen. Keine weitere André-Kappenrechnung nötig.
