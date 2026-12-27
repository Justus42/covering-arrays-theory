from collections import Counter,defaultdict
from pathlib import Path
marks={int(x[0]):int(x[1]) for x in map(lambda l:l.split(),open('allmarks7.txt'))}
families=defaultdict(set)
for l in open('normalize-cert.txt'):
 i,a,g,r=map(int,l.split());families[marks[i]].add(r)
counts=[];allsets=set()
for mask,fn,n in [(0,'regular-allmarks7.out',1),(1,'hall-allmarks7.out',260),(11,'nearfield-allmarks7.out',445)]:
 rows=[l.split() for l in open(fn) if l.split()[0].isdigit()]
 assert len(rows)==n and all(a[-4:]==['cap','0','positive','0'] for a in rows)
 ids={int(a[0]) for a in rows};assert ids==families[mask]
 assert allsets.isdisjoint(ids);allsets|=ids
 counts.append((mask,len(ids),sum(int(a[4]) for a in rows)))
rows=[l.split() for l in open('exceptional-allmarks7.out') if l.split()[0].isdigit()]
assert len(rows)==342 and all(a[-4:]==['cap','0','positive','0'] for a in rows)
assert {int(a[0]) for a in rows}=={int(l.split()[3]) for l in open('exceptionalwork/normalize-cert.txt')}
counts.append(('exceptional',342,sum(int(a[4]) for a in rows)))
print('single-neighbor cases',counts)
print('total',sum(a[1] for a in counts),'nodes',sum(a[2] for a in counts),'CAP 0 positive 0')
print('candidate plane types not excluded',1347-4)
