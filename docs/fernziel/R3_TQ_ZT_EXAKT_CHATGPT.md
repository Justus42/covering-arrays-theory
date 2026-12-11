# Z-T exakt für kleine q – ChatGPT

**Datum:** 11.12.2026  
**Repo:** Justus42/covering-arrays-theory, Branch `claude/kv-wege`  
**Gelesener Commit:** `7d4382311b352a00d764a934a4822cf8a6e6742e`  
**Status:** q=3 vollständig exakt; q=4 in beiden geforderten Gruppen nur Intervalle. Abbruchregel angewendet. Keine Repo-Änderung.

## 0. Lesebasis

Alle folgenden Dateien am oben angegebenen Commit:

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/AUFTRAG_CHATGPT_ZT_EXAKT.md), vollständig.
- [R3_TQ_WEG4_FABLE.md](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/claude/R3_TQ_WEG4_FABLE.md), vollständig, insbesondere §4.2 (KV-L, Z-T).
- [R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/7d4382311b352a00d764a934a4822cf8a6e6742e/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md), §11.

## 1. Ergebnis

Sei M das Minimum von |T| für das jeweilige L; s_min = M-b, b=q^(q-1). Für q=4 ist b=64 und b/q²=4. Für q=3 ist b=9 und b/q²=1.

| q | L | b | M | s_min | s_min/(b/q²) | s_min/b | Status |
|---|---|---:|---:|---:|---:|---:|---|
| 3 | alle lateinischen Hyperwürfel | 9 | 13 | 4 | 4 | 4/9 | exakt (ILP) |
| 4 | additive F4-Hülle | 64 | [67,95] | [3,31] | [3/4,31/4] | [3/64,31/64] | offen |
| 4 | additive Z/4-Hülle | 64 | [88,104] | [24,40] | [6,10] | [3/8,5/8] | offen |

Die Untergrenzen für q=4 sind die besten gemeldeten ganzzahligen HiGHS-Bounds der durchgeführten Läufe. Die oberen Grenzen sind tatsächlich konstruierte, separat auf allen 640 Flächen geprüfte Mengen (F4: Reparaturheuristik; Z/4: ILP-Incumbent). Für q=3 stimmt der Solver-Bound mit der Primallösung überein (13). Die Solver-Zertifizierung ist numerisch (HiGHS), kein zusätzliches formal geprüftes MILP-Beweiszertifikat.

## 2. Teilfrage 1: q=3 – alle Isomorphieklassen

**Herleitung der Vollständigkeit.** Identifiziere die Symbole mit F3. Durch Projektion auf die ersten drei Koordinaten lässt sich jeder lateinische Hyperwürfel L ⊆ [3]^4 als Graph einer Funktion f:F3³→F3 darstellen. Die Geradenbedingung ist äquivalent dazu, dass jede einvariable Einschränkung von f eine Permutation ist. Jede Permutation von F3 ist affin, mit nichtverschwindender Steigung.

Für die erste Koordinate schreibe f(x,y,z)=a(y,z)x+c(y,z). Es gilt a(y,z)=f(1,y,z)-f(0,y,z). Für festes z ist diese Differenz affin in y; weil a überall von null verschieden sein muss, ist sie konstant in y (jede nichtkonstante affine Funktion F3→F3 nimmt den Wert 0 an). Analog ist a konstant in z. Dasselbe Argument für die beiden anderen Koordinaten liefert konstante nichtverschwindende Steigungen a1,a2,a3. Durch sukzessive Änderung der Koordinaten ab (0,0,0) folgt f(x,y,z)=c+a1 x+a2 y+a3 z.

Damit gibt es genau 3·2³=24 beschriftete L. Sie sind durch unabhängige Symbolpermutationen in den vier Koordinaten sämtlich zur Hülle Σx_i=0 isomorph. Diese Transformationen erhalten jede 2-Fläche und das Hitting-Set-Minimum. Ein einziger ILP-Lauf deckt also alle L ab; eine Einzelauflistung ist unnötig.

**ILP-Ergebnis:** 27 Variablen, 54 Flächenbedingungen, primal=dual=13, Gap 0. Der Zeuge steht in §5 und in der Rohausgabe. Daher Minimum und Maximum von s_min über sämtliche L: beide 4.

## 3. Teilfrage 2: q=4 – Modell, Bounds und Abbruch

Für beide Gruppen (F4 additiv als Zweibit-XOR, Z/4 mit Addition modulo 4) sind die ersten n-1 Koordinaten frei, die letzte ist die additive Negative ihrer Summe. Für jedes x∈L gibt es eine binäre Variable u_x. Für jede Wahl der zwei freien Koordinaten und jede Belegung der n-2 festen Koordinaten wird Σu_x≥1 über die Schnittpunkte von L mit dieser Fläche verlangt. Minimiert wird Σu_x. Dies ist genau das geforderte Problem. Für n=5 ergeben sich 256 Variablen und 10·4³=640 Flächenbedingungen. Die Symmetriebedingung u_0=1 ist ohne Einschränkung: T ist nichtleer, und Translation um das Negative eines T-Punktes ist eine Hüllen- und Flächenautomorphie.

**Verstärkung durch Schnitte.** Fixiert man eine bzw. zwei Koordinaten, ist die verbleibende additive Hülle durch Translation einer freien Koordinate zur Nullsummenhülle der entsprechenden Länge isomorph. T muss alle in diesem Schnitt liegenden 2-Flächen treffen. Daher darf jede Schnittsumme durch das Minimum des kleineren Problems nach unten beschränkt werden. Diese Verstärkung bleibt ausschließlich bei q=4 und ist kein Beweisversuch für allgemeines q.

| Gruppe | n=3: exaktes M | n=4: exaktes M | n=5: Schnittuntergrenze aus n=4 |
|---|---:|---:|---:|
| F4 | 4 | 16 | 64 |
| Z/4 | 5 | 22 | 88 |

Die beiden Hilfsprobleme je Gruppe wurden mit primal=dual und Gap 0 gelöst. In n=5 gibt es zusätzlich 10·4²=160 Zweikoordinaten-Schnittbedingungen und 5·4=20 Einkoordinaten-Schnittbedingungen, zusammen 820 Zeilen. Der zusätzliche 0-Punkt-Zwang ist eine Variablenschranke.

**F4:** Der abgeschlossene zeitbegrenzte Lauf liefert primal 111, dual 67, Gap 39.64%. Die nachgeschaltete endliche Reparaturheuristik liefert einen besseren verifizierten Zeugen mit 95 Punkten. Der ursprüngliche unterbrochene Lauf meldete primal 105, dual 66.25269587 vor dem externen Abbruch (kein Zeuge aus diesem Lauf verfügbar). Der beste Solver-Bound ist 67; der beste verifizierte Zeuge ist 95. Differenz 28 Punkte.

**Z/4:** Der abgeschlossene zeitbegrenzte Lauf liefert primal 104, dual numerisch 88.00000000000158, Gap 15.38%. Der Wert wird mit numerischer Toleranz als ganzzahlig 88 interpretiert, nicht fälschlich auf 89 aufgerundet. Die Reparaturheuristik fand 107 Punkte und verbesserte den Incumbent nicht. Der ursprüngliche unterbrochene Lauf meldete ebenfalls 104/88. Differenz 16 Punkte.

**Abbruch:** Ein erster paralleler Lauf hatte je 35 Sekunden für das Hauptproblem vorgesehen, wurde jedoch durch den äußeren 65-Sekunden-Ausführungsrahmen vor Ausgabe der Abschlussberichte unterbrochen. Zur Gewinnung tatsächlicher Solver-Ergebnisse und Zeugen folgte ein abgeschlossener Lauf mit 12 Sekunden HiGHS-Zeitlimit je Gruppe sowie einer kleinen deterministisch gesäten Reparaturheuristik. Beide Hauptprobleme endeten mit Time limit reached. Keine weitere Suche, keine weiteren L. Die extern abgebrochenen Rohprotokolle sind ebenfalls vollständig in ihrem tatsächlich vorhandenen Umfang enthalten. Kein Anspruch auf Optimalität der q=4-Zeugen.

## 4. Teilfrage 3: unabhängige Zeugenprüfung

Der Prüfer enumeriert nicht die ILP-Matrix erneut, sondern geht alle freien Koordinatenpaare und alle festen Belegungen des Umgebungsraums durch und sucht direkt im ausgegebenen T einen passenden Punkt. Er prüft zusätzlich Duplikatfreiheit und die additive Hüllenbedingung mit einer von der Punkterzeugung getrennten Summenformel. Für jeden ausgegebenen Zeugen (auch Hilfsprobleme und Heuristik) sind diese Prüfungen im Lauf erfolgreich. Für q=3 wurden 54, für q=4 im Hauptproblem je 640 Flächen geprüft, ohne Fehlfläche. Der Prüfcode ist in den beiden Skripten enthalten.

**Kodierung:** jedes Wort hat n Ziffern aus 0,...,q-1 und bezeichnet einen vollständigen Punkt. Leerzeichen trennen Punkte. Bei F4 stehen die Ziffern 0,1,2,3 für 0,1,α,1+α; addiert wird XOR. Multiplikation spielt keine Rolle. Damit ist die Kodierung verlustfrei.

## 5. Beste geprüfte Zeugen

### q=3, exakt, 13 Punkte

```text
T=0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220
```

### q=4, F4, 95 Punkte

```text
T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303
```

### q=4, Z/4, 104 Punkte

```text
T=00000 00013 00022 00031 00130 00202 00301 00323 01030 01133 01201 01313 01322 01331 02011 02101 02110 02132 02213 02222 02321 02330 03001 03122 03203 03212 03230 03320 10003 10012 10102 10111 10201 10223 10232 10300 10322 11002 11011 11020 11033 11110 11213 11303 12023 12113 12131 12230 12302 12311 13000 13121 13233 13310 13332 20011 20123 20200 20312 20330 21023 21032 21100 21131 21212 21320 22000 22022 22103 22112 22211 22233 22301 23021 23102 23210 23223 23313 23331 30010 30100 30212 30221 30320 30333 31022 31112 31121 31220 31233 31301 32030 32120 32201 32313 32322 33002 33011 33033 33110 33123 33132 33231 33303
```

## 6. Einordnung für Synthese §11

Für q=3 ist der Spezialfall vollständig entschieden. Für q=4 ist insbesondere die Z/4-Hülle bereits durch die Schnittuntergrenze deutlich teurer als b/q²; die F4-Untergrenze ist dagegen noch schwach. Die kleinen Werte entscheiden weder Z-T asymptotisch noch KV-L. Der Unterschied der zwei q=4-Gruppen ist anhand dieser Intervalle nicht als strikter Unterschied der Optima erwiesen (Überlappung 88–95). Keine Verallgemeinerung.

## 7. Vollständiger ausgeführter Code

Die Skripte wurden im gleichen Verzeichnis ausgeführt; die Rohprotokolle umfassen stdout und stderr (`2>&1`). SciPy-Version und HiGHS-Version stehen in den Logs.

### `zt.py`

```python
import sys, itertools as it, numpy as np, scipy
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from fractions import Fraction

def add(a,b,q,kind):
    return a^b if kind=='F4' else (a+b)%q

def points(q,n,kind):
    P=[]
    for x in it.product(range(q),repeat=n-1):
        s=0
        for a in x:s=add(s,a,q,kind)
        z=next(a for a in range(q) if add(s,a,q,kind)==0)
        P.append(x+(z,))
    return P

def solve(q,n,kind,seconds,slice_bounds={}):
    P=points(q,n,kind); rows=[]; rhs=[]
    for k,bound in [(n-2,1)]+[(k,v) for k,v in sorted(slice_bounds.items()) if k!=n-2]:
        for I in it.combinations(range(n),k):
            groups={a:[] for a in it.product(range(q),repeat=k)}
            for i,x in enumerate(P):groups[tuple(x[j] for j in I)].append(i)
            rows.extend(groups.values()); rhs.extend([bound]*len(groups))
    ri=[];ci=[]
    for i,r in enumerate(rows):ri.extend([i]*len(r));ci.extend(r)
    A=coo_matrix((np.ones(len(ri)),(ri,ci)),shape=(len(rows),len(P))).tocsc()
    lo=np.zeros(len(P));lo[0]=1
    print(f'CASE q={q} n={n} group={kind} variables={len(P)} rows={len(rows)} slice_bounds={slice_bounds} limit={seconds}',flush=True)
    res=milp(np.ones(len(P)),integrality=np.ones(len(P)),bounds=Bounds(lo,np.ones(len(P))),constraints=LinearConstraint(A,np.array(rhs),np.inf),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':True})
    print('status',res.status,'message',res.message,'fun',res.fun,'mip_dual_bound',getattr(res,'mip_dual_bound',None),'mip_gap',getattr(res,'mip_gap',None),'nodes',getattr(res,'mip_node_count',None),flush=True)
    if res.x is None:return None,None
    T=[x for x,v in zip(P,res.x) if v>0.5]
    assert len(set(T))==len(T)
    assert all((sum(x)%q==0 if kind!='F4' else (int(np.bitwise_xor.reduce(x))==0)) for x in T)
    faces=0;miss=0
    for free in it.combinations(range(n),2):
        fixed=[i for i in range(n) if i not in free]
        for a in it.product(range(q),repeat=n-2):
            faces+=1
            if not any(all(x[j]==v for j,v in zip(fixed,a)) for x in T):miss+=1
    assert miss==0
    print('verified',len(T),'distinct points; faces',faces,'miss',miss,flush=True)
    print('T='+' '.join(''.join(map(str,x)) for x in T),flush=True)
    b=q**(n-2);s=len(T)-b
    print('b',b,'s',s,'s/(b/q^2)',Fraction(s*q*q,b),'s/b',Fraction(s,b),flush=True)
    import math
    lb=math.ceil(res.mip_dual_bound-1e-7)
    print('integer_lower_bound',lb,'s_lower',lb-b,flush=True)
    return len(T),lb

if __name__=='__main__':
    print('scipy',scipy.__version__,flush=True)
    kind=sys.argv[1]
    if kind=='Z3':solve(3,4,kind,30)
    else:
        _,l3=solve(4,3,kind,10)
        _,l4=solve(4,4,kind,15,{2:1,1:l3})
        solve(4,5,kind,35,{2:l3,1:l4})
```

### `finish.py`

```python
import sys, itertools as it, numpy as np, random, math, scipy
from zt import points, solve

def heuristic(kind):
    P=points(4,5,kind); rows=[]
    for I in it.combinations(range(5),3):
        groups={a:[] for a in it.product(range(4),repeat=3)}
        for i,x in enumerate(P):groups[tuple(x[j] for j in I)].append(i)
        rows.extend(groups.values())
    adj=[[] for _ in P]
    for j,row in enumerate(rows):
        for i in row:adj[i].append(j)
    rng=random.Random(20261211); best=set(range(256))
    # randomized greedy deletion, then fixed-size repair via swaps
    for run in range(8):
        S=set(range(256)); c=[4]*len(rows); order=list(S);rng.shuffle(order)
        for i in order:
            if all(c[j]>1 for j in adj[i]):
                S.remove(i)
                for j in adj[i]:c[j]-=1
        if len(S)<len(best):best=S.copy()
        for target in range(len(S)-1,63,-1):
            i=rng.choice(sorted(S)); S.remove(i)
            for j in adj[i]:c[j]-=1
            for step in range(2500):
                missing=[j for j,v in enumerate(c) if v==0]
                if not missing:break
                a=rng.choice(rows[rng.choice(missing)])
                # Adding a covers a missing line. Choose a low-cost removal.
                for j in adj[a]:c[j]+=1
                cand=rng.sample(sorted(S),min(12,len(S)))
                if rng.random()<0.12:b=cand[0]
                else:b=min(cand,key=lambda i:sum(c[j]==1 for j in adj[i]))
                S.add(a); S.remove(b)
                for j in adj[b]:c[j]-=1
            if min(c)==0:break
            if len(S)<len(best):best=S.copy()
    T=[P[i] for i in sorted(best)]
    assert len(set(T))==len(T)
    assert all((sum(x)%4==0 if kind=='Z4' else int(np.bitwise_xor.reduce(x))==0) for x in T)
    faces=0
    for free in it.combinations(range(5),2):
        fixed=[i for i in range(5) if i not in free]
        for a in it.product(range(4),repeat=3):
            faces+=1;assert any(all(x[j]==v for j,v in zip(fixed,a)) for x in T)
    print('HEURISTIC',kind,'verified',len(T),'faces',faces,flush=True)
    print('T='+' '.join(''.join(map(str,x)) for x in T),flush=True)

if __name__=='__main__':
    kind=sys.argv[1]; print('scipy',scipy.__version__,flush=True)
    solve(4,5,kind,12,{2:4 if kind=='F4' else 5,1:16 if kind=='F4' else 22})
    heuristic(kind)
```

### Aufruf

Erster Lauf (äußerer Ausführungsrahmen 65 Sekunden):

```bash
OPENBLAS_NUM_THREADS=1 python -u zt.py Z3 > Z3.log 2>&1 &
OPENBLAS_NUM_THREADS=1 python -u zt.py F4 > F4.log 2>&1 &
OPENBLAS_NUM_THREADS=1 python -u zt.py Z4 > Z4.log 2>&1 &
wait
```

Abschlusslauf:

```bash
OPENBLAS_NUM_THREADS=1 python -u finish.py F4 > F4_finish.log 2>&1 &
OPENBLAS_NUM_THREADS=1 python -u finish.py Z4 > Z4_finish.log 2>&1 &
wait
```

## 8. Unveränderte Rohausgabe

Die Logdateien werden bytegetreu in die folgenden Codeblöcke übernommen; die Überschriften und Begrenzungen sind nur Dokumentrahmen. F4.log und Z4.log brechen wegen des äußeren Timeouts mitten im Solverprotokoll ab.

### `Z3.log`

```text
scipy 1.17.0
CASE q=3 n=4 group=Z3 variables=27 rows=54 slice_bounds={} limit=30
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 1e+00]
Presolving model
48 rows, 26 cols, 144 nonzeros  0s
48 rows, 26 cols, 144 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   48 rows
   26 cols (26 binary, 0 integer, 0 implied int., 0 continuous)
   144 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            27                 Large        0    -48      0         0     0.0s
MIP-Timing:      0.0038 - starting analytic centre calculation
 R       0       0         0   0.00%   9.666666667     26                62.82%        0      0      0        31     0.0s
 C       0       0         0   0.00%   10.67770131     25                57.29%      204      5      0        94     0.0s
 S       0       0         0   0.00%   10.79352797     18                40.04%      515     10      0       163     0.0s
 L       0       0         0   0.00%   10.79352797     13                16.97%      515     10      0       163     0.0s

Symmetry detection completed in 0.0s
Found 4 generator(s)

         3       0         2 100.00%   13              13                 0.00%      526      8     16      1119     0.1s

Solving report
  Status            Optimal
  Primal bound      13
  Dual bound        13
  Gap               0%
  P-D integral      0.0223613308702
  Solution status   feasible
                    13 (objective)
                    0 (bound viol.)
                    0 (int. viol.)
                    0 (row viol.)
  Timing            0.06 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 1
  Nodes             3
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     1119 (total)
                    763 (strong br.)
                    132 (separation)
                    120 (heuristics)
status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) fun 13.0 mip_dual_bound 13.0 mip_gap 0.0 nodes 3
verified 13 distinct points; faces 54 miss 0
T=0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220
b 9 s 4 s/(b/q^2) 4 s/b 4/9
integer_lower_bound 13 s_lower 4
```

### `F4.log`

```text
scipy 1.17.0
CASE q=4 n=3 group=F4 variables=16 rows=12 slice_bounds={} limit=10
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 1e+00]
Presolving model
9 rows, 15 cols, 36 nonzeros  0s
9 rows, 15 cols, 36 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   9 rows
   15 cols (15 binary, 0 integer, 0 implied int., 0 continuous)
   36 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            16                 Large        0     -9      0         0     0.0s
MIP-Timing:      0.0037 - starting analytic centre calculation
 T       0       0         0   0.00%   1               4                 75.00%        0      0      0         7     0.0s
         1       0         1 100.00%   4               4                  0.00%        0      0      0         7     0.0s

Solving report
  Status            Optimal
  Primal bound      4
  Dual bound        4
  Gap               0%
  P-D integral      0.00230164825916
  Solution status   feasible
                    4 (objective)
                    0 (bound viol.)
                    0 (int. viol.)
                    0 (row viol.)
  Timing            0.01 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 0
  Nodes             1
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     7 (total)
                    0 (strong br.)
                    0 (separation)
                    0 (heuristics)
status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) fun 4.0 mip_dual_bound 4.0 mip_gap 0.0 nodes 1
verified 4 distinct points; faces 12 miss 0
T=000 132 213 321
b 4 s 0 s/(b/q^2) 0 s/b 0
integer_lower_bound 4 s_lower 0
CASE q=4 n=4 group=F4 variables=64 rows=112 slice_bounds={2: 1, 1: 4} limit=15
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 4e+00]
Presolving model
106 rows, 63 cols, 612 nonzeros  0s
106 rows, 63 cols, 612 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   106 rows
   63 cols (63 binary, 0 integer, 0 implied int., 0 continuous)
   612 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            64                 Large        0   -106      0         0     0.0s
MIP-Timing:     0.00068 - starting analytic centre calculation
 T       0       0         0   0.00%   1               16                93.75%        0      0      0        60     0.0s
         1       0         1 100.00%   16              16                 0.00%        0      0      0        60     0.0s

Solving report
  Status            Optimal
  Primal bound      16
  Dual bound        16
  Gap               0%
  P-D integral      0.00108935683966
  Solution status   feasible
                    16 (objective)
                    0 (bound viol.)
                    2.6645352591e-15 (int. viol.)
                    0 (row viol.)
  Timing            0.01 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 0
  Nodes             1
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     60 (total)
                    0 (strong br.)
                    0 (separation)
                    0 (heuristics)
status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) fun 16.0 mip_dual_bound 16.0 mip_gap 0.0 nodes 1
verified 16 distinct points; faces 96 miss 0
T=0000 0123 0231 0312 1032 1111 1203 1320 2013 2130 2222 2301 3021 3102 3210 3333
b 16 s 0 s/(b/q^2) 0 s/b 0
integer_lower_bound 16 s_lower 0
CASE q=4 n=5 group=F4 variables=256 rows=820 slice_bounds={2: 4, 1: 16} limit=35
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 2e+01]
Presolving model
810 rows, 255 cols, 6345 nonzeros  0s
810 rows, 255 cols, 6345 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   810 rows
   255 cols (255 binary, 0 integer, 0 implied int., 0 continuous)
   6345 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            256                Large        0   -810      0         0     0.0s
MIP-Timing:      0.0048 - starting analytic centre calculation
 R       0       0         0   0.00%   64.75           255               74.61%        0      0      0       529     0.1s
 C       0       0         0   0.00%   65.34844049     254               74.27%     1534      5      0      1723     0.5s
 S       0       0         0   0.00%   66.11095667     251               73.66%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     242               72.68%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     234               71.75%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     228               71.00%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     219               69.81%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     217               69.53%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     209               68.37%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     203               67.43%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     196               66.27%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     189               65.02%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     182               63.68%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     168               60.65%     9293     27      0     10237     3.5s
 L       0       0         0   0.00%   66.11095667     111               40.44%     9293     27      0     10237     4.1s

Symmetry detection completed in 0.0s
Found 6 generator(s)

        73       0         1   0.00%   66.11095667     111               40.44%     9296     22     68    142325    25.0s
 L     100      60        14   0.00%   66.25269587     105               36.90%     8816     23    379    143743    26.7s
```

### `Z4.log`

```text
scipy 1.17.0
CASE q=4 n=3 group=Z4 variables=16 rows=12 slice_bounds={} limit=10
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 1e+00]
Presolving model
9 rows, 15 cols, 36 nonzeros  0s
9 rows, 15 cols, 36 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   9 rows
   15 cols (15 binary, 0 integer, 0 implied int., 0 continuous)
   36 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            16                 Large        0     -9      0         0     0.0s
MIP-Timing:     0.00073 - starting analytic centre calculation
 S       0       0         0   0.00%   1               7                 85.71%        0      0      0         0     0.0s
 R       0       0         0   0.00%   4               6                 33.33%        0      0      0        10     0.0s
 C       0       0         0   0.00%   5               5                  0.00%       19      5      0        21     0.0s
         1       0         1 100.00%   5               5                  0.00%       19      5      0        21     0.0s

Solving report
  Status            Optimal
  Primal bound      5
  Dual bound        5
  Gap               0%
  P-D integral      0.00151082140113
  Solution status   feasible
                    5 (objective)
                    0 (bound viol.)
                    0 (int. viol.)
                    0 (row viol.)
  Timing            0.00 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 0
  Nodes             1
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     21 (total)
                    0 (strong br.)
                    11 (separation)
                    0 (heuristics)
status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) fun 5.0 mip_dual_bound 5.0 mip_gap 0.0 nodes 1
verified 5 distinct points; faces 12 miss 0
T=000 121 211 233 332
b 4 s 1 s/(b/q^2) 4 s/b 1/4
integer_lower_bound 5 s_lower 1
CASE q=4 n=4 group=Z4 variables=64 rows=112 slice_bounds={2: 1, 1: 5} limit=15
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 5e+00]
Presolving model
106 rows, 63 cols, 612 nonzeros  0s
106 rows, 63 cols, 612 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   106 rows
   63 cols (63 binary, 0 integer, 0 implied int., 0 continuous)
   612 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            64                 Large        0   -106      0         0     0.0s
MIP-Timing:     0.00099 - starting analytic centre calculation
 S       0       0         0   0.00%   1               48                97.92%        0      0      0         0     0.0s
 R       0       0         0   0.00%   20              47                57.45%        0      0      0        77     0.0s
 C       0       0         0   0.00%   20              46                56.52%      779      5      0       161     0.0s
 S       0       0         0   0.00%   20              30                33.33%     2397     13      0       369     0.2s
 L       0       0         0   0.00%   20              22                 9.09%     2397     13      0       369     0.2s

Symmetry detection completed in 0.0s
Found 4 generator(s)

       343       0       172 100.00%   22              22                 0.00%     4406      6    862     31880     1.6s

Solving report
  Status            Optimal
  Primal bound      22
  Dual bound        22
  Gap               0%
  P-D integral      0.218744995723
  Solution status   feasible
                    22 (objective)
                    0 (bound viol.)
                    0 (int. viol.)
                    0 (row viol.)
  Timing            1.59 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 2
  Nodes             343
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     31880 (total)
                    18624 (strong br.)
                    637 (separation)
                    2506 (heuristics)
status 0 message Optimization terminated successfully. (HiGHS Status 7: Optimal) fun 22.0 mip_dual_bound 22.0 mip_gap 0.0 nodes 343
verified 22 distinct points; faces 96 miss 0
T=0000 0121 0233 0310 0332 1012 1102 1201 1210 1223 1331 2011 2033 2110 2222 2303 3023 3113 3131 3230 3302 3320
b 16 s 6 s/(b/q^2) 6 s/b 3/8
integer_lower_bound 22 s_lower 6
CASE q=4 n=5 group=Z4 variables=256 rows=820 slice_bounds={2: 5, 1: 22} limit=35
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 2e+01]
Presolving model
810 rows, 255 cols, 6345 nonzeros  0s
810 rows, 255 cols, 6345 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   810 rows
   255 cols (255 binary, 0 integer, 0 implied int., 0 continuous)
   6345 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            256                Large        0   -810      0         0     0.0s
MIP-Timing:      0.0059 - starting analytic centre calculation
 S       0       0         0   0.00%   1               240               99.58%        0      0      0         0     0.0s
 R       0       0         0   0.00%   88              239               63.18%        0      0      0       446     0.0s
 C       0       0         0   0.00%   88              238               63.03%     1843      5      0       787     0.4s
 S       0       0         0   0.00%   88              236               62.71%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              234               62.39%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              230               61.74%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              227               61.23%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              224               60.71%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              223               60.54%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              221               60.18%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              220               60.00%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              219               59.82%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              217               59.45%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              213               58.69%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              212               58.49%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              211               58.29%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              206               57.28%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              204               56.86%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              199               55.78%     9712     24      0      2857     2.5s

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 S       0       0         0   0.00%   88              193               54.40%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              189               53.44%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              183               51.91%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              182               51.65%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              179               50.84%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              171               48.54%     9712     24      0      2857     2.5s
 S       0       0         0   0.00%   88              164               46.34%     9712     24      0      2857     2.5s
 L       0       0         0   0.00%   88              104               15.38%     9712     24      0      2857     3.2s

Symmetry detection completed in 0.0s
Found 5 generator(s)

        57       0         1   0.00%   88              104               15.38%     7893     16     14     82547    13.4s
        73       0         9   0.00%   88              104               15.38%     7927     16    225    125660    19.3s
       168      54        25   0.00%   88              104               15.38%     7782     17    456    156848    25.6s
```

### `F4_finish.log`

```text
scipy 1.17.0
CASE q=4 n=5 group=F4 variables=256 rows=820 slice_bounds={2: 4, 1: 16} limit=12
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 2e+01]
Presolving model
810 rows, 255 cols, 6345 nonzeros  0s
810 rows, 255 cols, 6345 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   810 rows
   255 cols (255 binary, 0 integer, 0 implied int., 0 continuous)
   6345 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            256                Large        0   -810      0         0     0.0s
MIP-Timing:      0.0063 - starting analytic centre calculation
 R       0       0         0   0.00%   64.75           255               74.61%        0      0      0       529     0.1s
 C       0       0         0   0.00%   65.34844049     254               74.27%     1534      5      0      1723     0.5s
 S       0       0         0   0.00%   66.11095667     251               73.66%     9293     27      0     10237     3.4s
 S       0       0         0   0.00%   66.11095667     242               72.68%     9293     27      0     10237     3.4s
 S       0       0         0   0.00%   66.11095667     234               71.75%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     228               71.00%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     219               69.81%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     217               69.53%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     209               68.37%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     203               67.43%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     196               66.27%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     189               65.02%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     182               63.68%     9293     27      0     10237     3.5s
 S       0       0         0   0.00%   66.11095667     168               60.65%     9293     27      0     10237     3.5s
 L       0       0         0   0.00%   66.11095667     111               40.44%     9293     27      0     10237     4.1s

Symmetry detection completed in 0.0s
Found 6 generator(s)

         2       2         1   0.00%   66.25269587     111               40.31%     9294     22      2     51419    12.0s
         2       2         1   0.00%   66.25269587     111               40.31%     9294     22      2     51419    12.0s

Solving report
  Status            Time limit reached
  Primal bound      111
  Dual bound        67
  Gap               39.64%
  P-D integral      6.15701274437
  Solution status   feasible
                    111 (objective)
                    0 (bound viol.)
                    0 (int. viol.)
                    0 (row viol.)
  Timing            12.00 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 3
  Nodes             2
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     51419 (total)
                    20435 (strong br.)
                    9708 (separation)
                    20095 (heuristics)
status 1 message Time limit reached. (HiGHS Status 13: Time limit reached) fun 111.0 mip_dual_bound 67.0 mip_gap 0.3963963963963964 nodes 2
verified 111 distinct points; faces 640 miss 0
T=00000 00011 00022 00101 00123 00231 00303 01001 01032 01122 01133 01212 01230 01331 02002 02121 02233 02310 03003 03012 03021 03113 03120 03201 03223 03232 03322 10032 10100 10221 10313 10320 10331 11011 11101 11110 11132 11202 11303 11312 11321 12003 12012 12030 12120 12201 12322 13020 13103 13112 13200 13211 13233 13323 20002 20013 20112 20130 20222 20301 21021 21102 21113 21131 21223 21300 21311 22033 22101 22123 22132 22213 22220 22231 22303 23010 23133 23203 23302 23320 23331 30021 30131 30201 30210 30223 30322 30333 31002 31013 31020 31031 31130 31211 31301 31332 32001 32023 32100 32111 32203 32212 32331 33033 33101 33110 33123 33132 33231 33312 33330
b 64 s 47 s/(b/q^2) 47/4 s/b 47/64
integer_lower_bound 67 s_lower 3
HEURISTIC F4 verified 95 faces 640
T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303
```

### `Z4_finish.log`

```text
scipy 1.17.0
CASE q=4 n=5 group=Z4 variables=256 rows=820 slice_bounds={2: 5, 1: 22} limit=12
Running HiGHS 1.8.0 (git hash: 222cce7): Copyright (c) 2024 HiGHS under MIT licence terms
Coefficient ranges:
  Matrix [1e+00, 1e+00]
  Cost   [1e+00, 1e+00]
  Bound  [1e+00, 1e+00]
  RHS    [1e+00, 2e+01]
Presolving model
810 rows, 255 cols, 6345 nonzeros  0s
810 rows, 255 cols, 6345 nonzeros  0s
Objective function is integral with scale 1

Solving MIP model with:
   810 rows
   255 cols (255 binary, 0 integer, 0 implied int., 0 continuous)
   6345 nonzeros

Src: B => Branching; C => Central rounding; F => Feasibility pump; H => Heuristic; L => Sub-MIP;
     P => Empty MIP; R => Randomized rounding; S => Solve LP; T => Evaluate node; U => Unbounded;
     z => Trivial zero; l => Trivial lower; u => Trivial upper; p => Trivial point

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 u       0       0         0   0.00%   -inf            256                Large        0   -810      0         0     0.0s
MIP-Timing:      0.0063 - starting analytic centre calculation
 S       0       0         0   0.00%   1               240               99.58%        0      0      0         0     0.0s
 R       0       0         0   0.00%   88              239               63.18%        0      0      0       446     0.0s
 C       0       0         0   0.00%   88              238               63.03%     1843      5      0       787     0.3s
 S       0       0         0   0.00%   88              236               62.71%     9712     24      0      2857     2.2s
 S       0       0         0   0.00%   88              234               62.39%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              230               61.74%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              227               61.23%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              224               60.71%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              223               60.54%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              221               60.18%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              220               60.00%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              219               59.82%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              217               59.45%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              213               58.69%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              212               58.49%     9712     24      0      2857     2.3s
 S       0       0         0   0.00%   88              211               58.29%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              206               57.28%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              204               56.86%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              199               55.78%     9712     24      0      2857     2.4s

        Nodes      |    B&B Tree     |            Objective Bounds              |  Dynamic Constraints |       Work      
Src  Proc. InQueue |  Leaves   Expl. | BestBound       BestSol              Gap |   Cuts   InLp Confl. | LpIters     Time

 S       0       0         0   0.00%   88              193               54.40%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              189               53.44%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              183               51.91%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              182               51.65%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              179               50.84%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              171               48.54%     9712     24      0      2857     2.4s
 S       0       0         0   0.00%   88              164               46.34%     9712     24      0      2857     2.4s
 L       0       0         0   0.00%   88              104               15.38%     9712     24      0      2857     3.1s

Symmetry detection completed in 0.0s
Found 5 generator(s)

        20      20         1   0.00%   88              104               15.38%     7892     16      0     54544    12.0s
        20      20         1   0.00%   88              104               15.38%     7892     16      0     54544    12.0s

Solving report
  Status            Time limit reached
  Primal bound      104
  Dual bound        88
  Gap               15.38%
  P-D integral      3.20035698966
  Solution status   feasible
                    104 (objective)
                    0 (bound viol.)
                    3.5527136788e-15 (int. viol.)
                    0 (row viol.)
  Timing            12.00 (total)
                    0.00 (presolve)
                    0.00 (solve)
                    0.00 (postsolve)
  Max sub-MIP depth 4
  Nodes             20
  Repair LPs        0 (0 feasible; 0 iterations)
  LP iterations     54544 (total)
                    33222 (strong br.)
                    2411 (separation)
                    16723 (heuristics)
status 1 message Time limit reached. (HiGHS Status 13: Time limit reached) fun 104.00000000000001 mip_dual_bound 88.00000000000158 mip_gap 0.15384615384613878 nodes 20
verified 104 distinct points; faces 640 miss 0
T=00000 00013 00022 00031 00130 00202 00301 00323 01030 01133 01201 01313 01322 01331 02011 02101 02110 02132 02213 02222 02321 02330 03001 03122 03203 03212 03230 03320 10003 10012 10102 10111 10201 10223 10232 10300 10322 11002 11011 11020 11033 11110 11213 11303 12023 12113 12131 12230 12302 12311 13000 13121 13233 13310 13332 20011 20123 20200 20312 20330 21023 21032 21100 21131 21212 21320 22000 22022 22103 22112 22211 22233 22301 23021 23102 23210 23223 23313 23331 30010 30100 30212 30221 30320 30333 31022 31112 31121 31220 31233 31301 32030 32120 32201 32313 32322 33002 33011 33033 33110 33123 33132 33231 33303
b 64 s 40 s/(b/q^2) 10 s/b 5/8
integer_lower_bound 88 s_lower 24
HEURISTIC Z4 verified 107 faces 640
T=00000 00031 00112 00121 00220 00233 00332 01021 01102 01133 01201 01210 01313 02011 02101 02222 02303 02321 02330 03001 03023 03032 03100 03212 03333 10030 10102 10201 10210 10223 10322 11033 11123 11200 11231 11312 12001 12010 12023 12032 12113 12203 12311 12333 13013 13121 13130 13202 13220 13301 13310 20002 20011 20033 20110 20222 20303 20330 21001 21010 21023 21113 21122 21131 21203 21221 21311 21320 22031 22103 22211 22220 22332 23012 23111 23133 23232 23300 23322 30023 30113 30131 30221 30230 30302 30311 31022 31031 31130 31202 31301 31310 31323 31332 32003 32012 32102 32120 32133 32232 32300 32331 33020 33132 33213 33231 33303
```
