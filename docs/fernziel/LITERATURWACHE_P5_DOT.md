# Literaturwache zu P5, additiven MDS-Codes über F₂₅ und Pseudo-Ovalen

**Stand: 1. Januar 2027. Ergebnis zuerst.**

**Die Prioritätswarnung bestätigt sich.** Bryan Sanchez' Preprint vom 22.12.2026 existiert; ich habe das Original-PDF über alphaXiv und den zugehörigen Quellcode in der Version v1.0.0 geöffnet. Sein Lemma 4.3 ist tatsächlich stärker als unser Satz P5. Zusammen mit etablierten geometrischen Sätzen impliziert es auch alle drei hier zu prüfenden Folgerungen. Die Rechenarbeit bei uns verliert dadurch nicht ihren Wert, aber ihre Einordnung als mathematischer Erstnachweis wäre nicht vertretbar, solange Sanchez' Lemma Bestand hat.

| Ergebnis | Belegart | Priorität / Geltungsbereich |
|---|---|---|
| P5: jede Projektion eines 25-Pseudo-Bogens in PG(5,5) hat reguläre Bruck-Ergänzung | Ü + H | Direkt aus Sanchez, Lemma 4.3; dort sogar ≥22 statt 24 projizierte Geraden |
| Alle additiven [26,4,23]₂₅ sind additiv äquivalent zum erweiterten RS-Code | H aus Ü | Folgt aus Lemma 4.3, Ball–Gamboa–Lavrauw Thm. 13 und Segre; bei Sanchez nicht ausdrücklich formuliert |
| Alle Pseudo-Ovale in PG(5,5) sind Pseudo-Kegelschnitte | H aus Ü | Folgt sowohl aus P5 als auch direkt aus Sanchez, jeweils über Casse–Thas–Wild |
| Alle 25-Pseudo-Bögen in PG(5,5) liegen in Pseudo-Kegelschnitten | H aus Ü | Folgt aus Lemma 4.3, Penttila–Van de Voorde Cor. 20 und deren §2 |
| Kein additiver (27,25⁵,23)₂₅-Code | H aus Ü | Folgt bereits aus geometrischem Kern von Sanchez; allgemeiner für Dimension 4–7 |
| TGQ der Ordnung (25,25) klassisch; Elations-Laguerre-Ebene der Ordnung 25 miquelsch | H aus Ü | Konsequenzen der Pseudo-Oval-Klassifikation für diese Strukturklassen |
| Sanchez' endliche Ausschlüsse unabhängig verifiziert? | V | Original und zentrale Quellcodestellen gelesen; keinen vollständigen fremden Rechenlauf, keinen Lean-Kernelcheck durchgeführt |

**Empfehlung:** P5 nicht als neue mathematische Entdeckung allein einreichen. Eine kurze, ausdrücklich unabhängige Verifikation mit direkter geometrischer Klassifikation kann nützlich sein; am stärksten wäre sie mit einer nachprüfbaren Formalisierung oder einer neuen, über Ordnung 25 hinaus tragenden Methode.

Belegarten: **Ü** = aus benannter Quelle übernommen (Lesestatus jeweils angegeben); **H** = hier hergeleitete Implikation; **V** = offene Frage, Einschätzung oder Suchgrenze. Externe Behauptungen werden hier nicht allein aufgrund ihrer Veröffentlichung als geprüft gewertet. Repo unverändert.

Lesestand: main nach Merge von [#950](https://github.com/Justus42/covering-arrays-theory/pull/950), Commit [7036f15cc9f1537c9a23540c379dff15d2e06713](https://github.com/Justus42/covering-arrays-theory/tree/7036f15cc9f1537c9a23540c379dff15d2e06713), Merge 01.01.2027, 20:56 UTC. Gelesen: [THEOREMS Nr. 470](https://github.com/Justus42/covering-arrays-theory/blob/7036f15cc9f1537c9a23540c379dff15d2e06713/docs/THEOREMS.md), [STAERKE5_P4_P5_OPUS.md](https://github.com/Justus42/covering-arrays-theory/blob/7036f15cc9f1537c9a23540c379dff15d2e06713/docs/fernziel/STAERKE5_P4_P5_OPUS.md), [Abnahme, Nachträge 435–437](https://github.com/Justus42/covering-arrays-theory/blob/7036f15cc9f1537c9a23540c379dff15d2e06713/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md). Der Gemini-Fund wurde anhand der Originalquellen geprüft, nicht lediglich aus seinem Bericht übernommen.

## 1. Sanchez: Original, Satzgehalt und Rechnung

### 1.1 Original zugänglich (Ü)

Bryan Sanchez, *Certified distance bounds for additive stabilizer codes through length sixty*, Preprint v1.0.0, 22.12.2026.

- [DOI 10.5281/zenodo.25509625](https://doi.org/10.5281/zenodo.25509625); Zenodo selbst nicht erfolgreich abgerufen.
- [alphaXiv-Landingpage](https://www.alphaxiv.org/abs/2612.stabilizer-distance-atlas) nennt Autor und Einreichungsdatum 22.12.2026.
- [Original-PDF, 18 Seiten](https://www.alphaxiv.org/abs/2612.stabilizer-distance-atlas.pdf), über den PDF-Link der Landingpage geöffnet; Titelseite nennt ausdrücklich die oben stehende DOI und Version. §4, §4.1 (gedruckte S. 5–7) und die Verifikationsbeschreibung §8 gelesen. Es handelt sich nicht um das maschinelle alphaXiv-Abstract.
- [Begleitcode v1.0.0](https://github.com/Brsanch/stabilizer-distance-atlas/tree/v1.0.0), tatsächliches Repository. Der Code ist öffentlich einsehbar.
- Die Arbeit ist als Preprint, nicht als begutachteter Zeitschriftenartikel, zu behandeln. Die Angabe zur KI-Unterstützung steht in der Arbeit; sie entscheidet nichts über die mathematische Korrektheit. Den Zenodo-Zeitstempel konnte ich nicht separat bestätigen. Das Datum der zugänglichen Veröffentlichung ist auf der Landingpage ausgewiesen.

**Lemma 4.3**, S. 5, wörtlicher Satz:

> A liftable partial spread of at least 22 lines in PG(3, 5) lies in a field spread.

**Theorem 4.2**, S. 5: Voraussetzungen in Formeln: \(t\ge4,\ n\ge27,\ n-k=2t,\ n-t\ge20\). Die Konklusion lautet wörtlich:

> Then D₅(n, k) ≤ t.

D₅ bezeichnet dort den maximalen Abstand eines additiven Stabilizercodes auf 5-dimensionalen lokalen Systemen. Es ist **nicht** die klassische MDS-Codenotation mit Alphabetgröße 25. Entscheidend für uns ist Lemma 4.3: Liftbarkeit meint Graphen von F₅-Zweiräumen in F₅⁶, die zusammen mit der Kernachse jede Dreierauswahl direkt aufspannen. Eine Isotropieannahme ist in diesem Lemma nicht enthalten.

### 1.2 Wie wird das belegt? (Ü; Original §4.1, Code gelesen)

Die Klassifikation ist endlich und computerunterstützt. Ihre Hauptteile:

- Ein maximales Teilsystem mit 22–26 Geraden ist entweder voll oder hat genau 22 Geraden: Lochzählung in Ebenen und Blocking-Set-Test in PG(2,5).
- Für volle Spreizungen: Normierung auf drei Geraden, 365 Matrixkandidaten, 19 Konjugationsklassen, 12.396 Blätter, schließlich 21 PGL-Klassen (eine regulär).
- Für jede der 20 nichtregulären Klassen werden sämtliche 14.950 Vierer-Löschmengen durch 94 unliftbare Teilmengen und deren Automorphismenbahnen abgedeckt.
- Für maximal unvollständige Spreizungen der Größe 22: Lochmengenklassifikation (25 normierte Lochmengen in einer Bahn), 68 Exact-Cover-Klassen, Bahnsumme 12.504; alle sollen unliftbar sein.

Der Lifttest setzt \(M_i,N_i\in M_2(\mathbb F_5)\) und prüft
\[
\det\big(N_j-N_a-(N_a-N_b)(M_a-M_b)^{-1}(M_j-M_a)\big)\ne0.
\]
Das ist genau die Dreier-Komplementaritätsbedingung nach Blockelimination. Das zentrale Problem ist also dasselbe wie bei uns, nicht bloß eine schwächere Distanzabschätzung.

**Quellcode (Ü, geöffnet):**

- [verify/check.py](https://github.com/Brsanch/stabilizer-distance-atlas/blob/v1.0.0/verify/check.py)
- [verify/exclusions/ququint_arc.py](https://github.com/Brsanch/stabilizer-distance-atlas/blob/v1.0.0/verify/exclusions/ququint_arc.py)
- [verify/exclusions/ququint_arc.cpp](https://github.com/Brsanch/stabilizer-distance-atlas/blob/v1.0.0/verify/exclusions/ququint_arc.cpp), Blob 31e98a61d9b1ac82f7a94aad3e24570bbb5ab0c8.

Die letzten beiden Dateien enthalten einen Python-Prüfwrapper und eigenständiges C++17 ohne externen Ebenenkatalog. Der Wrapper vergleicht eine 15-teilige erwartete Ausgabe. In `prove_all_nondesarguesian_s22` habe ich die Abbruchlogik gelesen: Eine Teilrechnung zählt nur bei Rückgabe UNSAT, bei der letzten Gesamtprüfung verlangt `require(res == 0,...)` den vollständigen Ausschluss. Der Knotendeckel von 5 bzw. 50 Millionen ist also nicht als Ausschluss vorgesehen. Es gibt eine desarguessche Positivkontrolle. Für die MPS-22-Klassifikation und die Körperausrichtung sind eigene Routinen vorhanden.

**Grenze dieser Literaturwache:** Ich habe die Aussage und zentrale Kontrollpfade im Quellcode gelesen, jedoch die fremde Enumeration nicht selbst ausgeführt und nicht jede Symmetriereduktion gegengelesen. Die genannten Zahlen sind Quellenbefunde, keine eigenen Messungen. Das Lemma bleibt bis zu einer unabhängigen Prüfung eine rechnerisch gestützte Behauptung des Preprints. Die Ausgangstabellen anderer numerischer Schranken im Preprint betreffen dessen umfassende Stabilizer-Auswertung, nicht die logische Form des geometrischen Lemmas 4.3.

## 2. Exakter Abgleich mit unseren Aussagen

### 2.1 P5 und (P4) (H)

Schreibe \(V=\mathbb F_5^6\). Ein 25-Pseudo-Bogen besteht aus 25 Zweiräumen \(L_i\), je drei mit direkter Summe \(V\). Der Quotient nach \(L_0\) enthält 24 paarweise disjunkte Zweiräume in Dimension vier. Die ursprünglichen \(L_i\) sind gerade der von Sanchez verlangte Lift.

24 ≥ 22, also liegen diese Quotientengeraden nach Lemma 4.3 in einer regulären Spreizung mit 26 Geraden. Ihre eindeutige Ergänzbarkeit folgt hier auch ohne einen zusätzlichen Satz: Die unbedeckten Punkte sind die Vereinigung zweier schiefer Geraden. Eine davon verschiedene Gerade enthält aus dieser Vereinigung höchstens zwei Punkte, kann also keine weitere Spreizungskomponente sein. Die zwei fehlenden Geraden müssen genau diese sein.

Damit ist **die gesamte Aussage P5, für jedes gewählte Element des Bogens**, enthalten.

Ein additiver [26,4,23]₂₅-MDS-Code entspricht 26 Zweiräumen in F₅⁸, je vier direkt (Ball–Gamboa–Lavrauw, Lemma 10 und §3, [Original](https://arxiv.org/pdf/2012.06183)). Jeder Zweierquotient enthält 24 Geraden und ist durch den Zwischenquotienten nach nur einem der beiden Elemente liftbar. Folglich sind alle 325 Zweierquotienten regulär: (P4) folgt.

### 2.2 RS-Äquivalenz (H aus Ü)

[Ball–Gamboa–Lavrauw, *On additive MDS codes over small fields*](https://arxiv.org/pdf/2012.06183), 2023, **Theorem 13**, Original S. 11: Bei einem Geradenbogen von mindestens q+k Elementen in PG(2k−1,q) genügt eine (k+1)-Teilmenge, deren Projektionen nach je k−2 Elementen in desarguesschen Spreizungen liegen.

Für q=5,k=4,n=26 ist 26≥9 und die Projektionsvoraussetzung aufgrund von §2.1 sogar für alle Paare gegeben. Also besitzt der ganze Code eine F₂₅-lineare Darstellung nach additiven Koordinatenwechseln. Darauf greift Segres klassische Klassifikation der (q+1)-Bögen in PG(3,q), q ungerade: Bei q=25 sind sie verdrehte Kubiken, die Generatoren sind nach projektiver Äquivalenz die einer erweiterten RS-Familie.

Primärreferenz: B. Segre, *Curve razionali normali e k-archi negli spazi finiti*, Ann. Mat. Pura Appl. 39 (1955), 357–379, [DOI](https://doi.org/10.1007/BF02410779). Der historische Volltext war nicht zuverlässig zugänglich; die genaue Klassifikationsaussage ist zusätzlich in der modernen Darstellung [*Absolute points of correlations of PG(3,q^n)*](https://link.springer.com/article/10.1007/s10801-020-00970-3), Einleitung und Referenz [34], belegt. Es ist die Äquivalenz im additiven Sinn (F₅-lineare bijektive Symboltransformationen und Spaltenpermutation), nicht die Behauptung, die ursprüngliche Darstellung sei schon F₂₅-linear.

**Folge:** Sanchez formuliert die RS-Klassifikation nicht als solchen Satz. Mathematisch fehlt für sie aber nach Lemma 4.3 kein neuer schwieriger Schritt.

### 2.3 Nichtexistenz bei Länge 27 (H)

Allgemeiner: Sei \(4\le u\le7\), und existiere ein additiver (27,25ᵘ,28−u)₂₅-MDS-Code. Seine Geraden in PG(2u−1,5) seien \(L_1,\ldots,L_{27}\). Der Quotient nach beliebigen u−2 davon hat \(27-(u-2)=29-u\ge22\) Elemente. Ein Zwischenquotient nach u−3 Elementen liefert einen 6-dimensionalen Lift. Also liegt jeder dieser Zweierquotienten in einer regulären Spreizung (L4.3).

Da \(27\ge5+u\), erfüllt der Bogen Ball–Gamboa–Lavrauw Thm. 13. Er reduziert sich zu einem F₂₅-linearen [27,u] MDS-Code. Dies ist nach [Ball–De Beule, *On sets of vectors … II*](https://arxiv.org/pdf/1201.5994), **Theorem 5.2**, Original S. 10, unmöglich: Bei nichtprimem q=pʰ und Dimension u≤2p−2=8 gilt Länge ≤q+1=26.

Somit sind die vier Fälle u=4,5,6,7 alle direkte Folgerungen. Insbesondere u=5 entspricht genau unserem (27,25⁵,23).

Dasselbe Argument ohne Ball–Gamboa–Lavrauw steht im Kern bereits in Sanchez' Herleitung zu Thm. 4.2: Seine Körperausrichtung für Graphmatrizen benötigt nach der Auswahl der Geraden keine stabilizerspezifische Zusatzannahme. **Nicht** zulässig wäre hingegen, einfach vom Nichtvorhandensein eines Stabilizercodes auf die Nichtexistenz aller additiven klassischen Codes zu schließen; das ist hier nicht nötig.

## 3. Pseudo-Ovale und Hirschfeld–Thas: tatsächlicher Wortlaut

### 3.1 Historisch offen (Ü, Original)

J. W. P. Hirschfeld und J. A. Thas, *Arcs, Caps and Generalisations in a Finite Projective Space*, Mathematics 13(9), 1489, 30.04.2025, [Original, §§5–6](https://www.mdpi.com/2227-7390/13/9/1489).

**Open problem 3** lautet wörtlich:

> Is every pseudo-oval regular? Is every pseudo-hyperoval regular?

PG(5,5) ist der Spezialfall n=2,q=5 des ersten Teils. Der Artikel formuliert **nicht** ein eigenständiges Open Problem ausschließlich für Ordnung 25; die allgemeine Frage umfasst es. Der Artikel von 2025 belegt damit den historischen offenen Status, aber nicht die Aktualität nach 22.12.2026.

Der dortige **Theorem 26** gibt für ungerades q das Kriterium: Die Regularität auch nur einer der von einem Pseudo-Oval bzw. seinem Translationsdual induzierten Spreizungen ist äquivalent dazu, dass das Pseudo-Oval ein Pseudo-Kegelschnitt ist. Der Satz wird Casse–Thas–Wild zugeschrieben.

**Casse–Thas–Wild (1985):** L.R.A. Casse, J.A. Thas, P.R. Wild, *(qⁿ+1)-sets of PG(3n−1,q), generalized quadrangles and Laguerre planes*, Simon Stevin 59(1), 21–42. Die bibliografische Angabe ist in [Thas' eigener Publikationsliste, Nr. 94](https://cage.ugent.be/~jat/JATHPUB.html) bestätigt. Einen frei zugänglichen verlässlichen Scan des Artikels von 1985 habe ich nicht gefunden; seine Satzaussage ist in zwei tatsächlich gelesenen späteren Publikationen präzise wiedergegeben:

- Hirschfeld–Thas 2025, Theorem 26 (Thas ist selbst Mitautor des ursprünglichen Satzes).
- [Penttila–Van de Voorde, *Extending pseudo-arcs in odd characteristic*](https://arxiv.org/pdf/1512.04826), Theorem 7, S. 7 im arXiv-PDF.

### 3.2 P5 ⇒ Pseudo-Oval-Klassifikation (H)

Ein Pseudo-Oval \(O\) in PG(5,5) hat 26 Geraden. Wähle eine Gerade \(L\in O\) und eine andere Gerade \(J\in O\). Der 25-Pseudo-Bogen \(O\setminus\{J\}\) erfüllt P5; seine Projektion nach \(L\) hat 24 Geraden, die sich nach §2.1 eindeutig zu einer regulären Spreizung ergänzen.

Die Projektion von J ist von allen 24 disjunkt. Sie ist daher eine der beiden noch fehlenden Geraden (derselbe Zwei-Geraden-Beweis wie oben). Die andere ist die Tangentenkomponente der Spreizung des Pseudo-Ovals bei L. Also ist die von O bei L induzierte volle Spreizung regulär. Hirschfeld–Thas Thm. 26 (Casse–Thas–Wild) liefert die Klassifikation.

**Noch kürzer mit Sanchez:** Die Projektion von O nach L hat 25 Geraden und den ursprünglichen Bogen als Lift. Lemma 4.3 ist unmittelbar anwendbar, und die Tangentenkomponente ist die einzige übrige Gerade. Das gleiche Korollar folgt.

Für die **25-Pseudo-Bögen** selbst: Penttila–Van de Voorde, Corollary 20, S. 18, verlangt s>m'₂(Q) im ungeraden Feld und eine desarguessch ergänzbare Projektion. Für Q=25 und s=25 folgt m'₂(25)<25 aus ihrem Theorem 2 (§2, Segres Satz über Q-Bögen): Ein Q-Bogen in PG(2,Q) ist zu einem Kegelschnitt erweiterbar. Damit ist die Annahme für Cor. 20 erfüllt. Die strengere Zahl m'₂(25)≤22 aus GDR ist für diese Folgerung nicht nötig und wird hier nicht unabhängig beansprucht.

### 3.3 TGQ und Laguerre (H aus Ü)

[Monzillo–Penttila–Siciliano 2024](https://link.springer.com/article/10.1007/s10623-024-01385-y), *Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order*, §§1.1–1.3, zitieren und erläutern Payne–Thas, *Finite Generalized Quadrangles*, Theorem 8.7.1: TGQ der Ordnung qⁿ mit F_q im Kern werden durch Pseudo-Ovale in PG(3n−1,q) beschrieben, und umgekehrt. Der Kern hat eine Körperordnung, deren Potenz 25 ist, enthält also F₅. Es genügt deshalb q=5,n=2. Ein Pseudo-Kegelschnitt erzeugt das klassische Tits-Viereck Q(4,25).

Für den zweiten Strukturtyp: [Steinke–Stroppel, *Finite elation Laguerre planes admitting a two-transitive group on their set of generators*](https://msp.org/iig/2013/13-1/iig-v13-n1-p11-p.pdf), 2013, Einleitung und Remark 2.7: Elations-Laguerre-Ebenen, Pseudo-Ovale und TGQ gleicher Ordnung entsprechen einander. Im ungeraden Fall ist die aus dem Kegelschnitt entstehende Laguerre-Ebene miquelsch (dort §1–2; auch Monzillo et al. §1.3).

**Wichtig:** Das ist keine Klassifikation aller verallgemeinerten Vierecke der Ordnung (25,25) oder aller Laguerre-Ebenen der Ordnung 25. Die Translations- bzw. Elationsannahme ist wesentlich. Und die mathematische Priorität dieser Korollare liegt bereits im veröffentlichten Lemma 4.3 zusammen mit den klassischen Strukturtheoremen.

## 4. Weitere Literatur und Konkurrenz

| Quelle | Gelesener Teil / Relevanz |
|---|---|
| [Ball–Gamboa–Lavrauw 2023, §8](https://arxiv.org/pdf/2012.06183) | Original: spezifische Lücke PG(3,5) und große Bögen PG(5,5). Die Autoren konnten die Klassifikation der partiellen Spreizungen nicht erreichen; sie kannten einen nichtlinearen additiven 14-Gerade-Bogen. Kein P5. Dies ist die richtige Referenz für den damaligen Stand, nicht für eine prinzipielle Unmöglichkeit der Enumeration. |
| [Adriaensen–Ball 2023](https://arxiv.org/abs/2209.09767) | Originalabstract: Linearität aus mehreren linearen Projektionen unter Längen- und Dimensionshypothesen. Keine Klassifikation aller betreffenden Quotienten. Für unsere Implikationen genügt schon BGL Thm. 13. |
| [Monzillo–Penttila–Siciliano 2024](https://link.springer.com/article/10.1007/s10623-024-01385-y) | Original, §1 und Satzliste §2. Klassifikationen insbesondere der Ordnungen 8, 16, bedingt 32, 64, Verweise auf 9. Keine vollständige Ordnung-25-Klassifikation. |
| [Pavese–Santonastaso, arXiv:2602.23130](https://arxiv.org/abs/2602.23130), 26.02.2026 | Originalabstract und geometrischer Kontext: Konstruktionen nichtdesarguesscher Pseudo-Bögen; keine universelle Ordnung-25-Klassifikation aus den gelesenen Stellen. |
| [Li–Wang–Wu, arXiv:2610.35105](https://arxiv.org/abs/2610.35105), 26.10.2026 | Originalabstract: getwistete additive RS-Konstruktionen und Äquivalenzkriterien; keine P5-Klassifikation dort. |
| [de la Cruz et al., arXiv:2612.27234](https://arxiv.org/abs/2612.27234), 15.12.2026 | Originalabstract: Near-MDS und dually almost MDS, nicht der hier verlangte Singleton-Gleichheitsfall. |
| [Bhagat–Yadav, arXiv:2612.45363](https://arxiv.org/pdf/2612.45363), 28.12.2026 | Original, Thm. 3.7, Rem. 3.8, Thm. 3.10: neue Spaltentwist-Konstruktionen. Bei Basisfeld F₅ und Erweiterungsgrad 2 ergibt die betrachtete volle Wurzelorbitliste in Rem. 3.8 Länge 11; bei Thm. 3.10 Länge 21, dort für Basisdimension ≤2. Keine der gelesenen Aussagen entscheidet P5. |
| [Chen–Huang–Wu–Zhang, arXiv:2612.43509v2](https://arxiv.org/pdf/2612.43509v2), 29.12.2026 | Original, Theorem 1.1: behauptet die lineare MDS-Vermutung für alle Charakteristiken. Keinerlei Ersatz für die additive Feldlinearisierung; für F₂₅ und u≤7 reicht ohnehin der ältere Satz Ball–De Beule. Vorläufige Fassung, nicht hier gegengelesen. |
| [Sanchez, v1.0.0](https://www.alphaxiv.org/abs/2612.stabilizer-distance-atlas), 22.12.2026 | Entscheidend; Originallemma und Code zugänglich wie in §1. |

**Suchgrenze (V):** Am 01.01.2027 gezielte Web- und Repository-Suche nach PG(5,5), PG(3,5), pseudo-oval, pseudo-conic, translation generalized quadrangle / elation Laguerre plane order 25, additive MDS length 26/27, liftable partial spread, DOI und Autor Sanchez, mit Dezember 2026/Januar 2027 sowie arXiv, Zenodo und GitHub. Kein zweiter einschlägiger Erstnachweis herausgekommen. Das ist keine Vollständigkeitsgarantie; insbesondere die direkte Zenodo-Abfrage war eingeschränkt. Suchauszüge ohne Originalzugriff wurden nicht als Beleg für neue Sätze gewertet. Die Originalabstracts in der Tabelle sind ausdrücklich keine umfassende Volltextprüfung.

## 5. Einreichungsentscheidung

### Was verbleibt?

1. **Unabhängige spezialisierte Verifikation (Ü/H):** Unsere 24er-Route hat einen kleinen, direkten Umfang: 21 volle Spreizungstypen, 236 markierte Paarklassen, zwei getrennte Implementierungen (Opus und Helium, Nachträge 435–436). Sie muss im Gegensatz zu Sanchez nicht maximal unvollständige 22er-Spreizungen klassifizieren. Das kann ein wertvoller zweiter Prüfweg sein. Es ist jedoch keine stärkere Satzaussage; auch beide Methoden beruhen auf endlichen Lifttests.
2. **Explizite geometrische Korollare (H):** Die Formulierung für Pseudo-Ovale, TGQ, Elations-Laguerre-Ebenen und RS-Klassifikation ist als Übersetzung für die Fachcommunities nützlich. Sie ist nicht ausdrücklich als solche im Sanchez-Manuskript enthalten. Da sie aus seinem Lemma und publizierten Theoremen folgt, sehe ich hier keine eigenständige Erstpriorität für die mathematische Aussage.
3. **Formale, vereinfachte oder verallgemeinerbare Verifikation (V):** Ein Lean-4-Zertifikat mit unabhängig überprüfbarer vollständiger Normalformabdeckung oder ein strukturtheoretischer Schritt für p=7 wäre von anderem Gewicht. Ein solches Zertifikat ist hier nicht als vorhanden eingestellt. Die Priorität einer künftigen Formalisierung müsste separat geprüft werden. Der Sprung zur Ordnung 49 bleibt durch den Preprint unberührt, denn dessen Lemma 4.3 gilt ausdrücklich nur für PG(3,5).

### Wie zitieren?

> B. Sanchez, *Certified distance bounds for additive stabilizer codes through length sixty*, preprint, v1.0.0 (22 Dec 2026), DOI: 10.5281/zenodo.25509625, Lemma 4.3 and §4.1.

Bei fehlender DOI-Erreichbarkeit den [alphaXiv-Volltext](https://www.alphaxiv.org/abs/2612.stabilizer-distance-atlas.pdf) und die [Version des Begleitcodes](https://github.com/Brsanch/stabilizer-distance-atlas/tree/v1.0.0) ergänzen. Ein möglicher Einleitungssatz wäre:

> A stronger liftability statement over PG(3,5) was recently reported by Sanchez (2026, Lemma 4.3). We give an independent, specialized verification for 24-line partial spreads and make explicit its consequences for pseudo-ovals and additive MDS codes.

Das Wort *independent* betrifft die getrennte Rechenentwicklung, nicht die logische Unabhängigkeit von etablierten geometrischen Vorarbeiten. Den Satz nur so verwenden, wenn die eigenständige Verifikation und die interne Chronologie dokumentiert sind. Weder behaupten, Sanchez sei bereits begutachtet, noch die Existenz bzw. den früheren Anspruch des Preprints verschweigen.

**Meine Wahl (V):** Nr. 470 behalten, den Prioritätsvermerk sofort ergänzen lassen, P5 als unabhängige Bestätigung klassifizieren und die Forschung auf wirklich noch offene Strukturfragen ausrichten. Keine separate Einreichung mit dem Titel, wir hätten erstmals die Ordnung-25-Klassifikation erreicht. Ein späterer Artikel über Ordnung 49 könnte die Ordnung 25 als übersichtlich verifizierten Testfall enthalten.

*Ende des Berichts – alle vier Auftragsfragen behandelt. Keine neue Enumeration, keine Lean-Ausführung, kein Eingriff in das Repo.*
