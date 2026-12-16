# Große Lücken – wie viele Teilpermutationen passen in vier Koordinaten?

**Ergebnis (C, Handbeweis zur Gegenlese).** Für echte Arrays, auch bei
Geradenwiederholungen, gilt die folgende Schranke. Ein Block besteht aus
den q² parallelen ij-Flächen in einem Viererwürfel mit freien Koordinaten
i,j,k,l. Die Wahl des inneren Paars ij gehört zum Block. Mit V₄ als
Summe ihrer Werte v gilt über alle Blöcke

`Σ (V₄ − q²(q−1))₊ ≤ 2(q−1)(q+2) Jd.`                              (1)

Im Fenster liegt damit für fast alle nach v gezogenen Flächen und
fast alle äußeren Paare kl der Blockwert unter `(1+δ)q²(q−1)` für jedes
feste δ > 0. Insbesondere können dort nur O(q) parallele Flächen mit
Wert Ω(q²) liegen. Die Aussage braucht weder eine Lückenschranke noch
T=o(q).

**Modell (C).** Bei `q=p³` und `p²−1` Lücken lassen sich alle q
Außenwürfel je Ausgangsfläche mit sehr vielen gemeinsam genutzten
Zusatzpunkten organisieren. Je belegter Außengeraden sind bereits
Θ(q²) Richtungspaare möglich. Auch wenn man sämtliche durch die
Zusatzpunkte allein verursachten Flächenüberschüsse bezahlt, reichen in
der unten definierten Relaxation O(q) Einheiten pro Ausgangsfläche.
Der Preis steigt, sobald man auch die Parallelverschiebungen der
Ausgangsflächen in den übrigen Koordinaten festlegt. **Eine dichte
Realisierung genau dieses Modells in echten Fensterarrays schließt (1)
aus** (§5). Die offene Frage ist, ob sich die Paare ebenso oft teilen
lassen, wenn die Ausgangsflächen dünn verteilt bleiben.

Kein Gegenbeispiel zu Lemma Z und kein allgemeiner Ausschluss großer
Lücken. Das Modell trennt die gemeinsame Benutzung der Außengeraden von
der Verträglichkeit der Flächen in vier Koordinaten.

16.12.2026 · R3/R4 · `TQ-GROSSE-LUECKEN` · Codex (GPT-6, Astra) ·
`CA(q^q+d; q,q+2,q)` · Basis `8e530fa`.

## 1. Was im Fenster knapp ist (C)

[Register 215–217, 226, K3′ und Lemma R](../THEOREMS.md),
[Nachtrag 62, Nr. 229–230](R3_TQ_ABNAHME_2_CLAUDE.md),
[Außengeraden §§3–4](R3_TQ_LINEARE_TEILPERM_ASTRA.md).
Für h ≫ √q liefert die frühere harmonische Abschätzung nur noch einen
Term der Ordnung q/h² für den normierten Typ. Zudem ist die
Rechteck-Konzentration aus 217 bedingt. Deshalb prüfen wir die
Verträglichkeit paralleler Schichten direkt. Die Statistik in (1)
verwendet den globalen Typ t und fasst mehrere Dreischnitte zusammen.
Sie gehört nicht zur Klasse addierter lokaler Ungleichungen aus 226.

Sei S eine Menge, jede Koordinaten-2-Fläche getroffen, B=q^q,
`J=binom(q+2,2)`, `R=Jd=Σ_F(m_F−1)`. Für jede leere Position x
zählt t(x) die belegten Geraden durch x. Für jedes Paar davon erhält
die aufgespannte Fläche F den Wert 2/t(x). Die Summe in F ist v(F).

**Verteilung auf Zeilen.** Wähle auf jeder belegten Geraden eine
Vertreterzeile y aus S. Gib bei jedem gezählten Paar je 1/t(x) an
die beiden Vertreter. Schreibe w(F,y) für die Gutschrift. Dann

* `Σ_y w(F,y)=v(F)` und `w(F,y) ≤ q−1`. Es kommen nur die beiden
  Geraden durch y in F vor, mit je höchstens q−1 leeren Positionen
  und je höchstens 1/2 pro Position.
* `Σ_F w(F,y) ≤ (q+2)(q−1)`. An einer Position auf einer Geraden
  durch y gibt es t−1 Partner mit zusammen (t−1)/t ≤ 1.

Fixiere einen Block. Eine Zeile y darin hat eine eindeutige ij-Fläche
und eine eindeutige kl-Fläche. Ist letztere ein Singleton, so gibt es
für das betreffende Wertepaar (y_i,y_j) keine weitere Zeile im Block.
Alle solchen Zeilen tragen also zusammen höchstens q²(q−1) bei.
Den Rest summiere über die Blöcke. Für festes y und äußeres Paar kl
kostet die Summe über alle dazu disjunkten ij höchstens (q+2)(q−1).
Global gibt es höchstens `Σ_{m≥2}m ≤ 2R` Inzidenzen (y,kl) mit
Nichtsingleton. Dies beweist (1), auch für jede Teilfamilie der
ij-Flächen mit denselben Gewichten.

**Folgen.** Ziehe F proportional zu v und kl gleichverteilt unter den
äußeren Paaren. Die Gesamtmasse ist `binom(q,2) Σv`. Nach K3′ ist
`Σv ≥ (q−1)B−(q+1)d = Ω_C(qR)` im Fenster. In Blöcken über der
Schwelle (1+δ)q²(q−1) ist V₄ höchstens (1+1/δ) mal der positive
Teil aus (1). Ihre Wahrscheinlichkeit ist also O_C((1+1/δ)/q).
Für festes η > 0 seien große Werte durch v ≥ ηq² definiert. Außerhalb
dieser Ausnahmeblöcke sind es höchstens (1+δ)(q−1)/η solche Flächen.
Für kleine feste η tragen die großen Werte einen festen Anteil der
Gesamtmasse im Fenster. Denn bei M=1 gilt v ≤ m(m−1), allgemein
v ≤ min(q,m)(m−1). Für m ≤ √η q summiere die letzte Schranke, für
m > √η q und v < ηq² benutze v/(m−1) ≤ 2√η q. Damit kosten die
kleinen Werte höchstens 2√η qR für große q. Bei M=1 sind die großen
Werte insbesondere Teilpermutationen linearer Größe. Die Aussage
erzwingt für sie allein keine untere Schranke an die Lückenzahl.

## 2. Ein gemeinsamer Vorrat an Zusatzpunkten (C, Modell)

Wir geben zuerst einen echten Punktsatz in q+2 Koordinaten an. Er muss
nur die später ausgewählten Würfel bedienen. Danach definieren wir
genau, welche seiner Inzidenzen wir beim Zusammensetzen behalten.

Sei p eine Primzahl ≥ 3, q=p³, h=p², L der Körper mit h Elementen.
Wähle p Außenrichtungen K. Die übrigen `n=q+2−p` Richtungen
heißen hier D. In D benutze zunächst nur h Symbole aus dem Alphabet,
identifiziert mit L. Ordne jeder D-Richtung i eine Steigung a_i aus
L ohne Null zu, möglichst gleichmäßig. Für §4 kann man die Steigungen
auf allen q+2 Richtungen vorab zyklisch vergeben und auf D einschränken.
Dann kommt jede Steigung höchstens p+O(1) Mal vor.

Die K-Symbole sind Elemente der additiven Gruppe
`U=L × F_p ⊂ L²`. Der Vorrat Y besteht aus allen Zeilen mit

`Σ_{i∈D} (x_i,a_i x_i) = Σ_{k∈K} x_k.`                            (2)

Sämtliche Geraden sind einfach, weil jede einzelne Abbildung injektiv
ist. Für i,j verschiedener Steigung lässt sich bei festem Rest jede
rechte Seite eindeutig nach x_i,x_j auflösen. Setze
`P=h^{n−2} q^{p−1}`. Dann ist |Y|=qP.

Für jedes ungeordnete Paar i,j verschiedener Steigung wähle eine Farbe
b_ij in U, an jeder Richtung paarweise verschieden. Nummeriere D von
0 bis n−1 und übersetze die Summe der beiden Nummern modulo q durch
eine feste Bijektion nach U. Ein **Platz** für eine Ausgangsfläche ist
eine ij-Fläche mit den übrigen D-Werten in L und K-Summe b_ij.
Es gibt P Plätze je solchem Paar. Jeder hat genau einen Y-Punkt.
Ergänze dort eine Diagonale auf den q−h übrigen Symbolen beider Achsen.
Damit wird m=q−h+1. Man kann sogar alle Diagonalen eines Vorrats
geradeneinfach einsetzen. Verschiebe die zweite Komponente zyklisch
modulo q−h um die Summe der Nummern der übrigen D-Werte (0 bis h−1).
Eine einzelne Änderung in D ändert die Verschiebung, da h ≤ q−h.
Eine einzelne Änderung in K ändert die vorgeschriebene Summe.
Verschiedene Paare haben verschiedene zweielementige Träger der
Symbole außerhalb L, also Abstand mindestens zwei voneinander.
Zu Y beträgt der Abstand ebenfalls mindestens zwei.

**Würfel.** Zu einem Platz und k in K liefert Y genau q Punkte im
ijk-Würfel, einen je k-Schicht. Jede i- und jede j-Schicht in L
enthält p Punkte. Bei festem i etwa ist die zweite Komponente der
linken Seite von (2) für variables j bijektiv auf L und muss in F_p
liegen. Jede i- oder j-Schicht außerhalb L enthält nach Ergänzung
genau einen Punkt. Die einzige ergänzte Diagonale im Würfel ist die
des Platzes, denn ihr Träger müsste ij sein und die K-Summe legt den
k-Wert fest. So sind alle 2-Flächen im Würfel getroffen.
Von den q−1 Außenpunkten liegen genau 2(p−1) außerhalb des Rechtecks
der in F fehlenden Werte. Dies sind die beiden durch den Y-Punkt
ausgezeichneten Reihen, ohne diesen Punkt.

**Gemeinsame Geraden.** Für eine belegte k-Gerade des Vorrats und jedes
Paar ij verschiedener Steigung gibt es genau einen zugehörigen Platz
im Würfel. Nur bei Übereinstimmung der K-Summe des Y-Punkts mit b_ij
ist er kein Außenpunkt. Das kostet höchstens n/2 Paare. Für eine
der beiden ausgezeichneten Reihen müsste die Änderung der K-Summe
in der Geraden `{(z,a_i z): z∈L}` bzw. ihrem Gegenstück für j liegen.
Pro i gibt es dafür höchstens p Farben in U, also insgesamt höchstens
np betroffene Paare. Damit verbleiben Θ(q²) echte Rechteckbeiträge
je g bei Verwendung aller Plätze.

Im Vorrat gilt für die Schwelle 2h auf g genau r=p−1. Die anderen
K-Richtungen geben q Punkte, D-Richtungen nur p. An der Projektion
eines Außenpunkts auf den Platz sind alle p K-Geraden belegt.
Für D kann die von null verschiedene Differenz in (2) höchstens
eine Steigung treffen, also kommen höchstens p+O(1) weitere Richtungen
hinzu. Das ist die Skala q²/h²=p aus Nr. 229. Diese Typzählung gilt
im Vorrat, nicht als Typvorgabe für die spätere Verklebung.

## 3. Abrechnung auch außerhalb der ausgewählten Würfel (C, Modell)

Wir bezahlen für Y **alle** Flächen mit m≥2 nach m−1, auch solche,
die kein ausgewählter Würfel benutzt. Leere Flächen in diesem Teilsystem
geben keinen Rabatt. Sei A die Zahl gleichsteiler D-Paare und
E=binom(n,2)−A. Dann A=O(qp), E~q²/2. Die Lasten geteilt durch P sind

| freie Richtungen | m durch einen Y-Punkt | Überschuss / P |
|---|---:|---:|
| D und K | p | np h(p−1) |
| beide K | q | binom(p,2)(q−1) |
| D, gleiche Steigung | h | A q(h−1)/h |
| D, verschiedene Steigungen | 1 | 0 |

Jede Zeile folgt aus (2) durch Fixieren aller anderen Koordinaten und
Multiplizieren von qP mit (m−1)/m je Orientierung. Zusammen kostet
ein Vorrat O(pEP). Seine EP Plätze haben jeweils p Außenrichtungen.
Die Normierung ist entscheidend, weil jede Ausgangsfläche am Ende
q/p solche Gruppen braucht.

## 4. Globale Relaxation und ihre Grenze (C, Modell)

Wir behalten innerhalb jedes Vorrats die Y-Punkte mit allen ihren
Flächen, die ausgewählten Plätze und die Würfel daraus für k∈K.
Zwischen Vorräten identifizieren wir nur die Ausgangsfläche mit ihren
q² Positionen, einschließlich des ausgezeichneten Y-Punkts. Dazu sind
je Platz eigene Symbolpermutationen der beiden Achsen zulässig. Sie
bringen die Teilpermutation samt ausgezeichnetem Punkt auf Normalform.
Die Identifikationen sind Inzidenzdaten. Wir verlangen keinen
einheitlichen Koordinatenwechsel für verschiedene Plätze und nehmen
keinen transitiven Quotienten aller Punkte. Insbesondere wird keine
weitere Fläche aus Punkten verschiedener Würfel gebildet.

**Gleichzeitige Belegung.** Verwende die vorab vergebenen Steigungen.
Für jedes verschiedensteile Paar plane `L₀=⌊B/q³⌋` Ausgangsflächen,
insgesamt `N~B/(2q)`. Zerlege für jede unabhängig die q übrigen
Richtungen zufällig gleichverteilt in p-Mengen. Für ein zulässiges
Paar ij und eine disjunkte p-Menge K hat die Zahl der Anfragen
Erwartung `μ=L₀(q/p)/binom(q+2−2,p)` und Varianz höchstens μ.
Es gibt höchstens `J binom(q+2,p)` Tests. Da μ dieses Produkt
asymptotisch dominiert, gibt es nach Tschebyscheff und Vereinigungs-
schranke eine Wahl mit überall höchstens 2μ Anfragen.

Stelle für jedes K genau `⌈2μ/P⌉` Vorräte bereit. Weise die Anfragen
je Paar injektiv den Plätzen zu. Das geht unabhängig für jedes Paar,
da jeder Vorrat je zulässigem Paar P Plätze hat. Hier ist μ/P → ∞,
denn `log_q P=(2/3+o(1))q` und `log_q μ=(1+o(1))q`.
Die Gesamtzahl bereitgestellter Plätze ist daher
`(2+o(1))Nq/p` durch Summation über disjunkte Paare und K.
Somit kosten die Vorräte nach §3 zusammen O(qN), und die einmal je
Ausgangsfläche bezahlten Diagonalen weitere (q−h)N.
Alle ausgewählten Würfel sind damit abgerechnet. Die Diagonale
erhöht den Überschuss nur in der Ausgangsfläche, ihre beiden Arten
von Querflächen sind Singletons in diesen Würfeln. Mehrfach benutzte
Y-Punkte werden innerhalb eines Vorrats nur einmal gezählt.

**Bedeutung.** Das ergibt O(B) Gesamtlast bei Θ(qB) Wert in den
Ausgangsflächen. Denn nach dem Zusammenfügen der q Würfel an einer
Fläche haben die (q−h)(q−h−1) Positionen neben der Diagonale auf
den äußeren Symbolen Typ genau zwei. Alle Außenpunkte liegen in L²
in den jeweiligen lokalen Koordinaten. Auch die Last je gemeinsamer
Außengeraden ist im Mittel Θ(q²) an Rechtecktripeln, da eine konstante
Quote der Plätze benutzt wird und die Zahl der belegten K-Geraden pro
Vorrat pqP beträgt. Dies trifft die Größenordnungen von R und K3′ im
Fenster. Es ist keine Lösung aller Bilanzgleichungen. Die nicht
geforderten 2-Flächen müssen weder getroffen sein noch werden die durch
Diagonalen außerhalb der ausgewählten Würfel entstehenden Kollisionen
bezahlt. Gerade diese Auslassung ist in §5 nachweislich wesentlich.

## 5. Woran eine Einbettung scheitert (C)

Verlange jetzt, dass jeder Vorrat mit seinen verwendeten Plätzen in
**einem** Koordinatensystem des echten Arrays liegt (je Vorrat sind
Koordinaten- und Symbolpermutationen erlaubt). Die N Ausgangsflächen
seien verschieden und jede trete wie geplant in q/p Vorräten auf.
Verlange nur für einen festen positiven Anteil Wert ≥ ηq², η > 0
fest. Schon das ist im Fenster unmöglich.

Fixiere einen Vorrat, ein Paar ij und ein äußeres Paar kl in D.
Die Plätze gruppieren sich in P/h² Blöcke mit je h² Möglichkeiten,
da die Bedingung an die K-Summe von k,l unabhängig ist. In Blöcken
mit V₄ ≤ 2q²(q−1) können höchstens 2q/η der Plätze den genannten
Wert haben. Über alle Vorräte und äußeren D-Paare kosten diese
Vorkommen höchstens

`O(N(q/p) q² · q/(ηh²)) = o(N(q/p) q²).`

Die übrigen liegen in Blöcken über der Schwelle. Nach §1 ist deren
gesamte Wertmasse O(q²R), also gibt es O(R/η) Paare (F,kl) mit
v(F) ≥ ηq² darin. Jedes erscheint höchstens q/p Mal. Das gibt
`O((q/p)R/η)=o(N(q/p)q²)` im Fenster. Beide Teile reichen nicht,
denn jede der angenommenen Flächen liefert in jedem ihrer q/p
Vorräte binom(n−2,2) äußere D-Paare. Das Argument erlaubt sogar
beliebige Änderungen der Diagonalen und der Zusatzpunkte, solange
die Lage der Plätze und die Wertannahme erhalten bleiben.

**Ansatz für die nächste Runde (Skizze).** Betrachte zu festem ij die
q-stelligen Wörter der übrigen Koordinaten, die Flächen mit v ≥ ηq²
adressieren. Für jedes äußere kl ist die Faser nach Löschen von k,l
in der wertgewichteten Sicht fast immer nur O(q) groß. Das Modell
braucht h² ≫ q, weil seine Farbe b_ij nicht von den übrigen D-Werten
abhängt. Ein konkreter Ausweg wäre eine von diesen Werten abhängige
Farbe. In jedem h×h-Schnitt müsste sie für die benutzten Plätze
typischerweise mindestens von der Größenordnung h²/q verschiedene
Werte annehmen, falls dort eine konstante Dichte beibehalten wird
und die Fasern O(q) bleiben. Zugleich müssen die Platzfarben an
gemeinsamen Geraden verträglich bleiben. Zu prüfen ist, ob solche
dünnen Fasern hohe Nutzung derselben Außengeraden erlauben. Die
bloße obere Schranke an die Zahl der Richtungspaare je Gerade
aus Nr. 229 erkennt diese Abhängigkeit nicht.

## 6. Offene Punkte

| Frage | Belegart | Fehlender Schritt |
|---|---|---|
| (1) und §5 | C | Gegenlese der Zeilengewichte und der Vielfachheiten über mehrere Vorräte |
| Modell §§2–4 | C für die Relaxation | Einheitliche Koordinaten innerhalb der Verklebung, alle übrigen Flächen und ihre Kosten |
| Allgemeine große Lücken | offen | Aus vielen gemeinsam benutzten Außengeraden dichte Parallelfamilien ableiten oder dünne Familien konstruieren |
| Wert und Überschuss | offen | Nr. 216/229 liefern Überschuss auf Teilpermutationen mit Lücken. Deren eigener Anteil am Wert folgt daraus nicht. |
| M > 1 | C nur für (1) und dessen Folgerungen | Ein entsprechendes Modell mit Wiederholungen wurde nicht untersucht. |

## 7. Kleine Fälle (Messung)

[check.py](../../scripts/fernziel/grosse_luecken/check.py) rechnet
in F_p[i] mit i²=−1 für p ≡ 3 mod 4. Bei p=3 alle verschiedenen
Steigungspaare, sonst zwei je p, jeweils Rest null und zwei Farben.
Geprüft sind Bijektivität, Geradeneinfachheit und alle Schichtgrößen
der Testwürfel. Die Lasten der Tabelle sind aus den Formeln mit
zyklischer Steigungsvergabe innerhalb D berechnet. Die letzte Spalte
ist die Summe geteilt durch pE. Die zufällige Zuordnung aus §4 wird
nur im Existenzbeweis verwendet.

| p | q | h | E | D,K / P | K,K / P | gleiche Steigung / P | normiert |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 9 | 295 | 1404 | 78 | 720 | 2,488136 |
| 7 | 343 | 49 | 55931 | 695604 | 7182 | 343392 | 2,672114 |
| 11 | 1331 | 121 | 866559 | 17595820 | 73150 | 8741040 | 2,770625 |
| 19 | 6859 | 361 | 23341463 | 844727004 | 1172718 | 421330320 | 2,857418 |

[weights.py](../../scripts/fernziel/grosse_luecken/weights.py)
prüft im vollen Raum jede Zeilenlast, die Singleton-Schranke je Block
und die gesamte Restlast vor der Abschätzung durch (1). Gewichte
sind mit kgV(1,…,q+2) multipliziert. Daten sind der Bestand CA328,
die Achsenkonstruktion über F₃ aus dem Skript und ihre Vereinigung
mit der Verschiebung um den Einsvektor.

| q | Zeilen | M | R | Faktor | max. Zeilenlast | Restlast / Schranke |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 328 | 3 | 1080 | 60 | 630 | 121536 / 2332800 |
| 3 | 45 | 1 | 180 | 60 | 390 | 39960 / 216000 |
| 3 | 90 | 2 | 630 | 60 | 356 | 76140 / 756000 |

Reproduktion im Repo, SHA-256 der gemeinsamen Standardausgabe (LF)

```sh
(python3 -I scripts/fernziel/grosse_luecken/check.py && python3 -I scripts/fernziel/grosse_luecken/weights.py) | sha256sum
```

`dcf1b2769be4d04e261f08b1ad6e6a17ff33df4581aa7879a26469b735a7fb38`.
Python 3.12.14, Standardbibliothek, kein Seed, Xeon Platinum 8573C,
ein Thread. Fertige Skripte 0,566 s, Repro 0,480 und 0,514 s, gesamt
1,560 s. Vorläufe zur Entwicklung separat. Keine CA-Suche, kein
Suchbudget, Durchsatz und Bestwert entfallen.
