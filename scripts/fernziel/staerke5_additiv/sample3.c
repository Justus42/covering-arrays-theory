// Enumerate normalized spread sets of 3x3 matrices over F_3 (27 matrices incl. 0 and I, differences invertible).
// Matrix = rows (v, r2, r3); first rows bijective to F_3^3; value index a = r2*27+r3 in 0..728.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#define Q 27
#define NV 729
#define W 12
typedef struct{uint64_t w[W];}BS;
static BS T[Q][NV]; // T[delta][a] = set of b with det[delta; a-b] != 0
static int g[Q];
static unsigned long long nsol=0,nodes=0;static FILE*out;static time_t t0;static long tlimit;
static void dec(int v,int*x){x[0]=v/9;x[1]=(v/3)%3;x[2]=v%3;}
static int det3(const int*a,const int*b,const int*c){int d=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);d%=3;if(d<0)d+=3;return d;}
static inline int pc(const BS*s){int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(s->w[i]);return c;}
static int subv(int v,int w){int x[3],y[3];dec(v,x);dec(w,y);return ((x[0]-y[0]+3)%3)*9+((x[1]-y[1]+3)%3)*3+((x[2]-y[2]+3)%3);}
static int subtab[Q][Q];
static int perm[NV];static int found;static unsigned long long ncap;
static void dfs(BS dom[],int nass){
  if(found||nodes>ncap)return;
  nodes++;
  if(nass==Q){nsol++;found=1;for(int v=0;v<Q;v++)fprintf(out,"%d%c",g[v],v==Q-1?'\n':' ');return;}
  int best=-1,bc=100000;int off=rand()%Q;for(int vv=0;vv<Q;vv++){int v=(vv+off)%Q;if(g[v]<0){int c=pc(&dom[v]);if(c<bc){bc=c;best=v;}}}
  if(bc==0)return;
  BS nd[Q];
  for(int ai=0;ai<NV;ai++){int a=perm[ai];if(found||nodes>ncap)return;if(!((dom[best].w[a>>6]>>(a&63))&1))continue;
    int ok=1;
    for(int w=0;w<Q;w++){if(g[w]<0&&w!=best){const BS*t=&T[subtab[best][w]][a];int nz=0;for(int i=0;i<W;i++){nd[w].w[i]=dom[w].w[i]&t->w[i];nz|=(nd[w].w[i]!=0);}if(!nz){ok=0;break;}}}
    if(!ok)continue;
    g[best]=a;dfs(nd,nass+1);g[best]=-1;}
}
int main(int argc,char**argv){out=fopen(argv[1],"w");tlimit=argc>2?atol(argv[2]):0;t0=time(NULL);
  for(int v=0;v<Q;v++)for(int w=0;w<Q;w++)subtab[v][w]=subv(v,w);
  for(int d=1;d<Q;d++)for(int a=0;a<NV;a++){memset(&T[d][a],0,sizeof(BS));int dv[3];dec(d,dv);
    for(int b=0;b<NV;b++){int a2[3],a3[3],b2[3],b3[3];dec(a/27,a2);dec(a%27,a3);dec(b/27,b2);dec(b%27,b3);int e2[3],e3[3];for(int i=0;i<3;i++){e2[i]=(a2[i]-b2[i]+3)%3;e3[i]=(a3[i]-b3[i]+3)%3;}
      if(det3(dv,e2,e3))T[d][a].w[b>>6]|=1ULL<<(b&63);}}
  BS dom[Q];for(int v=0;v<Q;v++){g[v]=-1;memset(&dom[v],0,sizeof(BS));for(int b=0;b<NV;b++)dom[v].w[b>>6]|=1ULL<<(b&63);}
  // g(0)=0 ; g(e1=(1,0,0) index 9) = (e2,e3) = (3, 1) -> 3*27+1
  int v0=0,a0=0,v1=9,a1=3*27+1;
  g[v0]=a0;for(int w=0;w<Q;w++)if(g[w]<0){const BS*t=&T[subtab[v0][w]][a0];for(int i=0;i<W;i++)dom[w].w[i]&=t->w[i];}
  g[v1]=a1;for(int w=0;w<Q;w++)if(g[w]<0){const BS*t=&T[subtab[v1][w]][a1];for(int i=0;i<W;i++)dom[w].w[i]&=t->w[i];}
  int nsamp=atoi(argv[3]);srand(atoi(argv[4]));BS dom0[Q];memcpy(dom0,dom,sizeof dom);
  for(int it=0;it<nsamp;it++){for(int i=0;i<NV;i++)perm[i]=i;for(int i=NV-1;i>0;i--){int j=rand()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
    found=0;nodes=0;ncap=2000000;memcpy(dom,dom0,sizeof dom);for(int v=0;v<Q;v++)if(v!=v0&&v!=v1)g[v]=-1;dfs(dom,2);}
  fprintf(stderr,"solutions=%llu nodes=%llu time=%lds\n",nsol,nodes,(long)(time(NULL)-t0));fclose(out);return 0;}
