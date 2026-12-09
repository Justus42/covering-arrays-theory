from pathlib import Path
from itertools import product
from math import comb
from stern_bau import parse,fmt,add,scale

P=Path(__file__).parent
for q in (4,5,7,8,9):
    k=(q-1)//2;J=comb(q+2,2)
    rhs=q*q*(q-1)+(q*q-2)*k
    assert J*k*k<rhs
    # Also verify all admissible k, rather than relying solely on endpoint convexity.
    assert all(J*i*i<q*q*(q-1)+(q*q-2)*i for i in range(k+1))
    print('PURE arithmetic',q,'J',J,'kmax',k,'lhs',J*k*k,'rhs',rhs)

def periods(q,W):
    W=set(W);z=min(W)
    return [add(w,scale(-1,z,q),q) for w in W if all(add(x,add(w,scale(-1,z,q),q),q) in W for x in W)]

count=0;threshold=0
for filename in ('stern_bau_rohausgabe.txt','stern_bau_nachsuche_rohausgabe.txt'):
    q=name=m=cols=None;label='';
    for line in (P/filename).read_text().splitlines():
        a=line.split()
        if line.startswith('CASE '):q=int(a[1]);name=a[2];cols=parse(' '.join(a[6:]))
        elif line.startswith('RESULT '):q=int(a[1]);name=a[2];m=int(a[6]);label='fixed'
        elif line.startswith('LOCAL RESULT '):q=int(a[2]);m=int(a[4]);name='FC';label='local'
        elif line.startswith('  Lambda '):cols=parse(' '.join(a[1:]))
        elif line.startswith('  W '):
            W=parse(' '.join(a[1:]));assert len(W)==len(set(W))
            assert len(cols)==q+2
            per=periods(q,W);count+=1
            if len(per)!=1: print("NONTRIVIAL PERIOD",q,name,m,"periods",fmt(per))
            if m!=-1:
                for c in cols:assert len(set(W)&{scale(t,c,q) for t in range(q)})==m
            print('PERIOD',q,name,'m',m,label,'W',len(W),'periods',len(per))
            if len(W)-q*q<3*q:
                threshold+=1
                print('THRESHOLD',q,name,'m',m,label,'delta',len(W)-q*q)
                print('  Lambda',fmt(cols));print('  W',fmt(W))
print('checked',count,'solutions; threshold occurrences',threshold,'; ALL CHECKS PASSED')
