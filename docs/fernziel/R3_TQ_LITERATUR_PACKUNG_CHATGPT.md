# Literaturwache: Packungs-Stabilität in lateinischen Hüllen

**Datum:** 14.12.2026. **Status:** Literaturrecherche; eigene Folgerungen in §3–4 ungegengelesen, kein neuer Repo-Status.

**Lesestand:** [b740d678f4febdb140aee96267701318253ab942](https://github.com/Justus42/covering-arrays-theory/commit/b740d678f4febdb140aee96267701318253ab942), Branch main. Gelesen: [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/AUFTRAG_CHATGPT_LITERATUR_PACKUNG.md), [Abnahme, Nachträge 33–34](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md), [Stufe 4, §§0–3, 7](https://github.com/Justus42/covering-arrays-theory/blob/b740d678f4febdb140aee96267701318253ab942/docs/fernziel/claude/R3_TQ_STUFE4_FABLE.md).

## 0. Ergebnis

**Kein direkter Beweis für vc(S) ≤ C e mit dimensionsunabhängigem C gefunden.** Die Recherche wurde nach elf einschlägigen, anhand der angegebenen Textstellen geprüften Arbeiten beendet. Das ist keine erschöpfende Prioritätssuche und kein Beweis, dass ein solcher Satz nicht existiert.

Der nächstliegende veröffentlichte Satz ist Best–Marbach–Stones–Wanless, Theorem 2: Für lateinische Quadrate (unser r=3) gilt vc ≤ 3e. Seine Beweismethode liefert in höheren Dimensionen gerade die bereits bekannte Schranke vc ≤ binom(r,2)e. Ein zweites brauchbares Werkzeug ist Potapovs Untergrenze für die Größe von Latin-Bitrades: Zwei verschiedene volle Transversalen derselben Hülle unterscheiden sich in mindestens 2^(r−2) Punkten pro Seite. Das ist Trennung, keine Reparatur.

Die allgemeinen Hypergraph-Matching-Sätze helfen nicht unmittelbar. Das Problem ist nicht ein großes Matching im regulären Umgebungshypergraphen L, sondern ein großes Matching innerhalb der vorgegebenen Kantenüberdeckung S, deren mittlerer Knotengrad nahe eins liegt. Eine abstrakte lineare, gleichklassige, partite Überdeckung kann schon bei e=1 den gesamten Faktor binom(r,2) benötigen (§3).

**Eigener kleiner Fortschritt (§4):** Bei e=1 und linearer Summenhülle über F_q, r≥4, gibt es nur zwei mögliche Werte: vc=1 oder vc=binom(r,2). Die zweite Alternative ist damit noch nicht realisiert. Sie verlangt, dass alle Doppelflächen durch ein gemeinsames fehlendes Zentrum c∈L laufen. Für r=4 wäre also vc=6, nicht vc=3. Das konzentriert die in Stufe 4 vorgeschlagene e=1-Suche auf eine scharf definierte Defektkonfiguration.

## 1. Übersetzung der Frage

Setze n=q^(r−2), k=binom(r,2). In einer lateinischen Hülle L⊆[q]^r trifft jede Achsengerade L genau einmal. Eine 2-Fläche in L ist die Menge der Punkte von L bei Fixierung aller Koordinaten außer einem Paar i,j. Für jeden der k Typen gibt es n disjunkte Flächen. Eine Überdeckung S⊆L trifft jede; |S|=n+e. Der Konfliktgraph auf S verbindet Punkte im Hamming-Abstand 2. Seine Unabhängigkeitszahl α(S) ist die größte enthaltene Packung. vc(S)=n+e−α(S). Eine volle Transversale hat Größe n. Falls τ(S)=min_T |T∖S| über volle Transversalen T existiert, gilt vc≤e+τ; die Umkehrung braucht eine Erweiterung einer Teilpackung, die nicht allgemein gegeben ist.

Die gesuchte dimensionsuniforme Aussage ist äquivalent zu α(S)≥n−(C−1)e. Schon ein uniformer Faktor o(r) im gewichteten Schnittmittel würde nach Folgerung 5.2 der Stufe 4 Z-T liefern. Bei r=q ergäbe ein absolutes C die Schranke s≥(q−1)b/[1+Cq(q−1)]. Die oberste Stufe r=q+1 hat keine volle Transversale; die dortige Packungsbarriere ist kein Gegenbeispiel zur auf r≤q eingeschränkten Vermutung.

## 2. Geprüfte Literatur (11 Arbeiten)

### 1. Best, Marbach, Stones, Wanless — Covers and partial transversals of Latin squares

*Designs, Codes and Cryptography* 87 (2019), 1109–1136. [DOI 10.1007/s10623-018-0499-9](https://doi.org/10.1007/s10623-018-0499-9), [arXiv:1712.02460](https://arxiv.org/abs/1712.02460).

**Theorem 2:** Jede Überdeckung eines lateinischen Quadrats der Ordnung n mit n+a Zellen enthält eine partielle Transversale von Defizit höchstens 2a (falls die resultierende Größe positiv ist). **Theorem 1:** Eine partielle Transversale mit Defizit d ist in einer Überdeckung mit n+ceil(d/2) Zellen enthalten. **Theorem 3:** Bezeichnet a den minimalen Überdeckungsüberschuss, so ist das minimale Defizit einer partiellen Transversale 2a oder 2a−1 (bei a=0 natürlich 0).

**Übertragung:** Das Quadratsmodell mit Zeile, Spalte, Symbol ist exakt r=3. Aus Theorem 2 folgt α≥q−2e, also vc≤3e. Der Beweis nimmt drei n-elementige Repräsentantensysteme innerhalb der Überdeckung und schneidet sie. Mit k statt drei Systemen verliert man bis zu ke Punkte: genau unsere bekannte Schranke. Die Konfliktgraphen für kleine Überdeckungen werden im Artikel ausdrücklich untersucht; das Muster getrennter Konflikte ist relevant.

**Urteil:** Direkte Antwort für r=3, keine Verbesserung für wachsendes r. Erste Zitierquelle für die Fragestellung; kein Anspruch auf Neuheit der r=3-Schranke.

### 2. Gentle, Horsley, Wanless — Excess coverage arrays and Levenshtein's conjecture

*Designs, Codes and Cryptography* 93 (2025), 5257–5269. [DOI 10.1007/s10623-025-01722-9](https://doi.org/10.1007/s10623-025-01722-9).

**Lemma 11:** In einem excess coverage array CA_X(v(v+1);2,k,v) des dort definierten Typs (konstante Symbolpaare zweimal, nichtkonstante einmal) liegt ein orthogonales Array vom Index 1 genau dann, wenn für jedes Symbol eine entsprechende konstante Zeile vorhanden ist. **Lemma 13:** Für k≥5 lässt sich aus einem solchen Array, das kein entsprechendes OA enthält, eine Spalte entfernen, sodass die Nichtenthaltungs-Eigenschaft erhalten bleibt. Für k=4 zeigt die Arbeit in Fig. 3, dass diese Reduktion nicht allgemein gilt.

**Übertragung:** Dies ist die engste neuere CA-Literatur zur Frage, wann ein leicht überdeckendes Array eine exakte Teilstruktur enthält. Für unser r=4 ist die Stärke 2, aber hier ist e=v und das Überschussmuster ist vorgegeben; die Zeilen müssen nicht in einer gemeinsamen linearen Summenhülle liegen. Die Nichtenthaltung eines OA ist zudem nicht gleichbedeutend mit großem vc: eine fast volle Packung kann trotzdem existieren.

**Urteil:** Werkzeug: Überschussmuster und erzwungene Löschzeilen untersuchen; kein Satz für beliebige S und kein Gegenbeispiel zur linearen Vermutung. Die Unterscheidung zwischen Enthaltensein eines OA und Enthaltensein einer großen Teilpackung ist wesentlich.

### 3. Potapov — Multidimensional Latin bitrades

*Siberian Mathematical Journal* 54 (2013), 317–324. [DOI 10.1134/S0037446613020146](https://doi.org/10.1134/S0037446613020146), [Autoren-PDF](https://old.math.nsc.ru/~potapov/SMJ13.pdf).

**Proposition 2:** Ein nichtleerer Unittrade in einem n-dimensionalen Hamming-Graphen hat mindestens 2^n Punkte. Die symmetrische Differenz zweier verschiedener MDS-Codes mit Mindestabstand 2 ist ein bipartiter Unittrade: Jede Achsengerade enthält null oder zwei Differenzpunkte.

**Übertragung (eigene Folgerung):** Punktiere eine feste Koordinate der gemeinsamen Hülle L. Dies ist injektiv auf L. Eine volle Transversale in L wird zu einem Abstand-2-MDS-Code der Länge r−1 und Größe q^(r−2). Für verschiedene volle Transversalen T₁,T₂ in L gilt folglich |T₁△T₂|≥2^(r−1), also |T₁∖T₂|≥2^(r−2). Insbesondere kann es höchstens eine volle Transversale T mit |T∖S|≤t geben, sofern e+2t<2^(r−2): Denn ihre Vereinigung mit einer zweiten solchen Transversale hätte einerseits mindestens n+2^(r−2), andererseits höchstens |S|+2t Punkte.

**Urteil:** Starkes Werkzeug für Trennung, Eindeutigkeit und Switching. Beweist nicht, dass eine nahe volle Transversale oder überhaupt eine große Teilpackung existiert. Für den kleinen-Überschuss-Bereich ist die exponentielle Trennung dennoch interessant.

### 4. Krotov, Potapov — On multifold MDS and perfect codes that are not splittable into onefold codes

*Problems of Information Transmission* 40 (2004), 5–12. [DOI 10.1023/B:PRIT.0000024875.79605](https://doi.org/10.1023/B:PRIT.0000024875.79605), [Autoren-PDF](https://old.math.nsc.ru/~potapov/KP04.pdf).

**Theorem 1, Teil 2:** Für Länge mindestens 3 und durch 4 teilbare Alphabetgröße k existieren vollständig unzerlegbare k/2-fache MDS-Codes (jede Achsengerade enthält genau k/2 Codewörter, ohne enthaltenen einfachen MDS-Code).

**Übertragung:** Punktierung von L in einer Koordinate macht die 2-Flächen mit dieser Koordinate zu Achsengeraden. Deshalb sind multifold MDS-Codes ein verwandtes Modell. Die übrigen 2-Flächentypen sind dadurch aber nicht kontrolliert. Ferner sind die Überdeckungsgrade hier konstant k/2 statt meist 1. Das Hindernis betrifft die Zerlegbarkeit in volle Codes, nicht unmittelbar maximale Teilpackungen.

**Urteil:** Verwandtes negatives Ergebnis gegen pauschale Zerlegungssätze. Nicht als Gegenbeispiel zu vc≤Ce in unserer Hülle zitieren.

### 5. Potapov — Embedding in MDS codes and Latin cubes

*Journal of Combinatorial Designs* 30 (2022), 626–633. [DOI 10.1002/jcd.21849](https://doi.org/10.1002/jcd.21849), [arXiv:2109.14962](https://arxiv.org/abs/2109.14962).

**Theorem 1:** Ein Code der Länge d mit Mindestabstand mindestens t+1 über einem Alphabet der Größe q lässt sich in einen MDS-Code dieser Länge und dieses Abstandparameters über einem hinreichend großen erweiterten Alphabet einbetten.

**Übertragung:** Das ist ein Einbettungs- bzw. Vervollständigungssatz für bereits konfliktfreie Mengen. Sowohl die Alphabetgröße als auch die Hülle dürfen sich ändern. Unser Problem verlangt dagegen, Konflikte zu löschen, ohne S oder das Alphabet zu verlassen.

**Urteil:** Nur verwandt; keine feste-Alphabet-Reparatur. Nicht als Beleg für τ=O(e) verwenden.

### 6. Kokkala, Krotov, Östergård — On the classification of MDS codes

[arXiv:1411.5822](https://arxiv.org/abs/1411.5822), *IEEE Transactions on Information Theory* (2015).

**Theorem III.7:** Über Alphabetgrößen 5 und 7 sind MDS-Codes mit Informationsdimension mindestens 3 und Mindestabstand mindestens 3 äquivalent zu linearen Codes. Die Äquivalenz lässt Koordinatenpermutationen und separate Symbolpermutationen zu.

**Übertragung:** Unsere volle Transversale ist ein Code der Länge r, Dimension r−2 und Abstand 3. Damit erfasst der Satz für q=5,7 die Fälle r≥5. Er ist eine Klassifikation exakter Codes, nicht beinahe exakter. Äquivalenz zu einem linearen Code bedeutet nicht ohne Zusatzargument, dass der konkrete Code in der fest vorgegebenen Summenhülle affin ist. Die Fälle r=4 mit Informationsdimension 2 werden von diesem Satz nicht erfasst.

**Urteil:** Werkzeug für kleine q und die Klassifikation möglicher Zieltransversalen, keine dimensionsuniforme Stabilität.

### 7. Martínez, Merino, Montoya, Tonelli-Cueto — Almost Orthogonal Arrays: Search Three Ways

[arXiv:2406.19516](https://arxiv.org/abs/2406.19516), geprüfte PDF-Fassung.

**Definitionen 2.3 und 2.6; Proposition 2.5:** Die Autoren definieren Toleranz (maximale Abweichung einer Projektionsmultiplizität von ihrem Idealwert) und Unbalance-Maße; Proposition 2.5 vergleicht entsprechende Normen der Abweichungen. Die Metrik beschreibt Projektionszählungen, nicht die Zahl zu löschender Zeilen.

**Übertragung (eigene Rechnung):** S ist ein fast orthogonales Array der Stärke r−2. In einem Typ beträgt die mittlere Multiplizität 1+e/n. Da alle u_F≥1, ist die Summe |u_F−(1+e/n)| über den Typ höchstens 2e (Dreiecksungleichung und Σ_F(u_F−1)=e). Das quantifiziert die Nähe der Zählungen, lässt aber offen, ob die Defekte verschiedener Typen auf denselben Zeilen sitzen.

**Urteil:** Werkzeug für Formulierung, Defektmaße und Suchziele; keine Edit-Distanz- oder Löschstabilität. Nicht aus kleiner Unbalance auf kleinen vc schließen.

### 8. Taranenko — Transversals, plexes, and multiplexes in iterated quasigroups

*Electronic Journal of Combinatorics* 25(4) (2018), P4.30. [DOI 10.37236/7304](https://doi.org/10.37236/7304), [arXiv:1709.03071](https://arxiv.org/abs/1709.03071).

**Theorem 2(1), arXiv-Fassung:** Für iterierte Quasigruppen eines gegebenen endlichen Quasigruppensystems ist die entsprechende k-Multipermanente in den geraden Dimensionen des dortigen Inzidenztensors positiv; eine positive Multipermanente in einer ungeraden Dimension pflanzt sich zu höheren zulässigen Dimensionen fort.

**Übertragung:** Der klassische Transversalenbegriff in einem mehrdimensionalen Permutationsarray fordert verschiedene Symbole in jeder Koordinate und liefert q Punkte. Unser Begriff fordert Stärke r−2, also q^(r−2) Punkte mit Abstand mindestens 3. Bei r=3 stimmen die Begriffe überein, sonst im Allgemeinen nicht. Die Multipermanententechnik behandelt Existenz und Anzahl anderer Transversalen; sie garantiert nicht, dass eine gegebene S eine große Packung enthält.

**Urteil:** Verwandt, besonders als Warnung vor Terminologiefehlern bei der Literatursuche nach „Latin hypercube transversals“.

### 9. Füredi — Maximum degree and fractional matchings in uniform hypergraphs

*Combinatorica* 1 (1981), 155–162. [Autoren-PDF](https://www.renyi.hu/~furedi/PUBS3/furedi_007_cca1981_fractional_matchings.pdf).

**Theorem in §2 und Corollary 5, S. 158:** Für einen k-partiten Hypergraphen gilt ν*≤(k−1)ν, wobei ν* die fraktionale, ν die ganzzahlige Matchingzahl bezeichnet (LP-Dualität mit der fraktionalen Knotenüberdeckungszahl).

**Übertragung:** Unser Hypergraph hat k=binom(r,2) Teile. Die Schranke ist multiplikativ in ν, nicht additiv in der Differenz zur perfekten Packung. Selbst eine fraktionale Matchingzahl n würde so nur ν≥n/(k−1) erzwingen. Ferner ist die Knotenüberdeckung in Füredis Hypergraph nicht unsere Kantenüberdeckung; vc ist die Knotenüberdeckung des *Konfliktgraphen*. Die klassischen extremalen projektiven Ebenen und ihre Stabilität entsprechen nicht unserem Fast-Grad-eins-Regime.

**Urteil:** Genaue Grenze einer direkten Füredi-Übertragung. Ein allgemeines k-partites Integrality-gap-Resultat reicht für das Ziel nicht; siehe §3.

### 10. Kang, Kühn, Methuku, Osthus — New bounds on the size of nearly perfect matchings in almost regular hypergraphs

*Journal of the London Mathematical Society* (2023). [DOI 10.1112/jlms.12792](https://doi.org/10.1112/jlms.12792), [arXiv:2010.04183, v2](https://arxiv.org/abs/2010.04183v2).

**Theorem 1.4 (v2):** Für feste Uniformität k>3 und geeignete feste γ,μ,η>0 enthält ein D-regulärer k-uniformer Hypergraph auf N hinreichend vielen Knoten mit D≥exp((log N)^μ) und maximalem Codegree C₀≤D^(1−γ) ein Matching, das höchstens N(D/C₀)^(−1/(k−1)−η) Knoten unbedeckt lässt. Die zulässigen Parameter sind γ,μ∈(0,1), 0<η<(k−3)/[(k−1)(k³−2k²−k+4)]. Die Arbeit behandelt auch nahezu reguläre Hypergraphen. In §1 wird der klassische Satz von Pippenger–Spencer (JCTA 51, 24–42, [DOI](https://doi.org/10.1016/0097-3165(89)90074-5)) zur asymptotischen Kantenfärbung als Ausgangspunkt erläutert.

**Übertragung:** Der volle Inzidenzhypergraph von L ist q-regulär und linear, so dass bei festem r und q→∞ der Satz auf L anwendbar ist. Für lineare Hüllen mit r≤q existiert allerdings ohnehin ein perfektes Matching durch verschiedene Steigungskoeffizienten. Im von S bestimmten Hypergraphen ist der Durchschnittsgrad 1+e/n; die hohe Regularität und die für wachsendes D geforderte Codegree-Bedingung fehlen im interessanten kleinen-Überschuss-Regime. Zudem ist k bei wachsendem r nicht fest. Ein Fehler o(n) wäre ohne Bezug zu e ohnehin zu schwach. Augmentierende Sterne (§4 der Arbeit) sind eine mögliche methodische Inspiration, keine fertige Übertragung.

**Urteil:** Nicht direkt anwendbar, selbst die wesentlich verfeinerten Nibble-Sätze lösen die verlangte Löschfrage nicht.

### 11. Boruchovsky, Etzion, Roth — On nearly perfect covering codes

[arXiv:2405.00258, v2](https://arxiv.org/abs/2405.00258v2).

**Theorem 13 und Corollary 14(2):** Aus zwei binären perfekten Codes der Länge 2^m−1 entsteht durch Anhängen einer 0 bzw. 1 an die jeweiligen Codewörter und Vereinigung ein nahezu perfekter Radius-1-Überdeckungscode der Länge 2^m im dortigen Sinn. Sind die beiden Ausgangscodes disjunkt, so entsteht ein Code vom Typ B (Abstand 2; siehe die Eigenschaften dieses Typs im Artikel).

**Übertragung:** Dies ist wegen des Kugelbilds aus Stufe 4 relevant: Nahezu perfekte Überdeckung bedeutet nicht automatisch konfliktfreie Kugeln oder Teilenthaltung eines perfekten Codes. Die Grundmenge besteht dort aus dem vollen binären Hamming-Raum, nicht aus unserem speziellen Abstand-2-Code mit sämtlichen 2-Flächenbedingungen. Die Definition „nearly perfect“ ist an eine spezielle Überdeckungsuntergrenze gebunden, nicht an unser e.

**Urteil:** Nur verwandt; keine direkte Stabilitätsaussage für die vorliegende Frage.

## 3. Eigene Modellübersetzung und abstrakte Barriere (kein Literaturzitat)

**Lemma A.** Konstruiere einen Hypergraphen H_L mit den 2-Flächen als Knoten; der Knotenanteil eines Typs enthält n Flächen. Jeder Punkt x∈L ist eine Hyperkante, bestehend aus den k Flächen durch x. H_L ist k-partit, k-uniform, q-regulär und linear. Beweis der Linearität: Zwei verschiedene Punkte von L können nicht in mehr als einer gemeinsamen 2-Fläche liegen, denn die nichtleere Menge ihrer abweichenden Koordinaten hat mindestens zwei Elemente. Ein vorgegebenes Koordinatenpaar kann diese Menge daher höchstens auf eine Weise enthalten. Jeder Knoten liegt in q Kanten, weil eine 2-Fläche in L q Punkte enthält.

S ist eine Kantenüberdeckung H_S von H_L; alle Knoten haben Grad ≥1, die Gradüberschüsse addieren sich in jedem Knotenanteil zu e. ν(H_S)=α(S) und vc(S)=|E(H_S)|−ν(H_S).

**Lemma B (abstrakte Schärfe).** Allein k-Partitheit, Linearität, gleich große Teile, Kantenüberdeckung und identischer Überschuss e je Teil reichen nicht für eine von k unabhängige Konstante. Beweis: Für k≥2 definiere 2k Kanten mit Labels 1,…,2k. Im Teil i (1≤i≤k) fasse genau die beiden Labels 2i−1 und 2i in einem Knoten zusammen; alle übrigen Labels erhalten je einen eigenen Knoten. Kante j besteht aus den k Knoten, denen Label j in den jeweiligen Teilen zugeordnet ist. Es gibt 2k−1 Knoten je Teil, 2k Kanten, keine unbedeckten Knoten, und e=1. Genau die k disjunkten Kantenpaare (2i−1,2i) schneiden sich. Also ν=k und vc=k. Durch Hinzufügen beliebig vieler völlig disjunkter Kanten mit jeweils neuen Knoten in allen Teilen kann man die gemeinsame Teilgröße n beliebig auf n≥2k−1 erhöhen, bei unverändertem e=1 und vc=k.

**Reichweite:** Diese abstrakte Konstruktion ist nicht als Teilhypergraph einer linearen Summenhülle nachgewiesen; auch die Einbettung in einen q-regulären lateinischen Umgebungshypergraphen ist nicht Teil des Beweises. Sie widerlegt keine Repo-Vermutung. Sie erklärt aber, weshalb allein die üblichen Eigenschaften von H_S keinen universellen Faktor liefern können. Benötigt wird die Kompatibilität der Koordinatenprojektionen und/oder die zusätzliche Struktur der Summenhülle.

## 4. Eigene Folgerung: exakte Dichotomie bei e=1 in linearen Hüllen

**Lemma C (ungegengelesen).** Sei q eine Primzahlpotenz, 4≤r≤q und L={x∈F_q^r : Σ_i x_i=0}. Sei S⊆L eine Überdeckung aller 2-Flächen mit |S|=q^(r−2)+1. Dann existiert ein eindeutig bestimmtes c∈L mit folgenden Eigenschaften:

1. Für jeden Typ {i,j} ist genau die Fläche F_ij(c) doppelt belegt; alle anderen Flächen dieses Typs sind einfach belegt.
2. Falls c∈S, ist vc(S)=1; falls c∉S, ist vc(S)=binom(r,2).

**Beweis.** Jeder Typ entspricht einer Projektion auf I⊆[r] mit |I|=r−2. Die projizierte Multimenge enthält alle Tupel aus F_q^I einmal sowie genau ein zusätzliches Tupel d_I. Fixiere i∈I. Die eindimensionale Multimenge in Koordinate i enthält jedes Symbol q^(r−3)-mal sowie das zusätzliche Symbol (d_I)_i. Diese eindimensionale Multimenge hängt nicht von der Wahl I ab. Also existiert c_i mit (d_I)_i=c_i für jedes I, das i enthält. Die d_I sind genau die Restriktionen c|_I eines einzigen c∈F_q^r.

Weil r≥4, ist q^(r−3)=0 als Skalar in F_q. Daher gilt in F_q

    Σ_{x∈S} x_i = q^(r−3) Σ_{a∈F_q} a + c_i = c_i.

Summieren über i ergibt Σ_i c_i=Σ_{x∈S} Σ_i x_i=0. Somit c∈L. Die doppelt belegten Flächen sind nun genau F_ij(c). Zwei verschiedene solcher Flächen schneiden sich nur in c: Ein Schnittpunkt könnte sich von c nur auf der Schnittmenge der beiden verschiedenen Koordinatenpaare unterscheiden, also auf höchstens einer Koordinate; das verbietet Mindestabstand 2 von L.

Jede Doppelfläche erzeugt im Konfliktgraphen genau eine Kante, einfache Flächen keine. Ist c∈S, so bilden diese Kanten einen Stern mit Zentrum c; vc=1. Ist c∉S, sind die Doppelflächen in S paarweise disjunkt, so dass der Konfliktgraph aus k disjunkten Kanten sowie isolierten Knoten besteht; vc=k. □

**Zusatz:** Im zweiten Fall besitzt jeder 3-Flach-Schnitt durch c, in dem drei bestimmte Koordinaten frei sind, genau q+1 Punkte von S. Denn er zerfällt in q Flächen eines darin liegenden Typs, von denen genau eine doppelt belegt ist. Seine drei Doppelflächen durch c enthalten zusammen sechs verschiedene Punkte. Notwendig ist daher q≥5. Das ist keine Existenzbedingung in umgekehrter Richtung.

**Konsequenz für Stufe 4 §7:** Der vorgeschlagene e=1-Test lässt sich ohne Optimierung von α formulieren: Setze durch Translation c=0. Erzwinge 0∉S, genau zwei Punkte auf jeder F_ij(0), genau einen Punkt auf allen anderen 2-Flächen. Zulässigkeit allein ist äquivalent zu einer Überdeckung des zweiten Typs. Für r=4 wäre sie ein Gegenbeispiel zu vc≤2e, mit vc=6. Für eine Folge r→∞ würde dieser Typ die absolute Stabilitätsvermutung widerlegen (und sogar punktweise o(r) ausschließen); eine einzelne Realisierung tut das nicht. Die gewichtete Schnittvermutung für ein globales T bleibt separat.

**Offen:** Ob der zweite Typ für irgendein q und r≥4, r≤q, tatsächlich existiert. Kein Solverlauf in diesem Literaturauftrag. Die berichteten endlichen Befunde der Stufe 4 werden nicht verändert. Insbesondere wird weder ein Gegenbeispiel behauptet noch der erste Typ als zwingend ausgegeben.

## 5. Priorisierung nach der Recherche

1. **e=1: Defektzentrum statt allgemeiner Matching-Suche.** Lemma C erlaubt eine reine Machbarkeitssuche bzw. einen strukturellen Widerspruch. Bei e=1 genügt die Frage, ob das gemeinsame Defektzentrum selbst in S liegen muss. Das ist stärker fokussiert als die Prüfung einer beliebigen großen Packung. Für e>1 kann man die Konsistenz der überschüssigen Projektionsmultimengen untersuchen; eine globale Zusammenfügung zu e Defektpunkten ist noch nicht bewiesen.
2. **Latin-Bitrades und Defektprojektionen:** Potapovs Abstandssatz verhindert viele konkurrierende nahe volle Transversalen. Zu prüfen wäre ein quantitatives Reparaturlemma in der festen Hülle, etwa vc≤Ce direkt oder τ≤(C−1)e als stärkere hinreichende Aussage. Die Einbettungssätze mit größerem Alphabet liefern das nicht.
3. **Nicht zuerst allgemeine Nibble-/Turán-Stabilität:** Lemma B zeigt die Grenze dieser Route ohne Koordinatenstruktur. Eine nützliche neue Aussage muss die Kopplung der Flächentypen erfassen, nicht nur deren Gradüberschüsse. Die Ansatzpunkte bei Gentle–Horsley–Wanless sind hierfür näher als allgemeine asymptotische Matchings.

## 6. Suchgrenzen und Abbruch

Geprüft wurden Literaturspuren zu Latin square covers/partial transversals, MDS-code switching und bitrades, multifold MDS, almost orthogonal arrays, excess coverage arrays, iterated quasigroup transversals, fractional matchings, nearly perfect matchings und nearly perfect covering codes. Die elf Arbeiten oben sind der abgegrenzte Suchlauf; Pippenger–Spencer wird nur als in Nr. 10 referenzierter Hintergrund erwähnt, nicht als zusätzlicher eigenständig geprüfter Volltext. Keine ungeprüfte Gedächtnisquelle als Satzbeleg. Kein eigenständiger moderner Turán-Stabilitätssatz mit den benötigten Voraussetzungen wurde identifiziert. Keine Vollständigkeits- oder Neuheitsbehauptung für die eigenen Lemmata. Keine numerischen Experimente, keine neue Lean-Formalisierung.

**Abbruch erreicht:** Die Literatur schließt die offene Frage nicht. Der nächste konkrete mathematische Angriff ist die Existenz bzw. Unmöglichkeit der zweiten Alternative in Lemma C.
