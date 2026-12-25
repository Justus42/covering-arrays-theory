import itertools, random, numpy as np
from fractions import Fraction as Fr
def run(q, seed):
    n=q+2; pts=list(itertools.product(range(q),repeat=n)); N=len(pts); idx={p:i for i,p in enumerate(pts)}
    dist=lambda a,b: sum(x!=y for x,y in zip(a,b))
    D=np.array([[dist(a,b) for b in pts] for a in pts]); A=(D==1).astype(int); A2=(D==2).astype(int)
    B=q**q
    M0=(q*q-q+2)*np.eye(N)+2*A+2*A2-q*(q+1)/B*np.ones((N,N))
    ev=np.linalg.eigvalsh(M0)
    rnd=random.Random(seed); order=pts[:]; rnd.shuffle(order)
    K=[]
    for p in order:
        if all(dist(p,k)>=3 for k in K): K.append(p)
    S=K[:]
    for p in order:
        if p not in S and all(dist(p,s)>=2 for s in S) and rnd.random()<0.7: S.append(p)
    k=np.zeros(N); s=np.zeros(N)
    for p in K: k[idx[p]]=1
    for p in S: s[idx[p]]=1
    gKK=k@M0@k; gSS=s@M0@s; gKS=k@M0@s
    d=len(S)-B; U=B-len(K)
    cov=(A@s)*(1-s); L=sum(1 for i in range(N) if s[i]==0 and cov[i]==0)+sum((c-1)*(c-2)/2 for i,c in enumerate(cov) if s[i]==0 and c>=1)
    P2=(s@A2@s)/2; PKR=k@A2@(s-k)
    f1=len(K)/B*(q*(q+1)*U-2*(q-1)*B)
    f2=2*L+(q*q-q)*d-q*(q+1)*d*d/B
    f3=2*PKR-2*(q-1)*len(K)-q*(q+1)/B*len(K)*d
    print(f"q={q} seed={seed}: min eig M0={ev.min():.2e}, |K|={len(K)}, |S|={len(S)}, L={L:.1f}, 2P2-ident={2*P2-((q-1)*B+(q*q+q-1)*d+L):.2e}, "
          f"gKK-f1={gKK-f1:.1e}, gSS-f2={gSS-f2:.1e}, gKS-f3={gKS-f3:.1e}, CS ok={gKS**2<=gKK*gSS+1e-6}")
for q,seed in [(2,1),(2,2),(3,1),(3,2),(3,3)]: run(q,seed)
