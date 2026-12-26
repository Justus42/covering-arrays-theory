// arcz2: Boegen der Form in einer Translationsebene der Ordnung q = p^2 (p <= 7), Tiefensuche mit Vorwaertspruefung.
// Eingabe (stdin): Zeile "p", dann q+1 Zeilen mit je p^4 Nebenklassen-Kennungen (0..q-1) der Punkte von F_p^4
// fuer jede Komponente (von mkspreads.py erzeugt; Kennung 0 = Komponente selbst).
// Aufruf: arcz2 a b [maxsol] [nodelimit]
//   a, b  : verborgene Klassen; die Geraden der ersten beiden sichtbaren Klassen gehen durch 0 (Translationen),
//           die dritte sichtbare Klasse laeuft ueber Vertreter modulo F_p^* (Homothetien, Gewicht p-1).
//   maxsol: Abbruch nach so vielen Loesungen (0 = alle zaehlen).  nodelimit: Knotenlimit (0 = keines).
// Ausgabe: "a b sols=<Boegen mod Translationen> nodes=<Knoten> status=<done|limit|stopped>"
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXQ 49
#define MAXN 2401
#define MAXC 50
static int p, q, n, nc;
static unsigned char tab[MAXC][MAXN];          // tab[j][P] = Nebenklasse von P bzgl. Komponente j
static short line[MAXC][MAXQ][MAXQ];             // Punkte der Geraden (j,c)
static int vis[MAXC], nv;
static unsigned char cnt[MAXN];
static uint64_t dom[MAXC];
static int asg[MAXC];
static unsigned long long nodes, sols, maxsol, nodelimit; static int stopped;
// Spur fuer Ruecknahme
static int trj[1<<22]; static uint64_t trv[1<<22]; static int trn;

static int assign(int j, int c){
  // setzt Gerade (j,c), Vorwaertspruefung; Rueckgabe 0 bei Widerspruch. Alle Zaehler werden immer
  // vollstaendig erhoeht, damit unassign symmetrisch zuruecknimmt.
  asg[j]=c; int ok=1;
  for(int k=0;k<q;k++){ int P=line[j][c][k];
    cnt[P]++;
    if(cnt[P]>=3) ok=0;
    if(cnt[P]==2 && ok){
      for(int t=0;t<nv;t++){ int m=vis[t]; if(asg[m]>=0) continue;
        uint64_t bit=1ULL<<tab[m][P];
        if(dom[m]&bit){ trj[trn]=m; trv[trn]=dom[m]; trn++; dom[m]&=~bit; if(!dom[m]) ok=0; }
      }
    }
  }
  return ok;
}
static void unassign(int j,int c,int mark){
  while(trn>mark){ trn--; dom[trj[trn]]=trv[trn]; }
  for(int k=0;k<q;k++) cnt[line[j][c][k]]--;
  asg[j]=-1;
}
static void dfs(int depth){
  if(stopped) return;
  nodes++;
  if(nodelimit && nodes>nodelimit){ stopped=1; return; }
  if(depth==nv){ sols++; if(maxsol && sols>=maxsol) stopped=2; return; }
  int best=-1,bc=1000;
  for(int t=0;t<nv;t++){ int m=vis[t]; if(asg[m]>=0) continue; int c=__builtin_popcountll(dom[m]); if(c<bc){bc=c;best=m;} }
  if(bc==0) return;
  uint64_t d=dom[best];
  while(d){ int c=__builtin_ctzll(d); d&=d-1;
    int mark=trn;
    if(assign(best,c)) dfs(depth+1);
    unassign(best,c,mark);
    if(stopped) return;
  }
}
int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage\n");return 1;}
  int a=atoi(argv[1]), b=atoi(argv[2]);
  maxsol = argc>3? strtoull(argv[3],0,10):0; nodelimit = argc>4? strtoull(argv[4],0,10):0;
  if(scanf("%d",&p)!=1) return 1; q=p*p; n=q*q; nc=q+1;
  for(int j=0;j<nc;j++) for(int P=0;P<n;P++){int v; if(scanf("%d",&v)!=1) return 1; tab[j][P]=v;}
  for(int j=0;j<nc;j++){ int fill[MAXQ]={0}; for(int P=0;P<n;P++){int c=tab[j][P]; line[j][c][fill[c]++]=P;} }
  nv=0; for(int j=0;j<nc;j++) if(j!=a&&j!=b) vis[nv++]=j;
  for(int j=0;j<nc;j++){asg[j]=-1; dom[j]=(q==64)?~0ULL:((1ULL<<q)-1);}
  memset(cnt,0,sizeof cnt); trn=0;
  int j1=vis[0], j2=vis[1], j3=vis[2];
  int m1=trn; if(!assign(j1,0)){printf("%d %d contradiction\n",a,b);return 0;}
  int m2=trn; if(!assign(j2,0)){printf("%d %d contradiction\n",a,b);return 0;}
  // dritte Klasse: Vertreter der Nebenklassen != 0 modulo F_p^*; Kennung = a2*p+a3 (Koordinatenvektor)
  unsigned long long total=0, totnodes=0; int status=0;
  for(int c=1;c<q;c++){
    int x=c/p, y=c%p, rep=1;
    for(int k=2;k<p;k++){ int c2=((x*k)%p)*p+(y*k)%p; if(c2<c){rep=0;break;} }
    if(!rep) continue;
    if(!(dom[j3]&(1ULL<<c))) continue;
    sols=0; stopped=0;
    int mk=trn;
    if(assign(j3,c)) dfs(3);
    unassign(j3,c,mk);
    total+=sols*(p-1); totnodes=nodes;
    if(stopped==1){status=1;break;}
    if(stopped==2){status=2;break;}
  }
  (void)m1;(void)m2;
  printf("%d %d sols=%llu nodes=%llu status=%s\n",a,b,total,totnodes,status==0?"done":status==1?"limit":"stopped");
  return 0;
}
