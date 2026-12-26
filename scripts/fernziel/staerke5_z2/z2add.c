// z2add: additive Fassung (Z_2^add). Gegeben eine partielle Spreizmenge Sigma* = {sigma_j} (q-1 Matrizen,
// q = p^2; verborgene Klassen x=0 und y=0). Gesucht: 2x2-Matrizen C_j, sodass der F_p-Code
//   { (y - x sigma_j - t C_j)_j : x, y, t in F_p^2 }   (Dimension 6)
// nur Woerter != 0 mit hoechstens zwei Nullstellen hat; gleichwertig: jede Zeilenkombination
// (u C_j)_j, u != 0, ist ein Bogen der Form, d. h. ein 2-dimensionaler Raum von Boegen.
// Punkte: (x,t,y) mit t != 0, modulo F_p^* (t normiert); Klasse j mit C trifft (x,t, x sigma_j + t C).
// Bedingung: kein Punkt auf drei Klassen.  Normierung: C_1 = C_2 = 0 (Translationen), C_3 = I (GL(2,p)).
// Eingabe: Ausgabe von mkpair.py.  Aufruf: z2add [maxsol] [nodelimit]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXP 7
#define MAXQ 49
#define MAXC 2401
#define MAXR 392
#define MAXM 49
#define W ((MAXC+63)/64)
static int p,q,nc,R,m;
static int sig[MAXM][4];
static int rx[MAXR][2], rtt[MAXR];
static unsigned char cnt[MAXR*MAXQ];
static uint64_t domst[MAXM+1][MAXM][W];
static int asg[MAXM];
static short lst[MAXP+1][MAXQ][MAXQ]; // lst[tt][w][k]: Kandidaten C mit t C = w
static unsigned long long hist[64]; static int progress; static unsigned long long nodes,sols,maxsol,nodelimit; static int stopped;
static unsigned char xs[MAXR][MAXM][2]; static unsigned char tcv[MAXP+1][MAXC][2];

static inline int yof(int r,int j,int c){
  int tt=rtt[r]; int y1=xs[r][j][0]+tcv[tt][c][0]; if(y1>=p)y1-=p; int y2=xs[r][j][1]+tcv[tt][c][1]; if(y2>=p)y2-=p;
  return y1*p+y2;
}
static int place(int lvl,int j,int c){ // C_j = c; Domaenen in domst[lvl] (schon kopiert)
  asg[j]=c; int ok=1;
  for(int r=0;r<R;r++){
    int y=yof(r,j,c); int P=r*q+y;
    cnt[P]++;
    if(cnt[P]>=3) ok=0;
    if(cnt[P]==2 && ok){
      int tt=rtt[r];
      for(int k=0;k<m;k++){ if(asg[k]>=0) continue;
        int w1=(y/p)-xs[r][k][0]; if(w1<0)w1+=p;
        int w2=(y%p)-xs[r][k][1]; if(w2<0)w2+=p;
        short*L=lst[tt][w1*p+w2]; uint64_t*d=domst[lvl][k]; int any=0;
        for(int i=0;i<q;i++){int cc=L[i]; d[cc>>6]&=~(1ULL<<(cc&63));}
        for(int i=0;i<W;i++) if(d[i]){any=1;break;}
        if(!any) ok=0;
      }
    }
  }
  return ok;
}
static void unplace(int j,int c){ for(int r=0;r<R;r++) cnt[r*q+yof(r,j,c)]--; asg[j]=-1; }
static int popc(uint64_t*d){int s=0;for(int i=0;i<W;i++)s+=__builtin_popcountll(d[i]);return s;}
static int verify(void){ // unabhaengig: alle Tripel ueber Kerne pruefen, ueber alle (x,t) != 0 und y
  for(int x1=0;x1<p;x1++)for(int x2=0;x2<p;x2++)for(int t1=0;t1<p;t1++)for(int t2=0;t2<p;t2++){
    if(!x1&&!x2&&!t1&&!t2) continue;
    int h[MAXQ]={0};
    for(int j=0;j<m;j++){int c=asg[j];
      int c11=c/(p*p*p), c12=(c/(p*p))%p, c21=(c/p)%p, c22=c%p;
      int y1=(x1*sig[j][0]+x2*sig[j][2]+t1*c11+t2*c21)%p, y2=(x1*sig[j][1]+x2*sig[j][3]+t1*c12+t2*c22)%p;
      if(++h[y1*p+y2]>=3) return 0;}
  }
  return 1;
}
static void dfs(int lvl,int depth){
  if(stopped) return;
  hist[depth]++; nodes++; if(nodelimit&&nodes>nodelimit){stopped=1;return;}
  if(depth==m){ if(!verify()){fprintf(stderr,"VERIFY FAIL\n");exit(2);} sols++;
    if(sols<=4){printf("sol");for(int j=0;j<m;j++)printf(" %d",asg[j]);printf("\n");}
    if(maxsol&&sols>=maxsol)stopped=2; return; }
  int best=-1,bc=1<<30;
  for(int k=0;k<m;k++) if(asg[k]<0){int c=popc(domst[lvl][k]); if(c<bc){bc=c;best=k;}}
  if(bc==0) return;
  uint64_t dd[W]; memcpy(dd,domst[lvl][best],sizeof dd); int tot=popc(dd), idx=0;
  for(int i=0;i<W;i++) while(dd[i]){ int b=__builtin_ctzll(dd[i]); dd[i]&=dd[i]-1; int c=i*64+b;
    memcpy(domst[lvl+1],domst[lvl],sizeof(domst[0]));
    if(place(lvl+1,best,c)) dfs(lvl+1,depth+1);
    unplace(best,c);
    if(progress && depth==3){ idx++; fprintf(stderr,"  Zweig %d/%d nodes=%llu sols=%llu\n",idx,tot,nodes,sols); }
    if(stopped) return;
  }
}
int main(int argc,char**argv){
  maxsol=argc>1?strtoull(argv[1],0,10):0; progress=getenv("PROGRESS")!=0; nodelimit=argc>2?strtoull(argv[2],0,10):0;
  if(scanf("%d %d",&p,&m)!=2) return 1; q=p*p; nc=q*q; R=q*(p+1);
  for(int j=0;j<m;j++){int id; if(scanf("%d %d %d %d %d",&id,&sig[j][0],&sig[j][1],&sig[j][2],&sig[j][3])!=5) return 1;}
  for(int r=0;r<R;r++){int xi=r/(p+1); rx[r][0]=xi/p; rx[r][1]=xi%p; rtt[r]=r%(p+1);
    for(int j=0;j<m;j++){ xs[r][j][0]=(rx[r][0]*sig[j][0]+rx[r][1]*sig[j][2])%p; xs[r][j][1]=(rx[r][0]*sig[j][1]+rx[r][1]*sig[j][3])%p; } }
  for(int tt=0;tt<=p;tt++) for(int c=0;c<nc;c++){ int c11=c/(p*p*p), c12=(c/(p*p))%p, c21=(c/p)%p, c22=c%p; int t1,t2; if(tt<p){t1=1;t2=tt;}else{t1=0;t2=1;}
    tcv[tt][c][0]=(t1*c11+t2*c21)%p; tcv[tt][c][1]=(t1*c12+t2*c22)%p; }
  for(int tt=0;tt<=p;tt++){int fill[MAXQ]={0};
    for(int c=0;c<nc;c++){ int c11=c/(p*p*p), c12=(c/(p*p))%p, c21=(c/p)%p, c22=c%p; int t1,t2; if(tt<p){t1=1;t2=tt;}else{t1=0;t2=1;}
      int w=((t1*c11+t2*c21)%p)*p+(t1*c12+t2*c22)%p; lst[tt][w][fill[w]++]=c; } }
  for(int k=0;k<m;k++){asg[k]=-1; memset(domst[0][k],0,sizeof(domst[0][k])); for(int c=0;c<nc;c++) domst[0][k][c>>6]|=1ULL<<(c&63);}
  int I=1*p*p*p+0+0+1; // C = I: c11=1,c22=1
  memcpy(domst[1],domst[0],sizeof(domst[0]));
  int ok=place(1,0,0)&&1; memcpy(domst[2],domst[1],sizeof(domst[0])); ok=ok&&place(2,1,0);
  memcpy(domst[3],domst[2],sizeof(domst[0])); ok=ok&&place(3,2,I);
  if(ok) dfs(3,3);
  printf("depths");for(int i=0;i<=m;i++) if(hist[i]) printf(" %d:%llu",i,hist[i]); printf("\n");
  printf("sols=%llu nodes=%llu status=%s\n",sols,nodes,stopped==1?"limit":stopped==2?"stopped":"done");
  return 0;
}
