// bf686.cpp -- implementation B (independent of enum686.c): check of (Kq), t = q, n = q+2.
// Written separately: different plane encoding (bit y*q+z), different symmetry reduction
// (normal form instead of orbit representatives, no stabiliser), a weaker identity bound,
// and leaf evaluation by direct counting over all q^3 cube points, q^2*3 lines, 3q planes.
//
// Target:  L = H Z + (3q(q+1)/2) T - q(q+2) r  >= H c k,   H = (q+1)(q+2)/2.
// Reductions (proofs in the report, section 3):
//  (B1) axis with least W (w(F) = (q+1)delta_F - q rep_F >= wmin(n_F) >= 0, 2L >= 3(q+2) W_x).
//  (B2) 2L = 3H(q+1)k - 3Hq(q-1) + [q(q+2)(q-3)/2] r + H V1 + [3(q+1)(q-2)/2] T.
//       Lower bound used here: r >= r(filled planes); H V1 >= H * #{empty points of filled
//       x-planes with exactly one in-plane line whose cell stays outside the yz-projection};
//       at most j further cells enter the projection (j = points still to place).
//  (B3) normal form: P1 is a largest x-plane with row-degree vector >=lex column-degree
//       vector (both sorted), column degrees non-increasing in z, row values non-decreasing
//       in y; remaining x-planes by size non-increasing, equal sizes by mask non-decreasing.
// Usage: ./bf686 q kmin kmax cn cd [part nparts]   (search L < H*cn/cd*k)
//        ./bf686 q kmin kmax =M1,...               (search L <= M_k)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cassert>
#include <string>
using namespace std;
typedef uint64_t u64;
static int q, H;
static int bitc(u64 x){ return __builtin_popcountll(x); }
static inline int cell(int y,int z){ return y*q+z; }

struct Plane { u64 m; int n, w; };
static int rowbits(u64 m,int y){ return (m>>(y*q)) & ((1<<q)-1); }
static int planew(u64 m){
    int n=bitc(m), ra=0, cb=0;
    for(int y=0;y<q;y++){ int r=rowbits(m,y); if(r) ra++; cb|=r; }
    int a=ra, b=bitc(cb);
    int delta=(q+1)*n-q-a*b;
    return (q+1)*delta - q*(2*n-a-b);
}
static int WMIN[64];
static void initwmin(){ // brute force over feasible (a,b): 1<=a,b<=q, n<=a*b, a<=n, b<=n
    for(int n=1;n<64;n++){ int best=1<<30;
        for(int a=1;a<=q;a++) for(int b=1;b<=q;b++){ if(a>n||b>n||a*b<n) continue;
            int delta=(q+1)*n-q-a*b; int w=(q+1)*delta-q*(2*n-a-b); best=min(best,w);} WMIN[n]=best; }
}
static vector<Plane> lists[16];
static void buildlist(int n,int cap){
    vector<int> idx(n); for(int i=0;i<n;i++) idx[i]=i; int N=q*q;
    while(true){
        u64 m=0; for(int i:idx) m|=1ULL<<i;
        int w=planew(m); assert(w>=WMIN[n]);
        if(w<=cap) lists[n].push_back({m,n,w});
        int i=n-1; while(i>=0 && idx[i]==N-n+i) i--; if(i<0) break;
        idx[i]++; for(int j=i+1;j<n;j++) idx[j]=idx[j-1]+1;
    }
    sort(lists[n].begin(),lists[n].end(),[](const Plane&a,const Plane&b){ return a.w!=b.w? a.w<b.w : a.m<b.m; });
}
// normal-form first planes
static vector<Plane> firsts[16];
static bool normalform(u64 m){
    int rd[8], cdg[8];
    for(int y=0;y<q;y++) rd[y]=bitc(rowbits(m,y));
    for(int z=0;z<q;z++){ int c=0; for(int y=0;y<q;y++) c+= (m>>cell(y,z))&1; cdg[z]=c; }
    for(int z=1;z<q;z++) if(cdg[z]>cdg[z-1]) return false;
    for(int y=1;y<q;y++) if(rowbits(m,y)<rowbits(m,y-1)) return false;
    vector<int> R(rd,rd+q), C(cdg,cdg+q); sort(R.rbegin(),R.rend()); sort(C.rbegin(),C.rend());
    if(R<C) return false;
    return true;
}
static void buildfirsts(int n,int y,int lo,int left,u64 m){
    if(y==q){ if(left==0 && normalform(m)) firsts[n].push_back({m,n,planew(m)}); return; }
    for(int v=lo; v<(1<<q); v++){ int c=bitc(v); if(c>left) continue; if(left-c>(q-1-y)*q) continue;
        buildfirsts(n,y+1,v,left-c,m|((u64)v<<(y*q))); }
}
// search state
static int k, m_, sz[8], tailw[9], remp[9];
static long CONST2, RC, TC, M2; static int BX;
static u64 P[8];
static long long cand, fullc, passc, under; static long best; static u64 bestP[8];

static void leaf(){
    cand++;
    // occupancy cube
    bool occ[8][8][8]={};
    for(int x=0;x<q;x++) for(int y=0;y<q;y++) for(int z=0;z<q;z++) occ[x][y][z]=(P[x]>>cell(y,z))&1;
    // hole-free: every plane of every class hit
    for(int c=0;c<3;c++) for(int v=0;v<q;v++){ bool hit=false;
        for(int i=0;i<q&&!hit;i++) for(int j=0;j<q&&!hit;j++){ int X,Y,Zc; if(c==0){X=v;Y=i;Zc=j;} else if(c==1){X=i;Y=v;Zc=j;} else {X=i;Y=j;Zc=v;} hit=occ[X][Y][Zc]; }
        if(!hit) return; }
    fullc++;
    // lines: cnt along each axis
    int lx[8][8]={}, ly[8][8]={}, lz[8][8]={}; // lx[y][z], ly[x][z], lz[x][y]
    for(int x=0;x<q;x++) for(int y=0;y<q;y++) for(int z=0;z<q;z++) if(occ[x][y][z]){ lx[y][z]++; ly[x][z]++; lz[x][y]++; }
    long r=0; for(int i=0;i<q;i++) for(int j=0;j<q;j++){ r+=max(0,lx[i][j]-1)+max(0,ly[i][j]-1)+max(0,lz[i][j]-1); }
    long Z=0, W[3]={0,0,0};
    for(int c=0;c<3;c++) for(int v=0;v<q;v++){
        int n=0; bool ua[8]={}, ub[8]={};
        for(int i=0;i<q;i++) for(int j=0;j<q;j++){ int X,Y,Zc; if(c==0){X=v;Y=i;Zc=j;} else if(c==1){X=i;Y=v;Zc=j;} else {X=i;Y=j;Zc=v;}
            if(occ[X][Y][Zc]){ n++; ua[i]=true; ub[j]=true; } }
        int a=0,b=0; for(int i=0;i<q;i++){ a+=ua[i]; b+=ub[i]; }
        long d=(q+1)*n-q-a*b; assert(d>=0); Z+=d; W[c]+=(q+1)*d-q*(2*n-a-b);
    }
    long T=0, V1=0;
    for(int x=0;x<q;x++) for(int y=0;y<q;y++) for(int z=0;z<q;z++) if(!occ[x][y][z]){
        int t=(lx[y][z]>0)+(ly[x][z]>0)+(lz[x][y]>0); if(t==3) T++; if(t==1) V1++; }
    long L2 = 2*((long)H*Z + (3L*q*(q+1)/2)*T - (long)q*(q+2)*r);
    assert(L2 == CONST2 + RC*r + (long)H*V1 + TC*T);
    if(W[0]>W[1] || W[0]>W[2]) return;
    passc++;
    if(L2<=M2){ under++; if(L2<best){ best=L2; for(int i=0;i<q;i++) bestP[i]=P[i]; } }
}
// weak identity bound: 2L >= CONST2 + RC*r_filled + H*(#l1-points with cell outside U) - top_j
static long bound(int filled,int j){
    long r=0; int cc[64]={}; int l1[64]={};
    for(int x=0;x<filled;x++){
        u64 mx=P[x]; int colu=0; int rows[8];
        for(int y=0;y<q;y++){ rows[y]=rowbits(mx,y); colu|=rows[y]; }
        int a=0; for(int y=0;y<q;y++) if(rows[y]) a++;
        r += 2*bitc(mx) - a - bitc(colu);
        for(int y=0;y<q;y++) for(int z=0;z<q;z++){
            if(rows[y]>>z&1){ cc[cell(y,z)]++; continue; }
            int l=(rows[y]!=0)+((colu>>z)&1); if(l==1) l1[cell(y,z)]++;
        }
    }
    vector<long> g;
    long s=0;
    for(int c=0;c<q*q;c++){ if(cc[c]>1) r+=cc[c]-1; if(cc[c]==0 && l1[c]){ s+=(long)H*l1[c]; g.push_back((long)H*l1[c]); } }
    sort(g.rbegin(),g.rend());
    for(int i=0;i<j && i<(int)g.size();i++) s-=g[i];
    return CONST2 + RC*r + s;
}
static void rec(int i,int wsum){
    if(i==q){ leaf(); return; }
    int cap=BX-wsum-tailw[i+1]; if(cap<0) return;
    for(const Plane& p: lists[sz[i]]){
        if(p.w>cap) break;
        if(i>=2 && sz[i]==sz[i-1] && p.m<P[i-1]) continue;
        P[i]=p.m;
        if(bound(i+1,remp[i])>M2) continue;
        rec(i+1,wsum+p.w);
    }
}
static int part=0,nparts=1; static long long ctr;
static void profile(){
    tailw[q]=0; for(int i=q-1;i>=0;i--) tailw[i]=tailw[i+1]+WMIN[sz[i]];
    remp[q-1]=0; for(int i=q-2;i>=0;i--) remp[i]=remp[i+1]+sz[i+1];
    if(tailw[0]>BX) return;
    long long c0=cand,f0=fullc,p0=passc,u0=under;
    for(const Plane& p: firsts[sz[0]]){
        if(p.w+tailw[1]>BX) continue;
        if(nparts>1 && (ctr++%nparts)!=part) continue;
        P[0]=p.m; if(bound(1,remp[0])>M2) continue;
        // planes 1.. : sorted among equal sizes (no comparison with P1)
        int i=1; int cap=BX-p.w-tailw[2];
        for(const Plane& p2: lists[sz[1]]){ if(p2.w>cap) break; P[1]=p2.m; if(bound(2,remp[1])>M2) continue; rec(2,p.w+p2.w); }
        (void)i;
    }
    fprintf(stderr,"k=%d prof",k); for(int i=0;i<q;i++) fprintf(stderr," %d",sz[i]);
    fprintf(stderr," cand=%lld full=%lld pass=%lld under=%lld\n",cand-c0,fullc-f0,passc-p0,under-u0);
}
static void partitions(int i,int left,int mx){
    if(i==q){ if(left==0) profile(); return; }
    for(int n=min(mx,left-(q-1-i)); n>=1; n--){ sz[i]=n; partitions(i+1,left-n,n); }
}
int main(int argc,char**argv){
    q=atoi(argv[1]); int kmin=atoi(argv[2]), kmax=atoi(argv[3]);
    H=(q+1)*(q+2)/2; RC=(long)q*(q+2)*(q-3)/2; TC=3L*(q+1)*(q-2)/2;
    vector<long> M2k(64); bool exact=argv[4][0]=='='; int ai;
    if(exact){ string s(argv[4]+1); size_t pos=0; for(int kk=kmin;kk<=kmax;kk++){ size_t e=s.find(',',pos); M2k[kk]=2*atol(s.substr(pos,e-pos).c_str()); pos=e+1; } ai=5; }
    else { long cn=atol(argv[4]), cd=atol(argv[5]); for(int kk=kmin;kk<=kmax;kk++) M2k[kk]=(2L*H*cn*kk+cd-1)/cd-1; ai=6; }
    if(argc>ai+1){ part=atoi(argv[ai]); nparts=atoi(argv[ai+1]); }
    initwmin();
    int maxBX=0; for(int kk=kmin;kk<=kmax;kk++) maxBX=max(maxBX,(int)(M2k[kk]/(3*(q+2))));
    int maxn=kmax+1;
    for(int n=1;n<=maxn;n++){ buildfirsts(n,0,0,n,0); }
    int maxn2=(q+kmax-(q-2))/2; for(int n=1;n<=maxn2;n++) buildlist(n,maxBX);
    for(int n=1;n<=maxn;n++) fprintf(stderr,"firsts[%d]=%zu list=%zu\n",n,firsts[n].size(),lists[n].size());
    for(k=kmin;k<=kmax;k++){
        m_=q+k; M2=M2k[k]; BX=(int)(M2/(3*(q+2)));
        CONST2=3L*H*(q+1)*k-3L*H*q*(q-1);
        cand=fullc=passc=under=0; best=1L<<60; ctr=0; for(auto&x:bestP) x=0;
        partitions(0,m_,m_);
        printf("q=%d k=%d M2=%ld BX=%d cand=%lld full=%lld pass=%lld under=%lld min2L=%ld witness",q,k,M2,BX,cand,fullc,passc,under,best==(1L<<60)?-1:best);
        for(int i=0;i<q;i++) printf(" %09llx",(unsigned long long)bestP[i]); printf("\n"); fflush(stdout);
    }
}
