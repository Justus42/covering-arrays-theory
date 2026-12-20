/* Bahn-SA fuer CA(N;5,7,5) invariant unter H <= T (T = Translationen um Polynome vom Grad <= 2
   auf den Spalten 0..4). H wird durch 1 oder 2 Erzeugerpolynome (a0 a1 a2) gegeben.
   Start: H-Bahnen des Startarrays; die Bahn, deren Streichen am wenigsten offene Tupel erzeugt,
   wird gestrichen (--ndrop Bahnen), dann SA auf den Bahnvertretern bei fester Bahnzahl.
   Aufruf: ./sa_bahn start.txt "g1;g2" ndrop seed sekunden T0 T1 stage cand out_prefix
   g = "a0,a1,a2"  (nur Standardbibliothek) */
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
static int S[NS][T], ns=0, N=0, H=0, B=0; static unsigned char hv[125][K];
static unsigned char (*A)[K], (*R)[K];
static int cnt[NS][NT]; static long unc=0; static int *ulist,*upos;
static unsigned long long rs;
static inline unsigned long long rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double urand(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static inline int code(const unsigned char*r,int s){int c=0;for(int i=0;i<T;i++)c=c*V+r[S[s][i]];return c;}
static inline void addu(int id){upos[id]=unc;ulist[unc++]=id;}
static inline void delu(int id){int p=upos[id];int l=ulist[--unc];ulist[p]=l;upos[l]=p;upos[id]=-1;}
static inline void dec(int s,int c){if(--cnt[s][c]==0)addu(s*NT+c);}
static inline void inc(int s,int c){if(cnt[s][c]++==0)delu(s*NT+c);}
static inline void hrow(const unsigned char*rep,int h,unsigned char*o){for(int j=0;j<K;j++)o[j]=(rep[j]+hv[h][j])%V;}
static void orbit(const unsigned char*rep,int sign){unsigned char o[K];for(int h=0;h<H;h++){hrow(rep,h,o);for(int s=0;s<NS;s++){int c=code(o,s);if(sign>0)inc(s,c);else dec(s,c);}}}
static void save(const char*fn){FILE*f=fopen(fn,"w");unsigned char o[K];for(int b=0;b<B;b++)for(int h=0;h<H;h++){hrow(R[b],h,o);for(int j=0;j<K;j++)fprintf(f,j?" %d":"%d",o[j]);fprintf(f,"\n");}fclose(f);}
static void addgen(int a0,int a1,int a2){ /* H <- H + <p> */
  unsigned char p[K]={0}; for(int x=0;x<5;x++)p[x]=(a0+a1*x+a2*x*x)%V;
  int H0=H; if(H==0){memset(hv[0],0,K);H=H0=1;}
  for(int m=1;m<5;m++)for(int h=0;h<H0;h++){for(int j=0;j<K;j++)hv[H][j]=(hv[h][j]+m*p[j])%V;H++;}}
int main(int argc,char**argv){
  if(argc<11){fprintf(stderr,"usage\n");return 2;}
  char gs[256];strcpy(gs,argv[2]);
  for(char*tok=strtok(gs,";");tok;tok=strtok(0,";")){int a0,a1,a2;sscanf(tok,"%d,%d,%d",&a0,&a1,&a2);addgen(a0,a1,a2);}
  int ndrop=atoi(argv[3]); rs=strtoull(argv[4],0,10)*2654435761ULL+777; double secs=atof(argv[5]);
  double T0=atof(argv[6]),T1=atof(argv[7]); long stage=atol(argv[8]); int cand=atoi(argv[9]); const char*out=argv[10];
  FILE*f=fopen(argv[1],"r"); A=malloc(sizeof(*A)*20000); int x[K];
  while(fscanf(f,"%d %d %d %d %d %d %d",&x[0],&x[1],&x[2],&x[3],&x[4],&x[5],&x[6])==7){for(int j=0;j<K;j++)A[N][j]=x[j];N++;}
  fclose(f);
  for(int m=0;m<(1<<K);m++)if(__builtin_popcount(m)==T){int i=0;for(int j=0;j<K;j++)if(m>>j&1)S[ns][i++]=j;ns++;}
  /* Bahnzerlegung (Startarray muss H-invariant sein) */
  char*used=calloc(N,1); R=malloc(sizeof(*R)*N);
  for(int r=0;r<N;r++){if(used[r])continue; memcpy(R[B++],A[r],K);
    for(int h=0;h<H;h++){unsigned char o[K];hrow(A[r],h,o);int found=0;for(int q=0;q<N;q++)if(!used[q]&&!memcmp(A[q],o,K)){used[q]=1;found=1;break;}
      if(!found){fprintf(stderr,"Start nicht H-invariant\n");return 1;}}}
  ulist=malloc(sizeof(int)*NS*NT);upos=malloc(sizeof(int)*NS*NT);
  for(int id=0;id<NS*NT;id++){upos[id]=-1;addu(id);}
  for(int b=0;b<B;b++)orbit(R[b],1);
  printf("H=%d Bahnen=%d N=%d unc=%ld\n",H,B,B*H,unc);
  for(int d=0;d<ndrop;d++){long bu=1L<<40;int bb=-1;for(int b=0;b<B;b++){orbit(R[b],-1);if(unc<bu){bu=unc;bb=b;}orbit(R[b],1);}
    orbit(R[bb],-1);memcpy(R[bb],R[--B],K);printf("gestrichen Bahn -> B=%d N=%d unc=%ld\n",B,B*H,unc);}
  fflush(stdout);
  long best=unc; char fn[512]; clock_t c0=clock(); long it=0; unsigned char nr[K],br[K],old[K];
  double lT0=log(T0),lT1=log(T1);
  while(unc>0){
    if((it&0xfff)==0){double el=(double)(clock()-c0)/CLOCKS_PER_SEC; if(el>secs)break;
      if((it&0x3fffff)==0&&it)printf("it=%ld t=%.0fs unc=%ld best=%ld\n",it,el,unc,best),fflush(stdout);}
    double Tc=exp(lT0+(lT1-lT0)*(double)(it%stage)/stage);
    int id=ulist[rnd()%unc]; int s=id/NT,c=id%NT; long bd=1L<<40; int bb=-1; long u0=unc;
    for(int k=0;k<cand;k++){int b=rnd()%B,h=rnd()%H; memcpy(nr,R[b],K); int cc=c;
      for(int i=T-1;i>=0;i--){int j=S[s][i];nr[j]=((cc%V)-hv[h][j]+V)%V;cc/=V;}
      memcpy(old,R[b],K); orbit(old,-1); orbit(nr,1); long d=unc-u0; orbit(nr,-1); orbit(old,1);
      if(d<bd||(d==bd&&(rnd()&1))){bd=d;bb=b;memcpy(br,nr,K);}}
    if(bd<=0||urand()<exp(-bd/Tc)){orbit(R[bb],-1);memcpy(R[bb],br,K);orbit(R[bb],1);if(unc<best)best=unc;}
    it++;}
  double el=(double)(clock()-c0)/CLOCKS_PER_SEC;
  printf("ende it=%ld t=%.1fs unc=%ld best=%ld rate=%.2e\n",it,el,unc,best,it/el);
  if(unc==0){sprintf(fn,"%s_CA_%d_5_7_5.txt",out,B*H);save(fn);printf("TREFFER %s\n",fn);}
  else{sprintf(fn,"%s_stand.txt",out);save(fn);}
  return 0;}
