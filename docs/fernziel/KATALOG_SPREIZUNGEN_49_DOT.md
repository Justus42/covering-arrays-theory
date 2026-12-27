# Vollständiger Katalog der Spreizungen von PG(3,7) für den DD-Einzelnachbartest

**Stand 27.12.2026. Nur lesend, außerhalb der Stufen.** Die Daten sind wiedergefunden, nicht durch eine neue Klassifikation erzeugt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Der vollständige Katalog mit 1347 Spreizungen liegt vor.** | Originaldatei von Gordon Royle, vollständig aus dem Webarchiv abgerufen | Alle Translationsebenen der Ordnung 49 nach Mathon–Royle |
| Zweite unabhängige Quelle: 973 Vertreter bis auf Polarität, alle exakt dem Royle-Katalog zugeordnet | Originaldatei Dempwolff, eigene Äquivalenzrechnung | 973 Basisnummern, 374 Polarpaare |
| Alle 1347 Spread-Sets korrekt; **1 584 072** paarweise Differenzen inkl. Nullmatrix invertierbar | Eigene Vollrechnung über F₇ | Jede der 1347 Spreizungen |
| **Alle 1347 paarweise GL(4,7)-inequivalent** | Zwei eigene Invarianten, danach exakter linearer Äquivalenztest für sämtliche Kollisionen | 973 Invariantenklassen, davon 374 Zweierklassen; keine Äquivalenz |
| Die neun bereits getesteten Typen eindeutig identifiziert | Eigene exakte GL(4,7)-Zuordnung, unter den Definitionen aus common.h und Opus §3 | Neun verschiedene Royle-Nummern |
| Keine strukturelle Klassifikation gefunden, die den restlichen DD-Test allein erledigt | Primärliteratur; Kataloggruppen und Kernzahlen abgeglichen | Ordnung 49; DD-Ziel 41 selbst hier nicht getestet |

## 1. Herkunft und vollständige Originaldaten

### Royle: Masterdatei data49

Bibliografischer Ursprung: R. Mathon, G. F. Royle, [The translation planes of order 49](https://doi.org/10.1007/BF01388504), Designs, Codes and Cryptography 5 (1995), 57–72. Die Originaldaten und Formatlegende sind gelesen; der Zeitschriftenaufsatz selbst wurde hier nicht im Volltext geprüft.

Der alte Link auf [Moorhouses Seite zu Ordnung 49](https://www.ericmoorhouse.org/pub/planes49/) verweist auf Royles nicht mehr regulär erreichbare Projektseite. Das Webarchiv hat sowohl die Projektseite als auch die **vollständige** Masterdatei erhalten:

- [Royle, Projektseite (Archiv 1.6.2008)](https://web.archive.org/web/20080601081002id_/http://people.csse.uwa.edu.au:80/gordon/remote/planes49/index.html).
- [data49, Original-Masterdatei (Archiv 7.9.2007)](https://web.archive.org/web/20070907082127id_/http://people.csse.uwa.edu.au/gordon/remote/planes49/data49) (**1 094 898 Bytes**, 1347 vollständige Datensätze von N> 1 bis N> 973). Abruf HTTP 200.
- [INDEX, Formatlegende zum Original (Archiv 7.9.2007)](https://web.archive.org/web/20070907082227id_/http://people.csse.uwa.edu.au/gordon/remote/planes49/INDEX). Abruf HTTP 200.

Die Legende kennzeichnet data49 als maßgebliche Nummerierung. Nummern 1–973, mit a/b bei zwei inequivalenten polaren Spreizungen. Jeder Datensatz enthält unter anderem N (ID), R (Regulusprofil), F (Conway–Charnes-Fingerprint), G (Ordnung des Stabilisators in PΓL(4,7)), K (7-Rang der Inzidenzmatrix), B (Bahnlängen), P (Liniennummern) und **S (explizite Spreizung in Matrixform)** sowie die kanonischen Hashes RC, FC.

S enthält 50 Komponenten: 7777 steht für x=0, 0000 für y=0, alle anderen vierstelligen Zahlen sind die vier Matrixeinträge zeilenweise. Die Konvention y=xA steht ausdrücklich in der Originallegende. Daher ist keine Identifikation der Liniennummern und keine Neuberechnung der Klassifikation nötig.

SHA-256 von data49:
`29cb58864779548dc51291c6b247baef543e864b4c224c49bd417d2896f28178`.

### Zweite Quelle: Dempwolff/Charnes

Auch die eigenständige Klassifikationsrechnung hat eine erhaltene Originaldatenseite:

- [Dempwolffs Downloadseite (Archiv 13.6.2007)](https://web.archive.org/web/20070613185727id_/http://www.mathematik.uni-kl.de/%7edempw/dempw_49.html).
- [49_spreadsetsZ_7 (Archiv 14.6.2007)](https://web.archive.org/web/20070614065448id_/http://www.mathematik.uni-kl.de/~dempw/49_FILES/49_spreadsetsZ_7), **1 315 529 Bytes**. GAP-artige geschachtelte Listen mit 973×48 Matrizen mit Einträgen 0…6.
- [49_Info_Files (Formatlegende)](https://web.archive.org/web/20070614065344id_/http://www.mathematik.uni-kl.de/~dempw/49_FILES/49_Info_Files); [49_Data (Gruppen, Kernzahlen, Bahnlängen)](https://web.archive.org/web/20070614065503id_/http://www.mathematik.uni-kl.de/~dempw/49_FILES/49_Data). Beide vollständig abgerufen.
- C. Charnes, U. Dempwolff, [The translation planes of order 49 and their automorphism groups](https://pages.cs.wisc.edu/~athula/dcc/charnesDempwolff.pdf), Mathematics of Computation 67 (1998), 1207–1224, insbesondere §§2, 4, 6 und 7.1, [DOI](https://doi.org/10.1090/S0025-5718-98-00961-2). Volltext gelesen. §4 bestätigt eigenständig 973 Klassen bis auf Transposition, davon 374 mit nichtäquivalentem Transponierten; §7.1 nennt den historischen FTP-Pfad. Der archivierte HTTP-Download ist die praktisch nutzbare Alternative.

Die Quellen werden nicht allein aufgrund ihrer beschreibenden Texte als vollständig behandelt: Die gelieferten Originaldaten wurden vollständig eingelesen und beide Listen unabhängig verglichen. Moorhouses eigener Katalog ist noch als Baustelle gekennzeichnet; die verfügbare GitHub-Spiegelung umfasst 118 nummerierte Datenverzeichnisse und ist für diesen Auftrag nicht nötig.

## 2. Format für Opus und direkte Benutzung

`catalogue49.txt`: genau eine Zeile je Spreizung. Erst die ursprüngliche Royle-ID (z. B. 2a, 2b oder 973), danach genau 48 durch Leerzeichen getrennte vierstellige Matrizen, aufsteigend sortiert. Beispiel: 1001 bezeichnet I₂, 0310 bezeichnet die Matrix mit Zeilen (0,3) und (1,0). Die Achsen sind bereits in der Quelle gewählt und werden lediglich weggelassen; **keine weiteren Koordinatenwechsel bei der Konversion**.

Die beiden impliziten Komponenten sind
[
W_\infty=\{(0,y):y\in\mathbb F_7^2\},\qquad W_0=\{(x,0):x\in\mathbb F_7^2\}.
]
Damit gilt identisch zur Konvention in `scripts/fernziel/staerke5_dd_maximum_p7/common.h`: jede andere Komponente besitzt die Zeilenbasis [I₂|A]. `export.py` schreibt das native 50-Zeilen-Format des Repo-Readers mit je acht Feldzahlen. Zum Beispiel:

```sh
python3 export.py 2a > plane-2a.txt
/path/to/marken datei:plane-2a.txt
```

Der erste Eintrag des Exports ist ∞, der zweite 0, anschließend die 48 Graphen. `load_spread` und `marked_graphs` aus dem gelesenen Repo-common.h wurden außerhalb des Repos auf 12 solcher Exporte angewandt (neun identifizierte Typen plus 1, 2a und 2b); sie akzeptierten alle 12. `marken.c` markiert dann wie verlangt alle 50·49 geordneten Komponentenpaare. Die 296 alten Markierungsklassen wurden hier nicht erneut berechnet.

## 3. Vollständigkeit, Spread-Eigenschaft und Inäquivalenz

### 3.1 Format und Gültigkeit

`prepare.py` prüft alle 1347 ID-Felder, beide Achsen genau einmal, sämtliche 50 Symbole verschieden, 48 Matrizen aus {0,…,6}⁴. Die 973 Basisnummern sind genau 1…973; alle 374 a/b-Paare sind in der Quelle **wörtlich** transponierte Matrixmengen (keine weitere Äquivalenztransformation erforderlich). Die übrigen 599 sind Einzelvertreter.

`check.cpp` fügt die Nullmatrix wieder hinzu und prüft je Spreizung für alle 1176 ungeordneten Paare der 49 endlichen Komponenten det(A−B)≠0. Das sind 1 584 072 Tests. Insbesondere ist jede der 48 Nichtnullmatrizen invertierbar. Weil zwei Graphen nur im Nullvektor zusammentreffen, wenn A−B invertierbar ist, und jede den vertikalen Graphen ebenfalls nur im Nullvektor trifft, liegen 50 disjunkte 2-Räume vor. Sie überdecken genau 50·(7²−1)=2400 Nichtnullvektoren, also alle von F₇⁴. Das ist die Spread-Eigenschaft.

### 3.2 Unabhängige Invarianten

Die Rechnung bildet zwei bekannte Invarianten selbst neu:

- **Regulusprofil R=(r₈,…,r₃).** Für ein Komponentenpaar wählt man Koordinaten, in denen es die horizontalen/vertikalen Achsen bildet. Die übrigen Graphmatrizen werden in Klassen modulo Nichtnullskalare aus F₇ gruppiert. Die Klasse von A zusammen mit den zwei Achsen ist gerade der Schnitt des Regulussystems durch die Achsen und A mit der Spreizung. Eine Klasse mit z Matrizen ergibt Schnittgröße z+2. Durchzählung aller Paare und Division durch binom(z+2,2) zählt jeden solchen Regulus genau einmal.
- **Fingerprint F.** Die symmetrische 50×50-Matrix C hat 0 auf der Diagonalen; für zwei endliche Graphen den Wert χ(det(A−B)) mit der quadratischen Charakterfunktion χ; für ∞ gegenüber allen anderen +1. Gezählt werden die absoluten Einträge 0,4,…,48 in CCᵗ abzüglich der Diagonale. Invarianz: Schreibt man die beiden Komponentenbasen als 4×4-Blockmatrix, ist die betreffende Determinante bis auf feste Konvention det(A−B). Ein GL(4,7)-Wechsel multipliziert diese Determinante mit einem gemeinsamen Faktor, und ein Basiswechsel in einer Komponente mit dem jeweiligen individuellen Faktor. Daher transformiert C unter einer Komponentenpermutation bis auf ein gemeinsames Vorzeichen und diagonale ±1-Schaltfaktoren. Die Absolutbeträge von CCᵗ bleiben erhalten.

**Beide Original-Invarianten stimmen für sämtliche 1347 Spreizungen exakt mit der unabhängigen Rechnung überein.** Die Kombination (R,F) liefert genau 973 Klassen: 599 Einzelklassen und 374 Zweierklassen. Die beiden Invarianten allein trennen die Polarpaare also nicht. Auch die Quellkombination (G,K,R,F) liefert lediglich 1069 verschiedene Schlüssel, obwohl die Quellhashes RC und FC je 1347 verschiedene Werte haben. Das ist der Grund für folgenden unabhängigen, nicht hashbasierten Endtest.

### 3.3 Exakter Äquivalenztest für alle 374 Zweierklassen

Er arbeitet mit zwei geordneten Achsen und einer dritten Komponente. Hier die Beschreibung unabhängig von der Implementierung:

Für endliche Achsen A,B kann man (u,v) durch
[
(x',y')=(v-uB,\ v-uA)
]
ersetzen. Der Graph C wird zu (C−B)⁻¹(C−A), der alte vertikale Graph zu I. Die Sonderfälle mit einer alten vertikalen Achse sind die entsprechenden Koordinaten (v−uB,u) bzw. (u,v−uA). Der dritte Graph M wird zu I, indem man alle Matrizen rechts mit M⁻¹ multipliziert. Eine lineare Abbildung, die die drei festgelegten Komponenten 0, ∞, I erhält, hat notwendig Blockform diag(P,P), daher wirkt sie auf die Matrizen durch P⁻¹AP; Skalarmultiplikationen von P sind wirkungslos. Es genügt, die 336 Elemente von PGL(2,7) zu testen.

Für die erste Spreizung wählt der Prüfer drei Komponenten. In der zweiten werden **sämtliche** geordneten Zieltripel mit den notwendigen paarlokalen Invarianten getestet, und für jedes die 336 Konjugationen. Die Vorauswahl benutzt nur invariante Daten: absoluten CCᵗ-Eintrag des Komponentenpaares und das Histogramm der Größe der skalaren Regulusklassen dieses Paares sowie deren Multimengen pro Komponente. Lässt eine dieser Bedingungen eine Komponente nicht zu, kann keine lineare Äquivalenz sie dorthin schicken. Jede erfolgreiche Konjugation liefert eine explizite Abbildung als Komposition der Koordinatenwechsel; keine Erfolglosigkeit beruht auf einer heuristischen Suchgrenze.

**Ergebnis: 374 exakte negative Paarentscheidungen; keine Duplikate.** Zusammen mit (R,F) sind damit alle 1347 gelieferten Spreizungen unabhängig als paarweise GL(4,7)-inequivalent geprüft. Für F₇ gibt es keinen nichttrivialen Körperautomorphismus; die semilineare Äquivalenz liefert also keine zusätzlichen Paare. Dies prüft die Liste, nicht die Vollständigkeit der ursprünglichen Enumerationsalgorithmen.

### 3.4 Zweite Originalklassifikation als Kreuzkontrolle

Der gleiche Algorithmus ordnet jede der 973 Dempwolff-Matrixlisten genau einem der 1347 Royle-Datensätze zu. Jede der 973 Royle-Basisnummern wird einmal getroffen. Die Zuordnung steht in `demp-crosswalk.txt` (Dempwolff-ID, Royle-ID, Kernordnung). Alle 973 Kernordnungen werden zusätzlich als Anzahl der mit sämtlichen Graphen kommutierenden 2×2-Matrizen nach Normierung 0,∞,I berechnet: 972-mal 7, einmal 49. Denn eine Endomorphismusmatrix, die alle Komponenten erhält, hat nach Erhaltung der drei Normalisierungsgraphen die Blockform diag(P,P); Kommutation ist genau die verbleibende Bedingung, auch für den Nullendomorphismus. Die berechneten Zahlen stimmen mit Dempwolffs Tabelle überein.

Die 973 Gruppenordnungen von Dempwolffs Tabelle stimmen exakt mit 6·G aus Royles Datensatz überein (GL gegenüber PGL). Die Gruppenordnungen selbst sind hier als Originalangaben übernommen, nicht durch vollständige Gruppenerzeugung neu berechnet.

## 4. Die neun schon abgedeckten Typen

Exakte GL(4,7)-Vergleiche, nicht nur Vergleich der Gruppenordnung. Definitionen und Maskenkonventionen wie in `STAERKE5_DD_MAXIMUM_P7_OPUS.md` §3 sowie `common.h`; Normklasse j wird genau bei Bit j−1 gewechselt. Bei Zassenhaus wird die 48er-Gruppe aus den vier dort angegebenen Matrizen unabhängig erzeugt.

| Typ | Maske | Royle-ID in data49 | Dempwolff-ID | projektiver Stabilisator G | 7-Rang |
|---|---:|---:|---:|---:|---:|
| Regulär | 0 | **973** | 973 | 1 881 600 | 785 |
| Hall | 1 | **972** | 2 | 5 376 | 855 |
| Dickson-Fastkörper, {1,2,4} | 11 | **965** | 314 | 1 536 | 905 |
| Zassenhaus-Fastkörper | – | **967** | 969 | 2 304 | 899 |
| André {1,2} | 3 | **971** | 13 | 256 | 899 |
| André {1,3} | 5 | **969** | 944 | 256 | 901 |
| André {1,2,3} | 7 | **950** | 3 | 512 | 917 |
| André {3,4} | 12 | **970** | 191 | 512 | 897 |
| André {1,3,4} | 13 | **954** | 24 | 256 | 917 |

Für jede Zuordnung gibt die Referenzausgabe ein konkretes Tripelpaar und die (base-7 kodierte) Konjugationsmatrix aus, bezogen auf die in den eigenen Routinen benutzte Komponentenreihenfolge. Alle neun IDs sind verschieden und ohne a/b-Suffix; die Zuordnungen betreffen also genau neun einzelne Katalogelemente, nicht 18. Die bereits ausgeschlossenen Typen können bei einem neuen Volltest über diese IDs übersprungen werden, sofern die zugrunde gelegten DD-Ausschlüsse aus Nr. 416/421 unverändert gelten. Es bleiben dann **1338** Spreizungen. Nicht mit den anderen Suchseriennummern aus der ursprünglichen Publikation oder der Moorhouse-Nummerierung verwechseln.

## 5. Literatur zur strukturellen Vereinfachung (kurz)

Charnes–Dempwolff 1998 §4.1 bestimmt 154 Klassen bis auf Polarität mit involutorischen Homologien; §§5–7 differenzieren viele Typen nach der Automorphismengruppe. §6.1 identifiziert insbesondere PSL₂(7) mit der Hall-Ebene und PSL₂(9) mit dem Mason-Typ. Der Satz führt aber nicht alle Ebenen auf wenige Familien zurück. Das zeigt auch die konkrete Tabelle: **383 der 1347** Royle-Spreizungen haben projektiven Stabilisator 1 (nachgerechnet aus den Original-G-Feldern und für die 973 Basisvertreter mit der zweiten Quelle abgeglichen). Jede dieser Spreizungen hat 2450 verschiedene geordnete Markierungsklassen, zusammen allein 938 350. Die Kernzahl ist bei allen nichtregulären Vertretern 7, mithin kaum trennend.

Dover, [Computational Enumeration of André Planes](https://combinatorialpress.com/jcmcc-articles/volume-120/computational-enumeration-of-andre-planes/), JCMCC 120 (2024), Tabelle 5, ordnet die André-Unterfamilie konkreten früheren Suchserien zu, nicht sämtliche Ebenen der Ordnung 49. Ein aktuellerer Ansatz über Replaceable Complexes, [Dover, arXiv:2610.05514](https://arxiv.org/abs/2610.05514), betrachtet Ableitungen aus regulären Spreizungen, nicht alle 1347. Keiner dieser Eingänge ersetzt den allgemeinen DD-Test; ich fand keinen Satz, der ihn für die restlichen Spreizungen automatisch erledigt. **Empfehlung:** Nicht 1338-mal blind das bisherige Markierungsprogramm starten. Die große generische Gruppe mit trivialem Stabilisator macht gerade einen markierungsunabhängigen DD-Filter oder eine schnelle notwendige Schranke wertvoll. Der vollständige Katalog ist jetzt verfügbar, um diesen Filter objektiv zu testen.

## 6. Reproduzierbarkeit

Im ZIP:

- `catalogue49.txt`, `metadata.jsonl`, `source_invariants.txt`: vollständige konvertierte Royle-Daten, inklusive Metadaten.
- `demp973.txt`, `demp-crosswalk.txt`: zweiter Katalog und eindeutige Kreuzzuordnung.
- `source/`: abgerufene originale Datendateien, Index und Quellenlegenden sowie SHA-256-Liste.
- `prepare.py`, `check.cpp`, `crosscheck.py`, `export.py`: eigener Extraktor, Prüfer und Adapter.
- `reference/output.txt`, `reference/catalogue.sha256`, `run.sh`: exakte Wiederholung aus den Originaldaten, Bytevergleich aller abgeleiteten Dateien und Referenzausgabe. POSIX-Shell, Python 3 und C++17-Compiler genügen; kein Internet nötig. Vollständiger erneuter Lauf mit gesetztem PYTHONSAFEPATH=1: 10,6 s, Rückgabecode 0. Gegenproben: bewusst identische Matrix (singuläre Differenz) und dieselbe Spreizung nach Achsenwechsel (Äquivalenz).

Keine neue Suche nach Spreizungen, kein DD-Volltest, keine Repo-Änderung. Die Klassifikationsvollständigkeit als mathematische Aussage wird aus Mathon–Royle und Charnes–Dempwolff übernommen; unabhängig nachgerechnet wurden die Gültigkeit, alle paarweisen Inäquivalenzen der erhaltenen Liste und die Übereinstimmung der beiden Originalkataloge.
