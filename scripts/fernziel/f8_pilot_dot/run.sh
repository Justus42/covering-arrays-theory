#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$1
g++ -O3 -std=c++17 f8.cpp -o f8
python3 - "$repo" <<'PY' | ./f8
import gzip, json, pathlib, sys, hashlib
root=pathlib.Path(sys.argv[1])/'data/mds_q9'
rows=[x for x in json.loads((root/'classes.json').read_text()) if (x['n'],x['k'])==(6,2)]
assert len(rows)==96
count=0
for x in rows:
    emb=x['table_name'].split(':')[0] in ('desarg','hall','dualhall','hughes')
    count+=emb
    txt=gzip.decompress((root/x['file']).read_bytes())
    assert hashlib.sha256(txt).hexdigest()==x['sha256_words']
    assert len(txt.split())==81*6
    print(x['id'],int(emb))
    print(txt.decode(),end='')
assert count==27,count
PY
