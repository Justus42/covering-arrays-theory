from pathlib import Path
import sys
# Merge the family subruns, compare duplicate decisions, and enforce all 99 IDs.
r={}
for fn in sys.argv[1:]:
 for l in Path(fn).read_text().splitlines():
  a=l.split()
  if not a or not a[0].isdigit():continue
  i=int(a[0]);assert a[-4:]==['cap','0','positive','0']
  if i in r:assert r[i]==l
  r[i]=l
assert set(r)==set(range(99)),sorted(set(range(99))-set(r))
# Verify all origins from the three mark orbits go to exactly these families.
fam=set()
for l in open('family-cert.txt'):
 i,a,g,j,k=map(int,l.split())
 if i in (0,1,2):fam.add(j)
assert fam==set(r)
for i,l in sorted(r.items()):print(l)
print('families',len(r),'nodes',sum(int(l.split()[6]) for l in r.values()),'CAP 0 positive 0')
