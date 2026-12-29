#!/usr/bin/env python3
import glob,re,collections,pathlib,sys,ast
D=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'ref')

def files(g):return sorted(D.glob(g))
def statline(l):
 h={a:int(b)for a,b in re.findall(r'([a-zA-Z0-9_]+)=([0-9]+)',l.split(' integral_list')[0])}
 st={int(x[0]):list(map(int,x[1:])) for x in re.findall(r'(\d+):(\d+),(\d+),(\d+),(\d+),(\d+)',l.split(' exhausted')[0])}
 look={int(x[0]):list(map(int,x[1:])) for x in re.findall(r'(\d+):(\d+),(\d+),(\d+),(\d+),(\d+)',l.split(' full=')[0].split(' look')[-1] if ' look' in l else '')}
 loc=list(map(int,l.split(' local=')[1].split()[0].split(','))) if ' local=' in l else [0]*6
 return h,st,look,loc

def collect(g):
 T={}
 for f in files(g):
  for l in f.read_text().splitlines():
   if l.startswith('PREFIX_STATS'):
    id=l.split()[1];assert id not in T;T[id]=statline(l)
 return T

def agg(T):
 H=collections.Counter();S=collections.Counter();L=collections.Counter();loc=[0]*6
 for h,st,look,v in T.values():
  H.update(h)
  for k,x in st.items():
   for i,z in enumerate(x):S[k,i]+=z
  for k,x in look.items():
   for i,z in enumerate(x):L[k,i]+=z
  for i,z in enumerate(v):loc[i]+=z
 return H,S,L,loc

def raw(g):
 R={}
 for f in files(g):
  for l in f.read_text().splitlines():
   if l.startswith('RAW '):R[l.split()[1]]={a:int(b)for a,b in re.findall(r'(geometry|nonempty|as11|rest)=(\d+)',l)}
 return R
for label,g,r in [('baseline9','base9_*.txt','raw9_*.txt'),('match9','p9_*.txt','raw9_*.txt'),('structured9','struct_*.txt','rawstruct_*.txt'),('look2_9','look9_*.txt','raw9_*.txt'),('look3_8','look38_*.txt','raw38_*.txt')]:
 T=collect(g);R=raw(r);assert set(T)==set(R);assert all(h['exhausted']==1 and h['cap']==0 and h['found']==0 for h,_,_,_ in T.values());H,S,L,loc=agg(T);rh=collections.Counter();[rh.update(x)for x in R.values()]
 for k,(h,st,l,loc0) in T.items():
  assert h['full']<=R[k]['nonempty'];assert h['as11']<=R[k]['as11'];assert h['full']-h['as11']==loc0[0]+h['matchdead']+h['matchpass']-(loc0[5] if loc0 else 0)
  if label=='baseline9':assert h['full']==R[k]['nonempty'] and h['as11']==R[k]['as11']
 print(label,'jobs',len(T),'raw',dict(sorted(rh.items())),'full',H['full'],'AS11',H['as11'],'local',loc,'matchdead/pass',H['matchdead'],H['matchpass'],'acdead/pass',H['acdead'],H['acpass'])
 for b in sorted({b for b,i in S}):
  if S[b,0]:print(' ',b,[S[b,i] for i in range(5)],'look',[L[b,i]for i in range(5)])
# Confirm actual chosen normalized prefix masks for the complete planar-first sweeps.
a={}; shape={}
for l in (D/'audit.txt').read_text().splitlines():
 if l.startswith('PLANAR_INPUT '):
  v=l.split();key=int(v[1]),int(v[2]);a[key]=int(v[v.index("mask")+1]);shape[key]=(ast.literal_eval(l.split(" first ")[1].split(" second-direction")[0]),int(v[v.index("second-direction")+1]))
for m in (0,1,5,7,8):
 fs=files(f'plane{m}_*.txt');T=collect(f'plane{m}_*.txt');forbid=set();seen=set();bases=set()
 for f in fs:
  for l in f.read_text().splitlines():
   if l.startswith('PLANAR_BASE '):
    bases.add(int(re.search(r'mask=(\d+)',l).group(1)));assert [tuple(map(int,x.split(':')))for x in l.split()[6:]]==shape[m,0][0]
   if l.startswith('PLANAR_FORBID '):forbid.add(int(l.split()[1].split(':')[-1]))
   if l.startswith('PREFIX_JOB '):
    c=int(l.split()[1].split(':')[-1]);seen.add(c);assert [tuple(map(int,x.split(':')))for x in l.split()[5:]]==shape[m,0][0]+[(shape[m,0][1],c)]
 assert bases=={a[m,0]};mask=a[m,0];assert seen=={j for j in range(49)if mask>>j&1};assert forbid==set(range(49))-seen;assert len(T)==len(seen)
 H,S,L,loc=agg(T);assert H['exhausted']==len(T) and H['cap']==0 and H['found']==0
 print('planar',m,'rootmask',mask,'jobs',len(T),'full',H['full'],'found',H['found'])
 for b in sorted({b for b,i in S}):
  if S[b,0]:print(' ',b,[S[b,i] for i in range(5)],'look',[L[b,i]for i in range(5)])
