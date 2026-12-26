// rank1: Rang-1-Fall des Kernproblems (HK): c_m(u) = f(m) omega(u).
// Gesucht f: M -> F_q (M Teilmenge von F_q \ F_p), sodass {(m,f(m))} ein Bogen ist und kein Punkt der
// Baer-Teilgeraden b = {(m0,0): m0 in F_p} u {H_inf} auf einer Sekante liegt, d.h.
//   f injektiv und fuer jedes m0 in F_p: m -> f(m)/(m-m0) injektiv.
// Eingabe: 'p k' und k Paare 'a b' (m = a + b theta, theta^2 = n Nichtquadrat, b != 0).
// Aufruf: rank1 [maxsol] [nodelimit].  Normierung: keine (vollstaendige Suche ueber F_q^k mit Vorwaertspruefung),
// ausser Skalierung f -> a f (erstes f(m) in {0,1}).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MQ 49
static int p,q,n_,k; static int ms[MQ]; static int fa[MQ][MQ],fm[MQ][MQ],fn[MQ],fi[MQ];
static int f[MQ]; static unsigned char dom[MQ+1][MQ][MQ]; // dom[L][j][v]
static unsigned long long nodes,sols,maxsol,lim; static int stop;
static int el(int a,int b){return a*p+b;}
static void field(void){ for(int a=0;a<q;a++)for(int b=0;b<q;b++){ int a0=a/p,a1=a%p,b0=b/p,b1=b%p;
  fa[a][b]=el((a0+b0)%p,(a1+b1)%p); fm[a][b]=el((a0*b0+n_*a1*b1)%p,(a0*b1+a1*b0)%p);}
  for(int a=0;a<q;a++){ fn[a]=el((p-a/p)%p,(p-a%p)%p); fi[a]=-1; for(int b=0;b<q;b++) if(fm[a][b]==el(1,0)) fi[a]=b; } }
static int sub(int a,int b){return fa[a][fn[b]];}
static int asg[MQ];
// Verletzt das Paar (i:vi, j:vj) mit Tripel/Sekantenbedingung? Tripel separat.
static int pairbad(int i,int vi,int j,int vj){
  if(vi==vj) return 1;                           // H_inf auf Sekante (waagrecht)
  for(int m0=0;m0<p;m0++){ int d1=sub(ms[i],el(m0,0)), d2=sub(ms[j],el(m0,0));
    if(fm[vi][d2]==fm[vj][d1]) return 1; }        // f(i)/(m_i-m0) == f(j)/(m_j-m0)
  return 0; }
static int coll(int i,int vi,int j,int vj,int l,int vl){ // (m,f) kollinear?
  int a=fm[sub(ms[j],ms[i])][sub(vl,vi)], b=fm[sub(ms[l],ms[i])][sub(vj,vi)]; return a==b; }
static void dfs(int L,int depth){
  if(stop) return; nodes++; if(lim&&nodes>lim){stop=2;return;}
  if(depth==k){ sols++; if(sols<=3){printf("sol");for(int j=0;j<k;j++)printf(" %d",asg[j]);printf("\n");} if(sols>=maxsol) stop=1; return; }
  int best=-1,bc=1<<30; for(int j=0;j<k;j++) if(asg[j]<0){ int c=0; for(int v=0;v<q;v++) c+=dom[L][j][v]; if(c<bc){bc=c;best=j;} }
  if(bc==0) return;
  for(int v=0;v<q;v++) if(dom[L][best][v]){
    if(depth==0 && v>el(1,0) ) continue; // Skalierung: erstes f in {0,1}
    if(depth==0 && v!=0 && v!=el(1,0)) continue;
    asg[best]=v; memcpy(dom[L+1],dom[L],sizeof(dom[0])); int ok=1;
    for(int j=0;j<k&&ok;j++) if(asg[j]<0){ int c=0;
      for(int w=0;w<q;w++) if(dom[L+1][j][w]){
        int bad=pairbad(best,v,j,w);
        for(int l=0;l<k&&!bad;l++) if(asg[l]>=0&&l!=best) bad=coll(best,v,l,asg[l],j,w);
        if(bad) dom[L+1][j][w]=0; else c++; }
      if(!c) ok=0; }
    if(ok) dfs(L+1,depth+1);
    asg[best]=-1; if(stop) return; }
}
int main(int argc,char**argv){
  maxsol=argc>1?atoll(argv[1]):1; lim=argc>2?atoll(argv[2]):0;
  if(scanf("%d %d",&p,&k)!=2) return 1; q=p*p; for(n_=2;n_<p;n_++){int x=1;for(int e=0;e<(p-1)/2;e++)x=x*n_%p; if(x==p-1)break;}
  field(); for(int j=0;j<k;j++){int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; ms[j]=el(a,b); asg[j]=-1;}
  memset(dom[0],1,sizeof(dom[0]));
  dfs(0,0);
  printf("sols=%llu nodes=%llu status=%s\n",sols,nodes,stop==2?"limit":(stop==1?"stopped":"done")); return 0; }
