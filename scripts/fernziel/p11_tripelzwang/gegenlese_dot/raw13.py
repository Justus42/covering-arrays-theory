import os,sys,contextlib,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
with contextlib.redirect_stdout(io.StringIO()):
 from independent_cycles import check
from collections import Counter
p=13
for tau,_ in F.pgl2_classes(p,5):
 H=F.H_from_points(tau,p)
 sols,cnt=F.run(p,len(H),F.functionals(H,p))
 raw=Counter()
 for dim,S in sols:
    if dim==1:continue
    C=F.code_from(S,H,p)
    with contextlib.redirect_stdout(io.StringIO()) as out:check(C,p)
    vals=out.getvalue().split(); n=int(vals[4]); raw[n]+=1
 print(tau,'nonlinear candidates: cyclic triplets histogram',dict(sorted(raw.items())),flush=True)
