Außerhalb der Stufen, ungeprüft, kein Status.

# CA-Pilot: Gleiche Projektionen, verschiedene schwer–schwer-Schnitte

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei vollständige, geradeneinfache CA mit denselben **sämtlichen echten Projektionsmultimengen**, aber verschiedenen schwer–schwer-Schnitten und Ankertreffern. | hergeleitet und für \(q=4\) nachgerechnet | gerades \(q\ge4\), \(t=q,k=q+2\), dichte Familie, feste Testschwelle \(m_F\ge q\) |
| Angrenzende Schnitte sind durch die \((q+1)\)-Projektionen festgelegt; getrennte Schnitte können sich bei identischen Projektionen ändern. | hergeleitet | jedes Array, feste Anker und Schwelle |
| Ausgedünntes Kontrollpaar mit je 544 Zeilen: getrenntes \(W=481\) bzw. \(478\); im Fokus stornieren sich zwei entgegengesetzte Änderungen zwischen Ankerlabels. | nachgerechnet | \(q=4\), Schwelle \(m_F\ge3\), kein asymptotischer Fenstertest |

Das falsifiziert die **Identifizierbarkeit** aus Randdaten, nicht \(W=O_C(B)\) für Fensterarrays. Das abstrakte Modell aus Nr. 303 wird hier nicht eingebettet; stattdessen zeigen zwei echte Arrays, dass genau die im Pilot erfragte zusätzliche Kopplung überhaupt messbar ist.

## 1. Analytisches Kontrollpaar

**Hergeleitet.** Setze \(q=2h\), verwende \(\mathbb Z/q\mathbb Z\) nur als Menge mit Prüfsumme, und \(n=q+2\). Sei
\[
H=\{x:\textstyle\sum_i x_i=0\bmod q\},\qquad C=\{0,h\}^{q+2}.
\]
Der Schnitt \(H\cap C\) ist die gerade Hälfte \(C_+\) des binären Würfels (Parität der Anzahl der \(h\)). Ersetze \(C_+\) durch \(C_-\), die ungerade Hälfte. Auf **jeder** echten Teilmenge der Spalten stimmen beide projizierten Multimengen überein: Schon eine vergessene binäre Koordinate paart beide Hälften. Dies gilt insbesondere für alle alten, gemischten und beide Anker enthaltenden \(q\)-Projektionen sowie für alle \((q+1)\)-Projektionen. Weil \(H\) jede Koordinatengerade genau einmal trifft, bleibt auch Geradeneinfachheit erhalten; es wird nicht nur die Zeilenzahl gezählt. Jede \(q\)-Projektionsfaser hat nach der Umschaltung wie zuvor genau \(q\) Zeilen.

Die Anker seien die letzten beiden Spalten; die getrennten alten Richtungen seien \(e=\{1,2\}\) und \(f=\{3,4\}\) (im Python-Code 0-basiert). Zu jedem \(z\in\{0,h\}^{q-4}\) wähle den geraden Schnittpunkt
\[
 y_z=(\textstyle\sum z\bmod q,0,0,0,z,0,0).
\]
Lösche in **beiden** Arrays die zwei Hintergrundzeilen, die aus \(y_z\) durch Änderung der beiden Einträge in \(e\) bzw. \(f\) entstehen: Ersetze das jeweilige Paar mit Summe \(s\) durch \((1,s-1\bmod q)\). Beide neuen Einträge liegen außerhalb \(\{0,h\}\); die Prüfsumme bleibt null. Die Löschungen ändern also keine Zeile der umgeschalteten Würfelhälften. Jede \(q\)-Projektionsfaser enthält höchstens vier Löschungen, weil sie höchstens zwei freie Koordinaten von \(z\) hat, und Löschungen verschiedener Typen in vier Koordinaten außerhalb/innerhalb der binären Symbolpaare auseinanderliegen. Für \(q\ge6\) bleibt volle Stärke, für \(q=4\) gibt es nur je eine Löschung pro Typ und keine Faser enthält beide. Geradeneinfachheit und Gleichheit aller echten Projektionsmultimengen bleiben erhalten.

## 2. Der Schnitt und der Ankertreffer reagieren

**Hergeleitet.** Jede alte Fläche in einem festen Ankerlabel ist durch \(q\) Spalten, also ihre Projektionsfaser, bestimmt. Schreib \(H_e(y)=\mathbf1_{m_e(y)\ge q}\). Beim Vergleich der Arrays kann sich die Summe \(\sum_{y\in S}H_e(y)H_f(y)\) nur auf dem umgeschalteten Würfel ändern. Eine gelöschte Hintergrundzeile wirkt dort nur in genau ihrer alten Richtung: Beide außerhalb des Symbolpaars liegenden Koordinaten müssen frei sein. Auf dem Würfel ist \(H_e\) also eins, außer auf den e-Fasern der \(y_z\); \(H_f\) entsprechend. Bei der Differenz der beiden Halbsummen verschwinden die konstanten und die einfachen Terme, denn sie lassen mindestens eine Würfelkoordinate frei. Der Kreuzterm sieht genau die Schnittpunkte \(y_z\), alle in \(C_+\) und unter Label \((0,0)\). Daher
\[
 W_{\rm getrennt}(S_+)-W_{\rm getrennt}(S_-)=2^{q-4}.
\]
Andere Richtungspaare haben dort höchstens einen nichtkonstanten Indikator. Allgemeiner ist für **jedes** angrenzende Paar die gemeinsame freie Koordinate für beide Indikatoren irrelevant, weshalb sich die zugehörige Summe aus einer \((q+1)\)-Projektionsmultimenge berechnen lässt.

Für den Transport aus [Nr. 304, §1](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_SCHWER_SCHWER_DOT.md) gilt nach Summieren der Quellenpaare die kurze exakte Rechenform
\[
 T_{ef}
 =\sum_{(x,u,v)\in S} B_e^u(x)\widetilde B_f^v(x),\qquad
 B_e^u(x)=\sum_{v'}(m_e(x,u,v')-1),\quad
 \widetilde B_f^v(x)=\sum_{u'}(m_f(x,u',v)-1).
\]
Das orientierte Paar \(e<f\) wird wie in Nr. 304 fest gewählt. Die beiden Gewichte sind in den beiden Arrays einzeln **identisch**. Auf dem Würfel sind sie im dichten Beispiel jeweils \(q(q-1)\) minus einer Null-eins-Korrektur: Für die erste gelten die festen alten Koordinaten und \(u=0\), für die zweite entsprechend und \(v=0\). Ihr gemischter Kreuzterm trifft wieder genau \(y_z\); deshalb ändert sich auch \(\sum_{e<f}T_{ef}=\sum_r T_r\) um \(2^{q-4}\). \(D_r\) und der Nenner \(P=\sum L_rD_r\) sind dagegen exakt gleich, weil sie nur die alte Projektion benutzen. Damit ist sogar \(\eta\) aus Nr. 304 nicht durch sämtliche echten Projektionsmultimengen festgelegt.

## 3. Zweite Kontrolle und Konsequenz

**Nachgerechnet (ZIP).** Der Prüfer kontrolliert beim Basisbeispiel und bei einer reproduzierbaren gemeinsamen Ausdünnung die volle Stärke, Geradeneinfachheit, Gleichheit aller \(q\)- und \((q+1)\)-Projektionen und die gewichteten Schnitte. Die Ausdünnung streicht nur gemeinsame Zeilen unter Erhalt der \(q\)-Überdeckung beider Arrays. Bei \(q=4\) liefert sie:

| Messung (\(m_F\ge3\) für die Schnittzahlen) | Plus | Minus |
|---|---:|---:|
| Zeilen | 544 | 544 |
| schwere Inzidenzen | 1750 | 1750 |
| angrenzendes \(W\) | 1820 | 1820 |
| getrenntes \(W\) | 481 | 478 |
| \(W\) des Fokuspaars \(e,f\), über alle Ankerlabels | 175 | 175 |
| \(T_{ef}\) des Fokuspaars | 13068 | 13116 |
| \(\sum_{e<f}T_{ef}\) | 189217 | 189269 |

Beim Fokus-\(W\) ist dennoch die **Labeltabelle** verschieden: Plus hat bei \((2,0)\) einen Treffer mehr, bei \((2,2)\) einen weniger. Auch gehen in diesem Beispiel \(W\) und die Transport-Obergröße nicht monoton miteinander; eine Veränderung des einen ist kein Zertifikat über eine Veränderung des anderen. Ausführung: ZIP entpacken, `python3 pruefer.py`, Ausgabe mit `ausgabe.txt` vergleichen.

**Nächster Hebel.** Angrenzende und getrennte Richtungen getrennt behandeln. Für getrennte Richtungen misst man je festem Restwort und je Ankerlabel die zwei **Zweikoordinaten-Kontraste** der jeweiligen schweren Faser. Auf einem Paritätstausch ist ihr Produkt genau der überlebende Term: Beim Paar \(e,f\) zerfällt der alternierende Vierkoordinatensummenanteil in einen Kontrast in den beiden e- und einen in den beiden f-Koordinaten. Dies ist ein konkreter Kandidat für eine zusätzliche Mixed-Moment-Größe, nicht eine neue Randdichte. Eine brauchbare Schätzung muss diese tatsächlichen Rekombinationen im Fenster kontrollieren, oder zeigen, dass der Spielraum des höchsten gemeinsamen Anteils dort klein ist. Keine Aussage zu (St).

**Grenze.** Das dichte Paar hat \(q^{q+1}-2^{q-3}\) Zeilen und liegt nicht im Fenster \(d\le C q^{q-2}\) für festes \(C\) und wachsendes \(q\). Das ausgedünnte Paar ist ein einzelner Kleintest mit expliziter Testschwelle, nicht die Schwelle von Nr. 302. Der Pilot beweist daher weder ein großes \(\eta\) im Fenster noch ein Gegenbeispiel gegen Nabenarmut. Die BSD-Anregung war nur das getrennte Testen gemischter Momente, nicht ein übernommenes zahlentheoretisches Resultat.
