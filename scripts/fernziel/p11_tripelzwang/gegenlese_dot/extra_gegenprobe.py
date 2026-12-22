import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import familie as F
import gegenprobe as G
for p,n in [(13,5),(11,7)]:
    for tau,_ in F.pgl2_classes(p,n):
        ok,got=G.compare(F.H_from_points(tau,p),p,3,f'p={p} ({n},3) tau={tau}')
        assert ok
