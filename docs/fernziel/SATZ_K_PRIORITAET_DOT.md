# Satz K (Nr. 357) — maßgebliche Prioritätsprüfung vor Palomar

**Datum:** 22. Dezember 2026. **Gegenstand:** `Justus42/covering-arrays-theory`, main, Commit `2e387f921ff70ad1bee1a3fdb981a25dbfab4e70`, `docs/THEOREMS.md`, Nr. 357, und `docs/fernziel/T4_X_EBENE_FABLE.md` §§3–4. Nur Literatur- und Reichweitenprüfung; keine Repo-Änderung.

## 1. Urteil

| Ergebnis | Belegart | Geltungsbereich / Priorität |
|---|---|---|
| (1) Keine Laguerre-Ebene ungerader Ordnung q ≥ 7 mit einer Transversale von q+1 Punkten, von denen höchstens drei je Kreis liegen | Literaturabgleich, insbesondere Originale Bisi–Rinaldi und Steinke | **Keine Vorwegnahme in dieser Allgemeinheit gefunden.** Für miquelsche Ebenen schon für q ≥ 5 bekannt; für q=7 und 9 auch ohne Miquel-Annahme bekannt. |
| (2) Kein Index-1-OA(q⁴;4,q+2,q) bzw. (q+2,q⁴,q−1)-MDS-Code für ungerades q ≥ 7 | Abgleich mit nichtlinearem MDS-Schrifttum und OA-Literatur | **Keine allgemeine Vorwegnahme gefunden.** Lineare Codes: alte Spezialfälle; beliebige Codes q=5,7: alt; q=9: alte geometrische Konsequenz. Der wesentliche neue Bereich ist q ≥ 11 ohne Linearitäts-/Geometrieannahme. |
| (3) n ≤ q+t−3 für Index-1-OA mit t ≥ 4 | Bush im Original; Kounias–Petros im Original; eigene Reichweitenrechnung | **Keine Vorwegnahme für alle ungeraden q ≥ 7 gefunden.** Für q=5 bereits aus älteren Resultaten; für q gerade und 36 ∤ q schon 1975. Für t ≥ q liefert Bush selbst die stärkere bzw. gleiche Schranke t+1. |
| Metadaten Bush, Ball, KKÖ | Originale bzw. Autoren-Volltexte und bibliographische Verlagsdaten | Alle drei bibliographischen Angaben stimmen. Die Reichweite muss explizit unterschieden werden. |
| Wichtigster noch nicht im Volltext geprüfter älterer Titel | Sonnino 1995 | Bisi–Rinaldi nennen ihn ausdrücklich als Vorläufer ihres **miquelschen** Resultats. Ein allgemeiner feldfreier Satz ist daraus nicht belegt; Restunsicherheit bleibt. |
| Interner Beweisstand | Repo, übernommen | Nr. 357 ist im geprüften Stand als gegengelesen (B) verzeichnet; Lean-Formalisation mit grünem CI-Lauf 51152265499 wird berichtet. Ich habe Lean hier nicht erneut ausgeführt. |

**Einreichungsempfehlung:** Satz K als eigenständige allgemeine geometrische Aussage mit dem nichtlinearen Stärke-4-MDS-Korollar einreichen. Die Literaturprüfung liefert keinen Anlass, auf eine bereits bekannte allgemeine Aussage zurückzuziehen. Das ist eine begrenzte negative Rechercheaussage, keine Garantie weltweiter Priorität.

**Besonders wichtig:** In einer zugänglichen Autorenfassung von Alderson (2005) steht eine scheinbar vorwegnehmende Schranke ohne die nötige Geradeheitsannahme. Der Beweisweg trägt dort nur für gerades q; Alderson–Bruen–Silverman (2007) formulieren ihn ausdrücklich für gerades q. Das ist kein Nachweis einer älteren allgemeinen ungeraden Schranke (siehe §4.1).

## 2. Abgrenzung der mathematischen Aussagen

Sei q die Anzahl der Symbole und t die Stärke. Ein Index-1-OA hat q^t Zeilen und in jeder Wahl von t Spalten jedes t-Tupel genau einmal. Das ist äquivalent zu einem MDS-Code der Länge n, Größe q^t und Mindestdistanz n−t+1. Es wird keine Addition des Alphabets vorausgesetzt.

Die Bogen-Definition ist wichtig: Die q+1 Punkte liegen auf verschiedenen Erzeugern einer Laguerre-Ebene und treffen jeden Kreis höchstens dreimal. Dies ist genau der Arkbegriff, den Bisi–Rinaldi benutzen, nicht etwa ein beliebiges Oval einer abgeleiteten projektiven Ebene.

Ein hypothetisches OA(q⁴;4,q+2,q) liefert bei Fixieren eines Symbols in einer Spalte ein OA(q³;3,q+1,q), also eine Laguerre-Ebene. Eine Zeile mit anderem Symbol in jener Spalte liefert einen (q+1)-Bogen: Vier Übereinstimmungen mit einem Kreis würden die Injektivität einer Viererspaltenprojektion des ursprünglichen Arrays verletzen. Deshalb schließt K das OA für ungerades q ≥ 7 aus.

Für t ≥ 4 fixiert man t−4 Spalten. Ist n ≥ q+t−2, verbleiben mindestens q+2 Spalten in einem Stärke-4-OA; man kann auf q+2 Spalten beschränken. Der Ausschluss liefert daher n ≤ q+t−3. **Diese Folgerung gilt mit K allein für ungerades q ≥ 7; mit dem älteren q=5-Ergebnis für ungerades q ≥ 5.** Für q=3 wäre die pauschale Formulierung falsch: Die 81 Wörter in {0,1,2}⁵ mit Koordinatensumme 0 mod 3 bilden ein OA der Stärke 4 mit fünf Spalten, während q+t−3=4 wäre.

Bei t=4 ist die neue Schranke n≤q+1 die MDS-Vermutung für diese Dimension. Für ungerade Primzahlpotenzen q≥5 existiert die Länge q+1 durch den erweiterten Reed–Solomon-Code (Polynome vom Grad höchstens 3, Auswertung an allen q Feldpunkten und führender Koeffizient). Für beliebige Alphabete ist die Aussage hingegen eine obere Schranke, keine Existenzbehauptung. Bei höheren t ist die Folgerung **nicht** die volle MDS-Vermutung n≤q+1: Sie gewinnt zunächst nur eine Einheit gegen Bush. Für t=q−1 gibt es zusätzlich einen älteren Entfernung-4-Ausschluss (siehe Bespalov unten).

## 3. Laguerre-Ebenen, Benz-Geometrie und verallgemeinerte Vierecke

### 3.1 Bisi–Rinaldi (entscheidende Primärquelle)

Cinzia Bisi und G. Rinaldi, *Arcs in Laguerre planes*, Pure Mathematics and Applications **11**(1) (2000), 23–32. [Originalscan](https://docente.unife.it/cinzia.bisi/PUMA170.pdf), [Archivkopie](https://web.archive.org/web/20240706002920id_/https://docente.unife.it/cinzia.bisi/PUMA170.pdf).

**Zugang:** Originalvolltext als Scan beschafft, Definition und Proposition 2 auf S. 25–27 kontrolliert (einschließlich der gedruckten Ungleichheitszeichen), Literaturverzeichnis eingesehen.

- Definition 1: unabhängige Punkte (verschiedene Erzeuger), höchstens drei auf einem Kreis.
- **Proposition 2, S. 26:** In einer miquelschen Laguerre-Ebene ungerader Ordnung q≥5 hat jeder Bogen höchstens q Punkte; ferner gibt es genau q³(q+1)(q−1) vollständige q-Bögen.
- Der Beweis benutzt eine abgeleitete desarguessche projektive Ebene, den Kegelschnittsatz von Segre und die Eindeutigkeit eines Kegelschnitts mit vorgegebenen Inzidenz-/Tangentenbedingungen. Der Text nennt ausdrücklich die miquelsche Voraussetzung; sie lässt sich nicht durch bloße Parität ersetzen.
- Bemerkung 2 behandelt den positiven Grenzfall q=3; die Propositionen zu geraden Ordnungen haben zusätzliche Voraussetzungen und andere Reichweite.

**Priorität:** dieselbe geometrische Obstruktion im klassischen Spezialfall, sogar mit q=5; **keine** Vorwegnahme des feldfreien Satzes. Als engste geometrische Vorgängerquelle prominent zitieren.

### 3.2 Sonnino 1995: noch verbleibende Restunsicherheit

A. Sonnino, *k-archi nei piani di Benz*, Note di Matematica **15**(1) (1995), 111–119, [DOI](https://doi.org/10.1285/i15900932v15n1p111), [zbMATH-Referat](https://api.zbmath.org/v1/document/1138719), [Autorenprofil](https://unibas-it.academia.edu/AngeloSonnino).

**Zugang:** Referat, bibliographische Daten und tatsächliche Zitierstelle in Bisi–Rinaldi; **Originalvolltext nicht geprüft**. Das Referat beschreibt die Verallgemeinerung des Bogenbegriffs auf Benz-Ebenen und Beispiele. Bisi–Rinaldi nennen Sonnino unmittelbar vor Proposition 2 für den bereits bekannten miquelschen Höchstwert q und beweisen diesen erneut mit anderer Methode. Aus den zugänglichen Quellen ergibt sich kein allgemeiner Satz für beliebige Laguerre-Ebenen. Wegen der thematischen Nähe sollte dieser Titel als verbliebene Volltextlücke ausdrücklich genannt werden; ich leite aus der späteren Zitation keine definitive Aussage über jeden Satz im älteren Original ab.

### 3.3 Kleine Ordnungen: Chen–Kaerlein und Steinke

C. Chen und G. Kaerlein, *Eine Bemerkung über endliche Laguerre- und Minkowski-Ebenen*, Geometriae Dedicata **2** (1973), 193–194. **Original nicht geprüft.** Aussage nach Steinke (1992), S. 258, und Monzillo–Penttila–Siciliano (2024), §1.3: Eine Laguerre-Ebene ungerader Ordnung mit desarguesscher Ableitung ist miquelsch. Das ist ein Klassizitätskriterium, nicht der feldfreie Bogen-Ausschluss.

G. F. Steinke, *A Remark on Benz Planes of Order 9*, Ars Combinatoria **34** (1992), 257–267. [Originalscan des Verlags](https://combinatorialpress.com/article/ars/Volume%20034/volume-34-paper-26.pdf). **Originalvolltext**, insbesondere Theorem A und Theorem C, S. 259, geprüft. Theorem A schließt jede der drei nichtdesarguesschen projektiven Ebenen der Ordnung 9 als Ableitung einer Laguerre-Ebene aus. Theorem C folgert insbesondere: Jede Laguerre-Ebene der Ordnung 9 ist miquelsch. Zusammen mit Bisi–Rinaldi Proposition 2 ergibt dies den q=9-Bogen-Ausschluss und damit den Ausschluss eines (11,9⁴,8)-Codes **bereits aus publizierter Literatur**. Das ist auch dann Priorität für den Einzelfall, wenn kein älteres Paper den Codeparameter in genau dieser Form nennt.

G. Monzillo, T. Penttila und A. Siciliano, *Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order*, Designs, Codes and Cryptography **92** (2024), 2183–2196, [§1.3](https://link.springer.com/article/10.1007/s10623-024-01385-y). **Volltext, Einleitung geprüft.** Ohne zusätzliche Hypothesen sind die Laguerre-Ebenen der Ordnungen 2,3,4,5,7,9 bis auf Isomorphie klassifiziert; die ungeraden darunter sind miquelsch. Die klassische Einordnung für q=5,7,9 ist folglich kein neuer Teil des Satzes. Die Einleitung gibt keine allgemeine Klassifikation für q≥11.

### 3.4 Antireguläre verallgemeinerte Vierecke (GQ)

- B. Bagchi, A. E. Brouwer und H. A. Wilbrink, *Notes on binary codes related to the O(5,q) generalized quadrangle for odd q*, Geometriae Dedicata **39** (1991), 339–355. [Institutionelles Referat](https://research.tue.nl/en/publications/notes-on-binary-codes-related-to-the-o5q-generalized-quadrangle-f). **Referat, Original nicht geprüft.** Ein antiregulärer Punkt in einem geeigneten GQ(q,q) ungerader Ordnung erzwingt die Antiregularität aller Punkte. Das erklärt den bekannten Rahmen der lokalen Regeln; es ist keine Klassifikation aller Laguerre-Transversalen.
- A. Y. Pun und P. P. W. Wong, *A geometric proof of a theorem on antiregularity of generalized quadrangles*, Designs, Codes and Cryptography **64** (2012), 255–263. [Autoren-/Universitätsvolltext](https://hub.hku.hk/bitstream/10722/144944/1/fulltext.pdf). **Volltext, Einleitung und geometrisches Klassizitätskriterium geprüft.** Die Autoren geben den geometrischen Beweis von Bagchi–Brouwer–Wilbrink, Theorem 3.8, für GQ der Ordnung s>1. Das in der Einleitung zitierte Kriterium von Mazzocca bzw. Payne–Thas betrifft ein GQ mit antiregulärem Punkt x: Es ist genau dann klassisch, wenn ein zu x kollinearer Punkt y≠x eine desarguessche assoziierte affine Ebene besitzt. Die allgemeine Klassizität antiregulärer GQ bleibt dort ausdrücklich offen. Kein Ausschluss eines Laguerre-(q+1)-Bogens festgestellt.
- G. F. Steinke und M. J. Stroppel, *Generalized quadrangles, Laguerre planes and shift planes of odd order*, Innovations in Incidence Geometry **17** (2019), 47–52. [Verlagsvolltext](https://msp.org/iig/2019/17-1/iig-v17-n1-p04-p.pdf). **Volltext, insbesondere §2.3.** Die Beziehung ungerader endlicher Laguerre-Ebenen zu antiregulären GQ(q,q) und Klassizitätsaussagen unter zusätzlichen Symmetriebedingungen (Elation, Zweifachtransitivität) sind bekannt. Kein allgemeiner Bogen-Ausschluss.

**Einordnung:** Der GQ-Rahmen und die Antiregularität sind nicht die Prioritätsbehauptung. Neu ist nach dem Abgleich die zusätzliche Kreuzkopplung für einen hypothetischen Bogen, welche zur globalen Unvereinbarkeit führt. Auch eine hypothetische nichtmiquelsche Ebene wird so erfasst, ohne zunächst ihre Existenz oder Klassifikation entscheiden zu müssen.

## 4. MDS-Codes

### 4.1 Alderson und Alderson–Bruen–Silverman

T. L. Alderson, *Extending MDS Codes*, Annals of Combinatorics **9** (2005), 125–135. [DOI](https://doi.org/10.1007/s00026-005-0245-7), [Autoren-Volltext](https://www.unb.ca/faculty-staff/directory/_resources/pdf/sase/alderson/mds-codes.pdf#page=8).

**Zugang:** Autorenfassung vollständig, relevante Aussagen und Korollar 4.1 im PDF-Bild kontrolliert; von der publizierten Endfassung war nicht der gesamte Text zugänglich.

- Theorem 8 behandelt die Erweiterbarkeit von MDS-Codes der Länge q+k−2: Die dortige Geradeheitsbedingung ist entscheidend.
- Korollar 4.1 der Autorenfassung lautet dem gedruckten Wortlaut nach n≤q+k−3 für 36∤q und k≥4, ohne explizites „q even“. Das kann nicht als bewiesener allgemeiner Satz gelesen werden: Der Übergang schließt bei geradem q die Erweiterung auf die höhere Länge aus, weil die notwendige Erweiterung existieren müsste; bei ungeradem q liefert er lediglich Nicht-Erweiterbarkeit. Das q=3-Paritätscode-Beispiel widerspricht dem wörtlichen unbeschränkten Korollar. Ich behaupte nicht, dass derselbe Auslassungsfehler in der publizierten Endfassung steht.
- Die nachfolgende Arbeit derselben Forschungsrichtung klärt genau diese Reichweite.

T. L. Alderson, A. A. Bruen und R. Silverman, *Maximum distance separable codes and arcs in projective spaces*, Journal of Combinatorial Theory A **114** (2007), 1101–1117. [DOI](https://doi.org/10.1016/j.jcta.2006.11.005), [publizierter Volltext im Autorenupload](https://www.researchgate.net/publication/220074697_Maximum_distance_separable_codes_and_arcs_in_projective_spaces).

**Zugang:** Volltext eingesehen. Lemma 1.2(c) gibt die bekannte Bush-Schranke. Die Diskussion auf S. 1103 nennt n≤q+k−3 gerade für **gerades** q und 36∤q; die allgemeine Frage bleibt offen. Corollary 6.6 / Theorem 7.16 behandeln Erweiterungen hinreichend langer **linearer** MDS-Codes; die Maximalität entsprechender linearer Codes ungerader Ordnung bedeutet, dass auch eine beliebige einzelne zusätzliche Koordinate keinen solchen vorgegebenen Code erweitern kann. Daraus folgt kein Ausschluss eines beliebigen nichtlinearen Codes, dessen Verkürzung/Punktierung nicht als linear bekannt ist.

**Priorität:** Keine belastbare Vorwegnahme. Der scheinbar allgemeine Satz in der 2005-Autorenfassung verdient gerade in einer maßgeblichen Prioritätsprüfung eine explizite Warnung.

### 4.2 Kokkala–Krotov–Östergård 2015 und Folgearbeiten

J. I. Kokkala, D. S. Krotov und P. R. J. Östergård, *On the Classification of MDS Codes*, IEEE Transactions on Information Theory **61**(12) (2015), 6485–6492. [DOI](https://doi.org/10.1109/TIT.2015.2488659), [Autoren-Volltext, arXiv:1411.5822](https://arxiv.org/pdf/1411.5822), [Aalto-Metadaten](https://research.aalto.fi/en/publications/on-the-classification-of-mds-codes/).

**Zugang:** Autoren-Volltext, bibliographische Daten der Journalfassung geprüft. Theorem III.7 (Nummerierung des Preprints) stellt für q=5,7 und k,d≥3 fest, dass alle entsprechenden MDS-Codes zu linearen Codes äquivalent sind. Corollary III.8 gibt für diese Alphabete bei k≥2,d>2 den Längenbereich n≤q+1. Speziell (7,5⁴,4) und (9,7⁴,6) existieren nicht. Hier ist keine Linearitätsannahme an den Eingabecode erforderlich.

J. I. Kokkala und P. R. J. Östergård, *Further Results on the Classification of MDS Codes*, Advances in Mathematics of Communications **10**(3) (2016), 489–498. [Volltext](https://arxiv.org/pdf/1504.06982), [DOI](https://doi.org/10.3934/amc.2016020). **Volltext**, Klassifikation für kleine Alphabete 7,8; keine allgemeine ungerade Schranke.

J. I. Kokkala, *Computational Methods for Classification of Codes* (Aalto, Dissertation 2017), [Hochschulnachweis](https://research.aalto.fi/en/publications/computational-methods-for-classification-of-codes/). **Referat und zugängliche Ausschnitte**, nicht gesamte Dissertation im Volltext geprüft. Klassifikationsmethoden und Resultate für beschränkte kleine Alphabete; kein darüber hinausgehender Beleg für Satz K gefunden.

### 4.3 Ball 2012 und die lineare MDS-Vermutung

S. Ball, *On sets of vectors of a finite vector space in which every subset of basis size is a basis*, Journal of the European Mathematical Society **14**(3) (2012), 733–748. [Verlagsseite](https://ems.press/journals/jems/articles/4400), [DOI](https://doi.org/10.4171/JEMS/316), [Autoren-Volltext](https://web.mat.upc.edu/simeon.michael.ball/jems-mds-conj-revised.pdf).

**Zugang:** Volltext, Theoreme 1.7 und 1.9. Für q=p^h und k≤q liefert Theorem 1.7 die Vektormengenschranke q+k+1−min(k,p); Theorem 1.9 verbessert sie für q>k>p und k≥4 auf q+k−p. Insbesondere ergibt sich k=4 für ungerade Primzahlpotenzen q≥5 die Länge höchstens q+1 (p≥5 über 1.7, p=3 über 1.9). Die Vektoren liegen jedoch in einem endlichdimensionalen **Feldvektorraum**, und die Aussagen beziehen sich auf lineare Codes. Auch die älteren linearen geometrischen Resultate zu Bögen in PG(3,q) sind keine Aussagen über beliebige MDS-Codes.

S. Ball und J. De Beule, [arXiv:1201.5994](https://arxiv.org/abs/1201.5994), 2012: **Referat**; weitere lineare Resultate bei k≤2p−2, ebenfalls unter Körperannahme.

### 4.4 Krotov, Potapov und Bespalov: nichtlineare Methoden

- V. N. Potapov, [arXiv:1510.06212](https://arxiv.org/pdf/1510.06212): **Volltext**, Anzahl von mehrdimensionalen lateinischen Quadraten und Systemen orthogonaler lateinischer Würfel bzw. der zugehörigen MDS-Codes; Zählung bei festgehaltenen Rahmenparametern und wachsendem Alphabet ist keine Nichtexistenzschranke für n=q+2.
- V. N. Potapov, *Embedding in MDS codes and Latin cubes*, [arXiv:2109.14962](https://arxiv.org/pdf/2109.14962): **Volltext**, Theorem 1, Einbettung eines Codes in einen MDS-Code mit gleichbleibender Länge und Distanz bei Vergrößerung des Alphabets. Das fixed-alphabet-Problem von Satz K folgt nicht.
- E. Bespalov, *On the non-existence of extended 1-perfect codes and MDS codes*, Journal of Combinatorial Theory A **189** (2022), 105607. [Verlagsvolltext](https://www.sciencedirect.com/science/article/pii/S0097316522000152), [DOI](https://doi.org/10.1016/j.jcta.2022.105607). **Volltext**, Corollaries 1 und 2: Erweiterte perfekte Codes haben gerade Länge; insbesondere existiert im Hammingraum H(q+2,q) für ungerades q kein MDS-Code mit Mindestdistanz 4. Das sind die Parameter (q+2,q^(q−1),4), also Stärke q−1. Für q=5 betrifft das gerade Stärke 4, sonst nicht. Nichtlineare MDS-Codes verfügen nicht allgemein über den linearen Dualitätsoperator, der daraus einen Ausschluss anderer Dimensionen machen würde.
- V. N. Potapov, *Perfect Combinatorial Structures in Coding Theory and Cryptography*, [arXiv:2609.09225v2](https://arxiv.org/html/2609.09225v2), September 2026. **Volltext**, §17.6, Remark 17.4 und Liste offener Fragen. Die allgemeine nichtlineare MDS-Frage wird noch als offen eingeordnet; der ältere Bespalov-Ausschluss für Distanz 4 wird berücksichtigt. Das ist ein zeitnaher Gegencheck, aber kein Beweis, dass gerade der Spezialfall Stärke 4 bis zum heutigen Datum offen war.

Weitere Suchungen zu Krotov/Potapov (Switching, äquivalente und additive Codes, MDS-Bitrades) betreffen Konstruktionen, Äquivalenzklassen, Sonderalphabete oder Distanzen, nicht den allgemeinen Ausschluss in (2). Bei der jüngsten MDS-Literatur wurde unter anderem T. L. Alderson [arXiv:2604.03784v3](https://arxiv.org/html/2604.03784v3) im Volltext geprüft: Theorem 4.1 greift die Bruen–Silverman-Nichtexistenzschranken für die längere, Singleton-/Bush-extremale Konstellation auf; weitere gewichtsspezifische Resultate in Dimension vier liefern keinen allgemeinen Ausschluss der hier um eins kürzeren Länge. Die neueren linearen Preprints [2610.03740v2](https://arxiv.org/html/2610.03740v2) und [2612.20692v1](https://arxiv.org/html/2612.20692v1) (Aussagen im Volltext geprüft, nicht ihre Beweise) behandeln MDS-Codes über Feldvektorräumen und sind keine Vorwegnahme von (2).

## 5. Orthogonale Arrays der Stärke vier

### 5.1 Bush 1952 im Original

K. A. Bush, *Orthogonal Arrays of Index Unity*, The Annals of Mathematical Statistics **23**(3), 426–434 (1952). [DOI](https://doi.org/10.1214/aoms/1177729387), [Originalscan im Webarchiv](https://web.archive.org/web/20220124001204id_/https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-23/issue-3/Orthogonal-Arrays-of-Index-Unity/10.1214/aoms/1177729387.pdf).

**Zugang:** Verlagsoriginal als archivierter Scan, S. 427, 430–431 geprüft.

- S. 427: Für q≤t ist die Anzahl der Spalten höchstens t+1.
- S. 430–431: Für ungerades q und 3≤t≤q ist die Spaltenzahl höchstens q+t−2; im nichttrivialen Bereich q>t ist dies die übliche Bush-Schranke. Für gerade q und t≤q steht die Schranke q+t−1.
- Bush gibt auf S. 431 explizit für q=5,t=4 den Wert sieben als obere Schranke an, nicht sechs. Sein anschließender §3 über Konstruktionen setzt Primzahlpotenzen voraus, die genannten Nichtexistenzschranken jedoch nicht.

Der Unterschied zu Satz K liegt somit genau in einer Spalte im ungeraden Bereich 4≤t<q: bei t=4 wird aus q+2 jetzt q+1. Die Angabe in den Einreichungsmetadaten ist korrekt.

### 5.2 Kounias–Petros 1975 im Original (wichtige zweite Primärquelle)

S. Kounias und C. I. Petros, *Orthogonal arrays of strength three and four with index unity*, Sankhyā: The Indian Journal of Statistics, Series B **37**(2) (1975), 228–240. [Originalscan im Autorenupload](https://www.researchgate.net/profile/Stratis-Kounias/publication/266828618_Orthogonal_arrays_of_strength_three_and_four_with_index_unity/links/583a0b3b08ae3d91723f6571/Orthogonal-arrays-of-strength-three-and-four-with-index-unity.pdf), [JSTOR 25051955](https://www.jstor.org/stable/25051955).

**Zugang:** Volltext als fotografierter Originalscan erhalten, Theoreme auf S. 235–239 einschließlich gedruckter Bedingungen kontrolliert.

- Theorem 3.1, S. 235: Das Stärke-4-Array mit q+2 Spalten für gerades q>2 lässt sich um eine weitere Spalte erweitern.
- Theorem 3.2, S. 236–238: Für gerades q≥4 mit 36∤q gibt es höchstens q+1 Spalten bei Stärke 4.
- Corollary 1, S. 238: Für 4≤t≤q, **gerades** q, 36∤q gilt n≤q+t−3.
- Theorem 3.3, S. 238–239: Für q=5 beträgt die maximale Spaltenzahl bei Stärke 4 genau sechs.

Die Formel aus (3) steht damit seit 1975 in der Literatur, aber für einen anderen (geraden) Parameterbereich. Der spezielle ungerade Fall q=5 ist ebenfalls alt; **der allgemeine ungerade Satz ist nicht enthalten.** Diese Abgrenzung ist besonders wichtig, da eine reine Formelsuche hier einen falschen Prioritätstreffer produzieren kann.

### 5.3 Hedayat–Stufken und Hedayat–Sloane–Stufken

A. S. Hedayat und J. Stufken, *On the Maximum Number of Constraints in Orthogonal Arrays* (1989), [Originalvolltext](https://www.researchgate.net/profile/John-Stufken/publication/38359248_On_the_Maximum_Number_of_Constraints_in_Orthogonal_Arrays/links/55b4bb4d08aed621de0278bf/On-the-Maximum-Number-of-Constraints-in-Orthogonal-Arrays.pdf). **Volltext**, Theorem 2, S. 449: die drei bekannten Bush-Bereiche q≤t, gerade q bzw. t=2, und ungerade q>t≥3 werden ausdrücklich unterschieden. Der ungerade Zweig lautet q+t−2.

A. S. Hedayat, N. J. A. Sloane und J. Stufken, *Orthogonal Arrays: Theory and Applications*, Springer 1999. [Verlagsnachweis](https://link.springer.com/book/10.1007/978-1-4612-1478-6), [Autoren-Errata](https://neilsloane.com/doc/OA.html). **Inhaltsverzeichnis, Autoren-Errata und zugängliche Ausschnitte; relevante Buchkapitel nicht vollumfänglich zugänglich, daher Originalbuchprüfung unvollständig.** Die Errata zu Theorem 2.23 (S. 27) weisen ausdrücklich auf eine Verbesserung nach Heise–Quattrocchi für **gerade** Alphabetgröße hin. Keine belegte allgemeine Verbesserung für ungerades q≥7 festgestellt.

Bruen–Silverman, *On the nonexistence of certain M.D.S. codes and projective planes* (1983), [bibliographischer Nachweis](https://geodesic.mathdoc.fr/item/MZ_1983__183_173313/). **Referat und Zitationen in ABS 2007 / Alderson 2026, Original nicht vollständig geprüft.** Die zitierte Nichtexistenz bei maximaler Bush-Länge q+k−1 hängt an Teilbarkeitsbedingungen für q (4 bzw. 36); sie erfasst nicht die Länge q+2 bei Dimension vier und ungeradem q.

## 6. Metadaten und präzise Neuheitsformulierung

| Eintrag | Urteil | Empfohlener Zusatz |
|---|---|---|
| Bush (1952), Ann. Math. Stat. 23, 426–434 | Richtig | q>t≥3, q ungerade: n≤q+t−2. Das Original schließt den Rand t=q ebenfalls ein, dort ist t+1 stärker. |
| Ball (2012), JEMS 14, 733–748 | Richtig | Lineare MDS-Codes / Bögen in einem Feldvektorraum, nicht beliebige Codes. |
| Kokkala–Krotov–Östergård (2015), IEEE TIT 61, 6485–6492 | Richtig | q=5,7, unter den angegebenen Dimensions-/Distanzbedingungen auch beliebige Codes, nicht nur lineare. |
| Bisi–Rinaldi (2000) | Ergänzen, falls nicht bereits enthalten | Proposition 2, miquelian, ungerades q≥5, keine (q+1)-Bögen. |
| Kounias–Petros (1975) | Ergänzen | Theorem 3.3: q=5; Corollary 1: gerades q mit 36∤q. |
| Steinke (1992) | Ergänzen | Theorem C: Ordnung 9 immer miquelsch; mit Bisi–Rinaldi liefert dies den alten q=9-Fall. |

Die drei vom Auftrag genannten Metadatenangaben wurden geprüft. Eine separate Einreichungs-Metadatendatei habe ich im genannten main-Stand nicht identifiziert, daher keine Aussage über weitere, nicht im Auftrag übermittelte Einträge.

**Zitierfähiger englischer Vorschlag für Palomar/Paper** (eigene Formulierung, keine wörtliche Literaturübersetzung):

> We prove that a finite Laguerre plane of odd order q admitting a transversal arc of size q+1 must have q≤5, without assuming that the plane is Miquelian or that its derived affine planes are Desarguesian. Consequently, no MDS code with length q+2, cardinality q⁴ and minimum distance q−1 exists over an arbitrary alphabet of odd size q≥7. The Miquelian case is classical (Bisi and Rinaldi, Proposition 2), and the cases q=5,7 and 9 are already covered by earlier results, directly or through the classification of the corresponding geometries. We are not aware of a prior proof of the unrestricted odd-order statement. By shortening, index-one orthogonal arrays of strength t≥4 over alphabets of odd size q≥7 have at most q+t−3 columns; the known case q=5 extends the corollary to all odd q≥5.

Nicht schreiben: „We solve the nonlinear MDS conjecture.“ Präziser: **We establish the odd-alphabet, dimension-four case of the unrestricted MDS length conjecture.** Auch „first result for q≥11“ wäre ohne Ausnahmen zu breit: Bei einzelnen q können bereits projektive Ebenen bzw. geeignete Netze aus anderen Gründen nicht existieren. Beispielsweise schränkt die Bruck–Ryser-Obstruktion die zulässigen Ordnungen ein. Eine Klassifikation der Laguerre-Ebenen ist kein Teil von K.

## 7. Relevanz für die Fachwelt (zwei Sätze)

Ja: Ein voraussetzungsfreier Ausschluss in Dimension vier für beliebige ungerade Alphabetgrößen ist für die Kodierungstheorie ein substantieller Beitrag zu einer klassischen MDS-Vermutung, weit jenseits eines einzelnen verbesserten Tabellenwerts. Für die endliche Geometrie ist gerade das feldfreie (q+1)-Bogen-Hindernis mit seiner Kreuzkopplung publizierenswert, weil es den klassischen Satz für miquelsche Ebenen ohne deren Klassifikation auf beliebige Laguerre-Ebenen überträgt.

## 8. Recherchegrenze

Gezielt geprüft wurden die angeforderten Autoren und ihre unmittelbaren Zitationsketten, historische Originalscans, aktuelle arXiv-Volltexte, bibliographische Kataloge und auffindbare Referate unter den Suchbegriffen Laguerre arc, Benz plane, non-Miquelian Laguerre plane, nonlinear MDS length, orthogonal arrays strength four, index unity, antiregular generalized quadrangle. Die zugänglichen Originale von Bisi–Rinaldi, Kounias–Petros, Bush und Steinke wurden gegenüber früheren Literaturwachen besonders vertieft. Die nicht beschaffbaren Originale sind oben einzeln ausgewiesen; insbesondere bleibt Sonnino 1995 offen. Der Befund ist eine dokumentierte Prioritätsprüfung, keine erneute mathematische Gegenlesung und kein endgültiges Urteil, dass in der gesamten Weltliteratur kein gleichwertiger Satz existiert.
