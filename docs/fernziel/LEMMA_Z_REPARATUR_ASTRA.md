# Lemma Z — Reparatur bei Syndromen in arithmetischer Folge

## 0. Ergebnis

**Satz A (Handbeweis C, Gegenlese offen).** Sei p prim, hinreichend groß,
`p−p^{1/4} ≤ n ≤ p`, `Q=p^{n−2}`. Die Menge `T ⊆ F_p^n` treffe jede
2-Fläche (zwei freie Koordinaten), `c=|T|−Q`. Sei H eine zweizeilige
Prüfmatrix mit paarweise unabhängigen Spalten. Wähle eine arithmetische
Folge von Syndromen

```
b, b+d, …, b+(k−1)d,     d ≠ 0,     k ≥ 2,
e = #{v ∈ T : Hv liegt außerhalb der Folge}.
```

Für festes k und jedes ganzzahlige `√p ≤ m ≤ p^{2/3}` gibt es ein
exaktes OA A der Länge n, Stärke n−2 und Index 1 mit

```
M(T) ≤ τ(T) ≤ |T ∖ A|
             ≤ (log p)^{O_k(1)} [ m c + (m + p/√m) e ].
```

Die Wahl von A darf von m abhängen. Bei
`k² log log p = o(log p)` darf k wachsen, mit Vorfaktor
`exp(O(k² log log p)) = p^{o(1)}`. Konflikte umfassen Abstand 1 und 2.
Koordinatenweise Symbolumbenennungen sind vor der Wahl von H erlaubt.

**Folgen (C).**

- Für drei Blätter mit Syndromen 0,d,2d ist die offene Abschätzung aus
  [PR #844, §5.5](https://github.com/Justus42/covering-arrays-theory/blob/bc74e94cc802e33418f30c2ad91b3f0634ce217e/docs/fernziel/LEMMA_Z_ALLGEMEIN_ASTRA.md#55-was-die-linienrechnung-bereits-liefert)
  gelöst. Mit e=0 und aufgerundetem √p erhält man
  `|T ∖ A| ≤ p^{1/2+o(1)} c`. Gleiches gilt für die längeren Folgen oben.
- Mit abgerundetem `p^{2/3}` folgt (St*) im ganzen Fenster, sobald
  `e ≤ p^{1/3−γ} c` für ein festes γ > 0. Die Ausnahmen dürfen sich
  auf beliebig viele weitere Syndrome verteilen.
- Falls eine Spalte parallel zu d ist, dürfen Anfang und Schrittweite
  der Folge **auf der Geraden** je Wert dieser Koordinate wechseln.
  Präzise darf man dort b durch `b+s_w d` und d durch
  `λ_w d` mit `λ_w ≠ 0` ersetzen. Die Reparatur verklebt diese
  Schnitte durch eine Permutation (§6).

**Fortsetzung.** [Struktur in Schnitten](LEMMA_Z_STRUKTUR_ASTRA.md)
behandelt für das Matching drei beliebige Syndrome und wechselnde
Listen in Koordinatenschnitten. Die beiden Hürden am Ende von §7
werden dort für Dreierlisten überwunden. Satz A hier liefert zusätzlich
die Reparatur zu einem exakten OA unter der Annahme der arithmetischen
Folge.

Für beliebige T bleibt (St*) offen. Insbesondere gibt es hier keinen
Satz, der die obige Konzentration der Syndrome erzwingt. §7 gibt eine
notwendige Bedingung für Gegenbeispiele. Alle mathematischen Aussagen
bis einschließlich §7 sind Handbeweise C. §8 trennt die Rechnungen ab.
Der Beweis setzt keine Abnahme von #844 voraus.

**Wo der Gewinn entsteht.** Der Mittelwert des Überschusses auf einer
Linie kann in p verschiedenen Achsenabschätzungen auftauchen. Wir
multiplizieren die Abweichungen vor dem Summieren mit den Änderungen
einer geglätteten Funktion. An jedem Punkt haben diese Änderungen
eine gemeinsame Quadratschranke, auch wenn man je Achse deren Wert
neu zieht. Damit sinkt der Faktor p auf √p. Die zweite Schranke erlaubt sogar,
die Last eines beliebigen Fremdsyndroms an seinem Ursprung zu zählen.

## 1. Produktrechnung mit zufälliger Neubelegung

Auf einem gleichverteilten Produkt von l Kopien von F_p bezeichne P_i
die Mittelung in Achse i, `∂_i=Id−P_i`. Für `0<t<1` setze

```
P(t) = ∏_i (P_i + t ∂_i),      W_i = ∂_i P(t) f,      0 ≤ f ≤ 1.
```

Dann gelten mit normiertem Skalarprodukt

```
Var f = ∫₀¹ Σ_i ⟨∂_i f,W_i⟩ dt/t,
∫₀¹ Σ_i ‖W_i‖₂² dt/t² ≤ Var f.                         (1)
```

Denn der orthogonale Anteil mit genau den aktiven Achsen S wird
mit `t^{|S|}` multipliziert (Produkt der Projektionen ∂ auf S,
sonst P). Für `s=|S|>0` sind die integrierten Faktoren 1 und
`s/(2s−1)`.

**Punktweise für jedes x** gilt außerdem

```
Σ_i W_i(x)² ≤ t/(1−t),       Σ_i P_i(W_i²)(x) ≤ t²/(1−t).  (2)
```

Behalte unabhängig jeden Eintrag von x mit Wahrscheinlichkeit t,
sonst ziehe ihn neu. Nenne das Ergebnis Y. Für festes x setze
`h_i(u)=E f(Y mit Eintrag i durch u ersetzt)` und `h̄_i=E_u h_i(u)`.
Dann ist `W_i(x)=t(h_i(x_i)−h̄_i)`. Die zentrierten bedingten
Erwartungen von f(Y) bei Kenntnis nur des i-ten unabhängigen Versuchs
(Behalten oder Neuziehen samt Neuwert) sind paarweise orthogonal.
Die Summe ihrer Varianzen ist höchstens `Var f(Y) ≤ 1`. Der i-te
Beitrag ist

```
t(1−t)(h_i(x_i)−h̄_i)² + (1−t) Var_u h_i(u).
```

Das beweist beide Schranken zugleich.

Insbesondere kosten in (1) Terme `G(x)` oder `P_iG(x)` als obere
Schranken für `|∂_i f|` bei gemeinsamem G ≥ 0 nur
`O(√l) E G`. Für G benutze Cauchy–Schwarz in i, für P_iG zuerst
Selbstadjungiertheit und dann `P_i|W_i| ≤ √(P_i W_i²)`.
Die Integrale von `1/√(t(1−t))` und `1/√(1−t)` sind endlich.
Für Restterme R_i kostet (1) per Cauchy–Schwarz höchstens
`(Σ_i ‖R_i‖₂² · Var f)^{1/2}`.

## 2. Koordinaten und Reserve

Nach Translation, Zeilenoperationen und Skalierung der Koordinaten
sei b=0, `d=(0,1)`, die endlichen Spalten seien `(1,i)` mit
verschiedenen i in F_p. Die optionale Spalte ∞ ist `(0,1)`.
Fixiere ihren Wert w, falls vorhanden. Innerhalb des Schnitts haben
wir die Blätter mit Syndromen `(0,s+aλ)`, `0 ≤ a < k`, wobei s, λ
vom Schnitt abhängen dürfen, λ ≠ 0. Ohne ∞ ist s=0 und λ=1.
Die folgenden Rechnungen verwenden nur endliche Paare.
Der Vektor auf dem Paar i,j mit Syndrom `(u,v)` hat an i den Eintrag

```
(v−ju)/(i−j) = u + (v−iu)/(i−j).
```

Insbesondere hat `y_ij=λ(e_i−e_j)/(i−j)` das Syndrom `(0,λ)`.

Wir bauen eine Reserve R endlicher Spalten mit einer Teilmenge U von
m verschiedenen Indizes. Sie hat zwei Aufgaben.

1. Für jedes i außerhalb R und jede Frequenz h ≠ 0 gilt mit
   `χ_h(t)=exp(2πi [ht]/p)` (Restvertreter in eckigen Klammern)

   ```
   |Mittel_{j∈U} χ_h(1/(i−j))| ≤ ε,    ε=O(√(log p/m)).
   ```

2. Für den Kern der Prüfmatrix auf R und jeden nichttrivialen
   Charakter χ dieses Kerns gibt es k interne Paarverschiebungen y
   aus einer festen Liste von `m (log p)^{O(1)}` Paaren, so dass
   `χ(y−y₀)` paarweise um mindestens `(log p)^{−O(k)}` getrennt
   sind. Hier ist y₀ irgendeine feste interne Paarverschiebung.

Für 1 ziehe m verschiedene Punkte gleichverteilt aus F_p. Bedingt
auf das Fehlen von i ist der Erwartungswert für h ≠ 0 gleich
`−1/(p−1)`. Hoeffdings Ungleichung für Stichproben ohne Zurücklegen
(Real- und Imaginärteil in [−1,1], je Abweichung
`4√(log p/m)`) und die Vereinigung über weniger als p² Fälle liefern
die Existenz. Die Wahl verschiedener Punkte wird in §5 wichtig.

Setze `L=⌈log₂ p⌉, N=100L, J=3L`. Ein Gitter von u nach u+h, h ≠ 0,
besteht aus den Stufen

```
u + q h_j,    h_j=h/2^j,    0 ≤ q ≤ N,    0 ≤ j ≤ J.
```

Beginne mit dem Gitter von 0 nach 1. Für jeden Zielpunkt v von U
(Vertreter 2 bis p−1) baue rekursiv zuerst den Punkt v/2 für gerades v
bzw. (v+1)/2 für ungerades v. Füge dann das Gitter von 0 bzw. 1 nach v
hinzu. Start und Mittelpunkt sind verschiedene bereits gebaute Punkte.
Die Vereinigung R hat Größe `O(m L³)`. Die Liste enthält alle Paare
innerhalb jeder einzelnen Stufe, also höchstens `O(m L⁴)` Einträge.
Verschiebe R samt U so, dass kein fehlender endlicher Index getroffen
wird. Höchstens `(p^{1/4}+1)|R|=o(p)` Verschiebungen sind verboten,
und die Differenzen bleiben gleich.

## 3. Warum k getrennte Phasen existieren

Ein Charakter wird durch einen Vektor a von Werten an den Indizes in
R modulo Zeilenraum dargestellt. Multipliziere a mit λ, so dass seine
Phasen vor dem gemeinsamen Abzug von y₀ den Sekantensteigungen
`(a_i−a_j)/(i−j)` entsprechen. Für einen nichttrivialen Charakter
ist a nicht affin. Es gibt also ein Gitter, auf dem a nicht affin ist,
da sich affine Funktionen über die zwei gemeinsamen Punkte beim
Hinzufügen jedes Gitters eindeutig fortsetzen.

**Kleine Steigungen.** Liegen auf einem Gitter alle Steigungen der
Stufenpaare im zentrierten Abstand höchstens `p/(10N)` von einem
gemeinsamen Rest s, so ist a dort affin. Hier der Gitterbeweis aus
#844 in der benötigten Form. Für jede Stufe hebe

```
(a(u+q h_j)−a(u))/h_j − sq
```

ab q=0 durch Summieren der kleinen ganzzahligen Einzeldifferenzen
zu B_j(q) an. Es gilt `|B_j| ≤ p/10`. Für q > r ist die Differenz
genau (q−r) mal dem kleinen Vertreter der Steigung minus s, da
beide Seiten kongruent und vom Betrag höchstens p/10 sind.
Insbesondere teilt q−r diese Differenz.

Setze D₀=N/2. Auf jedem verschobenen Teilintervall mit D₀+1 Werten
ist die D₀-te Vorwärtsdifferenz durch `lcm(1,…,D₀)` teilbar.
In der Newtonform `Σ c_d binom(q,d)` folgt die Teilbarkeit von c_d
durch `lcm(1,…,d)` induktiv. Jeder frühere Summand respektiert
die Differenzteilbarkeit durch Vandermonde und
`l binom(t,l)=t binom(t−1,l−1)` für 1 ≤ l ≤ d. Nach Abzug der
früheren Summanden verschwindet der Rest an 0 bis d−1 und hat Wert
c_d an d. Das gibt alle benötigten Teiler.

Nach dem Primzahlsatz `log lcm(1,…,D₀)=D₀+o(D₀)` ist das kgV größer
als `2^{D₀}p`. Die Differenz verschwindet also. Daher stimmen die
Folgen B_j auf 0 bis N mit rationalen Polynomen P_j vom Grad < D₀
überein. Für q=0 bis D₀ gilt `P_{j+1}(2q)=2P_j(q)` erst modulo p,
wegen der Größenbeschränkung dann exakt. Somit gilt die Identität
als Polynomgleichung. Bei gemeinsamem Grad d ≥ 2 wäre

```
0 < |Δ^d P_0(0)| = 2^{J(d−1)} |Δ^d P_J(0)| ≥ 2^{J(d−1)} > 2^d p,
```

unmöglich. Alle Polynome sind also linear mit gleichem Steigungswert
und konstantem Term null, einschließlich des Falls der Nullfolge.
Rückübersetzung zeigt die Behauptung.

**Mehrere Phasen.** Betrachte auf dem nichtaffinen Gitter die
Steigungen als Punkte von R/Z durch Division der Restvertreter durch
p. Setze `δ=(10N)^{−3k−3}`. Gäbe es keine k Punkte mit paarweisem
Kreisabstand mindestens δ, so lägen alle in Bögen vom Radius δ um
r < k ausgewählte Steigungen (maximale getrennte Teilmenge).
Ordne jeder Sekante ein Zentrum zu. Für r=1 greift bereits der
vorige Absatz.

Bilde ein ganzzahliges Gleichungssystem für die r Zentren X.
Für jedes Tripel q < v < w einer Stufe nimm die Gleichung

```
(v−q) X_{qv} + (w−v) X_{vw} − (w−q) X_{qw} = 0,
```

wobei die Indizes die zugeordneten Zentren bezeichnen. Dieselbe
Sekante erhält immer dasselbe Zentrum. **Über den rationalen Zahlen
sind alle Lösungen konstant.** Denn in jeder Stufe sind die X-Werte
tatsächliche Steigungen eines Graphen auf 0 bis N (summiere die
Einzelschritte). Vom ersten Punkt aus enthält eine Gerade mindestens
N/r weitere Punkte. Ein Punkt außerhalb sähe sie alle unter
verschiedenen Steigungen, unmöglich wegen `N>r²`. Also ist jede
Stufe kollinear. Je zwei benachbarte Stufen teilen eine Sekante,
und jedes Zentrum wird benutzt.

Setze das erste Zentrum als Nullpunkt. Es gibt nun r−1 unabhängige
Zeilen mit quadratischer Matrix B. Nach Hadamard sind
`1 ≤ |det B| ≤ (2N)^{r−1} < p` und alle Kofaktoren höchstens
`(2N)^{r−2}`. Auf dem Kreis erfüllen die tatsächlichen
Zentrumsdifferenzen jede Zeile bis auf `2Nδ`, weil die ursprünglichen
Steigungen die Gleichung exakt erfüllen. Multiplikation mit der
Adjunkten zeigt, dass nach Multiplikation mit det B alle Steigungen
innerhalb von

```
((r−1)(2N)^{r−1} + (2N)^{r−1}) δ < 1/(10N)
```

um das multiplizierte erste Zentrum liegen. Das widerspricht dem
Gitterbeweis für `(det B)a`, denn der Faktor ist modulo p invertierbar.
Die Sehnenlänge ist mindestens viermal der Kreisabstand. Damit ist
Eigenschaft 2 aus §2 gezeigt.

## 4. Die inneren Fasern

Betrachte einen Schnitt w wie in §2, sonst ganz T. Sei B die Größe
eines Blatts im Schnitt, also Q/p bzw. Q. Die Gesamtzahl der Punkte von T
im Schnitt sei `B+c_w`, davon e_w Ausnahmen.
Projiziere auf die l endlichen Achsen außerhalb R. Über jedem x
hat jedes volle Blatt genau `p^{|R|−2}` Punkte. Bezeichne mit f_a(x)
die Dichte im Blatt mit Index a, mit h_g(x) die Dichte in jedem
Fremdsyndrom g und setze

```
h = Σ_g h_g,        D = Σ_a f_a + h − 1,
μ = E D = c_w/B,    ν = E h = e_w/B.
```

D ist punktweise nichtnegativ durch Zählen der Flächen eines
internen Paares. Über die Schnitte summieren sich c_w zu c und e_w
zu e.

Identifiziere die k inneren Blattteile mit dem Kern auf R mittels
eines Ursprungs im ersten Blatt und der Translationen a y₀. Bezeichne
die Indikatoren mit F_a. Für jedes interne Paar mit Schritt y ist

```
Z_y(v) = Σ_a F_a(v+a(y−y₀)) − 1
```

der Überschuss ohne Ausnahmen in der zu v gehörigen Fläche.
Es gilt `−1 ≤ Z_y ≤ k−1`, sein Mittel ist D−h und sein negativer
Teil hat Mittel höchstens h, da jede Lücke eine Ausnahme verlangt.
Also ist das zweite Moment höchstens `kD+h` (der positive Teil
hat Mittel höchstens D).

Für einen nichttrivialen Charakter χ folgt mit der Fourierkonvention
`F̂(χ)=E F conjugate(χ)`

```
Σ_a χ(y−y₀)^a F̂_a(χ) = Ẑ_y(χ).
```

Wähle die k Paare aus §3. Die Koeffizienten der inversen
Vandermonde-Matrix haben Betrag höchstens
`2^{k−1}/(4δ)^{k−1}` durch die Lagrange-Basispolynome.
Damit ist die Summe `Σ_a |F̂_a(χ)|²` höchstens
`F = exp(O(k² log log p))` mal der Summe der Fehlerquadrate über
die **ganze Liste**. Die Auswahl darf also von χ abhängen.
Parseval und die Listenlänge liefern, mit F im Folgenden jeweils
von derselben Größenordnung als Obergrenze,

```
Σ_a E_x f_a(1−f_a) ≤ F m (μ+ν).                           (3)
```

Hier geht die Ganzzahligkeit in den inneren Fasern ein.

## 5. Zwischen den Fasern

Schreibe `g_a=(0,s+aλ)`. Für i außerhalb R und j in U verschiebt
der Übergang von g_a nach einem Syndrom g die i-Koordinate um

```
z_{ag}(i,j) = u + (v−iu)/(i−j),     (u,v)=g−g_a.
```

Sei `K_{i,ag}` die Mittelung von `f(x+z_{ag}(i,j)e_i)` über j.
Für `g=g_b` schreiben wir kurz `K_{i,ab}` und `z_{ab}`. Auf jedem gemischten Paar i,j
gibt die Blockierung, von g_a aus gezählt,

```
f_a(x) + Σ_{b≠a} f_b(x+z_{ab} e_i) + Σ_g h_g(x+z_{ag} e_i) ≥ 1,  (4)
```

wobei g in Summen nur Fremdsyndrome durchläuft. Für jedes x
parametrisieren die Punkte des vollen a-Blatts über x die Flächen
durch diese Punkte bijektiv, und der Blattwechsel ist jeweils eine
Translation. Dies begründet (4) auch für nichtkonstante h_g.

**Energie pro Achse.** Für a=0 betrachte auf jeder i-Linie die
Summe in (4) ohne Ausnahmen minus 1. Ihr zweites Moment ist wie in
§4 höchstens das Linienmittel von `kD+h`, da die Translationen das
Linienmittel erhalten. Bei einer Nichtnullfrequenz t in dieser Linie
sind die Koeffizienten der k Fourierwerte
`χ_t(bλ/(i−j))`. Ihre Gram-Matrix nach Mittelung über j hat
Diagonale 1 und Nebeneinträge vom Betrag höchstens ε. Für große p
ist `(k−1)ε ≤ 1/2`. Also folgt wie in #844 durch Parseval

```
Σ_b ‖∂_i f_b‖₂² ≤ 2(kμ+ν).                                 (5)
```

Allein über i summiert würde das noch den Faktor p kosten.

**Gemeinsamer Überschuss.** Mitteln von (4) über j gibt

```
−∂_i f_a ≤ P_i D + R_{ia} + Σ_g K_{i,ag} h_g,
R_{ia} = Σ_{b≠a} |(K_{i,ab}−P_i) f_b|.
```

Hier wurde der nichtpositive Term `−P_i h` weggelassen.
Die andere Seite folgt aus
`Σ_b ∂_i f_b = D−P_iD−h+P_i h`. Zusammen genügt die Schranke

```
|∂_i f_a| ≤ D + k P_i D + P_i h + R_i + Σ_{b,g} K_{i,bg} h_g,
R_i = Σ_b R_{ib}.                                         (6)
```

Für verschiedene Hauptblätter ist die Operatornorm von K−P_i auf
L² höchstens ε nach §2. Cauchy–Schwarz und (5) geben

```
Σ_i ‖R_i‖₂² ≤ 2p k³ ε² (kμ+ν).                            (7)
```

**Fremdsyndrome.** Wende (1) auf f_a an. Für festes b,g geht die
Last der letzten Summe in (6) nach Verschieben der Variablen mit

```
E_x h_g(x) Σ_i Mittel_j |W_i(x−z_{bg}(i,j)e_i)|
```

ein, wobei die Summe innerhalb der Erwartung steht. Für höchstens
ein i ist `v−iu=0`, da g ≠ g_b. Dessen Beitrag in der Summe ist
höchstens t nach dem Ausdruck für W_i in §1. Für alle anderen i
sind die m Schritte verschieden. Ihr mittleres Quadrat der W-Werte
ist höchstens `(p/m) P_i(W_i²)(x)`. Somit ist die ganze Summe
nach (2) höchstens

```
t + (p/√m) t/√(1−t).
```

Integration mit dt/t und Summation über b,g kosten
`O(k p/√m) ν`. Wichtig ist, dass jeder Punkt eines Fremdblatts
vor der Achsensumme an seinen eigenen Ort zurückversetzt wurde.

**Abschluss der Produktrechnung.** Setze `V=Var f_a`. Aus (1),
(2), (6), (7) folgt

```
V ≤ O(k√p μ + √p ν + k p ν/√m) + √(2p k³ ε² (kμ+ν) V).
```

Absorbiere die halbe Varianz mit der quadratischen Mittelungleichung.
Wegen `p ε² = O(p log p/m)` und `m ≥ √p` ergibt sich zusammen
mit (3), für `α_a=E f_a`,

```
Σ_a α_a(1−α_a) ≤ F [ m μ + (m+p/√m) ν ].                 (8)
```

Das ist der benötigte Gewinn gegenüber der direkten Summation von
(5). Das in #844 vorgeschlagene punktweise Kriterium mit kleinen
L¹-Fehlern wird dabei nicht benötigt.

## 6. Reparatur über die Schnitte hinweg

Wähle im Schnitt ein Blatt mit größtem α_a. Jeder andere Anteil
ist höchstens `(1+μ)/2`. Für μ ≤ 1/2 kostet die Summe dieser anderen
Anteile höchstens das Vierfache der linken Seite von (8), für
μ > 1/2 höchstens `1+μ ≤ 3μ`. Nach Hinzunahme der Ausnahmen,
Multiplikation mit B und Summation über w bleiben also außerhalb der
gewählten vollen Blattteile P höchstens

```
L₀ = |T ∖ P| ≤ F [m c + (m+p/√m)e]
```

Punkte. Ohne ∞ ist P bereits das gesuchte OA.

Mit ∞ bestimmt der gewählte Syndromwert `(0,t_w)` die beiden
Gleichungen an die endlichen Koordinaten v im Schnitt w,

```
Σ_i v_i = 0,       Σ_i i v_i = t_w−w.
```

Sei r die Zahl verschiedener rechter Seiten. P hat Q Punkte und
`|P ∖ T|=L₀−c`. Nach Weglassen von ∞ und einer festen endlichen
Achse i hat P genau rB verschiedene Projektionen. Verschiedene
rechte Seiten haben disjunkte Bilder, denn die fehlende endliche
Koordinate ist durch die erste Gleichung eindeutig bestimmt.
T muss alle pB Projektionen treffen, also `(p−r)B ≤ L₀`.
Ersetze p−r Wiederholungen durch die fehlenden rechten Seiten.
Das kostet höchstens L₀ weitere Punkte von T. Jetzt sind die rechten
Seiten eine Permutation. Jedes endliche Paar lässt sich im festen
Schnitt eindeutig ergänzen und bei einem Paar mit ∞ bestimmen die
erste Gleichung und dann die Permutation die fehlenden Werte.
Das ergibt ein exaktes OA A mit `|T ∖ A| ≤ 2L₀`. Jede Konfliktkante
trifft T außerhalb A. Damit folgt Satz A. ∎

## 7. Folgerung für beliebige Schichten und Grenze

Fixiere nun n=p in der Ausgangsschicht. Wähle eine Menge J von
`j ≤ p^{1/4}` Achsen und schneide nach deren Werten. In jedem Schnitt
S mit p−j freien Achsen sei `c_S=|S|−p^{p−j−2}` und e_S die kleinste
Ausnahmezahl aus Satz A für ein vorgegebenes k. Die Symbolnamen,
Prüfmatrix und Folge dürfen pro Schnitt gewählt werden. Es gilt
`Σ_S c_S=c`, da jeder Schnitt blockiert.

**Korollar B (C).** Unterstelle `M ≥ θpc` mit festem θ > 0 und c > 0.
Für jede feste Zahl γ > 0 und **jede** solche Achsenwahl liegen
höchstens `o(M)` Kanten eines größten Matchings ganz in Schnitten mit
`e_S ≤ p^{1/3−γ} c_S`. Für gleichverteiltes J liegen daher im Mittel
`(1−o(1))M` Kanten ganz in den übrigen Schnitten.

*Beweis.* Satz A mit `m=⌊p^{2/3}⌋` gibt für die erste Summe höchstens
`p^{o(1)} (p^{2/3}+p^{1−γ}) c`. Für die zweite Aussage überlebt
jede Kante mit Wahrscheinlichkeit mindestens
`ρ=(p−j)(p−j−1)/(p(p−1))=1−o(1)`. ∎

Auch für die Summe der Abstände ergibt sich eine notwendige Bedingung.
Mit `F=exp(O(k² log log p))` aus Satz A gilt

```
ρ M ≤ F p^{2/3} (c + E_J Σ_S e_S).
```

Daher müsste `E_J Σ_S e_S ≥ (ρθ p^{1/3}/F−1)c` gelten.
Das präzisiert die in #844 vorgeschlagene Reparaturschwelle. Dort
genügte für die Zwei-Blatt-Abschätzung ein kleiner konstanter Anteil
von c_S als Fehlerbudget, hier darf er um eine Potenz wachsen.

**Was fehlt.** Die Konzentration auf eine kurze arithmetische Folge
ist eine echte Zusatzannahme. Drei beliebige Syndrome müssen nicht
kollinear sein. Selbst auf einer Geraden gibt es Dreiermengen, die in
keiner Folge der erlaubten Länge liegen. Normiere zwei ihrer Werte
auf 0 und 1. Für den dritten Wert kommen nur Quotienten
`(a−b)/(c'−b)` mit verschiedenen Indizes unter k in Frage, also
höchstens k³ Werte. Dieser Einwand betrifft die vorgegebene
Koordinatendarstellung. Er schließt bessere Symbolnamen nicht aus.

Für allgemeine Syndrome treten zwei konkrete Schwierigkeiten auf.
Die innere Matrix in §4 hat dann keine aufeinanderfolgenden Potenzen
mehr. Zudem kann in §5 eine Differenz zweier Hauptsyndrome zu einer
äußeren Spalte parallel sein. Dann ist der entsprechende gemischte
Schritt unabhängig von j und (5) verliert die kleine Nebendiagonale.
Die Schätzung für Fremdsyndrome verkraftet je Differenz eine solche
Achse, weil sie mit der Ausnahmemasse bezahlt wird. Für Hauptblätter
wäre dieser Preis von der Größenordnung des Blattvolumens.
Korollar B ist somit ein Test für einen Strukturbeweis, kein Nachweis,
dass jede Schicht diesen Test besteht.

## 8. Kontrollen

**Rechnung C.** [Skripte und Referenz](../../scripts/fernziel/lemma_z_reparatur_astra/)
mit `bash scripts/fernziel/lemma_z_reparatur_astra/run_all.sh`.
Nur Python-Standardbibliothek.

- Auf dem ternären Würfel wird die Übergangsmatrix direkt mit Brüchen
  ausgewertet. Für zwei Funktionen und drei Werte von t prüft das
  Skript die gemeinsame Schranke hinter (2) an allen 27 Punkten.
- Bei p=5 werden Ersatzpunkte in vier Syndromen durch Ausprobieren
  der zwei freien Einträge bestimmt. Das Skript prüft alle Projektionen,
  (4) und 150 Fälle von (6) mit zwei Fremdsyndromen.
- Bei p=5 und ∞ werden zwei fehlende rechte Seiten ergänzt.
  Die Zahl der Punkte außerhalb der gewählten Blattteile steigt von
  50 auf 100. Damit kann der Faktor 2 des letzten Verklebungsschritts
  für die getroffene Wahl tatsächlich auftreten.

Die kleinen Fälle prüfen weder das asymptotische Gitterlemma noch
die Existenz einer guten Syndromdarstellung für beliebige T.
