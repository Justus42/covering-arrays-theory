#!/usr/bin/env python3
"""Lossless extraction, not a reconstruction. Each catalogue line: ID then 48 four-digit row matrices."""
import ast, re, json, hashlib, sys
from pathlib import Path
src=Path('source')
def read_catalogue():
    records=[]
    for block in (src/'data49').read_text().strip().split('\n\n'):
        d=dict((a.strip(),b.strip()) for a,b in (line.split('>',1) for line in block.splitlines() if '>' in line))
        assert set(d)=={'N','R','F','G','K','B','P','S','RC','FC'}, d.keys()
        s=d['S'].replace('|',' ').split()
        assert len(s)==50 and len(set(s))==50 and s.count('7777')==s.count('0000')==1
        m=sorted(x for x in s if x not in ('7777','0000'))
        assert all(re.fullmatch('[0-6]{4}',x) for x in m)
        assert len(d['P'].replace('|',' ').split())==50
        records.append(dict(id=d['N'],matrices=m,regulus=list(map(int,d['R'].split())),fingerprint=list(map(int,d['F'].split())),group=int(d['G']),rank7=int(d['K']),orbits=d['B'],rc=d['RC'],fc=d['FC']))
    assert len(records)==1347 and len({d['id'] for d in records})==1347
    assert {int(re.sub('[ab]$','',d['id'])) for d in records}==set(range(1,974))
    return records
def read_demp():
    a=ast.literal_eval((src/'49_spreadsetsZ_7').read_text().split(':=',1)[1].strip().rstrip(';'))
    assert len(a)==973
    out=[]
    for i,rec in enumerate(a,1):
        m=sorted(''.join(map(str,row[0]+row[1])) for row in rec)
        assert len(m)==48 and len(set(m))==48
        out.append((str(i),m))
    return out
def main():
    a=read_catalogue(); b=read_demp()
    def write(path,rows):
        Path(path).write_text(''.join(k+' '+' '.join(m)+'\n' for k,m in rows))
    write('catalogue49.txt',[(r['id'],r['matrices']) for r in a])
    write('demp973.txt',b)
    Path('metadata.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in a))
    Path('source_invariants.txt').write_text(''.join(r['id']+' '+' '.join(map(str,r['regulus']+r['fingerprint']))+'\n' for r in a))
    print('Original Royle:',len(a),'Dempwolff:',len(b))
    for name in ['data49','INDEX','49_spreadsetsZ_7']:
        print(name,hashlib.sha256((src/name).read_bytes()).hexdigest())
    # source polar mates: explicitly transpose, no classification borrowed here
    d={r['id']:r for r in a}
    mates=0
    for name in d:
        if name.endswith('a'):
            m=sorted(x[0]+x[2]+x[1]+x[3] for x in d[name]['matrices'])
            assert m==d[name[:-1]+'b']['matrices']
            mates+=1
    print('Exact transposed pairs:',mates,'singletons:',len(a)-2*mates)
    print('Distinct source RC, FC:',len({r['rc'] for r in a}),len({r['fc'] for r in a}))
    print('Distinct source (G,K,R,F):',len({(r['group'],r['rank7'],tuple(r['regulus']),tuple(r['fingerprint'])) for r in a}))
    print('Trivial projective stabilizers (source):',sum(r['group']==1 for r in a))
if __name__=='__main__':main()
