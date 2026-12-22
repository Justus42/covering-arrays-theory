import sys,contextlib,io
sys_path_fix=1
import sys; sys.path.insert(0,"../../p11_tripelzwang/gegenlese_dot")
from itertools import combinations
with contextlib.redirect_stdout(io.StringIO()):
    from independent_cycles import check
src=open('independent_extension.py').read()
fam=src[src.index('def family'):src.index('C=code(); I=')]
p=11; exec(fam)
for f in sys.argv[1:]:
    C=[tuple(map(int,l.split())) for l in open(f) if l.strip()]
    check(C,p)
    print(f,'nets through word 0:',len(family(C,0)))
