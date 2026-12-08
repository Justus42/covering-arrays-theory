# RS-RATIONAL – explizites Rang-Array aus Reed–Solomon-Paaren

**Status C – Entwicklerbericht, ungeprüft; Abnahme durch Claude ausstehend.**  
**Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit `e0dd1e3131718760a23b7207d1c859ba069f871b` (08.12.2026).  
**Auftrag:** `docs/fernziel/AUFTRAG_R3_RS_RATIONAL.md`. Gelesene Begleitstellen: `IDEEN_R3R4_BEWERTUNG_CLAUDE.md` §§2.1, 2.3, 2.6 sowie `ideen/r3r4_rs_rational.txt`, jeweils unter `docs/fernziel/` am selben Commit. Keine weiteren inhaltlichen Quellen, keine Suchläufe, keine Repo-Änderung.

**Ergebnis:** Teil 1 schließt vollständig in einem Durchgang. Die Kandidatenformel und die disjunkte Kugelzerlegung gelten einschließlich projektiver Auswertung. Für die gleichmäßige Überschussschranke genügt die explizite Konstante **c = 4**. Teil 2 folgt; Teil 3 bleibt ausdrücklich Einschätzung (D). Die Belegart „B“ bezeichnet nachfolgend einen hier ausgeschriebenen mathematischen Beweis, nicht dessen externe Abnahme.

## 1. Satz und Beweis (Belegart B)

**Satz 1.** Sei `s` eine Primzahlpotenz, `K = F_s`, `q = s+1`, `k ≥ 2`, `t = 2k−1`, `n = 2k+1 ≤ s+1`. Seien `a_1,…,a_n` paarweise verschiedene Punkte von `P¹(K)`. Identifiziere die `q` Symbole mit den eindimensionalen Unterräumen von `K²`. Dann ist das im Auftrag definierte Rang-Array `A` ein `CA(F; t,n,q)` mit

```
F = |A| = Σ_{e=0}^{k−1} binom(n,e) s^e (s^{t−2e}+1).
```

Es ist die disjunkte Vereinigung der Hamming-Kugeln um die Wertewörter sämtlicher über `K` definierter rationaler Abbildungen `φ : P¹ → P¹` vom Grad `d ≤ k−1`, jeweils mit Radius `k−1−d`. Ferner gilt

```
0 ≤ F − q^t ≤ (2+4/q) q^{t−1}.
```

### 1.1 Projektiver Rahmen, einschließlich Unendlich

Wir schreiben `V_d = K[X,Y]_d` für die homogenen Formen vom Grad `d ≥ 0`, `dim V_d=d+1`; der Nullpolynom ist stets zugelassen. Setze `V_d=0` für `d<0`. Wähle für jedes `a_i` einen beliebigen von null verschiedenen Repräsentanten in `K²` und werte Formen daran aus.

Ein gewöhnliches Polynom `f(z)` vom Grad `< k` wird als `Y^{k−1} f(X/Y)` homogenisiert. Am Punkt `[1:0]` ist der Auswertungswert der Koeffizient von `z^{k−1}`, nicht eine naive Einsetzung von ∞. Änderungen des Repräsentanten multiplizieren beide Komponenten eines Paares vom Grad `k−1` mit demselben von null verschiedenen Skalar; die projektive Richtung und die Nullstellen bleiben unverändert.

Die skalare Auswertung `E: V_{k−1} → K^n` ist injektiv: Eine von null verschiedene binäre Form vom Grad `k−1` besitzt höchstens `k−1` verschiedene projektive Nullstellen. Damit ist der Kerncode `C` die Auswertung von `V_{k−1} ⊕ V_{k−1}`, mit Dimension `2k`. Für eine Prüfmatrix `H` von `E(V_{k−1})`, Spalten `h_i`, ist ein Wort `b` genau dann im Rang-Array, wenn die Matrix mit Spalten `(u_{b_i,1} h_i, u_{b_i,2} h_i)` einen nichttrivialen Kern besitzt: Die Kernkoeffizienten `λ_i` sind genau die Skalarmultiplikatoren in `(f(a_i),g(a_i))=λ_i u_{b_i}`. Injektivität der Auswertung und `u_{b_i}≠0` sichern die Nichttrivialität in beiden Richtungen.

Das gilt auch bei `n=s+1` und in Charakteristik 2. Es werden weder Division durch 2 noch affine Koordinaten für sämtliche Punkte benötigt.

### 1.2 Lemma 2: Zählung reduzierter rationaler Abbildungen (B; Teil 1a)

Eine rationale Abbildung vom Grad `d` ist ein Paar `(p,r)` homogener Formen vom Grad `d`, nicht beide null, ohne gemeinsamen nichtkonstanten homogenen Faktor, modulo gemeinsamer Multiplikation mit `K*`. Für `d=0` sind dies die `s+1` konstanten Abbildungen. Für `d≥1` lautet die Anzahl

```
N_d = s^{2d+1} − s^{2d−1};       N_0 = s+1.
```

**Beweis.** Jedes nichttriviale Paar homogener Formen vom Grad `m` besitzt einen homogenen größten gemeinsamen Teiler, eindeutig bis auf Skalar. Ist eine Komponente null, ist der ggT die andere Komponente; das reduzierte Paar ist dann konstant. Durch Herausdividieren des ggT entsteht ein reduziertes Paar vom Grad `m−e`, wobei `e` der ggT-Grad ist. Die Zerlegung ist eindeutig auf den jeweiligen projektiven Klassen. Umgekehrt ergeben eine Klasse eines von null verschiedenen homogenen Faktors und eine reduzierte Paarklasse durch Multiplikation genau eine Paarklasse.

Die Anzahlen aller Paarklassen und aller Faktorklassen sind

```
P_m = (s^{2m+2}−1)/(s−1),   H_e = (s^{e+1}−1)/(s−1).
```

Also `P_m = Σ_{e=0}^m H_e N_{m−e}`. Als formale Potenzreihen:

```
P(z) = (s+1)/[(1−s²z)(1−z)],
H(z) = 1/[(1−sz)(1−z)],
N(z) = P(z)/H(z) = (s+1)(1−sz)/(1−s²z).
```

Koeffizientenvergleich liefert die behaupteten Zahlen. Insbesondere ergibt die Teleskopsumme für jedes `D≥0`

```
Σ_{d=0}^D N_d = s^{2D+1}+1.                  (1)
```

Die Zählung ist die von Abbildungen als rationalen Funktionen, nicht die von beliebigen Funktionen auf der endlichen Punktmenge. Zwei reduzierte Paare repräsentieren dieselbe rationale Abbildung genau bei gemeinsamer skalaren Multiplikation: Die verschwindende Kreuzdeterminante und die Teilerfremdheit erzwingen dies. Gemeinsame geometrische Nullstellen sind bei Formen über `K` genau durch einen gemeinsamen nichtkonstanten Faktor detektierbar. ∎

### 1.3 Lemma 3: Disjunktheit der Kugeln (B; Teil 1b)

Für eine reduzierte Abbildung `φ=[p:r]` vom Grad `d≤k−1` sei `v_φ=([p(a_i):r(a_i)])_i` und `B_φ` die Hamming-Kugel um `v_φ` vom Radius `k−1−d`. Die Auswertung ist an jedem Punkt wohldefiniert.

Für verschiedene Abbildungen `φ=[p:r]`, `ψ=[p':r']` der Grade `d,d'` ist `pr'−rp'` eine von null verschiedene homogene Form vom Grad `d+d'`. Daher stimmen ihre Wertewörter an höchstens `d+d'` der Auswertungspunkte überein. Es folgt

```
d_H(v_φ,v_ψ) ≥ n−d−d'
                = (k−1−d)+(k−1−d')+3.
```

Die Dreiecksungleichung schließt sogar einen Abstand von weniger als 3 zwischen den beiden Kugeln aus. Insbesondere sind ihre Zentren verschieden und die Kugeln paarweise disjunkt. Das Argument zählt auch die projektive Nullstelle im Unendlichen korrekt. ∎

### 1.4 Lemma 4: Exakte Kugelvereinigung (B; Teil 1c)

**Richtung `A ⊆ ⋃ B_φ`.** Sei `b∈A`, bezeugt durch ein nichttriviales Paar `(f,g)∈V_{k−1}²`. Schreibe `(f,g)=h(p,r)` mit ggT `h` vom Grad `e` und reduziertem Paar `(p,r)` vom Grad `d=k−1−e`. An jeder Stelle, an der `h(a_i)≠0`, muss `b_i` mit der Richtung von `(p(a_i),r(a_i))` übereinstimmen. Es gibt höchstens `e` Stellen mit `h(a_i)=0`. Also `d_H(b,v_φ)≤e` und `b∈B_φ`.

**Richtung `⋃ B_φ ⊆ A`.** Sei `b∈B_φ`, `φ=[p:r]` vom Grad `d`. Die Fehlstellenmenge `J` hat Größe `j≤k−1−d`. Für jede Fehlstelle wähle eine homogene lineare Form `ℓ_i`, die dort verschwindet. Ergänze das Produkt `∏_{i∈J}ℓ_i` durch eine beliebige von null verschiedene homogene Form vom Grad `k−1−d−j` (beispielsweise eine Potenz einer linearen Form). Das resultierende `h` ist nicht null und hat Grad `k−1−d`. Dann ist `(hp,hr)` ein nichttriviales Paar vom Grad `k−1`, das an den Fehlstellen null ist und an allen übrigen Stellen in der verlangten Richtung liegt. Zusätzliche Nullstellen sind unschädlich. Am Punkt `[1:0]` kann insbesondere `ℓ_i=Y` gewählt werden.

Damit ist `A=⨆_φ B_φ` nach Lemma 3. ∎

### 1.5 Korollar 5: Größenformel (B; Teil 1d)

Eine Hamming-Kugel vom Radius `r` im `q`-ären Hamming-Raum der Länge `n` hat Größe `Σ_{e=0}^r binom(n,e)(q−1)^e`. Mit Lemma 3, Lemma 4 und (1) folgt durch Vertauschung der endlichen Summen

```
F = Σ_{d=0}^{k−1} N_d Σ_{e=0}^{k−1−d} binom(n,e)s^e
  = Σ_{e=0}^{k−1} binom(n,e)s^e Σ_{d=0}^{k−1−e}N_d
  = Σ_{e=0}^{k−1} binom(n,e)s^e (s^{2k−1−2e}+1).
```

Dies ist genau die Kandidatenformel. ∎

### 1.6 Lemma 6: Covering-Stärke t (B; Teil 1e)

Fixiere beliebige `t=2k−1` verschiedene Koordinaten und beliebige vorgeschriebene Richtungen in diesen Koordinaten. Jede Richtungsbedingung ist eine homogene lineare Gleichung in den `2k` Koeffizienten des Paares `(f,g)`. Somit gibt es unabhängig von der Wahl der Richtungen eine nichttriviale Lösung. Auf den beiden noch nicht vorgeschriebenen Koordinaten wähle das Symbol als Richtung des Auswertungsvektors, wenn dieser nicht null ist, und sonst beliebig. Das so erhaltene Wort gehört per Definition zu `A` und setzt das vorgegebene Teilwort fort.

Also besitzt `A` Stärke mindestens `t`, und `F≥q^t` durch Projektion auf `t` Koordinaten. Stärke `t+1` ist ausgeschlossen: Die unten bewiesene Schranke `F≤q^n/s²` und `s≥4` liefern `F/q^{t+1}≤q/s²<1`. Damit ist auch die exakte Stärke `t` gezeigt, falls „Stärke t“ in diesem engeren Sinn gelesen wird. ∎

### 1.7 Lemma 7: Gleichmäßige Schranke mit c=4 (B; Teil 1f)

Der folgende Vergleich ist rein algebraisch und benötigt keine Abschätzung einer Binomialverteilung. Schreibe `t=n−2=2k−1`. Aus Korollar 5:

```
F = Σ_{e=0}^{k−1} binom(n,e)s^{t−e}
  + Σ_{e=0}^{k−1} binom(n,e)s^e.                (2)
```

Für jedes `e=0,…,k−1` setze `j=t−e`. Dann `k≤j≤t`, und die in der ersten Summe fehlende Binomialkomponente mit Index `j` hat denselben Faktor `s^e` wie der zweite Summand mit Index `e`. Ihr Koeffizient ist größer:

```
binom(n,j)=binom(n,e+2) ≥ binom(n,e).
```

Denn `(n−e)(n−e−1) ≥ (e+1)(e+2)` für `e≤k−1`, sogar strikt. Somit werden sämtliche Summanden der zweiten Summe durch verschiedene fehlende Summanden der ersten dominiert. Die letzten Indizes `t+1,t+2` sind ebenfalls positiv. Es folgt

```
F ≤ Σ_{j=0}^n binom(n,j) s^{t−j}
  = s^t(1+1/s)^n
  = q^n/s².                                  (3)
```

Daraus ergibt sich exakt

```
(F−q^t)/q^{t−1} ≤ q(q²/s²−1)
                 = 2 + 3/s + 1/s²
                 = 2 + (3+4/s+1/s²)/q.
```

Für `s≥5` ist `3+4/s+1/s²≤3.84<4`. Für `s=4` ist wegen `5≤n≤5` ausschließlich `k=2` zulässig. Direkt aus der Formel ergibt sich für `k=2` (jedes zulässige `s`)

```
F = s³+1+5s(s+1) = q³+2q²−2q.
```

Insbesondere bei `s=4`, `q=5`, gilt `F=165` und `(F−q³)/q²=40/25=1.6`. Für `s=2,3` gibt es keine zulässigen Parameter. Damit gilt die beanspruchte Schranke mit `c=4` für alle zulässigen Parameter, ohne Abhängigkeit von `k` und auch bei `n=s+1`. ∎

### 1.8 Zusatz: Mechanismus des Klassenminimums S_min (B)

Dieser kurze Abgleich erklärt die in den freigegebenen Quellen beobachtete Gleichheit, ohne irgendeine Minimalitätsaussage über `|A|` zu benötigen. Für `J⊆[n]` mit `j=|J|` müssen beide Komponenten des Paars für die Verkürzung `C_J` durch das Produkt der `j` verschiedenen linearen Nullstellenfaktoren teilbar sein. Folglich

```
dim C_J = 2 max(0,k−j) = max(0,2k−2j).
```

Das ist genau die Dimensionsuntergrenze aus §2.1 der Bewertung (`r=2`, `n−r+1=2k`). Die dortige Identität `S(C)=Σ_J s^{|J|}|P(C_J)|` liefert daher `S(C)=S_min`. Der Gewinn entsteht durch die Mehrfachbezeugung von Wörtern, nicht durch eine Verbesserung von `S_min`.

Genauer: Für ein Wort in der eindeutigen Kugel um `φ` vom Grad `d`, mit `j` Fehlstellen, bilden sämtliche Bezeuger genau die Paare `h(p,r)`, bei denen `h` vom Grad `k−1−d` an den `j` Fehlstellen verschwindet (einschließlich Nullbezeuger). Die Eindeutigkeit der Kugel erzwingt die Richtung des reduzierten Paars; die Teilbarkeit durch `p,r` folgt aus der teilerfremden Darstellung. Die Kerndimension ist also `k−d−j`. Hieraus folgt z.B. für `k=3` die Anzahl `q` mit Kerndimension 3 und `N_1+qns` mit Kerndimension 2, passend zur Struktur des Zeugenfilters.

## 2. Einordnung und vorhergesagte Zellen (B)

**Aussage 8 (CAN).** Für `q=s+1` mit `s` einer Primzahlpotenz und `t` ungerade, `3≤t≤q−2`, folgt

```
CAN(t,t+2,q) ≤ F ≤ q^t+(2+4/q)q^{t−1}.
```

Die Ungleichung gilt auch, wenn `q` selbst eine Primzahlpotenz ist, ist dann aber als CAN-Obergrenze nicht konkurrenzfähig: In diesem Bereich liefert ein Reed–Solomon-OA über `F_q` mit `q^t` Zeilen bereits `Δ=0` (Auswertung von Polynomen vom Grad `<t` auf `t+2≤q` verschiedenen Punkten; jede `t`-Teilprojektion ist bijektiv). Als nichttriviale CAN-Konstruktion zählt der Satz daher für die Alphabete `q=s+1`, die selbst keine Primzahlpotenz sind, z.B. `6,10,12,14,…`. Er trifft nicht sämtliche Nichtprimzahlpotenzen und auch nicht alle Stärken dieses Bereichs.

**Aussage 9 (Rang-Klasse).** Unabhängig davon, ob `q` eine Primzahlpotenz ist, liegt für den betrachteten Parameterbereich ein explizites Rang-Array mit einer Überschusskonstante höchstens `2+4/q` vor, statt der führenden Konstante 3 der bisherigen Rang-Bauart. Im gemeinsamen Grenzübergang `q→∞`, mit beliebigem zulässigen `k=k(q)`, ist damit die obere führende Klassenkonstante höchstens 2. Dies ist weder ein unterer Klassenbeweis noch der Beweis, dass 2 optimal ist. Insbesondere stellt die Gleichheit `S=S_min` keine Minimalität von `|A|` sicher. Für `k=2` hat diese ungekürzte Konstruktion tatsächlich den Grenzwert 2. Über `γ(q)` bei festem `q`, `t→∞`, folgt nichts.

**Aussage 10 (Vorhersagen aus der exakten Formel; B).** In der folgenden Tabelle bedeutet die zweite Spalte `n=t+2` (Spaltenzahl), nicht den internen RS-Parameter `k=(t+1)/2`. Keine der Zahlen wird als Tabellenrekord beansprucht.

| t | n | q | s | RS-k | F (exakt) | F−q^t |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 6 | 5 | 2 | 276 | 60 |
| 3 | 5 | 10 | 9 | 2 | 1180 | 180 |
| 5 | 7 | 10 | 9 | 3 | 122050 | 22050 |
| 3 | 5 | 12 | 11 | 2 | 1992 | 264 |

Für die drei `t=3`-Zellen wurde `q³+2q²−2q` eingesetzt. Für `(5,7,10)` ergibt sich `9⁵+1+7·9(9³+1)+21·9²(9+1)=59050+45990+17010=122050`. Die ersten und letzten Werte stimmen mit der gelesenen Ausgabe überein; die beiden `q=10`-Zellen sind Formelvorhersagen, keine hier neu gerechneten Arrayprüfungen. Tabellenabgleich bleibt der Abnahme überlassen.

## 3. Erweiterbarkeit (Status D; Einschätzung, kein zusätzlicher abgenommener Satz)

**D1 – Gerades t.** Für `t=2k`, `n=2k+2≤s+1` bieten sich Paare in `V_{k−1}⊕V_k` an, Dimension `2k+1`. Die Komponenten haben unterschiedliche Homogenitätsgrade: Man muss feste Repräsentanten der Auswertungspunkte wählen (bzw. die Fasern beider Bündel trivialisieren); es gibt keine repräsentantenunabhängige gewöhnliche rationale Abbildung `[f:g]` im bisherigen Sinn. Dennoch sollte dieselbe ggT-Technik funktionieren. Nach Kürzung um Grad `e` haben die Paare Grade `k−1−e,k−e`; der Grenzfall `e=k` ist die konstante Richtung `[0:1]`. Die Kreuzdeterminante zweier reduzierter Paare ist homogen vom Grad `2k−1−e−e'`, sodass erneut Abstand mindestens `e+e'+3` erwartet wird. Die Faltung mit den Faktorklassen legt die kumulierte Zahl `s^{2k−2j}+1` für zulässige Zentren bei Fehlstellenzahl `j<k` nahe; für `j=k` nur einen Mittelpunkt. Kandidat:

```
F_even = Σ_{j=0}^{k−1} binom(n,j)s^j(s^{2k−2j}+1)
         + binom(n,k)s^k.
```

Der Sonderterm entspricht dem Radius `k` der Richtung `[0:1]`. Derselbe Binomialvergleich sollte `F_even≤q^n/s²` liefern. Erwartung also wieder Konstante 2; ein eigener Beweis mit den ungleichen Graden und dem Randfall ist der natürliche kleine Folgeauftrag. Diese Erweiterung überschreitet nicht `n≤s+1`.

**D2 – Mehr Punkte auf Kurven.** Auf einer elliptischen Kurve mit `n≤s+1+2√s` rationalen Punkten und einem Linienbündel `L` vom Grad `k>0` gilt `h⁰(L)=k`. Zwei Schnitte liefern wie bisher `2k` Koeffizienten und damit Stärke `2k−1`. Für `n=2k+1≥s+3` kann somit `t≥q` erreicht werden, falls genügend Punkte vorhanden sind (nicht jede Kurve und nicht jeder `s` erlaubt dies). Das Kreuzprodukt zweier rationaler Richtungen ist ein Schnitt; der Nullstellenvergleich hat grundsätzlich ein Analogon. Was bricht, ist das freie Auffüllen der gemeinsamen Faktoren: Effektive Divisoren gleichen Grades sind auf einer elliptischen Kurve im Allgemeinen nicht linear äquivalent. Die Existenz eines Multiplikators hängt von der Divisorklasse ab; Grad 1 hat nur einen unabhängigen Schnitt, Grad 0 nur im trivialen Bündel einen. Insbesondere ist der letzte freie Grad nicht mehr wie auf `P¹` ein zweidimensionaler Multiplikatorraum. Für einen generischen einfachen Ersatz mit festem `L` ist deshalb eher die führende Konstante 3 als 2 zu erwarten: Die für den Gewinn verantwortliche Mehrfachbezeugung setzt typischerweise erst bei verbleibendem Grad 2 ein. Heuristisch sind bei wachsendem `k∼s/2` die rationalen Richtungen vom Grad `d` über alle Bündelklassen von Größenordnung `s^{2d}` statt `s^{2d+1}`; damit ist die entsprechende Mehrfachkorrektur um einen Faktor `s` kleiner. Das ist keine uniform bewiesene Abschätzung; eine strukturierte Bündelwahl oder ein anderer Mechanismus könnte das ändern. Für eine belastbare Konstante sind die Klassenverteilung der Nullstellendivisoren und die Mehrfachbezeugung zu zählen; die RS-Formel darf nicht einfach übertragen werden.

**D3 – Festes q.** Bei festem `s=q−1` besitzt `P¹(K)` nur `s+1` verschiedene Punkte, und eine feste elliptische Kurve ebenfalls nur endlich viele. Ein Übergang `t→∞` erfordert andere Objekte (z.B. wachsende Gattung); deren Dimensions- und Divisorrechnung ändert die Überschussanalyse. Wiederholung von Auswertungspunkten ist kein Ersatz für die bewiesene Kugeltrennung. Deshalb keine Folgerung für `γ(q)`.

## 4. Prüfliste zur Abnahme

| Kontrollpunkt | Entwicklerbefund | Beleg |
|---|---|---|
| 1a: Anzahl rationaler Abbildungen, d=0 inklusive | geschlossen | Lemma 2, Faltung und Teleskop |
| 1b: disjunkte Hamming-Kugeln | geschlossen | Lemma 3, Kreuzdeterminante |
| 1c: beide Inklusionen, beliebige Fehlstellen | geschlossen | Lemma 4 |
| 1d: exakte Größenformel | geschlossen | Korollar 5 |
| 1e: Stärke t | geschlossen | Lemma 6, 2k−1 lineare Bedingungen |
| 1f: uniforme explizite Konstante | geschlossen, c=4 | Lemma 7, Binomialdominanz |
| n=s+1, Unendlich, Charakteristik 2, kleine s | geschlossen | §§1.1, 1.4, 1.7 |
| Identifikation mit der Rangdefinition | geschlossen | §1.1 |
| S=S_min und Bezeugerdimension | zusätzlicher Abgleich | §1.8 |
| CAN- und Klassenabgrenzung | geschlossen | Aussagen 8–9 |
| Vier Vorhersagen | Formelwerte, kein Rekordanspruch | Aussage 10; Tabellenabgleich offen |
| Erweiterungen | D, keine Abnahme erbeten | §3 |

**Abbruchregel:** Teil 1 ist aus Entwicklersicht vollständig bewiesen, daher war die kurze Einschätzung gemäß Teil 3 zulässig. Ein Durchgang; keine Suche nach besseren Konstruktionen oder Konstanten. Keine verbleibende Beweislücke in Teil 1 bekannt. Offen sind die unabhängige Gegenlese, der Tabellenabgleich und die ausdrücklich nicht als Beweis gelieferten Erweiterungen. Keine Neuheits- oder Rekordbehauptung, keine Manuskriptänderung, keine Aussage über `γ(q)`.
