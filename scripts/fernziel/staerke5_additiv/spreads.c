// Enumerate all normalized spread sets of 2x2 matrices over F_p (p prime):
// sets S of q=p^2 matrices with 0, I in S and all differences invertible.
// A matrix is [v ; g(v)] with first row v, second row g(v); first rows are a bijection.
// Output: one line per spread set: g(v) index for v=0..q-1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXQ 49
static int p,q;
static uint64_t compat[MAXQ][MAXQ][MAXQ]; // compat[v][a][w] = mask of b allowed for w
static int g[MAXQ];
static unsigned long long nsol=0,nodes=0;
static FILE*out;
static void dfs(uint64_t dom[], int nassigned){
  nodes++;
  if(nassigned==q){ nsol++; for(int v=0;v<q;v++) fprintf(out,"%d%c",g[v],v==q-1?'\n':' '); return; }
  int best=-1,bc=1000;
  for(int v=0;v<q;v++) if(g[v]<0){ int c=__builtin_popcountll(dom[v]); if(c<bc){bc=c;best=v;} }
  if(bc==0) return;
  uint64_t d=dom[best];
  uint64_t nd[MAXQ];
  while(d){ int a=__builtin_ctzll(d); d&=d-1;
    int ok=1;
    for(int w=0;w<q;w++){ if(g[w]<0 && w!=best){ nd[w]=dom[w]&compat[best][a][w]; if(!nd[w]){ok=0;break;} } else nd[w]=dom[w]; }
    if(!ok) continue;
    g[best]=a; dfs(nd,nassigned+1); g[best]=-1;
  }
}
int main(int argc,char**argv){
  p=atoi(argv[1]); q=p*p; out=fopen(argv[2],"w");
  for(int v=0;v<q;v++)for(int a=0;a<q;a++)for(int w=0;w<q;w++){
    uint64_t m=0;
    if(w!=v) for(int b=0;b<q;b++){
      int d1=((v/p)-(w/p)+p)%p, d2=((v%p)-(w%p)+p)%p, e1=((a/p)-(b/p)+p)%p, e2=((a%p)-(b%p)+p)%p;
      if((d1*e2-d2*e1)%p!=0) m|=1ULL<<b;
    }
    compat[v][a][w]=m;
  }
  uint64_t dom[MAXQ]; for(int v=0;v<q;v++){dom[v]=(q==64)?~0ULL:((1ULL<<q)-1); g[v]=-1;}
  // g(0)=0, g((1,0))=(0,1)
  int v0=0,a0=0, v1=p, a1=1;
  g[v0]=a0; for(int w=0;w<q;w++) if(g[w]<0) dom[w]&=compat[v0][a0][w];
  g[v1]=a1; for(int w=0;w<q;w++) if(g[w]<0) dom[w]&=compat[v1][a1][w];
  dfs(dom,2);
  fprintf(stderr,"p=%d solutions=%llu nodes=%llu\n",p,nsol,nodes);
  fclose(out); return 0;
}
