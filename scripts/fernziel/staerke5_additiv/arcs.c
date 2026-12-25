// Translation plane of order q=p^2 given by a normalized spread set of 2x2 matrices over F_p
// (input line: "id size : g(0) ... g(q-1)", matrix with first row v has second row g(v); classes 0..q-1: y = x*sigma_v, class q: x = 0).
// For every unordered pair {a,b} of parallel classes ("hidden" classes), up to the stabilizer of the spread:
// count the dual arcs of the form = one line from each of the q-1 visible classes, no three concurrent,
// that contain a triple tau = (L1,L2,L3): L1,L2 through the origin in the first two visible classes,
// L3 a line of the third visible class not through the origin.
// L3 runs over representatives modulo the homotheties F_p^* (weight p-1); "sum" = number of all arcs of the
// form modulo translations.
// Pair orbits: two pairs are identified only if their canonical forms (minimum over all renormalizations
// (A,B)->(x=0,y=0), unit component, conjugation by GL(2,p)) coincide, i.e. only if an element of GL(4,p)
// maps the spread to itself and one pair to the other. Environment variable NOORBIT=1 disables the reduction.
// usage: arcs p < classes ; output lines: P id a b sum min max | O id orbit sizes | S id summary and histogram
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXQ 49
#define MAXC 50
static int p,q,NP;
static int lineid[MAXC][MAXQ*MAXQ];
static short inter[MAXC][MAXQ][MAXC][MAXQ];
static int vis[MAXC],nvis;
static int chc[MAXC],chl[MAXC],nch;
static unsigned long long cnt,nodes;static int full=0;
static inline int md(int x){x%=p;if(x<0)x+=p;return x;}

typedef struct{int a,b,c,d;}M;
static M mmul(M x,M y){M r={md(x.a*y.a+x.b*y.c),md(x.a*y.b+x.b*y.d),md(x.c*y.a+x.d*y.c),md(x.c*y.b+x.d*y.d)};return r;}
static int inv1(int x){for(int i=1;i<p;i++)if(md(i*x)==1)return i;return 0;}
static int mdet(M x){return md(x.a*x.d-x.b*x.c);}
static M minv(M x){int di=inv1(mdet(x));M r={md(x.d*di),md(-x.b*di),md(-x.c*di),md(x.a*di)};return r;}
static M msub(M x,M y){M r={md(x.a-y.a),md(x.b-y.b),md(x.c-y.c),md(x.d-y.d)};return r;}
static M GLs[20000];static int nGL=0;
// canonical form of (spread set, unordered pair {A,B}); components 0..q-1 finite (index = first row), q = infinity
static void canon_pair(const int*g,int A0,int B0,unsigned char*best){
  int first=1;unsigned char cur[MAXQ];
  for(int ord=0;ord<2;ord++){int A=ord?B0:A0,B=ord?A0:B0;
    // list of components as matrices, with flag inf
    M S[MAXC];int isinf[MAXC];
    for(int v=0;v<q;v++){S[v]=(M){v/p,v%p,g[v]/p,g[v]%p};isinf[v]=0;}isinf[q]=1;S[q]=(M){0,0,0,0};
    if(A!=q){M al=S[A];for(int c=0;c<=q;c++){if(c==A){isinf[c]=1;}else if(isinf[c]){isinf[c]=0;S[c]=(M){0,0,0,0};}else S[c]=minv(msub(S[c],al));}}
    M be=S[B];for(int c=0;c<=q;c++)if(!isinf[c])S[c]=msub(S[c],be);
    for(int C=0;C<=q;C++){if(C==A||C==B)continue;M gi=minv(S[C]);M T[MAXC];int nt=0;
      for(int c=0;c<=q;c++)if(!isinf[c])T[nt++]=mmul(gi,S[c]);
      for(int k=0;k<nGL;k++){M P=GLs[k],Pi=minv(P);
        for(int i=0;i<nt;i++){M X=mmul(mmul(P,T[i]),Pi);cur[X.a*p+X.b]=X.c*p+X.d;}
        if(first||memcmp(cur,best,q)<0){memcpy(best,cur,q);first=0;}}}}
}
static void dfs(uint64_t allowed[],uint64_t unass){
  nodes++;
  if(!unass){cnt++;return;}
  int best=-1,bc=1000;uint64_t u=unass;
  while(u){int c=__builtin_ctzll(u);u&=u-1;int k=__builtin_popcountll(allowed[c]);if(k<bc){bc=k;best=c;}}
  if(bc==0)return;
  uint64_t d=allowed[best];uint64_t un2=unass&~(1ULL<<best);
  uint64_t na[MAXC];
  while(d){int l=__builtin_ctzll(d);d&=d-1;
    memcpy(na,allowed,sizeof(uint64_t)*(q+1));
    int ok=1;
    for(int i=0;i<nch&&ok;i++){int P=inter[best][l][chc[i]][chl[i]];uint64_t w=un2;
      while(w){int c=__builtin_ctzll(w);w&=w-1;na[c]&=~(1ULL<<lineid[c][P]);if(!na[c]){ok=0;break;}}}
    if(!ok)continue;
    chc[nch]=best;chl[nch]=l;nch++;dfs(na,un2);nch--;
  }
}
static void choose(uint64_t allowed[],uint64_t*unass,int c,int l){
  *unass&=~(1ULL<<c);
  for(int i=0;i<nch;i++){int P=inter[c][l][chc[i]][chl[i]];uint64_t w=*unass;while(w){int cc=__builtin_ctzll(w);w&=w-1;allowed[cc]&=~(1ULL<<lineid[cc][P]);}}
  chc[nch]=c;chl[nch]=l;nch++;
}
int main(int argc,char**argv){
  p=atoi(argv[1]);q=p*p;NP=q*q;int id,sz;char colon[4];
  int only_a=-1,only_b=-1; if(argc>3){only_a=atoi(argv[2]);only_b=atoi(argv[3]);} if(argc>4)full=atoi(argv[4]); if(argc==3)full=atoi(argv[2]);
  while(scanf("%d %d %3s",&id,&sz,colon)==3){
    int g[MAXQ];for(int v=0;v<q;v++)scanf("%d",&g[v]);
    // classes 0..q-1: sigma_v=[v;g(v)], class q: x=0
    for(int pt=0;pt<NP;pt++){int xi=pt/q,yi=pt%q;int x1=xi/p,x2=xi%p,y1=yi/p,y2=yi%p;
      lineid[q][pt]=xi;
      for(int v=0;v<q;v++){int a=v/p,b=v%p,c=g[v]/p,d=g[v]%p; // x*sigma = (x1*a+x2*c, x1*b+x2*d)
        int z1=md(y1-(x1*a+x2*c)),z2=md(y2-(x1*b+x2*d));lineid[v][pt]=z1*p+z2;}}
    for(int c1=0;c1<=q;c1++)for(int c2=0;c2<=q;c2++)if(c1!=c2){for(int pt=0;pt<NP;pt++)inter[c1][lineid[c1][pt]][c2][lineid[c2][pt]]=pt;}
    if(!nGL){for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++)for(int d=0;d<p;d++){M X={a,b,c,d};if(mdet(X)&&(a==1||(a==0&&b==1)))GLs[nGL++]=X;}}
    static unsigned char canons[MAXC*MAXC][MAXQ];int ncan=0;int orbsz[MAXC*MAXC];int orba[MAXC*MAXC],orbb[MAXC*MAXC];
    unsigned long long hist[64];memset(hist,0,sizeof hist);unsigned long long totnodes=0;
    unsigned long long maxsum=0,minsum=~0ULL;int npairs=0,nbad=0;
    for(int a=0;a<=q;a++)for(int b=a+1;b<=q;b++){
      if(only_a>=0&&(a!=only_a||b!=only_b))continue;
      if(only_a<0&&!getenv("NOORBIT")){unsigned char cf[MAXQ];canon_pair(g,a,b,cf);int found=-1;for(int i=0;i<ncan;i++)if(!memcmp(canons[i],cf,q)){found=i;break;}
        if(found>=0){orbsz[found]++;continue;}memcpy(canons[ncan],cf,q);orbsz[ncan]=1;orba[ncan]=a;orbb[ncan]=b;ncan++;}
      nvis=0;for(int c=0;c<=q;c++)if(c!=a&&c!=b)vis[nvis++]=c;
      unsigned long long sum=0,mn=~0ULL,mx=0;
      int l1=lineid[vis[0]][0],l2=lineid[vis[1]][0],l3o=lineid[vis[2]][0];
      for(int l3=0;l3<q;l3++){if(l3==l3o)continue; if(!full){int u1=l3/p,u2=l3%p; if(!(u1==1||(u1==0&&u2==1)))continue;}
        uint64_t allowed[MAXC];uint64_t unass=0;for(int i=0;i<nvis;i++){allowed[vis[i]]=(1ULL<<q)-1;unass|=1ULL<<vis[i];}
        nch=0;choose(allowed,&unass,vis[0],l1);choose(allowed,&unass,vis[1],l2);choose(allowed,&unass,vis[2],l3);
        cnt=0;nodes=0;dfs(allowed,unass);totnodes+=nodes;
        sum+=(full?1:(p-1))*cnt;if(cnt<mn)mn=cnt;if(cnt>mx)mx=cnt;hist[cnt>63?63:cnt]+=(full?1:(p-1));}
      npairs++;if(mn>=3)nbad++;if(sum>maxsum)maxsum=sum;if(sum<minsum)minsum=sum;
      printf("P %d %d %d sum=%llu min=%llu max=%llu\n",id,a,b,sum,mn,mx);
    }
    if(only_a<0&&!getenv("NOORBIT")){printf("O %d orbits=%d sizes:",id,ncan);int tot=0;for(int i=0;i<ncan;i++){printf(" %d",orbsz[i]);tot+=orbsz[i];}printf(" total=%d\n",tot);}
    printf("S %d size=%d pairs=%d pairs_with_min>=3:%d sum_range=[%llu,%llu] nodes=%llu hist:",id,sz,npairs,nbad,minsum,maxsum,totnodes);
    for(int i=0;i<64;i++)if(hist[i])printf(" %d:%llu",i,hist[i]);printf("\n");fflush(stdout);
  }
  return 0;
}
