// Classify normalized spread sets (2x2 over F_p) up to equivalence of spreads under GL(4,p),
// via union-find with generating moves on (ordered triple of components, basis).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXQ 49
static int p,q,N;
static unsigned char *G; // N x q
static int *par; static int *hashtab; static unsigned HS;
typedef struct{int a,b,c,d;}M;
static inline int md(int x){x%=p; if(x<0)x+=p; return x;}
static M mul(M x,M y){M r={md(x.a*y.a+x.b*y.c),md(x.a*y.b+x.b*y.d),md(x.c*y.a+x.d*y.c),md(x.c*y.b+x.d*y.d)};return r;}
static int inv1(int x){for(int i=1;i<p;i++)if(md(i*x)==1)return i;return 0;}
static M inv(M x){int det=md(x.a*x.d-x.b*x.c);int di=inv1(det);M r={md(x.d*di),md(-x.b*di),md(-x.c*di),md(x.a*di)};return r;}
static M sub(M x,M y){M r={md(x.a-y.a),md(x.b-y.b),md(x.c-y.c),md(x.d-y.d)};return r;}
static uint64_t hsh(const unsigned char*g){uint64_t h=1469598103934665603ULL;for(int i=0;i<q;i++){h^=g[i];h*=1099511628211ULL;}return h;}
static int lookup(const unsigned char*g){unsigned i=hsh(g)%HS;while(hashtab[i]>=0){if(!memcmp(G+(size_t)hashtab[i]*q,g,q))return hashtab[i];i=(i+1)%HS;}return -1;}
static int find(int x){while(par[x]!=x){par[x]=par[par[x]];x=par[x];}return x;}
static void uni(int x,int y){x=find(x);y=find(y);if(x!=y){if(x<y)par[y]=x;else par[x]=y;}}
static void toset(const unsigned char*g,M*S){for(int v=0;v<q;v++){S[v].a=v/p;S[v].b=v%p;S[v].c=g[v]/p;S[v].d=g[v]%p;}}
static int fromset(const M*S,unsigned char*g){memset(g,255,q);for(int i=0;i<q;i++){int v=S[i].a*p+S[i].b;if(g[v]!=255)return 0;g[v]=S[i].c*p+S[i].d;}return 1;}
int main(int argc,char**argv){
  p=atoi(argv[1]);q=p*p;FILE*f=fopen(argv[2],"r");
  size_t cap=1<<20;G=malloc(cap*q);N=0;int x;
  for(;;){int ok=1;for(int i=0;i<q;i++){if(fscanf(f,"%d",&x)!=1){ok=0;break;}if((size_t)N>=cap){cap*=2;G=realloc(G,cap*q);}G[(size_t)N*q+i]=x;}if(!ok)break;N++;}
  HS=4*N+7;hashtab=malloc(sizeof(int)*HS);for(unsigned i=0;i<HS;i++)hashtab[i]=-1;
  for(int n=0;n<N;n++){unsigned i=hsh(G+(size_t)n*q)%HS;while(hashtab[i]>=0)i=(i+1)%HS;hashtab[i]=n;}
  par=malloc(sizeof(int)*N);for(int n=0;n<N;n++)par[n]=n;
  // generators of GL(2,p): all elementary + diagonal (use a safe redundant set)
  M gens[8];int ng=0;
  gens[ng++]=(M){1,1,0,1};gens[ng++]=(M){1,0,1,1};
  for(int t=2;t<p;t++){ if(ng<8) gens[ng++]=(M){t,0,0,1}; }
  M S[MAXQ],T[MAXQ];unsigned char g2[MAXQ];long bad=0;
  M I={1,0,0,1};
  for(int n=0;n<N;n++){
    toset(G+(size_t)n*q,S);
    // conjugations
    for(int k=0;k<ng;k++){M P=gens[k],Pi=inv(P);for(int i=0;i<q;i++)T[i]=mul(mul(P,S[i]),Pi);if(!fromset(T,g2)){bad++;continue;}int m=lookup(g2);if(m<0){bad++;continue;}uni(n,m);}
    // swap 0 and infinity: s -> s^{-1} (0 stays as image of infinity)
    for(int i=0;i<q;i++){if(S[i].a==0&&S[i].b==0&&S[i].c==0&&S[i].d==0)T[i]=S[i];else T[i]=inv(S[i]);}
    if(!fromset(T,g2))bad++;else{int m=lookup(g2);if(m<0)bad++;else uni(n,m);}
    // swap 0 and I: s -> I - s
    for(int i=0;i<q;i++)T[i]=sub(I,S[i]);
    if(!fromset(T,g2))bad++;else{int m=lookup(g2);if(m<0)bad++;else uni(n,m);}
    // replace unit component by gamma: s -> gamma^{-1} s
    for(int j=0;j<q;j++){M ga=S[j];if(md(ga.a*ga.d-ga.b*ga.c)==0)continue;M gi=inv(ga);for(int i=0;i<q;i++)T[i]=mul(gi,S[i]);
      if(!fromset(T,g2)){bad++;continue;}int m=lookup(g2);if(m<0){bad++;continue;}uni(n,m);}
  }
  int *cnt=calloc(N,sizeof(int));for(int n=0;n<N;n++)cnt[find(n)]++;
  int nc=0;for(int n=0;n<N;n++)if(cnt[n]){nc++;printf("%d %d :",n,cnt[n]);for(int i=0;i<q;i++)printf(" %d",G[(size_t)n*q+i]);printf("\n");}
  fprintf(stderr,"N=%d classes=%d bad=%ld\n",N,nc,bad);
  return 0;
}
