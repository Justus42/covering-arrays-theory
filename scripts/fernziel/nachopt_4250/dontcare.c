/* Don't-care-Analyse fuer CA(N;5,7,5): Pflichteintraege, Don't-cares, Zeilen-Verschmelzung.
   Aufruf: ./dontcare array.txt   (nur Standardbibliothek) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define K 7
#define T 5
#define V 5
#define NS 21
#define NT 3125
static int S[NS][T], ns=0, N=0;
static unsigned char (*A)[K];
static int cnt[NS][NT];
static int code(int r,int s){int c=0;for(int i=0;i<T;i++)c=c*V+A[r][S[s][i]];return c;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); A=malloc(sizeof(*A)*20000); int x[K];
  while(fscanf(f,"%d %d %d %d %d %d %d",&x[0],&x[1],&x[2],&x[3],&x[4],&x[5],&x[6])==7){for(int j=0;j<K;j++)A[N][j]=x[j];N++;}
  for(int m=0;m<(1<<K);m++)if(__builtin_popcount(m)==T){int i=0;for(int j=0;j<K;j++)if(m>>j&1)S[ns][i++]=j;ns++;}
  for(int r=0;r<N;r++)for(int s=0;s<NS;s++)cnt[s][code(r,s)]++;
  long unc=0;for(int s=0;s<NS;s++)for(int c=0;c<NT;c++)if(!cnt[s][c])unc++;
  printf("N=%d unc=%ld\n",N,unc);
  /* Pflichteintraege */
  unsigned char (*need)[K]=calloc(N,K); long ndc=0; int hist[8]={0}; int uq[64]={0};
  long mult[64]={0};
  for(int s=0;s<NS;s++)for(int c=0;c<NT;c++)mult[cnt[s][c]<63?cnt[s][c]:63]++;
  printf("Tupelvielfachheit:");for(int i=0;i<10;i++)printf(" %d:%ld",i,mult[i]);printf("\n");
  int minu=99,minr=-1;
  for(int r=0;r<N;r++){int u=0;for(int s=0;s<NS;s++)if(cnt[s][code(r,s)]==1){u++;for(int i=0;i<T;i++)need[r][S[s][i]]=1;}
    int nn=0;for(int j=0;j<K;j++)nn+=need[r][j]; ndc+=K-nn; hist[nn]++; uq[u]++; if(u<minu){minu=u;minr=r;}}
  printf("Don't-cares gesamt: %ld von %d Eintraegen\n",ndc,N*K);
  printf("Zeilen nach Zahl der Pflichteintraege:");for(int i=0;i<=K;i++)printf(" %d:%d",i,hist[i]);printf("\n");
  printf("Zeilen nach Zahl einzig gedeckter Tupel:");for(int i=0;i<=NS;i++)if(uq[i])printf(" %d:%d",i,uq[i]);printf("\n");
  printf("am wenigsten benoetigte Zeile: %d (%d einzige Tupel)\n",minr,minu);
  /* Verschmelzbare Paare */
  long pairs=0;
  for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){int ok=1;for(int j=0;j<K&&ok;j++)if(need[a][j]&&need[b][j]&&A[a][j]!=A[b][j])ok=0;
    if(ok){pairs++; if(pairs<=5)printf("verschmelzbar: %d %d\n",a,b);}}
  printf("verschmelzbare Zeilenpaare (Pflichteintraege vertraeglich): %ld\n",pairs);
  return 0;}
