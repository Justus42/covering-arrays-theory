from kernel import *
import sys,os
base=sys.argv[1] if len(sys.argv)>1 else "."
for h in range(3):
 c=0
 for line in open(os.path.join(base,'sample%d.txt'%h)):
  w=line.split();hh,i,mask=map(int,w[1:4]);assert hh==h
  rk=int(w[4].split('=')[1]);cols=int(w[5].split('=')[1]);pts,out=ptsdata(mask,w[6:8]);mat=evcon(pts,2*(p+1+h)+5)
  assert mat.shape[1]==cols and rank(mat)==rk, (h,i,rk)
  c+=1
 print('independent SIMD sample checks',h,c)

# Explicit planar positive controls: the rank filter must not claim exclusion in these two settings.
for h in (0,1):
 mask=(1<<(6+h))-1;ts=list(range(6+h));aa=[((t*t-t)%7,0) for t in ts];rows=[''.join(str(a[c]) for a in aa[2:]) for c in range(2)];pts,out=ptsdata(mask,rows);mat=evcon(pts,2*(p+1+h)+5);e=mat.shape[1]-rank(mat);assert 21-e<=2*(6+h);print('planar control',h,rows,e,21-e,2*(6+h))
