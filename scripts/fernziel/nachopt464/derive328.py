#!/usr/bin/env python3
"""Derive CA(N/v; t-1, k-1, v) from CA(N; t, k, v): keep rows whose column c has the rarest
symbol (ties: smallest symbol), drop that column. Usage: derive328.py in out [col]"""
import sys
from collections import Counter
rows=[l.split() for l in open(sys.argv[1]) if l.strip()]
c=int(sys.argv[3]) if len(sys.argv)>3 else 0
cnt=Counter(r[c] for r in rows)
sym=min(sorted(cnt), key=lambda s:(cnt[s],int(s)))
out=[r[:c]+r[c+1:] for r in rows if r[c]==sym]
open(sys.argv[2],'w').write(''.join(' '.join(r)+'\n' for r in out))
print("counts",dict(cnt),"symbol",sym,"rows",len(out),file=sys.stderr)
