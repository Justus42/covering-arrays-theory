import re,glob
from collections import Counter
src=open('opus-output.txt').read()
sums=Counter();h=Counter();tries=Counter();dead=Counter();sz=Counter();single=Counter()
print('class depth3 depth4 depth5 depth6 depth7 pairs pointwise singleton AC matching edges')
for f in sorted(glob.glob('work/*.fastlog'),key=lambda f:int(f.split('/')[-1].split('.')[0])):
 cls=f.split('/')[-1].split('.')[0]
 lines=open(f).read().splitlines();hist={}
 for l in lines:
  if l[0].isdigit():
   a,b,c,d=map(int,l.split()[:4]);hist[a]=b;h[a]+=b;tries[a]+=c;dead[a]+=d
 q=re.search(r'^Klasse '+cls+r': depths (.*?) sols=(\d+) nodes=(\d+) status=done',src,re.M);assert q and q[2]=='0'
 assert hist=={int(a):int(b) for a,b in re.findall(r'(\d+):(\d+)',q[1])}
 assert lines[-1]==f'sols=0 nodes={q[3]} maxdepth=7 status=done'
 result={a:int(b) for a,b in re.findall(r'(\w+)=(\d+)',open(f.replace('.fastlog','.couplelog')).readline())}
 assert result['records']==hist[7] and result['edges']==0
 assert result['pair4']==result['singleton']+result['AC']+result['matching']+result['empty']
 result['pairs']=hist[7]*(hist[7]-1)//2;sums.update(result)
 print(cls,*[hist[i] for i in range(3,8)],*[result[k] for k in ('pairs','pair4','singleton','AC','matching','edges')])
 for line in open(f.replace('.fastlog','.fastrec')):
  a=iter(line.split());ds=[]
  for j in range(24):
   v=int(next(a))
   if v<0:ds.append(sum(int(next(a),16).bit_count() for _ in range(10)))
  assert len(ds)==17
  sz.update(ds);single[ds.count(1)]+=1
print('TOTAL',dict(sorted(sums.items())))
print('hist',sorted(h.items()),'tries',sorted(tries.items()),'dead',sorted(dead.items()))
print('domain sizes',sorted(sz.items()))
print('singleton counts per prefix',sorted(single.items()))
