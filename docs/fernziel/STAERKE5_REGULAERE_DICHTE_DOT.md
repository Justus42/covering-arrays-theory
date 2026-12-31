# Stärke 5 – Dichtestarrheit mit drei statt sieben Ankerverlusten

**Ergebnis zuerst:** Weg (b) liefert eine erhebliche Verbesserung: Statt einer gemeinsamen Matrixebene mit anschließendem Ausdünnen genügt ein Dreieck gegenseitig guter Sterne. Bei genügend gemeinsamen Nachbarn müssen deren drei Körperstrukturen übereinstimmen. Damit sinken die markierungsfreien ausreichenden Primzahlschwellen für vollständige Starrheit von **17 auf 7 (ein Reguluswechsel)** und **29 auf 11 (zwei Reguluswechsel)**. Zusätzlich ergibt eine Rechnung im Stabilisator der gegenüberliegenden Reguli: Jede Spreizung, die aus einer regulären Spreizung durch höchstens zwei Reguluswechsel entsteht, besitzt zwei gemeinsame reguläre Träger im André-Sinn (bei zwei nicht aufgehobenen Wechseln nach geeigneter Ummarkierung). Für Ordnung 49 mit zwei Wechseln fehlt nicht mehr ein großer Körperblock: **Ein einziges kompatibles Dreieck genügt**; auch ein kompatibles Paar mit mindestens 18 gemeinsamen guten Nachbarn genügt. Die unbedingte Existenz eines solchen Paars/Dreiecks ist weiterhin offen. Kein Kappenregister, kein Kataloglauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz D1: drei gegenseitig gute Sterne mit mehr als 2p−4 gemeinsamen Nachbarn haben denselben Körper in der Dreiachsengauge | H/N | p ungerade, echte duale Pseudo-Bögen, beliebige reguläre Träger |
| Satz D2: t kompatible Sterne erzwingen einen K-Block mit b ≥ q−⌊Σd_i/(t−1)⌋ | H | t≥2, keine vorgegebene Markierung |
| Satz D3: Mantel + D1/D2, volle Starrheit ab p≥7 bzw. p≥11 für ≤1 bzw. ≤2 Wechsel; auch bei beliebig markierten regulären Teilträgern mit denselben d | H/N | alle betrachteten Sternspreizungen, alte Achsen entfallen |
| Satz R⁺: beliebiger regulärer Außenträger trifft K-Block in ≤2p−2 statt 2p | H/N | p≥5, auch gebrochen-lineare Lage; W₀-Fall wie zuvor p+2 |
| Satz S: höchstens zwei Reguluswechsel liegen in einem gemeinsamen André-Paar; jeder reguläre Drittträger trifft die abgeleitete Spreizung in ≤p+5, sofern er nicht beide Gegenreguli enthält | H/N | p≥5, im Fall einer Ableitung dieselbe Rechnung mit einem Regulus |
| Korollar 49: kompatibles dominantes Dreieck, oder kompatibles dominantes Paar mit b≥20 ⇒ vollständige Starrheit | H | p=7, alle Sternspreizungen höchstens zwei Reguluswechsel; b=17–19 exakt eingegrenzt |
| Unbedingte Schwelle Ordnung 49 bei zwei Wechseln | offen (V) | genaue Hürde §6; keine Behauptung über G/CT/MR/W allein |

Lesestand: Merge [#903](https://github.com/Justus42/covering-arrays-theory/pull/903), `0aaa0d40d0535a97ebe6502651adc436f2c33b55`, Mergezeit 30.12.2026 15:22:44 UTC, vor Beginn bestätigt. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Ausschließlich gelesen. Kein Lean-Lauf, keine fremde Gegenlese der neuen Herleitungen. Kein Neuheitsanspruch für die reine Regulusgeometrie.

## 0. Eingänge, Wegwahl

[Ü] Grundlage: [STAERKE5_REGULAERE_TRAEGER_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/0aaa0d40d0535a97ebe6502651adc436f2c33b55/docs/fernziel/STAERKE5_REGULAERE_TRAEGER_DOT.md), Nachtrag 388, Sätze P, R*, I, A*; [STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/0aaa0d40d0535a97ebe6502651adc436f2c33b55/docs/fernziel/STAERKE5_QUOTIENTEN_TRANSPORT_DOT.md) (T, F, N); [STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md](https://github.com/Justus42/covering-arrays-theory/blob/0aaa0d40d0535a97ebe6502651adc436f2c33b55/docs/fernziel/STAERKE5_ERGAENZBARKEIT_TRANSPORT_DOT.md) (G, CT, MR, W). Der Bericht 388 wurde am gepinnten Commit bytegleich mit meiner früheren Fassung abgeglichen.

Sei q=p² und N die additive Fastebene. Dual: q zweidimensionale Fₚ-Räume L_i in V=Fₚ⁶, je drei direkt. Die sichtbaren Komponenten im Stern i sind die q−1 Bilder von L_j im Quotienten V/L_i. Jeweils zwei fehlen in der vollständigen Spreizung (Ü: Bruck-Eingang). Wähle, wo vorhanden, eine beliebige reguläre Spreizung R_i, die höchstens d_i dieser sichtbaren Komponenten verfehlt. **Gut** ist j∈G_i genau dann, wenn j≠i und das Bild von L_j in R_i liegt. Es ist nicht erforderlich, dass irgendein altes Ankerpaar gleichzeitig in allen R_i sichtbar ist. Die R_i zu wählen, heißt nicht, dass die tatsächliche Sternspreizung regulär ist.

Weg (b) ersetzt die ursprüngliche Ausdünnung aus Satz I durch die lokale Algebra eines Dreiecks. Die gemischten Ränge MR k=2,3/W werden nicht zusätzlich zur Echtheit der einzelnen Fastebenen benötigt. Das macht die neuen Bedingungen typfrei und unabhängig von der Campbell-/André-Markierung, erzwingt aber nicht die lokale Dichte aus G/CT/MR/W. Dies bleibt ausdrücklich ein Eingang.

## 1. Dreistern-Starrheit

### 1.1 Kompatibilität zweier Sterne [H]

Für ein gegenseitig gutes Paar a,b (b∈G_a und a∈G_b) induzieren R_a und R_b eine jeweilige Körperstruktur auf V/(L_a+L_b). Nenne das Paar **kompatibel**, wenn diese zwei eingebetteten Fₚ²-Körper im Endomorphismenraum dieses 2D-Quotienten identisch sind. Die Definition ist unabhängig von der Wahl eines Generators. Sie ist mit je einer 2×2-Matrix nachprüfbar.

Wähle einen festen Nonsquare η∈Fₚ. Jeder reguläre Körperträger besitzt genau zwei Operatoren T mit T²=ηI (die beiden Quadratwurzeln im Körper). Wähle die Vorzeichen der Operatoren T_a,T_b so, dass ihre induzierten Wirkungen auf dem Doppelquotienten gleich sind. Der natürliche Isomorphismus

```
V ≅ (V/L_a) ×_{V/(L_a+L_b)} (V/L_b)
```

folgt aus Injektivität (L_a∩L_b=0) und Dimension 4+4−2=6. Das Paar T_a,T_b definiert deshalb einen eindeutigen Operator T auf V mit T²=ηI. Er macht V zu einem dreidimensionalen K-Raum, K=Fₚ[T]. Die beiden L_a,L_b sind K-Linien, da T_a bzw. T_b ihre Quotientenbilder invariant lassen. Jeder gemeinsame gute Nachbar j ist invariant, denn

```
T L_j ⊆ (L_j+L_a) ∩ (L_j+L_b) = L_j.
```

Hier liegt der entscheidende Unterschied zum ursprünglichen Satz I: Wir erzeugen den Körper direkt aus den Quotienten und brauchen keine gemeinsame lineare Matrixebene und keine weiteren unabhängigen Differenzen. Der maximale K-Block B={j:L_j ist K-Linie} hat mindestens 2+|G_a∩G_b| Elemente. Beide ausgewählten regulären Träger sind genau die durch K induzierten Spreizungen in ihren Quotienten. Umgekehrt implizieren zwei in einem K-Block wirklich induzierte R_a,R_b die Paar-Kompatibilität. Bei alten gemeinsamen Achsen, die in beiden Trägern liegen, gehören auch diese zum Block (dieselbe Schnittformel); dann liegen die beiden Träger im alten Chart kohärent gleich.

### 1.2 Satz D1: drei gegenseitig gute Sterne [H]

Seien a,b,c ein Dreieck im Graphen gegenseitig guter Kanten. Sei C=G_a∩G_b∩G_c, also eine Menge anderer Indizes. Wenn C leer ist, gibt es hier nichts zu folgern. Andernfalls normiere V=L_a⊕L_b⊕L_c und einen festen j₀∈C zu L_{j₀}={(x,x,x):x∈Fₚ²}. Das ist zulässig: alle drei Projektionen eines vierten L auf die Achsen sind invertierbar. In dieser gemeinsamen Gauge hat jeder j∈C die Form

```
L_j = {(x,X_j x,Y_j x)},    Z_j = Y_j X_j⁻¹.
```

Da R_a,R_b,R_c ihre zwei jeweiligen Achsen plus die Diagonale j₀ enthalten, sind ihre Graphmatrizen die invertierbaren Elemente dreier zweidimensionaler **Unterkörper** K_a,K_b,K_c⊂M₂(Fₚ) (mit I). Genauer

```
X_j∈K_c*,   Y_j∈K_b*,   Z_j∈K_a*,   Y_j=Z_j X_j.      (D1)
```

Alle X_j sind verschieden, ebenso alle Y_j und Z_j: Gleichheit hieße, dass zwei Bilder in einem der Quotienten gleich sind, gegen die Dreierunabhängigkeit. Die drei Körper können zunächst verschieden sein.

* Sind genau zwei Körper gleich, liegt jeweils eine der drei Matrizen zwingend im Schnitt zweier verschiedener Körper, also Fₚ I. Daher |C|≤p−1.
* Seien alle drei verschieden. Wähle nichtskalare spurfreie Erzeuger U,V₀,W von K_c,K_b,K_a. Spurfreie Erzeuger existieren, weil p ungerade (Subtraktion der halben Spur); sie haben irreduzibles quadratisches Minimalpolynom. Sobald eine von X,Z skalar ist, müssen beide und Y skalar sein (verschiedene Körper schneiden sich nur in Skalaren). Andernfalls schreibe

```
X=s(xI+U),  Z=t(zI+W),  s,t∈Fₚ*;
WU + xW + zU ∈ span(I,V₀).                            (D2)
```

Sind die drei spurfreien Erzeuger unabhängig, bestimmt (D2) die zwei Skalare x,z eindeutig im zweidimensionalen Quotienten M₂/span(I,V₀). Ist ihre Spanne zweidimensional, gibt es keine Lösung: WU liegt nicht in span(I,U,W). Denn WU=aI+bU+cW würde W(U−cI)=aI+bU und somit W∈Fₚ[U] erzwingen; U−cI ist invertierbar. Das widerspricht der Verschiedenheit.

Also sind höchstens zwei projektive Produkttypen möglich (ein skalarer und ein eindeutig bestimmter nichtskalarer). Innerhalb eines Typs lauten die Matrizen X=sX₀,Z=tZ₀,Y=stY₀. Die drei Listen von Skalaren s,t,st sind einzeln injektiv. Ein Typ kann nicht p−1 Kandidaten tragen: Dann durchliefen alle drei Listen Fₚ*, aber das Produkt der ersten beiden Listen wäre (−1)²=1 und das der dritten −1. Folglich höchstens p−2 Kandidaten je Typ. Damit gilt

```
K_a,K_b,K_c nicht alle gleich   ⇒   |C| ≤ max(p−1,2(p−2)) = 2p−4.   (D3)
```

für p≥3. Bei |C|>2p−4 sind die drei Felder gleich. Der Operator diag(T,T,T) in der gemeinsamen Gauge macht die drei Achsen und alle gemeinsamen Nachbarn zu K-Linien. Seine drei Quotientenwirkungen sind genau die ausgewählten R_a,R_b,R_c. Insbesondere sind sämtliche drei Paare kompatibel im Sinn von §1.1. D1 gilt auch für eine echte partielle Fastebene, nicht bloß für volle q-Komponenten. Ein echtes kleines inkompatibles Modell bei p=5 und p=7 wird in §7 gerechnet; die Dichteschwelle ist keine bloße Formalität.

## 2. Satz D2: die Verluste mehrerer Anker nur einmal zählen

[H] Sei B der maximale Block aller K-Linien für eine gemeinsame K-Struktur auf V, b=|B|. Nenne i∈B **passend**, wenn die gewählte R_i genau die durch K induzierte reguläre Spreizung ist (also nicht bloß einige gemeinsame Komponenten). Ein u außerhalb B kann an höchstens einem passenden i gut sein. Denn für einen solchen i gilt T L_u⊆L_u+L_i. Weil L_u keine K-Linie ist, ist KL_u=L_u+T L_u vierdimensional: Ein nichtnulliger Schnitt von L_u und T L_u würde schon einen invarianten Zweiraum erzeugen. Damit KL_u=L_u+L_i. Für ein zweites i' wäre L_u+L_i+L_{i'} nicht direkt.

Sind t≥2 passende Sterne i₁,…,i_t gefunden, zählt jeder mindestens q−1−d_i gute Nachbarn insgesamt und genau b−1 innerhalb B. Die Mengen guter Außenpunkte der t Sterne sind disjunkt. Somit gilt die *einzige gemeinsame* Verlustrechnung

```
Σ_i (q−b−d_i) ≤ q−b,
(t−1)(q−b) ≤ Σ_i d_i,
b ≥ q−floor(Σ_i d_i/(t−1)).                           (D4)
```

Negative Summanden sind unschädlich; man kann sie sogar durch max(0,…) ersetzen. Bei zwei passenden Sternen gewinnt man q−d_a−d_b statt einer Ausdünnung; bei drei Sternen mit d_i≤d gewinnt man q−⌊3d/2⌋. Falls alle Blocksterne passend sind, liefert dieselbe Inzidenzzählung b(q−d−b)≤q−b. Diese Rechnung ist unabhängig vom Typ der *anderen* Sternspreizungen. In Kombination mit einem Außenschnittpreis (§3) wird der ganze Block erzwungen.

## 3. Satz R⁺: zwei Fasern sind Einzelfasern

[H] Für u außerhalb B übernehme die Geometrie aus R* (Nachtrag 388, §2): KL_u/L_u=W₀ ist ein Fₚ-Zweiraum im Quotienten, und höchstens eine B-Komponente fällt auf W₀. Alle übrigen B-Komponenten sind Graphen, über die natürliche Parametrisierung (x,y)∈K² ↦

```
M(x,y) = [[Im(x), Re(x)], [Im(y), Re(y)]].
```

Die (x,y) bilden einen K-affinen Kap (höchstens zwei auf jeder K-Geraden). Schreibe θ²=N, N nonsquare, für K. Enthält eine reguläre Außenspreizung R den Raum W₀, ist ihre Graphmenge eine affine Fₚ-Ebene; wie in R* liegen darin höchstens p+1 Kap-Punkte, insgesamt ≤p+2.

Enthält R den Raum W₀ nicht, ist die Graphform aus R* (in einem anderen regulären Koordinatensystem K', θ'²=N' nonsquare)

```
G(a,b) = [[−a/b,1/b],[bN'−a²/b,a/b]],  b≠0,
tr G=0, det G=−N'.
```

Es handelt sich um **alle** Matrizen mit diesen beiden Invarianten: der obere rechte Eintrag kann nicht 0 sein (sonst wäre der negative Determinantenwert ein Quadrat); Auflösen ergibt die Formel. Rückwechsel zur M-Karte ist eine affine Transformation G=L M R+D mit L,R invertierbar. Konjugation durch R erhält Spur und Determinante und ersetzt dies durch R G R⁻¹=R L M+R D R⁻¹. Linksänderung und Translation der Zeilen der Graphmatrizen sind K-affine Transformationen der Paare (x,y). Sie erhalten K-Geraden und die Kap-Eigenschaft. Es genügt daher **ohne irgendeine Markierungsannahme** der kanonische Spur-/Determinantenfall für M selbst.

Schreibe x=a+bθ, y=−b+cθ (Spur null). Die K-Gerade in der Faser y+x/θ=tθ ist durch c+a/N=t∈Fₚ beschrieben. Die Determinante liefert exakt

```
(a−Nt/2)²−N b² = N² t²/4−N N'.                       (R+)
```

Das ist eine Normgleichung. Die rechte Seite ist für genau zwei t gleich 0, da N'/N ein Nichtnullquadrat ist. Die beiden Nullfasern enthalten je genau einen Punkt; jede andere enthält p+1 Punkte (Feldnorm K*→Fₚ*). Aus jeder der p−2 großen K-Geraden kann der Kap höchstens zwei Punkte nehmen, aus den zwei Einzelfasern je einen. Insgesamt höchstens **2p−2** (statt 2p). W₀ selbst ist im betrachteten R nicht enthalten. Für p≥5 ist auch p+2≤2p−2. Das ergibt R⁺.

Folgerungen [H]: Ist b>2p−2+d, erzwingt die Annahme eines regulären Teilträgers mit höchstens d sichtbaren Ausnahmen **bei jedem Außenstern** das Fehlen aller Außensterne. Liegt stattdessen jede tatsächliche Außenspreizung in der Vereinigung zweier beliebiger regulärer Spreizungen, genügt schon b>4p−4. Beide Versionen sind markierungsfrei, einschließlich gebrochen-linearer Graphfamilien.

## 4. Satz D3: neue Schwellentafel

[H] Betrachte N_s ausgewählte Sterne, jeder mit d_i≤d. Der Graph gegenseitig guter Kanten hat mindestens `C(N_s,2)−N_s d` Kanten: Jede fehlende ungerichtete Kante verbraucht eine gerichtete schlechte Kante. Nach der elementaren Mantel-Schranke erzwingt

```
C(N_s,2)−N_s d > floor(N_s²/4)                        (D5)
```

ein Dreieck. Kurzbeweis der Schranke: In einem dreiecksfreien Graphen haben die Endpunkte jeder Kante zusammen Grad ≤N_s; Summation gibt Σ deg²≤N_s e, Cauchy gibt 4e²/N_s≤Σdeg². Folglich e≤N_s²/4.

Für jedes vorhandene Dreieck ist die Zahl gemeinsamer guter **Nachbarn im ganzen q-System** mindestens q−3−3d, unabhängig davon, wieviele Sterne überhaupt zur Auswahl N_s gehören. Daher genügen

```
(D5),  q−3−3d > 2p−4                                  (D6)
```

für D1/D2 mit b≥q−⌊3d/2⌋. Falls das ausgewählte Tripel alte gemeinsame Achsen enthält, sind diese auch K-linear; sonst bestimmt D1 eine neue kohärente Markierung. Für vollständige Starrheit genügt zusätzlich

```
q−floor(3d/2)>2p−2+d                                   (D7)
```

und die lokale Dichte aller Außensterne. Gegenüber Satz I verschwinden damit 4d+3d samt Verlust p−2, gegenüber A* zudem die doppelte Ankerselektion. Man braucht nur die gegenseitig guten Dreiecke und deren gemeinsame ausgehende Nachbarn. In der alten Aufgabe mit vorgegebenen zwei Achsen kann man N_s=q−2 setzen; ohne Achsenannahme direkt N_s=q. (D5) funktioniert auch für kleinere N_s. Für variierende d_i lässt sich die tatsächliche Summe über die drei Sterne verwenden.

Bei r Reguluswechseln ist d≤r(p+1), unabhängig von den Markierungen (Ü/H: höchstens r(p+1) neue Komponenten außerhalb des ursprünglichen regulären Trägers). Folgende Schwellen sind **hinreichend**, nicht als optimal beansprucht:

| Lage, r≤ | vorheriger Satz I/A*: gemeinsamer Träger | vorher: vollständige Starrheit | D1–D3/R⁺: beides |
|---|---:|---:|---:|
| 1, feste gemeinsame Achsen | p≥11 | p≥13 | **p≥7** |
| 2, feste gemeinsame Achsen | p≥19 | p≥23 | **p≥11** |
| 1, beliebige Markierung | p≥13 | p≥17 | **p≥7** |
| 2, beliebige Markierung | p≥23 | p≥29 | **p≥11** |

Direkte Werte für N_s=q (H/N):

| p,r | untere Kantenanzahl / Mantel | gemeinsame Nachbarn, untere Schranke / Ausschlusspreis | Blockschranke / außen nötig |
|---|---|---|---|
| 5,1 | 150 / 156 | 4 / 6 | 16 / >14 |
| 7,1 | 784 / 600 | 22 / 10 | 37 / >20 |
| 7,2 | 392 / 600 | 0 / 10 (rohe Schranke −2) | 25 / >28 |
| 11,2 | 4356 / 3660 | 46 / 18 | 85 / >44 |

Die Blockschranke in Zeilen mit nicht erfülltem D5/D6 ist **nur bei gefundenem kompatiblem Dreieck** gültig. Für r=1,p≥7 und r=2,p≥11 gelten alle drei Bedingungen auch mit N_s=q−2: z.B. genügt für D5 N_s>4d+2; die drei quadratischen Ungleichungen wachsen ab den jeweiligen Primzahlschwellen streng. Die vollständige Starrheit ist eine Aussage über echte additive Fastebenen unter den lokal regulären Dichteannahmen; bei einer tatsächlich nichtregulären Sternspreizung ergibt sich der Widerspruch. Eine Folgerung auf einen ganzen Stärke-5-Code verlangt die Anwendung in allen nötigen Fastebenen (vgl. S5/RA, Nr. 358/403). Hier kein unbedingter neuer MDS-Ausschluss.

## 5. Satz S: Gegenreguli erzwingen einen gemeinsamen alternativen Träger

Die folgenden lokalen Sätze nutzen nur zwei echte Reguluswechsel, nicht die Klassifikation von Translationsebenen. Sie ermöglichen die zusätzliche Reduktion bei p=7. Regulus bedeutet die p+1 Linien einer der zwei Scharen einer hyperbolischen Quadrik in PG(3,p). Drei paarweise windschiefe Linien bestimmen ihren Regulus eindeutig; in einer regulären Spreizung liegen mit jedem solchen Tripel alle p+1 Komponenten des Regulus. Im Modell K² sind diese Reguli genau die Fₚ-Baer-Teilgeraden in PG(1,K): Nach K-projektiver Normierung von drei Komponenten auf 0,∞,1 sind es Fₚ∪{∞} (die Gegenlinien sind die zu diesen drei Linien inzidenten Transversalen). Diese Beschreibung genügt im Folgenden.

### 5.1 Zwei Wechsel sind disjunkte Reguli des Originals [H]

Sei R₀ regulär. Nach Wechsel eines Regulus U liegt die neue Spreizung in `(R₀\U) ∪ U^op`. Hat ein zweiter auswechselbarer Regulus V mindestens drei Komponenten in R₀, liegt er ganz in R₀ und ist zu U disjunkt. Andernfalls enthält er mindestens p−1 Komponenten aus U^op. Für p≥5 sind das mehr als zwei; die Eindeutigkeit des Regulus durch drei Linien erzwingt V=U^op. Dann hebt der zweite Wechsel den ersten auf. Damit genügen für zwei nicht aufgehobene Wechsel stets zwei disjunkte ursprüngliche Reguli U,V (die Gegenreguli belegen dieselben Punktmengen wie ihre Originale, die disjunkt sind).

### 5.2 Stabilisator eines Gegenregulus [H/N]

In K² kann man U per K-projektiver Transformation zu der Norm-Baergeraden `Norm(c)=ν` (ν∈Fₚ*) machen. Normkreise sind Baer-Teilgeraden: der Möbius-Ausdruck `(t−θ)/(t+θ)` für t∈Fₚ∪{∞} durchläuft Norm 1, ein Faktor mit Norm ν skaliert auf ν. Der Gegenregulus hat die p+1 Linien

```
L_c^op = {(x,c bar(x)):x∈K}, Norm(c)=ν.
```

Denn jede solche Linie trifft genau alle ursprünglichen K-Linien mit Steigungen der Norm ν (die Quotienten bar(x)/x durchlaufen Norm 1), und die Gegenlinien sind paarweise disjunkt. Betrachte einen beliebigen Fₚ-linearen Operator auf K², in seiner eindeutigen Zerlegung T=M+B F, F=komponentenweise Konjugation; M,B sind 2×2-Matrizen über K. Eindeutigkeit folgt aus den zwei Fₚ-linear unabhängigen Abbildungen x↦x und x↦bar(x) je K-Koordinate. T lässt alle Gegenlinien invariant genau dann, wenn für alle c der Norm ν

```
m21+b22 bar(c) = ν bar(m12)+c bar(b11),
m22 c+b21 = c bar(m11)+c² bar(b12).                    (S1)
```

Die zweite Gleichung ist ein Polynom vom Grad≤2 auf p+1>2 Punkten, also b12=b21=0 und m22=bar(m11). Die erste sagt, dass eine Fₚ-lineare Funktion von c auf dem Kreis konstant ist. Da der p+1-Punkte-Kreis nicht in einer Fₚ-Geraden (p Punkte) liegt, muss diese Funktion null sein. Daraus b22=b11=0 sowie m21=ν bar(m12). Also exakt

```
T = [[a,b],[ν bar(b),bar(a)]]  über K.                  (S2)
```

Insbesondere ist **jeder** Stabilisatoroperator K-linear; die Stabilisatoralgebra hat Fₚ-Dimension 4. Enthält eine andere reguläre Spreizung R' den Gegenregulus, so hat ihr Körper einen Operator T²=ηI für einen Nonsquare η. Nach (S2) ist T K-linear und nicht K-skalar (ein skalares Element in S2 liegt in Fₚ). Über K hat T zwei verschiedene Eigenwerte ±√η, also genau zwei K-Eigenlinien. Das sind exakt die zwei gemeinsamen Komponenten von R' und R₀. In diesen K-Achsen ist T=diag(θ,−θ) (Skalierung von θ unerheblich), somit besteht R' aus den Graphen von x↦c bar(x) und den zwei gemeinsamen Achsen. Jeder weitere Gegenregulus von R₀, der ganz in R' enthalten ist, muss in **denselben** Achsen ein Normkreis sein: Eine Gegenlinie mit Koeffizient c trifft genau die K-Linien der Norm Norm(c); das ist der ursprüngliche Regulus, der zu allen Linien des Gegenregulus gemeinsam gehört. Gleiche Originale erzwingen also gleiche Normwerte. Diese Folgerung gilt für beliebige reguläre Träger, nicht nur für eine standardmäßig markierte André-Spreizung.

### 5.3 Jede disjunkte Paarung besitzt einen gemeinsamen alternativen Körper [H/N]

Wähle einen Punkt von PG(1,K) außerhalb U∪V (existent, q+1>2(p+1)) und sende ihn auf ∞. Beide Baergeraden sind jetzt endliche Kreise, also durch Normgleichungen beschreibbar. Dies folgt z.B. aus dem Möbius-Urbild von Fₚ∪{∞}: nach Kreuzmultiplikation entsteht eine hermitesche Gleichung `A z bar(z)+B z+bar(B) bar(z)+C=0`, A,C∈Fₚ; A≠0, weil ∞ nicht dazugehört, und quadratische Ergänzung ergibt eine Norm mit Nichtnullradius. Nach Translation und Skalierung seien U:`Norm(z)=ν`, V:`Norm(z−s)=μ`. Für s=0 sind beide gegenüberliegenden Reguli bereits in demselben Frobenius-Träger. Für s≠0 setze D=Norm(s) und

```
Δ = (ν−μ+D)²−4νD.
```

Ein gemeinsamer Punkt entspricht einem w=z bar(s)∈K mit Norm(w)=νD und Spur(w)=ν−μ+D. Existenz gilt genau für Δ=0 oder einen Nonsquare Δ; bei nichtnulligem Quadrat hätten beide Wurzeln in Fₚ verschiedene Werte, könnten aber nicht konjugiert sein. **Disjunktheit bedeutet also Δ∈(Fₚ*)².**

Der gemeinsame Stabilisator beider Gegenreguli ergibt sich aus (S2) und Konjugation mit `(x,y)↦(x,y+s x)`. Für a=r+tθ, b=w θ/s (r,t,w∈Fₚ) sind die beiden Bedingungen

```
trace(sb)=0,
(ν−μ+D) bar(b)+(bar(a)−a)s=0,
t=−w(ν−μ+D)/(2D).
```

Zur Kontrolle: Die konjugierte K-Matrix hat obere Diagonale a+bs und untere Diagonale bar(a)−sb, sowie linken unteren Eintrag ν bar(b)+(bar(a)−a)s−bs². Abgleich mit (S2) für μ gibt exakt die zwei Gleichungen. Setze r=0. Für diese spurfreie Matrix ist

```
T² = N w² Δ/(4D²) · I.
```

Wähle w=2D/√Δ. Dann T²=NI irreduzibel über Fₚ. Die reguläre Spreizung seiner K'-Linien enthält beide Gegenreguli. Nach §5.2 besitzt sie in R₀ genau zwei Eigenlinien, und beide ursprünglichen Reguli sind in diesen gemeinsamen Achsen Normkreise. Somit ist **jede zweifache Regulus-Ersetzung einer regulären Spreizung in geeigneter Markierung eine zweiklassige André-Ersetzung**. Insbesondere liegen die vollständigen Komponenten in der Vereinigung zweier regulärer Spreizungen (auch die beiden gemeinsamen Achsen). Der scheinbar schwierigere Fall zweier verschieden zentrierter disjunkter Kreise ist kein dritter Trägertyp. Das wird im Prüfer mit einer solchen konkreten Lage und sämtlichen kleinen Kreisparametern gegengetestet. Keine Klassifikation aller PG(3,p)-Spreizungen ist nötig.

### 5.4 Scharfe grobe Schnittgrenze [H]

Sei S eine beliebige reguläre Spreizung, S≠R₀, und R die durch zwei nicht aufgehobene Wechsel entstandene Spreizung. Falls S von keinem Gegenregulus drei Komponenten enthält, kann sie je höchstens zwei daraus enthalten. Verschiedene reguläre Spreizungen schneiden sich in höchstens p+1 Komponenten (Ü/H: Normierung dreier gemeinsamer Komponenten auf Achsen und I, dann Schnitt zweier verschiedener 2D-Körper = Fₚ I). Also |S∩R|≤p+5. Enthält S drei Komponenten eines Gegenregulus, so enthält sie den ganzen Regulus und nach S2 exakt zwei K-Linien von R₀. Enthält sie aus dem zweiten höchstens zwei, wieder ≤2+(p+1)+2=p+5. Andernfalls enthält S beide vollständig. In geeigneter gemeinsamer Achsenmarkierung enthält S die Gegenreguli zweier verschiedener Normwerte, daher ist S genau der alternative Träger aus §5.3: zwei verschiedene reguläre Spreizungen könnten nicht 2(p+1)>p+1 gemeinsame Komponenten enthalten. Dann |S∩R|≤2(p+1)+2=2p+4, tatsächlich Gleichheit (die gemeinsamen Achsen liegen in keinem der Originalreguli). Somit gilt

```
S≠R₀ ⇒ |S∩R|≤p+5 oder S=alternativer Träger mit 2p+4.   (S3)
```

Bei einem Wechsel ist die analoge Grenze p+3: ohne ganzen Gegenregulus ≤p+1+2, mit diesem ≤2+(p+1). Diese Schranken beziehen sich auf *vollständige* Spreizungen (sichtbar höchstens ebenso groß). Sie sind invariant unter Markierungswechseln. Keine Aussage über beliebige Spreizungen mit drei und mehr Ableitungen.

## 6. Ordnung 49: genaue verbleibende Hürde

[H] Sei p=7, q=49; jede tatsächliche Sternspreizung entstehe durch ≤2 Wechsel aus einem ausgewählten ursprünglichen regulären Träger (den nenne ich hier dominant). Daher d_i≤16 und S3 für jeden Stern. Alle Aussagen beziehen sich auf diese *Familienannahme*, nicht auf beliebige Ebenen der Ordnung 49.

**Dreieckskriterium:** Drei kompatible passende dominante Sterne ergeben nach D4 mindestens b=49−⌊3·16/2⌋=25 K-Linien. Die zwei regulären Träger in §5.3 decken jede andere Sternspreizung. R⁺ gibt b≤4p−4=24 für jeden Außenstern, Widerspruch. Also ist die ganze Fastebene K-linear. Insbesondere genügt ein gegenseitig gutes Dreieck mit **≥11** gemeinsamen guten Nachbarn (D1), oder ein direkt nachgeprüftes kompatibles Dreieck ohne Anzahlbedingung. Für ein beliebiges kompatibles Dreieck bedeutet dies, dass die drei Paar-Kompatibilitäten mit derselben K-Struktur realisiert sind. Bei einem gegenseitig guten Dreieck ist das äquivalent zur Gleichheit in der gemeinsamen Dreiachsengauge, sofern es einen gemeinsamen vierten guten Index hat (*direkte* gemeinsame K-Struktur ist stets ein ausreichender Test; diese letztere Form ist auch ohne vierten Index sicher).

**Paarkriterium:** Ein kompatibles dominantes Paar erzeugt b≥17. Hat es mindestens 18 gemeinsame gute Nachbarn oder d_a+d_b≤29, dann b≥20. Wegen S3 kann kein im Block induzierter regulärer Quotient mit b−1≥19 sichtbaren Komponenten von R₀ verschieden sein (maximal 18). Somit passen alle b Sterne. D4 mit t=b gibt b(34−b)≤49. Für 20≤b≤32 ist die linke Seite mindestens 64>49, also b≥33. Nun R⁺ (sogar mit nur d≤16) und volle Starrheit. Dies ist ein konkretes, rein lokales Paar-/Dreieckskriterium für Ordnung 49 anstelle des globalen Katalogs.

**Falls ein kompatibles Paar existiert, aber kein Ausschluss:** b∈{17,18,19}; genau zwei Blocksterne passen dominant, denn bei dreien wäre b≥25. Für jeden der b−2 restlichen Sterne ist der induzierte Träger verschieden vom dominanten, hat aber mindestens b−1≥16 sichtbare Komponenten. Weil p+5=12, erzwingt S3: Dieser Stern ist tatsächlich zweifach gewechselt (nicht Hall, nicht regulär), und der K-Träger ist genau sein alternativer regulärer Träger. Bei b=17 sind sämtliche 32 Außenpunkte schon von den zwei dominanten passenden Sternen mit je 16 guten Anschlüssen aufgeteilt; kein weiterer Blockstern sieht irgendeinen Außenpunkt im durch K induzierten Träger. Da dieser alternative Träger in der vollständigen Spreizung genau 18 Komponenten hat, sind bei allen 15 alternativen Sternen beide Löcher in ihm (nicht notwendig seine zwei ausgezeichneten Achsen). Bei b=18 stehen den 16 alternativen Sternen insgesamt höchstens ein guter Außenanschluss zur Verfügung, weil die zwei dominanten Sterne je mindestens 15 der 31 Außenpunkte verbrauchen. Bei b=19 sind bei allen 17 alternativen Sternen sämtliche 18 Komponenten des alternativen Trägers sichtbar, also kein Loch darin. Das ist der kleine strukturelle Rest nach Auffinden eines passenden Paars, kein Ausschluss dieses Rests.

**Wo die unbedingte Herleitung hängt:** Bei d=16 reicht die untere Zahl gegenseitig guter Kanten 392 nicht über die Mantel-Grenze 600 hinaus. Auch die grobe Dreifachschnittuntergrenze fällt auf 0. Selbst die reine gerichtete Dichte mit zwei Farben erzwingt kein lokal einfarbiges Dreieck. Der Prüfer baut eine abstrakte 49-Knoten-Gegenprobe: Teile 24+25, orientiere die Kanten innerhalb jeder Gruppe als fast reguläres Turnier mit je einem Minderheitsende, markiere vier zyklische Paarungen zwischen den Gruppen an beiden Enden minoritär, übrige Kreuzkanten an beiden majoritär. Je Stern ≤16 Minderheitsanschlüsse, 504 gegenseitig majoritäre Kanten. Für jede Kante liegen ihre gewählten Farbkopien auf zwei verschiedenen Seiten einer festen Bipartition; daher kein Dreieck, das an jedem Eck dieselbe lokale Farbe verwendet. **Dies ist nur eine Graphrelaxierung**, keine echte Matrixnormalform oder Spreizung; insbesondere modelliert sie keine eventuell sichtbaren gemeinsamen Achsen. Sie zeigt exakt, warum Dichtezahlen allein nicht genügen, nicht, dass die geometrische Erzwingung falsch wäre.

[V] Die nächste Aufgabe müsste die echte DD-Geometrie gegen diese Graphrelaxierung einsetzen (oder die gemischten MR k=2,3/W auf den obigen b=17–19-Rest). Ein konkretes Ziel wäre zu zeigen, dass der am Block induzierte alternative Träger an mindestens einem der 15–17 Sternen nicht alle geforderten Normkreise tragen kann. Alternativ: in einer echten Fastebene ein kompatibles Dreieck der drei dominanten Träger erzwingen, oder ein kompatibles Paar mit |G_a∩G_b|≥18. Ohne einen solchen Eingang bleibt Ordnung 49 bei zwei Wechseln offen. Kein neuer Angriff auf die André-Kappenregister.

## 7. Prüfer (Belegart N)

`density.py` benutzt die modularen Gauß- und Feldroutinen aus meinem früheren, im Nachtrag 388 archivierten Prüfer (`base.py`, `check.py`). Die neuen Tests werden ohne fremde Kappenregister oder Ebenenkataloge durchgeführt. Sämtliche Rechnungen exakt über Fₚ, keine Fließkommaentscheidungen. Die Referenz gibt auch die 2×2-Matrizen der echten inkompatiblen Teilzeugen aus.

| Test | p=5 | p=7 |
|---|---:|---:|
| echte lokale q-Fastebene, DD-Tripel in gemeinsamer Chartkarte | 1.771 | 16.215 |
| echte q-Pseudoarc K-Parabel, literal 6×6-Tripel; 14 beliebige Dreiachsengauges mit unabhängig geänderten Basisvektoren | 2.300 | 18.424 |
| drei echte gekoppelte RS-Familien (Länge q+1, **drei** Löcher); CT/W | 1.386 / 2.520 | 6.210 / 11.880 |
| MR-Stichproben in denselben RS-Familien k=1,2,3 | 300/300/100 | 300/300/100 |
| Unterkörperzahl; geordnete verschiedene Dreierfelder abhängig/unabhängig | 10; 60/660 | 21; 672/7308 |
| maximale Anzahl Skalarstützen eines Produkttyps (exakte DFS) | 3 | 5 |
| echte inkompatible partielle Dreisterne: Komponenten / literal Tripel | 8/56 | 9/84 |
| R⁺-Fasergrößen (je nonsquare N′), 30 unabhängige affine Karten | 1,1,6,6,6 | 1,1,8,8,8,8,8 |
| Stabilisator eines Gegenregulus, Dimension; alle möglichen T²=NI in dieser Algebra | 4; 20 | 4; 42 |
| Kreispaare mit unterschiedlichem Zentrum zu Norm1: disjunkt / tangential / zweifach getroffen | 18/18/60 | 80/40/168 |
| Zahl gemeinsamer irreduzibler Operatoren (Vorzeichen ±) | 2/0/0 | 2/0/0 |

Der Unterkörpertabelle liegt nur die Suche nach spurfreien T²=NI (p³ Kandidaten) zugrunde. Die Produktprobe bestimmt die projektiven Muster nach einem einfachen Lookup, keine Spreizungsaufzählung. Im Regulus-Test werden die linearen Stabilitätsgleichungen `R+SM−MP−MQM=0` für T in vier 2×2-Blöcken unabhängig aufgebaut: Rang 12 von 16 Unbekannten, auch nach Hinzufügen der K-Kommutatorgleichungen. Die p⁴ Elemente der resultierenden Algebra S2 werden für T²=NI explizit geprüft. Alle 20 bzw. 42 irreduziblen Operatoren lassen exakt zwei Originalkomponenten invariant. Die zweite Kreisfamilie wird nur auf diese bereits bestimmten Operatoren geprüft. Konkrete abgeleitete Spreizungen bei beiden Primzahlen werden literal mit paarweise invertierbaren Differenzen kontrolliert. **Wichtig:** Verschiedene Kreismittelpunkte sind kein Gegenbeispiel zur Koaxialität; der unterschiedliche-Zentren-Test findet genau zwei gemeinsame irreduzible Operatoren bei disjunkten Kreisen, wie die Herleitung verlangt.

Gegenproben: (i) inkompatible echte partielle Dreiernormalformen, die trotz drei lokal regulärer Träger nicht gemeinsam körperlinear sind; (ii) quadratischer statt nichtquadratischer N′ in R⁺ hat keine Einzelfasern und q+p Kandidaten, ist also keine reguläre Graphmenge; (iii) schneidende/tangentiale statt disjunkter Normkreise haben keinen gemeinsamen irreduziblen Operator; (iv) die abstrakte Zweifarb-Graphrelaxierung verhindert alle kohärenten Dreiecke. Das sind keine Gegenbeispiele zum hypothetischen vollen Stärke-5-Code. Insbesondere ist der echte RS-Code der Länge q+1 nicht heimlich ein Code der Länge q+2.

Reproduktion: `sh run.sh` (POSIX, Python3-Standardbibliothek, kein Netzwerk). SHA256SUMS werden geprüft, die gesamte Ausgabe byteweise gegen `ref.txt` verglichen. PYTHONSAFEPATH wird im Lauf gesetzt und der Skriptordner ausdrücklich für eigene Module ergänzt. Keine Zeiten in der Referenz.

Eigener Vollreplay mit gesetztem PYTHONSAFEPATH: Rückgabecode 0, Referenz und SHA256SUMS identisch; 3,06 s (nur hier, nicht in der Referenz).
