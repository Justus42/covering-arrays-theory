/* Simuliertes Abkuehlen: p-Mengen K = Graph(f) mit grossem, nicht kollinearem
   Kern Z. Nur C-Standardbibliothek, deterministische Seeds (eigener LCG).
   Ausgabe je Lauf: bestes b = min_L |Z \ L| bei M0 <= p-2, dazu f.
   Verifikation der Ausgabe erfolgt separat in Python (pruefe_kandidaten.py).
   Aufruf: anneal p seed steps runs */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXP 32
#define MAXN (MAXP*MAXP+MAXP+1)
static int p, NP, inv[MAXP];
static int pt[MAXN][3];
static int linepts[MAXN][MAXP+1];
static unsigned long long rs;
static unsigned rnd(void){ rs = rs*6364136223846793005ULL + 1442695040888963407ULL; return (unsigned)(rs>>33); }
static double urnd(void){ return (rnd() & 0xffffff) / (double)0x1000000; }
static void build(void){
  NP=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++){pt[NP][0]=1;pt[NP][1]=a;pt[NP][2]=b;NP++;}
  for(int b=0;b<p;b++){pt[NP][0]=0;pt[NP][1]=1;pt[NP][2]=b;NP++;}
  pt[NP][0]=0;pt[NP][1]=0;pt[NP][2]=1;NP++;
  for(int L=0;L<NP;L++){int c=0; for(int P=0;P<NP;P++){ if((pt[L][0]*pt[P][0]+pt[L][1]*pt[P][1]+pt[L][2]*pt[P][2])%p==0) linepts[L][c++]=P; }}
  inv[0]=0; for(int x=1;x<p;x++){int r=1;for(int e=0;e<p-2;e++)r=r*x%p;inv[x]=r;}
}
/* c[P] = Kollisionen; -1 fuer K-Punkte. Reihenfolge wie kern.points */
static void coll(const int *f, int *c){
  int seen[MAXP];
  int P=0;
  for(int a=0;a<p;a++)for(int b=0;b<p;b++,P++){
    if(b==f[a]){c[P]=-1;continue;}
    memset(seen,0,sizeof(int)*p); int d=0;
    for(int x=0;x<p;x++){ if(x==a)continue; int t=((f[x]-b+p)%p)*inv[(x-a+p)%p]%p; if(!seen[t]){seen[t]=1;d++;} }
    c[P]=p-1-d;
  }
  for(int m=0;m<p;m++,P++){ memset(seen,0,sizeof(int)*p); int d=0;
    for(int x=0;x<p;x++){int t=((f[x]-m*x)%p+p*p)%p; if(!seen[t]){seen[t]=1;d++;}}
    c[P]=p-d; }
  c[P]=0;
}
static double W[8]={1.0,0.125,0.015625,0.001953125,0,0,0,0};
static double soft(const int *c){
  double w[MAXN], tot=0, mx=0;
  for(int P=0;P<NP;P++){ w[P]= (c[P]<0||c[P]>3)?0.0:W[c[P]]; tot+=w[P]; }
  for(int L=0;L<NP;L++){ double s=0; for(int i=0;i<=p;i++) s+=w[linepts[L][i]]; if(s>mx)mx=s; }
  return tot-mx;
}
static int hardb(const int *c, int *nz){
  int n=0,mx=0; for(int P=0;P<NP;P++) if(c[P]==0) n++;
  for(int L=0;L<NP;L++){int s=0; for(int i=0;i<=p;i++) if(c[linepts[L][i]]==0) s++; if(s>mx)mx=s;}
  *nz=n; return n-mx;
}
static int M0(const int *c){ int mx=0; for(int L=0;L<NP;L++){int s=0; for(int i=0;i<=p;i++) if(c[linepts[L][i]]<0) s++; if(s>mx)mx=s;} return mx; }
int main(int argc,char**argv){
  p=atoi(argv[1]); unsigned long long seed=strtoull(argv[2],0,10); long steps=atol(argv[3]); int runs=atoi(argv[4]);
  build();
  int f[MAXP], bf[MAXP], c[MAXN]; int gb=-1, gnz=0, gm=0;
  for(int r=0;r<runs;r++){
    rs = seed*1000003ULL + r;
    for(int x=0;x<p;x++) f[x]=rnd()%p;
    coll(f,c); double cur=soft(c);
    for(long s=0;s<steps;s++){
      double T=0.6*(1.0-(double)s/steps)+1e-3;
      int x=rnd()%p, old=f[x]; f[x]=rnd()%p; if(f[x]==old) continue;
      coll(f,c); double nw=soft(c);
      if(nw>=cur || urnd()<exp((nw-cur)/T)){
        cur=nw; int nz; int b=hardb(c,&nz);
        if(b>gb){ int m=M0(c); if(m<=p-2){ gb=b; gnz=nz; gm=m; memcpy(bf,f,sizeof(int)*p);} }
      } else f[x]=old;
    }
  }
  printf("p=%d seed=%llu b=%d nZ=%d M0=%d f=",p,seed,gb,gnz,gm);
  for(int x=0;x<p;x++) printf("%d%c",bf[x],x==p-1?'\n':',');
  return 0;
}
