import sys,os,ast,re
from kernel import *
base=sys.argv[1]
# Parse exact surviving cap configurations. Every one must have seven coplanar Baer points.
for h in range(3):
 print('rank results',open(os.path.join(base,'h%d.txt'%h)).read().splitlines()[-1])
checked={1:0,2:0}; hidden={1:0,2:0}; survivors=[]
for fn in ['h1kernel.txt']+[x for x in sorted(os.listdir(base)) if x.startswith('part.') and x.endswith('.out')]:
 data=open(os.path.join(base,fn)).read().splitlines();print(data[-1])
 hfile=1 if fn=='h1kernel.txt' else 2
 summary=data[-1];checked[hfile]+=int(re.search(r'tested (\d+)',summary).group(1));hist=ast.literal_eval(summary.split('hist ',1)[1].split(' max ',1)[0]);hidden[hfile]+=sum(v for k,v in hist)
 assert int(re.search(r'surv (\d+)',summary).group(1))==sum(l.startswith('REST2') for l in data)
 for l in data:
  if not l.startswith('REST2'):continue
  w=l.split();h,i,mask=map(int,w[1:4]);assert h==2 and mask==255
  ts=[t for t in range(8) if mask>>t&1];vals=[(0,0),(0,0)]+list(zip(map(int,w[4]),map(int,w[5])))
  # Direct F7 rank in projective 3-space; seven points in plane.
  from itertools import combinations
  def rp(mat):
   a=np.array(mat,dtype=np.int64)%7;r=0
   for j in range(a.shape[1]):
    z=np.flatnonzero(a[r:,j]);
    if len(z)==0:continue
    k=r+z[0];a[[r,k]]=a[[k,r]];a[r]=(a[r]*pow(int(a[r,j]),-1,7))%7
    for k in range(r+1,len(a)):a[k]=(a[k]-a[k,j]*a[r])%7
    r+=1
   return r
  P=[((-t)%7,1,*v) if t!=7 else (1,0,*v) for t,v in zip(ts,vals)]
  assert all(rp([P[j] for j in I])==3 for I in combinations(range(8),3)) and rp(P)==4
  eligible=[j for j in range(8) if rp([P[k] for k in range(8) if k!=j])==3]
  assert eligible, ('not almost planar',l)
  survivors.append(i)
  print('planar seven-block rest',i,'omissions',eligible)
  # 7*(40-1)>13*20; leading form multiplicity 6 >2.
  assert 7*39>13*20 and 6>2
assert checked=={1:8,2:419} and hidden=={1:8*42,2:419*861}, (checked,hidden)
assert survivors==[21044],survivors
print('all hidden label choices',checked,hidden)
print('all residual seven-blocks excluded by Section 8')
