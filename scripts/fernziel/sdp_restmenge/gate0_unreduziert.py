import sys,time; sys.path.insert(0,'.')
import numpy as np
from geom import Geo, ZEUGEN
from model import Model
import solve as S
t=time.time()
geo=Geo(5,"FC"); npg,G=geo.stabilizer(); P=geo.perms(G)
mod=Model(geo,P); print("ng",mod.ng,"nT",mod.nT,"pairs",len(mod.pkey), f"{time.time()-t:.1f}s")
rows,h=mod.linear(); c=mod.objective()
r=S.solve([],rows,h,c,solver="clarabel"); print("LP clarabel",r["value"],r["status"],abs(r["value"]-175/11))
m3=mod.m3(); m4=mod.m4()
x,graw,hit=mod.witness_point(ZEUGEN[(5,"FC")])
print("witness obj", 1-c@x, "lin viol", max(0,(max(( (vals*x[idx]).sum()-hh for (idx,vals),hh in zip(rows,h))))))
for nm,mt in [("M3",m3),("M4",m4)]:
    M=Model.evaluate(mt,x); ev=np.linalg.eigvalsh(M); print(nm,"sym witness min eig",ev[0], "sym?",np.abs(M-M.T).max())
blocks=[S.block_from_labels(m3,mod.nv),S.block_from_labels(m4,mod.nv)]
t=time.time(); r=S.solve(blocks,rows,h,c,solver="scs",eps=1e-7,verbose=False); print("SDP scs",r["value"],r["dual_value"],r["status"],r["min_rel_eig"],r["lin_viol"],f"{r['time']:.1f}s")
