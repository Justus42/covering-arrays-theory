Außerhalb der Stufen, ungeprüft, kein Status.

# Fehlertoleranter Bruen-Schritt für Zwei-Anker-Schichten

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Prosabeweis, noch nicht unabhängig gegengelesen. Anschluss an chatgpt-ca-nebenklassen-austausch-bruen.md. Keine Repo-Änderung.

| Aussage | Belegart | Grenze |
|---|---|---|
| Fehlende affine Richtungsgeraden lassen sich aus einem Zeilenfehlerbudget η mit höchstens (2+ln(q(q+1)))η/F Syndrompunkten gemeinsam nachdecken. | hergeleitet | F ist die Größe einer vollständigen Nebenklasse; die ursprüngliche CA-Deckung bleibt Voraussetzung. |
| Bei fester Zahl r≥2 von Steuerkoordinaten ist τ=O_r(√q(c+h+η log q)), wobei h fehlende Modellzeilen und η tatsächliche Zeilen außerhalb des Modells zählt. | hergeleitet mit Bruen | Die Nähe zu einem Nebenklassenmodell wird vorausgesetzt, nicht bewiesen. |
| Für r=1 und (c+h+L_qη)/F<√q−1 gilt τ≤2(c+h)+L_qη. | hergeleitet | Nur im angegebenen Fenster. |
| Eine Schicht mit τ≥εqc kann für festes r keine Annäherung mit h=o(√q c) und η=o(√q c/log q) besitzen. | hergeleitet | Für r=1 gilt die Folgerung im ursprünglichen Fenster c=O(F), alternativ kann man eine zweite Datenkoordinate zur Steuerkoordinate machen. |

## Modell und Maße

S ist ein Covering Array der Stärke q−2 auf q alten Spalten über F_q mit q^(q−2)+c Zeilen (die beiden äußeren Anker sind schon fixiert). Schreibe seine Spalten als r Steuerwerte a und n=q−r Datenwerte x, wobei n≥2 und r<√q. Wähle eine Prüfmatrix H∈F_q^(2×n) mit paarweise unabhängigen Spaltenrichtungen. Ein **Modell** M ist eine beliebige Vereinigung ganzer Blöcke {(a,x):Hx=s} der Größe F=q^(n−2). Anders als zuvor wird **keine Deckung durch M** verlangt. Schreibe
\[
 h=|M\setminus S|,\qquad \eta=|S\setminus M|,\qquad L_q=2+\ln(q(q+1)).
\]
Bei Zeilenmultimengen werden Differenzen mit Multiplizität gezählt. τ ist die Mindestzahl tatsächlicher Zeilenlöschungen bis zum Mindestabstand 3.

## 1. Gewichtetes Ergänzen in einem Steuerstreifen

Fixiere r−1 Steuerwerte und variiere den verbleibenden Steuerwert. Mit Indizes s für diesen Streifen: |S_s|=qF+c_s, c_s≥0, da jedes Steuerwort in S mindestens F Zeilen hat. Der Modellstreifen hat
\[
 q+(c_s+h_s-\eta_s)/F
\]
Blöcke. Seine auftretenden Syndrome bilden eine affine Punktmenge U_s. Eine Gerade parallel zu einer geprüften Spaltenrichtung h_j, die U_s nicht trifft, entspricht einem kompletten Satz von F geforderten Restprojektionen: Nach Weglassen von j und der beweglichen Steuerkoordinate ist die Abbildung der übrigen n−1 Datenkoordinaten auf F_q²/⟨h_j⟩ surjektiv und jede Faser hat F Elemente. Alle diese Projektionen müssen in S durch Zeilen **außerhalb** von M belegt werden. Eine Zeile liefert dabei nur eine Projektion für diese Orientierung.

Gewichte jeden Syndrompunkt mit der Zahl tatsächlicher Außenzeilen dieses Syndroms im Streifen, geteilt durch F. Die Gesamtmasse ist δ_s=η_s/F. Jede fehlende geprüfte Gerade hat Masse mindestens 1. Hat es überhaupt fehlende Geraden, gilt δ_s≥1. Es gibt höchstens q(q+1) affine Geraden. Man kann sie mit höchstens b_s≤L_q δ_s ausgewählten Punkten treffen: Ziehe unabhängig nach der normierten Gewichtsverteilung. Bei m fehlenden Geraden ist nach k=⌈δ_s ln m⌉+1 Ziehungen die erwartete Zahl ungetroffener Geraden höchstens m exp(−k/δ_s)<1. Die gewählten Punkte dienen nur der Geometrie, es werden **keine** Zeilen zum CA hinzugefügt. Ist m=0, setze b_s=0. Äquivalent kann man gierig jeweils den Punkt nehmen, der am meisten noch fehlende Geraden trifft.

Füge diese Punkte und die r+1 Fernpunkte der ungetesteten Richtungen hinzu. Nach [Bruens Blockierungsungleichung](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/partial-spreads-and-replaceable-nets/52A3802B5E2B5420E92F8E446BE5460F) enthält die ergänzte Menge eine ganze projektive Gerade, falls
\[
 E_s=(c_s+h_s+L_q\eta_s)/F<\sqrt q-r=:\Delta.
\]
Diese Gerade ist nicht die Ferngerade und hat ungetestete Richtung: In einer getesteten Richtung wäre neben der vollen affinen Gerade je ein weiterer Punkt auf q−1 parallelen Geraden nötig. So viele Punkte bleiben unter der angegebenen Schranke nicht übrig. Mindestens q−b_s verschiedene Punkte auf der gefundenen affinen Geraden stammen bereits aus U_s.

## 2. Zusammenführen der Streifen für r≥2

Streiche zuerst aus S die η Außenzeilen. In jeder der r Steuerrichtungen bereinige alle Streifen. Bei E_s<Δ streiche die Modellblöcke abseits der gefundenen Gerade, höchstens c_s+h_s+b_sF tatsächliche Zeilen. Bei E_s≥Δ streiche den ganzen Streifen; es gibt pro Steuerrichtung höchstens (c+h+L_qη)/(FΔ) solche Streifen. Deren Kosten sind höchstens qF je Streifen plus der jeweilige c_s. Insgesamt kostet die Bereinigung pro Steuerrichtung höchstens (1+q/Δ)(c+h+L_qη).

Jetzt streiche bis auf einen Block je Steuerwort. Anfangs konnten höchstens η/F Steuerwörter ohne Modellblock bleiben: jedes solche Wort benötigt in S mindestens F Außenzeilen. Der Überschuss an Modellblöcken über die Zahl besetzter Steuerwörter ist daher höchstens (c+h)/F.

Für jedes Paar von Steuerkoordinaten vergleiche außerdem Syndrome in den zugehörigen Steuerebenen. Das Weglassen beider Koordinaten verlangt für jedes feste übrige Steuerwort und jedes Syndrom alle F Datenwörter des entsprechenden Blocks in der Projektion. Eine fehlende Kombination im Modell benötigt F verschiedene Außenzeilen, also fehlen pro Paar höchstens η/F Kombinationen. Wiederholte Kombinationen in M zählen deshalb höchstens (c+h)/F. Streiche sie je Paar bis auf einen Block. Frühere Löschungen können die Zahl der zu streichenden Wiederholungen nicht erhöhen.

Die verbleibende Teilmenge hat Abstand ≥3: Bei gleichen Steuerwerten liegt sie in einer Klasse; bei einem Unterschied in den Steuerwerten liegen zwei verschiedene Syndrome auf einer ungetesteten Geraden und brauchen mindestens zwei Datenunterschiede. Bei zwei Steuerunterschieden haben die Zeilen verschiedene Syndrome und damit mindestens einen Datenunterschied. Bei mehr Steuerunterschieden ist nichts zu prüfen. Dies gibt
\[
 \tau\le\eta+r(1+q/\Delta)(c+h+L_q\eta)
       +(1+\binom r2)(c+h).
\]
Für festes r ergibt sich die Tabellenangabe. Insbesondere widerlegt η,h=O(c) die lokale Hoffnung auf τ≥εqc innerhalb dieser Modellumgebung für jedes feste ε>0 und q→∞.

## 3. Eine Steuerkoordinate

Unter (c+h+L_qη)/F<√q−1 ergibt der einzige Streifen eine Gerade. Wähle eine Modellblock-Vorkommnis pro auf ihr vorhandenem Syndrom; das sind mindestens q−b_s. Die Zahl der verlorenen zusätzlichen Steuerwerte beim Herausnehmen von Mehrfachvorkommnissen ist höchstens die Gesamtzahl wiederholter Steuerwerte im Modell, also höchstens (c+h)/F. Daher lassen sich mindestens q−b_s−(c+h)/F Blöcke mit paarweise verschiedenen Steuerwerten und Syndromen behalten. Unter Berücksichtigung der höchstens h fehlenden Zeilen darin folgt τ≤2(c+h)+b_sF≤2(c+h)+L_qη. Für eine Schwelle ohne diese Fensterbedingung kann der Satz für r=2 benutzt werden: man verschiebt eine Datenkoordinate in den Steuerteil, womit die gleichen Modellzeilen in kleinere ganze Nebenklassen zerfallen. Für q→∞ ist die neue Prüfmatrix nach Entfernen einer Spalte weiterhin vom Rang 2.

## Offen

Der Ansatz beseitigt das Problem, dieselbe Außenzeile über bis zu q Projektionsrichtungen immer neu zu buchen; der Faktor dafür ist hier logarithmisch. Er erzeugt aber nicht den gemeinsamen Prüfraum. Der nächste Engpass ist ein inverser Test: erzwingen häufige Konflikte eine **gemeinsame** Prüfmatrix mit kleinem h und η, oder existieren Schichten, die zu *jeder* solchen Matrix jenseits der beiden Schwellen liegen? Kein allgemeiner Ausschluss und kein Lemma Z.

