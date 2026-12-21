# q = 9: Ein-Spalten-Streifen und die verbleibende nicht einbettbare Klasse

Außerhalb der Stufen, ungeprüft, kein Status. OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Datengrundlage: [covering-arrays-theory, Commit 9ccf754](https://github.com/Justus42/covering-arrays-theory/tree/9ccf75498cb57c0e53348fb0b1e8800e288d1866), data/mds_q9. Kein Eintrag im Repo geändert.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Ein-Spalten-Streifen schließt 88 der 96 Sechsspaltencodes aus, darunter 68 der 69 nicht in eine Ebene einbettbaren Klassen. | hergeleitete Reduktion; exakte endliche Rechnung | unter der Vollständigkeit des Katalogs H4; ein fixes altes Koordinaten-Symbol-Paar genügt zum Ausschluss |
| Genau dieselben acht überleben wie in Opus' vollständiger erster Erweiterungsstufe. | nachgerechnet / Abgleich mit Nr. 330 | aus dem Streifentest allein nur lokale Existenz für die acht, keine vollständige Klassifikation |
| Jeder beliebige (7,9³,5)-Code hat eine in eine Ebene einbettbare Verkürzung. | hergeleitet / exakte Verklebung, OA-Verifikation und eine Äquivalenzinvariante | unter H4; keine Exhaustivitätssuche nach vollständigen Siebenspaltencodes mit einbettbarem Schnitt erforderlich für diese Aussage |
| Jeder hypothetische (11,9⁷,5)-Code hat einen einbettbaren Zweierschnitt. | hergeleitet durch weitere Verkürzung | unter H4; verbindet den Streifentest mit Fables Satz L, ersetzt H4 nicht |

## 1. Was der Streifen erzwingt

**Übernommen:** Die 96 Klassen von (6,9²,5)-Codes, also 4-MOLS(9), sind die Startliste des Projekts. Ihre Vollständigkeit (H4) kommt aus Egan–Wanless bzw. den im Projekt verlinkten Ebenen- und MOLS-Daten. Der Test legt nicht erneut dar, warum diese Liste vollständig ist. Die Einbettbarkeitskennzeichnungen der Klassen sind ebenfalls aus dem Katalog übernommen.

**Hergeleitet:** Sei X ein alter Sechsspaltencode, der als Schicht zum neuen Symbol 0 in einen Siebenspaltencode der Stärke 3 erweitert werden soll. Fixiere in X eine alte Spalte i und ihr Symbol a. In der hypothetischen Erweiterung entsteht nach Entfernen dieser Spalte ein OA(81;2,6,9). Es besteht aus fünf alten Spalten und der neuen Schichtspalte. Dieser Streifen ist daher bis auf Äquivalenz ebenfalls einer der 96 Katalogvertreter. Seine neun Wörter der Schicht 0 sind genau die entsprechend verkürzten Wörter aus X.

Die neun Basiswörter des Streifens lassen sich in den fünf alten Spalten gleichzeitig zu (b,b,b,b,b) normalisieren. Die fünf Symbolkarten sind danach durch eine einzige gemeinsame Permutation der neun Basiswörter bestimmt. Um alle Möglichkeiten abzudecken, genügen also für jeden Katalogvertreter alle 6·9 Markierungen (welche Spalte Schichtspalte ist und welches Symbol Basis bedeutet), jede der 120 Reihenfolgen der alten Spalten und jede gemeinsame Permutation der neun Basiswörter. Die Namen der acht äußeren Schichten müssen zunächst nicht festgelegt sein.

**Hergeleitet:** Jedes Außenwort des Streifens hat in den fünf alten normalisierten Spalten paarweise verschiedene Einträge: Andernfalls wiederholt es ein Spaltenpaar eines Basiswortes. Es kann deshalb mit einem alten Basiswort derselben fixierten Schicht in höchstens einer der fünf freien Spalten übereinstimmen. Mit einem Wort aus X außerhalb des Streifens darf es dagegen in höchstens zwei dieser fünf Spalten übereinstimmen: Die fixierte alte Spalte unterscheidet sich bereits, und für ein Außenwort sind auf allen sechs alten Spalten insgesamt höchstens zwei Übereinstimmungen erlaubt. Daraus entstehen genau zehn Mengen verbotener Dreiertupel. Die Wahl der Wörter und die interne Aufteilung in Schichten sind im Kandidatentemplate bereits gemeinsam realisiert. Dieser Test prüft mehr als 15 unabhängige F8-Fasern.

## 2. Die exakte Rechnung

**Nachgerechnet:** Ich habe für jedes der 96 Eingabeobjekte nur den einen Streifen alte Spalte 0, Symbol 0 geprüft. Der Suchbaum testet die 120 Spaltenlagen und belegt die neun Werte der gemeinsamen Permutation. Sobald drei Werte feststehen, werden sämtliche betroffenen Dreiertupel mit den verbotenen Mustern verglichen. Identische normierte Dreiertupelprofile der Templates werden für den reinen Existenztest einmal behandelt; sie sind für alle verbleibenden Tests austauschbar. In der späteren vollständigen Aufzählung wird hingegen nach den tatsächlich identischen, farbpartitionierten Wortlisten dedupliziert, nicht nach Dreiertupelprofilen. Unabhängige Kontrollen vergleichen Bitmasken mit direkt transformierten Tupeln und prüfen bei jedem Positivzeugen sämtliche 15 Zweierspaltenprojektionen sowie die Höchstens-zwei-Regel gegen X.

| Klassen | geprüft | Streifen fehlt | Streifen existiert |
|---|---:|---:|---:|
| Einbettbar laut Katalog | 27 | 20 | 7 |
| Nicht einbettbar laut Katalog | 69 | 68 | 1 |
| Gesamt | 96 | 88 | 8 |

**Nachgerechnet:** Die acht Überlebenden sind n06k2‑01, ‑02, ‑03, ‑04, ‑05, ‑07, ‑08 und ‑09. Sie stimmen anhand der Katalognamen mit den acht in [Nr. 330 §3](https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/MDS_Q9_T7_OPUS.md#3-ergebnisse-je-stufe) genannten erweiterbaren Startklassen überein. n06k2‑21 ist ein konkreter Negativzeuge: Es besteht jede F8-Faser, aber unter 3.352 verschiedenen normierten Template-Profilen und allen zulässigen Markierungen und Abbildungen gibt es für den betrachteten Streifen keine Lösung. Bei einem negativen fixen Streifen ist die ganze erste Hebung ausgeschlossen. Ein positives Resultat dieser einen Scheibe ist dagegen kein Existenzbeweis für die ganze Hebung.

## 3. Die Verklebung der einzig verbleibenden nicht einbettbaren Klasse

**Hergeleitet:** Angenommen, ein (7,9³,5)-Code hat keine einbettbare Verkürzung. Dann müssen nach §2 alle seine Verkürzungen vom Typ n06k2‑02 (EWmax5:6/−2) sein. Wähle eine als feste Basis X. Fixiere nun eine andere Koordinate und variiere ihr Symbol: Die neun Streifen müssen sämtlich wieder vom Typ n06k2‑02 sein, da sie Verkürzungen des hypothetischen Codes sind.

**Nachgerechnet:** Für alle neun Werte derselben alten Koordinate ergeben sich je drei mögliche farbpartitionierte Streifen, jeweils bis auf Neubenennung der acht äußeren Labels. Die 3⁹ möglichen gemeinsamen Wahlen liefern genau **drei** Deckungen sämtlicher alter Dreierspaltenprojektionen, die die fixierte Koordinate nicht enthalten. Die übrigen alten Dreierspaltenprojektionen gelten schon streifenweise. Für jede dieser drei Deckungen wurden alle Möglichkeiten für eine einzige labelgleiche Außenschicht aufgezählt: je genau acht. Jede solche Schicht wählt pro Streifen eine der acht lokalen Gruppen und muss sämtliche alten Zweiertupel der fünf freien Spalten treffen. Die acht Schichten müssen dann die 72 lokalen Gruppen partitionieren. In jedem der drei Fälle bilden genau diese acht Möglichkeiten die Partition; damit gibt es für jede Deckung genau eine vollständige Verklebung bis auf die gemeinsame Umbenennung der Außensymbole.

**Nachgerechnet:** Alle drei rekonstruierten 729-Wort-Arrays sind ausführbar beigefügt; jede der 35 Dreierspaltenprojektionen wurde separat geprüft. Jedes Array hat bereits in Spalte 2, Symbol 0 (Indizes ab null), eine Verkürzung, deren lokale Schleifeninvariante nicht bei irgendeinem Wort der Klasse n06k2‑02 vorkommt. Tatsächlich unterscheiden sich 27 der 54 geprüften nicht als Basis gewählten Verkürzungen von n06k2‑02. Die Äquivalenzinvarianz der Schleifenstatistik ist die im Datensatzprüfer dokumentierte (Symbolpermutationen konjugieren die Schleifen, Spaltenpermutationen permutieren ihre Nummerierung). Für den Widerspruch genügt, dass auch nur eine Verkürzung nicht n06k2‑02 ist: Nach §2 könnte sie sonst keine erweiterbare nicht einbettbare Klasse sein.

**Hergeleitet:** Das widerlegt die Annahme eines Dreierschnitts ohne eine einbettbare Verkürzung. Jeder (11,9⁷,5)-Code verkürzt durch Festlegen von vier Koordinaten auf einen solchen (7,9³,5)-Code. Seine einbettbare Verkürzung ist also ein einbettbarer Zweierschnitt des Ursprungscodes. Damit kann man den nicht einbettbaren Zweig von Fables [Satz-L-Aufteilung](https://github.com/Justus42/covering-arrays-theory/blob/9ccf75498cb57c0e53348fb0b1e8800e288d1866/docs/fernziel/H4_MOONSHOT_FABLE.md) mit dem Streifenargument erledigen und den schon vorhandenen Ausschluss für einen einbettbaren Zweierschnitt verwenden. Es ist **kein H4-freier Beweis**, weil wir gerade auch die möglichen Streifentemplates aus dem 96er-Katalog nehmen. Der Prüfer ist nicht in Lean formalisiert.

## Reproduktion

ZIP: Quelltexte, run.sh, Tabelle der 96 Ergebnisse, die acht lokalen Positivzeugnisse und drei vollständig rekonstruierte Codes. Der Prüfer benötigt Python 3 und g++ mit C++17; keinen SAT-Solver und kein nauty. Ausführung: ./run.sh /Pfad/zum/Repo. Die Markierungen, Normierungen und die Verwendung des Katalogs als externe Voraussetzung sind im Code getrennt.
