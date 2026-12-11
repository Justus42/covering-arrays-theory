# R3/R4 – Gegenlese Rang 7: Dichotomie (Nr. 80–85)

**Datum:** 11.12.2026. **Status:** alle fünf Teilfragen abgearbeitet; 22/22 Momentprüfungen bestanden, 25/25 exakte Kollisionsenumerationen bestanden. Kein Ausschluss von Rang 7 im Allgemeinen; keine Repo-Änderung. Prüfer ≠ Autor. Belegarten wie in der Abnahmedatei (B = gegengelesener Beweis, C = Beweisvorschlag, Messung = endlicher Rechenbefund; keine Lean-Formalisation).

| Teilfrage / Nr. | Urteil | Vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1 / 81: bereinigte Momentformel | richtig, exakt 22/22 | B + exakte Messung | §1 |
| 2 / 80, 81: Satz M und Konzentrationsschranken | richtig im Kern; zwei Formulierungen zu reparieren (positive Teilklammer, Fensterhypothese); Nullform und Zählschranken richtig | B für korrigierte Fassungen | §2 |
| 3 / 82, 83: Satz R, N1 | richtig, sämtliche angegebenen Konstanten tragen | B | §3 |
| 4 / 82, 84: billige Klassen und Primkörperfamilie | richtig im Kern; feste-Kern-Beispiele asymptotisch quantifizieren; Grenzwert in Nr. 84 benötigt obere Schranke, unten nachgeliefert für ungerade Primkörper | B nach Präzisierung | §4 |
| 5 / 85: wandernde Kollisionen | offen asymptotisch; volle Richtungsunterstützung in mehreren kleinen Lagen, sogar bei J₂; alle 22 + drei optionale Lagen vermessen | exakte Messung, keine Asymptotik | §5 |

**Hauptbefund:** Keine irreparable Lücke in den eigentlichen hinreichenden Sätzen M/R oder der notwendigen Bedingung N1. Die ursprüngliche Formel für die Unterraum-Momentabschätzung braucht eine positive Teilklammer. Die konkreten Beispiele für einen festen Kern gelten nicht für beliebige kleine q und beliebige Schwellen. Die Primkörper-Gegenfamilie ist korrekt; sogar die stärkere Grenzwertaussage des Abnahmeeintrags lässt sich mit einer kurzen zusätzlichen Rechnung begründen. Nr. 85 bleibt offen. Potenzsummen-Argumente wurden nicht bearbeitet.

## 0. Fest gelesene Lesebasis

Repository `Justus42/covering-arrays-theory`, Zweig `claude/zt-rang7b`, Commit [`15b2772c0ff956b00e13ee05f0f4405161fe4213`](https://github.com/Justus42/covering-arrays-theory/commit/15b2772c0ff956b00e13ee05f0f4405161fe4213). Alle fünf Blob-SHAs wurden auch über den festen Commit abgefragt und stimmen mit der Branch-Abfrage überein. Dateien unter `docs/fernziel/`:

| Datei | Blob-SHA |
|---|---|
| `AUFTRAG_CHATGPT_GEGENLESE_DICHOTOMIE.md` | `7b51bfcf8fbf7a3cf8f06a8739effc28f0f12762` |
| `claude/R3_TQ_RANG7_DICHOTOMIE_FABLE.md` (vollständig) | `dfbd1c4da7212182419e7bbd39795a0d4ad8ec63` |
| `R3_TQ_RANG7_MOMENT_CHATGPT.md` (§§1.2, 2, raw.log, zusätzlich Bauvorschriften §1.1) | `3a7efd6f25fecf63383742fcb59fc7e63e5a0300` |
| `claude/R3_TQ_RANG7_GEWICHTET_FABLE.md` (§1 und Bezeichnungen, Beispielfamilien) | `5bc01df3f3385974869436c5f34bc6698db47cf6` |
| `R3_TQ_ZT_ABNAHME_CLAUDE.md` (Nachtrag 7) | `f4269cccbc3f580a58984431fbaaa82c24e0c5f8` |

Im Folgenden ist H der Sechsraum (Rang 7), C die Lage von q+1 Punkten, D die Menge verschiedener projektiver Sekantenrichtungen, k=|D|, p=1/q, m(f)=|D∩ker f|, μ=kp. Zur Unterscheidung von μ wird die Paarmultiplizität einer Richtung mit w_v=μ(v) notiert. N(f)=Σ_{v∈ker f}w_v und J_N={f:N(f)<N}. Alle Mittel umfassen auch die Nullform. Das Überschussfenster lautet δ≤C₀q³ bei festem C₀>0.

## 1. Teilfrage 1: Bereinigte Momentformel

Eine kollineare Dreiermenge in D zählt bei Anfügung einer vierten Richtung genau k−3 Fortsetzungen. Sind alle vier kollinear, zählt dieselbe Vierermenge genau viermal; sind sie von Rang 3 und enthalten ein kollineares Tripel, zählt sie genau einmal (zwei verschiedene kollineare Tripel hätten zwei gemeinsame Punkte, lägen also auf derselben projektiven Geraden). Damit exakt:

```
u₃' = #{U ⊆ D : |U|=4, rk U=3, jedes Tripel unabhängig}
u₃ = u₃' + (k−3)t₂ − 4u₂.
```

Insbesondere zählt u₃' ungeordnete Vierermengen, nicht geordnete additive Relationen. Mit B=3[kp(1−p)]²+kp(1−p)[1−6p(1−p)] folgt durch Einsetzen in (M') der Momentlieferung:

```
M4−B = (36−24kp)t₂ p²(1−p)
      +24u₂ p²(1−p)(1+p)
      +24[u₃'+(k−3)t₂−4u₂]p³(1−p)
     =36p²(1−p)(1−2p)t₂
      +24p²(1−p)(1−3p)u₂
      +24p³(1−p)u₃'.
```

Alle drei Koeffizienten sind für q≥4 strikt positiv. Zur unabhängigen Kontrolle wurden die 22 Lagen neu aufgebaut, jede projektive Form einmal enumeriert, jede mit q−1 Nichtnull-Skalaren gewichtet und die Nullform separat ergänzt. Die 22 Histogramme wurden danach mit den **vollständigen** HIST-Zeilen der Quelle verglichen: alle exakt identisch. M4 wurde aus jedem neu erzeugten Histogramm als Bruch berechnet und mit der bereinigten Formel aus den Quell-Rangzahlen abgeglichen. Die binomialen Momente der Ordnungen 2,3,4 wurden ebenfalls abgeglichen. Die Rangzählungen selbst wurden nicht durch eine zweite Gaußelimination aller Vierermengen wiederholt; ihre für die Rechnung nötigen Momentkombinationen wurden unabhängig verifiziert. Alle Assertions sind aktiv.

| q | Lage | u₃′ | M4 (Histogramm = bereinigte Formel) |
|---:|---|---:|---:|
| 7 | generic | 212 | 177864/2401 |
| 7 | moment | 210 | 3624/49 |
| 7 | plane | 351 | 28746/343 |
| 7 | space3 | 359 | 206664/2401 |
| 7 | skew | 315 | 26868/343 |
| 8 | generic | 399 | 24381/256 |
| 8 | moment | 483 | 25263/256 |
| 8 | plane | 1059 | 537285/4096 |
| 8 | space3 | 1437 | 74781/512 |
| 8 | skew | 855 | 461881/4096 |
| 8 | subfield | 478 | 43029/512 |
| 9 | generic | 691 | 258424/2187 |
| 9 | moment | 647 | 255608/2187 |
| 9 | plane | 2673 | 5480/27 |
| 9 | space3 | 5322 | 209128/729 |
| 9 | skew | 1848 | 110128/729 |
| 9 | subfield | 1194 | 29224/243 |
| 11 | generic | 1831 | 2509020/14641 |
| 11 | moment | 1731 | 2475300/14641 |
| 11 | plane | 8003 | 4370470/14641 |
| 11 | space3 | 48453 | 1405500/1331 |
| 11 | skew | 9035 | 4386040/14641 |

## 2. Teilfrage 2: Satz M, Konzentration und Nullform

### 2.1 Satz M und Fourier-Grundbilanz

Zur Prüfung der Konstanten in M und R kann man die benutzten FT-Ungleichungen direkt nachrechnen. Für ein zulässiges W⊂H mit |W|=q⁵+δ setze F=1_W−1/q, X(f)=|F̂(f)|², S=E X. Für v∈D sind die Liniendefekte e_l=|W∩l|−1∈[0,q−1] auf dem Quotienten H/v nichtnegativ und summieren sich zu δ. Auf v^⊥ ist F̂ die unnormierte Transformierte dieser Defekte; daher |F̂|≤δ und per Parseval E[X·1_{v^⊥}]=q⁻¹Σ_l e_l²≤(1−1/q)δ. Jede Form annulliert mindestens eine Sekantenrichtung (Taubenschlag auf q+1 Punkten), also X≤δ² auf ganz H*. Ferner

```
S=(q−1)q⁴+(1−2/q)δ ≥ (q−1)q⁴,
E(mX) ≤ k(1−1/q)δ,
S ≤ E(mX) ⇒ k ≥ q⁵/δ ≥ q²/C₀.
```

Also μ≥q/C₀, und stets k≤q(q+1)/2. Die Binomialbasis B ist O(q²). Die beiden Hypothesen des Satzes M ergeben über die positiven Zusatzterme M4=o(q³). Für festes h>0 und genügend großes q gilt P(m<h)≤M4/(μ−h)⁴=o(1/q). Somit

```
E[X·1_{m<h}] ≤ δ² P(m<h)=o(q⁵),
E[X·1_{m≥h}] ≤ k(1−1/q)δ/h.
```

Mit h=C₀ folgt S≤o(q⁵)+(q²−1)q³/2, im Widerspruch zu S≥q⁵−q⁴. **Satz M richtig.** (Annahme eines W entlang einer beliebigen unbeschränkten Teilfolge; alle o-Terme entlang der betrachteten Folge.)

### 2.2 K₃, K₄, K₅

**Reparatur:** Die wörtliche Abschätzung `M4 ≥ q^(−u)(K_u−μ)^4` aus §3 folgt aus m≥K_u nur für K_u≥μ. Richtig ist stets

```
M4 ≥ q^(−u) [(K_u−μ)_+]⁴,     x_+=max(x,0).
```

Denn q^(6−u) Formen verschwinden auf einem maximierenden U, und wenn K_u≥μ, ist der Abstand zur Mitte auf diesen Formen mindestens K_u−μ. Bei K_u<μ verwendet man die triviale Nullschranke; die Implikation der Quelle bleibt unverändert. Aus M4=o(q³) folgt (K_u−μ)_+=o(q^((u+3)/4)), und μ=O(q). Für u=3,4,5 sind die Exponenten >1, also exakt die drei angegebenen notwendigen Größen K₃=o(q^(3/2)), K₄=o(q^(7/4)), K₅=o(q²). Diese sind keine hinreichenden Bedingungen für M4=o(q³).

Im Scheibenlemma (Lemma S) wird eine Richtungsmenge in Dimension u≥3 mit Kosten ≤q^((u−1)/2) bezahlt. Dies gibt einen asymptotischen Gewinn gegenüber ihren Einzelkosten, wenn K₃≫q bzw. K₄≫q^(3/2); für u=5 sind die Kosten q². Die in der Quelle behauptete Überlappung der Größenbereiche stimmt. Bei K₅=Θ(q²) liefert das korrigierte Momentargument tatsächlich Ω(q³) bereits aus den q Formen auf dem Annihilator. Die Aussage „jede Lage mit q Punkten in einer Hyperebene hat K₅=Θ(q²)“ aus §2 braucht das Fenster bzw. k=Θ(q²): höchstens q Sekantenrichtungen entstehen durch den einzigen externen Punkt, also K₅≥k−q. Ohne die Hypothese ist das nicht wahr (z.B. q−4 Punkte auf einer Geraden, vier zusätzliche Punkte in H₅ und einer außerhalb, k=O(q); affine Aufspannung ist möglich). Im betrachteten Fenster repariert sich der Satz unmittelbar.

### 2.3 Zählschranken für t₂, u₂, u₃'

Jedes ungeordnete Paar bestimmt genau eine projektive Gerade. Auf ihr liegen höchstens K₂ Richtungen aus D. Jedes kollineare Tripel hat drei Paare; jedes kollineare Quadrupel sechs Paare. Somit

```
t₂ ≤ binom(k,2)(K₂−2)/3 ≤ K₂ k²/6,
u₂ ≤ binom(k,2)binom(K₂−2,2)/6 ≤ K₂² k²/24.
```

Jedes unabhängige Tripel bestimmt eine projektive Ebene, die höchstens K₃ Richtungen enthält. Jedes u₃'-Quadrupel hat vier unabhängige Tripel. Daraus

```
u₃' ≤ binom(k,3)(K₃−3)/4 ≤ K₃ k³/24.
```

Hier sind K₂≥2, K₃≥3 im gegebenen aufspannenden Fall. Die letzte Abschätzung allein kann bei k=Θ(q²) und K₃≥4 kein o(q⁶) geben. Das bedeutet nicht, dass u₃' tatsächlich für jede solche Lage Θ(q⁶) ist.

**F₂-verdrehte Lage:** Die q²/4 Querrichtungen besitzen die Repräsentanten (s,s²,t,t²,1,0) mit s,t in der additiven Hyperebene S⊂F_q. Drei verschiedene davon sind unabhängig über F_q: eine projektive Gerade durch zwei dieser Repräsentanten hat in der fünften Koordinate 1 genau die affine Parametrisierung a+λ(b−a); wegen einer nichtnull Differenz in s oder t erzwingt die jeweilige Quadratkoordinate λ²=λ, also λ∈{0,1}. Die Summe dreier verschiedener Repräsentanten liegt wieder in der Menge (S additiv, Quadratabbildung additiv, fünfte Koordinate 1) und ist von allen dreien verschieden. Die resultierende Vierermenge zählt zu u₃', und jedes solche Quadrupel wird genau viermal erzeugt. Deshalb u₃'≥binom(q²/4,3)/4, mit führendem Term q⁶/1536; M4=Ω(q³). Der im Text genannte K_u-Befund folgt ebenfalls: Ein Unterraum der Dimension ≤4 schneidet den Fünfraum der Querrichtungen in einem echten Unterraum; eine nichttriviale lineare Gleichung auf (s,s²,t,t²,1) liefert höchstens zwei s je t (oder umgekehrt), oder keine Lösungen. Schon ≤q Querrichtungen genügt. Die internen Graphrichtungen sind höchstens q−2 (Differenzen in S∖{0}), die durch e₆ genau q. Also insbesondere K_u<4q. Auch die Tail-Zählung ist nachvollziehbar: L_a(s)=a₁s+βa₁²s² hat unter Tr(σ/(βa₁))=1 keinen nichttrivialen Kern auf S, und sein Bild ist die Hyperebene Tr(βx)=0. Analog für b. Eine Verschiebung c mit Tr(βc)=1 erzeugt disjunkte Bilder, zusammen F_q. β≠0, a₁,b₁,c,w liefern (q−1)(q/2)³q=(q−1)q⁴/8 Formen mit m=N=1. Das bestätigt die konkreten Gegenmechanismen gegen die vorgeschlagene Trennung anhand der genannten K-Schwellen; kein allgemeiner Unmöglichkeitssatz für beliebige Funktionen der K_u wird behauptet.

### 2.4 Höhere Momente

Die Nullform hat m=k und Gewicht q⁻⁶; für das 2r-te zentrale Moment liefert sie q⁻⁶[k(1−1/q)]^(2r)=Θ(q^(4r−6)) im Fenster. Die gewöhnliche ungewichtete Markov-Abschätzung mit festem h und μ=Θ(q) benötigt für einen o(1/q)-Tail ein Moment o(q^(2r−1)). Für r≥3 gilt 4r−6≥2r−1 (bereits 6>5 für r=3). Das volle zentrale Moment kann diese Forderung nicht erfüllen. Richtig für diese konkrete Methode; kein Ausschluss etwa abgeschnittener oder gewichteter Momente. Keine weitere Momentreparatur durchgeführt.

## 3. Teilfrage 3: Satz R und Nr. 83

### 3.1 Satz R

Für w_v=μ(v) gilt Σ_v w_v=binom(q+1,2). Die Richtungen mit w_v≥M bilden D_M, daher |D_M|≤q(q+1)/(2M). Vereinigungsschranke und FT je Richtung liefern

```
E[X·1_{Φ(D_M)}] ≤ (q²−1)δ/(2M),
E[X·1_{m≥h}] ≤ (q²−1)δ/(2h).
```

Außerhalb beider Mengen gilt m<h und jede getroffene Richtung trägt strikt weniger als M Punktpaare. Weil m≥1 und M>0, ist N(f)=Σ w_v < m M < hM. Somit liegt jede solche Form in J_{hM}; X≥0 erlaubt Überzählung an den Schnittstellen. Die Aussage für alle h,M>0 ist richtig (bei h≤1 oder M≤1 ist der gute Rest leer).

### 3.2 N1 mit exakten Konstanten

Setze h=M=4C₀, N=16C₀². Die Bilanz aus Satz R und δ≤C₀q³ ergibt

```
E[X·1_{J_N}] ≥ (q−1)q⁴ − (q²−1)q³/4
             = q³(3q²−4q+1)/4
             = (q−1)q³(3q−1)/4.
```

Mit X≤δ² und E als q⁻⁶-Mittel folgt |J_N|≥(q−1)q³(3q−1)/(4C₀²). Kein Rundungsschritt.

Für e_v=E[X·1_{J_N∩v^⊥}] gilt Σ_v e_v≥E[X·1_{J_N}], da jede Form mindestens eine Richtung annulliert. Definiere die schweren Richtungen hier durch e_v≥q³/2 (nicht zu verwechseln mit D_M). Alle anderen tragen zusammen höchstens kq³/2≤q⁴(q+1)/4. Also ist die Summe über die schweren Richtungen mindestens q³(2q²−5q+1)/4. Pro Richtung gilt e_v≤(1−1/q)δ<C₀q³. Für q≥5 ist 2q²−5q+1≥q², weil q²−5q+1≥1. Damit gibt es mindestens q²/(4C₀) schwere Richtungen, und für jede davon gilt

```
q³/2 ≤ e_v ≤ δ² |J_N∩v^⊥|/q⁶ ≤ C₀² |J_N∩v^⊥|.
```

Das liefert |J_N∩v^⊥|≥q³/(2C₀²). Außerdem w_v<N, sonst wäre der Schnitt leer. **Nr. 83 korrekt, einschließlich 16C₀² und beider Untergrenzen, ohne Rundung.**

Die abschließende Θ-Lesart in §1 ist mit Vorsicht zu lesen: Die expliziten Untergrenzen sind zunächst Ω. Für feste Schwellen und k≥q²/C₀ liefert Var(m)=kp(1−p)=O(q) zusammen mit Tschebyschow |J_N|≤q⁶P(m<N)=O(q⁵). Daraus folgt Σ_v|J_N∩v^⊥|≤N|J_N|=O(q⁵), so dass man unter den Ω(q²) Richtungen aus N1 durch Ausschluss der zu großen Inzidenzzahlen eine Teilmenge von Θ(q²) Richtungen mit jeweils Θ(q³) Formen wählen kann. Das ist keine obere Schranke für jede einzelne der ursprünglich gezählten Richtungen. Auch die in §2 genannten unteren Anzahlen für Nr. 73/space3 gelten für hinreichend große feste Schwellen N>6, nicht für jedes N.

## 4. Teilfrage 4: billige Klassen und Nr. 84

### 4.1 Lemma S und Satz G, Kontrolle der verwendeten Fälle

Die in der Lesebasis gegebene Scheibenrechnung ist korrekt: In H=U⊕Y mit nichtleerer Richtungsmenge D_U trifft W jede betreffende Linie in jeder Scheibe. Die Scheibenüberschüsse δ_y sind nichtnegativ und summieren sich zu δ. Parseval über Y liefert die Summe der Scheibenenergien. Auf den durch D_U erfassten Frequenzen in U* gilt die punktweise Schranke δ_y²; die Gesamtenergie in U ist q^u[M(1−1/q)+(1−2/q)δ_y] mit M=q^(u−1). Für u≥3 ist √M≥q−2. Bei t≤√M greift t²≤√M t; bei t≥√M gilt M(1−1/q)+(1−2/q)t≤√M t (am Übergang durch √M≥q−2, danach Steigung ≤√M). Summation ergibt den Kostenfaktor √M. Für u<3 genügt wie angegeben √M+1. Zusätzlich gilt die Vereinigungsschranke k_U(1−1/q). Satz G folgt durch Überdeckung der seltenen Formen und E(mX)/h für den Rest; bei Überdeckung ganz D entfällt der Rest, da m≥1.

### 4.2 Drei Klassen

1. **Fast im affinen Vierraum:** Richtungen zwischen den Kernpunkten liegen im zugehörigen linearen Vierraum; höchstens r q Richtungen haben mindestens einen der r externen Punkte als Endpunkt. Überdeckungskosten ≤q^(3/2)+rq, also δ≥(q−1)q⁴/(q^(3/2)+rq). Bei r=o(q) ist der Nenner o(q²), somit kein fixes Fenster δ≤C₀q³ für große q. Richtig.
2. **Geraden:** Für jedes Paar der j≥2 Geraden liegt die Menge ihrer internen und gegenseitigen Differenzen im Spann der beiden Richtungsvektoren und einer Verbindungsdifferenz (Dimension ≤3). Das erfasst alle Richtungen zwischen und innerhalb der Geraden. Man kann den Unterraum nötigenfalls auf Dimension 3 erweitern. Mit höchstens rq zusätzlichen Einzelrichtungen sind die Kosten ≤binom(j,2)q+rq=o(q²) für j=o(√q), r=o(q). Richtig. Der Fall j=1 wäre separat direkt billig; er ist nicht Gegenstand der Behauptung.
3. **Fester Kern:** Wenn jede Form in J_{hM} auf C∖R injektiv ist, so hat jedes kollidierende Paar einen Endpunkt in R. Die Energie dieser Formen ist über höchstens |R|q Einzelrichtungen überdeckt. Satz R ergibt

```
S ≤ δ[|R|q+(q²−1)/2·(1/h+1/M)].
```

Bei |R|=o(q) und h,M→∞ mit der angenommenen Injektivität folgt kein fixes Fenster. Alternativ genügt für den Ausschluss eines gegebenen C₀ schon die entsprechende Injektivität bei h=M=4C₀ für alle hinreichend großen q. **Wichtig:** Die Injektivitätsannahme muss für die tatsächlich gewählten Schwellen gelten; die Aussage für ein beliebiges kleines q ist falsch. In den Messungen trifft z.B. q=7 space3 schon in J₂ sämtliche zehn internen Kubikrichtungen; q=11 space3 trifft in J₄ sämtliche 36 internen Richtungen (158400 interne Inzidenzen). Die Behauptung „in space3 ist |R|=3“ ist also nur als asymptotische Aussage mit hinreichend langsam wachsenden Schwellen zu akzeptieren, nicht als universelle Injektivitätsbehauptung.

Die Beispiele lassen sich für feste Schwellen N bei großem q folgendermaßen präzisieren (nur zur Prüfung der behaupteten Klassen):

- Nr. 73: Nullwert einer der beiden Geradenkoeffizienten verursacht viele interne Paar-Kollisionen; bei a,b≠0 und a≠b schneiden sich aS′ und c+bS in mindestens q/4−2 Punkten, weil zwei verschiedene additive Hyperebenen aS,bS sich in q/4 Punkten schneiden. Dabei aS=bS genau für a=b (z.B. Darstellung durch die Spur und Nichtausgeartetheit der Spurpaarung). Bei a=b und überlappenden Nebenklassen gibt es |S′| Kreuzkollisionen. Für N=o(q) müssen also alle Kernwerte verschieden sein.
- F₂-verdreht: Ein nichtleerer F₂-linearer Lösungsschnitt zwischen den beiden Teilstücken hat mindestens |S×S|/q=q/4 Lösungen. Eine nichtinjektive lineare Abbildung auf einem der beiden Stücke hat mindestens q/4 interne Paarkollisionen (nichtnull Kernelement paart das ganze Stück). Für N≤q/4 liegen daher alle Paarkollisionen am Zusatzpunkt.
- space3: Ein nichtinjektives nichtkonstantes Polynom vom Grad ≤3 hat in dieser speziellen Familie für großes q linear viele Paarkollisionen, siehe die nachstehende konkrete Rechnung für ungerade q≡2 mod 3. Für andere Charakteristiken kann man dieselbe Paarrechnung wie folgt lesen: bei char≠3 und Grad 3 entsteht nach Verschiebung die Gleichung x²+xy+y²=d; die splitte Normform hat q−1 Lösungen bei d≠0 bzw. 2q−1 bei d=0, die nichtsplittende hat q+1 bei d≠0 und nur die triviale Lösung bei d=0 (letzteres ist der injektive Fall). Die Diagonale hat höchstens zwei Lösungen. Bei char=3 und nichtnull quadratischem Koeffizienten bestimmt jedes h=x−y≠0 genau ein y aus f(y+h)=f(y); bei verschwindendem quadratischem Koeffizienten ist das Polynom additiv, sodass ein nichttrivialer Kern linear viele Paare erzeugt. Quadratische Polynome liefern in ungerader Charakteristik (q−1)/2 Paare; in Charakteristik 2 ist der nichtkonstante quadratische Teil mit linearem Teil additiv und ein nichttrivialer Kern liefert mindestens q/2 Paare. Das Entfernen zweier Feldpunkte kostet bei einem nichtkonstanten Polynom vom Grad ≤3 höchstens vier ungeordnete Paare. Ein konstantes Polynom ist offensichtlich nicht fast injektiv. Damit ist der angegebene feste Kern im asymptotischen Sinn richtig, auch wenn endliche Messlagen ihn noch nicht erzwingen.

### 4.3 Primkörper-Gegenfamilie: exakte Zählung und q=11

Betrachte ungerade Primkörper q≡2 mod 3 (die untere Schranke gilt ebenso für Primzahlpotenzen q≡2 mod 3), T⊂F_q mit |T|=q−2, C={(t,t²,t³,0,0,0):t∈T}∪{e₄,e₅,e₆}. Auf der Kubik werden die Richtungen durch den ersten von Null verschiedenen Eintrag normalisiert:

```
(1,s+t,s²+st+t²,0,0,0).
```

Aus den beiden letzten relevanten Koordinaten lassen sich s+t und st=(s+t)²−(s²+st+t²) rekonstruieren, also die ungeordnete Zweiermenge {s,t}. Sekanten mit einem Zusatzpunkt haben eindeutig diese externe Koordinate und nach Normierung eindeutig den Kernpunkt. Die drei Sekanten zwischen den Zusatzpunkten haben jeweils zwei externe Koordinaten. Alle Paar-Richtungen sind damit verschieden, k=q(q+1)/2 und N(f)=m(f).

Da 3 invertierbar ist und x↦x³ auf F_q bijektiv ist, liefern die (q−1)q verschiedenen Koeffiziententripel (3αt₀²,−3αt₀,α) für α≠0,t₀ beliebig genau die beschriebenen verschobenen Kubiken; ihre Werte auf T sind paarweise verschieden. Die drei Zusatzwerte sind frei, also (q−1)q⁴ Formen. Insgesamt N≤6 (höchstens drei Kern-Zusatz-Paare und drei Zusatz-Zusatz-Paare). Sind die drei Zusatzwerte paarweise verschieden, so N≤3. Damit

```
q P(m<4) ≥ q·(q−1)q·q(q−1)(q−2)/q⁶
          = (q−1)²(q−2)/q³.
```

Bei q=11 ist die untere Schranke 900/1331. Die 110 Koeffiziententripel besitzen jeweils zwei fehlende Kernwerte. Genau ein kollidierendes Paar bedeutet, dass alle q Werte erreicht werden: entweder werden die zwei fehlenden Werte und ein Kernwert als Zusatzwerte gewählt (6(q−2) geordnete Tripel) oder einer der zwei fehlenden Werte zweimal und der andere einmal (6 Tripel). Das sind 6(q−1) Zusatzwerttripel je Kubik. Insgesamt 110·60=6600 Formen mit m=1. Neu enumeriert: in der Kubikenfamilie die Häufigkeiten {1:6600, 2:53460, 3:61600, 4:23760, 6:990}, Summe 146410. Gesamthistogramm m=1:7200, m=2:64080, m=3:133440, also qP(m<4)=204720/161051. Alle Werte stimmen mit der Lesebasis bzw. Fables Zählung exakt überein.

**Präzisierung des Abnahmeeintrags Nr. 84:** Die untere Schranke allein beweist nur liminf≥1, nicht den dort notierten Grenzwert 1. Die fehlende obere Schranke ist für die behauptete Primkörperfamilie aber in wenigen Zeilen reparierbar. Ein nichtverschwindender Kubikkoeffizient erlaubt Translation zur Form a x³+d x+e. Für d≠0 sind die Kollisionen x≠y durch x²+xy+y²=−d/a beschrieben. Über ungeraden q≡2 mod 3 ist das die anisotrope Normform aus F_{q²} (eine primitive dritte Einheitswurzel liegt nicht in F_q). Für nichtnull rechte Seite gibt es genau q+1 geordnete Lösungen, davon höchstens zwei auf der Diagonalen; Ausschluss der zwei nicht zu T gehörenden Punkte entfernt höchstens acht weitere geordnete Lösungen (je fehlendem Punkt in jeder Position höchstens zwei Lösungen). Mindestens (q−9)/2 ungeordnete Kollisionen bleiben, also ≥4 für q≥17. Ein echtes quadratisches Polynom hat nach Weglassen der zwei Punkte mindestens (q−5)/2 Paare, ein konstantes sehr viel mehr. Folglich kann m<4 für große q nur bei den (q−1)q verschobenen Kubiken oder den q−1 nichtkonstanten linearen Formen auftreten, mit je q³ Zusatzwerten. Also

```
q P(m<4) ≤ [q(q−1)+(q−1)]/q² = 1−1/q².
```

Zusammen mit der unteren Schranke ergibt sich tatsächlich der in Nr. 84 genannte Grenzwert entlang der ungeraden Primkörper q≡2 mod 3. (Die Primkörper-Familie enthält unbeschränkt viele q; elementar per Primteiler eines Produkts bekannter Primzahlen ≡2 mod 3 mal 3 minus 1.) Der Nachweis ist eine Reparatur der bereits behaupteten Aussage, kein neuer Satz zur offenen Stelle Nr. 85.

**Ausschluss als W-Gegenmodell:** Die internen Kubikrichtungen liegen im Dreiraum U, die übrigen sind 3(q−2)+3=3q−3. Mit Lemma S und Einzelrichtungsbudgets

```
S ≤ δ[q+(3q−3)(1−1/q)] = δ(4q²−6q+3)/q,
δ ≥ (q−1)q⁵/(4q²−7q+5) > q⁴/4.
```

Letzte Ungleichung äquivalent zu 4q(q−1)>4q²−7q+5, d.h. 3q>5. Richtig. Für q≥4C₀ kein W im Fenster. Kein Aufrunden der Untergrenze.

## 5. Teilfrage 5: wandernde Kollisionen (nur Befund)

### 5.1 Messdefinition und Verfahren

Für jede Lage und N∈{2,4,8} wurde für jede Richtung v die **Anzahl** a_v(N)=|J_N∩v^⊥| ermittelt. Es gibt folgende getrennte Größen:

- |J_N|: Anzahl aller Formen (nicht nur projektive Vertreter) mit weniger als N kollidierenden Punktpaaren;
- hit(N)=#{v:a_v(N)>0}: Zahl der verschiedenen getroffenen Richtungen;
- Σ_v a_v(N): Richtungsinzidenzen; Σ_v w_v a_v(N)=Σ_{f∈J_N}N(f): Punktpaarinzidenzen; bei parallelen Sekanten sind die Summen nicht identisch.

Die Messung verwendet die tatsächliche Kollisionszahl N(f), nicht bloß m(f). Zur unabhängigen Prüfung wird N(f) sowohl über die Multiplizitäten der deduplizierten Richtungen als auch direkt über Gleichheit der Werte auf jedem Punktpaar berechnet, für jede einzelne projektive Form in allen 25 Fällen. Die exakten Identitäten für die beiden Inzidenzsummen wurden überprüft. Die Richtungsvektoren werden lexikographisch sortiert (erster nichtnull Eintrag 1). Alle a_v stehen in `raw.log` als `per_direction`, in derselben Reihenfolge wie `DIRECTIONS`; hinter jeder Richtung steht /w_v. `count_distribution` ist das Histogramm der a_v einschließlich der ungetroffenen Richtungen. Damit ist die Anzahlverteilung vollständig, nicht bloß ein Maximalwert oder die Unterstützung. Feldkodierung wie in der Momentlieferung; für die zusätzlichen q=13-Lagen wurden `moment`, `plane`, `space3` gewählt, dieselben Bauvorschriften mit q=13. Keine Zufallsauswahl.

**Keine Energieaussage über ein tatsächliches W:** X(f)=|F̂(f)|² hängt von W ab, das hier nicht gegeben ist. Aus C allein lassen sich a_v und w_v a_v zählen, nicht e_v. Insbesondere wäre die Gleichsetzung gleichmäßig verteilter Formanzahlen mit Fourierenergie unzulässig. Die im Satz R verwendete Schranke e_v≤δ² a_v/q⁶ bleibt die korrekte Verknüpfung. Deshalb liefere ich die im Auftrag alternativ zugelassene Anzahlverteilung, einschließlich der Paarmultiplizitäten, ohne fingierte Energieverteilung.

### 5.2 Kompakte Messübersicht

Jede Zelle der folgenden Tabelle hat die Form `|J_N| ; hit/k`. Vollständige Verteilungen und Rohwerte folgen im Anhang.

| q | Lage | J₂ | J₄ | J₈ |
|---:|---|---:|---:|---:|
| 7 | generic | 2880 ; 28/28 | 51678 ; 28/28 | 113586 ; 28/28 |
| 7 | moment | 5040 ; 7/28 | 51660 ; 28/28 | 112980 ; 28/28 |
| 7 | plane | 2952 ; 26/27 | 52812 ; 27/27 | 113202 ; 27/27 |
| 7 | space3 | 2808 ; 28/28 | 51540 ; 28/28 | 113736 ; 28/28 |
| 7 | skew | 3600 ; 25/26 | 54360 ; 26/26 | 112560 ; 26/26 |
| 8 | generic | 2912 ; 36/36 | 88788 ; 36/36 | 245546 ; 36/36 |
| 8 | moment | 5040 ; 8/36 | 84504 ; 36/36 | 246414 ; 36/36 |
| 8 | plane | 2856 ; 30/33 | 91308 ; 33/33 | 245196 ; 33/33 |
| 8 | space3 | 3696 ; 30/36 | 86576 ; 36/36 | 246666 ; 36/36 |
| 8 | skew | 5040 ; 30/31 | 111720 ; 30/31 | 236740 ; 31/31 |
| 8 | subfield | 3024 ; 9/30 | 102816 ; 30/30 | 239358 ; 30/30 |
| 9 | generic | 2392 ; 45/45 | 131288 ; 45/45 | 475144 ; 45/45 |
| 9 | moment | 4680 ; 9/45 | 135496 ; 45/45 | 473520 ; 45/45 |
| 9 | plane | 2592 ; 36/39 | 142032 ; 39/39 | 475272 ; 39/39 |
| 9 | space3 | 3168 ; 39/45 | 125232 ; 45/45 | 479232 ; 45/45 |
| 9 | skew | 4320 ; 36/38 | 176592 ; 37/38 | 460240 ; 38/38 |
| 9 | subfield | 4608 ; 30/39 | 142080 ; 39/39 | 467904 ; 39/39 |
| 11 | generic | 1450 ; 55/66 | 196340 ; 66/66 | 1374740 ; 66/66 |
| 11 | moment | 2760 ; 11/66 | 202970 ; 66/66 | 1376660 ; 66/66 |
| 11 | plane | 2280 ; 38/49 | 182700 ; 48/49 | 1425230 ; 49/49 |
| 11 | space3 | 7200 ; 30/66 | 204720 ; 66/66 | 1384220 ; 66/66 |
| 11 | skew | 5280 ; 48/52 | 388080 ; 50/52 | 1424740 ; 51/52 |
| 13 | moment | 2976 ; 1/91 | 211056 ; 91/91 | 3042432 ; 91/91 |
| 13 | plane | 3312 ; 46/59 | 213336 ; 54/59 | 3237588 ; 59/59 |
| 13 | space3 | 864 ; 36/91 | 127968 ; 90/91 | 3143592 ; 91/91 |

### 5.3 Endliche Befunde, keine Extrapolation

- **Wanderung schon bei genau einer Kollision:** generic bei q=7,8,9 trifft in J₂ sämtliche 28/36/45 Richtungen. Bei q=11 trifft generic 55/66. Bei q=7 space3 ebenfalls 28/28. Das zeigt, dass eine volle Unterstützung kleiner J_N in kleinen Körpern keineswegs exotisch ist.
- **Enge Unterstützung bei der Momentkurve:** J₂ trifft bei q=7,8,9,11 genau 7,8,9,11 Richtungen. Bei q=13 trifft J₂ nur 1 von 91 Richtungen, mit 2976 Formen. Bereits J₄ trifft in allen fünf Momentlagen sämtliche Richtungen. Diese Zahlen sind endliche Befunde, kein asymptotischer Trend.
- **space3 q=11:** J₂ hat 7200 Formen, 30/66 getroffene Richtungen, alle extern zum Kern; J₄ hat 204720 Formen, trifft alle 66 Richtungen, davon 36 interne mit zusammen 158400 von 535680 Richtungsinzidenzen. Bei q=13 hat J₂ nur 864 Formen und 36 externe Richtungen, während J₄ bereits 90/91 Richtungen trifft, darunter 54 interne. Das unterscheidet den Befund „alle Kollisionen in der Kubiken-Teilfamilie liegen an Zusatzpunkten“ von einer Behauptung über ganz J_N.
- **skew q=8:** J₂ trifft 30/31 Richtungen, darunter 9 interne (1512 von 5040 Inzidenzen). J₄ trifft 30/31, J₈ 31/31. Dies widerspricht nicht dem asymptotisch billigen festen Kern für hinreichend kleine Schwellen relativ zu q.
- **N=8:** In 24/25 Lagen wird ganz D getroffen; Ausnahme q=11 skew (51/52). Für die kleinen q liegt die Schwelle 8 vielfach in der Größenordnung des mittleren m, also ist diese Unterstützung nicht überraschend. Keiner dieser Befunde zeigt einen asymptotischen Gegenmechanismus ohne billige Überdeckung, und keine numerische Messung liefert W.

Die interne/externe Aufteilung für alle plane-, space3- und skew-Lagen ist zusätzlich in `compare.log` ausgewiesen. Für einen Vergleich mit Nr. 83 sind insbesondere die per Richtung angegebenen Formanzahlen relevant; bloßer Support reicht nicht. Keine neue Asymptotik, kein Potenzsummen-Argument und keine zusätzliche Hindernissuche.

## 6. Empfehlung zur Abnahme / Abbruch

- **Nr. 80:** B für die konkrete Momentobstruktion durch Nullform und die verifizierten Beispielrechnungen; Formulierung zu K₅ auf k=Θ(q²) beschränken. Die allgemeine Behauptung, dass keine denkbare Unterraumstatistik eine Dichotomie leisten könne, ist nicht gezeigt und sollte nicht so gelesen werden.
- **Nr. 81:** B nach positiver Teilklammer in der K_u-Momentabschätzung; Momentformel und Satz M bestätigt, 22 exakte Reproduktionen.
- **Nr. 82:** B für Satz R und die drei hinreichenden Klassen; bei Beispielen für festen Kern Schwellen und großes q explizit machen.
- **Nr. 83:** B unverändert.
- **Nr. 84:** B für untere Tail-Schranke, q=11-Zählung und Ausschluss als W-Gegenmodell; für die Grenzwertformulierung des Nachtrags die oben ergänzte obere Schranke aufnehmen (ungerade Primkörper).
- **Nr. 85:** offen; Messanhang dokumentiert die Unterstützung und exakte Formanzahlen, nicht die unbekannte Energie. Keine der kleinen Lagen beweist die gesuchte asymptotische Alternative.

Keine irreparable Stelle in den angeforderten Teilen gefunden; Abbruchregel daher nicht vorzeitig ausgelöst. Die spekulativen Mechanismen in §5.2 und Potenzsummen/Hankel in §5.3 der Fable-Lieferung sind keine abgenommenen Sätze und wurden auftragsgemäß nicht verfolgt. Ende nach Teilfrage 5. Keine Änderung des Repositories.

## 7. Vollständiger ausgeführter Code und unveränderte Rohausgabe

Ausführung in einem temporären Arbeitsverzeichnis mit Python 3 und NumPy:

```sh
OPENBLAS_NUM_THREADS=1 python check.py > raw.log 2>&1
python compare.py > compare.log 2>&1
```

Die folgenden zwei Codeblöcke sind die ausgeführten Dateien, die beiden Log-Blöcke enthalten die vollständigen Ausgaben der finalen Läufe ohne Kürzungen oder Bearbeitung. Die Zusammenfassung oben ist davon getrennt. Richtungs- und Kollisionszählungen sind exakt ganzzahlig, Momentberechnung nutzt `fractions.Fraction`. Keine Monte-Carlo-Messungen.

### `check.py`

```python
import numpy as np
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from math import comb

# Reference: R3_TQ_RANG7_MOMENT_CHATGPT.md, raw.log and section 1.2.
# q, layout, k, t2, u2, u3, central fourth moment
REF = [
(7,'generic',28,56,0,1612,'177864/2401'),(7,'moment',28,56,0,1610,'3624/49'),
(7,'plane',27,62,5,1819,'28746/343'),(7,'space3',28,62,2,1901,'206664/2401'),(7,'skew',26,60,5,1675,'26868/343'),
(8,'generic',36,84,0,3171,'24381/256'),(8,'moment',36,84,0,3255,'25263/256'),
(8,'plane',33,109,35,4189,'537285/4096'),(8,'space3',36,103,6,4812,'74781/512'),(8,'skew',31,100,25,3555,'461881/4096'),(8,'subfield',30,84,0,2746,'43029/512'),
(9,'generic',45,120,0,5731,'258424/2187'),(9,'moment',45,120,0,5687,'255608/2187'),
(9,'plane',39,184,126,8793,'5480/27'),(9,'space3',45,204,42,13722,'209128/729'),(9,'skew',38,152,37,7020,'110128/729'),(9,'subfield',39,126,3,5718,'29224/243'),
(11,'generic',66,223,0,15880,'2509020/14641'),(11,'moment',66,220,0,15591,'2475300/14641'),
(11,'plane',49,329,330,21817,'4370470/14641'),(11,'space3',66,630,231,87219,'1405500/1331'),(11,'skew',52,336,149,24903,'4386040/14641')]

class Field:
    def __init__(self,q):
        self.q=q
        p,e = (2,3) if q==8 else (3,2) if q==9 else (q,1)
        self.a=np.zeros((q,q),dtype=np.int16); self.b=self.a.copy()
        for x in range(q):
            for y in range(q):
                X=[x//p**i%p for i in range(e)]; Y=[y//p**i%p for i in range(e)]
                self.a[x,y]=sum((X[i]+Y[i])%p*p**i for i in range(e))
                z=[0]*(2*e-1)
                for i in range(e):
                    for j in range(e): z[i+j]+=X[i]*Y[j]
                for i in range(2*e-2,e-1,-1):
                    if q==8: z[i-e]+=z[i]; z[i-e+1]+=z[i]
                    else: z[i-e]-=z[i]
                self.b[x,y]=sum(z[i]%p*p**i for i in range(e))
        self.neg=[int(np.flatnonzero(self.a[x]==0)[0]) for x in range(q)]
        self.inv=[0]+[int(np.flatnonzero(self.b[x]==1)[0]) for x in range(1,q)]
        for x in range(q):
            for y in range(q):
                for z in range(q):
                    assert self.b[x,self.b[y,z]]==self.b[self.b[x,y],z]
                    assert self.b[x,self.a[y,z]]==self.a[self.b[x,y],self.b[x,z]]
    def direction(self,x,y):
        d=tuple(int(self.a[i,self.neg[j]]) for i,j in zip(x,y))
        inv=self.inv[next(i for i in d if i)]
        return tuple(int(self.b[i,inv]) for i in d)
    def curve(self,t,d):
        out=[]; v=1
        for _ in range(d):
            v=int(self.b[v,t]); out.append(v)
        return tuple(out+[0]*(6-d))

def layout(f,name):
    q=f.q; z=(0,)*6; e=[tuple(int(i==j) for i in range(6)) for j in range(6)]
    if name=='generic':
        extra=[(1,2,3,4,5,6),(2,1,4,3,6,5),(3,5,1,6,2,4),(4,6,5,1,3,2),(5,3,6,2,4,1)]
        return [z]+e+extra[:q-6]
    if name=='moment': return [f.curve(t,6) for t in range(q)]+[e[5]]
    if name=='plane': return [f.curve(t,2) for t in range(q-3)]+e[2:]
    if name=='space3': return [f.curve(t,3) for t in range(q-2)]+e[3:]
    if name=='skew':
        a=q//2-2 if q%2==0 else q//2-1; b=q-2-a
        return [(t,0,0,0,0,0) for t in range(a)]+[(0,t,1,0,0,0) for t in range(b)]+e[3:]
    if name=='subfield': return [z]+e+[(1,1,0,0,0,0),(0,0,1,1,0,0),(0,0,0,0,1,1)][:q-6]
    raise ValueError(name)

def projective_forms(q):
    # First nonzero coefficient is 1. Each representative has q-1 lifts.
    for i in range(6):
        for lo in range(0,q**(5-i),16384):
            v=np.arange(lo,min(lo+16384,q**(5-i)),dtype=np.int32)
            A=np.zeros((len(v),6),dtype=np.int16); A[:,i]=1
            for j in range(i+1,6): A[:,j]=v//q**(5-j)%q
            yield A

def dot(f,A,d):
    out=np.zeros(len(A),dtype=np.int16)
    for i,x in enumerate(d):
        if x: out=f.a[out,f.b[A[:,i],x]]
    return out

def run(q,name,ref=None):
    f=Field(q); C=layout(f,name); assert len(C)==len(set(C))==q+1
    mult=Counter(f.direction(x,y) for x,y in combinations(C,2)); D=sorted(mult)
    k=len(D); mu=np.array([mult[v] for v in D],dtype=np.int64)
    assert sum(mu)==comb(q+1,2)
    hist=np.zeros(k+1,dtype=np.int64); hist[k]=1
    HN=np.zeros(comb(q+1,2)+1,dtype=np.int64); HN[-1]=1
    freq={n:np.zeros(k,dtype=np.int64) for n in (2,4,8)}
    num=Counter(); cubic=Counter(); reps=0
    for A in projective_forms(q):
        Z=np.array([dot(f,A,d)==0 for d in D]).T
        m=Z.sum(axis=1); N=Z@mu
        # Independent actual collision count, by equality of evaluations on points.
        values=np.array([dot(f,A,c) for c in C]).T
        NN=np.zeros(len(A),dtype=np.int64)
        for i,j in combinations(range(q+1),2): NN+=(values[:,i]==values[:,j])
        assert np.array_equal(N,NN) and np.all(m>=1)
        reps+=len(A); hist+=(q-1)*np.bincount(m,minlength=k+1)
        HN+=(q-1)*np.bincount(N,minlength=len(HN))
        for n in freq:
            mask=N<n; num[n]+=(q-1)*int(mask.sum()); freq[n]+=(q-1)*Z[mask].sum(axis=0)
        if (q,name)==(11,'space3'):
            mask=(A[:,2]!=0)&((A[:,1]**2-3*A[:,0]*A[:,2])%q==0)
            for j in m[mask]: cubic[int(j)]+=q-1
    assert reps==(q**6-1)//(q-1) and hist.sum()==HN.sum()==q**6
    p=F(1,q); mean=k*p
    m4=sum(F(int(n),q**6)*(i-mean)**4 for i,n in enumerate(hist))
    print(f'CASE q={q} layout={name} k={k} projective_forms={reps}',flush=True)
    print('HIST', ' '.join(f'{i}:{n}' for i,n in enumerate(hist) if n))
    print('PAIR_HIST', ' '.join(f'{i}:{n}' for i,n in enumerate(HN) if n))
    if ref:
        _,_,rk,t2,u2,u3,rm4=ref; assert k==rk and m4==F(rm4)
        u3p=u3-(k-3)*t2+4*u2; assert u3p>=0
        B=3*(k*p*(1-p))**2+k*p*(1-p)*(1-6*p*(1-p))
        m4p=B+36*p*p*(1-p)*(1-2*p)*t2+24*p*p*(1-p)*(1-3*p)*u2+24*p**3*(1-p)*u3p
        assert m4p==m4
        # Independent checks of raw rank input via all binomial moments.
        for j,rhs in [(2,comb(k,2)*p**2),(3,t2*p**2+(comb(k,3)-t2)*p**3),
                      (4,u2*p**2+u3*p**3+(comb(k,4)-u2-u3)*p**4)]:
            assert sum(F(int(n)*comb(i,j),q**6) for i,n in enumerate(hist))==rhs
        print(f'MOMENT t2={t2} u2={u2} u3={u3} u3prime={u3p} M4={m4} M4_clean={m4p} PASS')
    print('DIRECTIONS', ' '.join(''.join(f'{x:X}' for x in v)+f'/{mult[v]}' for v in D))
    for n,counts in freq.items():
        assert num[n]==sum(HN[:n])
        assert int(counts@mu)==sum(i*int(HN[i]) for i in range(n))
        dist=Counter(map(int,counts)); hit=k-dist.get(0,0)
        print(f'J_{n} size={num[n]} hit={hit}/{k} incidences={counts.sum()} pair_incidences={counts@mu}')
        print('  count_distribution', ' '.join(f'{a}:{b}' for a,b in sorted(dist.items())))
        print('  per_direction', ' '.join(map(str,counts)))
    if cubic:
        assert sum(cubic.values())==(q-1)*q**4 and cubic[1]==6600
        print('CUBIC_FAMILY',dict(sorted(cubic.items())), 'total',sum(cubic.values()))
        print('TAIL_qP_m_lt4',F(sum(int(x) for x in hist[:4]),q**5), 'lower',F((q-1)**2*(q-2),q**3))
    print('END',flush=True)

if __name__=='__main__':
    for r in REF: run(r[0],r[1],r)
    for name in ('moment','plane','space3'): run(13,name)
    print('ALL 22 MOMENT CHECKS AND 25 COLLISION ENUMERATIONS PASSED')
```

### `compare.py`

```python
# Direct, literal copy of the 22 source HIST lines, in source order.
from pathlib import Path
import re
REFERENCE='''1:2880 2:21672 3:27126 4:30846 5:14316 6:8436 7:8310 8:966 9:1212 10:960 11:684 12:36 13:36 15:132 16:36 28:1
1:5040 2:15120 3:31500 4:34020 5:11340 6:7980 7:7980 8:1260 9:1470 10:924 11:882 15:126 21:6 28:1
1:3672 2:23508 3:28872 4:29856 5:13224 6:8742 7:5808 8:1320 9:960 10:1056 11:282 12:72 14:180 15:72 20:24 27:1
1:2808 2:21456 3:27276 4:31140 5:14256 6:8568 7:8232 8:846 9:1248 10:876 11:666 12:36 13:54 15:138 16:30 21:18 28:1
1:4320 2:27360 3:28080 4:28920 5:13980 6:5850 7:5250 8:1560 9:1260 10:414 11:246 13:300 14:60 15:18 19:30 26:1
1:2912 2:29736 3:56140 4:61852 5:49588 6:20650 7:24668 8:6013 9:4326 10:2534 11:2422 12:441 13:336 15:266 16:245 21:14 36:1
1:5040 2:26544 3:52920 4:72408 5:35280 6:33418 7:20804 8:5460 9:2772 10:4690 11:882 12:1302 15:350 16:245 18:21 22:7 36:1
1:5376 2:40068 3:62244 4:68460 5:37170 6:22078 7:14945 8:5712 9:1890 10:1526 11:735 12:1008 13:511 15:98 18:252 19:42 25:28 33:1
1:3696 2:30492 3:52388 4:61656 5:50820 6:21658 7:25956 8:6321 9:4242 10:1974 11:1848 12:273 13:168 15:308 16:168 18:7 21:126 22:21 28:21 36:1
1:7560 2:51240 3:66990 4:60060 5:38220 6:17920 7:11760 8:2520 9:840 10:2688 11:1722 13:70 15:28 16:420 17:70 23:35 31:1
1:9072 2:54432 3:75096 4:60186 5:23688 6:19908 7:9114 8:6426 9:504 10:1890 11:756 12:630 14:273 15:42 16:70 18:42 22:14 30:1
1:2392 2:35128 3:93768 4:113232 5:117440 6:54608 7:58576 8:24704 9:12376 10:7872 11:5928 12:2512 13:1272 14:200 15:496 16:744 17:56 18:64 21:56 22:16 45:1
1:4680 2:26208 3:104608 4:110736 5:113624 6:58656 7:55008 8:25680 9:14816 10:6016 11:4912 12:3744 13:1096 14:56 15:736 16:736 17:16 18:72 21:32 24:8 45:1
1:11232 2:54864 3:129936 4:124704 5:105024 6:46152 7:29424 8:16128 9:3600 10:5424 11:1560 12:800 15:1472 16:672 18:32 22:336 23:48 30:32 39:1
1:3168 2:35424 3:86640 4:113616 5:121128 6:57000 7:62256 8:23616 9:12528 10:8256 11:3648 12:2000 13:864 14:240 15:144 16:144 17:24 18:16 21:336 22:168 24:8 28:168 29:24 36:24 45:1
1:8160 2:74256 3:132624 4:116368 5:101624 6:45528 7:25016 8:10896 9:6120 10:4752 11:3384 12:288 13:688 14:656 15:168 16:480 17:160 19:32 21:168 22:24 23:24 29:24 38:1
1:10368 2:63360 3:122496 4:133632 5:88704 6:47280 7:31392 8:18432 9:4080 10:5784 11:2472 12:560 13:1824 14:240 15:240 16:168 17:240 18:96 24:72 39:1
1:1450 2:33540 3:161350 4:282310 5:371860 6:305430 7:218800 8:175960 9:82360 10:60890 11:28820 12:22990 13:11530 14:5390 15:1630 16:3940 17:1920 18:440 19:350 20:20 21:250 22:210 23:40 24:40 25:20 28:10 30:10 66:1
1:2760 2:27060 3:173150 4:279720 5:363170 6:304540 7:226260 8:171810 9:86740 10:60950 11:27560 12:20890 13:13070 14:4170 15:2000 16:3960 17:2510 18:620 19:230 21:90 22:140 23:60 25:100 66:1
1:32280 2:185100 3:369180 4:440880 5:324960 6:202030 7:111810 8:55520 9:18960 10:9360 11:9680 12:6240 13:270 14:360 15:280 17:10 19:2880 20:1080 22:40 28:540 29:60 38:40 49:1
1:7200 2:64080 3:133440 4:220800 5:355920 6:330980 7:271800 8:183360 9:92520 10:66150 11:16800 12:15300 13:8160 14:2280 15:100 16:1080 17:60 18:200 36:720 37:270 39:10 45:270 46:30 55:30 66:1
1:17280 2:142020 3:343740 4:400380 5:364170 6:240240 7:139790 8:61110 9:18400 10:10040 11:12650 12:8580 13:7750 14:720 15:360 16:990 17:640 19:910 20:370 22:720 23:320 25:10 27:40 31:270 32:30 41:30 52:1'''
s=Path(__file__).with_name('raw.log').read_text()
rows=re.findall(r'^HIST (.*)$',s,re.M)
assert len(rows)==25 and len(REFERENCE.splitlines())==22
for i,(a,b) in enumerate(zip(REFERENCE.splitlines(),rows),1):
    assert a==b,(i,a,b)
    print(f'REFERENCE_HIST {i} exact match')
for b in s.split('CASE ')[1:]:
    h=b.splitlines()[0]; q=int(re.search(r'q=(\d+)',h)[1]); name=re.search(r'layout=(\w+)',h)[1]
    if name not in ('space3','skew','plane'):continue
    d=[x.split('/')[0] for x in re.search(r'^DIRECTIONS (.*)$',b,re.M)[1].split()]; dim=2 if name=='plane' else 3
    print(f'CORE q={q} layout={name} k_core={sum(v[dim:]=="0"*(6-dim) for v in d)}',end=' ')
    for N,ln in zip((2,4,8),re.findall(r'^  per_direction (.*)$',b,re.M)):
        a=list(map(int,ln.split())); core=[n for v,n in zip(d,a) if v[dim:]=='0'*(6-dim)]
        print(f'J_{N}: hit={sum(n>0 for n in core)} incidences={sum(core)}/{sum(a)}',end='; ')
    print()
print('ALL 22 SOURCE HISTOGRAMS EXACTLY REPRODUCED')
```

### `raw.log`

```text
CASE q=7 layout=generic k=28 projective_forms=19608
HIST 1:2880 2:21672 3:27126 4:30846 5:14316 6:8436 7:8310 8:966 9:1212 10:960 11:684 12:36 13:36 15:132 16:36 28:1
PAIR_HIST 1:2880 2:21672 3:27126 4:30846 5:14316 6:8436 7:8310 8:966 9:1212 10:960 11:684 12:36 13:36 15:132 16:36 28:1
MOMENT t2=56 u2=0 u3=1612 u3prime=212 M4=177864/2401 M4_clean=177864/2401 PASS
DIRECTIONS 000001/1 000010/1 000016/1 000100/1 000106/1 000160/1 001000/1 001006/1 001060/1 001600/1 010000/1 010006/1 010060/1 010600/1 015263/1 016000/1 100000/1 100006/1 100060/1 100600/1 106000/1 113456/1 122456/1 123356/1 123446/1 123455/1 123456/1 160000/1
J_2 size=2880 hit=28/28 incidences=2880 pair_incidences=2880
  count_distribution 72:2 90:4 96:9 108:4 120:9
  per_direction 90 108 120 120 96 96 96 120 72 120 120 108 96 72 90 96 96 90 108 120 96 108 120 96 120 96 90 120
J_4 size=51678 hit=28/28 incidences=127602 pair_incidences=127602
  count_distribution 4464:4 4470:1 4524:2 4560:4 4572:8 4584:4 4590:2 4620:2 4656:1
  per_direction 4464 4584 4572 4572 4560 4524 4560 4572 4620 4656 4572 4584 4470 4620 4464 4524 4590 4464 4584 4572 4560 4584 4572 4560 4572 4590 4464 4572
J_8 size=113586 hit=28/28 incidences=431352 pair_incidences=431352
  count_distribution 15318:1 15354:1 15372:4 15390:2 15396:4 15414:6 15420:4 15432:2 15450:4
  per_direction 15372 15396 15450 15414 15420 15390 15420 15414 15432 15354 15450 15396 15318 15432 15372 15390 15414 15372 15396 15414 15420 15396 15414 15420 15450 15414 15372 15450
END
CASE q=7 layout=moment k=28 projective_forms=19608
HIST 1:5040 2:15120 3:31500 4:34020 5:11340 6:7980 7:7980 8:1260 9:1470 10:924 11:882 15:126 21:6 28:1
PAIR_HIST 1:5040 2:15120 3:31500 4:34020 5:11340 6:7980 7:7980 8:1260 9:1470 10:924 11:882 15:126 21:6 28:1
MOMENT t2=56 u2=0 u3=1610 u3prime=210 M4=3624/49 M4_clean=3624/49 PASS
DIRECTIONS 000001/1 101010/1 102040/1 104020/1 110660/1 111110/1 111111/1 113540/1 120650/1 124120/1 124124/1 125510/1 130130/1 132640/1 132645/1 136220/1 140630/1 142140/1 142142/1 146520/1 150150/1 154620/1 154623/1 155210/1 160160/1 161610/1 161616/1 163240/1
J_2 size=5040 hit=7/28 incidences=5040 pair_incidences=5040
  count_distribution 0:21 720:7
  per_direction 720 0 0 0 0 0 720 0 0 0 720 0 0 0 720 0 0 0 720 0 0 0 720 0 0 0 720 0
J_4 size=51660 hit=28/28 incidences=129780 pair_incidences=129780
  count_distribution 3960:7 4860:21
  per_direction 3960 4860 4860 4860 4860 4860 3960 4860 4860 4860 3960 4860 4860 4860 3960 4860 4860 4860 3960 4860 4860 4860 3960 4860 4860 4860 3960 4860
J_8 size=112980 hit=28/28 incidences=426300 pair_incidences=426300
  count_distribution 15180:7 15240:21
  per_direction 15180 15240 15240 15240 15240 15240 15180 15240 15240 15240 15180 15240 15240 15240 15180 15240 15240 15240 15180 15240 15240 15240 15180 15240 15240 15240 15180 15240
END
CASE q=7 layout=plane k=27 projective_forms=19608
HIST 1:3672 2:23508 3:28872 4:29856 5:13224 6:8742 7:5808 8:1320 9:960 10:1056 11:282 12:72 14:180 15:72 20:24 27:1
PAIR_HIST 1:2952 2:22068 3:27792 4:29736 5:14784 6:7782 7:8088 8:960 9:1320 10:936 11:840 12:42 13:72 15:204 16:48 21:24 28:1
MOMENT t2=62 u2=5 u3=1819 u3prime=351 M4=28746/343 M4_clean=28746/343 PASS
DIRECTIONS 000001/1 000010/1 000016/1 000100/1 000106/1 000160/1 001000/1 001006/1 001060/1 001600/1 110000/1 110006/1 110060/1 110600/1 116000/1 120000/1 120003/1 120030/1 120300/1 123000/1 130000/2 130002/1 130020/1 130200/1 132000/1 140000/1 150000/1
J_2 size=2952 hit=26/27 incidences=2952 pair_incidences=2952
  count_distribution 0:1 108:22 144:4
  per_direction 108 108 108 108 108 108 108 108 108 108 144 108 108 108 108 144 108 108 108 108 0 108 108 108 108 144 144
J_4 size=52812 hit=27/27 incidences=127584 pair_incidences=130464
  count_distribution 2880:1 4626:16 4752:6 5544:4
  per_direction 4626 4626 4752 4626 4752 4752 4626 4752 4752 4752 5544 4626 4626 4626 4626 5544 4626 4626 4626 4626 2880 4626 4626 4626 4626 5544 5544
J_8 size=113202 hit=27/27 incidences=412596 pair_incidences=426636
  count_distribution 14040:1 15084:4 15372:16 15378:6
  per_direction 15372 15372 15378 15372 15378 15378 15372 15378 15378 15378 15084 15372 15372 15372 15372 15084 15372 15372 15372 15372 14040 15372 15372 15372 15372 15084 15084
END
CASE q=7 layout=space3 k=28 projective_forms=19608
HIST 1:2808 2:21456 3:27276 4:31140 5:14256 6:8568 7:8232 8:846 9:1248 10:876 11:666 12:36 13:54 15:138 16:30 21:18 28:1
PAIR_HIST 1:2808 2:21456 3:27276 4:31140 5:14256 6:8568 7:8232 8:846 9:1248 10:876 11:666 12:36 13:54 15:138 16:30 21:18 28:1
MOMENT t2=62 u2=2 u3=1901 u3prime=359 M4=206664/2401 M4_clean=206664/2401 PASS
DIRECTIONS 000001/1 000010/1 000016/1 000100/1 000106/1 000160/1 102000/1 111000/1 111006/1 111060/1 111600/1 124000/1 124003/1 124030/1 124300/1 130000/1 132000/1 132002/1 132020/1 132200/1 142000/1 142005/1 142050/1 142500/1 146000/1 150000/1 155000/1 160000/1
J_2 size=2808 hit=28/28 incidences=2808 pair_incidences=2808
  count_distribution 72:3 96:18 108:4 144:3
  per_direction 96 96 96 96 96 96 108 108 96 96 96 144 96 96 96 72 108 96 96 96 72 96 96 96 144 108 72 144
J_4 size=51540 hit=28/28 incidences=127548 pair_incidences=127548
  count_distribution 4284:3 4500:9 4572:6 4626:4 4644:3 4680:2 4968:1
  per_direction 4572 4572 4500 4572 4500 4500 4626 4626 4500 4500 4500 4680 4644 4644 4644 4284 4626 4500 4500 4500 4284 4572 4572 4572 4968 4626 4284 4680
J_8 size=113736 hit=28/28 incidences=432420 pair_incidences=432420
  count_distribution 15156:1 15348:2 15372:4 15444:6 15462:6 15480:6 15588:3
  per_direction 15462 15462 15444 15462 15444 15444 15372 15372 15480 15480 15480 15348 15444 15444 15444 15588 15372 15480 15480 15480 15588 15462 15462 15462 15156 15372 15588 15348
END
CASE q=7 layout=skew k=26 projective_forms=19608
HIST 1:4320 2:27360 3:28080 4:28920 5:13980 6:5850 7:5250 8:1560 9:1260 10:414 11:246 13:300 14:60 15:18 19:30 26:1
PAIR_HIST 1:3600 2:23760 3:27000 4:29520 5:11880 6:8400 7:8400 8:810 9:1110 10:1584 11:1080 12:30 13:66 15:318 16:60 21:30 28:1
MOMENT t2=60 u2=5 u3=1675 u3prime=315 M4=26868/343 M4_clean=26868/343 PASS
DIRECTIONS 000001/1 000010/1 000016/1 000100/1 000106/1 000160/1 001000/1 001006/1 001060/1 001600/1 010000/3 011000/1 011006/1 011060/1 011600/1 014000/1 014003/1 014030/1 014300/1 100000/1 100006/1 100060/1 100600/1 106000/1 156000/1 166000/1
J_2 size=3600 hit=25/26 incidences=3600 pair_incidences=3600
  count_distribution 0:1 144:25
  per_direction 144 144 144 144 144 144 144 144 144 144 0 144 144 144 144 144 144 144 144 144 144 144 144 144 144 144
J_4 size=54360 hit=26/26 incidences=130680 pair_incidences=132120
  count_distribution 720:1 4680:10 5544:15
  per_direction 4680 4680 4680 4680 4680 4680 5544 5544 5544 5544 720 5544 5544 5544 5544 5544 5544 5544 5544 4680 4680 4680 4680 5544 5544 5544
J_8 size=112560 hit=26/26 incidences=392760 pair_incidences=418800
  count_distribution 13020:1 15084:15 15348:10
  per_direction 15348 15348 15348 15348 15348 15348 15084 15084 15084 15084 13020 15084 15084 15084 15084 15084 15084 15084 15084 15348 15348 15348 15348 15084 15084 15084
END
CASE q=8 layout=generic k=36 projective_forms=37449
HIST 1:2912 2:29736 3:56140 4:61852 5:49588 6:20650 7:24668 8:6013 9:4326 10:2534 11:2422 12:441 13:336 15:266 16:245 21:14 36:1
PAIR_HIST 1:2912 2:29736 3:56140 4:61852 5:49588 6:20650 7:24668 8:6013 9:4326 10:2534 11:2422 12:441 13:336 15:266 16:245 21:14 36:1
MOMENT t2=84 u2=0 u3=3171 u3prime=399 M4=24381/256 M4_clean=24381/256 PASS
DIRECTIONS 000001/1 000010/1 000011/1 000100/1 000101/1 000110/1 001000/1 001001/1 001010/1 001100/1 010000/1 010001/1 010010/1 010100/1 011000/1 014273/1 100000/1 100001/1 100010/1 100100/1 101000/1 102437/1 110000/1 114411/1 122456/1 123446/1 123456/1 123457/1 123556/1 133456/1 152137/1 152432/1 152437/1 152467/1 157437/1 165123/1
J_2 size=2912 hit=36/36 incidences=2912 pair_incidences=2912
  count_distribution 42:2 56:7 70:4 84:10 98:10 112:3
  per_direction 98 98 56 84 84 98 84 98 84 84 98 56 84 98 84 112 98 84 56 84 98 112 84 112 98 70 56 70 42 56 98 70 56 70 42 56
J_4 size=88788 hit=36/36 incidences=230804 pair_incidences=230804
  count_distribution 6328:4 6342:2 6356:5 6370:3 6412:3 6426:3 6440:4 6454:2 6468:6 6482:4
  per_direction 6468 6468 6426 6482 6440 6342 6482 6342 6440 6356 6454 6412 6328 6356 6482 6468 6454 6328 6412 6482 6356 6468 6370 6412 6356 6440 6426 6370 6468 6328 6356 6440 6426 6370 6468 6328
J_8 size=245546 hit=36/36 incidences=1022728 pair_incidences=1022728
  count_distribution 28252:1 28266:1 28315:2 28371:2 28378:2 28385:4 28392:5 28399:2 28406:3 28420:2 28441:2 28448:2 28462:2 28469:2 28518:2 28525:2
  per_direction 28399 28399 28252 28378 28448 28385 28378 28385 28448 28392 28525 28392 28462 28469 28406 28392 28525 28462 28392 28406 28469 28392 28406 28266 28371 28385 28518 28441 28315 28420 28371 28385 28518 28441 28315 28420
END
CASE q=8 layout=moment k=36 projective_forms=37449
HIST 1:5040 2:26544 3:52920 4:72408 5:35280 6:33418 7:20804 8:5460 9:2772 10:4690 11:882 12:1302 15:350 16:245 18:21 22:7 36:1
PAIR_HIST 1:5040 2:26544 3:52920 4:72408 5:35280 6:33418 7:20804 8:5460 9:2772 10:4690 11:882 12:1302 15:350 16:245 18:21 22:7 36:1
MOMENT t2=84 u2=0 u3=3255 u3prime=483 M4=25263/256 M4_clean=25263/256 PASS
DIRECTIONS 000001/1 111110/1 111111/1 113175/1 115137/1 117153/1 121332/1 122313/1 124362/1 124367/1 127346/1 134431/1 135472/1 135474/1 136466/1 137425/1 141554/1 143562/1 144515/1 146523/1 146524/1 152622/1 153647/1 156651/1 157634/1 157636/1 161776/1 162745/1 162746/1 165724/1 166717/1 172271/1 173252/1 173256/1 174244/1 175263/1
J_2 size=5040 hit=8/36 incidences=5040 pair_incidences=5040
  count_distribution 0:28 616:6 672:2
  per_direction 672 672 0 0 0 0 0 0 616 0 0 0 0 616 0 0 0 0 0 0 616 0 0 0 0 616 0 0 616 0 0 0 616 0 0 0
J_4 size=84504 hit=36/36 incidences=216888 pair_incidences=216888
  count_distribution 5656:15 5684:12 5880:1 7140:2 7280:6
  per_direction 7140 7140 5880 5656 5656 5656 5684 5684 7280 5656 5656 5684 5656 7280 5684 5656 5684 5656 5684 5656 7280 5684 5656 5684 5656 7280 5684 5656 7280 5656 5684 5684 7280 5656 5684 5656
J_8 size=246414 hit=36/36 incidences=1029056 pair_incidences=1029056
  count_distribution 28252:12 28266:4 28378:12 29512:6 29680:2
  per_direction 29680 29680 28266 28266 28266 28266 28252 28252 29512 28378 28378 28252 28378 29512 28252 28378 28252 28378 28252 28378 29512 28252 28378 28252 28378 29512 28252 28378 29512 28378 28252 28252 29512 28378 28252 28378
END
CASE q=8 layout=plane k=33 projective_forms=37449
HIST 1:5376 2:40068 3:62244 4:68460 5:37170 6:22078 7:14945 8:5712 9:1890 10:1526 11:735 12:1008 13:511 15:98 18:252 19:42 25:28 33:1
PAIR_HIST 1:2856 2:29988 3:58464 4:60480 5:52920 6:18508 7:21980 8:5985 9:3612 10:2282 11:2520 12:441 13:336 15:868 16:553 18:28 21:252 22:42 28:28 36:1
MOMENT t2=109 u2=35 u3=4189 u3prime=1059 M4=537285/4096 M4_clean=537285/4096 PASS
DIRECTIONS 000001/1 000010/1 000011/1 000100/1 000101/1 000110/1 001000/1 001001/1 001010/1 001100/1 110000/2 110001/1 110010/1 110100/1 111000/1 120000/2 120005/1 120050/1 120500/1 125000/1 130000/2 130006/1 130060/1 130600/1 136000/1 140000/1 140007/1 140070/1 140700/1 147000/1 150000/1 160000/1 170000/1
J_2 size=2856 hit=30/33 incidences=2856 pair_incidences=2856
  count_distribution 0:3 84:26 168:4
  per_direction 84 84 84 84 84 84 84 84 84 84 0 84 84 84 84 0 84 84 84 84 0 84 84 84 84 168 84 84 84 84 168 168 168
J_4 size=91308 hit=33/33 incidences=223104 pair_incidences=238224
  count_distribution 5040:3 5544:4 6552:16 6720:6 10164:4
  per_direction 6552 6552 6720 6552 6720 6720 6552 6720 6720 6720 5040 6552 6552 6552 6552 5040 6552 6552 6552 6552 5040 6552 6552 6552 6552 10164 5544 5544 5544 5544 10164 10164 10164
J_8 size=245196 hit=33/33 incidences=933002 pair_incidences=1009652
  count_distribution 25550:3 27818:4 28280:6 28644:16 29274:4
  per_direction 28644 28644 28280 28644 28280 28280 28644 28280 28280 28280 25550 28644 28644 28644 28644 25550 28644 28644 28644 28644 25550 28644 28644 28644 28644 27818 29274 29274 29274 29274 27818 27818 27818
END
CASE q=8 layout=space3 k=36 projective_forms=37449
HIST 1:3696 2:30492 3:52388 4:61656 5:50820 6:21658 7:25956 8:6321 9:4242 10:1974 11:1848 12:273 13:168 15:308 16:168 18:7 21:126 22:21 28:21 36:1
PAIR_HIST 1:3696 2:30492 3:52388 4:61656 5:50820 6:21658 7:25956 8:6321 9:4242 10:1974 11:1848 12:273 13:168 15:308 16:168 18:7 21:126 22:21 28:21 36:1
MOMENT t2=103 u2=6 u3=4812 u3prime=1437 M4=74781/512 M4_clean=74781/512 PASS
DIRECTIONS 000001/1 000010/1 000011/1 000100/1 000101/1 000110/1 111000/1 111001/1 111010/1 111100/1 113000/1 117000/1 124000/1 124005/1 124050/1 124500/1 127000/1 135000/1 135006/1 135060/1 135600/1 137000/1 143000/1 146000/1 146007/1 146070/1 146700/1 153000/1 157000/1 157002/1 157020/1 157200/1 161000/1 166000/1 172000/1 174000/1
J_2 size=3696 hit=30/36 incidences=3696 pair_incidences=3696
  count_distribution 0:6 84:9 140:21
  per_direction 140 140 140 140 140 140 84 140 140 140 84 84 0 140 140 140 0 84 140 140 140 84 0 0 140 140 140 84 84 140 140 140 0 0 84 84
J_4 size=86576 hit=36/36 incidences=221844 pair_incidences=221844
  count_distribution 5124:6 5964:6 6216:3 6244:3 6552:18
  per_direction 6552 6552 6244 6552 6244 6244 6216 6552 6552 6552 6216 6216 5124 6552 6552 6552 5124 5964 6552 6552 6552 5964 5124 5124 6552 6552 6552 5964 5964 6552 6552 6552 5124 5124 5964 5964
J_8 size=246666 hit=36/36 incidences=1034208 pair_incidences=1034208
  count_distribution 28350:3 28434:18 28854:3 28994:6 29470:6
  per_direction 28434 28434 28350 28434 28350 28350 28854 28434 28434 28434 28854 28854 29470 28434 28434 28434 29470 28994 28434 28434 28434 28994 29470 29470 28434 28434 28434 28994 28994 28434 28434 28434 29470 29470 28994 28994
END
CASE q=8 layout=skew k=31 projective_forms=37449
HIST 1:7560 2:51240 3:66990 4:60060 5:38220 6:17920 7:11760 8:2520 9:840 10:2688 11:1722 13:70 15:28 16:420 17:70 23:35 31:1
PAIR_HIST 1:5040 2:42840 3:63840 4:57960 5:33600 6:14140 7:19320 8:4830 9:2940 10:5208 11:6720 12:840 13:840 15:2128 16:1302 18:70 21:420 22:70 28:35 36:1
MOMENT t2=100 u2=25 u3=3555 u3prime=855 M4=461881/4096 M4_clean=461881/4096 PASS
DIRECTIONS 000001/1 000010/1 000011/1 000100/1 000101/1 000110/1 001000/1 001001/1 001010/1 001100/1 010000/6 011000/1 011001/1 011010/1 011100/1 015000/1 015005/1 015050/1 015500/1 016000/1 016006/1 016060/1 016600/1 100000/1 100001/1 100010/1 100100/1 101000/1 111000/1 121000/1 131000/1
J_2 size=5040 hit=30/31 incidences=5040 pair_incidences=5040
  count_distribution 0:1 168:30
  per_direction 168 168 168 168 168 168 168 168 168 168 0 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168 168
J_4 size=111720 hit=30/31 incidences=282240 pair_incidences=282240
  count_distribution 0:1 7896:10 10164:20
  per_direction 7896 7896 7896 7896 7896 7896 10164 10164 10164 10164 0 10164 10164 10164 10164 10164 10164 10164 10164 10164 10164 10164 10164 7896 7896 7896 7896 10164 10164 10164 10164
J_8 size=236740 hit=31/31 incidences=847560 pair_incidences=902160
  count_distribution 10920:1 27818:20 28028:10
  per_direction 28028 28028 28028 28028 28028 28028 27818 27818 27818 27818 10920 27818 27818 27818 27818 27818 27818 27818 27818 27818 27818 27818 27818 28028 28028 28028 28028 27818 27818 27818 27818
END
CASE q=8 layout=subfield k=30 projective_forms=37449
HIST 1:9072 2:54432 3:75096 4:60186 5:23688 6:19908 7:9114 8:6426 9:504 10:1890 11:756 12:630 14:273 15:42 16:70 18:42 22:14 30:1
PAIR_HIST 1:3024 2:39312 3:60480 4:52920 5:43848 6:15750 7:24024 8:8064 9:5166 10:3318 11:2520 12:1386 13:1260 15:84 16:735 18:147 21:42 22:49 28:14 36:1
MOMENT t2=84 u2=0 u3=2746 u3prime=478 M4=43029/512 M4_clean=43029/512 PASS
DIRECTIONS 000001/1 000010/1 000011/1 000100/2 000101/1 000110/1 001000/2 001001/1 001010/1 001100/2 001101/1 001110/1 010000/2 010001/1 010010/1 010100/1 011000/1 011100/1 100000/2 100001/1 100010/1 100100/1 101000/1 101100/1 110000/2 110001/1 110010/1 110100/1 111000/1 111100/1
J_2 size=3024 hit=9/30 incidences=3024 pair_incidences=3024
  count_distribution 0:21 336:9
  per_direction 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 336 336 336 0 0 0 336 336 336 0 0 0 336 336 336
J_4 size=102816 hit=30/30 incidences=235872 pair_incidences=263088
  count_distribution 4536:6 6048:1 8568:12 9072:11
  per_direction 9072 9072 6048 4536 8568 8568 4536 8568 8568 4536 8568 8568 4536 8568 8568 9072 9072 9072 4536 8568 8568 9072 9072 9072 4536 8568 8568 9072 9072 9072
J_8 size=239358 hit=30/30 incidences=805728 pair_incidences=956676
  count_distribution 25158:6 26712:2 27174:9 27384:12 28182:1
  per_direction 26712 26712 28182 25158 27384 27384 25158 27384 27384 25158 27384 27384 25158 27384 27384 27174 27174 27174 25158 27384 27384 27174 27174 27174 25158 27384 27384 27174 27174 27174
END
CASE q=9 layout=generic k=45 projective_forms=66430
HIST 1:2392 2:35128 3:93768 4:113232 5:117440 6:54608 7:58576 8:24704 9:12376 10:7872 11:5928 12:2512 13:1272 14:200 15:496 16:744 17:56 18:64 21:56 22:16 45:1
PAIR_HIST 1:2392 2:35128 3:93768 4:113232 5:117440 6:54608 7:58576 8:24704 9:12376 10:7872 11:5928 12:2512 13:1272 14:200 15:496 16:744 17:56 18:64 21:56 22:16 45:1
MOMENT t2=120 u2=0 u3=5731 u3prime=691 M4=258424/2187 M4_clean=258424/2187 PASS
DIRECTIONS 000001/1 000010/1 000012/1 000100/1 000102/1 000120/1 001000/1 001002/1 001020/1 001200/1 010000/1 010002/1 010020/1 010200/1 012000/1 016873/1 100000/1 100002/1 100020/1 100200/1 102000/1 108637/1 113456/1 114365/1 114786/1 114837/1 120000/1 121248/1 123356/1 123446/1 123456/1 123458/1 125456/1 126637/1 128637/1 128638/1 128647/1 128737/1 140237/1 146231/1 146237/1 146267/1 146537/1 152172/1 176237/1
J_2 size=2392 hit=45/45 incidences=2392 pair_incidences=2392
  count_distribution 16:1 24:2 32:6 40:3 48:14 56:7 64:3 72:3 80:2 88:2 96:1 112:1
  per_direction 48 48 32 48 48 48 32 48 48 64 56 72 64 48 88 56 48 56 48 32 24 56 56 56 32 48 80 48 40 56 48 32 16 40 80 32 24 64 40 48 88 112 72 96 72
J_4 size=131288 hit=45/45 incidences=353952 pair_incidences=353952
  count_distribution 7472:1 7600:1 7616:1 7712:2 7728:1 7736:1 7752:1 7760:1 7776:1 7784:2 7792:2 7800:2 7816:1 7824:2 7840:1 7848:2 7856:1 7864:2 7880:2 7896:2 7904:1 7912:1 7928:1 7944:1 8000:3 8008:3 8024:1 8032:2 8080:1 8104:1 8216:1
  per_direction 7928 7848 7752 7760 7792 7880 7728 7864 7824 8008 7944 7856 7776 8000 8080 8024 7840 7896 7912 7784 7864 8032 7736 7792 8008 7896 7616 8000 7880 7904 7800 7712 7848 7712 8104 7824 8000 8008 8216 7784 8032 7600 7472 7800 7816
J_8 size=475144 hit=45/45 incidences=2131760 pair_incidences=2131760
  count_distribution 46960:1 47000:1 47192:2 47224:3 47256:2 47272:2 47280:1 47296:1 47304:1 47312:1 47320:2 47344:3 47360:2 47376:1 47384:2 47392:2 47400:2 47408:1 47416:1 47424:1 47456:1 47464:1 47472:1 47488:1 47520:2 47528:1 47536:1 47584:2 47592:1 47664:1 47720:1
  per_direction 47392 47312 47296 47464 47192 47224 47376 47192 47344 46960 47344 47304 47416 47720 47392 47520 47256 47584 47408 47488 47528 47344 47592 47272 47000 47360 47456 47224 47280 47384 47400 47384 47360 47584 47256 47400 47320 47320 47272 47424 47472 47536 47664 47224 47520
END
CASE q=9 layout=moment k=45 projective_forms=66430
HIST 1:4680 2:26208 3:104608 4:110736 5:113624 6:58656 7:55008 8:25680 9:14816 10:6016 11:4912 12:3744 13:1096 14:56 15:736 16:736 17:16 18:72 21:32 24:8 45:1
PAIR_HIST 1:4680 2:26208 3:104608 4:110736 5:113624 6:58656 7:55008 8:25680 9:14816 10:6016 11:4912 12:3744 13:1096 14:56 15:736 16:736 17:16 18:72 21:32 24:8 45:1
MOMENT t2=120 u2=0 u3=5687 u3prime=647 M4=255608/2187 M4_clean=255608/2187 PASS
DIRECTIONS 000001/1 101010/1 102010/1 103020/1 106020/1 111110/1 111111/1 112022/1 113843/1 116576/1 121210/1 121212/1 122021/1 123446/1 126773/1 131026/1 132613/1 132616/1 133471/1 136542/1 141187/1 142655/1 143014/1 146723/1 146728/1 151258/1 152684/1 153823/1 153827/1 156015/1 161023/1 162313/1 162316/1 163872/1 166741/1 171154/1 172388/1 173425/1 173426/1 176017/1 181285/1 182357/1 183018/1 186524/1 186526/1
J_2 size=4680 hit=9/45 incidences=4680 pair_incidences=4680
  count_distribution 0:36 264:1 520:4 584:4
  per_direction 264 0 0 0 0 584 0 0 0 0 584 0 0 0 0 0 0 584 0 0 0 0 0 520 0 0 0 520 0 0 0 584 0 0 0 0 0 0 520 0 0 0 0 0 520
J_4 size=135496 hit=45/45 incidences=370920 pair_incidences=370920
  count_distribution 7816:4 7928:4 7944:1 8112:2 8208:2 8232:4 8256:4 8336:1 8352:4 8376:4 8384:4 8392:4 8400:4 8464:1 8496:2
  per_direction 7944 8464 8336 8208 8208 7816 8112 8384 8256 8256 7816 8112 8384 8256 8256 8384 8496 7816 8232 8232 8392 8376 8352 7928 8400 8392 8376 7928 8400 8352 8384 7816 8496 8232 8232 8392 8376 8400 7928 8352 8392 8376 8352 8400 7928
J_8 size=473520 hit=45/45 incidences=2118976 pair_incidences=2118976
  count_distribution 46768:1 46904:2 46928:1 46936:2 46944:6 46960:4 47024:4 47064:4 47088:1 47096:4 47160:2 47184:4 47248:4 47304:2 47344:2 47464:2
  per_direction 46768 46928 47088 47344 47344 47304 46904 46936 47248 47248 47304 46904 46936 47248 47248 46944 47160 47464 47064 47064 47096 46960 46944 47024 47184 47096 46960 47024 47184 46944 46944 47464 47160 47064 47064 47096 46960 47184 47024 46944 47096 46960 46944 47184 47024
END
CASE q=9 layout=plane k=39 projective_forms=66430
HIST 1:11232 2:54864 3:129936 4:124704 5:105024 6:46152 7:29424 8:16128 9:3600 10:5424 11:1560 12:800 15:1472 16:672 18:32 22:336 23:48 30:32 39:1
PAIR_HIST 1:2592 2:37584 3:101856 4:113184 5:115824 6:55080 7:49152 8:25632 9:8112 10:11184 11:960 12:2592 13:432 14:576 15:1728 16:2016 17:240 18:224 21:1352 22:672 24:32 28:336 29:48 36:32 45:1
MOMENT t2=184 u2=126 u3=8793 u3prime=2673 M4=5480/27 M4_clean=5480/27 PASS
DIRECTIONS 000001/1 000010/1 000012/1 000100/1 000102/1 000120/1 001000/1 001002/1 001020/1 001200/1 100000/1 110000/1 110002/1 110020/1 110200/1 112000/1 120000/1 120001/1 120010/1 120100/1 121000/1 130000/3 130003/1 130030/1 130300/1 133000/1 140000/3 140007/1 140070/1 140700/1 147000/1 150000/3 150008/1 150080/1 150800/1 158000/1 160000/1 170000/1 180000/1
J_2 size=2592 hit=36/39 incidences=2592 pair_incidences=2592
  count_distribution 0:3 48:30 192:6
  per_direction 48 48 48 48 48 48 48 48 48 48 192 192 48 48 48 48 192 48 48 48 48 0 48 48 48 48 0 48 48 48 48 0 48 48 48 48 192 192 192
J_4 size=142032 hit=39/39 incidences=366048 pair_incidences=383328
  count_distribution 2880:3 8112:6 8616:24 16992:6
  per_direction 8616 8616 8112 8616 8112 8112 8616 8112 8112 8112 16992 16992 8616 8616 8616 8616 16992 8616 8616 8616 8616 2880 8616 8616 8616 8616 2880 8616 8616 8616 8616 2880 8616 8616 8616 8616 16992 16992 16992
J_8 size=475272 hit=39/39 incidences=1855008 pair_incidences=2089728
  count_distribution 39120:3 46632:6 48016:24 50912:6
  per_direction 48016 48016 46632 48016 46632 46632 48016 46632 46632 46632 50912 50912 48016 48016 48016 48016 50912 48016 48016 48016 48016 39120 48016 48016 48016 48016 39120 48016 48016 48016 48016 39120 48016 48016 48016 48016 50912 50912 50912
END
CASE q=9 layout=space3 k=45 projective_forms=66430
HIST 1:3168 2:35424 3:86640 4:113616 5:121128 6:57000 7:62256 8:23616 9:12528 10:8256 11:3648 12:2000 13:864 14:240 15:144 16:144 17:24 18:16 21:336 22:168 24:8 28:168 29:24 36:24 45:1
PAIR_HIST 1:3168 2:35424 3:86640 4:113616 5:121128 6:57000 7:62256 8:23616 9:12528 10:8256 11:3648 12:2000 13:864 14:240 15:144 16:144 17:24 18:16 21:336 22:168 24:8 28:168 29:24 36:24 45:1
MOMENT t2=204 u2=42 u3=13722 u3prime=5322 M4=209128/729 M4_clean=209128/729 PASS
DIRECTIONS 000001/1 000010/1 000012/1 000100/1 000102/1 000120/1 101000/1 102000/1 111000/1 111002/1 111020/1 111200/1 113000/1 121000/1 121001/1 121010/1 121100/1 126000/1 132000/1 132003/1 132030/1 132300/1 133000/1 136000/1 142000/1 143000/1 146000/1 146007/1 146070/1 146700/1 152000/1 153000/1 153008/1 153080/1 153800/1 156000/1 161000/1 162000/1 162006/1 162060/1 162600/1 171000/1 176000/1 181000/1 183000/1
J_2 size=3168 hit=39/45 incidences=3168 pair_incidences=3168
  count_distribution 0:6 48:12 96:27
  per_direction 96 96 96 96 96 96 96 48 0 96 96 96 48 0 96 96 96 48 96 96 96 96 0 0 48 48 48 96 96 96 48 48 96 96 96 48 96 48 96 96 96 0 48 0 48
J_4 size=125232 hit=45/45 incidences=333936 pair_incidences=333936
  count_distribution 6144:4 6240:2 6600:6 6960:1 7272:6 7440:3 7584:3 7800:12 8088:6 9744:2
  per_direction 8088 8088 7440 8088 7440 7440 9744 7272 6144 7800 7800 7800 7272 6144 7800 7800 7800 7272 6960 8088 8088 8088 6240 6240 6600 6600 6600 7800 7800 7800 6600 6600 7800 7800 7800 6600 9744 7272 7584 7584 7584 6144 7272 6144 7272
J_8 size=479232 hit=45/45 incidences=2171832 pair_incidences=2171832
  count_distribution 47256:3 47400:12 47616:6 47808:2 47904:3 48896:6 49072:1 49232:6 49392:2 49904:4
  per_direction 47616 47616 47904 47616 47904 47904 47808 48896 49904 47400 47400 47400 48896 49904 47400 47400 47400 48896 49072 47616 47616 47616 49392 49392 49232 49232 49232 47400 47400 47400 49232 49232 47400 47400 47400 49232 47808 48896 47256 47256 47256 49904 48896 49904 48896
END
CASE q=9 layout=skew k=38 projective_forms=66430
HIST 1:8160 2:74256 3:132624 4:116368 5:101624 6:45528 7:25016 8:10896 9:6120 10:4752 11:3384 12:288 13:688 14:656 15:168 16:480 17:160 19:32 21:168 22:24 23:24 29:24 38:1
PAIR_HIST 1:4320 2:53856 3:118416 4:114480 5:88176 6:36352 7:44640 8:18720 9:8432 10:11808 11:15648 12:4616 13:2904 14:312 15:3400 16:3432 17:144 18:312 20:24 21:880 22:312 24:16 28:192 29:24 36:24 45:1
MOMENT t2=152 u2=37 u3=7020 u3prime=1848 M4=110128/729 M4_clean=110128/729 PASS
DIRECTIONS 000001/1 000010/1 000012/1 000100/1 000102/1 000120/1 001000/1 001002/1 001020/1 001200/1 010000/6 011000/1 011002/1 011020/1 011200/1 012000/1 012001/1 012010/1 012100/1 016000/1 016003/1 016030/1 016300/1 100000/3 100001/1 100002/1 100010/1 100020/1 100100/1 100200/1 101000/1 102000/1 111000/1 112000/1 121000/1 122000/1 131000/1 162000/1
J_2 size=4320 hit=36/38 incidences=4320 pair_incidences=4320
  count_distribution 0:2 96:27 192:9
  per_direction 96 96 96 96 96 96 192 96 96 96 0 192 96 96 96 192 96 96 96 96 96 96 96 0 96 96 96 96 96 96 192 192 192 192 192 192 96 96
J_4 size=176592 hit=37/38 incidences=465360 pair_incidences=467280
  count_distribution 0:1 960:1 10320:3 11616:9 12624:9 12768:3 13776:3 15072:9
  per_direction 11616 11616 10320 11616 10320 10320 15072 12624 12624 12624 0 15072 12624 12624 12624 15072 12624 12624 12624 13776 12768 12768 12768 960 11616 11616 11616 11616 11616 11616 15072 15072 15072 15072 15072 15072 13776 13776
J_8 size=460240 hit=38/38 incidences=1753312 pair_incidences=1896672
  count_distribution 14400:1 35680:1 46816:9 47072:9 47120:3 47648:3 47720:3 47864:9
  per_direction 47072 47072 47120 47072 47120 47120 46816 47864 47864 47864 14400 46816 47864 47864 47864 46816 47864 47864 47864 47648 47720 47720 47720 35680 47072 47072 47072 47072 47072 47072 46816 46816 46816 46816 46816 46816 47648 47648
END
CASE q=9 layout=subfield k=39 projective_forms=66430
HIST 1:10368 2:63360 3:122496 4:133632 5:88704 6:47280 7:31392 8:18432 9:4080 10:5784 11:2472 12:560 13:1824 14:240 15:240 16:168 17:240 18:96 24:72 39:1
PAIR_HIST 1:4608 2:44928 3:92544 4:113760 5:120384 6:32352 7:59328 8:22320 9:19440 10:4608 11:7056 12:1880 13:5112 14:624 15:144 16:888 17:768 18:296 21:304 22:24 28:24 29:48 45:1
MOMENT t2=126 u2=3 u3=5718 u3prime=1194 M4=29224/243 M4_clean=29224/243 PASS
DIRECTIONS 000001/2 000010/2 000011/1 000012/1 000100/2 000102/1 000120/1 000122/1 001000/2 001002/1 001020/1 001022/1 001100/1 001102/1 001120/1 001122/1 001200/1 010000/2 010002/1 010020/1 010022/1 010200/1 012000/1 012200/1 100000/2 100002/1 100020/1 100022/1 100200/1 102000/1 102200/1 110000/1 110002/1 110020/1 110022/1 110200/1 112000/1 112200/1 120000/1
J_2 size=4608 hit=30/39 incidences=4608 pair_incidences=4608
  count_distribution 0:9 96:12 192:18
  per_direction 0 0 192 192 0 96 96 192 0 96 96 192 192 192 192 0 192 0 96 96 192 96 96 192 0 96 96 192 96 96 192 192 192 192 0 192 192 0 192
J_4 size=142080 hit=39/39 incidences=342144 pair_incidences=372096
  count_distribution 4992:6 9024:3 9120:12 9600:12 9792:3 10368:3
  per_direction 4992 4992 10368 9024 4992 9600 9600 9120 4992 9600 9600 9120 10368 9120 9120 9792 9024 4992 9600 9600 9120 9600 9600 9120 4992 9600 9600 9120 9600 9600 9120 10368 9120 9120 9792 9120 9120 9792 9024
J_8 size=467904 hit=39/39 incidences=1790208 pair_incidences=2038464
  count_distribution 41376:6 46368:3 46416:3 46656:12 46800:3 46944:12
  per_direction 41376 41376 46800 46416 41376 46944 46944 46656 41376 46944 46944 46656 46800 46656 46656 46368 46416 41376 46944 46944 46656 46944 46944 46656 41376 46944 46944 46656 46944 46944 46656 46800 46656 46656 46368 46656 46656 46368 46416
END
CASE q=11 layout=generic k=66 projective_forms=177156
HIST 1:1450 2:33540 3:161350 4:282310 5:371860 6:305430 7:218800 8:175960 9:82360 10:60890 11:28820 12:22990 13:11530 14:5390 15:1630 16:3940 17:1920 18:440 19:350 20:20 21:250 22:210 23:40 24:40 25:20 28:10 30:10 66:1
PAIR_HIST 1:1450 2:33540 3:161350 4:282310 5:371860 6:305430 7:218800 8:175960 9:82360 10:60890 11:28820 12:22990 13:11530 14:5390 15:1630 16:3940 17:1920 18:440 19:350 20:20 21:250 22:210 23:40 24:40 25:20 28:10 30:10 66:1
MOMENT t2=223 u2=0 u3=15880 u3prime=1831 M4=2509020/14641 M4_clean=2509020/14641 PASS
DIRECTIONS 000001/1 000010/1 00001A/1 000100/1 00010A/1 0001A0/1 001000/1 00100A/1 0010A0/1 001A00/1 010000/1 01000A/1 0100A0/1 010A00/1 017283/1 01A000/1 100000/1 10000A/1 1000A0/1 100A00/1 102738/1 10A000/1 113456/1 114365/1 114619/1 122456/1 123356/1 123446/1 123455/1 123456/1 129418/1 139587/1 144396/1 14837A/1 151739/1 154285/1 158A36/1 15A730/1 15A739/1 15A759/1 15A939/1 162138/1 162732/1 162738/1 162788/1 167738/1 171396/1 174096/1 174366/1 174393/1 174396/1 17A14A/1 17A739/1 18111A/1 186312/1 186A44/1 188736/1 190285/1 194245/1 194281/1 194285/1 194985/1 197613/1 1A0000/1 1A1A1A/1 1A8914/1
J_2 size=1450 hit=55/66 incidences=1450 pair_incidences=1450
  count_distribution 0:11 10:13 20:13 30:15 40:10 50:3 60:1
  per_direction 10 50 20 0 20 40 40 10 30 10 20 0 30 0 60 0 10 0 30 30 20 40 30 30 0 30 0 40 10 40 20 20 20 0 30 0 10 40 10 20 30 20 40 0 30 20 30 20 30 10 50 0 20 10 30 40 30 10 10 30 50 10 40 20 10 40
J_4 size=196340 hit=66/66 incidences=552580 pair_incidences=552580
  count_distribution 7970:1 8000:1 8070:3 8110:1 8120:1 8130:1 8170:5 8200:1 8210:1 8240:2 8250:3 8270:4 8300:2 8320:2 8330:1 8340:1 8360:2 8370:1 8390:2 8400:1 8410:2 8420:1 8430:1 8440:2 8450:1 8460:1 8470:1 8490:3 8500:2 8510:1 8520:1 8530:1 8540:1 8550:1 8560:2 8570:1 8580:1 8590:1 8600:1 8660:1 8680:1 8720:1 8780:1 8940:1
  per_direction 8270 8490 8500 8540 8320 8250 8250 8390 8270 8390 8300 8170 8410 8940 8560 8560 8170 8070 8440 8070 8500 8240 8000 8450 8440 8360 7970 8170 8490 8270 8270 8170 8600 8510 8680 8660 8780 8170 8420 8570 8300 8370 8470 8210 8120 8430 8110 8340 8130 8520 8360 8250 8330 8460 8580 8200 8320 8490 8400 8720 8590 8410 8240 8550 8530 8070
J_8 size=1374740 hit=66/66 incidences=6905300 pair_incidences=6905300
  count_distribution 103910:1 103980:2 104110:1 104130:2 104220:1 104260:2 104280:2 104310:1 104330:1 104380:2 104430:1 104490:2 104500:4 104510:1 104520:1 104530:1 104540:1 104550:1 104580:1 104610:1 104620:2 104630:1 104640:1 104660:1 104670:2 104700:1 104710:1 104720:1 104730:2 104750:3 104760:1 104790:1 104810:1 104820:1 104840:1 104850:1 104860:1 104870:2 104880:1 104910:1 104930:3 104970:1 104980:1 105000:1 105010:1 105060:1 105140:1 105160:1 105390:1
  per_direction 104260 104130 104330 104280 104910 104970 104110 105060 104810 104750 104380 104870 103910 104700 104510 104490 104310 105390 104500 105000 104260 104930 105010 104840 104430 104660 104790 104580 104620 104620 104860 104630 104610 104750 104720 104640 104710 104820 104520 104730 104930 104850 103980 104500 104500 104380 104540 104130 104530 104870 104280 103980 104550 104980 104220 104730 104670 104930 104760 104490 104670 104880 104500 105160 104750 105140
END
CASE q=11 layout=moment k=66 projective_forms=177156
HIST 1:2760 2:27060 3:173150 4:279720 5:363170 6:304540 7:226260 8:171810 9:86740 10:60950 11:27560 12:20890 13:13070 14:4170 15:2000 16:3960 17:2510 18:620 19:230 21:90 22:140 23:60 25:100 66:1
PAIR_HIST 1:2760 2:27060 3:173150 4:279720 5:363170 6:304540 7:226260 8:171810 9:86740 10:60950 11:27560 12:20890 13:13070 14:4170 15:2000 16:3960 17:2510 18:620 19:230 21:90 22:140 23:60 25:100 66:1
MOMENT t2=220 u2=0 u3=15591 u3prime=1731 M4=2475300/14641 M4_clean=2475300/14641 PASS
DIRECTIONS 000001/1 101010/1 103090/1 104050/1 105030/1 109040/1 111110/1 111111/1 112358/1 11350A/1 117201/1 11A8A5/1 121701/1 124854/1 12485A/1 12650A/1 127966/1 128233/1 132775/1 13530A/1 137498/1 138A01/1 139541/1 139548/1 142701/1 14410A/1 145931/1 145939/1 146685/1 14A548/1 153491/1 153493/1 156118/1 158A25/1 15990A/1 15A801/1 163798/1 16379A/1 166A13/1 168126/1 169201/1 16A30A/1 17240A/1 174A01/1 175232/1 17523A/1 176586/1 17A643/1 182476/1 185801/1 187793/1 18810A/1 189643/1 18964A/1 19140A/1 194351/1 194357/1 196601/1 197265/1 198938/1 1A1A10/1 1A1A1A/1 1A2853/1 1A3601/1 1A790A/1 1AA3A6/1
J_2 size=2760 hit=11/66 incidences=2760 pair_incidences=2760
  count_distribution 0:55 120:1 200:2 240:2 260:2 300:2 320:2
  per_direction 120 0 0 0 0 0 300 0 0 0 0 0 0 200 0 0 0 0 0 0 0 0 0 240 0 0 0 320 0 0 0 260 0 0 0 0 260 0 0 0 0 0 0 0 320 0 0 0 0 0 0 0 240 0 0 0 200 0 0 0 300 0 0 0 0 0
J_4 size=202970 hit=66/66 incidences=576330 pair_incidences=576330
  count_distribution 8210:2 8280:1 8340:2 8380:1 8400:4 8490:2 8540:4 8640:2 8670:2 8690:2 8700:2 8720:4 8730:4 8740:6 8750:2 8760:1 8780:2 8810:2 8840:6 8870:2 8900:2 8920:2 8930:2 8980:2 9000:1 9040:1 9450:2 9570:1
  per_direction 9570 9000 8280 8380 8760 9040 8930 8700 8210 8840 8740 8780 8720 8400 8340 8540 8980 8740 8720 8730 8870 8730 8540 8670 8810 8750 8840 8920 8900 8640 8840 9450 8690 8740 8490 8400 9450 8840 8690 8740 8490 8400 8810 8750 8920 8840 8900 8640 8720 8730 8870 8730 8670 8540 8720 8340 8400 8540 8980 8740 8930 8700 8210 8840 8740 8780
J_8 size=1376660 hit=66/66 incidences=6922120 pair_incidences=6922120
  count_distribution 104470:1 104500:2 104510:2 104540:4 104570:2 104580:2 104630:1 104690:4 104740:6 104750:1 104760:2 104810:4 104820:4 104850:2 104860:2 104870:2 104920:2 104950:2 104970:2 105000:2 105010:4 105030:3 105040:2 105210:2 105260:2 105430:1 105620:2 106890:1
  per_direction 106890 105430 104470 104750 105030 104630 104510 104540 104970 104820 104860 105010 104810 104690 104820 105040 104690 104850 105620 104570 105010 104740 104500 104540 104870 104740 104760 104740 105210 104810 104580 104950 105000 104920 105260 105030 104950 104580 105000 104920 105260 105030 104870 104740 104740 104760 105210 104810 105620 104570 105010 104740 104540 104500 104810 104820 104690 105040 104690 104850 104510 104540 104970 104820 104860 105010
END
CASE q=11 layout=plane k=49 projective_forms=177156
HIST 1:32280 2:185100 3:369180 4:440880 5:324960 6:202030 7:111810 8:55520 9:18960 10:9360 11:9680 12:6240 13:270 14:360 15:280 17:10 19:2880 20:1080 22:40 28:540 29:60 38:40 49:1
PAIR_HIST 1:2280 2:33300 3:147120 4:291360 5:365160 6:375450 7:210560 8:180780 9:73360 10:42950 11:20640 12:7080 13:4800 14:1320 15:480 16:120 17:120 18:40 28:5040 29:4320 30:270 31:360 34:10 36:2880 37:1080 39:40 45:540 46:60 55:40 66:1
MOMENT t2=329 u2=330 u3=21817 u3prime=8003 M4=4370470/14641 M4_clean=4370470/14641 PASS
DIRECTIONS 000001/1 000010/1 00001A/1 000100/1 00010A/1 0001A0/1 001000/1 00100A/1 0010A0/1 001A00/1 100000/2 110000/2 11000A/1 1100A0/1 110A00/1 11A000/1 120000/2 120005/1 120050/1 120500/1 125000/1 130000/2 130007/1 130070/1 130700/1 137000/1 140000/2 140008/1 140080/1 140800/1 148000/1 150000/3 150002/1 150020/1 150200/1 152000/1 160000/3 160009/1 160090/1 160900/1 169000/1 170000/4 170003/1 170030/1 170300/1 173000/1 180000/3 190000/3 1A0000/2
J_2 size=2280 hit=38/49 incidences=2280 pair_incidences=2280
  count_distribution 0:11 60:38
  per_direction 60 60 60 60 60 60 60 60 60 60 0 0 60 60 60 60 0 60 60 60 60 0 60 60 60 60 0 60 60 60 60 0 60 60 60 60 0 60 60 60 60 0 60 60 60 60 0 0 0
J_4 size=182700 hit=48/49 incidences=395040 pair_incidences=510240
  count_distribution 0:1 3600:4 6960:6 7290:8 7890:16 8490:8 14400:6
  per_direction 7290 7290 6960 7290 6960 6960 7290 6960 6960 6960 14400 14400 7890 7890 7890 7890 14400 8490 8490 8490 8490 14400 7890 7890 7890 7890 14400 7890 7890 7890 7890 3600 8490 8490 8490 8490 3600 7890 7890 7890 7890 0 7290 7290 7290 7290 3600 3600 14400
J_8 size=1425230 hit=49/49 incidences=5367800 pair_incidences=7228100
  count_distribution 77700:1 106230:6 106500:4 107140:8 107860:16 108580:8 129200:6
  per_direction 108580 108580 106230 108580 106230 106230 108580 106230 106230 106230 129200 129200 107860 107860 107860 107860 129200 107140 107140 107140 107140 129200 107860 107860 107860 107860 129200 107860 107860 107860 107860 106500 107140 107140 107140 107140 106500 107860 107860 107860 107860 77700 108580 108580 108580 108580 106500 106500 129200
END
CASE q=11 layout=space3 k=66 projective_forms=177156
HIST 1:7200 2:64080 3:133440 4:220800 5:355920 6:330980 7:271800 8:183360 9:92520 10:66150 11:16800 12:15300 13:8160 14:2280 15:100 16:1080 17:60 18:200 36:720 37:270 39:10 45:270 46:30 55:30 66:1
PAIR_HIST 1:7200 2:64080 3:133440 4:220800 5:355920 6:330980 7:271800 8:183360 9:92520 10:66150 11:16800 12:15300 13:8160 14:2280 15:100 16:1080 17:60 18:200 36:720 37:270 39:10 45:270 46:30 55:30 66:1
MOMENT t2=630 u2=231 u3=87219 u3prime=48453 M4=1405500/1331 M4_clean=1405500/1331 PASS
DIRECTIONS 000001/1 000010/1 00001A/1 000100/1 00010A/1 0001A0/1 103000/1 105000/1 109000/1 111000/1 11100A/1 1110A0/1 111A00/1 112000/1 11A000/1 124000/1 124005/1 124050/1 124500/1 126000/1 128000/1 135000/1 137000/1 139000/1 139007/1 139070/1 139700/1 142000/1 144000/1 145000/1 145008/1 145080/1 145800/1 153000/1 153002/1 153020/1 153200/1 158000/1 15A000/1 163000/1 163009/1 163090/1 163900/1 166000/1 169000/1 174000/1 175000/1 175003/1 175030/1 175300/1 176000/1 17A000/1 182000/1 185000/1 188000/1 189000/1 189004/1 189040/1 189400/1 191000/1 196000/1 197000/1 198000/1 1A2000/1 1A7000/1 1AA000/1
J_2 size=7200 hit=30/66 incidences=7200 pair_incidences=7200
  count_distribution 0:36 240:30
  per_direction 240 240 240 240 240 240 0 0 0 0 240 240 240 0 0 0 240 240 240 0 0 0 0 0 240 240 240 0 0 0 240 240 240 0 240 240 240 0 0 0 240 240 240 0 0 0 0 240 240 240 0 0 0 0 0 0 240 240 240 0 0 0 0 0 0 0
J_4 size=204720 hit=66/66 incidences=535680 pair_incidences=535680
  count_distribution 240:1 1200:2 2040:2 3240:2 3480:2 3840:10 4200:2 4680:2 4800:1 5040:1 5640:4 6000:3 6240:2 7680:3 9600:2 12960:6 13080:6 13200:15
  per_direction 13200 13200 7680 13200 7680 7680 3840 4680 3840 3840 13200 13200 13200 5640 6240 6000 12960 12960 12960 3840 3240 6000 3840 3240 13080 13080 13080 6240 3840 5640 13200 13200 13200 3840 13080 13080 13080 3840 4680 3480 12960 12960 12960 1200 3840 5640 2040 13200 13200 13200 4200 9600 240 4800 6000 5040 13200 13200 13200 9600 5640 2040 4200 3840 3480 1200
J_8 size=1384220 hit=66/66 incidences=7086960 pair_incidences=7086960
  count_distribution 99970:6 100030:6 100230:6 100360:6 100500:3 105280:3 109840:2 110840:1 111680:1 111940:2 112060:2 112320:2 112360:2 112540:2 112740:2 112920:2 113040:1 113300:2 113520:2 113900:2 113940:8 114340:2 115440:1
  per_direction 100360 100360 105280 100360 105280 105280 113940 112360 113940 112540 100230 100230 100230 112320 112740 111940 99970 99970 99970 113940 113520 111940 113940 113520 100030 100030 100030 112740 112540 112320 100500 100500 100500 113940 100030 100030 100030 113940 112360 112920 99970 99970 99970 114340 113940 112060 113900 100230 100230 100230 113300 109840 115440 110840 111680 113040 100360 100360 100360 109840 112060 113900 113300 113940 112920 114340
CUBIC_FAMILY {1: 6600, 2: 53460, 3: 61600, 4: 23760, 6: 990} total 146410
TAIL_qP_m_lt4 204720/161051 lower 900/1331
END
CASE q=11 layout=skew k=52 projective_forms=177156
HIST 1:17280 2:142020 3:343740 4:400380 5:364170 6:240240 7:139790 8:61110 9:18400 10:10040 11:12650 12:8580 13:7750 14:720 15:360 16:990 17:640 19:910 20:370 22:720 23:320 25:10 27:40 31:270 32:30 41:30 52:1
PAIR_HIST 1:5280 2:83880 3:298920 4:384840 5:348360 6:194580 7:108880 8:67260 9:21120 10:25520 11:66540 12:38820 13:13300 14:4320 15:20100 16:46020 17:14040 18:4480 19:810 20:2160 21:9810 22:7590 23:720 24:360 25:810 27:270 28:960 29:360 30:30 31:40 34:10 36:760 37:270 39:10 45:270 46:30 55:30 66:1
MOMENT t2=336 u2=149 u3=24903 u3prime=9035 M4=4386040/14641 M4_clean=4386040/14641 PASS
DIRECTIONS 000001/1 000010/1 00001A/1 000100/1 00010A/1 0001A0/1 001000/1 00100A/1 0010A0/1 001A00/1 010000/10 011000/1 01100A/1 0110A0/1 011A00/1 013000/1 013008/1 013080/1 013800/1 014000/1 014007/1 014070/1 014700/1 016000/1 016005/1 016050/1 016500/1 100000/6 100005/1 100007/1 10000A/1 100050/1 100070/1 1000A0/1 100500/1 100700/1 100A00/1 105000/1 107000/1 10A000/1 137000/1 145000/1 155000/1 167000/1 177000/1 17A000/1 18A000/1 195000/1 19A000/1 1A5000/1 1A7000/1 1AA000/1
J_2 size=5280 hit=48/52 incidences=5280 pair_incidences=5280
  count_distribution 0:4 60:12 120:34 240:2
  per_direction 120 120 120 120 120 120 120 120 120 120 0 60 120 120 120 120 120 120 120 60 120 120 120 0 120 120 120 0 120 120 120 120 120 120 120 120 120 60 120 60 0 60 60 120 60 60 60 60 240 240 60 60
J_4 size=388080 hit=50/52 incidences=1069800 pair_incidences=1069800
  count_distribution 0:2 17160:3 19080:6 19380:6 20040:3 20400:2 20580:6 20640:6 22290:4 23490:8 25380:4 30360:2
  per_direction 19380 19380 17160 19380 17160 17160 25380 20580 20580 20580 0 23490 20640 20640 20640 25380 20580 20580 20580 23490 20640 20640 20640 20400 20040 20040 20040 0 19080 19380 19080 19080 19380 19080 19080 19380 19080 22290 25380 22290 20400 23490 23490 25380 23490 22290 23490 22290 30360 30360 23490 23490
J_8 size=1424740 hit=51/52 incidences=6154600 pair_incidences=6280600
  count_distribution 0:1 25200:1 115260:3 120280:2 120900:6 120960:6 123140:4 123460:3 123580:6 123740:6 124120:8 125020:4 126000:2
  per_direction 120960 120960 115260 120960 115260 115260 123140 123740 123740 123740 0 124120 123580 123580 123580 123140 123740 123740 123740 124120 123580 123580 123580 126000 123460 123460 123460 25200 120900 120960 120900 120900 120960 120900 120900 120960 120900 125020 123140 125020 126000 124120 124120 123140 124120 125020 124120 125020 120280 120280 124120 124120
END
CASE q=13 layout=moment k=91 projective_forms=402234
HIST 1:2976 2:23616 3:184464 4:439416 5:804204 6:877320 7:710436 8:666000 9:415440 10:283668 11:173088 12:79008 13:71916 14:40284 15:16704 16:16092 17:10152 18:6264 19:2424 20:792 21:840 22:648 23:432 24:216 26:180 27:72 30:72 31:72 36:12 91:1
PAIR_HIST 1:2976 2:23616 3:184464 4:439416 5:804204 6:877320 7:710436 8:666000 9:415440 10:283668 11:173088 12:79008 13:71916 14:40284 15:16704 16:16092 17:10152 18:6264 19:2424 20:792 21:840 22:648 23:432 24:216 26:180 27:72 30:72 31:72 36:12 91:1
DIRECTIONS 000001/1 101010/1 103090/1 104030/1 109030/1 10A090/1 10C010/1 110CC0/1 111110/1 111111/1 1135B8/1 115930/1 117033/1 118267/1 1205A0/1 122095/1 124836/1 12483C/1 126353/1 127790/1 12C179/1 130CA0/1 131577/1 136990/1 13725B/1 139130/1 139139/1 13B091/1 140140/1 142410/1 143C90/1 143C9A/1 148014/1 149882/1 14BB25/1 1505C0/1 155369/1 156032/1 158730/1 15A1B1/1 15C815/1 15C81A/1 160540/1 162321/1 164183/1 165016/1 16A892/1 16A894/1 16B710/1 170840/1 172A2C/1 174C8A/1 175017/1 17A599/1 17A59B/1 17B610/1 1808C0/1 185A64/1 18603B/1 188630/1 18ACBC/1 18C513/1 18C518/1 190C40/1 192910/1 193190/1 193193/1 198019/1 19958B/1 19B228/1 1A01A0/1 1A1876/1 1A6490/1 1A7B52/1 1A9C30/1 1A9C34/1 1AB09C/1 1B08A0/1 1B2098/1 1B4531/1 1B4537/1 1B6A5A/1 1B7690/1 1BCC74/1 1C01C0/1 1C1C10/1 1C1C1C/1 1C38B5/1 1C5430/1 1C703A/1 1C8B66/1
J_2 size=2976 hit=1/91 incidences=2976 pair_incidences=2976
  count_distribution 0:90 2976:1
  per_direction 2976 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
J_4 size=211056 hit=91/91 incidences=603600 pair_incidences=603600
  count_distribution 2976:1 5736:6 6072:3 6120:6 6180:6 6276:6 6312:6 6384:6 6432:3 6468:6 6492:6 6576:6 6600:6 6660:6 6720:6 8592:6 8736:6
  per_direction 2976 6072 6072 6432 6072 6432 6432 6312 8592 6600 6660 6384 6468 6120 6276 6492 5736 8736 6720 6180 6576 6312 6660 6384 6120 8592 6600 6468 6312 6384 8592 6600 6468 6660 6120 6276 6720 6492 6180 6576 5736 8736 6276 6720 6576 6492 5736 8736 6180 6276 6720 6576 6492 8736 5736 6180 6276 6720 6492 6180 6576 8736 5736 6312 6384 8592 6600 6468 6660 6120 6312 6660 6384 6120 8592 6600 6468 6276 6492 8736 5736 6720 6180 6576 6312 8592 6600 6660 6384 6468 6120
J_8 size=3042432 hit=91/91 incidences=16619256 pair_incidences=16619256
  count_distribution 180420:6 181116:6 182220:3 182304:6 182316:6 182436:6 182448:6 182628:9 182820:6 182844:6 182928:6 183012:6 183120:6 183564:6 184080:6 188496:1
  per_direction 188496 182628 182628 182220 182628 182220 182220 183012 183564 181116 182316 182628 183120 182844 182820 182448 180420 184080 182928 182304 182436 183012 182316 182628 182844 183564 181116 183120 183012 182628 183564 181116 183120 182316 182844 182820 182928 182448 182304 182436 180420 184080 182820 182928 182436 182448 180420 184080 182304 182820 182928 182436 182448 184080 180420 182304 182820 182928 182448 182304 182436 184080 180420 183012 182628 183564 181116 183120 182316 182844 183012 182316 182628 182844 183564 181116 183120 182820 182448 184080 180420 182928 182304 182436 183012 183564 181116 182316 182628 183120 182844
END
CASE q=13 layout=plane k=59 projective_forms=402234
HIST 1:98352 2:466488 3:942768 4:1168368 5:900672 6:615084 7:321072 8:180096 9:59424 10:29016 11:10800 12:5568 13:11880 14:7920 15:936 16:528 19:12 23:5280 24:1584 26:48 34:792 35:72 46:48 59:1
PAIR_HIST 1:3312 2:47736 3:162288 4:396720 5:705600 6:964620 7:957312 8:637248 9:490944 10:210984 11:132384 12:52224 13:20448 14:11904 15:3024 16:960 17:288 18:192 19:60 45:11880 46:7920 47:396 48:528 51:12 55:5280 56:1584 58:48 66:792 67:72 78:48 91:1
DIRECTIONS 000001/1 000010/1 00001C/1 000100/1 00010C/1 0001C0/1 001000/1 00100C/1 0010C0/1 001C00/1 100000/3 110000/3 11000C/1 1100C0/1 110C00/1 11C000/1 120000/3 120006/1 120060/1 120600/1 126000/1 130000/3 130004/1 130040/1 130400/1 134000/1 140000/3 140003/1 140030/1 140300/1 143000/1 150000/3 150005/1 150050/1 150500/1 155000/1 160000/3 160002/1 160020/1 160200/1 162000/1 170000/4 17000B/1 1700B0/1 170B00/1 17B000/1 180000/4 180008/1 180080/1 180800/1 188000/1 190000/5 19000A/1 1900A0/1 190A00/1 19A000/1 1A0000/4 1B0000/4 1C0000/3
J_2 size=3312 hit=46/59 incidences=3312 pair_incidences=3312
  count_distribution 0:13 72:46
  per_direction 72 72 72 72 72 72 72 72 72 72 0 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 72 72 72 72 0 0 0
J_4 size=213336 hit=54/59 incidences=516528 pair_incidences=585648
  count_distribution 0:5 4320:8 5688:6 11196:40
  per_direction 11196 11196 5688 11196 5688 5688 11196 5688 5688 5688 4320 4320 11196 11196 11196 11196 4320 11196 11196 11196 11196 4320 11196 11196 11196 11196 4320 11196 11196 11196 11196 4320 11196 11196 11196 11196 4320 11196 11196 11196 11196 0 11196 11196 11196 11196 0 11196 11196 11196 11196 0 11196 11196 11196 11196 0 0 4320
J_8 size=3237588 hit=59/59 incidences=11397528 pair_incidences=18189432
  count_distribution 127008:1 183672:8 183780:16 183888:16 186984:4 191748:6 252504:8
  per_direction 183672 183672 191748 183672 191748 191748 183672 191748 191748 191748 252504 252504 183780 183780 183780 183780 252504 183888 183888 183888 183888 252504 183888 183888 183888 183888 252504 183780 183780 183780 183780 252504 183780 183780 183780 183780 252504 183888 183888 183888 183888 186984 183888 183888 183888 183888 186984 183780 183780 183780 183780 127008 183672 183672 183672 183672 186984 186984 252504
END
CASE q=13 layout=space3 k=91 projective_forms=402234
HIST 1:864 2:15624 3:111480 4:374040 5:816624 6:982260 7:842700 8:670788 9:367656 10:295560 11:131616 12:82596 13:76032 14:20736 15:16368 16:12048 17:4068 18:1944 19:816 20:648 21:72 22:72 55:1320 56:396 58:12 66:396 67:36 78:36 91:1
PAIR_HIST 1:864 2:15624 3:111480 4:374040 5:816624 6:982260 7:842700 8:670788 9:367656 10:295560 11:131616 12:82596 13:76032 14:20736 15:16368 16:12048 17:4068 18:1944 19:816 20:648 21:72 22:72 55:1320 56:396 58:12 66:396 67:36 78:36 91:1
DIRECTIONS 000001/1 000010/1 00001C/1 000100/1 00010C/1 0001C0/1 103000/1 109000/1 10A000/1 10C000/1 110000/1 111000/1 11100C/1 1110C0/1 111C00/1 115000/1 118000/1 120000/1 122000/1 124000/1 124006/1 124060/1 124600/1 126000/1 131000/1 137000/1 139000/1 139004/1 139040/1 139400/1 13B000/1 140000/1 143000/1 143003/1 143030/1 143300/1 149000/1 14B000/1 156000/1 158000/1 15A000/1 15C000/1 15C005/1 15C050/1 15C500/1 162000/1 165000/1 16A000/1 16A002/1 16A020/1 16A200/1 16B000/1 170000/1 174000/1 17A000/1 17A00B/1 17A0B0/1 17AB00/1 17B000/1 180000/1 185000/1 18A000/1 18C000/1 18C008/1 18C080/1 18C800/1 192000/1 193000/1 19300A/1 1930A0/1 193A00/1 198000/1 199000/1 19B000/1 1A0000/1 1A1000/1 1A6000/1 1A9000/1 1A9009/1 1A9090/1 1A9900/1 1AB000/1 1B0000/1 1B2000/1 1B6000/1 1B7000/1 1BC000/1 1C0000/1 1C5000/1 1C7000/1 1C8000/1
J_2 size=864 hit=36/91 incidences=864 pair_incidences=864
  count_distribution 0:55 24:36
  per_direction 24 24 24 24 24 24 0 0 0 0 0 0 24 24 24 0 0 0 0 0 24 24 24 0 0 0 0 24 24 24 0 0 0 24 24 24 0 0 0 0 0 0 24 24 24 0 0 0 24 24 24 0 0 0 0 24 24 24 0 0 0 0 0 24 24 24 0 0 24 24 24 0 0 0 0 0 0 0 24 24 24 0 0 0 0 0 0 0 0 0 0
J_4 size=127968 hit=90/91 incidences=366552 pair_incidences=366552
  count_distribution 0:1 288:3 720:2 1008:4 1440:4 2016:2 2160:2 3168:1 3672:12 3744:2 3816:6 3960:9 4032:7 4104:6 4320:2 4464:10 4752:4 5040:2 7488:5 8208:2 8496:2 8928:3
  per_direction 3672 3672 4032 3672 4032 4032 5040 4464 4752 4752 4464 1440 3960 3960 3960 1008 7488 4464 2160 7488 3672 3672 3672 3744 8496 4032 720 3816 3816 3816 8928 8928 8496 4104 4104 4104 4032 720 4464 2160 7488 3744 3960 3960 3960 1008 7488 4464 4104 4104 4104 1440 4752 5040 4464 3816 3816 3816 4752 4464 4032 288 1008 3672 3672 3672 8208 4320 3960 3960 3960 1440 2016 4464 0 3168 8928 7488 3672 3672 3672 288 2016 4464 8208 4320 1440 4032 288 1008 4464
J_8 size=3143592 hit=91/91 incidences=17738292 pair_incidences=17738292
  count_distribution 181992:3 182100:6 182424:6 182964:6 183180:6 183756:6 188064:3 192324:1 195816:2 196068:2 196200:2 196692:2 197040:6 197280:2 198120:2 198612:2 198876:1 199416:2 199524:1 201516:1 201576:2 203040:2 203976:4 205320:2 205416:2 205956:2 206496:2 207432:2 207960:2 209652:2 210096:2 211320:2 213972:1 216144:2
  per_direction 182100 182100 188064 182100 188064 188064 196200 201576 206496 195816 197040 205320 182424 182424 182424 199416 203976 197040 216144 203976 183756 183756 183756 203040 207432 197280 211320 182964 182964 182964 198120 198120 207432 183180 183180 183180 197280 211320 197040 216144 203976 203040 181992 181992 181992 199416 203976 197040 183180 183180 183180 205320 195816 196200 201576 182964 182964 182964 206496 197040 207960 205416 210096 183756 183756 183756 198612 196692 182424 182424 182424 205956 209652 196068 199524 198876 213972 192324 182100 182100 182100 201516 209652 196068 198612 196692 205956 207960 205416 210096 197040
END
ALL 22 MOMENT CHECKS AND 25 COLLISION ENUMERATIONS PASSED
```

### `compare.log`

```text
REFERENCE_HIST 1 exact match
REFERENCE_HIST 2 exact match
REFERENCE_HIST 3 exact match
REFERENCE_HIST 4 exact match
REFERENCE_HIST 5 exact match
REFERENCE_HIST 6 exact match
REFERENCE_HIST 7 exact match
REFERENCE_HIST 8 exact match
REFERENCE_HIST 9 exact match
REFERENCE_HIST 10 exact match
REFERENCE_HIST 11 exact match
REFERENCE_HIST 12 exact match
REFERENCE_HIST 13 exact match
REFERENCE_HIST 14 exact match
REFERENCE_HIST 15 exact match
REFERENCE_HIST 16 exact match
REFERENCE_HIST 17 exact match
REFERENCE_HIST 18 exact match
REFERENCE_HIST 19 exact match
REFERENCE_HIST 20 exact match
REFERENCE_HIST 21 exact match
REFERENCE_HIST 22 exact match
CORE q=7 layout=plane k_core=5 J_2: hit=4 incidences=576/2952; J_4: hit=5 incidences=25056/127584; J_8: hit=5 incidences=74376/412596; 
CORE q=7 layout=space3 k_core=10 J_2: hit=10 incidences=1080/2808; J_4: hit=10 incidences=45684/127548; J_8: hit=10 incidences=154104/432420; 
CORE q=7 layout=skew k_core=8 J_2: hit=7 incidences=1008/3600; J_4: hit=8 incidences=38664/130680; J_8: hit=8 incidences=118872/392760; 
CORE q=8 layout=plane k_core=7 J_2: hit=4 incidences=672/2856; J_4: hit=7 incidences=55776/223104; J_8: hit=7 incidences=187922/933002; 
CORE q=8 layout=space3 k_core=15 J_2: hit=9 incidences=756/3696; J_4: hit=15 incidences=85176/221844; J_8: hit=15 incidences=437346/1034208; 
CORE q=8 layout=skew k_core=10 J_2: hit=9 incidences=1512/5040; J_4: hit=9 incidences=89208/282240; J_8: hit=10 incidences=261492/847560; 
CORE q=9 layout=plane k_core=9 J_2: hit=6 incidences=1152/2592; J_4: hit=9 incidences=110592/366048; J_8: hit=9 incidences=422832/1855008; 
CORE q=9 layout=space3 k_core=21 J_2: hit=15 incidences=864/3168; J_4: hit=21 incidences=146736/333936; J_8: hit=21 incidences=1031856/2171832; 
CORE q=9 layout=skew k_core=14 J_2: hit=12 incidences=2016/4320; J_4: hit=13 incidences=177936/465360; J_8: hit=14 incidences=614368/1753312; 
CORE q=11 layout=plane k_core=11 J_2: hit=0 incidences=0/2280; J_4: hit=10 incidences=100800/395040; J_8: hit=11 incidences=1278900/5367800; 
CORE q=11 layout=space3 k_core=36 J_2: hit=0 incidences=0/7200; J_4: hit=36 incidences=158400/535680; J_8: hit=36 incidences=4066080/7086960; 
CORE q=11 layout=skew k_core=22 J_2: hit=18 incidences=1680/5280; J_4: hit=20 incidences=480120/1069800; J_8: hit=21 incidences=2503360/6154600; 
CORE q=13 layout=plane k_core=13 J_2: hit=0 incidences=0/3312; J_4: hit=8 incidences=34560/516528; J_8: hit=13 incidences=2894976/11397528; 
CORE q=13 layout=space3 k_core=55 J_2: hit=0 incidences=0/864; J_4: hit=54 incidences=227232/366552; J_8: hit=55 incidences=11141580/17738292; 
ALL 22 SOURCE HISTOGRAMS EXACTLY REPRODUCED
```
