# Über Klasse (a) hinaus – Lastteilung bei fehlenden Zeilen und Spalten

**Ergebnis (C, Handbeweis zur Gegenlese).** Für geradeneinfache Arrays im
Fenster `d ≤ C q^{q−2}` muss für jedes feste `0 < c < 1` ein fester Anteil
des Überschusses auf Teilpermutationen mit

`αq ≤ m ≤ q − c√q`

liegen, für ein `α = α(C,c) > 0` und alle hinreichend großen q.
Insbesondere gilt Lemma Z, wenn alle Flächen höchstens `L=o(q)` oder
mindestens `q−c√q` Punkte haben. Beliebige Ausnahmen mit insgesamt
`o(Jd)` Überschuss sind erlaubt. Auch das Maximum L lässt sich durch
ein Mittel ersetzen. §1 gibt die Version mit Geradenwiederholungen.

Der entscheidende Fall ist eine Projektion auf **genau eine** belegte
Gerade. Entweder kann man den Punkt gegen Projektionen auf zwei belegte
Geraden verrechnen, oder die empfangende Fläche ist selbst klein. Damit
bleibt bei beschränkter Geradenbesetzung und `O(√q)` fehlenden Werten
nur das Rechteck der beidseitig fehlenden Werte als möglicher Speicher
fast aller Zusatzpunkte. §4 präzisiert dies auch oberhalb der Schwelle.
Das allgemeine Lemma Z ist offen.

15.12.2026 · R3/R4 · `UEBER-KLASSE-A` · Codex (GPT-6, Projektname Astra) ·
`CA(q^q+d; q,q+2,q)` · Basis `9015f57`.

## 1. Aussage und Abgleich

Wie in [Lemma R und K3′](../THEOREMS.md) trifft die Menge
`S ⊆ [q]^{q+2}` jede Koordinaten-2-Fläche, `B=q^q`, `|S|=B+d`,
`J=binom(q+2,2)`, `R=Σ(m_G−1)=Jd`. Eine Fläche G hat m Punkte und a,b
belegte Geraden der beiden Richtungen. Ihr Wert v summiert über leere
Positionen mit zwei belegten Geraden in G jeweils `2/t(x)`, t zählt alle
belegten Geraden durch x. Es gilt `v ≤ ab−m ≤ min(a,b)(m−1)` und
`Σv ≥ (q−1)B−(q+1)d`, also R positiv. M ist die maximale Geradenbesetzung.

Wähle eine beliebige Familie H von Flächen mit `min(a,b) ≥ q−h`,
`h=o(q)` ganzzahlig und nichtnegativ, und maximaler Geradenbesetzung innerhalb H von `o(q)`.
Alle übrigen Flächen heißen Restflächen. Definiere

`T = max(1, Σ_{G Rest} (a_G+b_G)(m_G−1)/(2R))`.

Für eine belegte Gerade g sei D die Zahl der H-Flächen durch g.
Wie in [MF2](R3_TQ_MITTELFLAECHEN_2_ASTRA.md) sei
`U=max(1, Σ_{G,g} r(G,g)/(4R))`, über Restflächen mit `m_G≥2` und
darin liegende belegte g mit `D_g>0`. Dabei ist r die größte Besetzung
quer zu g in G. Es gilt `1≤U≤M`, da `a+b≤2m≤4(m−1)` für diese G.

**Satz (C).** Jede der folgenden Bedingungen impliziert `Σv=o(qR)`,
damit `η_ε=o(1)` für jedes feste positive ε und `d=ω(q^{q−2})`,
ohne Fensterannahme. γ ist eine feste Zahl in (0,1).

| Fall | Bedingungen |
|---|---|
| I | `TM=o(q)`, `h²M ≤ (1−γ)q` |
| II | `TU=o(q)`, Restflächen mit `m≤L`, `2hL ≤ (1−γ)q` |
| III | Restflächen mit `m≤L=o(q)`, `T²L=o(q²)`, `hL ≤ (1−γ)q` |

Bei `h=0` entfällt in II jede wirksame Beschränkung an m (setze
`L=q²`). In Klasse (a) ist `T≤L`, U wie in Nr. 212. III gibt dort die
Schwelle aus Nr. 208. Die quantitativen d-Schranken aus MF/MF2 bleiben
eigenständige Resultate. In I dürfen einzelne Restflächen jede Größe
bis zur Geradenschranke haben. Für `M=O(1)` und `h≤c√(q/M)`, `c<1`,
genügt `T=o(q)`. Beispiel für die Parameter bei M=1 sind
`L=⌊q^{0,9}⌋`, `h=⌊√q/2⌋`, also `δL=hL/q → ∞`.

**Registerabgleich und Richtungswechsel.** [Korollar Z(a′)](R3_TQ_DUAL_FASTVOLL_ABNAHME_CLAUDE.md)
verlangt `δL≤1/4`, `L²=o(q)`. Fables freier Block zeigt, weshalb das
Zählen über belegte Schnitte allein ab `δL≈1` scheitern kann. Daher die
Aufteilung nach null, einer und zwei belegten Geraden. Anstelle der
Würfeldichotomie W2 aus Korollar Z(a) genügt eine frei gesetzte Schwelle
für die Zahl großer Querschnitte. Das erlaubt beliebige Restflächen.
Satz A/A′ setzen andere Schranken an Naben bzw. Würfel. Verwendet werden
die Zählideen aus [MF](R3_TQ_MITTELFLAECHEN_ASTRA.md) und MF2 mit den
[Korrekturen zu MF](R3_TQ_GEGENLESE_MF_OPUS.md) und
[MF2](R3_TQ_GEGENLESE_MF2_OPUS.md), keine Anwendung ihrer Sätze außerhalb
von (a). Nr. 209 ist im bisherigen Z-Bereich enthalten, Nr. 213 betrifft
eine volle Ausgangsfläche. Satz L schließt (R) aus, Satz F charakterisiert
das geradeneinfache Fenster über Mittelwerte. Hier wird die Verteilung
der Flächengrößen innerhalb dieses Fensters eingeschränkt.

## 2. Die Kosten der Querschnitte (C)

Für `F∈H` summiere nur über belegte Geraden in F,

`P(F)=Σ_{g} Σ_{G Rest durch g} (m_G−1)/D_g`.

Dann `Σ_H P ≤ 2TR` durch Umordnung. Auch `Σ_{Rest} v ≤ TR`.
Es genügt also, für jedes feste `0<ε<1` den Überschussanteil der
ε-wertvollen F in H gegen null zu drücken. Solche F erfüllen
`εq(m_F−1) ≤ v(F) ≤ q²`, also für große q
`q/2 ≤ m_F−1 ≤ q/ε`. Es reicht, ihre Anzahl als `o(R/q)` zu zeigen.

Fixiere `ρ=ε/16`. Eine der q Außenrichtungen c heißt dicht für F, wenn
in ihrem Würfel in mindestens einer der beiden Querorientierungen
mindestens `(1−ρ)q` Flächen in H liegen. Dann sind mindestens
`(1−ρ)q(q−h)` der c-Geraden belegt. Bei k dichten Richtungen folgt

`v(F) ≤ 2q²/(k+2) + (ρ+h/q)q²`.

Denn an einer leeren Gitterposition mit τ belegten dichten Richtungen
gilt `2/t ≤ 2/(2+τ) ≤ 1−τ/(k+2)`. Summiere wie in
[Lemma K′](claude/R3_TQ_FAST_VOLL_FABLE.md#12-lemma-k):
pro Richtung fehlen höchstens `(ρ+h/q)q²` Positionen.
Damit ist `k=O_ε(1)` für wertvolle F.

Zähle für **alle** Geraden g in F mit e die H-Querflächen durch g
in nicht dichten Richtungen, `E=Σe`. Für belegte g gilt
`D_g ≤ 1+k+e_g`. Sei F frei in i,j und eine gezählte Querfläche F′
frei in i,c. Von den q Werten von i streiche

- höchstens h ohne F-Punkt und höchstens h ohne F′-Punkt,
- höchstens `|S∩F∩F′|=o(q)` mit Punkt auf der Schnittgeraden,
- weniger als `(1−ρ)q` mit H-Fläche in j,c.

Es bleiben mindestens `ρq/2` Werte. Jeder liefert einen Zusatzpunkt
auf einer Restfläche durch eine belegte j-Gerade in F. Verschiedene F′
für dieselbe Restfläche haben verschiedene feste j-Werte. Die Beiträge
passen in `m_G−1`, auch wenn die Schnittgerade von F und F′ leer ist.
Bei vertauschten i,j wechselt die empfangende Orientierung. Cauchy über
die verbleibenden Geraden je F′ liefert

`P(F) ≥ E(ρq/2)² / (q(1+k)+E)`.

Wähle `T≪A≪q`, hier und im Folgenden bedeutet ≪ einen Quotienten
gegen null. Für wertvolle F mit `E≥A` ist somit `P(F) ≥ Ω_ε(Aq)`
und ihre Anzahl `O_ε(TR/(Aq))=o(R/q)`. Die Wahl von A wird unten
weiter eingeschränkt. Betrachte nur noch die übrigen wertvollen F in H,
Familie V. Jedes hat mindestens `q−k−E=q−o(q)` freie Richtungen c
(keine H-Querfläche). In jeder liegen mindestens `q−1` Punkte außerhalb
von F, weil jede andere Parallelschicht getroffen wird.

## 3. Freie Richtungen (C)

Alle Zählungen beziehen sich auf Tripel (F,c,y) mit `F∈V`, c frei,
y ein Punkt von S im Würfel außerhalb F. Projiziere y längs c auf F.
Seien `N_0,N_1,N_2` die Anzahlen nach der Zahl belegter Geraden in F
durch die Projektion. Das sind keine globalen Gittertypen.

**Zwei Geraden.** Ordne y der Geraden g mit kleinerem e zu, bei Gleichheit
beliebig. Für n so zugeordnete Punkte bei festem F,g,c und
`G=g+L_c` (Aufspannen) gilt wie bei MF2

`n ≤ m_G−1`,   `n e_g ≤ r(G,g)(E−e_g)`.

Die anderen Geraden g′ unterscheiden die Positionen auf g und haben je
`e_{g′}≥e_g`. Über jeder Position liegen höchstens r Punkte. Daher

`n ≤ ((1+k)(m_G−1)+r(G,g)A)/D_g`.

Bei festem G,g ist c bestimmt und es kommen höchstens D verschiedene F
vor. Somit `N_2=O_ε((T+AU)R)`. In I und II wähle `T≪A≪q/U`,
in I sogar `A≪q/M`. Dann `N_2=o(qR)`. In II haben höchstens
`2hL` Punkte je F,c mindestens eine unbelegte Gerade, da jede solche
Gerade eine Restfläche aufspannt. Damit `N_2 ≥ |V|(q−o(q))(γq−1)`,
wie benötigt.

**Eine Gerade, Fall I.** Für eine belegte g und freies c zähle n Punkte
mit nur g belegt und b Punkte mit beiden Geraden belegt, jeweils über g,
vor der Zuordnung. Es gilt `Σ b=2N_2`. Die Gruppen mit `n≤b` kosten
zusammen höchstens `2N_2`. Sonst gilt

`n≤hM`,   `m_G=|S∩g|+n+b ≤ (2h+1)M`.

Denn die andere Gerade muss zu einem der h fehlenden Werte gehören.
Für h=0 ist nichts zu zeigen. Sonst wähle `Z=√A`. Die verbleibenden Gruppen mit `n>b`
und `e_g≤Z` kosten zusammen höchstens

`O_ε((1+Z) hM R)`.

Tatsächlich ist `n≤m_G−1`, pro G gibt es höchstens `2m_G≤6hM`
belegte g, je g höchstens `1+k+Z` beteiligte F (benutze die Schranke
eines beteiligten F für D). Für `e_g>Z` gibt es pro F höchstens
`A/Z` Geraden, also höchstens `qAhM/Z` Punkte pro F. Wegen
`|V|≤2R/q` ist insgesamt

`N_1 ≤ 2N_2 + O_ε((1+√A)hM R) = o(qR)`,

da `h²M=O(q)` und `AM=o(q)`. Über den höchstens h² Positionen mit
zwei unbelegten Geraden liegen je F,c höchstens `h²M` Punkte. Also
`N_1+N_2 ≥ |V|(q−o(q))(γq−1)`. Das beweist I.

**Fall III.** Wähle `T≪A≪min(q,q²/(TL))` und
`AL/q≪Z≪q/T`. Betrachte nur die i-Geraden. Höchstens h sind leer,
höchstens `A/Z` haben `e_g>Z`. Auf ihre Querschnitte entfallen je F,c
höchstens `(h+A/Z)L≤(1−γ)q+o(q)` Punkte. Die übrigen liefern
`Ω_γ(q²)` je F über belegte Geraden mit `D_g=O_ε(1+Z)`.
Daher `|V|q²=O_{ε,γ}((1+Z)TR)=o(qR)` nach dem P-Konto.

Damit ist in allen Fällen `|V|=o(R/q)`. Nicht wertvolle Flächen tragen
zusammen höchstens `εqR` bei. Lasse ε gegen null gehen und benutze K3′
aus §1. Das beweist den Satz.

## 4. Was echte Arrays im Fenster erfüllen müssen (C)

**Verteilung.** Fixiere C, eine konstante Geradenschranke M und
`0<c<1`. Nimm alle Flächen mit `min(a,b)≥q−h` in H,
`h=⌊c√(q/M)⌋`. Dann gilt im Fenster `T=Ω_{C,M,c}(q)`, denn sonst
gäbe es eine Folge mit `T=o(q)`, im Widerspruch zu I. Also existieren
`α,β>0` nur von C,M,c abhängig, so dass mindestens `βR` Überschuss auf
Restflächen mit `m≥αq` liegt. In der Tat ist `(a+b)/2 ≤ min(q,m)`,
so dass bei Anteil p dieser Flächen `T≤1+αq+pq`. Dort ist
`min(a,b)≥m/M`, aber mindestens eine Richtung lässt mehr als h Werte
aus. Für M=1 gilt `a=b=m`. Das ergibt die Eingangsbehauptung.
Für die dortige Klassenfolgerung bei ganzzahliger Rundung nehme man
gegebenenfalls ein etwas größeres c unter 1.

**Konzentration.** Lässt man in I nur `h²M=O(q)` zu, bei weiterhin
`TM=o(q)`, so bleibt `N_1+N_2=o(qR)` richtig. Im Fenster ist für
hinreichend kleines festes ε aber `|V|=Ω_C(R/q)` nach K3′, da
`qR=O_C(qB)`, die ausgeschlossenen wertvollen H-Flächen nur `o(qR)`
Wert tragen und jede Fläche höchstens q². Folglich gilt für alle bis auf
`o(|V|q)` Paare F,c mit F in V und c außen zugleich

- c ist frei,
- alle bis auf `o(q)` Parallelschichten außerhalb F haben **sämtliche**
  Treffer über dem Rechteck der in beiden Richtungen fehlenden Werte.

Denn jede abweichende Schicht kostet mindestens ein Tripel in
`N_1+N_2`. Markov mit der Quadratwurzel des mittleren Anteils solcher
Schichten genügt. Die nicht freien Paare sind bereits `o(|V|q)`.
Insbesondere muss für diese typischen Paare das Produkt der beiden
tatsächlichen Fehlzahlen mindestens `(q−o(q))/M` sein.

**Lokale Grenze (C).** Variante von [Fables freiem Block §1.5](claude/R3_TQ_FAST_VOLL_FABLE.md)
mit M=1. Für `q=s²+1`, `s≥3`, nimm in F bei Außenkoordinaten null
die Diagonale `(a,a)` für `s≤a<q`. In jeder Außenrichtung c ergänze
in den übrigen Schichten je genau einen Punkt

`(t mod s, ⌊t/s⌋, t+1)`,   `0≤t<s²`   (Koordinaten i,j,c).

Die q Würfel schneiden sich nur in F. Jede Querfläche hat einen oder s
Punkte, jede c-Gerade höchstens einen wegen der bijektiven Aufzählung
des Rechtecks. Auch die i- und j-Geraden sind einfach. Alle Flächen der
Würfel sind getroffen, die Querschnitte an belegten Geraden sind
Singletons, `P(F)=0` für H nur aus F, und `v(F)=(q−s)(q−s−1)`, da
über dem belegten Gitter keine Zusatzpunkte liegen. Damit ist die
Kapazität `h²M=q−1` gleichzeitig in allen Richtungen erreichbar.
Der Aufbau enthält keine Anforderung an Flächen mit zwei freien
Außenrichtungen. Er ist kein Gegenbeispiel zu Z.

**Lochschnitt.** [Nachträge 49–54](R3_TQ_ABNAHME_2_CLAUDE.md)
trennen Nr. 202/203 (Spaltenwechsel und Nabenpreis) von 204–206
(Marken, Färbung und zulässige verborgene Farbe). 204/205 stehen im
Nachtrag, nicht als B-Zeilen im Register. Die lineare Kernmasse aus
Nr. 211 (C) gibt weder die Verteilung aus diesem Abschnitt noch
Schichttreffer. Präzise braucht §3 für die Schlusszählung in I nur,
dass über V und freie c im Mittel mindestens `h²M+Ω(q)` Außenpunkte
pro Paar da sind. Dann bleiben nach Abzug der Rechtecke noch
`Ω(|V|q²)` Tripel. Diese lokale Implikation braucht keine Einzelgarantie
je Schicht. Die globale Wertbilanz K3′ bleibt an echte Arrays gebunden.

## 5. Messung vor dem Beweis

[check.py](../../scripts/fernziel/ueber_klasse_a/check.py) prüft
das P-Konto, D, die Kosten der Querpaarungen einschließlich der Kapazität
je empfangender Fläche, die Zuordnung mit kleinerem e und die Aufteilung
aus §3. Dicht bedeutet im Test mindestens q/2 in einer Querorientierung.
Die Schranke für die Zahl nutzbarer Gegenschnitte kann im Kleinfall
nichtpositiv sein. Geprüft wird die Zählung, keine asymptotische Konstante.

| q | h | Anzahl H | ΣP / Budget (unverkürzt) | N₀ / N₁ / N₂ über alle H | davon N₂ mit gewähltem e > 0 |
|---|---|---|---|---|---|
| 4 | 1 | 240 | 528 / 792 | 0 / 0 / 0 | 0 |
| 7 | 2 | 25 | 653 / 1800 | 1 / 18 / 297 | 0 |
| 11 | 2 | 59 | 1938 / 6872 | 1 / 19 / 1732 | 0 |
| 17 | 2 | 140 | 5128 / 24140 | 1 / 18 / 8117 | 0 |
| 11 (Parabel) | 2 | 20 | 5913 / 10740 | 36 / 557 / 2755 | 0 |
| 11 (MF2) | 0 | 29 | 8513 / 12272 | 0 / 0 / 3915 | 34 |

Die Bestandsmenge aus `nachopt464` wurde im vollen Raum geprüft.
Da sie keine freie Richtung liefert, folgen Quotiententests
`S=Λ⁻¹(W)` über Primkörpern. W enthält in z=0 die Achsen und Teile
der beiden Diagonalen gemäß Skript. Die Achsen treffen jede affine
Gerade der Ebene, die Spalten haben letzte Koordinate 1. Somit trifft
jede Fläche W im Bild. Bei q=17 kommen 1,2,3,4,9,15,17 Punkte vor.
Der letzte Test ist MF2 four-0, weil die ersten fünf Tests die Wahl
zwischen zwei positiven e nicht fordern. Rang 3 und paarweise
Unabhängigkeit werden geprüft. Wie in MF2 §4 haben Geraden und Flächen
unter Translation um den Kern gleiche Orbitgröße, da kein Kernvektor
mit Trägergröße 1 oder 2 existiert. Bei abhängigen Tripeln sind alle
Querschnitte einer H-Fläche selbst in H (gleiches affines Bild, hier
alle Bildgeraden in Spaltenrichtungen treffen z=0 nur einmal).
Die letzten drei Ausgabezeilen prüfen das Rechteck für s=3,4,8 an
einem repräsentativen Würfel je Größe.

`python3 -I scripts/fernziel/ueber_klasse_a/check.py`

SHA-256 der Standardausgabe (LF)
`4f9dd863361fad5919cf12915f16a4a202fa60372a55cad5e2d797544709302d`.
Python 3.12.14, Standardbibliothek, Seed 42 nur bei four-0, Xeon Platinum
8573C, 1 Thread. Vollständiger Kontrolllauf 6,19 s, Reproduktion 5,77 s
(bytegleich), zusammen 11,96 s. Kein Suchbudget, keine CA-Kandidatensuche,
Durchsatz und Bestwert entfallen.

## 6. Offene Punkte

| Frage | Belegart | Fehlender Schritt |
|---|---|---|
| Satz I–III und Fensterfolgerungen | C | Gegenlese, insbesondere Einfachzählung in §2 und Summation von N₁ |
| Geradeneinfach, lineare Teilpermutationen mit mindestens etwa √q Lücken | lokal C, global offen | Die Rechtecke über verschiedene F koppeln |
| Flächen mit großem T oder großer Geradenbesetzung | offen | Den Restbeitrag und die Konzentration auf langen Geraden begrenzen |
| Lochschnitt | Skizze | Mittlere Zahl von Außenpunkten und eine Wertbilanz für Kerne sichern, Nabenzweig ausschließen |
| Kleine Fälle | Messung | Keine Aussage zur Existenz einer Folge im Fenster |
