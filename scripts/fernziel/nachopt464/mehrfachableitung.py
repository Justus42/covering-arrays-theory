#!/usr/bin/env python3
"""mehrfachableitung.py - smallest number of rows with fixed symbols in t-4 fixed columns of a
CA(N; t, k, 4) (multiple derivation to t = 4). Usage: mehrfachableitung.py array.txt t"""
import sys, itertools
from collections import Counter
f=sys.argv[1]; t=int(sys.argv[2]); j=t-4
A=[tuple(map(int,l.split())) for l in open(f) if l.strip()]; k=len(A[0])
best=None
for cols in itertools.combinations(range(k), j):
    c=Counter(tuple(r[x] for x in cols) for r in A)
    m=min(c.values()) if len(c)==4**j else 0
    if best is None or m<best[0]: best=(m,cols,min(c,key=c.get))
print(f, "N=%d k=%d t=%d fixed=%d min rows=%d cols=%s syms=%s" % (len(A),k,t,j,best[0],best[1],best[2]))
