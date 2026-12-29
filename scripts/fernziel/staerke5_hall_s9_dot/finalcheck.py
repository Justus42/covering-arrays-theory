"""Independent rank of every final HH9 cut that stage3 removes at D=32."""
from audit import *
import sys
for line in open(sys.argv[1]):
 if not line.startswith('HH9CHECK '):continue
 _,i,a,b,g,h,*rest=line.split();A=dict(enumerate([(0,0),(0,0)]+list(zip(map(int,a),map(int,b)))+[tuple(map(int,g)),tuple(map(int,h))]))
 P=points(A);r=rank(evalmat(P,32));assert r>=524
 print('FINALCHECK',i,a,b,g,h,'points',len(P),'D',32,'rank',r,'threshold',524,flush=True)
