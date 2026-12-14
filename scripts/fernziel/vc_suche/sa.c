/* Simuliertes Abkuehlen: Ueberdeckungen S fester Groesse n = b + e in der
 * linearen Huelle, Ziel: grosse gierige Paarungszahl nu_g des Konfliktgraphen
 * (untere Schranke fuer vc).  Strafe W je unbedeckte Flaeche.
 * Strafe W aus Umgebungsvariable SA_W (Vorgabe 4).  Struktur aus struktur.py.  Nur Standardbibliothek.
 * Aufruf: sa struktur e schritte seed T0 T1 ausgabe [start]
 *   start: Datei mit Punktindizes (eine Zeile, Leerzeichen) oder fehlt (zufaellig)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int N, F, Q, NT, B, G = 0;   /* G Zusatzbloecke (nur Bedeckung) */
static int *fl;        /* F*Q Punkte */
static int *pf;        /* N*NT Flaechen je Punkt */
static int *pfn, PT;
static int *u;         /* u_F */
static char *inS;
static int *Sl, *pos;  /* Liste von S, Position */
static int nS;
static unsigned long long rs;
static inline unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }

static int *mark, stamp = 0;
static int *dlist; static int nd;   /* doppelte Flaechen */
static int *dpos;

static void dadd(int f){ dpos[f]=nd; dlist[nd++]=f; }
static void ddel(int f){ int p=dpos[f]; int g=dlist[--nd]; dlist[p]=g; dpos[g]=p; dpos[f]=-1; }

static int nu_g(void){
    /* gierig: Flaechen in Reihenfolge von dlist, je Flaeche Paare unter
       ungepaarten Punkten. */
    stamp++;
    int nu=0;
    for(int k=0;k<nd;k++){
        int f=dlist[k]; int c=0;
        for(int j=0;j<Q;j++){ int p=fl[f*Q+j]; if(inS[p] && mark[p]!=stamp){ c++; } }
        int m=c/2; if(!m) continue;
        nu+=m; int t=2*m;
        for(int j=0;j<Q && t;j++){ int p=fl[f*Q+j]; if(inS[p] && mark[p]!=stamp){ mark[p]=stamp; t--; } }
    }
    return nu;
}
static int unc=0;
static void setp(int p, int v){
    inS[p]=v;
    for(int k=0;k<pfn[p];k++){ int f=pf[p*PT+k];
        if(v){ u[f]++; if(u[f]==1) unc--; if(u[f]==2 && f<F) dadd(f);} 
        else { u[f]--; if(u[f]==0) unc++; if(u[f]==1 && f<F) ddel(f);} }
}
int main(int argc,char**argv){
    if(argc<8){fprintf(stderr,"Aufruf\n");return 1;}
    FILE*fi=fopen(argv[1],"r"); int e=atoi(argv[2]); long long steps=atoll(argv[3]);
    rs=0x9E3779B97F4A7C15ULL*(unsigned long long)(atoi(argv[4])+1);
    double T0=atof(argv[5]),T1=atof(argv[6]);
    if(fscanf(fi,"%d %d %d %d %d",&N,&F,&Q,&NT,&B)!=5) return 1;
    { char zb[256]; if(fgets(zb,sizeof zb,fi) && sscanf(zb,"%d",&G)!=1) G=0; }
    fl=malloc(sizeof(int)*(F+G)*Q); pfn=calloc(N,sizeof(int));
    for(int f=0;f<F+G;f++) for(int j=0;j<Q;j++){ int p; if(fscanf(fi,"%d",&p)!=1) return 1; fl[f*Q+j]=p; pfn[p]++; }
    PT=0; for(int p=0;p<N;p++) if(pfn[p]>PT) PT=pfn[p];
    pf=malloc(sizeof(int)*N*PT); memset(pfn,0,sizeof(int)*N);
    for(int f=0;f<F+G;f++) for(int j=0;j<Q;j++){ int p=fl[f*Q+j]; pf[p*PT+pfn[p]++]=f; }
    u=calloc(F+G,sizeof(int)); inS=calloc(N,1); mark=calloc(N,sizeof(int));
    dlist=malloc(sizeof(int)*F); dpos=malloc(sizeof(int)*F); for(int f=0;f<F;f++) dpos[f]=-1;
    Sl=malloc(sizeof(int)*N); pos=malloc(sizeof(int)*N);
    int n=B+e; unc=F+G;
    if(argc>8){ FILE*fs=fopen(argv[8],"r"); int p; nS=0; while(fscanf(fs,"%d",&p)==1){ setp(p,1);} fclose(fs);} 
    int cnt=0; for(int p=0;p<N;p++) if(inS[p]) cnt++;
    while(cnt<n){ int p=rnd()%N; if(!inS[p]){ setp(p,1); cnt++; } }
    while(cnt>n){ int p=rnd()%N; if(inS[p]){ setp(p,0); cnt--; } }
    int *out=malloc(sizeof(int)*N); int no=0;
    nS=0; no=0; for(int p=0;p<N;p++){ if(inS[p]){pos[p]=nS; Sl[nS++]=p;} else {pos[p]=no; out[no++]=p;} }
    const double W = getenv("SA_W") ? atof(getenv("SA_W")) : 4.0;  /* Strafe je unbedeckte Flaeche */
    double cur = nu_g() - W*unc, best=-1e9; int bestnu=-1;
    char *bestS=malloc(N);
    for(long long s=0;s<steps;s++){
        double T=T0*pow(T1/T0,(double)s/steps);
        int i=rnd()%nS, j=rnd()%no; int a=Sl[i], b=out[j];
        setp(a,0); setp(b,1);
        double nv = nu_g() - W*unc;
        if(nv>=cur || exp((nv-cur)/T) > (rnd()%1000000)/1e6){
            cur=nv; Sl[i]=b; out[j]=a;
            if(unc==0 && nv>best){ best=nv; bestnu=(int)nv; memcpy(bestS,inS,N);
            }
        } else { setp(b,0); setp(a,1); }
    }
    FILE*fo=fopen(argv[7],"w");
    for(int p=0;p<N;p++) if(bestS[p]) fprintf(fo,"%d ",p);
    fprintf(fo,"\n"); fclose(fo);
    printf("e=%d bestes nu_g=%d (untere Schranke vc)\n",e,bestnu);
    return 0;
}
