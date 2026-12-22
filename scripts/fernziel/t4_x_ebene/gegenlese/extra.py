import ref, numpy as np, time
t0=time.time()
for q,allF3,allV in ((9,False,True),(11,True,False),(13,False,False)):
    rows,_=ref.miquelian_rows(q); pl=ref.Plane(rows,q)
    Ps = range(pl.npts)
    if allF3:
        h={}; ok=all(ref.check_F3(pl,P,h) for P in Ps)
        print(f"q={q}: F3 at all {pl.npts} points: {'ok' if ok else 'FAIL'} hist {h}")
    Pv = Ps if allV else [q*q]
    agg={}; n=0
    for P in Pv:
        r=ref.check_V(pl,P)
        for k in ('a','b','c','d','c_conc0'): agg[k]=agg.get(k,True) and r[k]
        n+=r['c_n']
    print(f"q={q}: Lemma V at {len(list(Pv))} points: {agg}, admissible triples {n}  [{time.time()-t0:.0f}s]")
print("failures:", len(ref.FAIL))
