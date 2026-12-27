#!/usr/bin/env python3
"""Check catalogue metadata in independent source against exact crosswalk."""
import json,re
from pathlib import Path
d={a['id']:a for a in map(json.loads,Path('metadata.jsonl').read_text().splitlines())}
s=Path('source/49_Data').read_text()
rec={int(a):(int(b),int(c)) for a,b,c in re.findall(r'Spread Nr\. (\d+)\s+Order Aut\s+(\d+)\s+Order kernel (\d+)',s)}
assert len(rec)==973
pairs=[l.split() for l in Path('demp-crosswalk.txt').read_text().splitlines()]
assert len(pairs)==973
for key,r,ker in pairs:
    group,kernel=rec[int(key)]
    assert group==6*d[r]['group'],(key,r,group,d[r]['group'])
    assert kernel==int(ker)
print('Independent source metadata: all 973 group orders (factor 6) and kernels agree')
