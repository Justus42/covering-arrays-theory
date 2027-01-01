from itertools import product,combinations

def rank(rows,p):
    A=[list(map(lambda x:x%p,r)) for r in rows if any(x%p for x in r)]
    R=0
    if not A:return 0
    for j in range(len(A[0])):
        k=next((k for k in range(R,len(A)) if A[k][j]),None)
        if k is None:continue
        A[R],A[k]=A[k],A[R]
        a=pow(A[R][j],-1,p)
        A[R]=[(a*x)%p for x in A[R]]
        for k in range(R+1,len(A)):
            b=A[k][j]
            if b:A[k]=[(x-b*y)%p for x,y in zip(A[k],A[R])]
        R+=1
        if R==len(A):break
    return R

def transpose(A):return list(zip(*A))
def matrices(a,b,mut):
    # T=(b3 a⊗u,b3 a·z) or T=(b3 a⊗u, a^T Z b)
    dim=13 if mut else 7
    A=[[0]*dim for _ in range(13)]
    for i,j in product(range(3),range(4)): A[4*i+j][j]=b[2]*a[i]
    if mut:
        for i,j in product(range(3),repeat=2):A[12][4+3*i+j]=a[i]*b[j]
    else:
        for i in range(3):A[12][4+i]=b[2]*a[i]
    return A

for p in (2,3,5):
    nonzero=[z for z in product(range(p),repeat=3) if any(z)]
    orth=lambda a,b:sum(x*y for x,y in zip(a,b))%p==0
    for mut in (False,True):
        single=set();whole_right=0;global_rows=[];pair_rows=set();pair_image=set()
        for a in nonzero:
            local=[]
            for b in nonzero:
                if orth(a,b):
                    M=matrices(a,b,mut);local.extend(M);global_rows.extend(M)
                    if b[2]:single.add(rank(M,p))
            whole_right=max(whole_right,rank(local,p))
        # Use projective representatives to avoid duplicate pairs.
        for b in [b for b in nonzero if b[2]==1]:
            pp=[a for a in nonzero if orth(a,b) and next(x for x in a if x)==1]
            for a,c in combinations(pp,2):
                if rank([a,c],p)!=2:continue
                M=matrices(a,b,mut);N=matrices(c,b,mut)
                pair_rows.add(rank(M+N,p))
                pair_image.add(rank(transpose(M)+transpose(N),p))
        result=(sorted(single),whole_right,rank(global_rows,p),sorted(pair_image),sorted(pair_rows))
        assert result==([5],6 if mut else 5,12 if mut else 7,[9],[6])
        print('p',p,'mutant',int(mut),'individual;right;global;pair-image;pair-rows',result)
