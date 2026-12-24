
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))
from exactcert import model,save
import sdp3_solve as S
S.TOL.update(tol_gap_abs=1e-11,tol_gap_rel=1e-11,tol_feas=1e-11,max_iter=500)
for r,Ns in [(0,[49408,49400]),(1,[49430,49425,49420,49410])]:
 P=model(6,r)
 for N in Ns:
  res=P.solve('farkas',N)
  print('HIGH',r,N,res.get('value'),res['status'],flush=True)
  if 'value' in res and save(6,r,'farkas',N,res,P):break
