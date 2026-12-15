# R3/R4 – Was eine Bruen-Schranke für T ausschließen müsste

15.12.2026 · BRUEN-ASTRA · Basis `main@fc44e63`. **Z-T bleibt offen.**

**Ergebnis (C, eigene Beweise ohne Gegenlese).** Wenn das Minimum höchstens b Überschuss hat, liegt selbst unter inklusionsminimalen Überdeckungen das Minimum von s mit einer vollen Fläche höchstens `O(q³)` über dem unbeschränkten Minimum (§1). Auf der Skala `b/q²` kostet das Erzwingen von `u_max = q` also asymptotisch nichts. Für den Mittelwert scheitern **beide** vorgeschlagenen Hilfsaussagen P1 und P2 aus [Opus §5](R3_TQ_KONZENTRATION_OPUS.md), sogar gleichzeitig bei `s=o(b)` ohne Translationssymmetrie (§2–3). Dabei kann `ū/q → 1` gelten. Die Beispiele für diese letzte Aussage enthalten entbehrliche Punkte. Für P1 und P2 ohne Dichtebedingung gibt es auch inklusionsminimale Gegenbeispiele (§4).

| Offener Punkt | Was übrig bleibt |
|---|---|
| Z-T, Nr. 57/178/185–186 | Kein Beispiel mit beschränktem σ. Keine obere Schranke für ū im Fenster bewiesen. |
| Bruen für **kleinste** T | §1 erlaubt Mehrkosten. Es könnte unter den Minimierern stets einen mit kleinem Maximum geben. |
| P1/P2 und ū bei Inklusionsminimalität **und** s=o(b) | §2 fügt Punkte hinzu. §4 hat s/b → 1. Keine der beiden Rechnungen entscheidet diese Kombination. |
| Quantitative Schranken | Eine Schranke, die erst bei σ viel kleiner als q^(3/2) greift, ist durch die unbedingten Beispiele in §3 nicht widerlegt. |

**Notation und Abgleich.** Wie [Global §3](claude/R3_TQ_GLOBAL_FABLE.md) und [Lemma U](R3_TQ_KONZENTRATION_OPUS.md#1-die-frage-ist-z-t-selbst) seien `n=q+1`, `b=q^(q−1)`, `N=binom(n,2)`, `T⊆L`, `s=|T|−b`, `σ=sq²/b`. Jede Vorgabe von n−1 Stellen hat genau eine Ergänzung in L. Eine Fläche vom Typ ij lässt i,j frei. T trifft jede Fläche, `u_F=|T∩F|`. Pro Typ summieren sich `u_F−1` zu s. Das Mittel ū gewichtet u mit diesem Überschuss. [Register](../THEOREMS.md) Nr. 120, 178, 185–187 (B) geben insbesondere `ū ≥ 2q/σ − 2/(q(q−1))`. Das erzwingt im Fenster einen positiven Anteil auf schweren Flächen, für großes C keine Mehrheit. Nr. 60–98, insbesondere 61, 71, 96 und 191 (B), schließen für lineare Quotienten c ≤ 6 das Fenster bereits aus. Nr. 98 ist eine Skizze. Hier wird keine Rangschranke beansprucht. §§1–2 brauchen keine Linearität.

## 1. Eine volle Fläche in einer inklusionsminimalen Überdeckung (C)

Für q ≥ 5 und **jede vorgegebene** Fläche F gibt es ausgehend von T eine inklusionsminimale Überdeckung U mit
`F ⊆ U` und `|U| ≤ |T| + q + N q(q−1)`.
Darf man F wählen, verbessert sich der letzte Summand auf
`N(q−1)(1+s/b)`.

**Beweis.** Sei F vom Typ 01. Ordne den q Punkten x von F verschiedene Paare t(x) aus den übrigen q−1 Indizes zu, möglich wegen `binom(q−1,2) ≥ q`. Reserviere als private Fläche die t(x)-Fläche durch x. Verbiete ihre übrigen q−1 Punkte. Die Vereinigung D der Verbote hat Größe q(q−1).

Für verschiedene x,y unterscheiden sich verbotene Punkte aus den beiden Gruppen auf 0 und 1 und zusätzlich auf der symmetrischen Differenz der Paare. Denn ein anderer Punkt einer lateinischen Fläche ändert beide freien Einträge. Keine Fläche trifft zwei Gruppen. Folglich enthält D keine ganze Fläche. Starte mit `(T ∖ D) ∪ F` und repariere jede noch leere Fläche durch einen Punkt außerhalb D. Es gibt höchstens `N |T ∩ D|` Reparaturen, da jede Lücke einen entfernten Treffer hatte. Streiche entbehrliche Punkte bis zur Inklusionsminimalität. Alle x bleiben wegen ihrer privaten Flächen erhalten.

Für die Verbesserung wähle F gleichverteilt unter den Flächen vom Typ 01 und die Injektion gleichverteilt. Ein gleichverteilter Punkt von F ist uniform in L. Sein zugeordnetes Paar ist unabhängig davon uniform. Ein zufälliger anderer Punkt der zugehörigen Fläche ist wieder uniform in L (regulärer Übergang je Typ). Daher ist `E|T ∩ D| = q(q−1)|T|/|L| = (q−1)(1+s/b)`. Eine Wahl erreicht höchstens dieses Mittel. ∎

**Folge (C).** Starte mit einem Minimum in L. Für s ≤ b gilt der angekündigte Abstand `O(q³)`. Im hypothetischen Fenster ändert sich σ um höchstens `O(q⁵/b)=o(1)`. Schon „für jedes feste C hat im Fenster für große q jedes inklusionsminimale T mindestens einen fehlenden Punkt auf jeder Fläche“ ist somit äquivalent zu Z-T (Fensterkonstante bei Bedarf um 1 erhöhen). Dies widerlegt keine reine Fensterbehauptung.

## 2. Schichten mit hohem Mittel und vielen partnerlosen Flächen (C)

Fixiere `h=⌊εq⌋`, 0 < ε < 1, und q so groß, dass h ≥ 2. Schwer heißt u > h. Wie in Opus §5 sei H_t der schwere Überschuss eines Typs t, Λ_t der übrige. Für benachbarte Typen t,v (eine gemeinsame Stelle) zählt K_{t,v} den schweren Überschuss von t, für den es im selben 3-Flach eine schwere v-Fläche gibt. Alle folgenden Größen beziehen sich auf die **erweiterte** Menge U. Setze

- `M = max_v Σ_{t∼v}(H_t−K_{t,v})/(2Λ_v)` (0/0 als 0, vgl. Lemma V),
- `p = Σ_{t∼v}K_{t,v}/(2(q−1)Σ_t H_t)` über geordnete Paare, also Opus' Nachbaranteil.

P1 verlangt M=o(q), P2 verlangt p ≤ 1−δ für ein festes δ>0.

**Satz.** Wähle 1 ≤ m ≤ q² und setze `a=mb/q²`, `η=qs/(b(h−1))`. Es gibt m Vorgaben der ersten drei Einträge, deren gesamte Schichten A in L für `U=T∪A` gleichzeitig liefern

```
s(U) ≤ s+a
M ≥ (q−3)(1−η)(1−1/q) a / (2(s+a))
φ_h ≥ R,     ū/q ≥ R,     p ≥ R (q−3)/(q−1)
R = binom(q−2,2)/N · (1−1/q) a/(s+a).
```

**Beweis.** Jede Vorgabe hat b/q² Punkte. Jeder der q−2 freien Indizes liegt außerhalb 0,1,2. Für jeden internen Typ (beide Indizes frei) enthält A genau a/q ganze Flächen. Diese liefern je Typ `(1−1/q)a` schweren Überschuss, unabhängig von Überschneidungen mit T. Jede hat für sämtliche 2(q−3) internen Nachbartypen Partner durch ihre eigenen Punkte. Division durch höchstens N(s+a) Gesamtüberschuss bzw. dessen 2(q−1)-Faches gibt die drei Schranken mit R.

Für M fixiere v=03. Jede v-Fläche gewinnt höchstens **einen** Punkt, falls bei festen Stellen 1,2 höchstens ein Wert von Stelle 0 gewählt wird.

Für j=4,…,q markiere jeden 03j-Flach, in dem **vorher** eine v-Fläche mindestens h Treffer hat. Es gibt höchstens s/(h−1) solche Flachs unter b/q, weil jede der betreffenden v-Flächen mindestens h−1 Überschuss kostet. Sie enthalten zusammen höchstens den Anteil η von L. Werte für jedes Tripel den Anteil markierter Paare (x,j) unter den Punkten seiner Schicht aus. Der Mittelwert über alle Tripel ist höchstens η. Nimm je Wertepaar an 1,2 das günstigste Tripel und davon die m günstigsten. Ihr Mittel ist weiter höchstens η, und die Bedingung für v gilt.

In jedem unmarkierten Flach bleibt v leicht. Die enthaltenen vollen 3j-Flächen aus A haben daher keinen v-Partner. Summiert über j liefern sie mindestens `(q−3)(1−η)(1−1/q)a` im Zähler für v, weil die Markierung auf jeder solchen Fläche konstant ist. Mit Λ_v ≤ s+a folgt die Behauptung (bei η ≥ 1 trivial). ∎

**Folgen (C).** Bei s=o(b) ist η=o(1). Mit m=⌈σ⌉ hat man a ≥ s, also M ≥ (1/4−o(1))q. Ein hypothetisches Gegenbeispiel mit σ ≤ C liefert somit eines mit σ(U) ≤ 2C+1 und linearer Vielfachheit. P1 für jedes feste Fenster ist bereits äquivalent zu Z-T. Für p und ū gibt m=⌈Kσ⌉ bei festem K>0 mindestens K/(1+K)−o(1) nach Normierung von ū durch q. Hier wächst die Fensterkonstante mit K. Das widerlegt keinen von C abhängigen Abstand zu 1 innerhalb eines einzelnen Fensters.

**Warum P1 und P2 zugleich scheitern können (C).** M nimmt das Maximum über v. Die wenigen Typen mit Stelle 0 können hohe Vielfachheit haben, obwohl fast alle Nachbarpaare intern sind. Die vollen Flächen eines einzigen internen Typs machen bei großem q nur einen kleinen Teil des Gesamtüberschusses aus.

## 3. Unbedingte Beispiele ohne Translationen (C)

Für Quadrate q nehme T aus [Global §2.4](claude/R3_TQ_GLOBAL_FABLE.md), Nr. 192/193 (B). Dann ist `σ=(q−1)√q`, und jede Fläche hat 1 oder √q+1 Treffer. Wähle eine beliebige partielle Funktion von den Werten an 1,2 zum Wert an 0 mit m Argumenten. Für jedes feste ε ist v=03 nach Ergänzung um A bei großem q überall leicht. Die Abschätzung für M gilt mit η=0.

Füge noch **einen** Punkt außerhalb von T∪A hinzu (für die folgenden m ist die Größe von T∪A asymptotisch b, die von L gleich qb). v bleibt mit höchstens √q+3 Treffern leicht. Alle unteren Schranken gelten mit s+a+1 im Nenner. T∪A ist invariant unter dem gemeinsamen Kern der drei linearen Baer-Koordinaten und der Stellen 0,1,2 auf L. Dessen Dimension ist mindestens q−6. Also ist die Größe von T∪A durch die Charakteristik teilbar. Nach dem Zusatzpunkt ist sie es nicht mehr. Jede nichttriviale Translation hätte Bahnlänge gleich der Charakteristik, ein Widerspruch.

- m=⌈σ⌉ ergibt M ≥ (1/4−o(1))q und ū ≥ (1/2−o(1))q bei höchstens verdoppeltem Überschuss bis auf Rundung und Zusatzpunkt.
- m=⌈q^(7/4)⌉ ergibt s(U)/b=o(1), M ≥ (1/2−o(1))q und `φ_h, p, ū/q → 1` (U hier einschließlich Zusatzpunkt). Das widerlegt P1, P2 und jede uniforme Folgerung `s=o(b) ⇒ ū=o(q)`. Bereits `ū ≤ 1 + O(σ/q)` scheitert. Dasselbe gilt für `ū ≤ o(q) + O(q/σ²)` aus Opus §1 als unbedingte Schranke.

Die Normierung σ/(q−1) entspricht dem Parameter e beim Rang-4-Kegel. Schon die beiden q=5-Beispiele in §5 verletzen die punktweise Übertragung `u_max ≤ 1+σ/(q−1)=3,92`. Die Übertragung auf das Mittel scheitert asymptotisch wie oben. Für die Beispiele mit m=⌈σ⌉ ist auch die Größenordnung des Überschusses gesichert, denn U enthält T.

## 4. Inklusionsminimalität allein rettet P1 und P2 nicht (C)

Spezialisiere den Bau mit zwei Hyperebenen (Nr. 69, B). Auf der Summennullhülle über einem endlichen Körper nummeriere die Stellen 1,…,q mit verschiedenen Koeffizienten λ_i aus dem Körper, λ_q=0. Setze λ_0=0, `g(x)=Σ λ_i x_i` und `T={x_0=0} ∪ {g=0}` in L. Dann s=(1−1/q)b. Für Typen ij mit i,j≠0 ist x_0 konstant und g bijektiv auf jeder Fläche. Für 0q gilt das Umgekehrte. Für 0i mit i≠q sind beide bijektiv. Damit liegt jeder Punkt des ersten Kerns auf einer privaten 0q-Fläche, jeder Punkt des zweiten auf einer privaten ij-Fläche.

Für 2 ≤ h < q haben die `D=binom(q,2)+1` Typen ij und 0q je s schweren Überschuss (volle Flächen), alle anderen je s leichten. Zwei benachbarte schwere Typen haben stets Partner. Für zwei interne Typen genügt x_0=0 im ganzen Flach. Bei 0q und qi schneidet jede volle Fläche die jeweils andere Kerngleichung, also liegt im selben Flach eine volle Partnerfläche. Jeder leichte Typ 0i hat q−1 interne schwere Nachbarn **und** 0q. Es fehlen daher q(q−1) gerichtete Partnerschaften von schwer nach leicht, jeweils mit Gewicht s. Folglich

`M=q/2`, `p=1−q/(2D)`, `φ_h=D/N`, `ū=(qD+2(N−D))/N`.

Damit scheitern P1 und P2 schon inklusionsminimal. Die Messung bei q=5 zählt auch den Nachbarn 0q, dessen Weglassen M um 1/2 unterschätzt.

## 5. Direktzählung (Messung)

[Programm](../../scripts/fernziel/bruen/check.py) · [Rohausgabe](../../scripts/fernziel/bruen/raw.txt) · [Eingaben](../../scripts/fernziel/global/roh/). Jede Projektion wird auf b Bilder geprüft. Privat heißt einziger Treffer in mindestens einer Fläche. Die Zeilen mit Eingriff reservieren die Fläche mit Nullen außerhalb 01 und reparieren lexikographisch. Die Schwelle h=2 gilt für diese Tabelle.

| q | T | s | privat / gesamt | u_max | ū | M | p |
|---|---|---:|---:|---:|---:|---:|---:|
| 4 | Kegel aus kegelopt_q4_c4_einheit | 24 | 88/88 | 3 | 3 | 0 | 1 |
| 5 | T_q5_s292 | 292 | 917/917 | 5 | 2974/1095 | 281/134 | 2059/3896 |
| 5 | danach §1 | 325 | 950/950 | 5 | 886/325 | 535/273 | 5495/9172 |
| 5 | T_q5_s292_z6 | 292 | 917/917 | 5 | 1018/365 | 148/61 | 13/24 |
| 5 | danach §1 | 327 | 952/952 | 5 | 2726/981 | 1131/506 | 12263/20328 |
| 5 | §4 | 500 | 1125/1125 | 5 | 21/5 | 5/2 | 17/22 |

Bei h=q−1 prüft das Skript zusätzlich die Schichten mit m=⌈σ⌉ und die Markierungsrechnung aus §2. Der gemessene Verlust vor Auswahl beträgt 3/4, 24/125 und 0 gegenüber η=3/4, 292/375 und 292/375. Die Zeilen `+A` sind eine Kontrolle mit den beiden Vorgaben x_0=0 und x_1 aus {0,1}. Die positiven Kontrollen sind die Profile aus Global §2 und die vollständige Projektionsprüfung. Kein Optimierungs- oder CA-Suchlauf, kein Anspruch auf neue CA-Werte. Zielobjekt ist T in L, formal Parameter (t,k,v)=(q−1,q+1,q). Keine moves/sec oder Orbits. Keine Zufallszahlen, kein Zeitlimit. AMD EPYC 9V74, ein Thread. Referenzlauf 1,25 s, Wiederholungen 1,11 und 0,89 s, zusammen 3,25 s, bytegleich. Entwicklungsproben nicht mitgerechnet.

```sh
python3 scripts/fernziel/bruen/check.py | sha256sum
# ae1f74294134a59ed2a1c12d284a67042584b9ff9a4745ab0572b366bcc79653
```
