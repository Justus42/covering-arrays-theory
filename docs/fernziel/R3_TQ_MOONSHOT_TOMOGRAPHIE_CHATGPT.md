# R3/R4 – Moonshot Z-T-TOMOGRAPHIE: Satz FT

**Datum:** 11.12.2026. **Status:** eigener allgemeiner Beweisvorschlag, noch nicht unabhängig gegengelesen; exakte endliche Kontrollen mit eigenem Code. Keine Repo-Änderung. Kein allgemeiner Z-T- oder KV-L-Beweis.

**Lesestand:** `Justus42/covering-arrays-theory`, `main @ 7d2c669d15bc2068861e0b3150e5daf61beb7279` ([Commit](https://github.com/Justus42/covering-arrays-theory/commit/7d2c669d15bc2068861e0b3150e5daf61beb7279)). Gelesen: [ZT-Abnahme Nr. 60–70](https://github.com/Justus42/covering-arrays-theory/blob/7d2c669d15bc2068861e0b3150e5daf61beb7279/docs/fernziel/R3_TQ_ZT_ABNAHME_CLAUDE.md), [Rang 6, §§1–5](https://github.com/Justus42/covering-arrays-theory/blob/d743cdbfab34cf67991c81c3ee7d5249c401ab47/docs/fernziel/R3_TQ_RANG6_CHATGPT.md), [Satz H / H-R](https://github.com/Justus42/covering-arrays-theory/blob/main/docs/fernziel/R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md), [Fable-Gegenlese H](https://github.com/Justus42/covering-arrays-theory/blob/d743cdbfab34cf67991c81c3ee7d5249c401ab47/docs/fernziel/claude/R3_TQ_GEGENLESE_H_FABLE.md), [Störung (88er-Zeuge)](https://github.com/Justus42/covering-arrays-theory/blob/7d2c669d15bc2068861e0b3150e5daf61beb7279/docs/fernziel/R3_TQ_ZT_STOERUNG_CHATGPT.md). Gezielt nach Fourier-Sekantenargumenten im Repo gesucht; keine identische Aussage gefunden. Keine vollständige Literatur- oder Prioritätsprüfung.

## 0. Ergebnis

**Satz FT (Beweisvorschlag).** Sei `q` eine Primzahlpotenz, `H = F_q^d` mit `d ≥ 2`, `C ⊂ H` eine Menge von mindestens `q+1` verschiedenen Punkten, `D` die Menge ihrer verschiedenen eindimensionalen Sekantenrichtungen. `W ⊂ H` treffe jede affine Gerade jeder Richtung aus `D`. Setze

- `A = q^(d−1)`, `δ = |W|−A`, `k = |D|`,
- `S = (1−1/q)A + (1−2/q)δ`.

Dann gelten die folgenden notwendigen Bedingungen:

```
S ≤ δ²,
S ≤ k(q−1)δ/q,
S ≤ (q−1)δ + sqrt((q−1)/k · S · (δ²−S)),          (FT-k)
S ≤ (q−1)δ + (q−1)sqrt(δ(δ²−S)/q).              (FT+)
```

Insbesondere

**`A + (q−2)/(q−1)·δ ≤ qδ + sqrt(q)·δ^(3/2)`**, also

**`A ≤ qδ + sqrt(q)·δ^(3/2)` (FT).**

Für jeden festen Quotientenrang `r = d+1 ≥ 5` folgt

`δ ≥ (1−o(1)) q^((2r−5)/3)`.

Dies schließt **alle** periodischen Rang-6-Punktmengen in einer F_q-linearen lateinischen Hülle aus dem Fenster `s = O(b/q²)` aus. In Rang 5 verbessert sich die Potenz; in Rang 7 nur die Konstante bzw. Ordnung gegenüber H. Für hohe Ränge kein vollständiger Beweis.

| Quotientenrang r | H (Ordnung) | FT (Ordnung, bzw. asymptotischer unterer Vorfaktor 1 für r≥5) | FT relativ zur Z-T-Skala |
|---|---:|---:|---:|
| 4 | q | Ω(q), H vorzuziehen | Ω(q) |
| 5 | q^(3/2) | q^(5/3) | q^(2/3) |
| 6 | q² | q^(7/3) | q^(1/3) |
| 7 | q^(5/2) | q³ | 1 |
| 8 | q³ | q^(11/3) | q^(−1/3) |

Die angegebenen Größen sind Untergrenzen, keine asymptotischen Gleichheiten für Optima.

**Endlicher Zusatz:** Für die volle F4-Hülle (`q=4`, `r=5`, `A=64`) schließt FT+ alle ganzzahligen `δ ≤ 9` aus. Neuer Intervallrand `10 ≤ s_min ≤ 24`. Für q=5, r=6 liefert FT+ `δ ≥ 40` (H: reell 22.662692…), für q=7, r=6 `δ ≥ 88` (H: reell 45.723733…). Diese Aussagen folgen aus exakter Arithmetik, nicht aus einem Solver.

## 1. Beweis

### 1.1 Frequenzen und positive Defekte

Identifiziere die dualen Frequenzen mit `f ∈ H*`, dem Raum F_q-linearer Formen. Fixiere einen nichttrivialen additiven Charakter `χ:F_q→C*`. Die Funktionen `χ∘f` durchlaufen alle additiven Charaktere von H genau einmal (auch bei Erweiterungskörpern: für f≠0 ist f surjektiv). Verwende die **unnormierte** Fouriertransformation

`F(x)=1_W(x)−1/q`, `Fhat(f)=Σ_x F(x) χ(f(x))`.

Für jede Richtung `v ∈ D` sei `E_v` die Funktion auf dem Quotienten `H/v`, definiert durch

`E_v(ℓ) = |W∩ℓ|−1`.

Hier ist v ein eindimensionaler Unterraum, ℓ eine seiner affinen Nebenklassen. Weil W eine Punktmenge ist und alle diese Geraden trifft,

```
0 ≤ E_v(ℓ) ≤ q−1,   Σ_ℓ E_v(ℓ)=δ,
Σ_ℓ E_v(ℓ)^2 ≤ (q−1)δ.                        (1)
```

Für `f ∈ v^⊥` ist `Fhat(f)` genau die Fouriertransformierte von `E_v` auf `H/v`: Die Charakterwerte sind auf jeder v-Geraden konstant. Daher

```
|Fhat(f)| ≤ δ                    (f∈v^⊥),
Σ_(f∈v^⊥) |Fhat(f)|² = A Σ_ℓ E_v(ℓ)² ≤ A(q−1)δ.  (2)
```

Das benutzt die q−1-Obergrenze der wirklichen Geradenüberschüsse, nicht nur deren Nichtnegativität.

### 1.2 Sekantenüberdeckung der dualen Frequenzen

Setze `m(f)=#{v∈D:f(v)=0}`. Dies zählt **verschiedene projektive Richtungen**, nicht Spaltenpaare. Für jedes f gilt `m(f)≥1`: Die mindestens q+1 Werte f(c), c∈C, liegen in F_q, also kollidieren zwei. Die zugehörige nichtnull Sekante wird von f annulliert. Das gilt auch bei f=0.

Insbesondere ergibt (2) für **jede** Frequenz `0≤X(f):=|Fhat(f)|²≤δ²`.

Wähle nun f gleichverteilt aus dem gesamten q^d-elementigen Dualraum, einschließlich 0. Für ein festes v ist der Indikator `I_v(f)=1_{f(v)=0}` Bernoulli mit Wahrscheinlichkeit 1/q. Für verschiedene v,w sind die gewählten Repräsentanten linear unabhängig, also sind `I_v,I_w` unabhängig. Daher exakt

`E m = k/q`, `Var(m) = k(q−1)/q²`.              (3)

Wichtig: Diese Paarunabhängigkeit gilt ohne allgemeine Lage und auch bei vielen mehrfach auftretenden Spaltensekanten, **weil D dedupliziert ist**.

### 1.3 Zwei Energieschranken

Parseval im gesamten H liefert

```
E X = Σ_x F(x)^2
    = |W|(1−1/q)^2 + (qA−|W|)/q²
    = (1−1/q)A + (1−2/q)δ = S.               (4)
```

Aus der punktweisen Schranke `X≤δ²` folgt `S≤δ²` und

`Var(X) ≤ E(δ²X)−S² = S(δ²−S)`.              (5)

Summiere (2) über die k Richtungen und teile durch `qA=q^d`:

```
E(mX) = (1/q) Σ_(v∈D) Σ_ℓ E_v(ℓ)²
      ≤ k(q−1)δ/q.                           (6)
```

Da m≥1 und X≥0, ist zugleich `S≤E(mX)`, somit

`S/k ≤ (q−1)δ/q`.                             (7)

### 1.4 Kovarianzschluss

Aus Cauchy–Schwarz, (3), (5) und (6):

```
(k/q) S = E(mX) − Cov(m,X)
        ≤ k(q−1)δ/q + sqrt(Var(m)Var(X))
        ≤ k(q−1)δ/q + sqrt(k(q−1)S(δ²−S)/q²).
```

Multipliziere mit q/k. Das ist FT-k. Einsetzen von (7) unter der Wurzel gibt FT+:

`S ≤ (q−1)δ + (q−1)sqrt(δ(δ²−S)/q)`.

Weil `S≥0`, darf unter der Wurzel `δ²−S` durch `δ²` ersetzt werden. Dividiere durch `(q−1)/q` und setze (4) ein:

`A + (q−2)/(q−1)δ ≤ qδ + sqrt(q)δ^(3/2)`.

Da q≥2, ist der zusätzliche linke Term nichtnegativ. FT folgt. □

### 1.5 Asymptotik und Anwendung auf Z-T

Setze `M=(A²/q)^(1/3)` und `z=δ/M`. FT impliziert

`1 ≤ (q²/A)^(1/3)·z + z^(3/2)`.

Wenn `A/q²→∞`, folgt `z≥1−o(1)` (für z≥1 trivial, für z<1 verschwindet der erste Term gleichmäßig). Insbesondere für jeden festen r≥5:

`δ ≥ (1−o(1)) q^((2r−5)/3)`.

Für kurze Arrays `T=Λ⁻¹(W)⊆L=ker ℓ`, `Λ` surjektiv vom Rang r, alle Koeffizienten von ℓ nichtnull, sei `H=ker α`, wobei `ℓ=αΛ`. Wie in H/RANG6: Die normalisierten Spalten liegen in einer affinen Schicht parallel zu H, ihre Differenzen bestimmen D, und W trifft alle affinen D-Geraden. Sind zwei normierte Spalten gleich, verlangt die Paarebenenbedingung bereits `W=H`; FT ist dann trivial. Sonst liefert C die Voraussetzungen von FT.

`b=q^(q−1)`, `s=q^(q+1−r)δ`, also

`s/(b/q²)=δ/q^(r−4) ≥ (1−o(1)) q^((7−r)/3)`.

Rang 5 und 6 liefern einen divergierenden Faktor. Insbesondere gilt im Rang 6 `s ≥ (1−o(1))b/q^(5/3)` (vorher nur Ordnung b/q²). Die Aussage ist nicht auf echte Periodizität beschränkt, soweit der volle Rang gleich 6 ist (q=5); sie impliziert jedoch nicht Z-T für alle additiven Hüllen bei wachsendem q.

**Lange Arrays:** Dieselbe Argumentation funktioniert für die ursprünglichen q+2 Spalten und eine Quotientenmenge in einer affinen Hyperebene, wie in H §1.5. Bei unabhängigen Spaltenpaaren höchstens eine Spalte in H, also mindestens q+1 außerhalb; wähle diese. Abhängige Paare erzwingen mindestens qA Punkte. Das Verhältnis zur langen Zielskala B/q² ist wieder δ/q^(r−4). Damit auch diese Hyperebenenklasse in Rang 6 ausgeschlossen. Keine Aussage über beliebige W außerhalb einer Hyperebene.

## 2. Warum dies ein anderer Hebel als H ist

H benutzt die Tatsache, dass jede affine Hyperebene eine D-Richtung enthält, und summiert ihre Belegungsvarianzen. FT arbeitet mit den **tatsächlichen Geradenüberschüssen**. Zwei zusätzliche Informationen werden gekoppelt:

1. Das spektrale Gewicht X kann nicht groß sein, wenn viele Geradenüberschüsse fehlen. Jede einzelne Richtung hat ein quadratisches Energiebudget `(q−1)δ`.
2. Die Überdeckungsmultiplizität m der Frequenzen hat eine exakt berechenbare Varianz, unabhängig von der Spaltenlage. Eine große Energie S lässt sich nicht beliebig stark in den Frequenzen kleiner Multiplizität konzentrieren, weil auch X punktweise durch δ² beschränkt ist.

Dadurch entsteht die kubische Skala A²/q ≤ ungefähr δ³. Der Beweis benötigt weder eine universelle Kodimension-2-Kollision (widerlegt in Nr. 69) noch die Klassifikation nichtzylindrischer Rang-6-Bauten.

## 3. Exakte endliche Kontrolle

Eigener Code enumeriert sämtliche Geradenquotienten und alle Frequenzen der vier angegebenen Testinstanzen. Er prüft die Fourierenergie **exakt**, ohne Gleitkommazahlen: bei q=4 per Spurzeichen auf F4; in den verwendeten Primkörper-Instanzen über die zirkuläre Autokorrelation der Symbolhäufigkeiten (die nichtnull Koeffizienten stimmen jeweils überein). q=3-Zeuge aus Z-T exakt, q=4-Zeuge aus dem ungestörten Pilot, ferner zwei eigene einfach konstruierte positive Kontrollen. Keine Suche nach besseren Zeugen. Alle Kontrollen erfolgreich.

FT+ ist mit `S` rational prüfbar, wenn `δ²≥S`: Ist `R=S−(q−1)δ>0`, quadriere und prüfe

`R² ≤ (q−1)² δ(δ²−S)/q`.

Die Zulässigkeitsbedingung ist monoton in δ≥0: Für δ²≥S ist δ²−S nichtfallend (Ableitung `2δ−(q−2)/q≥0`), R ist streng fallend, rechte Seite nichtfallend. Auch δ²≥S selbst gilt ab seiner positiven Wurzel. Die kleinsten zulässigen ganzzahligen δ im Log sind daher exakte notwendige Untergrenzen. Keine Aussage, dass sie erreicht werden.

## 4. Grenze und nächster Angriff

- Die ursprüngliche Tomographie-Zielvermutung für **beliebige** vorzeichenbehaftete Maße mit positiven Linienprojektionen wurde weder bewiesen noch widerlegt. Der LP-Gegenmodelltest wurde nicht ausgeführt; stattdessen wurde die 0/1-Eigenschaft direkt verwendet (1) und (4). Das ist eine bewusste Änderung des Angriffs, kein Nachweis der allgemeinen Vermutung.
- Rang 7: FT ergibt nur `δ≥(1−o(1))q³`, also noch kein Z-T. Voller wachsender Rang sowie nichtlineare Hüllen und KV-L bleiben offen. H-R lässt sich nicht ohne neue Herleitung mit FT kombinieren.
- Ein konkretes Anschlussziel folgt aus (6): Für jedes h>0 gilt `S ≤ δ²·P(m<h) + k(q−1)δ/(qh)` (splitte nach m<h). Im Rang 7 und Fenster δ≤C q³ ist wegen (7) bereits k=Ω(q²). Es würde genügen, für jedes feste h die Zahl der Frequenzen mit m<h als o(q^(d−1)) zu zeigen, uniform in diesen Sekantenlagen. Dann wähle h hinreichend groß abhängig von C. Das ist **nur eine hinreichende, offene Bedingung**, keine Vermutung mit gesicherter Plausibilität; strukturierte C mit vielen parallelen Sekanten sind zuerst als Gegenkandidaten zu untersuchen. Alternativ kontrolliere direkt die X-Energie auf den Ausnahmefrequenzen statt nur deren Anzahl.
- Der wichtigste nächste Robustheitshebel wäre die Ersetzung der nichtnegativen E_v durch gestörte Projektionen unter dem KV-L-Budget. Die einfache Dreiecksungleichung reicht nicht automatisch: Ausreißer können pro Richtung negative Defekte von Größenordnung A/q verdecken, größer als die Z-T-Zielskala. Kein Robustheitssatz beansprucht.

## 5. Abbruch / Übergabe

Ein skalierender Rang-6-Ausschluss ist erreicht. Keine weitere Heuristik und keine Behauptung über Rang 7. Gegenlese empfohlen: Fourier-Normierung und Erweiterungskörper (§1.1), Distinktheit der Richtungen und Paarunabhängigkeit (§1.2), Faktor q in (6), Kovarianz und Eliminierung von k (§1.4), Rückübersetzung (§1.5), endlicher Rand 10. Die gesamte Beweisführung ist kurz genug für unabhängige Handprüfung. Keine Repo-Änderung, keine Einreichung, keine externe Neuheitsbehauptung.

## Anhang A – Vollständig ausgeführter Python-Code

```python
from itertools import product, combinations
from fractions import Fraction as Q
from collections import Counter
from functools import reduce
import operator

T3='0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'
T4='10221 00123 00231 23320 00312 00330 01001 01100 22110 01122 20130 01203 01313 02002 02013 12311 02233 13031 02121 03113 03210 22000 02020 00033 21030 10023 10032 10111 03232 10320 21300 11110 11202 12333 11231 10001 11321 22220 21021 22101 11011 12322 33110 12131 13103 13112 12201 13200 00303 20013 20200 20211 20222 20310 21012 03311 31200 21120 21223 33231 13121 03223 13301 22132 33303 02323 23133 23230 23302 01133 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 12030 33022 23010 22303 03003 32320'

def mul(q,a,b):
    if q!=4:return a*b%q
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return z

def add(q,a,b):return a^b if q==4 else (a+b)%q

def sub(q,a,b):return a^b if q==4 else (a-b)%q

def dot(q,a,b):return reduce(lambda x,y:add(q,x,y),(mul(q,x,y) for x,y in zip(a,b)),0)

def norm(q,v):
    p=next(x for x in v if x)
    t=next(t for t in range(1,q) if mul(q,t,p)==1)
    return tuple(mul(q,t,x) for x in v)

def h2(q,a,delta,S):
    # exact square of Fourier magnitude, no floating point
    if q==4:
        x=sum(n*(1 if (t^mul(4,t,t))==0 else -1) for t,n in enumerate(a))
        return x*x
    c=[sum(a[t]*a[(t-j)%q] for t in range(q)) for j in range(q)]
    assert len(set(c[1:]))==1 # true for all the particular test cases
    return c[0]-c[1]

def allowed(q,A,k,delta):
    S=Q((q-1)*A+(q-2)*delta,q)
    if S>delta**2 or S>Q(k*(q-1)*delta,q):return False
    R=S-(q-1)*delta
    if R<=0:return True
    return R*R<=Q(q-1,k)*S*(delta**2-S)

def allowed_independent(q,A,delta):
    S=Q((q-1)*A+(q-2)*delta,q)
    if S>delta**2:return False
    R=S-(q-1)*delta
    return R<=0 or R*R<=Q((q-1)**2,q)*delta*(delta**2-S)

def check(q,d,C,W,label):
    V=list(product(range(q),repeat=d)); A=q**(d-1); N=len(W); delta=N-A
    assert len(set(C))==q+1 and delta>0
    D={norm(q,tuple(sub(q,a,b) for a,b in zip(u,v))) for u,v in combinations(C,2)}
    k=len(D); D=sorted(D); excess2=[]
    for v in D:
        j=next(i for i,t in enumerate(v) if t)
        assert v[j]==1
        def proj(x):return tuple(sub(q,x[i],mul(q,x[j],v[i])) for i in range(d) if i!=j)
        cnt=Counter(proj(x) for x in W)
        assert len(cnt)==A and all(1<=n<=q for n in cnt.values())
        assert sum(n-1 for n in cnt.values())==delta
        excess2.append(sum((n-1)**2 for n in cnt.values()))
    sumX=sumX2=sumM=sumM2=sumMX=0; mx=0; minM=k
    for f in V:
        m=sum(dot(q,f,v)==0 for v in D)
        if not any(f):X=delta**2
        else:
            h=Counter(dot(q,f,x) for x in W)
            X=h2(q,[h[t] for t in range(q)],delta,0)
        assert m>=1 and 0<=X<=delta**2
        sumX+=X;sumX2+=X*X;sumM+=m;sumM2+=m*m;sumMX+=m*X;mx=max(mx,X);minM=min(minM,m)
    S=Q(sumX,len(V)); Em=Q(sumM,len(V)); Var=Q(sumM2,len(V))-Em**2
    EmX=Q(sumMX,len(V)); VarX=Q(sumX2,len(V))-S*S
    assert S==Q((q-1)*A+(q-2)*delta,q)
    assert Em==Q(k,q) and Var==Q(k*(q-1),q*q)
    assert EmX==Q(sum(excess2),q)
    assert EmX<=Q(k*(q-1)*delta,q)
    assert (EmX-Em*S)**2<=Var*VarX and VarX<=S*(delta**2-S)
    assert allowed(q,A,k,delta) and allowed_independent(q,A,delta)
    print(f'{label}: q={q} d={d} k={k} A={A} N={N} delta={delta} min_m={minM}')
    print(f'  EX={S} Em={Em} Var_m={Var} EmX={EmX} Var_X={VarX} sum_e2={sum(excess2)} max_X={mx}')
    print('  all lines, Fourier and covariance identities: PASS (exact rational/integer)')

def simplex(d):return [(0,)*d]+[tuple(int(i==j) for i in range(d)) for j in range(d)]

def witness(q,s):
    pts=[tuple(map(int,t)) for t in s.split()]
    assert all(dot(q,x,(1,)*len(x))==0 for x in pts)
    return {x[:-1] for x in pts}

check(3,3,simplex(3),witness(3,T3),'repo q3 witness')
check(4,4,simplex(4),witness(4,T4),'repo F4 witness')
q=5;d=2
C=[(t,0) for t in range(q)]+[(0,1)]
W={x for x in product(range(q),repeat=d) if x[0]==0 or x[1]==0}
check(q,d,C,W,'planar cross (repeated secants)')
q=5;d=5
f=(0,1,2,3,4);g=(1,0,0,0,0)
W={x for x in product(range(q),repeat=d) if dot(q,f,x)==0 or dot(q,g,x)==0}
check(q,d,simplex(d),W,'rank6 two hyperplanes')
# Negative control: a hyperplane alone misses the tangent lines, and the bound fails.
assert not allowed_independent(5,625,0)
print('negative control delta=0 rejected: PASS')
for q,r in [(3,4),(4,5),(5,6),(7,6),(11,6),(101,6),(101,7),(1009,6)]:
    A=q**(r-2);k=q*(q+1)//2
    # first integer satisfying necessary rank-independent condition; no solver.
    lo=0;hi=A
    while lo<hi:
        mid=(lo+hi)//2
        if allowed_independent(q,A,mid):hi=mid
        else:lo=mid+1
    assert lo==0 or not allowed_independent(q,A,lo-1)
    print(f'bound q={q} r={r} A={A}: FT minimum allowed delta={lo}')

```

## Anhang B – Unveränderte Rohausgabe (stdout und stderr)

```text
repo q3 witness: q=3 d=3 k=6 A=9 N=13 delta=4 min_m=1
  EX=22/3 Em=2 Var_m=4/3 EmX=40/3 Var_X=350/9 sum_e2=40 max_X=16
  all lines, Fourier and covariance identities: PASS (exact rational/integer)
repo F4 witness: q=4 d=4 k=10 A=64 N=88 delta=24 min_m=1
  EX=60 Em=5/2 Var_m=15/8 EmX=120 Var_X=25584 sum_e2=480 max_X=576
  all lines, Fourier and covariance identities: PASS (exact rational/integer)
planar cross (repeated secants): q=5 d=2 k=6 A=5 N=9 delta=4 min_m=1
  EX=32/5 Em=6/5 Var_m=24/25 EmX=48/5 Var_X=1296/25 sum_e2=48 max_X=16
  all lines, Fourier and covariance identities: PASS (exact rational/integer)
rank6 two hyperplanes: q=5 d=5 k=15 A=625 N=1125 delta=500 min_m=1
  EX=800 Em=3 Var_m=12/5 EmX=4800 Var_X=180610000 sum_e2=24000 max_X=250000
  all lines, Fourier and covariance identities: PASS (exact rational/integer)
negative control delta=0 rejected: PASS
bound q=3 r=4 A=9: FT minimum allowed delta=3
bound q=4 r=5 A=64: FT minimum allowed delta=10
bound q=5 r=6 A=625: FT minimum allowed delta=40
bound q=7 r=6 A=2401: FT minimum allowed delta=88
bound q=11 r=6 A=14641: FT minimum allowed delta=256
bound q=101 r=6 A=104060401: FT minimum allowed delta=46816
bound q=101 r=7 A=10510100501: FT minimum allowed delta=1026967
bound q=1009 r=6 A=1036488922561: FT minimum allowed delta=10177795
```
