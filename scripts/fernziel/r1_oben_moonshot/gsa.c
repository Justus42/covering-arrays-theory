/* gsa.c -- Simulated Annealing fuer CA(N; 3, k, q) unter vorgeschriebener Gruppe.
 * Array = m Bahnvertreter (je |G| Bildzeilen) + f freie Zeilen (+ optional q konstante Zeilen, fest).
 * Gruppe G: Erzeuger als Abbildungen auf Paaren (Spalte, Symbol): g(c,s) = (sigma(c), pi_c(s)).
 * Kosten = Zahl ungedeckter (Spaltentripel, Symboltripel). Zug: ungedecktes Tupel waehlen, Zeile waehlen,
 * die drei Eintraege (im Vertreter bzw. in der freien Zeile) so setzen, dass das Tupel gedeckt ist.
 * Bei Kosten 0: Loesung schreiben, dann eine freie Zeile streichen (falls f>0) und weiter.
 * Nur Standardbibliothek. Aufruf:
 *   gsa q k m f const(0/1) genfile seed seconds T0 out_prefix [startfile]
 * Kuehlplan: Zyklen von CYC Sekunden (Umgebung GSA_CYC, Standard 60), T faellt je Zyklus geometrisch
 * von T0 auf T0/50; nach Loesung neuer Zyklus.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>

static int q, k, m, f, useconst, kq;
static int G;                 /* Gruppenordnung */
static int *gsig, *gpi;       /* gsig[g*k+c], gpi[(g*k+c)*q+s] */
static int *gisig, *gipi;     /* Inverse */
static int NR;                /* Zeilen insgesamt (mit Bildern, ohne Konstante) */
static int *rows;             /* NR*k */
static int *rep;              /* m*k */
static int ntri, *triidx, *tra,*trb,*trc;     /* triidx[(a*k+b)*k+c] fuer a<b<c */
static uint16_t *cnt;
static int *unc, *upos, nunc; /* Menge ungedeckter Tupel */
static uint64_t rs;
static inline uint64_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }

static inline void unc_add(int t){ upos[t]=nunc; unc[nunc++]=t; }
static inline void unc_del(int t){ int p=upos[t]; int l=unc[--nunc]; unc[p]=l; upos[l]=p; upos[t]=-1; }
static inline int tid(int a,int b,int c){ return triidx[(a*k+b)*k+c]; }

static inline void tup_inc(int t){ if(cnt[t]++==0) unc_del(t); }
static inline void tup_dec(int t){ if(--cnt[t]==0) unc_add(t); }

/* tuple index from row r over sorted cols a<b<c */
static inline int tupidx(const int *r,int a,int b,int c){ return tid(a,b,c)*q*q*q + (r[a]*q+r[b])*q+r[c]; }

static void row_addrem(const int *r,int sign){
  for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++){
    int t=tupidx(r,a,b,c); if(sign>0) tup_inc(t); else tup_dec(t);} }

/* set entry of row ri column c to v, updating counts */
static void set_entry(int *r,int c,int v){
  int old=r[c]; if(old==v) return;
  for(int a=0;a<k;a++){ if(a==c) continue; for(int b=a+1;b<k;b++){ if(b==c) continue;
      int x=a,y=b,z=c; /* sort */
      if(z<y){int t=y;y=z;z=t;} if(y<x){int t=x;x=y;y=t;}
      tup_dec(tupidx(r,x,y,z)); r[c]=v; tup_inc(tupidx(r,x,y,z)); r[c]=old; } }
  r[c]=v; }

/* undo log */
typedef struct { int kind, idx, col, old; } Chg; /* kind 0 rep, 1 free */
static Chg logv[64]; static int nlog;

static void rep_set(int i,int c,int v){
  int old=rep[i*k+c]; if(old==v) return;
  logv[nlog++] = (Chg){0,i,c,old};
  rep[i*k+c]=v;
  for(int g=0;g<G;g++){ int *r=rows+(size_t)(i*G+g)*k; set_entry(r,gsig[g*k+c],gpi[(g*k+c)*q+v]); }
}
static void free_set(int j,int c,int v){
  int *r=rows+(size_t)(m*G+j)*k; if(r[c]==v) return;
  logv[nlog++] = (Chg){1,j,c,r[c]}; set_entry(r,c,v); }
static void undo(void){
  while(nlog>0){ Chg ch=logv[--nlog];
    if(ch.kind==0){ int i=ch.idx,c=ch.col,v=ch.old; rep[i*k+c]=v;
      for(int g=0;g<G;g++){ int *r=rows+(size_t)(i*G+g)*k; set_entry(r,gsig[g*k+c],gpi[(g*k+c)*q+v]); } }
    else { int *r=rows+(size_t)(m*G+ch.idx)*k; set_entry(r,ch.col,ch.old); } } }

static void apply_move(int R,const int *cols,const int *s3){
  if(R<m*G){ int i=R/G, g=R%G;
    for(int u=0;u<3;u++){ int rc=gisig[g*k+cols[u]]; int v=gipi[(g*k+cols[u])*q+s3[u]]; rep_set(i,rc,v); } }
  else { int j=R-m*G; for(int u=0;u<3;u++) free_set(j,cols[u],s3[u]); } }
static int GS=1000000;
static int read_group(const char *fn){
  FILE *fp=fopen(fn,"r"); if(!fp){perror(fn);exit(1);}
  int ng; if(fscanf(fp,"%d",&ng)!=1) exit(1);
  int *gen=malloc(sizeof(int)*ng*kq);
  for(int i=0;i<ng*kq;i++) if(fscanf(fp,"%d",&gen[i])!=1){fprintf(stderr,"gen read\n");exit(1);}
  fclose(fp);
  int cap=4096; int *el=malloc(sizeof(int)*cap*kq); int n=1;
  for(int i=0;i<kq;i++) el[i]=i;
  for(int h=0;h<n;h++) for(int j=0;j<ng;j++){
    int tmp[256]; for(int x=0;x<kq;x++) tmp[x]=gen[j*kq+el[h*kq+x]];
    int found=0; for(int e=0;e<n&&!found;e++) if(!memcmp(el+e*kq,tmp,sizeof(int)*kq)) found=1;
    if(!found){ if(n==cap){fprintf(stderr,"group too large\n");exit(1);} memcpy(el+n*kq,tmp,sizeof(int)*kq); n++; } }
  G=n;
  gsig=malloc(sizeof(int)*G*k); gpi=malloc(sizeof(int)*G*k*q); gisig=malloc(sizeof(int)*G*k); gipi=malloc(sizeof(int)*G*k*q);
  for(int g=0;g<G;g++) for(int c=0;c<k;c++){
    int c2=el[g*kq+c*q]/q; gsig[g*k+c]=c2; gisig[g*k+c2]=c;
    for(int s=0;s<q;s++){ int im=el[g*kq+c*q+s]; if(im/q!=c2){fprintf(stderr,"bad gen\n");exit(1);} gpi[(g*k+c)*q+s]=im%q; gipi[(g*k+c2)*q+im%q]=s; } }
  free(el); free(gen); return G; }

static void write_sol(const char *prefix,int ntot){
  char fn[512]; snprintf(fn,sizeof fn,"%s_rows.txt",prefix);
  /* dedupe */
  int tot=NR+(useconst?q:0); int *all=malloc(sizeof(int)*tot*k); int n=0;
  for(int r=0;r<NR;r++){ memcpy(all+n*k,rows+(size_t)r*k,sizeof(int)*k); n++; }
  if(useconst) for(int s=0;s<q;s++){ for(int c=0;c<k;c++) all[n*k+c]=s; n++; }
  int nd=0; for(int r=0;r<n;r++){ int dup=0; for(int u=0;u<nd&&!dup;u++) if(!memcmp(all+u*k,all+r*k,sizeof(int)*k)) dup=1;
    if(!dup){ if(nd!=r) memcpy(all+nd*k,all+r*k,sizeof(int)*k); nd++; } }
  snprintf(fn,sizeof fn,"%s_N%d.txt",prefix,nd);
  FILE *fp=fopen(fn,"w"); for(int r=0;r<nd;r++){ for(int c=0;c<k;c++) fprintf(fp,c?" %d":"%d",all[r*k+c]); fprintf(fp,"\n"); } fclose(fp);
  snprintf(fn,sizeof fn,"%s_reps.txt",prefix);
  fp=fopen(fn,"w"); fprintf(fp,"%d %d %d %d %d\n",m,f,useconst,G,nd);
  for(int i=0;i<m;i++){ for(int c=0;c<k;c++) fprintf(fp,c?" %d":"%d",rep[i*k+c]); fprintf(fp,"\n"); }
  for(int j=0;j<f;j++){ int *r=rows+(size_t)(m*G+j)*k; for(int c=0;c<k;c++) fprintf(fp,c?" %d":"%d",r[c]); fprintf(fp,"\n"); }
  fclose(fp); free(all);
  printf("SOLUTION N=%d (raw %d) written\n",nd,ntot); fflush(stdout); }

int main(int argc,char **argv){
  if(argc<11){fprintf(stderr,"usage: gsa q k m f const genfile seed seconds T0 out_prefix [startreps]\n");return 1;}
  q=atoi(argv[1]); k=atoi(argv[2]); m=atoi(argv[3]); f=atoi(argv[4]); useconst=atoi(argv[5]);
  const char *gf=argv[6]; rs=strtoull(argv[7],0,10)*2654435761ULL+88172645463325252ULL; double secs=atof(argv[8]);
  double T0=atof(argv[9]); const char *pre=argv[10]; kq=k*q;
  read_group(gf);
  NR=m*G+f; rows=calloc((size_t)NR*k,sizeof(int)); rep=calloc((size_t)m*k,sizeof(int));
  triidx=malloc(sizeof(int)*k*k*k); ntri=0;
  tra=malloc(sizeof(int)*k*k*k); trb=malloc(sizeof(int)*k*k*k); trc=malloc(sizeof(int)*k*k*k);
  for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++){ tra[ntri]=a;trb[ntri]=b;trc[ntri]=c; triidx[(a*k+b)*k+c]=ntri++; }
  int NT=ntri*q*q*q; cnt=calloc(NT,sizeof(uint16_t)); unc=malloc(sizeof(int)*NT); upos=malloc(sizeof(int)*NT); nunc=0;
  for(int t=0;t<NT;t++) unc_add(t);
  for(int i=0;i<m;i++) for(int c=0;c<k;c++) rep[i*k+c]=rnd()%q;
  int *freeinit=malloc(sizeof(int)*(f>0?f:1)*k); for(int i=0;i<f*k;i++) freeinit[i]=rnd()%q;
  if(argc>11){ FILE *fp=fopen(argv[11],"r"); int m0,f0,c0,G0,n0; if(fscanf(fp,"%d %d %d %d %d",&m0,&f0,&c0,&G0,&n0)!=5) return 1;
    for(int i=0;i<m0;i++) for(int c=0;c<k;c++){ int v; if(fscanf(fp,"%d",&v)!=1) return 1; if(i<m) rep[i*k+c]=v; }
    for(int j=0;j<f0;j++) for(int c=0;c<k;c++){ int v; if(fscanf(fp,"%d",&v)!=1) return 1; if(j<f) freeinit[j*k+c]=v; }
    fclose(fp); }
  for(int i=0;i<m;i++) for(int g=0;g<G;g++){ int *r=rows+(size_t)(i*G+g)*k; for(int c=0;c<k;c++) r[gsig[g*k+c]]=gpi[(g*k+c)*q+rep[i*k+c]]; }
  for(int j=0;j<f;j++) memcpy(rows+(size_t)(m*G+j)*k,freeinit+j*k,sizeof(int)*k);
  for(int r=0;r<NR;r++) row_addrem(rows+(size_t)r*k,+1);
  if(useconst) for(int s=0;s<q;s++){ int cr[64]; for(int c=0;c<k;c++) cr[c]=s; row_addrem(cr,+1); }
  printf("q=%d k=%d |G|=%d m=%d f=%d const=%d rawN=%d tuples=%d unc0=%d\n",q,k,G,m,f,useconst,NR+(useconst?q:0),NT,nunc); fflush(stdout);
  if(getenv("GSA_S")) GS=atoi(getenv("GSA_S"));
  double CYC=getenv("GSA_CYC")?atof(getenv("GSA_CYC")):60.0;
  clock_t st=clock(); double T=T0; long it=0; int best=nunc; long lastimp=0; double lastrep=0, cyc0=0;
  while(1){
    it++;
    if((it&1023)==0){ double el=(double)(clock()-st)/CLOCKS_PER_SEC; if(el>secs) break;
      double fr=(el-cyc0)/CYC; if(fr>1){ cyc0=el; fr=0; }
      T=T0*pow(0.02,fr);
      if(el-lastrep>30){ lastrep=el; printf("t=%.0fs it=%ld unc=%d best=%d T=%.3f f=%d\n",el,it,nunc,best,T,f); fflush(stdout);} }
    if(nunc==0){ write_sol(pre,NR+(useconst?q:0)); 
      if(f==0){ if(m<=0) break;
        /* Bahn mit kleinstem Verlust aufloesen: ans Ende tauschen, ihre G Zeilen werden freie Zeilen */
        int bi=-1,bl=1<<30;
        for(int i=0;i<m;i++){ int u0=nunc; for(int g=0;g<G;g++) row_addrem(rows+(size_t)(i*G+g)*k,-1);
          int l=nunc-u0; for(int g=0;g<G;g++) row_addrem(rows+(size_t)(i*G+g)*k,+1); if(l<bl){bl=l;bi=i;} }
        int L=m-1;
        if(bi!=L){ for(int c=0;c<k;c++){int t=rep[bi*k+c];rep[bi*k+c]=rep[L*k+c];rep[L*k+c]=t;}
          for(size_t x=0;x<(size_t)G*k;x++){int t=rows[(size_t)bi*G*k+x];rows[(size_t)bi*G*k+x]=rows[(size_t)L*G*k+x];rows[(size_t)L*G*k+x]=t;} }
        m--; f+=G; printf("dissolve orbit (loss %d) -> m=%d f=%d\n",bl,m,f); }
      /* freie Zeile mit kleinstem Alleinbeitrag streichen */
      int j=0,bu=1<<30;
      for(int jj=0;jj<f;jj++){ int *r=rows+(size_t)(m*G+jj)*k; int u=0;
        for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++) if(cnt[tupidx(r,a,b,c)]==1) u++;
        if(u<bu||(u==bu&&(rnd()&1))){bu=u;j=jj;} }
      int *rj=rows+(size_t)(m*G+j)*k; int *rl=rows+(size_t)(m*G+f-1)*k;
      row_addrem(rj,-1); memcpy(rj,rl,sizeof(int)*k); f--; NR--; best=nunc; lastimp=it; cyc0=(double)(clock()-st)/CLOCKS_PER_SEC; T=T0;
      printf("drop free row -> f=%d unc=%d\n",f,nunc); fflush(stdout); continue; }
    int t=unc[rnd()%nunc]; int tr=t/(q*q*q), sy=t%(q*q*q);
    int s3[3]={sy/(q*q),(sy/q)%q,sy%q};
    int a=tra[tr],b=trb[tr],c=trc[tr];
    int cols[3]={a,b,c};
    int before=nunc; int bestR=-1, bestd=1<<30; int ncand=0, nties=0;
    /* Kandidaten: Zeilen mit Uebereinstimmung in 2 der 3 Positionen; sonst 1; sonst zufaellig */
    int need=2; 
    for(int pass=0;pass<2 && ncand==0;pass++,need--){
      for(int R=0;R<NR;R++){ const int *r=rows+(size_t)R*k; int ag=(r[a]==s3[0])+(r[b]==s3[1])+(r[c]==s3[2]);
        if(ag!=need) continue; if(need==1 && (rnd()%4)) continue; /* bei 1 nur Stichprobe */
        ncand++; nlog=0; apply_move(R,cols,s3); int dd=nunc-before; undo();
        if(dd<bestd){ bestd=dd; bestR=R; nties=1; } else if(dd==bestd && (rnd()%(++nties))==0) bestR=R;
        if(ncand>=GS) break; } }
    if(bestR<0) bestR=rnd()%NR;
    nlog=0; apply_move(bestR,cols,s3);
    int d=nunc-before;
    if(d<=0 || urand()<exp(-d/T)){ if(nunc<best){best=nunc;lastimp=it;} }
    else undo();
  }
  printf("END it=%ld unc=%d best=%d\n",it,nunc,best);
  { char fn[512]; snprintf(fn,sizeof fn,"%s_final_unc%d.txt",pre,nunc); FILE *fp=fopen(fn,"w");
    for(int r=0;r<NR;r++){ for(int c=0;c<k;c++) fprintf(fp,c?" %d":"%d",rows[(size_t)r*k+c]); fprintf(fp,"\n"); }
    if(useconst) for(int s2=0;s2<q;s2++){ for(int c=0;c<k;c++) fprintf(fp,c?" %d":"%d",s2); fprintf(fp,"\n"); }
    fclose(fp); }
  return 0; }
