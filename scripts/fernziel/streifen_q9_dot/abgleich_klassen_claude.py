import sys, json
sys.path.insert(0, '../../../data/mds_q9')
import check_mds_q9 as C
cls=[x for x in json.load(open('../../../data/mds_q9/classes.json')) if x['n']==7 and x['k']==3]
print({x['id']:x['invariant'] for x in cls})
for i in range(3):
    W=sorted(tuple(map(int,l.split())) for l in open(f'zeugen/zeuge-{i}.txt') if l.strip())
    assert C.is_mds(W,7,3)
    g=C.global_inv(W,7,3,False)
    print(i, g, [x['id'] for x in cls if x['invariant']==g])
