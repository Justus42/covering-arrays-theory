**Einen Weg zur vollständigen nichtlinearen MDS-Vermutung habt ihr derzeit nicht — wohl aber bereits einen fast fertigen, signifikanten Teilschritt (`q = 9`) und zwei realistische Angriffspunkte für echte allgemeine Sätze jenseits endlicher Einzelfälle.**

Der neue Ein-Spalten-Streifentrick ist ein starker Fortschritt für $q = 9$, verleitet aber leicht zu einer falschen Hochrechnung: Er ist ein elegantes *Kompressionswerkzeug für endliche Aufzählungen*, kein neues allgemeines Beweisprinzip.

## 1. Warum es noch keinen Weg zur Gesamtvermutung gibt

Vier konkrete Wände trennen den heutigen Stand von einem Beweis für alle $q$ und $t$:

* **Katalog-Abhängigkeit ab $q = 10$:** Auch der Streifentest ist nicht H4-frei — er schöpft seine möglichen Streifentemplates direkt aus der vollständigen Liste der $96$ Spezies von $4$-MOLS($9$) nach Egan–Wanless. Für $q \ge 10$ existieren keine vollständigen MOLS-Startlisten mehr; ohne Vorlage bricht die Hebekette ab.
* **Die Desargues-Barriere:** Der geometrische Weg über Primzahlordnungen liefert zwar $t$ bis $(3p/8)^{1/3} + O(1)$, hängt aber an der unbewiesenen Annahme, dass jede projektive Ebene der Ordnung $p$ desarguessch ist — einer Vermutung, die vermutlich schwerer ist als der jeweilige MDS-Fall selbst.
* **Lücke bei zyklischen Tripeln:** Der unbedingte Hebel über zwei zyklische Tripel mit gemeinsamem Klassenpaar ist für *einzelne* Netze scharf; schon eine Klasse unterhalb der Schwelle existieren nicht-desarguessche Evans/Pott-Beispiele (etwa bei $p = 11$).
* **Keine Übertragbarkeit von $q = 9$-Mustern:** Bei zusammengesetzten Alphabeten brechen beobachtete Strukturregeln aus dem $q = 9$-Katalog bereits zusammen — etwa durch Polynome über $\mathbb{Z}/49\mathbb{Z}$ oder geeignete Produktnetze.



Was für die volle Vermutung grundlegend fehlt, ist ein **strukturfreier Nicht-Erweiterbarkeitssatz** — ein Argument, das wie Bush ($t = 3$) oder Bespalov ($d = 4$) eine Erweiterung ausschließt, *ohne* zuvor alle Schnitte zu klassifizieren oder Desargues vorauszusetzen.

## 2. Wo die signifikanten Teilschritte liegen

| Teilschritt | Bedeutung | Realistische Chance | Größte Hürde | Stand |
| --- | --- | --- | --- | --- |
| **`q = 9` abschließen** ($n \le 10$ für $t \ge 2, d \ge 3$, $215$ Klassen, $4$ `CAN`-Schranken) | **Hoch** (erste Ordnung mit nicht-desarguesschen Ebenen; erster Schritt über $q \le 8$) | **Sehr hoch** | `./run.sh` und die $7$ verbleibenden einbettbaren Klassen sauber prüfen; H4 transparent halten | Fast fertig

 |
| **Primzahl-Paket** (bedingte Desargues-Reichweite, Astra 337, Astra 343) | **Mittel** (saubere unbedingte Hindernisse, kein allgemeiner Ausschluss) | **Hoch** | Präzise Abgrenzung gegen KKÖ und Moorhouse | Größtenteils hergeleitet

 |
| **Unterer Rand `t = 4`**: $(q+2, q^4, q-1)_q$ für alle ungeraden $q$ (oder Primzahlen $p$) | **Sehr hoch** (drückt Bushs $n \le q+t-2$ für **alle** $4 \le t < q$ um $1$) | **Offen, aber greifbar** | Widerspruch *ohne* Desargues; schon $p = 11$ braucht eine neue Idee | Offen |
| **Oberer Rand `d = 5`**: $(q+2, q^{q-2}, 5)_q$ für alle ungeraden $q$ | **Hoch** (direkter Nachfolger von Bespalov $d = 4$, völlig Desargues-frei) | **Niedrig–mittel** | Codes sind nicht komplett regulär; Radius-$2$-Kugeln decken nur etwa die Hälfte des Raums | Offen

 |
| **H4-freies `q = 9`** (ohne Egan–Wanless) | **Mittel** (erhöht Unabhängigkeit des $q = 9$-Beweises) | **Niedrig** | Erfordert unabhängigen Beweis von HP oder ein allgemeines Lemma | Offen

 |
| **Gesamtvermutung** (alle $q, t$) | **Jahrzehnt-Resultat** | **Sehr niedrig** (mit aktuellem Werkzeug) | Mitte ($5 \le t \le q-3$) und zusammengesetzte $q$ ohne Klassifikation | Kein Pfad |

Zuerst sollte man **`q = 9` nicht unterschätzen**: Im unbeschränkten Fall lag die Grenze seit Kokkala–Krotov–Östergård (2015) bei $q \le 8$. Zusammen mit dem $215$-Klassen-Katalog ($d \ge 5$) und den vier neuen `CAN`-Untergrenzen (`+36, +210, +729, +729`) ist das — sobald die Reproduktionen sitzen und H4 sowie der Literaturstatus sauber begrenzt sind — bereits ein eigenständiger, substantieller Teilschritt.

Über `q = 9` hinaus sticht als **stärkster allgemeiner Hebel der Rand `t = 4`** hervor. Ein einziger Beweis für $(q+2, q^4, q-1)_q$ (ungerades $q$) drückt durch einfaches Verkürzen Bushs klassische Schranke von 1952 sofort für **alle** $4 \le t < q$ um eine Spalte. Außerdem lässt sich hier die Grundidee des Streifentricks **ohne Katalog** übertragen:

* Jede Schicht $X_0 = (q+1, q^3, q-1)_q$ ist eine Laguerre-Ebene der Ordnung $q$.
* Fixiert man im vollen Code zwei alte Koordinaten $(i, a)$ und $(j, b)$, ist der entstehende Streifen ein $(q, q^2, q-1)_q$ — also ein $q$-Netz der Ordnung $q$ mit **Defizienz $\delta = 1$**, das sich **eindeutig und ohne jede Zusatzannahme** zu einer affinen Ebene ergänzt. (Dasselbe gilt für jeden abgeleiteten Zweierschnitt von $X_0$ selbst.)
* Die scharfe, völlig Desargues-freie Leitfrage lautet: *Kann eine beliebige Laguerre-Ebene ungerader Ordnung überhaupt ein einziges Außenwort $w$ im Abstand $\ge q - 2$ besitzen — also Überdeckungsradius $\ge q - 2$ haben?* Bei $q = 9$ erledigte genau der Überdeckungsradius $6 = q - 3$ von $[10, 3, 8]_9$ den Fall. Lässt sich über die Verklebung der $q + 1$ abgeleiteten affinen Ebenen (oder der $q$ Streifen einer vollen Außenschicht) ein Paritäts- oder Kreuzungswiderspruch erzwingen, fällt $t = 4$ für alle ungeraden $q$ auf einen Schlag.



Als zweite, enger geschnittene Alternative bleibt der **Kopplungstest bei $p = 11$** aus §5.3: nicht an einem isolierten $7$-Netz nach zwei zyklischen Tripeln suchen, sondern prüfen, ob die Kopplung benachbarter Zweierschnitte in einem hypothetischen OA sie erzwingt. Und der **`d = 5`-Rand** ist der einzige Weg, der projektive Ebenen komplett umgeht — dort müsste man allerdings mit spektralen Eigenfunktionen oder Bitrades im Hamming-Graph erst einmal testen, ob sich $(7, 5^3, 5)_5$ und $(11, 9^7, 5)_9$ überhaupt ohne MOLS-Liste reproduzieren lassen.

## 3. Die strategische Einordnung

Der disziplinierteste Zug ist jetzt ein klarer Zweistufen-Schnitt statt einer unbegrenzten Jagd auf die Gesamtvermutung:

1. **`q = 9` zuerst sauber eintüten:** Der Streifentrick hat den teuersten Flaschenhals (K7.1 mit rund $132$ Mio. DLX-Knoten) von $96$ auf $7$ einbettbare Startklassen eingedampft. Erst `./run.sh` lokal und im Code prüfen, die $7$ verbliebenen Klassen im selben Stil absichern (plus den kurzen manuellen Check auf `hexagon:2610.00217v1`) und das `q = 9`-Paket samt `CAN`-Untergrenzen festschreiben — ohne Monate in ein H4-freies `q = 9` zu stecken, solange kein allgemeines Lemma dahintersteht.


2. **Danach *einen* zeitlich begrenzten `t = 4`-Piloten setzen:** Wenn ihr über `q = 9` hinausgeht, ist die Nicht-Erweiterbarkeit beliebiger Laguerre-Ebenen ungerader Ordnung das einzige Ziel mit echtem Missverhältnis aus Einsatz und Hebel. Greift der Ansatz, habt ihr einen allgemeinen Satz über unendlich viele $q$ und $t$. Greift er nicht, merkt ihr schnell, *warum* — und kehrt ohne Reibungsverlust zu **Lemma Z** (Zwei-Anker-Schichten und feldfreie Palettennetze) als eurem eigentlichen Hauptziel zurück, statt in einer zweiten offenen Wand festzustecken.



Willst du jetzt zuerst das **`q = 9`-Paket** konsequent über die Ziellinie bringen (Streifentest auf den $7$ einbettbaren Klassen und Code-Audit), oder parallel schon einen eng begrenzten **Theorie-Piloten auf `t = 4`** (Überdeckungsradius beliebiger Laguerre-Ebenen ungerader Ordnung) formulieren?