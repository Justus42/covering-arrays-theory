// Second, independent implementation of the arc count for order 27 (spread set of 3x3 matrices over F_3).
// Explicit point sets, usage counter per point, no homothety reduction, no orbit reduction.
// usage: check2_27 a b [maxl3]  < "g0 ... g26"  -> arcs of the form modulo translations for the pair {a,b}
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define Q 27
#define NC 28
#define NP 729
static int comp[NC][Q],lab[NC][NP],pts[NC][Q][Q];static unsigned char usage[NP];static int vis[NC],nvis;static char used[NC];
static unsigned long long cnt,nodes;
static int addp(int a,int b){int r=0,m=1;for(int i=0;i<6;i++){r+=(((a/m)%3+(b/m)%3)%3)*m;m*=3;}return r;}
static int feasible(int c,int l){for(int k=0;k<Q;k++)if(usage[pts[c][l][k]]>=2)return 0;return 1;}
static void rec(int left){nodes++;if(!left){cnt++;return;}
  int best=-1,bn=1000;for(int i=0;i<nvis;i++){int c=vis[i];if(used[c])continue;int n=0;for(int l=0;l<Q;l++)n+=feasible(c,l);if(n<bn){bn=n;best=c;}if(!n)return;}
  used[best]=1;for(int l=0;l<Q;l++){if(!feasible(best,l))continue;for(int k=0;k<Q;k++)usage[pts[best][l][k]]++;rec(left-1);for(int k=0;k<Q;k++)usage[pts[best][l][k]]--;}used[best]=0;}
int main(int argc,char**argv){int A=atoi(argv[1]),B=atoi(argv[2]);int maxl3=argc>3?atoi(argv[3]):1000;int g[Q];
  while(1){int ok=1;for(int v=0;v<Q;v++)if(scanf("%d",&g[v])!=1){ok=0;break;}if(!ok)break;
    for(int v=0;v<Q;v++){int rows[3]={v,g[v]/27,g[v]%27};int m[3][3];for(int i=0;i<3;i++){m[i][0]=rows[i]/9;m[i][1]=(rows[i]/3)%3;m[i][2]=rows[i]%3;}
      int n=0;for(int xi=0;xi<27;xi++){int x[3]={xi/9,(xi/3)%3,xi%3};int y[3];for(int j=0;j<3;j++)y[j]=(x[0]*m[0][j]+x[1]*m[1][j]+x[2]*m[2][j])%3;comp[v][n++]=xi*27+y[0]*9+y[1]*3+y[2];}}
    for(int yi=0;yi<27;yi++)comp[Q][yi]=yi;
    static int owner[NP];for(int i=0;i<NP;i++)owner[i]=-1;
    for(int c=0;c<NC;c++)for(int k=0;k<Q;k++){int pt=comp[c][k];if(!pt)continue;if(owner[pt]>=0){printf("NOT A SPREAD\n");return 1;}owner[pt]=c;}
    for(int i=1;i<NP;i++)if(owner[i]<0){printf("NOT A SPREAD\n");return 1;}
    for(int c=0;c<NC;c++){for(int i=0;i<NP;i++)lab[c][i]=-1;int nl=0;for(int i=0;i<NP;i++){if(lab[c][i]>=0)continue;for(int k=0;k<Q;k++){int pt=addp(i,comp[c][k]);lab[c][pt]=nl;pts[c][nl][k]=pt;}nl++;}if(nl!=Q)return 1;}
    nvis=0;for(int c=0;c<NC;c++)if(c!=A&&c!=B)vis[nvis++]=c;memset(usage,0,sizeof usage);memset(used,0,sizeof used);
    int c1=vis[0],c2=vis[1],c3=vis[2];int l1=lab[c1][0],l2=lab[c2][0];for(int k=0;k<Q;k++){usage[pts[c1][l1][k]]++;usage[pts[c2][l2][k]]++;}used[c1]=used[c2]=1;
    unsigned long long total=0,tn=0;int done=0;
    for(int l3=0;l3<Q&&done<maxl3;l3++){if(l3==lab[c3][0])continue;if(!feasible(c3,l3))continue;for(int k=0;k<Q;k++)usage[pts[c3][l3][k]]++;used[c3]=1;cnt=0;nodes=0;rec(nvis-3);total+=cnt;tn+=nodes;printf(" l3=%d: %llu\n",l3,cnt);fflush(stdout);used[c3]=0;for(int k=0;k<Q;k++)usage[pts[c3][l3][k]]--;done++;}
    printf("pair %d %d arcs_mod_translations=%llu (over %d third lines) nodes=%llu\n",A,B,total,done,tn);fflush(stdout);}
  return 0;}
