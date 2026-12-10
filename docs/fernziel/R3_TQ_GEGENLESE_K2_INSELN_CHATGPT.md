# Gegenlese K2-INSELN (ChatGPT)

**Gesamturteil:** Korollar Z(a) ist bewiesen. W2, Lemma K und Satz I (I1–I3) tragen mit der Konstante 1024. Für alle echten Mengen der Klasse (a) mit `L²=o(q)` gilt für jedes feste `ε>0` die Abschätzung `η_ε=O(L²/(ε²q))`, ohne Annahme `d≤Cq^{q−2}`. Die Untergrenze `d≥(1/64−o(1))q^{q−3/2}/L` stimmt. Zwei Nebenformulierungen sind zu korrigieren (Vergleich der Würfelzählung mit `qN_v`, asymptotische Gleichheit statt oberer Schranke für die Konstante 128). Kein tragender Fehler. Abnahme als B nach redaktioneller Korrektur empfohlen. Das allgemeine Lemma Z außerhalb Klasse (a) bleibt offen.

## 0. Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fester Commit [`0ae31269701fe2a27431dfcaf4ace86f246f51d3`](https://github.com/Justus42/covering-arrays-theory/commit/0ae31269701fe2a27431dfcaf4ace86f246f51d3). Alle Abrufe auf diesen Commit fixiert, keine Repo-Änderung.

- [Auftrag ChatGPT](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_K2_INSELN.md).
- [Prüfgegenstand R3_TQ_K2_INSELN_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/fernziel/claude/R3_TQ_K2_INSELN_FABLE.md), [Auftrag Fable](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/fernziel/AUFTRAG_FABLE_K2_INSELN.md).
- [R3_TQ_LEMMA_Z_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/fernziel/claude/R3_TQ_LEMMA_Z_FABLE.md), insbesondere Bezeichnungen, W1, (★), A′; [Gegenlese LEMMA-Z](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/fernziel/R3_TQ_GEGENLESE_LEMMA_Z_CHATGPT.md); [THEOREMS.md §4](https://github.com/Justus42/covering-arrays-theory/blob/0ae31269701fe2a27431dfcaf4ace86f246f51d3/docs/THEOREMS.md) (Lemma R, T′/K3′ und registrierte Vorresultate).

Notation wie in der Lieferung: `n=q+2`, `B=q^q`, `J=binom(n,2)`, `N=|S|=B+d`. Eine echte Menge trifft jede koordinatenparallele 2-Fläche. `m_F` ist die Zahl ihrer Punkte, `a_F,b_F` die Projektionsgrößen. Eine volle Fläche ist eine Permutation der Größe q. Klasse (a): jede Fläche voll oder `m_F≤L`, mit ganzzahligem `1≤L<q`. `R_l,R_v` sind die Summen von `m_F−1` über die nichtvollen bzw. vollen Flächen, mit `R_l+R_v=Jd`. `v(F)` summiert `2/t(x)` über die leeren Gitterzellen von F; `t(x)` zählt die belegten Geraden durch x im **gesamten** Array. `κ_F` zählt lateinische Richtungen, `𝒱_K={F voll:κ_F≤K}`. Relevanter Bereich q≥3.

Ein Durchgang durch die vier Teilfragen, nur Prüfung und kurze Reparaturen. Die Rechenbeispiele sind selbst gewählt, wie gefordert: zwei Paritätszeugen, der verlangte gelöschte Ursprung und eine gemischte echte Menge. Kein neuer Bauversuch zur Ordnungsfrage, kein Literaturabgleich. Für die Zählungen ist kein mathematischer Körper erforderlich; der gemischte Testzeuge wird über F_5 konstruiert. Die Tests sind endlich, kein Ersatz für die asymptotische Beweiskette.

## 1. Lemma W2 und Lemma K

**Urteil: bestätigt; eine Nebenbemerkung falsch wie formuliert, lokal korrigierbar.**

### 1.1 W2, insbesondere Schritt 3

Fixiere einen 3-Würfel Q mit Koordinaten `(α,β,γ)` und nenne die orthogonalen Schichten `F′_β={x_j=β}` sowie `F″_α={x_i=α}`. Sind `h₂>L` der `F′_β` voll, so ist jede eine Permutation in `(α,γ)`. Für jedes feste α gibt es auf jeder dieser h₂ Schichten genau einen Punkt mit diesem α. Punkte aus unterschiedlichen β-Schichten haben **verschiedene β-Koordinaten** und können deshalb nicht identisch sein, auch wenn ihre γ-Koordinaten gleich sind. Alle liegen auf derselben `F″_α`, somit `m_{F″_α}≥h₂>L`. Klasse (a) erzwingt Vollheit dieser Fläche. Das gilt für jedes α. Also sind alle q Schichten der zweiten Orientierung voll. Wegen `q>L` kann man mit diesen q Schichten dasselbe Argument für jede der übrigen Orientierungen anwenden. Alle drei h-Zahlen sind q.

Ist keine h-Zahl >L, so gilt die andere Alternative. Damit ist die Dichotomie exakt, für jedes `L<q`. Sie setzt ausdrücklich volle **Permutationsflächen** voraus; allein q Punkte genügten nicht für den Schritt mit jedem α.

Im lateinischen Würfel sind q parallele Schichten mit je q Punkten, also `|S∩Q|=q²` und `ε_Q=q²−q`. Jede Gerade des Würfels liegt in einer der vollen Flächen und ist einfach belegt. Für eine volle Fläche F und eine dritte Richtung c gilt im lateinischen Würfel `s_c=2q`, im nichtlateinischen `s_c≤2L`. Bei `2L<q` ist letzteres `≤q−1` (Ganzzahligkeit), weshalb W1 dort gilt. Daher exakt: dicht (`s_c≥q`) genau dann, wenn `Q_c(F)` lateinisch ist. Auch der alte Grenzfall `h₂=h₃=q/2` fällt weg. Bei einer dichten Richtung folgt aus Lemma K unten `v(F)≤2q(q−1)/3`.

### 1.2 Globale Würfelzählung (Nebenbemerkung)

Je Tripelorientierung partitionieren ihre Würfel den gesamten Raum, sodass `Σ_Q ε_Q=d`. Jeder lateinische Würfel benötigt `q(q−1)` Überschuss. Da jeder 3-Würfel genau 3q Flächen hat, gilt exakt `Σ_F κ_F=3q·#(lateinische Würfel)` und damit

`Σ_F κ_F ≤ 3q·binom(n,3)·d/[q(q−1)] = qJd/(q−1)`.

**Falsch wie formuliert:** Aus `N_v≤Jd/(q−1)` folgt nicht, dass die rechte Seite „genau q·N_v“ sei. Tatsächlich gilt `qN_v=qR_v/(q−1)≤qJd/(q−1)`. Die triviale Schranke `Σκ_F≤qN_v` ist sogar mindestens so gut. Für den Paritätszeugen gilt Gleichheit in beiden, weil `R_l=0` und `κ_F=q` für alle vollen F. Somit bleibt die beabsichtigte negative Einschätzung des Zählhebels richtig: Die globale Würfelzählung ist keine Verbesserung der trivialen Schranke. Keine Verwendung dieses Fehlers im Hauptbeweis.

### 1.3 Lemma K

Sei x eine leere Gitterzelle einer vollen Fläche F in Richtungen i,j. Wegen der Permutationslage existieren zwei belegte Geraden durch x, in Richtungen i und j. Für jede lateinische Richtung c gilt: die c-Gerade durch x ist eine Gerade des entsprechenden lateinischen Würfels und daher belegt. Diese c-Geraden sind für unterschiedliche c verschiedene Richtungen und verschieden von i,j. Damit `t(x)≥2+κ_F`. Die volle Fläche hat genau `q²−q` leere Gitterzellen. Also

`v(F) ≤ (q²−q)·2/(2+κ_F) = 2q(q−1)/(κ_F+2)`.

Das gilt ohne Kleinheit von L. Für `κ_F≥εq` folgt `v(F)≤2q(q−1)/(εq+2)<2(q−1)/ε`, wie behauptet. Für festes ε>0 ist dies `O(q)=o(q²)`. Unter `2L<q` sind die gezählten Richtungen genau die dichten Richtungen. Kein Schluss auf Ausbreitung über den Würfel hinaus nötig.

## 2. Satz I: (I1), Schritte 1–5

**Urteil: bestätigt.** Insbesondere ist der Abzug der lateinischen Richtungen korrekt; kein fehlender Faktor 2 und keine Doppelzählung in der falschen Richtung.

Setze `V=|𝒱_K|`, `D=D^K_{p,i}`, `M=ΣD=2qV`, `X=ΣD²`. Die Summen laufen über p∈S und i∈[n]. Jede ausgewählte volle Fläche hat q Punkte und zwei Richtungen, daher die Gleichung für M. Ferner `X≥M` wegen der Ganzzahligkeit von D. Sei `H=Σ_{F∈𝒱_K,c}light(F,c)`. Nach (★), gültig für jede Teilfamilie, `H=ΣDλ`. Die bereits abgenommene Bijektion verwendet, dass die gemeinsame Gerade einer vollen F und einer orthogonalen nichtvollen G genau einen Punkt von S hat; Mehrfachbesatz anderswo ist unerheblich.

### Schritt 1 — erste linke Schranke

Jede ausgewählte F besitzt höchstens K lateinische und damit mindestens q−K nichtlateinische Richtungen. Nach W2 gilt dort `s_c≤q−1`; W1 liefert `light≥(q−1)(1+s_c)/4≥(q−1)/4`. Alle übrigen Beiträge sind nichtnegativ (sogar null für lateinische Richtungen). Also

`H ≥ (q−1)(q−K)V/4`.

### Schritt 2 — geordnete Paare und Abzug

`s^K_c(F)` zählt die ausgewählten orthogonalen vollen G im betreffenden Würfel. Jedes geordnete Paar `(F,G)` verschiedener ausgewählter voller Flächen mit gemeinsamer i-Geraden durch p wird genau einmal als `(F,c,G)` gezählt: c ist die andere Richtung von G; die Schnittgerade ist einfach belegt und p eindeutig. Umgekehrt ergibt jede solche Zählung ein eindeutiges geordnetes Paar an einer Punkt-Richtungs-Inzidenz. Also

`Σ_{F,c}s^K_c(F)=Σ_{p,i}D(D−1)=X−M`.

Die Paare sind **geordnet**, daher ist kein Faktor 1/2 einzusetzen. In jeder lateinischen Richtung einer ausgewählten F gibt es genau 2q orthogonale volle Flächen insgesamt, folglich höchstens 2q ausgewählte. Pro F sind höchstens K solcher Richtungen vorhanden. Der Anteil der lateinischen Paare ist damit höchstens `2qKV=KM`. Die Summe über nichtlateinische Richtungen ist mindestens `X−(1+K)M`. W1 auf diesen Richtungen (mit `s_c≥s^K_c`) und Weglassen des positiven konstanten Terms ergibt

`H ≥ (q−1)/4·[X−(1+K)M]`.

Die Ungleichung bleibt richtig, wenn die eckige Klammer negativ ist. Die zweite Schranke wird gerade dann durch Schritt 1 ergänzt. Der Abzug berücksichtigt die lateinischen Richtungen nur einmal pro ausgewählter Ausgangsfläche F und c; beide Orientierungen sind bereits in 2q enthalten.

### Schritt 3 — Fallunterscheidung

Falls `X≥4(1+K)qV=2(1+K)M`, so `X−(1+K)M≥X/2`, somit `H≥(q−1)X/8`. Andernfalls gilt `V>X/[4(1+K)q]`, und Schritt 1 ergibt

`H > (q−1)(q−K)X/[16(1+K)q] ≥ (q−1)X/[32(1+K)]`,

weil `K≤q/2`. In beiden Fällen folgt die letzte, schwächere, nichtstrikte Schranke. Bei V=0 ist X=0 und die Aussage trivial; keine Division durch V oder X nötig. Alle Faktoren stimmen.

### Schritt 4 — rechte Schranke

Cauchy–Schwarz liefert `H=ΣDλ≤√X·√(Σλ²)`. Jede Gerade liegt in n−1=q+1 2-Flächen mit derselben Richtung; eine nichtvolle Fläche trägt höchstens L−1 zu λ bei. Somit `0≤λ≤(q+1)(L−1)`. Jede nichtvolle G wird für ihre m_G Punkte und beide Richtungen mit dem Gewicht m_G−1 gezählt. Daher exakt `Σλ=Σ_G 2m_G(m_G−1)≤2L R_l`. Multiplikation mit der Maximalschranke ergibt `Σλ²≤2L(L−1)(q+1)R_l`. Das ist dieselbe Abschätzung wie in A′ und unabhängig von der Wahl der Teilfamilie.

### Schritt 5 — Konstante 1024

Falls X=0 ist `𝒱_K` leer. Sonst aus Schritten 3 und 4, Division durch √X und Quadrieren:

`X ≤ 32²(1+K)²/(q−1)² · Σλ² ≤ 1024(1+K)²·2L(L−1)(q+1)R_l/(q−1)²`.

Wegen `2qV=M≤X` folgt

`R(𝒱_K)=(q−1)V≤(q−1)X/(2q)≤a(1+K)²R_l`,

mit exakt `a=1024 L(L−1)(q+1)/[q(q−1)]`. Insbesondere L=1 ⇒ a=0 ⇒ keine ausgewählte volle Fläche für jeden zulässigen K. R_l=0 ist ebenfalls eingeschlossen. Der Beweis setzt kein kleines d und keine Nabenschranke voraus. (I1) ist bewiesen für jedes ganzzahlige `0≤K≤q/2`, `1≤L≤(q−1)/2`.

## 3. (I2), (I3), Korollar Z(a)

**Urteil: bestätigt mit Präzisierung der asymptotischen Formulierung.**

### 3.1 Abelsche Summation (I2)

Sei `r_k=(q−1)·#{F voll:κ_F=k}`, `C_k=Σ_{j=0}^k r_j`, `w_k=2q/(k+2)`, `0≤k≤q` (genau q mögliche Richtungen). Lemma K liefert `Σ_{F voll}v(F)≤Σ_{k=0}^q r_kw_k`. Alle r_k≥0, w_k positiv und monoton fallend. Weil K≤q/2<q,

`Σ_{k=0}^q r_kw_k ≤ Σ_{k=0}^K r_kw_k + w_{K+1}(R_v−C_K)`.

Die endliche Teleskopidentität `Σ_{k=0}^K r_kw_k = C_Kw_K + Σ_{k=0}^{K−1}C_k(w_k−w_{k+1})` wandelt dies genau in `Σ_{k=0}^K C_k(w_k−w_{k+1})+w_{K+1}R_v` um. Für jeden k≤K ist (I1) anwendbar, `C_k≤a(k+1)²R_l`. Außerdem

`w_k−w_{k+1}=2q/[(k+2)(k+3)]`,

`(k+1)²< (k+2)(k+3)`.

Damit ist jeder Summand höchstens `2qaR_l` und die Summe über K+1 Summanden höchstens `2qa(K+1)R_l`. Der Restfaktor ist `w_{K+1}=2q/(K+3)`. Dies ist exakt (I2), auch bei K=0, R_l=0 oder R_v=0. Kein fehlender Randterm.

### 3.2 Einsatz von K3′ (I3)

Die in THEOREMS.md §4 registrierte Identität `d(q+1+Jv̄)=(q−1)B+n₀+qP₁` mit `v̄=Σ_Fv(F)/(Jd)` entspricht

`Σ_Fv(F)=(q−1)B−(q+1)d+n₀+qP₁`.

Die Zusatzterme sind nichtnegativ: n₀ zählt unbesetzte Typ-0-Punkte, P₁ ist der Überschuss der belegten Geraden über nB (jede Projektion, die zwei Koordinaten entfernt, ist voll, daher je Richtung wenigstens B belegte Geraden). Folglich `Σ_Fv(F)≥(q−1)B−(q+1)d` — das Vorzeichen stimmt. Für nichtvolle F gilt `v(F)≤a_F b_F−m_F≤m_F²−m_F≤L(m_F−1)`, da jede leere Gitterzelle mindestens Typ 2 hat. So folgt

`(q−1)B ≤ (q+1)d + (L+2qa(K+1))R_l + [2q/(K+3)]R_v`.

Mit `R_l,R_v≤Jd` und allen Koeffizienten nichtnegativ ergibt sich (I3) wie gedruckt. Man könnte R_l+R_v gemeinsam verwenden, aber hier wird keine Verschärfung gesucht. Der Schritt zeigt zugleich d>0 für q≥3 in der Klasse (a), falls eine echte Menge existiert: bei d=0 wäre die rechte Seite null. Für die Definition von η gibt es damit kein Nullnennerproblem.

### 3.3 η_ε für alle Arrays der Klasse

Die Definition wertvoll in Lemma R betrifft Nichtsingleton-Flächen. Fixiere ε>0. Unter `L²=o(q)` gilt schließlich `L<εq` und `1≤L≤(q−1)/2`. Nichtvolle Nichtsingleton-Flächen sind dann nicht wertvoll, denn `v(F)≤L(m_F−1)<εq(m_F−1)`.

Wähle `K=ceil(2/ε)`. Für festes ε ist K konstant und daher schließlich `K≤q/2`. Bei voller F mit `κ_F>K` ist `κ_F+2>2/ε`, sodass nach Lemma K `v(F)<εq(q−1)`. Wertvolle Flächen liegen also in `𝒱_K`. Ihre gesamte Überschusssumme ist ≤R(𝒱_K); nach (I1), mit `R_l≤Jd`:

`η_ε ≤ R(𝒱_K)/(Jd) ≤ a(K+1)² ≤ 1024 L²(q+1)(2+2/ε)²/[q(q−1)]`.

Für `0<ε≤1` gilt `(2+2/ε)²≤16/ε²`; außerdem `(q+1)/(q−1)≤2` für q≥3. Damit z. B. `η_ε≤32768 L²/(ε² q)` unter den genannten endlichen Bedingungen. Für ε>1 gibt es keine wertvollen Flächen, da `v(F)≤q(m_F−1)`. Damit ist die behauptete O-Abschätzung für jedes feste ε>0 uniform über sämtliche echten Mengen der Klasse (a), für hinreichend große q entlang der vorgegebenen Schwelle L(q). Kein d≤Cq^{q−2} wurde verwendet. Für ε=ε(q) müssen die endlichen Voraussetzungen weiter explizit geprüft werden; die Behauptung des Lemma R ist für festes ε. Aus `L²=o(q)` folgt η_ε→0. **Das ist die stärkere, unbedingte Klassenaussage, nicht nur eine vakuose Folgerung aus einer Ordnungsuntergrenze.**

### 3.4 Quantitative Ordnung und Konstante 1/64

Setze `u=√q/(32L)` und `h=K+1=ceil(u)`. Unter `L²=o(q)` gilt `u→∞`, also `h=u(1+o(1))`; `K≥0` und `K≤u≤√q/32≤q/2` für q≥3 (L≥1). Damit ist (I3) schließlich anwendbar. Aus der exakten Formel für a folgt

`2qa h = 2048 L(L−1)(q+1)/(q−1)·h ≤ (64+o(1))L√q`,

`2q/(K+3)=2q/(h+2)≤(64+o(1))L√q`.

Außerdem ist `L=o(L√q)` und `q+1=o(JL√q)`, weil `J=(q+2)(q+1)/2∼q²/2`. Damit ist der Nenner in (I3) **höchstens** `(128+o(1))JL√q`. Hier liegt eine kleine falsche Gleichheitsformulierung in Fables Text: Für festes L ist der erste Koeffizient genauer `64(1−1/L)+o(1)`, nicht 64; die Summe ist dann `(128−64/L+o(1))JL√q`. Beispielsweise bei L=1 verschwindet a vollständig. Für den Beweis genügt die obere Schranke, und genau diese ist richtig unabhängig davon, ob L wächst oder konstant bleibt.

Daraus folgt

`d ≥ (q−1)q^q / [(128+o(1))JL√q] ≥ (1/64−o(1)) q^{q−3/2}/L`.

Der Faktor 1/64 entsteht aus J∼q²/2. Das Verhältnis zu q^{q−2} wächst mindestens wie ein positiver konstanter Faktor mal `√q/L→∞`. Keine Kleinheitsannahme an d. Für L=1 ist a=0; bei `K=floor(q/2)` ist `2q/(K+3)=O(1)` und der gesamte Nenner O(q²), also `d=Ω(q^{q−1})`, wie behauptet.

**Geltungsgrenzen:** Nur Klasse (a), `L²=o(q)`; bei größerem L ist die Abschätzung nicht zwingend klein. Die optionale Fassung mit `λ≤Λ` in §5 folgt unmittelbar aus der geprüften Rechnung mit `Σλ²≤2LΛR_l`; derselbe Beweis liefert `a=1024 LΛ/[q(q−1)]`. Für `L≤(q−1)/2` und `LΛ=o(q²)` gilt die η-Folge: wenn Λ>0, ist für ganzzahliges λ mindestens ein Beitrag ≥1 möglich, aber die Kleinheit L/q ist nicht automatisch aus `LΛ=o(q²)` ableitbar. **Präzisierung zur Zusatzfassung:** Für die im Text verwendete direkte η-Abschätzung benötigt man zusätzlich `L=o(q)` oder eine andere Abschätzung der nichtvollen wertvollen Flächen. Alternativ genügt die bessere Information `λ≤Λ` selbst: Für jede nichtvolle G und jedes p∈G enthält `λ_{p,i}` den Beitrag `m_G−1`, daher `m_G≤Λ+1`. Folglich ist der effektive nichtvolle Maximalbesatz `L_eff≤min(L,Λ+1)`. Aus `LΛ=o(q²)` folgt `L_eff=o(q)` (für Λ=0 ist L_eff≤1; sonst wäre bei L_eff≥cq sowohl L≥cq als auch Λ≥cq−1, Widerspruch). Damit gilt die Zusatzfassung tatsächlich auch ohne separate Annahme L=o(q), unter der ursprünglichen Voraussetzung `2L<q` für die W1-Anwendung, mit dem effektiven L_eff für den Ausschluss nichtvoller wertvoller Flächen. Dies ist nur eine kurze Explikation der Zusatzbemerkung, keine neue Forschungsrichtung. Für L> (q−1)/2 benutzt Fable die Zusatzfassung nicht. Das allgemeine Lemma Z und die Ausbreitung über Würfel hinaus bleiben offen.

## 4. Eigener Rechentest

**Urteil: bestätigt; der vorgeschlagene gelöschte Paritätszeuge ist für L=2 ungeeignet, wie vermutet.**

### 4.1 Echte Testmengen und Klassenzugehörigkeit

Alle Mengen werden als Teilmengen des gesamten Wortgitters `[q]^{q+2}` erzeugt. Die Überdeckung wird nicht nur aus der Bauform vorausgesetzt: Das Programm rekonstruiert für jede Paarorientierung alle `B=q^q` nichtleeren Flächen und prüft zusätzlich die Permutationsbedingung jeder als voll klassifizierten Fläche.

1. Parität q=3 und q=5: `S={x:Σ_i x_i=0 mod q}`. Jede 2-Fläche ist voll; L=1 zulässig. Alle Würfel lateinisch; jede volle Fläche hat κ=q. Für zulässige K ist 𝒱_K leer. Dies sind Kontrollzeugen für den Extremfall, nicht allein hinreichend zur numerischen Kontrolle von (I1).
2. Parität ohne Ursprung q=5: echte Menge (keine Flächenlöcher), aber die J=21 Flächen durch den Ursprung besitzen nun je q−1=4 Punkte und sind nicht voll. Alle übrigen 65.604 Flächen bleiben voll. Minimal erforderliches L=4, nicht L=2; `2L<q` ist nicht erfüllt. Daher wird (I1) dort bewusst nicht angewandt. Die Aussage lässt sich auch unmittelbar von Hand sehen, da durch den Ursprung genau eine Fläche je Paarorientierung geht und keine andere Fläche von der Löschung betroffen ist.
3. Gemischte Kontrolle q=5, n=7, L=2: über F_5 sei die Spaltenmatrix Λ gegeben durch `(a,b,1)` für `(a,b)=(0,0),(1,0),(2,0),(0,1),(1,1),(2,2),(3,3)`. Sei `W=F_5e₁∪F_5e₂⊂F_5³`, und `S=Λ^{-1}(W)`. Dies ist ein selbstgewählter endlicher Prüfzeuge (kein neuer asymptotischer Bauansatz). Λ hat Rang 3 (erste, zweite, vierte Spalte unabhängig); |W|=9, somit `N=9·5^4=5625`.

Handkontrolle der Klasse: Zwei verschiedene Spalten sind unabhängig, ihr Spann U ist eine Ebene, deren Schnitt mit der Ebene z=0 gerade die Richtung ihrer Differenz ist. Also kann U höchstens eine der Geraden F_5e₁,F_5e₂ enthalten. Eine affine Nebenklasse von U schneidet jede nicht enthaltene Gerade genau einmal. Sind beide nicht enthalten, hat sie einen oder zwei Punkte von W. Ist eine enthalten, hat jede andere Nebenklasse einen Punkt von der transversalen Geraden; die Nebenklasse U selbst hat genau q Punkte (die enthaltene Gerade plus den Ursprung der anderen, bereits mitgezählt). Die q Punkte entsprechen in den beiden freien Koordinaten einer Permutation, da die Richtung in z=0 im Spann der Spalten durch eine Linearkombination mit beiden Koeffizienten ungleich null gegeben ist. Folglich alle Flächen nichtleer, nichtvolle höchstens zwei Punkte, volle Permutationen. Der Code prüft diese Klassenzugehörigkeit unabhängig direkt anhand der Wörter. Die Wahl der Spalten enthält sowohl Paare als auch ein Tripel auf derselben horizontalen Geraden, sodass κ=0 und κ=1 tatsächlich vorkommen.

### 4.2 Prüfverfahren

`check.py` (Standardbibliothek) zählt sämtliche 2-Flächen sowie sämtliche 3-Würfel. Je Würfel werden alle drei h-Zahlen und die Größen aus den drei Orientierungen gezählt, W2 und die Überschussbilanz je Tripelorientierung geprüft. Für jede volle F wird in jeder dritten Richtung die Dichtheit und W1 geprüft. Globale Typen stammen direkt aus Mengen belegter Geraden, so wird Lemma K für jede leere Zelle jeder vollen Fläche sowie K3′ mit exakter ganzzahliger Skalierung der Gewichte geprüft. Die linke Seite von (★) kommt aus den Würfel-/Flächendaten, die rechte aus separaten Punkt-Richtungs-Zählern. Es werden die ganze Familie, eine deterministische Alternier-Teilfamilie und **alle** zulässigen K geprüft. Für jedes K werden die geordneten Paarzahlen, der tatsächliche lateinische Anteil, sein Abzug, beide unteren Schranken, die Cauchy–Schwarz-Abschätzung und die drei Ungleichungen I1–I3 direkt getestet. Keine Gleitkomma-Rundung; die Konstante a und Wertschranken sind exakte Brüche. Der Kontrollzeuge ohne Ursprung wird nur auf Echtheit und L geprüft, nicht auf die dort unzulässigen Sätze.

### 4.3 Ergebnisse (Auszug, unveränderte vollständige Ausgabe im Anhang)

| Menge | q | N | L_min | volle Flächen | R_l | Würfel geprüft | Status |
|---|---:|---:|---:|---:|---:|---:|---|
| Parität | 3 | 81 | 1 | 270 | 0 | 90 | PASS |
| Parität | 5 | 15625 | 1 | 65625 | 0 | 21875 | PASS |
| Parität ohne Ursprung | 5 | 15624 | 4 | 65604 | 63 | — | echt, außerhalb L=2 |
| Gemischt, zwei Geraden | 5 | 5625 | 2 | 4375 | 35000 | 21875 | PASS |

Gemischte Menge: d=2500, R_v=17500. Flächengrößen 1,2,5 mit Häufigkeiten 26250,35000,4375. Die sortierten Würfelprofile `(0,0,0)`, `(0,0,1)`, `(0,1,1)`, `(5,5,5)` treten 6750,10000,5000,125 mal auf. Die vollen Flächen haben κ=0 (2500 Stück) oder κ=1 (1875 Stück). Damit wird der lateinische Abzug tatsächlich bei positiver Zahl lateinischer Richtungen geprüft, nicht bloß an leeren Familien.

| K | V | ΣD² | ΣD | (★), beide Seiten | orthogonale Paare gesamt | tatsächlicher lateinischer Abzug | Obergrenze K·ΣD |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2500 | 27500 | 25000 | 75000 | 2500 | 0 | 0 |
| 1 | 4375 | 72500 | 43750 | 120000 | 28750 | 18750 | 43750 |
| 2 | 4375 | 72500 | 43750 | 120000 | 28750 | 18750 | 87500 |

Für die Alternier-Teilfamilie der gemischten Menge ist (★) ebenfalls nichttrivial, beide Seiten 60016. Die globalen W2-/Dichtheitsprüfungen, Lemma K, K3′ und sämtliche I1–I3-Tests bestanden. Der gemischte Zeuge prüft die tatsächliche Zählung, jedoch nicht die asymptotische Schärfe der großen Konstante 1024; bei q=5 sind die quantitativen Schranken sehr schwach. Die asymptotische Aussage folgt aus dem Handbeweis, nicht aus dieser kleinen Stichprobe.

## 5. Abbruchregel und Abnahmetabelle

Ein Durchgang in der verlangten Reihenfolge abgeschlossen. Keine weiteren Suchläufe oder neuen Forschungsaufträge, keine Repo-Änderung. Alle Kernbehauptungen tragen; die zwei falschen Nebenformulierungen wurden lokal korrigiert, die optionale Lambda-Bemerkung präzisiert. Keine Widerlegung einer tragenden Aussage. Die Prüfungen rechtfertigen nur die Statusaufwertung von Korollar Z(a) in seinem angegebenen Geltungsbereich, nicht von Lemma Z im Allgemeinen.

| Teilfrage / Aussage | Urteil | Grund / notwendige Korrektur |
|---|---|---|
| 1: W2, Schritt 3 | bestätigt | verschiedene β-Koordinaten erzwingen verschiedene Punkte; Klasse (a) propagiert Vollheit |
| 1: dicht ⇔ lateinisch | bestätigt | 2L<q, sonst s≤2L; lateinisch s=2q |
| 1: globale Würfelbilanz | bestätigt | Σκ=3q·#lateinischer Würfel≤qJd/(q−1) |
| 1: „genau qN_v“ | falsch wie formuliert | qN_v≤qJd/(q−1), Gleichheit nur bei R_l=0; kein Einfluss auf Satz I |
| 1: Lemma K | bestätigt | jeder lateinische c erhöht den globalen Typ um eine zusätzliche Richtung |
| 2: I1 Schritt 1 | bestätigt | mindestens q−K nichtlateinische Richtungen, W1 |
| 2: I1 Schritt 2 | bestätigt | geordnete Paare bijektiv; tatsächlicher Abzug ≤2qKV=KΣD |
| 2: I1 Schritt 3 | bestätigt | beide Fälle liefern mindestens (q−1)X/[32(K+1)] |
| 2: I1 Schritte 4–5 | bestätigt | Cauchy–Schwarz, λ²-Abschätzung, 32²=1024; X=0 separat |
| 3: I2 | bestätigt | vollständige Abelsche Summation mit Rest w_(K+1) |
| 3: I3 | bestätigt | K3′ korrekt umgestellt, nichtvolle Gitterkosten ≤L(m−1) |
| 3: η_ε für alle Klasse-(a)-Arrays | bestätigt | für festes ε, schließlich K≤q/2 und L<εq; keine Annahme an d |
| 3: asymptotische Klammer „(128+o(1))“ als Gleichheit | falsch wie formuliert | bei festem L genauer 128−64/L; als obere Schranke richtig und ausreichend |
| 3: d≥(1/64−o(1))q^{q−3/2}/L | bestätigt | K-Wahl zulässig, Nenner höchstens (128+o(1))JL√q |
| 3: L=1 | bestätigt | a=0 und K=floor(q/2) liefern Ω(q^{q−1}) |
| 3: optionale λ≤Λ-Fassung | bestätigt mit Präzisierung | für η nichtvolle effektive Maximalgröße min(L,Λ+1)=o(q), W1-Schwelle beachten |
| 4: Paritätszeuge ohne Ursprung q=5 | bestätigt mit Präzisierung | echter Zeuge, L_min=4; nicht L=2; keine I1-Anwendung |
| 4: eigene echte Mengen | bestätigt | drei gültige Klasse-(a)-Kontrollen, darunter gemischte mit positiven Kopplungssummen; alle Tests PASS |
| Korollar Z(a) | **bestätigt** | Status B empfohlen für L²=o(q) |
| Allgemeines Lemma Z | offen | außerhalb Klasse (a) keine Statusaufwertung |

## Anhang: vollständiger Code und unveränderte Rohausgabe

Reproduktion: `python -u check.py > raw.txt 2>&1`. Ein ausgeführter Hauptlauf, der mit `ALL CHECKS PASSED` endete. Die Rohausgabe ist stdout und stderr unverändert, nicht aus der Ergebnistabelle rekonstruiert. Die Dateien werden zusätzlich separat beigefügt.

SHA-256:

```text
7c3810181b996c50535f02f04731ee9677d9c6c6ffe14fbe2326595ea4098a9e  check.py
ed30a7883b3ef5074ed9b33ea8bf21480921492420be08911a0830449bf7ef93  raw.txt
```

### check.py

```python
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, lcm
import sys


def check(q, name, columns=None, remove_origin=False):
    n = q + 2
    B, J = q**q, comb(n, 2)
    W = [q**i for i in range(n)]
    A = range(q)
    pairs = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    digits = [tuple((p//w) % q for w in W) for p in range(q**n)]
    def member(x):
        if columns is None:
            return sum(x) % q == 0
        a, b, c = (sum(x[i]*columns[i][j] for i in range(n)) % q
                   for j in range(3))
        return c == 0 and (a == 0 or b == 0)
    S = {p for p,x in enumerate(digits) if member(x)}
    if remove_origin:
        S.remove(0)
    faces = {ij: defaultdict(list) for ij in pairs}
    lines = [set() for _ in W]
    for p in sorted(S):
        x = digits[p]
        bases = [p-x[i]*W[i] for i in range(n)]
        for i in range(n):
            lines[i].add(bases[i])
        for i,j in pairs:
            faces[i,j][bases[i]-x[j]*W[j]].append(p)
    full = set()
    hist, nonfull = Counter(), Counter()
    Rl = 0
    for (i,j), fs in faces.items():
        assert len(fs) == B, ('hole', q, name, i,j,len(fs))
        for b, pts in fs.items():
            m = len(pts)
            hist[m] += 1
            if m == q and len({digits[p][i] for p in pts}) == q and len({digits[p][j] for p in pts}) == q:
                full.add((i,j,b))
            else:
                nonfull[m] += 1
                Rl += m-1
    L = max(nonfull, default=1)
    d = len(S)-B
    Rv = (q-1)*len(full)
    assert Rl+Rv == J*d
    print(f'CASE {name} q={q} n={n} N={len(S)} d={d} faces={J*B} sizes={sorted(hist.items())}')
    print(f'  full={len(full)} nonfull_sizes={sorted(nonfull.items())} L_min={L} Rl={Rl} Rv={Rv}')
    if columns is not None:
        print('  columns=', columns)
    if remove_origin:
        assert q == 5 and L == 4 and nonfull[4] == J
        print('  genuine covering set, NOT class (a) with L=2; I1 not applied')
        return
    assert 1 <= L <= (q-1)//2
    # Count the three orientation sizes and cube sizes from plane records.
    cubes = {}
    H = Counter()
    for T in triples:
        i,j,k = T
        fs = faces[i,j]
        for b in fs:
            if digits[b][k] != 0:
                continue
            specs = ((i,j,k),(i,k,j),(j,k,i))
            h = tuple(sum((u,v,b+a*W[c]) in full for a in A) for u,v,c in specs)
            M = tuple(sum(len(faces[u,v][b+a*W[c]]) for a in A) for u,v,c in specs)
            assert len(set(M)) == 1
            latin = h == (q,q,q)
            assert latin or max(h) <= L, (T,b,h)
            if latin:
                assert M[0] == q*q
            cubes[T,b] = (h,latin)
            H[tuple(sorted(h))] += 1
        assert sum(sum(len(faces[i,j][b+a*W[k]]) for a in A)-q
                   for b in fs if digits[b][k] == 0) == d
    print('  W2 cube profiles=', sorted(H.items()), 'total=', len(cubes))
    assert len(cubes) == comb(n,3)*q**(n-3)
    # Global point types, weighted grid values, with integer scaling.
    scale = lcm(*range(1,n+1))
    typ = [sum(p-digits[p][i]*W[i] in lines[i] for i in range(n))
           for p in range(q**n)]
    Vscaled, Vfullscaled, kap = 0, 0, {}
    local = {}
    for i,j,b in sorted(full):
        ks = 0
        records = []
        for c in range(n):
            if c in (i,j):
                continue
            t = tuple(sorted((i,j,c)))
            cb = b-digits[b][c]*W[c]
            h, latin = cubes[t,cb]
            orth = [(min(i,c),max(i,c),cb+a*W[j]) for a in A]
            orth += [(min(j,c),max(j,c),cb+a*W[i]) for a in A]
            s = sum(g in full for g in orth)
            light = sum(len(faces[u,v][z])-1 for u,v,z in orth if (u,v,z) not in full)
            assert (s >= q) == latin
            if not latin:
                assert 4*light >= (q-1)*(1+s)
            ks += latin
            records.append((latin,light,tuple(g for g in orth if g in full)))
        F = (i,j,b)
        kap[F] = ks
        local[F] = records
        v = 0
        for x,y in product(A,repeat=2):
            p = b+x*W[i]+y*W[j]
            if p not in S:
                assert typ[p] >= 2+ks
                v += 2*scale//typ[p]
        assert v*(ks+2) <= 2*q*(q-1)*scale
        Vfullscaled += v
    Vscaled = Vfullscaled
    for (i,j),fs in faces.items():
        for b,pts in fs.items():
            if (i,j,b) in full:
                continue
            xs = {digits[p][i] for p in pts}
            ys = {digits[p][j] for p in pts}
            v = 0
            for x,y in product(xs,ys):
                p = b+x*W[i]+y*W[j]
                if p not in S:
                    assert typ[p] >= 2
                    v += 2*scale//typ[p]
            assert v <= L*(len(pts)-1)*scale
            Vscaled += v
    n0 = typ.count(0)
    P1 = sum(map(len,lines))-n*B
    assert P1 >= 0
    assert Vscaled == scale*((q-1)*B-(q+1)*d+n0+q*P1)
    print('  kappa histogram=', sorted(Counter(kap.values()).items()), 'sum_v=', Fraction(Vscaled,scale), 'K3prime PASS')
    assert sum(kap.values()) == 3*q*H[q,q,q]
    assert (q-1)*sum(kap.values()) <= q*J*d
    # Independent point-direction incidence counts for the right side of (*).
    lam = Counter()
    for (i,j),fs in faces.items():
        for b,pts in fs.items():
            if (i,j,b) not in full and len(pts)>1:
                for p in pts:
                    lam[p,i] += len(pts)-1
                    lam[p,j] += len(pts)-1
    lamsq = sum(z*z for z in lam.values())
    assert max(lam.values(),default=0) <= (q+1)*(L-1)
    assert sum(lam.values()) <= 2*L*Rl
    assert lamsq <= 2*L*(L-1)*(q+1)*Rl
    a = Fraction(1024*L*(L-1)*(q+1),q*(q-1))
    def coupling(selected):
        D = Counter()
        for i,j,b in selected:
            for p in faces[i,j][b]:
                D[p,i] += 1
                D[p,j] += 1
        X = sum(z*z for z in D.values())
        M = sum(D.values())
        assert M == 2*q*len(selected)
        assert M <= X
        left = sum(light for F in selected for latin,light,orth in local[F])
        right = sum(z*lam[pi] for pi,z in D.items())
        assert left == right
        sp = sum(sum(g in selected for g in orth) for F in selected for latin,light,orth in local[F])
        late = sum(sum(g in selected for g in orth) for F in selected for latin,light,orth in local[F] if latin)
        assert sp == X-M
        assert right**2 <= X*lamsq
        return left,X,M,sp,late
    # Nonempty positive control even when all V_K happen to be empty.
    for label,selected in [('all',full),('alternate',set(sorted(full)[::2]))]:
        left,X,M,sp,late = coupling(selected)
        print(f'  star {label}: V={len(selected)} left=right={left} X={X} orth={sp} late={late}')
    for K in range(q//2+1):
        selected = {F for F,k in kap.items() if k <= K}
        left,X,M,sp,late = coupling(selected)
        V = len(selected)
        assert late <= K*M
        assert 4*left >= (q-1)*(q-K)*V
        assert 4*left >= (q-1)*(X-(K+1)*M)
        assert 32*(K+1)*left >= (q-1)*X
        assert (q-1)**2*X <= 1024*(K+1)**2*2*L*(L-1)*(q+1)*Rl
        assert (q-1)*V <= a*(K+1)**2*Rl
        rhs2 = 2*q*a*(K+1)*Rl + Fraction(2*q*Rv,K+3)
        assert Fraction(Vfullscaled,scale) <= rhs2
        rhs3 = d*(q+1+J*(L+2*q*a*(K+1)+Fraction(2*q,K+3)))
        assert (q-1)*B <= rhs3
        print(f'  K={K} V={V} star={left} X={X} sumD={M} orth={sp} late={late} cap={K*M} I1,I2,I3 PASS')
    print('  PASS')

print(sys.version)
check(3,'parity')
check(5,'parity')
check(5,'parity-minus-origin',remove_origin=True)
check(5,'mixed-two-lines',columns=[(a,b,1) for a,b in [(0,0),(1,0),(2,0),(0,1),(1,1),(2,2),(3,3)]])
print('ALL CHECKS PASSED')
```

### raw.txt

```text
3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
CASE parity q=3 n=5 N=81 d=54 faces=270 sizes=[(3, 270)]
  full=270 nonfull_sizes=[] L_min=1 Rl=0 Rv=540
  W2 cube profiles= [((3, 3, 3), 90)] total= 90
  kappa histogram= [(3, 270)] sum_v= 648 K3prime PASS
  star all: V=270 left=right=0 X=6480 orth=4860 late=4860
  star alternate: V=135 left=right=0 X=1998 orth=1188 late=1188
  K=0 V=0 star=0 X=0 sumD=0 orth=0 late=0 cap=0 I1,I2,I3 PASS
  K=1 V=0 star=0 X=0 sumD=0 orth=0 late=0 cap=0 I1,I2,I3 PASS
  PASS
CASE parity q=5 n=7 N=15625 d=12500 faces=65625 sizes=[(5, 65625)]
  full=65625 nonfull_sizes=[] L_min=1 Rl=0 Rv=262500
  W2 cube profiles= [((5, 5, 5), 21875)] total= 21875
  kappa histogram= [(5, 65625)] sum_v= 375000 K3prime PASS
  star all: V=65625 left=right=0 X=3937500 orth=3281250 late=3281250
  star alternate: V=32813 left=right=0 X=1143780 orth=815650 late=815650
  K=0 V=0 star=0 X=0 sumD=0 orth=0 late=0 cap=0 I1,I2,I3 PASS
  K=1 V=0 star=0 X=0 sumD=0 orth=0 late=0 cap=0 I1,I2,I3 PASS
  K=2 V=0 star=0 X=0 sumD=0 orth=0 late=0 cap=0 I1,I2,I3 PASS
  PASS
CASE parity-minus-origin q=5 n=7 N=15624 d=12499 faces=65625 sizes=[(4, 21), (5, 65604)]
  full=65604 nonfull_sizes=[(4, 21)] L_min=4 Rl=63 Rv=262416
  genuine covering set, NOT class (a) with L=2; I1 not applied
CASE mixed-two-lines q=5 n=7 N=5625 d=2500 faces=65625 sizes=[(1, 26250), (2, 35000), (5, 4375)]
  full=4375 nonfull_sizes=[(1, 26250), (2, 35000)] L_min=2 Rl=35000 Rv=17500
  columns= [(0, 0, 1), (1, 0, 1), (2, 0, 1), (0, 1, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1)]
  W2 cube profiles= [((0, 0, 0), 6750), ((0, 0, 1), 10000), ((0, 1, 1), 5000), ((5, 5, 5), 125)] total= 21875
  kappa histogram= [(0, 2500), (1, 1875)] sum_v= 97500 K3prime PASS
  star all: V=4375 left=right=120000 X=72500 orth=28750 late=18750
  star alternate: V=2188 left=right=60016 X=29352 orth=7472 late=4620
  K=0 V=2500 star=75000 X=27500 sumD=25000 orth=2500 late=0 cap=0 I1,I2,I3 PASS
  K=1 V=4375 star=120000 X=72500 sumD=43750 orth=28750 late=18750 cap=43750 I1,I2,I3 PASS
  K=2 V=4375 star=120000 X=72500 sumD=43750 orth=28750 late=18750 cap=87500 I1,I2,I3 PASS
  PASS
ALL CHECKS PASSED
```
