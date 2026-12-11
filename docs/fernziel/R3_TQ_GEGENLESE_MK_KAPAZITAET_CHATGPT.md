# Gegenlese MK-KAPAZITAET (Fable)

**Gesamturteil:** Alle fünf beauftragten Prüfstellen bestätigt, einschließlich MK2c und des globalen Ausschlusses von `K=0` für `2≤q≤21`. Die neuen Aussagen sind als **B** (bewiesen und unabhängig gegengelesen) abnahmefähig, ausdrücklich unter `K=0`. Die Ordnungsfrage bleibt offen. An den beiden Tabellenarrays sind die allgemeinen Teilidentitäten exakt bestätigt; die isolationsabhängigen Gleichungen gelten dort gerade nicht. Keine Repo-Änderung, kein Bit-/Sternmodell, kein Solver.

## 0. Lesestand

Repository `Justus42/covering-arrays-theory`, Branch `claude/mehrwuerfel`, Commit [`93684d9358aa65b30753e39f57e91f030c37a07c`](https://github.com/Justus42/covering-arrays-theory/commit/93684d9358aa65b30753e39f57e91f030c37a07c). Gelesen an genau diesem Commit:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/93684d9358aa65b30753e39f57e91f030c37a07c/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_MK_KAPAZITAET.md), Blob `5c2c599dde46614d262ef8cd70931c3cb19cc120`.
- [Prüfling R3_TQ_MK_KAPAZITAET_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/93684d9358aa65b30753e39f57e91f030c37a07c/docs/fernziel/claude/R3_TQ_MK_KAPAZITAET_FABLE.md), ganz, Blob `208cac8e82256750a8a7033e32c929748b6d994d`.
- `docs/fernziel/AUFTRAG_FABLE_MK_KAPAZITAET.md`, ganz, Blob `2945abb67cb6feb89823fdca23e365a9f89305b9`.
- `docs/fernziel/R3_TQ_MEHRWUERFEL_KOPPLUNG_CHATGPT.md`, ganz, Blob `ce95affa9f3f3847fe7ef97ebd4a088e4f070076`.

H2 ist für den Beweis nicht nötig: die im MK-Bericht und Prüfling definierte Kirschenzahl genügt. Die Abbruchregel bei einem Fehler in MK2c wurde nicht ausgelöst. Die zwei nicht beauftragten Prüfstein-Modelle des Prüflings wurden nicht gerechnet. Die Codeprüfung benutzt ausschließlich die beiden vorgegebenen Arrays und einen direkt konstruierten lokalen Kontrollwürfel, keine Suchinstanz des Sternmodells.

Notation: `n=q+2`, `B=q^q`, `d=|S|−B`, `J=binom(n,2)`, `m_F=|S∩F|`, `e_F=m_F−1`, `E=Jd`. Eine schwere Fläche ist eine Nichtsingleton-Fläche. `H_F` ist die Gesamtzahl schwerer Flächen (nicht eine einzelne Fläche H). `D(ℓ)` zählt schwere Flächen durch ℓ, `hv(x)` schwere Flächen durch x, `hf(Q)` schwere 2-Flächen in Q. Typen beziehen sich stets auf Punkte außerhalb S. `K` zählt ungeordnete Kirschen `(p,{F,G})` mit genau einer gemeinsamen freien Richtung. Diese Konvention stimmt mit `Σ_p Σ_i binom(deg_p(i),2)` überein.

**Voraussetzungen.** `K=0` erzwingt Geradeneinfachheit: Eine mehrfach belegte Gerade liegt in mindestens zwei schweren Flächen, die ihre Richtung teilen und am selben S-Punkt eine Kirsche erzeugen. Ferner ist `t(x)≤2` für alle leeren x: Drei belegte Richtungen i,j,k durch x erzeugen am S-Punkt der i-Geraden die beiden schweren Flächen ij und ik. Damit sind alle Flächen Teilpermutationen, alle leeren Gitterzellen vom Typ 2. Die Schlussfolgerungen gelten auch für lokale lochfreie Mengen mit mindestens drei Achsen, aber die **numerischen Kapazitätsgleichungen** des Prüflings setzen zusätzlich `n=q+2` voraus.

## 1. Lemma Y.2 und lokale Identität Y.1

**Urteil: bestätigt (B), Prüfling §2.1, Punkte 1–2.**

Sei x leer vom Typ 2, mit belegten Richtungen i,j und eigener schwerer Fläche H=x+L_i+L_j. H ist schwer, weil die beiden belegten Geraden verschiedene S-Punkte enthalten; x selbst ist nicht in S. Die Fläche H ist eindeutig und x eine ihrer Gitterzellen. Eine andere schwere Fläche F durch x mit genau einer gemeinsamen Richtung c enthält die gesamte c-Gerade durch x. Deren S-Punkt p liegt also in H und F. Die beiden Richtungenpaare sind verschieden und teilen c, damit entsteht an p eine Kirsche. Unter `K=0` ausgeschlossen. Zwei unterschiedliche Koordinatenflächen mit gleichem Richtungenpaar durch x gibt es nicht. Also ist jede andere schwere Fläche orthogonal zu H und x liegt dort im Außenblock.

Für eine schwere Fläche F der Richtungen i,j sind damit auf den `q−m` leeren i-Geraden genau die fremden Typ-2-Punkte von F zu finden, je einmal. Alle Typ-0-Punkte liegen ebenfalls auf diesen Geraden. Für eine leere i-Gerade ℓ gilt

`Σ_{x∈ℓ} t(x) = Σ_{G⊃ℓ} m_G = q+1 + Σ_{G⊃ℓ} e_G`.

Die erste Gleichheit benutzt Geradeneinfachheit und die leere ℓ; jeder S-Punkt einer Fläche G projiziert auf genau eine belegte Querrichtung an genau einem x. Mit `t≤2` ist dieselbe linke Seite `q+n₂(ℓ)−n₀(ℓ)`. Somit `n₂(ℓ)=1+Σ e_G+n₀(ℓ)`.

Summiert über die `q−m` leeren i-Geraden von F trägt F selbst je `m−1` bei. Für jede äußere Richtung c summiert sich der Überschuss der {i,c}-Partner auf `e_Qc`. Auf einer belegten Schnittgeraden kann kein schwerer Partner liegen, da er mit F eine Kirsche am S-Punkt bilden würde. Daher liegt der **gesamte** Partnerüberschuss auf den leeren Schnittgeraden. Das ergibt exakt

`Y_F=(q−m)m+Σ_c e_Qc+n₀(F)`.

Die Summenformen Y.2–Y.4 folgen: Jeder Typ-2-Punkt trägt zu genau `hv(x)−1` fremden schweren Flächen bei, jede Inzidenz (F,Q) einmal zu `Σ_Q e_Q hf(Q)`, und jedes fremde Typ-2-Paar (x,F) liegt auf genau zwei leeren Geraden von F durch x. Keine Verwechslung von Gitterzelle und S-Punkt. Die allgemeine Fassung ohne K=0 wird in §5 getrennt angegeben.

## 2. MK2c, Schritte 4 und 5, Konstanten

**Urteil: bestätigt (B), Prüfling §2.3.** Die Disjunktheit gilt auch bei wechselnden Flächengrößen.

Fixiere F={i,j}. Für einen schweren i-Partner G={i,c} im Würfel Q_c ist die Schnittgerade ℓ=G∩F leer. Markiere für jedes `p∈S∩G` dessen Projektion x längs c auf ℓ. In G ist die Projektion injektiv (Geradeneinfachheit). Die c-Gerade von x ist belegt, i ist leer. Wäre irgendeine weitere Richtung k belegt, so läge p in einer weiteren schweren {c,k}-Fläche, die mit G die Richtung c teilt. Folglich hat x genau Typ 1. Insbesondere kann die j-Gerade nicht belegt sein; die Marke liegt im Außenblock und nicht in einem Streifen. Dies ist genau MK2a, hier mit `r_G=m_G`.

Zwei i-Partnermarken können nicht zusammenfallen: Bei verschiedenen c ergäbe sich Typ mindestens 2, bei gleichem c liegen entweder verschiedene Zeilen vor oder die Marken stammen aus derselben Teilpermutation und sind dort injektiv. Entsprechend für j-Partner.

**Schritt 4:** Treffen eine i- und eine j-Partnermarke in x zusammen, so müssen ihre äußeren Richtungen c,c′ wegen Typ 1 gleich sein. Die gemeinsame c-Gerade enthält aufgrund der Geradeneinfachheit genau einen S-Punkt p; beide Marken stammen daher von p. Dieser liegt in den beiden schweren Flächen {i,c} und {j,c}, eine Kirsche. Widerspruch. Das behandelt auch den Fall c=c′; eine bloße Typ-1-Argumentation allein hätte dort nicht genügt.

**Schritt 5:** In jedem Q_c partitionieren die q {i,c}-Flächen den Würfel, also `Σ_G (m_G−1)=e_Qc` über alle diese Flächen. Singletons tragen 0; schwere Partner auf belegten Schnittgeraden sind ausgeschlossen. Daher ist `Σ_{i-Partner} m_G = Σ_c e_Qc+P_i`. Gleiches für j. Da alle Marken paarweise verschieden und vom Typ 1 im Außenblock sind, folgt `n₁(Außenblock)≥2Σ_c e_Qc+P_i+P_j`.

Der Außenblock zerfällt exakt in Typ 0,1,2. Nach Y.1 ist sein Typ-2-Bestand Y_F. Also

`(q−m)^2 ≥ n₀(F)+2Σ_c e_Qc+P_i+P_j+(q−m)m+Σ_c e_Qc+n₀(F)`.

Umstellen und `Σ_c e_Qc≥q(m−1)`, `P_i,P_j≥q` ergeben

`(q−m)(q−2m) ≥ 3Σ_c e_Qc+P_i+P_j+2n₀(F) ≥ q(3m−1)`.

Die Schranke ist äquivalent zu `2m²−6qm+q²+q≥0`. Die größere Wurzel liegt oberhalb q; die kleinere ist `(3q−√(7q²−2q))/2`. Deshalb gilt exakt

`m_max ≤ floor((3q−√(7q²−2q))/2)`.

Asymptotisch `m_max ≤ ((3−√7)/2)q+O(1)`. Der Dezimalwert `0,1771` ist **nur gerundeter Richtwert** (der genaue Leitkoeffizient ist ca. 0,17712434), nicht als strikte endliche Schranke verwendbar.

Die Wertbilanz (MK-Bericht §3) lautet unter K=0

`(q−1)B+(q²+q−1)d+n₀ = V = Σ_F m_F(m_F−1) ≤ m_max Jd`.

Der Nenner `m_max J−q²−q+1` muss positiv sein. Mit `α=(3−√7)/2` folgt `d≥(2/α−o(1))B/q²=(6+2√7−o(1))q^{q−2}`. Der exakte Leitkoeffizient ist ungefähr 11,29150262. Die Wurzel und der asymptotische Faktor sind korrekt, keine Aufrundung als Untergrenze.

Einheitliche Größe: Der vorhandene Schubfachbeweis MK2a/§3.1 bleibt stärker (`m≤(q+2)/6`, Faktor `12−o(1)`), da `1/6 < α`. Keine zusätzliche Annahme für den variablen Fall nötig. MK2c bleibt eine bedingte Konstantenverschärfung, kein Beweis von Z oder ω.

## 3. Nebenbefund: obere Schranke für d und Ausschluss bis q=21

**Urteil: bestätigt (B), Prüfling §2.3, Nebenbefund.**

An jedem p∈S bilden die schweren Richtungenpaare wegen K=0 ein Matching auf n Achsen. Also liegen höchstens `floor(n/2)` schwere Flächen durch p. Zählt man die Punkt-Flächen-Inzidenzen,

`Jd+H_F = Σ_{F schwer} m_F ≤ floor(n/2)(B+d) ≤ (n/2)(B+d)`.

Da B>0 und q≥2, erzwingt die Wertbilanz d>0 und damit H_F>0. Mit `J=n(n−1)/2` folgt `(n−2)d < B`, also `d < B/q=q^{q−1}`. Der strikte Charakter hängt an H_F>0; eine bloße nichtstrikte Schranke wäre für die nächste Folgerung nicht ausreichend.

Zusammen mit der in §2 bestätigten Wertschranke:

`(q−1)B/(m_max J−q²−q+1) ≤ d < B/q`,

also `m_max J−q²−q+1 > q(q−1)` und `m_max J > 2q²−1`. Für q≥10 gilt `3J≤2q²−1`: äquivalent `q²−9q−8≥0`, bei q=10 positiv und danach zunehmend. Somit `m_max≥4`.

Fallprüfung: Für festes q ist das Polynom `f_q(m)=2m²−6qm+q²+q` für `2≤m≤q` streng fallend (Differenz `f_q(m+1)−f_q(m)=4m+2−6q<0` für m<q). Es genügt, jeweils die kleinste relevante m-Größe zu testen.

| m | Bedingung `f_q(m)≥0` | kleinstes ganzes q≥m |
|---:|---|---:|
| 2 | `q²−11q+8≥0` | 11 |
| 3 | `q²−17q+18≥0` | 16 |
| 4 | `q²−23q+32≥0` | 22 |

Für q≤10 ist schon m=2 unmöglich (der Prüfling sagt hier q≤9, die unmittelbar vorhergehende Schwelle 11 erfasst auch q=10). Für 11≤q≤21 benötigt man m_max≥4, was bis q=21 ausgeschlossen ist. Der Code prüft zusätzlich sämtliche ganzzahligen Paare `(q,m)` mit `2≤q≤21, 2≤m≤q` gegen beide exakten notwendigen Ungleichungen; keine Rundungsrechnung. Kein Paar bleibt übrig. Damit ist der Ausschluss von `K=0` bis einschließlich 21 bestätigt. **Nicht** gezeigt: Existenz bei q=22 oder einem anderen q, noch irgendein asymptotischer Ausschluss.

## 4. §2.2(a): Geradenkapazität

**Urteil: bestätigt (B), unter K=0.**

Für eine leere Gerade ℓ sind die Projektionen aller S-Punkte der schweren Flächen G⊃ℓ nach MK2a unterschiedliche Typ-1-Punkte. Also `n₁(ℓ)≥Σ_{G schwer⊃ℓ} m_G = λ(ℓ)+D(ℓ)` mit `λ=Σ e_G`. Zusammen mit `n₂=1+λ+n₀` und `q=n₀+n₁+n₂`:

`q≥n₀+λ+D+n₂ = 2n₂−1+D`.

Somit `2n₂(ℓ)≤q+1−D(ℓ)` exakt. Die Summe `Σ_ℓ D(ℓ)` ist hier ausdrücklich über **leere** Geraden. Jede schwere Teilpermutation F trägt in jeder ihrer zwei Orientierungen q−m_F leere Geraden. Doppelte Zählung liefert `Σ_{ℓ leer} D(ℓ)=Σ_{F schwer}2(q−m_F)`.

Mit Y.4 gilt `Σ_F Y_F≤(1/4)Σ_{ℓ leer}D(ℓ)(q+1−D(ℓ))≤(q/2)Σ_{F schwer}(q−m_F)≤q²H_F/2`: im mittleren Schritt ist für D>0 der Faktor `q+1−D≤q`, D=0 trägt nichts. Das ist keine neue Ordnungsbarriere. Sie benutzt die Isolation zwingend. Für n≠q+2 lautet die lokale Kapazitätsform unter denselben strukturellen Annahmen `2n₂≤2q−n+1−D` (siehe §5). Keine Übertragung einer globalen Aussage auf einen lokalen Würfel mit nur drei oder vier Achsen.

## 5. Rechenkontrolle: allgemeine Identitäten und Reichweite

**Beweis (zur Auswahl der richtigen Kontrollen).** Für ein beliebiges echtes Array, auch mit Doppelgeraden und höheren Typen, definiere `Y_F` als Zahl der Typ-2-Punkte in F außerhalb ihres eigenen Projektionsgitters. Zerlege in `Y_F^out` (beide inneren Geraden leer) und `Y_F^strip` (genau eine innere Gerade belegt). Unter K=0 ist der Streifenanteil null, sonst im Allgemeinen nicht. Jeder Typ-2-Punkt besitzt unabhängig von Geradeneinfachheit genau eine eigene schwere Fläche, in deren Gitter er liegt. Daher gelten ohne Isolation:

- `Σ_F Y_F = Σ_{t=2}(hv−1)` und `Σ_F n₀(F)=Σ_{t=0}hv` (über schwere F);
- `Σ_F Σ_c e_Qc = Σ_Q e_Q hf(Q)`;
- `Σ_{ℓ leer} D(ℓ)n₂(ℓ) = 2Σ_F Y_F^out + Σ_F Y_F^strip = 2Σ_F Y_F−Σ_F Y_F^strip`;
- `Σ_{ℓ leer}D(ℓ)=Σ_{F schwer}(2q−a_F−b_F)`, wobei `a_F,b_F` die Projektionsgrößen sind; `2(q−m_F)` ist nur bei Teilpermutationslage garantiert;
- `Σ_{F schwer}m_F=Jd+H_F`; die obere Matchingschranke ist dagegen bedingt.

Für die Geradenidentität seien `R(ℓ)` die Summe der überzähligen S-Punkte auf belegten Quergeraden durch Punkte von ℓ (d.h. je Quergerade `max(0,|S∩ℓ'|−1)`), `L_high(ℓ)=Σ_{x∈ℓ:t(x)≥3}(t(x)−1)`. Eine leere Gerade ℓ in einem lochfreien n-dimensionalen q-ären Raum liegt in n−1 nichtleeren 2-Flächen. Zählung über Quergeraden liefert

`Σ_{x∈ℓ} t(x)=n−1+λ(ℓ)−R(ℓ)`,

und aus der Typzerlegung folgt exakt

`n₂(ℓ)=n−1−q+λ(ℓ)+n₀(ℓ)−R(ℓ)−L_high(ℓ)`.

Das erklärt beide benötigten Korrekturen und den Dimensionswechsel. Unter K=0 verschwinden R und L_high; der Beweis der Markenschranke in §4 bleibt lokal gültig und führt dann auf `2n₂≤2q−n+1−D`.

Für die unabhängige flächenweise Prüfung von Y.1 verwenden wir die noch allgemeinere Version: Fixiere F={i,j}, sei b die Zahl belegter i-Geraden in F, `U_i=Σ_{ℓ⊂F, i, belegt}Σ_{G⊃ℓ,G≠F}e_G`, `R_i,L_i` die Summen der beiden Korrekturen über leere i-Geraden von F, `Z_i` die Zahl der Typ-2-Streifenpunkte mit belegter i- und leerer j-Gerade. Dann folgt durch Summation der Geradengleichung:

`Y_F=(q−b)(n−1−q+e_F)+Σ_c e_Qc−U_i+n₀(F)−R_i−L_i+Z_i`.

Das ist eine exakte Identität, keine neue Kapazitätsschranke. Unter K=0 und n=q+2 wird daraus Y.1, weil b=m, alle vier Korrekturen null und der erste Term `(q−m)m` ist. Im Code wird diese Identität sogar für jede Fläche (auch Singletons) in beiden Orientierungen getestet, die ausgegebene Zahl der Tests zählt die schweren Flächen.

### 5.1 Daten und Methodik

Quellen: `chrispbsmolen/ca-tools @ 0030f9bd97c2692e8de8254beb92e18f6b20a644`:

- [`CA_340_4_6_4.txt`](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_340_4_6_4.txt), Git-Blob `c448e1ce8a39a97db55b48f127800be76d17aec2`.
- [`CA_4250_5_7_5.txt`](https://github.com/chrispbsmolen/ca-tools/blob/0030f9bd97c2692e8de8254beb92e18f6b20a644/table/arrays/CA_4250_5_7_5.txt), Git-Blob `4f4858081773adae81940662b027aeaf4732611d`.

Beide Originaldateien per GitHub-Lesezugriff vollständig gelesen. Für q=4 wurden die 4096 Indikatorbits der Menge in 512 Bytes kodiert, der Code rekonstruiert alle Zeilen und prüft den Original-Git-Blob. Für q=5 wurden die 34 Nebenklassen des 125-elementigen Kerns bei der Leseabfrage direkt aus der Originalmenge vollständig entfernt (Mengenprüfung, kein ungeprüfter Modellannahme). Im Code werden sie erneut expandiert. Beide kanonischen FNV1a32-Prüfwerte wurden beim Lesen unabhängig bestimmt und werden beim Ausführen geprüft (`5db70234`, `c1a300af`). FNV dient der Übertragungskontrolle, nicht als kryptographischer Nachweis; für q=5 wird der ursprüngliche Git-Blob aus den sortierten Zeilen nicht rekonstruiert. Die endgültige Rohausgabe stammt vom unten vollständig beigefügten Code; beim anfänglichen Übertragen der langen q=4-Wortliste schlug die Fingerprint-Kontrolle fehl, daher wurde die verlustfreie Bitkodierung gewählt. Keine Messung wurde mit dem fehlerhaften Zwischeninput vorgenommen.

Alle 2-Flächen werden explizit auf Nichtleerheit geprüft. Gezählt wird über das tatsächliche n-dimensionale Indikatorarray, mit ganzzahligen NumPy-Summen, ohne Solver und ohne numerische Toleranz. Würfelmoment und Typ-0-Inzidenzen werden auf zwei Weisen gezählt. Zusätzlich ein **lokaler** Kontrollwürfel q=5,n=3 mit sechs Punkten `110 220 301 402 033 044`: jede der drei Orientierungen hat genau eine schwere Zweierfläche, die drei schweren Flächen sind auf S disjunkt; K=0 gilt lokal. Kein globaler Zeuge, kein Bit-/Sternmodell; die n=q+2-Form von Y.1 wird gerade nicht auf ihn angewandt.

### 5.2 Messwerte

| Größe | CA(340;4,6,4) | CA(4250;5,7,5) | lokaler q=5,n=3 |
|---|---:|---:|---:|
| K | 4667 | 124250 | 0 |
| E | 1260 | 23625 | 3 |
| H_F | 1159 | 17875 | 3 |
| Σ m_F (schwer) | 2419 | 41500 | 6 |
| Σ Y_F = Σ_{t=2}(hv−1) | 9002 | 140875 | 0 |
| Σ Y_F^out | 2614 | 51750 | 0 |
| Σ Y_F^strip | 6388 | 89125 | 0 |
| Σ_{ℓ leer} D n₂ | 11616 | 192625 | 0 |
| Σ_F m_F(q−m_F) | 4533 | 106750 | 18 |
| Σ_Q e_Q hf(Q) | 7589 | 310125 | 3 |
| Σ_F n₀(F) | 2 | 0 | 15 |
| Rechte Seite von Y.1 in Originalnormierung | 12124 | 416875 | 36 (nicht anwendbar) |
| Σ_{ℓ leer}D | 4509 | 95750 | 18 |
| Σ_F (2q−a_F−b_F) | 4509 | 95750 | 18 |
| Σ_F 2(q−m_F) | 4434 | 95750 | 18 |
| Korrekte Geradenidentitäten geprüft | 4119 | 79625 | 57 |
| Korrekte lokale Y-Identitäten, schwere F in beiden Orientierungen | 2318 | 35750 | 6 |

**Urteil (Messung):** Alle anwendbaren exakten Identitäten bestanden. Die unbedingten Werte der alten Y.1-Rechten stimmen in den beiden globalen nichtisolierten Arrays nicht mit Y überein; auf 790 bzw. 17875 schweren Flächen scheitert die unbereinigte Formel. Die ursprüngliche Geradenkapazität `2n₂≤q+1−D` ist auf 1198 bzw. 13250 leeren Geraden verletzt; das ist kein Gegenbeispiel, weil K>0. Ebenso verletzt die hypothetische Anwendung von MK2c ohne Isolation in beiden Arrays die Ungleichung auf allen schweren Flächen. Für q=4 erklärt die Mehrfachgeradenkorrektur auch den Unterschied 4509−4434=75 bei der Geradeninzidenz. Für q=5 gilt Geradeneinfachheit, aber nicht t≤2 und nicht K=0: Die Teilpermutations-Identität für D gilt dort, die Typ- und Markenschranken nicht. Im lokalen Kontrollwürfel trägt die dimensionsbereinigte Y-Formel exakt; die falsche globale Normierung würde 36 statt 0 liefern. Keine dieser Messungen ist ein globaler K=0-Zeuge.

## 6. Urteil und Abnahmeempfehlung

| Stelle | Urteil | Belegart-Vorschlag |
|---|---|---|
| 1: Y.2, Y.1 | bestätigt, einschl. Summen- und Geradenform unter K=0 | B |
| 2: MK2c Schritt 4 | bestätigt, c=c′ führt zur Kirsche | B |
| 2: MK2c Schritt 5 und Konstanten | bestätigt, Marken im Außenblock, genaue Wurzel und Leitkonstante | B |
| 3: Nebenbefund, q≤21 | bestätigt, striktes d<B/q und vollständige Fallprüfung | B |
| 4: §2.2(a) | bestätigt, Summe nur über leere Geraden | B |
| 5: Rechenkontrolle | alle anwendbaren Identitäten exakt bestätigt; K=0 global nicht testbar an den vorgegebenen Arrays | Messung; allgemeine Korrekturidentitäten hergeleitet |

**Abnahmevorschlag:** MK2c und den Nebenbefund als bedingte Sätze B übernehmen. Im Register die exakte Wurzel oder `αq+O(1)` statt des gerundeten Ausdrucks `0,1771q` verwenden. Den Nichtnachweis globaler Existenz bei q≥22 und die weiterhin offene Ordnungsfrage ausdrücklich belassen. Keine neue Aussage über K=o(qE). Die nicht beauftragten Kapazitätsüberlegungen über 4-/5-Würfel und die Prüfstein-Vorschläge wurden nicht separat abgenommen. Die fünf geforderten Stellen sind damit abgeschlossen.

## 7. Vollständiger ausgeführter Code

Aufruf: `OPENBLAS_NUM_THREADS=1 python mk_kapazitaet_check.py > mk_kapazitaet_raw.txt 2>&1`.

```python
import sys
from itertools import combinations, product
from math import comb
from hashlib import sha1
import numpy as np

Q4_HEX = """
0100200000040080820040010028041000010020040080000048080010000002
0408801002014020000200400800100000800100200000041200200100404800
0020040080000001001002004000000848001008001202400004008001002010
1000000200400800020440900100204020080004008001000020040080020001
0820040080080001100000020240080000048010010060802000000400800100
0040080010000002010020000004008082004001002804100001002004008000
1000100202404810040880100001402000020040080010000080010020000004
0004008001002000002004008000000100100200400000084800100800120240
4800100800120240000400800100200000200400800000010010020040000008
2000000400800100022044018000000410080002004008000004008001022010
0001002004088000004008001000001201002000000400808200400100200400
0080010020000004100800020042080004008010020140200002004008001000
0002004008001000008001002000000412080002004208000400801002014020
0010020040000008480000080012024000041080010020000028040080000001
0804008001002000200010040280010000200400800040111000000200480800
8200400100280410000100200400800000400800100000020100200000040080
"""
K5 = '0144100 0123400 1111100'
R5 = '0000000 0000023 0000042 0111134 0222204 0333301 0444403 0444412 0132420 0132442 0243031 0304114 0410201 0021313 0214322 0214340 0320433 0431024 0042101 0103210 0103243 0341202 0341221 0341240 0402332 0013444 0124011 0230113 0423120 0423142 0034230 0140304 0201441 0312013'

def parse(s): return [tuple(map(int,x)) for x in s.split()]
def fnv(S):
    h=2166136261
    for b in ''.join(''.join(map(str,p))+'\n' for p in sorted(S)).encode(): h=((h^b)*16777619)&0xffffffff
    return f'{h:08x}'

def check(q,n,S,tag):
    S=sorted(S); N=len(S); assert N==len(set(S)); B=q**(n-2); d=N-B; J=comb(n,2)
    a=np.zeros((q,)*n,dtype=np.int64); a[tuple(np.array(S).T)]=1
    occ=a>0; empty=~occ
    def su(x,axes): return x.sum(axis=axes,keepdims=True,dtype=np.int64)
    def broad(x): return np.broadcast_to(x,a.shape)
    def sm(x): return int(np.sum(x))
    L=[su(a,i) for i in range(n)]; b=[z>0 for z in L]
    t=sum(z.astype(np.int64) for z in b)
    dup=sum(z-y.astype(np.int64) for z,y in zip(L,b))
    high=np.where(empty & (t>=3),t-1,0)
    T2=empty & (t==2); T1=empty & (t==1); T0=empty & (t==0)
    pairs=list(combinations(range(n),2)); M={p:su(a,p) for p in pairs}; assert all(np.min(z)>=1 for z in M.values())
    e={p:z-1 for p,z in M.items()}; H={p:z>=2 for p,z in M.items()}
    D=[sum(H[p].astype(np.int64) for p in pairs if i in p) for i in range(n)]
    lamb=[sum(e[p] for p in pairs if i in p) for i in range(n)]
    hv=sum(z.astype(np.int64) for z in H.values()); K=sm(sum(z*(z-1)//2 for z in D)*occ)
    hf=sum(sm(z) for z in H.values()); E=sum(sm(z) for z in e.values()); assert E==J*d
    incidence=sm(hv*occ); assert incidence==E+hf
    assert sm(T2*sum((b[i]&b[j]).astype(np.int64) for i,j in pairs))==sm(T2)
    # Global identities and line tests, using one representative per line.
    Dempty=Dn2=0; line_rhs_bad=0; line_cap_bad=0; line_mark_bad=0; line_R=line_high=0; lines_empty=0
    for i in range(n):
        el=~b[i]; n0=su(T0,i); n1=su(T1,i); n2=su(T2,i); R=su(np.where(empty,dup,0),i); hi=su(high,i)
        rhs=n-1-q+lamb[i]+n0
        assert np.all((n2==rhs-R-hi)|~el)
        Dempty+=sm(D[i]*el); Dn2+=sm(D[i]*el*n2); lines_empty+=sm(el)
        line_rhs_bad+=sm(el & (n2!=1+lamb[i]+n0)); line_R+=sm(el*R); line_high+=sm(el*hi)
        line_cap_bad+=sm(el & (2*n2>q+1-D[i])); line_mark_bad+=sm(el & (n1<lamb[i]+D[i]))
        if K==0:
            assert np.all((n1>=lamb[i]+D[i])|~el)
            assert np.all((2*n2<=2*q-n+1-D[i])|~el)
    Y=Yout=Ystrip=0; sum_mqm=sum_n0F=sum_cube=0; exactYbad=0; corrected_count=0; sidebad=0; Dformula=0; mk2c_bad=0
    # Count local plane identities for EVERY heavy plane in EVERY orientation.
    for i,j in pairs:
        p=(i,j); h=H[p]; m=M[p]; ee=e[p]
        gi=b[i]&b[j]; out=~b[i]&~b[j]; strip=b[i]^b[j]
        yf=su(T2 & ~gi,p); yo=su(T2 & out,p); ys=su(T2 & strip,p); nf=su(T0,p)
        assert np.all(yf==yo+ys)
        Y+=sm(h*yf); Yout+=sm(h*yo); Ystrip+=sm(h*ys)
        # number of occupied i-lines (and j-lines) in this plane
        bi=su(b[i],j); bj=su(b[j],i)
        sum_mqm+=sm(h*m*(q-m)); sum_n0F+=sm(h*nf)
        Dformula+=sm(h*(2*q-bi-bj))
        cube=sum(su(a,tuple(sorted((i,j,c))))-q for c in range(n) if c not in p)
        sum_cube+=sm(h*cube)
        exactYbad+=sm(h & (yf!=(q-m)*m+cube+nf))
        partner_counts=[]
        for k,l in [(i,j),(j,i)]:
            # k-lines; l is the coordinate distinguishing them.
            # lambda on k-line excluding F, sum over l equals sum cube excess.
            pe=lamb[k]-ee; assert np.all(su(pe,l)==cube)
            U=su(pe*b[k],l); P=su((D[k]-h.astype(np.int64))*(~b[k]),l)
            partner_counts.append(P)
            nk=su(~b[k],l)
            n2on=su(T2&~b[k],p); strip_other=su(T2&b[k]&~b[l],p)
            assert np.all(yf==n2on+strip_other)
            R=su(np.where(empty&~b[k],dup,0),p); hi=su(high*(~b[k]),p)
            # General local Y identity (dimension correction, duplicates, high types and strip).
            rhs=nk*(n-1-q+ee)+cube-U+nf-R-hi+strip_other
            assert np.all(yf==rhs); corrected_count+=sm(h)
            if K==0:
                assert np.all((U==0)|~h)
                assert np.all((yf==nk*(n-1-q+ee)+cube+nf)|~h)
                assert np.all((ys==0)|~h)
        if n==q+2:
            mk2c_bad+=sm(h & ((q-m)*(q-2*m)<3*cube+partner_counts[0]+partner_counts[1]+2*nf))
    assert Y==sm(T2*(hv-1))
    assert Y==Yout+Ystrip and 2*Y==Dn2+Ystrip
    assert Dempty==Dformula
    # Independent cube-weighted sum: each cube's heavy subplanes counted by all 3 partitions.
    W=0
    for i,j,k in combinations(range(n),3):
        ec=su(a,(i,j,k))-q
        hc=su(H[i,j],k)+su(H[i,k],j)+su(H[j,k],i)
        W+=sm(ec*hc)
    assert W==sum_cube and sum_n0F==sm(T0*hv)
    if n==q+2 and K==0:
        assert exactYbad==line_rhs_bad==line_cap_bad==line_mark_bad==mk2c_bad==0
    if K==0:
        assert np.max(t[empty])<=2 and all(np.max(z)<=1 for z in L)
        assert Ystrip==0 and Dempty==sum(sm(h*2*(q-M[p])) for p,h in H.items())
        assert 2*Y==Dn2 and incidence<=n*N//2
    print(f'{tag}: q={q} n={n} N={N} d={d} E={E} H_F={hf} K={K} heavy_inc={incidence}')
    print(' types=',[sm(empty&(t==i)) for i in range(n+1)],'max_line=',max(int(z.max()) for z in L))
    print(f' Y={Y} outside={Yout} strips={Ystrip} sum_t2(hv-1)={sm(T2*(hv-1))} Dn2={Dn2}')
    print(f' sum_m(q-m)={sum_mqm} sum_eQhf={W} sum_n0F={sum_n0F} Y1_original_rhs={sum_mqm+W+sum_n0F} Y1_original_bad_planes={exactYbad}')
    print(f' Dempty={Dempty} projection_formula={Dformula} original_D_rhs={sum(sm(h*2*(q-M[p])) for p,h in H.items())}')
    print(f' empty_lines={lines_empty} original_line_identity_bad={line_rhs_bad} R={line_R} high={line_high} original_line_cap_bad={line_cap_bad} mark_bound_bad={line_mark_bad}')
    print(f' generalized_local_Y_checks={corrected_count} generalized_line_checks={lines_empty} MK2c_unconditional_bad={mk2c_bad if n==q+2 else "not applicable"}')
    print(' applicable identities PASS')

def thresholds():
    for m in (2,3,4):
        qs=[q for q in range(max(2,m),101) if (q-m)*(q-2*m)>=q*(3*m-1) and m<=q]
        print('MK2c m=',m,'first_q=',qs[0]); assert qs[0]=={2:11,3:16,4:22}[m]
    for q in range(2,22):
        ok=[m for m in range(2,q+1) if 2*m*m-6*q*m+q*q+q>=0 and m*comb(q+2,2)>2*q*q-1]
        assert not ok
        print(f'q={q}: surviving_m={ok}')

if __name__=='__main__':
    print('Python',sys.version.split()[0],'NumPy',np.__version__)
    bits=bytes.fromhex(Q4_HEX); assert len(bits)==512
    S4=[tuple((x>>(2*k))&3 for k in range(5,-1,-1)) for x in range(4096) if (bits[x//8]>>(x%8))&1]
    raw=''.join(' '.join(map(str,p))+'\n' for p in S4).encode()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='c448e1ce8a39a97db55b48f127800be76d17aec2'
    basis=parse(K5); reps=parse(R5)
    K={tuple(sum(c*b[i] for c,b in zip(cs,basis))%5 for i in range(7)) for cs in product(range(5),repeat=3)}
    assert len(K)==125
    S5=[tuple((x+y)%5 for x,y in zip(r,k)) for r in reps for k in K]
    for q,n,S,expected in [(4,6,S4,'5db70234'),(5,7,S5,'c1a300af')]:
        assert fnv(S)==expected; print('input fingerprint',q,fnv(S)); check(q,n,S,'GLOBAL')
    # Local control only: three disjoint heavy planes, m=2, all other planes singletons.
    check(5,3,parse('110 220 301 402 033 044'),'LOCAL isolated tripod')
    thresholds(); print('ALL APPLICABLE CHECKS PASSED')

```

## 8. Unveränderte Rohausgabe (stdout und stderr)

```text
Python 3.13.5 NumPy 2.3.5
input fingerprint 4 5db70234
GLOBAL: q=4 n=6 N=340 d=84 E=1260 H_F=1159 K=4667 heavy_inc=2419
 types= [6, 1634, 1941, 156, 19, 0, 0] max_line= 2
 Y=9002 outside=2614 strips=6388 sum_t2(hv-1)=9002 Dn2=11616
 sum_m(q-m)=4533 sum_eQhf=7589 sum_n0F=2 Y1_original_rhs=12124 Y1_original_bad_planes=790
 Dempty=4509 projection_formula=4509 original_D_rhs=4434
 empty_lines=4119 original_line_identity_bad=541 R=99 high=1050 original_line_cap_bad=1198 mark_bound_bad=1386
 generalized_local_Y_checks=2318 generalized_line_checks=4119 MK2c_unconditional_bad=1159
 applicable identities PASS
input fingerprint 5 c1a300af
GLOBAL: q=5 n=7 N=4250 d=1125 E=23625 H_F=17875 K=124250 heavy_inc=41500
 types= [0, 40625, 23500, 7750, 1875, 125, 0, 0] max_line= 1
 Y=140875 outside=51750 strips=89125 sum_t2(hv-1)=140875 Dn2=192625
 sum_m(q-m)=106750 sum_eQhf=310125 sum_n0F=0 Y1_original_rhs=416875 Y1_original_bad_planes=17875
 Dempty=95750 projection_formula=95750 original_D_rhs=95750
 empty_lines=79625 original_line_identity_bad=23750 R=0 high=79875 original_line_cap_bad=13250 mark_bound_bad=23500
 generalized_local_Y_checks=35750 generalized_line_checks=79625 MK2c_unconditional_bad=17875
 applicable identities PASS
LOCAL isolated tripod: q=5 n=3 N=6 d=1 E=3 H_F=3 K=0 heavy_inc=6
 types= [53, 60, 6, 0] max_line= 1
 Y=0 outside=0 strips=0 sum_t2(hv-1)=0 Dn2=0
 sum_m(q-m)=18 sum_eQhf=3 sum_n0F=15 Y1_original_rhs=36 Y1_original_bad_planes=3
 Dempty=18 projection_formula=18 original_D_rhs=18
 empty_lines=57 original_line_identity_bad=57 R=0 high=0 original_line_cap_bad=0 mark_bound_bad=0
 generalized_local_Y_checks=6 generalized_line_checks=57 MK2c_unconditional_bad=not applicable
 applicable identities PASS
MK2c m= 2 first_q= 11
MK2c m= 3 first_q= 16
MK2c m= 4 first_q= 22
q=2: surviving_m=[]
q=3: surviving_m=[]
q=4: surviving_m=[]
q=5: surviving_m=[]
q=6: surviving_m=[]
q=7: surviving_m=[]
q=8: surviving_m=[]
q=9: surviving_m=[]
q=10: surviving_m=[]
q=11: surviving_m=[]
q=12: surviving_m=[]
q=13: surviving_m=[]
q=14: surviving_m=[]
q=15: surviving_m=[]
q=16: surviving_m=[]
q=17: surviving_m=[]
q=18: surviving_m=[]
q=19: surviving_m=[]
q=20: surviving_m=[]
q=21: surviving_m=[]
ALL APPLICABLE CHECKS PASSED
```
