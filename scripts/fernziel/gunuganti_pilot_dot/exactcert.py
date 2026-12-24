"""Generate and independently verify rational dual certificates, no solver in verify()."""
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))

from pathlib import Path
from fractions import Fraction as F
import sys,json,math
from sdp3_core import orbit_sizes
from pilot import make
from single import selected,encode
from sdp3_solve import farkas_excludes
def model(q,r):
    return make(q,'simple-base')[0] if r==0 else selected(q,r)
def verify(q,r,raw,mode,top):
    P=model(q,r); N=top
    m=P.m; c=[F(0)]*m
    if mode=='cube':
        for k,v in P.objs['cube'].items():c[P.idx[k]]=F(v)
    D=F(0); sc=F(raw['icsc']); assert sc>0
    def subtract(form,w):
        nonlocal D
        for k,v in form.items():
            if k==():D-=w*v
            else:c[P.idx[k]]-=w*v
    seen=set()
    for i,lam in raw['lam']:
        assert 0<=i<len(P.lin) and i not in seen; seen.add(i)
        lam=F(lam); assert lam>=0
        # lam already contains inverse objective scaling
        subtract(P.lin[i][0],lam)
    assert len(raw['SL'])==len(P.blocks)
    for (_,forms),SL in zip(P.blocks,raw['SL']):
        L=[[F(x) for x in row] for row in SL]
        n=len(forms); assert len(L)==n and all(len(row)==n for row in L)
        for i in range(n):
            for j in range(n):
                w=sum(x*y for x,y in zip(L[i],L[j]))*sc
                subtract(forms[i][j],w)
    mu=[F(0)]*3
    assert raw['eqn']==([] if mode=='cube' else ['lin','sq','cube'])
    for i,(nm,coef) in enumerate(zip(raw['eqn'],raw['mu'])):
        mu[i]=F(coef)
        subtract(P.objs[nm],mu[i])
    i1=P.idx[('1',)]; M=q**(q+2)
    sizes=orbit_sizes(q+2,q)
    pen=sum(-c[i]*min(F(math.comb(N,int(k[0])),sizes[k]),F(N,M))
            for i,k in enumerate(P.keys) if i!=i1 and c[i]<0)
    # exact interval, safe uniform penalty at Nmax. Cube is polynomial -N^3.
    margins=[D+mu[0]*i+mu[1]*i*i+mu[2]*i**3+c[i1]*F(i,M)-pen-(i**3 if mode=='cube' else 0)
             for i in range(q**q,N+1)]
    assert margins and min(margins)>0,(q,r,mode,top,float(min(margins)))
    return min(margins)
def save(q,r,mode,top,res,P):
    cert=P.certify(res,mode,top if mode=='farkas' else None)
    raw=encode(cert['raw'])
    path=Path(f'cert-q{q}-r{r}-{mode}-{top}.json')
    try:
        mg=verify(q,r,raw,mode,top)
    except AssertionError as E:
        print('CERT FAIL',str(E),flush=True);return False
    path.write_text(json.dumps({'q':q,'r':r,'mode':mode,'top':top,'raw':raw},separators=(',',':')))
    print('CERT OK',q,r,mode,top,'bound',top+1,'margin',float(mg),flush=True)
    return True
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='verify':
        for p in sorted(Path('.').glob('cert-*.json')):
            j=json.loads(p.read_text());verify(j['q'],j['r'],j['raw'],j['mode'],j['top'])
            print('OK',p.name,'bound',j['top']+1)
    else:
        for q in map(int,sys.argv[1:]):
            for r in (0,1):
                P=model(q,r); rr=P.solve('cube'); root=rr['value']**(1/3)
                start=math.ceil(root-1e-6)-1
                print('START',q,r,root,start,flush=True)
                # Farkas at the immediate lower integer and next integer; exact
                # Farkas margins, not solver status, determine exclusion.
                for N in [start,start+1,start-1,start-2]:
                    ans=P.solve('farkas',N)
                    print('FARKAS',q,r,N,ans.get('value'),ans['status'],flush=True)
                    if 'value' in ans and farkas_excludes(P,P.certify(ans,'farkas',N),N)[0]:
                        if save(q,r,'farkas',N,ans,P):break
                else:
                    for N in range(start,start-100,-1):
                        if save(q,r,'cube',N,rr,P):break
