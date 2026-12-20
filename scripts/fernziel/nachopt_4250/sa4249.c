/* Simulated Annealing bei fester Zeilenzahl fuer CA(N;5,7,5) (nur Standardbibliothek).
   Start: Array-Datei, davon wird Zeile --drop gestrichen (oder --drop -1: keine).
   Zuege: offenes Tupel (S,tau) ziehen, cand>0: so viele Zufallszeilen, beste nach Metropolis; cand=0: alle Abstand-1-Zeilen, beste;
   cand=-1: zufaellige Abstand-1-Zeile, Metropolis.
   Aufruf: ./sa4249 start.txt drop seed sekunden T0 T1 stage cand out_prefix */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define K 7
#define T 5
#define V 5
#define NS 21
#define NT 3125
static int S[NS][T], ns=0, N=0, colsets[K][15], pw[NS][K];
static unsigned char (*A)[K];
static int cnt[NS][NT]; static long unc=0;
static int *ulist; static int *upos; /* offene (s*NT+c) Liste */
static unsigned long long rs;
static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double urand(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static inline int code(const unsigned char*r,int s){int c=0;for(int i=0;i<T;i++)c=c*V+r[S[s][i]];return c;}
static inline void addu(int id){upos[id]=unc;ulist[unc++]=id;}
static inline void delu(int id){int p=upos[id];int l=ulist[--unc];ulist[p]=l;upos[l]=p;upos[id]=-1;}
static inline void dec(int s,int c){if(--cnt[s][c]==0)addu(s*NT+c);}
static inline void inc(int s,int c){if(cnt[s][c]++==0)delu(s*NT+c);}
/* Delta, wenn Zeile r auf Spaltenmenge s das Tupel c bekommt */
static int delta(int r,int s,int c,unsigned char*nr){
  memcpy(nr,A[r],K); int cc=c; for(int i=T-1;i>=0;i--){nr[S[s][i]]=cc%V;cc/=V;}
  int d=0; for(int q=0;q<NS;q++){int o=code(A[r],q),n=code(nr,q); if(o==n)continue; if(cnt[q][o]==1)d++; if(cnt[q][n]==0)d--;}
  return d;}
static void apply(int r,unsigned char*nr){for(int q=0;q<NS;q++){int o=code(A[r],q),n=code(nr,q);if(o==n)continue;dec(q,o);inc(q,n);}memcpy(A[r],nr,K);}
static void save(const char*fn){FILE*f=fopen(fn,"w");for(int r=0;r<N;r++){for(int j=0;j<K;j++)fprintf(f,j?" %d":"%d",A[r][j]);fprintf(f,"\n");}fclose(f);}
int main(int argc,char**argv){
  if(argc<10){fprintf(stderr,"usage\n");return 2;}
  int drop=atoi(argv[2]); rs=strtoull(argv[3],0,10)*2654435761ULL+12345; double secs=atof(argv[4]);
  double T0=atof(argv[5]),T1=atof(argv[6]); long stage=atol(argv[7]); int cand=atoi(argv[8]); const char*out=argv[9];
  FILE*f=fopen(argv[1],"r"); A=malloc(sizeof(*A)*20000); int x[K],r0=0;
  while(fscanf(f,"%d %d %d %d %d %d %d",&x[0],&x[1],&x[2],&x[3],&x[4],&x[5],&x[6])==7){if(r0!=drop){for(int j=0;j<K;j++)A[N][j]=x[j];N++;}r0++;}
  fclose(f);
  for(int m=0;m<(1<<K);m++)if(__builtin_popcount(m)==T){int i=0;for(int j=0;j<K;j++)if(m>>j&1)S[ns][i++]=j;ns++;}
  ulist=malloc(sizeof(int)*NS*NT);upos=malloc(sizeof(int)*NS*NT);
  for(int r=0;r<N;r++)for(int s=0;s<NS;s++)cnt[s][code(A[r],s)]++;
  for(int id=0;id<NS*NT;id++){upos[id]=-1;if(!cnt[id/NT][id%NT])addu(id);}
  printf("start N=%d unc=%ld seed=%s\n",N,unc,argv[3]);fflush(stdout);
  long best=unc; char fn[512]; clock_t c0=clock(); long it=0; unsigned char nr[K],br[K];
  double lT0=log(T0),lT1=log(T1);
  while(unc>0){
    if((it&0xffff)==0){double el=(double)(clock()-c0)/CLOCKS_PER_SEC; if(el>secs)break;
      if((it&0x3ffffff)==0&&it)printf("it=%ld t=%.0fs unc=%ld best=%ld rate=%.2e\n",it,el,unc,best,it/el),fflush(stdout);}
    double Tc=exp(lT0+(lT1-lT0)*(double)(it%stage)/stage);
    int id=ulist[rnd()%unc]; int s=id/NT,c=id%NT; int bd=1<<30,brow=-1;
    if(cand>0){for(int k=0;k<cand;k++){int r=rnd()%N; int d=delta(r,s,c,nr); if(d<bd||(d==bd&&(rnd()&1))){bd=d;brow=r;memcpy(br,nr,K);}}}
    else { /* Abstand-1-Zug: alle Zeilen, die tau auf S bis auf genau eine Stelle tragen */
      unsigned char tv[T]; int cc=c; for(int i=T-1;i>=0;i--){tv[i]=cc%V;cc/=V;} int nt=0;
      for(int r=0;r<N;r++){int mm=0;for(int i=0;i<T&&mm<2;i++)mm+=(A[r][S[s][i]]!=tv[i]); if(mm!=1)continue;
        int d=delta(r,s,c,nr); nt++; if(cand==0?(d<bd||(d==bd&&(rnd()%nt)==0)):((rnd()%nt)==0)){bd=d;brow=r;memcpy(br,nr,K);}}
      if(brow<0){it++;continue;} }
    if(bd<=0||urand()<exp(-bd/Tc)){apply(brow,br); if(unc<best){best=unc;}}
    it++;
  }
  double el=(double)(clock()-c0)/CLOCKS_PER_SEC;
  printf("ende it=%ld t=%.1fs unc=%ld best=%ld rate=%.2e\n",it,el,unc,best,it/el);
  if(unc==0){sprintf(fn,"%s_CA_%d_5_7_5.txt",out,N);save(fn);printf("TREFFER %s\n",fn);}
  else {sprintf(fn,"%s_stand.txt",out);save(fn);}
  return 0;}
