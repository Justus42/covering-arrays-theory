#!/usr/bin/env python3
from itertools import permutations,combinations,product
from collections import Counter,defaultdict
from random import Random

def valid(s,n,missing,full):
    m=n-2;out=[set() for _ in range(m//s)];total=0
    for i,x in enumerate(full):
        if i in missing:continue
        a,b=divmod(x,s);total+=b
        if i>=m:
            if a!=0:return False
        elif a in out[i//s]:return False
        else:out[i//s].add(a)
    return total%s==0

def controls():
    for q in (4,5):
        P=list(permutations(range(q)));n=q+2
        F=(0,1);y=[None,None]+list(range(q));seen=[set(),set()]
        for k in range(2,n):
            for i,j,z in ((0,1,0),(1,0,1)):
                x=y.copy();x[k]=None;good=[]
                for a in range(q):
                    x[j]=a
                    if tuple(sorted(x[l] for l in range(n) if l not in (i,k)))==tuple(range(q)):good.append(a)
                assert len(good)==1;seen[z].add(good[0])
        assert all(len(a)==q for a in seen)
        print('full permutation port control q',q,'capacity',list(map(len,seen)))

def sample():
    for s in (3,4,5,8,12):
        q=s*s;n=q+2;rng=Random(970+s);checks=0;cap=0;lost=0;minport=q
        for trial in range(5):
            i=0;j=s;missing=(i,j)
            outer=sum([rng.sample(range(s),s) for _ in range(s)],[])+[0,0]
            free=[k for k in range(n) if k not in missing];inner=[rng.randrange(s) for _ in range(n)];inner[free[-1]]=(-sum(inner[k] for k in free[:-1]))%s
            word=[s*a+b for a,b in zip(outer,inner)];assert valid(s,n,missing,word)
            seen=[Counter(),Counter()]
            for k in range(2*s,q):
                # Any filler of the newly fixed free coordinate is checked against full membership.
                for z,(u,v) in enumerate(((i,j),(j,i))):
                    x=word.copy();good=[]
                    for a in range(q):
                        x[v]=a
                        if valid(s,n,(u,k),x):good.append(a)
                    assert len(good)==1
                    assert good[0]//s==outer[v]
                    assert good[0]%s==inner[k]
                    seen[z][good[0]]+=1;checks+=q
            for c in seen:
                assert sum(c.values())==q-2*s and len(c)<=s
                cap+=len(c);lost+=sum(c.values())-len(c);minport=min(minport,len(c))
        print('full-size sampled s',s,'exact filler tests',checks,'distinct ports',cap,'repetitions',lost,'min',minport)

if __name__=='__main__': controls();sample()
