#!/usr/bin/env python3
import glob,re,collections,math
# Reference outputs use exact stage counts, no elapsed times.
sets=[('77 PP',['planar.txt']),('P,N1',['near.txt']),('68 P,6',sorted(glob.glob('two[0-9].txt'))),('77 P,5',sorted(glob.glob('five[0-9].txt'))),('77 N1,N1',sorted(glob.glob('both[0-9].txt'))),('68 N1,N1',sorted(glob.glob('both68_[0-9].txt')))]
counts=collections.defaultdict(lambda:[0]*5);stage=collections.defaultdict(lambda:[0]*15)
for title,files in sets:
 for f in files:
  lines=open(f).read().splitlines();assert lines[-1]=='OUTERCAP 0',(f,lines[-1]);
  for ln in lines[:-1]:
   z=re.search(r'(?:JOB|TWO|BOTHNEAR) (\d+) H=(\d+),(\d+) orbit=(\d+).*?FULL (\d+) CAP (\d+) FOUND (\d+) Bstages (.*?) Ostages(.*)',ln);assert z,ln
   h1,h2=int(z[2]),int(z[3]);key=(title,'68'if int(z[1])in (2,3,4,6)else'77');num=int(z[5]);assert int(z[6])==int(z[7])==0
   os=z[9].split();ordinary0=0
   if os:
    assert len(os)==1 and os[0].startswith('0:'),ln
    ordinary0,lin,split,empty,ac=map(int,os[0][2:].split(','));assert lin==split==0 and empty==num
   else:assert num==0
   q=counts[key];q[0]+=1;q[1]+=num;q[2]+=num-ordinary0;q[3]+=ordinary0;q[4]+=int(z[4])*num
   row=list(map(int,z[8].split()));assert len(row)==15
   stage[key]=[a+b for a,b in zip(stage[key],row)]
assert sum(v[0] for v in counts.values())==5+172+224+1470+490+192,counts
assert {k:v[0] for k,v in counts.items()}=={('77 PP','77'):5,('P,N1','77'):140,('P,N1','68'):32,('68 P,6','68'):224,('77 P,5','77'):1470,('77 N1,N1','77'):490,('68 N1,N1','68'):192}
print('SUBCLASS jobs,full,initial_empty,AC_empty,weighted_full; Baer-stage visits')
for k,v in counts.items():print(k,*v,'stages',*stage[k])
for typ in ('68','77'):
 v=[sum(row[i]for k,row in counts.items()if k[1]==typ)for i in range(5)]
 print('TOTAL',typ,*v)
# Count all individual family input masks, independent normalizations already checked in count.cpp.
hist=collections.Counter();tot=collections.Counter()
for row in open('count.txt'):
 r=row.split();co,h=int(r[0]),int(r[1]);orbit,flat,raw=int(r[5]),int(r[7]),int(r[9]);hist[(co,h,orbit,flat,raw)]+=1;tot[co,h]+=1
for (co,h,o,f,r),n in sorted(hist.items()):print('FAMILY',co,h,'marks',n,'orbits',o,'flat',f,'raw',r);assert n==math.comb(8,h)
print('PAIR-RAW before cross triples','68',77912*82540836*49**2*48,'77',2726011**2*49**2*48)
# Prefix counts: both 4-subcaps already nonplanar is last type, independent verification in prefix.cpp.
bs=[];nn=[]
for row in open('prefix.txt'):
 r=row.split();b=int(r[r.index('captypes')-1]);n=int(r[-1]);assert sum(map(int,r[-4:]))==b;bs.append(b);nn.append(n)
print('PREFIX8 sum',sum(bs),'min/max',min(bs),max(bs),'both nonplanar sum',sum(nn),'min/max',min(nn),max(nn))
print('PREFIX10 lower bound (AC at levels <=9 vacuous)',sum(bs)*21*13,'PREFIX11 raw lower bound',sum(bs)*21*13*4)
print('SAMPLE',sum(int(re.search(r'completed=(\d+)',r).group(1))for r in open('sample.txt')), 'AC passes',sum(int(re.search(r'AC_pass=(\d+)',r).group(1))for r in open('sample.txt')))
