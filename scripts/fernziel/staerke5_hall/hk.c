// hk: Kernproblem "eine Baer-Klasse + geerbte Klassen" in natuerlichen Hall-Koordinaten.
// Z = F_q^2, q = p^2, F_q = F_p[theta]/(theta^2 - n).  Baer-Klasse beta = F_p x F_p (nach Translation fest).
// Geerbte Klasse m (m in F_q \ F_p): Gerade y = m x + c_m(u),  c_m(u) = Y - m X mit (X,Y) = u Psi_m in F_p^2,
// Psi_m in M_2(F_p), u in F_p^2 (Zeilenvektor).  Bedingungen fuer jedes u != 0:
//  (B) die Punkte u Psi_m in F_p^2 paarweise verschieden;  (I) keine drei Geraden y = m x + c_m(u) kopunktal.
// Normierung: Psi_{m_1} = 0, Psi_{m_2} = I.   Eingabe: 'p k' und k Paare 'a b' (m = a + b theta, b != 0).
// Aufruf: hk [maxsol] [nodelimit]; Loesungen werden als Psi-Listen ausgegeben (bis maxsol).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MQ 49
#define MC 2401
#define MW ((MC+63)/64)
#define MM 50
static int p,q,nc,k,ns,nT; static int ms[MM]; // m als Index a*p+b
static int fmul[MQ][MQ],fadd[MQ][MQ],fneg[MQ];
static int us[8][2];                 // Vertreter u != 0 mod F_p^*
static int cval[8][MM][MC];          // c_m(u) als F_q-Index
static int qpt[8][MC];               // u Psi als Index in F_p^2
static unsigned char *cntI, *cntB;   // cntI[(t*q+X)*q+Y], cntB[t*q+Q]
static uint64_t dom[MM+1][MM][MW]; static int asg[MM];
static unsigned long long nodes,sols,maxsol,lim,hist[MM+2]; static int stop;
static int place(int L,int j,int c){
  asg[j]=c; int ok=1;
  for(int t=0;t<nT;t++){
    int Q=qpt[t][c]; if(++cntB[t*q+Q]>=2){ ok=0; }
    else { // Vorwaerts: andere Klassen duerfen Q nicht treffen
      for(int l=0;l<k;l++){ if(asg[l]>=0) continue; uint64_t*d=dom[L][l];
        for(int cc=0;cc<nc;cc++) if(qpt[t][cc]==Q) d[cc>>6]&=~(1ULL<<(cc&63)); }
    }
    int cm=cval[t][j][c];
    for(int X=0;X<q;X++){
      int Y=fadd[fmul[ms[j]][X]][cm]; int P=(t*q+X)*q+Y;
      if(++cntI[P]>=3) ok=0;
      else if(cntI[P]==2){
        for(int l=0;l<k;l++){ if(asg[l]>=0) continue; uint64_t*d=dom[L][l];
          int need=fadd[Y][fneg[fmul[ms[l]][X]]]; // c_l(u) = Y - m_l X
          for(int cc=0;cc<nc;cc++) if(cval[t][l][cc]==need) d[cc>>6]&=~(1ULL<<(cc&63)); }
      }
    }
  }
  if(ok) for(int l=0;l<k;l++) if(asg[l]<0){ int any=0; for(int i=0;i<MW;i++) if(dom[L][l][i]){any=1;break;} if(!any){ok=0;break;} }
  return ok;
}
static void unplace(int j,int c){
  for(int t=0;t<nT;t++){ cntB[t*q+qpt[t][c]]--; int cm=cval[t][j][c];
    for(int X=0;X<q;X++){ int Y=fadd[fmul[ms[j]][X]][cm]; cntI[(t*q+X)*q+Y]--; } }
  asg[j]=-1;
}
static int pc(uint64_t*d){int s=0;for(int i=0;i<MW;i++)s+=__builtin_popcountll(d[i]);return s;}
static int check(void){ // unabhaengig: alle u != 0 (nicht normiert), alle Tripel
  for(int u1=0;u1<p;u1++)for(int u2=0;u2<p;u2++){ if(!u1&&!u2) continue;
    int c[MM],Q[MM];
    for(int j=0;j<k;j++){ int P=asg[j]; int a=P/(p*p*p),b=(P/(p*p))%p,cc=(P/p)%p,d=P%p;
      int X=(u1*a+u2*cc)%p, Y=(u1*b+u2*d)%p; Q[j]=X*p+Y;
      c[j]=fadd[Y*p][fneg[fmul[ms[j]][X*p]]]; }
    for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){ if(Q[i]==Q[j]) return 0;
      for(int l=j+1;l<k;l++){ // kopunktal? X = (c_j - c_i)/(m_i - m_j)
        for(int X=0;X<q;X++){ int yi=fadd[fmul[ms[i]][X]][c[i]],yj=fadd[fmul[ms[j]][X]][c[j]],yl=fadd[fmul[ms[l]][X]][c[l]];
          if(yi==yj&&yj==yl) return 0; } } }
  }
  return 1;
}
static void dfs(int L,int depth){
  if(stop) return; nodes++; hist[depth]++; if(lim&&nodes>lim){stop=1;return;}
  if(depth==k){ if(!check()){fprintf(stderr,"CHECK FAIL\n");exit(2);} sols++;
    if(sols<=maxsol||!maxsol){ printf("sol"); for(int j=0;j<k;j++){int P=asg[j]; printf(" [%d %d;%d %d]",P/(p*p*p),(P/(p*p))%p,(P/p)%p,P%p);} printf("\n"); }
    if(maxsol&&sols>=maxsol) stop=2; return; }
  int best=-1,bc=1<<30; for(int j=0;j<k;j++) if(asg[j]<0){int c=pc(dom[L][j]); if(c<bc){bc=c;best=j;}}
  if(bc==0) return;
  uint64_t dd[MW]; memcpy(dd,dom[L][best],sizeof dd);
  for(int i=0;i<MW;i++) while(dd[i]){ int b=__builtin_ctzll(dd[i]); dd[i]&=dd[i]-1; int c=i*64+b;
    memcpy(dom[L+1],dom[L],sizeof(dom[0])); if(place(L+1,best,c)) dfs(L+1,depth+1); unplace(best,c); if(stop) return; }
}
int main(int argc,char**argv){
  maxsol=argc>1?strtoull(argv[1],0,10):0; lim=argc>2?strtoull(argv[2],0,10):0;
  if(scanf("%d %d",&p,&k)!=2) return 1; q=p*p; nc=q*q;
  int n=2; while(1){ int s=1; for(int i=0;i<(p-1)/2;i++) s=s*n%p; if(s==p-1) break; n++; }
  for(int a=0;a<q;a++){ fneg[a]=((p-a/p)%p)*p+(p-a%p)%p; for(int b=0;b<q;b++){ int a0=a/p,a1=a%p,b0=b/p,b1=b%p;
    fadd[a][b]=((a0+b0)%p)*p+(a1+b1)%p; fmul[a][b]=((a0*b0+n*a1*b1)%p)*p+(a0*b1+a1*b0)%p; } }
  for(int j=0;j<k;j++){ int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; ms[j]=a*p+b; }
  nT=p+1; for(int t=0;t<p;t++){us[t][0]=1;us[t][1]=t;} us[p][0]=0; us[p][1]=1;
  for(int t=0;t<nT;t++) for(int c=0;c<nc;c++){ int a=c/(p*p*p),b=(c/(p*p))%p,cc=(c/p)%p,d=c%p;
    int X=(us[t][0]*a+us[t][1]*cc)%p, Y=(us[t][0]*b+us[t][1]*d)%p; qpt[t][c]=X*p+Y;
    for(int j=0;j<k;j++) cval[t][j][c]=fadd[Y*p][fneg[fmul[ms[j]][X*p]]]; }
  cntI=calloc(nT*q*q,1); cntB=calloc(nT*q,1);
  for(int j=0;j<k;j++){asg[j]=-1; memset(dom[0][j],0,sizeof(dom[0][j])); for(int c=0;c<nc;c++) dom[0][j][c>>6]|=1ULL<<(c&63);}
  int I=p*p*p+1, ok;
  memcpy(dom[1],dom[0],sizeof(dom[0])); ok=place(1,0,0);
  memcpy(dom[2],dom[1],sizeof(dom[0])); ok=ok&&place(2,1,I);
  if(ok) dfs(2,2);
  printf("depths"); for(int i=0;i<=k;i++) if(hist[i]) printf(" %d:%llu",i,hist[i]); printf("\n");
  printf("sols=%llu nodes=%llu status=%s\n",sols,nodes,stop==1?"limit":stop==2?"stopped":"done");
  return 0;
}
