#!/usr/bin/env python3
"""Independent exact binomial and two-class coverage, including all R values."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import Plane
from collections import Counter

def stats(P,fs):
 p=P.p;n=0;mb=-1;mz=-1;big=arc=0;bad=[];hist=Counter()
 for tag,f in fs:
  K=P.graph(f);Z,b,R,M,mk,rho,_=P.info(K)
  if M>=p-1:continue
  n+=1;mb=max(mb,b);mz=max(mz,Z.bit_count());big+=b>=3;arc+=b>=3 and max(rho.values(),default=0)==0
  if 4*R>p:bad.append((tag,b,Z.bit_count(),R));hist[R]+=1
 return n,mb,mz,big,arc,bad
for p in (11,13,17,19):
 P=Plane(p)
 fs=(((k,j,c),[(pow(x,k,p)+c*pow(x,j,p))%p for x in range(p)]) for k in range(3,p) for j in range(2,k) for c in range(p) if c or j==2)
 n,b,z,big,arc,bad=stats(P,fs)
 print(f'binomial p={p}: n={n}, max b={b}, max Z={z}, b>=3={big}, arcs among them={arc}, R>p/4={bad}')
for p in (13,17,19,23,29,31):
 P=Plane(p);Q={x*x%p for x in range(1,p)}
 fs=(((m,c),[(pow(x,m,p)*(1 if x in Q else c))%p for x in range(p)]) for m in range(1,p-1) for c in range(p))
 n,b,z,big,arc,bad=stats(P,fs)
 print(f'two-class p={p}: n={n}, max b={b}, max Z={z}, b>=3={big}, arcs among them={arc}, R>p/4={bad}')
