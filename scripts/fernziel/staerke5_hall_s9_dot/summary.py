from pathlib import Path
import sys,re,collections
p=Path(sys.argv[1]); A=collections.Counter();B=collections.Counter();H=collections.Counter();D=collections.Counter()
for i in range(0,193000,10000):
 f=p/'run1'/f'{i}.txt'; g=p/'run2'/f'{i}.txt';s=f.read_text();t=g.read_text();u=s.splitlines()[-1];v=t.splitlines()[-1];assert u.startswith('TOTAL ') and v.startswith('STAGE2 ');d=dict(re.findall(r'(\w+)=(\d+)',u));assert int(d['begin'])==i and int(d['end'])==min(i+10000,192972);A['tested7']+=int(d['end'])-i
 for k in ('caps8','plane8','tested8','fallback','pass'):A[k]+=int(d[k]);
 # count DH7 independently, cross-check HH8 list size
 D['DH7']+=sum(1 for l in s.splitlines() if l.startswith('DH7 '));rr=0
 for l in s.splitlines():
  if l.startswith('HH8 '):rr+=len(l.split('ext=')[1].strip(',').split(','));D['HH7withHH8']+=1
 assert rr==int(d['pass'])
 for n,c in re.findall(r'(\d+):(\d+),',u):H[int(n)]+=int(c)
 for k,c in re.findall(r'(\w+)=(\d+)',v):B[k]+=int(c)
 D['HH9']+=sum(1 for l in t.splitlines()if l.startswith('HH9 '));D['DH8rows']+=sum(1 for l in t.splitlines()if l.startswith('DH8 '))
assert A['tested7']==192972 and sum(H.values())==192972
assert B['old']==A['pass']+D['DH7']
print('STAGE1',dict(sorted(A.items())))
print('RANK7',sorted(H.items()))
print('REGISTERS',dict(sorted(D.items())))
print('STAGE2',dict(sorted(B.items())))
