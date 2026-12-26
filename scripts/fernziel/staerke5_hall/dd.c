// dd: Matrixbogen-Suche (Lemma DD) ueber einer partiellen Spreizmenge, unabhaengig von z2add.c.
// Gegeben Klassen j mit Matrizen sigma_j (S_j = {y = x sigma_j}; verborgen: x=0, y=0).
// Gesucht C_j in M_2(F_p), sodass kein Punkt (x,t,y), t != 0, auf drei Klassen liegt,
// wobei Klasse j durch (x,t,y) geht genau wenn y = x sigma_j + t C_j.
// Normierung: die ersten drei aktiven Klassen C = 0, 0, I.
// Eingabe (stdin): 'p m', m Zeilen 'id typ m11 m12 m21 m22'; danach optional 'k' und k Indizes (aktive Teilmenge,
// Reihenfolge = Normierung + feste Reihenfolge bei ORDER=fixed).
// Aufruf: dd [maxsol] [nodelimit].  Ausgabe: Tiefenhistogramm, Loesungszahl, Status.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MP 7
#define MQ 49
#define MC 2401
#define MW ((MC+63)/64)
#define MM 50
static int p,q,nc,m,np_;          // np_ = Zahl der (x,[t])-Paare
static int sg[MM][4]; static char ty[MM];
static int act[MM],na;            // aktive Klassen (Indizes in sg)
static int px[MQ*(MP+1)],pt[MQ*(MP+1)][2];
static unsigned char *cnt;        // cnt[r*q+y]
static int xsig[MQ*(MP+1)][MM];   // x sigma_j als Index 0..q-1
static int tc[MP+1][MC];          // t C als Index, t-Vertreter tt
static int byw[MP+1][MQ][MQ];     // C mit t C = w
static uint64_t dom[MM+1][MM][MW];
static int asg[MM],fixedorder; static unsigned long long nodes,sols,maxsol,lim,hist[MM+2]; static int stop;
static int deadcnt[MM]; static unsigned long long brty[MM+2][2], deadty[MM+2][2]; static int curdepth;           // wie oft Klasse k (aktiver Index) zuerst leer wurde
static int vadd(int a,int b){return ((a/p+b/p)%p)*p+(a%p+b%p)%p;}
static int vsub(int a,int b){return ((a/p-b/p+p)%p)*p+(a%p-b%p+p)%p;}
static int place(int L,int k,int c){ // aktive Klasse k bekommt C = c
  asg[k]=c; int ok=1;
  for(int r=0;r<np_;r++){
    int j=act[k]; int y=vadd(xsig[r][j],tc[r%(p+1)][c]); int P=r*q+y;
    if(++cnt[P]>=3) ok=0;
    if(cnt[P]==2 && ok){
      for(int l=0;l<na;l++){ if(asg[l]>=0) continue;
        int w=vsub(y,xsig[r][act[l]]); int*Lst=byw[r%(p+1)][w]; uint64_t*d=dom[L][l];
        for(int i=0;i<q;i++){int cc=Lst[i]; d[cc>>6]&=~(1ULL<<(cc&63));}
        int any=0; for(int i=0;i<MW;i++) if(d[i]){any=1;break;}
        if(!any){ ok=0; deadcnt[l]++; deadty[curdepth][ty[act[l]]=='d']++; break; }
      }
    }
  }
  return ok;
}
static void unplace(int k,int c){ int j=act[k]; for(int r=0;r<np_;r++) cnt[r*q+vadd(xsig[r][j],tc[r%(p+1)][c])]--; asg[k]=-1; }
static int pc(uint64_t*d){int s=0;for(int i=0;i<MW;i++)s+=__builtin_popcountll(d[i]);return s;}
static int check(void){ // unabhaengige Pruefung ueber alle (x,t) != 0, nicht normiert
  for(int x=0;x<q;x++)for(int t=0;t<q;t++){ if(!x&&!t) continue; int h[MQ]={0};
    for(int k=0;k<na;k++){ int j=act[k],c=asg[k]; int x1=x/p,x2=x%p,t1=t/p,t2=t%p;
      int c11=c/(p*p*p),c12=(c/(p*p))%p,c21=(c/p)%p,c22=c%p;
      int y1=(x1*sg[j][0]+x2*sg[j][2]+t1*c11+t2*c21)%p, y2=(x1*sg[j][1]+x2*sg[j][3]+t1*c12+t2*c22)%p;
      if(++h[y1*p+y2]>=3) return 0; } }
  return 1;
}
static void dfs(int L,int depth){
  if(stop) return; nodes++; hist[depth]++; if(lim&&nodes>lim){stop=1;return;}
  if(depth==na){ if(!check()){fprintf(stderr,"CHECK FAIL\n");exit(2);} sols++;
    if(sols<=2){printf("sol");for(int k=0;k<na;k++)printf(" %d:%d",act[k],asg[k]);printf("\n");}
    if(maxsol&&sols>=maxsol) stop=2; return; }
  int best=-1,bc=1<<30;
  if(fixedorder){ for(int k=0;k<na;k++) if(asg[k]<0){best=k;bc=pc(dom[L][k]);break;} }
  else for(int k=0;k<na;k++) if(asg[k]<0){int c=pc(dom[L][k]); if(c<bc){bc=c;best=k;}}
  if(bc==0) return;
  brty[depth][ty[act[best]]=='d']++; curdepth=depth+1;
  uint64_t dd[MW]; memcpy(dd,dom[L][best],sizeof dd);
  for(int i=0;i<MW;i++) while(dd[i]){ int b=__builtin_ctzll(dd[i]); dd[i]&=dd[i]-1; int c=i*64+b;
    memcpy(dom[L+1],dom[L],sizeof(dom[0]));
    if(place(L+1,best,c)) dfs(L+1,depth+1);
    unplace(best,c); if(stop) return; }
}
int main(int argc,char**argv){
  maxsol=argc>1?strtoull(argv[1],0,10):0; lim=argc>2?strtoull(argv[2],0,10):0;
  fixedorder=getenv("ORDER")&&!strcmp(getenv("ORDER"),"fixed");
  if(scanf("%d %d",&p,&m)!=2) return 1; q=p*p; nc=q*q; np_=q*(p+1);
  for(int j=0;j<m;j++){int id; char s[4]; if(scanf("%d %3s %d %d %d %d",&id,s,&sg[j][0],&sg[j][1],&sg[j][2],&sg[j][3])!=6) return 1; ty[j]=s[0];}
  int k; if(scanf("%d",&k)==1){ na=k; for(int i=0;i<k;i++) if(scanf("%d",&act[i])!=1) return 1; }
  else { na=m; for(int i=0;i<m;i++) act[i]=i; }
  cnt=calloc(np_*q,1);
  for(int r=0;r<np_;r++){ int x=r/(p+1), tt=r%(p+1); px[r]=x; if(tt<p){pt[r][0]=1;pt[r][1]=tt;}else{pt[r][0]=0;pt[r][1]=1;}
    for(int j=0;j<m;j++){ int x1=x/p,x2=x%p; xsig[r][j]=((x1*sg[j][0]+x2*sg[j][2])%p)*p+(x1*sg[j][1]+x2*sg[j][3])%p; } }
  for(int tt=0;tt<=p;tt++){ int t1,t2; if(tt<p){t1=1;t2=tt;}else{t1=0;t2=1;} int fill[MQ]={0};
    for(int c=0;c<nc;c++){ int c11=c/(p*p*p),c12=(c/(p*p))%p,c21=(c/p)%p,c22=c%p;
      int w=((t1*c11+t2*c21)%p)*p+(t1*c12+t2*c22)%p; tc[tt][c]=w; byw[tt][w][fill[w]++]=c; } }
  for(int i=0;i<na;i++){ asg[i]=-1; memset(dom[0][i],0,sizeof(dom[0][i])); for(int c=0;c<nc;c++) dom[0][i][c>>6]|=1ULL<<(c&63); }
  int I=p*p*p+1, ok=1;
  memcpy(dom[1],dom[0],sizeof(dom[0])); ok=place(1,0,0);
  memcpy(dom[2],dom[1],sizeof(dom[0])); ok=ok&&place(2,1,0);
  memcpy(dom[3],dom[2],sizeof(dom[0])); ok=ok&&place(3,2,I);
  if(ok) dfs(3,3);
  printf("depths"); for(int i=0;i<=na;i++) if(hist[i]) printf(" %d:%llu",i,hist[i]); printf("\n");
  printf("dead"); for(int i=0;i<na;i++) printf(" %d:%d",act[i],deadcnt[i]); printf("\n");
  printf("branch(h/d)"); for(int i=0;i<=na;i++) if(brty[i][0]+brty[i][1]) printf(" %d:%llu/%llu",i,brty[i][0],brty[i][1]); printf("\n");
  printf("killed(h/d) by placement at depth"); for(int i=0;i<=na;i++) if(deadty[i][0]+deadty[i][1]) printf(" %d:%llu/%llu",i,deadty[i][0],deadty[i][1]); printf("\n");
  printf("sols=%llu nodes=%llu status=%s\n",sols,nodes,stop==1?"limit":stop==2?"stopped":"done");
  return 0;
}
