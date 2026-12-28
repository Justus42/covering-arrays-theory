# Standalone by running with circles.py included; no dependence on repository code.
import itertools,sys,collections,os
# Explicit loading from script dir (PYTHONSAFEPATH safe)
import importlib.util,pathlib
spec=importlib.util.spec_from_file_location('circles',pathlib.Path(__file__).with_name('circles.py'));c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
assert c.p==7
p=7;q=49;C=c.make();M=255
def rot(x,k):return ((x<<k)|(x>>(8-k)))&M
def phase_solutions(ids):
 cc=[dict(C[i]) for i in ids];U=sorted(set().union(*cc));idx={x:i for i,x in enumerate(U)}
 covers=[]; cells=[0]*(8*len(U));groups=[]
 for j,r in enumerate(cc):
  groups.append(255<<(j*8))
  for t in range(8):
   v=sum(1<<(8*idx[x]+(t+s)%8) for x,s in r.items());k=len(covers);covers.append(v)
   while v:
    b=v&-v;v-=b;cells[b.bit_length()-1]|=1<<k
 conflict=[]
 for v in covers:
  x=0
  while v:
   b=v&-v;v-=b;x|=cells[b.bit_length()-1]
  conflict.append(x)
 def recurse(todo,allowed,chosen):
  if not todo:
   if all(chosen&g for g in groups):yield tuple((chosen>>(8*j))&255 for j in range(len(cc)))
   return
  if any(not (g&(chosen|allowed)) for g in groups):return
  best=None; n=999;v=todo
  while v:
   b=v&-v;v-=b;z=cells[b.bit_length()-1]&allowed;count=z.bit_count()
   if not count:return
   if count<n:best=z;n=count
   if n==1:break
  while best:
   b=best&-best;best-=b;k=b.bit_length()-1
   yield from recurse(todo^covers[k],allowed&~conflict[k],chosen|b)
 return recurse((1<<len(cells))-1,(1<<len(covers))-1,0)
def norm_point(v):
 for x in v:
  if x:
   assert x<p;return tuple(y*pow(x,-1,p)%p for y in v)
 assert False
def flat(v):return (v[0]%p,v[0]//p,v[1]%p,v[1]//p)
def subspace(v,w):return frozenset(norm_point(tuple((a*x+b*y)%p for x,y in zip(v,w))) for a,b in [(1,t) for t in range(p)]+[(0,1)])
def make_spread(ids,ph):
 U=set().union(*[dict(C[i]) for i in ids]);ret=[m for m in range(50) if m not in U];L=[]
 for m in ret:
  v=c.vec(m);L.append((v,c.scale(p,v)))
 for i,S in zip(ids,ph):
  for t in range(8):
   if S>>t&1:
    r=C[i];v,w= [c.scale(c.power(c.g,(t+s)%8),c.vec(m)) for m,s in r[:2]]
    # ensure all chosen points are on the intended transversal line, independent direct check
    pts=subspace(flat(v),flat(w));assert pts==frozenset(norm_point(flat(c.scale(c.power(c.g,(t+s)%8),c.vec(m)))) for m,s in r)
    L.append((v,w))
 assert len(L)==50
 sets=[subspace(flat(v),flat(w)) for v,w in L];assert len(set.union(*map(set,sets)))==400
 X,Y=c.vec(ret[0]),c.vec(ret[1]);den=c.det(X,Y)
 def transform(v):return c.div(c.det(v,Y),den),c.div(c.det(X,v),den)
 out=[]
 for v,w in L[2:]:
  v,w=map(transform,(v,w)); a,b,e,f=flat(v)[:2]+flat(w)[:2];u,z,t,h=flat(v)[2:]+flat(w)[2:];di=pow((a*f-b*e)%p,-1,p)
  A=tuple(x%p for x in (di*(f*u-b*t),di*(f*z-b*h),di*(a*t-e*u),di*(a*h-e*z)))
  out.append(A)
 def det(A):return (A[0]*A[3]-A[1]*A[2])%p
 assert len(out)==48 and all(det(A) for A in out)
 assert all(det(tuple(x-y for x,y in zip(A,B))) for A,B in itertools.combinations(out,2))
 return ' '.join(''.join(map(str,A)) for A in sorted(out))
if __name__=='__main__':
 rows=sorted({tuple(sorted(map(int,l.split()[1:]))) for l in open('sup'+os.environ.get('DELTA','28')+'.txt')}); seen=set();counts=collections.Counter();fs=[]; hist=collections.Counter()
 for row in rows:
  solutions=list(phase_solutions(row));counts[len(solutions)]+=1; hist[len(set().union(*[dict(C[i]) for i in row])),len(row),bool(solutions)]+=1
  # common scalar rotation acts globally, so normalize by minimum tuple over 8 shifts
  for ph in sorted(set(min(tuple(rot(a,k) for a in x) for k in range(8)) for x in solutions)):
   s=make_spread(row,ph);fs.append((row,ph,s));seen.add(s)
 print('histogram',sorted(hist.items()));print('supports',len(rows),'phase-count histogram',sorted(counts.items()),'scalar-quotient models',len(fs),'distinct normalized graphs',len(seen))
 print('mixed graph count',len(seen));
 if os.environ.get('DELTA','28')=='28':
  with open('phase-positive.txt','w') as f:
   for row in sorted(set(row for row,ph,ss in fs)):f.write(' '.join(map(str,row))+'\n')

 kinds=collections.Counter();
 for row,ph,ss in fs:
  U=set().union(*[dict(C[i]) for i in row]); typ=tuple(sorted(collections.Counter(sum(x in dict(C[j]) for j in row) for x in U).items())); masks=tuple(sorted(collections.Counter(a.bit_count() for a in ph).items())); kinds[len(U),len(row),typ,masks,all(a in (85,170) for a in ph)]+=1
 print('phase-pattern histogram',sorted(kinds.items()))

 # one full disjoint regulus plus a smallest mixed core of size 20
 extra=set()
 for row,ph,ss in (fs if os.environ.get('DELTA','28')=='28' else []):
  U=set().union(*[dict(C[i]) for i in row]);
  if len(U)!=20:continue
  for i,r in enumerate(C):
   if not set(dict(r))&U:extra.add(make_spread(row+(i,),ph+(255,)))
 print('mixed+full graphs',len(extra)); seen |= extra

 # all triples of disjoint reguli modulo normalizing first two to two distinct norm circles; also 0,1,2 switches
 norms={k:next(i for i,r in enumerate(C) if set(dict(r))=={m for m in range(1,49) if c.power(m,8)==k}) for k in range(1,7)}
 # zero switches generates regular, one and two known by theorem; generate all 2 and 3 to crosscheck
 ds=set();
 for k in range(2,7):
  R1,R2=norms[1],norms[k]; U=set(dict(C[R1]))|set(dict(C[R2]));ds.add(make_spread((R1,R2),(255,255)))
  for i,r in enumerate(C):
   if not (set(dict(r))&U):ds.add(make_spread((R1,R2,i),(255,255,255)))
 print('disjoint double and triple graphs',len(ds)); seen |= ds
 with open('newspreads.txt','w') as f:
  for i,s in enumerate(sorted(seen)):f.write(f'new{i+1} {s}\n')
 print('control: all reconstructed spreads cover 400 points with pairwise invertible graph differences')
 # counterprobe: use all circle phases from two intersecting circles -> overlap; wrong offsets fail point set test
 row=fs[0][0];ph=list(fs[0][1]);ph[0]^=1
 try:make_spread(row,ph)
 except AssertionError:print('counterprobe phase-bit flip rejected')
 else:raise AssertionError('mutation accepted')
