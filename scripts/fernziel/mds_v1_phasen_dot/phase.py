from fractions import Fraction as Q
import json
from collections import Counter
p=11
weights=[Q(x) for t,l,x in json.load(open('primal-certificate.json')) if t=='T']
def e(n,d):return Q(p*n-d,(p-1)*d)
rows={}
for line in open('marked.out'):
 v=line.split()
 if v[0]=='W':
  w=tuple(map(int,v[1:12]));d,*nums=map(int,v[12:]);A=(1+(p-1)*e(nums[0],d))/p;B=sum(x*e(n,d) for x,n in zip(weights,nums[1:4]));rows[w]=(A,B,{})
 else:
  t,d,*nums=map(int,v[1:]);rows[w][2][t]=sum(x*e(n,d) for x,n in zip(weights,nums))/p
c=Counter(); worst={}; viol=[]
def check(key,value,w,*args):
 c[key]+=1
 if key not in worst or value<worst[key][0]:worst[key]=(value,w,args)
 if value<0:viol.append((key,value,w,args))
for w,(A,B,L) in rows.items():
 assert sum(L[t] for t in w)==B
 for d in (p-1,-1):
  F=(A+d*B)/(p*p)
  for i,t in enumerate(w):
   X=1/(Q(p*p))+d*L[t]/p
   check('F-out',X-F,w,i,d)
   check('F-out-complement',(1-A)/p-(X-F),w,i,d)
   for j,s in enumerate(w):
    Y=1/Q(p*p)+d*L[s]/p
    M=1/Q(p)+(d*L[t] if i==j else 0)
    check('out-out',M-X-Y+F,w,i,j,d)
    check('out-out-complement',1-2/Q(p)+A/p-(M-X-Y+F),w,i,j,d)
print('Rows',len(rows),'tests',sum(c.values()),'violations',len(viol),Counter(k for k,*_ in viol))
for k,v in worst.items():print(k,*v)
