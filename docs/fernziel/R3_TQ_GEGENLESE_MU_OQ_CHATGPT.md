# Gegenlese MU-OQ (ChatGPT)

**Urteil:** Satz Ü, die endlichen Formeln Ü2–Ü4, das Profil-/Kreuzungslemma und der Starrheitssatz sind richtig. Die Starrheit gilt tatsächlich für jede Spaltenlage vom Rang 4 mit paarweise unabhängigen Spalten, nicht bloß für `L = J`. In §2.3 gibt es zwei konkrete Rechen-/Schreibfehler und eine Randfallkonvention: der Restumfang bei fehlendem Zentrum, der Kehrwert des Diagonalfaktors und die Formulierung für leeres `R`. Die asymptotische Ü2-Folgerung mit Faktor `C−2` muss `C ≥ 3` voraussetzen. Alle diese Stellen sind lokal reparierbar. Der Ausschluss des reinen Achsensterns für `q = 4,5,7,8,9` ist richtig; Z1/Z2 aus STERN-BAU sind in der allgemeineren Zentralsternklasse stärker. Der Übertrag auf beliebige echte Arrays ist richtig und unten vollständig bewiesen, einschließlich der behaupteten Konstante `2/(C−2)` für festes `C ≥ 3`.

## Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, [`main @ 83455506bcebc5df8cf504e495fc8f97cfcbff72`](https://github.com/Justus42/covering-arrays-theory/commit/83455506bcebc5df8cf504e495fc8f97cfcbff72). Alle Repo-Abrufe an diesem festen Commit. Keine Repo-Änderung. Ein Durchgang, vier Teilfragen in Reihenfolge, keine neue allgemeine Forschung und keine neue Optimierungssuche.

Lesebasis unter `docs/fernziel/`:

- [`AUFTRAG_CHATGPT_GEGENLESE_MU_OQ.md`](https://github.com/Justus42/covering-arrays-theory/blob/83455506bcebc5df8cf504e495fc8f97cfcbff72/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_MU_OQ.md), vollständig.
- `claude/R3_TQ_MU_OQ_FABLE.md` (Prüfgegenstand), `AUFTRAG_FABLE_MU_OQ.md`.
- `claude/R3_TQ_K4L_FABLE.md` §1.1, `R3_TQ_GEGENLESE_K4L_CHATGPT.md` (K4′).
- `R3_TQ_STERN_BAU_CHATGPT.md` §§1, 2.3–2.4, `R3_TQ_STERN_BAU_ABNAHME_CLAUDE.md`.
- `R3_TQ_UNTEN_CHATGPT.md` (insbesondere §§0, 3, 4), `messung/korang4_ilp_2.csv` (Zeugen).

Für die ausdrücklich verlangten W34- und q=9-Bau-Kontrollen wurden die vollständigen Koordinatenlisten aus dem unmittelbar vorangegangenen STERN-BAU-Lesestand (`R3_TQ_KORANG4_BAU_CHATGPT.md`, am Commit `928024d7c74323fdeee47c76c531da3c93db5574`) wiederverwendet; diese Datei wurde nicht erneut am aktuellen Commit geöffnet. Die Koordinaten sind vollständig im eigenen Prüfcode enthalten. Die q=4- und q=5-Tabellen-Array-Prüfung ist eine Aggregatkontrolle aus UNTEN §4; keine neuen Tabellen-Array-Dateien wurden geöffnet. Bei q=5 reproduziert der direkte W34-Test zusätzlich die gegebenen Histogrammwerte nach Lift-Skalierung. Die Literaturzuordnung Segre/Casse wurde nicht extern bibliografisch überprüft: Die tatsächlich benötigte endliche Nichtbogen-Aussage wird für alle fünf q unabhängig und erschöpfend gerechnet. Kein Schluss über bibliografische Priorität oder sämtliche q aus dieser endlichen Rechnung.

Notation wie bei Fable: `V=F_q^4`, `n=q+2`, `J=binom(n,2)`, `M=q²+δ`, `L_i=F_q λ_i`, `U_ij=L_i+L_j`, `D_i=W+L_i`, `h(x)=#{i:x∈D_i}`, `e_i=M−|D_i|/q`, `E₁=Σe_i`, `B′=Σ_{x∉W}(h(x)−1)(h(x)−2)/2`, `A=q²(q−1)+(q²+q−1)δ`. Alle Paare unabhängig; `J` zählt Paare mit Vielfachheiten, `L(Λ)` hingegen verschiedene Paarebenen. Zur Vermeidung der Namenskollision steht `L` in §1 nur für die Schwelle in Ü, nicht für `L(Λ)`.

## 1. Satz Ü und Ü2–Ü4

### 1.1 Satz Ü — richtig, einschließlich des Falls m > q

Für jedes Paar und jede seiner Nebenklassen `F` sei `m=|W∩F|`, `a,b` die Anzahl belegter Geraden in den beiden Spaltenrichtungen; wegen Zulässigkeit gilt `1≤a,b≤min(m,q)`. Im Gitter `F` schneiden sich die belegten Geraden in exakt `ab` Punkten, darunter die `m` Punkte von W. K4′ liefert exakt

`X=Σ_{i<j,F}(ab−m)=Σ_{x∉W} binom(h(x),2)=A−qE₁+B′`.

Dabei ist auch `h=0` erlaubt: `(h−1)(h−2)/2=1` in diesem Fall. Es wurde keine Überdeckung der Außenpunkte vorausgesetzt.

Setze `u=m−a`, `v=m−b`, `κ=L` für `m≤L`, sonst `κ=min(m,q)`. Die lokale Aussage `ab−m≤κ(m−1)−u−v` gilt:

- Für `m≤q` ist `ab=m²−m(u+v)+uv≤m²−u−v`, weil `0≤u,v≤m−1` und `uv≤(m−1)(u+v)`. Zudem ist `κ≥m`.
- Für `m>q` ist zwingend `m>L`, folglich `κ=q`. Die Differenz rechte Seite minus linke Seite ist exakt

  `q(m−1)−(2m−a−b)−(ab−m) = (q−1)(m−1)−(a−1)(b−1)`

  `≥ (q−1)(m−1)−(q−1)² = (q−1)(m−q)≥0`.

Damit ist gerade der potenziell kritische Schritt 2 vollständig richtig. Der Term `−(u+v)` bleibt auch bei schweren Klassen mit `m>q` erhalten.

Für festes i,j ist `Σ_F u=e_i`, `Σ_F v=e_j`; jede belegte L_i-Gerade gehört genau einer U_ij-Nebenklasse an. Jeder i tritt in genau `q+1` Paaren auf. Somit

`A−qE₁+B′ = X ≤ Σ κ(m_F)(m_F−1)−(q+1)E₁`.

Pro Paar gilt `Σ_F(m_F−1)=δ`, denn sämtliche `q²` Klassen sind getroffen. Für `R_L=Σ_{i<j,F:m_F>L}(m_F−1)` und `m*=min(q,max m_F)` folgt exakt

`A+E₁+B′ ≤ LJδ+(m*−L)R_L`.

Auch wenn `m*<L` gilt, ist `R_L=0`; dann entsteht kein Vorzeichenproblem. `m*≤δ+1` folgt unmittelbar aus der Überschussbilanz pro Paar. Urteil: **richtig**. Bei wiederholten Paarebenen müssen alle Summen weiterhin nach Paaren gewichtet werden; Ü arbeitet genau so.

### 1.2 Ü2 — endliche Formel richtig; asymptotische Randfallkorrektur

Setze `L=C`, wenn `m_F≤C≤q`. Dann `R_L=0`, und Weglassen von `E₁+B′≥0` ergibt

`(CJ−q²−q+1)δ ≥ q²(q−1)`.

Mit `2J=q²+3q+2` ist der verdoppelte Nenner exakt `(C−2)q²+(3C−2)q+2C+2`. Er ist für `2≤C≤q` positiv. Somit stimmen die endliche Formel, die Spezialform `C=2` mit `δ≥q²(q−1)/(2q+3)` und die feste Konstante `2/(C−2)` für `C≥3`. `C=1` ist unmöglich: es wäre `δ=0`, während Ü mit `L=1` eine positive linke Seite hat.

**Lücke, reparierbar:** „`C=C(q)` beliebig: `δ(C−2)≥(2−o(1))q`“ folgt nur für `C≥3` (eventuell für alle hinreichend großen q), nicht aus der C=2-Formel. Für C=2 ist die linke Seite identisch null; dort ist gerade die separate quadratische Schranke zu verwenden. Die Reparatur ist auch gleichmäßig für variable `3≤C≤q` gültig, denn `(3C−2)/(C−2)≤7` und `(2C+2)/(C−2)≤8`. Die abschließende Aussage in Fable §3 „für jedes zulässige W“ benötigt entsprechend `m*≥3` oder die Fallunterscheidung. Im interessierenden Regime `δ=o(q)` ist `m*≤2` durch Ü2 für hinreichend große q ausgeschlossen; der asymptotische Hauptschluss bleibt also erhalten. Es wird hier nicht behauptet, dass eine beliebig große Folge C=2-Arrays existiert.

Für `C>q` kann man den bereits vorhandenen Deckel `min(C,q)` verwenden, statt den Geltungsbereich der Formel zu ändern.

### 1.3 Ü3 — richtig, mit präziser Zählkonvention

Da jede schwere Paarorientierung höchstens δ Überschuss beiträgt, gilt `R_L≤s_L δ`. Für `L<m*` folgt die angegebene untere Schranke durch Division durch den positiven Faktor `δ(m*−L)`. `δ=0` ist durch Ü ausgeschlossen. Bei `L=2`, `2≤δ<q` ist `m*−2≤δ−1`, und der Zähler ist `q²(q−1)−(2q+3)δ`. Wenn dieser positiv ist, darf der Nenner durch `δ(δ−1)` nach oben ersetzt werden; wenn er nicht positiv ist, ist die resultierende Behauptung ohnehin trivial (`s₂≥0`). Falls `m*=2`, liefert Ü2 direkt, dass der Zähler nicht positiv sein kann. Daher gilt die gedruckte Formel auch in diesem Randfall als triviale Aussage.

Für `δ=o(q)` ist der Zähler `(1−o(1))q³`; also `s₂≥(1−o(1))q³/δ²`. Für jede ganze Schwelle `L≤q/δ` gilt `LJδ≤qJ=(1/2+o(1))q³`; der Zähler ist daher mindestens `(1/2−o(1))q³`. In dieser Situation erzwingt Ü auch `L<m*`, und `δ(m*−L)≤δ²` für `L≥1`. Die behauptete Halbierung der asymptotischen Konstante ist richtig. Die umgekehrte Form für s ist dieselbe Ungleichung umgestellt.

**Präzisierung:** `s_L` zählt Paare i<j, nicht zwingend verschiedene geometrische Ebenen. Nur bei `L(Λ)=J` sind das tatsächlich so viele verschiedene Orientierungen; ansonsten kann eine schwere Ebene mehrfach gezählt sein. Die Fable-Definition von `s_L` ist korrekt, die Kurzfassungen sollten „Paarorientierungen (mit Vielfachheiten)“ sagen. Auch „Ω(q²) nur für δ=O(√q)“ beschreibt ausschließlich, wann die *bewiesene Schranke* diese Ordnung erzwingt. Es ist kein Ausschluss von Ω(q²) tatsächlich schweren Orientierungen für größere δ. Der Einwand gegen die ursprünglich erwartete unbedingte Ω(q²)-Folgerung ist berechtigt.

### 1.4 Ü4 — richtig

Die lokale Obergrenze mit `κ=min(q,m)` (entspricht `L=1`) liefert nach Weglassen von `E₁+B′`:

`A≤δ Σ_{i<j} min(q,m^max_ij)`.

Division durch δ und Subtraktion von J ergibt genau

`Σ(min(q,m^max_ij)−1)≥q²(q−1)/δ+(q²−q−4)/2`.

Durch J dividiert ergibt sich der gedruckte exakte Bruch und die asymptotische Form. Der Mittelwert betrifft den **gedeckelten größten Haufen minus eins** je Paar. Er ist nicht der frühere widerlegte Mittelwert von `||μ_ij||²`. Auch hier sind Paare mit Vielfachheiten zu zählen. Urteil: richtig.

### 1.5 Gegenproben

Eigene Körperarithmetik, explizite Nebenklassenpartitionen, sämtliche Paare einschließlich Wiederholungen, vollständige Zählung von E₁, B′, X, R_L und `s_L`, alle Schwellen `1,…,q`. Die lokale Ungleichung wurde außerdem für alle ganzzahligen `a,b,m,L` mit `1≤a,b≤q`, `max(a,b)≤m≤ab`, `1≤L≤q` geprüft (notwendige Gitterbedingungen, also einschließlich aller realisierbaren Muster). Insgesamt 27 308 lokale Prüfungen, darunter 23 263 mit `m>q` (genaue Einzelzahlen in der Rohausgabe). Keine Verletzung. Die Anzahl L verschiedener Paarebenen und die Paarzahl J werden im Code getrennt ausgewiesen.

| Zeuge | q | δ | max m_F | Ü2 (vor Rundung) | Ü4: linke Summe | Ü4: rechte Seite |
|---|---:|---:|---:|---:|---:|---:|
| FB1 CSV | 3 | 2 | 2 | 2 | 10 | 10 |
| FA CSV | 3 | 3 | 2 | 2 | 10 | 7 |
| W34 | 5 | 9 | 4 | 20/11 | 42 | 172/9 |
| F0 CSV W35 | 5 | 10 | 4 | 20/11 | 42 | 18 |
| Bau Frobenius | 9 | 24 | 4 | 648/131 | 165 | 61 |
| Stern-Reparatur | 7 | 22 | 5 | 294/125 | 61 | 356/11 |
| Stern FD02 | 5 | 12 | 4 | 20/11 | 32 | 49/3 |
| Stern FD04 | 5 | 12 | 4 | 20/11 | 32 | 49/3 |

FB1 sättigt Ü und Ü2 bei L=2 sowie Ü4. Bei W34 stimmen E₁=0 und B′=113 exakt, und die paargewichtete Belegungsverteilung `(1:382,2:99,3:42,4:2)` reproduziert auch die Tabellenwerte nach Lift um 125. Beim q=9-Bau sättigt Ü für alle Schwellen 1–4 (inklusive E₁ und B′), obwohl die reine δ-Schranke Ü2 nicht scharf ist. Das ist eine besonders gute Kontrolle des schweren Terms. Fables q=4-Zahl `96/52` ist ebenfalls arithmetisch richtig unter der gelieferten Bau-Belegungsgrenze 3; hierfür wurde kein zusätzlicher Punktlistentest benötigt. Die q=7-Reparatur ist zulässig und der Code bestätigt Stabilisator 1. Keine der geprüften Aussagen widerspricht den Zeugen. Alle Zahlen stammen aus dem eigenen Lauf bzw. der hier explizit markierten arithmetischen Kontrolle.

## 2. Starrheit und Zerlegung

### 2.1 Profil-/Kreuzungslemma — richtig

Jede affine H-Klasse zerfällt für jede in H enthaltene Paarebene in q Nebenklassen. Summiert man deren Überschüsse, erhält man exakt `|W∩(H+x)|−q`, unabhängig von der Wahl der Paarebene. Ist F schwer und `λ_k∉U_ij`, so ist `F+L_k` eine affine Klasse des 3-Raums `U_ij+L_k`. Der gemeinsame Überschuss ist mindestens `m_F−1`. Deshalb muss in jeder der beiden anderen Orientierungen eine schwere Klasse in dieser H-Klasse liegen. Da `U_ij+U_ik=H` und `U_ij∩U_ik=L_i`, schneiden sich diese beiden affinen Klassen in einer L_i-Geraden; analog für j. Die Gewichtsangabe betrifft die *Summe* der Überschüsse in der H-Klasse, nicht notwendig den einzelnen ausgewählten Haufen. Damit stimmt die formulierte Aussage. Das Lemma liefert keine freie globale Kombinierbarkeit beliebiger Profile; der informelle letzte Satz ist nicht als Existenzsatz für W zu lesen.

### 2.2 Starrheitssatz — richtig, auch mit kollinearen Tripeln und komplanaren Vierergruppen

Voraussetzungen (E): `δ≥1`, pro Paar genau eine schwere Klasse (dann Größe δ+1), paarweise unabhängige Spalten, Rang 4. Bei wiederholten Paarebenen ist die schwere Klasse dieselbe; das ist wesentlich.

1. Bei unabhängigem Tripel haben die beiden eindeutigen schweren Klassen dasselbe Bild im Quotienten nach dem Tripelraum, weil das Profil dort genau eine positive Faser besitzt. Also schneiden sie sich in einer L_i-Geraden. Bei abhängigem Tripel sind die Paarebenen gleich, und die schweren Klassen daher gleich. Richtig.
2. Quotient nach L_i: Die Bilder f_j sind Geraden. Jede zwei sind gleich oder haben einen Schnittpunkt. Bei proportionalen Richtungen gilt genau der erste Fall. Richtig.
3. **Der benötigte Basisergänzungsschritt ist immer möglich:** Die Spalten spannen V auf. Jede einzelne nichtverschwindende λ_i lässt sich durch drei weitere Spalten zu einer Basis ergänzen. Im Quotienten nach L_i haben die drei ausgewählten Geraden unabhängige Richtungen. Paarweise schneidende Geraden mit unabhängigen Richtungen sind konkurrent, denn bei drei verschiedenen Schnittpunkten lägen alle in der Ebene des Dreiecks. Richtig, ohne irgendeine allgemeine-Lage-Annahme.
4. Jede weitere f_m muss den Schnittpunkt z̄_i enthalten. Andernfalls schneidet sie f_j,f_k,f_l jeweils außerhalb des Zentrums; sie kann mit keiner von ihnen gleich sein. Die ersten beiden Schnittpunkte sind verschieden, deshalb liegt sie in deren Ebene, ebenso in der Ebene von f_j und f_l. Diese Ebenen sind verschieden und schneiden sich genau in f_j. Also wäre f_m=f_j, Widerspruch. Das behandelt auch wiederholte Quotientenrichtungen: Eine zu f_j parallele Gerade ist bereits nach Schritt 2 gleich f_j. Richtig.
5. Urbild von z̄_i ist eine affine L_i-Gerade ℓ_i, die in allen F_im liegt. Jede zwei solcher Geraden schneiden sich in F_ij, weil sie unabhängige Richtungen in einer affinen 2-Ebene haben. Wähle ein unabhängiges Tripel; die zugehörigen Geraden sind wie in Schritt 3 konkurrent. Richtig.
6. Eine weitere ℓ_m, die nicht durch z geht, müsste in beiden affinen Ebenen `z+U_ij` und `z+U_ik` liegen (durch die jeweils zwei verschiedenen Schnittpunkte). Ihr Schnitt ist `z+L_i`. Also wäre ℓ_m=ℓ_i und damit **L_m=L_i**, bzw. `λ_m` proportional zu `λ_i`. Das ist der Widerspruch zur paarweisen Unabhängigkeit. Fables Schreibweise `λ_m=λ_i` sollte durch projektive Gleichheit ersetzt werden, sofern die Repräsentanten nicht normiert sind. Der Schluss selbst ist vollständig richtig.
7. Haben zwei verschiedene Punkte von W Differenz in L_i, liegen sie gemeinsam in einer U_ij-Klasse für jedes j. Wegen (E) kann dies nur die eindeutige schwere Klasse sein. Also liegen sie im Schnitt aller `z+U_ij`, nämlich `z+L_i`; schon zwei passende j aus einem unabhängigen Tripel genügen. Richtig.

Da F_ij die beiden sich in z schneidenden Achsen ℓ_i,ℓ_j enthält und die Richtung U_ij hat, ist F_ij=z+U_ij. Dies macht den Hauptschluss explizit. **Urteil: richtig.** Auch die Eindeutigkeit des Zentrums folgt aus dem Schnitt zweier bzw. mehrerer geeigneter Paarebenen (Rang 4); ein zusätzliches Allgemeine-Lage-Postulat ist überflüssig.

### 2.3 Zerlegung — Hauptäquivalenz richtig nach kleinem Randfallzusatz

Setze `z=0`, `K=∪U_ij`, `S=W∩K`, `R=W\K`. Die Vorwärtsrichtung ist korrekt: Bei jeder Differenz zweier verschiedener W-Punkte in U_ij ist deren gemeinsame Klasse schwer und deshalb zentral. Damit gelten S1, S2, R2; für verschiedene Restpunkte sind alle Differenzen außerhalb K. R3 ist die Größenbilanz.

**Randfall:** Die exakte Form von R1 lautet `(R−R)∩K⊆{0}`, oder äquivalent „für verschiedene r,r′ liegt r−r′ nicht in K“. Die gedruckte Gleichheit `{0}` gilt, sobald R nichtleer ist. Für R=∅ ist die linke Seite leer. Fable beweist an dieser Stelle nicht, dass R notwendig nichtleer wäre, und die Reparatur durch Inklusion kostet nichts. Werden S,R als freie Konstruktionsdaten verwendet, müssen außerdem `S⊆K`, `R⊆V\K` vorausgesetzt werden (bei der gegebenen Definition automatisch).

Rückwärts: In einer nichtzentralen Klasse können zwei S-Punkte wegen S2 nicht liegen; ebenso wenig zwei R-Punkte wegen R1 oder je ein S- und R-Punkt wegen R2. S1 und `R∩K=∅` liefern genau δ+1 zentrale Punkte. R3 liefert `|W|=q²+δ`, also bleiben genau q²−1 Punkte für q²−1 nichtzentrale Klassen. Die obere Grenze 1 erzwingt, dass alle getroffen sind. Das gilt für alle Paare. Somit ist W zulässig und erfüllt (E) (bei der weiterhin vorausgesetzten δ≥1). Vollständig.

**Fourier-/Randverteilungsform:** richtig. Die Funktion `ν=1_W−δ·1_{0}` zieht in jeder Paarorientierung exakt δ Einheiten von der zentralen Klasse ab. Die Summe je Klasse ist 1 genau dann, wenn die zentralen Besätze δ+1 und alle anderen Besätze 1 sind. Diese Äquivalenz benötigt nicht `0∈W`; an 0 darf ν negativ sein. Die Beschreibung der Funktionswerte ist richtig. Es ist eine vorzeichenbehaftete Gleichverteilung, keine positive Wahrscheinlichkeitsverteilung.

### 2.4 Reiner Achsenstern — zwei konkrete Fehler in der Formulierung, Bilanz richtig

Setze `ι=1_{0∈W}`, `c_i=|A_i|` für die nichtverschwindenden Achsenkoeffizienten. Weil keine drei Spalten kollinear sind und im reinen Stern keine achsenfremden Punkte in K liegen, ist `c_i+c_j+ι=δ+1` für alle Paare. Subtraktion zweier solcher Gleichungen liefert gleiche `c_i=t`; aus δ≥1 folgt `t≥1`.

**(i) Restgröße — falsch für ι=0, lokal reparierbar.** Richtig ist `δ=2t−1+ι` und `|S|=nt+ι`. Daraus folgt zwingend

`|R|=q²+δ−|S| = q²+(2t−1+ι)−(q+2)t−ι = q²−1−qt`.

Das gilt **für beide** ι, während Fable `q²−ι−qt` angibt. Für ι=0 beträgt die Differenz genau eins. Das ist eine algebraische Inkonsistenz von R3 und der nachfolgenden Restgrößenformel, unabhängig davon, ob ein entsprechender Stern existiert. Die richtige Zahl muss auch in §2.5 (Lücke B) und der Abschlusstabelle verwendet werden. Für den in STERN-BAU betrachteten Fall ι=1 waren die Formeln bereits richtig. Die Größenordnung ändert sich nicht.

**(ii) Diagonalfaktor — falsch in der gedruckten Orientierung, lokal reparierbar.** Wenn der Diagonalpunkt durch `λ_k−ρλ_l∈U_ij` (ρ≠0) beschrieben ist, dann ist `aλ_k−bλ_l∈U_ij` genau für `b=ρa`. Die verbotene Kollision wird deshalb durch

`A_l ∩ ρ A_k = ∅`, äquivalent `A_k ∩ ρ^{-1} A_l = ∅`,

verhindert. Fable schreibt dagegen `A_k ∩ ρ A_l = ∅`. Konkrete lokale Gegenprobe in F5: `λ_i=1000`, `λ_j=0100`, `λ_k=0010`, `λ_l=1120`, ρ=3. Die vier Punkte sind komplanar ohne kollineares Tripel. Es gilt `λ_k−3λ_l∈U_ij`. Wählt man `A_k={1}`, `A_l={3}`, kollidieren die beiden Achsenpunkte modulo U_ij; der gedruckte Test liefert aber `{1}∩{4}=∅` und übersieht diese Kollision. Der Code prüft genau dieses Beispiel. Es ist eine Gegenprobe der **lokalen** Kollisionserkennung, kein zulässiges globales W. Auch Vertauschen von k,l repariert den Test nicht: ρ wird dabei durch ρ⁻¹ ersetzt, und der vertauschte gedruckte Test ist zur ursprünglichen falschen Bedingung äquivalent. Man kann alternativ ρ in der Definition des Diagonalpunkts invertieren. Keine Auswirkung auf die Komplanar-Schranke, die nur die Zahl verfügbarer Klassen zählt.

Die übrige Charakterisierung von S2 im reinen Stern stimmt: Unterschiede auf einer einzelnen Achse kollidieren nur in Paarebenen, die diese Achse enthalten; bei zwei verschiedenen Achsen außerhalb des betrachteten Paares ist eine nichtzentrale Kollision genau die komplanare Situation mit passender nichtverschwindender Proportionalität. Bei einer Achse des Paares und einer anderen außerhalb ist keine Kollision möglich. Bei beiden Achsen im Paar ist die Kollision zentral und erlaubt. Der Zentrumspunkt, falls vorhanden, erzeugt ebenfalls nur erlaubte zentrale Kollisionen.

**(iii) Exakte Bilanz — richtig für beide ι.** Nach dem Zusatz des Starrheitssatzes gehen alle L_i-Geradenkollisionen ausschließlich auf das jeweilige Achsenstück zurück. Daher `e_i=t+ι−1`, und die beiden Richtungsgeradenzahlen in der schweren U_ij-Klasse sind jeweils `t+1`: die t nichtverschwindenden Punkte der jeweils anderen Achse sowie die Gerade der eigenen Achse durch 0. Das gilt auch bei fehlendem Zentrum, da `t≥1`. Die zentrale Belegung ist `2t+ι`, also beträgt der Beitrag zu X exakt `(t+1)²−(2t+ι)=t²+1−ι`; alle nichtzentralen Beiträge sind null. K4′-Identität ergibt

`B′ = J(t²+1−ι)−[A−qn(t+ι−1)]`.

Einsetzen von δ=2t−1+ι liefert

`B′ = Jt²−q²(q−1)−(q²−2)t +(1−ι)(J−q−1)`.

Dabei `J−q−1=binom(q+1,2)`. Für ι=1 ist der behauptete Ausdruck B′. Für ι=0 liegt 0 außerhalb W und auf allen D_i (jede Achse hat mindestens einen W-Punkt), also `h(0)=n=q+2`; sein Beitrag zu B′ ist exakt `binom(q+1,2)`. Abziehen lässt eine nichtnegative Summe über die übrigen Außenpunkte. Daher stimmt Fables B″≥0 ohne Zusatzannahme über das Zentrum. Der fehlerhafte Restumfang spielt in dieser Rechnung keine Rolle.

## 3. Abgleich mit STERN-BAU

### 3.1 Komplanar-Lemma (a) — richtig; Z1 ist stärker

Bei vier komplanaren Spalten ohne kollineares Tripel haben L_k und L_l dasselbe eindimensionale Bild modulo U_ij. Außerhalb der zentralen Klasse liegen ihre nichtverschwindenden Achsenpunkte in insgesamt q−1 möglichen Nebenklassen. Bei (E) hat jede davon höchstens einen Punkt. Also `c_k+c_l≤q−1`. Für r Spalten in derselben Hyperebene gilt die identische Rechnung mit den r−2 übrigen Achsen. Dies funktioniert sowohl mit als auch ohne Zentrum.

Für den zentrierten, gleichmäßig besetzten Zentralstern aus STERN-BAU schreibe wie dort `k=m−1` für die nichtverschwindenden Achsenpunkte und `s=δ−2k` für die zusätzlichen zentralen Restpunkte pro Paar. Fables Komplanar-Lemma ergibt `(r−2)k≤q−1`. Z1 zählt außerdem `(r−2)s` verschiedene Restpunkte in den U_iℓ (ℓ außerhalb des Paares, aber in H), und erhält `(r−2)(k+s)≤q−1`. Die Verschiedenheit folgt aus den Schnitten U_iℓ∩U_ih=L_i und daraus, dass die Restpunkte außerhalb aller Achsen liegen. **Z1 ist somit stärker, sobald s>0; bei s=0 sind beide identisch.** Fables Lemma hat dagegen den größeren unmittelbaren Geltungsbereich beliebiger Achsenbesätze, auch ohne Zentrum. Man darf die Stärke nicht mit uneingeschränkterer Gültigkeit verwechseln.

### 3.2 Ausschluss (b) — richtig; Z2 und exakte reine Bilanz stimmen überein

Fables reine Bilanz ist `Jt²≥q²(q−1)+(q²−2)t`. Das ist für `ι=1` genau Z2 mit `s=0`, `k=t`. Der exakte B″-Ausdruck zeigt zusätzlich, dass die reine Bilanz auch bei `ι=0` gilt. In der allgemeineren Zentralsternklasse mit gleichmäßigem Achsenbesatz und enthaltenem Zentrum liefert Z2 die andere notwendige Ungleichung `J(k+s)²+(J−q−1)s≥q²(q−1)+(q²−2)(k+s)`. Es handelt sich nicht um dieselbe Aussage mit unverändertem t; bei s>0 muss man die zusätzliche Haufenmasse berücksichtigen.

Für die fünf verlangten Körperordnungen habe ich die Existenz einer komplanaren Vierergruppe **unabhängig** geprüft, statt mich nur auf die im Auftrag vorgegebene Bogengröße bzw. die bibliografischen Angaben zu stützen. Vollständige Enumeration modulo projektivem Rahmen: Wenn ein (q+2)-Bogen existiert, können vier seiner Punkte auf die vier Koordinatenachsen und der fünfte auf `(1,1,1,1)` gebracht werden. Alle Koordinaten jedes weiteren Punktes sind ungleich null (sonst vier abhängige Punkte mit drei Achsen); nach Normierung seiner ersten Koordinate auf 1 sind seine vier Koordinaten paarweise verschieden (sonst vier abhängige Punkte mit zwei Achsen und dem fünften Punkt). Damit bleiben höchstens `(q−2)(q−3)(q−4)` Kandidaten. Der Code prüft alle Kandidatenpaare zusammen mit zwei Rahmenpunkten auf Rang 4 und sucht erschöpfend in diesem Kompatibilitätsgraphen, mit zusätzlichen Rangtests für je drei Kandidaten und einen Rahmenpunkt sowie vier Kandidaten. Die Zielgröße ist q−3 weitere Punkte. Es gibt für alle fünf q keine Lösung. Damit ist die benötigte Hyperebene für jede Spaltenlage mit L=J bewiesen (endliche Rechnung). Die allgemeine Segre/Casse-Zitation selbst wird nicht als neu verifiziert ausgegeben; für die endliche Behauptung ist sie entbehrlich.

| q | kleinstes t aus reiner Bilanz | größte Möglichkeit aus Komplanar-Lemma | reine Klasse | Z1+Z2, gemischte zentrierte Klasse |
|---:|---:|---:|---|---|
| 4 | 3 | 1 | ausgeschlossen | ausgeschlossen |
| 5 | 3 | 2 | ausgeschlossen | ausgeschlossen |
| 7 | 4 | 3 | ausgeschlossen | ausgeschlossen |
| 8 | 4 | 3 | ausgeschlossen | ausgeschlossen |
| 9 | 5 | 4 | ausgeschlossen | nur (k,s,δ)=(0,4,4),(1,3,5),(2,2,6) nicht ausgeschlossen |
| 11 | 5 | 5 | nicht ausgeschlossen | notwendige Zahlenmuster möglich |

Bei q=11 handelt es sich nur um die arithmetische Kontrolle für die bedingte Komplanar-Schranke, nicht um eine zusätzliche Bogen-Enumeration oder einen Bau. Die fünf Ausschlüsse stimmen mit Fable und der STERN-BAU-Abnahme überein. Fable (b) ist korrekt und erweitert den *reinen* Ausschluss auf möglicherweise fehlendes Zentrum; STERN-BAU Z1+Z2 schließen die größere zentrierte Zentralsternklasse für q≤8 aus und präzisieren q=9. Die zulässigen Zahlenmuster bei q=9 sind keine realisierten Sterne. Keine dieser Aussagen gilt automatisch für den schwachen Achsenstern (zusätzliche nichtzentrale Kollisionen erlaubt) oder für beliebige W.

### 3.3 Weitere Aussagen in §2.4 — Abgrenzung der Skizzen

Fables (c) ist nicht der Hauptprüfpunkt, die beiden gedruckten Ungleichungen lassen sich aber direkt kontrollieren. Nach dem Starrheitszusatz ist `e_i=(|W∩L_i|−1)_+`. Im schweren U_ij-Koset gibt es genau δ+1 Punkte und alle Richtungszusammenfälle sind dort auf der jeweiligen Achse. Somit `a_ij=δ+1−e_i` (analog b), und K4′-Identität nach Weglassen von B′ liefert genau die erste Ungleichung. Ein achsenfremder Nichtnullpunkt kann bei L=J in höchstens τ≤n/2 Paarebenen liegen: zwei verschiedene Paarebenen durch ihn können keinen Spaltenindex teilen. Ein Nichtnullpunkt auf einer Achse liegt in q+1 Paarebenen; 0 liegt in J. Die zweite Ungleichung folgt durch diese gewichtete Zählung. Falls 0∈W, zählt `Σ_i|W∩L_i|` den Ursprung n-mal; die resultierende Oberbewertung ist unschädlich, denn `τ+n(q+1−τ)≥J` für τ≤n/2.

Die deklarierte Auswertungsskizze ist für `τ=o(√q)` lokal abschließbar, ohne einen neuen Satz zu suchen. Setze `ē=E₁/n`. Da `|W∩L_i|≤e_i+1`, liefert die zweite Ungleichung

`ē ≥ (δ−1)/2 + τ[(δ+1)/2−(q²+δ)/n]/(q+1−τ) ≥ (δ−1)/2 − τ q²/[n(q+1−τ)]`.

Für τ=o(√q) ist der letzte Verlust `τ+o(1)`. Mit `b_i=δ+1−e_i≥1` gilt `Σ_{i<j}b_i b_j≤J(δ+1−ē)²` durch die Quadratsummenungleichung. Die erste Ungleichung liefert mindestens `q²(q−1)` als rechte Seite, denn `e_i≤δ` und `A+J(δ+1)−qnδ≥q²(q−1)`. Somit `δ+1−ē≥√(q²(q−1)/J)`. Zusammensetzen ergibt die in Fable skizzierte Schranke `δ≥2√(2q)−2τ−O(1)` in genau diesem Regime. Für die informelle Zwischenabschätzung bei beliebigem τ sollte man die exakte Form oben verwenden; sie liefert den behaupteten asymptotischen Verlust für τ=o(q), insbesondere im angegebenen Endregime. Die Aussage „Haufen fast ganz auf Achsen“ ist eine qualitative Einordnung unter passenden Größenbedingungen, kein zusätzlicher unbedingter Struktursatz.

Die in (d) als Skizze bezeichnete Hoffman-Abschätzung enthält ausdrücklich keine Diagonalpunktkorrektur; ich bestätige sie nicht als Beweis. Parseval- und allgemeine Existenz-/Nichtexistenzbehauptungen werden hier nicht neu untersucht. „Alle Hyperebenen-Bilanzen gehen auf“ darf insbesondere nicht als Konsistenz des exakten Sterns bei den fünf kleinen q gelesen werden: Z1/Z2 bzw. (a)+(b) widersprechen dieser Lesart. Die Aussage, dass eine R1-Menge auf einer affinen Zweiebene höchstens q Punkte haben kann, folgt bereits aus dem in STERN-BAU zitierten Ebenenkern-Hindernis: Im Quotienten nach der Zweiebenenrichtung müssen unter q+2 Spalten zwei Bilder abhängig sein; die entsprechende U_ij schneidet die Richtung nichttrivial, sodass die affine Ebene höchstens q U_ij-Klassen trifft. R1 erlaubt je Klasse nur einen R-Punkt. Die Konzentrationsvermutung in §2.5 bleibt ausdrücklich Vermutung; keine Nachsuche gemäß Abbruchregel.

## 4. Übertrag auf beliebige echte Arrays — richtig, vollständiger Beweis

Hier ist kein linearer Quotient und keine Periodizität nötig. Der wesentliche Gewinn gegenüber UNTEN ist, dass die früher weggelassene exakte 1-Geraden-Defektbilanz erhalten bleibt.

Sei `Q` ein Alphabet mit q Elementen, `V=Q^(q+2)`, `A⊆V` ein echtes Covering Array der Stärke `q` (eine Menge, keine Multimenge), `B=q^q`, `N=|A|=B+d`, `n=q+2`, `J=binom(n,2)`. Für Koordinate i sei eine i-Gerade die Menge der q Wörter, die außerhalb i übereinstimmen, und `D_i` die Vereinigung der i-Geraden, die A treffen. Setze `e_i=N−#{belegte i-Geraden}≥0`, `E₁=Σ_i e_i`, `h(x)=#{i:x∈D_i}`. Dann `|D_i|=q(N−e_i)` und `h(x)=n` für `x∈A`. Weiter `H′=Σ_{x∉A}(h(x)−1)(h(x)−2)/2≥0` (h=0 ist eingeschlossen).

**Schritt 1 — exakte Inzidenzbilanz.** Durch Doppeltzählen:

`Σ_{x∉A}(h(x)−1)=qnN−qE₁−nN−(q^(q+2)−N)`

`=(q²+q−1)(B+d)−q²B−qE₁`

`=(q−1)B+(q²+q−1)d−qE₁`.

Folglich

`Σ_{x∉A} binom(h(x),2)=(q−1)B+(q²+q−1)d−qE₁+H′`.

**Schritt 2 — lokale Gitter.** Eine (i,j)-Fläche F lässt genau i,j variieren und fixiert alle übrigen q Koordinaten. Es gibt B solche Flächen je Paar. Echtheit bedeutet, dass jede mindestens einen Array-Punkt enthält, also `m_F=|A∩F|≥1`; `Σ_F(m_F−1)=d` je Paar. Seien `a_F,b_F` die Anzahlen der in F belegten i- bzw. j-Geraden. Ihre Schnittpunkte in F sind genau `a_F b_F` verschiedene Wörter; davon liegen m_F in A. Also exakt

`Σ_{x∉A} binom(h(x),2)=Σ_{i<j,F}(a_F b_F−m_F)`.

**Schritt 3 — lokale Obergrenze mit Defekten.** Für `u_F=m_F−a_F`, `v_F=m_F−b_F` gilt nach dem in §1 vollständig nachgerechneten Gitterargument

`a_F b_F−m_F ≤ min(q,m_F)(m_F−1)−u_F−v_F`.

Das Argument verwendet nur die q×q-Gitterinzidenz, keine Körperarithmetik. Für festes i,j gilt `Σ_F u_F=e_i`, `Σ_F v_F=e_j`, weil jede i-Gerade in genau einer (i,j)-Fläche liegt. Summiert über alle Paare entsteht wieder `(q+1)E₁`.

**Schritt 4 — Flachheit.** Gelte `m_F≤C` für sämtliche 2-Flächen. Mit `c=min(C,q)` folgt aus Schritt 3

`Σ_{i<j,F}(a_F b_F−m_F)≤cJd−(q+1)E₁`.

Zusammen mit Schritt 1–2:

`(q−1)B+(q²+q−1)d+E₁+H′ ≤ cJd`,

also

`(cJ−q²−q+1)d ≥ (q−1)B+E₁+H′ ≥ (q−1)B`.

Für `2≤C≤q` ist c=C und der Nenner positiv. Damit ist Fables behauptete Schranke vollständig bewiesen:

**`d ≥ ceil((q−1) q^q / (CJ−q²−q+1))`.**

Für C>q ist die Formel mit c=q gültig (und stärker als die mit C); für C=1 existiert wegen d=0 kein solches echtes Array. Für festes C≥3 ergibt sich genau die behauptete asymptotische Untergrenze `(2/(C−2)−o(1))q^(q−1)` (die asymptotische Konstante der Untergrenze, nicht ein behauptetes asymptotisches Optimum). Für C=2 folgt die stärkere spezielle Form `d≥ceil((q−1)q^q/(2q+3))=(1/2−o(1))q^q`. Der frühere Nenner `min(C,q)J+q+1` aus UNTEN wird also tatsächlich durch `min(C,q)J−q²−q+1` ersetzt. Der Beweis gilt nicht ohne Weiteres für Mengen mit leeren Flächen, denn dort gehen `m_F≥1` und `Σ(m_F−1)=d` verloren; ebenso wenig wird hier ein Satz für Zeilenmultimengen behauptet. Das respektiert die Abgrenzung in UNTEN gegenüber C_lin/H4. Kein neuer Satz jenseits der ausdrücklich verlangten Überprüfung von Fables Skizze wird verfolgt.

### 4.1 Zahlenkontrolle

| q | B | J | C | Nenner CJ−q²−q+1 | Untergrenze vor Rundung | gerundet | tatsächliches d |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 256 | 15 | 4 | 41 | 768/41 | 19 | 84 |
| 5 | 3125 | 21 | 4 | 55 | 12500/55 | 228 | 1125 |

Die behaupteten Zahlen `19≤84` und `228≤1125` sind exakt richtig. Aus den UNTEN-Aggregaten ergibt sich zusätzlich `Σ(m_F−1)=1260=15·84` bei q=4 und `23625=21·1125` bei q=5. Die Reserven nach Weglassen von E₁,H′ sind 2676 bzw. 49375; bei q=4 ist der dort ausgewiesene H₀=6 ein unterer Beitrag zu H′. Bei q=5 stimmen die in UNTEN angegebenen 2-,3-,4-Flächenanzahlen exakt mit der 125-fachen paargewichteten W34-Verteilung aus der eigenen direkten Nebenklassenprüfung überein. Bei q=4 wurden nur die angegebenen Histogramme/Größen geprüft, nicht die unbekannten einzelnen Array-Zeilen. Die neue flache Untergrenze ist mit beiden realen Zeugen vereinbar; sie löst nicht die allgemeine, unbedingte Wachstumsfrage.

## Abschluss / Abbruchregel

Ein Durchgang durch alle vier Teilfragen beendet. Die Fehler wurden an Ort und Stelle mit einer kurzen algebraischen Korrektur bzw. einer konkreten lokalen Gegenprobe versehen; danach wurde jeweils mit dem nächsten Prüfpunkt fortgefahren. Kein neuer Suchlauf nach Sternen, kein Beweisversuch für die Konzentrationsvermutung, kein allgemeines `μ(q)≥cq`. Vollständiger ausgeführter Python-Code (Standardbibliothek) und unveränderte Rohausgabe folgen. Die endlichen Checks unterstützen die Handbeweise, ersetzen nicht deren allgemeine Argumentation.

## Anhang A — vollständiger ausgeführter Code

Aufruf: `python -u gegenlese_mu_oq.py > gegenlese_mu_oq_rohausgabe.txt 2>&1`. Python 3, nur Standardbibliothek. Die Koordinatenlisten sind im Code enthalten; es werden keine externen Dateien oder Bibliotheken benötigt.

```python
#!/usr/bin/env python3
"""Independent checks of MU-OQ. Standard library only, no repo code."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
from math import comb, ceil
import sys

# Integer digits in base p; F8: X^3+X+1; F9: X^2+1.
PARAM={3:(3,1,()),4:(2,2,(1,1)),5:(5,1,()),7:(7,1,()),8:(2,3,(1,1,0)),9:(3,2,(1,0)),11:(11,1,())}
class Field:
    def __init__(self,q):
        self.q=q; self.p,self.d,self.mod=PARAM[q]
        self.A=[[self.addraw(a,b) for b in range(q)] for a in range(q)]
        self.M=[[self.mulraw(a,b) for b in range(q)] for a in range(q)]
        self.neg=[next(b for b in range(q) if self.A[a][b]==0) for a in range(q)]
        self.inv=[0]+[next(b for b in range(q) if self.M[a][b]==1) for a in range(1,q)]
        for a,b,c in product(range(q),repeat=3):
            assert self.A[self.A[a][b]][c]==self.A[a][self.A[b][c]]
            assert self.M[self.M[a][b]][c]==self.M[a][self.M[b][c]]
            assert self.M[a][self.A[b][c]]==self.A[self.M[a][b]][self.M[a][c]]
    def dig(self,a):return [(a//self.p**i)%self.p for i in range(self.d)]
    def pack(self,v):return sum((a%self.p)*self.p**i for i,a in enumerate(v))
    def addraw(self,a,b):return self.pack([x+y for x,y in zip(self.dig(a),self.dig(b))])
    def mulraw(self,a,b):
        if self.d==1:return a*b%self.p
        z=[0]*(2*self.d-1)
        for i,x in enumerate(self.dig(a)):
            for j,y in enumerate(self.dig(b)):z[i+j]+=x*y
        for i in range(len(z)-1,self.d-1,-1):
            for j,x in enumerate(self.mod):z[i-self.d+j]-=z[i]*x
        return self.pack(z[:self.d])
    def va(self,a,b):return tuple(self.A[x][y] for x,y in zip(a,b))
    def sm(self,a,v):return tuple(self.M[a][x] for x in v)
    def sub(self,a,b):return self.A[a][self.neg[b]]
    def rank(self,rows):
        R=[list(r) for r in rows]; k=0
        for j in range(len(R[0])):
            h=next((i for i in range(k,len(R)) if R[i][j]),None)
            if h is None:continue
            R[k],R[h]=R[h],R[k]; R[k]=list(self.sm(self.inv[R[k][j]],R[k]))
            for i in range(k+1,len(R)):
                R[i]=list(self.va(R[i],self.sm(self.neg[R[i][j]],R[k])))
            k+=1
            if k==len(R):break
        return k
    def span(self,cols):
        S={(0,0,0,0)}
        for c in cols:S={self.va(x,self.sm(a,c)) for x in S for a in range(self.q)}
        return frozenset(S)

def coords(s):return [tuple(map(int,t)) for t in s.split()]
# FB1, FA, F0 from korang4_ilp_2.csv. W34 and q9 Bau from the
# explicit coordinate lists already read in the previous STERN-BAU turn.
DATA=[
(3,'FB1 CSV','1000 1200 0010 0001 1111','0000 2010 0110 1220 2201 2111 2021 1102 0212 1022 2122'),
(3,'FA CSV','1000 1100 1200 0010 0001','0000 0110 0220 1220 2001 2101 2211 1121 2202 2012 2112 1022'),
(5,'W34','4200 3300 2400 1000 0100 0010 0001','0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 2104 2231 2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 4203 4212 4301 4424'),
(5,'F0 CSV W35','4200 3300 2400 1000 0100 0010 0001','0000 4100 3200 2110 1020 4220 4430 4340 3440 3101 0411 4021 3321 2231 1341 2102 4412 0122 3032 1232 0332 1142 2303 1403 4113 0023 3233 0243 4404 3014 1214 0314 2424 2134 2044'),
(9,'Bau Frobenius','0001 1001 2011 3011 4011 5011 6011 7011 8011 7551 8551','0000 0010 0020 0030 0040 0050 0060 0070 0080 1100 1110 1120 1200 1230 1260 1300 1340 1380 1600 1650 1670 2100 2130 2160 2200 2210 2220 2300 2350 2370 2600 2640 2680 3100 3140 3180 3200 3250 3270 3300 3330 3360 3600 3610 3620 4400 4440 4480 4500 4530 4560 4700 4710 4720 4800 4850 4870 5400 5430 5460 5500 5550 5570 5700 5740 5780 5800 5810 5820 6100 6150 6170 6200 6240 6280 6300 6310 6320 6600 6630 6660 7400 7410 7420 7500 7540 7580 7700 7750 7770 7800 7830 7860 8400 8450 8470 8500 8510 8520 8700 8730 8760 8800 8840 8880'),
(7,'Stern repair 71','0001 0100 1000 1111 1241 1326 1421 1546 1616','0000 0010 0115 0152 0223 0234 0304 0446 0461 0502 0601 1035 1046 1116 1203 1251 1314 1413 1512 1620 1664 2015 2063 2126 2225 2324 2406 2432 2540 2551 2621 3030 3136 3211 3244 3352 3363 3433 3505 3520 3631 4023 4056 4105 4164 4245 4310 4332 4443 4542 4641 5050 5122 5144 5255 5354 5453 5535 5561 5606 5610 6060 6166 6265 6303 6340 6411 6422 6562 6634 6656'),
(5,'Stern FD02','1000 1002 1020 1140 1222 1310 1434','0000 1024 1033 1131 1300 1312 1324 1331 1334 1412 2011 2043 2100 2112 2113 2124 2143 2212 2324 3012 3044 3231 3343 3400 3412 3431 3442 3443 4022 4031 4143 4200 4221 4224 4231 4243 4424'),
(5,'Stern FD04','0010 0011 0101 1112 1214 1423 1431','0000 0100 0103 0200 0201 0300 0304 0400 0402 1030 1104 1130 1201 1300 1304 1404 2010 2100 2103 2203 2210 2303 2402 3040 3103 3202 3302 3340 3400 3402 4020 4101 4200 4201 4304 4401 4420')]

def local_test(q):
    total=0; large=0
    for a,b in product(range(1,q+1),repeat=2):
        for m in range(max(a,b),a*b+1):
            for L in range(1,q+1):
                k=L if m<=L else min(m,q)
                u,v=m-a,m-b
                assert a*b-m <= k*(m-1)-u-v
                if m>q:
                    assert k*(m-1)-u-v-(a*b-m)==(q-1)*(m-1)-(a-1)*(b-1)
                    large+=1
                total+=1
    print('local',q,'checks',total,'m>q',large)

def cosets(F,V,U):
    todo=set(V);out=[]
    while todo:
        x=min(todo); C={F.va(x,u) for u in U}; assert C<=todo
        todo-=C; out.append(C)
    return out

def check(q,name,cs,ws):
    F=Field(q);V=set(product(range(q),repeat=4));W=set(coords(ws));cols=coords(cs)
    assert len(W)==len(ws.split()) and len(cols)==q+2 and F.rank(cols)==4
    n=q+2;J=comb(n,2);d=len(W)-q*q;A=q*q*(q-1)+(q*q+q-1)*d
    lines=[F.span([c]) for c in cols]; Ds=[{F.va(w,l) for w in W for l in L} for L in lines]
    E=sum(len(W)-len(D)//q for D in Ds)
    h=Counter(x for D in Ds for x in D)
    B=sum((h[x]-1)*(h[x]-2)//2 for x in V-W)
    assert sum(h[x]-1 for x in V-W)==A-q*E
    X=0; rows=[];maxs=[];hist=Counter(); distinct={}
    for i,j in combinations(range(n),2):
        U=F.span([cols[i],cols[j]]);assert len(U)==q*q
        if U not in distinct:distinct[U]=cosets(F,V,U)
        cs=distinct[U]; assert len(cs)==q*q
        counts=[]
        for C in cs:
            m=len(W&C); assert m>=1
            a=len(Ds[i]&C)//q;b=len(Ds[j]&C)//q
            assert len(Ds[i]&Ds[j]&C)==a*b
            X+=a*b-m; rows.append((m,a,b));counts.append(m);hist[m]+=1
        assert sum(counts)==len(W)
        maxs.append(max(counts))
    assert X==sum(comb(h[x],2) for x in V-W)==A-q*E+B
    C=max(maxs);ms=min(q,C);lhs=A+E+B
    print('\n',name,'q',q,'Ldistinct',len(distinct),'J',J,'M',len(W),'delta',d,'C',C,'E1',E,'Bprime',B,'hist',dict(sorted(hist.items())))
    for L in range(1,q+1):
        R=sum(m-1 for m,a,b in rows if m>L)
        rhs=L*J*d+(ms-L)*R
        assert lhs<=rhs
        s=sum(m>L for m in maxs);assert R<=s*d
        if L<ms:assert s*d*(ms-L)>=A-L*J*d
        print('  threshold',L,'R',R,'s_pairs',s,'U reserve',rhs-lhs)
    D=ms*J-q*q-q+1;assert D*d>=q*q*(q-1)
    u2=Fraction(q*q*(q-1),D)
    u4=sum(min(q,m)-1 for m in maxs)
    u4rhs=Fraction(q*q*(q-1),d)+Fraction(q*q-q-4,2)
    assert u4>=u4rhs
    print('  U2',u2,'ceil',ceil(u2),'U4',u4,'>=',u4rhs,'U4 mean',Fraction(u4,J))
    if name=='FB1 CSV':assert (C,d,u2,u4)==(2,2,2,10)
    if name=='W34':assert (C,d,E,B)==(4,9,0,113)
    if name=='Bau Frobenius':assert (C,d)==(4,24)
    if name=='Stern repair 71':
        periods=[F.va(w,F.sm(q-1,(0,0,0,0))) for w in W if {F.va(x,w) for x in W}==W]
        assert len(periods)==1

def arc_check(q):
    # Any arc of size >=5 has a projective frame; normalize first five.
    F=Field(q);basis=[tuple(int(i==j) for i in range(4)) for j in range(4)];frame=basis+[(1,1,1,1)]
    candidates=[(1,a,b,c) for a,b,c in product(range(2,q),repeat=3) if len({1,a,b,c})==4]
    pairs=list(combinations(frame,2));adj=[set() for _ in candidates]
    for i,j in combinations(range(len(candidates)),2):
        if all(F.rank([candidates[i],candidates[j],*P])==4 for P in pairs):adj[i].add(j)
    target=q-3;visits=Counter()
    def search(chosen,avail):
        visits[len(chosen)]+=1
        if len(chosen)==target:return chosen
        if len(chosen)+len(avail)<target:return None
        for i in sorted(avail):
            c=candidates[i]; old=[candidates[j] for j in chosen]
            # Pair tests already done; triples with frame and four extras.
            if any(F.rank([c,*P,f])<4 for P in combinations(old,2) for f in frame):continue
            if any(F.rank([c,*P])<4 for P in combinations(old,3)):continue
            res=search(chosen+[i],avail&adj[i])
            if res is not None:return res
        return None
    res=search([],set(range(len(candidates))))
    print('arc',q,'candidates',len(candidates),'edges',sum(map(len,adj)),'target extra',target,'visits',dict(visits),'found',res)
    assert res is None

if __name__=='__main__':
    print('Python',sys.version.split()[0])
    for q in (3,4,5,7,8,9):local_test(q)
    for dat in DATA:check(*dat)
    # Check the factor direction in the diagonal-point condition.
    F=Field(5);i,j,k,l=coords('1000 0100 0010 1120');U=F.span([i,j]);rho=3
    assert F.va(k,F.sm(F.neg[rho],l)) in U
    Ak={1};Al={3}
    assert not Ak&{F.M[rho][a] for a in Al} and Al&{F.M[rho][a] for a in Ak}
    print('\nDiagonal factor q5: rho=3, Ak={1}, Al={3}, actual collision, printed test misses it')
    for q in (4,5,7,8,9,11):
        J=comb(q+2,2);T=(q-1)//2
        tmin=next(t for t in range(q+1) if J*t*t>=q*q*(q-1)+(q*q-2)*t)
        ks=[(k,s,2*k+s) for k in range(T+1) for s in range(T-k+1) if 2*k+s>0 and J*(k+s)**2+(J-q-1)*s>=q*q*(q-1)+(q*q-2)*(k+s)]
        print('Z',q,'pure min',tmin,'cap',T,'Z1+Z2 patterns',ks)
    for q in (4,5,7,8,9):arc_check(q)
    for q,d,hist,H0 in [(4,84,{2:1059,3:99,4:1},6),(5,1125,{2:12375,3:5250,4:250},None)]:
        B=q**q;J=comb(q+2,2);D=4*J-q*q-q+1
        assert sum((m-1)*f for m,f in hist.items())==J*d
        lb=Fraction((q-1)*B,D);assert d>=ceil(lb)
        print('Array aggregate',q,'B',B,'J',J,'den',D,'bound',lb,'ceil',ceil(lb),'d',d,'reserve',D*d-(q-1)*B,'H0',H0)
        if H0 is not None:assert D*d>=(q-1)*B+H0
    print('ALL CHECKS PASSED')
```

## Anhang B — unveränderte Rohausgabe

```text
Python 3.13.5
local 3 checks 69 m>q 39
local 4 checks 264 m>q 180
local 5 checks 775 m>q 585
local 7 checks 4067 m>q 3374
local 8 checks 7904 m>q 6728
local 9 checks 14229 m>q 12357

 FB1 CSV q 3 Ldistinct 10 J 10 M 11 delta 2 C 2 E1 0 Bprime 0 hist {1: 70, 2: 20}
  threshold 1 R 20 s_pairs 10 U reserve 0
  threshold 2 R 0 s_pairs 0 U reserve 0
  threshold 3 R 0 s_pairs 0 U reserve 20
  U2 2 ceil 2 U4 10 >= 10 U4 mean 1

 FA CSV q 3 Ldistinct 8 J 10 M 12 delta 3 C 2 E1 1 Bprime 4 hist {1: 60, 2: 30}
  threshold 1 R 30 s_pairs 10 U reserve 4
  threshold 2 R 0 s_pairs 0 U reserve 4
  threshold 3 R 0 s_pairs 0 U reserve 34
  U2 2 ceil 2 U4 10 >= 7 U4 mean 1

 W34 q 5 Ldistinct 12 J 21 M 34 delta 9 C 4 E1 0 Bprime 113 hist {1: 382, 2: 99, 3: 42, 4: 2}
  threshold 1 R 189 s_pairs 21 U reserve 282
  threshold 2 R 90 s_pairs 19 U reserve 84
  threshold 3 R 6 s_pairs 2 U reserve 99
  threshold 4 R 0 s_pairs 0 U reserve 282
  threshold 5 R 0 s_pairs 0 U reserve 471
  U2 20/11 ceil 2 U4 42 >= 172/9 U4 mean 2

 F0 CSV W35 q 5 Ldistinct 12 J 21 M 35 delta 10 C 4 E1 1 Bprime 121 hist {1: 361, 2: 121, 3: 40, 4: 3}
  threshold 1 R 210 s_pairs 21 U reserve 328
  threshold 2 R 89 s_pairs 18 U reserve 86
  threshold 3 R 9 s_pairs 3 U reserve 127
  threshold 4 R 0 s_pairs 0 U reserve 328
  threshold 5 R 0 s_pairs 0 U reserve 538
  U2 20/11 ceil 2 U4 42 >= 18 U4 mean 2

 Bau Frobenius q 9 Ldistinct 35 J 55 M 105 delta 24 C 4 E1 0 Bprime 2496 hist {1: 4015, 4: 440}
  threshold 1 R 1320 s_pairs 55 U reserve 0
  threshold 2 R 1320 s_pairs 55 U reserve 0
  threshold 3 R 1320 s_pairs 55 U reserve 0
  threshold 4 R 0 s_pairs 0 U reserve 0
  threshold 5 R 0 s_pairs 0 U reserve 1320
  threshold 6 R 0 s_pairs 0 U reserve 2640
  threshold 7 R 0 s_pairs 0 U reserve 3960
  threshold 8 R 0 s_pairs 0 U reserve 5280
  threshold 9 R 0 s_pairs 0 U reserve 6600
  U2 648/131 ceil 5 U4 165 >= 61 U4 mean 3

 Stern repair 71 q 7 Ldistinct 36 J 36 M 71 delta 22 C 5 E1 1 Bprime 499 hist {1: 1117, 2: 573, 3: 4, 4: 69, 5: 1}
  threshold 1 R 792 s_pairs 36 U reserve 1956
  threshold 2 R 219 s_pairs 14 U reserve 237
  threshold 3 R 211 s_pairs 10 U reserve 794
  threshold 4 R 4 s_pairs 1 U reserve 1168
  threshold 5 R 0 s_pairs 0 U reserve 1956
  threshold 6 R 0 s_pairs 0 U reserve 2748
  threshold 7 R 0 s_pairs 0 U reserve 3540
  U2 294/125 ceil 3 U4 61 >= 356/11 U4 mean 61/36

 Stern FD02 q 5 Ldistinct 21 J 21 M 37 delta 12 C 4 E1 4 Bprime 124 hist {1: 317, 2: 172, 3: 28, 4: 8}
  threshold 1 R 252 s_pairs 21 U reserve 432
  threshold 2 R 80 s_pairs 9 U reserve 88
  threshold 3 R 24 s_pairs 2 U reserve 204
  threshold 4 R 0 s_pairs 0 U reserve 432
  threshold 5 R 0 s_pairs 0 U reserve 684
  U2 20/11 ceil 2 U4 32 >= 49/3 U4 mean 32/21

 Stern FD04 q 5 Ldistinct 21 J 21 M 37 delta 12 C 4 E1 4 Bprime 124 hist {1: 317, 2: 172, 3: 28, 4: 8}
  threshold 1 R 252 s_pairs 21 U reserve 432
  threshold 2 R 80 s_pairs 9 U reserve 88
  threshold 3 R 24 s_pairs 2 U reserve 204
  threshold 4 R 0 s_pairs 0 U reserve 432
  threshold 5 R 0 s_pairs 0 U reserve 684
  U2 20/11 ceil 2 U4 32 >= 49/3 U4 mean 32/21

Diagonal factor q5: rho=3, Ak={1}, Al={3}, actual collision, printed test misses it
Z 4 pure min 3 cap 1 Z1+Z2 patterns []
Z 5 pure min 3 cap 2 Z1+Z2 patterns []
Z 7 pure min 4 cap 3 Z1+Z2 patterns []
Z 8 pure min 4 cap 3 Z1+Z2 patterns []
Z 9 pure min 5 cap 4 Z1+Z2 patterns [(0, 4, 4), (1, 3, 5), (2, 2, 6)]
Z 11 pure min 5 cap 5 Z1+Z2 patterns [(0, 5, 5), (1, 4, 6), (2, 3, 7), (3, 2, 8), (4, 1, 9), (5, 0, 10)]
arc 4 candidates 0 edges 0 target extra 1 visits {0: 1} found None
arc 5 candidates 6 edges 0 target extra 2 visits {0: 1, 1: 6} found None
arc 7 candidates 60 edges 60 target extra 4 visits {0: 1, 1: 60} found None
arc 8 candidates 120 edges 600 target extra 5 visits {0: 1, 1: 120, 2: 560} found None
arc 9 candidates 210 edges 3060 target extra 6 visits {0: 1, 1: 210, 2: 2996, 3: 4066, 4: 24} found None
Array aggregate 4 B 256 J 15 den 41 bound 768/41 ceil 19 d 84 reserve 2676 H0 6
Array aggregate 5 B 3125 J 21 den 55 bound 2500/11 ceil 228 d 1125 reserve 49375 H0 None
ALL CHECKS PASSED
```

SHA-256 der separat beigefügten Dateien:

- `35b7a478c258eb5226580795c69833aeaca0e5e53a640a438e808a84d42bf291  gegenlese_mu_oq.py`
- `2b016029ab299e476d1249800795beb832431250481222773e46eb99c1836c43  gegenlese_mu_oq_rohausgabe.txt`

## Abnahmetabelle (Urteil je Aussage)

| Aussage | Urteil | Begründung in einem Satz | Reparatur |
|---|---|---|---|
| Ü, Schritt 1 | richtig | K4′ liefert die exakte Außenpunkt-/Kreuzungsbilanz. | – |
| Ü, Schritt 2 bei m≤q | richtig | `uv≤(m−1)(u+v)` erhält beide lokalen Defekte. | – |
| Ü, Schritt 2 bei m>q | richtig | Die Differenz ist `(q−1)(m−1)−(a−1)(b−1)≥0`. | – |
| Ü, Schritte 3–5 | richtig | Jedes e_i erscheint q+1-mal, je Paar ist die Überschussmasse δ. | – |
| Ü2, Nenner, C=2, festes C≥3 | richtig | Direkte Umstellung von Ü mit R_C=0. | – |
| Ü2 für beliebiges C(q); Schluss §3 für jedes m* | Lücke, reparierbar | Die Multiplikation mit C−2 kann im C=2-Fall nicht den behaupteten positiven Schluss ergeben. | C≥3 bzw. m*≥3 verlangen; C=2 getrennt. |
| Ü3, endliche und asymptotische Schranken | richtig | `R_L≤s_L δ` und positiver Nenner geben die behaupteten Schwellenwerte. | Paarvielfachheiten ausdrücklich nennen; Ω(q²) ist nur die erzwungene Größenordnung der Schranke. |
| Ü4, exakter Mittelwert | richtig | Die maximale gedeckelte Belegung pro Paar begrenzt dessen gesamte gewichtete Überschussmasse. | Kein Mittelwert von `||μ||²`, Paare zählen. |
| Ü2–Ü4, Prüfwerte | richtig | Acht direkt geprüfte Zeugen, FB1 scharf und q=9 sättigt Ü. | q=4-Zahl nur arithmetisch geprüft. |
| Profil-/Kreuzungslemma | richtig | Überschussprofile sind im selben 3-Raum identisch und die schweren Klassen schneiden sich geometrisch. | Gewicht bezieht sich auf die Summe im 3-Raum, nicht zwingend einen Haufen. |
| Starrheit, Schritte 1–4 | richtig | Jede Spalte ist zur Basis ergänzbar; unabhängige Quotientengeraden erzwingen Konkurrenz. | – |
| Starrheit, Schritte 5–7 | richtig | Die Achsen schneiden sich paarweise und unabhängige Dreiergruppen erzwingen denselben Schnittpunkt. | Schritt 6: `L_m=L_i` statt wörtlich `λ_m=λ_i`. |
| Zerlegung S1,S2,R1–R3 | Lücke, reparierbar | Die Rückwärtsrichtung ist exakt, aber R1 als Gleichheit setzt R≠∅ voraus. | Inklusion `⊆{0}`; für freie S,R die disjunkten Bereiche festhalten. |
| Fourier-Äquivalenz | richtig | Abziehen von δ am Zentrum normalisiert genau den schweren zentralen Koset. | – |
| Reiner Stern: gleiches t, δ-Formel | richtig | Die Summen aller Achsenpaare sind gleich. | – |
| Reiner Stern: Restgröße | falsch | Für ι=0 widerspricht die Formel der exakten R3-Größenbilanz um eins. | `|R|=q²−1−qt` für beide ι. |
| Reiner Stern: Diagonalpunktbedingung | falsch | Bei `λ_k−ρλ_l∈U_ij` lautet die Kollision `b=ρa`, wie das F5-Beispiel zeigt. | `A_l∩ρ A_k=∅` bzw. `A_k∩ρ⁻¹ A_l=∅`. |
| Reiner Stern: B″-Bilanz | richtig | Die exakte Kreuzungszahl ist `J(t²+1−ι)` und der fehlende Ursprung liefert genau den Korrekturterm. | – |
| Komplanar-Lemma (a) | richtig | Die r−2 übrigen Achsen teilen q−1 einfach belegte Klassen. | Z1 berücksichtigt zusätzlich s Restpunkte je zentralem Paar. |
| Kein reiner Stern (b), q=4,5,7,8,9 | richtig | Reine Bilanz und Komplanar-Lemma widersprechen sich; benötigte Nichtbogen-Aussage erschöpfend geprüft. | Z1/Z2 stärker für gemischte zentrierte Klasse, Fable berücksichtigt auch ι=0 im reinen Fall. |
| Achsenlast (c), zwei Ungleichungen | richtig | Richtungsdefekte und höchstens τ-fache achsenfremde Überlappungen ergeben die gedruckten Bilanzen. | Ursprungskorrektur bei der zweiten Zählung explizit nennen. |
| Achsenlast (c), Auswertung | Lücke, reparierbar | Die deklarierte Skizze lässt sich mit der exakten ē-Bilanz und Quadratsummenungleichung für τ=o(√q) abschließen. | Rechnung in §3.3; für größere τ exakte Formel statt pauschaler Asymptotik. |
| Übertrag auf flache echte Arrays, §1.3 | richtig | Alle Schritte von Ü sind Gitter- und Inzidenzzählungen, daher gelten sie ohne Periodizität. | Vollständiger Beweis in §4; C=2 getrennt. |
| Tabellen-Array-Gegenproben | richtig | Nenner 41 bzw. 55 ergeben exakt die gerundeten Untergrenzen 19 bzw. 228. | q=4 Aggregatkontrolle; q=5 zusätzlich W34-Lift-Histogramm. |

Die ausdrücklich als Skizze/Vermutung ausgewiesenen Hoffman- und Konzentrationsansätze sind nicht als bewiesene Aussagen abzunehmen. Die bedingte Starrheit und die bewiesene flache Schranke sind zur Übernahme geeignet; die allgemeine Frage `μ(q)=o(q)?` bleibt offen.
