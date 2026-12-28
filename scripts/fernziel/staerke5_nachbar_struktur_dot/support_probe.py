import itertools,pathlib,importlib.util
spec=importlib.util.spec_from_file_location('circles',pathlib.Path(__file__).with_name('circles.py'));c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
C=[set(dict(r)) for r in c.make()]
assert len(C)==350 and all(len(r)==8 for r in C)
# independent enumeration of minimal Bruen chains using pair intersections and no triple.
found=set()
for j in range(1,len(C)):
 if C[0]&C[j]!={0,49}:continue
 pool=[i for i in range(1,len(C)) if i!=j and len(C[i]&C[0])==len(C[i]&C[j])==2 and not C[i]&C[0]&C[j]]
 for I in itertools.combinations(pool,3):
  ids=(0,j)+I;ss=[C[i] for i in ids]
  if all(len(a&b)==2 for a,b in itertools.combinations(ss,2)) and all(not a&b&d for a,b,d in itertools.combinations(ss,3)):
   assert len(set.union(*ss))==20;found.add(tuple(sorted(ids)))
expected={tuple(sorted(map(int,l.split()[1:]))) for l in open('sup28.txt') if int(l.split()[0])==20}
assert found==expected
print('independent minimal-chain enumeration:',len(found),'equals support search')
# independent triple uniqueness of Baer circles (each triple occurs once).
triples=[tuple(sorted(t)) for s in C for t in itertools.combinations(s,3)]
assert len(triples)==len(set(triples))==19600
print('350 Baer circles: all 19600 triples appear once')
