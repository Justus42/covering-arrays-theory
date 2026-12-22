import sys,contextlib,io
from itertools import combinations
sys.path.insert(0,"../../p11_tripelzwang/gegenlese_dot")
src=open('../../p11_tripelzwang/gegenlese_dot/independent_extension.py').read()
fam=src[src.index('def family'):src.index('C=code(); I=')]
p=11; exec(fam.replace("print('root'","0 and print('root'"))
for f in sys.argv[1:]:
    C=[tuple(map(int,l.split())) for l in open(f) if l.strip()]
    nets=set()
    for r in range(len(C)):
        for n in family(C,r): nets.add(n)
    nets=sorted(nets); sets=[sum(1<<i for i in n) for n in nets]
    cols=[[k for k,m in enumerate(sets) if m>>i&1] for i in range(len(C))]
    sol=[0]
    def part(m):
        if not m: sol[0]+=1; return
        i=(m&-m).bit_length()-1
        for k in cols[i]:
            if sets[k]&m==sets[k]: part(m^sets[k])
    part((1<<len(C))-1)
    print(f.split('/')[-1],'nets',len(nets),'partitions (= weitere Spalten bis Symbolumbenennung)',sol[0])
