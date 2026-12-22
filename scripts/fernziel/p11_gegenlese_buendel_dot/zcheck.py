def rank(a,p):
    a=[r[:] for r in a]; k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        inv=pow(a[k][j]%p,-1,p)
        a[k]=[(z*inv)%p for z in a[k]]
        for i in range(k+1,len(a)):
            t=a[i][j]%p
            if t:a[i]=[(x-t*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k
for p in (7,11,13,17,19,23):
    q=sorted({x*x%p for x in range(1,p)})
    e=next(x for x in range(1,p) if (-x)%p not in q)
    S=[(u,0) for u in [0]+q]+[(0,e*w%p) for w in q]
    C=[[ (t+g*u+w*pow(g,-1,p))%p for g in q] for u,w in S for t in range(p)]
    k=len(q)
    M=[[int(c[j]==a) for j in range(k) for a in range(p)] for c in C]
    d=rank(M,p)
    assert k*(p-1)+1-d==(k-2)**2//4
    print(p,k,d,k*(p-1)+1-d)
