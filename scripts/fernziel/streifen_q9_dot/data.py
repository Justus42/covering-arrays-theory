import gzip, json, pathlib, sys, hashlib
root=pathlib.Path(sys.argv[1])/'data/mds_q9'
rows=[x for x in json.loads((root/'classes.json').read_text()) if (x['n'],x['k'])==(6,2)]
assert len(rows)==96
for x in rows:
    emb=x['table_name'].split(':')[0] in ('desarg','hall','dualhall','hughes')
    txt=gzip.decompress((root/x['file']).read_bytes())
    assert hashlib.sha256(txt).hexdigest()==x['sha256_words']
    assert len(txt.split())==81*6
    print(x['id'],int(emb))
    print(txt.decode(),end='')
