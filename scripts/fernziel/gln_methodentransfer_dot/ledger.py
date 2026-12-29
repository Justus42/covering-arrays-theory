from core import *
from collections import Counter,defaultdict
def subs(B):
 # list subspaces by frozenset of coordinate masks
 R={frozenset({0})};todo=list(R);n=len(B)
 for S in todo:
  for x in range(1,1<<n):
   if x not in S:
    T=frozenset(S|{x^y for y in S})
    if T not in R:R.add(T);todo.append(T)
 return sorted(R,key=lambda s:(len(s),tuple(sorted(s))))
def coeff(S,H):
 return [reduce(xor,(h for i,h in enumerate(H)if v>>i&1),0)for v in basis(S)]
def ledger(m,R,F,terms,H,details=False):
 h=len(H);d=3*h
 rows=[sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H]
 zker=null(rows,m);ker2=zker+tuple(x<<m for x in zker)
 PR=basis(prodv(p,q,projright(x,H,m),projright(y,H,m),d)for p,q,x,y in terms)
 S=basis(tensor(ell,w,2*m)for ell,B in F.items()for w in inter(B,ker2,2*m))
 tauK=basis(tau(1<<a,x,m)for a in range(3)for x in zker)
 b=rank((*S,*tauK))-len(S)
 eta=len(R)-len(PR)-len(S);p=eta-b
 V=basis(path(p,q,projright(x,H,m),projright(y,H,m),d)for p,q,x,y in terms)
 Dc=[rank((v>>(3*d*c))&((1<<(3*d))-1)for v in V)for c in range(3)]
 theta=sum(Dc)-len(V)
 Bc=[len(inter(V,tuple(1<<(3*d*c+i)for i in range(3*d)),9*d))for c in range(3)]
 key=(len(PR)-5*d,b,p,theta,tuple(Dc),tuple(Bc))
 if details:return key,S,tauK,zker,V
 return key
if __name__=='__main__':
 m,terms=load('pappus79.json')
 R=full_check(m,terms);F=left_fibres(R,m);H=aligned(m,terms)
 print('H',len(H),'total spaces',len(subs(H)))
 hist=defaultdict(Counter)
 examples={}
 for S in subs(H):
  HH=coeff(S,H);h=len(HH)
  if not h:continue
  k=ledger(m,R,F,terms,HH)
  hist[h][k]+=1;examples.setdefault((h,k),basis(S))
 for h,C in sorted(hist.items()):
  print('h',h)
  for k,n in sorted(C.items()):print(k,n,'basis',examples[h,k])
