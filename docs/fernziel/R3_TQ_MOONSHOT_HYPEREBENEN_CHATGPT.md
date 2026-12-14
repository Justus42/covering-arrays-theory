# R3/R4 – unabhängiger Moonshot: Hyperebenenbalance statt Komplanarität

**Datum:** 11.12.2026. **Status:** mathematische Herleitung (eigener Beweisvorschlag, noch nicht unabhängig gegengelesen); endliche Kontrollrechnung mit eigenem Code. Keine Repo-Änderung. Kein Beweis von Z-T oder KV-L im Allgemeinen.

## 0. Ergebnis und Abgrenzung

Die Komplanaritätsannahme von Nr. 58 lässt sich umgehen, wenn man nicht alle Geradenrichtungen einer Ebene, sondern die Belegung **sämtlicher affinen Hyperebenen** kontrolliert. Der Taubenschlag auf den normierten Spalten und eine exakte Inzidenzvarianz liefern eine Untergrenze für beliebige Mengen im Quotienten, nicht nur für Kegel oder lineare Mengen.

Für ein periodisches kurzes Array `T = Λ⁻¹(W) ⊆ L`, mit additiver lateinischer Hülle `L`, surjektivem `Λ` vom Rang `r` und `A=q^(r−2)`, `δ=|W|−A`, gilt:

**Hauptsatz H:** `q δ² ≥ (q−1) A + (q−2) δ`.

Folgen:

- Rang 4: `δ ≥ q`, also `s=|T|−b ≥ b/q`.
- Rang 5: `δ ≥ (1−o(1)) q^(3/2)`, also `s ≥ (1−o(1)) b/q^(3/2)`.
- Z-T ist in beiden Rangklassen erfüllt, unabhängig von der Lage der normierten Spalten. Rang 6: nur Konstante auf der Zielskala. Für größere Ränge reicht H allein nicht.
- Für die exakte additive F4-Hülle (q=4, volle Rang-5-Darstellung) verbessert H den bisherigen unteren Intervallrand von `s=3` auf `s=8`, also `8 ≤ s_min ≤ 31` (obere Grenze aus Nr. 59). Der neue untere Rand ist analytisch, nicht vom MILP abhängig.
- Derselbe Satz gilt für die ursprünglichen langen Arrays der Stärke q mit q+2 Spalten, sofern der Quotientenpunkteträger in einer affinen Hyperebene liegt. Für Rang 4 verbessert er in dieser Teilklasse die allgemeine Korang-4-Schranke von Ordnung √q auf q. Keine allgemeine Verbesserung für alle Korang-4-Arrays.

**Robustheitszusatz H-R:** Der Ansatz toleriert sogar Ausreißer außerhalb der Hyperebene. Im günstigen Fenster können in Rang 4 oder 5 bei `u=O(A/q)` Ausreißern nur dann Gegenmodelle auftreten, wenn die Ausreißer über Ω(q) parallele Schichten verstreut sind. Insbesondere reichen o(q) solche Schichten nicht. Das schließt eine echte Störungsfamilie aus, allerdings nicht alle KV-L-Konfigurationen.

**Lesebasis:** `claude/zt-moonshot`, die beiden Aufträge [Nr. 58](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/AUFTRAG_CHATGPT_NR58.md), [Störung](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/AUFTRAG_CHATGPT_ZT_STOERUNG.md), [WEG4 §4](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/claude/R3_TQ_WEG4_FABLE.md), [Z-T exakt](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/R3_TQ_ZT_EXAKT_CHATGPT.md). Die Blockiereigenschaft der Differenzrichtungen war bereits in [KORANG4_BAU §1](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_KORANG4_BAU_CHATGPT.md) für die Kegelbauart benutzt worden; der zusätzliche Schritt hier ist die Hyperebenen-Inzidenzvarianz und ihre Störungsform. Eine gezielte Suche im Hauptzweig fand keine identische Aussage; dies ist keine erschöpfende Prioritätsprüfung. Die Zweigdateien wurden über Branch-Refs gelesen, nicht über einen gemeinsam verifizierten Commit-Snapshot.

## 1. Hauptsatz H (Beweisvorschlag)

### 1.1 Voraussetzungen und Quotient

Sei q eine Primzahlpotenz, V=F_q^r, r≥3, d=r−1 und H eine lineare Hyperebene in V. Durch Translation ist auch eine affine Hyperebene zugelassen. Sei Λ:F_q^n→V surjektiv, mit Spalten λ_i. Setze W⊆H, T=Λ⁻¹(W). Alle 2-Flächen werden genau dann getroffen, wenn für jedes i≠j gilt:

`W + span(λ_i,λ_j) = V`.

Wir nehmen mindestens q+1 Spalten außerhalb H an. (Für die kurze additive Hülle gilt dies automatisch, siehe unten.) Ist ein Spaltenpaar abhängig, so verlangt die obige Gleichung bereits `|W|≥q^(r−1)=qA`; dann ist die behauptete Ungleichung mit δ≥(q−1)A unmittelbar erfüllt. Im Folgenden sind alle Spaltenpaare unabhängig.

Sei α:V→F_q linear mit H=ker α. Wähle v mit α(v)=1. Normiere jede Spalte außerhalb H zu `v+c_i=λ_i/α(λ_i)` mit `c_i∈H`. Die c_i sind paarweise verschieden.

### 1.2 Alle Hyperebenen sind reich belegt

Sei f:H→F_q eine beliebige von null verschiedene lineare Form. Weil es mindestens q+1 verschiedene c_i, aber nur q Werte gibt, existiert i≠j mit `f(c_i)=f(c_j)`. Also liegt die nichttriviale Richtung `D=F_q(c_i−c_j)` in ker f.

Die Nebenklassen der Paarebene span(λ_i,λ_j) schneiden H jeweils in einer affinen Geraden der Richtung D. Da W⊆H und alle diese Nebenklassen trifft, trifft W jede affine D-Gerade in H. In jeder affinen Hyperebene `f(x)=a` liegen `q^(d−2)` disjunkte D-Geraden. Daher gilt für **jede** affine Hyperebene von H:

`m_(f,a)=|W∩{f=a}| ≥ q^(d−2)=A/q`, mit A=q^(d−1).

Dieser Schritt benutzt keine Komplanarität und keine Linearität von W.

### 1.3 Varianzidentität

Sei `N=|W|=A+δ`, und setze `M=(q^d−1)/(q−1)` für die Zahl der projektiven Normalenrichtungen [f]. Jede Richtung enthält q parallele Hyperebenen. Für jedes [f] schreibe `m_(f,a)=A/q+e_(f,a)`, wobei `e≥0`, `Σ_a e=δ`. Daher

`Σ_a (m_(f,a)−N/q)² = Σ_a e_(f,a)²−δ²/q ≤ (1−1/q)δ²`.

Summiert über alle M Richtungen:

`Σ_[f],a (m_(f,a)−N/q)² ≤ (A−1/q)δ²`. (1)

Andererseits liegt jeder Punkt in M Hyperebenen (eine je Richtung), und jedes geordnete Paar verschiedener Punkte liegt in genau `M'=(q^(d−1)−1)/(q−1)` Hyperebenen. Somit

`Σ_[f],a m_(f,a)² = MN + M'N(N−1)`.

Abziehen der Mittelwerte ergibt exakt

`Σ_[f],a (m_(f,a)−N/q)² = A N − N²/q`. (2)

Denn M−M'=A und M'−M/q=−1/q. Aus (1) und (2), nach Einsetzen von N=A+δ, folgt

`(A+δ)((q−1)A−δ) ≤ (qA−1)δ²`,

also nach Kürzen

`q δ² ≥ (q−1)A+(q−2)δ`. ∎

Insbesondere `δ ≥ sqrt((1−1/q)A)`; die scharfe reelle Wurzel der angezeigten Ungleichung kann vor einer ganzzahligen Rundung exakt verglichen werden.

### 1.4 Anwendung auf kurze additive lateinische Hüllen

Sei n=q+1 und `L={x:ℓ(x)=0}` mit ℓ einer linearen Form, deren sämtliche Koordinatenkoeffizienten ungleich null sind. Ist das nichtleere periodische T in L enthalten, so ist `ker Λ⊆ker ℓ` (fixiere t∈T, dann t+k∈T für jedes k∈ker Λ). Also faktorisiert ℓ als α∘Λ, W liegt in H=ker α, und alle q+1 Spalten liegen außerhalb H.

Mit b=q^(q−1), `s=δ q^(q+1−r)`, `A=q^(r−2)` folgt allgemein

`s ≥ sqrt(1−1/q) · q^(q−r/2)`.

| Quotientenrang r | Schranke für δ | s/(b/q²) |
|---|---|---|
| 4 | ≥q (exakt: δ=q−1 verletzt H) | ≥q |
| 5 | ≥sqrt(1−1/q) q^(3/2) | ≥sqrt(1−1/q) sqrt(q) |
| 6 | ≥sqrt(1−1/q) q² | ≥sqrt(1−1/q) |

Für r=4 verletzt δ=q−1 die Ungleichung, während δ=q sie erfüllt. Keine Aussage über die Schärfe dieser Untergrenze. Für q=4 und r=5 ist A=64: δ=7 verletzt H (`196<206`), δ=8 erfüllt sie (`256≥208`). Da jeder T in der F4-Hülle mit Λ=Identität eine solche Darstellung besitzt, gilt die neue untere Schranke 8 **für alle** T in dieser konkreten Hülle, nicht nur für periodische Spezialfälle.

**Hinweis zu Nr. 58:** Wenn „komplanare normierte Spaltenpunkte“ tatsächlich bedeutet, dass sämtliche normierten Spalten in einer affinen Zweiebene liegen, ist diese Lage bei einer surjektiven Rang-4-Darstellung mit sämtlichen Spalten außerhalb H unmöglich: ihre lineare Hülle hätte Dimension höchstens 3. Der vorliegende Satz benutzt diese Beobachtung nicht und behandelt auch die tatsächlich nichtkomplanare Lage. Die separate Gegenlese von Nr. 58 bleibt unangetastet.

### 1.5 Anwendung auf lange Arrays

Bei n=q+2, W⊆H und unabhängigen Spaltenpaaren können nicht zwei Spalten in H liegen (sonst W+span(λ_i,λ_j)⊆H). Somit liegen mindestens q+1 außerhalb H, und H gilt. Für den langen Überschuss d_long=δ q^(q+2−r) und B=q^q ergibt sich dasselbe Verhältnis d_long/(B/q²) wie oben. Insbesondere schließt H die vollständige Hyperebenenklasse in Rang 4 und 5 aus dem günstigen Fenster aus.

## 2. H-R: Störung durch Ausreißer (Beweisvorschlag)

Wir behalten die Paarebenenbedingung und mindestens q+1 Spalten außerhalb der gewählten H bei, lassen jetzt aber W außerhalb H liegen. Die lineare Form α, der Schnitt v und die normierten Spalten bleiben unverändert. Zerlege W in parallele Schichten

`W = ⋃_{z∈F_q} (z v+U_z)`, `U_z⊆H`, `u_z=|U_z|`, `N0=u_0`, `u=Σ_{z≠0}u_z`, `N=N0+u=A+δ`.

Sei ℓ die Zahl nichtleerer Ausreißerschichten z≠0. Für jedes [f] wähle wie zuvor ein kollidierendes Paar und setze `β_f=f(c_i)=f(c_j)`. Definiere die auf V erweiterte lineare Form `g_f(zv+x)=f(x)−β_f z`. Sie verschwindet auf beiden Spalten λ_i,λ_j.

Jede affine Hyperebene g_f=a in V enthält genau q^(d−2)=A/q disjunkte Nebenklassen der Paarebene und damit mindestens so viele W-Punkte. Die Verteilung der W-Punkte auf den q Niveaus von g_f ist die Summe der verschobenen Verteilungen von U_z auf den f-Niveaus:

`m_(f,a) = Σ_z |U_z ∩ {f=a+β_f z}|`.

Zentriere alle diese Verteilungen um ihren jeweiligen Mittelwert u_z/q und fasse sie als Vektoren über sämtliche ([f],a) auf. Jede Verschiebung der a-Werte ist eine Permutation, also bleibt die Norm des entsprechenden Vektors unverändert. Identität (2) gilt für jede einzelne Menge U_z, ohne jede Überdeckungsannahme. Der Vektor der Gesamtverteilung hat Norm höchstens `δ sqrt(A−1/q)` wegen (1), diesmal angewandt auf die ausgewählten g_f-Niveaus. Dreiecksungleichung liefert:

`√(A N0−N0²/q) ≤ δ√(A−1/q)+Σ_{z≠0}√(A u_z−u_z²/q)`.

Nach Division durch √A erhalten wir H-R:

**`√(N0(1−N0/(qA))) ≤ δ√(1−1/(qA)) + Σ_{z≠0}√(u_z(1−u_z/(qA))) ≤ δ + √(ℓ u)`**. ∎

Für u=0 reduziert sich die erste Ungleichung exakt auf H. Für das günstige Fenster δ=O(A/q²), bei r=4 oder 5 und u≤C A/q, gilt N0=(1+o(1))A und δ=o(√A). Daher notwendig

`ℓ u ≥ (1−o(1)) A`.

Folgerungen: `u ≥ (1−o(1))A/q` (weil ℓ≤q−1), und `ℓ ≥ (1−o(1))q/C`. Ausreißer in o(q) Schichten reichen nicht. Bei u=o(A/q) greift H-R ebenfalls. Für festes C<1 ist das gesamte Fenster in dieser Klasse ausgeschlossen.

**Geltungsgrenze:** H-R setzt eine geeignete *lineare* Referenzhyperebene H mit mindestens q+1 Spalten außerhalb voraus. Wenn P aus KV-L in der entsprechenden additiven Hülle liegt, dann folgt u≤|T\P| geteilt durch die Fasergröße. Für beliebiges nichtlineares P ist diese Voraussetzung nicht automatisch erfüllt. Auch ein großer fester C mit über Ω(q) Schichten verteilten Ausreißern bleibt offen. H-R benutzt die Unabhängigkeit von P bislang nicht; hier wäre der nächste strukturelle Hebel.

## 3. Abbruchgrenze und nächster echter Test

### 3.1 Hyperebenenbedingungen allein beweisen nicht das unbeschränkte Z-T

Für d=q und A=q^(q−1) wähle W⊆F_q^d zufällig, jeden Punkt unabhängig mit Wahrscheinlichkeit `(1+q⁻³)/q`. Erwartete Größe: A+A/q³. Eine beliebige affine Hyperebene hat erwartete Belegung `A/q+A/q⁴`. Chernoff liefert für Unterschreiten von A/q die Schranke exp(−Ω(A/q⁷)). Es gibt nur `q(q^d−1)/(q−1)` affine Hyperebenen. Die Vereinigungsabschätzung zeigt, dass für große q mit Wahrscheinlichkeit 1−o(1) alle diese Hyperebenen mindestens A/q Punkte treffen. Gleichzeitig liegt die Gesamtgröße mit Wahrscheinlichkeit 1−o(1) unter A+2A/q³ (ebenfalls Chernoff). Also existieren Mengen mit allen Hyperebenenbedingungen und Überschuss o(A/q²). Sie müssen nicht die geforderten Richtungsgeraden treffen.

Damit ist ein bloßer Ersatz der Geradenbedingungen durch Hyperebenenbedingungen im vollen Rang nicht ausreichend. Keine Extrapolation der Rang-4/5-Schranke.

### 3.2 Empfehlung: Gegenmodelle vor weiterem Beweis

Im Rang-5-Quotienten gezielt nach W mit δ=O(q), u=Θ(q²) und einer positiven Fraktion aller q Ausreißerschichten suchen. Die Gleichung H-R zeigt, dass andere Verteilungen nicht als asymptotische Gegenmodelle taugen. Zusätzlich die KV-L-Isolationsbedingung prüfen: Jeder Ausreißer muss seine sämtlichen Nachbarn in der Referenzhülle aus P verdrängen. Gesucht wäre eine Ineffizienz der Überlappungen dieser Nachbarschaften, die den Ausreißern das erforderliche Kompensieren der Hyperebenendefizite verbietet. **Offen.** Kein weiterer Angriff in diesem Durchgang.

## 4. Endliche Kontrolle und Beleggrenzen

Der folgende eigene Python-Code prüft an den vorhandenen Z-T-Zeugen (q=3, q=4/F4) die 2-Flächenüberdeckung, sämtliche ausgewählten Hyperebenenzahlen, die exakten Varianzidentitäten und die Varianzobergrenze; zusätzlich zwei künstliche Ausreißerfamilien (eine bzw. drei Schichten) als Kontrolle der robusten Form. Diese Zusatzfamilien sind keine KV-L-Gegenmodelle und liegen nicht im billigen Fenster. Die Wurzelungleichung wird ergänzend durch rationale Intervallarithmetik diagnostisch geprüft; der Beweis steht oben. Die Codeprüfung ist weder eine erschöpfende Suche noch eine unabhängige Gegenlese des Beweises.

### Code (`check.py`)

```python
from itertools import product, combinations
from fractions import Fraction
from collections import Counter
from math import isqrt

# Field encodings: F3 as integers, F4 = F2[a]/(a^2+a+1), 2=a.
def add(x,y,q): return x^y if q==4 else (x+y)%q
def neg(x,q): return x if q==4 else (-x)%q
def mul(x,y,q):
    if q!=4: return x*y%q
    z=0
    while y:
        if y&1: z^=x
        y>>=1; x<<=1
        if x&4: x^=7
    return z

def sm(xs,q):
    a=0
    for x in xs: a=add(a,x,q)
    return a

def dot(x,y,q): return sm((mul(a,b,q) for a,b in zip(x,y)),q)
def directions(q,d):
    return [f for f in product(range(q),repeat=d) if any(f) and next(a for a in f if a)==1]

def check(q,words,outliers=()):
    n=q+1; d=q; A=q**(d-1); J=n*(n-1)//2
    T=[tuple(map(int,w)) for w in words.split()]+list(outliers)
    assert len(T)==len(set(T))
    for i,j in combinations(range(n),2):
        proj={tuple(x[k] for k in range(n) if k not in (i,j)) for x in T}
        assert len(proj)==A
    U={z:[] for z in range(q)}
    for x in T: U[sm(x,q)].append(x[:-1])
    delta=len(T)-A; N0=len(U[0]); u=len(T)-N0
    fs=directions(q,d); assert len(fs)==(q**d-1)//(q-1)
    var0=Fraction(0); varall=Fraction(0); mincount=A*q
    varz=[Fraction(0) for z in range(q)]
    for f in fs:
        vals=list(f)+[0] # normalized column evaluations in H coordinates
        pair=next((i,j) for i,j in combinations(range(n),2) if vals[i]==vals[j])
        beta=vals[pair[0]]
        counts=[Counter(dot(f,x,q) for x in U[z]) for z in range(q)]
        shifted=[sum(counts[z][add(a,mul(beta,z,q),q)] for z in range(q)) for a in range(q)]
        assert min(shifted)>=q**(d-2)
        mincount=min(mincount,min(shifted))
        for z in range(q):
            varz[z]+=sum((Fraction(counts[z][a])-Fraction(len(U[z]),q))**2 for a in range(q))
        varall+=sum((Fraction(v)-Fraction(len(T),q))**2 for v in shifted)
    var0=varz[0]
    for z in range(q):
        assert varz[z]==A*len(U[z])-Fraction(len(U[z])**2,q)
    assert varall<=(A-Fraction(1,q))*delta**2
    # The robust inequality with exact square-root comparison via algebraic
    # rational interval arithmetic (scale 10^12); no floating-point tolerance.
    scale=10**12
    def root_interval(x):
        t=isqrt((x.numerator*scale**2)//x.denominator)
        return Fraction(t,scale),Fraction(t+1,scale)
    rhs0=(A-Fraction(1,q))*delta**2
    assert root_interval(var0)[0] <= root_interval(rhs0)[1]+sum(root_interval(x)[1] for x in varz[1:])
    if not u:
        assert q*delta**2 >= (q-1)*A+(q-2)*delta
    lb=next(k for k in range(A*q) if q*k*k >= (q-1)*A+(q-2)*k)
    print(f'q={q} d={d} |T|={len(T)} delta={delta} u={u} slices={[len(U[z]) for z in range(q)]} faces={J*A} dirs={len(fs)} min_hyperplane={mincount}')
    print(f'  var0={var0} var_selected={varall} cap={(A-Fraction(1,q))*delta**2} slice_variances={varz} exact_ZT_delta_lb={lb}')
    print('  all checks PASS')

W3='0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'
W4='00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303'
check(3,W3)
check(4,W4)
check(4,W4,[(0,0,0,a,add(a,1,4)) for a in range(4)])
check(4,W4,[(0,0,0,0,a) for a in range(1,4)])
for q in (3,4,5,7,11,101):
    vals=[]
    for d in (3,4,5):
        A=q**(d-1); lo,hi=0,A
        while lo<hi:
            mid=(lo+hi)//2
            if q*mid*mid >= (q-1)*A+(q-2)*mid: hi=mid
            else: lo=mid+1
        assert q*lo*lo >= (q-1)*A+(q-2)*lo
        assert q*(lo-1)**2 < (q-1)*A+(q-2)*(lo-1)
        vals.append(lo)
    print(f'q={q}: exact integer lower bound for delta (r=4,5,6) = {vals}')

```

### Unveränderte Rohausgabe

```text
q=3 d=3 |T|=13 delta=4 u=0 slices=[13, 0, 0] faces=54 dirs=13 min_hyperplane=3
  var0=182/3 var_selected=182/3 cap=416/3 slice_variances=[Fraction(182, 3), Fraction(0, 1), Fraction(0, 1)] exact_ZT_delta_lb=3
  all checks PASS
q=4 d=4 |T|=95 delta=31 u=0 slices=[95, 0, 0, 0] faces=640 dirs=85 min_hyperplane=16
  var0=15295/4 var_selected=15295/4 cap=245055/4 slice_variances=[Fraction(15295, 4), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)] exact_ZT_delta_lb=8
  all checks PASS
q=4 d=4 |T|=99 delta=35 u=4 slices=[95, 4, 0, 0] faces=640 dirs=85 min_hyperplane=17
  var0=15295/4 var_selected=16055/4 cap=312375/4 slice_variances=[Fraction(15295, 4), Fraction(252, 1), Fraction(0, 1), Fraction(0, 1)] exact_ZT_delta_lb=8
  all checks PASS
q=4 d=4 |T|=98 delta=34 u=3 slices=[95, 1, 1, 1] faces=640 dirs=85 min_hyperplane=16
  var0=15295/4 var_selected=4183 cap=73695 slice_variances=[Fraction(15295, 4), Fraction(255, 4), Fraction(255, 4), Fraction(255, 4)] exact_ZT_delta_lb=8
  all checks PASS
q=3: exact integer lower bound for delta (r=4,5,6) = [3, 5, 8]
q=4: exact integer lower bound for delta (r=4,5,6) = [4, 8, 15]
q=5: exact integer lower bound for delta (r=4,5,6) = [5, 11, 23]
q=7: exact integer lower bound for delta (r=4,5,6) = [7, 18, 46]
q=11: exact integer lower bound for delta (r=4,5,6) = [11, 36, 116]
q=101: exact integer lower bound for delta (r=4,5,6) = [101, 1011, 10151]
```
