# Stärke 5, Ordnung 49 – drei Normklassen, Drittträger und Körperblöcke

**Ergebnis zuerst:** Der lokale Produkttest aus MP wird auf **alle André-Spreizungen** bei Ordnung 49 ausgedehnt und sogar von DD13 auf **DD12** geschärft. Das allein erzwingt jedoch noch kein genügend großes kompatibles Paar in einem System ausschließlich halbiert abgeleiteter Sterne. Für die Schlussphase gibt es einen neuen, kürzeren geometrischen Satz: Ein gemeinsamer Körperblock mit mindestens 20 Zweiräumen ist bereits die ganze Fastebene, auch bei beliebigen André-Sternen. Damit entfällt insbesondere die alte 24er-Grenzlage. Bei kleineren Blöcken genügt u.a. ein dominanter, höchstens zweifach gewechselter passender Stern. Zusammen ergibt sich ein vollständiger lokaler Starrheitssatz für ein **gemischtes System mit mindestens 31 von 49 höchstens zweiklassig gewechselten Sternen**, unabhängig von den übrigen 18 André-Typen. Schon ein Hall- oder regulärer Stern genügt sogar ohne jene Mindestzahl. Die allgemeine Dreiwechselannahme (ohne André) ist echt größer: eigenes explizites Gegenbeispiel zur Zweiträgerdeckung bei p=7.

| Ergebnis | Belegart | Geltungsbereich / Status |
|---|---|---|
| MP und D2 bleiben unverändert gültig | Ü/H | echte DD-Normalformen, keine Beschränkung der Ersetzungen |
| R⁺ + W₀: ein Außensystem mit zwei regulären Trägern trifft einen K-Block in ≤24; bei W₀ in der echten Spreizung ≤21 | Ü/H | Ordnung 49, beliebige André-Spreizung, alle Markierungen |
| S3⁺: beliebiger dritter regulärer Träger trifft höchstens 14 Komponenten; außer Dickson höchstens 12, bei drei nicht-Dickson-Normklassen höchstens 10 | H/N | alle André-Spreizungen in Ordnung 49; scharfe lokale Maxima |
| Drei beliebige Reguluswechsel sind bis auf Rücknahmen drei disjunkte Originalreguli, aber diese müssen nicht koaxial sein | H/N | p≥7; exklusives Gegenbeispiel p=7, nicht in zwei regulären Trägern überdeckbar |
| DD12: höchstens 11 zusätzliche gemeinsame Punkte bei inkompatiblen Ankern, wenn der dritte Stern André ist | H/N, Ü (MP) | sämtliche André-Normklassen bei p=7; 40.774 Rohmarken-Normalformen, kein Überlebender |
| DD11 trägt nicht in dieser lokalen Relaxierung | N | wirklicher inkompatibler partieller 14-Zweiraum-Zeuge; 364 literale DD-Dreier |
| Satz B20: K-Block b≥20 ⇒ vollständige Starrheit | H | alle André-Sterne; kein DD12 nötig |
| Satz Bklein: K-Block b≥16 mit passendem dominanten ≤2-Wechsel-Stern ⇒ volle Starrheit; ohne Dickson schon b≥14 | H/Ü | AB/KQ, neue Drittträgergrenze, R⁺ |
| Satz MIX31: mindestens 31 niedrig gewechselte Sterne genügen; auch ein Hall- oder regulärer Stern genügt | H/N/Ü | alle 49 Sterne André, variable Typen; DD12 als Eingang |
| Reines Halbierungs-System: noch kein hinreichend großer kompatibler Anfangsblock erzwungen | V/N | Paley-Graphrelaxierung mit C=11 auf jeder Kante; echter DD-Zeuge für C=12 lokal vorhanden |

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die neuen allgemeinen Aussagen sind behauptet; die endlichen Prüfungen sind geprüft. Unabhängige Fremdgegenlese der neuen Herleitungen steht aus; MP, R⁺, AB, KQ und die früheren Kernsätze werden ausdrücklich als Eingänge aus Nr. 453 bzw. Nachtrag 396 übernommen. Kein (M3), kein Lean-Lauf, keinerlei Änderung im Repo.

**Lesestand:** [Merge #912](https://github.com/Justus42/covering-arrays-theory/pull/912), `b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011`, 31.12.2026 08:14:42 UTC; Merge vor Beginn verifiziert. Gelesen: [Nachtrag 396](https://github.com/Justus42/covering-arrays-theory/blob/b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011/docs/fernziel/STAERKE5_KOMPATIBLES_PAAR_DOT.md), [391](https://github.com/Justus42/covering-arrays-theory/blob/b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011/docs/fernziel/STAERKE5_REGULAERE_DICHTE_DOT.md), [394](https://github.com/Justus42/covering-arrays-theory/blob/b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011/docs/fernziel/STAERKE5_REGULAERE_ACHSEN_DOT.md) und [388](https://github.com/Justus42/covering-arrays-theory/blob/b39ef64e7ae84c1f5d76f8d31dac3aa0cf083011/docs/fernziel/STAERKE5_REGULAERE_TRAEGER_DOT.md).

## 1. Was bei drei Ersetzungen gilt und was nicht

Wie in den Eingängen: V=F₇⁶, 49 Zweiräume L_i, jede Dreiersumme direkt (DD). Der Quotientenstern S_i ist die vollständige Spreizung von V/L_i mit 50 Komponenten, davon 48 sichtbar und zwei Löcher. In der André-Normalform mit K=F₄₉ und festem Nonsquare η, θ²=η, lauten die zwei regulären Träger
```
R0: 0,∞, y=cx;
R1: 0,∞, y=c bar(x).
```
Die tatsächliche Spreizung enthält pro Normklasse entweder die acht Komponenten von R0 oder diejenigen von R1. U⊂F₇* ist die Menge der gewechselten Klassen. Konjugation in nur einer der beiden Achsen vertauscht beide Träger und ersetzt U durch das Komplement. Daher genügt |U|≤3; bei |U|=3 gibt es keine ausgezeichnete dominante Hälfte. Ein mit beiden Trägern gemeinsamer sichtbarer Anschluss ist eine der zwei gemeinsamen Achsen.

### 1.1 Drei aufeinanderfolgende Wechsel [H]

Nach zwei Wechseln gilt S aus 391: nach möglichen Rücknahmen zwei disjunkte Reguli des Originals. Sei bei p≥7 V der dritte zu wechselnde Regulus. Hat V mindestens drei Komponenten aus der ursprünglichen regulären Spreizung, liegt der ganze Regulus in ihr (Eindeutigkeit aus drei windschiefen Linien), also disjunkt zu den beiden bereits gewechselten. Sonst hat V mindestens p−1≥6 Komponenten in den zwei Gegenreguli. Einer davon enthält mindestens drei davon, weshalb V genau dieser Gegenregulus ist. Das ist eine Rücknahme. Nicht aufgehobene drei Wechsel sind also drei paarweise disjunkte ursprüngliche Reguli.

**Aber ein gemeinsamer alternativer Träger ist nicht garantiert.** Bei p=7 mit θ²=3 genügt das Beispiel
```
Norm(z)=1, Norm(z)=2, Norm(z−3)=6.
```
Die drei disjunkten Kreise besitzen diese je acht Feldpunkte (Kodierung a+7b für a+bθ):
- 1: 1,6,9,12,21,28,44,47
- 2: 3,4,14,22,27,29,34,35
- (3,6): 7,13,15,19,36,40,42,48.

Nach Wechsel der ersten beiden ist der alternative Träger eindeutig (sie bestimmen ihn nach S2/S3, alternativ aus dem Schnittmaximum 8 zweier verschiedener regulärer Träger). Er besteht in diesen Achsen aus den Graphen c bar(x). Der dritte Gegenregulus besteht aus y=3x+c bar(x), Norm(c)=6, und liegt nicht in diesem Träger. Die resultierende Spreizung hat 26 unveränderte Komponenten des Originals. Wären zwei andere reguläre Träger eine Überdeckung, könnten sie davon zusammen höchstens 16 enthalten (Schnitt zweier verschiedener regulärer Spreizungen höchstens p+1=8). Daher müsste einer R0 sein; der zweite kann nicht alle drei Gegenreguli enthalten. Die Spreizung hat folglich **keine Zweiträgerüberdeckung**, auch nicht nach Ummarkierung.

[N] geometry.py prüft die Disjunktheit buchstäblich über F₄₉, konstruiert alle 50 Zweiräume als Mengen nichtnuller F₇-Vektoren und kontrolliert 2400 verschiedene Vektoren. Es gibt 16 nichtkonzentrische dritte endliche Kreise disjunkt zu Norm 1,2. Bei p=5 findet dieses spezielle Referenzpaar keinen solchen dritten Kreis; keine Aussage über allgemeine Dreierwechsel bei p=5.

Ein dritter nichtkoaxialer Regulus kann also nicht stillschweigend in die André-Form des MP-Prüfers eingefügt werden. Immerhin reichen drei reguläre Träger zur Überdeckung (R0, alternativer Träger für die ersten beiden Reguli, ein weiterer für den dritten). R⁺ liefert dann nur b≤36 statt 24, bzw. bei W₀ in einem davon b≤33. Diese Werte schließen die Dichtelücke nicht. Der neue Hauptsatz unten handelt deshalb ausdrücklich von beliebigen **André**-Sternen.

### 1.2 Kettentafel für die Zahlen [Ü/H]

| Glied | ≤2 Wechsel (alt) | Drei Normklassen | Allgemein ≤3 beliebige Wechsel |
|---|---|---|---|
| MP, D2 | gilt | gilt unverändert | gilt unverändert |
| S, Zweiträgerdeckung | gilt | per Definition gilt | falsch, §1.1 |
| lokaler Defekt d gegen dominanten Träger | ≤16 | ≤24 | ≤24 |
| Mindestzahl gegenseitig dominanter Kanten | ≥392 | ≥0 (1176−49·24=0) | ≥0 |
| gemeinsame dominante Nachbarn einer solchen Kante | ≥15 | nur ≥0 (47−48) | nur ≥0 |
| D2, Block aus zwei passenden dominanten Sternen | b≥17 | nur b≥1, tatsächlich wenigstens 2 | ebenso |
| R⁺ | b>24 erzwingt Abschluss bei Zweiträgerdeckung | gilt; verbessert in §4 | R⁺ an jedem Einzelträger, 3-Trägergrenze b>36 |
| AB/KQ | gilt | gilt bei gemeinsamem Körperblock und kommutierenden Trägern | kommutierende Träger zusätzlich nötig |
| Korollar 49′ | gilt als alter Eingang | alter Schluss nicht automatisch (d, Drittträgergrenze, Anzahl passender Sterne) | nicht übertragbar |
| Neuer lokaler MP-Test | DD13 | **DD12** für alle U | nicht gerechnet für nichtkoaxiale Dreierwechsel |

Die graphische Mantel-Bedingung D5/D6 aus 391 war schon bei zwei Wechseln nicht hinreichend. Sie wird beim dritten noch schwächer; das ist keine Widerlegung von MP oder DD.

## 2. Neue Drittträgergrenze S3⁺ [H/N]

Satz: Sei S eine André-Spreizung in der angegebenen Koaxialform. Ist R ein regulärer Träger verschieden von R0 und R1, so gilt bei p=7
```
|R∩S| ≤ max(10, 8+2|#(U∩Quadrate) − #(U∩Nichtquadrate)|).
```
Für U=∅ gilt sogar ≤8. Die Schranke gilt für die vollständige Spreizung, folglich auch sichtbar. Der größte Wert ist 14, und er wird nur beim halbierten Dickson-Normmuster (U genau Quadrate oder Nichtquadrate) erreicht. Für drei Normklassen, die nicht dieses Muster haben, ist der Wert 10.

**Herleitung.** Wenn R einen der beiden Träger in höchstens zwei Komponenten trifft, liefert die bekannte reguläre Schnittgrenze ≤8 für den anderen sofort ≤10. Sonst enthält R mindestens drei Komponenten von jedem Träger. Sei T ein spurfrei normierter Generator seiner eingebetteten Körperstruktur mit T²=ηI. In K=Fₚ²-Koordinaten von R0 zerlege T eindeutig in K-linearen und konjugiert-linearen Teil M+B F, F komponentenweise Konjugation.

Drei gemeinsame R0-Linien können durch GL₂(K) auf die zwei Achsen und die Diagonale normiert werden. Dann hat T die Form diag(A,A), A∈End_Fₚ(K), weil es zunächst die Achsen und dann die Diagonale invariant lässt. Also ist wieder in den ursprünglichen K-Koordinaten M=aI (K-skalare Matrix), und B ist entweder null oder invertierbar. B=0 würde R=R0 bedeuten. Aus T²=ηI folgt im nichtnullen konjugiert-linearen Teil (a+bar(a))B=0, also a spurfreier Skalar.

In den R1-Koordinaten (x,bar(y)) ist der K-lineare Teil
```
   [[a,b12],[bar(b21),bar(a)]].
```
Da auch hier drei gemeinsame Linien existieren, ist dieser Teil skalar. Folglich b12=b21=0 und a=bar(a). Da p ungerade und a spurfreier Skalar ist, folgt a=0. Wir erhalten genau
```
T=diag(b1,b2)F,    Norm(b1)=Norm(b2)=η.
```
Insbesondere liegen die beiden gemeinsamen Achsen in R. Für eine R0-Graphlinie y=cx bzw. R1-Graphlinie y=c bar(x) ist die T-Invarianz genau
```
c/bar(c)=b2/b1      bzw.    c/bar(c)=b2/bar(b1).
```
Jede Gleichung hat p−1 Lösungen c: eine Fₚ*-Nebenklasse c0 Fₚ* bzw. c1 Fₚ*. Der Quotient c1/c0 ist b1 mal ein Nichtnullskalar, seine Norm ist daher ein Nichtquadrat. Die Normwerte der beiden Mengen liegen somit in den **entgegengesetzten Quadratklassen**, jede mögliche Norm hat zwei Vertreter. Bei p=7 ist die Zahl der aufgenommenen Graphen maximal
```
2*(3+| |U∩QR|−|U∩NQR| |).
```
Zwei Achsen kommen hinzu. Das ergibt S3⁺. Die Rechnung ist symmetrisch beim Vertauschen von R0/R1; sie benötigt keine spezielle Achsenlage des dritten Trägers.

**Eigene unabhängige Vollkontrolle:** intersections.cpp markiert alle ungeordneten Komponentenpaare (1225 je Typ) und alle regulären Träger durch diese beiden Komponenten. In der Chartkarte sind deren Graphen die Rechtsnebenklassen M K* eines eingebetteten quadratischen Körpers. Alle 21 Körper und alle Nebenklassen werden direkt erzeugt; für jeden regulären Träger mit ≥2 Treffern gibt es also eine Markierung, die ihn erfasst. Eine Nebenklasse wird nur dann als R0 bzw. R1 erkannt, wenn sie >8 sichtbare Komponenten des entsprechenden alten Trägers enthält. Für U≠∅ haben beide mindestens 10 solche Komponenten in der **vollständigen** S, so ist auch die Umkehrung sicher. Bei U=∅ wird nur R0 ausgeschlossen, was die Schranke gegen jeden anderen Träger konservativ rechnet. Exakte Maxima:

| U (p=7), bis Normskalierung und Komplement | Drittträgertreffer |
|---|---:|
| ∅ | 8 |
| {1} | 10 |
| {1,3} | 10 |
| {1,2} | 12 |
| {1,6} | 10 |
| {1,2,3} | 10 |
| {1,2,4} (Dickson) | 14 |
| {1,2,5} | 10 |
| {1,2,6} | 10 |

Die Prüfung ist keine Aufzählung aller Ebenen; sie arbeitet ausschließlich mit den acht nichtregulären bzw. dem regulären vorab definierten André-Eingang. geometry.py überprüft zudem die Beschreibung mit Normen(b_i)=η direkt für alle solchen diagonalen Konjugationen; bei p=5 ergibt sich die entsprechende Maximaltafel 6,8,8,10 für die vier Typen. Die stärkere Differenz zwischen quadratischen und nichtquadratischen Normmengen ist also nicht aus einer Kapazitätsrelaxierung geraten, sondern folgt algebraisch.

## 3. DD12 für alle André-Typen [H/N/Ü]

MP (§2 in 396) benötigt am zweiten und dritten Anker lediglich reguläre Träger, die die gewählten Achsen enthalten. In einer inkompatiblen Gauge liegen die zusätzlichen Punkte in
```
L_j={(A_jx,B_jx,x)}, A_j∈G*, B_j∈F*, F≠G;
Q_j=B_j A_j⁻¹∈F*G*.
```
Die Produkte bilden die nichtdegenerierte Segre-Menge. Nur die Steigungsliste des tatsächlichen Sterns am gemeinsamen Nachbarn benötigt den Familieneingang. Die p−1 skalaren Darstellungen einer Steigung, die Zeilen- und Spaltenkapazität p−1 und die Zellkapazität p−2 sowie der literal vollständige DD*-Dreierrang bleiben exakt dieselben (396 §§2.3,4.1).

**Normtypen vollständig:** Bei p=7 genügen bis Komplement und Rotation die fünf Eingänge aus 396 für |U|≤2 sowie die vier Dreiermengen in §2. Rotation folgt aus y↦t y und surjektiver Feldnorm. Die vier Dreiermengen decken alle 20 Dreiereinträge unter den sechs Normrotationen ab; U mit >3 wird vorher durch Konjugation einer Achse ersetzt. Die beiden rotatorischen Typen {1,2,5} und {1,2,6} sind ergänzungssymmetrisch, bleiben aber beide im Test. Es wird nicht angenommen, dass sie abstrakt verschiedene Translationsebenen sein müssen.

**Neue Zieltiefe:** Für jede Steigungsliste des tatsächlichen Sterns, jedes geordnete markierte Komponentenpaar und jede nichtdegenerierte Doppelnebenklasse F* M G* wird getestet, ob 12 zusätzliche Punkte unter den drei bekannten Achsen möglich sind. Der vollständig konditionierte hypergraphische Suchbaum ist der aus 396 (dd.cpp unverändert); zum Beschneiden dienen nur notwendige Paar- und Dreierbedingungen sowie die unabhängige greedy-Färbungsobergrenze der verbleibenden Paargraphen. Vorherige Zellen-/Flussobergrenze ist unverändert. Die Markierungskarten werden aus den tatsächlichen Zweiräumen durch literal 4×4-Elimination erzeugt.

**Wichtig: Rohmarkenkontrolle war nötig.** Der normreduzierte Hauptlauf ergab 40.772 Formen. Die unabhängige Kanonisierung (384-Bit-Mengen über allen F*·G*-Wirkungen) sämtlicher roher 2450 Markierungen je Typ ergab 40.774 Formen, davon alle 40.772 im Hauptlauf. Unter genau dieser Kanonisierungswirkung fehlten im Hauptlauf also zwei Formen; wir beanspruchen nicht, dass die erste Markierungsreduktion bei Ziel12 die identische Normalformenmenge liefert. Beide Zusatzformen sind separat im DD-Baum entschieden. Das ist eine vollständige Überdeckung **aus allen Rohmarkierungen**, unabhängig von der Norm-1-Reduktion. Die frühere 3-Klassen-Kontrolle bei Ziel13 ergab übrigens noch gleiche 9.987 Formen, wird hier aber nicht mehr als Beleg für Ziel12 benutzt.

| Lauf | Normalformen | Suchknoten | Überlebende bei Ziel12 |
|---|---:|---:|---:|
| Hauptlauf, alle André-Typen | 40.772 | 145.618.098 | 0 |
| Ergänzung aus Rohmarken | 2 | 266 | 0 |
| Gesamt | **40.774** | **145.618.364** | **0** |

Die hohen Knotenzahlen betreffen winzige lokale Matrixlisten (höchstens 48·6 Kandidaten), nicht Kappen oder vollständige Ebenen. Die vollständige Rechnung endete ohne CAP. Die Canon-Gruppenwirkung und Flusskapazität sind als übernommene Herleitungen aus 396 erklärt; der neue Rohvergleich prüft die exakte Menge der tatsächlich erzeugten Listen. Der unabhängige Python-Teil erzeugt alle 21 quadratischen Körper aus a²+bc=η und prüft je Typ eine Extremalmarkierung einschließlich aller 11.025 literal windschiefen Linienpaare sowie die betreffende Produktliste. Die alte alltypische Regulierkontrolle von q=49 K-Linien ergibt 18.424 literal DD-Dreier.

**DD12⁺ (Folgerung):** In einem echten System mit allen Sternen André gilt: Ist a,b hinsichtlich zweier gewählter (nicht notwendig dominanter) regulärer Träger gegenseitig gut und haben sie mindestens 13 gemeinsame gute Nachbarn, dann ist das Paar kompatibel. Ein gemeinsamer Nachbar liefert die dritte Achse, 12 weitere wären nach MP bei Inkompatibilität nötig. DD12 schließt dies aus. Dies verbessert 396 um einen weiteren Nachbarn und beseitigt die 2-Wechsel-Bedingung am dritten Stern.

**Schärfe der lokalen Relaxierung:** Ziel11 ist nicht ausgeschlossen. Ein gezielter Test der ersten 1000 Dreiwechsel-Normalformen aus Ziel13 fand genau einen positiven 11-Zusatzpunkte-Zeugen, volle Normalform-Nr. 856 (H-Index 3). Die konkreten A,B,Q-Tripel in Matrixkodierung aus marks.cpp:
```
(344,190,190) (2042,129,2217) (322,2186,1996)
(940,2247,1878) (2386,958,1643) (505,2388,1456)
(1446,890,1418) (688,2125,1234) (758,344,1010)
(161,1019,783) (1628,534,705)
```
Unabhängig wird die Mitgliedschaft in beiden Feldern und in der tatsächlichen markierten Steigungsliste geprüft, ferner jede der 364 literal 6×6-Dreiersummen der 14 Zweiräume. Das ist ein echter **partieller** DD-Zeuge mit drittem André-Stern, nicht ein vollständiges System von 49 gekoppelten André-Sternen. Insbesondere widerlegt er eine allgemeine DD11-Verschärfung derselben lokalen Relaxierung, nicht das Ziel der Stärke 5.

Kontrolle p=5: alle vier Typen (r≤2 bis Komplement). Ziel9: 514 Formen, kein Überlebender; Ziel8: 1249 Formen, 3 Überlebende, alle literal geprüft (je 11 Zweiräume, 165 DD-Dreier). Keine neue Behauptung über OV₅.

## 4. Neue Abschlussphase für alle André-Sterne

Wir trennen die Gewinnung eines ersten K-Blocks von seiner Vergrößerung. Sei B die Menge aller K-linearen Zweiräume eines wirklich globalen K=F₄₉ auf V, b=|B|. Wenn ein kompatibles Paar gefunden ist, liefert D2/391 §1.1 genau eine solche Struktur; es hat b≥2+C bei C gemeinsamen guten Nachbarn. Nenne einen Blockstern **passend**, wenn die durch K induzierte reguläre Spreizung eine seiner beiden André-Träger ist. Das passende K muss nicht sein dominanter Träger sein. Alle sichtbaren Blocknachbarn liegen in diesem K-Träger. Jeder Außenpunkt u kann an höchstens einem passenden Stern K-gut sein, aus D2, unabhängig davon ob der Träger dominant ist.

### 4.1 Satz B20 (H)

Wenn b≥20, enthält der durch K induzierte Quotiententräger eines jeden Blocksterns mindestens b−1≥19 Komponenten der tatsächlichen Spreizung. Nach S3⁺ muss er einer der zwei Träger sein (Drittträger höchstens 14). Ein alternativer kleiner Träger bei ≤2 gewechselten Klassen enthält höchstens 18 Komponenten in der vollständigen Spreizung; er kann also nicht passen. Bei 3 Klassen haben beide Träger jeweils 26 Komponenten, sichtbar wenigstens 24. Folglich hat **jeder** Blockstern wenigstens 24 K-gute sichtbare Anschlüsse.

D2 mit t=b und d_i≤24 liefert
```
b(25−b) ≤ 49−b   ⇔   b(26−b) ≤ 49.
```
Für b=20,21,22,23 ist die linke Seite >49. Für b≥25 schließt R⁺ jeden Außenpunkt aus, denn dessen zwei Träger treffen den K-Block in zusammen höchstens 24 Komponenten. Es bleibt b=24.

Jetzt der neue Grenzschluss: Bei b=24 hat jeder Blockstern mindestens einen K-guten Außenanschluss u, weil 24 sichtbare K-gute Anschlüsse, aber nur 23 Blocknachbarn vorhanden sind. Für diesen u gilt H_u=KL_u=L_u+L_a (D2/394 §1). Somit ist W₀=H_u/L_u gerade das Bild des Blocksterns a im Quotienten u. **W₀ gehört zur tatsächlichen Spreizung S_u und folglich zu mindestens einem ihrer zwei Träger.** Für diesen Träger liefert R⁺ (391 §3, W₀-Zweig) ≤p+2=9 Blockpunkte, für den anderen ≤2p−2=12. Insgesamt höchstens 21, gegen b=24. Das ist deutlich schärfer als die pauschale Summe 24.

Also b=49. Die 48 sichtbaren Komponenten jedes Sterns sind K-Linien. Jede nicht-K-Linie würde p+1=8 verschiedene K-Komponenten treffen (zwei gemeinsame Punkte würden Gleichheit erzwingen), kann also nicht nur die zwei fehlenden K-Linien treffen. Auch die zwei Löcher werden durch K-Linien ergänzt; jede wirkliche Sternspreizung ist regulär. B20 ist ein vollständiger Abschluss für **alle** André-Typen und benötigt nur D2, R⁺, S3⁺.

### 4.2 Satz Bklein: ein dominanter niedrig gewechselter passender Stern (H/Ü)

Sei 16≤b≤19; dann passt jeder Blockstern an einen seiner André-Träger (b−1>14). Angenommen, ein Blockstern a passt dominant mit ≤2 Wechseln. Dieser K-Träger hat mindestens 32 sichtbare Anschlüsse, also
```
|A_a| ≥ 32−(b−1)=33−b ≥14.
```
Hier A_a die Menge seiner K-guten Außenpunkte. Für jedes u∈A_a und jeden anderen Blockstern i kann u nicht K-gut an i sein (D2: ein Außenpunkt hat höchstens einen passenden Anschluss). Deshalb ist u an i im **anderen** Träger. Insbesondere kann kein anderer Blockstern i regulär sein. Die beiden André-Träger kommutieren in diesem Quotienten (gemeinsame Achsen, Generatoren diag(θ,θ) und diag(θ,−θ), oder vertauscht).

Damit braucht man die „saubere alternative Sterne“-Zählung der alten AB-Anwendung gar nicht mehr! Für alle u aus A_a liefern *alle* übrigen Blocksterne eine K-lineare nichtskalare andere Körperoperation. Wähle i,j unter ihnen, deren Verbindungsgerade an keinem Ende Eigenachse ist. Jeder Stern verbietet wegen DD höchstens zwei andere Blockpunkte; bei m=b−1≥15 gilt C(m,2)>2m. Satz KQ und AB gelten jetzt simultan für jede der verschiedenen Außen-K-Spannebenen H_u durch a. AB liefert |A_a|≤12, Widerspruch.

Für b≥20 greift B20. Also erzwingt ein K-Block b≥16 mit einem niedrig gewechselten dominanten passenden Stern die volle Starrheit. Wenn Dickson im gesamten System ausgeschlossen ist, beträgt die Drittträgergrenze höchstens 12; dann passen alle Blocksterne schon bei b≥14. Dasselbe AB-Argument liefert in b=14..19 sogar |A_a|≥14, und B20 beendet die übrigen Fälle. Es ist nicht erforderlich, dass die anderen Sterne niedrig gewechselt oder dominant passend sind.

### 4.3 Reine Halbierung und ihr Rest [H]

Wenn **alle** Sternspreizungen drei Normklassen wechseln, besitzt jeder der beiden Träger ≥24 sichtbare Komponenten. Ein K-Block b≥16 passt überall (S3⁺), also zeigt die D2-Rechnung aus B20 nun schon bei b=16..23 den Widerspruch (b(26−b)>49). Folglich wieder b=49. Wenn die Halbierung nirgends Dickson ist, gilt dies schon bei b≥12, da b−1>10 und dieselbe D2-Rechnung.

Bei beliebiger Halbierung liefert DD12 bei C≥13 einen kompatiblen Block b≥15. Ein eventueller nichtvoller Rest hat dann **genau b=15**. Falls alle 15 Blocksterne passen, ist D2 schon widersprüchlich. Jeder nichtpassende Stern muss Dickson sein, und seine 14 sichtbaren Blockkomponenten sind genau der maximale Drittträgertreffer aus §2 (zwei gemeinsame Achsen und zweimal sechs Graphen). Die Zahl t passender Sterne ist höchstens 3: Jeder besitzt ≥24 gute Anschlüsse, davon 14 im Block, somit ≥10 Außenanschlüsse, und die 34 Außenpunkte können an höchstens einem passenden Stern K-gut sein. Also **mindestens zwölf Dickson-Sterne im 15er-Block**, wenn man einen kompatiblen 13-Nachbar-Anfang erhält und die Fastebene dennoch nicht regulär ist. Das ist eine präzise strukturelle Restform, kein Ausschluss.

## 5. Wann das erste Paar tatsächlich erzwungen wird

### 5.1 Satz MIX31 (H/N/Ü)

Nenne einen Stern „niedrig“, wenn er höchstens zwei Normklassen wechselt (wähle den größeren regulären Träger); „hoch“ bedeutet drei Normklassen (beide Träger mindestens 24 sichtbar). Alle 49 Sterne sind André. Sei s die Anzahl niedriger Sterne.

Falls irgendein Paar niedriger Sterne gegenseitig dominant gut ist, hat es mindestens 47−16−16=15 gemeinsame gute Nachbarn. DD12 macht es kompatibel; der direkte K-Block hat b≥17 und passt an mindestens einem niedrigen dominanten Stern. Bklein liefert volle Starrheit.

Wenn es kein solches Paar gibt, verbraucht jedes Paar niedriger Sterne mindestens eine schlechte gerichtete Kante. Insgesamt sind daher
```
D+G ≤ 16s − C(s,2) = s(33−s)/2 = B.
```
Hier D ist die Zahl der doppelt schlechten Paare innerhalb der niedrigen Teilmenge, G die Zahl schlechter gerichteter Kanten von niedrigen zu hohen Sternen. Das folgt durch Abziehen je einer schlechten Kante pro niedrigem Paar von der Gesamtobergrenze 16s. Bei s≥34 ist bereits B<0. Bei s=32,33 gilt B=16,0, jeweils kleiner als die Zahl q−s hoher Sterne. Es existiert also ein hoher Stern b, zu dem **sämtliche** niedrigen Sterne dominant gut sind.

Wähle bei b denjenigen der beiden Träger, welcher weniger niedrige Nachbarn enthält. Seine niedrige Nachbarschaft T hat Größe t, und die Anzahl hoher Nachbarn z erfüllt
```
s−24 ≤ t ≤ floor((s+2)/2)=17;  z≥24−t.
```
Die Untergrenze kommt aus ≥24 sichtbaren Komponenten und höchstens 48−s anderen hohen Sternen; die Obergrenze aus der Zweiträgerdeckung mit höchstens zwei Überlappungen (gemeinsame Achsen). Jeder a∈T ist gegenseitig gut mit b (gewählte Markierung). Summiere die gemeinsamen Nachbarn C_ab über a∈T. Aus den einseitig guten Paaren innerhalb T kommen mindestens C(t,2)−D; aus den hohen Nachbarn des Trägers von b kommen mindestens tz−G. Daher
```
Σ_{a∈T}|C_ab| ≥ t(24−t)+C(t,2)−B > 14t,
```
wie direkt für die ganzzahligen t in [8,17] bzw. [9,17] folgt (Minimum des Überschusses über 14t ist 1 bzw. 17; geometry.py). Also existiert ein solches Paar mit ≥15 gemeinsamen Nachbarn. DD12 und Bklein greifen.

**Damit genügt s≥32** bei beliebiger Verteilung der übrigen 18 André-Typen, einschließlich Dickson. Dies ist der neue unbedingte (innerhalb dieser Familienannahmen) gemischte lokale Starrheitssatz.

**Verbesserung auf s=31, auch mit Dickson (H).** Es gibt 18 hohe Sterne, Gesamtbudget B=31. Wähle einen hohen Stern b mit höchstens einer eingehenden schlechten Kante von den niedrigen Sternen. Sei T₁ die kleinere niedrige Trägermenge, T₂ die andere. Ihre Größen t₁,t₂ addieren sich zu 31+h, wobei h≤2 die Zahl gemeinsamer niedriger Achsen ist. Es gilt 7≤t₁≤16, t₂≥t₁. Für j=1,2 sei W_j⊆T_j die Menge wirklich gegenseitig guter niedriger Nachbarn, w_j=|W_j|≥t_j−1.

Angenommen, kein solches Paar a,b mit a niedrig besitzt mindestens 14 gemeinsame gute Nachbarn. Dann ist für jede der beiden Mengen separat
```
D(W_j)+G(W_j) ≥ w_j(11−t_j)+C(w_j,2) = E(t_j,w_j).
```
Das ist dieselbe Summation wie oben, nun unter der Obergrenze 13 pro Paar; D(W_j) zählt doppelt schlechte Paare in W_j, G(W_j) alle schlechten Ausgänge von W_j zu hohen Sternen. Da D+G≤31, muss E(t_j,w_j)≤31 gelten.

Für w₁=t₁ ist E=t₁(21−t₁)/2≥40 im Bereich 7..16. Für w₁=t₁−1 ist E=(t₁−1)(20−t₁)/2; nur t₁=16 liefert ≤31, genau 30. Also t₁=16,w₁=15, und die einzige schlechte eingehende Kante liegt in T₁. Dann t₂=15+h∈{16,17}. Wenn deren Endpunkt nicht in T₂ läge, wäre w₂=t₂ und E(16,16)=40 bzw. E(17,17)=34, beide >31. Also liegt er in beiden Trägern, und w₂=t₂−1. Nun ist E(t₂,w₂)≥24. Zugleich haben W₁ und W₂ höchstens einen gemeinsamen Stern (eine der höchstens zwei gemeinsamen Achsen ist bereits ausgeschlossen). Deshalb zählen D(W₁)+D(W₂) jede doppelt schlechte Kante höchstens einmal. G(W₁)+G(W₂) zählt höchstens einen niedrigen Stern doppelt, mit höchstens 16 schlechten Ausgängen. Insgesamt folgt
```
54 = 30+24 ≤ E₁+E₂ ≤ D+G+16 ≤47,
```
Widerspruch. Somit gibt es ein Paar mit C≥14, DD12 macht es kompatibel, b≥16 und ein niedriger dominanter Stern passt. Bklein liefert volle Starrheit.

**Satz MIX31:** Mindestens 31 niedrige Sterne genügen bei beliebiger Verteilung der übrigen 18 André-Typen einschließlich Dickson. Der Abschluss benutzt keine weiteren Normalformen. Die Schwelle 30 ist durch dieses Zählargument noch nicht erreicht.

### 5.2 Ein Hall- oder regulärer Stern genügt (H/Ü)

Für einen Hall-Stern a ist der dominierende Träger an mindestens 40 sichtbaren Anschlüssen gut, für regulär an allen 48. Falls s≥31, ist alles schon durch MIX31 erledigt. Sonst besitzt a unter mindestens 40 guten Anschlüssen sicher einen hohen Stern b (es gibt höchstens s−1≤29 andere niedrige). Wähle bei b einen Träger, welcher a enthält; er hat mindestens 24 sichtbare Anschlüsse. Damit |C|≥47−8−24=15. DD12 und Bklein geben den Abschluss. Für einen regulären Stern ist der Defekt nur noch kleiner. Diese Folgerung verlangt keine vorherige Kenntnis darüber, an welchen hohen Sternen die gewählte Achse sichtbar ist.

Eine weitere unmittelbare bedingte Folge: Falls ein niedriger dominanter Stern a in einem hohen Stern b eine der beiden **gemeinsamen Achsen** ist und b bei a dominant gut, kann bei b unter beiden Trägern der günstigere gewählt werden. Deren gemeinsame Nachbarn mit a zählen zusammen mindestens 31; einer hat ≥16, daher greift der Schluss. Das ist gerade eine geometrisch überprüfbare Paarbedingung, unabhängig von der globalen Zahl niedriger Sterne.

### 5.3 Warum der vollständig allgemeine Schluss noch nicht trägt

Der letzte Teil der Kette ist jetzt kein Problem mehr, wenn ein ausreichend großer passender Block entsteht. Aber D2 und DD12 allein erzwingen ihn nicht. Hier eine präzise Dichte-Gegenprobe: Auf den 49 Elementen von F₄₉ wähle für jeden Stern die erste Farbe, wenn die Differenz zum anderen Stern in den Nichtnullquadraten liegt, sonst die zweite. Jede Farbe hat 24 Anschlüsse; beide gedachten gemeinsamen Achsen sind unsichtbar (zwei Löcher). Da −1 ein Quadrat in F₄₉ ist, ist die Farbe an beiden Enden einer Kante gleich. Für jede Kante sind in der an beiden Enden gewählten Farbe genau 11 gemeinsame Nachbarn vorhanden. Das wird für alle 1176 Kanten in geometry.py direkt gerechnet (p=5 analog 5 für alle 300). So kann die korrekte örtliche Dichte eines halbierten André-Sterns mit DD12-Schwelle 13 in allen Paaren unterhalb des Erzwingungsbereichs bleiben.

**Dies ist nur eine Graphrelaxierung, kein Gegenbeispiel zum DD-System.** Der echte 14-Zweiraum-Zeuge in §3 zeigt andersherum, dass selbst eine Erhöhung auf 12 gemeinsame Nachbarn im rein lokalen MP-Modell nicht hinreicht. Um sämtliche André-Sterne auszuschließen, muss man also mindestens eine zusätzliche **Mehrsternbedingung** nutzen. Naheliegend wäre, vom einem kompatiblen Nahpaar (oder einem beliebigen Paar) nicht nur die gemeinsamen Nachbarn zu betrachten, sondern in derselben dreiachsigen Gauge die *gesamten zwei Träger jedes Ankers* und alle übrigen Nachbarn. Für die 46 zusätzlichen L_j=(A_jx,B_jx,x) muss es eine simultane fast vollständige Auswahl geben: A_j aus den 48 Graphen der wirklichen Sternspreizung an b, B_j aus den 48 Graphen an a, Q_j=B_jA_j⁻¹ aus den 48 Graphen an i; A-, B-, Q-Listen jeweils injektiv und alle DD-Dreier. Gegenwärtiger MP nutzt davon nur die kleine gemeinsame Farbklasse. Die gleichzeitige Auswahl, einschließlich gebrochen-linear gecharteter zweiter Träger, ist der fehlende mathematische Eingang. Keine neue große Aufzählung dazu begonnen.

## 6. Einordnung des verbleibenden Ebenenbereichs

Die Kette trägt jetzt für alle André-Sterne unter den expliziten MIX31- bzw. Hall-/regulär- oder Blockvoraussetzungen. Das allein schließt noch **nicht** alle André-Sternsysteme der Ordnung 49 aus. Insbesondere reine Dreiklassen-/Dickson-Halbierungen und gemischte Systeme unterhalb der garantierten Dichteschwelle ohne niedrigen passenden Anfang bleiben offen. Für die ursprüngliche Stärke-5-Folgerung müssen die notwendigen lokalen Familienbedingungen in allen relevanten Fastebenen erfüllt sein; das ist wie zuvor ein separater Eingang für S5/RA. Nichtlinearität ohne Additivität wird damit nicht pauschal ausgeschlossen.

Jenseits der André-Familie bleiben schon die nichtkoaxialen dreifachen Reguluswechsel aus §1.1, allgemein subreguläre Spreizungen mit mehreren nicht gemeinsam koaxialen Wechseln und beliebige weitere Translationsebenentypen einschließlich nicht als André ausgewiesener Fastkörper. Dickson in der hier betrachteten Halbierungs-Normform gehört dagegen zur André-Familie und ist **nicht** als externer Typ herauszurechnen. Keine Klassifikation oder Aufzählung der 1347 Ebenen.

## 7. Was sich ergibt (V)

1. Die Zweiträger-Starrheit ist nach B20 deutlich allgemeiner als Korollar 49′. In einer nächsten Runde sollte die Anfangsblockgröße statt einzelner Reguluskonfigurationen untersucht werden; ein 20er-Block genügt für *jede* André-Verteilung.
2. DD12 ist in der betrachteten lokalen Relaxierung scharf. Der nächste vernünftige Hebel ist eine Kopplung der drei vollständigen Steigungslisten mit gemeinsamem Nenner, nicht eine weitere kleine Verschärfung der Zeilenzellkapazitäten.
3. Der b=15-Rest reiner Halbierung verlangt mindestens zwölf spezielle Dickson-Drittträger und eine gemeinsame 15er-K-Bogenform. Die beiden gemeinsamen Achsen an jedem solchen Stern sind bereits Blockpunkte. Diese Information ist erheblich stärker als die bloße Zweifarb-Dichte und könnte einen separaten Inzidenzsatz ermöglichen.

## Reproduktion

ZIP mit den exakt angegebenen Quellen, Python-/C++-Prüfern, POSIX-run.sh (setzt PYTHONSAFEPATH selbst), SHA256SUMS und einer deterministischen Referenzausgabe ohne Zeiten. Die Matrixlisten werden zur Laufzeit neu erzeugt; kein externer Katalog. Standard C++17 und Python 3, keine Zusatzbibliotheken. Der Code `marks.cpp` und `dd.cpp` sind aus dem eigenen Vorgängerprüfpaket übernommen (DD-Kern unverändert). Auf die Zieltiefe12 werden alle Rohmarkenformen abgedeckt: die 40.772 Hauptformen und die zwei exakt per unabhängigem Bitmaskenvergleich ermittelten Zusatzformen. Der Ziel11-Gegenzeuge und die drei p5-Gegenzeugen werden separat literal geprüft. Die weitere Positivkontrolle ist der reguläre q-Bogen; die Paley-Probe und der nichtkoaxiale Dreierwechsel testen explizit falsche Verallgemeinerungen.

Abbruch nach der lokalen MP-Verschärfung, der neuen Körperblock-Geometrie und der Dichteprüfung. Keine André-Kappenregister, keine Katalogrechnung, kein Repo-Eingriff.

**Abschlussprüfung [N]:** `PYTHONSAFEPATH=1 sh run.sh` vollständig ausgeführt, Rückgabecode 0. SHA256SUMS, sämtliche Referenzausgaben und die erzeugten Normalformen-Hashes stimmten bytegleich; Ende `all checks OK`. Die zusätzliche Schwelle s=31 folgt aus der in §5.1 ausgeschriebenen elementaren Zählung; sie benötigt keine weitere Normalformenrechnung.
