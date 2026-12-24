"""Integer-cut pilot for the SDP3 model of #717. No claim of numerical feasibility
as proof. Exact polynomial generation; rational dual residual certificates optional."""
from collections import Counter
import itertools, math, sys, json, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sdp3_core as C
import sdp3_solve as S

def plus(*terms):
    out=Counter()
    for a,f in terms:
        for k,v in f.items(): out[k]+=a*v
    return {k:v for k,v in out.items() if v}
def ray(n,q,i=0):
    return [tuple([a if j==i else 0 for j in range(n)]) for a in range(q)]
def star(x,q):
    f=Counter({x:2})
    for i in range(len(x)):
        for a in range(q):
            if a!=x[i]: f[x[:i]+(a,)+x[i+1:]]=1
    return f
def pol(n,q,H,edge):
    # Return coefficient forms E[H],E[H^2] and conditional E[x_v ...].
    z=(0,)*n; e=(1,)+(0,)*(n-1)
    if edge:
        canon=lambda t: (min(t[0],2),sum(v!=0 for v in t[1:]))
        reps={(a,w):(a,)+(1,)*w+(0,)*(n-1-w) for a in (0,1,2) if a<q for w in range(n)}
    else:
        canon=lambda t: (sum(v!=0 for v in t),)
        reps={(w,):(1,)*w+(0,)*(n-w) for w in range(n+1)}
    # Residual g-l and g_b+g_a-2l still need a distinguished line.
    if not edge and H.get(z,0)!=2: raise AssertionError("use edge symmetry for line residual")
    kv=lambda *ws:C.key_of_words(ws)
    def get(v):
        a,b=Counter(),Counter()
        for u,w in H.items():
            a[kv(u) if v is None else kv(v,u)]+=w
        for u,w in H.items():
            for u2,w2 in H.items():
                b[kv(u,u2) if v is None else kv(v,u,u2)]+=w*w2
        return dict(a),dict(b)
    U=get(None)
    V={k:get(v) for k,v in reps.items()}
    return U,V,canon

def cuts(n,q,mode,empty=False):
    a=(0,)*n; b=(1,)+(0,)*(n-1); line={x:1 for x in ray(n,q)}
    Ga=star(a,q); Gb=star(b,q); Z=plus((1,Ga),(1,Gb))
    specs=[('g',Ga,False,range(1,6)),('pair',Z,True,range(1,9))]
    if mode=='extended':
        # h_a := g_a - l; center a and distinguished i=0, canon with all 3 classes.
        specs += [('g-line',plus((1,Ga),(-1,line)),True,range(1,6)),
                  ('pair-line',plus((1,Z),(-2,line)),True,range(1,9)),
                  ('difference',plus((1,Ga),(-1,Gb)),True,range(-4,5))]
    out=[]
    for name,H,edge,rs in specs:
        U,V,canon=pol(n,q,H,edge)
        # When q=2, all valid classes only 0,1. For g-line representative t[0]=1 or 2
        # are equivalent but kept separate; all generated inequalities are valid.
        # F containing neither/both centers, enumerate complete representatives.
        faces=[]
        if mode in ('face','extended'):
            freeopts=[(0,1),(1,2)] if edge else [(0,1)]
            for free in freeopts:
                rest=[j for j in range(n) if j not in free]
                distinguished=(edge and 0 in rest)
                types=range(min(3,q)) if distinguished else (0,)
                rem=[j for j in rest if not distinguished or j!=0]
                for typ in types:
                    for w in range(len(rem)+1):
                        fixed=[0]*n
                        if distinguished: fixed[0]=typ
                        for j in rem[:w]:fixed[j]=1
                        mult=Counter()
                        for x,y in itertools.product(range(q),repeat=2):
                            p=list(fixed);p[free[0]]=x;p[free[1]]=y
                            mult[canon(tuple(p))]+=1
                        faces.append((free,typ,w,mult))
        for r in rs:
            P=plus((1,U[1]),(-(2*r+1),U[0]),(r*(r+1),{():1}))
            out.append((P,f'Int {name} r={r}'))
            if mode=='plain': continue
            Q={}
            for k,(A,B) in V.items():
                F=plus((1,B),(-(2*r+1),A),(r*(r+1),{('1',):1}))
                Q[k]=F
                out.append((F,f'Int {name} r={r} x {k}'))
                out.append((plus((1,P),(-1,F)),f'Int {name} r={r} notx {k}'))
            if empty:
                mult=Counter(canon(x) for x in line)
                FL=plus(*((c,Q[k]) for k,c in mult.items()))
                out.append((plus((1,P),(-1,FL)),f'Int {name} r={r} empty-line'))
            for free,typ,w,mult in faces:
                F=plus((-1,P),*((c,Q[k]) for k,c in mult.items()))
                out.append((F,f'Int {name} r={r} face {free} {typ} {w}'))
    seen=set(); result=[]
    for f,lab in out:
        sig=tuple(sorted((str(k),v) for k,v in f.items()))
        if f and sig not in seen:
            seen.add(sig);result.append((f,lab))
    return result

oldbuild=S.build
def make(q,mode):
    n=q+2
    plainmode=mode.removeprefix('simple-').removesuffix('-noempty')
    new=[] if plainmode=='base' else cuts(n,q,plainmode,empty=mode.startswith('simple-') and not mode.endswith('-noempty'))
    if mode.startswith('simple-'): new.append(({('2',1):-1},'line-simple'))
    def build(n,q,level):
        keys,blocks,lin=oldbuild(n,q,level)
        return keys,blocks,lin+new
    S.build=build
    P=S.Problem(n,q,'3pt');S.build=oldbuild
    return P,new

def main():
    q=int(sys.argv[1]); modes=sys.argv[2:] or ['base','plain','anchor','face']
    known={3:33,4:294,5:3459,6:50191,7:840346}
    base={3:32,4:278,5:3284,6:48113,7:840345}
    for mode in modes:
        t=time.time();P,new=make(q,mode)
        # Fixed-size feasibility test near known bound, plus precise cube lower.
        rr=P.solve('cube')
        out={'q':q,'mode':mode,'cuts':len(new),'cube_status':rr['status']}
        if 'value' in rr:
            out['cube_root']=round(rr['value']**(1/3),6)
            cc=P.certify(rr,'cube')
            out['cube_cert']=S.bound_from_cert(P,cc,'cube',math.ceil(rr['value']**(1/3)-1e-6))
        for N in sorted({base[q],known[q]-1}):
            rr=P.solve('farkas',N)
            record={'N':N,'status':rr['status']}
            if 'value' in rr:
                record['t']=round(rr['value'],9)
                co=P.certify(rr,'farkas',N)
                record['excluded']=S.farkas_excludes(P,co,N)[0]
                # exact exclusion of full interval if modest range
                if record['excluded']:
                    record['interval_excluded']=all(S.farkas_excludes(P,co,i)[0] for i in range(q**q,N+1))
            out.setdefault('fixed',[]).append(record)
        out['seconds']=round(time.time()-t,2)
        print(json.dumps(out),flush=True)
if __name__=='__main__':main()
