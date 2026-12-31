#!/usr/bin/env python3
"""Independent elementary F_(p²) checks, no spread catalogue."""
from itertools import combinations
def work(p):
 N=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
 q=p*p
 def add(a,b):return ((a%p+b%p)%p)+p*((a//p+b//p)%p)
 def neg(a):return (-a%p)+p*((-(a//p))%p)
 def sub(a,b):return add(a,neg(b))
 def mul(a,b):return ((a%p*(b%p)+N*(a//p)*(b//p))%p)+p*((a//p*(b%p)+a%p*(b//p))%p)
 # avoid integer-division ambiguity; verify field norm directly.
 def bar(a):return a%p+p*((-(a//p))%p)
 def norm(a):return mul(a,bar(a))
 sq={i*i%p for i in range(1,p)}
 assert all(norm(a) in range(p) for a in range(q))
 circles={(s,v):frozenset(x for x in range(q) if norm(sub(x,s))==v)for s in range(q)for v in range(1,p)}
 assert all(len(C)==p+1 for C in circles.values())
 pair=circles[0,1]|circles[0,2]
 cand=[(s,v)for (s,v),C in circles.items() if not C&pair and s]
 print('nonconcentric disjoint third',p,len(cand),cand[:1])
 if cand:
  sv=cand[0];print('circle points',sorted(circles[0,1]),sorted(circles[0,2]),sorted(circles[sv]))
  # Literal F_p line sets in K²; replace by the opposite regulus, i.e.
  # y=s*x+c*bar(x), norm(c)=v; verify pairwise disjointness by points.
  def graph(s,c,anti):
   return {(x,add(mul(s,x),mul(c,bar(x)if anti else x)))for x in range(1,q)}
  flipped=[(0,1),(0,2),sv];missing=set().union(*(circles[k]for k in flipped))
  lines=[{(0,y)for y in range(1,q)}]+[graph(0,c,False)for c in range(q)if c not in missing]
  for s,v in flipped:lines += [graph(s,c,True)for c in range(1,q)if norm(c)==v]
  assert len(lines)==q+1
  assert sum(map(len,lines))==len(set().union(*lines))==q*q-1
  print('literal spread',len(lines),'components,',q*q-1,'nonzero vectors')
 # Third carrier simultaneous intersections via pure conjugation diag b1,b2.
 for U in ([{1},{1,2},{1,p-1}] if p==5 else [{1},{1,3},{1,2},{1,6},{1,2,3},{1,2,4},{1,2,5},{1,2,6}]):
  best=0
  for b1 in range(1,q):
   if norm(b1)!=N:continue
   for b2 in range(1,q):
    if norm(b2)!=N:continue
    a=[c for c in range(1,q)if mul(c,b1)==mul(b2,bar(c))]
    b=[c for c in range(1,q)if mul(c,bar(b1))==mul(b2,bar(c))]
    assert len(a)==len(b)==p-1
    assert {norm(x)for x in a} in (sq,set(range(1,p))-sq)
    assert {norm(x)for x in a}.isdisjoint({norm(x)for x in b})
    best=max(best,2+sum(norm(c)not in U for c in a)+sum(norm(c)in U for c in b))
  k=len(U & sq);l=len(U)-k
  # all possible max from 2 axes and opposite square classes
  expect=2+2*((p-1)//2+abs(k-l))
  assert best==expect
  print('simultaneous Baer',p,sorted(U),best,'bound',max(p+3,best))
 # Paley graph relaxation: assign same carrier at both endpoints according
 # to whether difference is a square in F_q. Every star has equal sizes.
 squares={mul(x,x)for x in range(1,q)}
 assert len(squares)==(q-1)//2
 good=[{b for b in range(q) if b!=a and sub(b,a)in squares}for a in range(q)]
 assert all(len(x)==(q-1)//2 for x in good)
 hist={}
 for a,b in combinations(range(q),2):
  C=sum((j in good[a])==(b in good[a]) and (j in good[b])==(a in good[b])for j in range(q)if j not in (a,b))
  hist[C]=hist.get(C,0)+1
 print('Paley aligned common-neighbour counts',p,sorted(hist.items()))
 # Numerical thresholds in the block and mixed-family arguments.
 if p==7:
  possible=[b for b in range(20,49)if b*(25-b)<=49-b and b<=24]
  assert possible==[24]
  assert 24>(p+2)+(2*p-2)
  print('large-block residual',possible,'W0-bound',p+2+2*p-2)
  # For matched K carrier of size>=32 and b=16..19, AB price fails.
  assert all(33-b>2*p-2 for b in range(16,20))
  # s=32,33, one balanced star reciprocal to all low stars.
  for s in (32,33):
   budget=16*s-s*(s-1)//2
   assert budget<49-s
   excess=[t*(24-t)+t*(t-1)//2-budget-14*t for t in range(s-24,(s+2)//2+1)]
   assert min(excess)>0
   print('mixed family s',s,'budget',budget,'min excess above 14t',min(excess))
  # no Dickson, s=31, balanced b with <=1 bad incoming low edge.
  s=31;budget=16*s-s*(s-1)//2;g=budget//(49-s);assert g==1
  excess=[w*(24-t)+w*(w-1)//2-budget-12*w for t in range(s-24,(s+2)//2+1) for w in range(t-g,t+1)]
  assert min(excess)>0
  print('no Dickson s31 excess above 12w',min(excess))
for p in (5,7):work(p)
