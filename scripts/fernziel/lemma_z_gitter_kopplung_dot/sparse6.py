from itertools import combinations
from collections import Counter,defaultdict
import random,json,sys
# Binary fields with primitive/reducible checked by full multiplication/inverses.
POLY={8:0b1011,16:0b10011,32:0b100101,64:0b1000011,128:0b10000011,256:0b100011011}
class Field:
    def __init__(self,q):
        self.q=q; self.pol=POLY[q]
        def mul(x,y):
            p=0
            while y:
                if y&1:p^=x
                y>>=1;x<<=1
                if x&q:x^=self.pol
            return p
        self.M=[[mul(a,b) for b in range(q)] for a in range(q)]
        self.inv=[0]+[self.M[i].index(1) for i in range(1,q)]
        assert all(len(set(self.M[i]))==q for i in range(1,q))
def local(q,miss):
    # q even; miss central symbols, exclude c too.
    miss=sorted(miss);m=q//2
    c=next(x for x in range(q) if x not in miss)
    V=[x for x in range(q) if x not in miss and x!=c]
    assert len(V)>=m and len(V)<=2*m and len(miss)<=m
    I=V[:m];J=V[-m:]
    A=list(range(1,m+1));B=[x for x in range(q) if x not in A]
    # B includes 0, pair by cyclic shift so (0,0) not among pairs.
    words=[]
    for i,k in zip(I,A):words.append(((i,k,0),0))
    for i,l in zip(J,A):words.append(((i,0,l),1))
    for k,l in zip(B,B[1:]+B[:1]):words.append(((c,k,l),2))
    for i,k,l in zip(miss,A,A):words.append(((i,k,l),3))
    # imported words occupy each symbol of each coordinate, no adjacent.
    assert all(len({x[i] for x,g in words})==q for i in range(3))
    assert all(sum(a!=b for a,b in zip(x,y))>=2 for (x,_),(y,_) in combinations(words,2))
    for h in miss:
        assert all(sum(a!=b for a,b in zip(x,(h,0,0)))>=2 for x,g in words)
    return words
class Model:
    def __init__(self,q,b,t):
        self.q=q;self.b=b;self.t=t
        self.r=2+4*b+3*b*b*t
        assert self.r<=q
        self.F=Field(q);self.rng=random.Random(314159+q*31+b*71+t*17)
        self.pairs=list(combinations(range(self.r),2))
        self.cubes=[]
        nxt=2
        for a in range(b):
            self.add_cube((0,nxt,nxt+1),{1:a},range(b));nxt+=2
        for a in range(b):
            self.add_cube((1,nxt,nxt+1),{0:a},range(b));nxt+=2
        for a in range(b):
            for d in range(b):
                for _ in range(t):
                    self.add_cube((nxt,nxt+1,nxt+2),{0:a,1:d},[0]);nxt+=3
        assert nxt==self.r
        self.A={};self.R=set();self.lines=[{} for _ in range(self.r)]
        self.protected_faces={}
        self.protected_map={}
        self.stats={}
        for g,(I,z,miss) in enumerate(self.cubes):
            for x,kind in local(q,miss):
                w=self.fill(z,I,x)
                self.add(w,(g,kind))
            # all base words in the protected 3cube
            for v in range(q):
                w=list(z);w[I[0]]=v
                self.R.add(self.solve_face(tuple(w),I[1],I[2]))
            for k in range(self.r):
                if k not in I:
                    key=self.face_key(z,*sorted((I[0],k)))
                    self.protected_faces[key]=0
        for w in self.A:
            near=self.oa_near(w)
            if near is not None:self.R.add(near)
        for key in self.protected_faces:
            i,j,z=key
            base=self.solve_face(z,i,j)
            self.protected_faces[key]=int(base not in self.R)
        for w in self.A:
            for i,j in self.pairs:
                key=self.face_key(w,i,j)
                if key in self.protected_faces:self.protected_faces[key]+=1
        assert max(self.protected_faces.values(),default=0)<=1
        for I,z,miss in self.cubes:
            assert self.line_word(z,I[0]) is None
        self.missing=set()
        for w in self.R:
            for i,j in self.pairs:self.missing.add(self.face_key(w,i,j))
        self.pending=set(self.missing)
        for w in self.A:self.cover_add(w)
        self.stats['deleted']=len(self.R);self.stats['imported']=len(self.A)
        self.stats['missing_before_repair']=len(self.pending)
    def fill(self,z,I,x):
        w=list(z)
        for j,v in zip(I,x):w[j]=v
        return tuple(w)
    def add_cube(self,I,fix,miss):
        z=[0]*self.r
        for i,v in fix.items():z[i]=v
        self.cubes.append((I,tuple(z),tuple(miss)))
        return
    def synd(self,x):
        a=b=0;M=self.F.M
        for i,v in enumerate(x):
            a^=v;b^=M[i][v]
        return a,b
    def oa_near(self,x):
        a,b=self.synd(x)
        if a==0:return x if b==0 else None
        i=self.F.M[self.F.inv[a]][b]
        if i>=self.r:return None
        w=list(x);w[i]^=a
        return tuple(w)
    def solve_face(self,z,i,j):
        a,b=self.synd(z)
        M=self.F.M
        u=M[self.F.inv[i^j]][b^M[j][a]]
        w=list(z);w[i]^=u;w[j]^=a^u
        return tuple(w)
    def face_key(self,w,i,j):
        z=list(w);z[i]=z[j]=0
        return (i,j,tuple(z))
    def add(self,w,g):
        assert w not in self.A
        for i in range(self.r):
            key=w[:i]+w[i+1:]
            assert key not in self.lines[i],(w,i,self.lines[i].get(key))
            self.lines[i][key]=w
        self.A[w]=g
    def line_word(self,z,i):
        key=z[:i]+z[i+1:]
        hit=self.lines[i].get(key)
        oa=self.oa_near(z)
        if oa is not None and oa not in self.R and oa[:i]+oa[i+1:]==key:
            assert hit is None
            hit=oa
        return hit
    def cover_add(self,w):
        for i,j in self.pairs:self.pending.discard(self.face_key(w,i,j))
    def valid(self,w,protect):
        if any(w[:i]+w[i+1:] in self.lines[i] for i in range(self.r)):return False
        oa=self.oa_near(w)
        if oa is not None and oa not in self.R:return False
        for I,z,miss in self.cubes:
            if all(w[i]==z[i] for i in range(self.r) if i not in I):return False
        # only test pairs involving each center and an outside axis
        for I,z,miss in self.cubes:
            i=I[0]
            dif=[h for h in range(self.r) if h!=i and w[h]!=z[h]]
            if len(dif)==1 and dif[0] not in I:
                key=self.face_key(w,*sorted((i,dif[0])))
                if self.protected_faces[key]:return False
            elif not dif:return False
        return True
    def repair(self):
        for key in sorted(self.pending.copy()):
            if key not in self.pending:continue
            i,j,z=key
            seen=set();found=False
            while len(seen)<self.q*self.q:
                x=self.rng.randrange(self.q*self.q)
                if x in seen:continue
                seen.add(x)
                w=self.fill(z,(i,j),divmod(x,self.q))
                if self.valid(w,key):found=True;break
            if not found:
                print('CAP no repair',key,'remaining',len(self.pending),flush=True)
                return False
            # distinct group for each repair 
            self.add(w,(-1,len(self.A)))
            for I,z0,miss in self.cubes:
                i0=I[0]
                dif=[h for h in range(self.r) if h!=i0 and w[h]!=z0[h]]
                if len(dif)==1 and dif[0] not in I:
                    key0=self.face_key(w,*sorted((i0,dif[0])))
                    self.protected_faces[key0]+=1
            self.cover_add(w)
        assert not self.pending
        self.stats['repair']=len(self.A)-self.stats['imported'];self.stats['eps']=len(self.A)-len(self.R)
        return True
    def face_count(self,z,i,j):
        key=self.face_key(z,i,j);w=self.solve_face(key[2],i,j)
        return int(w not in self.R)+sum(self.face_key(x,i,j)==key for x in self.A)
    def grid_charge(self):
        # Only the main i,j-plane; all its designated b rows and b cols.
        z=(0,)*self.r;q=self.q
        assert self.face_count(z,0,1)==1
        x=self.solve_face(z,0,1)
        if x in self.R:x=next(w for w in self.A if self.face_key(w,0,1)==self.face_key(z,0,1))
        a_i=sum(self.face_count(x,0,k)*100>=49*q for k in range(1,self.r))
        a_j=sum(self.face_count(x,1,k)*100>=49*q for k in range(self.r) if k!=1)
        outside=irreg=0
        # I(F) counts two designated incidences per row/column.
        use=Counter(k for I,z0,miss in self.cubes[:2*self.b] for k in I[1:])
        for k in range(2,self.r):
            T=(0,1,k)
            words={w for t in range(q) if (w:=self.solve_face(self.fill(z,(k,),(t,)),0,1)) not in self.R}
            words|={w for w in self.A if all(w[j]==0 for j in range(self.r) if j not in T)}
            H=[]
            for j in T:
                c=Counter(w[j] for w in words)
                H.append([v for v in c if c[v]*100>=49*q])
            good=all(len(h)==1 for h in H)
            if good:
                outside+=int(all(x[j]!=h[0] for j,h in zip(T,H)))
            else:irreg+=use[k]
        assert 4*self.b-irreg<=2*outside+2*(a_i+a_j)
        return (self.b,self.b,outside,irreg,a_i,a_j)
    def verify(self,tail=True):
        # Independent check: every originally deleted word's plane is covered
        missing=set()
        for w in self.R:
            assert self.synd(w)==(0,0)
            for i,j in self.pairs:missing.add(self.face_key(w,i,j))
        for w in self.A:
            near=self.oa_near(w);assert near is None or near in self.R
            for i,j in self.pairs:missing.discard(self.face_key(w,i,j))
        assert not missing
        for i in range(self.r):
            assert len({w[:i]+w[i+1:] for w in self.A})==len(self.A)
        pc=Counter()
        for w in self.A:
            these=set()
            for I,z,miss in self.cubes:
                i=I[0];dif=[h for h in range(self.r) if h!=i and w[h]!=z[h]]
                if len(dif)==1 and dif[0] not in I:these.add(self.face_key(w,*sorted((i,dif[0]))))
            pc.update(these)
        for gi,(I,z,miss) in enumerate(self.cubes):
            vals=[w for w in self.A if all(w[i]==z[i] for i in range(self.r) if i not in I)]
            assert set(vals)=={self.fill(z,I,x) for x,g in local(self.q,miss)}
            for val in range(self.q):assert self.solve_face(self.fill(z,(I[0],),(val,)),I[1],I[2]) in self.R
            for h in miss:
                y=self.fill(z,(I[0],),(h,))
                assert all(self.line_word(y,i) is None for i in I)
            for j in range(self.r):
                if j in I:continue
                key=self.face_key(z,*sorted((I[0],j)))
                a,b,z0=key
                x=self.solve_face(z0,a,b)
                cnt=int(x not in self.R)+pc[key]
                assert cnt<=1
        assert self.stats['eps']>=self.q//2-1
        # Verify cross-pair upper bound and exact high-h tail by sparse centers.
        if tail:
            centers=set();cross=0
            for i,j in self.pairs:
                by={}
                for x,g in self.A.items():
                    key=self.face_key(x,i,j)[2]
                    if key not in by:by[key]=[]
                    by[key].append((x,g))
                for z,rows in by.items():
                    base=self.solve_face(z,i,j)
                    if base not in self.R:
                        for x,g in rows:
                            cross+=1
                            centers.add(self.fill(x,(i,),(base[i],)))
                            centers.add(self.fill(x,(j,),(base[j],)))
                    for (x,g),(w,h) in combinations(rows,2):
                        if g==h:continue
                        cross+=1
                        centers.add(self.fill(x,(i,),(w[i],)))
                        centers.add(self.fill(x,(j,),(w[j],)))
            c=Counter()
            for y in centers:
                hits=self.oa_near(y)
                h=int(hits is not None and hits not in self.R)+sum(self.lines[i].get(y[:i]+y[i+1:]) is not None for i in range(self.r))
                # all centers from cross pairs outside code
                assert h>=2 and y not in self.A
                c[h]+=1
            tail=sum(h*h*v for h,v in c.items() if h>=3)
            assert tail<=12*cross
            self.stats['crosspairs']=cross;self.stats['tail']=tail
        self.stats['gridcharge']=self.grid_charge()
        print('checked',self.q,self.b,self.t,'dim',self.r, json.dumps(self.stats,sort_keys=True),flush=True)
if __name__=='__main__':
    q,b,t=map(int,sys.argv[1:4])
    m=Model(q,b,t)
    if not m.repair():sys.exit(2)
    m.verify(tail='--no-tail' not in sys.argv)
