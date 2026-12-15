/* quot_tabu3.c -- KONSTRUKTIV-464: Tabu-Suche im Quotientenmodell mit Quadrupel-Kappe (SAT-Finder, kein Beweis).
 * Instanz wie export_inst.py (Bedingungen quadrupelweise, je K = nc/15 Klassen hintereinander).
 * Zustand: B gewaehlte Orbits. u_q = ungedeckte Klassen in Quadrupel q.
 * Kosten = sum_q max(0, u_q - cap). cap = 0: reines Orbitmodell (alle Klassen gedeckt).
 * Hybrid: cap = floor(327/|U|) - B (Reparatur braucht >= |U| * u_q Einzelzeilen).
 * Zug: Tausch gewaehlt <-> ungewaehlt; Neuzugang aus einer ungedeckten Klasse eines verletzten Quadrupels.
 * Aufruf: ./quot_tabu3 inst B cap iters seed -> "best <kosten>" und "SOL <orbits>". std-only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long rs; static unsigned rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}
#define NQ 15
int nv,nc,K,*clen,**cvar,(*cls)[NQ],*cov,*sel,*pos,*selist,*u,cap,B; long *tabu;
static int pen(int x){return x>cap?x-cap:0;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); B=atoi(argv[2]); cap=atoi(argv[3]); long iters=atol(argv[4]); rs=atoll(argv[5])*2654435761ull+12345;
  if(fscanf(f,"%d %d",&nv,&nc)!=2) return 2; K=nc/NQ;
  clen=malloc(nc*sizeof(int)); cvar=malloc(nc*sizeof(int*)); cls=malloc(nv*sizeof(*cls));
  for(int c=0;c<nc;c++){ if(fscanf(f,"%d",&clen[c])!=1) return 2; cvar[c]=malloc(clen[c]*sizeof(int));
    for(int j=0;j<clen[c];j++){ if(fscanf(f,"%d",&cvar[c][j])!=1) return 2; cls[cvar[c][j]][c/K]=c; } }
  cov=calloc(nc,sizeof(int)); sel=calloc(nv,sizeof(int)); pos=malloc(nv*sizeof(int)); selist=malloc(B*sizeof(int)); tabu=calloc(nv,sizeof(long)); u=malloc(NQ*sizeof(int));
  for(int q=0;q<NQ;q++) u[q]=K;
  int ns=0; while(ns<B){int v=rnd()%nv; if(sel[v]) continue; sel[v]=1; pos[v]=ns; selist[ns++]=v; for(int q=0;q<NQ;q++) if(cov[cls[v][q]]++==0) u[q]--;}
  int cost=0; for(int q=0;q<NQ;q++) cost+=pen(u[q]);
  int best=cost; int*bestsel=malloc(B*sizeof(int)); memcpy(bestsel,selist,B*sizeof(int));
  int vq[NQ];
  for(long it=1; it<=iters && best>0; it++){
    int nvq=0; for(int q=0;q<NQ;q++) if(u[q]>cap) vq[nvq++]=q;
    int q0=vq[rnd()%nvq];
    int c0; { int cnt=0; c0=-1; for(int c=q0*K;c<(q0+1)*K;c++) if(!cov[c] && rnd()%(++cnt)==0) c0=c; }
    int bd=1<<30,bin=-1,bout=-1,nt=0;
    for(int a=0;a<clen[c0];a++){ int w=cvar[c0][a];
      for(int i=0;i<B;i++){ int v=selist[i]; int delta=0;
        for(int q=0;q<NQ;q++){ int ca=cls[v][q], cb=cls[w][q]; if(ca==cb) continue;
          int nu=u[q]+(cov[ca]==1)-(cov[cb]==0); delta+=pen(nu)-pen(u[q]); }
        if((tabu[w]>it||tabu[v]>it) && cost+delta>=best) continue;
        if(delta<bd){bd=delta;bin=w;bout=v;nt=1;} else if(delta==bd && rnd()%(++nt)==0){bin=w;bout=v;}
      } }
    if(bin<0) continue;
    for(int q=0;q<NQ;q++){ if(cov[cls[bin][q]]++==0) u[q]--; if(--cov[cls[bout][q]]==0) u[q]++; }
    cost=0; for(int q=0;q<NQ;q++) cost+=pen(u[q]);
    int p=pos[bout]; selist[p]=bin; pos[bin]=p; sel[bin]=1; sel[bout]=0;
    tabu[bout]=it+3+rnd()%5; tabu[bin]=it+1+rnd()%3;
    if(cost<best){best=cost; memcpy(bestsel,selist,B*sizeof(int));}
  }
  printf("best %d\nSOL",best); for(int i=0;i<B;i++) printf(" %d",bestsel[i]); printf("\n");
  return 0;
}
