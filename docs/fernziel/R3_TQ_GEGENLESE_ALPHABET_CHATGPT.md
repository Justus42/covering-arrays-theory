# Gegenlese ALPHABET (ChatGPT)

**Gesamturteil:** Satz S und Satz S′ tragen. Insbesondere kostet jede Überdeckung, welche (H) erfüllt, bei festem r, t≥2q−2 und g=o(√q) mindestens `(rg−o(1))q^{t−1}` Überschuss. Der lineare Zuschlag in g ist innerhalb dieser Klasse damit optimal im angegebenen Sinn. Die Mittelwertidentität und Lemma N sind richtig; die anschließende allgemeine Faserbehauptung §2.11 ist falsch (explizites Gegenbeispiel unten). Die Ausdünnungsfolgerung §2.10 bleibt eine Skizze, und die globale Gleichverteilungsforderung ist stärker als das Bewiesene. Keine dieser Korrekturen berührt Satz S′. Alle verlangten Rechnungen P1–P5 wurden ausgeführt; alle Assertions bestanden.

## 0. Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fester Commit [`3a9968a1a5eb19de429608de714c7aefd7783ab3`](https://github.com/Justus42/covering-arrays-theory/commit/3a9968a1a5eb19de429608de714c7aefd7783ab3). Keine Repo-Änderung. Gelesen:

- [Auftrag zur Gegenlese](https://github.com/Justus42/covering-arrays-theory/blob/3a9968a1a5eb19de429608de714c7aefd7783ab3/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_ALPHABET.md).
- [Fables Lieferung](https://github.com/Justus42/covering-arrays-theory/blob/3a9968a1a5eb19de429608de714c7aefd7783ab3/docs/fernziel/claude/R3_TQ_ALPHABET_FABLE.md), vollständig, einschließlich P1–P5.
- [Manuskript](https://github.com/Justus42/covering-arrays-theory/blob/3a9968a1a5eb19de429608de714c7aefd7783ab3/docs/manuskript/r3r4_manuskript.tex), §§3,9 und zusätzlich §6 mit den tatsächlich dort stehenden Lückenabschätzungen (Zeilen 213–307, 590–599, 464–503).
- Der ausdrücklich genannte ursprüngliche Fable-Auftrag `docs/fernziel/AUFTRAG_FABLE_ALPHABET.md` lieferte am selben Commit GitHub 404. Er konnte nicht gelesen werden; die vollständige Lieferung und die übrige Lesebasis sind verfügbar. Keine Annahmen über den fehlenden Text. Die in der Gegenlese verlangten Teilfragen sind damit dennoch bearbeitbar.

Ein Durchgang in der verlangten Reihenfolge, nur Prüfung, kurze Reparaturen und ein Gegenbeispiel zu einer als bewiesen bezeichneten Nebenbehauptung. Keine neue Bauweise zur Alphabetfrage, keine Literaturprioritätsbehauptung. Rechenverfahren: exakte Körperarithmetik (F4 = F2[X]/(X²+X+1), sonst Primkörper), Determinanten über dem Körper, Python/NumPy, rationale Brüche für P5. P1 vollständig; P2/P3 je 256 unabhängige Stichproben pro Parameterpaar mit festem Seed. P4 gieriges Löschen bis zur Inklusionsminimalität (kein Minimum der Kardinalität behauptet), wie in P4 zugelassen. Als konkrete Surjektion werden alle g Zusatztags demselben projektiven Punkt 0 zugeordnet. Dies ist eine selbst gewählte zulässige Prüfinstanz; die Handbeweise gelten für beliebige Surjektionen. Keine Aussage über die Varianz für alle Surjektionen aus diesem Test.

Notation wie im Prüfgegenstand: `n=t+r`, `D=t+2r−1`, `q=s+1+g`, `s` Primzahlpotenz, `π:Q→PG(1,s)` surjektiv, `P₀` Grundalphabet (bei der etikettierten Rang-Menge ein Schnitt), `Z=Q\P₀`, `|Z|=g`. `m(b_i)` bezeichnet die Fasergröße, nicht eine Zeilenzahl. In der Zählung zu S/S′ darf C auch ein Array mit wiederholten Zeilen sein; dann zählen Zeilenindizes.

## 1. Mittelwert und Zwillingszeilen

**Urteil: bestätigt mit Präzisierungen.**

### 1.1 Exakte Mittelwertidentität

Für jedes feste Wort a sind die Bilder `T_i u_{π(a_i)}` unabhängig und uniform in `F_s^D`, wenn die linearen Abbildungen unabhängig uniform gewählt werden. Denn die Auswertung an einem Nichtnullvektor ist surjektiv und alle Fasern haben gleiche Größe. Die Abhängigkeit einzelner Mitgliedschaftsereignisse für verschiedene Wörter ist unerheblich. Mit `p=1−∏_{h=r}^{t+2r−1}(1−s^{-h})` folgt exakt

`E|A_T^π|=q^(t+r)p=q^t μ₀ λ`, `μ₀=(s+1)^r p`, `λ=(q/(s+1))^r`.

Die Identität ist unabhängig von der Faserverteilung, nicht bloß eine Folge der geometrischen Summenschranke. Bei festem r≥1 und t≥1 gibt es mindestens zwei Faktoren. Die Summe der ersten beiden Ausfallwahrscheinlichkeiten ist `s^{-r}+s^{-r−1}`; die übrigen Summanden sind `O_r(s^{-r−2})` (geometrische Reihe), die Summe der paarweisen Produkte ebenfalls `O_r(s^{-r−2})` (für r=1 beginnt sie mit s^{-3}). Bonferroni liefert damit `p=s^{-r}(1+1/s+O_r(s^{-2}))` gleichmäßig in t≥1. Also `μ₀=1+(r+1)/s+O_r(s^{-2})`. Für `g=o(√q)` (allgemeiner g=o(q) für die relative Fehlerform) folgt durch Binomialentwicklung und `s=q−1−g`:

`q(μ₀λ−1)=rg+r+1+O_r((g+1)^2/q)`.

Bei t=0,r=1 fehlt der zweite Faktor; diese Randlage ist nicht im Zielbereich und die gedruckte Entwicklung darf nicht darauf ausgedehnt werden. Für r=3 ist die Konstante 3g+4 des Manuskripts §6 bestätigt. Das Manuskript liefert einen Existenz-Upper-Bound; weder diese noch die Mittelwertformel behauptet, jede Wahl T habe genau die mittlere Größe. Die Zerlegung in projektiven und Etikettenanteil ist exakt.

### 1.2 Zwillingsdeutung und Quantoren

Die Zellenformel ist durch disjunkte Aufteilung nach dem projektiven Wort b exakt:

`|{w∈A_T^π:w_F=a}|=Σ_{b∈A_T,b_F=π(a)} ∏_{i∉F}m(b_i)`.

Bei einem b mit mehrfacher Faser an einer freien Stelle i enthält das volle Urbild alle Etikettenvarianten, darunter Paare mit Hammingabstand 1. Dies sind keine Reparaturzeilen für fehlende Tupel: Alle Tupel werden bereits mit kanonischen Etiketten an den freien Stellen überdeckt. Für festes F und ein Zusatzsymbol z an einer freien Stelle i ist die erwartete Zahl der entsprechenden Zeilen `q^{n−1}p`, weil es genau `q^{n−1}` Wörter mit w_i=z gibt. Mit sonst kanonischen freien Etiketten beträgt sie `q^t(s+1)^{r−1}p=q^t μ₀/(s+1)`. Letzteres zählt den exakten Ein-Zusatzsymbol-Anteil im Vergleich zum kanonischen freien Urbild; aufsummiert über rg Möglichkeiten erhält man den führenden Anteil, Mehrfachzusatzsymbole liefern die höheren Binomialterme. Der erwartete Unterschied zum kanonischen freien Urbild ist exakt `q^t μ₀(λ−1)`.

Die Angabe „in einem Anteil 1/(s+1) der Zellen“ ist nicht als exakte Aussage für jedes T zu verstehen: die Vervollständigungen können sich konzentrieren und nicht eindeutig sein. Für jedes feste a hat die Zahl projektiver Vervollständigungen Erwartung μ₀ und ist stets mindestens 1. Somit ist der erwartete Anteil nicht eindeutiger Zellen höchstens μ₀−1, auch bei fest gewählter Surjektion; dies ist eine Aussage im Mittel, keine Behauptung über jedes T oder über eine eindeutige Zuweisung aller Mehrfachzeilen. Die Größenordnung `r q^{t−1}` je Zusatzsymbol im Zielregime stimmt. §1.3 ist entsprechend eine asymptotische Dichtelesart, keine exakte Dichte pro T.

## 2. Satz S, S′, Lemma N und Geltungsbereich

**Urteil: S/S′ und Lemma N bestätigt; Nebenfolgerungen teilweise falsch wie formuliert.**

### 2.1 (H), G-Rang

Die präzise Bedingung (H) fordert ein und dasselbe Grundalphabet P₀ mit q−g Symbolen und für jedes F und jedes Tupel a auf F wenigstens einen Zeugen mit allen freien Stellen in P₀. Sie fordert nicht, dass die festgelegten Stellen in P₀ liegen. Ein festes P₀ reicht; die Zeugen dürfen für verschiedene F und a unterschiedlich sein. A_T^π erfüllt (H), weil die nichtleeren Fasern alle ein kanonisches Etikett besitzen. Für G-Rang mit beliebigen Zusatzvektoren ist derselbe Quotientenbeweis aus Manuskript §3 gültig: Der festgelegte Rang ist höchstens t; bei Rang<t ist jede Ergänzung abhängig; bei Rang=t hat der Quotient Dimension 2r−1, und die r Grundabbildungen K²→Quotient besitzen auf der direkten Summe einen nichttrivialen Kern. Aus einem Kernvektor erhält man eine Grundsymbol-Ergänzung und eine Relation. Injektivität der Einzelabbildungen ist nicht nötig (ein Einzelkern reicht ebenfalls). Bei unabhängig uniform gewählten Grundabbildungen UND Zusatzvektoren hat jedes Wort Abhängigkeitswahrscheinlichkeit p. Bei deterministischen beliebigen Zusatzvektoren gilt die Überdeckung immer, aber der identische Mittelwert ist dann nicht garantiert (Nullvektoren erhöhen ihn). P3 prüft dies explizit.

(H) ist eine operationale, architekturunabhängige Eigenschaft, keine notwendige Bedingung für jedes denkbare „Grundstruktur plus Zusatzsymbole“-Verfahren. Sie kann auch bei ganz anders gebauten Arrays gelten. Umgekehrt müssen ausgedünnte Rang-Arrays oder Reparaturen, welche freie Zusatzsymbole benötigen, (H) nicht erfüllen. Daher ist die Ausschlussreichweite genau die Klasse der (H)-Arrays, einschließlich der beschriebenen Varianten soweit sie diese freie Ergänzung wirklich garantieren. Keine Folgerung für sämtliche denkbaren Erweiterungsarchitekturen. Bei g=0 ist die Schranke trivial. Die Bedingung eines gemeinsamen P₀ darf nicht durch je F wechselnde Grundalphabete ersetzt werden.

### 2.2 Satz S

Fixiere F, für das (H) gilt, und i außerhalb F. Wähle je F-Tupel einen Zeugen; wegen unterschiedlicher Tupel sind q^t Zeilenindizes verschieden, alle mit w_i∈P₀. Wähle F′ der Größe t mit i∈F′ (möglich für t≥1). Die g q^{t−1} verschiedenen F′-Tupel mit Zusatzsymbol an i verlangen ebenso viele verschiedene Zeilen mit w_i∈Z. Beide Gruppen sind disjunkt. Somit `N≥q^t+g q^{t−1}`. Gilt auch mit Wiederholungen und für jedes T, nicht nur im Mittel. §2.6 ist richtig: Für g≥1 ist `gq^{t−1}>(q−1)q^{t−2}` im relevanten Bereich.

### 2.3 Satz S′ — vollständige Zählung

Sei `B=q^t` und `Z(w)={i:w_i∈Z}`. Für jedes F der Größe t, I=F^c, sind nach (H) wenigstens B Zeilen frei von Zusatzsymbolen in I. Deshalb

`N−B≥Σ_w 1_{I∩Z(w)≠∅}`.

Mittelung über gleichverteilte r-Mengen I liefert `N−B≥Σ_w P(I∩Z(w)≠∅)`. Fixiere eine t-Menge F₀ und wähle für jedes der B Tupel a einen Zeugen w(a) (nur Überdeckung nötig). Es sind verschiedene Zeilenindizes. Für `S(a)={i∈F₀:a_i∈Z}` gilt `S(a)⊆Z(w(a))`. Alle Summanden sind nichtnegativ; Beschränkung auf die ausgewählten Zeilen und Monotonie liefern

`N−B≥Σ_a P_I(I∩S(a)≠∅)`.

Bei uniformem a sind die Ereignisse a_i∈Z unabhängig mit Wahrscheinlichkeit θ=g/q. Für festes I ist die Wahrscheinlichkeit des Treffers exakt `1−(1−θ)^|I∩F₀|`. Vertauschung der endlichen Summen ergibt die erste behauptete Ungleichung. Auf dem Ereignis I⊆F₀ ist der Exponent r; die übrigen Beiträge sind nichtnegativ. Somit

`N−B≥B E_I[1−(1−θ)^|I∩F₀|]≥B·binom(t,r)/binom(t+r,r)·[1−(1−g/q)^r]`.

Für t<r ist der zweite Ausdruck mit binom(t,r)=0 zulässig, für das Ziel t≥2q−2 und festes r ist t≥r schließlich erfüllt. Die exakte erste Formel kann stärker sein, siehe P5. Kein Rangargument und keine Unabhängigkeit der Zeugen vorausgesetzt.

### 2.4 Asymptotik und Bedeutung des Zuschlags

Eine zufällige r-Menge trifft die r Positionen außerhalb F₀ mit Wahrscheinlichkeit höchstens `r²/(t+r)` (Vereinigungsabschätzung über diese r Positionen). Daher `binom(t,r)/binom(t+r,r)≥1−r²/(t+r)≥1−r²/t`. Bonferroni für r unabhängige Bernoulli-Ereignisse ergibt `1−(1−g/q)^r≥rg/q−binom(r,2)g²/q²`. Für festes r, t≥2q−2, g=o(√q) folgt

`(N−B)/q^{t−1}≥rg−O_r(g/t+g²/q)=rg−o(1)`.

Die gleiche Rechnung funktioniert bei t=Ω(q), also auch bei t=q−1; der verlangte Bereich ist jedenfalls erfüllt. Das Manuskript/der Mittelwert liefert für eine (H)-Konstruktion einen oberen Koeffizienten `rg+r+1+o(1)`. Somit ist der lineare Term in g (insbesondere bei g→∞) optimal; die additive Konstante in der Lücke von ungefähr r+1 ist nicht bestimmt. Bei festem g ist dies keine Behauptung, dass rg der exakte optimale Koeffizient wäre. Eine g-unabhängige Konstante bei g→∞ im genannten Regime ist innerhalb (H) ausgeschlossen, nicht für beliebige CAs.

### 2.5 Zusatzsymbole und notwendige Bedingung außerhalb (H)

§2.8: Die Anzahl der Zeilen mit mindestens einem Zusatzsymbol ist mindestens `B(1−(1−g/q)^t)`, weil die entsprechenden F-Tupel verschiedene Zeugen haben. Für t≥2q−2 folgt `≥B[1−exp(−2g(1−1/q))]`. Die angegebene Zahl 0,8385 ist der Anteil relativ zu B, nicht automatisch relativ zu N. Der tatsächliche garantierte Anteil aller N Zeilen ist `≥(B/N)[1−(1−g/q)^t]`. Bei N=B+O(q^{t−1}) ist B/N=1−O(1/q), sodass die beabsichtigte Lesart für fast optimale Arrays stimmt. Der Ausschluss „Zusatzsymbole nur in Überschusszeilen“ ist in diesem Regime richtig: die Zahl der notwendigen Zusatzsymbolzeilen ist für g≥1 von Ordnung B, der Überschuss nur O(B/q). Für allgemeine große Arrays folgt der Ausschluss nicht.

§3: Sei h_F die Anzahl der F-Zellen ohne Grundalphabet-Zeugen an den freien Stellen. Jetzt ist die Zahl guter Zeilen wenigstens B−h_F, also `N−B+h_F≥Σ_w 1_{I∩Z(w)≠∅}`. Dieselbe Mittelung wie oben gibt `E_F h_F≥B E_I[1−(1−θ)^|I∩F₀|]−(N−B)`. Bei N≤B+c q^{t−1} folgt exakt die behauptete asymptotische Untergrenze `(rg−c−o(1))q^{t−1}`. Diese Reparatur ist direkt, nicht bloß eine Kontraposition (welche zunächst nur mindestens eine schlechte Zelle liefern würde). h_F zählt Zellen, deren **jede** Vervollständigung mindestens ein Zusatzsymbol an einer freien Stelle besitzt; nicht Zellen, deren freie Stellen sämtlich Zusatzsymbole sein müssen. Es folgt eine untere Schranke für einen Trefferanteil, nicht die behauptete vollständige Gleichverteilung der Symbole oder eine Gleichheit mit dem Produktwert. Die Formulierung „kein abgeschlossenes Teilalphabet“ ist nur im quantitativ bewiesenen Sinn für g≫c richtig.

### 2.6 Lemma N und Ausdünnung

Beide Punkte des Lemmas stimmen. Ist b das einzige projektive Wort auf der F′-Zelle, so hat jeder Zeuge für jede Hebung auf F′ zwangsläufig Projektion b. Wenn i∈F′, j∉F′ und die Faser an j singleton ist, variiere allein die m(b_i) Etiketten an i. Die m(b_i) gewählten Zeugen sind verschieden, stimmen auf F′\{i} überein und haben an j dasselbe einzige Etikett. Also liegen sie alle in einer F-Zelle für F=F′−i+j. Für r=1 sind es sogar Hammingabstand-1-Zeilen, für r>1 können andere freie Stellen variieren. Die Lemmaaussage verlangt nur gemeinsame F-Zelle, nicht Hammingabstand 1 in allen Fällen.

Wichtig für P4: N(1) erzwingt im Allgemeinen **eine Zeile aus jeder vorgeschriebenen Hebungsgruppe**, nicht jedes einzelne Wort des vollen Urbilds. Eine einzelne Zeile ist aus diesem Argument zwingend, wenn diese Gruppe ein Singleton ist. P4 prüft genau diese Gruppenbedingungen, sämtliche Singleton-Gruppen und die N(2)-Zählung am jeweiligen gierig ausgedünnten CA. Das ist keine Suche nach allen minimalen CAs.

§2.10 bleibt Skizze: Für einen festen a ist die erwartete Zahl projektiver Vervollständigungen μ₀, daher ist der erwartete Anteil nicht eindeutiger Zellen O_r(1/s); dies beweist die behauptete gewichtete Zählung erzwungener Mehrfachbelegungen für typisches T nicht. Insbesondere muss bei der globalen Summierung verhindert werden, dass dieselbe Mehrfachbelegung mehrfach angerechnet wird. Und (H) geht beim Ausdünnen nicht automatisch auf C über. Kein Beweis der dortigen Schranke `rg−O_r(1)` für beliebige ausgedünnte C. Entsprechend bleibt „höchstens der projektive Anteil entfernbar“ unbelegt. Abbruchregel: nicht zu einer neuen Ausdünnungsstrategie ausbauen.

### 2.7 §2.11 — widerlegt wie formuliert

Die Behauptung, `C∩π^{-1}(b)` müsse für jedes b∈A_T ein CA auf den mehrdeutigen Koordinaten sein, folgt nicht aus Lemma N. Eine auf F vorgeschriebene Hebung kann von einer ganz anderen projektiven Vervollständigung bedient werden, wenn b dort nicht eindeutig ist.

Explizite kleine Negativkontrolle im Parameterbereich von P1: s=2,g=1,q=4,t=2,r=1, alle drei linearen Abbildungen null. Dann ist A_T^π=Q³. Nehme die in P1 verwendete Surjektion `π(0)=π(3)=0, π(1)=1, π(2)=2` und als überdeckende Teilmenge die 16 Wörter `(x,y,x+y mod 4)`. Jede Zweierprojektion ist bijektiv. Für b=(0,0,0) ist die Faser auf den drei Koordinaten `{0,3}³`, und ihr Schnitt mit C besteht nur aus `000,033,303`. Insbesondere fehlt die Zweierprojektion `(3,3)` an den ersten beiden Stellen. Der Schnitt ist **kein CA der Stärke 2** auf den drei doppelt etikettierten Koordinaten. Code prüft die volle Überdeckung und die fehlende Projektion. Das ist eine Gegenprobe zur Nebenbehauptung, kein neuer Bauvorschlag im asymptotischen Zielregime.

Eine bedingte Lesart wäre möglich: Wenn für jedes benötigte Koordinatenpaar bzw. jede t-Teilmenge der mehrdeutigen Koordinaten eine t-Projektion existiert, die b eindeutig festlegt, dann liefert N(1) die entsprechenden Hebungen. Ohne diese Zusatzbedingung ist keine solche Folgerung zulässig. Selbst die Angabe `j(b)≈ng/q≈2g` braucht Präzisierung: Für uniformes projektives b ist der Erwartungswert von j gleich `n h/(s+1)` mit h=Zahl der Punkte mit Fasergröße>1, h≤g. Bei uniformem etikettiertem Wort beträgt er `n(g+h)/q`. Auf einem festen A_T besteht keine automatische Uniformität. Und n≈2q gilt nicht für beliebiges t≥2q−2. Das ist ein weiterer Grund, die Ersparnisaussage aus §2.11 nicht abzunehmen.

## 3. Unabhängige Rechnung P1–P5

**Urteil: sämtliche Prüfungen bestanden, mit korrekter Gruppenlesart von P4.**

### P1 und P4 vollständig für s=2

Alle 64 linearen Abbildungen F2²→F2³ werden über ihre beiden Spalten enumeriert; alle 64³=262144 geordneten Tripel werden ohne Quotientierung vor der Determinantenprüfung ausgewertet. Für jedes Tripel wird ein 27-Bit-Muster der abhängigen projektiven Wörter aufgebaut. Genau 244 verschiedene Muster kommen vor. Die folgenden Zählungen hängen nur von diesem Muster und der gewählten Surjektion ab; daher genügt es, jedes Muster einmal zu prüfen und die Resultate mit den tatsächlichen Häufigkeiten zu gewichten. Dies ist keine Stichprobe für P1.

| Größe | Ergebnis |
|---|---:|
| Mittelwert | exakt 43 |
| Minimum | 23 (1344 Abbildungstripel) |
| Maximum | 64 |
| Satz-S-Untergrenze | 20, überall erfüllt |
| Tripel mit N(1)-Gruppen | 222264 |
| Tripel mit nichttrivialer N(2)-Prüfung | 185472 |
| Tripel mit mindestens einer nicht-singleton erzwungenen Gruppe | 188664 |

Die vollständige Größenverteilung steht in der Rohausgabe. Für alle Muster wird (H) für alle drei Zweierprojektionen direkt geprüft, danach gierig ausgedünnt und N(1)/N(2) getestet. Der Löschalgorithmus entfernt eine Zeile nur wenn alle drei von ihr gedeckten Tupel weiterhin bedeckt sind; nach einem Durchgang ist jede verbliebene Zeile wegen eines einmal bedeckten Tupels unentbehrlich. Kardinalitätsoptimalität ist nicht erforderlich und nicht behauptet. Die 188664 Tripel zeigen, weshalb eine bloße Liste angeblich individuell erzwungener Wörter nicht die allgemeine Aussage N(1) darstellt.

### P2, P3 und P4 – Stichproben

Je (s,g) 256 unabhängige uniform gewählte Tripel; für G-Rang dieselben Grundabbildungen und unabhängig uniforme Zusatzvektoren. Alle Reihen bestehen die Überdeckungsprüfung mit kanonischen freien Etiketten und die Satz-S-Untergrenze. Die Nullvariante wird für dieselben Parameter und Grundabbildungen separat gezählt; die Mengeninklusion der Zufallsvariante in die Nullvariante wird wortweise geprüft. Die nachfolgenden Zahlen sind Stichprobenmittel (auf drei Dezimalen), keine zertifizierten Optima. Exakte p, Minima/Maxima, Standardfehler, N-Gruppenzahlen und alle weiteren Angaben stehen in der Originalausgabe.

| s | g | q | E exakt (gerundet) | P2 Mittel | P3 Mittel | P3 Null | P4 ausgedünnt |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|1|6|66,498|65,668|65,629|128,875|56,063|
|4|2|7|105,596|105,703|103,953|256,422|84,789|
|5|1|7|81,683|82,629|81,102|178,547|74,305|
|5|2|8|121,930|125,270|124,141|348,191|105,738|
|7|1|9|118,680|118,359|118,422|300,223|113,211|
|7|2|10|162,798|162,316|164,324|571,988|151,238|

Die exakten Erwartungswerte in Fables P2 sind auf die gegebene Genauigkeit richtig. Alle Abweichungen der P2/P3-Stichprobenmittel liegen unter zwei empirischen Standardfehlern; keine Auffälligkeit, keine statistische Beweisbehauptung. Insgesamt 1536 Stichproben je P2 und P3, alle P4-Prüfungen auf denselben 1536 P2-Mustern (zusätzlich zu P1). Keine globale Ausdünnungsfolgerung aus diesen kleinen t=2-Fällen.

### P5 – exakte Bruchrechnung

Tabelle 1.4 vollständig bestätigt:

| s,g,q | λ−1 | 3g/(s+1) | E₃ | qE₃ | 3g+4 |
|---|---:|---:|---:|---:|---:|
|4,1,6|91/125|3/5|7/2|21|7|
|4,2,7|218/125|6/5|295/48|2065/48|10|
|5,1,7|127/216|1/2|243/100|1701/100|7|
|5,2,8|37/27|1|103/25|824/25|10|
|7,1,9|217/512|3/8|145/98|1305/98|7|
|7,2,10|61/64|3/4|353/147|3530/147|10|

Tabelle 2.7: Die hypergeometrischen Gewichte sind exakt `binom(10,k)binom(r,r−k)/binom(10+r,r)`. Für r=2 erhält man E=205/792 und qE=205/132=1,5530303…, für r=3 E=3485/10296 und qE=3485/1716=2,0308858…. Beide behaupteten Brüche stimmen. Ferner

`p(4,10,2)=1−∏_{h=2}^{13}(1−4^{-h})=125587926736767098735963567250593433225021962221961551 / 1532495540865888858358347027150309183618739122183602176`

`=0,08194994594620977…`; `36p−1=1,9501980540635517…`; `6(36p−1)=11,701188324381311…`. Auch die Handrechnung 0,0819499 und die Folgewerte stimmen. §2.8: `1−(5/6)^10=50700551/60466176=0,8384944171101543…`.

## 4. Abnahme und Abbruch

Satz S′ ist zur Abnahme als bewiesen geeignet; er ist eine methodenspezifische Untergrenze für (H) und schließt insbesondere bei g→∞ die erhoffte g-unabhängige Konstante innerhalb (H) aus. Keine Abnahme der stärkeren Behauptungen über beliebige Ausdünnungen oder Gleichverteilung. Keine neue Konstruktion oder weitere Forschung über den Auftrag hinaus. Der einzige nicht gelesene Teil der verlangten Quellen ist der am Commit nicht auffindbare ursprüngliche Fable-Auftrag (404, siehe §0). Die Codeprüfungen liefen vollständig und fehlerfrei; zwei vorbereitende Toolaufrufe wurden wegen eines ungültigen Parameters bzw. nicht unterstützten Streaming-Modus vor Ausführung abgewiesen, es wurde dadurch kein weiterer Code ausgeführt und keine weitere mathematische Rohausgabe erzeugt.

| Teilfrage / Gegenstand | Urteil | Abnahme / Grenze |
|---|---|---|
|1 Mittelwertidentität|bestätigt|Exakt für alle Surjektionen, im Mittel über T.|
|1 Asymptotik μ₀, λ|bestätigt mit Präzisierung|Festes r, t≥1, Zielregime g=o(√q).|
|1 Zwillingsdeutung|bestätigt mit Präzisierung|Exakte Zellenformel, Anteil nur im Mittel/asymptotisch.|
|2 (H), G-Rang|bestätigt mit Präzisierung|Überdeckung bei beliebigen Vektoren; Mittelwert bei uniform unabhängigen Vektoren.|
|2 Satz S|bestätigt|Disjunkte Zeilengruppen.|
|2 Satz S′, endliche Formel|bestätigt|Zweifache Mittelung und hypergeometrische Verteilung.|
|2 Satz S′, rg−o(1)|bestätigt|Festes r, g=o(√q), t≥2q−2.|
|2 Optimalität des Terms rg|bestätigt|Linearer Zuschlag; additive Konstante unbekannt.|
|2 §2.8 Anteil aller Zeilen|falsch wie formuliert|Nenner B statt N; im kleinen Überschussregime repariert.|
|2 Lemma N|bestätigt|Gruppenpflicht und gemeinsame F-Zelle.|
|2 §2.10 Ausdünnungsgrenze|Skizze, nicht abgenommen|Gewichtete Zählung fehlt; H nicht erblich.|
|2 §2.11 Faser-CA|widerlegt|Nullabbildungen und 16-Wort-CA, Faser 000,033,303.|
|2 §3 h_F-Untergrenze|bestätigt|Direkte defekte H-Zählung.|
|2 §3 vollständige Gleichverteilung / alle Erweiterungen|falsch als Beweisbehauptung formuliert|Nur quantitative h_F-Schranke bzw. Ausschluss von (H).|
|3 P1|bestätigt|262144 Tripel, Mittel 43, Minimum 23.|
|3 P2/P3|bestätigt|Je 1536 Stichproben; H und S überall.|
|3 P4|bestätigt mit Präzisierung|Alle Gruppen/Singles/N(2), gierig inklusionsminimal.|
|3 P5|bestätigt|Alle Brüche und Produktwerte stimmen.|

## Anhänge — vollständiger Code und unveränderte Rohausgabe

Reproduktion im Verzeichnis der Dateien: `OPENBLAS_NUM_THREADS=1 python -u check.py > raw.txt 2>&1`. Python 3.13.5, NumPy 2.3.5. Die Ausgabe ist der unveränderte stdout/stderr des Hauptlaufs; keine Nachbearbeitung. Die beiden Dateien stehen zusätzlich separat zur Verfügung.

### SHA-256

```text
534434045cfefdae174825793e6bd398acbc911dfb336cc4c87643c85eb94103  check.py
afc3d609cdb2969ad61957ebf138aafaad45789e608dbea213fba4876b830d1f  raw.txt
```

### `check.py`

```python
import sys,itertools as it
from collections import Counter
from fractions import Fraction as F
from math import comb,prod,sqrt
import numpy as np
print('Python',sys.version.replace('\n',' '),'numpy',np.__version__)
def p(s,t,r):return 1-prod(1-F(1,s**h) for h in range(r,t+2*r))
def field(s):
    if s==4:
        def mul(a,b):
            c=0
            while b:
                if b&1:c^=a
                b>>=1;a<<=1
                if a&4:a^=7
            return c
        A=np.array([[a^b for b in range(s)] for a in range(s)])
        M=np.array([[mul(a,b) for b in range(s)] for a in range(s)])
    else:
        A=np.fromfunction(lambda a,b:(a+b)%s,(s,s),dtype=int)
        M=np.fromfunction(lambda a,b:a*b%s,(s,s),dtype=int)
    return A,M,np.argmin(A,axis=1)
def dz(a,b,c,ops):
    A,M,N=ops
    def cross(i,j):return A[M[b[...,i],c[...,j]],N[M[b[...,j],c[...,i]]]]
    return A[A[M[a[...,0],cross(1,2)],M[a[...,1],cross(2,0)]],M[a[...,2],cross(0,1)]]==0
def images(T,s,ops):
    A,M,_=ops
    return np.stack([A[T[:,0],M[z,T[:,1]]] for z in range(s)]+[T[:,1]],axis=1)
def mask3(v,ops):return dz(v[0,:,None,None,:],v[1,None,:,None,:],v[2,None,None,:,:],ops)
pairs=list(it.combinations(range(3),2))
def prep(s,g):
    q=s+1+g; labels=np.array(list(range(s+1))+[0]*g)
    words=np.array(list(it.product(range(q),repeat=3)))
    bw=labels[words]; ids=np.ravel_multi_index(bw.T,(s+1,)*3)
    keys=np.array([words[:,i]*q+words[:,j]+h*q*q for h,(i,j) in enumerate(pairs)]).T
    return q,labels,words,bw,ids,keys
def check_H(rows,words,q,s):
    assert len(rows)>=q*q+(q-s-1)*q
    a=words[rows]
    for i,j in pairs:
        k=3-i-j;b=a[a[:,k]<=s];assert len(set(b[:,i]*q+b[:,j]))==q*q

def thin(mask,s,prepared):
    q,labels,words,bw,ids,keys=prepared
    rows=np.flatnonzero(mask.ravel()[ids]);check_H(rows,words,q,s)
    counts=np.bincount(keys[rows].ravel(),minlength=3*q*q);assert min(counts)>0
    keep=np.zeros(len(words),dtype=bool);keep[rows]=True
    for a in rows:
        if min(counts[keys[a]])>1:keep[a]=False;counts[keys[a]]-=1
    assert min(counts)>0 and all(min(counts[keys[a]])==1 for a in np.flatnonzero(keep))
    groups=set();mandatory=set();n2=0;selected=words[keep]
    for i,j in pairs:
        k=3-i-j
        for x,y in np.argwhere(mask.sum(axis=k)==1):
            sl=[slice(None)]*3;sl[i]=x;sl[j]=y
            z=int(np.flatnonzero(mask[tuple(sl)])[0]);zs=np.flatnonzero(labels==z)
            b=[0]*3;b[i]=x;b[j]=y;b[k]=z
            xs=np.flatnonzero(labels==x);ys=np.flatnonzero(labels==y)
            for lx in xs:
                for ly in ys:
                    group=tuple(int(a) for a in rows[(words[rows,i]==lx)&(words[rows,j]==ly)])
                    assert group and all(tuple(bw[a])==tuple(b) for a in group)
                    groups.add(group);assert any(keep[a] for a in group)
                    if len(group)==1:mandatory.add(group[0]);assert keep[group[0]]
            if len(zs)==1:
                n2+=int(len(xs)>1)+int(len(ys)>1)
                for ly in ys:
                    a=selected[(selected[:,j]==ly)&(selected[:,k]==zs[0])]
                    assert set(xs).issubset(set(a[:,i]))
                for lx in xs:
                    a=selected[(selected[:,i]==lx)&(selected[:,k]==zs[0])]
                    assert set(ys).issubset(set(a[:,j]))
    return len(rows),int(keep.sum()),len(groups),len(mandatory),n2
print('P1 exhaustive all 64^3 ordered triples of binary 3x2 maps')
s=2;g=1;ops=field(s);pr=prep(s,g)
Ts=np.array(list(it.product(range(2),repeat=6))).reshape(64,2,3)
v=images(Ts,s,ops);codes=np.zeros((64,64,64),dtype=np.uint32)
for idx,(i,j,k) in enumerate(it.product(range(3),repeat=3)):
    z=dz(v[:,i,None,None,:],v[None,:,j,None,:],v[None,None,:,k,:],ops)
    codes|=z.astype(np.uint32)<<idx
uniq,freq=np.unique(codes,return_counts=True)
print('triples',codes.size,'distinct projective masks',len(uniq))
hist=Counter();stats=Counter();total=0
for code,f in zip(uniq,freq):
    mask=np.array([(int(code)>>i)&1 for i in range(27)],dtype=bool).reshape(3,3,3)
    N,C,G,R,H=thin(mask,s,pr);hist[N]+=int(f);total+=N*int(f)
    stats['maps_with_N1_groups']+=int(f)*(G>0)
    stats['maps_with_N2_nontrivial']+=int(f)*(H>0)
    stats['maps_with_nonsingleton_mandatory_group']+=int(f)*(G>R)
assert total==43*64**3 and min(hist)>=20
print('size histogram',sorted(hist.items()))
print('min',min(hist),'max',max(hist),'mean',F(total,64**3),'P4',dict(stats))
q,labels,words,*_=pr
C=words[(words[:,0]+words[:,1])%q==words[:,2]]
B=C[(labels[C]==0).all(axis=1)]
assert all(len(set(C[:,i]*q+C[:,j]))==16 for i,j in pairs)
print('2.11 counterexample: zero maps, labels',labels.tolist(),'fiber b=(0,0,0) of parity CA',B.tolist())
assert len(B)<8 and len(set(map(tuple,B[:,:2])))<4
print('P2/P3/P4 deterministic samples: 256 independent maps per case, same maps for comparison')
rng=np.random.default_rng(20261210)
for s in (4,5,7):
    ops=field(s)
    for g in (1,2):
        pr=prep(s,g);q,labels,words,_,ids,keys=pr
        ns=[];gs=[];zs=[];cs=[];gr=[];mr=[];nn=[]
        for run in range(256):
            T=rng.integers(s,size=(3,2,3));v=images(T,s,ops)
            N,C,G,R,H=thin(mask3(v,ops),s,pr)
            ns.append(N);cs.append(C);gr.append(G);mr.append(R);nn.append(H)
            w=np.concatenate([v,rng.integers(s,size=(3,g,3))],axis=1)
            arr=mask3(w,ops);rr=np.flatnonzero(arr.ravel());check_H(rr,words,q,s);gs.append(len(rr))
            w[:,s+1:]=0;zero=mask3(w,ops);assert np.all(zero[arr]);rr=np.flatnonzero(zero.ravel());check_H(rr,words,q,s);zs.append(len(rr))
        print('s,g,q',s,g,q,'p',p(s,2,1),'exact mean',F(q**3)*p(s,2,1),'S bound',q*q+g*q)
        for name,seq in [('P2',ns),('P3 random',gs),('P3 zero',zs),('P4 reduced',cs)]:
            print(name,'min/max',min(seq),max(seq),'mean',float(np.mean(seq)),'SE',float(np.std(seq,ddof=1)/sqrt(len(seq))))
        print('P4 sum mandatory groups',sum(gr),'singleton groups',sum(mr),'nontrivial N2 tests',sum(nn))
print('P5 table 1.4 exact')
for s in (4,5,7):
    for g in (1,2):
        q=s+1+g;lam=F(q,s+1)**3-1;E=F(q,s)**3*F(s,s-1)-1
        print(s,g,q,lam,F(3*g,s+1),E,q*E,3*g+4,'decimals',float(lam),float(q*E))
print('P5 table 2.7 exact')
for r in (2,3):
    probs=[F(comb(10,k)*comb(r,r-k),comb(10+r,r)) for k in range(r+1)]
    e=sum(w*(1-F(5,6)**k) for k,w in enumerate(probs))
    print('r',r,'probs',list(map(str,probs)),'E',e,'qE',6*e,'decimal',float(e),float(6*e))
    assert e=={2:F(205,792),3:F(3485,10296)}[r]
x=p(4,10,2);print('p(4,10,2)',x,float(x),'36p-1',36*x-1,float(36*x-1),'6(36p-1)',float(6*(36*x-1)))
print('2.8',1-F(5,6)**10,float(1-F(5,6)**10))
print('ALL ASSERTIONS PASSED')
```

### `raw.txt`

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0] numpy 2.3.5
P1 exhaustive all 64^3 ordered triples of binary 3x2 maps
triples 262144 distinct projective masks 244
size histogram [(23, 1344), (24, 1344), (25, 4032), (26, 1344), (27, 8064), (29, 8064), (30, 2016), (31, 30912), (32, 8064), (34, 14112), (36, 8400), (37, 33600), (42, 14112), (44, 7056), (46, 50400), (52, 25200), (56, 4200), (64, 39880)]
min 23 max 64 mean 43 P4 {'maps_with_N1_groups': 222264, 'maps_with_N2_nontrivial': 185472, 'maps_with_nonsingleton_mandatory_group': 188664}
2.11 counterexample: zero maps, labels [0, 1, 2, 0] fiber b=(0,0,0) of parity CA [[0, 0, 0], [0, 3, 3], [3, 0, 3]]
P2/P3/P4 deterministic samples: 256 independent maps per case, same maps for comparison
s,g,q 4 1 6 p 1261/4096 exact mean 34047/512 S bound 42
P2 min/max 47 216 mean 65.66796875 SE 1.3488192534315124
P3 random min/max 47 175 mean 65.62890625 SE 1.0665633525555585
P3 zero min/max 120 216 mean 128.875 SE 0.6986945109329564
P4 reduced min/max 43 78 mean 56.0625 SE 0.4118161294920391
P4 sum mandatory groups 17614 singleton groups 12734 nontrivial N2 tests 5320
s,g,q 4 2 7 p 1261/4096 exact mean 432523/4096 S bound 63
P2 min/max 71 343 mean 105.703125 SE 2.36674726338962
P3 random min/max 73 230 mean 103.953125 SE 1.43259199168661
P3 zero min/max 247 343 mean 256.421875 SE 0.6676437099742176
P4 reduced min/max 64 111 mean 84.7890625 SE 0.6178588276192502
P4 sum mandatory groups 25233 singleton groups 18714 nontrivial N2 tests 5304
s,g,q 5 1 7 p 3721/15625 exact mean 1276303/15625 S bound 56
P2 min/max 62 193 mean 82.62890625 SE 1.4089489138635574
P3 random min/max 62 157 mean 81.1015625 SE 1.1287611377577331
P3 zero min/max 168 218 mean 178.546875 SE 0.7657000263359551
P4 reduced min/max 58 111 mean 74.3046875 SE 0.6551576386487297
P4 sum mandatory groups 23488 singleton groups 17605 nontrivial N2 tests 6940
s,g,q 5 2 8 p 3721/15625 exact mean 1905152/15625 S bound 80
P2 min/max 89 512 mean 125.26953125 SE 2.9287976079032667
P3 random min/max 90 405 mean 124.140625 SE 1.9557878905898618
P3 zero min/max 337 512 mean 348.19140625 SE 1.0036821080938376
P4 reduced min/max 82 150 mean 105.73828125 SE 0.9181538585787957
P4 sum mandatory groups 31910 singleton groups 24227 nontrivial N2 tests 6880
s,g,q 7 1 9 p 19153/117649 exact mean 13962537/117649 S bound 90
P2 min/max 98 239 mean 118.359375 SE 1.598784280301356
P3 random min/max 98 259 mean 118.421875 SE 1.5329431790300656
P3 zero min/max 288 386 mean 300.22265625 SE 1.137729645759718
P4 reduced min/max 94 195 mean 113.2109375 SE 1.1248679754707143
P4 sum mandatory groups 35508 singleton groups 28064 nontrivial N2 tests 10234
s,g,q 7 2 10 p 19153/117649 exact mean 19153000/117649 S bound 120
P2 min/max 131 433 mean 162.31640625 SE 2.592053310798112
P3 random min/max 132 334 mean 164.32421875 SE 1.9675215582466403
P3 zero min/max 559 657 mean 571.98828125 SE 1.1997559292980702
P4 reduced min/max 124 246 mean 151.23828125 SE 1.439637503115306
P4 sum mandatory groups 46116 singleton groups 37023 nontrivial N2 tests 10276
P5 table 1.4 exact
4 1 6 91/125 3/5 7/2 21 7 decimals 0.728 21.0
4 2 7 218/125 6/5 295/48 2065/48 10 decimals 1.744 43.020833333333336
5 1 7 127/216 1/2 243/100 1701/100 7 decimals 0.5879629629629629 17.01
5 2 8 37/27 1 103/25 824/25 10 decimals 1.3703703703703705 32.96
7 1 9 217/512 3/8 145/98 1305/98 7 decimals 0.423828125 13.316326530612244
7 2 10 61/64 3/4 353/147 3530/147 10 decimals 0.953125 24.01360544217687
P5 table 2.7 exact
r 2 probs ['1/66', '10/33', '15/22'] E 205/792 qE 205/132 decimal 0.2588383838383838 1.553030303030303
r 3 probs ['1/286', '15/143', '135/286', '60/143'] E 3485/10296 qE 3485/1716 decimal 0.33848096348096346 2.030885780885781
p(4,10,2) 125587926736767098735963567250593433225021962221961551/1532495540865888858358347027150309183618739122183602176 0.08194994594620977 36p-1 747167455414431674034085348467763603120512879451753415/383123885216472214589586756787577295904684780545900544 1.9501980540635517 6(36p-1) 11.701188324381311
2.8 50700551/60466176 0.8384944171101543
ALL ASSERTIONS PASSED
```
