
import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0,str(_Path(__file__).resolve().parent))
from exactcert import model
import sdp3_solve as S
import json
for q,B0,B1 in [(3,32,32),(4,285,286),(5,3372,3377),(6,49409,49431)]:
 for r,b in [(0,B0),(1,B1)]:
  P=model(q,r); ans=P.solve('farkas',b)
  print(json.dumps({'q':q,'r':r,'N':b,'t':ans.get('value'),'status':ans['status'],'excluded': 'value' in ans and S.farkas_excludes(P,P.certify(ans,'farkas',b),b)[0]}),flush=True)
