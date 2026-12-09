# Gegenlese KONZENTRATION (ChatGPT)

**Gesamturteil:** Die FB1-Rechnung ist richtig. Satz Z liefert tatsächlich die behauptete Konzentration auf höchstens zwei Zentren für ungerades q≥5 unter (G), unter Verwendung des in der Lesebasis genannten Bogensatzes. Die drei Alternativen sind jedoch nicht disjunkt; die darüber hinausgehende Klassifikation aller Abweichungen als genau (K) und (Q) ist nicht bewiesen. Muster (K) funktioniert auch in gerader Charakteristik, aber nicht mit der angegebenen homogenen Niveauquadrik. Das T-Sterne-Profil ist als konditionale Kennzahlenrechnung richtig; die Ü-Auswertung, Komplanar-Bedingung und asymptotische Interpretation benötigen Präzisierungen. RESTMENGE schließt bei q=9/FC auch den aus der reinen Bilanz verbliebenen Ein-Stern aus, aber nicht das Zweisterne-Zahlenmuster. Keine neue allgemeine Forschung, kein Bauversuch und keine neue Optimierungssuche.

## Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fest [`6b423b691b8cadf585be159355eef96473fde406`](https://github.com/Justus42/covering-arrays-theory/commit/6b423b691b8cadf585be159355eef96473fde406). Keine Änderung am Repo. Ein Durchgang in der verlangten Reihenfolge. Lesebasis (alle Abrufe am genannten Commit, unter `docs/fernziel/`):

- [`AUFTRAG_CHATGPT_GEGENLESE_KONZENTRATION.md`](https://github.com/Justus42/covering-arrays-theory/blob/6b423b691b8cadf585be159355eef96473fde406/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_KONZENTRATION.md)
- [`claude/R3_TQ_KONZENTRATION_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/6b423b691b8cadf585be159355eef96473fde406/docs/fernziel/claude/R3_TQ_KONZENTRATION_FABLE.md), Prüfgegenstand, und `AUFTRAG_FABLE_KONZENTRATION.md`.
- `claude/R3_TQ_MU_OQ_FABLE.md`, `R3_TQ_GEGENLESE_MU_OQ_CHATGPT.md`, `R3_TQ_MU_OQ_ABNAHME_CLAUDE.md` (Profil, Kreuzung, Ü, Sternkorrekturen, FB1-Originalkoordinaten).
- [`R3_TQ_RESTMENGE_CHATGPT.md`](https://github.com/Justus42/covering-arrays-theory/blob/6b423b691b8cadf585be159355eef96473fde406/docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md) (insbesondere §§1.2–1.3, 2–3, bereits zertifizierte Packungsschranken).

Notation wie bei Fable. `n=q+2`, `J=binom(n,2)`, `L_i=<λ_i>`, `U_ij=L_i+L_j`, `K=∪U_ij`. In Teilfrage 2 bezeichnet `R_rad` das Radikal einer Form, nicht die Restmenge. In Teilfrage 3 und 4 ist `t` die Zahl der **nichtverschwindenden** Achsenpunkte je Achse und Zentrum. `M(Λ)` ist das RESTMENGE-Packungsmaximum, nicht die Größe eines tatsächlich sternkompatiblen Restes. Für den FB1-Test stammen Originalkoordinaten aus dem Codeanhang der früheren MU-OQ-Gegenlese, nicht aus einer neuen CSV-Lesung. Alle 12 RESTMENGE-Lagen werden mit ihrer dortigen Körperkodierung aus den Koordinaten neu auf maximale Hyperebenenbesetzung geprüft. Die früheren LP- und Cliquenzertifikate werden als bereits dokumentierte Resultate benutzt, nicht neu gelöst. Der zitierte allgemeine Bogensatz wird gemäß Lesebasis verwendet, nicht extern bibliografisch neu verifiziert; die endlichen Nichtbogenresultate bis q=9 sind in der MU-OQ-Gegenlese bereits erschöpfend geprüft.

## 1. FB1 (§1.2)

### 1.1 Koordinaten — richtig

Die Basiswechselmatrix hat Spalten `(2,0,0,0),(2,1,0,0),(0,0,1,0),(0,0,0,1)` über F3. Die alten Koordinaten eines neuen Vektors y sind `(2y1+2y2,y2,y3,y4)`. Inversion ergibt `y=(2(x1+x2),x2,x3,x4)`; die gedruckte Formel stimmt. Die transformierten ersten beiden Spalten sind 2000,0200, also projektiv e1,e2. Die fünfte ist 1111. Die elf transformierten W-Punkte stimmen **in der angegebenen Reihenfolge** mit der Lieferung überein. Alle zehn Sekantenebenen wurden direkt erzeugt; ihre Union stimmt auf allen 81 Vektoren mit dem Kriterium „Gewicht ≤2 oder mindestens drei gleiche Koordinaten“ überein.

### 1.2 Kollisionen, Symmetrie, Rest — richtig mit Begriffsklärung

Der Code partitioniert V für jede Orientierung in alle neun Nebenklassen. Alle 90 sind belegt. Genau 20 sind doppelt und 70 einfach belegt; jede Orientierung hat genau zwei doppelte Klassen. Die vollständige Kollisionstabelle wird reproduziert, keine zusätzlichen Kanten und keine fehlenden. Für jedes i ist die Projektion nach V/L_i auf W injektiv, also E1=0. Der Kollisionsgraph hat Grad 4 auf den zehn nichtisolierten Punkten und Grad 0 bei p4. Die Punktsymmetrie `x↦2p4−x` permutiert W genau wie angegeben. Die beiden schweren Ebenen jeder Orientierung werden durch diese Symmetrie vertauscht.

`R={p4}` stimmt, sofern R die Menge der Punkte bezeichnet, die in **keiner schweren Nebenklasse** liegen. Das ist hier der natürliche Restbegriff, nicht das ursprüngliche `W\K` aus der Ein-Stern-Zerlegung um 0: Dieses enthält in den gedruckten Koordinaten p2,p4,p6,p7,p8,p10. Die FB1-Aussage ist daher mit dieser expliziten Begriffspräzisierung richtig. Insbesondere wäre es falsch, aus FB1 eine Ein-Stern-Zerlegung mit dem ursprünglichen K zu folgern.

### 1.3 Form und Geometrie — richtig

Für jedes Paar wählen wir aus einer schweren Klasse einen Repräsentanten a und setzen `d=a−p4`. Der Code prüft `ρ(φ)=(φ(d))²` auf **allen neun Vektoren jedes N_ij**, also nicht bloß auf den sechs Rahmenpaaren und N_15. Die gedruckte Form `ρ(ξ)=Σξ_c²+Σ_{c<d} ξ_cξ_d` besteht alle 90 Prüfungen. Bei der Konvention `ρ(ξ)=ξ^T G ξ` gilt G_ii=1, G_ij=1/2=2, also G=2J_all−I. Über den ganzen Zahlen hat diese Matrix Determinante `7·(−1)^3=−7`; mod 3 ist das 2. Der Code überprüft zusätzlich direkt, dass ihr Kern trivial ist. Rang 4 stimmt.

Wären die schweren Klassen durch zwei Punkte gedeckt, müssten bei jeder Orientierung beide Punkte je eine der zwei verschiedenen Klassen treffen. Der Mittelwert der beiden Punkte hätte auf allen N_ij dieselbe Auswertung wie p4; schon die sechs Rahmenpaare erzwingen den Mittelwert p4. Die Halb-Differenz z der beiden Punkte würde `ρ|N_ij=(φ(z))²` liefern. Die sechs Koordinaten-Zweiräume bestimmen eine quadratische Form eindeutig (Diagonalen und gemischte Koeffizienten), also wäre ρ global vom Rang ≤1. Widerspruch. Der direkte unabhängige Code testet alle Punkte bzw. alle Punktpaare als Treffermengen: Ein Punkt trifft maximal vier, zwei maximal acht der 20 schweren Ebenen. Das bestätigt den Ausschluss ohne jede Formklassifikation.

Geometrie: Bei nichtentarteter ρ ist eine projektive Gerade im dualen Raum mit Restriktion vom Rang 1 tangential an die Quadrik; der zugehörige annihilierende Sekantenraum im primalen Raum ist tangential an die duale Quadrik (orthogonales Komplement hat ebenfalls eindimensionales Radikal). Die Rechnung bestätigt Rang 1 für alle zehn N_ij. In jedem V/L_i existieren genau acht schwere affine Geraden; ihre projektiven Abschlüsse zerfallen in zwei Viererscharen mit paarweise windschiefen Geraden innerhalb einer Schar und sämtlichen Kreuzinzidenzen zwischen den Scharen. Der Code überprüft alle möglichen Scharpartitionen. Vier der 16 Kreuzungen liegen im Unendlichen, zwölf sind affin. Damit ist die hyperbolische Quadrik-Geometrie der Aussage richtig; „schneiden“ bei gegenüberliegenden Scharen muss projektiv gelesen werden, wenn die Richtungen übereinstimmen.

## 2. Satz Z (§1.3)

### 2.1 Lemma P und Schritt 1 — richtig

Für eine Spaltenhyperebene H ist die Summe der Überschussgewichte der U_ij-Klassen in jeder H-Klasse gerade ε_H, unabhängig vom enthaltenen Paar. Die Einschränkung des monischen Produkts F_ij in t ist folglich identisch. Da alle Gewichte positiv sind, ist insbesondere der Träger der Nullstellen in F_q identisch; charakteristische Vielfachheiten werden hier nicht durch Ableitungen oder Potenzsummen ersetzt.

Entscheidend für (*) ist die **ungewichtete** Verdoppelung der einzigen schweren Klasse: Bei höchstens zwei schweren Klassen ist die lokale Liste l¹,l² stets eine Zweierliste, auch wenn l¹=l². Nach Auswertung an φ_H ist der Träger entweder `{a}` oder `{a,b}` mit a≠b. Im ersten Fall ist die Zweiermultimenge zwingend `{a,a}`, im zweiten `{a,b}`. Es gibt keine andere Multimenge der Länge zwei mit diesem Träger. Daher stimmen Summe und Produkt wirklich überein, auch wenn die ursprünglichen Gewichte verschieden sind und auch in Charakteristik 2. δ≥1 stellt sicher, dass jede Orientierung wenigstens eine schwere Klasse hat. Die Gleichheiten sind an allen nichtverschwindenden Skalierungen von φ_H homogen gültig.

### 2.2 Schritt 2 — richtig

Ein Bogen mit mindestens vier Punkten liefert vier unabhängige Spalten. Die sechs annihilierenden N_ab sind genau die sechs Koordinaten-Zweiräume der dualen Basis. Jedes x_c ist Normalenvektor der gegenüberliegenden Dreier-Hyperebene; (*) identifiziert für die dort enthaltenen drei Paare denselben linearen Wert und denselben quadratischen Diagonalkoeffizienten. Jeder gemischte Koeffizient kommt aus genau einem Zweiraum. Die in der Lieferung definierte lineare σ und quadratische π sind daher wohldefiniert und eindeutig. Es wird keine Verträglichkeit von Monomen mit drei oder vier Variablen benötigt, weil der Grad höchstens zwei ist.

### 2.3 Schritt 3 — richtig, einschließlich der Ausbreitung außerhalb A

Auf N_ij sind die Differenzen der globalen und lokalen Formen homogen vom Grad eins bzw. zwei. In einer guten Hyperebene H stimmen sie an φ_H überein. Verschiedene Hyperebenen durch U_ij liefern verschiedene projektive Punkte in P(N_ij). Drei projektive Nullstellen erzwingen das Verschwinden einer binären quadratischen Form (auch bei q=3, unabhängig von der Wahl des affinen Charts); für die lineare Form genügen zwei.

Im Bogen A sind für festes neues m und a∈K die Hyperebenen `<a,m,b>`, b∈K\{a}, paarweise verschieden, andernfalls lägen vier Bogenpunkte in einer Hyperebene. Jede ist gut, weil sie das bereits gute Paar ab enthält. Bei |K|≥4 erhält man also mindestens drei. Induktion über die Bogenpunkte ist gültig.

Außerhalb A ist eine Hyperebene durch a,m mit höchstens r Spalten besetzt, kann folglich höchstens r−2 der bereits guten b aufnehmen. Es gibt mindestens `ceil((|K|−1)/(r−2))≥ceil((2r−3)/(r−2))=3` verschiedene gute Hyperebenen. Hier r≥3, weil jedes unabhängige Spaltentripel eine Hyperebene erzeugt. Die Unabhängigkeit von a,m,b folgt aus L=J. So wird jedes Paar (a,m) gut, bevor m zu K hinzugefügt wird. Die Reihenfolge ist nicht zirkulär.

**(G) und gierige Verlängerung:** richtig. Bei einem Bogen der Größe a≥3 darf ein neuer Punkt nicht in einer der `binom(a,3)` von Tripeln erzeugten Ebenen liegen. Jede solche Ebene enthält genau drei alte Bogenpunkte und höchstens r−3 weitere Spalten. Also sperren sie höchstens `binom(a,3)(r−3)` Kandidaten. Es bleiben q+2−a Kandidaten vor diesem Verbot. Für alle a≤2r−3 reicht die strengere Endpunktbedingung `q+5−2r>binom(2r−3,3)(r−3)`. Start mit drei beliebigen Spalten (keine drei kollinear); bei r≥3 ist 2r−2≥4. Für r=4 lautet die Bedingung sogar q>13; die angegebene hinreichende Grenze q≥16 ist korrekt, nur nicht minimal. Bei Normkurve plus einem Punkt außerhalb aller Sekanten enthält eine Hyperebene höchstens vier Spalten, und der Normkurvenbogen hat q+1 Punkte; also (G) für q≥5. Rang 4 folgt bereits aus |A|≥4. Keine Verstärkung von (G) nötig.

### 2.4 Schritt 4 — richtig

In ungerader Charakteristik ist die quadratische Diskriminantenform `ρ=σ²/4−π`. Lokal ist sie `((l¹−l²)/2)²`. Die lineare σ entspricht einem eindeutig bestimmten Vektor c unter V≅V**. Jede lokale Paarliste wird durch ihren Mittelpunkt c/2 und die vorzeichenunbestimmte lokale Halb-Differenz d_ij rekonstruiert. Keine Division durch 2 in Charakteristik 2 behauptet.

### 2.5 Schritt 5 — alle Rangfälle

- **Rang 0: richtig.** Wenn eine lineare Form quadriert null ist, ist sie null. Alle schweren Klassen sind die zentrale Klasse mit Zentrum c/2.
- **Rang 1: richtig.** In ungerader Charakteristik schreibt sich eine quadratische Rang-1-Form als αz², α≠0. Weil schon die Rahmenpaare N_ab den Dualraum aufspannen, kann z nicht auf allen verschwinden. Auf einem N mit z≠0 liefert d²=αz² durch Auswertung bei einem geeigneten φ, dass α ein Quadrat ist. Nach Absorption des Skalars folgt d=±z|N (Integritätsbereich der Polynome, oder Vergleich von Kern und einem Wert). Somit erhält man die beiden Zentren, wobei in einzelnen Orientierungen die Klassen zusammenfallen dürfen.
- **Rang 2: richtig.** Falls N_ij den zweidimensionalen Radikalraum R_rad trivial schneidet, ist seine Projektion der gesamte nichtentartete zweidimensionale Quotient; die Restriktion hätte Rang 2. Also N_ij∩R_rad≠0 für alle Paare. Dies ist äquivalent dazu, dass U_ij+R_rad^⊥ ein echter Unterraum ist, also U_ij die Zweiebene R_rad^⊥ nichttrivial schneidet. Projektiv trifft jede Sekante die Gerade g. Wähle eine Spalte außerhalb g (existiert bei Rang 4). Alle anderen Spalten liegen dann in der von dieser Spalte und g erzeugten Hyperebene, auch diejenigen auf g. Widerspruch.
- **Rang 3: richtig.** R_rad=<φ0>, H0=ker φ0. Für ein nicht in H0 enthaltenes U_ij ist N_ij∩R_rad=0. Sein Bild im ternären nichtentarteten Quotienten ist eine Zweiebene, deren Einschränkung wegen d² höchstens Rang 1 hat. Rang 0 ist unmöglich: Eine total isotrope Zweiebene in einem nichtentarteten ternären Raum müsste in ihrem eindimensionalen Orthogonalkomplement liegen. Rang 1 heißt damit genau Tangente an den nichtsingulären Kegelschnitt. In ungerader Charakteristik ist der duale Kegelschnitt ebenfalls nichtsingulär (durch die Polarität); drei verschiedene Tangenten können nicht durch einen Punkt gehen, weil die dualen drei Punkte dann auf einer Geraden lägen, die einen nichtsingulären Kegelschnitt höchstens zweimal trifft. Unter der Identifikation V*/R_rad≅H0* ist der annihilierende Punkt des Bildes von N_ij gerade P(U_ij∩H0). Hätte man drei Spalten außerhalb H0, so wären sie nichtkollinear. Ihre drei Sekanten liegen in einer projektiven Ebene, deren Schnitt mit P(H0) eine Gerade ist. Auf dieser liegen drei **verschiedene** Sekantenschnittpunkte, denn der Schnitt zweier der Sekanten ist jeweils eine der außerhalb H0 liegenden Spalten. Das widerspricht der dualen Tangentenbedingung. Folglich liegen ≥q Spalten in H0. Mit r≥q wäre |A|≥2q−2>q+2 für q≥5. Damit ist der Rang-3-Fall unter (G) für q≥5 ausgeschlossen. Für q=3 wird nur die Ausnahme genannt, nicht Existenz behauptet.
- **Rang 4: richtig.** Eine dreidimensionale Hyperebene α_i im nichtentarteten Raum hat Restriktionsradikal von Dimension höchstens eins, weil α_i^⊥ eindimensional ist. Also Rang 2 oder 3. Im Rang-2-Fall muss jedes N_ij den eindimensionalen Radikalraum enthalten (andernfalls projiziert es isomorph auf den nichtentarteten Rang-2-Quotienten). Der nichtverschwindende gemeinsame Normalenvektor verschwände auf allen Spalten; Rang 4 verbietet das. Bleibt Rang 3. Auch hier kann eine N_ij-Restriktion nicht Rang 0 haben, also sind alle q+1 N_ij projektive Tangenten. Drei verschiedene N_ij durch denselben φ würden drei konkurrierende Tangenten liefern. Eine komplanare Vierergruppe durch i erzeugte genau solch einen φ; L=J garantiert drei verschiedene N_ij. Also keine komplanare Vierergruppe, Λ ist ein (q+2)-Bogen. Für ungerades q≥5 ist das nach dem in der Lesebasis verwendeten Bogensatz ausgeschlossen. Für q=5,7,9 stützt außerdem die frühere erschöpfende Gegenlese diese Aussage. Keine neue Literaturprüfung des Bogensatzes.

**Zusatz zu Achsengeraden:** richtig. Bei zwei verschiedenen W-Punkten auf einer L_i-Geraden ist jede sie enthaltende U_ij-Nebenklasse schwer. Unter q+1≥3 Orientierungen kann man mindestens zweimal dasselbe Zentrum auswählen. Für diese beiden verschiedenen j,k gilt U_ij∩U_ik=L_i, weil keine drei Spalten kollinear sind. Beide Punkte liegen daher auf der entsprechenden Zentrumsachse.

### 2.6 Zwei Korrekturen an der Aussageweite

**„Genau eines“ ist falsch, aber lokal reparierbar.** FB1 ist das konkrete Gegenbeispiel zur Exklusivität: q=3 erfüllt (b), und der Fünferrahmen ist zugleich ein (q+2)-Bogen, also (c). Die Form hat Rang 4 und der Code schließt (a) aus. Ersetze „genau eines“ durch „mindestens eines“, oder formuliere die Rangalternativen direkt: Rang ≤1 liefert (a), Rang 3 zwingt q=3, Rang 4 zwingt einen Bogen. Der Hauptsatz für q≥5 ungerade bleibt intakt.

**„(K) und (Q) sind die einzigen Hindernisse“ ist in dieser Allgemeinheit nicht bewiesen.** Schritte 1–3 benötigen (G), welches (K) ausdrücklich verletzt. Selbst wenn die globale Form außerhalb (G) aus einem anderen Grund existiert, zeigt Rang 3 zunächst nur mindestens q Spalten in einer Hyperebene; das identifiziert noch nicht die konkrete Kegelschnitt-plus-Punkt-Lage und das konkrete Muster (K). Die Abnahme sollte die Behauptung auf den bewiesenen Rang-Ausschluss unter (G) beschränken. Keine Klassifikation außerhalb (G) nachgesucht, gemäß Abbruchregel. Auch „besteht aus Sternen“ heißt im Hauptsatz nur: die **schweren Klassen** sind die Zentrums-Paarebenen, und Achsengeraden-Kollisionen liegen auf Zentrumsachsen; eine reine, gleichmäßig besetzte Achsenstern-Zerlegung folgt daraus nicht automatisch.

**§1.4 und §1.5:** charakteristikfrei sind Schritte 1–3 und damit die ausdrücklich als Beweis bezeichnete gemeinsame Differenz in Charakteristik 2 (`σ|N_ij=l¹−l²`). Die dortige Klassifikation in Rang 3–5 ist als Skizze deklariert und wird nicht zum Satz aufgewertet; insbesondere fehlt der ausgeschriebene Rang-5-Beweis. Das Kleben höherer Grade und die Hyperflächenklassifikation bleiben Vermutungen. Aus der bloßen lokalen Zahl s ist die dort genannte globale Faktoranzahl nicht unmittelbar abgeleitet: Zwei verschiedene Zentren können auf einer Spaltenachse differieren und dann in q+1 Paarorientierungen zusammenfallen, nicht nur in höchstens (q+2)/2. Die genannte Schwelle für die Faktoranzahl bedürfte daher eines eigenständigen Arguments, das hier nicht geliefert ist. Keine neue Bearbeitung dieser Vermutungen.

## 3. Muster (K) und T-Sterne-Profil

### 3.1 Muster (K): Geometrie, Profil, Kreuzung

**Lage und geometrische Konstruktion — richtig mit einer Reparatur in gerader Charakteristik.** Die q+1 Punkte eines nichtsingulären Kegelschnitts in P(H0) und ein Punkt außerhalb ergeben Rang 4 und L=J. Eine hyperbolische Quadrik in PG(3,q), deren nichttangentialer Fernschnitt dieser Kegelschnitt ist, besitzt durch jeden Fernpunkt genau zwei Erzeugergeraden (je eine pro Schar). Keine davon liegt ganz im Fernschnitt. Beide haben affin dieselbe Richtung, sind parallel und verschieden. Für verschiedene Fernpunkte schneiden sich die Geraden aus entgegengesetzten Scharen affin, weil ihr projektiver Schnittpunkt nicht im Fernschnitt liegen kann. Die Spann-Ebene ist die Tangentialebene am Schnittpunkt; ihre Richtung ist U_ij. Die beiden geordneten Varianten sind verschieden: jede projektive Tangentialebene bestimmt ihren Berührpunkt eindeutig.

Die Nebenbemerkung `Q_C(y)=κ` ist als Bauanleitung für **jedes q falsch**. Bei geradem q hat die Homogenisierung `Q_C(y)−κw²` eine polare Bilinearform mit mindestens zweidimensionalem Radikal (ternäre alternierende Form plus w-Richtung), also ist sie keine nichtentartete hyperbolische Quadrik. Kleine Reparatur: Verwende die hyperbolische Quadrik der 2×2-Matrizen vom Rang eins, `det X=0`, und den Fernschnitt `tr X=0`. Die Spurhyperplane ist nicht tangential, da ihre polare Normale bei der Determinantenform invertierbar ist. Der Fernschnitt ist der nichtsinguläre Kegelschnitt `−x²−yz=0` in den Koordinaten `X=[[x,y],[z,−x]]`. Im affinen Chart `tr X=1` lautet die Gleichung `x(1−x)−yz=0`. Dies ist in jeder Charakteristik der benötigte hyperbolische Schnitt. Durch einen projektiven Koordinatenwechsel des Fernraums erhält man den vorgegebenen Kegelschnitt. Der Konstruktionsfehler betrifft nur die angegebene Niveauform, nicht das geometrische Muster.

**Profil und Kreuzung — richtig.** Für Paare innerhalb C liegen beide schwere Ebenen in derselben H0-Klasse. Für H=<o,i,j> liegt die erste Tangentialebene nach Addition von L_o in derselben H-Klasse wie ℓ_i^++L_o und ℓ_j^−+L_o. Die beiden H-Klassen sind verschieden: Andernfalls lägen die beiden verschiedenen parallelen Tangentialebenen in derselben H-Klasse, deren Schnitt mit x+H0 nur eine affine U_ij-Ebene ist. Die zweite Klasse enthält die komplementären drei Ebenen. Jede Klasse hat daher aus jeder Orientierung genau Gewicht δ/2. Andere Spaltenhyperebenen gibt es nicht, weil keine drei Kegelschnittpunkte kollinear sind und es nur einen Außenpunkt gibt. Für unabhängige i,j,k folgt Kreuzung direkt: Die H-Klasse der gegebenen schweren Ebene hat positives Überschussgewicht, also auch in den beiden anderen Orientierungen eine schwere Ebene; die Schnitte mit der Ausgangsebene sind die entsprechenden Achsengeraden. Die Profilforderung wird genau erfüllt, nicht nur im Mittel.

**Ü und Nichtkonzentration — richtig auf Musterebene.** δ muss gerade positiv sein. Wenn `m=δ/2+1≤q`, wird Ü bei E1=B′=0 für Schwellen L≤m zu `A≤Jδm`; für L>m ist die rechte Seite größer. Allgemein muss m durch min(q,m) ersetzt werden. Die gedruckte Ungleichung ist für den beabsichtigten Bereich δ≈2√q (mit geeigneter ganzzahliger Rundung und ggf. additiver Konstante) korrekt. Sie prüft nur die Ü-Verträglichkeit formaler Überschussprofile, nicht das Vorhandensein eines W oder die gleichzeitige Realisierung aller lokalen Gitterzahlen. Für jeden der q(q+1) affinen Quadrikpunkte entsteht genau eine der Tangentialebenen: Die hyperbolische Quadrik hat (q+1)^2 projektive Punkte, davon q+1 im Fernschnitt. Ein affiner Punkt y liegt nur auf Tangentialebenen mit Berührpunkt in seiner polaren Ebene. Eine Ebene trifft die nichtentartete hyperbolische Quadrik in höchstens 2q+1 Punkten (zwei Erzeugergeraden, oder nichtsingulärer Kegelschnitt, oder kleinerer Schnitt). Ein Punkt außerhalb x+H0 trifft keine der dortigen Tangentialebenen. Folglich benötigt jede Treffermenge mindestens `ceil(q(q+1)/(2q+1))≥q/2` Punkte. Das widerlegt ein von q unabhängiges s′(2) **als Folgerung allein aus diesen Profilbedingungen und Ü**, nicht für tatsächliche W im sublinearen Regime. Die in Fable angeführte Hyperebenen-Untergrenze für diese Lage im ungeraden Fall wird hier als bereits referenzierter Satz verwendet; kein neuer Beweisversuch dazu.

### 3.2 T-Sterne-Kennzahlen und Identität — richtig unter den expliziten Profilannahmen

Vorausgesetzt wird ein echter, reiner Mehrstern: T Zentren in W, je t weitere Punkte auf jeder ihrer n Achsen; je Orientierung genau T verschiedene schwere Klassen, jede besteht exakt aus den eigenen beiden Achsenstücken des Zentrums; alle anderen Klassen einfach. Insbesondere sind verschiedene Zentren modulo jedem U_ij verschieden; Zentrumspaare haben Differenzen außerhalb K. Die Achsenstücke verschiedener Zentren sind deshalb disjunkt (ein gemeinsamer Punkt würde eine Zentrumsdifferenz in K liefern). Die Restmenge enthält keine der Sternpunkte und liegt in keiner schweren Klasse. Das sind Annahmen des Profils, keine aus Satz Z abgeleitete Existenzbehauptung.

Je Orientierung ist die Überschussmasse δ=2tT; die Größe des Sternteils ist T[1+(q+2)t]. Die Restgröße ist daher `q²+2tT−T[1+(q+2)t]=q²−T(qt+1)`. Die Geradenkollisionen liegen genau auf den Achsen: Eine Kollision auf L_i würde in allen q+1 Paarorientierungen durch i eine schwere Klasse erzwingen. In einer solchen Klasse sind die beiden reinen Achsenstücke die einzigen Punkte; nur die eigene L_i-Achse enthält mehrere Punkte auf einer L_i-Geraden. Daher e_i=tT und E1=n tT. In einer schweren Klasse ist a=b=t+1, m=2t+1, folglich ab−m=t². Alle einfachen Klassen tragen null bei. Damit `Σ(ab−m)=JTt²`.

Mit A=q²(q−1)+(q²+q−1)δ ergibt sich `A−qE1=q²(q−1)+(q²−2)tT`. Die abgenommene K4′-Identität liefert exakt

`B′=T[Jt²−(q²−2)t]−q²(q−1)`.

Für T=1 stimmt das mit der reinen Sternbilanz aus MU-OQ für enthaltenes Zentrum überein. Keine Vorzeichenabweichung.

### 3.3 Zulässigkeitsbereich — richtig als reelle notwendige Bedingung, nicht als ganzzahlige Existenz

Es gelten t,T positive ganze Zahlen, 1≤t≤q−1; der Nenner `D=t(Jt−q²+2)` muss positiv sein, andernfalls B′<0. Bei D>0 ergibt sich genau

`ceil(q²(q−1)/D) ≤ T ≤ floor(q²/(qt+1))`.

Für das **reelle** Intervall ist die Nichtleerheit äquivalent zu `(q−1)(qt+1)≤t(Jt−q²+2)`. Für t=4 ist die gedruckte Ungleichung korrekt; für t≥4 folgt die Behauptung, da die Differenz der rechten und linken Seiten `Jt²−(2q²−q−2)t−(q−1)` mit t≥4 wächst. Für t=3 lautet die Bedingung `3q²−31q−32≤0`, also q≤11. Für q≥5 scheitern t=1,2 (bei t=1 der Nenner; bei t=2 würde `2q²−7q−9≤0` benötigt). Der gedruckte Nachweis „t≥4: Intervall nicht leer“ ist zunächst ein Nachweis für das reelle Intervall. Für eine ganzzahlige Aussage sind die Rundungen zu beachten. Bei t=3,q=11 beispielsweise ist das reelle Intervall nicht leer, aber es enthält keine ganze Zahl T (`T≥ceil(1210/345)=4`, `T≤floor(121/34)=3`). Die endlichen Integerbereiche für die verlangten q werden in §4 vollständig geprüft. Keine pauschale Integer-Nichtleerheit wird aus dem reellen Vergleich gefolgert.

### 3.4 Ü für alle Schwellen — richtig nach Korrektur des Caps

Links ist `A+E1+B′=JTt²+(q+1)E1=JTt(t+2)`. Sei `m=2t+1`, `m*=min(q,m)`. Für Schwellen L<m ist R_L=Jδ, und die rechte Seite von Ü ist `m*Jδ`; für L≥m ist R_L=0 und die rechte Seite ist mindestens `m*Jδ`. Fable schreibt dagegen mindestens `(2t+1)Jδ`. Das stimmt nur wenn m≤q. Bei m>q ist für alle L≤q die rechte Seite gerade qJδ. Die Reparatur ist direkt: `t+2≤2min(q,2t+1)` für 1≤t≤q−1 und q≥3, folglich ist Ü tatsächlich für jede Schwelle erfüllt. Der Code prüft dies für alle verbleibenden Zahlenmuster mit der **gekappten** Formel. Auch die am Ende gedruckte allgemeine Ungleichung `s≥δ/(m*−1)` ist wegen des Caps bei m>q falsch. Konkretes Gegenbeispiel zur allgemeinen Aussage: W=V, dann δ=q⁴−q², s=q² je Orientierung, m*=q und δ/(m*−1)=q²(q+1)>s. Richtig ist die triviale Zählung `s_ij≥δ/(max_F m_F−1)` mit ungekapptem Maximum. Im sublinearen Regime δ=o(q) ist das Cap schließlich irrelevant.

### 3.5 Profil, Kreuzung, Komplanar — erste zwei richtig, letztere zu schwach formuliert

Im T-Sterne-Profil hat eine H-Klasse Überschuss 2t mal der Anzahl Zentren in dieser Klasse, unabhängig vom betrachteten Paar. Mehrere Zentren können dieselbe H-Klasse belegen, auch wenn sie in verschiedenen U_ij-Klassen liegen. Deshalb sind Profil und Kreuzung auf Musterebene richtig; Kreuzung kann für jedes Zentrum durch die Ebenen desselben Zentrums bezeugt werden. Die Aussage „Sterne koppeln nicht“ gilt hier für die Überschussprofilgleichungen, nicht für die tatsächlichen Besetzungen oder zulässigen Achsenpunktwahlen.

Für r Spalten in H und ein Paar ij darin liegen die (r−2)t übrigen Achsenpunkte eines Sternes in r−2 Richtungen in derselben H-Klasse, aber außerhalb seiner eigenen schweren U_ij-Klasse. Hat diese H-Klasse h≥1 Zentren, so sind h ihrer q U_ij-Klassen schon schwer. Alle h(r−2)t übrigen Achsenpunkte dieser Zentren müssen in den q−h einfachen Klassen liegen: Keine darf in einer anderen schweren Klasse hinzukommen, da diese bereits ihre genau 2t+1 eigenen Sternpunkte enthält. Sie sind untereinander verschieden und dürfen nicht dieselbe einfache Klasse belegen. Damit lautet die korrekte gemeinsame notwendige Komplanar-Bedingung

`h(r−2)t ≤ q−h`, also `h[(r−2)t+1]≤q`.

Fables `(r−2)t≤q−1−(Zahl weiterer Zentren auf der Bildgeraden)` ist als schwächere, auf einen Stern beschränkte notwendige Bedingung richtig (Zahl weiterer Zentren=h−1). Sie berücksichtigt die übrigen Achsenpunkte dieser weiteren Sterne aber nicht. Die pauschale „Erfüllbarkeit“ aus t=o(q/r) allein ist nicht begründet; dazu muss auch h kontrolliert werden. Für die spätere Tabelle benutzen wir zunächst nur h=1, also `(r−2)t≤q−1`, weil keine konkreten Zentren vorliegen. Die stärkere gemeinsame Bedingung wird nicht als bereits geprüft ausgegeben. Im asymptotischen Zahlenprofil mit festem r und T=o(q) an der Bilanzuntergrenze ist sogar Tt=O(√(qT)+T)=o(q), also ist diese bloße Zahlenbedingung für jedes h≤T erfüllt. Das zeigt weiterhin keine kollisionsfreie geometrische Realisierung.

### 3.6 Asymptotik und Aussageweite — richtig als Wahl am unteren Rand, nicht als Gleichheit für alle Profile

Für t→∞, t=o(q) lautet die Untergrenze für T asymptotisch `(2+o(1))q/[t(t−2)]`, in der führenden Ordnung `2q/t²`. Nur wenn T nahe diesem unteren Rand gewählt wird, folgen δ≈4q/(t−2) (führend) und T≈δ²/(8q). Allgemein folgt aus der Ungleichung nur `T≤(1+o(1))δ²/(8q)` im entsprechenden Regime t→∞, nicht asymptotische Gleichheit. Für t=O(1) muss man den Term t−2 behalten; die Angabe `t=4` mit T ungefähr q/4 ist korrekt am Rand (reell T zwischen q/4−O(1) und q/4). Die Aussage `δ≈2√(2qT)` beschreibt die **minimal bilanzverträgliche** Wahl, nicht jedes zulässige Zahlenprofil. Bei festem T kann die Rundung auf ganze t die relative Asymptotik unverändert lassen. Für T=o(q) kann t in der Größenordnung √(q/T) gewählt werden, dann δ=o(q), ohne zu behaupten, dass alle Rest-/Achsenbedingungen erfüllt sind.

Die Schlussfolgerung „aus den genannten Bilanzgleichungen und bloßen Profilbedingungen folgt s=O(1) nicht“ ist in genau diesem formalen Sinn richtig; keine echte W-Familie und keine sublineare Untergrenze sind dadurch widerlegt. Ü3/Ü4 sind als Folgerungen von Ü ebenfalls erfüllt; der größte Haufen hat Besatz 2t+1, und sein Überschuss ist 2t (ggf. mit Cap in Ü4). „Die Sterne sind die einzige Struktur“ ist durch Satz Z nur auf die Konzentration der schweren Klassen unter (G) und s≤2 gedeckt, nicht auf das reine gleichmäßige Zahlenprofil.

## 4. Abgleich mit RESTMENGE

### 4.1 Restbedingung — richtig, aber nicht hinreichend

Die Restformel wurde oben bestätigt. Für verschiedene r,r′∈R darf r−r′ in keinem U_ij liegen, denn die dadurch gemeinsam belegte Klasse wäre schwer und enthält bereits ihre Sternpunkte. Ebenso ist `(R−S)∩K=∅`, wobei S die ganze Sternmenge einschließlich aller Zentren ist. Also muss R sämtliche `z_a+αλ_i+K` meiden, wobei α=0 ausdrücklich eingeschlossen ist. Die notwendige Packungsbedingung lautet

`q²−T(qt+1)≤M(Λ)`.

Die in RESTMENGE bewiesene R-F-Schranke und die lageabhängigen LP-Zertifikate begrenzen nur R1. Die untere Schranke bzw. ein Packungszeuge garantiert die bloße Existenz einer R1-Menge jeder kleineren Größe durch Punktieren, nicht deren Lage relativ zu Sternen. Die Achsenmengen müssen zusätzlich innerhalb jedes Sternes die korrigierte Diagonalbedingung erfüllen und zwischen verschiedenen Sternen sämtliche unerwünschten Kollisionen vermeiden. Auch die Zentren selbst müssen R1 erfüllen. Ohne diese Zusatzbedingungen ist die Wendung „Entscheidung verschiebt sich auf die Restmenge“ nicht als vollständige Reduktion richtig: Erst wenn ein kollisionsfreier S-Teil feststeht, bleibt die Restfrage. Das ursprüngliche S2 aus MU-OQ (nun je Zentrum) und die Nichtkollision zwischen verschiedenen Sternen sind ausdrücklich beizubehalten.

### 4.2 Konkrete Bereiche — vollständige endliche Integerprüfung

Wir enumerieren 1≤t≤q−1, 1≤T≤floor(q²/(qt+1)), testen B′≥0, dann R≤U_M mit der zertifizierten Obergrenze U_M aus RESTMENGE und zuletzt `(r−2)t≤q−1` für r als maximale Spaltenzahl einer Hyperebene. Keine neue Packungsoptimierung. Die Tripel sind `(T,t,|R|)`, also zuerst Zentrumzahl und dann Achsenpunkte. Die Spalte „nur Bilanz“ ist für alle Lagen gleichen q identisch:

| q | Nur B′≥0, R≥0, Achsenkapazität | zusätzlich r≥4 und allgemeine R-F-Schranke |
|---:|---|---|
| 5 | (1,3,9), (1,4,4) | keine |
| 7 | (2,3,5), (1,4,20), (1,5,13), (1,6,6) | (2,3,5) |
| 8 | (1,4,31), (1,5,23), (1,6,15), (1,7,7) | keine |
| 9 | (2,4,7), (1,5,35), (1,6,26), (1,7,17), (1,8,8) | (2,4,7) |
| 11 | (2,4,31), (1,5,65), (2,5,9), (1,6,54), (1,7,43), (1,8,32), (1,9,21), (1,10,10) | (2,4,31), (1,5,65), (2,5,9) |

Die allgemeine r≥4-Annahme stammt aus dem Bogenausschluss der Lesebasis (für q=11 ungerade mit dem dort zitierten Satz). Für die konkreten 12 Lagen wird r direkt durch alle nichtverschwindenden Normalen ermittelt, also ohne diesen Satz. Für q=5 wird M=9 statt der schwächeren LP-Schranke benutzt, für q=9 FC M=27. Alle anderen U_M sind zertifizierte obere Grenzen, nicht Optima.

| q | Lage | M-Intervall bzw. exakt | r | Durch Packungsobergrenze zusätzlich gestrichen (aus „nur Bilanz“) | Übrig nach r-Bedingung |
|---:|---|---:|---:|---|---|
| 5 | FC, FD, random | 9 exakt (je Lage) | 4 | keine | keine |
| 7 | FC | [13,34] | 4 | keine | (2,3,5) |
| 7 | FD | [15,32] | 5 | keine | keine |
| 7 | random | [15,31] | 5 | keine | keine |
| 8 | FC | [16,48] | 4 | keine | keine |
| 8 | random | [16,43] | 4 | keine | keine |
| 9 | FC | 27 exakt | 4 | (1,5,35) | (2,4,7) |
| 9 | random | [16,55] | 5 | keine | keine |
| 11 | FC | [16,94] | 4 | keine | (2,4,31), (1,5,65), (2,5,9) |
| 11 | random | [18,85] | 5 | keine | keine |

**Interpretation:** Bei q=5 und q=8 ist das gesamte reine gleichmäßige T-Sterne-Profil bereits durch die notwendige Komplanar-Bedingung und ganzzahlige Bilanz ausgeschlossen. Bei q=7 bleibt für FC nur T=2,t=3, δ=12, R=5, bei q=9/FC T=2,t=4, δ=16, R=7. Beide Restgrößen liegen unter den jeweils gefundenen Packungsgrößen und sind als reine R1-Aufgaben lösbar; es ist keine Stern-Ergänzung nachgewiesen. Bei q=9/FC schließt die exakte Packungszahl 27 unabhängig von der Komplanar-Bedingung das Bilanzmuster T=1,t=5,R=35 aus. Bei q=11/FC bleiben δ=16,10,20 in der angegebenen Tripelreihenfolge; R=9 liegt unter dem gefundenen Bestwert 16, R=31 und R=65 liegen im offenen Bereich und sind weder gebaut noch durch die bisherigen Schranken ausgeschlossen. Für q=11/random schließt r=5 alle reinen gleichmäßigen Mehrsternmuster aus (nicht nur den Ein-Stern). Für FC ist der negative Test des einzelnen gefundenen q=11-Restes aus RESTMENGE kein Ausschluss aller Restmengen der erforderlichen Größe. Ebenso darf man die oberen LP-Grenzen nicht als existierende Packungen ausgeben.

Bei mehreren Zentren bleibt insbesondere die stärkere h-Bedingung aus §3.5 zu prüfen; der Tabelle fehlt außerdem die volle Diagonal- und Kreuzstern-Kollisionsprüfung. Die Tabelle gibt ausschließlich notwendige Zahlenmuster, keine Realisierungen. Keine weitere Suche nach Zentren oder nach neuen Packungen, wie vom Gegenleseauftrag gefordert.

## Abschluss / Abbruchregel

Alle vier Teilfragen in Reihenfolge bearbeitet. FB1 mit eigener Körperarithmetik und direkter Inzidenzprüfung bestätigt; alle Rangfälle von Satz Z geprüft; die Fehler in Aussageweite, gerader Niveauquadrik, Ü-Cap und Komplanar-Formulierung lokal benannt bzw. repariert. Keine Klassifikation außerhalb (G) und kein neuer Beweis für s≥3 oder gerade Charakteristik; keine neue Stern- oder Packungssuche. Die vorige RESTMENGE-Lücke bleibt offen. Der nachfolgende Code ist vollständig und eigenständig ausführbar (Python-Standardbibliothek); die Rohausgabe ist unverändert. 

## Abnahmetabelle

| Aussage | Urteil | Begründung in einem Satz | Reparatur |
|---|---|---|---|
| FB1 Basiswechsel, Punkte, K | richtig | Inversion und vollständiger Test auf 81 Vektoren stimmen. | — |
| FB1 Kollisionstabelle, E1, Symmetrie | richtig | Alle 90 Klassen und die 20 Kanten stimmen. | — |
| FB1 R={p4} | richtig | p4 ist der einzige Punkt außerhalb aller schweren Klassen. | Restbegriff von W\K unterscheiden. |
| FB1 ρ, Gram, Rang 4, kein Zweizentrum | richtig | Alle zehn N_ij geprüft; direkt treffen zwei Punkte höchstens acht schwere Ebenen. | — |
| FB1 Quotientquadriken | richtig | Die acht projektiven Geraden zerfallen in zwei Viererscharen. | Kreuzungen ggf. im Unendlichen. |
| Lemma P, (*) | richtig | Der Träger bestimmt eine Multimenge von Länge zwei eindeutig. | — |
| Satz Z Schritt 2 | richtig | Die sechs Zweiräume bestimmen alle Koeffizienten bis Grad zwei. | — |
| Schritt 3 und (G), gierige Verlängerung | richtig | Je höchstens r−2 alte b pro Hyperebene ergeben mindestens drei gute Ebenen. | — |
| Schritt 4 | richtig | Diskriminante ist lokal das Quadrat der Halb-Differenz. | — |
| Schritt 5 Rang 0,1 | richtig | Globale Rang-1-Form muss quadratischer Skalar mal Quadrat sein. | — |
| Schritt 5 Rang 2 | richtig | Alle Sekanten treffen dieselbe Gerade und die Spalten wären komplanar. | — |
| Schritt 5 Rang 3 | richtig | Drei Außenpunkte gäben drei verschiedene kollineare duale Tangentenpunkte. | Rang-0-Restriktion ausdrücklich ausschließen. |
| Schritt 5 Rang 4 | richtig | Hyperebenenrestriktion hat Rang 2 oder 3; nur Rang 3 ist möglich und erzwingt Bogen. | Rang-0-Restriktion ausdrücklich ausschließen. |
| Satz Z Zusatz zu Achsen | richtig | Zwei Paarorientierungen mit gleichem Zentrum schneiden sich in seiner Achse. | — |
| Satz Z „genau eines“ | falsch | FB1 erfüllt zugleich q=3 und Bogen. | „Mindestens eines“ bzw. Rangalternativen. |
| Konzentration s≤2 unter (G), ungerades q≥5 | richtig | Rang 2–4 ausgeschlossen (Bogensatz gemäß Lesebasis). | Keine Behauptung eines reinen gleichmäßigen Sternes. |
| Nur (K),(Q) als alle Abweichungen | Lücke, reparierbar | Globale Klebung außerhalb (G) und genaue Rang-3-Klassifikation fehlen. | Aussage auf den bewiesenen Rang-Ausschluss beschränken. |
| Charakteristik 2 gemeinsamer Differenzvektor | richtig | Schritte 1–3 sind charakteristikfrei. | Restliche Klassifikation bleibt Skizze. |
| §1.5 höhere Grade und Faktorzahl | Lücke, reparierbar | Globale Klebung und behauptete Zählschwelle sind nicht belegt. | Als Vermutung bzw. offene Folgerung belassen. |
| (K) hyperbolische Quadrik für alle q | richtig | Nichttangentialer Fernschnitt einer hyperbolischen Quadrik liefert die Scharen. | — |
| (K) Bau Q_C(y)=κ in gerader Charakteristik | falsch | Homogenisierte polare Form ist entartet. | Spur-Chart der Determinantenquadrik. |
| (K) Profil, Kreuzung | richtig | Jede H-Faser erhält in allen Paaren dieselbe Überschussmasse. | — |
| (K) Ü und Nichtkonzentration | richtig | Im beabsichtigten δ-Bereich gilt Ü formal, und eine Polar-Ebene trifft höchstens 2q+1 Berührpunkte. | m durch min(q,m) ersetzen, nur Musterebene. |
| T-Sterne-Kennzahlen, B′, Restgröße | richtig | Exakte K4′-Bilanz unter reinen disjunkten Sternannahmen. | Annahmen ausdrücklich nennen. |
| T-Intervall | richtig | B′≥0 und R≥0 geben genau die Grenzen bei positivem Nenner. | Ganzzahlig runden, t≤q−1, keine Existenzbehauptung. |
| Ü-RHS im T-Sterne-Profil | falsch | m*=min(q,2t+1), nicht immer 2t+1. | Gekappte Formel; Ü bleibt erfüllt. |
| T-Sterne Profil und Kreuzung | richtig | Gewichte addieren sich je H-Faser zentrumsweise. | Keine Aussage über geometrische Realisierbarkeit. |
| Komplanar-Erfüllbarkeit aus t allein | Lücke, reparierbar | Auch die anderen Sterne derselben H-Faser verbrauchen einfache Klassen. | h[(r−2)t+1]≤q. |
| s≥δ/(m*−1) | falsch | Gekapptes m* kann kleiner als der echte maximale Besatz sein. | Ungekapptes Maximum verwenden. |
| T≈δ²/(8q) und δ≈2√(2qT) | Lücke, reparierbar | Gleichheit gilt als Wahl nahe Bilanzuntergrenze, nicht für alle Profile. | Als Randprofil kennzeichnen. |
| Keine s=O(1)-Folgerung aus formalen Profilbilanzen | richtig | Die Zahlenprofile erlauben wachsende T=o(q) bei passender Wahl von t. | Nicht auf echte W übertragen. |
| T-Sterne-Restbedingung R1/R2 | richtig | Jede Kollision mit R wäre eine unerlaubte zusätzliche Belegung. | S2, Diagonalen und Kreuzstern-Kollisionen bleiben nötig. |
| Reduktion auf Rest allein | Lücke, reparierbar | Vorher muss ein kompatibler Sternteil existieren. | Konditionale Reduktion. |
| RESTMENGE endliche Bereiche | richtig | Alle Tripel mit B′≥0, R≥0, U_M und maximaler Hyperebenenbesetzung geprüft. | Nur notwendige Zahlenmuster. |


## Anhang — vollständiger Prüfcode und unveränderte Rohausgabe

Reproduktion: `python -u check.py > raw.txt 2>&1`. Die Rohdatei enthält alle Ausgaben des tatsächlich ausgeführten Laufs. Zusätzlich ist der kurze Kontrolllauf zur Frage eines leeren ganzzahligen Intervalls für t≥4 dokumentiert: Er durchlief alle ganzen q von 5 bis 99 (auch Nicht-Primkörperordnungen, weil nur arithmetisch) und erzeugte keine Ausgabe; das ist kein allgemeiner Beweis. Aufruf: `python integer_draft_check.py > integer_draft_check_raw.txt 2>&1`.

### `check.py`

SHA-256: `880a18b7078f37c18db74aa1e138f52ed6b2cf4d9affb3a90b786c378391d710`; 7984 Bytes.

```python
#!/usr/bin/env python3
from itertools import product, combinations
from collections import Counter
from math import comb
from fractions import Fraction
import sys
print('Python',sys.version)
def v(s):return tuple(map(int,s))
def vs(s):return list(map(v,s.split()))
def fmt(a):return ''.join(map(str,a))
def add(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def sub(a,b):return tuple((x-y)%3 for x,y in zip(a,b))
def scale(k,a):return tuple(k*x%3 for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
V=list(product(range(3),repeat=4))
zero=V[0]
def span(a,b):return {add(scale(i,a),scale(j,b)) for i,j in product(range(3),repeat=2)}
def trans(a):x,y,z,w=a;return ((2*(x+y))%3,y,z,w)
oldcols=vs('1000 1200 0010 0001 1111')
oldW=vs('0000 2010 0110 1220 2201 2111 2021 1102 0212 1022 2122')
cols=vs('1000 0100 0010 0001 1111')
W=list(map(trans,oldW));assert W==vs('0000 1010 2110 0220 2201 0111 1021 1102 1212 2022 0122')
assert [scale(2,trans(x)) if i<2 else trans(x) for i,x in enumerate(oldcols)]==cols
print('FB1 transformed columns',list(map(fmt,map(trans,oldcols))),'normalized',list(map(fmt,cols)))
print('FB1 transformed W',list(map(fmt,W)))
U={(i+1,j+1):span(cols[i],cols[j]) for i,j in combinations(range(5),2)}
K=set.union(*U.values());assert K=={x for x in V if sum(y!=0 for y in x)<=2 or max(Counter(x).values())>=3}
center=W[4];assert {sub(scale(2,center),x) for x in W}==set(W)
print('symmetry',[(i,W.index(sub(scale(2,center),x))) for i,x in enumerate(W)])
edges=[];heavy=[];hist=Counter();rhofail=0;degrees=Counter()
for ij,u in U.items():
    groups={frozenset(add(x,y) for y in u) for x in V};assert len(groups)==9
    hist.update(len(set(W)&f) for f in groups)
    H=[f for f in groups if len(set(W)&f)>1];assert len(H)==2 and all(len(set(W)&f)==2 for f in H)
    for f in H:
        i,j=sorted(W.index(x) for x in set(W)&f);edges.append((i,j,ij));degrees.update([i,j]);heavy.append(f)
    a=min(H[0]);d=sub(a,center);assert frozenset(add(sub(center,d),x) for x in u)==H[1]
    N=[phi for phi in V if all(dot(phi,cols[i-1])==0 for i in ij)]
    def rho(phi):return (sum(x*x for x in phi)+sum(x*y for x,y in combinations(phi,2)))%3
    assert len(N)==9 and all(rho(phi)==dot(phi,d)**2%3 for phi in N)
    print('pair',ij,'edges',sorted((i,j) for i,j,k in edges if k==ij),'d representative',fmt(d),'rho checks',len(N))
expected=[(0,1,(1,3)),(0,3,(2,3)),(0,5,(1,5)),(0,9,(2,5)),(1,2,(1,2)),(1,6,(3,4)),(1,8,(2,4)),(2,3,(4,5)),(2,5,(1,4)),(2,7,(2,5)),(3,6,(3,5)),(3,10,(2,4)),(5,8,(3,5)),(5,10,(3,4)),(6,7,(1,5)),(6,9,(1,4)),(7,8,(2,3)),(7,10,(1,3)),(8,9,(4,5)),(9,10,(1,2))]
assert sorted(edges)==sorted(expected);assert hist=={1:70,2:20};assert degrees=={i:4 for i in range(11) if i!=4}
assert all(sub(a,b) not in span(c,zero) for a,b in combinations(W,2) for c in cols)
print('histogram',sorted(hist.items()),'degrees',sorted(degrees.items()),'E1=0','isolated',[i for i in range(11) if i not in degrees])
print('W outside unshifted K',[i for i,x in enumerate(W) if x not in K])
# direct independent check of non-coverability by two points
mask=[sum(1<<j for j,f in enumerate(heavy) if x in f) for x in V]
print('maximum covered by one/two points',max(x.bit_count() for x in mask),max((x|y).bit_count() for x,y in combinations(mask,2)))
assert all((x|y).bit_count()<20 for x,y in combinations(mask,2))
G=[[1 if i==j else 2 for j in range(4)] for i in range(4)]
assert all(any(sum(x*y for x,y in zip(row,a))%3 for row in G) for a in V if a!=zero)
print('Gram',G,'det=-7 mod 3 = 2, kernel trivial')
# Check the claimed geometry in quotients: eight distinct lines, disjoint within each of two rulings, cross meet.
for i,c in enumerate(cols,1):
    L=span(c,zero);rep=lambda x:min(add(x,y) for y in L)
    lines=[frozenset(rep(x) for x in f) for f in heavy if any(frozenset(add(x,y) for y in L)<=f for x in f)]
    assert len(lines)==8 and len(set(lines))==8
    groups=[]
    for A in combinations(range(8),4):
        B=set(range(8))-set(A)
        if all(not lines[a]&lines[b] for a,b in combinations(A,2)) and all(not lines[a]&lines[b] for a,b in combinations(B,2)) and all(len(lines[a]&lines[b])==1 for a in A for b in B if lines[a]!=lines[b]):groups.append(A)
    # Parallel opposite ruling lines have intersection at infinity, so count projectively below instead.
    directions=[frozenset(rep(sub(x,y)) for x in l for y in l) for l in lines]
    plines=[{('a',x) for x in l}|{('inf',min(d-{zero}))} for l,d in zip(lines,directions)]
    rulings=[]
    for A in combinations(range(8),4):
        B=set(range(8))-set(A)
        if all(not plines[a]&plines[b] for a,b in combinations(A,2)) and all(not plines[a]&plines[b] for a,b in combinations(B,2)) and all(len(plines[a]&plines[b])==1 for a in A for b in B):rulings.append(A)
    assert len(rulings)==2
    print('quotient',i,'projective rulings',rulings,'affine cross intersections',sorted(Counter(len(lines[a]&lines[b]) for a in rulings[0] for b in rulings[1]).items()))
# Rest bounds from pinned RESTMENGE, with its coordinate lists for each Lambda.
DATA=[(5,'FC',9,'1000 1111 1243 1342 1414 0001 0100'),(5,'FD',9,'1213 1013 1004 1321 1121 1032 1412'),(5,'random',9,'1231 0122 1320 1342 1332 1421 1011'),(7,'FC',34,'1000 1111 1241 1326 1421 1546 1616 0001 0100'),(7,'FD',32,'0130 1115 0151 1510 1632 1524 1546 1530 1004'),(7,'random',31,'1150 1660 1311 1623 1513 1342 1323 0001 1060'),(8,'FC',48,'1000 1111 1243 1354 1465 1576 1627 1732 0001 0100'),(8,'random',43,'1657 1246 1212 1021 1456 1524 1704 1665 1722 1611'),(9,'FC',27,'1000 1111 1212 1326 1467 1538 1623 1734 1865 0001 0100'),(9,'random',55,'1777 1207 1071 1184 1672 1164 0104 1686 1404 1334 1640'),(11,'FC',94,'1,0,0,0 1,1,1,1 1,2,4,8 1,3,9,5 1,4,5,9 1,5,3,4 1,6,3,7 1,7,5,2 1,8,9,6 1,9,4,3 1,10,1,10 0,0,0,1 0,1,0,0'),(11,'random',85,'1,7,8,6 1,8,0,2 1,0,4,3 1,3,9,10 1,6,8,5 1,4,9,7 1,0,0,5 0,1,3,0 1,8,2,4 1,8,2,9 1,6,3,9 0,1,6,0 1,2,10,7')]
# Correct FD7 transcription: 1,1,1,5 (already); 0,1,5,1 etc.
def field(q):
    p,d,mod={8:(2,3,(1,1,0)),9:(3,2,(1,0))}.get(q,(q,1,()))
    def digs(a):return [(a//p**i)%p for i in range(d)]
    def pack(a):return sum((x%p)*p**i for i,x in enumerate(a))
    def aa(a,b):return pack([x+y for x,y in zip(digs(a),digs(b))])
    def mm(a,b):
        if d==1:return a*b%p
        c=[0]*(2*d-1)
        for i,x in enumerate(digs(a)):
            for j,y in enumerate(digs(b)):c[i+j]+=x*y
        for i in range(2*d-2,d-1,-1):
            for j,k in enumerate(mod):c[i-d+j]-=c[i]*k
        return pack(c[:d])
    A=[[aa(a,b) for b in range(q)] for a in range(q)];M=[[mm(a,b) for b in range(q)] for a in range(q)]
    assert all(any(M[a][b]==1 for b in range(q)) for a in range(1,q))
    def dot(a,b):
        s=0
        for x,y in zip(a,b):s=A[s][M[x][y]]
        return s
    return dot

def candidates(q,upper,r=None):
    J=comb(q+2,2);out=[]
    for t in range(1,q):
        for T in range(1,q*q//(q*t+1)+1):
            R=q*q-T*(q*t+1);B=T*(J*t*t-(q*q-2)*t)-q*q*(q-1)
            if B<0 or R>upper or (r is not None and (r-2)*t>q-1):continue
            delta=2*t*T;E=(q+2)*t*T;A=q*q*(q-1)+(q*q+q-1)*delta
            lhs=A+E+B;assert lhs==J*T*t*(t+2)
            for L in range(1,q+1):
                RL=J*delta if 2*t+1>L else 0
                rhs=L*J*delta+(min(q,2*t+1)-L)*RL
                assert lhs<=rhs
            out.append((T,t,R))
    return out
for q in [5,7,8,9,11]:
    print('q',q,'balance only',candidates(q,q*q),'universal r>=4 + R-F',candidates(q,q*q-2*q+3,4))
for q,name,upper,s in DATA:
    C=[tuple(map(int,x.split(','))) if ',' in x else v(x) for x in s.split()];assert len(C)==q+2
    dotq=field(q);rr=max(sum(dotq(phi,c)==0 for c in C) for phi in product(range(q),repeat=4) if any(phi))
    print('REST',q,name,'M_upper',upper,'r',rr,'after R1',candidates(q,upper),'after comp',candidates(q,upper,rr))
for q in range(3,35):
    J=comb(q+2,2)
    t=3;real=(q-1)*(q*t+1)<=t*(J*t-q*q+2)
    assert real==(q<=11)
print('t=3 continuous criterion q<=11 verified for q=3..34')
```

### `raw.txt`

SHA-256: `b92eb7888c76dd20701d39aa3245c5c4e98b5fc3267c2cdcaff65afff5948819`; 3752 Bytes.

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
FB1 transformed columns ['2000', '0200', '0010', '0001', '1111'] normalized ['1000', '0100', '0010', '0001', '1111']
FB1 transformed W ['0000', '1010', '2110', '0220', '2201', '0111', '1021', '1102', '1212', '2022', '0122']
symmetry [(0, 7), (1, 10), (2, 9), (3, 8), (4, 4), (5, 6), (6, 5), (7, 0), (8, 3), (9, 2), (10, 1)]
pair (1, 2) edges [(1, 2), (9, 10)] d representative 1112 rho checks 9
pair (1, 3) edges [(0, 1), (7, 10)] d representative 1201 rho checks 9
pair (1, 4) edges [(2, 5), (6, 9)] d representative 1212 rho checks 9
pair (1, 5) edges [(0, 5), (6, 7)] d representative 1102 rho checks 9
pair (2, 3) edges [(0, 3), (7, 8)] d representative 2101 rho checks 9
pair (2, 4) edges [(1, 8), (3, 10)] d representative 1122 rho checks 9
pair (2, 5) edges [(0, 9), (2, 7)] d representative 1120 rho checks 9
pair (3, 4) edges [(1, 6), (5, 10)] d representative 1202 rho checks 9
pair (3, 5) edges [(3, 6), (5, 8)] d representative 1200 rho checks 9
pair (4, 5) edges [(2, 3), (8, 9)] d representative 1022 rho checks 9
histogram [(1, 70), (2, 20)] degrees [(0, 4), (1, 4), (2, 4), (3, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4)] E1=0 isolated [4]
W outside unshifted K [2, 4, 6, 7, 8, 10]
maximum covered by one/two points 4 8
Gram [[1, 2, 2, 2], [2, 1, 2, 2], [2, 2, 1, 2], [2, 2, 2, 1]] det=-7 mod 3 = 2, kernel trivial
quotient 1 projective rulings [(0, 2, 5, 6), (1, 3, 4, 7)] affine cross intersections [(0, 4), (1, 12)]
quotient 2 projective rulings [(0, 2, 4, 7), (1, 3, 5, 6)] affine cross intersections [(0, 4), (1, 12)]
quotient 3 projective rulings [(0, 3, 5, 6), (1, 2, 4, 7)] affine cross intersections [(0, 4), (1, 12)]
quotient 4 projective rulings [(0, 2, 5, 7), (1, 3, 4, 6)] affine cross intersections [(0, 4), (1, 12)]
quotient 5 projective rulings [(0, 2, 5, 7), (1, 3, 4, 6)] affine cross intersections [(0, 4), (1, 12)]
q 5 balance only [(1, 3, 9), (1, 4, 4)] universal r>=4 + R-F []
q 7 balance only [(2, 3, 5), (1, 4, 20), (1, 5, 13), (1, 6, 6)] universal r>=4 + R-F [(2, 3, 5)]
q 8 balance only [(1, 4, 31), (1, 5, 23), (1, 6, 15), (1, 7, 7)] universal r>=4 + R-F []
q 9 balance only [(2, 4, 7), (1, 5, 35), (1, 6, 26), (1, 7, 17), (1, 8, 8)] universal r>=4 + R-F [(2, 4, 7)]
q 11 balance only [(2, 4, 31), (1, 5, 65), (2, 5, 9), (1, 6, 54), (1, 7, 43), (1, 8, 32), (1, 9, 21), (1, 10, 10)] universal r>=4 + R-F [(2, 4, 31), (1, 5, 65), (2, 5, 9)]
REST 5 FC M_upper 9 r 4 after R1 [(1, 3, 9), (1, 4, 4)] after comp []
REST 5 FD M_upper 9 r 4 after R1 [(1, 3, 9), (1, 4, 4)] after comp []
REST 5 random M_upper 9 r 4 after R1 [(1, 3, 9), (1, 4, 4)] after comp []
REST 7 FC M_upper 34 r 4 after R1 [(2, 3, 5), (1, 4, 20), (1, 5, 13), (1, 6, 6)] after comp [(2, 3, 5)]
REST 7 FD M_upper 32 r 5 after R1 [(2, 3, 5), (1, 4, 20), (1, 5, 13), (1, 6, 6)] after comp []
REST 7 random M_upper 31 r 5 after R1 [(2, 3, 5), (1, 4, 20), (1, 5, 13), (1, 6, 6)] after comp []
REST 8 FC M_upper 48 r 4 after R1 [(1, 4, 31), (1, 5, 23), (1, 6, 15), (1, 7, 7)] after comp []
REST 8 random M_upper 43 r 4 after R1 [(1, 4, 31), (1, 5, 23), (1, 6, 15), (1, 7, 7)] after comp []
REST 9 FC M_upper 27 r 4 after R1 [(2, 4, 7), (1, 6, 26), (1, 7, 17), (1, 8, 8)] after comp [(2, 4, 7)]
REST 9 random M_upper 55 r 5 after R1 [(2, 4, 7), (1, 5, 35), (1, 6, 26), (1, 7, 17), (1, 8, 8)] after comp []
REST 11 FC M_upper 94 r 4 after R1 [(2, 4, 31), (1, 5, 65), (2, 5, 9), (1, 6, 54), (1, 7, 43), (1, 8, 32), (1, 9, 21), (1, 10, 10)] after comp [(2, 4, 31), (1, 5, 65), (2, 5, 9)]
REST 11 random M_upper 85 r 5 after R1 [(2, 4, 31), (1, 5, 65), (2, 5, 9), (1, 6, 54), (1, 7, 43), (1, 8, 32), (1, 9, 21), (1, 10, 10)] after comp []
t=3 continuous criterion q<=11 verified for q=3..34
```

### `integer_draft_check.py`

SHA-256: `106a10b799e1bb5e034cb20fbe285d85d6e032e691b8a38f8420c5a55e21ba80`; 237 Bytes.

```python
from math import comb,ceil
from fractions import Fraction
for q in range(5,100):
 for t in range(4,q):
  j=comb(q+2,2);l=Fraction(q*q*(q-1),t*(j*t-q*q+2));u=Fraction(q*q,q*t+1)
  if l<=u and ceil(l)>u:
   print(q,t,l,u);raise SystemExit
```

### `integer_draft_check_raw.txt`

SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; 0 Bytes.

```text
```

