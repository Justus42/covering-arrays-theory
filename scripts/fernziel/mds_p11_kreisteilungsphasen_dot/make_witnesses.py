# Offline generator only; checker needs only the supplied exact integers.
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ
from math import gcd
from functools import reduce
import json
ls=open('matrices.txt').read().splitlines();i=0;out=[]
while i<len(ls):
 z,ix,t,n,k=ls[i].split();n=int(n);k=int(k)
 cols=ls[i+1:i+1+n];i+=1+n
 order=list(range(k))+list(range(k+1,n))+[k]
 cs=[cols[j] for j in order]
 mat=[[int(c[j]) for c in cs] for j in range(330)]
 D=DomainMatrix.from_list(mat,ZZ)
 R,den,piv=D.rref_den(method='FF')
 assert n-1 not in piv
 r=R.to_list();coef=[0]*n;coef[k]=int(den)
 for a,j in enumerate(piv):coef[order[j]]=-int(r[a][-1])
 g=reduce(gcd,coef);coef=[a//g for a in coef]
 assert coef[k]!=0 and all(sum(coef[i]*int(c[j]) for i,c in enumerate(cols))==0 for j in range(330))
 out.append([int(ix),int(t),n,k,coef])
 print(ix,t,len(piv),len([x for x in coef if x]),flush=True)
json.dump(out,open('witnesses.json','w'),separators=(',',':'))
