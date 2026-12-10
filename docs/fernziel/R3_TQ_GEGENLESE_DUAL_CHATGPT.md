# Gegenlese DUAL — Lemma D, Lemma F und Satz U (ChatGPT)

**Gesamturteil:** Das geschlossene Spektrum und Satz U tragen, auch mit M4. Der Beweis von U lässt sich vollständig abschließen. Zwei endliche Formeln benötigen in Charakteristik 3 einen Korrekturterm; die asymptotische Konstante 1/12 bleibt unverändert. Lemma D ist ein hinreichendes Zertifikat, keine nachgewiesene vollständige Normalform des LP+M3-Duals. P1 und P5 wurden unabhängig für alle fünf verlangten Körper gerechnet. Kein neuer SDP-Lauf, keine neue Forschung.

## 0. Lesestand

Repo `Justus42/covering-arrays-theory`, `main`, Commit [`88f95306fcd40ee0193c73f9e8561b5ba98afda6`](https://github.com/Justus42/covering-arrays-theory/commit/88f95306fcd40ee0193c73f9e8561b5ba98afda6). Lesebasis am selben Commit:

- [`AUFTRAG_CHATGPT_GEGENLESE_DUAL.md`](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_DUAL.md), vollständig.
- [`claude/R3_TQ_DUAL_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/88f95306fcd40ee0193c73f9e8561b5ba98afda6/docs/fernziel/claude/R3_TQ_DUAL_FABLE.md), Prüfgegenstand §§1.1, 1.3, 2.3, P1/P5; der Kontext wurde ebenfalls gelesen.
- `docs/fernziel/messung/SDP_RESTMENGE.md` §1 (Modell), `docs/fernziel/messung/SDP_RESTMENGE_2.md` (Werte und Unterscheidung SDP/Zertifikatsgrenze), `docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md` §1 (Definition FC).

Notation wie bei Fable: V=F_q^4, N=q^4, K Vereinigung der Sekantenebenen einschließlich 0, K*=K ohne 0, A'=V\K, n'=|A'|, A=A'∪{0}. C_t=(1,t,t²,t³), C_∞=(0,0,0,1), E=(0,1,0,0). Fouriertransformation unnormiert mit additiven Charakteren χ_u(x)=exp(2πi Tr(u·x)/p). Das Vorzeichen im Exponenten ist für die symmetrischen Mengen irrelevant. Kein Zugriff auf weitere Repo-Dateien oder SDP-Zertifikate, keine Änderung am Repo.

## 1. Lemma D

**Urteil: bestätigt mit Präzisierung.** Aus Y⪰0 und M3⪰0 folgt ⟨Y,M3⟩≥0 (Spur eines Produkts zweier PSD-Matrizen). Die Blockstruktur liefert

`0 ≤ t − 2Σ_a y_a g(a) + Σ_a Y'_aa g(a) + Σ_{a≠b} Y'_ab T(a,b)`.

Nur geordnete Dreiecke mit a,b,a−b∈A' können im letzten Term vorkommen. Die sechs Transformationen entsprechen den sechs Permutationen der drei Punkte 0,a,b mit Rezentrierung am ersten Punkt. Sie permutieren die Menge der geordneten Dreiecke bijektiv und lassen T invariant. Daher ist die gewichtete Summe genau `(1/6)Σ_{a,b} T(a,b)S(a,b)` über die geordneten Dreiecke. Das Argument gilt auch bei Bahnen kleiner als sechs (Stabilisatoren): Die sechs Bilder werden mit Multiplizität gezählt, nicht als sechs verschiedene Paare vorausgesetzt. T≥0 und (ii) machen die Summe nichtpositiv. Die Diagonalbedingung (i) mit g≥0 liefert `0≤t−Σ_{a∈A'}g(a)=t−(m−1)`. Somit `m≤1+t`, und sogar für jeden zulässigen Relaxationspunkt. Auf verbotenen Differenzen sind die Einträge von Y' frei, soweit Y⪰0.

Präzisierung: Die Form ist eine **hinreichende, löserfreie Zertifikatsfamilie**, nicht die vollständige Normalform eines beliebigen optimalen Duals der Relaxation mit Fourier- und T≤g-Zeilen. Die Herleitung hat keine Notwendigkeitsrichtung. Für das reduzierte Modell mit nur M3, Nichtnegativität und den Gleichheits-/Nullbedingungen ist sie die entsprechende duale Form; die vollen zusätzlichen linearen Nebenbedingungen können zusätzliche Multiplikatoren erfordern (q=4 im Messbericht: λᵀh≈1,19521). Auch die Identifikation mit einer Theta-Variante ist hier nur strukturelle Analogie, keine nachgewiesene Gleichheit mit dem vollen SDP-Wert. Für Satz U wird keine solche Gleichheit benötigt. Die CSV-Aktivitätsbehauptungen (P2) wurden auftragsgemäß nicht nachgerechnet.

## 2. Lemma F und P1

**Urteil: bestätigt mit Präzisierungen; die Formel für #K* darf nicht ohne Charakteristikbedingung verwendet werden.**

### 2.1 Geometrie, Doppelpunktzahl

Je vier verschiedene Kubikspalten sind unabhängig (Vandermonde, bei ∞ die entsprechende 3×3-Determinante). Je drei sind unabhängig. E liegt auf keiner Sehne der Kubik: Bei zwei endlichen Parametern a≠b würde eine Darstellung E=αC_a+βC_b zunächst β=−α erzwingen. Aus x₁=1 folgt α(a−b)=1. Die Bedingungen x₂=x₃=0 verlangen a+b=0 und a²+ab+b²=0. Daraus folgt a=b=0, Widerspruch. Bei einer Sehne mit ∞ erzwingt x₀=0 den Koeffizienten von C_a gleich null, ebenfalls unmöglich. Dies funktioniert in Charakteristik 2 und 3 ebenso. Keine drei Spalten sind kollinear.

Zwei verschiedene Kubiksehnen ohne gemeinsamen Endpunkt sind projektiv disjunkt; mit gemeinsamem Endpunkt schneiden sie sich nur dort. Zwei E-Sekanten schneiden sich nur in E. Folglich liegt jeder Nichtspaltenpunkt auf höchstens zwei Sekanten, und Doppelpunkt heißt exakt Schnitt einer E-Sekante mit einer Kubiksehne. Er kann keinen gemeinsamen Endpunkt der Sekanten haben. Für drei verschiedene Kubikparameter a,b,c sind E,C_a,C_b,C_c genau dann koplanar, wenn `ab+bc+ca=0` (Koeffizient von X in dem normierten kubischen Polynom mit diesen drei Nullstellen); bei ∞,a,b lautet die Bedingung `a+b=0`. Jede solche Ebene enthält exakt vier Spalten: E und drei Kubikspalten, weil keine Ebene vier Kubikspalten enthält. Die drei Paare gegenüberliegender Sekanten liefern drei verschiedene Doppelpunkte. Jeder Doppelpunkt bestimmt seine beiden Sekanten und damit diese Ebene eindeutig. Daher D=3·#Vier-Spalten-Ebenen.

Zählung: Endliche Tripel mit einem Parameter 0 können nicht drei verschiedene Parameter haben, da dann das Produkt der anderen beiden null wäre. Für die übrigen setze x=1/a, y=1/b, z=1/c. Gesucht sind ungeordnete Tripel verschiedener Nichtnullwerte mit x+y+z=0. Für festes x≠0:

- Charakteristik 2: y darf nicht 0 oder x sein; die übrigen q−2 Werte funktionieren. Es gibt keine ∞-Tripel.
- Ungerade Charakteristik ≠3: y darf nicht 0,x,−x,−2x,−x/2 sein (fünf verschiedene Werte); q−5 Möglichkeiten. Dazu (q−1)/2 ∞-Tripel {∞,a,−a}.
- Charakteristik 3: Die Ausschlüsse kollabieren auf 0,x,−x; q−3 Möglichkeiten. Dazu (q−1)/2 ∞-Tripel.

Division der geordneten endlichen Zählung durch 6 und Multiplikation der Gesamtzahl mit 3 ergibt exakt

`D=(q−1)(q−2)/2` für p≠3, `D=q(q−1)/2` für p=3.

Der Kegel in §1.3 ist ebenfalls richtig: Bei x₂≠0 bestimmt t=x₃/x₂, β=x₀ und α=x₁−βt die Darstellung; die Gleichung impliziert x₀,x₃≠0 und βt²=x₂. Bei x₂=0 gilt x₀x₃²=0; die beiden verbleibenden Fälle liegen auf EC_∞ bzw. EC_0. Die q+1 Ebenen durch E schneiden sich paarweise in der E-Geraden, also |K_E|=q+(q+1)(q²−q)=q³. Keine Prüfung der Aussage über imaginäre Sehnen nötig für F/U; sie wird hier nicht als zusätzlicher Satz abgenommen.

### 2.2 Inklusionsbilanz und Fourierformel

In der Summe über die J Sekantenebenen ohne 0 hat jeder Nichtnullvektor auf einer Spaltengeraden Multiplikität q+1, jeder auf einer Doppelpunktgeraden Multiplikität 2, jeder sonstige K*-Vektor Multiplikität 1. Deshalb gilt punktweise

`1_K* = Σ_{i<j}1_{U_ij\0} − q Σ_i 1_{L_i\0} − Σ_P 1_{<P>\0}`.

Für einen linearen F_q-Unterraum W gilt für jeden u die Charakterformel `Σ_{x∈W\0}χ_u(x)=|W|·1_{W⊆H_u}−1`. Die Gleichheit der Charakterannihilation mit u·W=0 über F_q folgt aus der nichtdegenerierten Spurpaarung, da W unter Skalaren abgeschlossen ist. Für u≠0 liegen genau binom(r,2) Sekantenebenen und r Spaltengeraden in H_u; d(u) Doppelpunktgeraden liegen darin. Einsetzen liefert

`K̂(u)=q² binom(r,2)−J − q(qr−(q+2)) − (qd(u)−D)`

`=q² r(r−3)/2 + (q+2)(q−1)/2 + D − q d(u)`.

Die gedruckte Formel gilt für **jede** Charakteristik. Für p≠3 wird die Konstante q(q−1), die drei Tabellenzeilen von Fable sind richtig. Für p=3 wird sie q²−1, nicht q(q−1).

Bei u=0 folgt direkt aus der Indikatorbilanz

`#K*=J(q²−1)−q(q+2)(q−1)−D(q−1)`

`=q(q−1)(q²+q+4)/2 − 1_{p=3}(q−1)²`.

Damit lautet die in Satz U benutzte endliche Formel exakt

`n'=(q⁴−3q²+4q−2)/2 + 1_{p=3}(q−1)²`.

Fables separate q=9-Kontrollzahl 3320 ist bereits korrekt; die unbedingte Formel für #K* und die Formel für n' im U-Beweis sind bei p=3 nicht korrekt (q=9: 3384 statt 3320 bzw. 3176 statt 3240). Beide Korrekturen sind O(q²), für U also asymptotisch ohne Einfluss.

### 2.3 Maximaler Spektralbetrag

Jede E-Sekante hat höchstens floor(q/2) Doppelpunkte: Die Kubiksehnen, die sie außerhalb der Spalten treffen, müssen disjunkte Kubikendpunkte verwenden (Sehnen mit gemeinsamem Endpunkt schneiden sich nur in diesem). Es gibt höchstens q andere Kubikspalten. Enthält H_u den Punkt E, so enthält es höchstens drei E-Sekanten; die übrigen treffen H_u nur in E, keinem Doppelpunkt. Dann d(u)≤3 floor(q/2). Enthält H_u E nicht, kann jede der q+1 E-Sekanten höchstens einen Doppelpunkt beitragen. Folglich gilt insbesondere d(u)≤3q/2+1.

r∈{0,1,2,3,4}; in der geschlossenen Formel für 1+K̂ liegen die positiven Werte bei höchstens 3q². Für r=1,2 ist der negative Betrag bei p≠3 höchstens q(1+d)−1, bei p=3 höchstens qd. Für r=0,3,4 ist ein negativer Betrag nicht größer. Mit obiger d-Schranke ist der Betrag ≤3q² für q≥3. Somit Λ≤3q². Außerdem existiert für alle hinreichend großen q mindestens eine Vier-Spalten-Ebene (D>0); bei r=4 und d=O(q) erhält man `Λ≥3q²−O(q)`. Daher **Λ=3q²+O(q)**. Diese untere Abschätzung ist im U-Text nicht ausdrücklich gezeigt, wird aber für die dortigen asymptotischen Gleichheiten benötigt; sie folgt unmittelbar aus F und ist keine neue Forschungsaufgabe.

### 2.4 P1, unabhängige FFT

Der Code erzeugt jedes K direkt durch alle Sekanten, prüft die Multiplizitäten und normiert die Doppelpunkte projektiv. Die Hyperebeneninzidenzen werden für alle q⁴ Normalen unabhängig ausgerechnet. Für F4,F8,F9 werden Polynombasen verwendet (X²+X+1, X³+X+1, X²+1). Die FFT läuft auf (Z/pZ)^{4e}, nicht auf (Z/qZ)^4 bei Erweiterungskörpern. Die Traces der Produkte mit den Basiselementen liefern die Indexumrechnung zu χ_u. Kontrolle jedes Eigenwertes einschließlich u=0, der Spur und des zweiten Spektralmoments.

| q | D | #K* | n' | #H mit r=4 | max d | Λ | maximaler FFT-Fehler |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|3|144|111|1|3|33|0|
|5|6|340|284|2|4|51|7,11·10⁻¹⁵|
|7|15|1260|1140|5|7|99|4,98·10⁻¹⁴|
|8|21|2128|1967|7|9|113|0|
|9|36|3320|3240|12|12|135|2,85·10⁻¹⁴|

Alle fünf Fälle bestanden; vollständige Spektralhäufigkeiten in der Rohausgabe. q=11 nicht gerechnet, da der Gegenleseauftrag P1 ausdrücklich auf fünf q beschränkt. FFT-Gleitkomma dient der unabhängigen Kontrolle; die geschlossene Formel ist oben exakt bewiesen.

## 3. Satz U, alle Modellbedingungen und P5

**Urteil: bestätigt mit Präzisierungen; M4 von Skizze zu Beweis ergänzt.**

### 3.1 Uniformer Punkt und lineare Nebenbedingungen

Setze g(0)=1, g(a)=γ für a∈A', g(a)=0 sonst. T(0,0)=1; T(0,a)=T(a,0)=T(a,a)=g(a); für verschiedene a,b∈A' setze T(a,b)=τ genau wenn a−b∈A', andernfalls null. Alle übrigen Einträge null. Bei 0≤τ≤γ≤1 sind die vollständigen Bedingungen 1 und 2 aus SDP_RESTMENGE §1 erfüllt: Symmetrien durch Translation der drei Punkte und Permutation, alle drei oberen Schranken (einschließlich g(a−b)), Nichtnegativität und Nullstellen. Auch die Stabilisator- und Frobeniusmittelung lässt den Punkt unverändert. Der zusätzliche Satz E war nicht Teil des Hauptmodells, wäre aber bei 2γ≤1 ebenfalls erfüllt (mit 0 oder gleichen Argumenten ohnehin).

Schreibe B für die Nichtkantenmatrix Ā der Fable-Notation: B_ab=1 genau wenn a−b∈A' für a,b∈A'. Kein Diagonaleintrag. B ist Hauptuntermatrix der Cayley-Matrix auf V mit Kernel 1_A'. Deren Eigenwerte sind n' bei u=0 und −1−K̂(u) sonst. Folglich B⪰−Λ I. Der untere rechte Block von M3 ist T'=γI+τB, der obere linke Eintrag 1, die Kopplungszeile γ·1ᵀ. Setze ε>0, s=1/((1+ε)Λ), τ=sγ. Dann T'⪰γε/(1+ε)I, bei γ>0 also strikt positiv. Für große q ist s<1 und später γ<1.

### 3.2 Schurkomplement und Varianz

Schurkomplement: M3⪰0 genau wenn `γ² 1ᵀ(T')⁻¹1≤1`. Schreibe b=B1 für die Gradfolge und d̄=n'⁻¹Σ b_a, ρ=s d̄, w=1/[γ(1+ρ)], e=1−wT'1. Es gilt 1ᵀe=0. Aus 1=wT'1+e ergibt sich exakt

`1ᵀ(T')⁻¹1=w²1ᵀT'1+2w1ᵀe+eᵀ(T')⁻¹e=w n'+eᵀ(T')⁻¹e`.

Sei f=1_A', F=hat f. Für a∈A' ist b_a=(f*f)(a), weil f gerade ist. Auf ganz V ist der Mittelwert des Faltungsquadrats n'²/N. Parseval liefert

`Σ_{a∈V}|(f*f)(a)−n'²/N|² = (1/N)Σ_{u≠0}|F(u)|⁴ ≤ Λ² n'`.

Einschränken auf A' und Ersetzen der Konstanten durch das dortige Mittel d̄ verkleinert die Summe, also Σ(b_a−d̄)²≤Λ²n'. Weiter gilt `d̄=n'²/N+(1/(N n'))Σ_{u≠0}F(u)³`, durch die Fourierformel für Σ_a f(a)(f*f)(a). Wegen |F|≤Λ und Parseval ist der Fehler betragsmäßig ≤Λ. Insbesondere trägt Fables untere Schranke; für die spätere Asymptotik verwenden wir beide Seiten.

Nun e=wτ(d̄1−b), somit

`eᵀ(T')⁻¹e ≤ (1+ε)/(γε) · w²τ²Λ² n' = w n' κ`,

`κ=1/[ε(1+ε)(1+ρ)]`.

Damit ist `γ n'=(1+ρ)/(1+κ)` hinreichend, weil `γ²1ᵀ(T')⁻¹1 ≤ γ n'(1+κ)/(1+ρ)=1`. Jeder kleinere nichtnegative γ mit demselben s funktioniert ebenfalls. Die Faktoren in Fables Rechnung sind korrekt.

### 3.3 Asymptotik und LP

Die Wahl eines **festen** ε ergibt zunächst eine Konstante 1/[12(1+ε)], nicht exakt 1/12. Für die behauptete Form wähle explizit ε=q^(−1/2), also ε→0 und εq²→∞. Aus den korrigierten endlichen Formeln folgt n'=N/2+O(q²), d̄=n'²/N+O(Λ)=N/4+O(q²), Λ=3q²+O(q). Daher

`ρ=(1/12+o(1))q²`, `κ=O(q^(−3/2))=o(1)`,

`γ n'=(1/12+o(1))q²`, `γ=O(q^(−2))`, `γΛ=1/2+o(1)`,

`τ n'=(γ n')/((1+ε)Λ)=1/36+o(1)`.

Insbesondere erfüllen für große q die Parameter alle linearen Schranken. Für u≠0 ist `ĝ(u)=1+γF(u)=1−γ(1+K̂(u))≥1−γΛ=1/2−o(1)>0`. Für u=0 ist ĝ(0)=1+γn'>0. Damit ist LP vollständig geprüft, auch in Charakteristik 3.

### 3.4 M4 — vollständiger Beweis

Die Zeile/Spalte 0 von M4 ist wegen T(0,a)=g(a)=g(−a) exakt null. Es genügt die Matrix auf V\{0}. Setze C=[f(a−b)]_{a,b∈V}, G=I+γC. G hat kleinsten Eigenwert ≥1−γΛ, somit ebenso jede Hauptuntermatrix G₀ auf V\{0}. In T̃ auf V\{0} ist nur der Block A'×A' ungleich null: T'=γI+τB. Weil B symmetrisch und nichtnegativ ist, hat es Operatornorm ≤max Grad≤n' (Zeilensummenabschätzung). Für jeden Vektor z auf V\{0} gilt daher

`zᵀM4 z = zᵀG₀z − zᵀT̃z ≥ (1−γΛ−γ−τn')||z||²`.

Nach §3.3 konvergiert die Klammer gegen `1−1/2−1/36=17/36>0`. Das ist Fables M4-Abschätzung mit expliziter Herleitung. Also M4⪰0 (auf dem Nichtnullblock sogar strikt positiv für hinreichend große q). Die Nullzeile darf nicht in die positive Definitheit einbezogen werden. Dies beweist für den vollen Drei-Punkt-SDP-Wert die Untergrenze

`SDP_{LP+M3+M4}(q) ≥ 1+γn' ≥ (1/12−o(1))q²`.

Die gleiche Aussage folgt a fortiori für LP+M3. Die endlichen Bedingungen für kleine q folgen nicht allein aus dem asymptotischen Beweis; P5 prüft sie separat. Der uniforme Punkt ist eine Pseudolösung, keine echte Packung dieser Größe.

### 3.5 P5 — unabhängige eindimensionale Optimierung

Lesart der in P5 gedruckten Maximierung: τ darf mit γ variieren, s=τ/γ ist der eindimensionale Parameter. Für γ>0 gilt T'=γ(I+sB). Die M3-Schranke lautet γ≤1/F_s, F_s=1ᵀ(I+sB)⁻¹1. Die ausdrücklich verlangte LP-Sicherheitsbedingung ist γ≤1/Λ; sie ist hinreichend, nicht die schwächste mögliche LP-Bedingung. Es gilt 0≤s≤1 und I+sB≻0, d.h. bei λ_min(B)<0 zusätzlich s<−1/λ_min(B). Für gegebenes s ist daher γ=min(1/F_s,1/Λ,1); Λ≥1, so dass die letzte 1 redundant ist. F_s ist konvex, denn in einer orthonormalen Eigenbasis ist `F_s=Σ_i w_i/(1+sλ_i)` mit w_i≥0, `F_s''=2Σ_i w_i λ_i²/(1+sλ_i)³≥0`. Die Minimierung kann über die Ableitung erfolgen. Die streng positive Definitheit macht die gedruckte Form als „max“ problematisch: Es kann nur ein Supremum am singulären Rand geben. Der Code setzt s gegebenenfalls auf (1−10⁻⁸) mal die numerische Randposition; er meldet also einen konkreten randnahen Wert, nicht einen exakt erreichten Maximalwert. Die Eigenwertprüfung und die eindimensionale Auswertung sind numerisch; kein exaktes SDP-Zertifikat.

Zur effizienten, unabhängigen Auswertung wird der volle λ_min(B) berechnet, während F_s auf dem Raum der unter F_q*-Skalaren invarianten Vektoren ausgewertet wird. Jede projektive erlaubte Richtung hat q−1 Nichtnullvektoren, alle Orbitalgrößen sind gleich; der Quotient Q enthält Nachbarzahlen je Zielorbit. Der Code prüft die Gleichheit dieser Nachbarzahlen für jeden Punkt im jeweiligen Orbit und Q=Qᵀ. Weil 1 in diesem invarianten Raum liegt, ist `F_s=(q−1)·1ᵀ(I+sQ)⁻¹1` (exakt). So wird keine Eigenrichtung übersehen, die die PSD-Bedingung betrifft: Der Rand kommt aus B, nicht Q. Ein SDP-Löser wird nicht benutzt.

| q | λ_min(B) | s (randnah) | L_uni ≈ | verlangter Vergleich | numerischer SDP-Optimumwert laut Bericht | M4 (Nichtnullblock) |
|---:|---:|---:|---:|---:|---:|---|
|4|−18,678780|0,053536687|4,289593|8|8|λ_min≈0,020653|
|5|−29,394034|0,034020509|6,044475|11,466|11,465819|λ_min≈0,091932|
|7|−58,331939|0,017143267|11,012782|23,077|23,075616|untere Schranke 0,036010|
|8|−67,034913|0,014917600|15,876803|32,435|32,429726|untere Schranke 0,029484|
|9|−93,329176|0,010714763|18,992887|27|27|untere Schranke 0,149360|

M4 für q=4,5 wurde numerisch direkt aus G₀−T̃ eigenwertgeprüft, weil die einfache hinreichende Schranke dort negativ war. Für q=7,8,9 reicht die stärkere Zeilensummenschranke `1−γΛ−γ−τ max Grad(B)`. Bei allen fünf Fällen ist γΛ<1. Die numerische Ableitung F_s' am rechten Rand ist jeweils negativ; folglich ist die Auswahl nach der numerischen Rechnung randnah optimal (die letzte Stelle hängt von der Randsicherheit ab). Alle Werte liegen klar unter den verlangten Vergleichszahlen **und** unter den im Messbericht eigentlichen numerischen SDP-Werten. Die Auftragszahlen 11,466/23,077/32,435 sind gerundete duale Zertifikatsgrenzen, nicht identische Löser-Optima; die Schlussfolgerung gilt für beide. Der q=8-Wert liegt etwas über der Fable-Heuristik 12–14, q=7 geringfügig über 11. Die Heuristik ist insoweit zu niedrig, aber kein Widerspruch zu Satz U.

Falls man P5 enger liest und τ=γ/((1+ε)Λ) mit ε>0 fest vorgibt, ist nur s<1/Λ zulässig; die oben ausgewertete Menge ist dann eine größere, nach oben begrenzende Optimierung. Auch für die engere Lesart gilt damit der verlangte Vergleich. Zusätzlich wurde im selben P5-Lauf der **explizite** Beweispunkt aus §3.2/§3.3 mit ε=q^(−1/2) ausgewertet (γ ggf. nach LP und der M4-Zeilensummenschranke gekappt; in den fünf Fällen war keine Kappung nötig). Seine Werte sind 2,088302 / 2,665476 / 4,507432 / 6,488217 / 8,988118. Alle Schurkomplemente haben positive Reserve, ebenso die M4-Untergrenze. Der Code prüft die Schurkomplementbedingung und die Fourier-Sicherheit. Diese endlichen Zahlen sind nicht die asymptotische Schranke mit optimaler Konstante und nicht mit den randnahen P5-Werten zu verwechseln.

## 4. Abnahmetabelle und Abbruch

| Gegenstand | Urteil | Begründung / Reparatur |
|---|---|---|
| Lemma D, Zertifikat | bestätigt | Skalarprodukt PSD, Sechsermittelung auch mit Stabilisatoren korrekt. |
| Lemma D, vollständige Normalform | falsch wie formuliert | Nur hinreichende Klasse bewiesen, nicht jeder Dual der vollen Relaxation. |
| Kegel, Sekantenmultiplizität | bestätigt | Direkte Geometrie, auch Randfälle x₂=0. |
| Lemma F, D | bestätigt | Tripelzählung in drei Charakteristikfällen. |
| Lemma F, Fourierformel | bestätigt | Indikatorbilanz, Charakterorthogonalität. |
| #K* unbedingte Formel | falsch wie formuliert | Für p=3 zusätzlich −(q−1)²; die q=9-Kontrollzahl war korrekt. |
| n' in U | falsch wie formuliert | Für p=3 zusätzlich +(q−1)². |
| d_max und Λ≤3q² | bestätigt | Höchstens floor(q/2) Doppelpunkte je E-Sekante. |
| P1 | bestätigt | Alle fünf FFTs stimmen für jeden Eigenwert; q=9 mit Korrektur. |
| U, T-Symmetrien und lineare Schranken | bestätigt | Vollständiges Modell, alle drei g-Schranken. |
| U, M3 und Varianz | bestätigt | Schurkomplement, Parseval und d̄-Abschätzung korrekt. |
| U, LP und Asymptotik | bestätigt mit Präzisierung | ε=q^(−1/2), Λ=3q²+O(q), korrigiertes n'. |
| U, M4 | bestätigt mit Präzisierung | Vollständiger Beweis §3.4; Reserve 17/36−o(1). |
| P5 | bestätigt mit Präzisierung | Numerisch randnahe Werte; Supremum statt zwingend erreichtes Maximum, keine exakten Zertifikate. |
| Satz U, beide SDP-Stufen | bestätigt | Uniformer primal zulässiger Punkt, Konstante 1/12. |

**Abnahmeempfehlung:** Lemma F und Satz U nach Einfügen der lokalen Korrekturen als B; Lemma D als hinreichende Zertifikatsform. Die Aussage ist eine untere Schranke für den *Relaxationswert* (und damit eine Grenze dieser Beweismethode), keine untere Schranke für M(Λ). Sie schließt eine allgemeine obere Schranke M≤(1−c)q² nicht aus. Insbesondere ist weder die Vermutung über den Grenzwert SDP/q² noch eine obere Schranke für alle q erledigt. Keine Aussage über andere Lagen oder stärkere SDP-Hierarchien. Kein P2/P3/P4/P6/P7, kein SDP-Lauf, keine neue Suche nach einem Dual. Der Rechenumfang wurde auf q=4,5,7,8,9 beschränkt; alle geforderten Rechentests liefen im einen Hauptlauf erfolgreich durch. Keine Repo-Änderung.

## 5. Anhänge: vollständiger Code und unveränderte Rohausgabe

Reproduktion: `python -u check.py > raw.txt 2>&1` (Python mit NumPy und SciPy; Versionen am Beginn der Ausgabe). Keine weiteren Berechnungsdateien. Der Code nutzt `scipy.linalg` zur Eigenwertrechnung und ggf. `brentq` für eine eindimensionale Nullstelle, keinen SDP-Löser. Die Gleitkommazahlen des Rechentests sind nicht als exakt rationale Zertifikate zu verstehen. Der analytische Beweis ist davon unabhängig.


SHA-256:

```text
9e439a58978c45023f9bd313617f2b60d9a65fcc71bc96841f5725a0e040afc0  check.py
1deb31cf5cefe604620589d62f338c3688b9c2f5e65f342f695c7ffff8c0e823  raw.txt
```

### check.py

```python
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import sys
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
import numpy as np
import scipy
from scipy.linalg import eigvalsh, eigh
from scipy.optimize import brentq

QS=(4,5,7,8,9)
REF={4:8,5:11.466,7:23.077,8:32.435,9:27}
OPT={4:8,5:11.465819,7:23.075616,8:32.429726,9:27}

def field(q):
    p,e,mod={4:(2,2,[1,1]),5:(5,1,[0]),7:(7,1,[0]),8:(2,3,[1,1,0]),9:(3,2,[1,0])}[q]
    digits=np.array([[(i//p**j)%p for j in range(e)] for i in range(q)])
    powers=p**np.arange(e)
    add=((digits[:,None,:]+digits[None,:,:])%p)@powers
    mul=np.zeros((q,q),dtype=int)
    for a,b in product(range(q),repeat=2):
        c=np.convolve(digits[a],digits[b])%p
        for k in range(2*e-2,e-1,-1):
            c[k-e:k]=(c[k-e:k]-c[k]*np.array(mod))%p
        mul[a,b]=c[:e]@powers
    neg=np.argmax(add==0,axis=1)
    inv=np.argmax(mul==1,axis=1)
    assert np.all(mul[np.arange(1,q),inv[1:]]==1)
    for a in range(q):
        assert np.array_equal(mul[mul[a,:,None],np.arange(q)],mul[a,mul])
        assert np.array_equal(mul[a,add],add[mul[a,:,None],mul[a,np.arange(q)]])
    def pow_(a,k):
        z=1
        for _ in range(k): z=mul[z,a]
        return z
    trace=np.array([sum(0 for _ in []) for a in range(q)])
    for a in range(q):
        z=0
        for j in range(e): z=add[z,pow_(a,p**j)]
        trace[a]=z
    assert np.all(trace<p)
    dual=np.array([sum(int(trace[mul[u,p**j]])*p**j for j in range(e)) for u in range(q)])
    assert len(set(dual))==q
    return p,e,add,mul,neg,inv,dual

def geometry(q):
    p,e,add,mul,neg,inv,dual=field(q)
    N=q**4; powers=q**np.arange(3,-1,-1)
    V=np.array(list(product(range(q),repeat=4)),dtype=np.int16)
    assert np.array_equal(V@powers,np.arange(N))
    C=np.array([(1,t,mul[t,t],mul[mul[t,t],t]) for t in range(q)]+[(0,0,0,1),(0,1,0,0)])
    count=np.zeros(N,dtype=int)
    for a,b in combinations(C,2):
        U=add[mul[np.arange(q)[:,None,None],a],mul[np.arange(q)[None,:,None],b]].reshape(-1,4)@powers
        assert len(set(U))==q*q
        count[U]+=1
    K=count>0; Kstar=K.copy(); Kstar[0]=False
    col=np.unique(mul[np.arange(1,q)[:,None,None],C].reshape(-1,4)@powers)
    assert len(col)==(q+2)*(q-1) and np.all(count[col]==q+1)
    outside=np.ones(N,dtype=bool); outside[0]=False; outside[col]=False
    assert count[outside].max()<=2
    double=np.flatnonzero(outside & (count==2))
    def norm(v):
        i=np.flatnonzero(v)[0]; return tuple(mul[inv[v[i]],v])
    P=np.array(sorted({norm(V[i]) for i in double}))
    D=len(P); Dexp=q*(q-1)//2 if p==3 else (q-1)*(q-2)//2
    assert D==Dexp and len(double)==D*(q-1)
    Kexp=q*(q-1)*(q*q+q+4)//2-(q-1)**2*(p==3)
    assert Kstar.sum()==Kexp
    def incid(W):
        z=np.zeros((N,len(W)),dtype=int)
        for j in range(4): z=add[z,mul[V[:,j,None],W[None,:,j]]]
        return (z==0).sum(axis=1)
    r=incid(C); d=incid(P)
    assert r[1:].max()<=4 and d[1:].max()<=3*q/2+1
    assert (r[1:]==4).sum()==(q-1)*D//3
    spec=np.fft.fftn(Kstar.reshape((p,)*(4*e))).reshape(-1)[dual[V]@powers]
    predicted=q*q*r*(r-3)//2+(q+2)*(q-1)//2+D-q*d
    predicted[0]=Kexp
    err=np.max(np.abs(spec-predicted)); assert err<1e-8
    assert predicted.sum()==0 and (predicted**2).sum()==N*Kexp
    lam=int(np.max(np.abs(1+predicted[1:])))
    assert lam<=3*q*q
    A=np.flatnonzero(~K); n=len(A)
    assert n==(q**4-3*q*q+4*q-2)//2+(q-1)**2*(p==3)
    assert np.array_equal(Kstar, Kstar[neg[V]@powers])
    print('P1 q',q,'p',p,'D',D,'K*',Kexp,'nprime',n,'r4 hyp',(r[1:]==4).sum()//(q-1),'dmax',d[1:].max(),'Lambda',lam,'FFT maxerr',err)
    print(' spectrum', sorted(Counter(predicted).items()))
    # all difference indices, row by row to avoid 3D giant temporaries
    def matrix(ids,allowed):
        mat=np.empty((len(ids),len(ids)),dtype=np.float64)
        for i,a in enumerate(V[ids]):
            idx=add[a,neg[V[ids]]]@powers
            mat[i]=allowed[idx]
        assert np.array_equal(mat,mat.T)
        return mat
    return V,A,~K,lam,matrix,n,N,predicted

def uniform(q,V,A,allow,lam,matrix,n,N,predicted):
    B=matrix(A,allow)
    deg=B.sum(axis=1); dbar=deg.mean()
    var=np.sum((deg-dbar)**2)
    assert var<=lam**2*n+1e-6 and dbar>=n*n/N-lam-1e-8
    # P5: full spectrum endpoint, scalar orbit quotient for 1-resolvent.
    # Equal-sized projective scalar orbits, inferred from rows by normalization
    p,e,add,mul,neg,inv,dual=field(q)
    v=V[A]; first=np.argmax(v!=0,axis=1)
    rep=mul[inv[v[np.arange(n),first],None],v] @ (q**np.arange(3,-1,-1))
    reps, idx, group=np.unique(rep,return_index=True,return_inverse=True)
    assert np.all(np.bincount(group)==q-1)
    Q=np.array([np.bincount(group,weights=B[i],minlength=len(reps)) for i in idx])
    assert np.array_equal(Q,Q.T)
    for i in range(n): assert np.array_equal(np.bincount(group,weights=B[i],minlength=len(reps)),Q[group[i]])
    ev,Z=eigh(Q); weights=(q-1)*(Z.sum(axis=0)**2)
    lo=float(eigvalsh(B,subset_by_index=[0,0])[0]); assert lo>=-lam-1e-7
    end=min(1.,-1/lo) if lo<0 else 1.
    # strict endpoint excluded if singular. f convex: f'' >=0.
    right=end*(1-1e-8) if lo<0 and end==-1/lo else end
    def f(s): return float(np.sum(weights/(1+s*ev)))
    def fp(s): return float(-np.sum(weights*ev/(1+s*ev)**2))
    s=0. if fp(0)>=0 else (brentq(fp,0,right,xtol=1e-14) if fp(right)>0 else right)
    gam=min(1/f(s),1/lam); tau=s*gam
    obj=1+gam*n
    assert obj<REF[q] and obj<OPT[q]
    print('P5 q',q,'dbar',dbar,'var',var,'Bmin',lo,'s_end',end,'s_used',s,'fprime',fp(s),'gamma',gam,'tau',tau,'L_uni',obj,'ref',REF[q],'numerical_SDP',OPT[q],'gammaLambda',gam*lam)
    # M4 finite at P5 point: analytic bound or dense eigensolve if necessary.
    # g convolution principal matrix = I + gamma*Bfull; T supported on A'.
    lower=1-gam*lam-gam-tau*deg.max()
    if lower>=0:
        print(' P5 M4 certified lower',lower)
    else:
        ids=np.arange(1,N); F=matrix(ids,allow); F*=gam
        F.flat[::N]+=1
        F[np.ix_(A-1,A-1)]-=gam*np.eye(n)+tau*B
        m4=float(eigvalsh(F,subset_by_index=[0,0])[0]); print(' P5 M4 min eig',m4,'simple lower',lower)
    # explicit theorem point, epsilon = q^(-1/2), cap by LP and M4 sufficient bound.
    eps=q**(-0.5); s0=1/((1+eps)*lam); rho=s0*dbar
    kap=1/(eps*(1+eps)*(1+rho))
    ga=(1+rho)/((1+kap)*n)
    g0=min(ga,1/lam,1/(lam+1+s0*deg.max()))
    t0=s0*g0
    assert g0*f(s0)<=1+1e-10 and g0*lam<=1+1e-10
    assert 1-g0*lam-g0-t0*deg.max()>=-1e-10
    print(' U finite q',q,'eps',eps,'rho',rho,'kappa',kap,'gamma_uncapped',ga,'gamma_used',g0,'objective',1+g0*n,'M3 Schur',1-g0*f(s0),'M4 lower',1-g0*lam-g0-t0*deg.max())

if __name__=='__main__':
    print('Python',sys.version.replace('\n',' '),'numpy',np.__version__,'scipy',scipy.__version__)
    for q in QS:
        V,A,allow,lam,matrix,n,N,predicted=geometry(q)
        uniform(q,V,A,allow,lam,matrix,n,N,predicted)
    print('ALL P1 AND P5 CHECKS PASSED')
```

### raw.txt (unverändert, stdout + stderr)

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0] numpy 2.3.5 scipy 1.17.0
P1 q 4 p 2 D 3 K* 144 nprime 111 r4 hyp 1 dmax 3 Lambda 33 FFT maxerr 0.0
 spectrum [(np.int64(-16), 3), (np.int64(-8), 72), (np.int64(-4), 84), (np.int64(0), 9), (np.int64(8), 72), (np.int64(12), 12), (np.int64(32), 3), (np.int64(144), 1)]
P5 q 4 dbar 42.86486486486486 var 252.97297297297305 Bmin -18.678779875342908 s_end 0.053536687442848396 s_used 0.05353668690748152 fprime -437.84826385868365 gamma 0.029635973508993108 tau 0.0015866118349493804 L_uni 4.289593059498235 ref 8 numerical_SDP 8 gammaLambda 0.9779871257967725
 P5 M4 min eig 0.020652869363598406 simple lower -0.08695369105323462
 U finite q 4 eps 0.5 rho 0.865956865956866 kappa 0.7145574250182882 gamma_uncapped 0.009804525628908763 gamma_used 0.009804525628908763 objective 2.0883023448088727 M3 Schur 0.4164943215565554 M4 lower 0.6567425673757801
P1 q 5 p 5 D 6 K* 340 nprime 284 r4 hyp 2 dmax 4 Lambda 51 FFT maxerr 7.105427357601002e-15
 spectrum [(np.int64(-15), 76), (np.int64(-10), 176), (np.int64(-5), 128), (np.int64(0), 16), (np.int64(5), 24), (np.int64(10), 68), (np.int64(15), 112), (np.int64(20), 16), (np.int64(50), 8), (np.int64(340), 1)]
P5 q 5 dbar 121.05633802816901 var 14079.098591549295 Bmin -29.394033762457344 s_end 0.03402050933469432 s_used 0.034020508994489225 fprime -1293.4285709075916 gamma 0.017762236434030236 tau 0.0006042803243661699 L_uni 6.0444751472645875 ref 11.466 numerical_SDP 11.465819 gammaLambda 0.905874058135542
 P5 M4 min eig 0.09193233097416649 simple lower -0.007631259656469866
 U finite q 5 eps 0.4472135954999579 rho 1.6401543588365994 kappa 0.585225241358838 gamma_uncapped 0.005864351590155668 gamma_used 0.005864351590155668 objective 2.6654758516042096 M3 Schur 0.36681607375346614 M4 lower 0.6840095750961153
P1 q 7 p 7 D 15 K* 1260 nprime 1140 r4 hyp 5 dmax 7 Lambda 99 FFT maxerr 4.973799150320701e-14
 spectrum [(np.int64(-35), 54), (np.int64(-28), 312), (np.int64(-21), 504), (np.int64(-14), 216), (np.int64(-7), 324), (np.int64(7), 108), (np.int64(14), 72), (np.int64(21), 258), (np.int64(28), 432), (np.int64(35), 90), (np.int64(91), 18), (np.int64(98), 12), (np.int64(1260), 1)]
P5 q 7 dbar 530.0947368421052 var 176713.76842105266 Bmin -58.33193861402593 s_end 0.017143267029351733 s_used 0.017143266857919063 fprime -5889.205558392608 gamma 0.008783142171668151 tau 0.00015057175009994988 L_uni 11.012782075701692 ref 23.077 numerical_SDP 23.075616 gammaLambda 0.8695310749951469
 P5 M4 certified lower 0.03601045702631345
 U finite q 7 eps 0.37796447300922725 rho 3.8857985065762586 kappa 0.3929845231352981 gamma_uncapped 0.0030766947460529066 gamma_used 0.0030766947460529066 objective 4.507432010500313 M3 Schur 0.2806784452604615 M4 lower 0.6794976652557172
P1 q 8 p 2 D 21 K* 2128 nprime 1967 r4 hyp 7 dmax 9 Lambda 113 FFT maxerr 0.0
 spectrum [(np.int64(-56), 49), (np.int64(-40), 147), (np.int64(-32), 931), (np.int64(-24), 441), (np.int64(-16), 588), (np.int64(-8), 217), (np.int64(8), 147), (np.int64(24), 441), (np.int64(32), 343), (np.int64(40), 735), (np.int64(56), 7), (np.int64(112), 49), (np.int64(2128), 1)]
P5 q 8 dbar 933.4377224199288 var 319558.12099644134 Bmin -67.03491297398332 s_end 0.01491759973475473 s_used 0.014917599585578731 fprime -8225.357362086976 gamma 0.007563194136000931 tau 0.00011282470170885898 L_uni 15.876802865513831 ref 32.435 numerical_SDP 32.429726 gammaLambda 0.8546409373681052
 P5 M4 certified lower 0.029484154855389258
 U finite q 8 eps 0.3535533905932738 rho 6.102833383066496 kappa 0.29419682076334697 gamma_uncapped 0.002790146060676522 gamma_used 0.002790146060676522 objective 6.488217301350718 M3 Schur 0.22649673825729688 M4 lower 0.6644110027643235
P1 q 9 p 3 D 36 K* 3320 nprime 3240 r4 hyp 12 dmax 12 Lambda 135 FFT maxerr 2.842170943040401e-14
 spectrum [(np.int64(-73), 72), (np.int64(-46), 1152), (np.int64(-37), 648), (np.int64(-28), 576), (np.int64(-19), 1152), (np.int64(-1), 200), (np.int64(17), 576), (np.int64(44), 1800), (np.int64(53), 288), (np.int64(134), 96), (np.int64(3320), 1)]
P5 q 9 dbar 1587.3555555555556 var 501862.4 Bmin -93.3291757667705 s_end 0.010714763007218651 s_used 0.01071476290007102 fprime -15859.59644217071 gamma 0.005553360282391912 tau 5.950293872450079e-05 L_uni 18.992887314949794 ref 27 numerical_SDP 27 gammaLambda 0.7497036381229082
 P5 M4 certified lower 0.14935979081932513
 U finite q 9 eps 0.3333333333333333 rho 8.818641975308642 kappa 0.22915592661980863 gamma_uncapped 0.002465468366118008 gamma_used 0.002465468366118008 objective 8.988117506222345 M3 Schur 0.18606901842353396 M4 lower 0.6427399367030221
ALL P1 AND P5 CHECKS PASSED
```
