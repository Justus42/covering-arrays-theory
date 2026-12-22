import sys; sys.path.insert(0,'.')
from extract import blocks
import os
B = os.environ.get('CL_MDS_Q9', '../../../../../combinatorics-lean/mds-q9') + '/MdsQ9/Cert/K62/'
u = blocks(B+'U1.lean'); s = blocks(B+'U1s0.lean')
seg = int(sys.argv[1]) if len(sys.argv)>1 else 0
hdr = "import KDefs\nset_option maxRecDepth 100000\nset_option maxHeartbeats 0\nset_option Elab.async false\nset_option profiler true\nset_option profiler.threshold 100000\nnamespace M\n\n"
body = [u[k] for k in ['MR','PW','M','Ts','root']] + [u[f'X{i}'] for i in range(0,9)]
body += [s[f'cs{seg}'], s[f'g{seg}']]
txt = hdr + "\n".join(b.strip()+"\n" for b in body) + "\nend M\n"
open(f'Calib{seg}.lean','w').write(txt)
print(len(txt))
