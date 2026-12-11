# Z-T unter Störung (Pilot) – ChatGPT

**Datum:** 11.12.2026  
**Repo:** Justus42/covering-arrays-theory, Branch `claude/zt-moonshot`  
**Gelesener Commit:** [`a9f162e15a705dd109969075a5918a6e1dee6536`](https://github.com/Justus42/covering-arrays-theory/commit/a9f162e15a705dd109969075a5918a6e1dee6536)  
**Status:** Kontrolle bestanden; q=3: 19 von 24 Tabellenwerten exakt (numerischer MILP-Optimalitätsnachweis), fünf Intervalle. q=4: fünf zeitbegrenzte Obergrenzenpiloten. Alle ausgegebenen Zeugen getrennt geprüft. Keine Repo-Änderung.

## 0. Lesebasis

- [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/AUFTRAG_CHATGPT_ZT_STOERUNG.md), vollständig.
- [Fable Weg 4](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/claude/R3_TQ_WEG4_FABLE.md), insbesondere §0, §§4.1–4.2 (KV-U, KV-L, Z-T).
- [Synthese](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/R3_TQ_SYNTHESE_2026-12-11_CLAUDE.md), §§11–12, Nr. 57–59.
- [Z-T exakt](https://github.com/Justus42/covering-arrays-theory/blob/a9f162e15a705dd109969075a5918a6e1dee6536/docs/fernziel/R3_TQ_ZT_EXAKT_CHATGPT.md), Modell, q=3-Exaktheit, q=4-Obergrenzen, Code und F4-Zeuge in §5.

Alle vier Blob-SHAs wurden nach dem Lesen am genannten Commit erneut abgeglichen; sie stimmen überein.

## 1. Modell und Kontrolle

Schreibe X=[q]^(q+1), b=q^(q-1). Für jeden Punkt x gibt es drei binäre Variablen p_x, a_x, c_x: Mitgliedschaft in P, T∩P bzw. T\P. Minimiert wird Σ(a_x+c_x). Die Flächen werden wie im vorherigen Z-T-Code durch feste Koordinaten und deren Belegung gruppiert, nun aber im gesamten Raum. Für jede 2-Fläche F gilt Σ_{x∈F}(a_x+c_x)≥1. Für jede Gerade ℓ gilt Σ_{x∈ℓ}p_x≤1, und für jedes x∈ℓ gilt c_x+Σ_{y∈ℓ}p_y≤1. Außerdem a_x≤p_x, Σp_x≥q^q−m und Σc_x≤r. Die Geradenbedingungen erzwingen genau die verlangte Unabhängigkeit von P und die Abstandsvorschrift zwischen P und T; T darf außerhalb P durchaus benachbarte Punkte haben. Die Zielfunktion zählt jeden T-Punkt genau einmal.

**Symmetrie:** Weil |T|≥b>r für die q=3-Läufe, ist T∩P nichtleer. Durch Symboltranslationen in allen Koordinaten kann ein gemeinsamer Punkt zum Ursprung gemacht werden; p_0=a_0=1 ist daher ohne Einschränkung. Bei m=0 trifft P jede Gerade genau einmal (Größe q^q ist maximal durch Partition in Geraden einer Richtung). Daher liegt jeder x außerhalb P neben einem P-Punkt und kann nicht in T liegen. Für q=3 sind sämtliche vollen Hüllen affin-isomorph, wie in der Lesebasis §2 hergeleitet; die Kontrolle darf P auf die Nullsummenhülle fixieren.

**Reduktion r=1:** Hat T genau einen Punkt x außerhalb P, kann x zu P hinzugenommen werden: x ist zu allen P-Punkten im Abstand ≥2, und alle anderen T-Punkte liegen bereits in P. Damit ist der erweiterte P unabhängig und erfüllt Bedingung 4. Also s_min(m,1)=s_min(m,0). Diese Gleichheit und der m=0-Fall erklären die wiederverwendeten Zeugen und die acht vermiedenen redundanten Solver-Läufe (von 24 auf 16 Läufe).

**Kontrolle q=3, m=r=0:** HiGHS meldet primal=dual=13, Gap 0, drei Knoten. Der getrennte Prüfer bestätigt s=4 und h=14. Das Modell besteht die Kontrolle; erst danach wurde der Batch der weiteren Fälle gestartet.

## 2. q=3: Tabelle

Notation: `s (h)`; bei Zeitlimit `[L,U] (h)` für das Intervall, h ist dann die Lochzahl des verifizierten Incumbents U, nicht die unbekannte Lochzahl eines Optimums. Auch bei exaktem s ist h lediglich für den gewählten optimalen Zeugen gemessen, nicht über alle Optima optimiert. b=9, b/q²=1. Das Hamminglochmaß zählt Punkte mit Abstand >1 zu allen T-Punkten.

| m \ r | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 0 | 4 (14) | 4 (14) | 4 (14) | 4 (14) |
| 1 | 4 (14) | 4 (14) | 4 (14) | 4 (14) |
| 2 | 4 (14) | 4 (14) | 4 (14) | 4 (14) |
| 3 | 4 (11) | 4 (11) | 4 (14) | [2,4] (14) |
| 6 | 3 (9) | 3 (9) | [1,3] (9) | [1,3] (9) |
| 9 | 3 (6) | 3 (6) | [1,3] (7) | [2,3] (9) |

**Monotonie-Zusatz:** Das Problem ist in beiden Defektbudgets monoton nichtwachsend. Die Solver-Untergrenze s≥2 für (9,3) gilt somit auch für (6,2), (6,3), (9,2). Für diese drei Fälle lässt sich das rohe Solver-Intervall [1,3] ohne weitere Rechnung auf [2,3] anheben. In der Tabelle stehen absichtlich die direkten Solver-Bounds.

**Abbruch:** 20 Sekunden HiGHS-Zeitlimit je gestörtem Lauf, 10 Sekunden für die Kontrolle, ein Thread je Solver. Bei den fünf nicht exakten Paaren wird nicht nachgerechnet. Die exakten Werte sind Solver-Optimalitäten mit numerischer Toleranz, keine separat formal zertifizierten MILP-Untergrenzen. Die beiden Ressourcenbudgets sind Obergrenzen für Defekte, keine Gleichheitsbedingungen.

### Zeugenindex (für alle 24 Zellen)

Jede Zelle verweist auf eine vollständige JSON-Kodierung von T und P im benannten Rohprotokoll in §6; jedes Wort ist ein Punkt, die Stellen sind die Koordinaten. Alle 24 Zellen wurden erneut aus den Rohprotokollen dekodiert und mit den jeweiligen m,r separat geprüft. Der Prüfcode prüft unabhängig von der ILP-Matrix alle 2-Flächen, alle P-Paare und alle P×T-Paare sowie die Größen. Keine fehlende Zeugeninformation.

| m \ r | 0 | 1 | 2 | 3 |
|---:|---|---|---|---|
| 0 | `control.log` | `control.log` | `control.log` | `control.log` |
| 1 | `q3_1_0.log` | `q3_1_0.log` | `q3_1_2.log` | `q3_1_3.log` |
| 2 | `q3_2_0.log` | `q3_2_0.log` | `q3_2_2.log` | `q3_2_3.log` |
| 3 | `q3_3_0.log` | `q3_3_0.log` | `q3_3_2.log` | `q3_3_3.log` |
| 6 | `q3_6_0.log` | `q3_6_0.log` | `q3_6_2.log` | `q3_6_3.log` |
| 9 | `q3_9_0.log` | `q3_9_0.log` | `q3_9_2.log` | `q3_9_3.log` |

## 3. q=4: zeitbegrenzte Obergrenzen

**Entscheidung für den Pilot:** fünf Paare (0,0), (16,4), (16,16), (64,4), (64,16); je 8 Sekunden wall-clock, nach Ablauf kein weiterer Suchlauf. Nur Obergrenzen, wie verlangt. Anders als bei q=3 wurde hier keine freie P-Optimierung versucht, sondern eine schnellere, eingeschränkte Konstruktionsheuristik mit P⊆L, L=additive F4-Nullsummenhülle (XOR-Kodierung). Der Startzeuge T mit 95 Punkten stammt unverändert aus §5 der Z-T-Lesebasis. Bei jeder T-Menge wird P als L abzüglich aller zu T\L benachbarten L-Punkte gewählt. Das ist für dieses feste L die größtmögliche zulässige P-Menge; auch T-Punkte auf L können dadurch aus P fallen und zählen dann in |T\P|. In der Heuristik werden T-Punkte ausgetauscht, bis alle Flächen und Budgets erfüllt sind; nach einer Verbesserung wird die Zielgröße um eins gesenkt. Die Kostenfunktion bestraft fehlende Flächen und Budgetverletzungen. Dieses Suchmodell ist eine Teilfamilie des Auftragsmodells, liefert also gültige Obergrenzen, aber keine Aussage über Nicht-Existenz kleinerer T.

b=64, b/q²=4. Die bisherige F4-Obergrenze s=31 verbessert sich bereits im ungestörten Lauf zu s=24 (88 Punkte). Die alte Z/4-Obergrenze 40 betrifft eine andere feste Hülle. Der neue F4-Zeuge ist nicht auf Z/4 übertragbar, wohl aber auf alle Defektbudgets des Auftragsmodells.

| (m,r) | bester eigener Lauf s | h des besten Laufzeugen | tatsächlicher Defekt (m',r') | bester Zeuge mit m'>0 im Lauf (s; m',r') | beste Obergrenze inkl. Transfer |
|---|---:|---:|---|---|---:|
| (0,0) | 24 | 192 | (0,0) | – | 24 |
| (16,4) | 24 | 192 | (0,0) | 25; (8,4) | 24 |
| (16,16) | 24 | 192 | (0,0) | 25; (9,5) | 24 |
| (64,4) | 24 | 192 | (0,0) | 25; (5,3) | 24 |
| (64,16) | 27 | 128 | (60,15) | 27; (60,15) | 24 |

Alle Zeugen (auch Zwischenverbesserungen) stehen vollständig in den Rohlogs als `T=` und `P=`-Zeilen. Der Kontrollzeuge s=24 wurde zusätzlich für die vier gestörten Paare verifiziert. Die vier übrigen möglichen Paare des vorgeschlagenen 3×3-Rasters wurden nicht eigens durchsucht; die Obergrenze 24 gilt durch denselben ungestörten Zeugen auch für sie. Keine untere Schranke aus der Heuristik, kein zweiter Lauf nach dem Zeitlimit. Die Ergebnisse sind wegen der zeitgesteuerten Abbruchbedingung nicht bitgenau deterministisch wiederholbar; der Seed pro Paar ist fest, die tatsächlichen Ausgaben sind unten unverändert erhalten.

## 4. Lesart (vier Zeilen)

- q=3: bis m=2 bleibt s=4 für alle r≤3 exakt erhalten; bei m=3 auch für r≤2.
- Bei m=6,r=0 sinkt s exakt auf 3 (25%); m=9,r≤1 bringt keinen weiteren Gewinn.
- q=4: s=24=6·b/q² bereits ungestört; kein getesteter Störungslauf unterbietet ihn, die fünf offenen q=3-Zellen lassen aber stärkere Absenkungen zu.
- Kein beobachteter sofortiger Zusammenbruch; wegen der offenen Intervalle und der eingeschränkten q=4-Suche kein Nachweis von Robustheit, kein asymptotischer Schluss.

## 5. Vollständiger ausgeführter Code und Eingabe

Reproduktion im selben Verzeichnis: `OPENBLAS_NUM_THREADS=1 python solve.py 3 0 0 10 > control.log 2>&1`, danach `bash run.sh`, `g++ -O3 -std=c++17 pilot.cpp -o pilot`, `bash run4.sh`, `python verify_all.py > verify_all.log 2>&1`. In den tatsächlich ausgeführten Batches liefen die Prozesse mit den unten dokumentierten Parallelitätsgrenzen. SciPy 1.17.0; die durchgereichte HiGHS-Threadoption erzeugt einen Python-Warnhinweis, der in den Rohprotokollen unverändert steht. `disp=False` unterdrückt interne Solver-Iterationstabellen; die vollständigen tatsächlich erzeugten stdout/stderr-Daten inklusive Status, primal, dual, Gap, Knotenzahl und Zeugen folgen in §6. Die q=4-Logs enthalten sämtliche gefundenen Verbesserungen, den Seed-Zeugen und den Endzeugen. `seed.txt` ist die unveränderte T-Punktliste des bisherigen F4-Zeugen.

### `solve.py`

```python
import itertools as it, numpy as np, scipy, sys, json, math
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from verify import verify

def solve(q,m,r,seconds,restricted=False,cap=None):
    n=q+1; X=list(it.product(range(q),repeat=n)); N=len(X); b=q**(q-1)
    L=[i for i,x in enumerate(X) if (int(np.bitwise_xor.reduce(x))==0 if q==4 else sum(x)%q==0)]
    lines=[]; faces=[]
    for k,out in [(n-1,lines),(n-2,faces)]:
        for I in it.combinations(range(n),k):
            groups={a:[] for a in it.product(range(q),repeat=k)}
            for i,x in enumerate(X):groups[tuple(x[j] for j in I)].append(i)
            out.extend(groups.values())
    # p, a=T intersect P, c=T minus P
    rows=[]; lo=[]; hi=[]
    def add(row,l=-np.inf,u=np.inf):rows.append(row);lo.append(l);hi.append(u)
    for F in faces:add([(i+N,1) for i in F]+[(i+2*N,1) for i in F],1)
    for line in lines:
        add([(i,1) for i in line],u=1)
        for i in line:add([(j,1) for j in line]+[(i+2*N,1)],u=1)
    for i in range(N):add([(i+N,1),(i,-1)],u=0)
    add([(i,1) for i in range(N)],q**q-m)
    add([(i+2*N,1) for i in range(N)],u=r)
    if cap is not None:add([(i,1) for i in range(N,3*N)],u=cap)
    # For q=3 full hulls are all isomorphic. For r<=1 one can absorb T\P into P.
    lower=np.zeros(3*N); upper=np.ones(3*N)
    lower[0]=lower[N]=1
    if r<=1 or m==0:upper[2*N:]=0
    if restricted or (q==3 and m==0):
        upper[:N]=0;upper[L]=1
    if m==0:lower[L]=1
    ri=[];ci=[];val=[]
    for k,row in enumerate(rows):
        for i,v in row:ri.append(k);ci.append(i);val.append(v)
    A=coo_matrix((val,(ri,ci)),shape=(len(rows),3*N)).tocsc()
    obj=np.r_[np.zeros(N),np.ones(2*N)]
    print('CASE',q,m,r,'limit',seconds,'restricted',restricted,'cap',cap,'scipy',scipy.__version__,flush=True)
    res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
    print('RESULT',res.status,res.message,'primal',res.fun,'dual',getattr(res,'mip_dual_bound',None),'gap',getattr(res,'mip_gap',None),'nodes',getattr(res,'mip_node_count',None),flush=True)
    if res.x is None:return
    P=[X[i] for i in range(N) if res.x[i]>.5];T=[X[i] for i in range(N) if res.x[N+i]>.5 or res.x[2*N+i]>.5]
    h=verify(q,m,r,T,P)
    print('VERIFIED',len(T)-b,'h',h,'P',len(P),'outside',len(set(T)-set(P)),flush=True)
    enc=lambda W:[''.join(map(str,x)) for x in W]
    print(json.dumps(dict(q=q,m=m,r=r,T=enc(T),P=enc(P),h=h)),flush=True)
if __name__=='__main__':
    q,m,r=map(int,sys.argv[1:4]);solve(q,m,r,float(sys.argv[4]),'restricted' in sys.argv, int(sys.argv[6]) if len(sys.argv)>6 else None)
```

### `verify.py`

```python
import itertools as it

def verify(q,m,r,T,P):
    n=q+1
    assert len(set(T))==len(T) and len(set(P))==len(P)
    assert all(len(x)==n and all(0<=a<q for a in x) for x in T+P)
    assert len(P)>=q**q-m and len(set(T)-set(P))<=r
    dist=lambda x,y:sum(a!=b for a,b in zip(x,y))
    assert all(dist(x,y)>=2 for x,y in it.combinations(P,2))
    assert all(x==y or dist(x,y)>=2 for x in P for y in T)
    for I in it.combinations(range(n),n-2):
        for a in it.product(range(q),repeat=n-2):
            assert any(all(x[j]==v for j,v in zip(I,a)) for x in T)
    return sum(all(dist(x,y)>1 for y in T) for x in it.product(range(q),repeat=n))
```

### `run.sh`

```bash
#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for m in 1 2 3 6 9; do for r in 0 2 3; do echo "$m $r"; done; done | xargs -P 5 -n 2 bash -c 'python solve.py 3 "$0" "$1" 20 > q3_${0}_${1}.log 2>&1'
```

### `seed.txt`

```text
00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303
```

### `pilot.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std;
int m,r,fc[640],ban[1024],in[1024],uncovered,defect,outside;
vector<int> face[1024],members[640],nb[1024],L,all;
bool latin[1024]; mt19937 rng(120612);
int randn(int n){return rng()%n;}
void change(int x,int v){
  if(latin[x]){if(ban[x])outside+=v;}
  else {outside+=v;for(int y:nb[x]){int old=ban[y];ban[y]+=v;if(!old&&ban[y]){defect++;outside+=in[y];}if(old&&!ban[y]){defect--;outside-=in[y];}}}
  in[x]+=v;for(int f:face[x]){int old=fc[f];fc[f]+=v;if(!old&&fc[f])uncovered--;if(old&&!fc[f])uncovered++;}
}
void reset(const vector<int>&t){fill(fc,fc+640,0);fill(ban,ban+1024,0);fill(in,in+1024,0);uncovered=640;defect=outside=0;for(int x:t)change(x,1);}
int cost(){return 2*uncovered+3*max(0,defect-m)+3*max(0,outside-r);}
string word(int x){string s(5,'0');for(int i=4;i>=0;i--){s[i]+=(x&3);x>>=2;}return s;}
void emit(const vector<int>&t){cout<<"WITNESS s="<<int(t.size())-64<<" defect="<<defect<<" outside="<<outside<<" T=";for(int x:t)cout<<word(x)<<" ";cout<<"\nP=";for(int x:L)if(!ban[x])cout<<word(x)<<" ";cout<<endl;}
int main(int argc,char**argv){m=atoi(argv[1]);r=atoi(argv[2]);double sec=atof(argv[3]);rng.seed(120612+m*31+r);for(int x=0;x<1024;x++){all.push_back(x);int a[5],s=0;for(int i=0;i<5;i++){a[i]=(x>>(2*i))&3;s^=a[i];}latin[x]=s==0;if(latin[x])L.push_back(x);else for(int i=0;i<5;i++)nb[x].push_back(x^(s<<(2*i)));int k=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){int b=0;for(int l=0;l<5;l++)if(l!=i&&l!=j)b=b*4+a[l];int f=k++*64+b;face[x].push_back(f);members[f].push_back(x);}}
 vector<int>best;string w;ifstream seed("seed.txt");while(seed>>w){int x=0;for(char c:w)x=x*4+c-'0';best.push_back(x);}reset(best);assert(cost()==0);cout<<"CASE q=4 m="<<m<<" r="<<r<<" seconds="<<sec<<endl;emit(best);auto start=chrono::steady_clock::now();long long steps=0;int attempts=0;
 while(chrono::duration<double>(chrono::steady_clock::now()-start).count()<sec){attempts++;vector<int>t=best;t.erase(t.begin()+randn(t.size()));reset(t);int cur=cost();for(int k=0;k<200000;k++){if((k&1023)==0&&chrono::duration<double>(chrono::steady_clock::now()-start).count()>=sec)break;if(!cur){best=t;emit(best);break;}steps++;int j=randn(t.size()),x=t[j],y=-1;change(x,-1);if(uncovered&&randn(100)<85){int f=randn(640);while(fc[f])f=randn(640);auto &v=members[f];for(int z=0;z<20;z++){int a=v[randn(v.size())];if(!in[a]&&((m&&r)||latin[a])){y=a;break;}}}if(y<0){auto&v=(m&&r)?all:L;do{y=v[randn(v.size())];}while(in[y]);}change(y,1);int c=cost();double temp=0.25+1.6*(1.-double(k%50000)/50000.);if(c<=cur||generate_canonical<double,32>(rng)<exp((cur-c)/temp)){t[j]=y;cur=c;}else{change(y,-1);change(x,1);}}
 }
 reset(best);cout<<"END steps="<<steps<<" attempts="<<attempts<<" best="<<best.size()<<endl;emit(best);
}
```

### `run4.sh`

```bash
#!/bin/bash
for pair in '0 0' '16 4' '64 16' '64 4' '16 16'; do set -- $pair; ./pilot "$1" "$2" 8 > q4_${1}_${2}.log 2>&1 & done
wait
```

### `verify_all.py`

```python
import json, re, math
from pathlib import Path
from verify import verify

def decode(words):return [tuple(map(int,w)) for w in words]

def q3(m,r):
    p=Path('control.log' if m==0 else f'q3_{m}_{0 if r==1 else r}.log')
    t=p.read_text(); w=json.loads(next(l for l in t.splitlines() if l.startswith('{')))
    h=verify(3,m,r,decode(w['T']),decode(w['P']))
    assert h==w['h']
    dual=float(re.search(r' dual (\S+)',t).group(1)); lb=math.ceil(dual-1e-6)-9
    ub=len(w['T'])-9
    print(f'CHECK q=3 m={m} r={r} s=[{lb},{ub}] h={h} source={p.name}')
    return lb,ub,h,p.name

def q4_file(p):
    m,r=map(int,p.stem.split('_')[1:]); lines=p.read_text().splitlines(); out=[]
    for i,line in enumerate(lines):
        if not line.startswith('WITNESS '):continue
        match=re.fullmatch(r'WITNESS s=(\d+) defect=(\d+) outside=(\d+) T=(.*)',line)
        s,d,o=map(int,match.group(1,2,3)); T=decode(match.group(4).split());P=decode(lines[i+1].removeprefix('P=').split())
        h=verify(4,m,r,T,P);assert (len(T)-64,256-len(P),len(set(T)-set(P)))==(s,d,o)
        print(f'CHECK {p.name}:{i+1} s={s} h={h} defect={d} outside={o}')
        out.append((s,h,d,o,T,P,i+1))
    return out

if __name__=='__main__':
    for m in [0,1,2,3,6,9]:
        for r in range(4):q3(m,r)
    for p in sorted(Path('.').glob('q4_*.log')):q4_file(p)
    best=q4_file(Path('q4_0_0.log'))[-1]
    for m,r in [(16,4),(16,16),(64,4),(64,16)]:
        h=verify(4,m,r,best[4],best[5]);print(f'TRANSFER q=4 m={m} r={r} s={best[0]} h={h}')
```

## 6. Unveränderte Rohausgabe (stdout/stderr)

Die beiden Batch-Wrapper-Logs `batch.log` und `batch4.log` waren leer; die einzelnen Prozessausgaben wurden direkt in die nachstehenden Dateien umgeleitet. Die Logs stehen vollständig und in der tatsächlichen Reihenfolge innerhalb jedes Laufs, einschließlich Warnungen und wiederholter Endzeugen.

### `control.log`

```text
CASE 3 0 0 limit 10.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 13.0 dual 13.0 gap 0.0 nodes 3
VERIFIED 4 h 14 P 27 outside 0
{"q": 3, "m": 0, "r": 0, "T": ["0000", "0012", "0102", "0201", "0222", "1002", "1110", "1221", "2001", "2022", "2121", "2211", "2220"], "P": ["0000", "0012", "0021", "0102", "0111", "0120", "0201", "0210", "0222", "1002", "1011", "1020", "1101", "1110", "1122", "1200", "1212", "1221", "2001", "2010", "2022", "2100", "2112", "2121", "2202", "2211", "2220"], "h": 14}
```

### `q3_1_0.log`

```text
CASE 3 1 0 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 13.0 dual 13.0 gap 0.0 nodes 33
VERIFIED 4 h 14 P 26 outside 0
{"q": 3, "m": 1, "r": 0, "T": ["0000", "0101", "0112", "0120", "0210", "1021", "1100", "1212", "2012", "2102", "2200", "2211", "2222"], "P": ["0000", "0011", "0022", "0101", "0112", "0120", "0202", "0210", "0221", "1002", "1010", "1021", "1100", "1111", "1122", "1201", "1212", "1220", "2001", "2012", "2020", "2102", "2110", "2200", "2211", "2222"], "h": 14}
```

### `q3_1_2.log`

```text
CASE 3 1 2 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999999968 dual 12.999999999999968 gap 0.0 nodes 255
VERIFIED 4 h 14 P 26 outside 1
{"q": 3, "m": 1, "r": 2, "T": ["0000", "0011", "0022", "0102", "0212", "1001", "1111", "1202", "1210", "1221", "2002", "2120", "2211"], "P": ["0000", "0011", "0022", "0102", "0110", "0121", "0201", "0212", "0220", "1012", "1020", "1100", "1111", "1122", "1202", "1210", "1221", "2002", "2010", "2021", "2101", "2112", "2120", "2200", "2211", "2222"], "h": 14}
```

### `q3_1_3.log`

```text
CASE 3 1 3 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999999996 dual 12.999999999999996 gap 0.0 nodes 100
VERIFIED 4 h 14 P 26 outside 1
{"q": 3, "m": 1, "r": 3, "T": ["0000", "0011", "0022", "0120", "0210", "1012", "1102", "1110", "1121", "1222", "2010", "2122", "2201"], "P": ["0000", "0011", "0101", "0112", "0120", "0202", "0210", "0221", "1001", "1012", "1020", "1102", "1110", "1121", "1200", "1211", "1222", "2002", "2010", "2021", "2100", "2111", "2122", "2201", "2212", "2220"], "h": 14}
```

### `q3_2_0.log`

```text
CASE 3 2 0 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 13.0 dual 13.0 gap 0.0 nodes 43
VERIFIED 4 h 14 P 25 outside 0
{"q": 3, "m": 2, "r": 0, "T": ["0000", "0012", "0021", "0122", "0220", "1022", "1111", "1200", "2002", "2100", "2201", "2210", "2222"], "P": ["0000", "0012", "0021", "0101", "0110", "0122", "0202", "0211", "0220", "1001", "1010", "1022", "1102", "1111", "1120", "1200", "1212", "1221", "2002", "2020", "2100", "2121", "2201", "2210", "2222"], "h": 14}
```

### `q3_2_2.log`

```text
CASE 3 2 2 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999999998 dual 12.999999999999998 gap 0.0 nodes 279
VERIFIED 4 h 14 P 25 outside 2
{"q": 3, "m": 2, "r": 2, "T": ["0000", "0011", "0102", "0121", "0201", "1002", "1021", "1112", "1120", "1222", "2001", "2122", "2210"], "P": ["0000", "0022", "0102", "0110", "0121", "0201", "0212", "0220", "1002", "1010", "1021", "1101", "1112", "1120", "1200", "1211", "2001", "2012", "2020", "2100", "2111", "2122", "2202", "2210", "2221"], "h": 14}
```

### `q3_2_3.log`

```text
CASE 3 2 3 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999999996 dual 12.999999999999996 gap 0.0 nodes 317
VERIFIED 4 h 14 P 25 outside 1
{"q": 3, "m": 2, "r": 3, "T": ["0000", "0102", "0110", "0201", "0220", "1012", "1111", "1122", "1202", "1210", "2021", "2112", "2200"], "P": ["0000", "0022", "0102", "0110", "0121", "0201", "0212", "1001", "1012", "1020", "1100", "1111", "1122", "1202", "1210", "1221", "2002", "2010", "2021", "2101", "2112", "2120", "2200", "2211", "2222"], "h": 14}
```

### `q3_3_0.log`

```text
CASE 3 3 0 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999995051 dual 12.999999999995051 gap 0.0 nodes 981
VERIFIED 4 h 11 P 24 outside 0
{"q": 3, "m": 3, "r": 0, "T": ["0000", "0011", "0022", "0112", "0202", "1012", "1100", "1121", "1211", "2010", "2122", "2201", "2220"], "P": ["0000", "0011", "0022", "0101", "0112", "0120", "0202", "0210", "0221", "1001", "1012", "1020", "1100", "1121", "1211", "1222", "2002", "2010", "2021", "2111", "2122", "2201", "2212", "2220"], "h": 11}
```

### `q3_3_2.log`

```text
CASE 3 3 2 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.999999999999996 dual 12.999999999999996 gap 0.0 nodes 746
VERIFIED 4 h 14 P 24 outside 2
{"q": 3, "m": 3, "r": 2, "T": ["0000", "0102", "0201", "0212", "0220", "1021", "1112", "1200", "2012", "2100", "2111", "2122", "2210"], "P": ["0000", "0011", "0022", "0102", "0110", "0121", "0201", "0212", "0220", "1010", "1101", "1112", "1120", "1200", "1211", "1222", "2001", "2012", "2020", "2111", "2122", "2202", "2210", "2221"], "h": 14}
```

### `q3_3_3.log`

```text
CASE 3 3 3 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 1 Time limit reached. (HiGHS Status 13: Time limit reached) primal 12.999999999999682 dual 11.0 gap 0.15384615384613315 nodes 2768
VERIFIED 4 h 14 P 24 outside 1
{"q": 3, "m": 3, "r": 3, "T": ["0000", "0011", "0022", "0110", "0212", "1002", "1101", "1112", "1120", "1200", "2012", "2100", "2221"], "P": ["0000", "0011", "0022", "0102", "0110", "0121", "0201", "0212", "0220", "1002", "1021", "1112", "1120", "1200", "1211", "1222", "2012", "2020", "2100", "2111", "2122", "2202", "2210", "2221"], "h": 14}
```

### `q3_6_0.log`

```text
CASE 3 6 0 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 12.0 dual 12.0 gap 0.0 nodes 422
VERIFIED 3 h 9 P 21 outside 0
{"q": 3, "m": 6, "r": 0, "T": ["0000", "0021", "0102", "0212", "1012", "1111", "1200", "1221", "2022", "2101", "2120", "2210"], "P": ["0000", "0021", "0102", "0110", "0201", "0212", "0220", "1001", "1012", "1020", "1111", "1122", "1200", "1221", "2011", "2022", "2101", "2112", "2120", "2202", "2210"], "h": 9}
```

### `q3_6_2.log`

```text
CASE 3 6 2 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 1 Time limit reached. (HiGHS Status 13: Time limit reached) primal 12.0 dual 10.0 gap 0.16666666666666666 nodes 2943
VERIFIED 3 h 9 P 21 outside 0
{"q": 3, "m": 6, "r": 2, "T": ["0000", "0011", "0122", "0212", "1022", "1111", "1200", "1221", "2002", "2101", "2120", "2210"], "P": ["0000", "0011", "0110", "0122", "0201", "0212", "0220", "1001", "1010", "1022", "1102", "1111", "1200", "1221", "2002", "2021", "2101", "2112", "2120", "2210", "2222"], "h": 9}
```

### `q3_6_3.log`

```text
CASE 3 6 3 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 1 Time limit reached. (HiGHS Status 13: Time limit reached) primal 11.999999999999988 dual 10.000000000000007 gap 0.16666666666666521 nodes 3285
VERIFIED 3 h 9 P 21 outside 0
{"q": 3, "m": 6, "r": 3, "T": ["0000", "0012", "0122", "0221", "1020", "1102", "1110", "1201", "2001", "2111", "2212", "2220"], "P": ["0000", "0012", "0101", "0122", "0202", "0210", "0221", "1011", "1020", "1102", "1110", "1121", "1201", "1222", "2001", "2010", "2022", "2100", "2111", "2212", "2220"], "h": 9}
```

### `q3_9_0.log`

```text
CASE 3 9 0 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 0 Optimization terminated successfully. (HiGHS Status 7: Optimal) primal 11.999999999999789 dual 11.999999999999789 gap 0.0 nodes 1853
VERIFIED 3 h 6 P 18 outside 0
{"q": 3, "m": 9, "r": 0, "T": ["0000", "0112", "0211", "0220", "1011", "1022", "1120", "1200", "2021", "2101", "2110", "2202"], "P": ["0000", "0112", "0121", "0211", "0220", "1011", "1022", "1102", "1120", "1200", "1212", "1221", "2012", "2021", "2101", "2110", "2122", "2202"], "h": 6}
```

### `q3_9_2.log`

```text
CASE 3 9 2 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 1 Time limit reached. (HiGHS Status 13: Time limit reached) primal 11.999999999999977 dual 10.0 gap 0.16666666666666508 nodes 5175
VERIFIED 3 h 7 P 18 outside 1
{"q": 3, "m": 9, "r": 2, "T": ["0000", "0012", "0111", "0221", "1021", "1120", "1202", "1210", "2022", "2102", "2110", "2201"], "P": ["0000", "0111", "0122", "0221", "1021", "1101", "1112", "1120", "1202", "1210", "2011", "2022", "2102", "2110", "2121", "2201", "2212", "2220"], "h": 7}
```

### `q3_9_3.log`

```text
CASE 3 9 3 limit 20.0 restricted False cap None scipy 1.17.0
/mnt/data/zt_stoerung/solve.py:39: RuntimeWarning: Unrecognized options detected: {'threads'}. These will be passed to HiGHS verbatim.
  res=milp(obj,integrality=np.ones(3*N),bounds=Bounds(lower,upper),constraints=LinearConstraint(A,lo,hi),options={'time_limit':seconds,'mip_rel_gap':0.0,'disp':False,'threads':1})
RESULT 1 Time limit reached. (HiGHS Status 13: Time limit reached) primal 11.999999999999948 dual 11.0 gap 0.0833333333333294 nodes 5087
VERIFIED 3 h 9 P 18 outside 2
{"q": 3, "m": 9, "r": 3, "T": ["0000", "0102", "0121", "0212", "1021", "1110", "1200", "1222", "2012", "2020", "2111", "2201"], "P": ["0000", "0022", "0102", "0212", "0220", "1002", "1021", "1101", "1110", "1200", "1211", "1222", "2020", "2100", "2111", "2122", "2201", "2210"], "h": 9}
```

### `q4_0_0.log`

```text
CASE q=4 m=0 r=0 seconds=8
WITNESS s=31 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=30 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=29 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 12333 11231 11303 11321 12030 13233 12131 12311 12322 33110 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 11213 31332 32001 32133 32212 31211 32320 33022 12201 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=28 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 12333 11231 11303 11321 12030 22220 12131 12311 12322 33110 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 11213 31332 32001 32133 32212 31211 32320 33022 12201 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=27 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 12333 11231 11303 11321 12030 22220 12131 12311 12322 33110 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 11213 31332 32001 32133 32212 31211 33022 12201 32320 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=26 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 13222 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 21030 10023 10032 10111 10221 10320 11011 11110 11202 12333 11231 10001 11321 12030 22220 12131 12311 12322 33110 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 31200 21120 21223 21300 22000 22101 22110 22132 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 20031 33022 12201 32320 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=25 defect=0 outside=0 T=10221 00123 00231 23320 00312 00330 01001 01100 22110 01122 20130 01203 01313 02002 02013 12311 02233 13031 02121 03113 03210 22000 02020 00033 21030 10023 10032 10111 03232 10320 21300 11110 11202 12333 11231 10001 11321 22220 21021 22101 11011 12322 33110 03300 13103 13112 12201 13200 00303 20013 12131 20200 20211 20222 20310 21012 03311 31200 21120 21223 33231 13121 03223 13301 22132 33303 02323 23133 23230 23302 01133 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 12030 33022 23010 22303 03003 32320 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=24 defect=0 outside=0 T=10221 00123 00231 23320 00312 00330 01001 01100 22110 01122 20130 01203 01313 02002 02013 12311 02233 13031 02121 03113 03210 22000 02020 00033 21030 10023 10032 10111 03232 10320 21300 11110 11202 12333 11231 10001 11321 22220 21021 22101 11011 12322 33110 12131 13103 13112 12201 13200 00303 20013 20200 20211 20222 20310 21012 03311 31200 21120 21223 33231 13121 03223 13301 22132 33303 02323 23133 23230 23302 01133 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 12030 33022 23010 22303 03003 32320 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
END steps=27075330 attempts=143 best=88
WITNESS s=24 defect=0 outside=0 T=10221 00123 00231 23320 00312 00330 01001 01100 22110 01122 20130 01203 01313 02002 02013 12311 02233 13031 02121 03113 03210 22000 02020 00033 21030 10023 10032 10111 03232 10320 21300 11110 11202 12333 11231 10001 11321 22220 21021 22101 11011 12322 33110 12131 13103 13112 12201 13200 00303 20013 20200 20211 20222 20310 21012 03311 31200 21120 21223 33231 13121 03223 13301 22132 33303 02323 23133 23230 23302 01133 23331 30030 30102 30223 30311 31013 31121 11213 31332 32001 32133 32212 12030 33022 23010 22303 03003 32320 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
```

### `q4_16_16.log`

```text
CASE q=4 m=16 r=16 seconds=8
WITNESS s=31 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=30 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=29 defect=14 outside=5 T=13112 00123 00231 00303 12131 00330 01001 01100 20022 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 11023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 00033 11321 12030 00012 00312 12201 12311 12322 12333 13031 13103 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32320 33022 33110 32331 33231 33303 
P=00000 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00321 00330 01001 01010 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11101 11110 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20013 20031 20103 20112 20121 20130 20200 20211 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=28 defect=10 outside=3 T=13112 00123 00231 00303 12131 00330 01001 01100 20022 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 11023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 00033 11321 12030 00312 12201 12311 12322 12333 13031 13103 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32320 33022 33110 32331 33231 33303 
P=00000 00011 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11101 11110 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20013 20031 20103 20112 20121 20130 20200 20211 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=27 defect=14 outside=9 T=13112 00123 00231 00303 12131 00330 01001 01100 10221 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 11220 10032 10111 21011 33010 10320 00033 11110 11202 11213 11231 11013 23230 12030 00312 12201 12311 12322 12333 13031 13103 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23133 23010 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 32320 33022 33110 11321 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11022 11101 11110 11123 11132 11202 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21322 21333 22000 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33022 33033 33101 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=26 defect=9 outside=6 T=13112 00123 00231 00303 12131 00330 01001 01100 10221 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 11220 10032 10111 21011 13103 10320 00033 11110 11202 11213 11231 11013 23230 12030 00312 12201 12311 12322 12333 13031 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23133 23010 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 32320 33022 33110 11321 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11022 11101 11110 11123 11132 11202 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21322 21333 22000 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=25 defect=9 outside=5 T=32230 13200 23133 10313 13211 20103 00033 03322 32001 10122 22033 22231 11132 12120 23332 11011 01230 13103 33321 01100 22321 01313 32122 22202 33202 30223 20211 22123 02222 12311 31103 12332 30131 01111 13233 31020 01001 23010 22330 21021 33033 21333 01212 22000 00202 21210 13121 22312 03113 00110 13112 13020 01023 11303 22110 13310 01320 13323 03201 02130 01203 02013 22101 32313 10230 10001 31332 01122 33110 13002 23221 00321 22022 13031 20332 22213 01331 12232 31211 23302 20020 21102 30300 12003 30012 02301 01032 03030 11220 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12300 12311 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23100 23111 23122 23133 23203 23212 23221 23230 23313 23320 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=24 defect=0 outside=0 T=32230 13200 23133 10313 13211 20103 00033 03322 32001 10122 22033 22231 11132 12120 13332 11011 01230 13103 33321 01100 22321 01313 32122 22202 33202 30223 20211 22123 02222 12311 31103 13121 30131 01111 13233 31020 01001 23010 22330 21021 33033 21333 01212 22000 00202 21210 22312 03113 00110 13112 13020 01023 11303 22110 13310 01320 13323 03201 02130 01203 02013 22101 32313 10230 10001 31332 01122 33110 13002 23221 00321 22022 13031 20332 22213 01331 12232 31211 23302 20020 21102 30300 12003 30012 02301 01032 03030 11220 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
END steps=25673080 attempts=136 best=88
WITNESS s=24 defect=0 outside=0 T=32230 13200 23133 10313 13211 20103 00033 03322 32001 10122 22033 22231 11132 12120 13332 11011 01230 13103 33321 01100 22321 01313 32122 22202 33202 30223 20211 22123 02222 12311 31103 13121 30131 01111 13233 31020 01001 23010 22330 21021 33033 21333 01212 22000 00202 21210 22312 03113 00110 13112 13020 01023 11303 22110 13310 01320 13323 03201 02130 01203 02013 22101 32313 10230 10001 31332 01122 33110 13002 23221 00321 22022 13031 20332 22213 01331 12232 31211 23302 20020 21102 30300 12003 30012 02301 01032 03030 11220 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
```

### `q4_16_4.log`

```text
CASE q=4 m=16 r=4 seconds=8
WITNESS s=31 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=30 defect=14 outside=4 T=00033 00123 00231 00303 00312 00330 01001 01100 01033 01122 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 21103 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 01131 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01100 01122 01203 01212 01221 01230 01302 01313 01320 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21012 21021 21030 21120 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=29 defect=13 outside=3 T=02331 00123 00231 00303 00312 00330 01001 01100 01033 01122 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10111 10133 10221 10320 11011 11110 11202 11213 11231 10212 11321 12030 31103 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 10032 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 01131 31332 32001 32133 32212 12102 32320 33022 33110 00022 33231 33303 
P=00000 00011 00022 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01100 01122 01203 01212 01221 01230 01302 01313 01320 02002 02013 02020 02103 02112 02121 02130 02200 02211 02222 02233 02310 02323 03003 03012 03021 03030 03102 03113 03120 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=28 defect=8 outside=3 T=11133 00123 00231 00303 00312 00330 01001 01100 01033 01122 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10221 10111 10133 11321 10320 11011 11110 11202 11213 11231 33321 01203 12030 03131 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 10032 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 00022 33231 33303 
P=00000 00011 00022 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01100 01111 01122 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11101 11110 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=27 defect=14 outside=4 T=11133 00123 00231 00303 00312 00330 01001 01100 11202 01122 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10221 10111 21030 11321 10320 11011 11110 11213 11231 00033 20331 12030 01010 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 10032 21012 21021 01131 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 01203 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01122 01203 01212 01221 01230 01302 01313 01320 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10203 10212 10221 10230 10302 10313 10320 11000 11011 11022 11101 11110 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20103 20112 20121 20130 20200 20211 20222 20233 20310 20323 21003 21012 21021 21030 21102 21113 21120 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=26 defect=5 outside=2 T=00123 00231 00303 00312 00330 01001 01100 11202 01122 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10221 10111 21030 11321 10320 11011 11110 11213 11231 00033 01133 12030 01010 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 10032 21012 21021 01131 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 01203 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01122 01203 01212 01221 01230 01302 01313 01320 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=25 defect=8 outside=4 T=00123 00231 00303 00312 00330 01001 01100 11202 01122 01313 02002 02013 02020 02121 02233 02323 03003 03210 03223 03232 03311 10001 10221 10111 21030 11321 10320 11011 11110 11213 11231 00033 01133 12030 13301 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 03112 20013 20130 20200 20211 20222 10032 21012 21021 13113 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 01203 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03021 03030 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13020 13031 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=24 defect=0 outside=0 T=00123 00303 00312 00330 01001 01100 11202 01122 01313 02002 02013 02020 02121 02233 02323 03003 03210 03223 03232 03311 10001 10221 10111 21030 11321 10320 11011 11110 11213 11231 00033 01133 12030 13301 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 03113 20013 20130 20200 20211 20222 10032 21012 00231 21021 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 01203 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
END steps=26077214 attempts=138 best=88
WITNESS s=24 defect=0 outside=0 T=00123 00303 00312 00330 01001 01100 11202 01122 01313 02002 02013 02020 02121 02233 02323 03003 03210 03223 03232 03311 10001 10221 10111 21030 11321 10320 11011 11110 11213 11231 00033 01133 12030 13301 20310 12201 12311 12322 12333 13031 13103 13112 13121 13200 03113 20013 20130 20200 20211 20222 10032 21012 00231 21021 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 10023 31332 32001 32133 32212 12131 32320 33022 33110 01203 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
```

### `q4_64_16.log`

```text
CASE q=4 m=64 r=16 seconds=8
WITNESS s=31 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=30 defect=19 outside=7 T=00033 00231 00303 00312 00330 01001 01100 01321 01122 01133 01203 30122 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 00120 31332 32001 32133 32212 31123 32320 33022 33110 01313 33231 33303 
P=00000 00011 00022 00033 00101 00132 00202 00213 00231 00303 00312 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01230 01302 01313 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11132 11202 11213 11220 11231 11303 11312 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30113 30131 30201 30210 30223 30232 30300 30311 30333 31002 31013 31020 31031 31112 31130 31200 31211 31222 31233 31301 31310 31332 32001 32010 32023 32032 32100 32111 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=29 defect=64 outside=14 T=13310 30012 11231 02002 02323 31310 23330 31133 00200 31031 10033 13332 20031 02332 33132 21300 30210 01221 23232 22101 03201 10320 33321 01230 23302 32303 01111 03120 20002 31013 12202 10212 21003 03012 02211 11022 23023 12223 33213 12131 20313 00011 03222 13200 32021 20233 21210 22220 10122 13121 23111 30201 32100 00020 01123 31202 11303 23010 10001 01331 00303 20130 30332 22033 31112 01203 00132 21322 13013 32230 21102 20121 33000 31020 21201 03333 20103 32122 02103 12311 30223 22312 13103 30113 13031 02310 21030 11110 02013 32111 01032 12030 20301 
P=00011 00101 00110 00132 00213 00231 00303 00312 00321 00330 01001 01010 01032 01100 01111 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02031 02103 02112 02121 02130 02211 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03300 03311 03333 10001 10010 10100 10111 10122 10203 10212 10221 10230 10302 10320 10331 11000 11011 11022 11101 11110 11132 11213 11220 11231 11303 11312 11321 11330 12003 12012 12030 12113 12120 12131 12210 12223 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13233 13301 13310 13323 13332 20002 20031 20103 20112 20121 20130 20211 20222 20233 20301 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22213 22220 22231 22312 22321 23001 23010 23023 23100 23111 23122 23133 23203 23221 23302 30003 30012 30030 30102 30113 30120 30131 30201 30210 30223 30300 30311 31013 31020 31031 31112 31121 31211 31301 31310 31323 32010 32032 32100 32111 32122 32212 32230 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33213 33220 33231 33312 33321 
WITNESS s=28 defect=64 outside=16 T=21003 23310 20200 31323 01100 01111 31121 22213 03021 13013 11132 21131 32221 20323 13121 33220 22123 01212 02122 11231 30201 11330 01010 03201 01320 30012 12300 22101 22232 13323 00312 22011 23302 33211 13222 23331 12322 10233 02002 10320 20020 03112 31222 20031 23133 11202 02031 01133 11022 31031 30113 12110 30102 20110 23221 32023 00303 00033 00132 23032 20222 10001 33000 10111 11213 33123 03333 33332 21210 13103 13230 03223 21322 00230 02220 30333 00321 03130 32312 02313 10212 31301 22330 30120 32230 32203 20112 32133 12030 12311 12223 31310 
P=00000 00011 00022 00033 00101 00123 00132 00202 00213 00303 00312 00321 01001 01010 01023 01032 01100 01111 01133 01203 01212 01221 01302 01320 01331 02002 02031 02103 02211 02233 02301 02332 03003 03021 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10212 10221 10302 10313 10320 10331 11000 11011 11022 11033 11101 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12131 12201 12223 12300 12311 12322 12333 13002 13013 13020 13031 13103 13121 13222 13301 13323 20002 20013 20020 20031 20103 20121 20200 20211 20222 20301 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21300 21311 21322 21333 22000 22011 22022 22033 22101 22123 22213 22303 22321 22330 23001 23023 23032 23100 23111 23122 23133 23203 23212 23221 23302 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31222 31233 31301 31310 31323 32001 32010 32023 32032 32100 32111 32133 32203 32221 32230 32320 32331 33000 33022 33033 33101 33110 33123 33202 33220 33303 33321 
WITNESS s=27 defect=60 outside=15 T=31030 21322 02211 30132 32100 11202 02222 13020 02013 03003 12210 20332 31002 21003 32302 30012 00321 23100 10100 00101 31213 00022 22101 10032 02323 32230 32021 00303 20010 02032 01133 11011 21102 21300 13112 00110 03131 32122 12322 01001 32111 30120 22233 23313 33123 22312 03210 20031 31023 00000 31310 12131 11231 10221 01122 23221 23032 32331 21113 33330 30201 20123 00233 32203 20211 13301 32320 03322 01212 11123 22020 11330 13233 30333 20200 02103 00330 31223 33202 31121 00202 01313 21130 10313 01220 12003 33011 21311 21232 02130 00033 
P=00000 00011 00022 00101 00110 00202 00303 00312 00321 00330 01001 01010 01100 01111 01122 01133 01203 01212 01302 01313 01331 02013 02103 02112 02121 02130 02200 02211 02222 02301 02310 02323 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11231 11303 11312 11321 11330 12003 12012 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20031 20112 20200 20211 20222 20301 20332 21003 21012 21021 21102 21113 21201 21210 21232 21300 21311 21322 21333 22011 22101 22110 22132 22202 22303 22312 22321 22330 23001 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30113 30120 30201 30210 30300 30311 30322 30333 31002 31103 31112 31121 31200 31301 31310 31332 32010 32100 32111 32122 32133 32203 32212 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33202 33220 33231 33303 33312 33321 33330 
END steps=20286906 attempts=105 best=91
WITNESS s=27 defect=60 outside=15 T=31030 21322 02211 30132 32100 11202 02222 13020 02013 03003 12210 20332 31002 21003 32302 30012 00321 23100 10100 00101 31213 00022 22101 10032 02323 32230 32021 00303 20010 02032 01133 11011 21102 21300 13112 00110 03131 32122 12322 01001 32111 30120 22233 23313 33123 22312 03210 20031 31023 00000 31310 12131 11231 10221 01122 23221 23032 32331 21113 33330 30201 20123 00233 32203 20211 13301 32320 03322 01212 11123 22020 11330 13233 30333 20200 02103 00330 31223 33202 31121 00202 01313 21130 10313 01220 12003 33011 21311 21232 02130 00033 
P=00000 00011 00022 00101 00110 00202 00303 00312 00321 00330 01001 01010 01100 01111 01122 01133 01203 01212 01302 01313 01331 02013 02103 02112 02121 02130 02200 02211 02222 02301 02310 02323 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11231 11303 11312 11321 11330 12003 12012 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20031 20112 20200 20211 20222 20301 20332 21003 21012 21021 21102 21113 21201 21210 21232 21300 21311 21322 21333 22011 22101 22110 22132 22202 22303 22312 22321 22330 23001 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30113 30120 30201 30210 30300 30311 30322 30333 31002 31103 31112 31121 31200 31301 31310 31332 32010 32100 32111 32122 32133 32203 32212 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33202 33220 33231 33303 33312 33321 33330 
```

### `q4_64_4.log`

```text
CASE q=4 m=64 r=4 seconds=8
WITNESS s=31 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=30 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=29 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 20222 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=28 defect=0 outside=0 T=00033 00123 00231 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02013 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 31310 31332 32001 32133 32212 20222 32320 33022 33110 33213 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=27 defect=5 outside=3 T=00033 00123 00231 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 12013 31332 32001 32133 32212 20222 32320 33022 33110 02013 33231 33303 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12021 12030 12102 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=26 defect=0 outside=0 T=00033 33303 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02020 02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 01331 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 00231 31332 32001 32133 32212 20222 32320 33022 33110 02013 33231 00123 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
WITNESS s=25 defect=5 outside=3 T=00033 33303 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02020 02121 02233 02323 03003 12311 03210 03223 03232 03311 13103 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 10001 11321 12030 33113 12131 12201 03113 12322 12333 13031 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 21300 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 00231 31332 32001 32133 32212 20222 32320 33022 33110 02013 33231 00123 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33132 33202 33220 33231 33303 33312 33321 33330 
WITNESS s=24 defect=0 outside=0 T=00033 33303 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02020 02121 02233 02323 03003 12311 03210 03223 03232 03311 13103 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 10001 11321 12030 21300 12131 12201 03113 12322 12333 13031 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 00231 31332 32001 32133 32212 20222 32320 33022 33110 02013 33231 00123 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
END steps=22684295 attempts=121 best=88
WITNESS s=24 defect=0 outside=0 T=00033 33303 00303 00312 00330 01001 01100 01122 01133 01203 01313 02002 02020 02121 02233 02323 03003 12311 03210 03223 03232 03311 13103 10023 10032 10111 10221 10320 11011 11110 11202 11213 11231 10001 11321 12030 21300 12131 12201 03113 12322 12333 13031 13112 13121 13200 13301 20013 20130 20200 20211 20310 21012 21021 21030 21120 21223 22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 31013 31121 31200 00231 31332 32001 32133 32212 20222 32320 33022 33110 02013 33231 00123 
P=00000 00011 00022 00033 00101 00110 00123 00132 00202 00213 00220 00231 00303 00312 00321 00330 01001 01010 01023 01032 01100 01111 01122 01133 01203 01212 01221 01230 01302 01313 01320 01331 02002 02013 02020 02031 02103 02112 02121 02130 02200 02211 02222 02233 02301 02310 02323 02332 03003 03012 03021 03030 03102 03113 03120 03131 03201 03210 03223 03232 03300 03311 03322 03333 10001 10010 10023 10032 10100 10111 10122 10133 10203 10212 10221 10230 10302 10313 10320 10331 11000 11011 11022 11033 11101 11110 11123 11132 11202 11213 11220 11231 11303 11312 11321 11330 12003 12012 12021 12030 12102 12113 12120 12131 12201 12210 12223 12232 12300 12311 12322 12333 13002 13013 13020 13031 13103 13112 13121 13130 13200 13211 13222 13233 13301 13310 13323 13332 20002 20013 20020 20031 20103 20112 20121 20130 20200 20211 20222 20233 20301 20310 20323 20332 21003 21012 21021 21030 21102 21113 21120 21131 21201 21210 21223 21232 21300 21311 21322 21333 22000 22011 22022 22033 22101 22110 22123 22132 22202 22213 22220 22231 22303 22312 22321 22330 23001 23010 23023 23032 23100 23111 23122 23133 23203 23212 23221 23230 23302 23313 23320 23331 30003 30012 30021 30030 30102 30113 30120 30131 30201 30210 30223 30232 30300 30311 30322 30333 31002 31013 31020 31031 31103 31112 31121 31130 31200 31211 31222 31233 31301 31310 31323 31332 32001 32010 32023 32032 32100 32111 32122 32133 32203 32212 32221 32230 32302 32313 32320 32331 33000 33011 33022 33033 33101 33110 33123 33132 33202 33213 33220 33231 33303 33312 33321 33330 
```

### `verify_all.log`

```text
CHECK q=3 m=0 r=0 s=[4,4] h=14 source=control.log
CHECK q=3 m=0 r=1 s=[4,4] h=14 source=control.log
CHECK q=3 m=0 r=2 s=[4,4] h=14 source=control.log
CHECK q=3 m=0 r=3 s=[4,4] h=14 source=control.log
CHECK q=3 m=1 r=0 s=[4,4] h=14 source=q3_1_0.log
CHECK q=3 m=1 r=1 s=[4,4] h=14 source=q3_1_0.log
CHECK q=3 m=1 r=2 s=[4,4] h=14 source=q3_1_2.log
CHECK q=3 m=1 r=3 s=[4,4] h=14 source=q3_1_3.log
CHECK q=3 m=2 r=0 s=[4,4] h=14 source=q3_2_0.log
CHECK q=3 m=2 r=1 s=[4,4] h=14 source=q3_2_0.log
CHECK q=3 m=2 r=2 s=[4,4] h=14 source=q3_2_2.log
CHECK q=3 m=2 r=3 s=[4,4] h=14 source=q3_2_3.log
CHECK q=3 m=3 r=0 s=[4,4] h=11 source=q3_3_0.log
CHECK q=3 m=3 r=1 s=[4,4] h=11 source=q3_3_0.log
CHECK q=3 m=3 r=2 s=[4,4] h=14 source=q3_3_2.log
CHECK q=3 m=3 r=3 s=[2,4] h=14 source=q3_3_3.log
CHECK q=3 m=6 r=0 s=[3,3] h=9 source=q3_6_0.log
CHECK q=3 m=6 r=1 s=[3,3] h=9 source=q3_6_0.log
CHECK q=3 m=6 r=2 s=[1,3] h=9 source=q3_6_2.log
CHECK q=3 m=6 r=3 s=[1,3] h=9 source=q3_6_3.log
CHECK q=3 m=9 r=0 s=[3,3] h=6 source=q3_9_0.log
CHECK q=3 m=9 r=1 s=[3,3] h=6 source=q3_9_0.log
CHECK q=3 m=9 r=2 s=[1,3] h=7 source=q3_9_2.log
CHECK q=3 m=9 r=3 s=[2,3] h=9 source=q3_9_3.log
CHECK q4_0_0.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_0_0.log:4 s=30 h=181 defect=0 outside=0
CHECK q4_0_0.log:6 s=29 h=182 defect=0 outside=0
CHECK q4_0_0.log:8 s=28 h=184 defect=0 outside=0
CHECK q4_0_0.log:10 s=27 h=186 defect=0 outside=0
CHECK q4_0_0.log:12 s=26 h=189 defect=0 outside=0
CHECK q4_0_0.log:14 s=25 h=190 defect=0 outside=0
CHECK q4_0_0.log:16 s=24 h=192 defect=0 outside=0
CHECK q4_0_0.log:19 s=24 h=192 defect=0 outside=0
CHECK q4_16_16.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_16_16.log:4 s=30 h=180 defect=0 outside=0
CHECK q4_16_16.log:6 s=29 h=173 defect=14 outside=5
CHECK q4_16_16.log:8 s=28 h=177 defect=10 outside=3
CHECK q4_16_16.log:10 s=27 h=180 defect=14 outside=9
CHECK q4_16_16.log:12 s=26 h=183 defect=9 outside=6
CHECK q4_16_16.log:14 s=25 h=185 defect=9 outside=5
CHECK q4_16_16.log:16 s=24 h=192 defect=0 outside=0
CHECK q4_16_16.log:19 s=24 h=192 defect=0 outside=0
CHECK q4_16_4.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_16_4.log:4 s=30 h=172 defect=14 outside=4
CHECK q4_16_4.log:6 s=29 h=171 defect=13 outside=3
CHECK q4_16_4.log:8 s=28 h=179 defect=8 outside=3
CHECK q4_16_4.log:10 s=27 h=176 defect=14 outside=4
CHECK q4_16_4.log:12 s=26 h=186 defect=5 outside=2
CHECK q4_16_4.log:14 s=25 h=186 defect=8 outside=4
CHECK q4_16_4.log:16 s=24 h=192 defect=0 outside=0
CHECK q4_16_4.log:19 s=24 h=192 defect=0 outside=0
CHECK q4_64_16.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_64_16.log:4 s=30 h=172 defect=19 outside=7
CHECK q4_64_16.log:6 s=29 h=122 defect=64 outside=14
CHECK q4_64_16.log:8 s=28 h=130 defect=64 outside=16
CHECK q4_64_16.log:10 s=27 h=128 defect=60 outside=15
CHECK q4_64_16.log:13 s=27 h=128 defect=60 outside=15
CHECK q4_64_4.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_64_4.log:4 s=30 h=181 defect=0 outside=0
CHECK q4_64_4.log:6 s=29 h=182 defect=0 outside=0
CHECK q4_64_4.log:8 s=28 h=185 defect=0 outside=0
CHECK q4_64_4.log:10 s=27 h=185 defect=5 outside=3
CHECK q4_64_4.log:12 s=26 h=188 defect=0 outside=0
CHECK q4_64_4.log:14 s=25 h=189 defect=5 outside=3
CHECK q4_64_4.log:16 s=24 h=192 defect=0 outside=0
CHECK q4_64_4.log:19 s=24 h=192 defect=0 outside=0
CHECK q4_0_0.log:2 s=31 h=179 defect=0 outside=0
CHECK q4_0_0.log:4 s=30 h=181 defect=0 outside=0
CHECK q4_0_0.log:6 s=29 h=182 defect=0 outside=0
CHECK q4_0_0.log:8 s=28 h=184 defect=0 outside=0
CHECK q4_0_0.log:10 s=27 h=186 defect=0 outside=0
CHECK q4_0_0.log:12 s=26 h=189 defect=0 outside=0
CHECK q4_0_0.log:14 s=25 h=190 defect=0 outside=0
CHECK q4_0_0.log:16 s=24 h=192 defect=0 outside=0
CHECK q4_0_0.log:19 s=24 h=192 defect=0 outside=0
TRANSFER q=4 m=16 r=4 s=24 h=192
TRANSFER q=4 m=16 r=16 s=24 h=192
TRANSFER q=4 m=64 r=4 s=24 h=192
TRANSFER q=4 m=64 r=16 s=24 h=192
```

