from itertools import product
from math import comb
from random import Random

def val(f,a,p):
    x=0
    for b in reversed(f):x=(a*x+b)%p
    return x
def local(f,p,a):
    e=len(f)-1
    fs=[sum(comb(i,j)*f[i]*pow(a,i-j,p) for i in range(j,e+1))%p for j in range(e+1)]
    r=next((j for j in range(2,e+1) if fs[j]),None)
    assert r is not None
    h=[(fs[1]+sum(fs[j]*pow(s,p-j,p) for j in range(2,e+1)))%p for s in range(p)]
    A=[]
    for b in range(p):
        if b==fs[0]:continue
        c=(fs[0]-b)%p
        slopes={(val(f,x,p)-b)*pow((x-a)%p,-1,p)%p for x in range(p) if x!=a}
        direct=len(slopes)==p-1
        perm={ (h[s]+c*s)%p for s in range(p) }
        assert direct==(len(perm)==p)
        if direct:
            assert set(range(p))-slopes=={fs[1]}
            A.append(b)
    if r<=p-2:
        # exact degree-r power sum as polynomial in c:
        # c^{r-1} coefficient = -r f^[r](a)
        coeff=r*sum(pow(s,r-1,p)*(h[s]-fs[1]) for s in range(p))%p
        assert coeff==(-r*fs[r])%p
        assert len(A)<=r-1
        if r*(e-1)<p-1:assert not A
    return len(A)
def check(f,p):
    return sum(local(f,p,a) for a in range(p))
if __name__=='__main__':
    rng=Random(261227)
    for p in (11,13,17):
        n=0
        for e in range(2,p-1):
            if e*(e-1)>=p-1:break
            for cs in product(range(p),repeat=e-2):
                f=[0,0,*cs,1];assert len(f)==e+1
                assert check(f,p)==0;n+=1
        print(p,'exhaust normalized low-degree graphs',n,'all affine nuclei absent')
        for e in (min(5,p-2),(p+1)//2,p-2):
            for _ in range(4):
                f=[rng.randrange(p) for _ in range(e)]+[1]
                check(f,p)
        # Standard two-line graph outside the low-degree sufficient test.
        e=(p+1)//2
        f=[0]*e+[1]
        print(p,'high-degree two-line graph',e,'affine nuclei',check(f,p))
        # p-1 collinear plus one: exceptionally r=p-1 at a=0
        f=[0]*(p-1)+[1]
        print(p,'exceptional graph degree p-1 affine nuclei',check(f,p))
