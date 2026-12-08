# R3 RS-GERADE — RS-RATIONAL für gerade Stärke

- **Datum:** 08.12.2026
- **Status:** C (Entwicklerbericht; Abnahme durch Claude ausstehend)
- **Belegart:** B (nachfolgender vollständiger algebraischer Beweis, noch nicht unabhängig gegengelesen)
- **Lesestand:** `Justus42/covering-arrays-theory`, `main`, Commit [`67dfca08b8f90ffab6566d37c79a9c5329868178`](https://github.com/Justus42/covering-arrays-theory/commit/67dfca08b8f90ffab6566d37c79a9c5329868178).
- **Auftrag:** `docs/fernziel/AUFTRAG_R3_RS_GERADE.md`. Beweisgrundlage: `R3_RS_RATIONAL.md` §1 und §3 D1; `R3_ABNAHME_CLAUDE_2026-12-08.md` §2. Keine weiteren Quellen verwendet. Beim technischen Ausschnitt von §3 wurden versehentlich auch die Absätze nach D1 angezeigt; sie wurden nicht für den Beweis herangezogen.
- **Ergebnis:** D1 geschlossen (zur Abnahme); `c = 4` genügt. Keine Suchläufe, keine neue numerische Enumeration, keine Repo-Änderung.

## 1. Satz (B)

Sei `s` eine Primzahlpotenz, `K = F_s`, `q = s+1`, `k ≥ 1`, `t = 2k`, `n = 2k+2 ≤ s+1`. Seien `a_1,…,a_n` paarweise verschiedene Punkte von `P¹(K)` und für jeden Punkt ein fester nichtverschwindender Vertreter `v_i ∈ K²` gewählt. Identifiziere die Symbole mit `P¹(K)`. Schreibe `V_d = K[X,Y]_d` für `d ≥ 0` und `V_d = 0` für `d < 0`.

Der Kerncode sei

```
C = { ((f(v_i), g(v_i)))_{i=1}^n : (f,g) ∈ V_{k−1} ⊕ V_k }.
```

Das zugehörige Rang-Array `A` besteht aus allen Wörtern `b ∈ (P¹(K))^n`, für die es ein nichttriviales Paar `(f,g)` in diesem Formenraum gibt, dessen Auswertungsvektoren jeweils null sind oder in der durch `b_i` vorgeschriebenen Richtung liegen.

Dann ist `A` ein `CA(F;t,n,q)` mit

```
F = Σ_{j=0}^{k−1} binom(n,j) s^j (s^{2k−2j}+1)
    + binom(n,k) s^k.                                  (1)
```

Es gilt gleichmäßig

```
0 ≤ F − q^t ≤ (2+4/q) q^{t−1}.                          (2)
```

Die Stärke ist sogar exakt `t`. Für `k=1` gilt `F−q² = 2(q−1)`.

Der Beweis folgt in Aussagen 2–8.

## 2. Projektiver Rahmen und Rangdefinition (B)

Eine nichtverschwindende homogene binäre Form vom Grad `d` hat höchstens `d` verschiedene projektive Nullstellen: Jede solche Nullstelle liefert einen linearen Faktor über `K`, und Faktoren zu verschiedenen Punkten sind teilerfremd. Weil `n>k`, sind beide Auswertungsabbildungen injektiv. Der Code `C` hat daher Dimension `k+(k+1)=2k+1=t+1`.

Seien `H_f,H_g` Prüfmatrizen der skalaren Auswertungscodes von `V_{k−1}` bzw. `V_k`, mit Spalten `h_i^f,h_i^g`. Für `b_i=[u_i:w_i]`, wobei `(u_i,w_i)≠(0,0)`, ist die Rangmatrix

```
M(b) = ( (u_i h_i^f, w_i h_i^g)^T )_{i=1}^n
```

(die beiden Spaltenblöcke sind vertikal zu stapeln). Ihre Zeilenzahl ist `(n−k)+(n−k−1)=n+1`. Die Bedingung `rank M(b)<n` ist äquivalent zur Existenz eines nichtverschwindenden Vektors `(λ_i)` mit

```
(f(v_i),g(v_i)) = λ_i (u_i,w_i)   für alle i
```

für ein Formenpaar in `V_{k−1} ⊕ V_k`. Denn die zwei Blockgleichungen sagen genau, dass die beiden Komponentenwörter in den jeweiligen Auswertungscodes liegen. Die Injektivität der Auswertung und die nichtverschwindenden Symbolvertreter sichern die Nichttrivialität in beiden Richtungen. Damit ist dies tatsächlich ein Rang-Array der Klasse mit Kerncodedimension `t+1`.

**Vertreterabhängigkeit.** Bei `v_i → α_i v_i` (`α_i ∈ K*`) ändern sich die Auswertungen zu `(α_i^{k−1} f(v_i), α_i^k g(v_i))`. Die Richtung erfährt also die Koordinatenpermutation

```
T_i : [u:w] ↦ [u:α_i w].                                (3)
```

Nullvektoren bleiben null. Für geänderte Vertreter ist das neue Array exakt das Bild des alten unter dem Produkt dieser Symbolpermutationen (die Umkehrung folgt mit `α_i^{-1}`). Insbesondere sind Größe, Hamming-Abstände und Stärke unverändert. Eine gewöhnliche, vertreterunabhängige rationale Abbildung `[f:g]` wird hier ausdrücklich **nicht** behauptet.

Am Punkt `[1:0]` kann `v_i=(1,0)` genommen werden; die Auswertungen sind die jeweiligen Koeffizienten von `X^{k−1}` und `X^k`. Alle Argumente bleiben für diesen Punkt gültig.

## 3. Reduzierte Paare und ihre Anzahl (B)

Für `m≥0` sei `R_m` die Menge der nichttrivialen teilerfremden Paare

```
(p,r) ∈ V_{m−1} ⊕ V_m
```

modulo gemeinsamer Multiplikation mit `K*`. Teilerfremd heißt: kein gemeinsamer nichtkonstanter homogener Faktor. Setze `N_m=|R_m|`. In `R_0` liegt genau die Klasse `(0,1)`; ihr Mittelpunkt ist das konstante Wort `[0:1]`. Ist bei einem reduzierten Paar die erste Komponente null, muss die zweite konstant sein, also `m=0`. Ist die zweite Komponente null, muss die erste konstant sein, also `m=1`; dies ist die Richtung `[1:0]`. Beide Randfälle sind in der Definition enthalten.

Jedes nichttriviale Paar in `V_{m−1} ⊕ V_m` zerfällt eindeutig bis auf die üblichen skalaren Einheiten in einen nichtverschwindenden homogenen ggT `h` vom Grad `e` und ein reduziertes Paar in `R_{m−e}`. Hierbei `0≤e≤m`. Bei einer Nullkomponente ist der ggT die andere Komponente bis auf Skalar. Insbesondere führt `(0,g)` mit `g≠0` zu `e=m`. Umgekehrt ergibt jede projektive Klasse von Faktoren vom Grad `e` zusammen mit jeder Klasse aus `R_{m−e}` genau eine projektive Klasse von Paaren. Dies folgt aus der Eindeutigkeit des ggT im faktoriellen Ring `K[X,Y]` und der Homogenität der Faktoren. Die Aussage gilt auch für `m=0` mit dem Nullraum `V_{−1}`.

Die Anzahlen aller projektiven Paarklassen und Faktorklassen sind

```
P_m = (s^{2m+1}−1)/(s−1),
H_e = (s^{e+1}−1)/(s−1).
```

Daher gilt `P_m=Σ_{e=0}^m H_e N_{m−e}`. Mit formalen erzeugenden Funktionen:

```
P(z) = (1+sz)/((1−s²z)(1−z)),
H(z) = 1/((1−sz)(1−z)),
N(z) = P(z)/H(z) = (1−s²z²)/(1−s²z).
```

Somit

```
N_0 = 1,
N_1 = s²,
N_m = s^{2m}−s^{2m−2}  (m≥2).
```

Insbesondere lautet die kumulierte Anzahl

```
Σ_{m=0}^D N_m = 1           (D=0),
Σ_{m=0}^D N_m = s^{2D}+1    (D≥1).                     (4)
```

Die Ausnahme `D=0` ist wesentlich für den letzten Summanden von (1). ∎

## 4. Zentren und disjunkte Hamming-Kugeln (B)

Für `ρ=[p,r] ∈ R_m`, `0≤m≤k`, sei

```
c_ρ = ([p(v_i):r(v_i)])_{i=1}^n,
B_ρ = { b : d_H(b,c_ρ) ≤ k−m }.
```

Die Richtungen sind überall definiert: Eine gemeinsame projektive Nullstelle über `K` würde einen gemeinsamen linearen Faktor erzwingen. Für `m=0` folgt die Aussage direkt aus `(0,1)`. Die Änderung der Vertreter wirkt auf alle Zentren durch dieselben Permutationen (3), unabhängig von `m`; für `m≥1` folgt dies aus dem Gradunterschied eins, für `m=0` aus der Fixierung von `[0:1]` durch `T_i`.

Seien `ρ∈R_m`, `σ=[p',r']∈R_{m'}` zwei verschiedene reduzierte Paarklassen, auch über die verschiedenen Indizes hinweg. Dann ist

```
D = p r' − r p'
```

eine nichtverschwindende homogene Form vom Grad `m+m'−1`. Zur Nichtverschwindung: Wenn beide Paare zwei nichtverschwindende Komponenten besitzen und `D=0`, folgt aus `gcd(p,r)=1` zunächst `p|p'` und `r|r'`; die beiden Quotienten stimmen überein. Aus der Teilerfremdheit des zweiten Paars folgt, dass der Quotient ein Skalar ist, und aus den Graden `m=m'`. Dies widerspricht der Verschiedenheit. Hat eines der Paare eine Nullkomponente, erzwingt `D=0` dieselbe Nullkomponente im anderen; nach Aussage 3 existiert in jeder solchen Richtung nur eine reduzierte Paarklasse. Der Fall `m=m'=0` kann bei verschiedenen Paaren ohnehin nicht auftreten. Damit ist der genannte Grad nichtnegativ und die Nullstellenabschätzung anwendbar; insbesondere funktioniert sie auch für den Vergleich mit `(0,1)`.

Folglich stimmen `c_ρ` und `c_σ` an höchstens `m+m'−1` Stellen überein. Also

```
d_H(c_ρ,c_σ) ≥ n−(m+m'−1)
              = (k−m)+(k−m')+3.                       (5)
```

Nach der Dreiecksungleichung haben die beiden Kugeln sogar Mindestabstand mindestens 3. Sie sind insbesondere disjunkt; auch die Zentren sind paarweise verschieden. ∎

## 5. Exakte Kugelvereinigung (B)

**Inklusion `A ⊆ ⋃ B_ρ`.** Sei `b∈A` mit einem nichttrivialen Bezeugerpaar `(f,g)`. Schreibe `(f,g)=h(p,r)`, mit `e=deg h`, `m=k−e` und `ρ=[p,r]∈R_m`. Ist `h(v_i)≠0`, so ist das Symbol `b_i` gleich dem Zentrumssymbol. Der Faktor `h` hat höchstens `e` verschiedene projektive Nullstellen. Daher `d_H(b,c_ρ)≤e=k−m`.

**Inklusion `⋃ B_ρ ⊆ A`.** Sei `b∈B_ρ` und `J={i:b_i≠(c_ρ)_i}`, `j=|J|≤k−m`. Für jedes `i∈J` wähle eine nichtverschwindende homogene lineare Form `ℓ_i` mit `ℓ_i(v_i)=0`. Multipliziere `∏_{i∈J}ℓ_i` mit einer beliebigen nichtverschwindenden Form vom Grad `k−m−j`, z. B. einer Potenz einer linearen Form. Das Ergebnis `h` ist eine nichtverschwindende Form vom Grad `k−m`. Dann ist `(hp,hr)` ein nichttriviales Paar in `V_{k−1}⊕V_k`; für `m=0` ist die erste Komponente definitionsgemäß null. Es bezeugt `b`, weil es an allen Fehlstellen verschwindet und an den übrigen Stellen null ist oder die richtige Richtung hat. Zusätzliche Nullstellen sind unschädlich. Am Unendlichkeitspunkt kann `ℓ_i=Y` genommen werden.

Mit Aussage 4 gilt somit

```
A = ⨆_{m=0}^k ⨆_{ρ∈R_m} B_ρ.                           (6)
```

Insbesondere ist die Kugel vom Radius `k` um das konstante Wort `[0:1]` vollständig enthalten und disjunkt von allen anderen Kugeln. ∎

## 6. Größenformel und Bezeugerdimension (B)

Die Hamming-Kugel vom Radius `k−m` besitzt `Σ_{j=0}^{k−m} binom(n,j)s^j` Wörter. Vertauschung der endlichen Summen in (6) ergibt

```
F = Σ_{m=0}^k N_m Σ_{j=0}^{k−m} binom(n,j)s^j
  = Σ_{j=0}^k binom(n,j)s^j Σ_{m=0}^{k−j} N_m.
```

Einsetzen von (4) liefert genau (1): Für `j<k` ist die innere Summe `s^{2k−2j}+1`, für `j=k` hingegen `1`.

Als interner Strukturabgleich mit §1.8 der ungeraden Konstruktion: Ein Wort in der eindeutigen Kugel zu `ρ∈R_m` mit genau `j` Fehlstellen hat Bezeugerraum der Dimension `k−m−j+1`. Tatsächlich muss jeder nichttriviale Bezeuger wegen (6) dieselbe reduzierte Klasse besitzen. Nach Wahl eines Repräsentanten `(p,r)` sind alle Bezeuger genau die Paare `h(p,r)`, wobei `h∈V_{k−m}` durch die `j` linearen Fehlstellenfaktoren teilbar ist (einschließlich `h=0`). Multiplikation mit dem nichttrivialen Paar ist injektiv. Für die Verkürzung des Kerncodes an `J⊆[n]`, `|J|=j`, folgt unabhängig davon

```
dim C_J = max(0,k−j)+max(0,k+1−j)
        = max(0,2k+1−2j).
```

Denn beide Komponenten müssen durch das Produkt der `j` verschiedenen linearen Faktoren teilbar sein. Wie bei der ungeraden Konstruktion wird also die Dimensionsuntergrenze der Verkürzungen erreicht. Dieser Zusatz ist für (1) nicht erforderlich. ∎

## 7. Covering-Stärke (B)

Sei ein beliebiges Teilwort auf `t=2k` verschiedenen Koordinaten vorgeschrieben. Die Richtung `[u_i:w_i]` an einer solchen Stelle verlangt die einzelne homogene lineare Gleichung

```
w_i f(v_i) − u_i g(v_i) = 0.
```

Es gibt `2k` Gleichungen in `2k+1` Koeffizienten. Also existiert ein nichttriviales Formenpaar, das sämtliche vorgeschriebenen Richtungen respektiert (Nullauswertungen sind zulässig). Auf den zwei übrigen Koordinaten wähle jeweils die Richtung des nichtverschwindenden Auswertungsvektors oder bei einer Nullauswertung ein beliebiges Symbol. Das entstehende Wort gehört zu `A` und setzt das Teilwort fort. Damit ist die Stärke mindestens `t`, und `F≥q^t`.

Aussage 8 ergibt `F≤q^n/s²`. Weil `s≥3`, gilt `q/s²<1`; folglich `F<q^{t+1}`. Stärke `t+1` ist wegen der erforderlichen Anzahl verschiedener Projektionswörter unmöglich. Die Stärke ist daher exakt `t`. ∎

## 8. Überschussschranke und Randfälle (B)

Mit `t=2k` zerlege (1) als

```
F = Σ_{j=0}^k binom(n,j)s^{t−j}
  + Σ_{j=0}^{k−1} binom(n,j)s^j.                        (7)
```

Für jeden Index `0≤j≤k−1` der zweiten Summe setze `i=t−j`. Dann `k+1≤i≤t`, und diese Indizes sind paarweise verschieden und fehlen in der ersten Summe. Der zugehörige Term des vollständigen Binomialausdrucks hat Potenz `s^{t−i}=s^j` und Koeffizient

```
binom(n,i) = binom(n,j+2) ≥ binom(n,j).
```

Die Ungleichung folgt durch Koeffizientenquotienten, denn

```
(n−j)(n−j−1) ≥ (j+1)(j+2)
```

für `n=2k+2`, `j≤k−1`. Der mittlere Index `k` ist in (7) nur einmal vorhanden; gerade deshalb darf er nicht mit sich selbst gepaart werden. Die restlichen Indizes `t+1,t+2` des vollständigen Binomialausdrucks sind positiv. Daraus folgt

```
F ≤ Σ_{i=0}^n binom(n,i)s^{t−i}
  = s^t(1+1/s)^n
  = q^n/s².                                            (8)
```

Die beiden letzten Summanden dürfen rationale Zahlen sein; (8) ist eine reelle Ungleichung, keine Rechnung in `K`.

Mit `q=s+1` erhält man

```
(F−q^t)/q^{t−1} ≤ q(q²/s²−1)
                 = 2+3/s+1/s²
                 = 2+(3+4/s+1/s²)/q.
```

Für `s≥5` ist `3+4/s+1/s²≤3.84<4`. Für `s=3,4` ist ausschließlich `k=1` zulässig, und bei `k=1` ergibt (1) für alle zulässigen `s` direkt

```
F = s²+1+4s = q²+2(q−1).
```

Damit ist `(F−q²)/q=2−2/q<2`, und (2) gilt auch für diese kleinen Felder. Bei `s=2` (oder kleiner) gibt es keine zulässigen Parameter, da `n≥4`.

**Randfall `n=s+1`:** Alle projektiven Punkte können gleichzeitig verwendet werden; die Gradschranken, Injektivität und linearen Nullstellenfaktoren gelten unverändert. **Charakteristik 2:** Kreuzdeterminanten und lineare Richtungsgleichungen bleiben gültig; es wurde weder durch 2 dividiert noch eine Vorzeichenannahme benutzt. Insbesondere sind `s=4,8,…` eingeschlossen. Das schließt Aussage 1. ∎

## 9. Konsequenz für die Rang-Klasse (B, unter Verwendung der in der Abnahme angegebenen K4-Grenze)

Bezeichne `F_min^R(t,q)` die kleinste Zeilenzahl in der betrachteten Rang-Klasse für `n=t+2`. Für jede Primzahlpotenz `s=q−1` und jede Stärke `2≤t≤q−2` ergibt sich aus K4 (Untergrenze laut freigegebenem Abnahmebericht §2), Aussage 1 für gerades `t` und `R3_RS_RATIONAL.md` §1 für ungerades `t` die gleichmäßige Einschließung `2(q−1)q^{t−2} ≤ F_min^R(t,q)−q^t ≤ (2+4/q)q^{t−1}`. Somit ist der führende Faktor 2 innerhalb der Rang-Klasse scharf, mit relativem Fehler `O(1/q)` gleichmäßig in der gesamten genannten Stärke-Spanne; bei `t=2` und `t=3` gilt sogar exakt Gleichheit mit K4, sofern die jeweiligen Parameter zulässig sind. Für `t=1`, falls die Formulierung „alle t≤q−2“ auch diese Stärke umfasst, kann K4 in dieser Form nicht gelten: Der repetition code `C={(v,v,v):v∈K²}` hat Dimension `t+1=2` und sein Rang-Array besteht aus genau den `q` konstanten Richtungswörtern; dies ist ein `CA(q;1,3,q)` und hat Überschuss null. Die asymptotische Schärfeaussage betrifft daher `t≥2` (keine Aussage für beliebige Alphabete außerhalb `q−1` Primzahlpotenz und keine allgemeine CAN-Untergrenze).

## 10. Prüfliste und Abbruch (C)

- [x] Wohldefiniertheit bei festen Vertretern; Änderung als koordinatenweise Symbolpermutation.
- [x] Rangdefinition mit unterschiedlichen Prüfmatrizen; Kerncodedimension `t+1`.
- [x] Reduzierte Paare eindeutig; Randfall `[0:1]` separat; `[1:0]` ebenfalls erfasst.
- [x] Zählung der reduzierten Paare und kumulierte Sonderformel für `D=0`.
- [x] Nichtverschwindende Kreuzdeterminante auch zwischen verschiedenen Gradtypen; Kugelabstand mindestens 3.
- [x] Beide Inklusionen der Kugelvereinigung, einschließlich Radius `k`.
- [x] Größenformel einschließlich mittlerem Binomialterm.
- [x] Stärke exakt `t`.
- [x] Gleichmäßiger Überschuss mit `c=4`, kleine `s`, `n=s+1`, Charakteristik 2.
- [x] Einordnung zu K4 für gerade und ungerade Stärke; Stärke 1 separat.
- [x] Ein Durchgang, keine Suchläufe, keine Literatur, kein Manuskripttext, keine Repo-Änderung.

**Abbruch:** Alle Teilfragen auf Beweisebene geschlossen; keine erkannte mathematische Restlücke für D1. Die K4-Untergrenze wurde aus der freigegebenen Abnahme übernommen, nicht neu bewiesen. Die vom Auftraggeber angegebenen sechs numerischen Zeugen wurden nicht erneut ausgeführt; sie sind für den Beweis nicht erforderlich. Die unabhängige Abnahme des neuen Beweises bleibt offen. Status C bleibt unverändert.
