from collections import Counter
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from independent_cycles import code
def rank(A,p):
    A=[list(row) for row in A]; n=len(A); w=len(A[0]);r=0
    for j in range(w):
        i=next((i for i in range(r,n) if A[i][j]%p),None)
        if i is None:continue
        A[i],A[r]=A[r],A[i]
        m=pow(A[r][j],-1,p);A[r]=[(x*m)%p for x in A[r]]
        for k in range(r+1,n):
            v=A[k][j]
            if v:A[k]=[(x-v*y)%p for x,y in zip(A[k],A[r])]
        r+=1
    return r
C,_,_=code(11)
H=Counter()
for f in range(5):
    for a in range(11):
        M=[[int(w[j]==x) for j in range(5) if j!=f for x in range(11)] for w in C if w[f]==a]
        H[rank(M,11)]+=1
print('55 Fuenfeck-4-Netze:',dict(H))
