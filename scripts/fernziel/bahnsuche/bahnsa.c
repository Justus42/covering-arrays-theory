/* bahnsa.c -- Simulated Annealing ueber Zeilenbahnen fuer CA(N; t, k, v)
 * mit vorgeschriebener Automorphismengruppe:
 *   Spalten 0..m-1: zyklische Bahn Z_m (Verschiebung), Spalten m..k-1 fest,
 *   optional Symboltranslation x -> x + c (mod v) auf allen Spalten (--trans).
 * Gezaehlt werden nur Vertreter der Spaltenmengen-Bahnen und (mit --trans)
 * Tupel mit erstem Eintrag 0. Das reicht wegen der Invarianz des Arrays.
 * Nur Standardbibliothek. Bau: gcc -O2 -o bahnsa bahnsa.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>

#define MAXK 12
#define MAXG 64
#define MAXO 2048
static int v, t, k, m, trans, B;
static int R;                       /* Zahl der Vertreter-Spaltenmengen */
static int sets[512][8];
static int tsize;                   /* Tupel je Menge */
static int G;                       /* Gruppenordnung */
static int gi[MAXG], gc[MAXG];
static int rep[MAXO][MAXK];
static int *cnt, *upos, *ulist, nunc;
static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs<<13; rs ^= rs>>7; rs ^= rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }

static void image(const int *r, int g, int *out){
  int i=gi[g], c=gc[g];
  for(int j=0;j<k;j++){ if(j<m) out[j]=(r[(j+i)%m]+c)%v; else out[j]= trans==2 ? r[j] : (r[j]+c)%v; }
}
static inline int tidx(const int *x, int s){
  const int *S=sets[s]; int id=0, mul=1;
  if(trans){ int b=x[S[0]]; for(int j=t-1;j>=1;j--){ int y = (trans==2 && S[j]>=m) ? x[S[j]] : (x[S[j]]-b+v)%v; id=id*v+y;} (void)mul; }
  else { for(int j=t-1;j>=0;j--) id=id*v+x[S[j]]; }
  return id;
}
static inline void inc(int e){ if(cnt[e]++==0){ int p=upos[e]; int last=ulist[--nunc]; ulist[p]=last; upos[last]=p; upos[e]=-1; } }
static inline void dec(int e){ if(--cnt[e]==0){ upos[e]=nunc; ulist[nunc++]=e; } }
static void orbit_apply(int o, int sgn){
  int x[MAXK];
  for(int g=0;g<G;g++){ image(rep[o],g,x);
    for(int s=0;s<R;s++){ int e=s*tsize+tidx(x,s); if(sgn>0) inc(e); else dec(e);} }
}
static int cmprow(const void*a,const void*b){ return memcmp(a,b,sizeof(int)*MAXK); }
static int write_array(const char *path){
  int (*rows)[MAXK]=malloc(sizeof(int)*MAXK*(size_t)B*G); int n=0;
  for(int o=0;o<B;o++) for(int g=0;g<G;g++){ memset(rows[n],0,sizeof(int)*MAXK); image(rep[o],g,rows[n]); n++; }
  qsort(rows,n,sizeof(int)*MAXK,cmprow);
  int d=0; for(int i=0;i<n;i++) if(i==0||memcmp(rows[i],rows[i-1],sizeof(int)*MAXK)) { if(d!=i) memcpy(rows[d],rows[i],sizeof(int)*MAXK); d++; }
  if(path){ FILE*f=fopen(path,"w"); for(int i=0;i<d;i++){ for(int j=0;j<k;j++) fprintf(f,j?" %d":"%d",rows[i][j]); fputc('\n',f);} fclose(f);}
  free(rows); return d;
}
static void write_reps(const char *path){
  FILE*f=fopen(path,"w"); fprintf(f,"%d %d %d %d %d %d\n",v,t,k,m,trans,B);
  for(int o=0;o<B;o++){ for(int j=0;j<k;j++) fprintf(f,j?" %d":"%d",rep[o][j]); fputc('\n',f);} fclose(f);
}
static int setcanon(int mask){ /* minimale Maske ueber Rotationen */
  int best=mask;
  for(int i=1;i<m;i++){ int nm=0; for(int j=0;j<k;j++) if(mask>>j&1) nm|= 1<<(j<m?(j+i)%m:j); if(nm<best) best=nm; }
  return best;
}
int main(int argc,char**argv){
  long long maxit=2000000000LL; double tlim=600, T0=0.6, T1=0.05; long long stage=20000000; uint64_t seed=1;
  const char*out="run"; const char*resume=NULL; int minB=1, K=1, bush=0;
  B=0; trans=0;
  for(int a=1;a<argc;a++){
    if(!strcmp(argv[a],"--v")) v=atoi(argv[++a]); else if(!strcmp(argv[a],"--t")) t=atoi(argv[++a]);
    else if(!strcmp(argv[a],"--k")) k=atoi(argv[++a]); else if(!strcmp(argv[a],"--m")) m=atoi(argv[++a]);
    else if(!strcmp(argv[a],"--trans")) trans=1; else if(!strcmp(argv[a],"--transcyc")) trans=2;
    else if(!strcmp(argv[a],"--bush")) bush=1; else if(!strcmp(argv[a],"--B")) B=atoi(argv[++a]);
    else if(!strcmp(argv[a],"--minB")) minB=atoi(argv[++a]);
    else if(!strcmp(argv[a],"--cand")) K=atoi(argv[++a]);
    else if(!strcmp(argv[a],"--seed")) seed=strtoull(argv[++a],0,10); else if(!strcmp(argv[a],"--time")) tlim=atof(argv[++a]);
    else if(!strcmp(argv[a],"--T0")) T0=atof(argv[++a]); else if(!strcmp(argv[a],"--T1")) T1=atof(argv[++a]);
    else if(!strcmp(argv[a],"--stage")) stage=atoll(argv[++a]); else if(!strcmp(argv[a],"--out")) out=argv[++a];
    else if(!strcmp(argv[a],"--resume")) resume=argv[++a]; else { fprintf(stderr,"? %s\n",argv[a]); return 2; }
  }
  rs = seed*0x9E3779B97F4A7C15ULL+12345; for(int i=0;i<10;i++) rnd();
  G=0; for(int i=0;i<m;i++) for(int c=0;c<(trans?v:1);c++){ gi[G]=i; gc[G]=c; G++; }
  R=0; for(int mask=0;mask<(1<<k);mask++) if(__builtin_popcount(mask)==t && setcanon(mask)==mask){ int p=0; for(int j=0;j<k;j++) if(mask>>j&1) sets[R][p++]=j; R++; }
  tsize=1; for(int j=0;j<(trans?t-1:t);j++) tsize*=v;
  int E=R*tsize; cnt=calloc(E,sizeof(int)); upos=malloc(E*sizeof(int)); ulist=malloc(E*sizeof(int));
  nunc=E; for(int e=0;e<E;e++){ ulist[e]=e; upos[e]=e; }
  if(resume){ FILE*f=fopen(resume,"r"); int a1,a2,a3,a4,a5; if(fscanf(f,"%d %d %d %d %d %d",&a1,&a2,&a3,&a4,&a5,&B)!=6) return 3;
    for(int o=0;o<B;o++) for(int j=0;j<k;j++) if(fscanf(f,"%d",&rep[o][j])!=1) return 3;
    fclose(f); }
  else for(int o=0;o<B;o++) for(int j=0;j<k;j++) rep[o][j]=rnd()%v;
  if(bush && !resume){ int nb=0, tot=1; for(int j=0;j<t;j++) tot*=v;
    for(int p=0;p<tot;p++){ int a[8],x=p; for(int j=0;j<t;j++){a[j]=x%v;x/=v;}
      int row[MAXK]={0}; for(int j=0;j<m;j++){ int y=0; for(int d=t-1;d>=0;d--) y=(y*j+a[d])%v; row[j]=y; }
      row[m]=a[t-1]; for(int j=m+1;j<k;j++) row[j]=rnd()%v;
      int ismin=1, im[MAXK]; for(int g=1;g<G&&ismin;g++){ image(row,g,im); for(int j=0;j<=m;j++){ if(im[j]<row[j]) {ismin=0;break;} if(im[j]>row[j]) break; } }
      if(ismin && nb<B){ memcpy(rep[nb],row,sizeof row); nb++; } }
    fprintf(stderr,"# Bush-Start: %d Bahnvertreter des OA, %d weitere zufaellig\n",nb,B-nb); }
  for(int o=0;o<B;o++) orbit_apply(o,+1);
  fprintf(stderr,"# v=%d t=%d k=%d m=%d trans=%d |G|=%d Vertretermengen=%d Eintraege=%d B=%d seed=%llu\n",v,t,k,m,trans,G,R,E,B,(unsigned long long)seed);
  clock_t c0=clock(); long long it=0, sit=0; int best=nunc; char path[512];
  int old[MAXK];
  while(it<maxit){
    if(nunc==0){
      snprintf(path,sizeof path,"%s_B%d.txt",out,B); int N=write_array(path);
      char rp[512]; snprintf(rp,sizeof rp,"%s_B%d.reps",out,B); write_reps(rp);
      printf("TREFFER B=%d N=%d it=%lld zeit=%.1fs datei=%s\n",B,N,it,(double)(clock()-c0)/CLOCKS_PER_SEC,path); fflush(stdout);
      if(B<=minB) break;
      /* Bahn entfernen, deren Wegnahme am wenigsten kostet */
      int bo=0,bc=1<<30; for(int o=0;o<B;o++){ orbit_apply(o,-1); if(nunc<bc){bc=nunc;bo=o;} orbit_apply(o,+1);} 
      orbit_apply(bo,-1); memcpy(rep[bo],rep[B-1],sizeof rep[0]); B--; best=nunc; sit=0;
    }
    if((it&0xFFFFF)==0){ double el=(double)(clock()-c0)/CLOCKS_PER_SEC; if(el>tlim) break;
      if((it&0xFFFFFF)==0){ fprintf(stderr,"it=%lld B=%d unc=%d best=%d %.0fs\n",it,B,nunc,best,el);} }
    double frac=(double)(sit%stage)/stage; double T=T0*pow(T1/T0,frac);
    int e=ulist[rnd()%nunc]; int s=e/tsize, id=e%tsize; int tau[8];
    if(trans){ tau[0]=0; for(int j=1;j<t;j++){ tau[j]=id%v; id/=v; } } else for(int j=0;j<t;j++){ tau[j]=id%v; id/=v; }
    /* K Kandidaten (Bahn, Gruppenelement, Offset), bester wird per SA angenommen */
    int before=nunc, bd=1<<30, bo=-1, bnew[MAXK], nties=0;
    for(int q=0;q<K;q++){
      int o=rnd()%B, g=rnd()%G; int c=trans? (int)(rnd()%v) : 0; int i=gi[g];
      int cand[MAXK]; memcpy(cand,rep[o],sizeof cand);
      for(int j=0;j<t;j++){ int sc=sets[s][j]; if(sc<m) cand[(sc+i)%m]=((tau[j]+c-gc[g])%v+v)%v; else cand[sc]= trans==2 ? tau[j] : ((tau[j]+c-gc[g])%v+v)%v; }
      memcpy(old,rep[o],sizeof old);
      orbit_apply(o,-1); memcpy(rep[o],cand,sizeof cand); orbit_apply(o,+1);
      int d=nunc-before;
      orbit_apply(o,-1); memcpy(rep[o],old,sizeof old); orbit_apply(o,+1);
      if(d<bd){ bd=d; bo=o; memcpy(bnew,cand,sizeof bnew); nties=1; }
      else if(d==bd && rnd()%(++nties)==0){ bo=o; memcpy(bnew,cand,sizeof bnew); }
    }
    if(bd<=0 || urand()<exp(-bd/T)){ orbit_apply(bo,-1); memcpy(rep[bo],bnew,sizeof bnew); orbit_apply(bo,+1); }
    if(nunc<best){ best=nunc; }
    it++; sit++;
  }
  double el=(double)(clock()-c0)/CLOCKS_PER_SEC;
  snprintf(path,sizeof path,"%s_stand.reps",out); write_reps(path);
  printf("ENDE B=%d unc=%d best=%d it=%lld zeit=%.1fs moves/s=%.0f\n",B,nunc,best,it,el,it/el);
  return 0;
}
