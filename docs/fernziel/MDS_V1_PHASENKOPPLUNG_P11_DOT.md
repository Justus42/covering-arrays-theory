Außerhalb der Stufen, ungeprüft, kein Status.

# Obere MDS-Kante bei p = 11: Phasen, eindeutige Summen und der Viererquotient

26.12.2026 · Ein Ziel: V1 über den Halbkreuz-Anschluss. Repo nur gelesen; keine Lean-Formalisierung. Der parallele lokale Matrixtest wurde nicht bearbeitet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Schon eine affine fehlende Farbe, bis auf eine beliebige Symbolumbenennung, erzwingt ein lineares Zentrumssystem.** Damit widerspricht eine solche Farbe der zweimaligen Erweiterbarkeit. | Hergeleitet, mit Segre und dem übernommenen linearen Ausschluss | Alle ungeraden Primzahlen p ≥ 7 |
| Jede der 2p Fehlfarbenfunktionen eines echten Kandidaten muss nichtaffin sein, sogar nach Symbolumbenennung. Jeder Einzelindexträger hat mindestens 7 Frequenzen; jede Einzelfarbe mindestens 77. | Hergeleitet, mit Rédei | p = 11 |
| Der konkrete rationale Primalzeuge des Vorgängerberichts kann nicht von echten p-Phasen stammen (exakte Integritätsbedingung). Die zusätzlichen markierten phasenabgeleiteten Wahrscheinlichkeitstests werden jedoch sämtlich erfüllt. | Hergeleitet und nachgerechnet | p = 11; 168 960 Tests, 0 negative |
| **Fourier-Spann von Rang ≥ 4 ist unmöglich, falls alle aktiven Frequenzen in einer aktiven Permutationskarte Grad ≤ 6 haben.** | Hergeleitet und vollständig nachgerechnet; eindeutige Summen | p = 11, auch ohne Farben |
| **Rang 4 ist unmöglich, wenn im Fourier-Spann zu einer aktiven Permutationsfrequenz x auch x² und x³ liegen (mod Konstanten).** | Hergeleitet und vollständig nachgerechnet; 55 Restfälle eine Bahn; zwei unabhängige Volltests mit je 8 388 608 Trägermengen | p = 11, auch ohne Farben |
| Ein Rang-vier-Träger braucht mindestens zehn aktive projektive Frequenzrichtungen. | Hergeleitet | p = 11 |
| V1 und die ausschließliche Zugehörigkeit zu T_Q für echte Einzelfarben | Weiter offen | Weder Vollentscheidung aller Rang-vier-Räume noch Ausschluss der Ränge 5–9 |

**Kurzurteil:** Die Phasenidentitäten ergeben einen strukturellen Satz, nicht nur eine zusätzliche Energie-Ungleichung. Eine einzige affine fehlende Farbe reicht zur Gitterstarrheit. Weiter liefern die Eindeutigkeit von Summen im Faltungsprodukt und eine exakte Rechnung zwei neue, ganze Ausschlussfamilien bei r = 4. Das ist noch kein vollständiger Ausschluss von V1. Insbesondere wäre es falsch, den arithmetischen Ausschluss des konkreten alten LP-Zeugen mit dem Ausschluss seiner gesamten Relaxation zu verwechseln.

## 0. Eingänge und Notation

[Übernommen, gelesen] [MDS_V1_HALBKREUZ_P11_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_V1_HALBKREUZ_P11_DOT.md), §§1–3, auf main erneut gelesen; zugehöriger eigener Primalzeuge unverändert in den Prüfer übernommen. Weiterhin [MDS_OBERE_KANTE_PACKUNGEN_DOT.md §1.1–1.2](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_OBERE_KANTE_PACKUNGEN_DOT.md): lineares F genügt über Segre, Nr. 405 und Satz K zum Ausschluss von zwei Erweiterungen. [MDS_OBERE_KANTE_RELATIONEN_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_OBERE_KANTE_RELATIONEN_DOT.md) als Hintergrund zum letzten Erweiterungsschritt. Segres Ovaltheorem in PG(2,p), p ungerade, [Original](https://doi.org/10.4153/CJM-1955-045-x), wie im Vorgänger übernommen. Rédeis Richtungssatz für p nichtkollineare Punkte in AG(2,p) (mindestens (p+3)/2 Richtungen), wie im Vorgänger §2; [moderner Beweis](https://doi.org/10.1007/s00013-024-01979-x). Diese klassischen Sätze werden hier nicht neu hergeleitet.

Wie zuvor H={x in F_p^p: Σx_i=0}, f=1_F, F ein Halbkreuzkomplement der Dichte 1/p, aus einer gruppenaffinen Hülle. Duale Frequenzen sind p-Tupel modulo konstanten Vektoren; p=11, sofern nicht anders angegeben. Fouriertransformation mit Mittelwertnormierung; Produkt wird zur gewöhnlichen Faltung. F hat Abstand 3; eine erste Farbe a muss insbesondere auf den Dreierfasern bijektiv sein. Für den vollständig erweiterten Code müssen auf Abstand 3 beide Farben verschieden, auf Abstand 4 die Paare verschieden sein. Setze g_rs=f ζ^(r a+s b). Für f sind die nichttrivialen Frequenzen Permutationen aller p Werte; seine Nichtnullfrequenzen bilden vollständige projektive Strahlen. Letzteres folgt aus Galois: σ_c(ζ)=ζ^c schickt f̂(λ) auf f̂(cλ). Für g_r0, r≠0, gilt der gepaarte Typ T. Dessen Frequenzen mit Einzelindex i seien T_i. Für die anderen Farbe gilt dasselbe. Für die Perioden gilt F+1=F; die sichere Periode ist **keine** Annahme über die Farben.

## 1. Teilfrage 1: Phasenkopplung

### 1.1 Exakte Faltungsidentitäten

[Hergeleitet] Schreibe G_r=ĝ_r0, F̂=f̂, Π_i für die Fourierprojektion auf T_i, und U_i^r für die Fouriertransformierte von ζ^(r h_i^a). Die Fehlfarbe h_i^a ist auf F gleich a, außerhalb F die fehlende Farbe am Knoten i der Kantenfärbung. Nach dem Vorgänger gilt U_i^r=p Π_i G_r für r≠0. Gleichzeitig gilt punktweise:

```
f u_i^r = g_r0,
u_i^r u_i^s = u_i^(r+s),       u_i^0=1,
g_r0 g_s0 = g_(r+s),0.
```

Daraus folgen, einschließlich der Phasen, die Gleichungen

```
p F̂ * Π_i G_r = G_r,
p (Π_i G_r * Π_i G_s) = Π_i G_(r+s)       (r+s ≠ 0),
p²(Π_i G_r * Π_i G_(-r)) = δ_0.
```

Beispielsweise muss bei r+s≠0 jede Faltungssumme an einer Frequenz außerhalb T_i verschwinden, auch wenn dort einzelne Summanden ungleich null sind. Sie darf insbesondere nicht genau einen Nichtnullsummanden besitzen. Für beide Farben ist ferner die Gleichung ĝ_rs * ĝ_uv=ĝ_(r+u,s+v) nötig. Dies sind echte Bispektrumsbedingungen, keine Beziehungen nur zwischen Betragsquadraten. Die folgende Eindeutige-Summen-Regel benutzt dieselbe Phasenkopplung am Idempotenten f.

**Summenregel (S).** Sei P die Menge zulässiger projektiver Richtungen von f̂ (Permutationen), A die tatsächliche aktive Teilmenge. Sei w ein projektiver Punkt außerhalb A. Wenn genau ein ungeordnetes Paar verschiedener aktiver Richtungen eine Gerade durch w aufspannt, ist das unmöglich. Dabei zählen weder Strahlen, deren Gerade w nur als Endpunkt enthält, noch die Nullfrequenz.

Begründung: Wähle einen festen Nichtnullvertreter von w. Weil alle aktiven Strahlen vollständig besetzt sind, gibt es in zwei verschiedenen Strahlen genau eine Darstellung dieses Vertreters als Summe zweier Nichtnullvektoren, sofern w auf ihrer Geraden liegt und nicht Endpunkt ist. Ein einziges ungeordnetes Paar liefert genau zwei geordnete Summanden im Koeffizienten von F̂*F̂. Beide sind dasselbe von null verschiedene komplexe Produkt. Alle anderen Summanden fehlen, da w nicht aktiv ist. Wegen F̂*F̂=F̂ käme 0=2 F̂(λ)F̂(μ) heraus, unmöglich. Die Rechnung ist in Charakteristik null, auch wenn die Indizes in F_p leben. Es wurde insbesondere keine Unabhängigkeit von Phasen angenommen.

Regel (S) ist die Grundlage der beiden endlichen Ausschlüsse in §3.

### 1.2 Was der alte Primalzeuge besteht, und was er nicht bestehen kann

[Hergeleitet] Zunächst lassen sich aus den tatsächlichen Fehlfarben neue markierte Wahrscheinlichkeitsbedingungen ableiten. Für jede feste Verschiebung w und jede einzelne Farbe sind die Funktionen u_i^r und die verschobenen u_j^s bei i≠j für r,s≠0 orthogonal, da sich ihre Fourierträger nicht treffen (auch nach Galois). Die beiden Fehlfarbenwerte an diesen zwei Stellen sind also unabhängig und gleichverteilt. Dies ist stärker als die bloße gleichzeitige Verteilung von a(x),a(x+w) auf F.

Für den symmetrisierten Zeugen aus dem Vorgänger setze A(w)=ρ_00(w), B(w)=mittlere Einzelfarbenkorrelation, wie dort. B_i(w) ist die gleiche Charakterkorrelation, aber nur über Frequenzen mit Einzelindex i; Σ_i B_i=B. Wegen der gemeinsamen Skalierung sind diese Größen reell. Markiere einen Farbunterschied d=0 bzw. einen festen d≠0; schreibe c=p−1 bzw. c=−1. Nach Fourierinversion in der Farbe ergeben sich:

- R=(A+cB)/p²: Masse für x,x+w beide in F mit dem betreffenden Farbunterschied.
- X_i=1/p²+c B_i/p: Masse für x∈F und den Unterschied zwischen a(x), h_i(x+w).
- Y_j=1/p²+c B_j/p: entsprechend x+w∈F und den Unterschied mit h_j(x).
- M_ij=1/p für i≠j, M_ii=1/p+c B_i: Masse für den Unterschied der beiden Fehlfarben.

Die Formeln verwenden Mittelung über beide Farben, alle Nichtnull-Farbskalare und gewöhnliche Spaltenpermutationen, wie im Vorgänger. Bei der zweiten Formel etwa ist die Nichtnullcharakterkorrelation zwischen g und u_i genau B_i, da û_i=p Π_i ĝ. Die Masse der trivialen Charakterkomponente ist P(F)=1/p. Entsprechend ist die Autokorrelation von u_i gleich p B_i. Symmetrie w↦−w liefert Y_j in derselben Form. Auf beiden Zentren stimmen h_i und h_j mit a überein. Inklusion-Exklusion erzwingt daher

```
0 ≤ X_i−R ≤ (1−A)/p,
0 ≤ M_ij−X_i−Y_j+R ≤ 1−2/p+A/p.
```

Das sind die Wahrscheinlichkeiten bei genau einer bzw. keiner Zentrumsbedingung. Ich habe sie als zusätzliche, schwächere Folgen der Phasengleichungen getestet, nicht als Ersatz für deren vollständige Faltung.

[Nachgerechnet, exakt] B_i wird nach der markierten Stelle w_i berechnet. Für jede Frequenzbahn mit genau einem Einzelwert fixiere diesen Einzelwert an Stelle i und permutiere die übrigen zehn Komponenten. Die Wahrscheinlichkeit der Markierung ist 1/p. Der ganzzahlige DP zählt Skalarproduktnullen, wie im alten Prüfer, nun mit einer vorgegebenen Stelle; gemeinsame Nichtnullskalare ergeben erneut (p N_0−N)/((p−1)N). In allen 320 Klassen des periodischen Primalzeugen ergeben die 168 960 markierten Tests **keinen** negativen Wert. Die markierte Zweipunktprüfung allein reicht also nicht.

[Hergeleitet + nachgerechnet] Der **konkrete** Massensatz ist gleichwohl nicht mit echten p-Phasen verträglich, schon wegen cyclotomischer Integrität. Jeder unnormierte Fourierkoeffizient von g_r0 ist eine Summe von p-ten Einheitswurzeln, also algebraisch ganz. Das Betragsquadrat ebenfalls. Für die Masse b_L einer T-Bahn aus dem Vorgänger gilt damit

```
2(p−1) p^(2(p−1)−1) b_L ∈ Z.
```

Denn der Vorfaktor hebt die Normierung p/|H|² und die Mittelung über die 2(p−1) einzelnen Nichtnullcharaktere auf. Die verbleibende Summe algebraischer ganzer Zahlen ist invariant unter jeder Galoisabbildung (die multipliziert sowohl die Frequenzen innerhalb der Bahn als auch die Nichtnullcharaktere), also rational und damit ganz. Für p=11 ist der Vorfaktor 20·11^19. Keine zusätzliche Periodizität wird benutzt. Alle drei alten T-Massen verletzen die Bedingung, z.B. der Nenner 3 019 931 399 des dritten Gewichts ist teilerfremd zu 20·11^19. Der Prüfer testet die Brüche direkt.

**Grenze dieses Ausschlusses:** Er widerlegt den exakten alten rationalen Punkt als Realisierung, nicht die reelle Relaxation, nicht alle nahegelegenen Massen und auch nicht alle Punkte auf diesem feinen ganzzahligen Gitter. Für einen robusten Ausschluss müssten die Faltungen für dieselben einzelnen komplexen Koeffizienten erfüllt werden. Ein symmetrisierter Bahnträger ist nicht der ungemittelte aktive Träger einer einzigen Farbe bzw. eines einzigen F; ihn als solchen in eine Faltung einzusetzen wäre unzulässig.

## 2. Teilfrage 2: quadratischer Typ und die affine Farbe

### 2.1 Satz A: eine affine fehlende Farbe reicht

[Hergeleitet, mit Segre] Sei p≥5 ungerade prim und F ein Halbkreuzkomplement mit einer zulässigen Einzelfarbe. Falls diese Farbe nach einer Bijektion ihres Alphabets die Einschränkung einer affinen linearen Form auf H ist, muss F eine affine Hyperebene von H sein.

**Schritt 1.** Nach der Symbolumbenennung schreibe a(x)=ℓ·x+c auf F. Der additive konstante Faktor ist ohne Einfluss auf den Träger. Damit ist ĝ_10 eine Verschiebung von f̂ um ℓ. Da f̂(0)=1/p und jede aktive Permutationsfrequenz λ ihren ganzen Nichtnullstrahl trägt, müssen ℓ+tλ für alle t∈F_p zum Typ T gehören. Insbesondere besitzt ℓ einen einzigen Einzelwert und (p−1)/2 doppelte Werte.

Die p Punkte (λ_j,ℓ_j) haben verschiedene erste Koordinaten. Kollinearität dreier dieser Punkte würde für ein t einen Dreifachwert von ℓ+tλ liefern, verboten. Ergänze den vertikalen Fernpunkt; daraus entsteht ein Oval in PG(2,p). Nach Segre liegt es auf einem nichtausgearteten Kegelschnitt. Seine Gleichung hat wegen des vertikalen Fernpunkts die Form Z(aX+bY)+cX²+dXY+eY²=0. Auf X=1 trifft der Graph alle p Werte des Y-Koordinatenparameters. Falls b≠0, verschwindet a+bY bei einem solchen Wert, also auch der quadratische Rest. Dann ist der gesamte Kegelschnitt durch aX+bY teilbar, ein Widerspruch. Daher b=0,a≠0. Es folgt ℓ_j=Aλ_j²+Bλ_j+C mit A≠0; A=0 würde die Graphpunkte zu einer Geraden machen.

**Schritt 2.** Sei j_* der eindeutige Einzelindex von ℓ. Quadratische Ergänzung ergibt für jede aktive Permutationsfrequenz λ

```
ℓ_j−ℓ_j* = A (λ_j−λ_j*)².
```

Fixiere eine aktive Permutationsfrequenz λ⁰, subtrahiere ihren j_*-Wert und entsprechend bei allen anderen aktiven Frequenzen. Da F nichtleere echte Teilmenge ist, existiert mindestens eine solche Frequenz. Die p−1 übrigen Stellen sind durch die Doppelwerte von ℓ zu Paaren gruppiert. Innerhalb jedes Paars hat eine Permutationsfrequenz die zwei entgegengesetzten Werte. Durch eine gemeinsame Nichtnullskalierung jeder λ lässt sich A auf den Referenzwert A⁰ bringen: am ersten Nichtnullpaar ist das Verhältnis der beiden A ein Quadrat. Danach gilt an jeder Stelle λ_j=±λ⁰_j, und das Vorzeichen ist auf beiden Stellen eines Paars gleich. Somit liegen sämtliche aktiven Strahlen in der Menge der Signaturstrahlen

```
(±1, …, ±1) ∈ F_p^m / gemeinsame Skalierung, m=(p−1)/2,
```

wobei jede Koordinate mit dem entsprechenden Referenzwert λ⁰ multipliziert wird; j_* ist null. Das ist eine injektive lineare Einbettung des m-dimensionalen Paarraums in H* (Darstellung mit j_*=0). Es gibt 2^(m−1) Signaturstrahlen.

**Schritt 3 (eindeutige Summe im Signaturraum).** Angenommen, zwei verschiedene solcher Strahlen sind aktiv, mit Vorzeichenrepräsentanten u,v. Wähle η≠0,±1. Der Vektor w=u+ηv hat in seinen m Koordinaten beide Betragsklassen ±(1+η) und ±(1−η); hier meint Betragsklasse die Menge {z,−z} im Körper, nicht eine reelle Norm. Beide kommen vor, da u,v weder gleich noch entgegengesetzt sind. Sie sind verschieden und nichtnull. Daher liegt w nicht auf einem Signaturstrahl.

Jede Darstellung w=s a+t b mit Signaturvektoren a,b und s,t≠0 muss diese zwei Betragsklassen erzeugen. Insbesondere gilt { (s+t)²,(s−t)² }={ (1+η)²,(1−η)² }. Addieren und subtrahieren zeigt s²+t²=1+η² und s²t²=η². Somit {s²,t²}={1,η²}. Nach Vertauschung und Absorbieren der Vorzeichen in a,b darf man s=1,t=η setzen. Die Abbildung (ε,δ)↦ε+ηδ auf {±1}² ist injektiv. Daher ist a=u,b=v. Das ungeordnete Strahlenpaar ist eindeutig.

Nach (S) ist dies unmöglich. Folglich ist genau ein Permutationsstrahl aktiv. Fourierinversion macht f auf den Fasern der zugehörigen linearen Form konstant; wegen Dichte 1/p ist f genau der Indikator einer einzigen Faser. Ist 0∈F, handelt es sich um einen Unterraum. Ende.

[Nachgerechnet] Der unabhängige Signaturtest in controls.py enumeriert alle möglichen Paare und Koeffizienten für p=5,7,11,13. Insbesondere für p=11: 16 Strahlen, sämtliche 960 Fälle mit η≠0,±1 haben die eindeutige Darstellung. Bei η=1 treten dagegen Mehrfachdarstellungen auf, maximal acht; die Einschränkung an η ist wesentlich.

**Folgerung für V1** (übernommen: Ausschluss bei linearem F aus dem Vorgänger): Für p≥7 muss jede der beiden Farben eines echten Kandidaten nichtaffin sein, auch nach unabhängiger Umbenennung der Farbsymbole. Das beweist V1 für den ganzen affinen Farbzweig, selbst wenn F vorher als nichtlinear angenommen war. Für diese neue Folgerung werden keine Zahlen der Zweipunkt-LP benötigt.

### 2.2 Konsequenzen für echte Fehlphasen

[Hergeleitet] Wäre eines der h_i^a nach einer Symbolumbenennung eine affine Form auf H, dann auch seine Einschränkung auf F, also a, entgegen Satz A. Dasselbe gilt für b. Sogar ein einzelner projektiver Fourierstrahl für u_i^r ist ausgeschlossen: Dann hängt h_i nur vom Wert einer linearen Form ab; entlang einer Wurzelgeraden e_i−e_j ist h_i bijektiv. Letzteres folgt, weil für alle r≠0 die normierte Linienprojektion von u_i^r null ist (Einzelindex i), und die p Farbzählungen einer p-Punkt-Geraden folglich alle eins sind. Also ist h_i eine Umbenennung einer linearen Form, wieder unzulässig.

Weiter hat jedes u_i^r mindestens (p+3)/2 Fourierfrequenzen. Denn die Funktion h_i muss auf mindestens einer affinen Geraden nichtaffin sein: Affinität auf allen Geraden gibt die Mittelpunktsidentität und somit Additivität nach Subtraktion der Konstante über dem Primkörper. Auf einer nichtaffinen Geraden ist der Graph von r h_i nichtkollinear. Nach Rédei bestimmt er mindestens (p+3)/2 endliche Richtungen. Der Fourierkoeffizient bei einer solchen Steigung ist ungleich null, denn eine Summe von p Einheitswurzeln ist genau dann null, wenn jedes Symbol genau einmal vorkommt; dies wäre gerade die Nichtentstehung dieser Richtung. Die Fouriertransformation der Einschränkung auf eine Gerade ist für jede Frequenz die Summe der ambienten Koeffizienten mit derselben Auswertung an deren Richtung, mal ihre Anfangspunktphasen. Die Anzahl nichtverschwindender eingeschränkter Koeffizienten kann somit die Anzahl der ambienten Koeffizienten nicht überschreiten. Bei p=11 ist die untere Schranke sieben. Weil die elf Einzelindexträger in G_r disjunkt sind und U_i^r=p Π_i G_r, hat G_r mindestens 77 nichtverschwindende Koeffizienten. Insbesondere fällt der rein aus je einer Charakterphase pro Einzelindex zusammengesetzte Ansatz.

**Zur eigentlichen T_Q-Frage:** Für eine affine Farbe folgt T_Q bereits in Schritt 1; Satz A schließt diese Farbe im hypothetischen zweimal erweiterten Code sogar aus. Ich habe jedoch nicht gezeigt, dass jede echte *nichtaffine* Einzelfarbe ausschließlich T_Q trägt. Einzelphasen allein können das nicht liefern: für jedes nichtquadratische λ∈T_i ist ζ^(λ·x) eine echte p-Phase, deren sämtliche Potenzen den vorgeschriebenen Einzelindex und Typ T besitzen. Das ist kein Zeuge für ein gültiges F und keine Widerlegung der eigentlichen Frage; es zeigt, warum die individuellen Potenz- und Typbedingungen nicht genügen. Die Kopplung aller Einzelindexträger mit demselben f bleibt entscheidend.

## 3. Teilfrage 3: der Periodenquotient r=4

### 3.1 Exakter Faltungstest für Gruppen von Frequenzräumen

[Hergeleitet] Sei U der lineare Spann der aktiven Permutationsrichtungen von f̂. Er ist der Annullator der vollen Periodengruppe V. Bei p=11 liegt U im 9-dimensionalen Raum der Frequenzen mit Koeffizientensumme null modulo konstant. Normalisiere eine **aktive** Permutationsfrequenz λ durch Umordnung der gewöhnlichen Spalten zur Funktion x↦x auf F_11. Alle weiteren Frequenzen lassen sich eindeutig durch Polynome ohne Konstante und Grad ≤9 darstellen: Interpolation ergibt Grad ≤10, und die Koeffizientensumme null eliminiert den Koeffizienten von x^10. In der normierten Karte liegt x∈U und ist aktiv.

Für einen vorgegebenen Raum U bestimme P(U), die projektiven Permutationspolynome in U. Der aktive Strahlenbestand A⊆P(U) enthält x, spannt U auf und erfüllt (S). Daraus ergibt sich ein vollständig exakter **Ausschlussfilter** ohne unbekannte Fourierphasen:

1. Setze zunächst alle Paare der verschiedenen Punkte aus P als zulässig.
2. Für jeden projektiven Punkt w außerhalb P zähle die noch zulässigen Paare mit w auf ihrer Verbindungsgeraden. Ist für irgendein w genau eines vorhanden, kann dieses Paar nicht gemeinsam aktiv sein.
3. Streiche solche Paare gleichzeitig, wiederhole bis zur Stationarität.
4. Eine tatsächliche aktive Menge ist eine Clique des Restgraphen. Bei r=4 müssen insbesondere vier unabhängige aktive Richtungen einschließlich x eine Viererclique bilden.

Die Streichung ist induktiv sicher: Wenn beide Endpunkte eines gestrichenen Paars tatsächlich aktiv wären, wäre die andere nach (S) erforderliche Verbindung bereits als unmöglich erkannt worden. Das Verfahren ignoriert bewusst Gleichungen an P-Punkten, die nicht tatsächlich aktiv sind. Somit ist eine verbleibende Clique nur notwendig.

**Vollständiger Trägertest für ein kleines P:** Man kann diese Lockerung beseitigen, indem man alle A⊆P mit x∈A zählt und die Zahl der Paare für jeden Punkt außerhalb des jeweiligen A, auch innerhalb P, berechnet. Eine Eins ist verboten. Der Fourierwert selbst (Größe und Phase) wird immer noch nicht rekonstruiert. Fehlt bereits ein A von Rang vier, ist der Quotient vollständig ausgeschlossen, auch ohne Färbung.

### 3.2 Erste Familie: sämtliche aktiven Frequenzen von Grad höchstens sechs

[Nachgerechnet] Statt alle 4-Räume einzeln aufzuzählen, setze P gleich **allen** Permutationsrichtungen aus dem Polynombereich Grad≤6. Der Test bleibt gültig, denn er benutzt eine größere zulässige Frequenzmenge. Direkte Enumeration aller normierten Polynome ergibt 276 Punkte (die zweite, unabhängige Interpolation im nachfolgenden Teil bestätigt 276). In Grad≤5 sind es nur 12, sämtlich vom Grad≤3.

```
Paare: 37 950
Fixpunktfolge: 13 310, 5 225, 4 708, 4 268, 3 608, 2 398, 693, 506.
Im Fixpunkt: 55 Nachbarn von x; 209 Vierercliquen mit x.
Rang-vier-Vierercliquen: 0.
```

Dies ist ein Ausschluss beliebigen r≥4 **unter dieser Gradbedingung**. Denn jede Menge vom Rang≥4 mit x lässt sich zu vier unabhängigen Vektoren ergänzen, die eine Viererclique bilden müssten. Bei r=4 sind damit sämtliche 1 964 810 normierten Viererräume im sechsdimensionalen Polynombereich mit x ausgeschlossen. Die Zahl ist der Gaußsche Binomialkoeffizient [5 choose 3]_11, nicht die Anzahl inequivalenter Codes.

Bei Grad≤7 gibt die Vorstufe dagegen 2751 Permutationsrichtungen; im ersten (außerhalb P) Paarfilter fällt keines der 3 782 625 Paare. Diesen Pilot habe ich nicht als vollständigen Trägertest weitergeführt. Er zeigt konkret, warum die Erweiterung des globalen Gradfilters nicht direkt weiterträgt.

### 3.3 Zweite Familie: U enthält x, x², x³

[Hergeleitet + vollständig nachgerechnet] Betrachte alle vierdimensionalen U mit L=⟨x,x²,x³⟩⊆U, wobei x aktiv ist. Dies erlaubt insbesondere Frequenzen vom maximalen Grad neun, setzt nicht voraus, dass x² oder x³ selbst aktiv sind (x² ist keine Permutation).

Es gibt [6 choose 1]_11=177 156 solche Räume. Die Richtung der Koeffizienten in Grad 4,…,9 bestimmt U eindeutig. Wir können alle Räume mit mindestens einer Permutationsrichtung außerhalb L in einem einzigen Durchlauf finden:

- Wähle alle Permutationen der elf Werte normiert mit λ(0)=0, λ(1)=1, also genau 9!=362 880. Dies repräsentiert jede projektive Permutationsrichtung modulo Addition einer Konstante genau einmal.
- Interpoliere jede als Polynom, mittels der elf Polynome 1−(X−t)^10; diese sind die Indikatoren der Werte t. Der Grad-zehn-Koeffizient verschwindet.
- Für jede Richtung außerhalb L normiere den höchsten nichtnull Koeffizienten in Grad 4,…,9 auf eins. Die sechs normierten höheren Koeffizienten sind der Raum-Schlüssel; die drei niedrigeren (sowie die normierte vierte Richtung) sind die Koordinaten innerhalb U.
- Gruppiere identische Schlüssel. Jede Gruppe enthält genau alle hohen Permutationsrichtungen des jeweiligen U. Dazu gehören stets die gleichen zwölf Permutationsrichtungen in L. Räume ohne hohe Richtung können keinen aktiven Spann vom Rang vier besitzen.

Ergebnis: 152 537 nichtleere Schlüssel. Verteilung nach Anzahl der hohen Richtungen:

| Hohe Richtungen | Räume |
|---:|---:|
|1|40 073|
|2|53 570|
|3|31 570|
|4|19 206|
|5|5 885|
|6|1 672|
|7|220|
|8|275|
|12|55|
|24|11|

Der vorstehende Paarfilter mit Rang-vier-Cliquentest lässt genau 55 Räume übrig. Alle haben zwölf hohe und somit insgesamt 24 Permutationsrichtungen. Insgesamt 42 075 Rang-vier-Vierercliquen in diesen Räumen (765 je Raum).

**Symmetrie:** Alle 55 Räume sind *genau eine* Bahn. Der Repräsentant ist

```
U = ⟨x,x²,x³,x^5+x^7+x^9⟩.
```

Der Schlüssel ist 162393 bei Codierung der sechs höheren Koeffizienten als Basis-11-Zahl in aufsteigender Potenzreihenfolge. Jede affine Variablentransformation x↦a x+b mit a≠0 induziert eine Umordnung der elf gewöhnlichen Spalten. Sie erhält L, und die aktive Richtung x bleibt modulo Konstanten dieselbe Richtung. Nach Normierung des hohen Koeffizientenvektors entstehen genau die 55 Schlüssel; dies wird in controls.py mit der Binomialformel separat nachgerechnet. Ebenso wird P des Repräsentanten unabhängig durch direktes Durchlaufen der 1464 projektiven Frequenzen in F_11^4 berechnet: exakt dieselben 24.

**Exakte Restentscheidung:** Für diesen einen Repräsentanten wurden alle 2^23=8 388 608 Teilmengen seiner 24 Permutationsrichtungen mit x∈A durchlaufen. Regel (S) gilt nur bei

```
Rang 1:   1 Teilmenge,
Rang 3: 232 Teilmengen,
Rang 4:   0 Teilmengen.
```

Alle anderen Teilmengen besitzen mindestens einen inaktiven Punkt mit exakt einem aktiven Paar auf einer Sekante. Die beiden Prüfer verwenden unterschiedliche Rechnungen:
- support.cpp: Gray-Code-Durchlauf, Synchronisierung der Sekantenzähler bei jeder einzelnen Strahlaufnahme/-entfernung.
- support2.cpp: direkte Aufzählung derselben Bitmasken, für jeden Punkt erneutes Testen der enthaltenen Paare, Abbruch beim ersten verbotenen Einzelpaar.

Beide liefern dieselben Zahlen. Damit fällt der letzte Repräsentant und alle 55 Räume seiner Bahn. Zusammen mit den leeren Gruppen ist die Familie aller 177 156 Viererräume mit x,x²,x³ vollständig entschieden: **kein solcher Rang-vier-Periodenquotient kann aus einem Zentrumssystem stammen**, selbst ohne Farben. Diese Rechnung ist keine Suche nach einem zufälligen V oder nach lokal möglichen Gewicht-fünf-Wörtern.

### 3.4 Ein allgemeiner Preis für Rang vier und die genaue Grenze

[Hergeleitet] Unabhängig vom Polynomgrad braucht ein aktiver Rang-vier-Träger A mindestens zehn projektive Richtungen.

Angenommen |A|≤9. Wähle vier unabhängige aktive Punkte. Ihre sechs Paar-Geraden treffen einander nur in Basisendpunkten (bzw. sind windschief). Jeder weitere aktive Punkt kann somit höchstens eine dieser sechs Geraden zusätzlich besetzen. Bei höchstens fünf weiteren gibt es eine Gerade g mit genau zwei aktiven Punkten. Jeder der zehn anderen Punkte von g ist inaktiv und braucht nach (S) ein weiteres Paar. Ein solches Paar liegt vollständig außerhalb g und beide Punkte liegen in derselben projektiven Ebene durch g, sonst kann seine Verbindungsgerade g nicht treffen. Es kann höchstens einen der zehn Punkte decken. Die übrigen höchstens sieben aktiven Punkte zerfallen in mindestens zwei Ebenengruppen (Rang vier). Bei maximaler Gruppengröße vier sind höchstens binom(4,2)+binom(3,2)=9 Paare möglich. Also muss eine Gruppe mindestens fünf Punkte enthalten. Zusammen mit den zwei Endpunkten liegen dann mindestens sieben aktive Punkte in einer Ebene E, höchstens zwei außerhalb.

Wähle einen Außenpunkt b und einen Innenpunkt a so, dass die Gerade ab keinen zweiten Außenpunkt enthält (höchstens ein Innenpunkt wäre deshalb verboten). Die Gerade hat wieder genau zwei aktive Punkte. Eine Verbindung zweier Punkte von E erreicht nur a auf dieser Geraden, nicht einen der zehn anderen Punkte; ein Paar mit b erreicht nur b bzw. die ganze Gerade, auf der es keinen weiteren aktiven Punkt gibt. Nur Paare aus dem gegebenenfalls vorhandenen zweiten Außenpunkt und einem der übrigen Innenpunkte können die zehn Punkte decken. Das sind höchstens sechs Paare. Widerspruch, damit |A|≥10.

[Nachgerechnet, arithmetisch] Im gesamten summenfreien Dualraum (Dimension 9) gibt es nach Fixierung von x insgesamt [8 choose 3]_11=4 636 745 208 482 256 Viererräume. Die beiden oben vollständig ausgeschlossenen Familien überlappen in 133 Räumen; zusammen ergeben sie 2 141 833 normierte Viererräume. Diese Zahl bezieht sich auf linear normierte Räume, nicht auf verschiedene Isomorphieklassen von Zentren; sie ist ein sehr kleiner Teil der ganzen Klasse. **Es bleibt insbesondere keine vollständige Aufzählung aller Viererräume.** Der präzise verbleibende Fall: U spannt die aktiven Permutationsrichtungen auf, enthält eine aktive x; U liegt nicht ganz im Polynombereich Grad≤6, enthält nicht gleichzeitig x² und x³, und der aktive Strahlenbestand hat wenigstens zehn Punkte. Für andere aktive Permutationskarten gelten die entsprechenden notwendigen Bedingungen ebenfalls. Die Rang-vier-Zentren außerhalb dieser Familien und die Ränge 5–9 sind nicht entschieden. Selbst ein überlebender spektraler Träger wäre erst zu einem Indikator von Dichte 1/11 zu rekonstruieren, und danach wären die tatsächlichen Farben auf den 11^6 Elementen je Periodenfaser gemeinsam zu wählen. Diese letzte Wahl darf insbesondere nicht durch konstante Farben auf Periodenfasern ersetzt werden.

Literaturhinweis zum Hindernis (nicht als Eingang): Dinitz, [Full rank tilings of finite abelian groups (2006)](https://www.cs.cmu.edu/~mdinitz/tiling.pdf), Proposition 12 und Theorem 13 im Original gelesen, liefert vollrangige Faktorisierungen von F_p^4 für p≥5, aber nicht die hier benötigte Faktorisierung mit einem aufspannenden Faktor der Größe p. Die allgemeine Rédei-Eigenschaft ist ab Dimension vier also keine brauchbare Abkürzung. Das ist kein Gegenbeispiel zur Halbkreuzvermutung.

## 4. Reproduzierbarkeit

Das ZIP enthält Quellen, den alten Primalzeugen, vollständige Referenzdaten der markierten Zählungen und der 55 Rest-Raumschlüssel. run.sh verwendet nur POSIX sh, Python 3 (Standardbibliothek) und einen C++17-Compiler. Es vergleicht alle Ausgaben mit den beigelegten Referenzen. Der volle Lauf mit PYTHONSAFEPATH=1 endete mit Rückgabecode 0 und identischen Referenzen, in 21,426 Sekunden. Beide Trägerenumerationen laufen vollständig, keine Zufallsfilter. Gegenproben: alternative Trägeraufzählung, unabhängige Normierung und Interpolation, direkte Projektivpunktaufzählung beim Repräsentanten, Signatur-Eindeutigkeit mit bewusst fehlerhaftem η=1 als Gegenprobe. Die Rechnung der 168 960 markierten Wahrscheinlichkeiten verwendet Fraction; die übrigen Rechnungen nur exakte Ganzzahlen und F_11-Arithmetik. Keine Lean-Ausführung. Die klassischen Eingänge und der lineare MDS-Ausschluss wurden übernommen, nicht hier neu formalisiert.

## Was sich ergibt

1. **Ein wirklich anderer Weg:** Statt zu erzwingen, dass alle Einzelfarbenfrequenzen quadratisch sind, genügt für V1 eine affine fehlende Farbe, auch nach Umbenennung. Es genügt sogar, eine einzige Fehlfarbe h_i auf eine bijektiv umbenannte lineare Form zu zwingen. Die neue Summenregel erklärt, warum das aus der Phasenkopplung folgt.
2. Bei r=4 würde ich als Nächstes eine **notwendige Inzidenzstruktur** im Permutationsstrahlenbestand erzwingen, die einen Raum in die zweite exakt entschiedene Familie bringt (nach mindestens einer aktiven Permutationskarte). Der aktuelle vollständige Quotiententest für die Familie liefert ein scharfes Ziel, nicht aber diese strukturelle Reduktion.
3. Der alte rationale Zeuge ist nicht echt realisierbar, doch die markierten Zwei-Punkt-Prüfungen sind zu schwach. Nicht noch mehr unmarkierte Energiemomente, sondern eindeutige Summen der tatsächlichen Fourierträger und die gemeinsamen Faltungsidentitäten sind der aussichtsreichere Hebel.
