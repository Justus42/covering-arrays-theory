/* mu.c -- Minimum mu(q) = min_{w not in C} #{4-sets S : w|_S interpolierbar durch Grad<=2}
   C = erweiterter RS-Code [q+1,3] ueber F_q (miquelsche Laguerre-Ebene), q = 3,5,7,9.
   Methode: Dualvektoren h_S (Kern von 3x4-System, Brute Force), Nebenklassenvertreter
   w mit w=0 auf den Positionen 0,1,2 (Informationsmenge), Zaehlung von h_S.w = 0.
   Nur Standardbibliothek. Aufruf: ./mu q */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int q, ADD[9][9], MUL[9][9];
static void field(void){
  if(q!=9){ for(int a=0;a<q;a++)for(int b=0;b<q;b++){ADD[a][b]=(a+b)%q;MUL[a][b]=(a*b)%q;} return; }
  /* F_9 = F_3[i]/(i^2+1), Element a = a0 + 3*a1 */
  for(int a=0;a<9;a++)for(int b=0;b<9;b++){
    int a0=a%3,a1=a/3,b0=b%3,b1=b/3;
    ADD[a][b]=((a0+b0)%3)+3*((a1+b1)%3);
    int c0=(a0*b0-a1*b1)%3; if(c0<0)c0+=3; int c1=(a0*b1+a1*b0)%3;
    MUL[a][b]=c0+3*c1; }
}
int main(int argc,char**argv){
  q=atoi(argv[1]); field(); int n=q+1;
  /* Auswertungsvektoren: Position p<q -> (1,p,p^2); Position q (unendlich) -> (0,0,1) */
  int ev[10][3];
  for(int p=0;p<q;p++){ev[p][0]=1;ev[p][1]=p;ev[p][2]=MUL[p][p];}
  ev[q][0]=0;ev[q][1]=0;ev[q][2]=1;
  int nS=0, S[256][4], H[256][4];
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int d=c+1;d<n;d++){
    int P[4]={a,b,c,d}, found=0;
    for(int code=1; code<q*q*q*q && !found; code++){
      int h[4],x=code; for(int i=0;i<4;i++){h[i]=x%q;x/=q;}
      if(!h[0]||!h[1]||!h[2]||!h[3]) continue;
      int ok=1; for(int j=0;j<3&&ok;j++){int s=0; for(int i=0;i<4;i++) s=ADD[s][MUL[h[i]][ev[P[i]][j]]]; if(s) ok=0;}
      if(ok){found=1; memcpy(S[nS],P,sizeof P); memcpy(H[nS],h,sizeof h);}
    }
    if(!found){printf("FEHLER: kein Dualvektor\n");return 1;}
    nS++;
  }
  /* Nebenklassen: w auf Positionen 3..q frei, 0..2 null */
  int free_=n-3; long long tot=1; for(int i=0;i<free_;i++) tot*=q;
  long long hist[256]; memset(hist,0,sizeof hist);
  int w[10];
  for(long long idx=0; idx<tot; idx++){
    long long x=idx; w[0]=w[1]=w[2]=0;
    for(int i=0;i<free_;i++){w[3+i]=x%q;x/=q;}
    int m=0;
    for(int s=0;s<nS;s++){int v=0; for(int i=0;i<4;i++) v=ADD[v][MUL[H[s][i]][w[S[s][i]]]]; if(!v) m++;}
    hist[m]++;
  }
  printf("q=%d  C(q+1,4)=%d  Nebenklassen=%lld\n",q,nS,tot);
  for(int m=0;m<=nS;m++) if(hist[m]) printf("  m=%3d : %lld Nebenklassen\n",m,hist[m]);
  int mu=-1; for(int m=0;m<=nS;m++) if(hist[m] && m<nS){mu=m;break;}
  /* m=nS nur fuer die Nullnebenklasse (w in C) */
  printf("  mu(%d) = %d   (Nullnebenklasse m=%d: %lld)\n",q,mu,nS,hist[nS]);
  return 0;
}
