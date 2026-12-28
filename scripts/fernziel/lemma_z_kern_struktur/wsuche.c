/* Suche nach W-Schichten zu gegebenem K: W in F_p^3, |W| = p+d,
   (B) jede Sekantenform nimmt auf W alle p Werte an, (G) keine Differenz in
   einer K-Richtung. Simuliertes Abkuehlen auf der Verletzungszahl.
   Eingabe (stdin): p d steps runs seed, dann p Zeilen K-Punkte (3 Koordinaten).
   Ausgabe: jede gefundene Schicht als Zeile "W x y z x y z ...".
   Pruefung und tau erfolgen unabhaengig in Python (wschicht.py). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int p,d,n,K[64][3],nsec,sec[4096][3],isK[8192];
static unsigned long long rs;
static unsigned rnd(void){ rs=rs*6364136223846793005ULL+1442695040888963407ULL; return (unsigned)(rs>>33);}
static double urnd(void){ return (rnd()&0xffffff)/(double)0x1000000; }
static int pidx(int a,int b,int c){ /* normierter Projektivpunkt -> Index */
  int v[3]={a,b,c}, i, inv=0;
  for(i=0;i<3;i++) if(v[i]%p) break;
  if(i==3) return -1;
  for(int x=1;x<p;x++) if((v[i]*x)%p==1){inv=x;break;}
  for(int j=0;j<3;j++) v[j]=v[j]*inv%p;
  return (v[0]*p+v[1])*p+v[2];
}
static int W[64][3];
static int cost(void){
  int c=0, seen[64];
  for(int s=0;s<nsec;s++){ memset(seen,0,sizeof(int)*p); int k=0;
    for(int i=0;i<n;i++){ int v=(sec[s][0]*W[i][0]+sec[s][1]*W[i][1]+sec[s][2]*W[i][2])%p; if(!seen[v]){seen[v]=1;k++;} }
    c+=p-k; }
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){
    int a=(W[i][0]-W[j][0]+p)%p,b=(W[i][1]-W[j][1]+p)%p,cc=(W[i][2]-W[j][2]+p)%p;
    int id=pidx(a,b,cc); if(id<0||isK[id]) c+=2; }
  return c;
}
int main(void){
  long steps; int runs; unsigned long long seed;
  if(scanf("%d %d %ld %d %llu",&p,&d,&steps,&runs,&seed)!=5) return 1;
  n=p+d;
  for(int i=0;i<p;i++){ if(scanf("%d %d %d",&K[i][0],&K[i][1],&K[i][2])!=3) return 1; isK[pidx(K[i][0],K[i][1],K[i][2])]=1; }
  static int have[8192]; nsec=0;
  for(int i=0;i<p;i++) for(int j=i+1;j<p;j++){
    int a=K[i][1]*K[j][2]-K[i][2]*K[j][1], b=K[i][2]*K[j][0]-K[i][0]*K[j][2], c=K[i][0]*K[j][1]-K[i][1]*K[j][0];
    a=((a%p)+p)%p; b=((b%p)+p)%p; c=((c%p)+p)%p;
    int id=pidx(a,b,c); if(!have[id]){ have[id]=1; int t=id; sec[nsec][2]=t%p; t/=p; sec[nsec][1]=t%p; sec[nsec][0]=t/p; nsec++; } }
  for(int r=0;r<runs;r++){
    rs=seed*7919ULL+r;
    for(int i=0;i<n;i++) for(int j=0;j<3;j++) W[i][j]=rnd()%p;
    int cur=cost();
    for(long s=0;s<steps && cur>0;s++){
      double T=1.5*(1.0-(double)s/steps)+0.05;
      int i=rnd()%n, o[3]; memcpy(o,W[i],sizeof o);
      for(int j=0;j<3;j++) W[i][j]=rnd()%p;
      int nw=cost();
      if(nw<=cur || urnd()<exp((cur-nw)/T)) cur=nw; else memcpy(W[i],o,sizeof o);
    }
    if(cur==0){ printf("W"); for(int i=0;i<n;i++) printf(" %d %d %d",W[i][0],W[i][1],W[i][2]); printf("\n"); }
  }
  return 0;
}
