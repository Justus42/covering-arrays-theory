/* mu.c -- Programm 1 fuer mu(X) = min_{w nicht in X} m(w), m(w) = #{t-Mengen S : w|_S = x|_S fuer ein x in X}.
   X: (n, q^(t-1), n-t+2)_q-Code (Staerke t-1, Index 1), n <= 10, q = 9.
   Methode: Projektionstabelle je (t-1)-Menge Q (Tupel -> eindeutiges Codewort); fuer S = Q + {j} gilt
   w|_S in X|_S genau dann, wenn das Codewort zu w|_Q an Stelle j mit w uebereinstimmt.
   Aufzaehlung: Jedes w mit m(w) >= 1 stimmt mit einem Codewort c in >= t Stellen ueberein; unter Aut(X) darf
   c ein Bahnvertreter (Anker) sein. Fuer jeden Anker: alle w mit Uebereinstimmungsmenge A, |A| >= t, w != c
   ausserhalb A. Woerter mit m = 0 werden so nicht erfasst; dass es keine gibt, prueft run_all.sh mit cand2.
   Eingabe (stdin): n t N, N Woerter, dann a und a Ankerindizes. Ausgabe: Histogramm von m und Minimum. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define Q 9
static int n, t, N, nQ, nS;
static unsigned char *X;       /* N x n */
static int *proj;              /* nQ x Q^(t-1) */
static int Qs[300][10], Ss[300][10], SQ[300], Sj[300], pw[12];
static long long hist[300];

static int idxQ(int qi, const unsigned char *w){ int v=0; for(int i=0;i<t-1;i++) v=v*Q+w[Qs[qi][i]]; return v; }

int main(void){
  if(scanf("%d %d %d",&n,&t,&N)!=3) return 1;
  X = malloc((size_t)N*n);
  for(int i=0;i<N;i++) for(int j=0;j<n;j++){int x; if(scanf("%d",&x)!=1) return 1; X[(size_t)i*n+j]=x;}
  pw[0]=1; for(int i=1;i<12;i++) pw[i]=pw[i-1]*Q;
  if(N!=pw[t-1]){fprintf(stderr,"N != q^(t-1)\n"); return 1;}
  /* (t-1)-Mengen und t-Mengen in lexikographischer Ordnung */
  nQ=0; nS=0;
  for(int mask=0; mask<(1<<n); mask++){
    int c=__builtin_popcount(mask);
    if(c==t-1){int k=0; for(int i=0;i<n;i++) if(mask>>i&1) Qs[nQ][k++]=i; nQ++;}
  }
  for(int mask=0; mask<(1<<n); mask++){
    if(__builtin_popcount(mask)!=t) continue;
    int k=0; for(int i=0;i<n;i++) if(mask>>i&1) Ss[nS][k++]=i;
    int j=Ss[nS][t-1], qm=mask&~(1<<j);
    /* Index der (t-1)-Menge qm */
    int qi=-1; for(int a=0;a<nQ;a++){int m2=0; for(int i=0;i<t-1;i++) m2|=1<<Qs[a][i]; if(m2==qm){qi=a;break;}}
    SQ[nS]=qi; Sj[nS]=j; nS++;
  }
  proj = malloc((size_t)nQ*pw[t-1]*sizeof(int));
  for(size_t i=0;i<(size_t)nQ*pw[t-1];i++) proj[i]=-1;
  for(int qi=0;qi<nQ;qi++) for(int c=0;c<N;c++){
    int v=idxQ(qi,X+(size_t)c*n); int *p=&proj[(size_t)qi*pw[t-1]+v];
    if(*p!=-1){fprintf(stderr,"keine Staerke t-1 (Index > 1)\n"); return 1;} *p=c; }
  for(size_t i=0;i<(size_t)nQ*pw[t-1];i++) if(proj[i]<0){fprintf(stderr,"keine Staerke t-1\n"); return 1;}
  int na; if(scanf("%d",&na)!=1) return 1;
  long long total=0;
  for(int a=0;a<na;a++){
    int ai; if(scanf("%d",&ai)!=1) return 1;
    const unsigned char *c0=X+(size_t)ai*n; unsigned char w[10];
    for(int A=0; A<(1<<n); A++){
      int sz=__builtin_popcount(A); if(sz<t || sz==n) continue;
      int fr[10], nf=0; for(int i=0;i<n;i++) if(!(A>>i&1)) fr[nf++]=i;
      long long cnt=1; for(int i=0;i<nf;i++) cnt*=Q-1;
      for(long long z=0; z<cnt; z++){
        memcpy(w,c0,n); long long y=z;
        for(int i=0;i<nf;i++){int d=y%(Q-1); y/=Q-1; w[fr[i]]=(c0[fr[i]]+1+d)%Q;}
        int m=0;
        for(int s=0;s<nS;s++){int cw=proj[(size_t)SQ[s]*pw[t-1]+idxQ(SQ[s],w)]; if(X[(size_t)cw*n+Sj[s]]==w[Sj[s]]) m++;}
        hist[m]++; total++;
      }
    }
  }
  printf("n=%d t=%d N=%d C(n,t)=%d Anker=%d Woerter=%lld\n",n,t,N,nS,na,total);
  int mu=-1; for(int m=0;m<=nS;m++) if(hist[m]){ if(mu<0) mu=m; }
  for(int m=0;m<=nS;m++) if(hist[m]) printf("  m=%d: %lld\n",m,hist[m]);
  if(hist[nS]){printf("FEHLER: Wort ausserhalb X mit m = C(n,t)\n"); return 1;}
  printf("mu=%d\n",mu);
  return 0;
}
