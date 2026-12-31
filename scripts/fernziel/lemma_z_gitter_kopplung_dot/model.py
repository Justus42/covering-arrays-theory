from itertools import product,combinations
def model(r):
    # normalized gauge: matches with coordinate 0 are equal bit,
    # between coordinates 1,2,3 they have opposite bits.
    W=set()
    for a,b in product(range(r),repeat=2):
        if a==b:continue
        for u,v in product(range(2),repeat=2):
            A=2*a+u; B=2*b+v
            if u==v:
                W.add((A,A,B,B^1))
                W.add((A,B,B^1,A))
            else:
                W.add((A,B,A,B^1))
    # parity in normalized bits (any fixed parity works)
    for a in range(r):
        for bits in product(range(2),repeat=4):
            if sum(bits)%2==0:
                W.add(tuple(2*a+b for b in bits))
    return W
if __name__=='__main__':
    from collections import Counter
    for r in (2,3,4,8,16):
        W=model(r);q=2*r
        # exact projection profiles & min dist 2
        for i,j in combinations(range(4),2):
            d=Counter((x[i],x[j]) for x in W)
            assert len(d)==q*q
            for u,v in product(range(q),repeat=2):
                want=r+1 if u//2==v//2 and (u^v)%2==(0 if i==0 else 1) else (2 if u//2==v//2 else 1)
                assert d[u,v]==want,(r,i,j,u,v,d[u,v],want)
        L=[{x[:i]+x[i+1:] for x in W} for i in range(4)]
        assert all(len(s)==len(W) for s in L)
        def h(x):
            return 1 if x in W else sum(x[:i]+x[i+1:] in L[i] for i in range(4))
        c=Counter(h(x) for x in product(range(q),repeat=4))
        counts=[c[i] for i in range(5)]
        tail=sum(i*i*counts[i] for i in range(3,5))
        eps=len(W)-q*q
        # Unselected cross completions through every ordinary distinct-label face.
        cross=0
        for a,b in combinations(range(4),2):
            c,d=[i for i in range(4) if i not in (a,b)]
            def mate(i,j,x):return x^(0 if min(i,j)==0 else 1)
            for x,y in product(range(q),repeat=2):
                if x//2==y//2:continue
                V=[]
                for l,k in ((c,d),(d,c)):
                    z=[None]*4;z[a]=x;z[b]=y
                    z[l]=mate(a,l,x);z[k]=mate(b,k,y)
                    V.append(tuple(z))
                assert sum(z in W for z in V)==1
                bad=next(z for z in V if z not in W)
                assert h(bad)==0
                cross+=1
        assert cross==6*q*(q-2)
        print(q,len(W),eps,*counts,tail,"disjoint-empty",cross)
