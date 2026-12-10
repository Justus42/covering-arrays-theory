# Gegenlese RESTMENGE-SCHRANKE (ChatGPT)

**Gesamturteil.** Satz Φ, Lemma S einschließlich der robusten Ungleichung und die Äquivalenz der *LP-Schranken* sind richtig. Das 13-Hyperebenen-Zertifikat für q=9/FC trägt auch als Handbeweis. Satz H ist nach Ergänzung eines ausgelassenen elementaren Falls richtig; in den ausdrücklich geforderten Rechenproben ist er sogar scharf: **M=8 bei q=4 und M=32 bei q=8**, jeweils Kegelschnitt plus Außenpunkt. Die Schranke §2.2 für axiale Sterne stimmt. Das Gegenbeispiel `M₁(FC)≥q²` stimmt; für q=5,7 werden alle imaginären Sehnen direkt geprüft. Dagegen ist die in §3 benutzte Paarzahlabschätzung mit gekapptem `m*` falsch (konkretes Gegenbeispiel unten). Einige weitere Aussagen zur Stärke der Brücke, zur L²-Interpretation und zu Konstanten sind zu präzisieren. Die allgemeine asymptotische Restmengenfrage bleibt offen.

## 0. Lesestand und Verfahren

Repo `Justus42/covering-arrays-theory`, Zweig `main`, fest [`282237d97df23cba725292115406c5d0bba9bb5d`](https://github.com/Justus42/covering-arrays-theory/commit/282237d97df23cba725292115406c5d0bba9bb5d). Keine Repo-Änderung. Ein Durchgang, vier Teilfragen in Reihenfolge; keine neue allgemeine Forschung und keine neue asymptotische Optimierungssuche.

Auftrag: [`docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_RESTMENGE_SCHRANKE.md`](https://github.com/Justus42/covering-arrays-theory/blob/282237d97df23cba725292115406c5d0bba9bb5d/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_RESTMENGE_SCHRANKE.md). Lesebasis am selben Commit unter `docs/fernziel/`:

- [`claude/R3_TQ_RESTMENGE_SCHRANKE_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/282237d97df23cba725292115406c5d0bba9bb5d/docs/fernziel/claude/R3_TQ_RESTMENGE_SCHRANKE_FABLE.md) (Prüfgegenstand).
- `AUFTRAG_FABLE_RESTMENGE_SCHRANKE.md`.
- `R3_TQ_RESTMENGE_CHATGPT.md` (insbesondere Koordinaten §1.3, Fourier-/LP-Schranken §2 und dortige Rohdaten).
- `R3_TQ_GEGENLESE_KONZENTRATION_CHATGPT.md` (insbesondere Satz Z, Profil und Kollisionsbedingungen, §4).
- `R3_TQ_KONZ_REST_ABNAHME_CLAUDE.md`.

Die einschlägigen Abschnitte der langen Vorgängerberichte und die darin enthaltenen Zeugendaten wurden verwendet; keine zusätzliche Literaturrecherche. Die LP-Zertifikate aus RESTMENGE werden hier nicht neu optimiert; ihre bereits abgenommenen ganzzahligen Werte werden für die γ-Arithmetik benutzt. Die direkten Geometrie- und Fourier-Kontrollen benutzen unabhängige Körperarithmetik (Python-Standardbibliothek). Für H wird wie ausdrücklich verlangt nach einem Zeugen bis zur oberen Schranke gesucht; für die imaginären Sehnen werden nur die beiden verlangten Körperordnungen enumeriert.

Notation wie bei Fable: `V=F_q^4`, `n=q+2`, `J=binom(n,2)`, `a=J−q−1=q(q+1)/2`, `L_i=<λ_i>`, `U_ij=<λ_i,λ_j>`, `K=∪U_ij`. Rang 4 und `L=J` im Rahmen. `R` ist eine Packung, `m=|R|`, `M=M(Λ)`. `W` ist dagegen ein zulässiges überdeckendes Objekt (jede Paarklasse mindestens einmal), `|W|=q²+δ`. Diese Unterscheidung ist in §3 entscheidend. In Formeln mit `binom(r−1,2)` bei r=0 ist stets das Polynom `(r−1)(r−2)/2` gemeint (Wert 1).

## 1. Satz Φ und Lemma S

### 1.1 Drei Summen und Satz Φ — richtig

Die additive Charakterisierung muss über Erweiterungskörper mit der Spur erfolgen: `χ_u(x)=exp(2πi Tr_{F_q/F_p}(u(x))/p)`. Die Paarung über die Spur ist nicht ausgeartet. Für einen F_q-Unterraum N des Dualraums gilt deshalb

`Σ_{u∈N} F(u) = |N| · Σ_{C mod N^⊥} |R∩C|²`,

wobei `F(u)=|Σ_{x∈R}χ_u(x)|²`. Denn die Charakterorthogonalität über N zählt genau die geordneten Paare mit Differenz in `N^⊥`. Insbesondere `F(0)=m²`. Für N=V* ist die rechte Summe m (R ist eine Menge). Für N=L_i^⊥ bzw. U_ij^⊥ ist sie ebenfalls m, weil die Packung in jeder entsprechenden Nebenklasse höchstens einen Punkt hat. Daher stimmen alle drei Summen einzeln:

1. `Σ_{u≠0} F(u)=q⁴m−m²`.
2. `Σ_{u≠0} r(u)F(u)=n(q³m−m²)`; hier zählt jede Spalte, auf der u verschwindet, einmal.
3. `Σ_{u≠0} binom(r(u),2)F(u)=J(q²m−m²)`; hier zählt jedes Spaltenpaar, auf dem u verschwindet, einmal.

Die Identität `binom(r−1,2)=binom(r,2)−r+1` gilt polynomiell auch für r=0. Alle Gewichte sind nichtnegativ für ganzzahliges r≥0, null genau für r=1,2. Insbesondere wäre es falsch, den r=0-Beitrag durch eine Konvention für gewöhnliche Binomialzahlen abzuschneiden.

(3)−(2)+(1) liefert

`Φ = (Jq²−nq³+q⁴)m + (−J+n−1)m²`

`= q²(J−2q)m − a m² = a m(M₀−m)`,

`M₀=q(q²−q+2)/(q+1)=q²−2q+4−4/(q+1)`.

Damit ist die behauptete Identität richtig. Für m>0 folgt `m≤M₀`, also für q≥4 nach Abrunden `M≤q²−2q+3`, genau der abgenommene R-F-Satz. Für m=0 ist die Schranke trivial und die Division durch m zu unterlassen.

**Gleichheit — richtig mit Präzisierung.** Die Gleichheit in der reellen Schranke `m=M₀` für m>0 ist äquivalent zu `F(u)=0` für alle **nichtverschwindenden** u mit r(u) außerhalb {1,2}. Der Nullcharakter trägt immer m². Bei q≥4 ist M₀ nicht ganzzahlig; eine nichtleere Packung kann die reelle Schranke daher nicht exakt treffen. Die Aussage ist nicht die Charakterisierung einer Packung, die lediglich den abgerundeten Wert erreicht. Für m=0 gilt Φ=0 unabhängig von M₀; dies ist der ausgeschlossene Divisionsrandfall.

**Konstanter Defekt — richtig.** Für m>0 ist `m≤(1−c)q²` genau äquivalent zu `Φ≥a m(cq²−2q+4−4/(q+1))`. Für festes c>0 ist das eine gewichtete Fourier-Masse von `(c/2+O(1/q))mq⁴`. Das ist nicht automatisch ein Anteil derselben Größe der *ungewichteten* Fourier-Masse, weil die Gewichte bei r≥3 wachsen können.

**L²-Umformulierung — falsch als Gleichwertigkeit.** Eine Funktion, die längs L_i konstant ist, hat Fourier-Träger in L_i^⊥. Der Raum der Summen solcher Funktionen hat Träger in der Vereinigung dieser Annihilatoren, also bei **allen r≥1**, einschließlich r≥3, plus u=0. Der quadrierte Abstand zu diesem Raum misst (bei gemeinsamer Fourier-Normierung) ausschließlich die Masse bei r=0. Satz Φ zählt hingegen r=0 *und* r≥3, letztere mit gewichteten Koeffizienten. Beispielsweise liegt ein Charakter mit r=3 selbst in diesem Summenraum, wird aber von Φ mit positivem Gewicht gezählt. Man darf die gewichtete Bilanz nicht als behauptete äquivalente Abstandsaussage ausgeben. Reparatur: Die Aussage über den Summenraum streichen und das gewichtete Trägerproblem bei r∉{1,2} verwenden. Für eine eigenständige Stabilitätsaussage über R wäre ein weiterer Beweis nötig; nicht Gegenstand dieses Auftrags.

### 1.2 Exakte Gegenprobe mit den vier RESTMENGE-Zeugen

Eigener Code enumeriert alle q⁴−1 nichtverschwindenden Normalen, prüft R1 direkt anhand der Sekantenebenen und berechnet die Fourier-Summen **ohne Fließkomma**. Bei Charakteristik p seien `n_j` die Anzahlen der R-Punkte mit Spurwert j. Die Koeffizienten `Σ_j n_j n_{j−k}` ergeben F(u) als Element von `Z[z]/(z^p−1)` an einer primitiven p-ten Einheitswurzel. Nach Summation wird modulo `1+z+…+z^(p−1)` reduziert. Die reduzierten Vektoren sind in allen Fällen reine ganze Konstanten und stimmen mit den drei rechten Seiten und Φ überein. Alle Zeugendaten sind im Code enthalten.

| q | Lage | m | Summe 1 | Summe 2 | Summe 3 | Φ links = rechts | M₀ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | FC | 9 | 5544 | 7308 | 3024 | 1260 | 55/3 |
| 5 | FD | 9 | 5544 | 7308 | 3024 | 1260 | 55/3 |
| 5 | random | 9 | 5544 | 7308 | 3024 | 1260 | 55/3 |
| 9 | FC | 27 | 176418 | 208494 | 80190 | 48114 | 333/5 |

Die von Fable gedruckten Brüche 275/15 und 2997/45 stimmen mit 55/3 bzw. 333/5 überein. Die ganzzahligen Obergrenzen 18 und 66 sind richtig. Die zuvor bewiesenen exakten Optima 9 und 27 werden nicht erneut als bloße numerische Vermutungen behandelt.

### 1.3 Lemma S, robuste Form und LP-Äquivalenz — richtig

Schreibe `S=Σ_H w_H>0`, `s_max=max_{P erlaubt} Σ_{H⊃P}w_H`. (Erlaubte Richtungen sind im Rahmen vorhanden, etwa durch die elementare Obergrenze `n+J(q−1)` für die Zahl der projektiven K-Richtungen.) Für jede H ist die Zahl geordneter verschiedener Paare mit Differenz in H gleich `Σ_c n_c(n_c−1)≥m²/q−m` nach Cauchy–Schwarz. Gewichtet ergibt sich `S(m²/q−m)≤s_max m(m−1)`; bei m>0 und S>q s_max folgt

`m≤q(S−s_max)/(S−q s_max)=1+(q−1)S/(S−q s_max)`.

m=0 ist trivial. Der Beweis ist elementar richtig.

**Robust.** Für beliebige m-Punkt-Mengen sei `P_K` die Zahl *geordneter verschiedener* Paare mit Differenz in K; s_K analog das maximale Gewicht einer K-Richtung. Die genaue obere Summe ist `s_max[m(m−1)−P_K]+s_K P_K`. Weglassen des nichtpositiven Terms `−s_max P_K` ergibt Fables robuste Fassung. Sie ist richtig, nur schwächer als die unmittelbar schärfere Version. Diese Aussage darf nicht mit dem in §3 widerlegten M₁-Ansatz verwechselt werden.

**Minimax.** Normiere `w_H` zu einem Wahrscheinlichkeitsmaß auf den Hyperebenen. Die Kennzahl

`β=min_w max_{P erlaubt} Σ_{H⊃P}w_H = max_ν min_H ν(H)`

ist das übliche Minimax einer endlichen Inzidenzmatrix. Die rechte Seite verwendet Wahrscheinlichkeitsmaße ν auf erlaubten projektiven Richtungen. Aus dem RESTMENGE-LP `Σ_P (1−q 1_{P⊂H})a_P≤q−1` setze `A=Σ a_P>0`, `ν(P)=a_P/A`. Die Ungleichungen sind genau `A(1−q ν(H))≤q−1`. Für festes ν bindet das kleinste ν(H). Das optimale A ist daher `(q−1)/(1−qβ)` (hier β≤1/(q+1)<1/q; eine Familie aus allen q+1 Hyperebenen durch ein U_ij bezeugt dies). Mit `β=1/(q+1+γ)` erhält man

`M ≤ 1+A_opt = q(q+γ)/(1+γ)`.

Der trivialen Familie entspricht γ=0; die *optimale* Kennzahl kann größer sein. Falls β=0, ist die γ-Schreibweise als Grenzfall γ=∞ zu lesen, mit Schranke q; die β-Formel benötigt keine solche Konvention. **Gleichwertig sind die optimierten Schranken**, nicht die LP-Schranke und das ganzzahlige Packungsoptimum M. Beispielsweise ist bei q=5 FC M=9 und die LP-Obergrenze reell 175/11, nicht 9.

**R-F in dieser Parametrisierung.** Fables `γ=2/(q−1)` stimmt nicht nur durch algebraisches Einsetzen in M₀, sondern als explizites S-Zertifikat: Wähle `w_H=binom(r_H−1,2)`. Doppeltzählen liefert

`S=J(q+1)−n(q²+q+1)+(q³+q²+q+1)=q(q²+1)/2`.

Für jeden erlaubten Punkt P liegt kein L_i bzw. U_ij durch P; je Spalte gibt es q+1 Hyperebenen durch P und die Spalte, je Paar genau eine. Also ist sein Gewicht

`s(P)=J−n(q+1)+(q²+q+1)=q(q−1)/2`.

Damit `S/s_max=q+1+2/(q−1)`. Der Zusatzcode prüft diese Rechnungen direkt bei q=5,7,9 FC. Dies ist eine Prüfung der behaupteten Übereinstimmung, keine stärkere neue Schranke.

**Konstante Verbesserung der LP.** Für festes 0<c<1 und großes q ist die exakte Bedingung, dass *die reelle LP-Grenze* höchstens `(1−c)q²` ist,

`γ ≥ c/(1−c−1/q)`.

Fables asymptotischer Ausdruck `γ≥c/(1−c)−o(1)` ist richtig auf führender Ordnung, wenn die Zielschranke dann ebenfalls asymptotisch `(1−c+o(1))q²` verstanden wird. Die exakte endliche Version oben vermeidet eine falsche Äquivalenz an der Schwelle. Dass das wirkliche M klein ist, impliziert ohne Schärfe der Relaxation kein solches γ. Ebenso ist eine untere Schranke für Φ auf allen echten Packungen nicht logisch äquivalent zu einem LP-Zertifikat; beide wären hinreichende Wege zur selben Zielschranke.

## 2. q=9 FC — der Handbeweis (§1.3)

### 2.1 Körper und Fasern B1/B2 — richtig

`F_9=F_3[X]/(X²+1)`; X²=−1, die Nichtnullquadrate sind `{1,−1,X,−X}`. Alle 13 verschiedenen Normalen `n_∞`, `a_c`, `b_s` verschwinden auf λ* und gehen im Quotienten `V/L_*` in 13 verschiedene projektive Geraden über. Ihre paarweisen Schnitte sind projektive Punkte im Quotienten. Die Urbilder sind projektive Geraden durch λ*; für einen normierten Quotientenrepräsentanten `(v₀,v₂,v₃)` sind deren übrige Punkte genau `(v₀,y,v₂,v₃)` für y∈F_9. Damit ist Fables Faserbeschreibung korrekt (projektiv verstanden, nicht als wörtliche Gleichheit eines Vektorraums mit q+1 Vektoren).

B1: Die normierten Urbilder von `(1,t²,t³)` sowie `(0,0,1)` sind die Sekanten `λ*c_t` bzw. `λ*c_∞`, also vollständig in K.

B2: Für `u∈Q` und `p_y=(1,y,u,0)`:

- Ist y²=u, so gilt `p_y=c_y−y³c_∞`.
- Sonst: Für zwei verschiedene endliche Parameter s,t mit `e₁=s+t`, `e₂=st` erfüllt jede Linearkombination ihrer Kubikpunkte die Rekursion `x₂=e₁x₁−e₂x₀`, `x₃=e₁x₂−e₂x₁`. Umgekehrt bestimmen x₀,x₁ die beiden Koeffizienten eindeutig (Vandermonde 2×2), und die Rekursion bestimmt x₂,x₃. Die beiden Gleichungen liefern `e₁=uy/(y²−u)`, `e₂=u²/(y²−u)`.
- `e₁²−4e₂=u²(4u−3y²)/(y²−u)²=u³/(y²−u)²` in Charakteristik 3. Das ist ein Nichtnullquadrat, weil u eines ist. Es gibt also zwei verschiedene Wurzeln und eine echte endliche Sehne.

Die Rechnung gilt auch für `q=3^h` mit u einem Nichtnullquadrat. Eine entsprechende 13er- oder verallgemeinerte Hyperebenenfamilie folgt daraus noch nicht. Der Code prüft B2 für alle 36 Kombinationen: 8 Fälle über ∞, 28 über zwei endliche Wurzeln. B1 und B2 sind disjunkt.

### 2.2 Die 78 Paare — alle fünf Fälle richtig

Im Quotienten lösen wir die Gleichungen der beiden Normalen. Bei n_∞ und a_c ergibt sich `(1,−1/c,0)`, bei n_∞ und b_s entsprechend `(1,−1/s²,0)`; −1 ist Quadrat, also B2. Zwei verschiedene a_c erzwingen v₀=v₂=0, also `(0,0,1)` in B1.

Für a_c und b_s: Ist s²=c, so ist v₃=0, B2. Sonst wähle t mit t²=−1/c; mit z=st gilt z²≠−1. Die Gleichung von b_s ergibt `v₃=−(1+z²)t³/z³`. Für z=1 ist der Faktor 1, für z=1+X und 1−X ist er jeweils −1: die Quadrate sind −X bzw. X, die Kuben 1−X bzw. 1+X. Beim Negieren von z ändert sich das Vorzeichen des Faktors. Daher ist der Schnitt in B1 mit Parameter ±t. Die sechs Fälle sind erschöpfend, da nur ±X ausgeschlossen sind.

Für b_s und b_s′: Bei s′=−s erzwingen die zwei Gleichungen v₃=0 und v₂=−1/s² (nach Normierung), also B2. Sonst gilt `1+z²+z³=(z−1)((z+1)²+1)` in Charakteristik 3. Die Nullstellen `Z={1,−1+X,−1−X}` sind mit g=1+X (Ordnung 8) genau `{g⁰,g⁷,g⁵}`. Die sechs Quotienten verschiedener Z-Elemente haben Exponenten 1,2,3,5,6,7 modulo 8, genau die Nichtnullwerte außer ±1. Wähle also z,z′ mit `s/s′=z/z′`. Dann ist `t=z/s=z′/s′` und `(1,t²,t³)` liegt auf beiden Geraden. Das ergibt B1. Weil zwei verschiedene projektive Geraden genau einen Schnitt haben, genügt dieser Nachweis.

Die Fallunterscheidung deckt alle Paare ab. Die direkte Enumeration aller quotientischen Schnittpunkte liefert:

| Normalenpaar | Zahl in B1 | Zahl in B2 | gesamt |
|---|---:|---:|---:|
| n_∞, a | 0 | 4 | 4 |
| n_∞, b | 0 | 8 | 8 |
| a, a′ | 6 | 0 | 6 |
| a, b | 24 | 8 | 32 |
| b, b′ | 24 | 4 | 28 |
| Summe | 54 | 24 | 78 |

**Terminologische Präzisierung:** 78 ist die Zahl der *Paare*, nicht verschiedener Schnittpunkte; es sind tatsächlich 13 verschiedene Schnittpunkte im Quotienten. Ihre gesamten Fasern sowie λ* liegen in K. Das reicht dafür, dass eine erlaubte Richtung in höchstens einer der 13 Hyperebenen liegt. Der Code bestätigt sogar, dass jede der 405 erlaubten Richtungen in genau einer liegt. Lemma S liefert `M≤1+8·13/(13−9)=27`. Der in Teilfrage 1 erneut geprüfte 27er-Zeuge zeigt M=27. Da keine LP-Schranke unter einem echten Zeugen liegen kann, ist hier auch die optimale reelle LP-Schranke 27 und `γ=3` exakt. Der Handbeweis ist bestätigt, nicht lediglich das bereits bekannte Computerzertifikat.

## 3. Satz H — gerade Körper, q+1 komplanare Spalten

### 3.1 Geometrischer Beweis — richtig nach Ergänzung eines Falls

Sei C ein Oval (q+1 Punkte ohne drei kollinear) in `P(H₀)`, q gerade. Zur verwendeten Hyperoval-Eigenschaft genügt folgende elementare Begründung. Durch jeden Ovalpunkt geht genau eine Tangente (die q anderen Ovalpunkte beanspruchen die q Sekanten). Für einen Außenpunkt ist die Zahl seiner Tangenten ungerade, denn `q+1=2·(Sekantenzahl)+(Tangentenzahl)`. Auf einer Sekante liegen q−1 Außenpunkte. Alle q+1 Tangenten schneiden diese Sekante, zwei an den Ovalpunkten; die q−1 übrigen Inzidenzen verteilen sich auf die Außenpunkte, von denen jeder mindestens eine hat. Daher hat jeder Außenpunkt auf einer Sekante genau eine Tangente. Der Schnitt zweier verschiedener Tangenten ist folglich auf keiner Sekante. Durch ihn gehen q+1 Tangenten (die q+1 Ovalpunkte liegen auf verschiedenen Geraden durch ihn). Dieser gemeinsame Punkt N ist der Nukleus; jede Gerade durch N trifft das Oval genau einmal. Für jeden anderen Außenpunkt gibt es somit eine Tangente und q/2 Sekanten; Ovalpunkte selbst liegen ohnehin auf Sekanten. Also ist unter den Richtungen in H₀ nur N außerhalb von K. Die Sekanten mit dem Außenpunkt λ_o schneiden H₀ nur in Ovalpunkten und fügen N nicht hinzu. Damit ist die von Fable benutzte geometrische Voraussetzung direkt geprüft, ohne zusätzliche Literaturannahme.

Schreibe `V=H₀⊕L_o` und Punkte als `(a,s)`. In jeder Schicht s sind alle Differenzen verschiedener R-Punkte Vielfache eines festen Vertreters N, weil alle anderen Richtungen in H₀ verboten sind. Für eine nichtleere Schicht kann man daher `R_s=a_s+T_s N` mit `T_s⊂F_q` schreiben. Bei zwei verschiedenen Schichten s,s′ sei `b=a_s−a_s′`. Falls b∈<N>, gibt es ein τ₀ mit `b+τ₀N=0`. Andernfalls trifft die projektive Gerade `<b,N>` genau einen Ovalpunkt λ_j, und wegen λ_j≠N gibt es genau ein τ₀ mit `b+τ₀N∈L_j`. In beiden Fällen wäre bei `t−t′=τ₀` die Differenz der beiden R-Punkte in einer Ebene U_oj. Also müssen `T_s` und `T_s′+τ₀` disjunkt sein; `|T_s|+|T_s′|≤q`. Die Rechnung funktioniert auch bei leeren Schichten, sofern man diese einfach nicht als Paar betrachtet.

Fables Schluss enthält einen ausgelassenen trivialen Fall: Wenn die größte Schicht b≤q/2 hat, gilt direkt `m≤qb≤q²/2`. Ist b>q/2 und gibt es k≥2 nichtleere Schichten, gilt `m≤b+(k−1)(q−b)≤b+(q−1)(q−b)≤q²/2`. Bei nur einer Schicht gilt `m≤q≤q²/2` (q≥4), bei keiner m=0. Mit dieser Ergänzung ist Satz H vollständig richtig.

Auch die abschließende Aussage für ungerades q ist richtig: Gäbe es einen Außenpunkt ohne Sekante des Ovals, liefen alle q+1 Tangenten durch ihn. Ein weiterer Außenpunkt auf einer dieser Tangenten (q≥3) läge dann auf genau einer Tangente, im Widerspruch zur nun geraden Tangentenzahl `q+1−2·Sekantenzahl`. Also überdecken die Sekanten H₀, und jede Schicht einer Packung hat höchstens einen Punkt, M≤q.

### 3.2 Gegenprobe für q=4,8: exakte Werte

Die verlangte Lage wird als Kegelschnitt `(1,t,t²,0)` für t∈F_q, ergänzt um `(0,0,1,0)`, und Außenpunkt `(0,0,0,1)` gewählt. In Charakteristik 2 ist N=(0,1,0,0) der Nukleus. Der Code prüft Rang 4, alle J verschiedenen Sekantenebenen und direkt `H₀\K=<N>\{0}`.

Für die geforderte endliche Gegenprobe genügt ein Zeuge, der die bewiesene obere Schranke erreicht. Dazu wird je Schicht s ein Tripel `(x,z,b)` gewählt und die q/2 Punkte `(x,y,z,s)` mit `Tr(y)=b` genommen. In verschiedenen Schichten ist genau der y-Differenzwert `sqrt((x−x′)(z−z′))` verboten: Die Vereinigung der L_i in H₀ ist die affine Quadrik `y²=xz` einschließlich 0. In Charakteristik 2 ist das Verbot gleichbedeutend mit der entsprechenden Spurbedingung. Für zwei halbe Spurklassen reicht daher

`b+b′+Tr((x+x′)(z+z′))=1` in F₂.

Die Identität `Tr(sqrt(w))=Tr(w)` folgt aus Spur-Invarianz unter Frobenius. Ein kurzer vollständiger Backtracking-Suchcode sucht lediglich q kompatible Tripel; für das Ergebnis genügt schon der gefundene Zeuge. Danach werden **sämtliche** Punktpaardifferenzen direkt gegen die tatsächliche K-Menge geprüft, unabhängig von der Spurformel. Keine LP-/MILP-Optimalitätsannahme.

| q | Körper | #K | bewiesene obere Grenze | gefundener und geprüfter Zeuge | M exakt für diese Lage |
|---:|---|---:|---:|---:|---:|
| 4 | F₂[X]/(X²+X+1) | 109 | 8 | 8 | **8** |
| 8 | F₂[X]/(X³+X+1) | 953 | 32 | 32 | **32** |

Vollständige Zeugen in der Rohausgabe. Zur kompakten Reproduktion genügen die Tripel in Schichtreihenfolge s=0,…,q−1 (Körperlabels wie im Code):

- q=4: `(0,0,0) (0,1,1) (2,0,1) (2,1,0)`.
- q=8: `(0,0,0) (0,1,1) (1,0,1) (1,3,0) (5,1,0) (5,7,1) (7,3,1) (7,7,0)`.

Alle Punkte einer Schicht sind durch die obige Spurregel eindeutig bestimmt. Die Ergebnisse sind für die gewählte Kegelschnittlage exakt, nicht als Schärfeaussage für jedes Oval und jedes gerade q zu lesen. Die allgemeine H-Schranke bleibt dagegen für jedes Oval bewiesen. Diese beiden exakten Werte sind die im Auftrag ausdrücklich verlangten Rechengegenproben; keine Suche nach einer neuen allgemeinen Konstruktion.

## 4. §2 und §3 — Folgerungen und imaginäre Sehnen

### 4.1 Zahlenprofil und axiale Schranke (§2.1–2.2)

Im reinen gleichmäßigen T-Sterne-Profil sind `δ=2tT` und `#R=q²−T(qt+1)`. Hier gelten die in der KONZENTRATION-Gegenlese präzisierten Voraussetzungen (insbesondere disjunkte Sternteile und keine unerlaubten Kollisionen zwischen Sternen). Da `#R≤M`, folgt tatsächlich

`δ ≥ 2(q²−M−T)/q`.

Für t≥1 gibt die Nichtnegativität von #R die Schranke `T≤q²/(q+1)<q`. Damit stimmen sowohl `δ≥4−(6+2T)/q` aus R-F als auch die beiden bedingten Schranken `δ>2cq−2` bei `M≤(1−c)q²` und `δ>2q−2C√q−2` bei `M≤Cq^(3/2)`. Die erste ist nicht buchstäblich leer für alle Parameter, bietet aber gegenüber den bekannten √q-Bilanzen keinen asymptotischen Gewinn. Bei `q²−M≥γ′q^(3/2)` erhält man `δ>2γ′√q−2`; für festes T kann dies durchaus die Konstante verbessern, sofern γ′ hinreichend groß ist. Die Aussage „bringt nichts Neues“ ist daher nur für die Wachstumsordnung richtig. Um die Größenordnung der Bilanz `δ≳2√(2qT)` bei wachsendem T zu übertreffen, braucht man wie angegeben eine Fehlmenge `≫q^(3/2)√T`; zum bloßen Übertreffen der Konstante kann eine passende konstante Vielfache genügen.

**§2.2 — richtig.** Sei S die Menge aller Punkte in mindestens einer schweren Paarklasse, R=W\S. Dann hat R untereinander (sogar mit allen übrigen W-Punkten) keine Kollision; daher `#S≥q²+δ−M`. Sei `S_ax` der Teil von S auf wenigstens einer der gegebenen Zentrumsachsen und `S_off=S\S_ax`. Für jede Paarorientierung sind die schweren Klassen unter den höchstens T verschiedenen Zentrumsübersetzungen. Ihre Gesamtbelegung ist genau δ plus die Zahl der schweren Klassen, also höchstens δ+T. Für x∈S_ax gibt es q+1 Orientierungen, in denen x schwer liegt (nämlich je Paar mit dem Achsenindex); jeder Punkt aus S_off zählt mindestens einmal. Somit

`(q+1)#S_ax + #S_off = (q+1)#S − q #S_off ≤ J(δ+T)`.

Einsetzen von `#S≥q²+δ−M` und `J=(q+2)(q+1)/2` liefert exakt

`δ ≥ [2(q²−M)−(q+2)T]/q − 2 #S_off/(q+1)`.

Die Zählung funktioniert auch, wenn verschiedene Zentren dieselbe schwere Klasse bestimmen; T ist dann lediglich eine obere Grenze für die Zahl der Klassen je Orientierung. Keine Gleichmäßigkeitsannahme über Achsenpunkte nötig. Die Achsenlast ist hier die entscheidende zusätzliche Voraussetzung, nicht nur das Vorhandensein weniger Zentren.

### 4.2 Satz Z und Konstanten (§2.3)

Nach der abgenommenen Konzentrationsgegenlese gilt Satz Z in ungerader Charakteristik für q≥5 unter (G). Damit ist T≤2 erlaubt (auch ein Zentrum oder koinzidente Zentrumsbilder). Die vorstehende Formel ergibt tatsächlich

`δ ≥ 2(q²−M)/q − 2 − 4/q − 2 #S_off/(q+1)`.

Fable korrigiert zu Recht die ursprüngliche Erwartung des Auftrags: Satz Z allein schließt die achsenfremden Punkte nicht aus. Unter `M≤(1−c)q²` und `#S_off=o(q²)` folgt die behauptete volle Konstante `δ≥(2c−o(1))q`. Die Zusatzannahme ist ein hinreichender Weg zu dieser Folgerung, nicht logisch notwendig für deren Wahrheit: Schon `#S_off≤(c−ε)q²` würde aus derselben Rechnung eine schwächere lineare Konstante liefern; andere Methoden sind nicht ausgeschlossen. Die zitierte ältere Achsenlast ist für den Ein-Stern-Fall formuliert, nicht automatisch für T=2. Auch eine Schranke von der Größenordnung `J(2τ+O(1))` auf die gesamte achsenfremde Last wäre im Allgemeinen nicht o(q²). Die Aussage, dass diese Lastbilanz die gewünschte Folgerung nicht beweist, ist somit gerechtfertigt; die Formulierung „je Zentralebene“ sollte ohne lokale Schranke nicht aus einer Mittelwertaussage abgeleitet werden. Keine neue Achsenlastanalyse außerhalb des Auftrags.

Prüfwerte aus dem reinen Zahlenprofil (alle mit t≥1):

- q=9/FC, M=27: `δ≥12−2T/9`; T<9 gibt ganzzahlig δ≥11, bei T≤2 sogar δ≥12. Im reinen Profil ist δ gerade, was die erste Grenze ebenfalls auf 12 anhebt. Das passt zum angegebenen Bauwert 24.
- q=5, M=9: `δ≥(32−2T)/5`; T≤4 gibt δ≥5, bzw. δ≥6 für gerades δ im reinen Profil oder für T≤2. Der zitierte FA-Vergleichswert 9 wird nicht als L=J-Zeuge verwendet.
- q=7/FC, M≤34: `δ≥(30−2T)/7`; für T≤2 folgt δ≥4. Für beliebiges T≤6 liefert die reelle Formel nur δ≥18/7; die Geradheit im reinen Profil hebt die Ganzzahlgrenze wiederum auf 4. Der Wert 22 ist damit verträglich.

### 4.3 Die Brücke zu beliebigem W (§3) — erste Zählung richtig, Überinterpretationen reparaturbedürftig

Für W₁ (keine schwere Paarklasse) gilt `#W₁≤M`. Setze W₂=W\W₁ und `h⁺(x)=#{ij: x liegt in schwerer U_ij-Klasse}`. Bei δ>0 ist W₂ nichtleer. Jede schwere Klasse mit Besatz m_F≥2 erfüllt `m_F≤2(m_F−1)`. Weil je Orientierung `Σ_F(m_F−1)=δ`, ergibt sich

`Σ_{x∈W₂} h⁺(x)=Σ_{ij,F schwer}m_F≤2Jδ`.

Somit mit h̄ dem Mittel auf W₂

`δ ≥ (q²+δ−M)h̄/(2J)` bzw. `δ ≥ (q²−M)h̄/(2J−h̄)`.

Die Division ist legitim, weil `1≤h̄≤J`. Wenn δ=0, ist der Mittelwert nicht definiert; die Inzidenzsumme ist dann null. Im gegebenen Rahmen kann ein zulässiges W mit δ=0 zudem nicht existieren, da es selbst eine Packung von q² Punkten wäre (R-F).

**Konstanten und Aussageweite.** Für M≤(1−c)q² liefert diese Abschätzung mit h̄≥1 zunächst `δ≥cq²/(2J−1)=(c−o(1))`, nicht das gedruckte `δ≥2c`. Für h̄≥c₀q mit c₀>0 ergibt sie eine lineare Schranke. Das ist eine hinreichende, hinsichtlich der Wachstumsordnung für *diese Abschätzung allein* passende Voraussetzung; keine notwendige Bedingung für eine tatsächliche lineare Untergrenze für δ. „Genau dann“ darf deshalb nur auf die Größenordnung der garantierten rechten Seite bezogen werden, nicht auf den wahren δ-Wert.

**Billige Punkte — Formulierung falsch.** Eine einzige bekannte achsenfremde Kollision impliziert nicht h⁺=1; andere Paare können den Punkt ebenfalls schwer machen. Konkrete Gegenprobe aus der abgenommenen FB1-Rechnung: In den dortigen Rahmenkoordinaten ist `p0−p1` eine achsenfremde Differenz in U₁₃ (beide Koeffizienten ungleich null), doch p0 liegt in vier schweren Klassen. Schon dieses echte zulässige W widerlegt die wörtliche Implikation. Richtig ist: *Ein Punkt kann bei einer achsenfremden Kollision nur in einer Orientierung schwer liegen; sofern er keine weiteren Kollisionen hat, ist sein h⁺=1.* Eine Statistik über die Anzahl schwerer Paarklassen oder deren Größen ist nicht ohne Weiteres eine Statistik darüber, wie oft einzelne Punkte schwer liegen. Die Aussage über „fast nur solche Paare“ beim q=7-Zeugen rechtfertigt daher keine h⁺=1-Behauptung. Ü2 gilt weiterhin in seinem eigenen Anwendungsbereich (insbesondere alle m_F≤2); die gemischten Zeugen dürfen nicht ohne Prüfung dieser Voraussetzung eingesetzt werden.

### 4.4 M₁(FC) ≥ q² — Gegenbeispiel bestätigt (für q=5,7 vollständig gerechnet)

Hier bezeichnet M₁, anders als die maximale Schichtgröße in Satz H, das Maximum einer *beliebigen* Menge mit höchstens einer Kollisionsorientierung je Punkt. Diese Menge muss nicht überdeckend sein. Wir prüfen die von Fable bezeichnete Ebene über einer imaginären Sehne der Raumkubik. Eine lokale elementare Rechtfertigung der verwendeten Standardsätze:

Seien α,β die zwei konjugierten Nullstellen eines irreduziblen quadratischen Polynoms `Z²−eZ+p∈F_q[Z]`, β=α^q. Im quadratischen Erweiterungskörper spannt c_α,c_β eine Sekante. Ihr rationaler Zweiraum E wird durch die Rekursion `x₂=e x₁−p x₀`, `x₃=e x₂−p x₁` beschrieben, also durch die Basis

`a=(1,0,−p,−ep)`, `b=(0,1,e,e²−p)`.

Jede Ebene (projektive Hyperebene) durch diese imaginäre Sehne trifft die rationale Normkurve in genau einem F_q-Punkt: ihre lineare Gleichung auf der Kubik ist eine homogene binäre Kubik, die durch das irreduzible Quadratpolynom teilbar ist und einen verbleibenden linearen Faktor besitzt. Das gilt auch, wenn der verbleibende Punkt ∞ ist. Kein reelles Spaltenpaar der Normkurve hat eine Sehne, die E trifft: Vier Kubikpunkte zu vier verschiedenen Parametern sind auch über dem Erweiterungskörper linear unabhängig (Vandermonde, einschließlich der homogenen Version für ∞). Die zusätzliche Spalte `λ*=(0,1,0,0)` liegt nicht in E, weil sonst zugleich e=0 und p=0 erforderlich wären. Die eindeutige Hyperebene `<E,λ*>` enthält deshalb genau einen rationalen Kubikpunkt c_t. Genau die Sekantenebene `U_{*,t}` schneidet E nichttrivial, und ihr Schnitt mit E ist eine Richtung; jede andere Extra-Sekante würde sonst einen zweiten rationalen Kubikpunkt in `<E,λ*>` erzwingen. Damit

`E∩K=E∩U_{*,t}` hat q Vektoren und ist ein eindimensionaler Unterraum.

Für die Menge E selbst gilt also: jeder der q² Punkte liegt in genau einer kollidierenden Orientierung; die schwere Klasse in dieser Orientierung hat Besatz q. Alle übrigen Orientierungen sind injektiv. Das bestätigt Fables M₁-Gegenbeispiel. Ohne die Zusatzspalte ist E sogar eine Packung der Größe q², wie in §1.6 erwähnt. Die erweiterte Lage zerstört diese Eigenschaft, wie auch das Schubfachargument über q+1 Hyperebenen durch einen Zweiraum zeigt. Der Satz „für Unterräume R sofort #R≤q“ ist richtig für **F_q-affine bzw. lineare** Unterräume: Ein solcher von Dimension ≥2 enthält einen Zweiraum, dessen projektive Gerade von einer Sekante getroffen werden muss (bzw. enthält eine Spalte). Bei bloß additiven Untergruppen über dem Primkörper darf man das nicht behaupten (der abgenommene additive 27er-Zeuge bei q=9 ist eine Gegenprobe zu dieser weiteren Lesart).

**Codegegenprobe:** Für q=5 werden sämtliche 10, für q=7 sämtliche 21 monischen irreduziblen quadratischen Polynome enumeriert. Für jeden zugehörigen E wird direkt die Schnittgröße mit jeder einzelnen U_ij, die Zahl der Normkurvenpunkte in jeder Hyperebene durch E und die Kollisionsorientierungszahl jedes Punktes geprüft. Ergebnis: genau ein nichttrivialer Schnitt der Größe q, immer mit einer Extra-Sekante. Es genügt bereits je ein Zeuge, der Code prüft jedoch alle angegebenen imaginären Sehnen.

| q | Zahl imaginärer Sehnen | Beispiel Polynom | Basis E | einziger nichttrivialer Schnitt | #E |
|---:|---:|---|---|---|---:|
| 5 | 10 | Z²+2 | (1,0,3,0),(0,1,0,3) | U_{∞,*}, Dimension 1 | 25 |
| 7 | 21 | Z²+1 | (1,0,6,0),(0,1,0,6) | U_{∞,*}, Dimension 1 | 49 |

Die Rohausgabe gibt die vollständigen Punktlisten der Beispiele aus. Das ist **kein** Gegenbeispiel zu einer Brücke, die zusätzlich die Überdeckung jeder Paarklasse voraussetzt: E trifft in seiner einen nichtinjektiven Orientierung nur q der q² Klassen und ist deshalb kein zulässiges W. Es widerlegt genau die Strategie, aus einer bloßen Begrenzung der Kollisionsorientierungszahl eine für alle Mengen gültige Größenabschätzung nahe M zu folgern. Die robuste Ungleichung aus Lemma S bleibt unberührt. Keine Erweiterung auf neue Suchklassen.

### 4.5 Paarzählung mit m* (§3 Nr. 3) — falsch wie gedruckt

Die Größe `m*` aus dem früheren Auftrag ist `min(q,max_F m_F)`. Es gilt für ein beliebiges zulässiges W gerade **nicht**

`P_K ≤ J m* δ`.

Eine geordnete verschiedene Kollisionspaarzahl wird durch Summation der `m_F(m_F−1)` über alle Orientierungen (gegebenenfalls mit Mehrfachzählung) nach oben begrenzt. Dafür braucht man das **ungekappte** Maximum `b=max_F m_F`; dann gilt

`P_K ≤ Σ_{ij,F}m_F(m_F−1) ≤ J b δ`.

Für den Cap gibt es ein direktes Gegenbeispiel innerhalb des Geltungsbereichs: Nimm W=V und q=5/FC. W ist zulässig, `δ=625−25=600`, `m*=5`, `b=25`. Direkt berechnet der Code `|K|=341`, also `P_K=625·340=212500`. Die behauptete rechte Seite `J m* δ=21·5·600=63000` ist deutlich kleiner. Das ist die **globale** geordnete Paarzahl mit Differenz in der Mengenunion K (nicht lediglich die Summe über Orientierungen). Dieselbe Gegenprobe gelingt bei q=7,9; alle exakten Zahlen im Zusatzprotokoll. Die Stelle ist somit konkret widerlegt. Im Regime δ=o(q) ist der Cap allerdings für hinreichend großes q irrelevant, weil `b≤δ+1≤q`.

Auch der gedruckte Faktor `2(γ(q−1)−1)` folgt nicht in dieser Form aus der groben robusten Rechnung. Für eine S-Familie mit s_max>0 und `S/s_max=q+1+γ`, `m=q²+δ`, liefert die bewiesene robuste Ungleichung exakt

`P_K s_K ≥ m s_max [((1+γ)/q)m−q−γ]`

`= m s_max [γ(q−1)+(1+γ)δ/q]`.

Mit dem korrigierten ungekappten Maximum folgt daher

`δ b ≥ (m/J)(s_max/s_K)[γ(q−1)+(1+γ)δ/q]`.

Insbesondere darf man durch Weglassen nichtnegativer Terme die schwächere rechte Seite `(q²/J)γ(q−1)s_max/s_K` nehmen, mit `q²/J=2q²/((q+1)(q+2))`, nicht einfach 2. Die gedruckte konkrete Untergrenze ist mit der angegebenen Begründung nicht bewiesen; wir ersetzen sie durch die direkt folgende exakte Rechnung, ohne zu behaupten, dass sie anderweitig falsch sein muss. Das asymptotische Hindernis bleibt dasselbe: Bei γ=Θ(1), einem Verhältnis s_max/s_K höchstens von Ordnung 1 und b≤δ+1 führt eine solche Paarzählung allein höchstens zur √q-Größenordnung der *garantierten* Schranke (und bei stark konzentrierten Gewichten unter Umständen weniger). Kein unbedingter linearer Schluss. Der Satz „kein LP-artiger Beweis“ ist als Aussage über diese Übertragung zu verstehen, nicht als Unmöglichkeitsbeweis für alle stärkeren LP- oder SDP-Methoden.

### 4.6 Letzte vorgeschlagene Brücke

Die Vermutung `#W≤M+Cqδ` würde bei `M≤(1−c)q²` für C>0 und großes q tatsächlich `δ≥cq²/(Cq−1)>(c/C)q` liefern. Sie bleibt eine Vermutung. Aus §2.2 folgt für vollständig axiale S nur `#W≤M+(q+2)(δ+T)/2`. Der dort behauptete Wert `C=1/2` **exakt** ist dadurch nicht bewiesen. Im reinen gleichmäßigen Profil gilt sogar die genauere Zählung `#W≤M+(q+2)δ/2+T`, mit T≤δ/2, also `C=1/2+3/(2q)` als gültige Wahl für diese Rechnung; bei festem T≤2 und δ→∞ folgt aus §2.2 ebenfalls eine führende Konstante 1/2. Für allgemeine T ohne Verhältnisannahme zu δ ist der T-Term zu behalten. Diese Präzisierungen sind reine Algebra der vorliegenden Schranken, keine neue allgemeine Konzentrationsaussage.

## 5. Reichweite der LP und Abbruch (§1.5–1.6)

Die gedruckte γ-Tabelle ist näherungsweise richtig, wenn L die **nicht abgerundete reelle** LP-Grenze bezeichnet. Die ganzen LP-Obergrenzen aus RESTMENGE (z.B. 15 bei q=5/FC) sind nicht die reellen LP-Werte. Würde man die gedruckte Umkehrformel mit den ganzen Grenzen verwenden, ergäbe sich bei q=5/FC γ=1 statt ≈0,8; das ist keine gültige Bestimmung der optimalen γ-Kennzahl. Der Code rechnet die nichtabgerundeten rationalen Zertifikate `B=1+(q−1)S/d` (d=S−q s_max) aus den abgenommenen Rohdaten nach, und zeigt auch die aus den damaligen numerischen LP-Werten gewonnenen Näherungen. Die Zertifikate liefern sichere *untere* γ-Werte; außer q=9/FC wird die exakte rationale LP-Optimalität hier nicht neu bewiesen.

| q | FC γ-Zertifikat (ca.) | FD (ca.) | random (ca.) |
|---:|---:|---:|---:|
| 5 | 0,83333 | 0,83333 | 0,69444 |
| 7 | 0,53125 | 0,67638 | 0,70988 |
| 8 | 0,38095 | — | 0,57842 |
| 9 | 3 (exakt) | — | 0,55915 |
| 11 | 0,31276 | — | 0,47941 |

In der random-Reihe steigt γ von q=5 auf q=7 leicht; im gerundeten Raster erscheinen beide als 0,7. Die Aussage „fällt in beiden Reihen“ ist daher nur als grober Trend zu lesen. Die Daten sind mit den von Fable genannten heuristischen Größenordnungen verträglich, beweisen aber weder γ→0 noch eine Θ-Fehlmenge, weder für die LP noch für die ganzzahligen Packungsmaxima. Dass der q=9/FC-Fall mit einer additiven Unterkörperkonstruktion zusammenhängt, ist durch den vorhandenen Zeugen belegt; die Bezeichnung „Sonderfall“ ersetzt keinen asymptotischen Beweis. Auch die Streuungsangaben der Hyperebenenheuristik sind keine bewiesenen Aussagen. Ohne weitere Rechnung (nicht verlangt) bleiben sie Skizze/Vermutung. Die LP ist eine richtungsaggregierte Zwei-Punkt-Relaxation; ein behaupteter Ausschluss sämtlicher stärkerer Zwei-Punkt- oder Spektralmethoden ist aus den fünf Körperordnungen nicht ableitbar.

Der Abbruch in §1.6 ist sachlich gerechtfertigt. Allgemein bleibt `q²−M≥2q−3` bewiesen; für die spezielle H-Klasse ist die quadratische Fehlmenge bewiesen. Die gewünschte allgemeine Konstante c>0 ist weder erreicht noch widerlegt. Die lokalen Reparaturen in §4 ändern dieses Urteil nicht.

## 6. Reproduzierbarkeit und Abbruchregel

Alle vier Teilfragen bearbeitet, kein neuer Optimierungslauf außerhalb der ausdrücklich geforderten H-Rechenprobe. Fehler jeweils an der Stelle benannt und lokal repariert oder auf die tatsächlich nachgewiesene Aussage zurückgeführt. Die Gegenbeispiele FB1 und W=V betreffen genau die fehlerhaften Implikationen; kein allgemeiner Beweisversuch für eine neue Restmengenschranke.

Ausgeführte Skripte und Rohdateien sind nachfolgend vollständig angefügt und separat im ZIP enthalten. Der erste Lauf (`check.py`, archiviert als `check_v1.py`) endete nach erfolgreichen vier geometrischen/arithmetischen Hauptkontrollen in einem überflüssigen, falsch strikten Vergleich bei der abschließenden Cap-Kontrolle: dort wurde eine tatsächlich gleiche Größe mit `>` verglichen. Diese Zeile wurde entfernt; die zwei unmittelbar folgenden korrekten Assertions blieben unverändert. Der zweite vollständige Lauf war erfolgreich. Beide Versionen und beide unveränderten Ausgaben sind enthalten; der Traceback verweist erwartungsgemäß auf den damaligen Dateinamen `check.py`. Danach wurden die beiden Zusatzskripte zur globalen Cap-Gegenprobe und zur γ-Arithmetik erfolgreich ausgeführt. Die Rohausgaben sind nicht gekürzt oder bereinigt worden.

Reproduktion im selben Verzeichnis (Python 3, Standardbibliothek):

```bash
# Der erste Befehl erzeugt absichtlich den dokumentierten AssertionError.
python -u check_v1.py > reproduced_v1.txt 2>&1
python -u check.py > reproduced.txt 2>&1
python -u robust_check.py > reproduced_robust.txt 2>&1
python -u gamma_check.py > reproduced_gamma.txt 2>&1
```

Der Dateiname und die Umgebung im reproduzierten Traceback können abweichen; die beigefügten Originalausgaben bleiben bytegenau erhalten.

## 7. Vollstaendige Skripte und unveraenderte Originalausgaben

SHA-256 der beigefuegten Dateien:

- `check_v1.py`: `9ab333e370712bbd9b70da49dc83dee8353facea1faffd56a2bca8ef386d6a40`
- `raw_v1.txt`: `af78a01936998923e54954d686352532ddb60bd3dc422e922b89187407b5c314`
- `check.py`: `40dbe181fc96d26be7c558af6db5c051832c077dd1e83c456ca2d174e111b162`
- `raw.txt`: `d77adc6a2336372e019fda79dca062a6d1cdbed74546daf4bfc07896153c98e9`
- `robust_check.py`: `d1b47c3c6628ffdc2e3c440383e112a4cfd6363ab40a29be583059d7221f3a29`
- `robust_raw.txt`: `855695967b73db576454bc152bbb1aba5da828cd243c1f2f5dc30c6e678dca06`
- `gamma_check.py`: `1d5e9ff2e3e2e0ebcc22cbc6c1641c98f12a2b44e94bd7e99ac775ad9828f2fa`
- `gamma_raw.txt`: `d983eafbede4c7d24a619bf450f5790ab47b359e9d464e619f9cde13b3544a80`

### `check_v1.py`

```python
#!/usr/bin/env python3
from itertools import product, combinations
from collections import Counter
from math import comb
from fractions import Fraction
import sys

# Integer labels in base p, low digit first. Independent finite-field arithmetic.
PARAM={4:(2,2,(1,1)),5:(5,1,()),7:(7,1,()),8:(2,3,(1,1,0)),9:(3,2,(1,0))}
class Field:
    def __init__(self,q):
        self.q=q; self.p,self.d,self.mod=PARAM[q]
        self.A=[[self.addraw(a,b) for b in range(q)] for a in range(q)]
        self.M=[[self.mulraw(a,b) for b in range(q)] for a in range(q)]
        self.neg=[next(b for b in range(q) if self.A[a][b]==0) for a in range(q)]
        self.inv=[0]+[next(b for b in range(1,q) if self.M[a][b]==1) for a in range(1,q)]
        for a,b,c in product(range(q),repeat=3):
            assert self.A[self.A[a][b]][c]==self.A[a][self.A[b][c]]
            assert self.M[self.M[a][b]][c]==self.M[a][self.M[b][c]]
            assert self.M[a][self.A[b][c]]==self.A[self.M[a][b]][self.M[a][c]]
    def dig(self,a):return [(a//self.p**i)%self.p for i in range(self.d)]
    def pack(self,v):return sum((a%self.p)*self.p**i for i,a in enumerate(v))
    def addraw(self,a,b):return self.pack([x+y for x,y in zip(self.dig(a),self.dig(b))])
    def mulraw(self,a,b):
        x,y=self.dig(a),self.dig(b); c=[0]*(2*self.d-1)
        for i,j in product(range(self.d),repeat=2):c[i+j]+=x[i]*y[j]
        for i in range(len(c)-1,self.d-1,-1):
            for j in range(self.d):c[i-self.d+j]-=c[i]*self.mod[j]
        return self.pack(c[:self.d])
    def add(self,a,b):return self.A[a][b]
    def mul(self,a,b):return self.M[a][b]
    def sub(self,a,b):return self.A[a][self.neg[b]]
    def pow(self,a,n):
        r=1
        for _ in range(n):r=self.mul(r,a)
        return r
    def trace(self,a):
        t=0
        for i in range(self.d):t=self.add(t,self.pow(a,self.p**i))
        assert t<self.p
        return t
    def va(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
    def vs(self,a,b):return tuple(self.sub(x,y) for x,y in zip(a,b))
    def sm(self,a,v):return tuple(self.mul(a,x) for x in v)
    def dot(self,a,b):
        z=0
        for x,y in zip(a,b):z=self.add(z,self.mul(x,y))
        return z
    def norm(self,v):return self.sm(self.inv[next(x for x in v if x)],v)
    def span(self,*vs):
        S={tuple(0 for _ in vs[0])}
        for v in vs:S={self.va(x,self.sm(a,v)) for x in S for a in range(self.q)}
        return S
    def projective(self,d):return sorted({self.norm(v) for v in product(range(self.q),repeat=d) if any(v)})
    def fc(self):return [(1,t,self.pow(t,2),self.pow(t,3)) for t in range(self.q)]+[(0,0,0,1),(0,1,0,0)]
    def planes(self,C):
        U=[self.span(a,b) for a,b in combinations(C,2)]
        assert all(len(u)==self.q**2 for u in U) and len({frozenset(u) for u in U})==len(U)
        assert len(self.span(*C))==self.q**4
        return U

def parse(s):return [tuple(map(int,v)) for v in s.split()]
# Directly transcribed from RESTMENGE §1.3, same field labels.
DATA=[(5,'FC',None,'0000 1434 4423 4410 4133 2303 0443 4240 0313'),
(5,'FD','1213 1013 1004 1321 1121 1032 1412','0000 0020 0302 3143 3123 0021 3341 3122 4324'),
(5,'random','1231 0122 1320 1342 1332 1421 1011','0000 0214 1242 1430 1140 0423 3420 2413 1300'),
(9,'FC',None,'0000 1607 8036 4063 7084 3643 6012 7616 0377 0655 6386 5323 6634 4628 2057 2305 3368 8682 3021 8314 5661 2670 4341 1075 7332 5048 1350')]

def phi_check():
    print('PART 1: exact cyclotomic Fourier check')
    for q,name,Cstr,Rstr in DATA:
        f=Field(q); C=f.fc() if Cstr is None else parse(Cstr); R=parse(Rstr); m=len(R); J=comb(q+2,2); a=q*(q+1)//2
        K=set.union(*f.planes(C)); assert len(set(R))==m and all(f.vs(x,y) not in K for x,y in combinations(R,2))
        sums=[[0]*f.p for _ in range(4)]; hist=Counter()
        for u in product(range(q),repeat=4):
            if not any(u):continue
            r=sum(f.dot(u,v)==0 for v in C); hist[r]+=1
            n=Counter(f.trace(f.dot(u,x)) for x in R)
            # coefficients of |sum chi|^2 in Z[z]/(z^p-1)
            c=[sum(n[i]*n[(i-k)%f.p] for i in range(f.p)) for k in range(f.p)]
            for j,w in enumerate((1,r,r*(r-1)//2,(r-1)*(r-2)//2)):
                for k in range(f.p):sums[j][k]+=w*c[k]
        # Reduce mod 1+z+...+z^(p-1), exact for prime p.
        reduced=[[x-v[-1] for x in v[:-1]] for v in sums]
        M0=Fraction(q*(q*q-q+2),q+1)
        rhs=[q**4*m-m*m,(q+2)*(q**3*m-m*m),J*(q*q*m-m*m),a*m*(M0-m)]
        for v,t in zip(reduced,rhs):assert v==[t]+[0]*(f.p-2)
        print(q,name,'m',m,'normal histogram',sorted(hist.items()),'M0',M0)
        print('  raw cyclotomic coefficients',sums)
        print('  reduced',reduced,'RHS',rhs)

def hand9():
    print('PART 2: q=9 hand certificate')
    f=Field(9); q=f.q; C=f.fc(); U=f.planes(C); K=set.union(*U); Q={f.pow(t,2) for t in range(1,q)}
    assert Q=={1,2,3,6}
    B1={(1,f.pow(t,2),f.pow(t,3)) for t in range(q)}|{(0,0,1)}
    B2={(1,u,0) for u in Q}
    for v in B1|B2:
        for y in range(q):assert (v[0],y,v[1],v[2]) in K
    print('Q',sorted(Q),'B1',sorted(B1),'B2',sorted(B2),'overlap',sorted(B1&B2))
    stats=Counter()
    for u,y in product(sorted(Q),range(q)):
        p=(1,y,u,0); den=f.sub(f.pow(y,2),u)
        if den==0:
            assert p==f.vs(C[y],f.sm(f.pow(y,3),C[q])); stats['B2 infinity']+=1
        else:
            e1=f.mul(f.mul(u,y),f.inv[den]); e2=f.mul(f.pow(u,2),f.inv[den]); roots=[s for s in range(q) if f.add(f.sub(f.pow(s,2),f.mul(e1,s)),e2)==0]
            disc=f.sub(f.pow(e1,2),f.mul(1,e2)); assert disc==f.mul(f.pow(u,3),f.inv[f.pow(den,2)]) and disc in Q
            assert len(roots)==2 and p in f.span(C[roots[0]],C[roots[1]]);stats['B2 finite']+=1
    S=[('n', (0,0,0,1))]+[('a',(1,0,c,0)) for c in sorted(Q)]+[('b',(1,0,f.pow(s,2),f.pow(s,3))) for s in range(1,q)]
    assert len({v for _,v in S})==13
    P3=f.projective(3); hit=Counter(); points=set()
    for (typ,a),(typ2,b) in combinations(S,2):
        a3=(a[0],a[2],a[3]);b3=(b[0],b[2],b[3]); vs=[v for v in P3 if f.dot(a3,v)==f.dot(b3,v)==0]; assert len(vs)==1
        v=vs[0];points.add(v); assert v in B1|B2
        hit[(typ+typ2,'B1' if v in B1 else 'B2')]+=1
    allowed=[v for v in f.projective(4) if v not in K]; load=Counter(sum(f.dot(h,v)==0 for _,h in S) for v in allowed)
    assert max(load)==1
    g=4; Z={z for z in range(q) if f.add(f.add(f.pow(z,3),f.pow(z,2)),1)==0}; assert Z=={f.pow(g,k) for k in (0,7,5)}
    quot={f.mul(z,f.inv[w]) for z,w in product(Z,repeat=2) if z!=w}; assert quot==set(range(1,q))-{1,2}
    ratios={z:f.mul(f.neg[f.add(1,f.pow(z,2))],f.inv[f.pow(z,3)]) for z in range(1,q) if f.pow(z,2)!=2};assert set(ratios.values())=={1,2}
    print('B2 checks',dict(stats),'ratios',ratios,'Z',sorted(Z),'quotients',sorted(quot))
    print('78 pairs',sorted(hit.items()),'distinct intersections',len(points),'allowed load',sorted(load.items()),'bound',1+Fraction(8*13,13-9))

def H_check():
    print('PART 3: even conic plus point')
    for q in (4,8):
        f=Field(q); C=[(1,t,f.pow(t,2),0) for t in range(q)]+[(0,0,1,0),(0,0,0,1)];U=f.planes(C);K=set.union(*U); N=(0,1,0,0)
        H0={v for v in product(range(q),repeat=4) if v[3]==0}; assert H0-K==f.span(N)-{(0,0,0,0)}
        # Search only for a witness attaining the proved upper bound. Each layer
        # uses a half-field coset {y:Tr(y)=b}; compatibility of (x,z,b)
        # is b+b'+Tr((x+x')(z+z'))=1. This is equivalent to avoiding the
        # unique forbidden difference y=sqrt((x+x')(z+z')) for s!=s'.
        V=list(product(range(q),range(q),range(2))); first=(0,0,0)
        def ok(a,b):
            x,z,t=a;xx,zz,tt=b
            return (t^tt^f.trace(f.mul(f.add(x,xx),f.add(z,zz))))==1
        def dfs(S,P):
            if len(S)==q:return S
            while len(S)+len(P)>=q:
                v=P.pop(0);r=dfs(S+[v],[w for w in P if ok(v,w)])
                if r is not None:return r
            return None
        layers=dfs([first],[v for v in V if ok(first,v)])
        assert layers is not None
        R=[(x,y,z,s) for s,(x,z,b) in enumerate(layers) for y in range(q) if f.trace(y)==b]
        assert len(R)==q*q//2 and len(set(R))==len(R)
        assert all(f.vs(x,y) not in K for x,y in combinations(R,2))
        print(q,'C',C,'N',N,'K',len(K),'layers (x,z,trace y)',layers)
        print('  R',R,'verified exact M',len(R),'by upper bound H')

def imaginary_check():
    print('PART 4: imaginary secants FC')
    for q in (5,7):
        f=Field(q);C=f.fc();U=f.planes(C);K=set.union(*U);hist=Counter();witness=None
        # E for roots of z^2 - e z + p, irreducible over F_q.
        for e,p in product(range(q),repeat=2):
            if any(f.add(f.sub(f.pow(t,2),f.mul(e,t)),p)==0 for t in range(q)):continue
            a=(1,0,f.neg[p],f.neg[f.mul(e,p)]);b=(0,1,e,f.sub(f.pow(e,2),p));E=f.span(a,b)
            nontr=[(ij,len(E&u)) for ij,u in zip(combinations(range(q+2),2),U) if len(E&u)>1]
            assert len(E)==q*q and len(nontr)==1 and nontr[0][0][1]==q+1 and nontr[0][1]==q and len(E&K)==q
            normals=[u for u in f.projective(4) if f.dot(u,a)==f.dot(u,b)==0]
            assert len(normals)==q+1 and all(sum(f.dot(u,c)==0 for c in C[:-1])==1 for u in normals)
            # Directly verify heavy orientation count for every point of E.
            for x in E:
                hs=[sum(f.vs(x,y) in u for y in E) for u in U]; assert hs.count(q)==1 and hs.count(1)==len(U)-1
            hist[nontr[0][0][0]]+=1
            if witness is None:witness=(e,p,a,b,nontr,sorted(E&K),sorted(E))
        assert sum(hist.values())==q*(q-1)//2
        print(q,'number of imaginary lines',sum(hist.values()),'unique meeting extra secant histogram',sorted(hist.items()))
        print('  witness (e,p,basis a,b,nontrivial intersections,E∩K,E)',witness)
        print('  verified M1 >=',q*q,'; E not covering: image size',q,'in its one heavy orientation')

def constants():
    print('PART 4: arithmetic checks')
    for q,Ls in [(5,[15,15,16]),(7,[34,32,31]),(8,[48,43]),(9,[27,55]),(11,[94,85])]:
        J=comb(q+2,2);M0=Fraction(q*(q*q-q+2),q+1)
        print(q,'M0',M0,'gamma_RF',Fraction(q*q-M0,M0-q),'gamma from integer bounds',[(L,Fraction(q*q-L,L-q)) for L in Ls])
        for T in (1,2):
            M=9 if q==5 else 27 if q==9 else Ls[0]
            print('  T',T,'profile delta bound',Fraction(2*(q*q-M-T),q),'axial general',Fraction(2*(q*q-M)-(q+2)*T,q))
        # W=V: cap m*=q cannot bound ordered pairs via J*m*delta.
        delta=q**4-q*q; mmax=q*q; P=q**4*(q*q-1)
        assert P>q*q*q*delta/q # just compare one orientation below exactly
        assert P==mmax*delta and P>q*delta
        print('  W=V one-orientation ordered pairs',P,'capped q*delta',q*delta)

if __name__=='__main__':
    print('Python',sys.version)
    phi_check();hand9();H_check();imaginary_check();constants();print('ALL CHECKS PASSED')
```

### `raw_v1.txt`

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
PART 1: exact cyclotomic Fourier check
5 FC m 9 normal histogram [(0, 128), (1, 248), (2, 132), (3, 108), (4, 8)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
5 FD m 9 normal histogram [(0, 136), (1, 216), (2, 180), (3, 76), (4, 16)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
5 random m 9 normal histogram [(0, 136), (1, 216), (2, 180), (3, 76), (4, 16)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
9 FC m 27 normal histogram [(0, 1728), (1, 2784), (2, 1016), (3, 936), (4, 96)] M0 333/5
  raw cyclotomic coefficients [[1711692, 1535274, 1535274], [2084940, 1876446, 1876446], [1122660, 1042470, 1042470], [749412, 701298, 701298]]
  reduced [[176418, 0], [208494, 0], [80190, 0], [48114, 0]] RHS [176418, 208494, 80190, Fraction(48114, 1)]
PART 2: q=9 hand certificate
Q [1, 2, 3, 6] B1 [(0, 0, 1), (1, 0, 0), (1, 1, 1), (1, 1, 2), (1, 2, 3), (1, 2, 6), (1, 3, 4), (1, 3, 8), (1, 6, 5), (1, 6, 7)] B2 [(1, 1, 0), (1, 2, 0), (1, 3, 0), (1, 6, 0)] overlap []
B2 checks {'B2 finite': 28, 'B2 infinity': 8} ratios {1: 1, 2: 2, 4: 2, 5: 1, 7: 2, 8: 1} Z [1, 5, 8] quotients [3, 4, 5, 6, 7, 8]
78 pairs [(('aa', 'B1'), 6), (('ab', 'B1'), 24), (('ab', 'B2'), 8), (('bb', 'B1'), 24), (('bb', 'B2'), 4), (('na', 'B2'), 4), (('nb', 'B2'), 8)] distinct intersections 13 allowed load [(1, 405)] bound 27
PART 3: even conic plus point
4 C [(1, 0, 0, 0), (1, 1, 1, 0), (1, 2, 3, 0), (1, 3, 2, 0), (0, 0, 1, 0), (0, 0, 0, 1)] N (0, 1, 0, 0) K 109 layers (x,z,trace y) [(0, 0, 0), (0, 1, 1), (2, 0, 1), (2, 1, 0)]
  R [(0, 0, 0, 0), (0, 1, 0, 0), (0, 2, 1, 1), (0, 3, 1, 1), (2, 2, 0, 2), (2, 3, 0, 2), (2, 0, 1, 3), (2, 1, 1, 3)] verified exact M 8 by upper bound H
8 C [(1, 0, 0, 0), (1, 1, 1, 0), (1, 2, 4, 0), (1, 3, 5, 0), (1, 4, 6, 0), (1, 5, 7, 0), (1, 6, 2, 0), (1, 7, 3, 0), (0, 0, 1, 0), (0, 0, 0, 1)] N (0, 1, 0, 0) K 953 layers (x,z,trace y) [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 3, 0), (5, 1, 0), (5, 7, 1), (7, 3, 1), (7, 7, 0)]
  R [(0, 0, 0, 0), (0, 2, 0, 0), (0, 4, 0, 0), (0, 6, 0, 0), (0, 1, 1, 1), (0, 3, 1, 1), (0, 5, 1, 1), (0, 7, 1, 1), (1, 1, 0, 2), (1, 3, 0, 2), (1, 5, 0, 2), (1, 7, 0, 2), (1, 0, 3, 3), (1, 2, 3, 3), (1, 4, 3, 3), (1, 6, 3, 3), (5, 0, 1, 4), (5, 2, 1, 4), (5, 4, 1, 4), (5, 6, 1, 4), (5, 1, 7, 5), (5, 3, 7, 5), (5, 5, 7, 5), (5, 7, 7, 5), (7, 1, 3, 6), (7, 3, 3, 6), (7, 5, 3, 6), (7, 7, 3, 6), (7, 0, 7, 7), (7, 2, 7, 7), (7, 4, 7, 7), (7, 6, 7, 7)] verified exact M 32 by upper bound H
PART 4: imaginary secants FC
5 number of imaginary lines 10 unique meeting extra secant histogram [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2)]
  witness (e,p,basis a,b,nontrivial intersections,E∩K,E) (0, 2, (1, 0, 3, 0), (0, 1, 0, 3), [((5, 6), 5)], [(0, 0, 0, 0), (0, 1, 0, 3), (0, 2, 0, 1), (0, 3, 0, 4), (0, 4, 0, 2)], [(0, 0, 0, 0), (0, 1, 0, 3), (0, 2, 0, 1), (0, 3, 0, 4), (0, 4, 0, 2), (1, 0, 3, 0), (1, 1, 3, 3), (1, 2, 3, 1), (1, 3, 3, 4), (1, 4, 3, 2), (2, 0, 1, 0), (2, 1, 1, 3), (2, 2, 1, 1), (2, 3, 1, 4), (2, 4, 1, 2), (3, 0, 4, 0), (3, 1, 4, 3), (3, 2, 4, 1), (3, 3, 4, 4), (3, 4, 4, 2), (4, 0, 2, 0), (4, 1, 2, 3), (4, 2, 2, 1), (4, 3, 2, 4), (4, 4, 2, 2)])
  verified M1 >= 25 ; E not covering: image size 5 in its one heavy orientation
7 number of imaginary lines 21 unique meeting extra secant histogram [(1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)]
  witness (e,p,basis a,b,nontrivial intersections,E∩K,E) (0, 1, (1, 0, 6, 0), (0, 1, 0, 6), [((7, 8), 7)], [(0, 0, 0, 0), (0, 1, 0, 6), (0, 2, 0, 5), (0, 3, 0, 4), (0, 4, 0, 3), (0, 5, 0, 2), (0, 6, 0, 1)], [(0, 0, 0, 0), (0, 1, 0, 6), (0, 2, 0, 5), (0, 3, 0, 4), (0, 4, 0, 3), (0, 5, 0, 2), (0, 6, 0, 1), (1, 0, 6, 0), (1, 1, 6, 6), (1, 2, 6, 5), (1, 3, 6, 4), (1, 4, 6, 3), (1, 5, 6, 2), (1, 6, 6, 1), (2, 0, 5, 0), (2, 1, 5, 6), (2, 2, 5, 5), (2, 3, 5, 4), (2, 4, 5, 3), (2, 5, 5, 2), (2, 6, 5, 1), (3, 0, 4, 0), (3, 1, 4, 6), (3, 2, 4, 5), (3, 3, 4, 4), (3, 4, 4, 3), (3, 5, 4, 2), (3, 6, 4, 1), (4, 0, 3, 0), (4, 1, 3, 6), (4, 2, 3, 5), (4, 3, 3, 4), (4, 4, 3, 3), (4, 5, 3, 2), (4, 6, 3, 1), (5, 0, 2, 0), (5, 1, 2, 6), (5, 2, 2, 5), (5, 3, 2, 4), (5, 4, 2, 3), (5, 5, 2, 2), (5, 6, 2, 1), (6, 0, 1, 0), (6, 1, 1, 6), (6, 2, 1, 5), (6, 3, 1, 4), (6, 4, 1, 3), (6, 5, 1, 2), (6, 6, 1, 1)])
  verified M1 >= 49 ; E not covering: image size 7 in its one heavy orientation
PART 4: arithmetic checks
5 M0 55/3 gamma_RF 1/2 gamma from integer bounds [(15, Fraction(1, 1)), (15, Fraction(1, 1)), (16, Fraction(9, 11))]
  T 1 profile delta bound 6 axial general 5
  T 2 profile delta bound 28/5 axial general 18/5
Traceback (most recent call last):
  File "/mnt/data/restschranke/check.py", line 190, in <module>
    phi_check();hand9();H_check();imaginary_check();constants();print('ALL CHECKS PASSED')
                                                    ~~~~~~~~~^^
  File "/mnt/data/restschranke/check.py", line 184, in constants
    assert P>q*q*q*delta/q # just compare one orientation below exactly
           ^^^^^^^^^^^^^^^
AssertionError
```

### `check.py`

```python
#!/usr/bin/env python3
from itertools import product, combinations
from collections import Counter
from math import comb
from fractions import Fraction
import sys

# Integer labels in base p, low digit first. Independent finite-field arithmetic.
PARAM={4:(2,2,(1,1)),5:(5,1,()),7:(7,1,()),8:(2,3,(1,1,0)),9:(3,2,(1,0))}
class Field:
    def __init__(self,q):
        self.q=q; self.p,self.d,self.mod=PARAM[q]
        self.A=[[self.addraw(a,b) for b in range(q)] for a in range(q)]
        self.M=[[self.mulraw(a,b) for b in range(q)] for a in range(q)]
        self.neg=[next(b for b in range(q) if self.A[a][b]==0) for a in range(q)]
        self.inv=[0]+[next(b for b in range(1,q) if self.M[a][b]==1) for a in range(1,q)]
        for a,b,c in product(range(q),repeat=3):
            assert self.A[self.A[a][b]][c]==self.A[a][self.A[b][c]]
            assert self.M[self.M[a][b]][c]==self.M[a][self.M[b][c]]
            assert self.M[a][self.A[b][c]]==self.A[self.M[a][b]][self.M[a][c]]
    def dig(self,a):return [(a//self.p**i)%self.p for i in range(self.d)]
    def pack(self,v):return sum((a%self.p)*self.p**i for i,a in enumerate(v))
    def addraw(self,a,b):return self.pack([x+y for x,y in zip(self.dig(a),self.dig(b))])
    def mulraw(self,a,b):
        x,y=self.dig(a),self.dig(b); c=[0]*(2*self.d-1)
        for i,j in product(range(self.d),repeat=2):c[i+j]+=x[i]*y[j]
        for i in range(len(c)-1,self.d-1,-1):
            for j in range(self.d):c[i-self.d+j]-=c[i]*self.mod[j]
        return self.pack(c[:self.d])
    def add(self,a,b):return self.A[a][b]
    def mul(self,a,b):return self.M[a][b]
    def sub(self,a,b):return self.A[a][self.neg[b]]
    def pow(self,a,n):
        r=1
        for _ in range(n):r=self.mul(r,a)
        return r
    def trace(self,a):
        t=0
        for i in range(self.d):t=self.add(t,self.pow(a,self.p**i))
        assert t<self.p
        return t
    def va(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
    def vs(self,a,b):return tuple(self.sub(x,y) for x,y in zip(a,b))
    def sm(self,a,v):return tuple(self.mul(a,x) for x in v)
    def dot(self,a,b):
        z=0
        for x,y in zip(a,b):z=self.add(z,self.mul(x,y))
        return z
    def norm(self,v):return self.sm(self.inv[next(x for x in v if x)],v)
    def span(self,*vs):
        S={tuple(0 for _ in vs[0])}
        for v in vs:S={self.va(x,self.sm(a,v)) for x in S for a in range(self.q)}
        return S
    def projective(self,d):return sorted({self.norm(v) for v in product(range(self.q),repeat=d) if any(v)})
    def fc(self):return [(1,t,self.pow(t,2),self.pow(t,3)) for t in range(self.q)]+[(0,0,0,1),(0,1,0,0)]
    def planes(self,C):
        U=[self.span(a,b) for a,b in combinations(C,2)]
        assert all(len(u)==self.q**2 for u in U) and len({frozenset(u) for u in U})==len(U)
        assert len(self.span(*C))==self.q**4
        return U

def parse(s):return [tuple(map(int,v)) for v in s.split()]
# Directly transcribed from RESTMENGE §1.3, same field labels.
DATA=[(5,'FC',None,'0000 1434 4423 4410 4133 2303 0443 4240 0313'),
(5,'FD','1213 1013 1004 1321 1121 1032 1412','0000 0020 0302 3143 3123 0021 3341 3122 4324'),
(5,'random','1231 0122 1320 1342 1332 1421 1011','0000 0214 1242 1430 1140 0423 3420 2413 1300'),
(9,'FC',None,'0000 1607 8036 4063 7084 3643 6012 7616 0377 0655 6386 5323 6634 4628 2057 2305 3368 8682 3021 8314 5661 2670 4341 1075 7332 5048 1350')]

def phi_check():
    print('PART 1: exact cyclotomic Fourier check')
    for q,name,Cstr,Rstr in DATA:
        f=Field(q); C=f.fc() if Cstr is None else parse(Cstr); R=parse(Rstr); m=len(R); J=comb(q+2,2); a=q*(q+1)//2
        K=set.union(*f.planes(C)); assert len(set(R))==m and all(f.vs(x,y) not in K for x,y in combinations(R,2))
        sums=[[0]*f.p for _ in range(4)]; hist=Counter()
        for u in product(range(q),repeat=4):
            if not any(u):continue
            r=sum(f.dot(u,v)==0 for v in C); hist[r]+=1
            n=Counter(f.trace(f.dot(u,x)) for x in R)
            # coefficients of |sum chi|^2 in Z[z]/(z^p-1)
            c=[sum(n[i]*n[(i-k)%f.p] for i in range(f.p)) for k in range(f.p)]
            for j,w in enumerate((1,r,r*(r-1)//2,(r-1)*(r-2)//2)):
                for k in range(f.p):sums[j][k]+=w*c[k]
        # Reduce mod 1+z+...+z^(p-1), exact for prime p.
        reduced=[[x-v[-1] for x in v[:-1]] for v in sums]
        M0=Fraction(q*(q*q-q+2),q+1)
        rhs=[q**4*m-m*m,(q+2)*(q**3*m-m*m),J*(q*q*m-m*m),a*m*(M0-m)]
        for v,t in zip(reduced,rhs):assert v==[t]+[0]*(f.p-2)
        print(q,name,'m',m,'normal histogram',sorted(hist.items()),'M0',M0)
        print('  raw cyclotomic coefficients',sums)
        print('  reduced',reduced,'RHS',rhs)

def hand9():
    print('PART 2: q=9 hand certificate')
    f=Field(9); q=f.q; C=f.fc(); U=f.planes(C); K=set.union(*U); Q={f.pow(t,2) for t in range(1,q)}
    assert Q=={1,2,3,6}
    B1={(1,f.pow(t,2),f.pow(t,3)) for t in range(q)}|{(0,0,1)}
    B2={(1,u,0) for u in Q}
    for v in B1|B2:
        for y in range(q):assert (v[0],y,v[1],v[2]) in K
    print('Q',sorted(Q),'B1',sorted(B1),'B2',sorted(B2),'overlap',sorted(B1&B2))
    stats=Counter()
    for u,y in product(sorted(Q),range(q)):
        p=(1,y,u,0); den=f.sub(f.pow(y,2),u)
        if den==0:
            assert p==f.vs(C[y],f.sm(f.pow(y,3),C[q])); stats['B2 infinity']+=1
        else:
            e1=f.mul(f.mul(u,y),f.inv[den]); e2=f.mul(f.pow(u,2),f.inv[den]); roots=[s for s in range(q) if f.add(f.sub(f.pow(s,2),f.mul(e1,s)),e2)==0]
            disc=f.sub(f.pow(e1,2),f.mul(1,e2)); assert disc==f.mul(f.pow(u,3),f.inv[f.pow(den,2)]) and disc in Q
            assert len(roots)==2 and p in f.span(C[roots[0]],C[roots[1]]);stats['B2 finite']+=1
    S=[('n', (0,0,0,1))]+[('a',(1,0,c,0)) for c in sorted(Q)]+[('b',(1,0,f.pow(s,2),f.pow(s,3))) for s in range(1,q)]
    assert len({v for _,v in S})==13
    P3=f.projective(3); hit=Counter(); points=set()
    for (typ,a),(typ2,b) in combinations(S,2):
        a3=(a[0],a[2],a[3]);b3=(b[0],b[2],b[3]); vs=[v for v in P3 if f.dot(a3,v)==f.dot(b3,v)==0]; assert len(vs)==1
        v=vs[0];points.add(v); assert v in B1|B2
        hit[(typ+typ2,'B1' if v in B1 else 'B2')]+=1
    allowed=[v for v in f.projective(4) if v not in K]; load=Counter(sum(f.dot(h,v)==0 for _,h in S) for v in allowed)
    assert max(load)==1
    g=4; Z={z for z in range(q) if f.add(f.add(f.pow(z,3),f.pow(z,2)),1)==0}; assert Z=={f.pow(g,k) for k in (0,7,5)}
    quot={f.mul(z,f.inv[w]) for z,w in product(Z,repeat=2) if z!=w}; assert quot==set(range(1,q))-{1,2}
    ratios={z:f.mul(f.neg[f.add(1,f.pow(z,2))],f.inv[f.pow(z,3)]) for z in range(1,q) if f.pow(z,2)!=2};assert set(ratios.values())=={1,2}
    print('B2 checks',dict(stats),'ratios',ratios,'Z',sorted(Z),'quotients',sorted(quot))
    print('78 pairs',sorted(hit.items()),'distinct intersections',len(points),'allowed load',sorted(load.items()),'bound',1+Fraction(8*13,13-9))

def H_check():
    print('PART 3: even conic plus point')
    for q in (4,8):
        f=Field(q); C=[(1,t,f.pow(t,2),0) for t in range(q)]+[(0,0,1,0),(0,0,0,1)];U=f.planes(C);K=set.union(*U); N=(0,1,0,0)
        H0={v for v in product(range(q),repeat=4) if v[3]==0}; assert H0-K==f.span(N)-{(0,0,0,0)}
        # Search only for a witness attaining the proved upper bound. Each layer
        # uses a half-field coset {y:Tr(y)=b}; compatibility of (x,z,b)
        # is b+b'+Tr((x+x')(z+z'))=1. This is equivalent to avoiding the
        # unique forbidden difference y=sqrt((x+x')(z+z')) for s!=s'.
        V=list(product(range(q),range(q),range(2))); first=(0,0,0)
        def ok(a,b):
            x,z,t=a;xx,zz,tt=b
            return (t^tt^f.trace(f.mul(f.add(x,xx),f.add(z,zz))))==1
        def dfs(S,P):
            if len(S)==q:return S
            while len(S)+len(P)>=q:
                v=P.pop(0);r=dfs(S+[v],[w for w in P if ok(v,w)])
                if r is not None:return r
            return None
        layers=dfs([first],[v for v in V if ok(first,v)])
        assert layers is not None
        R=[(x,y,z,s) for s,(x,z,b) in enumerate(layers) for y in range(q) if f.trace(y)==b]
        assert len(R)==q*q//2 and len(set(R))==len(R)
        assert all(f.vs(x,y) not in K for x,y in combinations(R,2))
        print(q,'C',C,'N',N,'K',len(K),'layers (x,z,trace y)',layers)
        print('  R',R,'verified exact M',len(R),'by upper bound H')

def imaginary_check():
    print('PART 4: imaginary secants FC')
    for q in (5,7):
        f=Field(q);C=f.fc();U=f.planes(C);K=set.union(*U);hist=Counter();witness=None
        # E for roots of z^2 - e z + p, irreducible over F_q.
        for e,p in product(range(q),repeat=2):
            if any(f.add(f.sub(f.pow(t,2),f.mul(e,t)),p)==0 for t in range(q)):continue
            a=(1,0,f.neg[p],f.neg[f.mul(e,p)]);b=(0,1,e,f.sub(f.pow(e,2),p));E=f.span(a,b)
            nontr=[(ij,len(E&u)) for ij,u in zip(combinations(range(q+2),2),U) if len(E&u)>1]
            assert len(E)==q*q and len(nontr)==1 and nontr[0][0][1]==q+1 and nontr[0][1]==q and len(E&K)==q
            normals=[u for u in f.projective(4) if f.dot(u,a)==f.dot(u,b)==0]
            assert len(normals)==q+1 and all(sum(f.dot(u,c)==0 for c in C[:-1])==1 for u in normals)
            # Directly verify heavy orientation count for every point of E.
            for x in E:
                hs=[sum(f.vs(x,y) in u for y in E) for u in U]; assert hs.count(q)==1 and hs.count(1)==len(U)-1
            hist[nontr[0][0][0]]+=1
            if witness is None:witness=(e,p,a,b,nontr,sorted(E&K),sorted(E))
        assert sum(hist.values())==q*(q-1)//2
        print(q,'number of imaginary lines',sum(hist.values()),'unique meeting extra secant histogram',sorted(hist.items()))
        print('  witness (e,p,basis a,b,nontrivial intersections,E∩K,E)',witness)
        print('  verified M1 >=',q*q,'; E not covering: image size',q,'in its one heavy orientation')

def constants():
    print('PART 4: arithmetic checks')
    for q,Ls in [(5,[15,15,16]),(7,[34,32,31]),(8,[48,43]),(9,[27,55]),(11,[94,85])]:
        J=comb(q+2,2);M0=Fraction(q*(q*q-q+2),q+1)
        print(q,'M0',M0,'gamma_RF',Fraction(q*q-M0,M0-q),'gamma from integer bounds',[(L,Fraction(q*q-L,L-q)) for L in Ls])
        for T in (1,2):
            M=9 if q==5 else 27 if q==9 else Ls[0]
            print('  T',T,'profile delta bound',Fraction(2*(q*q-M-T),q),'axial general',Fraction(2*(q*q-M)-(q+2)*T,q))
        # W=V: cap m*=q cannot bound ordered pairs via J*m*delta.
        delta=q**4-q*q; mmax=q*q; P=q**4*(q*q-1)
        assert P==mmax*delta and P>q*delta
        print('  W=V one-orientation ordered pairs',P,'capped q*delta',q*delta)

if __name__=='__main__':
    print('Python',sys.version)
    phi_check();hand9();H_check();imaginary_check();constants();print('ALL CHECKS PASSED')
```

### `raw.txt`

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
PART 1: exact cyclotomic Fourier check
5 FC m 9 normal histogram [(0, 128), (1, 248), (2, 132), (3, 108), (4, 8)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
5 FD m 9 normal histogram [(0, 136), (1, 216), (2, 180), (3, 76), (4, 16)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
5 random m 9 normal histogram [(0, 136), (1, 216), (2, 180), (3, 76), (4, 16)] M0 55/3
  raw cyclotomic coefficients [[14544, 9000, 9000, 9000, 9000], [19908, 12600, 12600, 12600, 12600], [10584, 7560, 7560, 7560, 7560], [5220, 3960, 3960, 3960, 3960]]
  reduced [[5544, 0, 0, 0], [7308, 0, 0, 0], [3024, 0, 0, 0], [1260, 0, 0, 0]] RHS [5544, 7308, 3024, Fraction(1260, 1)]
9 FC m 27 normal histogram [(0, 1728), (1, 2784), (2, 1016), (3, 936), (4, 96)] M0 333/5
  raw cyclotomic coefficients [[1711692, 1535274, 1535274], [2084940, 1876446, 1876446], [1122660, 1042470, 1042470], [749412, 701298, 701298]]
  reduced [[176418, 0], [208494, 0], [80190, 0], [48114, 0]] RHS [176418, 208494, 80190, Fraction(48114, 1)]
PART 2: q=9 hand certificate
Q [1, 2, 3, 6] B1 [(0, 0, 1), (1, 0, 0), (1, 1, 1), (1, 1, 2), (1, 2, 3), (1, 2, 6), (1, 3, 4), (1, 3, 8), (1, 6, 5), (1, 6, 7)] B2 [(1, 1, 0), (1, 2, 0), (1, 3, 0), (1, 6, 0)] overlap []
B2 checks {'B2 finite': 28, 'B2 infinity': 8} ratios {1: 1, 2: 2, 4: 2, 5: 1, 7: 2, 8: 1} Z [1, 5, 8] quotients [3, 4, 5, 6, 7, 8]
78 pairs [(('aa', 'B1'), 6), (('ab', 'B1'), 24), (('ab', 'B2'), 8), (('bb', 'B1'), 24), (('bb', 'B2'), 4), (('na', 'B2'), 4), (('nb', 'B2'), 8)] distinct intersections 13 allowed load [(1, 405)] bound 27
PART 3: even conic plus point
4 C [(1, 0, 0, 0), (1, 1, 1, 0), (1, 2, 3, 0), (1, 3, 2, 0), (0, 0, 1, 0), (0, 0, 0, 1)] N (0, 1, 0, 0) K 109 layers (x,z,trace y) [(0, 0, 0), (0, 1, 1), (2, 0, 1), (2, 1, 0)]
  R [(0, 0, 0, 0), (0, 1, 0, 0), (0, 2, 1, 1), (0, 3, 1, 1), (2, 2, 0, 2), (2, 3, 0, 2), (2, 0, 1, 3), (2, 1, 1, 3)] verified exact M 8 by upper bound H
8 C [(1, 0, 0, 0), (1, 1, 1, 0), (1, 2, 4, 0), (1, 3, 5, 0), (1, 4, 6, 0), (1, 5, 7, 0), (1, 6, 2, 0), (1, 7, 3, 0), (0, 0, 1, 0), (0, 0, 0, 1)] N (0, 1, 0, 0) K 953 layers (x,z,trace y) [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 3, 0), (5, 1, 0), (5, 7, 1), (7, 3, 1), (7, 7, 0)]
  R [(0, 0, 0, 0), (0, 2, 0, 0), (0, 4, 0, 0), (0, 6, 0, 0), (0, 1, 1, 1), (0, 3, 1, 1), (0, 5, 1, 1), (0, 7, 1, 1), (1, 1, 0, 2), (1, 3, 0, 2), (1, 5, 0, 2), (1, 7, 0, 2), (1, 0, 3, 3), (1, 2, 3, 3), (1, 4, 3, 3), (1, 6, 3, 3), (5, 0, 1, 4), (5, 2, 1, 4), (5, 4, 1, 4), (5, 6, 1, 4), (5, 1, 7, 5), (5, 3, 7, 5), (5, 5, 7, 5), (5, 7, 7, 5), (7, 1, 3, 6), (7, 3, 3, 6), (7, 5, 3, 6), (7, 7, 3, 6), (7, 0, 7, 7), (7, 2, 7, 7), (7, 4, 7, 7), (7, 6, 7, 7)] verified exact M 32 by upper bound H
PART 4: imaginary secants FC
5 number of imaginary lines 10 unique meeting extra secant histogram [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2)]
  witness (e,p,basis a,b,nontrivial intersections,E∩K,E) (0, 2, (1, 0, 3, 0), (0, 1, 0, 3), [((5, 6), 5)], [(0, 0, 0, 0), (0, 1, 0, 3), (0, 2, 0, 1), (0, 3, 0, 4), (0, 4, 0, 2)], [(0, 0, 0, 0), (0, 1, 0, 3), (0, 2, 0, 1), (0, 3, 0, 4), (0, 4, 0, 2), (1, 0, 3, 0), (1, 1, 3, 3), (1, 2, 3, 1), (1, 3, 3, 4), (1, 4, 3, 2), (2, 0, 1, 0), (2, 1, 1, 3), (2, 2, 1, 1), (2, 3, 1, 4), (2, 4, 1, 2), (3, 0, 4, 0), (3, 1, 4, 3), (3, 2, 4, 1), (3, 3, 4, 4), (3, 4, 4, 2), (4, 0, 2, 0), (4, 1, 2, 3), (4, 2, 2, 1), (4, 3, 2, 4), (4, 4, 2, 2)])
  verified M1 >= 25 ; E not covering: image size 5 in its one heavy orientation
7 number of imaginary lines 21 unique meeting extra secant histogram [(1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)]
  witness (e,p,basis a,b,nontrivial intersections,E∩K,E) (0, 1, (1, 0, 6, 0), (0, 1, 0, 6), [((7, 8), 7)], [(0, 0, 0, 0), (0, 1, 0, 6), (0, 2, 0, 5), (0, 3, 0, 4), (0, 4, 0, 3), (0, 5, 0, 2), (0, 6, 0, 1)], [(0, 0, 0, 0), (0, 1, 0, 6), (0, 2, 0, 5), (0, 3, 0, 4), (0, 4, 0, 3), (0, 5, 0, 2), (0, 6, 0, 1), (1, 0, 6, 0), (1, 1, 6, 6), (1, 2, 6, 5), (1, 3, 6, 4), (1, 4, 6, 3), (1, 5, 6, 2), (1, 6, 6, 1), (2, 0, 5, 0), (2, 1, 5, 6), (2, 2, 5, 5), (2, 3, 5, 4), (2, 4, 5, 3), (2, 5, 5, 2), (2, 6, 5, 1), (3, 0, 4, 0), (3, 1, 4, 6), (3, 2, 4, 5), (3, 3, 4, 4), (3, 4, 4, 3), (3, 5, 4, 2), (3, 6, 4, 1), (4, 0, 3, 0), (4, 1, 3, 6), (4, 2, 3, 5), (4, 3, 3, 4), (4, 4, 3, 3), (4, 5, 3, 2), (4, 6, 3, 1), (5, 0, 2, 0), (5, 1, 2, 6), (5, 2, 2, 5), (5, 3, 2, 4), (5, 4, 2, 3), (5, 5, 2, 2), (5, 6, 2, 1), (6, 0, 1, 0), (6, 1, 1, 6), (6, 2, 1, 5), (6, 3, 1, 4), (6, 4, 1, 3), (6, 5, 1, 2), (6, 6, 1, 1)])
  verified M1 >= 49 ; E not covering: image size 7 in its one heavy orientation
PART 4: arithmetic checks
5 M0 55/3 gamma_RF 1/2 gamma from integer bounds [(15, Fraction(1, 1)), (15, Fraction(1, 1)), (16, Fraction(9, 11))]
  T 1 profile delta bound 6 axial general 5
  T 2 profile delta bound 28/5 axial general 18/5
  W=V one-orientation ordered pairs 15000 capped q*delta 3000
7 M0 77/2 gamma_RF 1/3 gamma from integer bounds [(34, Fraction(5, 9)), (32, Fraction(17, 25)), (31, Fraction(3, 4))]
  T 1 profile delta bound 4 axial general 3
  T 2 profile delta bound 26/7 axial general 12/7
  W=V one-orientation ordered pairs 115248 capped q*delta 16464
8 M0 464/9 gamma_RF 2/7 gamma from integer bounds [(48, Fraction(2, 5)), (43, Fraction(3, 5))]
  T 1 profile delta bound 15/4 axial general 11/4
  T 2 profile delta bound 7/2 axial general 3/2
  W=V one-orientation ordered pairs 258048 capped q*delta 32256
9 M0 333/5 gamma_RF 1/4 gamma from integer bounds [(27, Fraction(3, 1)), (55, Fraction(13, 23))]
  T 1 profile delta bound 106/9 axial general 97/9
  T 2 profile delta bound 104/9 axial general 86/9
  W=V one-orientation ordered pairs 524880 capped q*delta 58320
11 M0 308/3 gamma_RF 1/5 gamma from integer bounds [(94, Fraction(27, 83)), (85, Fraction(18, 37))]
  T 1 profile delta bound 52/11 axial general 41/11
  T 2 profile delta bound 50/11 axial general 28/11
  W=V one-orientation ordered pairs 1756920 capped q*delta 159720
ALL CHECKS PASSED
```

### `robust_check.py`

```python
#!/usr/bin/env python3
from check import Field
from itertools import product
from math import comb
from fractions import Fraction
import sys
print('Python',sys.version)
print('Supplementary checks: R-F as an S certificate and cap counterexample')
for q in (5,7,9):
    f=Field(q);C=f.fc();J=comb(q+2,2);K=set.union(*f.planes(C));P=f.projective(4)
    Hweights={h:(r-1)*(r-2)//2 for h in P for r in [sum(f.dot(h,c)==0 for c in C)]}
    S=sum(Hweights.values());assert S==q*(q*q+1)//2
    loads={sum(w for h,w in Hweights.items() if w and f.dot(h,v)==0) for v in P if v not in K}
    assert loads=={q*(q-1)//2};s=next(iter(loads));gamma=Fraction(S,s)-q-1
    assert gamma==Fraction(2,q-1)
    print(q,'S',S,'allowed load',s,'gamma',gamma,'bound',1+Fraction((q-1)*S,S-q*s))
    # W=V has every quotient occupied, and each point has |K|-1 bad nonzero differences.
    delta=q**4-q*q;bad=q**4*(len(K)-1);cap=J*q*delta
    assert bad>cap
    print('  W=V |K|',len(K),'delta',delta,'ordered distinct bad pairs',bad,'J*q*delta',cap,'COUNTEREXAMPLE')
print('ALL SUPPLEMENTARY CHECKS PASSED')
```

### `robust_raw.txt`

```text
Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]
Supplementary checks: R-F as an S certificate and cap counterexample
5 S 65 allowed load 10 gamma 1/2 bound 55/3
  W=V |K| 341 delta 600 ordered distinct bad pairs 212500 J*q*delta 63000 COUNTEREXAMPLE
7 S 175 allowed load 21 gamma 1/3 bound 77/2
  W=V |K| 1261 delta 2352 ordered distinct bad pairs 3025260 J*q*delta 592704 COUNTEREXAMPLE
9 S 369 allowed load 36 gamma 1/4 bound 333/5
  W=V |K| 3321 delta 6480 ordered distinct bad pairs 21782520 J*q*delta 3207600 COUNTEREXAMPLE
ALL SUPPLEMENTARY CHECKS PASSED
```

### `gamma_check.py`

```python
#!/usr/bin/env python3
from fractions import Fraction
# Prior RESTMENGE raw LP rows: real objective and integer certificate (S,d).
# d=min_P sum_H w_H(1-q*1_{P in H})=S-q*s_max.
DATA=[(5,'FC','-14.909090909090908',37272714,9999989),(5,'FD','-14.909090909089707',37272731,10000001),(5,'random','-15.803278688540066',39508192,9999987),(7,'FC','-33.42857142857144',55714307,9999988),(7,'FD','-31.05399737796988',51756662,9999982),(7,'random','-30.563105777664468',50938516,9999982),(8,'FC','-47.55172413793606',67931109,10000005),(8,'random','-42.47842241743851',60683458,9999962),(9,'FC','-25.99999999999018',32500000,10000000),(9,'random','-54.17876404138428',67723447,9999958),(11,'FC','-93.79225563926865',93792235,9999944),(11,'random','-84.35376805293903',84353764,9999946)]
for q,name,obj,S,d in DATA:
    assert (S-d)%q==0
    s=(S-d)//q; B=1+Fraction((q-1)*S,d); gamma=Fraction(S,s)-q-1
    assert gamma==(q*q-B)/(B-q)
    LP=1-float(obj); g=(q*q-LP)/(LP-q)
    print(q,name,'certificate B',B,'gamma_cert',gamma,'~',format(float(gamma),'.6f'),'LP floating gamma ~',format(g,'.6f'),'floor B',B.numerator//B.denominator)
```

### `gamma_raw.txt`

```text
5 FC certificate B 159090845/9999989 gamma_cert 4545444/5454545 ~ 0.833331 LP floating gamma ~ 0.833333 floor B 15
5 FD certificate B 175/11 gamma_cert 5/6 ~ 0.833333 LP floating gamma ~ 0.833333 floor B 15
5 random certificate B 168032755/9999987 gamma_cert 4098346/5901641 ~ 0.694442 LP floating gamma ~ 0.694444 floor B 16
7 FC certificate B 172142915/4999994 gamma_cert 3469371/6530617 ~ 0.531247 LP floating gamma ~ 0.531250 floor B 34
7 FD certificate B 160269977/4999991 gamma_cert 2017371/2982620 ~ 0.676375 LP floating gamma ~ 0.676379 floor B 32
7 random certificate B 157815539/4999991 gamma_cert 2075810/2924181 ~ 0.709877 LP floating gamma ~ 0.709881 floor B 31
8 FC certificate B 161839256/3333335 gamma_cert 919539/2413796 ~ 0.380951 LP floating gamma ~ 0.380952 floor B 48
8 random certificate B 31056012/714283 gamma_cert 3664525/6335437 ~ 0.578417 LP floating gamma ~ 0.578424 floor B 43
9 FC certificate B 27 gamma_cert 3 ~ 3.000000 LP floating gamma ~ 3.000000 floor B 27
9 random certificate B 275893767/4999979 gamma_cert 3586237/6413721 ~ 0.559151 LP floating gamma ~ 0.559158 floor B 55
11 FC certificate B 473961147/4999972 gamma_cert 2382463/7617481 ~ 0.312763 LP floating gamma ~ 0.312770 floor B 94
11 random certificate B 38797163/454543 gamma_cert 1620254/3379719 ~ 0.479405 LP floating gamma ~ 0.479414 floor B 85
```

## 8. Abschließende Abnahmetabelle

| Prüfpunkt der Fable-Lieferung | Urteil | Begründung / Reparatur |
|---|---|---|
| §1.1: drei Fouriersummen und Satz Φ | Bestätigt | Orthogonalität über dem Spurpaarungsraum, alle drei Summen und die Identität exakt nachgerechnet; r=0 hat Gewicht 1. |
| §1.1: Gleichheit / Defizitformel | Bestätigt mit Präzisierung | Reelle Gleichheit für m>0; u=0 ausschließen; gewichtete Masse nicht mit ungewichteter Masse verwechseln. |
| §1.1: Interpretation als L²-Abstand zum Summenraum | Falsch wie formuliert | Der Summenraum erfasst alle r≥1; Φ zählt auch r≥3. Diese Gleichwertigkeit streichen. |
| §1.2: Lemma S und robuste Fassung | Bestätigt | Paarzählung; robuste Ungleichung gilt auch für nichtinjektive Mengen. |
| §1.2: Minimax / γ / LP | Bestätigt | Gleichheit der optimierten Schranken, nicht Gleichheit mit M; γ=∞ als Grenzfall; R-F-Gewichte explizit geprüft. |
| §1.3: q=9/FC-Zertifikat | Bestätigt | Alle fünf Falltypen und alle 78 Normalenpaare; 13 verschiedene Schnittpunkte im Quotienten, 405 erlaubte Richtungen mit Last genau 1. M=27. |
| §1.4: Satz H | Bestätigt nach kleiner Ergänzung | Fehlender Fall größte Schicht ≤q/2. q=4 und q=8 für die gewählte Kegelschnittlage exakt 8 bzw. 32. |
| §1.5: γ-Tabelle / Trend | Numerisch im Wesentlichen bestätigt; Interpretation offen | Nichtabgerundete LP-Grenzen verwenden; random-γ steigt zunächst leicht. Keine asymptotische Folgerung bewiesen. |
| §1.6: allgemeine Lücke | Offen wie angegeben | R-F bleibt gültig; eine universelle quadratische Fehlmenge folgt nicht. |
| §2.1: reines gleichmäßiges Sternprofil | Bestätigt | Konditionale lineare Folgerungen korrekt; die √q-Konstante kann durch eine Fehlmenge der Ordnung q^(3/2) dennoch verbessert werden. |
| §2.2: axiale Schranke | Bestätigt | Inzidenzzählung einschließlich achsenfremder Punkte; T darf die Zahl der verschiedenen schweren Klassen überschätzen. |
| §2.3: Folgerung aus Satz Z | Bestätigt unter Zusatzannahme | T≤2 genügt nicht allein; für die volle Konstante 2c ist die genannte kleine achsenfremde Last hinreichend. |
| §3: h̄-Inzidenzungleichung | Bestätigt | Bei h̄≥1 liefert sie nur c−o(1), nicht 2c. „Genau dann“ auf die Größenordnung dieser Abschätzung beschränken. |
| §3: billige Punkte | Falsch wie formuliert | FB1: achsenfremde Kollision und trotzdem h⁺=4; eine bekannte Kollision schließt weitere nicht aus. |
| §3: imaginäre Sehne / M₁(FC) | Bestätigt | q=5: 10, q=7: 21 imaginäre Sehnen vollständig geprüft; Gegenbeispiel betrifft beliebige Mengen, nicht überdeckende W. |
| §3: P_K≤J m* δ | Widerlegt | W=V, q=5/FC: 212500>63000. Ungekapptes Maximum b verwenden. |
| §3: konkrete robuste δm*-Untergrenze | Nicht wie gedruckt bewiesen | Korrigierte Paarzählung ergibt die exakte Ungleichung in §4.5; qualitative Barriere bleibt. |
| §3: #W≤M+Cqδ | Offen; konditional richtig | C=1/2 exakt folgt nicht aus §2.2; für reine Profile nur führend 1/2. |

**Abnahmeempfehlung:** Satz Φ, Lemma S, das q=9-Zertifikat, Satz H mit der kleinen Ergänzung und §2.2 übernehmen. Die drei fehlerhaften Formulierungen in §1.1 und §3 sowie die Konstanten wie angegeben korrigieren. Den allgemeinen Brückensatz und die asymptotische LP-Vermutung ausdrücklich offen lassen. Ende des einen Durchgangs; keine weitere Suche.
