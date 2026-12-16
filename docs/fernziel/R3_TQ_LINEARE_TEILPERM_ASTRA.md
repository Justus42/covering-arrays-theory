# Lineare Teilpermutationen – Konkurrenz auf der Außengeraden

**Ergebnis (C, Handbeweis zur Gegenlese).** In Nr. 216 kann der Faktor
vor √q **größer als 1** sein. Für festes C > 0 genügt jedes feste c > 1 mit

`C < 2 + 2c²/(c²−1)²`.

Dann gibt es α, β > 0, so dass für alle hinreichend großen q jedes
geradeneinfache Array im Fenster `d ≤ C q^{q−2}` mindestens βJd Überschuss
auf Flächen mit `αq ≤ m < q−c√q` trägt. Zum Beispiel geht bei C = 4
jedes c zwischen 1 und dem goldenen Schnitt. Bei fester oberer Schranke
M für die Geradenbesetzung gilt dieselbe Aussage mit `m ≥ αq` und
`min(a,b) < q−c√(q/M)`. Lemma Z bleibt offen. Der Gewinn betrifft
den Faktor, nicht den Exponenten.

16.12.2026 · R3/R4 · `TQ-LINEARE-TEILPERM` · Codex (GPT-6, Astra) ·
`CA(q^q+d; q,q+2,q)` · Basis `8294cfb`.

## 1. Ausgangspunkt und Richtungswechsel

[Register](../THEOREMS.md), [Abnahme 2](R3_TQ_ABNAHME_2_CLAUDE.md)
Nachträge 53–56, 61. MF und MF2 (208/209, 212/213) verteilen Lasten
über Geraden in der Ausgangsfläche. Nach [215–217](R3_TQ_UEBER_KLASSE_A_ASTRA.md)
und [Gegenlese §§2–5, K1–K8](R3_TQ_GEGENLESE_UEBER_A_OPUS.md)
reicht dies bei h²M ≥ q−1 lokal nicht mehr. Die q Würfel durch eine
einzelne Fläche können die Rechtecke gleichzeitig ausfüllen.
Darum fixieren wir **die belegte Außengerade durch den Zusatzpunkt**
und zählen, für welche Richtungspaare sie als Speicher dienen kann.
Dafür müssen beide Querschnitte klein sein. Umgekehrt erfordert ein
oft genutztes Rechteck viele belegte Richtungen am selben Ort.
Das verbindet verschiedene Würfel. Die Schranke aus 226 betrifft
addierte lineare Ungleichungen in den dortigen Schnittstatistiken.

Satz L setzt (R) voraus. Satz F und B* kontrollieren globale Typmittel.
Hier brauchen wir den Typ an Positionen mit **zwei leeren** Geraden
der Ausgangsfläche, also außerhalb ihres belegten Gitters. Nr. 202/203
zählen Naben je Spalte bzw. belasten Zeilen. Die Marken und Färbungen
204/205 (Nachtrag 49), 206 und 211 geben keine Deckung aller
Parallelschichten eines Kerns. Die folgende Rechnung gilt für echte Arrays.

## 2. Reduktion und Auswahl (C)

Notation aus 215–217. S ist eine Menge, jede Koordinaten-2-Fläche
getroffen, `B=q^q, J=binom(q+2,2), R=Jd=Σ(m−1)`. Eine Fläche hat m
Punkte und a,b belegte Geraden je Richtung. Setze
`h=⌊c√(q/M)⌋`, H alle Flächen mit `min(a,b) ≥ q−h`,
`T=max(1, Σ_{F∉H}(a+b)(m−1)/(2R))`.

Wir zeigen entlang jeder Fensterfolge mit **T=o(q)** die notwendige
Bedingung `C ≥ 2 + 2c²/(c²−1)²`. Das genügt, denn bei strikter
Verletzung folgt durch Teilfolgenwahl T ≥ δq für ein festes δ > 0.
Für den Überschussanteil p außerhalb H mit m ≥ αq ist
`T ≤ 1 + (α+p)q`. Wähle etwa α = β = δ/3. Die Rundung gibt wegen
Ganzzahligkeit die strikte obere Grenze.

Fixiere kleines ε > 0. Wir benutzen aus §§2–4 von 215–217 die Familie V
der ε-wertvollen F in H mit `E_F < A=o(q)`, `T=o(A)`. Schreibe
`w=|V|q/R`. Es gelten

* `2/C−ε−o(1) ≤ w ≤ 1+o(1)`. Nach K3′ und Lemma R ist
  `Σv ≥ (q−1)B−(q+1)d ≥ (2/C−o(1))qR`. Außerhalb V gehen höchstens
  `(ε+o(1))qR` verloren, je F bleibt höchstens q². Oben genügt m ≥ q−h.
* Für jede der 2q Geraden l in F zählt D(l) alle H-Flächen durch l.
  `D(l) ≤ 1+O_ε(1)+e_F(l)`, `Σ_l e_F(l)=E_F<A`, auch für leere l.
  Dies folgt aus der Schranke für die Zahl dichter Richtungen.
* Jede F hat q−o(q) freie Außenrichtungen k. In ihrem 3-Würfel gibt
  es mindestens q−1 Außenpunkte y (S-Punkte außerhalb F). Die Projektion
  x längs k liegt bis auf **insgesamt** o(qR) Tripel (F,k,y) im
  Rechteck der fehlenden Werte, da `N₁+N₂=o(qR)`. Hier wird nur der
  Teil von Satz I vor dem Kapazitätsschluss benutzt, mit M fest.

Wir behalten nur Rechtecktripel. Drei weitere Streichungen kosten o(qR).

1. Verwirf (F,k), wenn der Würfel eine weitere zu F parallele H-Fläche
   enthält. Diese hat mindestens q−h verschiedene Werte der ersten
   freien Koordinate, davon höchstens h im Rechteck. Das kostet
   mindestens q−2h Ausnahmen pro Paar. Es entfallen o(R) Paare mit
   jeweils höchstens Mh² Rechtecktripeln.
2. Sei i,j das freie Paar von F. Verlange für beide Geraden l durch x
   in F die Schranke `D(l) ≤ Z=o(√q)`. Das geht gleichmäßig, denn
   über die höchstens 2h leeren Geraden ist die Summe der D höchstens
   `O_ε(h)+A=o(q)`. Wähle etwa `Z=√(h+A)`. Pro F entfallen o(√q)
   Geraden mit je höchstens qhM Tripeln.
3. Verlange für beide Querschnitte durch x in Richtungen ik bzw. jk
   die Größe `m ≤ s=2Mh`. Pro solchem Schnitt liegen höchstens Mh
   Punkte über dem Rechteck, und keiner auf der leeren Schnittgeraden
   mit F. Bei Überschreitung gibt es mehr Außenpunkte außerhalb des
   Rechtecks als darin. Für festes F,k zählt jeder Außenpunkt höchstens
   zweimal als Gegenposten.

Die Zahl N der verbliebenen Tripel erfüllt also
`N ≥ |V|q²−o(qR)=(w−o(1))qR` und `N=O(qR)`.

## 3. Zwei Zählungen auf derselben Geraden (C)

Für eine belegte k-Gerade g schreibe u(g) für ihre Besetzung und r(g)
für die Zahl der Richtungen i ≠ k mit mehr als s Punkten in der von
g und i aufgespannten Fläche. Gruppiere die Tripel nach der k-Geraden
g durch y. Jedes Richtungspaar i,j bestimmt zusammen mit g den Würfel.
Wegen Streichung 1 ist F darin eindeutig, damit auch x. Je Paar bleiben
höchstens u(g) Möglichkeiten für y. Streichung 3 ergibt

`N_g ≤ u(g) binom(q+1−r(g),2).`                                    (1)

Sei t(x) die Zahl belegter Richtungen durch x. Für ein festes g und
x darauf bilden die möglichen Paare einen einfachen Graphen auf q+1
Richtungen. Sein Grad bei i ist höchstens Z, denn alle betreffenden
H-Flächen enthalten dieselbe i-Gerade durch x (Streichung 2).
Also gibt es pro (g,x) höchstens `M(q+1)Z/2=o(q^{3/2})` Tripel.

Für leere x auf belegten g, auch außerhalb der Tripel, gilt

`Σ_{g,x} (t(x)−1−r(g))_+ ≤ 2 Σ_{m≤s}(ab−m) ≤ 2sR.`                (2)

Jede neben g belegte Richtung, die r nicht zählt, gibt eine leere
Gitterposition in einer kleinen Fläche, mit Wahl einer der beiden
Geraden als g. Benutze `ab−m ≤ m(m−1)`. Multipliziert mit der
maximalen Tripelzahl pro (g,x) kostet (2) nur o(q²R). Im gleichverteilten
Tripelmittel folgt `E[r] ≥ E[t]−o(q)`.

Andererseits gilt `Σ_Tripel 1/t(x) ≤ |V|h²M`. Für festes F,x kommen
höchstens t(x) Richtungen k und je höchstens M Punkte y in Frage.
Daher liefert das harmonische Mittel

`E[r]/q ≥ N/(q|V|h²M)−o(1) ≥ 1/c²−o(1).`                          (3)

Die Gewichtung u ist wichtig. Exakt gilt
`Σ_g u(g)r(g) = 2Σ_{m>s} m ≤ (2+o(1))R`.
Für festes kleines λ > 0 bleibt sogar

`Σ_{r≥λq} u(g)r(g) ≤ (2−2w+o(1))R.`                              (4)

Denn die V-Flächen steuern insgesamt mindestens 2(q−h)|V| bei, aber
auf Geraden mit r ≥ λq nur o(R). Dort ist die Anzahl der V-Flächen
durch g gleichmäßig o(q) nach der D-Schranke in §2, sobald eine solche
Fläche existiert. Die Summe der u dieser Geraden ist O(R/(λq)).
Damit ist der Abzug unabhängig von einer möglichen Überlappung der
V-Flächen gerechtfertigt.

Setze Q=q+1 und im Tripelmittel `z=r/Q` für r ≥ λq, sonst z=0.
Die Funktion `f(z)=z/(1−z)²` ist wachsend und konvex auf [0,1).
Für Tripel ist r ≤ Q−2. Aus (1), (4) und Jensen folgt

`N f(E[z]) ≤ Σ_g N_g f(z_g) ≤ (Q/2) Σ_{r≥λq} u(g)r(g) ≤ (1−w+o(1))qR.`

Dabei summiert man nur über g mit N_g > 0. Nach (3) ist
`E[z] ≥ 1/c²−λ−o(1)`. Erst q gegen unendlich, dann λ und ε gegen null
liefert `(2/C)(1+f(1/c²)) ≤ 1`. Das ist die behauptete Schranke.

## 4. Reichweite und offene Punkte

| Frage | Belegart | Stand |
|---|---|---|
| Faktor c > 1, beschränktes M | C | Gegenlese insbesondere zu (2), dem Grad Z und Abzug (4) ausstehend |
| Größere Lücken | offen | Für h/√q → ∞ verschwindet die Untergrenze in (3). Schon vorher kostet (2) mit s von Ordnung h möglicherweise zu viel. |
| Weitere globale Aussage | Skizze | Unter denselben Voraussetzungen wie §2 würde für jedes feste λ > 0 bereits `Σ_{r≥λq} N_g=o(qR)` alle festen c ausschließen, wegen (3). Es genügt, dass auf diesen Geraden im u-gewichteten Mittel o(q²) Richtungspaare tatsächlich vorkommen, sofern die Summe der u von Ordnung R/q ist. Bei kleinerer Summe genügt (1). |
| Allgemeines Fenster, Satz F | offen | Bei T von Ordnung q fehlen die freien Richtungen und die Kontrolle von N₁+N₂. Auch der Ausschluss jedes festen c ließe lineare Fehlzahlen zu. |
| Lochschnitt | offen | Für eine Übertragung fehlen die q−1 Schichttreffer und eine Entsprechung der V-Auswahl. Nr. 211 allein gibt beides nicht. |

## 5. Messung vor dem Beweis

[check.py](../../scripts/fernziel/lineare_teilperm/check.py) prüft
(1), die Gradschranke mit tatsächlichem D, die gewichtete r-Summe und
die Schranke (2) für die auftretenden (g,x). Es verwendet alle H-Flächen
mit eindeutiger paralleler H-Schicht und kleiner Quergröße, ohne
Wertfilter oder Freiheitsausschluss. Die Testschwelle s ist frei.
Die Rechnung prüft endliche Zählungen, keine Grenzwerte.

| Test | q | h, s | Tripel | davon t > 1+r | Σur |
|---|---|---|---:|---:|---:|
| Bestand CA328 | 4 | 1, 3 | 108 | 0 | 2244 |
| Bestand CA328 | 4 | 2, 3 | 1164 | 0 | 2244 |
| Achsen, zwei Seeds | 3 bzw. 5 | q−2, 2 | 0 | 0 | 216, 270 bzw. 25000, 50000 |
| Vereinigung mit Verschiebung | 3 | 1, 3 | 0 | 0 | 1440 |
| Block aus 217, ein Würfel | 5, 10, 17 | √(q−1), ebenso | 4, 9, 16 | 0 | 6, 14, 26 |
| Stern | 7, 11 | 2, 2 | 12 | 12 | 60, 108 |
| Stern mit Doppelgerade | 7, 11 | 2, 3 | 18 | 18 | 60, 108 |

Achsen wie in 215, Spalten (a,b,1) mit verschiedenen Paaren über dem
Primkörper, Seeds 0 und 1. Die Vereinigung verschiebt um den Einsvektor.
Die Vollraumtests prüfen die Zahl getroffener Flächen. Block und Stern
sind lokale Daten. Im Stern durch den Ursprung liegen sechs Diagonalen
in den ersten vier Richtungen, die letzten zwei Achsen sind belegt.
Hier versagt die punktweise Abkürzung t ≤ 1+r. Die Doppelgerade prüft
die Multiplizität in (1). Vorläufe mit engerem Würfelfilter dienten der
Entwicklung, Zeiten unten für das fertige Skript.

`python3 -I scripts/fernziel/lineare_teilperm/check.py`

Standardausgabe SHA-256 (LF)
`bea9816e23f9dd3cdaa966afd134cde80e75d3386aac061fab97c993af537831`.
Python 3.12.14, Standardbibliothek, Xeon Platinum 8573C, 1 Thread.
Erstlauf 8,568 s, Repro 6,844 und 6,108 s, gesamt 21,520 s, bytegleich.
Kein Suchbudget, keine Kandidatensuche, Durchsatz und Bestwert entfallen.
