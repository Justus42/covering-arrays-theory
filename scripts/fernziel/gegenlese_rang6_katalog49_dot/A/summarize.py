import re,sys
from collections import Counter
found=Counter()
seen=set()
for path in sys.argv[1:]:
    rows=open(path).read().splitlines()
    assert rows[-1]=='Register gesamt 1470, G geprüft 245'
    for l in rows:
        m=re.match(r'(Kurzzeugnis|G-Fixpunkt) Knoten \d+, gestrichen \d+ G (\d+) (\d+) (\d+) q=([0-9a-f]+) P=\d+ E=\d+ (faellt|bleibt) ',l)
        if not m:continue
        mode,r,k,i,q,res=m.groups()
        assert res=='faellt'
        assert (r,k,i) not in seen
        seen.add((r,k,i))
        found[r,k,mode]+=1
assert len(seen)==1470
for r,k,n in [('5','3',1),('6','3',1464),('6','5',5)]:
    assert all((r,k,str(i)) in seen for i in range(1,n+1))
    print('Rang',r,'Anker',k,'Raeume',n,'Kurzzeugnis',found[r,k,'Kurzzeugnis'],'G-Fixpunkt',found[r,k,'G-Fixpunkt'])
print('Alle 1470 geprueft, alle fallen mit G allein.')
