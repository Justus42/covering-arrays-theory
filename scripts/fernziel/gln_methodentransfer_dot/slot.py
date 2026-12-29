from core import *
from duals import *
from collections import Counter,defaultdict
from itertools import product

def make(t,d,c,p1,p2,L):
    # Work in the entire coefficient space, including omitted free axes.
    L=tuple(sum(((z>>(d*i))&((1<<d)-1))<<(5*i) for i in range(3)) for z in L)
    d=5; w=3*d
    U=null(L,w); us=span(U)
    M={P:tuple(n for n in range(1<<d) if tensor(P,n,d) in us) for P in PTS}
    S=basis(tensor(P,tensor(P,n,d),w) for P in PTS for n in M[P])
    I=basis(tensor(q,tensor(p,n,d),w) for p,q in FR2 for n in set(M[p])&set(M[q]))
    SI=basis((*S,*I))
    # base references; changes in any visible path are in the corresponding pure point slot.
    Y=[]
    for P,a,col in ((p1,1,0),(p2,2,c)):
        Q=next(q for q in PTS if cross(P,q)==a)
        rights=[next(tensor(P,n,d)^tensor(Q,EPS[j],d) for n in range(1<<d) if tensor(P,n,d)^tensor(Q,EPS[j],d) in us) if j!=col else 0 for j in range(3)]
        if col==0:
            y,z=rights[1:]; x=y^z; p,q=0,P
        elif col==1:
            x,z=rights[0],rights[2]; y=x^z; p,q=P,0
        else:
            x,y=rights[:2]; p,q=P,P
        assert x in us and y in us
        Y.append((p,q,x,y))
    paths=lambda p,q,x,y: (tensor(p,x,w),tensor(q,y,w),tensor(p^q,x^y,w))
    ys=[paths(*y) for y in Y]
    # psi= cross diagonal correction q⊗(x+y), see OST
    psi=[tensor(q,x^y,w) for p,q,x,y in Y]
    # With nonzero labels, correct pure path equations, then test cross quotient.
    valid=[]; invalid=[]; Ax=[]
    for p,q,l,N in keys(0,c):
        opts=[(tensor(p,n,d)^tensor(N,1,d),tensor(q,n,d)^tensor(N,2,d)) for n in range(1<<d) if tensor(p,n,d)^tensor(N,1,d) in us and tensor(q,n,d)^tensor(N,2,d) in us]
        if not opts:continue
        x,y=opts[0]
        g=tuple(z^reduce(xor,(ys[j][i] for j in range(2) if l>>j&1),0) for i,z in enumerate(paths(p,q,x,y)))
        e=tensor(q,x^y,w)^reduce(xor,(psi[j] for j in range(2) if l>>j&1),0)
        if any(rem(z,S) for z in g):invalid.append((p,q,l));continue
        valid.append((p,q,l,g,e,x,y))
        # all choices give same class modulo S + I
        assert all(rem(tensor(q,x1^y1^x^y,w),SI)==0 for x1,y1 in opts)
    capacity=sum(min(2,sum(1 for pp,qq,*_ in valid if (pp,qq)==(p,q))) for p,q in FR2)
    return L,U,M,S,I,SI,Y,valid,invalid,capacity
PTS=tuple(range(1,8)); FR2=[(p,q) for p in PTS for q in PTS if p!=q]
def incoming():
    for line in open('h5-input.txt'):
        if not line.startswith('MODEL '):continue
        k,c,p,r,d,l,delta,s,DN,cap,bU,*L=map(int,line.split()[1:])
        yield ('new',k,d,c,p,r,tuple(L),l,delta,s,DN,cap,bU)
    for line in open('pointbudget.txt'):
        if not line.startswith('KEEP'):continue
        a=line.split();t,d,c,p,r=map(int,a[1:6]);L=tuple(map(int,a[6:a.index('S')]))
        # no extra fields needed
        yield ('old',t-1,d,c,p,r,L,-1,-1,-1,-1,-1,-1)
    import ast
    c=None
    for line in open('h5injective.txt'):
        if line.startswith(('0 hist','1 hist')):c=int(line[0]);continue
        if not line.startswith('('):continue
        d,p,r,L,S,cap,dn=ast.literal_eval(line)
        yield ('zero',0,d,c,p,r,L,-1,-1,-1,sum(dn),cap,S)
def main():
    H=Counter();wit={}
    for z in incoming():
        src,k,d,c,p,r,L,l,de,s,DN,cap,b=z
        LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
        B=len(S); assert b==-1 or b==B
        cap0=K+len(bad) # may overcount same frame
        H[src,k,'total']+=1
        H[src,k,'lost keys',len(bad)]+=1
        if K<5: H[src,k,'capacity']+=1;continue
        if rank((*SI,*(a[4] for a in V)))!=3*len(U):
            H[src,k,'cross span']+=1;wit.setdefault((src,k,'cross span'),z);continue
        H[src,k,'pass']+=1
        # key quotient: actual selected keys must span E_U/(S_U+I).
        H[src,k,'pass shape',B,K,3*len(U)-len(SI),len(I),s]+=1
        print('PASS',z,'cap',K,'rankI',len(I),'rankSI',len(SI),flush=True)
    for z,n in sorted(H.items()):print(z,n)
    print('witnesses',wit)
if __name__=='__main__':main()
