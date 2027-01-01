# Lemma Z – Methodenpilot: binäre Polarisation und Spektralpreis unabhängiger Kopien

OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert), 01.01.2027. Nur lesend, keine Repo-Änderung. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| P1: exakte Spektralformel für UND zweier unabhängig symbolumbenannter Familien | H/N | jeder Hammingwürfel, beliebige Alphabete, beliebige tatsächliche Teilmengen |
| P2: bei nahezu vollem obersten Spektrum kostet UND asymptotisch Anteil 1−e⁻¹ der Masse | H | q→∞, q freie Koordinaten; insbesondere massetypische schwere Schatten am Rand 4 |
| P3: UND und ODER im Mittel verteuern den bisherigen Schattenpreis strikt | H/N | bei E(f)<p/2; exakte Identität allgemein |
| P4: vielkopierte ODER-Verstärkung erzeugt einen positiven nichtkonstanten Spektralverlust | H/N | Kp→λ>0, nahezu oberstes Spektrum, q Achsen |
| P5: min/max der Überschussmarginalen verletzt gemeinsame Dreierschnittbilanz | H/N | selbst bei echten geradeneinfachen blockierenden Arrays; vollständige q=2-Gegenprobe |
| Allgemeiner Ausschluss Rand 4 | V, offen | dieser Pilot schließt unabhängige Polarisation als Beweismechanismus aus, nicht korrelierte gezielte Kopien |

**Urteil zuerst.** Der direkte Transfer von BinaryPolar funktioniert nicht. Das Hindernis ist nicht nur, dass die beiden neuen Objekte möglicherweise keine Arrays mehr sind. Schon auf der Ebene des entscheidenden Schattenfunktionals der letzten RC-Berichte erzeugen unabhängige AND-/OR-Operationen einen exakt bestimmbaren falschen Spektralanteil. Die Formel P1 ist ein allgemeines, neues Werkzeug in unserem Modell; sie erlaubt zugleich einen präzisen Preis für jede zufällige Überlagerungsstrategie. Außerdem gibt es einen kleinen echten Gegenzeugen, bei dem schon die gemeinsamen Projektionen des vermeintlichen polarisierten Arrays nicht existieren können. Es gelingt kein Ausschluss des Randes 4.

## 0. Quellen [Ü]

OpenAI/math [a2bbc6fd](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185): [BinaryPolar.lean](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/LinearAlgebra/Langlands/BinaryPolar.lean), Struktur `BinaryPolar`, Lemma `approach`. Gelesen: Aus einem Test (p,r) werden zwei Tests mit Erfolg p² und 2p−p², deren Kosten zusammen höchstens 2r sind. Unter der zusätzlichen unteren Kostenschranke wird ein günstiges Verhältnis bis nahe p=1 transportiert. Diese beiden Abschluss- und Kostenhypothesen sind der wesentliche Inhalt, der für Lemma Z erst zu zeigen wäre.

CA [3ee527233be6defbae6dccad0f418f434a886c3a](https://github.com/Justus42/covering-arrays-theory/commit/3ee527233be6defbae6dccad0f418f434a886c3a), #935: `LEMMA_Z_RAND4_ASTRA.md`, `LEMMA_Z_GLOBAL_ASTRA.md`, `LEMMA_Z_KONTEXT_SCHATTEN_DOT.md`, `LEMMA_Z_RC_DOPPELLOCH_DOT.md`, Nachträge 419–421, 425. Die Rand-4-Eingänge (kleiner Schattenrest, schwere Flächen, reguläre Ports) sind übernommen, nicht neu hergeleitet. Neuer Nachtrag 425 verschärft die gemeinsame besetzte/leere Pfadhäufung, die eigentliche Grenze bleibt offen. Der frühere BP-Gegenzeuge ist eine wohldefinierte Teilmenge, kein globaler blockierender Rand-4-Zeuge.

## 1. P1 – exakter Polarisationstransport des ANOVA-Spektrums [H]

Alle Normen in diesem Bericht verwenden die uniforme Wahrscheinlichkeit auf X=[q]^m. Für U⊆[m] sei
```
P_U = ∏_{i∉U} E_i ∏_{i∈U}(1−E_i),
```
wobei E_i mittelt. Achtung: U bezeichnet hier die **nichtkonstanten** Achsen (umgekehrte Indexkonvention zu RAND4). Setze P=P_[m] und e_U(f)=‖P_U f‖². Für f=1_A ist Σ_U e_U=p=|A|/q^m, e_∅=p². E(f)=‖(1−P)f‖²=p−e_[m].

Wähle unabhängig in allen Achsen zufällige gleichverteilte Symbolpermutationen, unabhängig für f und g. Bezeichne die daraus resultierenden Zufallsfunktionen mit F,G. Die Kovarianz (hier unzentrierte Zweitmomentfunktion) jeder zufälligen Kopie ist
```
C_f(x,y) = E[F(x)F(y)]
         = Σ_U e_U(f) ∏_{i∈U} k(x_i,y_i),
k(a,b) = (q·1_{a=b}−1)/(q−1).
```
Begründung: Der Mittelungsoperator über die unabhängigen Symbolpermutationen auf einer Achse unterscheidet nur a=b und a≠b. Auf dem konstanten Raum ist seine Kovarianzfunktion konstant; auf dem mittelwertfreien Raum bestimmt die Spur den Faktor der normalisierten Projektionsmatrix k. Verschiedene Achsensupports haben keine gemischten Beiträge (eine Achse liegt nur auf einer Seite und mittelt dort zu null). Die Projektion auf alle Achsen liefert e_U als Normspur. Äquivalent folgt die Formel durch zweimalige Mittelung und Inversion der Marginalen. k(a,a)=1.

Unabhängigkeit gibt C_FG=C_f C_g punktweise. Auf einer gemeinsamen nichtkonstanten Achse gilt exakt
```
k² = 1/(q−1) + (q−2)/(q−1)·k.
```
Setze b=(q−2)/(q−1). Beim Produkt zweier Supportterme U,V können einzelne Achsen aus U∩V konstant werden; Achsen aus der symmetrischen Differenz bleiben nichtkonstant. Für das oberste Spektrum müssen U∪V=[m] und alle Achsen in U∩V nichtkonstant bleiben. Somit

**P1:** `E_random ‖P(FG)‖² = Σ_{U∪V=[m]} e_U(f)e_V(g)b^{|U∩V|}`.

Allgemeiner trägt das Paar (U,V) zum Support (U∪V)\Z, Z⊆U∩V, genau `e_U(f)e_V(g) (1−b)^|Z| b^{|U∩V|−|Z|}` bei. Das ist eine explizite Markov-Kopplung der Spektralbilder. Sie gilt auch für q=2, mit b=0 und 0^0=1. Kein asymptotischer Schritt.

## 2. P2/P3 – Rand-4-Schatten sind unter Polarisation nicht stabil [H/Ü]

Für eine Orientierung ab des hypothetischen Rand-4-Arrays ist f der Indikator der schweren ab-Flächen, projiziert auf q freie Koordinaten. Der bekannte Schattenrest aus Nr. 457/KONTEXT_SCHATTEN ist insgesamt o(H). Daher gilt für jede Auswahl massetypischer Orientierungen e_top/p=1−o(1), m=q; außerdem p≤H/B=O(1/q)→0. Wähle eine solche Orientierung und zwei unabhängige gleichverteilte Relabelings derselben echten Familie. Dann liefert P1:

```
b^q e_top² ≤ E_random ‖P(FG)‖² ≤ b^q e_top² + p² − e_top².
```

Der zweite Term ist o(p²). Weil b^q→e⁻¹, erhält man **P2**:
```
E_random E(FG) / p² → 1−e⁻¹.
```
Die Masse des UND-Objekts im Mittel ist p². Es besitzt in Erwartung also einen Anteil ≈0,6321 falschen Spektrums, obwohl beide Eltern nur o(p) falschen Anteil tragen. Dies ist ein Verhältnis der Erwartungswerte, keine Aussage über jeden einzelnen Relabeling-Ausgang. Auch der konstante Anteil der AND-Familie ist hier vernachlässigbar in Erwartung, wenn keine extremen Überlappungen angenommen werden müssen: P2 misst den gesamten Komplementanteil einschließlich Konstanten, genau wie der Rand-4-Eingang. Es wird keine Aussage über dessen exakte nichtkonstante Zerlegung behauptet.

Für die **beiden** Tests setze H=FG, J=F+G−FG. Beide sind Indikatoren. Da 1 im Komplement von P liegt, gilt mit Q=1−P (nur in dieser Rechnung, nicht der Größenparameter B/q²):
```
E_random <QF,QG> = p²,
E_random <QH,QF> = p E(f),
E_random <QH,QG> = p E(f).
```
Die letzten Gleichungen folgen aus bedingter Erwartung bei festem F bzw. G. Expansion der Quadrate ergibt exakt

**P3:** `E_random [E(H)+E(J)]−2 E(f) = 2[p²+E_random E(H)−2p E(f)]`.

Insbesondere strikt positiv bei E(f)<p/2, in der Randlage asymptotisch `(4−2/e)p²`. Das ist die entgegengesetzte Richtung zur Kostenbedingung in BinaryPolar. Auch ein subadditiver Vergleich des Schattenpreises ohne jeden numerischen Faktor wird damit im Mittel widerlegt. Die Formel schließt nicht aus, dass gezielt korrelierte Kopien einzelne gute Paare liefern. Deren Konstruktion wäre aber gerade eine neue globale Kopplung, nicht das zitierte freie Polarisationstheorem.

## 3. P4 – Verstärkung mit sehr vielen Kopien ist ebenfalls nicht kostenlos [H]

Man könnte nach dem Scheitern des UND alle Hoffnung auf viele ODER-Kopien setzen. Hier ergibt sich ein zweiter unabhängiger Test, der sogar den unvermeidbaren konstanten Anteil korrekt abzieht.

Sei q→∞, m=q, p→0, e_top/p→1; Kp→λ∈(0,∞). Für K unabhängige Relabelings sei U das Vereinigungs-Indikator. Sein Komplement ist das Produkt der K Komplementindikatoren. Jeder Komplementindikator hat Spektralmasse (1−p)² auf dem leeren Support, die unveränderten e_U(f) auf nichtleeren Supports. Die Gesamtmasse ist 1−p. Alle Terme mit einem nichtleeren, nichtvollen Support dürfen für die obere Spektrummasse mit Gesamtfehler höchstens
```
K [p−p²−e_top] (1−p)^(K−1) = o(1)
```
verworfen werden (Union bound über die erste solche Wahl). Es bleibt die binomiale Expansion mit ℓ vollen Supports und K−ℓ konstanten. Auf einer Achse ist
```
k^ℓ = c_ℓ + (1−c_ℓ) k,
c_ℓ = [1+(q−1)(−1/(q−1))^ℓ]/q.
```
Das folgt schon aus den zwei Werten von k. Bei ℓ=1 ist c₁=0, bei jeder festen ℓ≥2 ist q c_ℓ→1. Die volle Spektrummasse des Produkts (und damit der Vereinigung, da P1=0) ist folglich

```
sum_{ℓ=1}^K binom(K,ℓ) (1−p)^{2(K−ℓ)} e_top^ℓ (1−c_ℓ)^q + o(1)
  → e^(−2λ) [λ+e^(−1)(e^λ−1−λ)] = A(λ).
```

Der Grenzübergang ist durch Beschränkung auf endlich viele ℓ und danach die gleichmäßig gegen null gehende binomiale/Poisson-Restmasse gerechtfertigt: die positiven Gewichte sind durch (1−p)^K times eine Binomialverteilung mit Erfolgsparameter ≤p/(1−p) dominiert (oder direkt durch (Kp)^ℓ/ℓ!, bei beschränktem Kp).

Die erwartete Vereinigungdichte ist r=1−e^−λ im Limes. Um den **nichtkonstanten** Spektralverlust zu beurteilen, braucht man die erwartete quadrierte Dichte, nicht bloß das Quadrat der erwarteten Dichte. Dieselbe Expansion für den leeren Support liefert: bei ℓ=0 konstante Masse (1−p)^{2K}→e^−2λ, bei jedem festen ℓ≥1 ist c_ℓ^q→0; die restlichen Terme sind o(1). Somit hat die Dichte Varianz o(1), ihr Quadrat konvergiert im Mittel zu r². Der erwartete nichtkonstante Komplementanteil von U konvergiert zu
```
r(1−r)−A(λ)
 = (1−e⁻¹) e^(−2λ)(e^λ−1−λ) >0.
```
Bei λ=1 sind das rund **26,424 % der nichtkonstanten Gesamtvarianz**. Auch nach Abzug der unvermeidbaren konstanten Komponente ist die beliebte unabhängige ODER-Verstärkung also nicht randstabil. Das ist eine quantitative Obstruktion gegen zufällige Schattensuperposition, nicht gegen jede denkbare deterministische Packung.

## 4. P5 – echte gemeinsame Marginalen: unabhängige Falle [H/N]

Die Spektralkosten allein erklären nicht die globale Hürde. In einem echten geradeneinfachen blockierenden Array bezeichne e_F=|S∩F|−1 den Überschuss der Zweifläche. In einem Dreierschnitt C gilt für jede der drei Richtungen die gleiche Summe k_C=|S∩C|−q der Überschüsse. Für zwei Arrays A,B mit e,f würde ein punktweises Minimum je Orientierung im Schnitt ergeben
```
sum min(e,f) = (k_C(A)+k_C(B)−‖e−f‖₁)/2.
```
Das ist nur dann gemeinsamer Überschuss, wenn alle drei L1-Abstände gleich sind. Für das Maximum genau dieselbe Voraussetzung. Diese notwendige Bedingung fällt bereits im kleinsten echten Beispiel.

Vollständig nachgerechnet: alle 2^16 Wortteilmengen von [2]^4, Mindestabstand ≥2 und Überdeckung aller Zweiprojektionen. Es gibt 42 solche Arrays, Größen 5:16, 6:8, 7:16, 8:2. Über alle gleichgroßen geordneten Paare und alle 3-Schnitte gibt es 1152 Fälle mit ungleichen Minimumsummen. Expliziter Zeuge (je 6 Wörter):
```
A = {0011,0101,0110,1001,1010,1100},
B = {0010,0100,0111,1000,1011,1101}.
```
B ist A mit letzter Koordinate vertauscht. Im Schnitt mit zweiter Indexkonvention des Programms T=(0,1,3), Koordinate 2 fest auf 0, lauten die drei Überschussvektoren A: (0,1),(0,1),(0,1); B: (0,1),(0,1),(1,0). Minima haben Summen 1,1,0. Maxima haben Summen 1,1,2. Kein echtes Wortarray kann eines dieser beiden polarisierten Überschusssysteme realisieren. Man muss nicht einmal die Linien-Eindeutigkeit oder Kugelmomente testen.

Auch direktes kartesisches Vergrößern der Wortarrays ist kein Ausweg: das Produkt zweier Geradeneinfach-Blocker mit je zwei ausgelassenen Achsen blockiert im Allgemeinen nur nach Weglassen von vier Achsen (je zwei pro Block). Die für Lemma Z verlangte Zweiflächenblockierung des Produkts würde beispielsweise bei beiden ausgelassenen Achsen im ersten Block volle Wortüberdeckung im zweiten Block erzwingen. Ein geradeneinfaches nichttriviales zweites Array ist keine volle Wortmenge.

## 5. Rechnerische Kontrollen [N]

`check.py` berechnet die vollständige ANOVA-Verteilung aus Projektionshäufigkeiten per Möbius-Inversion (rationale Zahlen). Unabhängige vollständige Relabelings: q=2,m=3 (8), q=3,m=3 (216) mit echten Paritätsmengen. P1 und P3 jeweils exakt gleich der direkten Durchschnittsrechnung. Die Polynompowers für ODER4 werden separat via Supportrekursion bestimmt.

Frühere BP-Proben (explizite Teilmengen, nicht globale Rand-4-Arrays): q=4,m=4 (32 Wörter), q=9,m=3 (54), q=16,m=4 (1536). Relative UND-Verluste 0,5964506 / 0,2886767 / 0,2240913. Die letzten zwei m sind absichtlich kleiner als q; sie sind keine asymptotischen Rand-4-Daten. Die idealisierte top-konzentrierte Binomialrechnung bei q bis 4096 illustriert P4, ist keine Konstruktion einer solchen realen Menge. Ihr nichtkonstanter Limitverlust 0,2642411 folgt aus der hergeleiteten Formel. Die Näherungswerte sind im Prüfer ausdrücklich von den exakten Rechnungen getrennt; die Referenz ist deterministisch. Zwei unabhängige Gegenproben: volle Gruppenmittelung sowie vollständiges q=2-Marginalregister.

## 6. Was sich ergibt [V]

1. P1 ist ein verwendbarer quantitativer Filter für vorgeschlagene zufällige Überlagerungen von Schattenkarten (auch BP/KM und Permutationskarten). Wer nur Rand-4-Spektralverlust jeder einzelnen Karte kontrolliert, hat noch keine Aussage über die Kopplung der Kopien. Die fehlenden Achsen werden in der spektralen Faltung explizit bezahlt.
2. **Offener nächster Schritt:** Bei einer echten Rand-4-Folge die gemeinsame Verteilung der Kopien nicht künstlich unabhängig, sondern durch die realisierten Porttransporte bestimmen. Gesucht wäre ein Untermaß an unabhängiger Mischung auf Ω(q) Achsen, das P1/P2 auch dann noch in eine positive L2-Schranke überführt. Die bisherigen Agreement-Gegenmodelle zeigen, dass diese Unabhängigkeit nicht aus kleinen lokalen Marginaltests folgt.
3. Kein weiterer direkter BinaryPolar-Pilot ohne neuen Kopplungssatz. Die Methode setzt genau jene Closure-/Kostenrelation voraus, die P2–P5 als unzulässig identifizieren. Z bleibt offen. Keine Lean-Ausführung, keine unabhängige Gegenlese dieser Ergebnisse.

ZIP: POSIX run.sh, SHA256SUMS, Prüfer und Referenz. `PYTHONSAFEPATH=1 sh run.sh` lokal Code 0.
