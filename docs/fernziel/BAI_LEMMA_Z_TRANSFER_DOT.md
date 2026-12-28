Außerhalb der Stufen, ungeprüft, kein Status.

# Bai–Rodemich: Übertragung auf Lemma Z
28.12.2026 · Dot

## 0. Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Bai 7.1 nicht direkt anwendbar | hergeleitet | Lemma-Z-Schichten, alle q≥4 |
| Exakte Starrheit einer lokalen Lochschale: ohne unabhängige Transversale genau q−1 global synchronisierte volle Matchings | hergeleitet, bekannter DP-Spezialfall | geradeneinfache blockierende T⊂[q]^q, q≥3 |
| Zahl solcher Ausnahmelöcher ≤ c_T/(q−2) | hergeleitet | dasselbe, ohne Körperstruktur |
| Bei W-Lifts mit d≤q−3 besitzt jedes Loch eine unabhängige Transversale | hergeleitet und nachgerechnet | beliebiger Korang, beliebige Primzahlpotenz |
| Transversale erzwingt weder τ_W=d noch O(d) über allen Körpern | widerlegt anhand bestehender Konstruktionen | q prim bzw. quadratische Primzahlpotenzen |

**Empfehlung:** Nicht als eigenständigen Angriff weiterverfolgen. Die konkrete Lokalisierung liefert eine sehr billige Ausnahmeabschätzung, aber keinen Hebel auf die verbleibenden Primkörperfälle. Ein neuer Ansatz müsste die Auswahl zwischen mehreren Schalen koppeln, nicht bloß die Paarmatchings innerhalb einer Schale.

## 1. Was Bai wirklich voraussetzt
XunDi Bai, *Covering codes of radius n−2 meeting the Rodemich bound*, [Volltext v2, 20 Seiten](https://www.alphaxiv.org/abs/2612.covering-codes-radius-n-2-rodemich-bound.pdf), §§2–4 sowie §7, Theorems 4.1 und 7.1, am 28.12.2026 gelesen; keine vollständige Gegenlese, Lean nicht ausgeführt. Die Problemklasse ist Radius n−2, also mindestens zwei gemeinsame Koordinaten mit einem Codewort. Sie ist nicht Stärke n−2, wo jede fest vorgegebene Auswahl von n−2 Koordinaten abgedeckt sein muss.

Ein n-teiliger Paargraph mit Alphabetteilen der Größe e hat D(v)=max_{j≠i}|N(v)∩V_j| und W_i=∑_{v∈V_i}D(v). G_m(e) ist die kleinste Quadratsumme einer Zerlegung von e in m nichtnegative ganze Teile. Theorem 4.1 nimmt an, dass jede volle Transversale eine Kante enthält und alle W_i≤G_{n−1}(e). Für e≥n−1 erzwingt das eine Zerlegung in n−1 balancierte vollständige multipartite Blöcke. Theorem 7.1 lässt einen zusätzlichen Gewichtspunkt zu, verlangt dann aber e≥4n−5 und liefert die balancierten Gruppen als spannenden Teilgraphen. Der Hebel ist Schalenabschälung am kleinsten D, anschließende Hall/König-Zuordnung und ein Preis für einen Knoten, der keiner eindeutigen Gruppe zugeordnet werden kann. §7 Schritt 3(d) benötigt den Koeffizienten σ−s−2≥2. Bai weist ausdrücklich auf Gegenbeispiele im s=1-Bereich hin. Das neue +1-Stabilitätsresultat ist also keine allgemeine Kleinüberschussregel.

Für ein geradeneinfaches T der Stärke q−2 mit q≥4 ist der globale Paargraph vollständig: jede 2-Projektion ist surjektiv. Damit W_i=q², gegenüber G_{q−1}(q)=q+2; die Gewichtshypothese scheitert drastisch. Eine echte lokale Fassung ist dagegen möglich.

## 2. Schalenlemma (hergeleitet)
Sei T⊂Q^q, |Q|=q, geradeneinfach (Minimalabstand≥2), und x∉T ein Loch. Die i-te Gruppe V_i besteht aus den q−1 Alternativsymbolen a≠x_i. Für i≠j verbinde (i,a) und (j,b) genau dann, wenn das Wort aus x mit diesen zwei Änderungen und sonst unveränderten Koordinaten in T liegt. Zwischen zwei Gruppen liegt ein Matching: zwei Kanten mit gleichem Endpunkt würden zwei T-Wörter mit Abstand 1 ergeben. Eine unabhängige Transversale bedeutet: Man kann alle q Symbole ändern, sodass keine der daraus gebildeten 2-Koordinaten-Änderungen von x in T liegt.

**Satz S.** Es gibt keine solche Transversale genau dann, wenn alle Paarmatchings vollständig sind und sich durch je eine Umbenennung der q−1 Alternativsymbole auf identische Labels bringen lassen.

Beweis. Eine unvollständige Paarabbildung i,j lässt ein Symbol in i ohne Nachbar in j. Wähle dieses zuerst, j zuletzt. Bei der Zwischenwahl können jeweils höchstens q−2 bereits gewählte Symbole eines verbieten. In j schließlich entstehen ebenfalls höchstens q−2 Verbote, weil der erste Knoten keinen Nachbar dort hat. Fertig. Sind alle Paarmatching vollständig, nenne ihre Bijektionen π_ij. Sind sie nicht sämtlich kohärent, gibt es drei verschiedene Indizes i,j,k und a mit π_ik(a)≠π_jk(π_ij(a)). Wähle in i das a, in j das b=π_jk^{-1}(π_ik(a)). Dann b≠π_ij(a), die beiden gewählten Knoten sind also nicht benachbart, verbieten aber in k dasselbe Symbol. Wähle k zuletzt und alle übrigen zuvor gierig. In k sind höchstens q−2 verschiedene Symbole verboten. Bleibt die kohärente Lage: π_ik=π_jk∘π_ij. Umbenennung über einen festen Anker identifiziert alle Matchings; q gewählte Symbole aus q−1 gemeinsamen Labels wiederholen notwendig eines. ∎

Das ist auch Bai 4.1 mit n=q,e=q−1 und W_i≤q−1 (alle Gruppen der Größe 1). Es ist kein neuer Graphensatz, sondern der bekannte kanonische uncolorable DP-cover des vollständigen Graphen. Quelle: Bernshteyn, Kaul, Mudrock, Sharma, *On strongly and robustly critical graphs*, [arXiv 2408.04538](https://arxiv.org/abs/2408.04538), [J. Graph Theory 112(4) (2026) 469–483](https://doi.org/10.1002/jgt.70033), Einleitung (Primärtextausschnitt gelesen). Dort werden vollständige Graphen als robust kritisch bezeichnet. Der obige elementare Beweis braucht weder dieses Literaturresultat noch Bai.

## 3. Schalenpreis (hergeleitet)
Setze Q₀=q^{q−2}, c_T=|T|−Q₀; jede 2-Fläche ist getroffen. Ein x gemäß der Ausnahme in Satz S besitzt in *jeder* 2-Fläche durch x genau q−1 T-Punkte: volle Paarmatchings liefern diese, und kein weiterer Punkt mit nur einer Änderung ist zulässig (er wäre Abstand 1 von einem Matchingpunkt); x ist ein Loch. Wegen Geradeneinfachheit belegen die q−1 Punkte je q−1 verschiedene Werte der beiden freien Koordinaten. Also ist x in dieser Fläche eindeutig der Schnitt der beiden nicht belegten Symbolwerte.

Fixiere nur ein freies Koordinatenpaar i,j. Jede Ausnahme x liegt in einer schweren 2-Fläche mit genau q−1 T-Punkten und damit Überschuss q−2. Dieselbe Fläche kann nicht zwei solche x tragen. Die Gesamtbilanz über alle Flächen dieses Koordinatenpaars ist ∑_F(|T∩F|−1)=c_T, alle Summanden nichtnegativ. Somit

    |{x∉T : Schale hat keine unabhängige Transversale}| ≤ floor(c_T/(q−2)).

Dies spart gegenüber dem Zählen über Flächeninzidenzen einen Faktor q². Der Satz ist feldfrei. Er kontrolliert aber nicht die Matchingzahl M(T) des Abstand-2-Graphen auf T: gezählt werden außergewöhnliche Löcher *außerhalb* T. Es fehlt eine injektive oder geringvielfache Zuordnung von Konflikten zu diesen Löchern, und die folgende Prüfung zeigt, dass eine solche Zuordnung in der direkten Form gar nicht existiert.

## 4. Anwendung auf den konkreten Restfall
Quelle: [LEMMA_Z_ST_STERN_RESTFALL_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LEMMA_Z_ST_STERN_RESTFALL_DOT.md), §3, und [LEMMA_Z_GROSS_PHANTOME.md](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/LEMMA_Z_GROSS_PHANTOME.md), §§1,4, Korollar 4, gelesen. In einem Lift T=Λ^{-1}(W) sind die beiden freien Spaltenvektoren k_i,k_j unabhängig; eine 2-Fläche wird von Λ bijektiv auf eine Nebenklasse von ⟨k_i,k_j⟩ abgebildet. Weil alle q^{r−2} Klassen getroffen sind und |W|=q^{r−2}+d, hat jede Klasse höchstens d+1 Punkte. Insbesondere gibt es bei d≤q−3 keine schwere Fläche mit q−1 Punkten. Also hat jedes Loch eine unabhängige Transversale. Dies gilt auch im offenen Restmodell, aber aus genau demselben Grund in allen bereits bekannten Konstruktionen.

Gegenprobe über Primzahlen: K={(1,t,0):0≤t≤p−2}∪{(0,0,1)}. W₀={(0,t,f(t)): t∈F_p}, mit f(t)=t+h für 0≤t<h und f(t)=t sonst; R={(1,t,t mod h):0≤t<d} für h>0, W=W₀∪R. Bei d=h=0 ist W eine sichere Gerade. Der Restfallbericht leitet τ_W=d+h her; bei p≥3d+1 auch M_W=d+h. B, G, α und M wurden unabhängig geprüft und für jede der p³−|W| Lochtypen (die übrigen Koordinaten sind Translationssymmetrien des Lifts) exakt nach einer Transversale gesucht.

|p|d=h|Lochtypen|volle kohärente Schalen|max. Kanten der Schale|Sättigung C(p,2)(p−1)|τ_W=M_W|max. Flächenbelegung|
|---:|---:|---:|---:|---:|---:|---:|---:|
|5|0|120|0|10|40|0|1|
|5|1|119|0|13|40|2|2|
|7|2|334|0|32|126|4|2|
|11|2|1318|0|92|550|4|2|

Jede Schale hatte eine Transversale. Selbst für Primzahlen impliziert sie also **nicht** τ_W=d. Stärker: Korollar 4 der Phantome liefert für alle q=r², r≥3, bei d=1 die Werte τ_W=M_W=r+1, unbeschränkt in r; doch sämtliche Lochschalen haben auch dort eine Transversale. Daher kann die Schalenrigidität allein keine feldunabhängige schwache Stabilitätsform beweisen. Bei d=0 besteht bereits gar kein Reparaturbedarf; eine einzelne OA-Zeile durch ein anderes Loch x zu ersetzen bricht notwendigerweise eine der Projektionen, die eine geänderte Koordinate enthält, weil der alte einmalige Tupelwert verschwindet. Die Transversale liefert keinen Trade.

Positive Kontrollen: q=3, T alle sechs Wörter mit genau zwei gleichen nichtnull Symbolen und einer Null, c_T=3: nur 000 ist unter den 21 Löchern außergewöhnlich. q=4, additive Paritätsgleichung über F₄, anschließend Nullwort löschen, |T|=63, c_T=47: genau 0000 ist unter 193 Löchern außergewöhnlich. In beiden Fällen wurden Geradeneinfachheit, Deckung und alle Transversalen nachgerechnet. Das zeigt, dass die Ausnahme nicht definitionsbedingt unmöglich ist.

## 5. Was sich ergibt
1. Der übertragbare Baustein ist der Schalenpreis ≤c_T/(q−2), ganz ohne Geometrie und ohne zusätzliche Suche. Er ist als Vorfilter verwendbar, falls später eine Zuordnung von Konflikten zu *mehreren* Schalen entsteht.
2. Die unmittelbare Bai-Route ist ausgeschöpft: das entscheidende Transversalverbot ist im gesamten festen-d-Liftbereich falsch. Die schwache Form bei Primzahlen erfordert zusätzliche gemeinsame geometrische Information über sichere Richtungen/Projektionskerne.
3. Ein sinnvoller neuer Test müsste nicht die unabhängige Transversale allein, sondern Kompatibilität der Transversalen an überlappenden Flächen oder eine echte Reparaturzuordnung erzwingen. Dafür steht noch kein Satz. Nicht als Folgeauftrag priorisieren.

## 6. Reproduktion
Gemeinsames Prüfarchiv beider Piloten: `METHODENTRANSFER_2812_DOT.zip`. `PYTHONSAFEPATH=1 sh run.sh` (Python 3 und Node.js, keine Drittbibliotheken) prüft beide Referenzdateien und endet mit Code 0; voller Lauf ca. 1,0 s. Keine Repo-Änderung.
