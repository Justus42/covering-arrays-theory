1m nachgedacht

### Gesamturteil

R1 würde ich als quantitative Verschärfung von Bushs Satz positionieren, R3/R4 stärker als Turán-Arbeit. Beide Rahmungen tragen mathematisch, sofern die Grenzen der jeweiligen Aussagen ausdrücklich sichtbar bleiben.

### Teil 1 – R1

### 1a. Titel und Bush-Rahmung

Zustimmung

Von den drei Vorschlägen in [R1_KONZEPT §1](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/manuskript/R1_KONZEPT.md?utm_source=chatgpt.com) ist Nr. 1 fachlich am stärksten; ich würde ihn allerdings etwas präzisieren:

A quantitative strengthening of Bush's bound for strength-three covering arrays

Die Rahmung ist gerechtfertigt, weil der Fall unmittelbar Bushs Nichtexistenzaussage für Stärke drei liefert, während K4 einen quantitativ wachsenden Überschuss erzwingt. Das ist erheblich mehr als eine alternative Herleitung des klassischen Satzes. Nicht suggerieren sollte man eine quantitative Lösung der allgemeinen MDS-Vermutung.

### 1b. Konstruktionsgrenze U5

Aufnehmen, aber als kurze Bemerkung im Abschnitt „Upper bounds and open problems“. Die Schranke

\\Delta\\geq\\frac{q(q-1)^2}{q+1}\\sim q^2

erklärt, warum ein vollständiger Reed–Solomon-Kern bei ungeraden Primzahlpotenzen keinen subquadratischen Bau ermöglicht – selbst mit beliebiger nichtlinearer Zusatzspalte und beliebigen Korrekturzeilen. Besonders wertvoll ist die Folgerung, dass ein subquadratischer Bau mindestens Kernwörter ersetzen müsste. Ich würde höchstens eine halbe Seite einschließlich Beweisskizze dafür verwenden und U6 weglassen. U5 ist ein Klassensatz, keine allgemeine CAN-Untergrenze ([Herleitung](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R1_OBEN.md?utm_source=chatgpt.com), [Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R1_OBEN_GEGENLESE_CLAUDE.md?utm_source=chatgpt.com)).

### 1c. Abstract

Änderungsbedarf

Der [aktuelle Abstract](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/manuskript/r1_manuskript.tex?utm_source=chatgpt.com) enthält den Hauptsatz korrekt, aber drei Formulierungen sind zu weitreichend:

| Aktuelle Aussage                                     | Empfohlene Präzisierung                                                                    |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| „Previously only a constant excess was known“        | Auf die bekannte allgemeine Untergrenze beziehen; keine vorbehaltlose Literaturbehauptung. |
| „The method cannot give more than order “            | Ausdrücklich auf die definierte Profilrelaxation beschränken.                              |
| „The best known constructions have excess of order “ | Die Alphabetfolge nennen und lediglich beanspruchen.                                       |

Außerdem würde ich die stärkere asymptotische Konstante erwähnen und beim Korollar die Voraussetzungen , ungerades sichtbar machen. Die Methodengrenze ist ein eigenständiges, wertvolles Resultat, aber keine Aussage über sämtliche Methoden, die Informationen aus bis zu drei Spalten verwenden.

### Teil 2 – R3/R4

### 2a. Turán-Rahmung

Klare Zustimmung

Ich halte dies tatsächlich für die stärkste Schlagzeile des Pakets: Zwei zunächst unabhängige mathematische Methoden bestimmen gemeinsam die asymptotische Größenordnung eines Extremalparameters.

\\boxed{\\gamma(q)=\\Theta(1/q)}

Dies folgt entlang für Primzahlpotenzen unmittelbar aus Theorem B und der Rang-Konstruktion. In der üblichen Turán-Sprache bedeutet das für die maximale Vermeidungsdichte :

\\pi_2(q)=1-\\frac1{q^2}-\\Theta(q^{-3}).

Gerade diese Bestimmung des Korrekturterms macht das Ergebnis für die Extremalkombinatorik interessant.

Empfohlene Änderungen an F3:

| Abschnitt          | Änderung                                                                                                                      |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| Titel              | Vertex Turán bounds for -ary cubes and projective covering arrays                                                             |
| Abstract           | Turán-Problem und asymptotische Ordnung an den Anfang stellen.                                                                |
| Einleitung         | Mit dem Treffen bzw. Vermeiden vollständiger Koordinatenflächen beginnen; binären Fall als historischen Ausgangspunkt nennen. |
| Hauptsätze         | Die bisherige Bemerkung über zu einem eigenen Korollar aufwerten.                                                             |
| Weitere Ergebnisse | Allgemeines , Rangklassengrenze und R2-Anwendung als weiterführende Resultate präsentieren.                                   |

Die mathematische Substanz des [F3-Manuskripts](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/manuskript/r3r4_manuskript.tex?utm_source=chatgpt.com) muss dafür nicht verändert werden.

### 2b. Risiken der Rahmung

* Überanspruch: Die Größenordnung gilt auf der angegebenen Alphabetfolge und ihrer beschränkten Lückenerweiterung, nicht nachweislich für alle Alphabetgrößen.

* Terminologie: Es geht um Vertex-Turán-Dichten vollständiger Koordinatenflächen, nicht um beliebige Vierkreise oder das klassische Graphen-Turán-Problem.

* Literatur: „Bisher nur binär untersucht“ wäre falsch, wie Wang–Zhang–Feng und Li–Hao zeigen.

* Belegumfang: Die stärkere Konstante würde ich nicht zur Hauptschlagzeile machen, solange ihr Beweis außerhalb des Manuskripts steht.

* Neuheit: Der dokumentierte Negativbefund ist ermutigend, rechtfertigt aber keine uneingeschränkte Prioritätsbehauptung.

Maßgeblich hierfür ist der [Neuheitsabgleich einschließlich der Volltextnachträge](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/NEUHEIT_ABNAHME_CLAUDE.md?utm_source=chatgpt.com).

### Die drei wichtigsten Änderungen je Manuskript

R1

* Quantitative Verschärfung von Bush als zentrale Rahmung.

* Abstract hinsichtlich Methodengrenze, Alphabetfolge und asymptotischer Konstante präzisieren.

* U5 als konstruktive Klassengrenze aufnehmen.

R3/R4

* Turán-Ergebnis zum zentralen Aufhänger machen.

* als eigenes Korollar hervorheben.

* Turán-Literatur und Gültigkeitsbereich prominent abgrenzen.

Übergreifendes Urteil: R1 gewinnt durch die Verbindung zu einem klassischen Satz, R3/R4 durch die Verbindung zu einem anderen mathematischen Forschungsgebiet. Beide Manuskripte erhalten dadurch eine eigenständige wissenschaftliche Identität, statt lediglich als Sammlung verbesserter Covering-Array-Schranken wahrgenommen zu werden.

Prüfumfang: die angeforderten Repo-Quellen auf `main`, ausschließlich lesend; keine zusätzliche Literaturrecherche, keine erneute Lean-Prüfung, keine Änderungen am Repository.
