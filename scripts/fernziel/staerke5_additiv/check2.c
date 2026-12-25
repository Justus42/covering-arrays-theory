// Second, independent implementation of the arc count (order p^2, spread set of 2x2 matrices).
// Differences to arcs.c: components and lines are built as explicit point sets (cosets found by labelling),
// the spread property is verified, the search keeps a usage counter per point (each point on at most two
// chosen lines), no homothety reduction, no orbit reduction.
// usage: check2 p a b   < "id size : g..."   -> number of arcs of the form modulo translations for pair {a,b}
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXQ 49
#define MAXC 50
#define MAXP (MAXQ*MAXQ)
static int p,q,NP;
static int comp[MAXC][MAXQ];            // points of the component (as indices)
static int lab[MAXC][MAXP];             // coset label of each point per class
static int pts[MAXC][MAXQ][MAXQ];       // points of each line
static unsigned char usage[MAXP];
static int vis[MAXC],nvis;static char used[MAXC];
static unsigned long long cnt,nodes;
static int enc(int x1,int x2,int y1,int y2){return ((x1*p+x2)*p+y1)*p+y2;}
static int addp(int a,int b){int r=0,m=1;for(int i=0;i<4;i++){r+=(((a/m)%p+(b/m)%p)%p)*m;m*=p;}return r;}
static int feasible(int c,int l){for(int k=0;k<q;k++)if(usage[pts[c][l][k]]>=2)return 0;return 1;}
static void rec(int left){nodes++;if(!left){cnt++;return;}
  int best=-1,bn=1000;for(int i=0;i<nvis;i++){int c=vis[i];if(used[c])continue;int n=0;for(int l=0;l<q;l++)n+=feasible(c,l);if(n<bn){bn=n;best=c;}if(!n)return;}
  used[best]=1;
  for(int l=0;l<q;l++){if(!feasible(best,l))continue;for(int k=0;k<q;k++)usage[pts[best][l][k]]++;rec(left-1);for(int k=0;k<q;k++)usage[pts[best][l][k]]--;}
  used[best]=0;}
int main(int argc,char**argv){p=atoi(argv[1]);q=p*p;NP=q*q;int A=atoi(argv[2]),B=atoi(argv[3]);int id,sz;char colon[4];
  while(scanf("%d %d %3s",&id,&sz,colon)==3){int g[MAXQ];for(int v=0;v<q;v++)if(scanf("%d",&g[v])!=1)return 1;
    for(int v=0;v<q;v++){int a=v/p,b=v%p,c=g[v]/p,d=g[v]%p;int n=0;for(int x1=0;x1<p;x1++)for(int x2=0;x2<p;x2++)comp[v][n++]=enc(x1,x2,(x1*a+x2*c)%p,(x1*b+x2*d)%p);}
    {int n=0;for(int y1=0;y1<p;y1++)for(int y2=0;y2<p;y2++)comp[q][n++]=enc(0,0,y1,y2);}
    static int owner[MAXP];for(int i=0;i<NP;i++)owner[i]=-1;
    for(int c=0;c<=q;c++)for(int k=0;k<q;k++){int pt=comp[c][k];if(pt==0)continue;if(owner[pt]>=0){printf("NOT A SPREAD\n");return 1;}owner[pt]=c;}
    for(int i=1;i<NP;i++)if(owner[i]<0){printf("NOT A SPREAD (uncovered)\n");return 1;}
    for(int c=0;c<=q;c++){for(int i=0;i<NP;i++)lab[c][i]=-1;int nl=0;for(int i=0;i<NP;i++){if(lab[c][i]>=0)continue;for(int k=0;k<q;k++){int pt=addp(i,comp[c][k]);lab[c][pt]=nl;pts[c][nl][k]=pt;}nl++;}if(nl!=q){printf("line count error\n");return 1;}}
    nvis=0;for(int c=0;c<=q;c++)if(c!=A&&c!=B)vis[nvis++]=c;
    memset(usage,0,sizeof usage);memset(used,0,sizeof used);
    int c1=vis[0],c2=vis[1],c3=vis[2];int l1=lab[c1][0],l2=lab[c2][0];
    for(int k=0;k<q;k++){usage[pts[c1][l1][k]]++;usage[pts[c2][l2][k]]++;}used[c1]=used[c2]=1;
    unsigned long long total=0;unsigned long long tn=0;
    for(int l3=0;l3<q;l3++){if(l3==lab[c3][0])continue;if(!feasible(c3,l3))continue;
      for(int k=0;k<q;k++)usage[pts[c3][l3][k]]++;used[c3]=1;cnt=0;nodes=0;rec(nvis-3);total+=cnt;tn+=nodes;used[c3]=0;for(int k=0;k<q;k++)usage[pts[c3][l3][k]]--;}
    printf("class %d pair %d %d arcs_mod_translations=%llu nodes=%llu\n",id,A,B,total,tn);fflush(stdout);}
  return 0;}
