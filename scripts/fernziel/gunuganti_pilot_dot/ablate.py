
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))
from pilot import make
import json,sys,time
q=int(sys.argv[1])
for mode in ['simple-anchor-noempty','simple-face-noempty','simple-anchor','simple-face','simple-extended']:
    P,new=make(q,mode)
    for name in ['g','pair','g-line','pair-line','difference','all'] if mode=='simple-extended' else ['all']:
        if name!='all':
            P0,_=make(q,mode)
            keep=[i for i,(f,lab) in enumerate(P0.lin) if not lab.startswith('Int ') or lab.split()[1]==name]
            P0.lin=[P0.lin[i] for i in keep];P0.lscale=[P0.lscale[i] for i in keep]
        else:P0=P
        rr=P0.solve('cube')
        print(json.dumps({'q':q,'mode':mode,'name':name,'root':round(rr['value']**(1/3),6),'status':rr['status']}),flush=True)
