# R3-KLASSE – Untere Konstante 2 durch Richtungszählung

**Status C – Entwicklerbericht, ungeprüft; Abnahme durch Claude ausstehend.** 08.12.2026.

**Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit [`e0dd1e3131718760a23b7207d1c859ba069f871b`](https://github.com/Justus42/covering-arrays-theory/commit/e0dd1e3131718760a23b7207d1c859ba069f871b). Gelesen: `docs/fernziel/AUFTRAG_R3_KLASSENKONSTANTE.md` vollständig (Blob `1250013d6e39da2fe6e7995b0f9b36bfb0cb856f`, am fixierten Commit bestätigt), `IDEEN_R3R4_BEWERTUNG_CLAUDE.md` §§2.1, 2.3 und `IDEEN_FABLE.md` §3.2. Keine weiteren Sachabschnitte gelesen, keine Repo-Änderung, keine externe Literaturrecherche. Ein Durchgang.

**Ergebnis:** Die Hauptfrage ist in allen drei Bereichen positiv beantwortet, sogar mit derselben endlichen Ungleichung für jedes `T`:

$$\boxed{|A_T|-q^t\ \ge\ 2(q-1)q^{t-2}.}$$

Der Beweis benötigt weder eine Schranke für `M(T)` noch kleine paarweise Überlappungen. Er verstärkt RG(c) durch Zählung der **belegten Projektionszellen je Richtung**, nicht der einzelnen Geraden. K1 ist richtig; für seine gleichmäßige asymptotische Folgerung auch bei kleinem `t` wird unten ein schärferer Fehlerterm gegeben. V1 ist für nichtleere `X` richtig. V2 bleibt wie im Auftrag eine nicht allgemein bewiesene obere Vergleichsaussage.

## 1. Rahmen und Notation

`r=2`, `t≥2`, `n=t+2`, `D=t+3`, `K=F_s`, `q=s+1`. Die Symbole bezeichnen die `q` eindimensionalen Unterräume von `K²`; zu jedem Symbol `b` sei `u_b` ein von null verschiedener Repräsentant. Für beliebige lineare Abbildungen `T_i: K² → K^D` ist

$$A_T=\{b\in Q^n:\ (T_i u_{b_i})_{i\in[n]}\text{ linear abhängig}\}.$$

Ferner `Φ(x)=Σ_i T_i x_i`, `C=ker Φ`, `C_J={c∈C:c_j=0 (j∈J)}`, `z(c)=#{i:c_i=0}`. Für `b∈A_T` ist `d(b)` die Dimension des Kerns der Matrix mit Spalten `T_i u_{b_i}`; `N_d` zählt die Wörter mit `d(b)=d`. Die Mengen `B_j`, `U_j` und `Ω_{jj'}` entsprechen RG in `IDEEN_FABLE.md` §3.2.

Belegarten: **B** = hier vollständig hergeleitete mathematische Aussage (kein Lean-Nachweis); **D** = nicht abgeschlossene bzw. nur übernommene Vergleichsaussage. Das gesamte Dokument verbleibt unabhängig davon in Status C; diese lokalen Belegartmarken beanspruchen keinen Abnahmestatus.

## 2. Gegenlese K1 und V1

### (K1a) Identitäten und Untergrenze – richtig [B; endlich, alle Bereiche]

Ein projektives Codewort `[c]∈P(C)` passt genau zu `q^{z(c)}` Wörtern: an einer Nichtnullstelle ist das Symbol durch die Richtung von `c_i` eindeutig, an einer Nullstelle beliebig. Umgekehrt passen zu einem Wort `b∈A_T` genau `(s^{d(b)}−1)/(s−1)` projektive Codewörter, denn `a↦(a_i u_{b_i})_i` identifiziert den Matrixkern mit dem entsprechenden Unterraum von `C`. Doppelte Zählung ergibt

$$S(C)=\sum_{[c]\in P(C)}q^{z(c)}=\sum_{b\in A_T}\frac{s^{d(b)}-1}{s-1}=|A_T|+M(T).$$

Mit `q^z=(1+s)^z` gilt ferner `(s−1)S(C)=Σ_J s^{|J|}(|C_J|−1)`. Aus `dim C≥2n−D=n−1` folgt `dim C_J≥max(0,n−1−2|J|)`. Für `m=⌊(n−2)/2⌋` und `X~Bin(n,1/q)` erhält man damit

$$
S(C)\ge S_{\min}=\frac{q^n}{s-1}\left[s^{-1}\Pr(X\le m)-\Pr(X\ge n-m)\right].
$$

Hier ist `S_min` der Name der expliziten Dimensionsuntergrenze, nicht die Behauptung, dass diese für jedes Parameterpaar von einem Code erreicht wird.

Bei unabhängig gleichverteilten linearen `T_i` liegt ein festes Nichtnullwort `c∈(K²)^n` mit Wahrscheinlichkeit `s^{-D}` in `C`. Die gewichtete Summe über alle Nichtnullwörter im Umgebungsraum ist `((s²−1)+q)^n−q^n=q^n(s^n−1)`. Also

$$E[S]=\frac{q^n(s^n-1)}{s^{n+1}(s-1)}=\frac{q^n}{s(s-1)}(1-s^{-n}).$$

Setze `a=Pr(X>m)`, `b=Pr(X≥n−m)`, `δ=s^{-n}`. Dann ist der **exakte** relative Fehler

$$\varepsilon_*:=1-\frac{S_{\min}}{E[S]}=\frac{a+sb-\delta}{1-\delta}.$$

Da `b≤a`, folgt die in K1 angegebene Abschätzung `ε_*≤(1+s)a`: Falls `(1+s)a≤1`, verwendet man `(B−δ)/(1−δ)≤B` für `B=a+sb≤1`; andernfalls ist die Aussage trivial, da `ε_*≤1`. Die Nichtnegativität folgt aus `S(C)≥S_min` auch nach Mittelung. K1 ist damit als endliche Aussage korrekt.

### (K1b) Schärferer Fehler und drei Grenzregime [B]

Schreibe `h=⌊n/2⌋`, sodass `m=h−1`. Für die Binomialmassen `p_k=Pr(X=k)` gilt für `h≤k<n`

$$\frac{p_{k+1}}{p_k}=\frac{n-k}{k+1}\frac1s\le\frac1s.$$

Weil `n−m≥h+1`, erhält man `sb≤a` durch Summation von `p_{k+1}≤p_k/s`. Insbesondere

$$0\le\varepsilon_*\le\min\left(1,\frac{2\Pr(X\ge h)}{1-s^{-n}}\right).$$

Zwei explizite Abschätzungen für dieselbe Binomialwahrscheinlichkeit sind

$$\Pr(X\ge h)\le 2^nq^{-h},\qquad \Pr(X\ge h)\le s^{n/2-h}\left(\frac{2\sqrt s}{q}\right)^n.$$

Die erste folgt aus der Binomialsumme; die zweite aus Markov auf `s^X`, denn `E[s^X]=(2s/q)^n`. Mit `s^{n/2-h}≤√s` folgt:

- **(I) gemeinsam, `4≤n≤s+1`, `q→∞`:** `ε_*=O(2^n q^{-⌊n/2⌋})=O(q^{-2})` gleichmäßig in `n` (für gerades bzw. ungerades `n` nimmt die Schranke bei `n↦n+2` um den Faktor `4/q` ab). Das schließt ausdrücklich festes `t`, insbesondere `t=2,3`, ein. Die gröbere Schranke aus K1 allein reicht dort nicht für den Koeffizienten 3.
- **(II) gemeinsam, `t≥q`, `q→∞`:** `ε_*=O(√s(2√s/q)^{t+2})`. Insbesondere `exp(−Ω(t log q))`, gleichmäßig für `t≥q` bei hinreichend großem `q`.
- **(III) iteriert, `q≥3` fest, `t→∞`, danach `q→∞`:** `ε_*=O_q(ρ_q^{t+2})` mit `ρ_q=2√(q−1)/q<1`. Hier bleibt zunächst der exakte `q`-abhängige Vorfaktor erhalten.

Für die beiden gemeinsamen Bereiche gilt daher, sogar gleichmäßig für alle `t≥2`,

$$\frac{S_{\min}}{q^t}=\frac{q^2}{(q-1)(q-2)}(1-s^{-n})(1-\varepsilon_*)=1+\frac3q+O(q^{-2}).$$

Die Folgerung aus K1 kann somit mit einem einheitlichen Fehler geschrieben werden:

$$|A_T|-q^t\ge (3-O(q^{-1}))q^{t-1}-M(T).$$

Im iterierten Bereich erhält man stattdessen zuerst bei festem `q`

$$\frac{S_{\min}}{q^t}=\frac{q^2}{(q-1)(q-2)}\left(1-O_q(\rho_q^{t+2}+s^{-(t+2)})\right).$$

Der zugehörige Grenzkoeffizient, normiert mit `q^{t−1}`, ist `q(3q−2)/((q−1)(q−2))`; erst bei anschließendem `q→∞` geht er gegen 3. Diese Aussage über `S_min` ist noch keine entsprechende Aussage über `|A_T|` ohne Kontrolle von `M(T)`.

### (V1) Dimensionsfilter – richtig mit Präzisierung [B; endlich]

Sei `∅≠X⊆[n]` mit `dim U_X≤|X|`. Fixiere Symbole auf beliebigen `|X|−1` Spalten aus `X`. Sind die gewählten Vektoren abhängig, ist jede Ergänzung gut. Andernfalls spannen sie einen Raum `W` der Dimension `|X|−1`; `U_X/W` hat Dimension höchstens 1. Die Abbildung `K²→U_X/W` der verbleibenden Spalte besitzt daher einen Nichtnullkern, dessen Richtung ein Symbol für eine abhängige Ergänzung liefert. Das Array abhängiger Teilwörter hat Stärke `|X|−1`, folglich mindestens `q^{|X|−1}` Wörter; freie Ergänzung außerhalb `X` liefert `|A_T|≥q^{n−1}=q^{t+1}`.

Präzisierungen: Der Filter gilt nur für **nichtleere** Spaltenmengen; für `X=∅` wäre die behauptete Dimensionsbedingung unsinnig. Die Schlussfolgerung `dim U_X≥|X|+1` setzt `|A_T|<q^{t+1}` voraus, insbesondere bei `|A_T|≤Cq^t` und `q>C`. Für festes kleines `q` und beliebiges `C≥q` ist sie aus dieser Größenannahme allein nicht ableitbar. Der neue Beweis unten benötigt V1 nicht.

## 3. Hauptfrage: RG(c) ohne Überlappungsverlust

### (K2) Richtungslemma [B; endlich]

Sei `Z⊆Q²`. Sind in `Z` vollständige Achsengeraden in `a∈{0,1,2}` verschiedenen Richtungen enthalten und ist `Z` nichtleer, dann

$$|Z|-1\ge(q-1)a.$$

**Beweis.** Bei `a=0` ist dies Nichtleerheit; bei `a=1` enthält `Z` mindestens `q` Punkte. Bei `a=2` wähle je eine Gerade. Zwei vollständige Achsengeraden verschiedener Richtungen schneiden sich in genau einem Punkt, also enthält ihre Vereinigung `2q−1` Punkte. Abzug des einen ohnehin benötigten Punktes liefert `2(q−1)`. ∎

Wesentlich ist, dass nur eine Gerade pro Richtung gewählt wird. Die Zahl weiterer Geraden und die Größe ihres gesamten paarweisen Schnittes können beliebig sein.

### (K3) Richtungsbelegte Projektionen [B; endlich]

Fixiere beliebige verschiedene Spalten `j,k` und setze `F=[n]\{j,k}`, `|F|=t`. Schreibe `P_j=π_F(B_j)⊆Q^F`, analog `P_k`. Dann

$$|P_j|\ge q^{t-2},\qquad |P_k|\ge q^{t-2}.$$

**Beweis.** Nach RG(a) ist `B_j` ein CA der Stärke `t−2` auf `[n]\{j}`. Projektion auf `F`, eine Teilmenge dieser Spalten mit mindestens `t−2` Spalten, erhält diese Stärke. Jede Projektion auf eine feste `(t−2)`-Menge in `F` ist also surjektiv auf `Q^{t−2}`. Analog für `k`. Für `t=2` bedeutet Stärke 0 lediglich Nichtleerheit.

Zur unabhängigen Kontrolle von RG(a) in diesem Rahmen: Werden `t−2` Symbole außerhalb `j` fixiert, können bei bereits abhängigen Vektoren beliebige Ergänzungen gewählt werden. Andernfalls spannen die fixierten Vektoren einen Raum `W` der Dimension `t−2`. Die drei verbleibenden Blöcke außerhalb `j` haben zusammen Definitionsdimension 6; der Quotient `K^D/W` hat Dimension 5. Die Summenabbildung in diesen Quotienten hat einen Nichtnullkern. Seine Nichtnullblöcke bestimmen Symbole, die Nullblöcke beliebige Symbole; daraus folgt eine nichttriviale Abhängigkeit unter Einschluss der fixierten Vektoren. Damit ist die Überdeckung unmittelbar bewiesen, ohne weitere Quelle. ∎

### (K4) Klassensatz, untere Konstante 2 [B; endlich, alle Bereiche]

Für jedes `T`, jedes Spaltenpaar `j,k` und `F=[n]\{j,k}` gilt die stärkere Fassung

$$\boxed{|A_T|-q^t\ge(q-1)\bigl(|\pi_F(B_j)|+|\pi_F(B_k)|\bigr)\ge 2(q-1)q^{t-2}.}$$

**Beweis.** Für `τ∈Q^F` bezeichne `Z_τ⊆Q²` die Projektionszelle von `A_T` auf den beiden freien Spalten `j,k`. Jede Zelle ist nichtleer: Sind die `t` fixierten Vektoren unabhängig, hat der Quotient nach ihrem Spann Dimension 3, während die beiden freien Blöcke Definitionsdimension 4 haben. Der Nichtnullkern liefert wie in K3 die abhängige Ergänzung; bei bereits abhängigen fixierten Vektoren ist nichts zu zeigen.

Für jedes `τ∈P_j` existiert ein Wort aus `B_j`, das auf `F` den Wert `τ` hat. Die fehlende Koordinate `j` kann beliebig ergänzt werden, da Abhängigkeit beim Hinzufügen eines Vektors bestehen bleibt. Also enthält `Z_τ` eine vollständige Gerade in Richtung `j`. Analog erhält man für `τ∈P_k` eine Gerade in Richtung `k`. Mit K2 folgt zellenweise

$$|Z_\tau|-1\ge(q-1)\bigl(\mathbf 1_{\tau\in P_j}+\mathbf 1_{\tau\in P_k}\bigr).$$

Summation über alle `q^t` Zellen und Anwendung von K3 liefern die Behauptung. ∎

**Warum dies RG(c) verstärkt, ohne RG(c) zu widerlegen.** RG(c) zählt alle Geraden und korrigiert ihren Schnitt per Bonferroni. Bei vielen Geraden derselben Richtung in einer Zelle kann der Korrekturterm groß sein. K4 zählt dagegen ausschließlich, ob eine Richtung in der jeweiligen Zelle vertreten ist. Die Überdeckungsstärke erzwingt bereits mindestens `q^{t−2}` verschiedene belegte Zellen je Richtung. Treffen zwei Richtungen dieselbe Zelle, kostet die Kreuzung keinen zusätzlichen Überschusspunkt: genau der gemeinsame Punkt kann als die ohnehin benötigte Grundzeile der Zelle gerechnet werden. Es ist nicht erforderlich, `|Ω_{jk}|` klein zu machen.

### (K5) Auswertung getrennt nach Grenzregime [B; untere Schranken]

Die endliche Ungleichung (K4) ergibt stets

$$\frac{|A_T|-q^t}{q^{t-1}}\ge 2-\frac2q.$$

| Bereich | Ergebnis | Fehler / Einordnung |
|---|---|---|
| (I) `q→∞`, `n≤s+1` | mindestens `(2−o(1))q^{t−1}` | exakt `2/q` im normierten Koeffizienten, unabhängig von `t`. Scharf auf den von V2 erfassten Parameterfolgen, **falls** die allgemeine V2-Formel bewiesen wird. |
| (II) `q→∞`, `t≥q` | mindestens `(2−o(1))q^{t−1}` | gleichmäßig für beliebiges Wachstum von `t(q)`; insbesondere für `t=q`, `t≈λq` und `t≥2q−2`. Keine passende obere Konstante 2 aus den erlaubten Quellen hergeleitet. |
| (III) erst `t→∞` bei festem `q`, dann `q→∞` | für jedes feste `q` ist der normierte untere Limes mindestens `2−2/q`, danach mindestens 2 | Der Fehler `2/q` wird beim ersten Grenzübergang **nicht** als `o_t(1)` behandelt. |

Präzise für (III): Bezeichne `L(q,t)=min_T |A_T|` (Minimum nur über die Rang-Klasse des Auftrags). Dann

$$\liminf_{t\to\infty}\frac{L(q,t)-q^t}{q^{t-1}}\ge 2-\frac2q,$$

und folglich

$$\liminf_{q\to\infty,\ q-1\ \mathrm{Primzahlpotenz}}\ \liminf_{t\to\infty}\frac{L(q,t)-q^t}{q^{t-1}}\ge2.$$

Eine Definition von `γ(q)` ist in der freigegebenen Leseliste nicht enthalten. Die Aussage wird deshalb in dieser expliziten Rang-Klassen-Normierung formuliert, nicht als unbedingte Aussage über eine möglicherweise anders definierte Größe `γ(q)`.

### (K6) Vergleich mit V2 und Umfang des Ergebnisses [B/D]

K4 ist eine universelle **untere** Klassengrenze, während der RS-RATIONAL-Ansatz V2 eine spezielle **obere** Vergleichsgrenze ist. Unter der im Auftrag genannten, noch unbewiesenen allgemeinen Formel von V2 folgt in (I) für die ungeraden `t=2k−1` der asymptotische Koeffizient 2, nicht automatisch für gerade `t` oder für (II)/(III). Aus der konkret bestätigten Tensorformel `|A_T|=q³+2q²−2q` (§2.3, `n=5`) ergibt sich exakte Gleichheit mit K4 bei diesen bestätigten Zellen. Keine weiteren RS-Dateien gelesen; keine allgemeine Schärfe behauptet. **[D für die allgemeine V2-Obergrenze; B für die bedingte Folgerung.]**

K4 beweist nicht `M(T)≤(1+o(1))q^{t−1}` für alle kleinen Arrays; dazu wäre weiterhin Kontrolle der tatsächlichen Zylindersumme nötig, nicht bloß ihrer Untergrenze. Ebenso beweist K4 nichts über die Kleinheit aller oder eines bestimmten `Ω_{jk}`. Diese Alternativfragen sind für den Auftrag nicht mehr erforderlich.

**Randbemerkung `r=3` [B, nur Klassengrenze]:** In einer nichtleeren Zelle `Z⊆Q^r` mit vollständigen Geraden in `a` verschiedenen Koordinatenrichtungen gilt allgemein `|Z|−1≥a(q−1)`. Induktion über `a`: Projiziere entlang einer vertretenen Richtung; eine volle Gerade kollabiert auf einen Punkt, also gehen mindestens `q−1` Punkte verloren, während die Geraden der anderen Richtungen vollständig erhalten bleiben. Die gleiche RG(a)-Projektion wie oben ergibt für `r=3` die untere Klassengrenze `3(q−1)q^{t−2}`. Keine weitere Untersuchung von R2 oder der allgemeinen Klasse.

## 4. Teilfrage 3 und Abbruch

Teilfrage 3 entfällt: In keinem der drei Bereiche scheitert die Hauptfrage. Der RG(c)-Weg wurde durch die neue zellenweise Richtungsungleichung ersetzt bzw. verschärft; keine Konstruktion eines Hinderniscodes und keine Suche nach großen `M(T)` notwendig. Keine numerischen Experimente ausgeführt (insbesondere keine Doppelung der gesonderten Diagnose). Nach Herleitung, Gegenlese und dieser Dokumentation wird der Durchgang beendet. Kein Neuheitsanspruch.

## 5. Prüfliste für die Abnahme durch Claude

- [ ] K1a: projektive Doppelzählung, Dimensionssumme, Mittelung und Vorfaktor `q^n/[s(s−1)]` kontrollieren.
- [ ] K1b: Index `m=⌊(n−2)/2⌋`, Parität von `n`, Quotient der Binomialmassen und gleichmäßiges `O(q^{-2})` einschließlich `t=2,3` kontrollieren.
- [ ] V1: Nichtleerheit von `X` und genaue Größenannahme `|A_T|<q^{t+1}` bestätigen.
- [ ] K2–K4: vollständige Geraden je Richtung, Projektion von `B_j` auf `F`, Nichtleerheit aller Zellen und die Überschusszählung unabhängig nachprüfen. Besonders: `t=2`, beliebige (auch nicht injektive) `T_i`.
- [ ] K5: Reihenfolge der beiden Grenzübergänge in (III) und gegebenenfalls genaue repo-interne Definition von `γ(q)` abgleichen.
- [ ] K6: V2 nur bedingt als Schärfeaussage verwenden; keine Übertragung auf gerade `t`, den Bereich oberhalb der Schwelle oder auf `CAN`.
- [ ] Randbemerkung `r=3` getrennt prüfen; gegebenenfalls RG(c) entsprechend ergänzen.

**Entscheidungsvorschlag:** K4 als Kandidaten für den verbesserten Klassensatz gegenlesen. Bei Abnahme die untere Konstante der Rang-Klasse von 1 auf 2 anheben. Die offene obere Konstante in (II)/(III) und die allgemeine V2-Formel bleiben getrennte Aufgaben. Keine allgemeine Untergrenze für `CAN` abgeleitet.
