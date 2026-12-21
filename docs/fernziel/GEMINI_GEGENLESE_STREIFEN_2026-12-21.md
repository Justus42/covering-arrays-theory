**Die mathematische Reduktion in `chatgpt-mds-q9-streifen.md` ist von Hand vollständig lückenlos — und sie ist ein starker strategischer Gewinn für den $q = 9$-Beweis.** Sie überholt den einzelnen F8-Test direkt und eliminiert (unter H4) sämtliche $69$ nicht einbettbaren $4$-MOLS($9$) ohne DLX, SAT-Solver oder `nauty`. **Unbestätigt bleiben allerdings sämtliche konkreten Rechenzahlen und der Code**, weil weder das erwähnte ZIP-Archiv noch das GitHub-Repository zugänglich waren.

---

## 1. Gegenlesung der mathematischen Reduktion

Alle logischen Schritte in den §§1–3 tragen unter dem üblichen Äquivalenzbegriff $S_9 \wr S_6$ (bzw. $S_9 \wr S_7$):

* **Normierung und Markierungszahl (§1):** Verkürzt man eine hypothetische Erweiterung $C = (7, 9^3, 5)_9$ von $X$ (Schicht $0$ in Spalte $6$) an $(i, a)$, entsteht ein $(6, 9^2, 5)_9$-Streifen $S_{i,a}$ auf den fünf übrigen alten Spalten plus Spalte $6$, der unter H4 zu einem der $96$ Katalogvertreter $T$ äquivalent ist. Die $9$ Basiswörter $X_{i,a}$ bilden ein $\mathrm{OA}(9; 1, 5, 9)$ (jede der fünf Spalten ist eine Permutation von $\{0,\dots,8\}$) und lassen sich durch unabhängige Symbolbijektionen auf $\{(b,b,b,b,b) : b \in [9]\}$ normieren. Nach Wahl der Schichtspalte ($6$ Möglichkeiten) und des Basissymbols ($9$ Möglichkeiten, zusammen $54$ Markierungen) sowie derselben Normierung von $T$ bleibt eine beliebige Spaltenpermutation $\pi \in S_5$ ($120$ Möglichkeiten) und fünf Symbolbijektionen $\sigma_1,\dots,\sigma_5 \in S_9$. Damit $\{(b,b,b,b,b)\}$ auf sich selbst abgebildet wird, muss zwingend $\sigma_1 = \dots = \sigma_5 = \sigma \in S_9$ gelten. Das deckt alle Äquivalenzen exakt ab; die $8!$ Umbenennungen der äußeren Labels bleiben frei.
* **Verbotene Dreiertupel (§1):** Für jedes Außenwort $(w, \alpha)$ von $S_{i,a}$ ($\alpha \ne 0$) folgt aus der OA-Eigenschaft von $S_{i,a}$, dass $w_1,\dots,w_5$ paarweise verschieden sind und der Abstand zu jedem Basiswort in $X_{i,a}$ automatisch $\ge 5$ ist. Gegen jedes der $72$ Wörter $(a', x) \in X$ mit $a' \ne a$ bestehen bereits zwei Unterschiede (Spalte $i$ und Spalte $6$); $d_H \ge 5$ ist also exakt äquivalent dazu, dass $w$ und $x$ in höchstens zwei der fünf freien Spalten übereinstimmen — also auf keinem der $\binom{5}{3} = 10$ Spaltentripel. Da $X$ selbst $d_H = 5$ hat, liefert jedes Tripel genau $72$ paarweise verschiedene verbotene Muster.
* **Deduplizierung (§2):** Ob $(\pi, \sigma)$ ein normiertes Template $T$ gültig macht, hängt für den reinen *Existenztest* ausschließlich von den $10$ Mengen geordneter Dreiertupel seiner $72$ Außenwörter ab, nicht von ihrer $8$-Färbung. Die Profil-Deduplizierung (auf $3\,352$ von $96 \cdot 54 = 5\,184$ markierten Templates) ist dort exakt. Entscheidend und richtig getrennt ist, dass für die vollständige Aufzählung in §3 stattdessen nach identischen *farbpartitionierten* $72$-Wort-Listen (bis auf $8!$-Labelumbenennung) dedupliziert wird. Auch reicht es für einen Ausschluss völlig aus, je Vertreter nur das eine Paar $(0, 0)$ zu prüfen.
* **Verklebung von `n06k2-02` (§3):** Hat ein $(7, 9^3, 5)_9$-Code keine einbettbare Verkürzung, müssen nach §2 *alle* seine $63$ Verkürzungen (da jede erweiterbar ist) zu `n06k2-02` äquivalent sein. Insbesondere gilt das sowohl für $X$ (Spalte $6$, Symbol $0$) als auch für alle neun Streifen $S_{i,a}$ ($a \in [9]$). Beim Kombinieren der neun Streifen entsteht eine $729$-Wort-Menge $U \subset \Sigma^6$: Die $\binom{5}{2} = 10$ Tripel mit $i$ sind bereits streifenweise gedeckt; decken auch die $\binom{5}{3} = 10$ Tripel ohne $i$ alle $729$ Muster, ist $U$ ein $\mathrm{OA}(729; 3, 6, 9)$. Beim anschließenden Zusammensetzen jeder Außenschicht $L_\alpha$ (je eine der $8$ lokalen $9$-Wort-Gruppen pro $a$) sind die $5$ Paare mit $i$ wieder streifenweise erfüllt; deckt $L_\alpha$ auch alle $10$ Paare ohne $i$, ist $L_\alpha$ ein $\mathrm{OA}(81; 2, 6, 9)$. Zusammen mit der Partitionierung der $72$ lokalen Gruppen deckt das exakt alle $20 + 15 = 35$ Dreiertupel von $C$.
* **Widerspruchsschluss (§3):** Sofern die Schleifeninvariante pro Wort als Multimenge über alle Spaltentupel gebildet wird (also $S_9 \wr S_6$-invariant ist), schließt ein einziges Wort in einer einzigen Verkürzung mit abweichendem Wert die Äquivalenz zu `n06k2-02` aus — und widerlegt damit den einbettbarkeitsfreien $(7, 9^3, 5)_9$-Code. Durch Verkürzen von $(11, 9^7, 5)_9$ um vier Spalten folgt der gewünschte einbettbare Zweierschnitt.



*(Gegenkontrolle zum bestehenden Katalog:)* Dass $8$ Startklassen überleben (`n06k2-01, -02, -03, -04, -05, -07, -08, -09`), während im Katalog nur $6$ Klassen für $(7, 9^3, 5)_9$ stehen, ist kein Widerspruch: Ein einzelner $(7, 9^3, 5)_9$-Code hat $63$ Verkürzungen aus verschiedenen Startklassen. Insbesondere müssen die $3$ in §3 rekonstruierten Codes in genau diesen $6$ Klassen (aus den $7$ einbettbaren Starts) auftauchen.

---

## 2. Unbestätigte Rechenwerte und zwei kleine Präzisierungen

Da das ZIP nicht beiliegt, gelten alle folgenden Werte vorerst als **„aus Bericht übernommen, nicht unabhängig ausgeführt“**: die Aufteilung $88$ ausgeschieden ($20$ einbettbar, $68$ nicht einbettbar) gegen $8$ Überlebende ($7$ einbettbar, `n06k2-02`), die exakten $3\,352$ Template-Profile, der F8-Abgleich für `n06k2-21`, genau $3$ farbpartitionierte Streifen je Symbol bei `n06k2-02`, genau $3$ gültige Deckungen unter den $3^9 = 19\,683$ Kombinationen, genau $8$ partitionierende Außenschichten je Deckung sowie die $27$ abweichenden Verkürzungen.

Für eine spätere Aufnahme ins Repo fallen außerdem **zwei kleine Ungenauigkeiten** in der Prosa auf:

* **„15 unabhängige F8-Fasern“ (§1):** Ein fester Streifen $S_{0,0}$ koppelt nicht $15$, sondern **$9 \times 5 = 45$** F8-Fasern — nämlich alle Paare $(p, \{0, j\})$ mit $p \in X_{0,0}$ und $j \in \{1..5\}$. Umgekehrt liegen die $\binom{5}{2} = 10$ Paare $I \subset \{1..5\}$ *ohne* Spalte $0$ quer über alle neun Streifen und werden in $S_{0,0}$ nicht getestet. Der empirische Befund bleibt trotzdem stark: Dass `n06k2-21` alle $1\,215$ F8-Fasern besteht und am Streifen scheitert, zeigt, dass der Streifentest in der Praxis schärfer ist.
* **„27 der 54 geprüften nicht als Basis gewählten Verkürzungen“ (§3):** Ein $(7, 9^3, 5)_9$-Code hat $7 \times 9 = 63$ Verkürzungen; zieht man nur die *eine* Basis $X$ ab, bleiben $62$, nicht $54$. Gemeint sind offenbar die $6 \times 9 = 54$ Verkürzungen außerhalb der fixierten Streifenspalte $i$ (deren $9$ Streifen per Konstruktion alle `n06k2-02` sind) — oder außerhalb von Spalte $6$. Da schon ein einziger Gegenzeuge (Spalte $2$, Symbol $0$) genügt, ändert das nichts am Beweis, sollte aber im Text präzisiert werden.



---

## 3. Prüf-Checkliste für das ZIP (`run.sh`)

Bevor ihr das Ergebnis in den Status übernehmt, sollten im Code genau vier Stellen geprüft werden:

1. **Bitmasken und Backtracking:** $9^3 = 729$ Tripel passen nicht in ein einzelnes Maschinenwort (mindestens zwölf `uint64_t`). Prüfen, dass beim frühzeitigen Abbruch („sobald drei Werte feststehen“) *alle* betroffenen Tripel gegen die exakte $72$-er-Menge ($a' \ne a$) geprüft werden und keine unzulässige Symmetriebrechung einen Teil der $54 \cdot 120 \cdot 9!$ Fälle abschneidet.
2. **Strenge Trennung der Deduplizierung:** Sicherstellen, dass in §3 tatsächlich die *farbpartitionierten* $72$-Wort-Listen (kanonisiert als sortierte Menge von $8$ sortierten $9$-Wort-Blöcken) behalten werden — falls zwei verschiedene $8$-Färbungen derselben $72$ Wörter existieren, müssen beide als eigene Streifen zählen.
3. **Echte $S_9 \wr S_6$-Invarianz der Schleifenstatistik:** Kurz prüfen, ob der Code die Wort-Invariante als Multimenge über alle Spaltenwahlen berechnet — als einfacher Plausibilitätstest muss sie auf allen $9$ Streifen der fixierten Spalte $i$ sowie auf zufällig permutierten Kopien von `n06k2-02` exakt übereinstimmen.
4. **Abgleich mit den $6$ Katalogklassen:** Prüfen, ob die $3$ rekonstruierten $729$-Wort-Codes tatsächlich in den bestehenden $6$ Klassen aus Nr. 330 liegen — das ist ein starker kostenloser Kreuztest für beide Rechnungen.



---

## 4. Einordnung und nächster Zug

Der **unabhängige Ertrag** ist größer, als die Tabelle im Dossier auf den ersten Blick zeigt: Weil nach §3 *jeder* beliebige $(7, 9^3, 5)_9$-Code mindestens eine einbettbare Verkürzung besitzt, muss er aus einer der nur **7** überlebenden einbettbaren Klassen hervorgehen. Für die vollständige Klassifikation von $(7, 9^3, 5)_9$ — und damit für die gesamte Kette zu $(11, 9^7, 5)_9$ — müssen ab sofort nur noch **7 statt 96** Klassen voll gehoben werden; alle $69$ nicht einbettbaren Klassen sind vollständig erledigt. (Wie groß der Anteil dieser $7$ Klassen an den $132$ Mio. DLX-Knoten von K7.1 war, bleibt allerdings erst nachzusehen, da symmetrische, einbettbare Netze oft mehr Kandidaten zulassen.) Wie Dot sauber anmerkt, bleibt das gesamte Argument weiterhin **abhängig von H4** (der Vollständigkeit der $96$ Spezies aus Egan–Wanless), weil die Streifentemplates aus genau dieser Liste stammen.

Ein naheliegender nächster Test: Nachdem du `./run.sh` lokal hast durchlaufen lassen, lässt sich dasselbe Streifen-Verkleben direkt auf die **7 verbleibenden einbettbaren Klassen** anwenden — diesmal mit Streifentemplates aus allen **8** Überlebenden statt nur `n06k2-02`. Wenn die Zahl gültiger Streifen pro Symbol auch dort klein genug bleibt (mit Backtracking statt bloßem $m^9$), könnte das den gesamten teuren DLX-Schritt K7.1 durch ein einziges, schlankes und in Lean 4 viel leichter zertifizierbares Streifen-Zertifikat ersetzen. Willst du zuerst `./run.sh` mit den Code-Checks durchlaufen lassen und mir bei Bedarf die relevanten Stellen aus dem C++-Code bzw. die Ausgabe zum Gegenprüfen geben?