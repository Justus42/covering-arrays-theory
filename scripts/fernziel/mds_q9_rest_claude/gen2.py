import itertools,sys
def add(x,y): return 3*((x//3+y//3)%3)+(x%3+y%3)%3
def mul(x,y):
    a,b,c,d=x//3,x%3,y//3,y%3; return 3*((a*c-b*d)%3)+(a*d+b*c)%3
def neg(x): return mul(x,8) if False else 3*((-(x//3))%3)+(-(x%3))%3
def pw(x,e):
    r=1
    for _ in range(e): r=mul(r,x)
    return r
def det(M):
    n=len(M)
    if n==1: return M[0][0]
    s=0
    for j in range(n):
        minor=[row[:j]+row[j+1:] for row in M[1:]]
        v=mul(M[0][j],det(minor)); s=add(s, v if j%2==0 else neg(v))
    return s
for k in (3,4,5):
    cols=[tuple(pw(x,i) for i in range(k)) for x in range(9)]+[tuple([0]*(k-1)+[1])]
    out=open(f'rel{k}.txt','w'); n=0
    for S in itertools.combinations(range(10),k+1):
        a=[]
        for j in range(k+1):
            M=[[cols[S[c]][r] for c in range(k+1) if c!=j] for r in range(k)]
            d=det(M); a.append(d if j%2==0 else neg(d))
        for r in range(k):
            s=0
            for j in range(k+1): s=add(s,mul(a[j],cols[S[j]][r]))
            assert s==0
        assert all(x!=0 for x in a)
        out.write(' '.join(map(str,S))+' '+' '.join(map(str,a))+'\n'); n+=1
    print(k,n)
open('gf.txt','w').write('\n'.join(' '.join(str(add(x,y)) for y in range(9)) for x in range(9))+'\n'+'\n'.join(' '.join(str(mul(x,y)) for y in range(9)) for x in range(9))+'\n')
