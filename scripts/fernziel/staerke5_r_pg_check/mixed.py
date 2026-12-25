import sys
q=int(sys.argv[1]); F=range(q); X=[x for x in range(1,q) if x!=1]
inv=lambda x: pow(x,q-2,q)
arcs=[]
for A in range(1,q):
  for B in F: arcs.append(('a',tuple(((x-1)*(A*x+B))%q for x in X)))
for C in range(1,q):
  for D in F: arcs.append(('b',tuple(((x-1)*(D*x+C)*inv(x))%q for x in X)))
n=len(arcs)
ok=[[i!=j and all(u!=v for u,v in zip(arcs[i][1],arcs[j][1])) for j in range(n)] for i in range(n)]
mixed=0; found=[]
def ext(cl,cand):
  global mixed
  if len(cl)==q:
    t={arcs[i][0] for i in cl}
    if len(t)==2: mixed+=1; found.append(cl[:])
    return
  for k,v in enumerate(cand):
    ext(cl+[v],[w for w in cand[k+1:] if ok[v][w]])
ext([],list(range(n)))
print(f"q={q}: gemischte {q}-Bueschel durch (1,0): {mixed}")
for cl in found[:4]: print(sorted((arcs[i][0],) for i in cl))
