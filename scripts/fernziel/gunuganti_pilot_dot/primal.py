"""Try rational feasible points at fixed N (no inference from failed rounding)."""
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))

from exactcert import model
from fractions import Fraction as F
import numpy as np
from scipy.linalg import qr
import sympy as sy
import json,sys
def ldl(A):
    A=[list(row) for row in A]; n=len(A)
    for k in range(n):
        d=A[k][k]
        if d<0:return False
        if d==0:
            if any(A[k][j] for j in range(k+1,n)):return False
        else:
            for i in range(k+1,n):
                for j in range(i,n):
                    A[i][j]-=A[k][i]*A[k][j]/d;A[j][i]=A[i][j]
    return True
def valid(P,y,N):
    from sdp3_core import evalform
    for nm in ['lin','sq','cube']:
        if evalform(P.objs[nm],y)!=N**(['lin','sq','cube'].index(nm)+1):return 'eq'+nm
    for f,lab in P.lin:
        if evalform(f,y)<0:return 'lin'+lab
    for lab,forms in P.blocks:
        if not ldl([[evalform(f,y) for f in row] for row in forms]):return 'psd'+lab
    return True
def attempt(q,r,N):
    P=model(q,r); ans=P.solve('farkas',N); z=ans['z']
    y0=z*np.array([float(s) for s in P.s])
    def form(f):
        return [F(f.get(k,0)) for k in P.keys]+[-F(f.get((),0))]
    E=[]
    for i,nm in enumerate(['lin','sq','cube']):
        E.append(form({**P.objs[nm],():-N**(i+1)}))
    from collections import Counter
    from math import comb
    from sdp3_core import key_from_counts
    n=q+2
    for d in range(1,n+1):
        c=Counter()
        for x in range(n-d+1):
            for y in range(d+1):
                for zz in range(d-y+1):
                    w=d-y-zz
                    cnt=(n-d-x,x,y,zz,w)
                    c[key_from_counts(n,cnt)]+=comb(n-d,x)*(q-1)**x*comb(d,y)*comb(d-y,zz)*(q-2)**w
        assert sum(c.values())==q**n
        c[('2',d)]-=N; E.append(form(c))
    for (f,l),sc in zip(P.lin,P.lscale):
        row,c=P.form_vec(f,sc)
        if abs(row@z+c)<1e-7:E.append(form(f))
    print('linear eq',len(E),'rank R',sy.Matrix(E).rref()[1],flush=True)
    for (lab,forms),sc in zip(P.blocks,P.bscale):
        d=len(forms);A=np.array([[float(sc[i]*sc[j])*sum(float(v)*(1. if k==() else y0[P.idx[k]]) for k,v in f.items()) for j,f in enumerate(row)] for i,row in enumerate(forms)])
        eig,U=np.linalg.eigh((A+A.T)/2)
        H=U[:,eig<1e-7]
        if H.shape[1]==0:continue
        H*=np.array([float(s) for s in sc])[:,None]
        piv=qr(H.T,pivoting=True)[2][:H.shape[1]]
        W=H@np.linalg.inv(H[piv,:])
        V=[[F(float(x)).limit_denominator(10000) for x in row] for row in W]
        if np.max(abs(np.array(V,float)-W))>1e-8:
            print('not rational kernel',lab);continue
        before=len(E)
        for t in range(H.shape[1]):
            for i in range(d):
                f={}
                for j in range(d):
                    for k,v in forms[i][j].items():f[k]=f.get(k,0)+V[j][t]*v
                E.append(form(f))
        if P.m in sy.Matrix(E).rref()[1]:
            print('drop incompatible kernel',lab,flush=True);del E[before:]
    E=list(set(tuple(x) for x in E if any(x)))
    print('equations',len(E),flush=True)
    for denom in (10**12,10**15,10**18):
        for retry in range(10):
            M=sy.Matrix(E); R,pivs=M.rref()
            if P.m in pivs:print('inconsistent');return
            free=set(range(P.m))-set(pivs)
            y=[F(float(v)).limit_denominator(denom) for v in y0]
            for j,i in enumerate(pivs):
                y[i]=F(R[j,-1])-sum(F(R[j,a])*y[a] for a in free)
            Y=dict(zip(P.keys,y))
            from sdp3_core import evalform
            bad=[tuple(form(f)) for f,lab in P.lin if evalform(f,Y)<0]
            if not bad:break
            E.extend(z for z in bad if z not in E)
        ok=valid(P,Y,N)
        print('check',q,r,N,'denom',denom,ok,flush=True)
        if ok is True:
            new=model(q,1)
            from sdp3_core import evalform
            cut=next(f for f,l in new.lin if l=='Int g r=1 empty-line')
            mv=evalform(cut,Y)
            print('new cut',float(mv),flush=True)
            data={'q':q,'r':r,'N':N,'y':[str(t) for t in y]}
            Path(f'primal-q{q}-r{r}-N{N}.json').write_text(json.dumps(data))
            break
from pathlib import Path
if __name__=='__main__':
    if sys.argv[1]=='verify':
        from sdp3_core import evalform
        for p in sorted(Path('.').glob('primal-*.json')):
            j=json.loads(p.read_text());P=model(j['q'],j['r']);Y=dict(zip(P.keys,map(F,j['y'])))
            assert valid(P,Y,j['N']) is True
            new=model(j['q'],1); cut=next(f for f,l in new.lin if l=='Int g r=1 empty-line')
            if j['r']==0:
                assert evalform(cut,Y)<0
                print('PRIMAL OK',p.name,'violates new cut')
            else:
                assert evalform(cut,Y)>=0
                print('PRIMAL OK',p.name,'satisfies new cut')
    else:attempt(*map(int,sys.argv[1:]))
