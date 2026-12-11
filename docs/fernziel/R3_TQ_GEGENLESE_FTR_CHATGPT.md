# R3/R4 – Gegenlese FT-R (Fable)

| Teilfrage | Urteil | vorgeschlagene Belegart | Stelle |
|---|---|---|---|
| 1: Geradendefekte | richtig; die alte Obergrenze für E entfällt ebenfalls, wie Fable selbst sagt | B (unabhängige Handrechnung), Code | §1 |
| 2: FT-R | richtig; Grenzfall FT+ mit der automatischen Fallunterscheidung S₀≤τ bzw. S₀>τ | B, ergänzende exakte Kontrollen | §2 |
| 3: Fenster, Energie und Rang 6 | richtig nach zwei kurzen Präzisierungen: Fehlerterm und Eliminierung der festen Ausreißerkonstante C | B nach Einfügung von §3 | §3 |
| 4: Exakte Kontrollen | 6 geometrische Fälle PASS für alle anwendbaren Tests; 0 davon im bedingten Ast S₀≥τ; 1 zusätzlicher synthetischer Momententest PASS | Code, nicht erschöpfend | §4, Anhang |

**Gesamturteil für Nr. 75: richtig in der Kernaussage, mit kleinen Beweispräzisierungen abnahmefähig (B).** Kein Gegenbeispiel zu FT-R. Kein allgemeiner Ausschluss von KV-L. Keine Erweiterung auf Rang 7. Die Abbruchregel wird nicht ausgelöst.

## Lesestand

11.12.2026. `Justus42/covering-arrays-theory`, `claude/zt-rang7`, Commit [`96b66eaca21c48e0188f9507260a2c74bc4b769f`](https://github.com/Justus42/covering-arrays-theory/commit/96b66eaca21c48e0188f9507260a2c74bc4b769f). Alle sechs Dateien zusätzlich unter diesem Commit abgerufen, Blob-SHAs gegenüber dem Branch-Abruf bestätigt:

| Datei (unter docs/fernziel/) | Blob-SHA | Lesebereich |
|---|---|---|
| AUFTRAG_CHATGPT_GEGENLESE_FTR.md | d26016e7199ef322fe6d85294754b744001520ef | vollständig |
| claude/R3_TQ_FT_STOERUNG_FABLE.md | 8ed1fa96e77e1c0ce0f6dc03487aa92e64a128b5 | vollständig |
| R3_TQ_MOONSHOT_TOMOGRAPHIE_CHATGPT.md | f5222a0398547439fde05a6998f585488d8d7dc9 | §1 |
| R3_TQ_MOONSHOT_HYPEREBENEN_CHATGPT.md | 00bcd9aeda10c0d5a1e9d7ee6780bc830b43cab1 | §2, Zeugen aus §4 |
| claude/R3_TQ_WEG4_FABLE.md | 6f8ab0fa5a67ec87012b803e56f38c50f9b346c0 | §4.2 |
| R3_TQ_ZT_ABNAHME_CLAUDE.md | 7d4011bee023d098d12f15d48b54ceff2ccb41d4 | Nachtrag 3, Nr. 75 |

Read-only; keine Repo-Änderung. Die Gegenlese betrifft die im Auftrag spezifizierten Aussagen, nicht die unbewiesenen weiteren Skizzen aus Fable §3.

## 1. Ansatz: die Energie überlebt

Sei V=F_q v ⊕ H, d=dim H, A=q^(d−1), W=U₀ ∪ O, N₀=A+δ−u, u=|O|. Die q+1 normierten Spalten v+c_i sind verschieden, ihre paarweisen Differenzrichtungen bilden die deduplizierte Menge D. Für jedes gewählte Paar i,j mit Richtung ν ist

π(zv+x)=x−zc_i mod ν.

Der Kern ist genau span(v+c_i,v+c_j), denn x−zc_i∈ν ist äquivalent zu zv+x=z(v+c_i)+t(c_j−c_i). Es gibt A Nebenklassen. Jede wird von W getroffen. Auf dem Quotienten gelten exakt

- G(ℓ)=|U₀∩ℓ|−1 ∈ [−1,q−1];
- R(ℓ)=Anzahl Ausreißer in π⁻¹(ℓ) ≥0;
- E=G+R≥0, ΣE=δ, ΣG=δ−u, ΣR=u.

Sei μ=Anzahl der G=−1. Dann μ≤u, weil in jeder solchen Klasse mindestens ein Ausreißer nötig ist. Die Summe der positiven G ist δ−u+μ≥0, also μ≥u−δ. Für positive G gilt G²≤(q−1)G. Deshalb

ΣG² ≤ μ+(q−1)(δ−u+μ) = (q−1)(δ−u)+qμ ≤ (q−1)δ+u=τ.

Das gilt auch für δ=0 und für jedes einzelne Paar. Lemma B stimmt ebenfalls: auf R≥1 ist E=(R−1)+|U₀∩ℓ|; die Summe dieser beiden nichtnegativen Beiträge ist höchstens δ. Insbesondere gelten beide behaupteten Einzelgrenzen sogar gemeinsam.

**Welche Aussage bricht?** Die ursprüngliche punktweise FT-Schranke |F̂₀(f)|≤δ gilt nicht mehr. Die obere Schranke E≤q−1 für den gesamten Paarebenendefekt geht ebenfalls verloren (Fable erwähnt dies ausdrücklich); ihre Rolle in der Richtungsenergie wird durch obige G-Abschätzung ersetzt. Die Varianzobergrenze FT (5) folgt nicht mehr. Parseval, Richtungsüberdeckung, Paarunabhängigkeit und die gewichtete Energie bleiben bestehen, mit τ statt (q−1)δ. Die Warnung „nur die punktweise Schranke“ ist in genau diesem Sinne richtig, nicht als Behauptung, dass auch E≤q−1 erhalten bleibe.

Der OA-Test im Anhang zeigt einen tatsächlichen Bruch: q=3, δ=0, u=6, max |F̂₀|²=36, während die alte Schranke 0 wäre. Gleichzeitig ist max ΣG²=6=τ. Die Energieabschätzung kann also sogar Gleichheit erreichen.

## 2. FT-R – unabhängige Herleitung Schritt für Schritt

### 2.1 Parseval und Richtungsenergie (Fable Schritte 1–3)

Fixiere einen nichttrivialen additiven Charakter χ von F_q. Für jedes f∈H* sei F̂₀(f)=Σ_x (1_U₀(x)−1/q)χ(f(x)) und X=|F̂₀|². Diese Parametrisierung erfasst alle additiven Charaktere genau einmal: die Differenz zweier verschiedener F_q-Linearformen ist surjektiv und kann daher nicht überall im Kern von χ liegen. Mittelwerte sind über alle qA Frequenzen einschließlich 0 zu bilden. Parseval liefert

S=EX=N₀(1−1/q)²+(qA−N₀)/q²
 = (1−1/q)A+(1−2/q)(δ−u)=S₀.

S>0, denn 1_U₀−1/q ist nirgends null. Auf ν⊥ ist die Transformierte die Quotiententransformierte von G (die Konstante 1/q summiert sich auf einer Geraden zu 1). Daher

Σ_{f⊥ν} X(f)=A Σ_ℓ G(ℓ)²≤Aτ.

m(f)=Anzahl der ν∈D mit f(ν)=0 ist mindestens 1, da q+1 Punkte nur q Werte haben. Für zwei verschiedene ν sind ihre Repräsentanten unabhängig, daher die beiden Annullierungsindikatoren unabhängig. Folglich Em=k/q, Var m=k(q−1)/q². Summation über die deduplizierten Richtungen und Division durch qA ergibt

S≤E(mX)=(1/q)Σ_ν Σ_ℓ G_ν²≤kτ/q.  (a)

Insbesondere τ>0 und k≥qS/τ. Die Division in (b) ist somit immer zulässig.

### 2.2 Kovarianz (Schritt 4)

Setze Q=EX². Dann Cov(m,X)=E(mX)−(k/q)S≤−(k/q)(S−τ). Nur falls S≥τ kann die rechte Seite nach Vorzeichenwechsel und Quadrieren benutzt werden. In diesem Fall gilt

(k/q)²(S−τ)² ≤ Cov(m,X)² ≤ k(q−1)/q² · (Q−S²).

Somit Q≥S²+k(S−τ)²/(q−1)≥S²+qS(S−τ)²/((q−1)τ)=: L.

Der Fall S=τ ist erlaubt, dann reduziert sich die Schranke auf Jensen. Für S<τ darf (b) nicht durch blindes Quadrieren behauptet werden. Fables Voraussetzung ist korrekt.

### 2.3 Fortsetzung und punktweise Schranke (Schritt 5)

Wähle zu f ein Paar mit f(c_i)=f(c_j)=β_f. Die lineare Fortsetzung g_f(zv+x)=f(x)−β_f z annulliert dessen Paarebene. Außerdem gilt g_f(zv+x)=f(x−zc_i), also stimmt das Vorzeichen mit π überein. Somit ist R̂(f)=Σ_{w∈O} χ(g_f(w)) und Ê(f)=F̂₀(f)+R̂(f). Aus E≥0 und ΣE=δ folgt |Ê|≤δ. Für y=|R̂| gilt also

|F̂₀|≤δ+y,    X≤(δ+y)².

Bei f=0 ist g_f=0 und die Identität lautet δ=(δ−u)+u; kein Sonderverlust an der Nullfrequenz.

### 2.4 Viertes Moment (Schritt 6)

Mit M₄=Ey⁴ folgt aus der punktweisen Schranke

√Q ≤ ||√X(δ+y)||₂ ≤ δ√S+√E(X y²) ≤ δ√S+(Q M₄)^(1/4).

Der zweite Schritt ist Minkowski für die L²-Norm, der dritte Cauchy–Schwarz. Setze t=Q^(1/4), a=(δ²S)^(1/4), b=M₄^(1/4). Dann t²≤a²+bt. Die positive Wurzel gibt t≤(b+√(b²+4a²))/2≤a+b, da √(b²+4a²)≤b+2a. Damit ist der erste Teil von (c) bewiesen, ohne Division durch möglicherweise verschwindendes δ oder M₄.

### 2.5 Additive Energie (Schritt 7)

f↦g_f ist injektiv, da die Einschränkung auf H gerade f ist. In V* expandiert man die vierte Potenz und summiert die Charaktere aus:

Σ_g |Σ_{w∈O}χ(g(w))|⁴ = q^(d+1) · #{(a,b,c,e)∈O⁴:a+b=c+e} = q^(d+1) Λ(O).

Diese Gleichung ist auch in Charakteristik 2 und in Erweiterungskörpern korrekt. Wegen Nichtnegativität aller Summanden und Injektivität gilt M₄≤q^(d+1)/(q^d) · Λ(O)=qΛ(O). Der Faktor q stimmt, nicht q−1. Insgesamt folgt im Bereich S≥τ genau die behauptete Ungleichung

**L^(1/4) ≤ (δ²S)^(1/4)+(qΛ(O))^(1/4)**,

wobei L=S²+qS(S−τ)²/((q−1)τ). Damit sind (a), (b), (c) und FT-R richtig.

### 2.6 Grenzfall u=0 (Präzisierung)

Dann Λ=M₄=0, S=S_FT, τ=(q−1)δ, und (c) liefert Q≤δ²S. Zusammen mit Jensen erhält man S≤δ². Für S>τ sind (b)+(c) äquivalent zu

(S−τ)²≤(q−1)τ/q · (δ²−S) = (q−1)²δ/q · (δ²−S),

also genau FT+. Für S≤τ gilt FT+ bereits automatisch, da der Radikand nichtnegativ ist. Der Grenzfall ist somit exakt FT+ (mit der separat vorhandenen Bedingung S≤δ²), nicht nur eine asymptotische Version. Die Formulierung in Fable ist richtig, wenn die Fallunterscheidung mitgelesen wird.

## 3. Folgerungen im Fenster

### 3.1 Energie, Rang 5 und 6

Seien C₀>0, C≥0 feste Konstanten, δ≤C₀ A/q², u≤CA/q. Dann gleichmäßig in diesem Fenster

S≥A(1−(1+C)/q), S=A(1+O(1/q)), τ≤(C₀+C)A/q.

Für große q ist daher S>τ. Setze D₀=C₀+C. Aus L≥qS(S−τ)²/((q−1)τ) folgt

L ≥ (1−O(1/q)) q A²/D₀.

Ferner ρ=δ²S/L≤(1+O(1/q)) C₀²D₀ A/q⁵, also ρ=O(q^(−2)) in Rang 5 (A=q³), ρ=O(q^(−1)) in Rang 6 (A=q⁴). FT-R ergibt für große q (ρ<1)

Λ(O)≥(L/q)(1−ρ^(1/4))⁴
     ≥ (1−O(1/q+ρ^(1/4))) A²/D₀.

**Kleine Reparatur:** In Fables letzter Anzeige steht nur O(ρ^(1/4)). Das unterdrückt den bereits vorhandenen Fehler O(1/q). Mit dem hier angegebenen zusätzlichen Term (oder mit der gleichmäßigen oberen Schranke für ρ anstelle des tatsächlichen ρ) ist die Rechnung sauber. Auch die Aussage in den tragenden Stellen, ρ→0 „genau“ für A=o(q⁵), ist als Aussage über die *gleichmäßige hinreichende Abschätzung* zu lesen, nicht als notwendige Bedingung für jedes einzelne W. Die geforderte asymptotische Aussage bleibt unverändert:

**Λ(O) ≥ (1−o(1)) A²/(C₀+C).**

Der Fehler ist gleichmäßig bei festen C₀,C. Keine Rundung.

### 3.2 Anzahl der Ausreißer in Rang 6: C₀ statt C₀+C

Für jedes geordnete Tripel a,b,c∈O gibt es höchstens ein e mit a+b=c+e, daher Λ≤u³. Die direkte Anwendung von §3.1 ergibt zunächst nur u≥(1−o(1))(C₀+C)^(−1/3) q^(8/3). Der im Auftrag verlangte stärkere Vorfaktor C₀^(−1/3) ist dennoch richtig; Fable hat die nötige Fallunterscheidung ausgelassen.

Sei A=q⁴, δ≤C₀q², C₀>0 fest. Wenn u≥q^(17/6), dann ist u/q^(8/3)≥q^(1/6)→∞, und die Behauptung folgt unmittelbar. Sonst ist u<q^(17/6)=o(q³). Nun gelten S=(1+o(1))q⁴, τ≤C₀q³+q^(17/6)=(C₀+o(1))q³. Also folgt mit exakt derselben Rechnung aus §3.1 (direkt mit dieser τ-Obergrenze)

L≥(1−o(1))q⁹/C₀,   δ²S/L=O(q^(−1)),

Λ(O)≥(1−o(1))q⁸/C₀.

Mit Λ≤u³ folgt schließlich

**u ≥ (1−o(1)) C₀^(−1/3) q^(8/3).**

Diese Herleitung ist uniform für festes positives C₀; eine zusätzliche feste obere Schranke für u ist für K1 nicht nötig. Damit ist der von Fable behauptete Vorfaktor bestätigt, nicht durch einen unzulässigen Austausch von C₀+C gegen C₀. Der Fall C₀=0 ist in dieser Schreibweise nicht enthalten.

### 3.3 Einordnung und Grenzen

Die übrigen unmittelbar aus der Energieschranke abgeleiteten K2/K3 stimmen: Mit r_O(t)=|O∩(O+t)| gilt Λ=Σ_t r_O(t)²≤u²+u² max_{t≠0}r_O(t), weil Σ_t r_O(t)=u². Zusammen mit u≤CA/q ergibt sich für C>0 genau max_{t≠0}r_O(t)≥(1−o(1))q²/(C²(C₀+C))−1. Für Rang 5 gilt u³≤C³A², also die angegebene Energie-Untergrenze relativ zu u³. Bei C=0 entfällt die Division; dann schließt FT-R das Fenster bereits aus.

Für KV-L §4.2: Liegt P in der geeigneten F_q-linearen Hülle L=Λ⁻¹(H) und T=Λ⁻¹(W), so ist jede Ausreißerfaser von P disjunkt. Mit Fasergröße h ergibt sich u h≤|T\P|≤C₁ b/q, b=A h; also u≤C₁ A/q. Für den Spezialwert C₁=7C₀ folgen die angegebenen Nenner 8C₀ und 392C₀³. Das ist eine bedingte Strukturaussage, keine Widerlegung allgemeiner KV-L-Konfigurationen. Fables weitergehende Prüffamilie und Sekantenskizze in §3 sind ausdrücklich nicht Teil der hier beantragten Abnahme und bleiben Skizze/offen; Nr. 75 sollte nicht auf diese Aussagen erweitert werden. Kein neuer Satz.

## 4. Eigener Code: exakte Kontrollen und Beleggrenze

Der Anhang benutzt ausschließlich Python-Standardbibliothek. Die bekannten q=3- und q=4-Zeugen stammen aus H-R §4. Die 9-Punkte-OA wurde bei einer kleinen explorativen MILP-Suche gefunden; ihre Überdeckung wird hier vollständig und unabhängig von Solverstatus geprüft. Es wird keine Optimalität aus der Suche übernommen. Die zusätzlichen Ausreißer sind einmal eine affine Gerade, einmal über Schichten verstreute Punkte. Alle sechs Punktmengen werden auf sämtliche 2-Flächen geprüft. Für jedes Paar werden die Quotientendefekte, Energien und Fourieridentitäten geprüft; außerdem die Richtungszählung, die Momentengleichungen, der Faktor q in der vierten Fourierenergie, die punktweise Schranke und die Schritte von (c).

Die Fourierwerte sind exakt: F3 in Z[ω] mit ω²+ω+1=0, F4 mit dem reellen Spurcharakter. Alle Mittelwerte sind Fraction. Wurzelvergleiche benutzen ausschließlich rationale einschließende Intervalle; eine Behauptung gilt nur dann als bestätigt, wenn die obere linke Schranke ≤ der unteren rechten ist. Gleiche Radikalterme werden vor dem Vergleich exakt gekürzt. Kein Gleitkomma und kein Toleranz-PASS. Ein früher Versuch der Intervallprüfung konnte bei einer exakten Gleichheit nicht entscheiden; deshalb wurde die exakte Kürzung gleichwertiger Radikalterme ergänzt. Die unten wiedergegebene Ausgabe ist die unveränderte Standardausgabe des abschließenden erfolgreichen Laufs.

**Wesentliche Beleggrenze:** Bei allen sechs geometrischen Fällen ist S₀<τ. (b) und die kombinierte L-Ungleichung dürfen dort nicht getestet werden, als wären sie unbedingte Aussagen. Die aktiven algebraischen Schritte werden ergänzend an einem künstlichen rationalen Momentensystem mit S₀=12>τ=6 geprüft. Dieses ist *kein* geometrischer Zeuge und prüft nicht die Existenz einer Punktmenge im aktiven Bereich. Der Beleg für die allgemeine aktive Aussage ist die vollständige Handrechnung in §2. Keine erschöpfende Arraysuche.

### Empfehlung für Nachtrag 3, Nr. 75

Auf B anheben nach Einfügung der Fehlerterm-Präzisierung und der Rang-6-Fallunterscheidung. FT-R liefert im Fenster eine notwendige hohe additive Energie; in Rang 6 sind beliebig platzierte Ausreißer unter der asymptotischen Schwelle ausgeschlossen. Die KV-L-Skala bleibt größer, und strukturierte Ausreißer sowie die übrigen offenen Klassen bleiben offen. Keine weitergehende Abnahme.

## Anhang A – vollständiger Code (`check_ftr.py`)

```python
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F

# F3: integers modulo 3. F4: 2=a, a^2=a+1.
def add(a,b,q): return a^b if q==4 else (a+b)%q
def neg(a,q): return a if q==4 else (-a)%q
def mul(a,b,q):
    if q==3: return a*b%3
    c=0
    while b:
        if b&1: c^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return c

def sm(xs,q):
    s=0
    for x in xs: s=add(s,x,q)
    return s

def dot(x,y,q): return sm((mul(a,b,q) for a,b in zip(x,y)),q)
def plus(x,y,q): return tuple(add(a,b,q) for a,b in zip(x,y))
def scale(a,x,q): return tuple(mul(a,b,q) for b in x)
def sub(x,y,q): return plus(x,scale(neg(1,q),y,q),q)
def normdir(x,q):
    a=next(t for t in x if t)
    return scale(next(t for t in range(1,q) if mul(t,a,q)==1),x,q)

# Exact Fourier values: x+y*omega, omega^2+omega+1=0 (F3);
# F4 uses the real trace character (-1)^Tr.
def char(t,q):
    if q==3: return ((1,0),(0,1),(-1,-1))[t]
    return ((1 if add(t,mul(t,t,q),q)==0 else -1),0)
def four(items,f,q):
    a=b=0
    for x,w in items:
        c,d=char(dot(f,x,q),q); a+=w*c; b+=w*d
    return (a,b)
def abs2(z):
    a,b=z; return a*a-a*b+b*b

def roots_le(left,right):
    # Each term is (nonnegative rational radicand, positive integer degree).
    # Exact rational enclosing intervals; PASS only if the upper bound on
    # the left is <= the lower bound on the right. No tolerance.
    # All degrees used here divide four; normalize to detect equal terms.
    assert all(4%k==0 for v,k in left+right)
    left=[(F(v)**(4//k),4) for v,k in left if v]
    right=[(F(v)**(4//k),4) for v,k in right if v]
    for t in left[:]:
        if t in right: left.remove(t); right.remove(t)
    def bracket(v,k,B):
        v=F(v); assert v>=0
        n=v.numerator*B**k; d=v.denominator
        lo,hi=0,1
        while hi**k*d<=n: hi*=2
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**k*d<=n: lo=mid
            else: hi=mid
        return F(lo,B),F(lo if lo**k*d==n else hi,B)
    for bits in (8,16,32,64,128,256):
        B=2**bits
        l=[bracket(v,k,B) for v,k in left]
        r=[bracket(v,k,B) for v,k in right]
        if sum(b for a,b in l)<=sum(a for a,b in r): return
        if sum(a for a,b in l)>sum(b for a,b in r):
            raise AssertionError('radical inequality false')
    raise AssertionError('comparison unresolved (possibly exact equality)')

def check(q,words,label,extra=()):
    n=q+1; d=q; A=q**(d-1); H=list(product(range(q),repeat=d)); h=len(H)
    T=[tuple(map(int,w)) for w in words.split()]+list(extra)
    assert len(set(T))==len(T)
    for ij in combinations(range(n),2):
        assert len({tuple(x[k] for k in range(n) if k not in ij) for x in T})==A
    # Coordinates (z,x): z=sum(original coordinates), x=first d entries.
    # Thus columns (1,c_i) with c_i=e_i, or c_n=0.
    C=[tuple(int(i==j) for j in range(d)) for i in range(d)]+[(0,)*d]
    P=[(sm(w,q),)+w[:-1] for w in T]
    U=[w[1:] for w in P if w[0]==0]; O=[w for w in P if w[0]]
    u=len(O); N0=len(U); delta=len(P)-A; tau=(q-1)*delta+u
    S=F(q-1,q)*A+F(q-2,q)*(delta-u)
    D={}
    for a,b in combinations(C,2): D.setdefault(normdir(sub(a,b,q),q),a)
    k=len(D)
    X={}; Z={}; m={}; y2={}; ex2={}; chosen={}
    for f in H:
        z=four(((x,1) for x in U),f,q)
        Z[f]=(z[0]-(A if not any(f) else 0),z[1]); X[f]=abs2(Z[f])
        m[f]=sum(dot(f,v,q)==0 for v in D)
        a,b=next((a,b) for a,b in combinations(C,2) if dot(f,a,q)==dot(f,b,q))
        beta=dot(f,a,q); g=(neg(beta,q),)+f
        assert dot(g,(1,)+a,q)==dot(g,(1,)+b,q)==0
        oz=four(((w,1) for w in O),g,q)
        ez=(Z[f][0]+oz[0],Z[f][1]+oz[1]); y2[f]=abs2(oz); ex2[f]=abs2(ez)
        assert ex2[f]<=delta**2
        roots_le([(X[f],2)],[(delta,1),(y2[f],2)])
        chosen[f]=(a,b,g,ez)
    assert len({v[2] for v in chosen.values()})==h
    assert min(m.values())>=1
    avg=lambda xs:F(sum(xs),h)
    assert avg(X.values())==S==F(N0*(q-1)**2+h-N0,q*q)
    assert avg(m.values())==F(k,q)
    vm=avg((F(t)-F(k,q))**2 for t in m.values())
    assert vm==F(k*(q-1),q*q)
    # All pairs, not only one representative per direction: test Lemma A/B,
    # the exact quotient Fourier identity, and selected extensions.
    energies={}
    for a,b in combinations(C,2):
        v=normdir(sub(a,b,q),q)
        rep={x:min(plus(x,scale(t,v,q),q) for t in range(q)) for x in H}
        G=Counter(rep[x] for x in U)
        R=Counter(rep[sub(w[1:],scale(w[0],a,q),q)] for w in O)
        L=set(rep.values()); assert len(L)==A
        E={l:G[l]-1+R[l] for l in L}; mu=sum(G[l]==0 for l in L)
        energy=sum((G[l]-1)**2 for l in L)
        assert min(E.values())>=0 and sum(E.values())==delta
        assert sum(G[l]-1 for l in L)==delta-u
        assert u-delta<=mu<=u
        assert energy<=(q-1)*(delta-u+mu)+mu<=tau
        assert sum(max(0,R[l]-1) for l in L)<=delta
        assert sum(G[l] for l in L if R[l])<=delta
        assert sum(max(0,R[l]-1)+G[l] for l in L if R[l])<=delta
        fs=[f for f in H if dot(f,v,q)==0]; assert len(fs)==A
        assert sum(X[f] for f in fs)==A*energy
        for f in fs:
            gz=four(((l,G[l]-1) for l in L),f,q)
            rz=four(((l,R[l]) for l in L),f,q)
            ez=four(E.items(),f,q)
            assert gz==Z[f] and ez==(gz[0]+rz[0],gz[1]+rz[1])
            if chosen[f][:2]==(a,b): assert ez==chosen[f][3]
        if v in energies: assert energies[v]==energy
        energies[v]=energy
    mx=avg(m[f]*X[f] for f in H)
    assert mx==F(sum(energies.values()),q) and S<=mx<=F(k*tau,q)
    Q=avg(x*x for x in X.values()); vx=Q-S*S; cov=mx-F(k,q)*S
    assert vx>=0 and cov*cov<=vm*vx
    active=S>=tau
    if active:
        assert tau>0
        assert -cov>=F(k,q)*(S-tau)>=0
        assert vx>=F(k,q-1)*(S-tau)**2
        L4=S*S+F(q,q-1)*S*(S-tau)**2/tau
        assert Q>=L4
    # Additive energy by ordered sums, independently of Fourier.
    oc=Counter(plus(a,b,q) for a in O for b in O)
    lam=sum(t*t for t in oc.values()); assert lam<=u**3
    M4=avg(t*t for t in y2.values())
    full=sum(abs2(four(((w,1) for w in O),g,q))**2
             for g in product(range(q),repeat=d+1))
    assert full==q*h*lam and M4<=q*lam
    assert avg(ex2.values())<=delta**2
    # Step 6: pointwise, weighted triangle, Cauchy and final comparisons.
    xy=avg(X[f]*y2[f] for f in H)
    assert xy*xy<=Q*M4
    roots_le([(Q,2)],[(delta**2*S,2),(xy,2)])
    roots_le([(Q,2)],[(delta**2*S,2),(Q*M4,4)])
    roots_le([(Q,4)],[(delta**2*S,4),(M4,4)])
    roots_le([(Q,4)],[(delta**2*S,4),(q*lam,4)])
    if active: roots_le([(L4,4)],[(delta**2*S,4),(q*lam,4)])
    if not u:
        assert Q<=delta**2*S and S<=delta**2
        if S>tau:
            assert (S-tau)**2<=F((q-1)**2,q)*delta*(delta**2-S)
    print(f'{label}: q={q} r={n} N={len(T)} delta={delta} u={u} k={k}')
    print(f'  S0={S} tau={tau} max_G2={max(energies.values())} max_X={max(X.values())} delta2={delta**2}')
    print(f'  E(mX)={mx} Var(m)={vm} Cov={cov} Q={Q} M4={M4} Lambda={lam}')
    print(f'  (b) active={active}; exact Fourier, energy and radical comparisons PASS')
    return active

W3='0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'
W4='00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303'
OA3='0002 0111 0220 1021 1100 1212 2010 2122 2201'
active=[]
active.append(check(3,W3,'known q3'))
active.append(check(3,W3,'q3 structured',[(0,0,t,(1-t)%3) for t in range(3)]))
active.append(check(3,OA3,'q3 OA, genuine negative defects'))
active.append(check(4,W4,'known q4'))
active.append(check(4,W4,'q4 structured affine line',[(0,0,0,t,t^1) for t in range(4)]))
active.append(check(4,W4,'q4 scattered',[(0,0,0,0,1),(1,0,0,0,3),(0,1,1,0,3),(3,2,1,1,3)]))
print(f'Actual covering examples: {len(active)}, with S0>=tau: {sum(active)}')
# Active covariance and radical algebra on synthetic rational moments,
# not on a geometric covering witness.
q=4; k=8; tau=F(6); delta=F(1)
m=(1,1,2,4); X=(24,24,0,0)
avg=lambda xs:F(sum(xs),4)
S=avg(X); Q=avg(x*x for x in X); mx=avg(a*b for a,b in zip(m,X))
vm=avg((F(a)-F(k,q))**2 for a in m)
assert avg(m)==F(k,q) and vm==F(k*(q-1),q*q)
assert S>=tau and S<=mx<=F(k,q)*tau
assert (mx-F(k,q)*S)**2<=vm*(Q-S*S)
L4=S*S+F(q,q-1)*S*(S-tau)**2/tau
assert L4==240 and Q>=L4
M4=Q  # synthetic choice y^2=X, hence X <= (delta+y)^2
roots_le([(Q,4)],[(delta**2*S,4),(M4,4)])
roots_le([(L4,4)],[(delta**2*S,4),(M4,4)])
print(f'Active synthetic moments: S0={S} tau={tau} L4={L4} Q={Q} PASS (not a covering witness)')

```

## Anhang B – unveränderte Rohausgabe (`python check_ftr.py`)

```text
known q3: q=3 r=4 N=13 delta=4 u=0 k=6
  S0=22/3 tau=8 max_G2=8 max_X=16 delta2=16
  E(mX)=40/3 Var(m)=4/3 Cov=-4/3 Q=278/3 M4=0 Lambda=0
  (b) active=False; exact Fourier, energy and radical comparisons PASS
q3 structured: q=3 r=4 N=16 delta=7 u=3 k=6
  S0=22/3 tau=17 max_G2=8 max_X=16 delta2=49
  E(mX)=40/3 Var(m)=4/3 Cov=-4/3 Q=278/3 M4=27 Lambda=27
  (b) active=False; exact Fourier, energy and radical comparisons PASS
q3 OA, genuine negative defects: q=3 r=4 N=9 delta=0 u=6 k=6
  S0=4 tau=6 max_G2=6 max_X=36 delta2=0
  E(mX)=12 Var(m)=4/3 Cov=4 Q=72 M4=72 Lambda=162
  (b) active=False; exact Fourier, energy and radical comparisons PASS
known q4: q=4 r=5 N=95 delta=31 u=0 k=10
  S0=127/2 tau=93 max_G2=63 max_X=961 delta2=961
  E(mX)=289/2 Var(m)=15/8 Cov=-57/4 Q=30182 M4=0 Lambda=0
  (b) active=False; exact Fourier, energy and radical comparisons PASS
q4 structured affine line: q=4 r=5 N=99 delta=35 u=4 k=10
  S0=127/2 tau=109 max_G2=63 max_X=961 delta2=1225
  E(mX)=289/2 Var(m)=15/8 Cov=-57/4 Q=30182 M4=64 Lambda=64
  (b) active=False; exact Fourier, energy and radical comparisons PASS
q4 scattered: q=4 r=5 N=99 delta=35 u=4 k=10
  S0=127/2 tau=109 max_G2=63 max_X=961 delta2=1225
  E(mX)=289/2 Var(m)=15/8 Cov=-57/4 Q=30182 M4=303/8 Lambda=40
  (b) active=False; exact Fourier, energy and radical comparisons PASS
Actual covering examples: 6, with S0>=tau: 0
Active synthetic moments: S0=12 tau=6 L4=240 Q=288 PASS (not a covering witness)
```
