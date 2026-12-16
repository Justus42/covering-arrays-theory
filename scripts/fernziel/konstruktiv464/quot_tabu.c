/* quot_tabu.c -- KONSTRUKTIV-464: Tabu-Suche im Quotientenmodell (SAT-Finder, kein Beweis).
 * Zustand: B ausgewaehlte Orbits (Variablen); Kosten = Zahl ungedeckter Bedingungen.
 * Zug: einen gewaehlten Orbit gegen einen ungewaehlten tauschen (bester nicht-tabu Zug, Gleichstand zufaellig);
 * Kandidaten fuer den Neuzugang: Orbits in einer zufaelligen ungedeckten Bedingung.
 * Aufruf: ./quot_tabu inst.txt B iters seed  -> druckt bestes Kosten und die beste Auswahl (SOL ...).  std-only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long rs; static unsigned rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>11);}
int nv,nc,*clen,**cvar,*vcn,**vcons,*cov,*sel,*pos,B,*selist,*tabu;
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); B=atoi(argv[2]); long iters=atol(argv[3]); rs=atoll(argv[4])*2654435761ull+12345;
  if(fscanf(f,"%d %d",&nv,&nc)!=2) return 2;
  clen=malloc(nc*sizeof(int)); cvar=malloc(nc*sizeof(int*)); vcn=calloc(nv,sizeof(int));
  for(int c=0;c<nc;c++){ if(fscanf(f,"%d",&clen[c])!=1) return 2; cvar[c]=malloc(clen[c]*sizeof(int)); for(int j=0;j<clen[c];j++){ if(fscanf(f,"%d",&cvar[c][j])!=1) return 2; vcn[cvar[c][j]]++; } }
  vcons=malloc(nv*sizeof(int*)); int*fill=calloc(nv,sizeof(int)); for(int v=0;v<nv;v++) vcons[v]=malloc(vcn[v]*sizeof(int));
  for(int c=0;c<nc;c++) for(int j=0;j<clen[c];j++){int v=cvar[c][j]; vcons[v][fill[v]++]=c;}
  cov=calloc(nc,sizeof(int)); sel=calloc(nv,sizeof(int)); selist=malloc(B*sizeof(int)); tabu=calloc(nv,sizeof(int)); pos=malloc(nv*sizeof(int));
  int unc=nc; int ns=0;
  while(ns<B){ int v=rnd()%nv; if(sel[v]) continue; sel[v]=1; pos[v]=ns; selist[ns++]=v; for(int j=0;j<vcn[v];j++) if(cov[vcons[v][j]]++==0) unc--; }
  int best=unc; int *bestsel=malloc(B*sizeof(int)); memcpy(bestsel,selist,B*sizeof(int));
  int *unclist=malloc(nc*sizeof(int));
  int *loss=calloc(nv,sizeof(int)); /* loss[v] = Bedingungen, die nur v deckt (v gewaehlt) */
  for(long it=1; it<=iters && best>0; it++){
    int nu=0; for(int c=0;c<nc;c++) if(!cov[c]) unclist[nu++]=c;
    if(nu==0) break;
    int c0=unclist[rnd()%nu];
    for(int i=0;i<B;i++){ int v=selist[i]; int l=0; for(int j=0;j<vcn[v];j++) if(cov[vcons[v][j]]==1) l++; loss[v]=l; }
    int bd=1<<30, bin=-1, bout=-1, nt=0;
    for(int a=0;a<clen[c0];a++){ int w=cvar[c0][a];
      /* gain fuer w */
      for(int j=0;j<vcn[w];j++) cov[vcons[w][j]]++;
      for(int i=0;i<B;i++){ int v=selist[i];
        int l=0; for(int j=0;j<vcn[v];j++) if(cov[vcons[v][j]]==1) l++;
        int g=0; for(int j=0;j<vcn[w];j++) if(cov[vcons[w][j]]==1) g++;  /* newly covered by w */
        int delta=l-g; /* Aenderung von unc */
        int istabu = (tabu[w]>it || tabu[v]>it) && (unc+delta>=best);
        if(istabu) continue;
        if(delta<bd){bd=delta;bin=w;bout=v;nt=1;} else if(delta==bd && rnd()%(++nt)==0){bin=w;bout=v;}
      }
      for(int j=0;j<vcn[w];j++) cov[vcons[w][j]]--;
    }
    if(bin<0) continue;
    /* apply */
    for(int j=0;j<vcn[bin];j++) if(cov[vcons[bin][j]]++==0) unc--;
    for(int j=0;j<vcn[bout];j++) if(--cov[vcons[bout][j]]==0) unc++;
    int p=pos[bout]; selist[p]=bin; pos[bin]=p; sel[bin]=1; sel[bout]=0;
    tabu[bout]=it+3+rnd()%5; tabu[bin]=it+1+rnd()%3;
    if(unc<best){best=unc; memcpy(bestsel,selist,B*sizeof(int));}
  }
  printf("best %d\n",best);
  printf("SOL"); for(int i=0;i<B;i++) printf(" %d",bestsel[i]); printf("\n");
  return 0;
}
