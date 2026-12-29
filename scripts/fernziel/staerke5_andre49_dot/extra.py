from audit import *
print('Optimistic degree frontier (no extra tangent deletion charged):')
for K in (2,3):
 for h in range(3):
  n=50-8*K-h;r=48-n;t=8*K+h
  vals=[]
  for b in range(1,r+1):
   bud=b*(r-b+2);k=next(k for k in range(50)if choose(k)>bud)
   for e in range(1,27):
    d=2*e
    if d*(d+1)//2+d*k<b*n:vals.append((e,b,k))
  e,b,k=max(vals)
  print(K,h,'t_max',e,'additional points at least',t-e,'b,k',b,k)
C=(1,3);H=(15,20)
B=[m for m in range(1,Q)if norm[m] in C and m not in H]
P=[pts(m,M[m][m],True)for m in B]
full=Counter(z for S in P for z in S)
for b in (3,7,8,14):
 part=Counter(z for S in P[:b]for z in S)
 U={z for z,c in part.items()if c==1}
 loss=sum(full[z]==2 for z in U)
 assert loss==b*(len(B)-b)
 print('deletion probe',b,'U',len(U),'crossings omitted',loss,'budget',b*(len(B)-b+2))
