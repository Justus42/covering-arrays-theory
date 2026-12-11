# Literatur- und Prioritätsprüfung für die Z‑T‑Sätze

**Zieldatei:** `docs/fernziel/R3_TQ_LITERATUR_ZT_CHATGPT.md`  
**Repo/Branch:** `Justus42/covering-arrays-theory`, `claude/zt-rang7b`  
**Stand der Recherche:** 11.12.2026  
**Repo-Status:** **Kein Commit erfolgt.** In diesem Research-Kontext steht mir kein GitHub-Schreibzugriff auf den genannten Branch zur Verfügung. Der folgende Text ist daher der vollständige Markdown-Inhalt der vorgesehenen Ergebnisdatei; andere Repo-Dateien wurden nicht verändert.

## Eingangstabelle

| Kürzel | Befund | beste Quelle | Verhältnis |
|---|---|---|---|
| **R3** | Der geometrische Kern ist klassisch und im Original belegt: Eine Punktmenge in `AG(2,q)`, die jede affine Gerade trifft, hat mindestens `2q−1` Punkte. Brouwer–Schrijver beweisen allgemeiner für `AG(k,q)` die Schranke `k(q−1)+1`; für `k=2` ist dies genau `2q−1`. | A. E. Brouwer, A. Schrijver, *The Blocking Number of an Affine Space*, JCTA 24 (1978), 251–253, Theorem auf S. 251, DOI 10.1016/0097-3165(78)90013-4. [1] | **identisch für den geometrischen Kern**; die Übertragung auf Rang‑3‑Urbilder in der additiven lateinischen Hülle ist projektinterne Reduktion, nicht Bestandteil des Literaturtheorems. |
| **H** | In den geprüften Quellen **keine identische Aussage** `qδ² ≥ (q−1)A+(q−2)δ` gefunden. Bekannt sind die Bausteine: affine `t`‑fold blocking bounds, exakte/zweite‑Moment‑Inzidenzmethoden und spektrale Punkt‑Hyperflächen‑Schranken. Diese implizieren H in der vorliegenden Form nicht ohne den projektspezifischen Schubfachschritt über die Sekantenrichtungen und die anschließende Varianzrechnung. | Brouwer–Schrijver 1978; Ball, *Multiple Blocking Sets and Arcs in Finite Planes*, JLMS 54 (1996), insbesondere §2 und Thm. 2.3; Vinh, *The Szemerédi–Trotter type theorem and the sum-product estimate in finite fields*, EJC 32 (2011), 1177–1181. [1, 4, 7, 15] | **Methoden bekannt / Aussage nicht identisch gefunden**. Bruen/Ball behandeln uniforme Mindestmultiplikität auf *allen* Hyperflächen bzw. Geraden; H erzeugt die Mindestbelegung erst aus einer speziellen Richtungsmenge und koppelt sie an eine globale Varianz. |
| **FT** | Finite‑field X‑ray/Radon‑Transformationen, Fourier‑/Plancherelmethoden, Kakeya‑Maximalabschätzungen und spektrale Inzidenzschranken sind umfangreich bekannt. **Nicht gefunden** wurde jedoch die konkrete notwendige Ungleichung `A ≤ qδ + √q·δ^{3/2}` für eine Menge, die jede Gerade aus einer *Sekantenrichtungsmenge* `D` trifft, noch die spezifische Kovarianzkopplung von Geradenüberschussenergie und `m(f)`. | Carbery–Stones–Wright, *Averages in Vector Spaces over Finite Fields*, Math. Proc. Camb. Phil. Soc. 144 (2008), §5, Thm. 10; Koh–Kwak, *Sharp L^p→L^r estimates for k-plane transforms in finite fields*, Proc. AMS 146 (2018), Thm. 1.2; Ellenberg–Oberlin–Tao, arXiv:0903.1879, Thm. 1.1/1.3. [8, 10, 11] | **eng verwandt methodisch, keine identische oder unmittelbar implizierende Aussage gefunden**. |
| **S** | Für finite‑field `k`‑plane/X‑ray/Radon transforms gibt es scharfe globale `L^p→L^r`‑Schranken; außerdem existiert Literatur zu Subspace Coverings mit Multiplizitäten. **Nicht gefunden** wurde die spezielle Energieabschätzung für Frequenzen, die Richtungen in einem festen `u`‑Unterraum annullieren, mit Faktor `(q^{(u−1)/2}+1)δ` bzw. ohne `+1` für `u≥3`. | Koh–Kwak 2018; Carbery–Stones–Wright 2008; Filmus et al., *Subspace coverings with multiplicities*, CPC, Definitionen und Thm. 1.2 für ein anderes Coveringproblem. [8, 10, 14] | **verwandte Fourier-/Coveringtechnik; keine identische Schranke gefunden**. |
| **Z** | Die Basishülle mit Länge `n=q+1`, Größe `b=q^{q−1}` und Mindestabstand `3` ist in der üblichen Terminologie ein **nicht notwendig linearer `q`‑ärer `(q+1,q−1)`‑MDS‑Code**; MDS‑Codes dieser Art sind äquivalent zu Index‑1‑Orthogonalarrays/lateinischen Hyperwürfelstrukturen. Für genau diese Parameter ist die Kugelgröße eines Hamming‑Radius‑1‑Balls `1+(q+1)(q−1)=q²`, sodass `b·q²=q^{q+1}`: ein solcher MDS‑Code ist daher zugleich ein perfekter 1‑Fehler‑Code im Hammingraum. Das Z‑T‑Stabilitätsproblem für Mengen der Größe `b+s` mit `s=ω(b/q²)` folgt daraus **nicht** automatisch. In den geprüften Quellen wurde keine Stabilitätsaussage mit dieser Skala und dieser „jede 2‑Fläche“-Bedingung gefunden. | Alderson, *Extending MDS Codes*, Ann. Comb. 9 (2005), 125–135, S. 2, Lemma 1.1 und Lemma 1.3; Boruchovsky–Etzion–Roth, *On Nearly Perfect Covering Codes*, IEEE TIT 71 (2025), 2494–2504, DOI 10.1109/TIT.2025.3528303. [12, 13] | **Baseline exakt übersetzbar; Stabilitätsproblem nur verwandt. Keine Gleichwertigkeit mit Literatur zu „nearly perfect covering codes“ festgestellt.** |

## Prüfrahmen und Prioritätsmaßstab

Die Prüfung behandelt die fünf Kürzel nicht als Neuheitssuche, sondern fragt ausschließlich, ob eine Aussage selbst, ein Spezialfall oder eine stärkere Aussage in bereits publizierter Literatur steht. Entsprechend wird zwischen drei Ebenen unterschieden: erstens **identische mathematische Aussage** bei äquivalenten Parametern; zweitens **bekannte Methode oder allgemeiner Rahmen**, aus dem die Projektaussage aber nicht ohne weitere projektspezifische Information folgt; drittens bloß **thematisch verwandte Literatur**. Ein fehlender Treffer wird ausschließlich als „in den geprüften Quellen nicht gefunden“ dokumentiert.

Die Abbruchgrenze wurde eingehalten. Geprüft wurden knapp zwanzig zugängliche Volltexte bzw. vollständige HTML-Fassungen; einige zusätzlich gefundene Verlagstreffer waren im Research-Browser nicht als Volltext zugänglich und werden deshalb nicht als inhaltlich geprüft gewertet. Insbesondere wurde beim Jamison/Brouwer–Schrijver‑Resultat der Originalvolltext von Brouwer–Schrijver geöffnet. Der Originalartikel von Jamison wurde über Verlag und bibliographische Datensätze identifiziert, aber sein Verlagspdf war hier nicht zuverlässig als Originalvolltext lesbar; Aussagen, die nur Jamison betreffen würden, werden deshalb nicht auf seinen Beweis gestützt. Brouwer–Schrijver nennen auf S. 251 selbst Jamisons stärkeren Satz und beweisen den für R3 nötigen Spezialfall direkt. [1, 2]

Bei H, FT und S wurde bewusst nicht nur nach „blocking sets“ gesucht. Einbezogen wurden `t`‑fold bzw. multiple blocking sets, affine multiple blocking, finite‑field X‑ray/Radon und `k`‑plane transforms, Kakeya‑Maximalabschätzungen, spektrale Inzidenzschranken sowie Subspace Coverings mit Multiplizitäten. Diese Literatur enthält viele der analytischen und kombinatorischen Bausteine, aber die Quantoren sind häufig andere: Kakeya verlangt typischerweise **eine enthaltene Gerade in jeder Richtung**, während H/FT von einer Menge ausgehen, die **jede affine Gerade einer ausgewählten Richtungsfamilie trifft**. Das ist keine Dualität, die man ohne zusätzlichen Beweis austauschen darf. Ellenberg–Oberlin–Tao formulieren etwa das finite‑field Kakeya‑Problem ausdrücklich mit „contains a line in every direction“. [11]

## R3: klassisches affine Blocking‑Set‑Theorem

Brouwer und Schrijver formulieren auf S. 251 ihres Originalartikels den Satz: Die kleinste Teilmenge von `AG(k,q)`, die jede Hyperebene trifft, hat genau `k(q−1)+1` Punkte. Für `k=2` sind die Hyperebenen gerade die affinen Geraden, also erhält man exakt `2q−1`. Sie erwähnen zugleich, dass Jamison zuvor einen stärkeren Überdeckungssatz für nichtverschwindende Vektoren durch affine `k`‑Flats bewiesen hatte. [1]

Damit ist bei R3 die Prioritätslage eindeutig: **Die geometrische Untergrenze selbst ist klassische Literatur**, nicht nur eine ähnliche Methode. Auch spätere Arbeiten zitieren das Resultat in genau dieser Form; Blokhuis–Brouwer–Szőnyi geben in Proposition 1.1(i) nochmals `|S|≥2q−1` für eine Punktmenge in `AG(2,q)`, die jede Gerade trifft, und Proposition 1.2 die höherdimensionale Hyperflächenfassung. [3]

Nicht in dieser Prioritätsfeststellung enthalten ist die projektinterne Aussage, dass ein periodisches Rang‑3‑Urbild in einer additiven lateinischen Hülle auf genau ein solches affine Blocking‑Set reduziert. Das ist eine Übersetzung des Projekts. Literaturpriorität besteht damit für den **Endsatz in `AG(2,q)`**, während die konkrete Einbettung in die Z‑T‑Notation separat im Manuskript bewiesen bzw. referenziert werden sollte.

Mehrfache Blocking‑Sets bestätigen die Einordnung, erweitern sie aber nicht so, dass H oder FT daraus folgen. Ball fasst in §2 zusammen, dass ein `t`‑fold blocking set in `AG(s,q)` nach Bruen mindestens `(t+s−1)(q−1)+1` Punkte besitzt; für `s=2` und teils zusätzlichen arithmetischen Voraussetzungen existieren stärkere Schranken. Diese Sätze setzen eine **uniforme mindestens‑`t`‑fache Belegung jeder relevanten Geraden/Hyperfläche** voraus. [4]

## H, FT und S: bekannte Werkzeuge, aber keine identischen Sätze gefunden

### Satz H

Die nächstliegende klassische Familie zu H sind affine `t`‑fold blocking sets bezüglich Hyperflächen. In einer neueren Übersicht wird die Bruen‑Schranke als

`|B| ≥ (n+t−1)(q−1)+1`

für ein `t`‑fold blocking set bezüglich aller Hyperflächen in `AG(n,q)` angegeben; dieselbe Übersicht dokumentiert die Jamison/Brouwer–Schrijver‑Schranke als Fall `t=1`. [Übersicht 2024, PDF S. 2](https://www.math.bas.bg/smb/2024_PK/tom_2024/pdf/009-017.pdf#page=2) Ball gibt dieselben Resultate als Theoreme 2.2 und 2.3 wieder. [4]

Das ist **nicht Satz H**. H startet nicht mit der Annahme, dass jede affine Hyperebene mindestens `A/q` Punkte enthält. Diese Belegung wird im Projekt vielmehr aus `q+1` normalisierten Punkten, einer linearen Form `f`, einer Wertkollision und der daraus entstehenden Sekantenrichtung hergeleitet. Erst danach wird über alle parallelen Hyperebenen eine quadratische Belegungsvarianz ausgewertet. Keine der geöffneten Blocking‑Set‑Quellen formuliert diese Kombination als Satz mit Endungleichung

`qδ² ≥ (q−1)A + (q−2)δ`.

Auch die spektrale Inzidenzliteratur ist nur methodisch benachbart. Vinh benutzt den Spektralgraphen der endlichen projektiven Ebene und die nichttrivialen Eigenwerte von Größe `√q`, um Punkt‑Geraden‑Inzidenzen zu kontrollieren. Eine aktuelle Übersicht über finite‑field incidence geometry führt zudem die höherdimensionale Punkt‑Hyperflächenabschätzung

`I(E,H) ≤ |E||H|/q + (q^{n−1}|E||H|)^{1/2}(1+o(1))`

als Vinh‑Typ‑Schranke auf. [7, 15] Diese Resultate schätzen Inzidenzabweichungen für frei gewählte Familien; sie liefern nicht die exakte H‑Quadratik mit dem speziellen Parameter `δ`.

**Prioritätsurteil H:** Der Taubenschlag über `q+1` Werte ist elementar; affine Blocking‑Set‑Schranken und zweite‑Moment/spektrale Inzidenzmethoden sind etabliert. Eine **identische oder unmittelbar stärkere publizierte Aussage, aus der H nach bloßem Einsetzen der Parameter folgt, wurde in den geprüften Quellen nicht gefunden**. Das ist ausdrücklich keine Neuheitsbehauptung.

### Satz FT

Der Fourier‑Teil von FT liegt thematisch im Kerngebiet finite‑field X‑ray/Radon transforms. Carbery, Stones und Wright definieren in §5 den `k`‑plane Radon transform als Mittelung einer Funktion über affine `k`‑Flats und beweisen `L^p→L^q`‑Abschätzungen; ihr Theorem 10 beschreibt den zulässigen Exponentenbereich und ein kritisches restricted‑type‑Endpoint. [8] Koh und Kwak lösen später den entsprechenden starken Endpoint für alle `k`‑plane transforms; für `k=1` heißt der Operator X‑ray transform, für `k=d−1` Radon transform. Ihr Theorem 1.2 gibt die scharfe globale Normabschätzung

`||T_k f||_{L^{d+1}} ≲ ||f||_{L^{(d+1)/(k+1)}}`. [10]

Koh hatte zuvor bereits die X‑ray‑ und Radon‑Endpointfälle behandelt. [9]

Auch Kakeya‑Literatur ist relevant, aber mit anderer Geometrie. Ellenberg–Oberlin–Tao beweisen finite‑field Kakeya‑Maximalabschätzungen; ihr Ausgangsproblem verlangt Mengen, die für jede Richtung mindestens **eine ganze Gerade enthalten**. [11] FT verlangt dagegen, dass `W` **jede** affine Gerade einer bestimmten Richtungsmenge `D` trifft. Die beiden Bedingungen gehen in entgegengesetzte Richtungen und sind daher nicht als äquivalent zu behandeln.

In keiner geöffneten X‑ray/Radon‑, Kakeya‑ oder Inzidenzquelle fand sich die konkrete FT‑Mechanik: für jede Richtung `v` nichtnegative Überschüsse `E_v(ℓ)=|W∩ℓ|−1`, ein richtungsweises Energiebudget, die Multiplizität

`m(f)=#{v∈D:f(v)=0}`,

deren exakte erste zwei Momente aus paarweiser Unabhängigkeit der verschiedenen projektiven Richtungen, und anschließend eine Kovarianzabschätzung zwischen `m(f)` und `|F̂(f)|²`. Ebenso wurde die Endform

`A ≤ qδ + √q·δ^{3/2}`

nicht als Satz für dieses Blocking‑Problem gefunden.

**Prioritätsurteil FT:** Fourier/X‑ray/Plancherel und spektrale Inzidenzmethoden sind bekannte Werkzeuge; **die konkrete Aussage und ihre spezifische Kopplung dieser Werkzeuge wurden in den geprüften Quellen nicht gefunden**. Insbesondere sollte ein Manuskript FT nicht als „erste Fourier‑Methode für affine Blocking‑Sets“ darstellen; das wäre angesichts der vorhandenen finite‑field integral‑geometry‑Literatur sachlich zu weitgehend. [8, 10]

### Lemma S und Satz G

Lemma S beschränkt nicht die Anzahl von Richtungen in einem Unterraum, sondern die **Fourierenergie der Vereinigung ihrer Annihilatoren**. Genau diese Form ist wesentlich. Die globale Theorie der `k`‑plane transforms liefert Normabschätzungen für Mittelungsoperatoren über alle Flats einer Dimension, nicht die projektinterne Energieabschätzung

`E[X·1_{Φ(D_U)}] ≤ (q^{(u−1)/2}+1)δ`

für eine beliebige ausgewählte Richtungsmenge `D_U⊆U`. [8, 10]

„Subspace coverings with multiplicities“ ist ebenfalls nur verwandt. Die dortige Grundaufgabe ist, nichtnull Vektoren mit affinen Unterräumen mehrfach zu überdecken, während der Nullpunkt weniger oft überdeckt wird. Für `q=2` werden exakte bzw. asymptotische Extremalwerte untersucht; für allgemeines `q` wird Jamisons klassischer Wert als Ausgangspunkt genannt und das Mehrfachproblem als weitgehend offen beschrieben. [14] Das ist eine **primal-geometrische Multicoveringfrage**, keine Fourierenergie‑Schranke für Annihilatorvereinigungen.

Damit wurde auch Satz G nicht als bekannter Satz identifiziert. Der Schritt „seltene Frequenzen durch Scheiben überdecken, jede Scheibe mit `κ_U δ` bezahlen, den Rest durch `E(mX)/h`“ ist zwar aus Standardoperationen wie Union bound, Plancherel und Gewichtstrennung zusammengesetzt, doch eine identische gewichtete Aufspaltung mit diesem `κ_U` wurde in den geprüften Quellen nicht gefunden.

**Prioritätsurteil S/G:** **bekannte analytische Umgebung, kein identischer Treffer**. Für eine spätere Manuskriptfassung sollte deshalb präzise formuliert werden, welche Teile lediglich Plancherel/Parseval und bekannte X‑ray‑Identitäten sind und welcher Teil die projektspezifische Scheibenabschätzung ist; eine pauschale Neuheitsbehauptung ist nicht gerechtfertigt.

## Z, MDS/OA und Radius‑1‑Perfect‑Codes

Hier ist eine exakte Parameterübersetzung möglich, aber nur für die **Basishülle**.

Alderson behandelt ausdrücklich auch **nichtlineare** `q`‑äre MDS‑Codes. Ein `(n,k)`‑MDS‑Code über einem Alphabet der Größe `q` ist dort eine Menge von `q^k` Wörtern der Länge `n`, bei der keine zwei Wörter in `k` Koordinaten übereinstimmen; äquivalent hat er Hamming‑Mindestabstand `n−k+1`. Lemma 1.3 besagt zudem, dass bei Fixierung von `t≤k` Koordinaten jedes `t`‑Tupel genau `q^{k−t}`‑mal vorkommt — die Orthogonal‑Array‑Eigenschaft. Alderson betont außerdem die Beziehung zu mutually orthogonal Latin hypercubes und dass oberhalb der linearen Klasse deutlich weniger bekannt ist. [12]

Setzt man die Projektparameter

`n=q+1`, `k=q−1`,

so hat ein solcher MDS‑Code genau

`q^k=q^{q−1}=b`

Codewörter und Mindestabstand

`n−k+1=(q+1)−(q−1)+1=3`.

Das ist die saubere MDS‑Übersetzung der lateinischen Hülle, und sie umfasst ausdrücklich nichtlineare Hüllen. [12]

Für den Hammingraum `H(n,q)` enthält ein Radius‑1‑Ball genau

`1+n(q−1)`

Wörter. Bei `n=q+1` ist dies

`1+(q+1)(q−1)=q²`.

Daher gilt

`b·q²=q^{q−1}q²=q^{q+1}`,

also genau die Größe des gesamten Hammingraums. Zusammen mit Mindestabstand `3`, der disjunkte Radius‑1‑Bälle garantiert, ergibt das: **Eine `(q+1,q−1)`‑MDS‑Hülle ist zugleich ein `q`‑ärer perfekter Radius‑1‑Code.** Das ist eine echte Parameteridentität und nicht bloß eine Analogie. Die allgemeinen Definitionen perfekter Codes über Kugelpackungs‑ und Kugelüberdeckungsgrenze entsprechen genau diesem Argument. [13]

Damit ist aber noch **keine Gleichwertigkeit der Z‑T‑Stabilitätsfrage** mit einer bekannten „Stabilität perfekter Codes“ gezeigt. Dafür müsste die projektinterne Bedingung „`T` trifft jede 2‑Fläche“ explizit in eine Hamming‑metrische Aussage über Überdeckungsradius, Mehrfachüberdeckung oder Defekt der Radius‑1‑Kugelpartition übersetzt werden. Eine solche Übersetzung steht weder in Aldersons MDS‑Arbeit noch in der geöffneten Literatur zu nearly perfect covering codes.

Die aktuell geprüfte Arbeit von Boruchovsky, Etzion und Roth untersucht „nearly perfect covering codes“ mit Überdeckungsradius `1`, definiert über Gleichheit in einer verbesserten Kugelüberdeckungsschranke. Sie arbeitet ausdrücklich im **binären** Hammingraum und klassifiziert Strukturtypen anhand der Überdeckungsmultiplizitäten bzw. Abstände benachbarter Codewörter. [13] Das ist deshalb keine direkte Quelle für Z: Z hat allgemeines Alphabet `q`, eine MDS/Latin‑Hypercube‑Basishülle und die projektspezifische 2‑Flächen‑Trefferbedingung. Die numerische Tatsache, dass `b/q²=q^{q−3}` gerade der Baseline‑Größe geteilt durch eine Radius‑1‑Kugelgröße ist, reicht allein nicht zur Gleichsetzung der beiden Stabilitätsprobleme.

Auch die Literatur zu radius‑1 completely regular codes/perfect colorings zeigt, dass es enge Verbindungen zwischen Orthogonalarrays und Hamming‑Graph‑Strukturen gibt; neuere Arbeiten charakterisieren bestimmte extremale Orthogonalarrays als radius‑1 completely regular codes. Das betrifft jedoch spezielle Gleichheitsfälle anderer Orthogonal‑Array‑Schranken und liefert nicht die Z‑T‑Skala `s=ω(b/q²)`. [16]

**Prioritätsurteil Z:** Die **Baseline** „lateinische Hülle ↔ nichtlinearer MDS‑Code ↔ bei diesen Parametern perfekter Radius‑1‑Code“ ist bekannte bzw. unmittelbar aus bekannten Standardparametern folgende Mathematik. Eine **Stabilitätsaussage mit dem Projektziel**

`s=|T|−b=ω(b/q²)`

für die konkrete 2‑Flächen‑Trefferbedingung wurde in den geprüften Quellen nicht gefunden. Literatur zu nearly perfect covering codes darf nur als verwandtes Gebiet zitiert werden, nicht als äquivalente Formulierung von Z.

## Suchprotokoll und geprüfte Literatur

Die Suchstrategie wurde nach jedem Treffer auf die im Auftrag verlangten begrifflichen Nachbarschaften erweitert. Verwendete Suchgruppen waren unter anderem: `Jamison Brouwer Schrijver affine blocking AG(2,q) 2q−1`; `t-fold blocking sets affine spaces`; `multiple blocking sets affine`; `prescribed directions blocking set`; `Rédei directions`; `finite field X-ray transform Fourier`; `finite field Radon transform`; `k-plane transform finite fields`; `incidence variance finite field spectral`; `subspace coverings with multiplicities`; `Kakeya maximal finite fields`; `orthogonal arrays index one nonlinear MDS`; `radius one perfect codes Hamming`; `nearly perfect covering codes`. Nach dem Erreichen einer hinreichenden Einordnung aller fünf Kürzel wurde entsprechend der Auftragsgrenze abgebrochen.

Geprüfte Hauptquellen:

1. **A. E. Brouwer, A. Schrijver**, “The Blocking Number of an Affine Space”, *Journal of Combinatorial Theory, Series A* **24** (1978), 251–253, DOI **10.1016/0097-3165(78)90013-4**. Originalvolltext geöffnet. Relevante Stelle: S. 251, Haupttheorem `k(q−1)+1`; dort auch expliziter Hinweis auf Jamisons allgemeineren Überdeckungssatz. [Originalvolltext](https://ir.cwi.nl/pub/9858/9858D.pdf#page=1)

2. **R. E. Jamison**, “Covering Finite Fields with Cosets of Subspaces”, *Journal of Combinatorial Theory, Series A* **22** (1977), 253–266, DOI **10.1016/0097-3165(77)90001-2**. Verlagseintrag und Abstract geprüft; der Originalbeweis war in diesem Browser nicht zuverlässig als Verlagspdf zugänglich und wurde daher **nicht als Volltextbeleg verwendet**. [Verlag](https://www.sciencedirect.com/science/article/pii/0097316577900012)

3. **A. Blokhuis, A. E. Brouwer, T. Szőnyi**, “Covering All Points Except One”, *Journal of Algebraic Combinatorics* **32** (2010), 59–66, DOI **10.1007/s10801-009-0204-1**. Volltext geöffnet. Proposition 1.1, S. 60: `AG(2,q)`‑Blocking‑Set ≥ `2q−1`; Proposition 1.2: höherdimensionale Fassung. [Volltext](https://www.emis.de/journals/JACO/Volume32_1/068rv1378l07q800.fulltext.pdf#page=1)

4. **Simeon Ball**, “Multiple Blocking Sets and Arcs in Finite Planes”, *Journal of the London Mathematical Society* **54** (1996), 581–593, DOI **10.1112/jlms/54.3.581**. Volltext/Autorenfassung geöffnet. §2, Theoreme 2.2–2.4: affine Blocking‑ und `t`‑fold‑Blocking‑Schranken; Theorem 1.1/4.1: projektive `t`‑fold‑Schranke `tq+√(tq)+1`. [Autorenfassung](https://web.mat.upc.edu/simeon.michael.ball/blocking.pdf#page=6), [Verlag](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/jlms/54.3.581)

5. **A. Blokhuis, L. Storme, T. Szőnyi**, “Lacunary Polynomials, Multiple Blocking Sets and Baer Subplanes”, *Journal of the London Mathematical Society* **60** (1999), 321–332, DOI **10.1112/S0024610799007875**. Abstract/Verlagsfassung geöffnet; behandelt niedrigere Schranken für Mengen mit vorgeschriebener Mindestzahl von Punkten auf jeder Geraden mittels Rédei/lakunärer Polynome. Wegen fehlender zuverlässig lesbarer Volltextseiten im Browser nicht als genauer Satzbeleg für H/FT benutzt. [Verlag](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0024610799007875)

6. **Ivan Landjev, Assia Rousseva**, “On t-fold Blocking Sets in Affine Spaces and the Sharpness of Bruen’s Bound”, *Electronic Notes in Discrete Mathematics* **40** (2013), 329–333, DOI **10.1016/j.endm.2013.05.058**. Treffer identifiziert; der Verlagvolltext war im Browser nicht zugänglich, daher **nicht geprüft für genaue Satzdetails**. [DOI](https://doi.org/10.1016/j.endm.2013.05.058)

7. **Le Anh Vinh**, “The Szemerédi–Trotter Type Theorem and the Sum-Product Estimate in Finite Fields”, *European Journal of Combinatorics* **32** (2011), 1177–1181, DOI **10.1016/j.ejc.2011.06.008**. Volltext geöffnet; §2 benutzt den Inzidenzgraphen und Eigenwerte der Größenordnung `√q`. [Volltext](https://www.sciencedirect.com/science/article/pii/S0195669811001065/pdf#page=3)

8. **Anthony Carbery, Brendan Stones, James Wright**, “Averages in Vector Spaces over Finite Fields”, *Mathematical Proceedings of the Cambridge Philosophical Society* **144** (2008), 13–27. Volltext geöffnet; §5, insbesondere Theorem 10, behandelt finite‑field Radon transforms über affine `k`‑Flats. [Volltext](https://www.pure.ed.ac.uk/ws/portalfiles/portal/8665091/Averages_in_vector_spaces_over_finites_fields.pdf#page=15)

9. **Doowon Koh**, “Sharp Endpoint Estimates for the X-Ray Transform and the Radon Transform in Finite Fields”, *Proceedings of the American Mathematical Society* **141** (2013), DOI **10.1090/S0002-9939-2013-11668-0**, arXiv:**1209.1215**. Publikationsseite/Abstract geöffnet; scharfe `L^p-L^r`‑Endpunkte für finite‑field X‑ray und Radon. [MaRDI](https://portal.mardi4nfdi.de/wiki/Sharp_endpoint_estimates_for_the_%5C(X%5C)-ray_transform_and_the_Radon_transform_in_finite_fields), [arXiv](https://arxiv.org/abs/1209.1215)

10. **Doowon Koh, Dongyoon Kwak**, “Sharp `L^p→L^r` Estimates for `k`-Plane Transforms in Finite Fields”, *Proceedings of the American Mathematical Society* **146** (2018), arXiv:**1609.00168**, DOI **10.1090/PROC/14072**. Originalvolltext geöffnet. S. 1–2 Definition des `k`‑plane transforms; Theorem 1.2 ist die scharfe starke Endpointabschätzung. [Volltext](https://www.ams.org/proc/2018-146-08/S0002-9939-2018-14072-1/S0002-9939-2018-14072-1.pdf#page=1), [arXiv](https://arxiv.org/abs/1609.00168)

11. **Jordan S. Ellenberg, Richard Oberlin, Terence Tao**, “The Kakeya Set and Maximal Conjectures for Algebraic Varieties over Finite Fields”, arXiv:**0903.1879**. Originalvolltext geöffnet. Theorem 1.1: finite‑field Kakeya‑Mengen enthalten eine Gerade in jeder Richtung; Theorem 1.3: Maximalfunktion. [Volltext](https://arxiv.org/pdf/0903.1879#page=1)

12. **Tim L. Alderson**, “Extending MDS Codes”, *Annals of Combinatorics* **9** (2005), 125–135, DOI **10.1007/s00026-005-0245-7**. Originalvolltext geöffnet. S. 2: Definition allgemeiner, nicht notwendig linearer `(n,k)`‑MDS‑Codes; Lemma 1.1 Längenschranke; Lemma 1.3 exakte Projektionseigenschaft auf `t` Koordinaten. [Volltext](https://www.unb.ca/faculty-staff/directory/_resources/pdf/sase/alderson/mds-codes.pdf#page=1)

13. **Avital Boruchovsky, Tuvi Etzion, Ron M. Roth**, “On Nearly Perfect Covering Codes”, *IEEE Transactions on Information Theory* **71** (2025), 2494–2504, DOI **10.1109/TIT.2025.3528303**, arXiv:**2405.00258**. Volltext geöffnet. S. 1–2: Hamming‑Metrik, covering radius, sphere‑covering bound und Definition nearly perfect covering code; die Arbeit ist ausdrücklich binär. [Volltext](https://ronny.cswp.cs.technion.ac.il/wp-content/uploads/sites/54/2025/06/nearly.pdf#page=1), [DBLP](https://dblp.uni-trier.de/rec/journals/tit/BoruchovskyER25.html)

14. **Filmus et al.**, “Subspace Coverings with Multiplicities”, *Combinatorics, Probability and Computing*. Vollständige HTML‑Fassung geöffnet. Die Arbeit formuliert Mehrfachüberdeckungen nichtnuller Punkte durch affine Unterräume und erinnert an Jamisons exakten Einfachüberdeckungswert; für größere Körper bleiben wesentliche Mehrfachfälle offen. [Volltext](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/subspace-coverings-with-multiplicities/35FD9151D023FE344F47C9CBFB908410)

15. **Yuqing et al.**, “Exceptional Projections in Finite Fields: Fourier Analytic Bounds and Incidence Geometry”, *Mathematische Zeitschrift* (2026), DOI **10.1007/s00209-026-04008-5**. Vollständige HTML‑Fassung geöffnet. §8 sammelt finite‑field Inzidenz‑ und Momentabschätzungen und ordnet die Vinh‑ und `k`‑plane‑Spektralbounds ein. [Volltext](https://link.springer.com/article/10.1007/s00209-026-04008-5)

16. **Denis S. Krotov, Ferruh Özbudak, Vladimir N. Potapov**, “Generalizing the Bierbrauer–Friedman Bound for Orthogonal Arrays”, *Designs, Codes and Cryptography* **93** (2025), 4937–4950, DOI **10.1007/s10623-025-01711-y**. Publikationsfassung/Abstract geöffnet. Extremale Orthogonalarrays werden dort als radius‑1 completely regular codes bzw. equitable 2‑partitions charakterisiert; dies ist eine andere Extremalfrage als Z‑T. [Recherchefund](https://www.arxiv.symmetricfunctions.com/paper/2411.16559v3), [arXiv](https://arxiv.org/abs/2411.16559)

## Schlussbefund

Die Prioritätsprüfung ergibt damit ein klar abgestuftes Bild. **R3 ist im mathematischen Kern vollständig klassisch**; hier sollte das Manuskript direkt Brouwer–Schrijver bzw. Jamison zitieren und nur die eigene Reduktion auf `AG(2,q)` als Projektschritt darstellen. [1]

Für **H** sind Blocking‑Set‑Untergrenzen, Mehrfachbelegung, Inzidenzvarianz und Spektralmethoden bekannte Werkzeuge, aber die konkrete Sekantenrichtungs‑zu‑Hyperebenenbelegung plus exakte `δ`‑Varianzformel wurde in der geprüften Literatur nicht als identischer oder stärkerer Satz gefunden. [4, 15]

Für **FT** ist der analytische Rahmen — finite‑field Fourier, X‑ray/Radon, Kakeya, Inzidenzspektren — etabliert. Die spezielle notwendige Bedingung für **alle Geraden einer aus Sekanten gewonnenen Richtungsmenge**, insbesondere die Kopplung von Geradenüberschussenergie mit der Annihilatormultiplizität `m(f)` und die Endschranke `A≤qδ+√q δ^{3/2}`, wurde in den geprüften Arbeiten nicht gefunden. [8, 10]

Für **S/G** gilt dasselbe in stärkerem Maß: Plancherel, Unterraumzerlegung und `k`‑plane transforms sind Standardumgebung; die konkrete Scheibenenergie mit `q^{(u−1)/2}` und die daraus gebaute gewichtete Überdeckung wurden nicht identifiziert. [10, 14]

Bei **Z** ist die Baseline präzise bekannt: Die Hülle ist ein nicht notwendig linearer `(q+1,q−1)`‑MDS‑Code und wegen `d=3` sowie `1+(q+1)(q−1)=q²` zugleich ein perfekter Radius‑1‑Code im `q`‑ären Hammingraum. [12] **Nicht** gefunden wurde hingegen eine Literaturstabilität, die aus einer explizit übersetzten Version der projektinternen 2‑Flächen‑Trefferbedingung die Zielskala `s=ω(b/q²)` liefert. Die Literatur zu nearly perfect covering codes ist deshalb als Nachbarschaft relevant, aber ohne zusätzlichen Übersetzungsbeweis nicht als äquivalente Formulierung von Z verwendbar. [13]

**Gesamturteil:** Außer R3 wurde in den bis zur Abbruchgrenze geprüften Quellen **keine identische oder unmittelbar implizierende Literaturfassung von H, FT, S oder der Z‑T‑Stabilitätsaussage gefunden**. Das ist ausdrücklich **keine Neuheitsbehauptung**. Für ein Manuskript ist die sachlich sichere Formulierung: R3 mit klassischer Priorität zitieren; bei H/FT/S die bekannten Blocking‑Set‑, Inzidenz‑ und finite‑field‑Transformmethoden als Vorliteratur benennen und nur die genaue projektspezifische Kombination der Argumente behaupten; Z mit der exakten MDS/perfect‑code‑Parameterübersetzung motivieren, ohne daraus eine bekannte oder unbekannte Stabilität perfekter Codes abzuleiten.

---

## Exportvermerk und notwendige Korrektur (11.12.2026)

Der vorstehende Text gibt den Deep-Research-Bericht vollständig wieder; die Chat-Zitationsmarker wurden durch nummerierte Literaturverweise und Weblinks ersetzt. Es wurde keine erneute Literatursuche vorgenommen. Die folgenden Korrekturen sind vom Bericht getrennt, damit dessen ursprünglicher Befund nachvollziehbar bleibt.

**Wichtig: Verwechslung der Hülle L mit der hypothetischen Index-1-Teilmenge T in Abschnitt Z (auch Eingangstabelle und Schlussbefund).** In der Lesebasis ist L ein lateinischer Hyperwürfel der Länge q+1, also eine Menge der Größe q^q mit Mindestabstand 2, nicht q^(q−1) mit Mindestabstand 3. Nur eine hypothetische Teilmenge T der Größe b=q^(q−1), die jede 2-Fläche trifft, wäre ein Index-1-OA bzw. ein MDS-Code mit Mindestabstand 3 und damit ein perfekter Radius-1-Code im gesamten Hammingraum. Eine solche Teilmenge kann in L nicht existieren: Jeder Punkt in L\T hat zu allen Punkten von T Abstand mindestens 2, da L Mindestabstand 2 besitzt. Das widerspricht der Radius-1-Perfektheit von T. Diese einfache Beobachtung liefert s>0, aber nicht die in Z-T geforderte asymptotische Schranke s=ω(b/q²). Sie korrigiert die Parameterübersetzung des Berichts; dessen negativer Literaturbefund für Z bleibt ein begrenzter Suchbefund, keine Neuheitsfeststellung.

**Bibliographische Korrektur nach den mit dem Research-Bericht gelieferten Quellenmetadaten:** Die Autoren von [14] sind Anurag Bishnoi, Simona Boyadzhiyska, Shagnik Das und Tamás Mészáros (nicht „Filmus et al.“). Die Autoren von [15] sind Jonathan M. Fraser und Firdavs Rakhmonov (nicht „Yuqing et al.“). Weitere bibliographische Angaben und genaue Satznummern wurden beim Export nicht erneut geprüft. Die Übersicht 2024 wurde im Bericht zwar verlinkt, jedoch nicht vollständig bibliographisch erfasst. Auch die Zahl der geöffneten Volltexte ist nur ungefähr angegeben und aus der dokumentierten Liste nicht exakt rekonstruierbar.

Der Branch wurde bei der Auftragsübergabe über einzelne Datei-Refs gelesen, nicht über einen gemeinsam verifizierten Commit-Snapshot. Kein Repo-Commit beim Export.
