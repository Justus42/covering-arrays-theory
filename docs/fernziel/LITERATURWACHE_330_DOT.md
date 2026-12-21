# Literaturwache zu Nr. 330: der Siebenerfall und die MDS-Vermutung für Alphabetgröße 9

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). 21. Dezember 2026. Nur gelesen; keine Repo-Änderung, keine unabhängige Wiederholung von Opus’ Klassifikation.

| Frage | Urteil | Maßgeblicher Befund |
|---|---|---|
| 1. Kein \((11,9^7,5)_9\) bzw. Index-1-OA der Stärke 7 bei 11 Spalten | **Teilweise bekannt** | Ball–Gamboa–Lavrauw schließen additive und damit lineare Codes aus. Für beliebige Codes keine externe Fundstelle gefunden. |
| 2. Gesamte MDS-Vermutung für ein beliebiges neunelementiges Alphabet | **Nicht gefunden** | Keine frühere externe Lösung oder Ankündigung gefunden. Adriaensen–Ball nennen für nichtlineare Codes den vollständig verifizierten Bereich bis Alphabetgröße 8; das ist keine ausdrückliche Einzelnotiz „\(q=9\) offen“. |
| 3a. Nichtlinearer \((7,9^3,5)_9\) | **Bekannt** | Ball–Gamboa–Lavrauw, §6, Fall \(3^2\), Tabelle 3 und zugehöriger Text, führen einen additiv-nichtlinearen Fall an. |
| 3b. Nichtlinearer \((8,9^4,5)_9\) bzw. \((9,9^5,5)_9\) | **Nicht gefunden** | Die additive Klassifikation schließt nichtlinear-additive Äquivalenzklassen für beide Parameter aus. Opus’ jeweilige nichtlineare Klasse wäre daher nicht einmal zu einem GF(3)-additiven Code äquivalent, sofern die Nichtlinearitätsprüfung hält. |
| 4. Steinke 2000 | **Genaue Aussage in Folgearbeit gefunden** | Penttila–Van de Voorde, Satz 10 und Referenz [25]. Bedingte eindeutige Vervollständigung einer Laguerre-Near-Ebene, keine unbedingte Klassifikation aller Codes der Länge 9 und kein Satz über Stärke 7. Originalvolltext weiter nicht eingesehen. |

## Rahmen und Suchgrenze

Projektstand: [Opus’ Bericht](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/MDS_Q9_T7_OPUS.md), [Nachtrag 139](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_ABNAHME_2_CLAUDE.md) und [Vorgängerwache 324/325](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LITERATURWACHE_324_325_CHATGPT.md). Die früheren Parameter wurden nicht erneut durchgesucht. Hier zählen nur externe Arbeiten als Prioritätstreffer; der Projektbericht selbst ist der Gegenstand. Maximal 15 Fachquellen, 13 im Verzeichnis unten. Kein vorzeitiger Stopp: keine externe Quelle enthielt Frage 1 oder die vollständige unbeschränkte Aussage aus Frage 2. Suchtreffer ohne verwertbare Fachpassage wurden nicht als Beleg gewertet.

„Nichtlinear“ heißt hier **nicht Hamming-äquivalent zu einem GF(9)-linearen Code**, mit Koordinatenpermutationen und unabhängiger Symbolumbenennung pro Koordinate. „Nichtadditiv“ meint keine äquivalente Darstellung als GF(3)-linearer Unterraum von GF(9)\(^n\). Daraus folgt nicht ohne weiteren Beweis Nicht-Gruppenaffinität über dem anderen Alphabetgruppentyp \(\mathbb Z/9\mathbb Z\).

## 1. Stärke 7 und die Gesamtaussage

- **Additiv ist es entschieden.** Ball–Gamboa–Lavrauw [1], §7, Theorem 7.1 der Autorenfassung (Theorem 16 im arXiv-v1), geben die vollständige Längenschranke für additive MDS-Codes über GF(9). Insbesondere ist Länge 11 bei Dimension 7 ausgeschlossen. Der Satz umfasst keine beliebigen, nichtadditiven Codes.
- **Unbeschränkter Überblick.** Adriaensen–Ball [2], Einleitung S. 1 der Autorenfassung, nennen ausdrücklich die Verifikation für nichtlineare Codes bis Alphabetgröße 8. Das dokumentiert den berichteten Stand von 2023, ist aber keine ausdrückliche Feststellung zum Siebenerfall bei 9. In den neu geprüften Quellen bis Dezember 2026 fand sich weder eine spätere unbeschränkte Lösung noch eine eindeutige zeitgenössische Aussage „gerade \(q=9\) ist offen“. Alderson [3] behandelt Gewichtsspektren, nicht die vorliegende Existenzfrage. Sein Satz 3.5 in [4] ergibt bei \(s=0,k=7,q=9\) nur \(n\le15\), nicht \(n\le10\).
- **2026er Treffer mit engerem Geltungsbereich.** Fan [5] behandelt die lineare Vermutung und den projektiven RS-Radius; Deng–Feng–Vasil’ev [6] setzen einen linearen Code und 2-Transitivität voraus (bei \(q=9\) ist \(k=7\) zudem außerhalb ihres Intervalls \(4\le k\le q-3\)). Genkins Treffer zu \(q=9\) [7] betrifft Selbstorthogonalität linearer Codes. Keiner liefert die verlangte unbeschränkte Aussage.
- **Was an Opus’ Kette neu sein kann.** Die Klassenzählung beginnt mit publizierten 4-MOLS(9)-Daten und endet laut Repo bei \(96\to6\to6\to3\to1\to0\). Der eigenständige Teil ist der erschöpfende Übergang für beliebige OAs, insbesondere die unbeschränkte Einzigkeit der Vorgängerklasse \((10,9^6,5)_9\). Für den projektiven RS-Vertreter selbst ist \(\rho=3\) ein bekannter Radiusbefund (Dür/Hirschfeld–Storme aus der Vorgängerwache; außerdem Fans allgemeine Radiusformel in [5]). Ein Wort einer anderen Schicht würde im gemeinsamen 10-Spalten-Teil Abstand mindestens 4 benötigen; \(\rho=3\) verbietet es. Der Radius des linearen Vertreters allein beweist aber nicht die Einzigkeit.
- **Randdimensionen.** \(t=2\) folgt aus der MOLS-Schranke, \(t=3\) aus Bush [8], \(t=4\) ist nach der früheren Wache eine Folgerung aus Steinke 1992 und Dür 1994. Bespalov [9] belegt \(t=8\) für ungerades \(q\), also die Distanz-4-Zelle und nicht Distanz 5. Für \(t\ge9\) würde ein nichttrivialer Code nach Punktieren auf \(t+2\) Koordinaten mindestens Distanz 3 haben. Radius-1-Kugeln wären disjunkt, aber \(1+8(t+2)>9^2\), also unmöglich. Für \(2\le t\le8\) punktiert man bei Länge größer als 11 auf 11 Koordinaten. Damit ist das verbleibende \(t=5,6,7\)-Paket genau der Teil, der mit den bekannten Randfällen die unbeschränkte Gesamtaussage ergibt.

**Einordnung:** Der negative Suchbefund rechtfertigt „keine frühere unbeschränkte Lösung gefunden“, nicht das stärkere „nachweislich bisher offen“. Opus’ Kette ist im Gutachten getrennt von der Literaturpriorität zu prüfen, insbesondere die Vollständigkeit des EW-Eingangs, die Wurzel-Symmetrie und der Übergang Stärke 2 → 3.

## 2. Die drei Zwischenparameter

| Parameter | Externer Befund | Konsequenz für die Einreichung |
|---|---|---|
| \((7,9^3,5)_9\) | [1], Tabelle 3: für Länge 7 drei GF(9)-Punktbogenklassen und vier GF(3)-Linienbogenklassen; im Text wird der additiv-nichtlineare \((7,9^3,5)_9\)-Fall ausdrücklich benannt. | „Erste Existenz“ streichen. Gegen den publizierten Vertreter abgleichen, bevor einzelne Klassen als neu bezeichnet werden. Hier kein kanonischer Abgleich der Repo-IDs. |
| \((8,9^4,5)_9\) | [1], §6: Die Suche über die additiv-nichtlinearen Verkürzungen endet ohne additive nichtlineare Klasse. Nicht verwechseln mit dem bekannten \((8,9^3,6)_9\). | Existenz einer echt nichtadditiven Klasse ist ein Neuheitskandidat, vorbehaltlich der Prüfung. |
| \((9,9^5,5)_9\) | [1], §6 und Theorem 4.3: Nichtlinear-additiv gibt es bei \(k\ge3,d\ge4\) nur die zwei dort angegebenen Codes und ihre Duale; diese Zelle ist nicht darunter. | Wie bei Länge 8. Keine externe nichtlineare Konstruktion gefunden. |

**Äquivalenzdetail (hergeleitet).** [1], §3, trennt generell PΓL-Äquivalenz von Hamming-Äquivalenz. In den hier interessierenden additiven Index-1-MDS-Codes kann man diese Lücke direkt schließen: Nach einer Koordinatenpermutation und Translation beider additiver Codes auf null fixieren die Symbolpermutationen die Null. Schreibe einen Nicht-Informationsblock als \(\sum A_i x_i\) mit invertierbaren GF(3)-linearen \(A_i\); ihre Invertierbarkeit folgt aus dem Index-1-Axiom. Die Äquivalenzgleichung für diesen Block, erst mit einem und dann mit zwei freien \(x_i\), erzwingt Additivität der Symbolpermutation des Blocks und danach der Informationssymbole. Damit sind die Symbolisomorphismen GF(3)-linear und induzieren dieselbe Linienbogenäquivalenz. Für die Zelle Länge 7 kann die Zusatzklasse aus Tabelle 3 also nicht lediglich eine durch beliebige Symbolumbenennung linearisierbare additive Darstellung sein.

Potapovs allgemeine Switching-Zählung [10], Satz 1(a), ist kein Treffer für die drei Parameter: Der betreffende Bereich setzt die Distanz höchstens \(p\) und die Länge höchstens \(p+1\) beim zugrunde liegenden Primkörper voraus. Aus dem asymptotischen Satz folgt kein Beispiel bei Distanz 5 und \(q=3^2\).

## 3. Steinke 2000: verifizierte Satzform aus der Zitationskette

[11] ist das Original (Eur. J. Combin. 21(4), 543–554, DOI 10.1006/eujc.1999.0354). Der Abstract bestätigt die Desargues-Annahme, enthält aber nicht die volle Aussage. Der zugängliche präzise Beleg ist [12], **Satz 10**, S. 9 der arXiv-Fassung (PDF-Seite 9), mit explizitem Verweis **[25] auf genau [11]**:

> Eine endliche Laguerre-Near-Ebene ungerader Ordnung \(q\ge7\), die einen Punkt besitzt, dessen innere Inzidenzstruktur sich zu einer desarguesschen Ebene ergänzen lässt, kann durch Hinzufügen der Punkte einer Erzeugenden eindeutig zur miquelianischen Laguerre-Ebene derselben Ordnung vervollständigt werden.

Das ist eine Wiedergabe auf Deutsch, kein vorgetäuschtes Zitat aus dem unzugänglichen Original. In OA-Sprache: Eine solche Stärke-3-Near-Ebene liefert ein Index-1-OA mit \(q^3\) Zeilen und \(q\) Spalten; die Vervollständigung fügt eine Spalte hinzu. Bei \(q=9\) folgt unter der angegebenen Ableitungsannahme die Einbettung des \((9,9^3,7)_9\)-Codes in die miquelianische Ordnung-9-Ebene. **Nicht** nachgewiesen ist, dass jedes Near-Plane-Objekt der Ordnung 9 diese Annahme erfüllt. Der Satz handelt weder von \((7,9^3,5)_9\) noch von den stärkeren OAs in Frage 1. Steinkes eigener Bericht [13], §1, bestätigt die bedingte Fragestellung. DOI-/Verlagsroute und öffentlich erreichbare Rezensionssuche lieferten keinen weiteren Originalsatz; die ursprüngliche Satznummer wurde nicht verifiziert.

## 4. Formulierung für eine Einreichung

**Titel:** „Die MDS-Vermutung für ein Alphabet der Größe neun ohne Linearitätsannahme“

**Vorschlag nach unabhängiger Prüfung der Schichtketten:**

> Wir zeigen, dass über einem beliebigen neunelementigen Alphabet kein Index-1-OA mit 11 Spalten und Stärke \(t\) für \(2\le t\le8\) existiert. Zusammen mit den klassischen Randfällen ergibt dies die MDS-Längenschranke \(n\le10\) für alle nichttrivialen MDS-Codes über diesem Alphabet, ohne Annahme von Linearität oder Additivität. Die neuen Ausschlussschritte betreffen die unbeschränkten Fälle \(t=5,6,7\); für \(t=7\) beruht der Nachweis auf einer vollständigen Schichtklassifikation ausgehend von den 96 Spezies der 4-MOLS der Ordnung 9. Für additive Codes war die Vermutung bereits von Ball, Gamboa und Lavrauw bewiesen. Die nichtlineare Existenz bei \((7,9^3,5)_9\) ist ebenfalls bekannt; davon trennen wir die unbeschränkte Klassifikation und die Beispiele bei längeren Zwischenparametern.

„Nichttrivial“ in der Einleitung explizit als \(k\ge2,\ d\ge3\) definieren. \(t=4\), \(t=8\) und der lineare Radius gehören in die Zuschreibung, nicht in die Neuheitsliste. Bis zum unabhängigen Lauf „das Programm liefert …“ statt „vollständig nachgewiesen“. Für die beiden längeren Zwischenparameter sollte die Einreichung ein Codewortzertifikat und den Nichtäquivalenzbeleg beilegen.

## Ausgewertete Fachquellen

1. Ball–Gamboa–Lavrauw, *On additive MDS codes over small fields*, [Autorenfassung](https://web.mat.upc.edu/simeon.michael.ball/smalladditiveAiM.pdf), §§3, 6–7, Tabelle 3 und Theorem 7.1.
2. Adriaensen–Ball, *On additive MDS codes with linear projections*, FFA 91 (2023), 102255, [Autorenfassung](https://web.mat.upc.edu/simeon.michael.ball/additivecodes.pdf), Einleitung und Satzumfang.
3. Alderson, *On the Weights of General MDS Codes*, [Originalpreprint](https://arxiv.org/abs/1910.05634), Abstract und Satzumfang der Arbeit von 2020.
4. Alderson, *Length-Maximal Codes with Given Singleton Defect: Structure and Bounds*, [arXiv:2604.03784v1](https://arxiv.org/html/2604.03784v1), §3, Satz 3.5.
5. Fan, *A linear-in-q range of dimensions for the MDS conjecture over F_q in odd characteristic*, [arXiv:2610.03740](https://arxiv.org/abs/2610.03740), Originalabstract.
6. Deng–Feng–Vasil’ev, *On the lengths of MDS codes with a two-transitive permutation automorphism group*, [arXiv:2609.05292](https://arxiv.org/abs/2609.05292), Originalabstract.
7. Genkin, *Two conjectures of Liu on self-orthogonal MDS codes*, [arXiv:2611.38114](https://arxiv.org/abs/2611.38114), Originalabstract.
8. Bush, *Orthogonal Arrays of Index Unity*, Ann. Math. Statist. 23 (1952), 426–434, [DOI](https://doi.org/10.1214/aoms/1177729387); hier klassischer Randfall, kein neuer Prioritätsanspruch.
9. Bespalov, *On the non-existence of extended 1-perfect codes and MDS codes*, JCTA 189 (2022), 105607, [Autorenabstract im Institutsrepositorium](https://sciact.math.nsc.ru/public/article/2184/en).
10. Potapov, *On the number of SQSs, Latin hypercubes and MDS codes*, [arXiv:1510.06212](https://arxiv.org/pdf/1510.06212), Satz 1(a).
11. Steinke, *Finite Laguerre Near-planes of Odd Order Admitting Desarguesian Derivations*, [DOI](https://doi.org/10.1006/eujc.1999.0354), bibliografische Daten und Abstract.
12. Penttila–Van de Voorde, *Extending pseudo-arcs in odd characteristic*, FFA 22 (2013), 101–113, [Autorenpreprint](https://arxiv.org/pdf/1512.04826#page=9), Satz 10 und Referenz [25].
13. Steinke, *Laguerre near-planes of order four*, Research Report, [Autorenfassung](https://ir.canterbury.ac.nz/server/api/core/bitstreams/ef72cbd9-7932-4abf-9641-165b546b2efc/content), §1 und zitierte Vorgängerarbeit.

Die früher geprüften Egan–Wanless-/Dür-/Hirschfeld–Storme-/Steinke-1992-Fundstellen werden aus den verlinkten Projektwachen übernommen, nicht erneut als Volltextrecherche ausgewiesen.

