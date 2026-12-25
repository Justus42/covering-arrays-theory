// Independent check: order of the linear stabilizer in GL(4,p) of each spread-class representative,
// counted as #{(ordered triple (A,B,C) of components, P in GL(2,p)) : renorm(S;A,B,C)^P = S}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXQ 49
#define MAXC 50
static int p,q;
typedef struct{int a,b,c,d;}M;
static inline int md(int x){x%=p;if(x<0)x+=p;return x;}
static M mmul(M x,M y){M r={md(x.a*y.a+x.b*y.c),md(x.a*y.b+x.b*y.d),md(x.c*y.a+x.d*y.c),md(x.c*y.b+x.d*y.d)};return r;}
static int inv1(int x){for(int i=1;i<p;i++)if(md(i*x)==1)return i;return 0;}
static int mdet(M x){return md(x.a*x.d-x.b*x.c);}
static M minv(M x){int di=inv1(mdet(x));M r={md(x.d*di),md(-x.b*di),md(-x.c*di),md(x.a*di)};return r;}
static M msub(M x,M y){M r={md(x.a-y.a),md(x.b-y.b),md(x.c-y.c),md(x.d-y.d)};return r;}
int main(int argc,char**argv){p=atoi(argv[1]);q=p*p;int id,sz;char colon[4];
  static M GLs[20000];int nGL=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++)for(int d=0;d<p;d++){M X={a,b,c,d};if(mdet(X))GLs[nGL++]=X;}
  long long total=0;long long mass=0;
  while(scanf("%d %d %3s",&id,&sz,colon)==3){int g[MAXQ];for(int v=0;v<q;v++)if(scanf("%d",&g[v])!=1)return 1;
    long long cnt=0;
    for(int A=0;A<=q;A++)for(int B=0;B<=q;B++){if(B==A)continue;
      M S[MAXC];int isinf[MAXC];for(int v=0;v<q;v++){S[v]=(M){v/p,v%p,g[v]/p,g[v]%p};isinf[v]=0;}isinf[q]=1;S[q]=(M){0,0,0,0};
      if(A!=q){M al=S[A];for(int c=0;c<=q;c++){if(c==A)isinf[c]=1;else if(isinf[c]){isinf[c]=0;S[c]=(M){0,0,0,0};}else S[c]=minv(msub(S[c],al));}}
      M be=S[B];for(int c=0;c<=q;c++)if(!isinf[c])S[c]=msub(S[c],be);
      for(int C=0;C<=q;C++){if(C==A||C==B)continue;M gi=minv(S[C]);M T[MAXC];int nt=0;for(int c=0;c<=q;c++)if(!isinf[c])T[nt++]=mmul(gi,S[c]);
        for(int k=0;k<nGL;k++){M P=GLs[k],Pi=minv(P);int ok=1;
          for(int i=0;i<nt;i++){M X=mmul(mmul(P,T[i]),Pi);if(g[X.a*p+X.b]!=X.c*p+X.d){ok=0;break;}}
          cnt+=ok;}}}
    long long GL4=1;{long long qq=1;for(int i=0;i<4;i++)qq*=p;long long t=1;for(int i=0;i<4;i++){GL4*=(qq-t);t*=p;}}
    long long ntrip=(long long)(q+1)*q*(q-1); // ordered triples of components
    // number of ordered triples of pairwise skew lines in PG(3,p)
    long long nlines=(long long)(p*p+1)*(p*p+p+1), n2=(long long)p*p*p*p, n3=(long long)(p*p-1)*(p*p-p);
    long long expect=GL4/(nlines*n2*n3/ntrip); // = |GL(4,p)|*ntrip/(nlines*n2*n3)
    printf("class %d size=%d stab=%lld size*stab=%lld expected=%lld %s\n",id,sz,cnt,(long long)sz*cnt,expect,(long long)sz*cnt==expect?"OK":"MISMATCH");
    total+=sz;
  }
  printf("total normalized spread sets in classes: %lld\n",total);return 0;}
