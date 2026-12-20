#!/usr/bin/env python3
"""LNS-Reparatur fuer CA(N; 3, k, q): r Zeilen freigeben, CP-SAT minimiert die Zahl der Tupel, die keine
der festen Zeilen und keine freie Zeile deckt (Hinweis = aktuelle Zeilen). Annahme bei <= aktuellem Wert.
Bei 0 fehlenden Tupeln: Array schreiben, Zeile mit wenigsten Alleintupeln streichen, weiter.
Aufruf: lns.py array q seed sekunden r cpsat_sek outprefix [N_start]"""
import sys, itertools, random, time
import numpy as np
from ortools.sat.python import cp_model

fn,q,seed,secs,r,tl,pre=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),sys.argv[7]
rows=np.array([list(map(int,l.split())) for l in open(fn) if l.strip()],dtype=np.int64)
k=rows.shape[1]; TR=list(itertools.combinations(range(k),3)); nT=len(TR); q3=q**3; NT=nT*q3
TA=np.array(TR)
rng=random.Random(seed)
def tidx(R):  # R: (n,k) -> (n,nT) Tupelindizes
    return np.arange(nT)[None,:]*q3 + R[:,TA[:,0]]*q*q + R[:,TA[:,1]]*q + R[:,TA[:,2]]
def counts(R): return np.bincount(tidx(R).ravel(),minlength=NT)
def uniq(R,c):
    return (c[tidx(R)]==1).sum(axis=1)
def drop_one(R):
    c=counts(R); u=uniq(R,c); i=int(np.argmin(u)); return np.delete(R,i,axis=0), int(u[i])
Nstart=int(sys.argv[8]) if len(sys.argv)>8 else rows.shape[0]-1
while rows.shape[0]>Nstart: rows,u=drop_one(rows); print(f"Start: Zeile mit {u} Alleintupeln gestrichen -> N={rows.shape[0]}",flush=True)
cnt=counts(rows); miss=int((cnt==0).sum())
print(f"q={q} k={k} N={rows.shape[0]} fehlend={miss} r={r}",flush=True)
t0=time.time(); it=0; bestN=None
while time.time()-t0<secs:
    it+=1
    N=rows.shape[0]
    missing=np.flatnonzero(cnt==0)
    # freie Zeilen waehlen: Haelfte nahe an fehlenden Tupeln (2 von 3 gleich), Rest zufaellig/gering-allein
    cand=set()
    for t in rng.sample(list(missing),min(len(missing),6)):
        T=TR[t//q3]; s=((t%q3)//(q*q),(t%(q*q))//q,t%q)
        m2=np.flatnonzero(sum((rows[:,T[j]]==s[j]).astype(int) for j in range(3))>=2)
        if len(m2): cand.update(rng.sample(list(m2),min(len(m2),2)))
    cand=list(cand)[:r//2]
    while len(cand)<r:
        x=rng.randrange(N)
        if x not in cand: cand.append(x)
    F=np.array(cand); fixed=np.delete(rows,F,axis=0)
    cf=counts(fixed); need=np.flatnonzero(cf==0)
    md=cp_model.CpModel()
    X=[[[md.NewBoolVar('') for v in range(q)] for c in range(k)] for i in range(r)]
    for i in range(r):
        for c in range(k): md.AddExactlyOne(X[i][c]); 
        for c in range(k): md.AddHint(X[i][c][int(rows[F[i],c])],1)
    unc=[]
    for t in need:
        ti=t//q3; T=TR[ti]; s=((t%q3)//(q*q),(t%(q*q))//q,t%q)
        ys=[]
        for i in range(r):
            y=md.NewBoolVar('')
            for j in range(3): md.AddImplication(y,X[i][T[j]][s[j]])
            ys.append(y)
        z=md.NewBoolVar(''); ys.append(z); md.AddBoolOr(ys); unc.append(z)
    md.Minimize(sum(unc))
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=1; sv.parameters.random_seed=rng.randrange(1<<30)
    st=sv.Solve(md)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        val=int(round(sv.ObjectiveValue()))
        if val<=miss:
            old=rows[F].copy()
            for i in range(r):
                rows[F[i]]=[next(v for v in range(q) if sv.Value(X[i][c][v])) for c in range(k)]
            cnt=counts(rows); val=int((cnt==0).sum())
            if val>miss: rows[F]=old; cnt=counts(rows)
            else:
                if val<miss: print(f"[{time.time()-t0:.0f}s it={it}] fehlend {miss} -> {val} (need={len(need)}, {sv.StatusName(st)})",flush=True)
                miss=val
    if miss==0:
        out=f"{pre}_N{rows.shape[0]}.txt"; np.savetxt(out,rows,fmt='%d'); print(f"SOLUTION N={rows.shape[0]} -> {out}",flush=True)
        rows,u=drop_one(rows); cnt=counts(rows); miss=int((cnt==0).sum()); print(f"streiche Zeile ({u} Alleintupel) -> N={rows.shape[0]}",flush=True)
    if it%20==0: print(f"[{time.time()-t0:.0f}s it={it}] N={rows.shape[0]} fehlend={miss}",flush=True)
print("END",rows.shape[0],miss)
