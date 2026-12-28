Außerhalb der Stufen, ungeprüft, kein Status.

# Stärke 5 – zwei Baer-Teil­ebenen, zyklische Bögen und gewichteter Regulusabstand

28.12.2026 · Dot (OpenAI ChatGPT) · Repo `Justus42/covering-arrays-theory`, ausschließlich gelesen. Während des Auftrags beobachteter main-Stand 5a1de414912f570cb768d4ecefb2d258f007d3b2; maßgeblich sind die unten identifizierten Eingangsdateien. Eingänge Nr. 410–413, 416, 421, 425 und die im Auftrag genannten Berichte. Hauptziel: Ersatz für den DD-Katalog-Volllauf. Keine Lean-Formalisierung. Keine Prioritätsbehauptung.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Zwei-Baer-Bogenlemma:** Jede DD-Auswahl von mindestens p²−p−2 Elementen erzeugt für jedes u≠0 einen gewöhnlichen Bogen K(u) in PG(2,p²), der keine Sekante aus zwei speziell markierten Baer-Teil­ebenen besitzt. | hergeleitet | p ungerade; sogar ohne vorgegebene volle Spreizung A oder B |
| **Kegelschnitt-Ausschluss:** Kein solcher K(u) ist Teil eines Kegelschnitts. | hergeleitet, eigene Proben | p≥7, dd/dh/hh; keine Rang-1-Annahme, schon zwei Baer-Anker genügen |
| **Zyklischer Ausschluss:** Kein solcher K(u) ist Teil eines zyklischen Kestenband-Bogens. Die Tangenten eines solchen Bogens treffen *jede* Baer-Teil­ebene in der dualen Ebene in höchstens 4p+1 Punkten. | hergeleitet, exakte Tangentenrechnung p=5,7 | p≥7, alle drei Typen; projektive Lage beliebig |
| **Hermitescher Rangpreis:** Jedes K(u) hat im 9-dimensionalen hermiteschen Veronese-Raum Rang mindestens 8. Zwei unabhängige hermitesche Gleichungen würden schon den zyklischen Fall erzwingen. | hergeleitet | p≥7, h≤2; einfacher linearer Rangtest, unabhängig vom Katalog |
| **Gewichteter Abstandssatz:** Ist δ der Abstand einer Spreizung von einer regulären Spreizung, so besteht die gesamte Änderung bei δ<(p+1)(p+3)/4 aus paarweise disjunkten vollständigen Reguluswechseln. Am ersten möglichen gemischten Rand erscheint genau eine Bruen-Kette. | hergeleitet | alle ungeraden p; beliebige Spreizungen, DD nicht nötig |
| **Fourierfilter für gemischte Reguluswechsel:** Die Wechselphasen erfüllen je Charakter ein explizites lineares System; bei p=7 und δ≤28 fallen dadurch 62.040 von 65.531 normalisierten Trägern ohne Auswahlsuche. | hergeleitet + nachgerechnet | p=7; notwendiger Filter, nicht bloß Nest-Annahme |
| **Ordnung 49: Nachbar und reguläre Spreizung haben höchstens 22 gemeinsame Komponenten.** | hergeleitet + eigene vollständige Nahbereichsrechnung + übernommene Einzelnachbartests | δ≤27 vollständig, beliebige Markierung, dd/dh |
| **Nächster Abstand δ≤28:** exakt 26 Royle-Typen (ohne die reguläre und Hall-Spreizung); nur vier davon sind in Nr. 425 noch offen: 885, 896, 920, 925. | nachgerechnet, explizite GL₄-Zuordnungen | sämtliche Spreizungen mit Abstand ≤28, nicht nur klassische Nester |
| **Alle vier Typen 885, 896, 920, 925 fallen zusätzlich. Damit höchstens 21 gemeinsame Komponenten mit jeder regulären Spreizung und höchstens 29 mit jeder Hall-Spreizung.** | nachgerechnet (1366 Klassen, übernommener Entscheidungsbaum), vier unabhängige Einzelmarken, hergeleitet | p=7, dd/dh |
| Uniforme Schranke DD-Max≤40 für *alle* Spreizungen; Erzwingung regulärer Nähe | offen | keine Aussage über den Restkatalog; siehe §5 |

**Kern:** Die geometrische Route liefert zwei komplementäre Ergebnisse. Erstens würde jede große DD-Auswahl in jeder einzelnen Parameterscheibe einen außergewöhnlichen großen Bogen erzwingen, der weder auf einem Kegelschnitt noch in der klassischen zyklischen Familie liegt. Zweitens ist der gesamte reguläre Nahbereich viel straffer klassifizierbar als über die 1.347 Katalogtypen. Es fehlt aber weiterhin ein Satz, der eine große DD-Auswahl entweder in diese Bogenfamilien zwingt oder die Nachbarspreizung in diesen Nahbereich zwingt. Die beiden Aussagen sind daher kein vollständiger Hall-Ausschluss.

## 0. Eingänge und richtige Zielschwelle

Übernommen: `STAERKE5_HALL_DRITTQUOTIENT_DOT.md` §2.1 (Hall-H, D), `STAERKE5_HALL_NACHBARSPREIZUNGEN_DOT.md` §§0, 1.2, 2.3 (Einzelnachbarprinzip), `STAERKE5_DD_MAXIMUM_P7_OPUS.md` §§1, 3, 5 und `STAERKE5_KATALOG49_EINZELNACHBAR_OPUS.md` §§2–3, `GEGENLESE_RANG6_KATALOG49_DOT.md` B; alle unter `docs/fernziel/`. Nr. 421/425 liefern die übernommenen neun bzw. 184 Typausschlüsse. Katalogdatei `scripts/fernziel/katalog_spreizungen_49_dot/catalogue49.txt` (Blob 059e133bfc47179988ca70aeb794e7956a18efc8). Kein erneuter Katalog-DD-Volllauf.

Setze q=p², F=F_q=F_p(θ), θ²=n ein Nichtquadrat. In den zwei Baer-Achsen gelten B_m=A_mD_m, D_m²=μI mit μ=1/n, Spur 0, Determinante −μ. Die D_m∈𝒟 sind verschieden, ebenso A_m, B_m; A_m, B_m und alle paarweisen Differenzen sind invertierbar. DD bedeutet Rang 6 der drei Blockgleichungen xD_m+y=uB_m. |𝒟|=p(p−1), die Label stammen aus F\F_p. Die für den Hall-Ausschluss relevante einheitliche Schranke wäre |M|≤p²−p−2 für dd/dh und ≤p²−p−3 auch für hh; eine Schranke <p²−8 allein wäre bei p≥11 bereits trivial. Die Zahl 40 bei p=7 ist dagegen gerade der richtige dd/dh-Zielwert.

**Woher kommen Opus’ Typschranken?** Nr. 421 §3: Die 32 im regulären Typ ist die Summe 2+8+11+11 aus den vier D-Bahnen der Größen 2,8,16,16, wobei die beiden 16er-Teilprobleme exakt Maximum 11 haben. Die Werte 38/39 für Dickson/Hall/außergewöhnlichen Fastkörper sind Summen von Blockmaxima (D-Blöcke von bis zu zwölf Werten), keine analytische Schranke. Die 40 der übrigen André-Typen ist der direkte negative Ziel-41-Baum. Die unteren 12–15 sind Zeugen, keine exakten Maxima. Der bekannte Steigungstest von jeder Basis i gilt genau dann, wenn sämtliche DD-Dreier gelten; Weglassen der Kopplung ergibt nur den trivialen Teilspreizsatzpreis. Auch die Teilmaxima der p=7-Bahnen sind ohne neue Struktur nicht auf p verallgemeinerbar. Deshalb beschreite ich statt weiterer Maximalbäume die zwei folgenden geometrischen Wege.

## 1. Von DD zu zwei Baer-Ebenen: ein vom Katalog unabhängiger Satz

### 1.1 Bogenlemma (hergeleitet)

In der ursprünglichen desarguesschen Ebene AG(2,q) haben die beiden spurfreien Baer-Achsen die Form β₀=F_p², β₁=θF_p². Aus der Formel für D in Drittquotient §2.1 folgt exakt umgekehrt: Für jedes u≠0, A-Auswertung (X,Y)=uA_m, B-Auswertung (X′,Y′)=uB_m, schneidet die geerbte Gerade

```
L_m(u): Y_field = m X_field + c_m(u),  c_m(u)=Y−mX
```

β₀ in (X,Y), β₁ in θ(X′,Y′). Denn X′=(aX−Y)/(bn), Y′=aX′−bX für m=a+bθ. Jede spurfreie D-Matrix mit d²=1/n kommt genau so vor: die Formel hat b≠0 und ist injektiv; umgekehrt kann der Eintrag −1/(bn) nicht null sein, weil sonst D einen F_p-Eigenwert hätte. Die invarianten Umnormierungen des Einzelnachbartests verändern die Schlussgültigkeit nicht: Man kann jede DD-Auswahl mit μ Nichtquadrat in diese Koordinaten einsetzen (n=μ⁻¹).

DD ist gleichwertig dazu, dass für jedes u≠0 keine drei L_m(u) durch einen Punkt gehen. Also ist

```
K(u) = { [m:c_m(u):1] : m∈M } ∪ { V∞=[0:1:0] }
```

ein Bogen in der dualen PG(2,q). V∞ liegt nicht auf einer Geraden durch zwei verschiedene m. Die Baer-Teil­ebenen Π₀=PG(2,p) und Π₁=diag(1,θ,1)Π₀ haben genau die hier benötigten Inzidenzen. Eine nichtvertikale Gerade von Π₀ hat die Form c=Y−mX mit X,Y∈F_p. Zwei K-Punkte darauf würden u(A_m−A_j)=0 ergeben. Für Π₁ sind die nichtvertikalen Geraden c=θ(Y′−mX′); hier wäre u(B_m−B_j)=0. Beide sind ausgeschlossen. Die vertikalen Geraden der beiden Teil­ebenen und die Ferngerade enthalten V∞, aber keinen weiteren K-Punkt, da die m nicht in F_p liegen. Also:

**(ZB)** Keine Gerade einer der beiden Baer-Teil­ebenen ist Sekante von K(u). K(u)∩Π_j={V∞}. Dies gilt für *jede* DD-Auswahl, ohne Vervollständigung von A oder B, geschweige denn Regularität. Sei h=p²−p−|M|, im interessierenden Rand h≤2. Dann |K|=q−p+1−h.

Jeder Punkt außerhalb einer Baer-Teil­ebene liegt auf genau einer ihrer Geraden; jeder Punkt darin auf p+1. Ersteres folgt durch Zählung oder direkt daraus, dass die Real- und Imaginärteile der Punktkoordinaten einen eindeutigen reellen 2-Raum aufspannen. Nach (ZB) sind deshalb genau

```
|K|+p = q+1−h
```

Baer-Geraden Tangenten an K. In der dualen Ebene ist das eine Menge von q+1−h Tangentenpunkten in *jeder* der beiden dualen Baer-Teil­ebenen. Die Rechnung ist entscheidend: Die beiden Achsen geben nicht zwei isolierte Tangenten, sondern zwei ganze fast volle Baer-Gitter in der Tangentenmenge.

### 1.2 Kegelschnitt-Ausschluss ohne Rang 1 (hergeleitet)

Angenommen K⊆C, C ein nichtausgearteter Kegelschnitt; er enthält V∞. In Koordinaten (m,c,z) lautet seine Gleichung

```
c(αm+βz) + Q(m,z)=0.
```

Der c²-Term fehlt wegen V∞. Beide angezeigten Teile sind ungleich null, sonst wäre C ausgeartet. C kann nicht zugleich über den F_p-Koordinaten beider Teil­ebenen Π₀, Π₁ definiert sein: Bei c→θc multipliziert sich nur die erste Gruppe von Koeffizienten mit θ. Beide Koeffizientengruppen sind nichtnullig; eine gemeinsame Skalierung, die die beiden Gruppen gleichzeitig ins Grundfeld bringt, würde θ∈F_p erzwingen. Für wenigstens eine Π ist C daher nicht über F_p definiert (nach der zu Π gehörenden Koordinatenwahl).

Für diese Π gelten |C∩Π|≤4 und höchstens vier Tangenten von C sind Geraden von Π. Denn ein nicht über F_p definierter Kegelschnitt und sein Frobeniuskonjugierter sind verschieden und haben nach Bézout höchstens vier gemeinsame Punkte; das Argument gilt auch für den dualen Kegelschnitt. Die grundlegende 4-Schranke ist klassische Literatur, etwa Jungnickel, *Divisible semiplanes, arcs, and relative difference sets*, Can. J. Math. 39 (1987), [DOI](https://doi.org/10.4153/CJM-1987-051-1), Proposition 7.1 (Original gelesen). Neu ist hier der Einsatz beider markierten Teil­ebenen, nicht der 4-Punkte-Satz.

Schreibe r=|(C\K)∩Π|≤3, da V∞∈K∩Π. Zähle die Inzidenzen von C mit allen Geraden der Teil­ebene. Bei S Sekanten und T Tangenten von C gilt exakt

```
2S+T = (q+1) + p(r+1),    T≤4.
```

Andererseits muss jede dieser S Sekanten mindestens einen ausgelassenen C-Punkt enthalten, weil K keine enthält. Es fehlen p+h Punkte. Ein fehlender äußerer Punkt zerstört höchstens eine Baer-Sekante, ein fehlender innerer höchstens p+1. Also S≤p+h+pr. Zusammen folgt

```
0 ≥ q−p−3−2h−pr ≥ p²−4p−3−2h .
```

Für p≥7 und h≤2 ist die letzte Zahl positiv (bei p=7 selbst für h=2: 14). Widerspruch. □

Das Argument verwendet kein Rang-1, keine Kegelschnitt-Pole oder spezielle Form der Familie c_m(·). Jede *einzelne* Bogenscheibe eines möglichen DD-Zeugen muss also nichtkonisch sein. Für p=5 trägt es im dd-Rand h=0 ebenfalls; die weitergehende Aussage wird hier nicht beansprucht (Ordnung 25 ist bereits durch andere Ergebnisse erledigt).

### 1.3 Zyklischer Kestenband-Ausschluss über den Norm-Kegelschnitt (hergeleitet)

Dies ist der zweite, stärkere Bogenfilter. Die gewöhnlichen großen nichtkonischen Beispielbögen vom Typ Kestenband kommen ebenfalls nicht in Frage. Ich verwende ausdrücklich nur die **zyklische Familie** (projektive Bilder eingeschlossen), nicht eine unbelegte Klassifikation aller großen Bögen als Kestenband. Die Identifikation des zyklischen Orbits mit der Kestenband-Familie steht z.B. in Cossidente/Korchmáros, *The geometric description of a cyclic … arc*, [Originalreferat](https://www.sciencedirect.com/science/article/pii/S0378375800003062). Den notwendigen algebraischen Teil führe ich selbst aus.

Schreibe E=F_{p^6}, F=F_{p²}, L=F_{p³}. Konjugation über L sei x̄=x^{p³}; N(x)=x x̄∈L. PG(2,F) besteht aus den F-Geraden von E. Der zyklische Bogen ist

```
𝒦 = {[x]_F : N(x)∈F_p*}.
```

Die Norm ist surjektiv, F* geht unter N auf F_p*; die Anzahl der Projektivpunkte ist (p³+1)/(p+1)=p²−p+1. Das ist die Untergruppenbahn der zyklischen Gruppe E*/F*. Drei verschiedene solche Punkte können nicht kollinear sein: Nach Division durch einen Repräsentanten x würde die dritte Richtung die Form [1+t w] mit t∈F*, w=y/x∉F haben. Da N(w), N(1+tw), N(1), N(t)∈F_p gilt auch tw+overline(tw)∈F_p. Somit erfüllt tw ein quadratisches Polynom über F_p und liegt in F. Widerspruch. Dies zeigt die Bogeneigenschaft direkt.

**Alle Tangenten als Norm-Kegelschnitt.** Sei V={b∈L : Tr_{L/F_p} b=0}, dim V=2. Für b∈V\{0} ist

```
H_b(x,z) = Tr_{E/F}(b x̄ z)
```

eine nichtausgeartete hermitesche Form in Dimension 3 über F. Nichtausgeartetheit folgt aus der nichtausgearteten Spurpaarung, und H_b(x,x)=Tr_{L/F_p}(bN(x))=0 für x∈𝒦. Die Gerade H_b(x,z)=0 ist eine Tangente an 𝒦 in x: Ein zweiter Bogenpunkt z darauf wäre mit x ein zweidimensionaler totalisotroper Raum, was dim U+dim U^⊥=3 widerspricht. Die p+1 Richtungen [b]_{F_p} liefern verschiedene Geraden (L∩F=F_p); ein Bogen der Größe q−p+1 hat genau p+1 Tangenten durch jeden Punkt. Folglich sind dies sämtliche Tangenten.

Unter der Spurkoordinatisierung der dualen Ebene hat eine Tangente den Koeffizienten [a]_F=[b x̄]_F. Damit gilt

```
[N(a)]_{F_p} ∈ C_V = {[b²]_{F_p} : 0≠b∈V} ⊂ PG(L)=PG(2,p).       (NK)
```

C_V ist ein nichtausgearteter Kegelschnitt: Bei Basis b,c von V sind b²,bc,c² linear unabhängig, denn c/b∉F_p hat Grad 3. Quadrieren ist also die Veronese-Parametrisierung von PG(1,p), gefolgt von einem invertierbaren linearen Koordinatenwechsel (p ungerade). Die Umkehrung in (NK) gilt ebenfalls: normgleiche Klassen modulo F_p* unterscheiden sich projektiv um ein Mitglied der zyklischen Untergruppe; für die Schranke genügt die notwendige Richtung.

**Lemma N4.** Jede Baer-Teil­ebene im dualen PG(2,F) enthält höchstens 4p+1 Tangenten an 𝒦.

Beweis. Eine Baer-Teil­ebene hat einen F_p-Raum W der Dimension 3 als Koordinatenmodell, dessen Basis F-linear unabhängig ist (eine Projektivität transformiert die Standard-Teil­ebene). Die Normkoordinaten N:W→L sind quadratische Formen über F_p. Die Kegelschnittgleichung von C_V ergibt daher eine homogene quartische Form G auf W. Entscheidend ist, dass G nicht identisch null sein kann.

Nach Erweiterung auf einen algebraisch abgeschlossenen Körper zerfällt E in die sechs Einbettungskomponenten; die drei Normkoordinaten sind, bis auf invertierbaren Zielkoordinatenwechsel, Produkte

```
N_i = ℓ_i m_i, i=1,2,3,
```

wobei ℓ₁,ℓ₂,ℓ₃ und m₁,m₂,m₃ jeweils linear unabhängig sind. Das folgt aus der F-Basis von W: Die Einbettungsmatrix über jeder der beiden Einbettungen von F nach dem Abschluss ist invertierbar (Separabilität). Die drei N_i haben keinen gemeinsamen nichtkonstanten Faktor: Eine Linearform könnte in höchstens einem ℓ_i und höchstens einem m_j als Faktor vorkommen, also nicht in allen drei Produkten. Insbesondere können sie nicht alle proportional sein.

Wäre G identisch null, könnte man den nichtausgearteten Zielkegelschnitt in die Form Q₀Q₂=Q₁² überführen, Q_i linear invertierbare Kombinationen der N_i. Die Q_i haben weiter ggT 1. Keine Q₀ oder Q₂ kann null sein (sonst auch Q₁ null und alle N_i proportional). Ein gemeinsamer irreduzibler Faktor von Q₀,Q₂ teilte Q₁ und widerspräche ggT 1. Im faktoriellen Polynomring sind Q₀,Q₂ daher Quadrate von Linearformen s,t bis auf Konstanten, Q₁ ist ein Vielfaches von st. Somit lägen alle N_i in Sym²⟨s,t⟩. Jeder Linearfaktor einer nichtnulligen binären homogenen Quadrik liegt aber selbst in ⟨s,t⟩ (Faktorisierung über dem algebraischen Abschluss). Das widerspricht der Unabhängigkeit der drei ℓ_i. Folglich G≠0.

Eine nichtverschwindende Quartik über F_p hat für p≥5 höchstens 4p+1 projektive F_p-Nullstellen: Enthält sie eine F_p-Gerade als Faktor, verbleibt auf dem affinen Komplement eine Form von Grad ≤3, deren Nullstellenzahl ≤3p durch das elementare polynomielle Zähllemma; hinzu kommen p+1. Enthält sie keine F_p-Gerade als Faktor, wähle eine Nullstelle und zähle auf den p+1 Geraden durch sie höchstens drei weitere Nullstellen pro Gerade, also ≤1+3(p+1)≤4p+1. Gibt es keine Nullstelle, ist die Schranke trivial. Das beweist N4. □

**Folgerung.** Wäre K(u) Teil eines beliebigen projektiven Bildes von 𝒦, so fehlten höchstens h≤2 Punkte. Bei einer Baer-Teil­ebene Π kann jede Tangente an K, die keine Tangente an 𝒦 ist, nur eine Sekante durch einen der ausgelassenen Punkte gewesen sein. Pro ausgelassenem Punkt liegen höchstens p+1 solcher Geraden in Π. Nach N4 wären dort daher höchstens 4p+1+h(p+1) Tangenten an K vorhanden. Nach (ZB) sind es aber q+1−h. Bei p≥7,h≤2:

```
q+1−h − [4p+1+h(p+1)] = p²−4p−h(p+2) > 0
```

(selbst p=7,h=2: 3). Widerspruch. Für diesen zweiten Schluss genügt schon eine der zwei Baer-Teil­ebenen; er ist von Kegelschnitt-Ausschluss, Rang 1 und der Art des Nachbarspreads unabhängig. □

**Rechnung.** `arc_probe.py` konstruiert E mit einer primitiv geprüften Feldgeneratorklasse, zählt sämtliche Linieninzidenzen des zyklischen Bogens direkt mittels Tr_{E/F}, und vergleicht seine vollständige Tangentenliste mit der Spur-Büschel- und Norm-Kegelschnitt-Beschreibung. p=5: 21 Punkte, 315/126/210 Geraden mit 0/1/2 Treffern. p=7: 43 Punkte, 1204/344/903; alle 344 Tangenten stimmen. Bei 80 Baer-Schnitten in Ordnung 49 liegen 2 bis 13 Tangenten in der Teil­ebene, gegenüber der allgemeinen Schranke 29. Dazu je 20 exakt gezählte Kegelschnitte in p=5,7 mit 2S+T-Identität. Das sind Kontrollen, keine numerische Herleitung der allgemeinen Sätze.

### 1.4 Hermitescher Rangpreis: eine konkrete testbare Folgerung (hergeleitet)

**Satz HR.** Ein Bogen K⊆PG(2,F) von mehr als 2(p+1) Punkten, der auf zwei F_p-linear unabhängigen hermiteschen Formen liegt, ist Teil eines projektiven Bildes von 𝒦.

Beweis. Die zwei Formen erzeugen ein F_p-Büschel. Eine nichtnullige entartete hermitesche Form in Dimension drei hat Rang eins oder zwei. Nach hermitescher Diagonalisierung besteht ihre Nullmenge aus einer Geraden bzw. aus p+1 Geraden durch den Radikalpunkt (in Rang zwei löst man die Normgleichung eines Quotienten). Ein Bogen schneidet jede Gerade in höchstens zwei Punkten. Die Größenannahme erzwingt deshalb, dass **jede** nichtnullige Form des Büschels nichtausgeartet ist. Wähle die beiden hermiteschen Matrizen H₀,H₁ und setze T=H₀⁻¹H₁ (Spaltenkonvention). T ist selbstadjungiert bezüglich H₀. Sein charakteristisches Polynom hat Koeffizienten in F_p, weil T zu seiner adjungiert-konjugiert-transponierten Matrix ähnlich ist. Es besitzt keine Nullstelle in F_p (sonst wäre H₁−λH₀ singulär), und ist daher als kubisches Polynom irreduzibel. Auch über F=F_{p²} bleibt es irreduzibel, da eine kubische Erweiterung und eine quadratische Erweiterung linear disjunkt sind.

Damit ist F[T] ein Körper E=F_{p^6}, und der dreidimensionale F-Raum identifiziert sich mit dem eindimensionalen E-Raum. Die Adjunktion auf E fixiert T und schränkt sich auf F als Konjugation ein; somit ist sie gerade x↦x^{p³}, mit Fixkörper L=F_p[T]. Für die erste Form folgt H₀(x,z)=H₀(1,x̄ z). Jede F-lineare Funktion auf E ist wegen der nichtausgearteten Spurpaarung Tr_{E/F}(b·); die hermitesche Symmetrie zwingt b∈L*. Die zweite Form hat entsprechend Koeffizient bα mit α der zu T gehörenden Erzeuger von L/F_p. Ihre gemeinsamen Nullpunkte erfüllen Tr_{L/F_p}(bN(x))=Tr_{L/F_p}(bαN(x))=0. Das sind zwei unabhängige F_p-Linearbedingungen auf den dreidimensionalen Normraum L. Daher N(x)∈F_p a für ein festes a∈L*. Durch eine Skalierung x↦v x mit N(v)=a⁻¹ wird genau die oben behandelte zyklische Normbedingung erhalten. □

Für die DD-Scheiben ist |K|≥p²−p−1>2(p+1) bei p≥7. Nach §1.3 kann daher nicht einmal ein zweidimensionaler Raum hermitescher Gleichungen existieren. Entsprechend muss die F_p-lineare Auswertungsmatrix der neun hermiteschen Koeffizienten auf K Rang ≥8 haben. Konkret: bei [m:c_m(u):1] sind die drei Diagonalen Norm(m), Norm(c_m(u)), 1; dazu je zwei F_p-Koordinaten der Paarprodukte m·overline(c_m(u)), m und c_m(u) (Spurkonvention; die zugehörigen Koeffizientenräume sind über F_p nichtausgeartet gepaart). Bei V∞ ist nur Norm der zweiten Koordinate eins. Der neunspaltige Rangtest ist ein **neues notwendiges Werkzeug** für jeden der p+1 Parameter u. Er setzt keinen Rang 1 voraus und kann in einem späteren Bildraumtest billig exakt gerechnet werden. Nicht gezeigt ist, dass Hall-H und DD für irgendeinen u diesen Rang unter 8 drücken. Rang 8 und Rang 9 bleiben die genauen algebraischen Alternativen.

## 2. Allgemeiner Regulusabstand: vom einzelnen Wechsel zur gewichteten Überdeckung

### 2.1 Struktursatz (hergeleitet)

Seien S₀ eine reguläre Spreizung von PG(3,p), S eine beliebige Spreizung, δ=|S₀\S|=|S\S₀|. Schreibe S₀ als Feldreduktion von PG(1,p²). Jede neue Linie ℓ∈S\S₀ trifft genau p+1 verschiedene S₀-Linien, nämlich einen Regulus R_ℓ: Die beiden F_p-Basisvektoren von ℓ sind F-linear unabhängig, so dass ihre F_p-Projektivrichtungen eine Baer-Teilgerade in PG(1,F) bilden. Alle R_ℓ liegen in U=S₀\S. Jede ℓ gehört zum Gegenregulus von R_ℓ. Verschiedene Reguli in S₀ haben höchstens zwei Linien gemeinsam.

Gruppiere sämtliche neuen Linien nach R. Sei n_R ihre jeweilige Zahl, 1≤n_R≤p+1. Für jede fehlende alte Linie L∈U gilt

```
Σ_{R∋L} n_R = p+1.                                     (W)
```

Denn die p+1 Punkte von L müssen durch genau je eine neue Linie bedeckt sein, und jede dieser neuen Linien trifft L in genau einem Punkt. Hat ein Regulus R einen privaten Punkt L (keine andere aktive R-Menge enthält L), dann n_R=p+1. Er wird vollständig durch seinen Gegenregulus ersetzt, und nach (W) ist er disjunkt zu jedem anderen aktiven Regulus. Entferne sämtliche solchen vollständigen Wechsel. Im verbleibenden **gemischten Kern** gehört jeder alte Träger L zu mindestens zwei aktiven Reguli, und jedes Gewicht n_R liegt strikt zwischen 0 und p+1.

Sei p=2s−1 ungerade. Jeder Regulus des Kerns hat 2s Punkte, jeder andere trifft ihn in höchstens zwei. Also benötigt ein nichtleerer Kern wenigstens s+1 aktive Reguli. Wähle irgendeine Teilfamilie aus s+1. Ihre Vereinigungsgröße ist mindestens (Bonferroni)

```
(s+1)(p+1)−2·binom(s+1,2) = s(s+1)=(p+1)(p+3)/4 .       (A)
```

**Satz Abstand+:** Ist δ<s(s+1), dann entsteht S aus S₀ durch Ersetzen einer Menge *paarweise disjunkter* Reguli durch ihre Gegenreguli. Insbesondere ist δ ein Vielfaches von p+1. Bei δ=s(s+1) ist S entweder weiterhin eine reine Wechselspreizung oder der nichtleere Kern besteht aus genau s+1 Reguli mit je zwei gemeinsamen alten Linien pro Paar, ohne Dreifachüberdeckung, und n_R=s für alle. Denn Gleichheit zwingt Gleichheit in sämtlichen Paarabzügen und schließt jede Dreifachüberdeckung aus; jeder Punkt liegt dann genau zweimal in der gewählten Teilfamilie. Ein weiterer Regulus müsste seine 2s Punkte jeweils in zwei dieser Kreise haben, also 4s Inzidenzen, hat aber höchstens 2(s+1), unmöglich. Keine zusätzliche volle Wechselkomponente passt ins Budget. (W) ergibt n_R+n_{R′}=2s auf jedem Paar, also n_R=s. □

Der Gleichheitsfall ist die klassische **Bruen-Kette**, keine neue Konstruktion. Zur Terminologie: Baker–Ebert, *Nests of size q−1 and another family of translation planes*, [DOI](https://doi.org/10.1112/jlms/s2-38.2.341) (Referat gelesen); Dover, *Nests and nest accessories*, [arXiv:2610.05514](https://arxiv.org/abs/2610.05514), Oktober 2026, §§2–5 (Original gelesen) behandelt Bruen-Ketten, Nester und disjunkte Wechselkomplexe. Dover zählt bei p=7 insgesamt 80 verbundene Nester (55 hemi-ersetzbar) und 69 Komplexklassen. Er gibt die [Daten auf Zenodo](https://doi.org/10.5281/zenodo.22928770) frei. Das ist die für dieses Projekt relevante frische Quelle. Die gewichtete Bedingung (W) ist bewusst allgemeiner als eine Nestbedingung (= jeder Punkt zweimal); die Rechnung unten enthält auch echte gewichtete Mischkerne mit drei- und vierfacher Kreisüberdeckung. Keine Priorität des Abstandssatzes beansprucht, seine Herleitung ist eigenständig.

**Weitere Schranke für den gemischten Kern.** Sei dessen Trägergröße δ′ und r die Zahl aktiver Reguli, t_L die Überdeckungszahl. Σt_L=r(p+1), Σt_L(t_L−1)≤2r(r−1). Aus Cauchy folgt

```
δ′ ≥ r(p+1)² / (2r+p−1).                               (A+)
```

Bei p=7 also δ′≥32r/(r+3). Bei δ′≤28 folgt r≤21; bei ≤27 folgt r≤16. Wären alle Paarschnitte höchstens eins, ergäbe sich stattdessen δ′≥r(p+1)²/(r+p); ohne private Punkte wäre zugleich r≥p+2. Für p=7 ergibt das δ′≥36, also unmöglich im Nahbereich. Damit kann man *stets* zwei aktive Kreise mit Schnitten der Größe zwei normieren, wenn man δ′≤28 untersucht.

### 2.2 Phasen und Fourier (hergeleitet)

Die p+1 Gegenreguluslinien einer Baer-Teilgeraden R=PG(1,p) unter einem F-linearen Koordinatenwechsel lassen sich durch α∈F*/F_p* (zyklische Gruppe G der Ordnung p+1) indexieren. Zu jedem L∈R gibt es einen festen Versatz s_R(L)∈G: Die Gegenreguluslinie mit Phase t belegt auf L genau den projektiven Punkt mit Phase t+s_R(L). Das folgt, indem man jeden regulären Träger L durch (1,m) bzw. (0,1) repräsentiert und einen F_p-Vertreter des Schnittvektors der Phase-null-Linie damit vergleicht.

Wähle für jeden aktiven Regulus R eine nichtleere Teilmenge X_R⊆G, im gemischten Kern eine echte Teilmenge. Die **exakte** Überdeckungsbedingung lautet an jedem L∈U und jedem k∈G:

```
Σ_{R∋L} 1_{X_R}(k−s_R(L))=1.                            (PH)
```

(PH) ist notwendig und hinreichend: Jeder Projektivpunkt auf den entfernten regulären Linien wird exakt einmal belegt; alle behaltenen Linien sind disjunkt zu den neuen. Somit ist kein zusätzliches Paar-Spreizargument versteckt. In der Rechnung werden dennoch alle 400 Punkte bzw. alle Matrixdifferenzen nach der Rekonstruktion separat geprüft.

Für einen nichttrivialen komplexen Charakter χ von G transformiere (PH) diskret. Mit f_R=1_{X_R} erhält man

```
Mχ · ( f̂_R(χ) )_R =0,       (Mχ)_{L,R}=χ(s_R(L)) wenn L∈R, sonst 0.  (F)
```

Die Nullfrequenz ist (W). Ist Mχ für sämtliche nichttrivialen Charaktere vollspaltigen Ranges, dann sind alle f_R konstant; ein echter Mischkern ist damit ausgeschlossen. Das gilt allgemein, unabhängig von p. Für p=7 genügt je ein Charakter der Ordnung 2,4,8: alle primitiven Charaktere derselben Ordnung sind algebraisch konjugiert. Zur Rangzertifizierung genügen Reduktionen modulo 17 mit ζ=16,4,2. Jedes nichtverschwindende volle Minor nach Reduktion stammt von einem nichtverschwindenden algebraisch-ganzzahligen Minor; ein niedriger Rang in F₁₇ ist nur ein **nicht entschiedener** Fall, kein Beleg für einen komplexen Kern.

Ist höchstens *eine* Ordnung d∈{2,4,8} übrig, dann hat jede f_R nur ihre Konstante und primitive d-Frequenzen. Sie ist d-periodisch und erfüllt f_R(k)+f_R(k+d/2)=2·mean f_R. Wegen ihrer binären Werte und Nichtkonstanz muss der Mittelwert genau 1/2 sein. (W) erzwingt dann t_L=2 an jedem L, so dass nur ein gewöhnliches Nest möglich ist. Andernfalls fällt der Träger sofort. Für allgemein zyklische Gruppen ist der Rangfilter (F) ebenso gültig; bei einer einzigen verbleibenden Primzahlpotenzordnung d=ℓ^j ergibt Summation über die ℓ Verschiebungen um d/ℓ analog ℓ·mean f_R ganzzahlig.

**Nachgerechnet:** Von 65.531 Trägern für p=7 δ′≤28 eliminiert `fourier.cpp` exakt 62.040 schon als notwendiger Rangfilter (34.858 ohne Zeichenordnung, 27.182 mit nur einer Ordnung aber ohne Neststruktur). Die übrigen 3.491 werden nicht als zulässig behauptet. Die vollständige Phasenauswahl (§3) entscheidet alle Träger unabhängig von diesem Vorfilter. Dies ist ein effizienter geometrischer Vorfilter, aber **kein DD-Filter für beliebige weit entfernte Spreizungen**.

## 3. Ordnung 49: vollständige lokale Klassifikation des regulären Nahbereichs

### 3.1 Vollständigkeitsargument, nicht der DD-Katalogbaum

Der kleine Suchraum besteht aus den 350 Baer-Teilgeraden von PG(1,49). `circles.py` erzeugt sie aus allen 19.600 Dreiern der 50 Punkte; ein eindeutiger Kreis durch jeden Dreier. Dazu speichert es die exakten acht Phasenversätze. Wiederholte Erzeugung eines Kreises muss dieselben Versätze modulo gemeinsamer Translation liefern (wird überprüft). F_49=F_7(θ), θ²=3; Kodierung a+7b, Generator g=8. Die acht Phasen sind Exponenten modulo 8; die Multiplikatoren aus F_7* ändern die Phase nicht.

Für einen **nichtleeren** Mischkern von Größe ≤D (D=27 oder 28) ist nach (A+) ein Paar mit Paarschnitt zwei vorhanden. Unter PGL₂(F_49) wird der erste Kreis zur Standard-Baer-Teilgeraden, die zwei Schnittpunkte darf man mittels PGL₂(F_7) zu 0 und Unendlich machen. Der zweite Kreis ist damit einer der sieben anderen Kreise durch 0,∞; es gibt keine weitere Normierungsannahme. `support.cpp` beginnt in allen sieben Lagen und hält die bisherige Vereinigungsmaske sowie für jeden der 50 Punkte seine Häufigkeit fest. Es benutzt nur folgende Ausschlussregeln:

* Die Vereinigung darf nie mehr als D Punkte haben; die Zahl r aktiver Kreise höchstens ⌊3D/(32−D)⌋ (aus A+).
* Jeder bislang einfach bedeckte Punkt muss noch von mindestens einem weiteren aktiven Kreis getroffen werden. Wähle einen solchen Punkt mit kleinstem Kandidatenpool, verzweige über alle zulässigen weiteren Kreise durch ihn. Sind es w private Punkte bei n bisherigen Kreisen, ist w≤2n(r_max−n) notwendig, denn jeder neue Kreis trifft jeden alten in höchstens zwei Punkten.
* Gibt es keinen privaten Punkt mehr, wird der Träger registriert **und trotzdem weiter über jeden noch zulässigen Kreis verzweigt**. Ohne diesen Schritt wäre die Suche unvollständig (weitere Kreise können innerhalb der bisherigen Vereinigung liegen). Nur das gesamte sortierte Kreisregister ist der Deduplikationsschlüssel, niemals eine einzelne Vereinigungsmaske. Die Suche hat kein Knotenlimit.

Damit ist jeder gemischte Kern bis auf die erlaubte Feldprojektivität vertreten: Aus jedem fortsetzbaren Präfix führt mindestens ein Zweig in einem festen tatsächlichen Zielträger weiter, und kein notwendiger Schnitt löscht es. Insbesondere zählt die Suche alle gewichteten Überdeckungen mit ≥2 Kreisen pro Punkt, nicht nur Nester.

`build.py` löst anschließend (PH) als exaktes Überdeckungsproblem: Ein Kandidat (R,t) belegt acht Positionen (L,k); jede Position muss genau einmal gewählt werden. Branching über alle Kandidaten für die noch unbedeckte Position mit kleinster Zahl von Kandidaten, Löschen genau der kollidierenden Kandidaten. Jeder aktive Kreis muss mindestens eine Phase beitragen. Der allgemeine Fourierfilter wird *nicht* zur Vollständigkeitsvoraussetzung gemacht: Alle Träger werden im exakten Überdeckungstest gerechnet, und gesondert wird geprüft, dass jede positive Zeile den Fourierfilter besteht. Die gemeinsame zyklische Verschiebung aller Phasen entspricht der Skalarkollineation in F², sie wird erst nach der Lösung modulo einem globalen Shift normalisiert. Diese Symmetrie verändert keine Ebene.

Bei D≤27 kann es entweder ausschließlich vollständige disjunkte Reguluswechsel geben oder einen Mischkern (minimale Mischgröße 20 + ein voller Wechsel 8 = 28). Bei D=28 kommt genau die Möglichkeit hinzu, einen vollen Regulus disjunkt zu einem Kern mit δ′=20 einzusetzen; sämtliche disjunkten Kreise werden dafür getestet. Mehr als drei vollständige Wechsel passen in beiden Fällen nicht ins Budget. Null und ein vollständiger Wechsel sind regulär/Hall. Bei zwei oder drei vollständigen Wechseln normieren wir die ersten zwei disjunkten Kreise zu F-Normkreisen mit Radien 1 und a∈F_7*\{1}, und zählen im Dreierfall jeden weiteren disjunkten Kreis.

Warum diese Normierung vollständig ist (hergeleitet): Ein Baer-Kreis ist die Nullmenge einer nichtausgearteten hermiteschen Form U in zwei F-Koordinaten (Standardkreis durch ∞ und 0 ist durch Imaginärteil von x̄y=0 definiert, Feldprojektivitäten transportieren ihn). Für zwei disjunkte Kreise mit Matrizen U,V ist T=U⁻¹V selbstadjungiert. Das charakteristische Polynom liegt in F_p. Hätte T nichtreelle Eigenwerte λ,λ̄, wäre ein Eigenvektor zu λ isotrop für U, also auch für V, im Widerspruch zur Disjunktheit. Bei doppeltem Eigenwert wäre T entweder skalar (gleicher Kreis) oder ein nichttrivialer Jordanblock; dann ist ein Eigenvektor v=(T−λI)w ebenfalls U-isotrop und V-isotrop. Somit hat T zwei verschiedene Eigenwerte in F_p. Die beiden Eigenrichtungen sind U-orthogonal und nichtisotrop; sie diagonalisieren beide Formen. Ihre Nullgleichungen sind jetzt Normkreise mit verschiedenen Radien in F_p*. Eine weitere F-Skalierung setzt den ersten Radius auf 1. Dies gilt für beliebiges ungerades p.

### 3.2 Registerbilanz und konkret identifizierte Ebenen

| δ′-Grenze | geschlossene Träger (ohne private Punkte) | Träger mit Phasenlösung | Phasenmodelle nach gemeinsamer Skalierung | verschiedene normalisierte Graphsätze des Mischkerns |
|---|---:|---:|---:|---:|
| 27 | 10.265 | 151 | 151 | 151 |
| 28 | 65.531 | 883 | 883 | 865 |

Die zugelassenen Mischkernmuster bei D=28 sind:

| δ′ | r | Zahl normalisierter Träger | Überdeckungen pro Punkt | Zahl der Phasen je Kreis |
|---:|---:|---:|---|---|
|20|5|14|20×2|5×4|
|24|6|114|24×2|6×4|
|26|7|7|24×2, 2×4|4×2, 3×6|
|26|8|16|14×2, 12×3|4×2, 3×4, 1×6|
|28|7|618|28×2|7×4|
|28|10|114|4×2, 24×3|6×2, 4×4|

**Bemerkenswert:** δ=21,22,23,25,27 kommen überhaupt nicht vor. Die gewichteten Fälle δ′=26 und ein Zweig bei δ′=28 sind keine Nester, weil die Überdeckungszahl nicht konstant zwei ist. Gerade deshalb reicht es nicht, eine Literaturdatenbank nur für klassische Nester als vollständigen Nahabstandskatalog zu benutzen. Durch (PH) werden alle diese Fälle tatsächlich zu Spreizungen; wir prüfen für jede rekonstruierte Menge die vollständige Partition der 400 Projektivpunkte in 50 Linien. Die Phasenlösung (85,170,…) ist im Bruen-Rand durch unabhängige Halbregulusauswahl bestätigt, nicht vorausgesetzt.

Reine Zwei-/Dreierwechsel ergeben 77 verschiedene normalisierte Graphsätze. Gemischter Kern plus voller Wechsel bei δ=28 ergibt 240. In Summe: 1.182 Graphsätze (bis auf einfache Normierungen, keine behauptete Anzahl von Isomorphietypen). Alle sind explizite Graphsätze, keine Rekonstruktion aus Prosa. `match.cpp` verwendet das schon in der Katalogarbeit gelieferte Kanonisierungsmittel: Regulus-/Conway–Charnes-Invarianten als Vorfilter; danach **exakter GL₄(F₇)-Äquivalenzzeuge** durch Auswahl dreier Bildkomponenten und Konjugation in PGL₂(F₇). Die konkrete Katalogzeile und der Zeuge werden ausgegeben. Ein Invariantengleichstand allein wird nie als Äquivalenz verbucht. Im ZIP genügen die 28 tatsächlich möglichen Katalogzeilen; es ist keine erneute Durchrechnung der anderen 1.319 Ebenen nötig. Vollständigkeit des lokalen Registers wird durch die oben angegebene Konstruktion erreicht, nicht durch die Vollständigkeit der Katalogdatei.

| Bereich | Alle möglichen Typen (Royle, zusätzlich stets regulär 973 und Hall 972) |
|---|---|
| δ≤27 (228 Graphsätze) | 934, 935, 949, 950, 951, 952, 953, 954, 956, 962, 963, 965, 966, 968, 969, 970, 971 |
| δ≤28 (1.182 Graphsätze) | 885, 896, 897, 919, 920, 925, 926, 931, 934, 935, 949, 950, 951, 952, 953, 954, 955, 956, 962, 963, 965, 966, 968, 969, 970, 971 |

Die alten neun DD-Typen sind nach `KATALOG_SPREIZUNGEN_49_DOT.md` die Royle-Nummern 950, 954, 965, 967, 969, 970, 971, 972, 973. Alle übrigen Typen aus der ersten Zeile stehen in Nr. 425 §3.2. Daher folgt, relativ zu diesen gegengelesenen Typausschlüssen, für einen noch möglichen DD-Nachbarn S unmittelbar

```
|S ∩ S₀| ≤ 50−28 = 22 für jede reguläre Spreizung S₀.    (AB27)
```

Für den nächsten Rand δ=28 verbleiben gegenüber den übernommenen Ausschlüssen genau die vier Typen 885, 896, 920, 925. Diese vier wurden gezielt gewählt, nicht nach der kleinsten Markierungsklassenzahl, sondern weil sie den nächsten geometrischen Abstandsrand erschöpfen. Damit werden insgesamt nur 1.366 Markierungsklassen neu bearbeitet; der Restkatalog darf unverändert liegen bleiben.

### 3.3 Gezielter Einzelnachbartest der vier Randtypen

| Royle-Typ | Markierungsklassen | Knoten Ziel 41 | positive Klassen |
|---|---:|---:|---:|
|885|296|1.038.058.624|0|
|896|516|1.786.610.740|0|
|920|264|919.111.392|0|
|925|290|1.010.475.570|0|
|Summe|1.366|4.754.256.326|0|

Verwendung des gegengelesenen Markierungs- und DD-Entscheiders (`marken2.c`, `z41f.c`, `z41f.h` sowie `common.h`, `ddmax.h`) aus Nr. 421/425 in einer separaten Kopie. Die Originalprogramme werden ausdrücklich als übernommen gekennzeichnet, nicht als neue unabhängige Beweisidee. Alle 2.450 geordneten Marken eines Typs werden durch exakte Normalformen zusammengefasst. Ziel 41, SYM=1 wie im gegengelesenen Vorzeichenlemma. Der zusätzliche unabhängige Entscheider `dd_independent.cpp` überprüft jeweils die Ausgangsmarkierung (∞,0), ohne diese Vorzeichensymmetrie und mit anderer Bindungsreihenfolge und erzwungenen Auslassungen; alle Singularitätsmasken werden über Zeilenauswertungen und unabhängig über Determinanten geprüft; je 9.314 6×6-Blockrang- und Vorzeichentests. Die vier Stichproben sind vollständig negativ, nicht bloß eine Heuristik. Je Typ genau eine solche unabhängige Klassenrechnung; die anderen Klassen benutzen den übernommenen, früher gegengelesenen Entscheider. Damit fallen relativ zu den übernommenen Eingängen sämtliche vier neuen Typen; Gesamtstand 197/1347 Typen, 1150 nicht entschieden. Für jeden noch möglichen Nachbarn bei p=7 und dd/dh gilt jetzt |S∩S₀|≤50−29=21 für jede reguläre Spreizung S₀. Ist H eine beliebige Hall-Spreizung, so unterscheidet sie sich von ihrer regulären Ausgangsspreizung in acht Linien, also |S∩H|≤21+8=29. Unter den mindestens 41 markierten A- bzw. B-Komponenten können folglich höchstens 21 auf einem regulären Träger liegen, mindestens 20 liegen außerhalb. Das ist eine starke Schranke in der entgegengesetzten Richtung zur erhofften Nahestruktur. Kein Katalog-Volllauf.

## 4. Prüfer und Gegenproben

Das ZIP enthält C++17-/Python-Programme, die vier gezielten Kataloggraphen, die 28 im Nahbereich auftretenden Katalogzeilen, Original-Eingangsdateien der DD-Entscheider sowie Referenzen. `run.sh` verwendet POSIX sh und temporäre Arbeitsverzeichnisse. `FAST=1 sh run.sh` rechnet nur den neuen Strukturteil, die Bogenschnitte und die vier unabhängigen Einzelmarken nach, während der normale Aufruf zusätzlich sämtliche neuen Ziel-41-Markierungsklassen wiederholt. Beide vergleichen gegen Referenzdateien; PYTHONSAFEPATH wird berücksichtigt. Keine externe Bibliothek außer C/C++-Standardbibliothek und Python3. Der gepackte schnelle Referenzlauf wurde mit FAST=1 und PYTHONSAFEPATH=1 in 2 min 49 s Wandzeit vollständig ausgeführt, Code 0; die zusätzlich eingefügte positive Ziel-10-Gegenprobe wurde separat ausgeführt. Die 1.366 neuen Ziel-41-Klassen liefen vollständig separat mit zwei Arbeitern und verglichenen Markierungsklassenzahlen (rund 21 Minuten Wandzeit unter gleichzeitiger übriger Last); sämtliche 1.366 Ausgaben sind als Referenzen enthalten. Der komplette Wrapper einschließlich dieser teuren Wiederholung wurde nach Verpackung nicht ein zweites Mal ausgeführt. Geschätzte Gesamtlaufzeit mit zwei Arbeitern etwa 20–25 Minuten.

Gegenproben:

* `support_probe.py`: vollständige *andere* Aufzählung der minimalen Bruen-Ketten als 5-Clique mit 2er-Paarschnitten, ohne Dreifachpunkt. Exakt 14 normierte Träger, identische Menge wie in der allgemeinen Suche. Außerdem alle 19.600 Dreier einmalig in den 350 Kreisen.
* `build.py`: ein manipuliertes Phasenbit eines echten Trägers wird abgewiesen. Die Rekonstruktion überprüft die einzelnen Gegenregulus-Punktmengen unabhängig und danach jede der 50 Linien; alle positiven Modelle decken exakt 400 Punkte ab. Alle Graphdifferenzen sind invertierbar. Der Fourierfilter wird gegen *alle* tatsächlich positiven Träger geprüft, nicht nur gegen eine Stichprobe.
* `arc_probe.py`: ein F-linear abhängiger Basisdreier ist keine Baer-Teil­ebene; der Prüfer erkennt ihn. Exakte Gleichheit der drei unabhängig erzeugten Kestenband-Tangentenlisten in p=5,7. Die hermitesche Veronese-Matrix des zyklischen Bogens hat Rang 7; Hinzunehmen eines äußeren Punkts erhöht den Rang auf 8. Damit ist der Rangfilter nicht als reine Dimensionszählung für alle Punktmengen missverstanden.
* Vier unabhängige Standardmarken, je mit direkten 6×6-DD-Tests. Positive Kontrolle auf Royle 885, Marke (∞,0), Ziel 10: ein expliziter Zeuge nach 205 Knoten, alle Paar- und 6×6-Tests direkt geprüft. Der alte Katalog-Vollprüfer wurde nicht wiederholt.

## 5. Genaue Hürde und was sich ergibt

1. **Bogenroute (bevorzugt):** Die DD-Auswahl liefert eine ganze F_p-lineare Familie von p+1 gewöhnlichen großen Bögen, nicht nur eine Pseudo­bogenbedingung. Jeder muss nichtkonisch und nichtzyklisch sein; darüber hinaus muss jede hermitesche Veronese-Auswertung Rang ≥8 haben. Ein einheitlicher Schluss, dass mindestens eine Scheibe auf zwei unabhängigen hermiteschen Formen oder einem Kegelschnitt liegt, würde den kompletten Hall-Einzelnachbartest ersetzen. Dabei genügt ausdrücklich **eine** Scheibe. Die bekannte Penttila–Van de Voorde-Schranke (*Extending pseudo-arcs in odd characteristic*, [arXiv:1512.04826](https://arxiv.org/abs/1512.04826), Hauptsatz und §2, Original gelesen) greift nicht: der relevante Pseudobogen hat nach Weglassen der zwei Baer-Achsen Projektion in den geerbten Teil einer regulären Spreizung, aber nicht die für ihren allgemeinen Satz nötige sehr große Punktzahl. Die gewöhnlichen Bögen liegen an der bekannten Schwelle q−p+1, an der Kestenband-Bögen existieren; die Klassifikation sämtlicher Bögen dieser Größe oder Größe q−p ist nicht als Eingang verfügbar. Ball–Lavrauws [Planar arcs](https://web.mat.upc.edu/simeon.michael.ball/planararcs.pdf) behandelt größere Bereiche, liefert hier keinen solchen Schluss. Jungnickel betrachtet gerade Bögen mit höchstens einem Punkt auf jeder Geraden eines ausgelassenen Baer-Teil­systems (§§5–7); seine allgemeinen Schranken reichen nicht bis zu unserer gewünschten Schwelle. Wir haben also ein präzises, von der Katalogliste unabhängiges Anschlussproblem: **Baer-sekantenfreie große Bögen in zwei homologisch gekoppelten Teil­ebenen und ein linearer Parameterbüschel.** Ich würde diesen Anschluss statt weiterer DD-Maximierungsbäume bearbeiten.

2. **Abstandsroute:** Der neue Satz klassifiziert einen wesentlich größeren regulären Nahbereich, auch jenseits der gewöhnlichen Nester. Daraus folgt für jeden noch möglichen Nachbarn bei p=7 die obige starke Nichtregularitätsbedingung. Dies ist die *umgekehrte* Richtung des für den vollständigen Ausschluss benötigten Satzes. Es ist nicht gezeigt, dass eine DD-Auswahl reguläre Nähe erzwingt; daher können wir nicht aus dem Abstandssatz ableiten, dass alle anderen Typen fallen. Die gewichteten Fourier-Systeme sind über p formulierbar und können auch bei anderen Ordnungen Nahbereichsrechnungen beschleunigen; sie ersetzen nicht die fehlende DD-zu-Nähe-Implikation.

3. **Vermutet (kein Eingang):** Die lineare Familie c_m(u) sollte zusammen mit den zwei gemeinsamen Baer-Tangentengittern eine niedrigrangige hermitesche Beziehung in mindestens einer Scheibe erzwingen. Konkret wäre ein Rang ≤7 in der neunspaltigen Matrix aus §1.4 bereits tödlich, und ein Rang-8-Zweig würde nur eine einzige hermitesche Kurve als Träger übriglassen. Das ist ein sauberer Angriffspunkt für ein gemeinsames Polynombüschel bzw. Segres Tangentenform, nicht eine Wiederholung der bisherigen paarweisen Badmask-Filter. Ich habe dafür noch keinen tragenden Rangabfall. Keine allgemeine DD-Obergrenze <p²−p−1 beansprucht.

**Abbruchbefund:** Verallgemeinerbare geometrische Preislemmata und der vollständig gerechnete reguläre Nahbereich sind erreicht. Der Vollkatalog bleibt unbehandelt; es wurde lediglich ein durch die Struktur ausgewählter Vierertest ergänzt. Der Hauptausschluss bleibt bis zu einer der beiden in §5 beschriebenen Brücken offen.
