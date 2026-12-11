# Gegenlese Weg 4 – Fehlfarbenbilanz, Leergeraden und Vermutungskette

**Urteil:** 6/6 tragende Stellen B (bestätigt). KV-H ⇒ KV-U ⇒ KV-L ⇒ Z ist korrekt, ebenso die präzise Schwellenform Z-D. Zwei Beispiele vollständig exakt geprüft (PASS ALL). Weg 4 beweist Z nicht; keine neue Suche nach einem Beweis. Präzisierungen zur Parameterumbenennung, zum Gleichheitsfall, zur Aussage über die Konstante 1 und zur Interpretation von Z-D unten.

## 0. Lesestand

Repository `Justus42/covering-arrays-theory`, Branch `claude/kv-wege`, fixierter Commit [`7d4382311b352a00d764a934a4822cf8a6e6742e`](https://github.com/Justus42/covering-arrays-theory/commit/7d4382311b352a00d764a934a4822cf8a6e6742e). Lesebasis (alle Links auf diesen Commit):

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/AUFTRAG_CHATGPT_GEGENLESE_WEG4.md).
- [Fable Weg 4](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/claude/R3_TQ_WEG4_FABLE.md), vollständig (Blob `6f8ab0fa5a67ec87012b803e56f38c50f9b346c0`).
- [THEOREMS.md](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/THEOREMS.md), Zeilen K3′ und Lemma R.
- [Synthese](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md), §11.
- Zusätzlich [Brücke Tiling](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/R3_TQ_BRUECKE_TILING_CHATGPT.md), §5 (nur Eingabekodierung und Hash), und [Kritische Verkürzung](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/R3_TQ_KRITISCHE_VERKUERZUNG_CHATGPT.md), §§1–3 (Definition P und Markov-Wahl).

Keine Repoänderung. Keine externe Literaturprüfung (nicht beauftragt); insbesondere wird die Z-T-Skizze Nr. 58 nicht abgenommen.

Notation wie bei Fable: n=q+2, k=q+1, B=q^q, b=B/q, N=B+d, J=binom(n,2), S eine echte 2-flächenlochfreie Menge. T_a sind die q Farbschichten nach Streichung einer Koordinate i. A ist ihre Vereinigung, |A|=B+δ, c(y) die Farbmenge, w(ℓ) die Summe der Farbanzahlen auf der Geraden. D(x) die belegten Geradenrichtungen, t=|D(x)|. L die Gesamtzahl belegter Geraden, P₁=L−nB. n_r zählt nur x∉S. V=Σ_{x∉S}(t−1)_+, V₃=Σ_{x∉S}(t−2)_+.

## 1. Sechs tragende Stellen in Auftragsreihenfolge

### 1.1 Lemma F.4 — B

Setze u=|A∩ℓ|. Je Gerade gilt exakt

`(u−1)w + (q−u)(w−1) = (q−1)w + u−q`.

A trifft jede Gerade, da deren Urbild eine 2-Fläche von S ist. Es gibt kB Geraden. Über alle Geraden ist Σw=k(B+d) und Σu=k(B+δ). Also

`W₁+W₂ = (q−1)k(B+d)+k(B+δ)−qkB = (q²−1)d+kδ`.

Zur Kontrolle der ganzen Identität: Der Radius-1-Ball um y ist die Vereinigung der k Geraden durch y; das Zentrum wird dabei k-mal statt einmal gezählt. Daher Σ_a N_a(y)=Σ_j w(ℓ_j(y))−q|c(y)|. Ferner Σ_a N_a=|Γ|+R. Für y∉A folgt F.2 (k=q+1); für y∈A folgt F.3. In der Summe über A erscheint Σ_{y∈A} (q−|c(y)|)=(q−1)|A|−(d−δ); der zusätzliche Term Σ_{y∈A}Σ_j(w−|c(y)|) ist W₁, weil jede Gerade u·w−w beiträgt. Auf A^c liefert die zweite Summe W₂. Addition ergibt

`Σ_a h_a = (q−1)|A|−(d−δ)−|A^c|−W₁−W₂+Σ_y R(y)`

`= q|A|−qB−d+δ−(q²−1)d−kδ+Σ_y R(y)`

`= Σ_y R(y)−q²d`.

Hier |A^c|=qB−|A|. Alternativ: jeder T_a-Punkt trägt q² Ballinzidenzen; die Vereinigung hat q²b−h_a Punkte. Das beweist dieselbe Endidentität ohne Gerade. Alle Teile F.1–4, einschließlich der beiden getrennten Summen, stimmen. Code prüft beide Seiten und die punktweisen Formeln.

### 1.2 Lemma W1 — B

Sei x=(y,a), Einfügung des Symbols a an Position i. Ein Punkt von T_a im Radius-1-Ball von y entspricht x selbst oder einem S-Punkt auf einer j-Geraden durch x mit j≠i. Also genau dann ein Loch, wenn x∉S und D(x)⊆{i}. Für festes i ergibt sich Σ_a h_a=n₀+n₁^(i); über i summiert n n₀+n₁.

Die Gesamtzahl außerhalb S ist M₀=(q²−1)B−d. Da V=n_{≥2}+V₃, gilt n₁=M₀−n₀−V+V₃. Die Inzidenzzählung Σ_{x∉S}t=qL−n(B+d) und V=Σt−M₀+n₀ geben K3′:

`V=(q−1)B+n₀+qP₁−(q+1)d`.

Einsetzen liefert

`n n₀+n₁=(n−1)n₀+M₀−V+V₃ = q[(q−1)B+n₀+d−P₁]+V₃`.

Das entspricht der THEOREMS-Zeile: Σ_F v(F)=V (jede der binom(t,2) belegten Richtungs-Paarungen eines leeren Punktes wird mit 2/t gewichtet). Daher d(q+1+J v̄)=(q−1)B+n₀+qP₁; Produktform auch ohne Division durch d gültig.

KV1 in Typensprache ebenfalls richtig: Jeder P-Punkt hat genau eine Farbe und keine weiteren A-Punkte auf seinen Geraden. Die q−1 anderen Urbildpunkte haben ausschließlich die Richtung i belegt; insbesondere sind sie Typ 1, nicht Typ 0. Somit n₁^(i)≥(q−1)|P_i|.

### 1.3 W2 und Summation — B

Für eine leere i-Gerade λ hat jede der q+1 sie enthaltenden 2-Flächen einen S-Punkt; folglich β_j≥1. Da i nirgends belegt ist, Σ_{x∈λ}t=Σ_{j≠i}β_j. Abziehen von q gibt exakt W2. Insbesondere gibt es einen Punkt t≥2 auf jeder leeren Geraden. Eine belegte Gerade trifft S⊆S⁺. Damit S⁺ trifft jede Gerade; |S⁺|≥q^{n−1}=qB, also n_{≥2}≥(q−1)B−d.

**Explizite globale Reduktion.** Sei L₀=n q^{n−1}−L die Zahl leerer Geraden. Jede x∉S liegt auf n−t(x) leeren Geraden. Summierte linke Seite von W2:

`Σ_{x∉S}(n−t)(t−1)`.

Summierte rechte Seite:

`Σ_{x∉S}(n−t)t − q L₀`.

Gleichheit ist nach Kürzen der identischen quadratischen Terme exakt Σ_{x∉S}(n−t)=qL₀. Das ist äquivalent zu Σ_{x∉S}t=qL−n|S|. Mit V=Σt−M₀+n₀ ergibt sich K3′. Somit tatsächlich keine zusätzliche globale Restriktion aus dieser *Summation*. Präzisierung: Die punktweisen β_j≥1 und die lokale W2 sind nicht logisch mit der einen globalen Momentenbilanz gleichwertig; nur ihre ungewichtete Summe ist es. Dies ist kein Ausschluss anderer gewichteter/localer Argumente.

### 1.4 Gitterabschätzung auch für m_F>q — B

Für eine 2-Fläche mit m=m_F≥1 seien α,β die Zahlen belegter Zeilen und Spalten. Beide ≤min(m,q), und αβ≥m. Die Gitterpunkte außerhalb S sind genau αβ−m. Sei a=min(α,β), c=max(α,β). Dann

`αβ−m = ac−m ≤ am−m = (a−1)m ≤ a(m−1) ≤ q(m−1)`.

Die vorletzte Ungleichung folgt aus a≤m. Kein Schritt verwendet m≤q. Da jeder leere Gitterpunkt t≥2 hat, ist sein Gewicht 2/t≤1. Über alle Flächen: V=Σ_F v(F)≤Σ_F q(m_F−1)=qJd. Aus K3′:

`d ≥ ((q−1)B+n₀+qP₁)/(qJ+q+1) ≥ (2−o(1))B/q²`.

Gleichheitspräzisierung: Für m>1 erfordert die lokale Gleichheit αβ−m=q(m−1) tatsächlich m=q und α=β=q; denn a=q, a=m und c=m. Das ist eine volle Permutationsfläche. Gleichheit V=Σ(αβ−m) verlangt zudem t=2 auf jedem leeren Gitterpunkt. Für die asymptotische Untergrenze ist keine Gleichheitscharakterisierung erforderlich.

### 1.5 KV-L, Bedingung 4 und C₁=7C₀ — B

P⊆A besteht aus Punkten mit genau einer Farbe und ausschließlich Singleton-Geraden in A. Es ist unabhängig: hätten zwei verschiedene P-Punkte Abstand 1, wäre die entsprechende Gerade kein Singleton. Für jedes p∈P und jede Farbe a enthält B₁(p)∩T_a höchstens p selbst. Dies ist exakt Bedingung 4; wenn p∉T_a ist p ein Loch. Kein Linearitätsargument.

Für ein globales billiges Fenster d≤C B/q²=C b/q (hier bewusst C statt C₀, um Parameterverwechslung zu vermeiden) gilt |P|≥B−(2q+1)d. Setze s_a=|T_a|−b, r_a=|T_a\P|. Die Schichten sind 2-flächenlochfrei, Σ_a s_a=d und Σ_a r_a=|S|−|P|≤(2q+2)d. Markov/Union-Bound: Es gibt a mit s_a≤3d/q und r_a≤3(2q+2)d/q, da jeweils höchstens q/3 Farben die betreffende Grenze überschreiten (d=0 separat: alle Summanden null). Folglich

`|P| ≥ qb−(2+1/q)Cb`,

`s_a ≤ 3C b/q²`,

`r_a ≤ (6+6/q)C b/q ≤ 7C b/q` für q≥6.

KV-L wird also mit den festen Parametern **C₀'=3C, C₁=7C** angewandt. Fables C₁ stimmt; die dreifache Änderung des ersten Parameters ist beim Zitieren explizit mitzuführen. Die universelle Quantifizierung von KV-L über beide Konstanten macht dies unschädlich.

### 1.6 Schwelle dünner Flächen — B

Aus 1.4 folgt sogar v(F)≤a(m−1). Für a<εq ist v(F)≤εq(m−1), auch für Singleton-Flächen mit beiden Seiten null. Folglich in d≤C B/q²

`V_thin ≤ εq Jd`,

`V_thick ≥ (q−1)B−(q+1)d−εq Jd`

`≥ [1−εC/2−O_C,ε(1/q)](q−1)B`.

Denn J=(q+2)(q+1)/2 und J/[q(q−1)]=1/2+O(1/q). n₀,qP₁ sind nichtnegativ. Die Schwellenform Z-D mit festem c>0 widerspricht der letzten Ungleichung für hinreichend große q. Umgekehrt ist Z-D bei Z wegen der Leere jedes festen billigen Fensters erfüllt. Das ist eine formale Äquivalenz, keine unabhängige Bestätigung der Vermutung. Für ε=1/C ist eine feste Lücke unterhalb (q−1)B/2 in der *gewichteten Gitterlast* V_thick hinreichend; die Formulierung „weniger als die Hälfte aller Punkte vom Typ ≥2“ darf nicht unpräzise als ungewichtete Anzahl oder als bloße strikte Ungleichung ohne konstanten Abstand verwendet werden. Die exakte Aussage Z-D ist richtig.

## 2. Kette KV-H ⇒ KV-U ⇒ KV-L ⇒ Z

Alle Quantoren gleichmäßig über die jeweilige Klasse bei festen Konstanten, entlang q→∞; keine Existenzannahme über perfekte Codes erforderlich.

- KV-H ⇒ KV-U: Jede unabhängige Lochmenge ist Teilmenge der gesamten Lochmenge.
- KV-U ⇒ KV-L: Wäre ein Paar (T,P) aus KV-L vorhanden, wäre P\T unabhängig und nach Bedingung 4 in H(T). Es gilt |P\T|≥|P|−|T|≥(q−1−C₁)b−C₀ b/q²=(1−O(1/q))qb. Widerspruch zu KV-U. Bedingung 3 wird für diese Implikation nicht benötigt, aber für die präzisere Problemklasse KV-L ist sie zulässig.
- KV-L ⇒ Z: Aus einem globalen billigen Fenster folgt nach 1.5 ein Paar mit C₀'=3C und C₁=7C. Die Nichtexistenz nach KV-L schließt jedes feste C aus; d/(B/q²)→∞, damit Lemma Z per registriertem Lemma R. Kein Z-Beweis, weil KV-L offen ist.
- Auch der in §4.1 separat erwähnte direkte Weg KV-U ⇒ Z ist korrekt: Wähle eine Farbe mit s_a≤d/q und nutze |P\T_a|≥(q−1)b−(2q+1)d−s_a. Bei d≤Cb/q ist dies ≥(q−1−2C−O_C(1/q))b. Unabhängigkeit und Lochbedingung gelten für jede Farbe.

**Urteil:** Implikationskette B. „Schwächer“ ist im Sinn der bewiesenen Implikationsrichtung gerechtfertigt; *strikte* logische Schwäche (Nichtumkehrbarkeit der Implikationen) ist damit nicht bewiesen. Die Sternersetzung illustriert einen Unterschied der zu kontrollierenden Größen, widerlegt aber KV-H nicht.

## 3. Zusätzliche Präzisierungen zu Fable und Synthese

- §1, Punkt 2: Jede T_a trifft jede verkürzte 2-Fläche, daher ist c_F≥q und je Orientierung Σ(c_F−q)=d. Höchstens d Flächen haben c_F>q. Bei c_F=q kommt jede Farbe genau einmal vor; daraus allein folgt nicht, dass die Punkte verschiedener Farben an verschiedenen Positionen liegen. „Regenbogen-Permutation“ hier nur als Farbzählung verwenden, nicht als zusätzliche geometrische Permutationsbehauptung.
- §3.1: Die robuste Schranke ist bestätigt. Auch die Singleton-Flächen-Aussage folgt aus W2: Wähle eine ihrer freien Richtungen i; q−1 parallele Geraden in der Fläche sind leer, liefern jeweils mindestens 1, die verbleibende belegte Gerade liefert außerhalb S nichtnegative Terme.
- §3.3: Die angegebene Ungleichung folgt exakt: n₁≥n(q−1)[B−(2q+1)d], und n₁=q(q−1)B−2n₀+qd−qP₁+V₃. Umstellen liefert `V₃+(2q³+3q²−2q−2)d≥2(q−1)B+2n₀+qP₁`. Die Bemerkung „höchstens Konstante 1“ ist eine Diagnose des optimistischen Falls V₃=0, **keine** unbedingte Untergrenze mit Konstante 1 aus dieser Ungleichung; V₃ darf nicht einfach gestrichen werden. Keine neue Konstantensuche durchgeführt.
- Die Diagnose „kein Gewinn“ betrifft die konkret geprüften Bilanzen, nicht einen mathematischen Unmöglichkeitssatz für jede denkbare Mehrfarbenmethode.
- Z-T und die periodische Rang-4-Skizze (§4.2) sind nicht Teil der sechs Prüfstellen oder der Kette; kein Urteil über den dort zitierten Blockierungssatz oder Nr. 58. Der gesonderte Z-T-Auftrag wird hier nicht vorweggenommen.

**Abnahmevorschlag:** Synthese Nr. 55 B; Nr. 56 B für die konkrete robuste Schranke und gemittelte Ungleichung samt obiger Präzisierung; Nr. 57 B für die Implikationen und Z-D-Äquivalenz (KV-H/U/L, Z-D und Z-T bleiben offene Aussagen). Nr. 58 unverändert Skizze. Weg 4 entsprechend der Abbruchregel parken; kein neuer Angriff auf Z.

## 4. Exakte Rechenprüfung

Eigenständiger Python-Code mit Standardbibliothek; kein Solver, kein Zufall. Zwei Eingaben:

1. Echtes CA(340;4,6,4), 512-Byte-Bitmaske aus Brücke Tiling §5, überprüfter FNV-1a-Hash `5db70234`.
2. Künstliches q=3-Beispiel: rank-zwei linearer Ausgangskandidat aus 27 Wörtern, deterministische greedy Reparatur aller fehlenden 2-Flächen; resultierend N=45, Hash `760035b8`. Dies ist keine behauptete optimale Konstruktion und liegt ebenso wie das q=4-Beispiel nicht im asymptotischen billigen Fenster für kleine C. Die Wahl dient nur der Prüfung der exakten Identitäten. Insbesondere m_F=7>q tritt auf.

Direkte Hammingabstandszählung für jeden Punkt, jede Farbe und jede gestrichene Koordinate; getrennte Geraden-Inzidenzen über Projektionen. Für F.4 werden die beiden Korrektursummen, beide Teilsummen und die Gesamtsumme geprüft. W1 wird punktweise über D(x) und global über Typzahlen verifiziert. W2 wird für jede leere Gerade geprüft; die globale Summation wird unabhängig aus Typen nachgerechnet. Zusätzlich private Kerne, K3′ und die gewichtete Gitterzerlegung mit exakten Brüchen, lokale Abschätzungen für alle Flächen sowie die Schwelle für ε=1/2 und 3/4. Die Fälle dienen als Regressionstests, nicht als Ersatz der Handbeweise.

| Größe | q=4 | q=3 |
|---|---:|---:|
| N | 340 | 45 |
| d | 84 | 18 |
| P₁ | 489 | 54 |
| n₀ | 6 | 0 |
| n₁ | 1634 | 72 |
| V₃ | 194 | 18 |
| V (K3′, beide Seiten) | 2310 | 144 |
| W1 über alle i, beide Seiten | 1670 | 72 |
| W2 über alle leeren Geraden, beide Seiten | 8778 | 360 |
| Maximaler m_F | 4 | 7 |

Alle Assertions bestanden. Rohdaten für die einzelnen Richtungen unten; i nullbasiert. Ausführung: `python /mnt/data/weg4_check.py > /mnt/data/weg4_raw.txt 2>&1`, Exitcode 0. Keine Filterung der Rohausgabe.

## 5. Vollständiger ausgeführter Code

```python
from itertools import product, combinations
from collections import Counter
from math import comb
from fractions import Fraction

Q4_HEX='''
0100200000040080820040010028041000010020040080000048080010000002
0408801002014020000200400800100000800100200000041200200100404800
0020040080000001001002004000000848001008001202400004008001002010
1000000200400800020440900100204020080004008001000020040080020001
0820040080080001100000020240080000048010010060802000000400800100
0040080010000002010020000004008082004001002804100001002004008000
1000100202404810040880100001402000020040080010000080010020000004
0004008001002000002004008000000100100200400000084800100800120240
4800100800120240000400800100200000200400800000010010020040000008
2000000400800100022044018000000410080002004008000004008001022010
0001002004088000004008001000001201002000000400808200400100200400
0080010020000004100800020042080004008010020140200002004008001000
0002004008001000008001002000000412080002004208000400801002014020
0010020040000008480000080012024000041080010020000028040080000001
0804008001002000200010040280010000200400800040111000000200480800
8200400100280410000100200400800000400800100000020100200000040080
'''

def drop(x,i): return x[:i]+x[i+1:]
def put(y,i,a): return y[:i]+(a,)+y[i:]
def proj(x,ij): return tuple(v for k,v in enumerate(x) if k not in ij)
def dist(x,y): return sum(a!=b for a,b in zip(x,y))
def fnv(S):
    h=2166136261
    for c in ''.join(''.join(map(str,p))+'\n' for p in sorted(S)).encode():
        h=((h^c)*16777619)&0xffffffff
    return f'{h:08x}'

def artificial():
    q=3;n=5
    X=list(product(range(q),repeat=n));O=list(combinations(range(n),2))
    # Greedy cover from a rank-two linear candidate; add a point of
    # maximum uncovered-face gain, ties lexicographic.
    S={(a,b,c,(a+b+c)%q,(a+2*b+c)%q) for a,b,c in product(range(q),repeat=3)}
    keys={x:{(ij,proj(x,ij)) for ij in O} for x in X}
    miss=set().union(*keys.values())-set().union(*(keys[x] for x in S))
    while miss:
        x=max(X,key=lambda x:len(keys[x]&miss));assert x not in S
        S.add(x);miss-=keys[x]
    return S

def check(q,S):
    n=q+2;k=n-1;B=q**q;b=B//q;d=len(S)-B
    X=list(product(range(q),repeat=n));Y=list(product(range(q),repeat=k))
    O=list(combinations(range(n),2));J=len(O)
    faces={ij:Counter(proj(x,ij) for x in S) for ij in O}
    assert all(len(c)==B for c in faces.values())
    assert all(sum(m-1 for m in c.values())==d for c in faces.values())
    print('ARRAY q,N,B,d,hash,minface,maxface',q,len(S),B,d,fnv(S),min(min(c.values()) for c in faces.values()),max(max(c.values()) for c in faces.values()))
    lines=[Counter(drop(x,i) for x in S) for i in range(n)]
    D={x:{i for i in range(n) if drop(x,i) in lines[i]} for x in X}
    outside=[x for x in X if x not in S]
    nt=Counter(len(D[x]) for x in outside);n0=nt[0];n1=nt[1]
    V=sum(max(0,len(D[x])-1) for x in outside)
    V3=sum(max(0,len(D[x])-2) for x in outside)
    L=sum(map(len,lines));P1=L-n*B
    assert 0<=P1<=n*d
    k3=(q-1)*B+n0+q*P1-(q+1)*d
    M=sum(len(D[x]) for x in outside)
    print('types',sorted(nt.items()),'P1',P1,'V3',V3,'K3 V lhs/rhs',V,k3,'moment lhs/rhs',M,q*L-n*len(S))
    assert V==k3 and M==q*L-n*len(S)
    total=0;w2_l=w2_r=L0=0
    for i in range(n):
        T=[{drop(x,i) for x in S if x[i]==a} for a in range(q)]
        assert all(len({proj(y,ij) for y in t})==b for t in T for ij in combinations(range(k),2))
        c={y:sum(y in t for t in T) for y in Y};A={y for y in Y if c[y]};delta=len(A)-B
        counts=[Counter(drop(y,j) for y in A) for j in range(k)]
        weights=[Counter() for j in range(k)]
        for y in A:
            for j in range(k):weights[j][drop(y,j)]+=c[y]
        assert all(len(v)==B for v in weights)
        W1=sum((counts[j][l]-1)*w for j in range(k) for l,w in weights[j].items())
        W2=sum((q-counts[j][l])*(w-1) for j in range(k) for l,w in weights[j].items())
        target=(q*q-1)*d+k*delta
        assert W1+W2==target
        # Direct Hamming distance, independent of line formula.
        holes=[set() for _ in range(q)];RA=Rc=FA=Fc=0
        for y in Y:
            Ns=[sum(dist(y,z)<=1 for z in t) for t in T]
            for a,N in enumerate(Ns):
                if N==0:holes[a].add(y)
                x=put(y,i,a)
                assert (N==0)==(x not in S and D[x]<={i})
            missing=Ns.count(0);R=sum(max(0,N-1) for N in Ns)
            w=[weights[j][drop(y,j)] for j in range(k)]
            assert sum(Ns)==sum(w)-q*c[y]
            if y in A:
                assert missing==q-c[y]-sum(v-c[y] for v in w)+R
                FA+=missing;RA+=R
            else:
                assert missing==R-1-sum(v-1 for v in w)
                Fc+=missing;Rc+=R
        h=[len(hh) for hh in holes];hs=sum(h)
        fa=(q-1)*len(A)-(d-delta)-W1+RA
        fc=Rc-(len(Y)-len(A))-W2
        n1i=sum(D[x]=={i} for x in outside)
        assert FA==fa and Fc==fc and hs==FA+Fc==RA+Rc-q*q*d==n0+n1i
        # Private kernel and common Markov ingredients.
        P={y for y in A if c[y]==1 and all(counts[j][drop(y,j)]==1 for j in range(k))}
        assert len(P)>=B-d-2*q*delta
        assert all(P-t<=hh for t,hh in zip(T,holes))
        assert all(dist(y,z)>=2 for y in P for z in P if y!=z)
        assert sum(len(t-P) for t in T)==len(S)-len(P)
        assert n1i>=(q-1)*len(P)
        # W2: independent line incidence counts, all empty lines.
        left=right=empty=0
        for y in Y:
            if y in lines[i]:continue
            xs=[put(y,i,a) for a in range(q)]
            beta=[sum(j in D[x] for x in xs) for j in range(n) if j!=i]
            l=sum(len(D[x])-1 for x in xs);r=1+sum(v-1 for v in beta)
            assert min(beta)>=1 and l==r and any(len(D[x])>=2 for x in xs)
            left+=l;right+=r;empty+=1
        w2_l+=left;w2_r+=right;L0+=empty;total+=hs
        print('i',i,'delta',delta,'h_a',h,'F4 W1,W2,sum,rhs',W1,W2,W1+W2,target,'A lhs/rhs',FA,fa,'Ac lhs/rhs',Fc,fc,'F sum lhs/rhs',hs,RA+Rc-q*q*d,'W1 lhs/rhs',hs,n0+n1i,'W2 lhs/rhs',left,right,'empty',empty,'P',len(P))
    rhs=q*((q-1)*B+n0+d-P1)+V3
    print('W1 total lhs/type/rhs',total,n*n0+n1,rhs)
    assert total==n*n0+n1==rhs
    # W2 summed: both sides are the same second-order expression
    # once sum_x(n-t)=q L0 is substituted.
    direct=sum((n-len(D[x]))*(len(D[x])-1) for x in outside)
    mixed=sum((n-len(D[x]))*len(D[x]) for x in outside)
    print('W2 total lhs/rhs/direct/mixed-qL0',w2_l,w2_r,direct,mixed-q*L0,'empty incidence lhs/rhs',sum(n-len(D[x]) for x in outside),q*L0)
    assert w2_l==w2_r==direct==mixed-q*L0
    assert sum(n-len(D[x]) for x in outside)==q*L0
    # Independent weighted grid decomposition; verify every local bound.
    gridV=Fraction(0);unweighted=0;thick={Fraction(1,2):Fraction(0),Fraction(3,4):Fraction(0)}
    for f,g in O:
        groups={}
        for x in S:groups.setdefault(proj(x,(f,g)),[]).append(x)
        for rows in groups.values():
            alpha={x[f] for x in rows};beta={x[g] for x in rows};m=len(rows)
            gsize=len(alpha)*len(beta)-m;unweighted+=gsize
            assert 0<=gsize<=min(len(alpha),len(beta))*(m-1)<=q*(m-1)
            xx=list(rows[0]);v=Fraction(0)
            for a,c0 in product(alpha,beta):
                xx[f]=a;xx[g]=c0;x=tuple(xx)
                if x not in S:
                    assert {f,g}<=D[x];v+=Fraction(2,len(D[x]))
            gridV+=v
            for eps in thick:
                if min(len(alpha),len(beta))>=eps*q:thick[eps]+=v
                else:assert v<=eps*q*(m-1)
    print('grid V lhs/rhs',gridV,V,'unweighted/bound',unweighted,q*J*d,'thick',thick)
    assert gridV==V<=unweighted<=q*J*d
    print('PASS q',q)

if __name__=='__main__':
    z=bytes.fromhex(Q4_HEX)
    assert len(z)==512
    S4={p for i,p in enumerate(product(range(4),repeat=6)) if z[i//8]>>(i%8)&1}
    assert len(S4)==340 and fnv(S4)=='5db70234'
    check(4,S4)
    check(3,artificial())
    print('PASS ALL')
```

## 6. Unveränderte Rohausgabe (stdout + stderr)

```text
ARRAY q,N,B,d,hash,minface,maxface 4 340 256 84 5db70234 1 4
types [(0, 6), (1, 1634), (2, 1941), (3, 156), (4, 19)] P1 489 V3 194 K3 V lhs/rhs 2310 2310 moment lhs/rhs 6060 6060
i 0 delta 82 h_a [71, 67, 64, 68] F4 W1,W2,sum,rhs 897 773 1670 1670 A lhs/rhs 264 264 Ac lhs/rhs 6 6 F sum lhs/rhs 270 270 W1 lhs/rhs 270 270 W2 lhs/rhs 1442 1442 empty 686 P 27
i 1 delta 82 h_a [67, 79, 71, 68] F4 W1,W2,sum,rhs 869 801 1670 1670 A lhs/rhs 279 279 Ac lhs/rhs 6 6 F sum lhs/rhs 285 285 W1 lhs/rhs 285 285 W2 lhs/rhs 1469 1469 empty 686 P 25
i 2 delta 82 h_a [70, 68, 75, 66] F4 W1,W2,sum,rhs 884 786 1670 1670 A lhs/rhs 273 273 Ac lhs/rhs 6 6 F sum lhs/rhs 279 279 W1 lhs/rhs 279 279 W2 lhs/rhs 1455 1455 empty 686 P 26
i 3 delta 81 h_a [72, 69, 73, 67] F4 W1,W2,sum,rhs 863 802 1665 1665 A lhs/rhs 275 275 Ac lhs/rhs 6 6 F sum lhs/rhs 281 281 W1 lhs/rhs 281 281 W2 lhs/rhs 1473 1473 empty 687 P 24
i 4 delta 80 h_a [66, 71, 73, 67] F4 W1,W2,sum,rhs 860 800 1660 1660 A lhs/rhs 271 271 Ac lhs/rhs 6 6 F sum lhs/rhs 277 277 W1 lhs/rhs 277 277 W2 lhs/rhs 1474 1474 empty 688 P 27
i 5 delta 82 h_a [71, 67, 68, 72] F4 W1,W2,sum,rhs 874 796 1670 1670 A lhs/rhs 272 272 Ac lhs/rhs 6 6 F sum lhs/rhs 278 278 W1 lhs/rhs 278 278 W2 lhs/rhs 1465 1465 empty 686 P 24
W1 total lhs/type/rhs 1670 1670 1670
W2 total lhs/rhs/direct/mixed-qL0 8778 8778 8778 8778 empty incidence lhs/rhs 16476 16476
grid V lhs/rhs 2310 2310 unweighted/bound 2523 5040 thick {Fraction(1, 2): Fraction(2310, 1), Fraction(3, 4): Fraction(483, 2)}
PASS q 4
ARRAY q,N,B,d,hash,minface,maxface 3 45 27 18 760035b8 1 7
types [(1, 72), (2, 120), (5, 6)] P1 54 V3 18 K3 V lhs/rhs 144 144 moment lhs/rhs 342 342
i 0 delta 18 h_a [0, 0, 0] F4 W1,W2,sum,rhs 216 0 216 216 A lhs/rhs 0 0 Ac lhs/rhs 0 0 F sum lhs/rhs 0 0 W1 lhs/rhs 0 0 W2 lhs/rhs 36 36 empty 36 P 0
i 1 delta 6 h_a [8, 8, 8] F4 W1,W2,sum,rhs 120 48 168 168 A lhs/rhs 24 24 Ac lhs/rhs 0 0 F sum lhs/rhs 24 24 W1 lhs/rhs 24 24 W2 lhs/rhs 96 96 empty 48 P 12
i 2 delta 18 h_a [0, 0, 0] F4 W1,W2,sum,rhs 216 0 216 216 A lhs/rhs 0 0 Ac lhs/rhs 0 0 F sum lhs/rhs 0 0 W1 lhs/rhs 0 0 W2 lhs/rhs 36 36 empty 36 P 0
i 3 delta 6 h_a [8, 8, 8] F4 W1,W2,sum,rhs 120 48 168 168 A lhs/rhs 24 24 Ac lhs/rhs 0 0 F sum lhs/rhs 24 24 W1 lhs/rhs 24 24 W2 lhs/rhs 96 96 empty 48 P 12
i 4 delta 6 h_a [8, 8, 8] F4 W1,W2,sum,rhs 120 48 168 168 A lhs/rhs 24 24 Ac lhs/rhs 0 0 F sum lhs/rhs 24 24 W1 lhs/rhs 24 24 W2 lhs/rhs 96 96 empty 48 P 12
W1 total lhs/type/rhs 72 72 72
W2 total lhs/rhs/direct/mixed-qL0 360 360 360 360 empty incidence lhs/rhs 648 648
grid V lhs/rhs 144 144 unweighted/bound 180 540 thick {Fraction(1, 2): Fraction(144, 1), Fraction(3, 4): Fraction(288, 5)}
PASS q 3
PASS ALL
```
