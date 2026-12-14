# NEUHEIT-VOLLTEXT — Literaturabgleich R3/R4

**Datum:** 06.12.2026 · **Ausführung:** ChatGPT · **Abnahme:** Claude (Opus)

**Auftragsgrundlage:** [AUFTRAG_NEUHEIT_VOLLTEXT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/auftraege/AUFTRAG_NEUHEIT_VOLLTEXT.md), über GitHub gelesen; Blob-SHA `8bd476a049b07ee118aeaa474ee3737454b824e0`. Der Text stimmt mit dem übergebenen Auftrag überein. Kein Eingriff in das Repository, keine Beweisprüfung, keine Statusänderung, kein Neuheitsurteil.

## 0. Vergleichsmaßstab und Leseregel

- **R:** Alphabet PG(1,s), q=s+1, n=t+r, D=t+2r−1, lineare Abbildungen T_i:F_s²→F_s^D; ausgewählt werden Wörter mit Rang der n gewählten Vektoren kleiner n. Vergleichsziel ist sowohl der Flächentreffermechanismus als auch die endliche Produktabschätzung `floor(q^(t+r)·(1−∏_{h=r}^{t+2r−1}(1−s^(−h))))` und deren im Auftrag genannten Folgerungen.
- **S1:** Koordinatensummen modulo 2q−1, CAN(t,t+2,q) ≤ floor(q^(t+2)/(2q−1)).
- **S2:** Achsenmenge, CAN(t,t+2,q) ≤ floor(q^(t+2)/floor((q+1)²/4)); die angegebene Folgerung γ(q)<3 wird separat im Blick behalten.

**Enthält** bedeutet, dass die Quelle die fragliche Aussage (ggf. als Instanz einer allgemeineren Aussage) liefert. **Spezialfall** bedeutet, dass die Quelle lediglich einen engeren Fall des Vergleichsziels behandelt; ein übereinstimmender Parameter allein genügt nicht. **Verwandt, aber verschieden** bezeichnet eine gemeinsame substantielle Idee bei anderem Mechanismus bzw. anderem mathematischen Gegenstand. **Unabhängig** meint hier nur, dass die konkret gelesene Konstruktion keinen der beiden Zielmechanismen benutzt; es ist keine logische Unabhängigkeitsaussage. **Offen** ist keine fünfte mathematische Klasse, sondern kennzeichnet fehlende Primärtexte bzw. fehlende belastbare Zuordnung.

Volltext bedeutet Zugriff auf den eigentlichen Artikel, nicht notwendig auf die gesetzte Verlagsfassung. Die unten genannten Fundstellen wurden im Artikeltext gezielt gelesen; dies ist keine Zeile-für-Zeile-Gesamtlektüre aller Artikel. Wo eine PDF-Seite oder ein HTML-Volltext nicht eindeutig paginiert war, ist die Einschränkung ausgewiesen. Seitenzahlen beziehen sich jeweils auf die bezeichnete Fassung; bei arXiv und alphaXiv auf die PDF-Seiten ab 1. Es werden keine Beweisargumente auf Korrektheit bewertet. Die Formeln aus den Quellen werden nur in die Notation des Auftrags übersetzt.

## 1. Bai (2026): mehrere einschlägige Arbeiten getrennt

Der Auftrag bezeichnet Bai 2026 nicht eindeutig durch einen Titel. Die bibliografischen Angaben wurden deshalb zusätzlich mit [docs/LITERATURE.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/LITERATURE.md) abgeglichen; die Klassifikationen unten stammen aus den zugänglichen Primärtexten, nicht aus diesem Register.

### 1.1 Covering arrays from line-polychromatic colourings of affine planes

X. Bai, Preprint 30.10.2026, [DOI 10.5281/zenodo.23787051](https://doi.org/10.5281/zenodo.23787051).

**Zugang:** Volltext über [alphaXiv-PDF](https://www.alphaxiv.org/abs/2610.covering-arrays-affine-plane-colourings.pdf); direkter Zenodo-Abruf war nicht erfolgreich. Die angegebenen Satzstellen sind aus dem PDF, einschließlich Seitenansichten, gelesen.

**Fundstellen:** Theoreme 3.5 und 3.7, PDF S. 4–5; Proposition 5.2, Korollar 5.3 und Proposition 5.4, S. 8; Theorem 6.2 und Korollar 6.3, S. 9.

**Aussage:** Ausgangspunkt ist ein Reed–Solomon/Bush-Array. Die Auswertungsstellen liegen auf der projektiven Geraden über dem Körper der Alphabetgröße Q. Durch affine Ebenenfärbungen, bei denen jede relevante Gerade die geforderten Farben enthält, ergänzt Bai Spalten. Insbesondere ergibt die Färbungskonstruktion im Bereich 2≤t≤Q eine obere Schranke der Gestalt Q^t+(Q−c)Q^(t−1) für CAN(t,Q+2,Q), wobei c die erreichbare Zahl an Farben bezeichnet. Die Erweiterung auf Q+3 Spalten in Theorem 6.2/Korollar 6.3 arbeitet mit zwei Färbungen und einem Hilfsarray; die Kosten haben die Gestalt Q^t+(v−c₁)N_E+(v−c₂)Q^(t−1) unter den dortigen Voraussetzungen.

**R: verwandt, aber verschieden.** Projektive Auswertungsstellen indizieren Spalten; die Symbole selbst stammen aus F_Q. Die Zeilenauswahl erfolgt über Auswertungs- und Färbungsbedingungen, nicht über n Vektoren aus n projektiven Symbolblöcken über F_(Q−1); auch der freie Bereich n=t+r ist nicht derselbe.

**S1/S2: verwandt, aber verschieden.** Affine Färbungsfasern und die Abdeckung von Geraden sind andere Auswahlbedingungen als Restklassen einer Koordinatensumme bzw. die Achsenmenge des Auftrags; die genannten Schranken sind an die Bush-Parameter gebunden.

### 1.2 Two-row covering perfect hash families from Singer cycles, and upper bounds for their length

X. Bai, Fassung 2 vom 08.11.2026, [DOI 10.5281/zenodo.24054350](https://doi.org/10.5281/zenodo.24054350); Vorgängerfassung [10.5281/zenodo.23787053](https://doi.org/10.5281/zenodo.23787053).

**Zugang:** Volltext der Fassung 2 als [alphaXiv-PDF](https://www.alphaxiv.org/abs/2610.singer-cycles-covering-perfect-hash-families.pdf). Fassung 1 nicht separat im Volltext gelesen; kein Rückschluss auf alle ihre Abschnitte.

**Fundstellen:** Theorem A, PDF S. 2 (verweist auf Theorem 3.2, Korollar 5.6 und Theorem 6.2); §9.2, S. 17; Bibliografie, S. 20; Versionshinweise, S. 23.

**Aussage:** Aus Singer-Zyklen werden zweizeilige covering perfect hash families über einem Körper F_Q gebaut. Für die Stärke 4 erhält Bai 2Q+2 Spalten; entsprechende Familien werden auch für Stärke 5 angegeben. Bei der Ausrollung über Körperauswertungen entstehen zwei Blöcke von Arrayzeilen mit gemeinsamer Teilmenge. Theorem A nennt u.a. CAN(4,2Q+2,Q−j) ≤ 2Q^4−Q−2j für die dort zulässigen j. Die beiden CPHF-Zeilen gewährleisten, dass jede gewählte t-Spaltenmenge in wenigstens einer Zeile unabhängig ist.

**R: verwandt, aber verschieden.** Hier sind projektive Punkte bzw. Zyklen Hilfsmittel zur Konstruktion der Spalten einer Hashfamilie; Unabhängigkeit einer t-Spaltenmenge ist hinreichend für die surjektive Ausrollung, nicht Rangdefizienz einer vollständigen Symbolwahl aus PG(1,s)^n. Die Alphabetgröße bei der Ausrollung ist Q (oder durch Fusion kleiner), nicht vorgeschrieben s+1.

**S1/S2: unabhängig.** Die Blockausrollung und Fusion sind keine Summenrestklassen oder Achsenfaserung.

### 1.3 Two-block covering arrays from elliptic curves and curves of genus two

X. Bai, Preprint 2026. **Zugang:** Primärvolltext in diesem Lauf nicht erreicht. Titel und Existenz sind in Bais Fassung 2 aus §1.2, Literatur [3], verifiziert. Die dortigen Hinweise auf die frühere Fassung [4], Theorem 9.1, sind keine Lektüre des Originals. Die DOI `10.5281/zenodo.23787055` gehört gemäß Literatur [2] derselben Quelle zur Datenablage, nicht gesichert zu diesem eigenständigen Manuskript.

**R, S1, S2: offen.** Keine Klassifikation aus indirekten Angaben. Die eigenständige Fassung und ggf. Fassung 1 des Singer-Papiers sollen separat vorliegen, um die darin enthaltenen zusätzlichen elliptischen Konstruktionen direkt abzugleichen.

## 2. Ellis–Ivan–Leader und verwandte Turán-Literatur

### 2.1 Turán densities for daisies and hypercubes (2024)

D. Ellis, M.-R. Ivan, I. Leader, [arXiv:2401.16289](https://arxiv.org/abs/2401.16289), [PDF](https://arxiv.org/pdf/2401.16289), Zeitschriftenfassung [DOI 10.1112/blms.13171](https://doi.org/10.1112/blms.13171).

**Zugang:** Volltext, arXiv-Fassung; ergänzend Zeitschriftentext im Web. Relevante Stellen in der PDF-Ansicht kontrolliert.

**Fundstellen:** Einleitung, S. 2–3; Theoreme 4–5 und ihre Herleitungen, S. 6–8; Theorem 10 und Herleitung, S. 9; Theorem 7 und Herleitung, S. 10–11.

**Aussage:** Die Daisies sind Familien gleich großer Teilmengen mit einem gemeinsamen Kern; die zulässigen Teilmengen werden über lineare Unabhängigkeit von Vektoren in endlichen Vektorräumen ausgewählt. Quotienten nach dem Spann eines Kerns führen zu Dimensionsargumenten und bei zweidimensionalen Quotienten zur endlichen Zahl projektiver Richtungen. In Theorem 10 wird der Anteil unabhängiger Teilmengen mittels eines Produkts der Faktoren (1−Q^(−j)) abgeschätzt. Die Anwendung auf binäre Würfel benutzt Gewichtsschichten und Teilmengenfamilien.

**R: verwandt, aber verschieden — engster methodischer Treffer.** Sowohl der Ausschluss über lineare Abhängigkeit im Quotienten als auch die Produktfaktoren für unabhängige Vektoren sind substantiell verwandt. Die Grundmenge besteht dort aber aus ungebundenen Teilmengen von Vektoren; im Auftrag aus n Koordinatenblöcken mit jeweils s+1 projektiven Symbolen und einem transversal gewählten Vektor pro Block. Die gelesenen Sätze formulieren weder den t-Flächentreffer in diesem nichtbinären Produkt noch die CAN-Produktabschätzung mit D=t+2r−1 und den daraus abgeleiteten R-Folgerungen.

**S1: Spezialfall (Mechanismus, binär).** Die Einleitung verwendet jede (d+1)-te Gewichtsschicht des binären Würfels als Treffermenge aller d-dimensionalen Teilwürfel. Für d=2 ist das dieselbe Restklassenidee wie q=2 in S1; dort steht die asymptotische Dichte im Vordergrund, nicht die allgemeine q-äre endliche Schranke.

**S2: unabhängig.** In den gelesenen Stellen steht keine Achsenmenge mit dem Nenner floor((q+1)²/4).

### 2.2 Turán densities for small hypercubes (2024/2025)

Dieselben Autoren, [arXiv:2411.09445](https://arxiv.org/abs/2411.09445), [PDF](https://arxiv.org/pdf/2411.09445), Erstfassung 2024, später SIAM Journal on Discrete Mathematics 39 (2025).

**Zugang:** Volltext der arXiv-Fassung. **Fundstellen:** Einleitung S. 1–2, Theorem 1 und Herleitung S. 2–3, nachfolgende Anwendungen auf kleine Würfel.

**Aussage:** Die Autoren verbessern Turán-Dichten für kleine binäre Würfel. Theorem 1 verwendet endliche Vektorräume und zählt unabhängige Teilmengen; im Quotienten spielen wiederum projektive Richtungen und die begrenzte Anzahl möglicher unabhängiger Auswahlen eine Rolle.

**R: verwandt, aber verschieden.** Daisies und binäre Teilwürfel bleiben die Zielobjekte; die projektive Gerade ist ein Hilfsobjekt, nicht ein q-äres Alphabet mit einem eigenen T_i pro Koordinate. **S1: Spezialfall (binäre Gewichtsschichten als Ausgangsschranke). S2: unabhängig.** Die nichtbinäre Achsenfaserung ist nicht die in diesen Stellen behandelte Konstruktion.

### 2.3 Alon (2024), Erasure list-decodable codes and Turán hypercube problems

N. Alon, [arXiv:2403.16319](https://arxiv.org/abs/2403.16319), [PDF](https://arxiv.org/pdf/2403.16319).

**Zugang:** Volltext. **Fundstellen:** Proposition 1.1, S. 2; Lemma 2.1, S. 5, und Abschnitt über binäre Erasure-Codes, insbesondere S. 9.

**Aussage:** Die Beziehung von Hyperwürfel-Turán-Problemen zu Codes für Auslöschungen wird genutzt. Unter den Hilfskonstruktionen befinden sich unabhängige Teilmengen von Vektoren über F₂, Daisies-Ausschlüsse und probabilistische Betrachtungen von Spaltenmatrizen.

**R: verwandt, aber verschieden.** Der direkte Bezug zwischen Projektionen, Auslöschungen und Rang ist relevant; die konkrete Konstruktion betrifft jedoch binäre Codes bzw. Teilmengenfamilien und nicht die vollständige rangdefiziente Wortmenge mit q=s+1. **S1/S2: unabhängig** bezüglich der gelesenen Rang-/Erasure-Konstruktionen; die in der Einleitung diskutierten binären Trefferdichten sind kein eigenständiger Nachweis der nichtbinären Summen- oder Achsenfasern.

### 2.4 Suche nach nichtbinären Nachfolgern

Die Kombinationen `Ellis Ivan Leader q-ary hypercube`, `nonbinary alphabet daisies Turan densities projective line`, `q-ary hypercube Turan density subcubes hitting sets`, `projective line rank deficient covering arrays` wurden in der Websuche variiert. Gefundene binäre Hyperwürfelarbeiten (auch Kanten- statt Vertex-Turán-Probleme) sind nicht als nichtbinäre Nachfolger zu zählen. Außer den oben beschriebenen Arbeiten konnte keine konkret identifizierte nichtbinäre Fortsetzung mit einem unmittelbar vergleichbaren Satz im Primärvolltext abgeglichen werden. Das ist eine Grenze der Suche, kein Ausschluss solcher Arbeiten.

## 3. Chateauneuf–Colbourn–Kreher (1999)

M. Chateauneuf, C. J. Colbourn, D. L. Kreher, *Covering arrays of strength three*, Designs, Codes and Cryptography 16 (1999), 235–242.

**Zugang:** [Autorenpreprint, Volltext](https://pages.mtu.edu/~kreher/ABOUTME/preprints/CA3.pdf), einschließlich Seitenansicht. Die Seitenzahlen im Folgenden gehören zum Preprint, nicht zur Verlagsausgabe.

**Fundstelle:** §2, Theorem 2.1, Preprint S. 2–3.

**Aussage:** Für eine Primzahlpotenz Q und 2<v≤Q+1 konstruieren die Autoren CA((2v−1)(Q³−Q)+v;3,2v,v). Die Projektivgruppe PGL(2,Q) wirkt scharf 3-transitiv auf der projektiven Geraden; über eine 1-Faktorisierung entstehen Repräsentanten der Gleichheitsmuster von Tripeln, die durch die Gruppenwirkung entwickelt werden, anschließend können Symbole fusioniert werden. **Präzisierung des Auftrags:** Die hier tatsächlich verwendete Gruppe ist PGL, nicht allgemein PSL.

**R: verwandt, aber verschieden.** Für v=Q+1 ist es tatsächlich dieselbe Alphabetgeometrie wie in R; die Abdeckung ist jedoch eine Orbitentwicklungs-Konstruktion für Stärke 3 und 2v Spalten, nicht die Rangdefizienz-Konstruktion für n=t+r. **S1/S2: unabhängig.** Weder Modulsummen noch Achsenmengen sind der Auswahlmechanismus dieses Satzes.

## 4. Raaphorst–Moura–Stevens (2014)

S. Raaphorst, L. Moura, B. Stevens, *A construction for strength-3 covering arrays from linear feedback shift register sequences*, Designs, Codes and Cryptography 73 (2014), 949–968, [DOI 10.1007/s10623-013-9835-2](https://doi.org/10.1007/s10623-013-9835-2).

**Zugang:** [HTML-Volltextspiegel](https://www.academia.edu/99939440/A_construction_for_strength_3_covering_arrays_from_linear_feedback_shift_register_sequences). Die Satztexte und der Übergang zu §4 sind lesbar; die exakte gedruckte Seite von Theorem 6 ließ sich im Spiegel nicht sicher ablesen. Keine erfundene Einzel-Seitenzahl.

**Fundstellen:** Theorem 2 (Unabhängigkeitskriterium für Spalten), §3, Theorem 6 unmittelbar vor §4; Verlagsseitenbereich 949–968.

**Aussage:** Für jede Primzahlpotenz Q werden das Array M(f) eines primitiven Polynoms vom Grad 3 und das Array des reziproken Polynoms übereinandergelegt; die doppelte Nullzeile entfällt. Theorem 6 ergibt CA(2Q³−1;3,Q²+Q+1,Q). Die projektiven Punkte indizieren Faktoren, und die ausgewählten Spalten sind in wenigstens einem Block unabhängig.

**R: verwandt, aber verschieden.** Der lineare Rang ist ein Kriterium für die vollständige Abdeckung ausgewählter Spalten; in R ist er das Negativkriterium für die Aufnahme einer vollständigen Zeile, mit PG(1,s) als Alphabet. **S1/S2: unabhängig.** LFSR-Folgen, reziproke Polynome und Arrayverkettung unterscheiden sich von den Summenfasern.

## 5. Tang–Chen (1984): direkter Einschluss von S1

D. T. Tang, C. L. Chen, *Iterative Exhaustive Pattern Generation for Logic Testing*, IBM Journal of Research and Development 28 (1984), 212–219. [Originalscan, Volltext](https://bitsavers.trailing-edge.com/pdf/ibm/IBM_Journal_of_Research_and_Development/282/ibmrd2802K.pdf).

**Zugang:** Volltext des Originalartikels als Scan mit erschlossenem Text; der gesonderte Screenshot-Abruf des Scans funktionierte nicht zuverlässig. Die mathematischen Sätze sind in der Textfassung vollständig lesbar; es wurde keine Aussage aus einer bloßen Kurzfassung abgeleitet.

**Fundstellen:** Theorem 1, Theorem 2 und Gleichung (1), gedruckte S. 213; Literatur [6] auf S. 219.

**Aussage in eigener Notation:** Bei n Koordinaten, k festgelegten Koordinaten und einem Alphabet der Größe v≥2 definiert die Quelle das Gewicht w als gewöhnliche Summe der Koordinatenwerte 0,…,v−1. Jede einzelne Restklasse von w modulo m=(n−k)(v−1)+1 enthält eine Testmenge, die alle k-Koordinatenprojektionen vollständig abdeckt (Theorem 1). Theorem 2, Gl. (1), gibt für die minimale Testmengengröße die Schranke

`v^k ≤ |T|min ≤ v^n / ((n−k)(v−1)+1)`.

**Exakter Notationsabgleich:** Die Quelle nennt die Alphabetgröße r und den Modul s; hier wurden sie zu v und m umbenannt, damit sie nicht mit den Größen in R verwechselt werden. Für v=q, n=t+2 und k=t ist m=2q−1. Die obere Schranke ist damit S1 (mit Ganzzahligkeit der minimalen Zeilenzahl). Dies ist nur eine Parametersubstitution, keine neue mathematische Herleitung.

**R: unabhängig.** Die Auswahlregel ist eine additive Kongruenz, nicht eine Rangbedingung über einer projektiven Symbolmenge.

**S1: enthält.** Sowohl die Konstruktion als auch die Zeilenzahlschranke werden in allgemeinerer Form im Volltext explizit angegeben. S1 ist ein Spezialfall von Theoremen 1 und 2.

**S2: verwandt, aber verschieden.** Die eindimensionale Gewichtskongruenz ist nicht die Achsenmenge mit dem quadratischen Nenner. Eine entsprechende zweite Formel oder die angegebene γ(q)-Folgerung wurde in diesem Artikel nicht identifiziert.

### 5.1 Ältere Primärquelle: Tang–Woo (1983)

D. T. Tang, L. S. Woo, *Exhaustive Test Pattern Generation with Constant Weight Vectors*, IEEE Transactions on Computers 32 (1983), 1145–1150, [DOI 10.1109/TC.1983.1676175](https://doi.org/10.1109/TC.1983.1676175), [IBM-Publikationsseite](https://research.ibm.com/publications/exhaustive-test-pattern-generation-with-constant-weight-vectors).

**Zugang:** Nur bibliografische Angaben/Kurzfassung; kein zugänglicher Originalvolltext in diesem Lauf. Tang–Chen nennen das Papier als Literatur [6] und führen die bereits früher erhaltenen Gewichtsergebnisse an. Eine spätere Dissertation (*Constructing Covering Arrays*, 2012, [Volltext](https://riunet.upv.es/server/api/core/bitstreams/37f409b9-ae0a-4a6a-bc1b-c984d76b1437/content), §3.2.3, S. 29–30, PDF-Seiten 63–64) ordnet Tang–Woo dieselbe Gewichtskonstruktion zu. Das ist ein belastbarer Beschaffungshinweis, aber kein Ersatz für die Originallektüre.

**R/S1/S2: offen für das Original.** Insbesondere keine Aussage darüber, ob Tang–Woo über S1 hinaus bereits eine Achsenmenge enthalten.

### 5.2 Weiterer Suchtreffer: The use of linear sums in exhaustive testing

Tang–Chen, 1987, [bibliografischer Suchtreffer](https://scispace.com/papers/the-use-of-linear-sums-in-exhaustive-testing-2vbya3yg21). **Zugang:** Nur Kurzfassung/Metadaten; der Originalvolltext war nicht erreichbar. **R/S1/S2: offen.** Der Titel ist für die weitere Beschaffung ein Hinweis, keine Grundlage für einen Satzvergleich.

## 6. Abgrenzungsquellen

### 6.1 Sarkar–Colbourn (2017)

K. Sarkar, C. J. Colbourn, *Upper bounds on the size of covering arrays*, SIAM Journal on Discrete Mathematics 31 (2017), 1277–1293. [arXiv:1603.07809, Volltext](https://arxiv.org/pdf/1603.07809).

**Zugang:** Volltext (arXiv-Fassung), Satzseite auch visuell geprüft. **Fundstelle:** Theorem 8, PDF S. 10–11.

**Aussage:** Für v−1 eine Primzahlpotenz verbessern die Autoren die asymptotische Konstante d(t,v) in einer logarithmischen Spaltenzahl-Schranke. Die PGL-Gruppe wirkt auf v Symbolen; t-Tupel werden nach drei möglichen Orbitlängen behandelt. Volle Orbits werden mit dem Lovász Local Lemma abgedeckt, kürzere Orbits separat.

**R: verwandt, aber verschieden.** Das Alphabet v=s+1 stimmt tatsächlich überein; das Verfahren ist aber zufällige Starterzeilenauswahl mit Orbitentwicklung bei festem t,v und wachsender Spaltenzahl k, nicht der Rangdefekt bei festem Überschuss r=k−t. **S1/S2: unabhängig.** Die Orbitwahrscheinlichkeiten sind keine additiven Fasern.

### 6.2 Colbourn–Kéri–Rivas Soriano–Schlage-Puchta (2010), CKRS

C. J. Colbourn, G. Kéri, P. Rivas Soriano, J.-C. Schlage-Puchta, *Covering and radius-covering arrays: constructions and classification*, Discrete Applied Mathematics 158 (2010), 1158–1180. [Artikel-PDF](https://www.sciencedirect.com/science/article/pii/S0166218X10001022/pdf).

**Zugang:** Volltext der relevanten Verlagsseiten im Webtext; der separate Screenshot-Abruf der Satzseite war nicht verfügbar. **Fundstelle:** Lemma 3.3, S. 1160–1161 (Verlagszählung).

**Aussage:** Für eine Primzahlpotenz Q und zulässige Stärke a≤Q liefert das Lemma die Abschätzung

`CAN(a,Q+2,Q) ≤ CAN(a,Q+1,Q) + Q(Q−1)·CAN(a−2,Q,Q) − Q^(a−2)`.

Das Verfahren setzt auf Polynomauswertungen, den Bush-Ausgangspunkt und die Ergänzung bzw. Behandlung zusätzlicher Zeilen über niedere Polynomgrade.

**R: verwandt, aber verschieden.** Die projektive Gerade liefert Auswertungsstellen für Spalten, nicht die Symbole jedes Koordinatenblocks; die Alphabetgröße ist Q als Körperordnung, die Spaltenzahl Q+2. **S1/S2: unabhängig hinsichtlich des Mechanismus.** Die genannte CA-Rekursion ist keine Auswahl nach Koordinatensumme oder Achsenmenge; k ist hier an die Körpergröße gebunden.

## 7. Zusätzliche Suche nach Rangbedingungen, Unterraum- und Rangmetrik-Codes

### 7.1 Bonini–Borello–Byrne (2025)

M. Bonini, M. Borello, E. Byrne, *The geometry of covering codes in the sum–rank metric*, Designs, Codes and Cryptography 93 (2025), 2993–3009, [DOI 10.1007/s10623-025-01628-6, Open-Access-Volltext](https://link.springer.com/article/10.1007/s10623-025-01628-6).

**Zugang:** HTML-Volltext des Verlags, ohne zuverlässige Einzelseitenmarken. **Fundstellen:** Definition 2 (Ranggewicht und Sum-Rank-Distanz), Theoreme 2 und 3 (Saturierung und Überdeckungsradius). Exakte Einzelseite im gesetzten Artikel nicht verifiziert.

**Aussage:** Die Autoren verbinden geometrische saturierende Systeme von Unterräumen mit Codes in der Sum-Rank-Metrik. Ein saturierendes System lässt sich über Darstellungen von Vektoren mit beschränktem Sum-Rank-Gewicht charakterisieren; Theorem 3 setzt die Saturierung mit dem Überdeckungsradius des dualen Codes gleich.

**R: verwandt, aber verschieden.** Endliche Unterräume und Rang sind zentrale Begriffe, aber Überdeckung bedeutet hier Nähe bezüglich einer Metrik bzw. Darstellung eines Vektors mit beschränktem Gewicht, nicht Surjektivität jeder t-Koordinatenprojektion einer Wortmenge. Eine Vorgabe q=s+1 und die R-Produktabschätzung stehen nicht in den genannten Sätzen. **S1/S2: unabhängig.** Sum-Rank-Gewicht ist keine ganzzahlige Koordinatensumme modulo m.

### 7.2 Suchprotokoll und Reichweite

Neben Autor-Titel- und DOI-Suchen wurden Suchbegriffe um `covering arrays rank deficient`, `covering arrays projective line q+1`, `covering arrays subspace codes rank metric`, `q-ary hypercube hitting faces`, `covering arrays constant weight vectors`, `exhaustive testing linear sums` kombiniert. Rangmetrische Covering Codes und gewöhnliche Covering Codes dürfen nicht allein aufgrund des Wortes covering mit Covering Arrays gleichgesetzt werden; der gelesene Artikel in §7.1 liefert dafür ein konkretes Beispiel. CPHF und LFSR sind durch §§1.2 und 4, der projektive Gruppenansatz durch §§3 und 6.1 und der Turán-Rangansatz durch §2 im Primärtext repräsentiert.

Nicht abgeschlossen ist die vollständige Zitationsketten- und Datenbanksuche (insbesondere MathSciNet, zbMATH, Scopus, Google-Scholar-Zitationsgraph und alle paywallgeschützten Altartikel). Es gab keinen gesondert verfügbaren Deep-Research-Connector in dieser Sitzung; ausgeführt wurde die direkte Webrecherche einschließlich Volltextabruf und GitHub-Lesung. Eine leere Trefferliste in einer Suchvariante gilt nicht als Negativbeleg. Kein eigenständiger zusätzlicher q=s+1-Rangdefekt-Satz oder Achsenmengen-Satz wurde in den hier geprüften Originalstellen identifiziert.

## 8. Abschlusstabelle

Die beiden Teile von S werden absichtlich nicht in eine einzige positive oder negative Klassifikation zusammengefasst. V = verwandt, aber verschieden; U = unabhängig (gelesener Mechanismus); E = enthält; Sp = Spezialfall; ? = mangels Primärzugang offen.

| Quelle | Zugang | R | S1 (2q−1) | S2 (Achsenmenge) |
|---|---|---|---|---|
| Bai, affine Ebenen (2026) | Volltext, PDF | V | V | V |
| Bai, Singer-CPHF v2 (2026) | Volltext, PDF | V | U | U |
| Bai, Singer-CPHF v1 / Two-block (2026) | nicht erreicht, indirekte Verweise | ? | ? | ? |
| Ellis–Ivan–Leader, Daisies (2024) | Volltext, PDF | V | Sp (binäre Schichten) | U |
| Ellis–Ivan–Leader, Small Hypercubes (2024/25) | Volltext, PDF | V | Sp (binäre Schichten) | U |
| Alon, Erasure list-decodable codes (2024) | Volltext, PDF | V | U | U |
| Chateauneuf–Colbourn–Kreher (1999) | Volltext, Preprint | V | U | U |
| Raaphorst–Moura–Stevens (2014) | Volltext, HTML, Satzseite offen | V | U | U |
| Tang–Chen (1984) | Originalvolltext, Scan/Text | U | **E, Satz 1–2** | V |
| Tang–Woo (1983) | nur Kurzfassung/Metadaten; indirekte Volltextbelege | ? | ? | ? |
| Tang–Chen, Linear Sums (1987) | nur Kurzfassung/Metadaten | ? | ? | ? |
| Sarkar–Colbourn (2017) | Volltext, arXiv | V | U | U |
| CKRS (2010), Lemma 3.3 | Volltext der relevanten Verlagsseiten | V | U | U |
| Bonini–Borello–Byrne (2025) | Volltext, HTML, Satzseiten offen | V | U | U |

## 9. Gesamtbild (fünf Sätze)

1. S1 steht einschließlich seines modularen Auswahlmechanismus als Spezialfall der allgemeineren Theoreme 1 und 2 von Tang–Chen (1984), S. 213, im Originalvolltext; die frühere Arbeit Tang–Woo (1983) ist ein ausdrücklicher bibliografischer Vorläufer.
2. Ellis–Ivan–Leader und Alon sind die engsten methodischen Vergleichsquellen zu R hinsichtlich linearer Unabhängigkeit, Quotienten und Auslöschungen, behandeln jedoch andere Auswahlräume als die projektiven Koordinatenblöcke des Auftrags.
3. Chateauneuf–Colbourn–Kreher und Sarkar–Colbourn benutzen tatsächlich das Alphabet einer projektiven Geraden, aber zur Gruppenorbitentwicklung, während Bai und Raaphorst–Moura–Stevens projektive bzw. lineare Geometrie in anderer Funktion einsetzen.
4. In den eingesehenen Satzstellen wurde weder die gesamte R-Produktabschätzung mit ihren Folgerungen noch S2 samt angegebener γ(q)-Folgerung identifiziert.
5. Die nicht erreichten Originale und die unvollständige Zitationskettenrecherche bleiben als offene Abgleichpunkte bestehen.

## 10. Was Justus noch beschaffen müsste

**Primärvolltexte mit offenem bzw. beschränktem Zugang, priorisiert:**

1. **Tang–Woo (1983)**, IEEE TC 32, 1145–1150, [DOI](https://doi.org/10.1109/TC.1983.1676175) — höchste Priorität für die historische Zuordnung von S1 und die Frage nach weitergehenden Fasermechanismen; über IEEE Xplore, Bibliothek oder Fernleihe. Der direkte frei lesbare Originaltext war nicht erreichbar; ein tatsächliches persönliches Zugangsrecht wurde nicht geprüft.
2. **Tang–Chen (1987), The use of linear sums in exhaustive testing** — ergänzende Primärquelle für S2; bibliografischen Eintrag und Verlagsvolltext über Bibliothek ermitteln. Kein nachgewiesener freier Volltext in diesem Lauf; Paywallstatus nicht abschließend festgestellt.
3. **Bai, Two-block covering arrays from elliptic curves and curves of genus two**, sowie **Singer-CPHF Fassung 1**, [DOI der Fassung 1](https://doi.org/10.5281/zenodo.23787053) — nicht als Paywallfall belegt, sondern offene Abruf-/Identifikationslücke; Autor oder tatsächliche PDF-Datei aus Zenodo/alphaXiv nutzen. Die Datenablage `23787055` nicht mit dem separaten Artikel verwechseln.
4. **Raaphorst–Moura–Stevens (2014)**, [DOI](https://doi.org/10.1007/s10623-013-9835-2) — nur falls die exakte gedruckte Satzseite für das Manuskript benötigt wird; inhaltlicher Volltext ist bereits als HTML verfügbar.

Für Tang–Chen 1984, Chateauneuf–Colbourn–Kreher, Ellis–Ivan–Leader, Alon und Sarkar–Colbourn ist für die genannten Vergleichsstellen keine weitere kostenpflichtige Beschaffung nötig. CKRS ist an den relevanten Stellen bereits als Artikeltext lesbar; die gesetzte PDF-Ansicht kann bei Bedarf bibliografisch nachkontrolliert werden. Bonini–Borello–Byrne ist Open Access; die fehlende Seitengenauigkeit ist keine Paywalllücke.
