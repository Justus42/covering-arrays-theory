#!/usr/bin/env python3
"""Usage: python3 export.py ROYLE_ID > plane.txt ; pass datei:plane.txt to Opus."""
from pathlib import Path
import sys
if len(sys.argv)!=2: raise SystemExit('usage: export.py ROYLE_ID')
data=Path(__file__).resolve().with_name('catalogue49.txt')
for line in data.read_text().splitlines():
    name,*mats=line.split()
    if name==sys.argv[1]:
        print('0 0 1 0 0 0 0 1')
        print('1 0 0 0 0 1 0 0')
        for a,b,c,d in mats:print(f'1 0 {a} {b} 0 1 {c} {d}')
        break
else:raise SystemExit('unknown Royle ID')
