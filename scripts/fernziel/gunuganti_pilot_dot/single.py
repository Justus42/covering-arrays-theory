
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))
from pilot import make
import sys,json,time
from pathlib import Path
from fractions import Fraction
from sdp3_solve import bound_from_cert, farkas_excludes
def selected(q,r):
    P,_=make(q,'simple-anchor')
    labels=[lab for f,lab in P.lin]
    lab=f'Int g r={r} empty-line'
    assert lab in labels
    keep=[i for i,l in enumerate(labels) if not l.startswith('Int ') or l==lab]
    P.lin=[P.lin[i] for i in keep];P.lscale=[P.lscale[i] for i in keep]
    return P
def encode(x):
    if isinstance(x,Fraction): return str(x)
    if isinstance(x,dict): return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [encode(v) for v in x]
    return x
if __name__=='__main__':
    q=int(sys.argv[1])
    for r in range(1,6):
        P=selected(q,r)
        res=P.solve('cube')
        print(json.dumps({'q':q,'r':r,'root':round(res['value']**(1/3),6),'status':res['status']}),flush=True)
