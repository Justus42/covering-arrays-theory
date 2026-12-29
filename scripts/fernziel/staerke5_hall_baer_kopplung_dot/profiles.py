from math import comb
from functools import lru_cache

def extend_split(r,m,full,H,f):
 # remove one largest plane, regardless of type; its intersection with outside is empty
 # choose either type for that plane if present; remaining planes meet it in 0,1,2 points
 for mode in (0,1):
  arr=[]
  for k,a,b in full:
   if k==m:
    if (a,b)[mode]==0:break
    if mode==0:a-=1
    else:b-=1
   arr.extend([(k,0)]*a+[(k,1)]*b)
  else:
   if sum(comb(max(0,k-2),3) for k,s in arr)>comb(r-m,3):continue
   # group counts and solve split of inside vertices, weighted hole constraints in i=2 class
   from collections import Counter
   ct=sorted(Counter(arr).items(),reverse=True)
   dst=(comb(m,2)*(r-m),m*comb(r-m,2),comb(r-m,3))
   budget=2*(r-m)*(r-1+m//2)
   # count inside-outside planes and enforce exactly all 2inside triples; bound weighted holes
   @lru_cache(None)
   def go(n,d0,d1,d2,bud):
    if min(d0,d1,d2,bud)<0:return False
    if n==len(ct):return d0==d1==d2==0
    (k,nonfree),count=ct[n]
    valid=[i for i in range(3) if k-i<=r-m]
    if not valid:return False
    for a0 in range(count+1):
     for a1 in range(count-a0+1):
      a2=count-a0-a1
      if any(a and i not in valid for i,a in enumerate((a0,a1,a2))):continue
      v0=a2*(k-2);v1=a1*comb(k-1,2)+2*a2*comb(k-2,2);v2=a0*comb(k,3)+a1*comb(k-1,3)+a2*comb(k-2,3)
      vbud=a2*(k-2)*H[k]*nonfree
      if go(n+1,d0-v0,d1-v1,d2-v2,bud-vbud):return True
    return False
   if go(0,*dst,budget):return True
 return False

def calc(p,h,m):
 r=p-1+h;t=p+1+h;f=(4+h if p==9 else 2+h);lim=2*t-1-(1-h%2);H={k:max(0,k*(p-k+1)-lim) for k in range(3,m+1)}
 # max plane m given, outsider family budget
 ks=range(3,min(m,r-m+2)+1)
 hmin=min((H[k] for k in ks if H[k]<=2*k),default=1000000)
 if comb(m,2)>f and (comb(m,2)-f)*hmin>2*(r-1)+2*(m//2): return 0,'outsider'
 # General union bound for each size threshold k: max number of planes size >= k from union inequality. Also exact incidence/triples.
 # any l block sizes sum <= r+2*C(l,2). For l where l*k exceeds RHS, counts < l.
 limcount={k:min([l-1 for l in range(2,r+1) if l*k>r+2*comb(l,2)] or [comb(r,3)//comb(k,3)]) for k in range(4,m+1)}
 # free and nonfree counts high sizes then solve n3
 T=comb(r,3);B=2*r*(r-1);D=r;E=2*r*((r-1)//2)
 examples=[];total=0
 def go(k,fs,ds,bs,es,ts,inc,high_count,met,arr):
  nonlocal total
  if k==3:
   if not met and m!=3:return
   if ts<0:return
   for a in range(min(fs,ts)+1):
    b=ts-a
    if b and H[3]>6:continue
    if b*max(0,H[3]-3)>ds or b*2*H[3]>bs or b*H[3]>es:continue
    if inc+3*ts<r*(r-1): continue
    if m==3 and ts==0:continue
    full=arr+[(3,a,b)]
    if not extend_split(r,m,full,H,f):continue
    total+=1
    if len(examples)<2:examples.append(full)
   return
  C=comb(k,3)
  for a in range(min(fs,ts//C,limcount[k]-high_count)+1):
   bmax=min(ts//C-a,limcount[k]-high_count-a)
   if H[k]>2*k:bmax=0
   for resource,cost in [(ds,max(0,H[k]-k)),(bs,(k-1)*H[k]),(es,H[k])]:
    if cost:bmax=min(bmax,resource//cost)
   for b in range(bmax+1):
    if k==m and a+b==0:continue
    go(k-1,fs-a,ds-b*max(0,H[k]-k),bs-b*(k-1)*H[k],es-b*H[k],ts-C*(a+b),inc+k*(a+b),high_count+a+b,met or (k==m and a+b>0),arr+[(k,a,b)])
 go(m,f,D,B,E,T,0,0,False,[])
 return total,examples
for p in (7,9,11,13):
 for h in range(3):
  r=p-1+h
  results=[(m,calc(p,h,m)) for m in range(3,r)]
  print(p,h,'survive',[(m,v) for m,v in results if v[0]],'dead',[(m,v[1] if isinstance(v[1],str) else 'profile') for m,v in results if not v[0]])
