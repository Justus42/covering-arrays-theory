/* Gegenlese Hall/Dot 297-298 (Opus): eigene Traegerrechnungen in M_2(F_p).
 * Unabhaengig geschrieben (C99, nur Standardbibliothek).  Modi:
 *   traeger info  p          Koerper, Antiraeume, Normformel, projektive Z, Konjugationsklassen
 *   traeger lemmaC p         Lemma C exakt: max. Indexmenge (A,B,D verschieden), homogen/homogen
 *   traeger c1 p [exakt [rez]] C1: homogen/affin (rez=1: reziprok-affin), Matching A/B; exakt=1 zusaetzlich
 *                            exakte Auswahl mit verschiedenen A,B,D (ohne DD)
 *   traeger h1 p target v    H1/H1, Variante v=0 aff/aff, 1 rez/rez, 2 aff/rez, 3 rez/aff (DD-Suche)
 *   traeger h2 p target m    H2/H2; m Bit0: alle irreduziblen A-Charakteristiken statt Skalierungs-
 *                            normierung, Bit1: ohne Erste-Kante-Reduktion bei skalarem Z
 *   traeger ctrl p n seed    Kontrolle Suche gegen erschoepfende Teilmengen und 6x6-Blockrang
 *   traeger invar p n        Invarianz von Kantenbedingung und DD unter den Normierungsabbildungen
 * DD wird ueber F_ij=(B_j-B_i)(D_j-D_i)^{-1} geprueft: i,j,k verträglich <=> det(F_ij-F_ik)!=0
 * (Schnittpunkt der Geraden y+xD=uB).  Die Suche verzweigt ueber Wertegruppen (A-, B- oder
 * D-Wert mit wenigsten Kandidaten: eine Kante waehlen oder Wert auslassen); Schranke
 * min(#A-,#B-,#D-Werte) und Faerbungsschranke im Paargraphen der ersten gewaehlten Kante. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int P, NN, NSQ, RHO;
static uint16_t *MUL;
static int *DET, *TRC, *INV, *ISSQ;
static int md(int x){ x%=P; return x<0?x+P:x; }
static int enc(int a,int b,int c,int d){ return ((md(a)*P+md(b))*P+md(c))*P+md(d); }
static void dec(int x,int*a,int*b,int*c,int*d){ *d=x%P; x/=P; *c=x%P; x/=P; *b=x%P; *a=x/P; }
static int mul(int x,int y){ return MUL[(size_t)x*NN+y]; }
static int add(int x,int y){ int a,b,c,d,e,f,g,h; dec(x,&a,&b,&c,&d); dec(y,&e,&f,&g,&h); return enc(a+e,b+f,c+g,d+h); }
static int scal(int x,int s){ int a,b,c,d; dec(x,&a,&b,&c,&d); return enc(s*a,s*b,s*c,s*d); }
static int sub(int x,int y){ return add(x,scal(y,P-1)); }
static int finv(int x){ for(int y=1;y<P;y++) if(x*y%P==1) return y; return 0; }
static int ID;
static int proj(int x){ int m=x; for(int s=2;s<P;s++){ int y=scal(x,s); if(y<m) m=y; } return m; }

static void init(int p){
  P=p; NN=p*p*p*p; ID=0;
  ISSQ=calloc(P,sizeof(int)); for(int x=1;x<P;x++) ISSQ[x*x%P]=1;
  NSQ=2; while(ISSQ[NSQ]) NSQ++;
  RHO=md(-finv(NSQ));
  MUL=malloc((size_t)NN*NN*sizeof(uint16_t)); DET=malloc(NN*sizeof(int)); TRC=malloc(NN*sizeof(int)); INV=malloc(NN*sizeof(int));
  ID=enc(1,0,0,1);
  for(int x=0;x<NN;x++){ int a,b,c,d; dec(x,&a,&b,&c,&d); DET[x]=md(a*d-b*c); TRC[x]=md(a+d);
    INV[x]=-1; if(DET[x]){ int k=finv(DET[x]); INV[x]=enc(k*d,-k*b,-k*c,k*a); }
    for(int y=0;y<NN;y++){ int e,f,g,h; dec(y,&e,&f,&g,&h); MUL[(size_t)x*NN+y]=(uint16_t)enc(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h); } }
}
static int irred(int s,int d){ int disc=md(s*s-4*d); return disc!=0 && !ISSQ[disc]; }

/* eingebettete Koerper ueber spurfreie Erzeuger */
static int NF; static int FT[64]; static int FEL[64][256]; static int ANTI[64][256]; static int NANTI[64];
static void fields(void){
  NF=0;
  for(int x=1;x<NN;x++){ if(TRC[x]!=0) continue; if(!irred(0,DET[x])) continue; if(proj(x)!=x) continue;
    FT[NF]=x; int k=0; for(int a=0;a<P;a++) for(int b=0;b<P;b++) FEL[NF][k++]=add(scal(ID,a),scal(x,b));
    int na=0; for(int y=1;y<NN;y++) if(add(mul(x,y),mul(y,x))==0) ANTI[NF][na++]=y; NANTI[NF]=na; NF++; }
}
static int NZ; static int *ZP;
static void projz(void){ ZP=malloc(NN*sizeof(int)); NZ=0; for(int z=1;z<NN;z++) if(DET[z]&&proj(z)==z) ZP[NZ++]=z; }

/* ---------------- Suche ---------------- */
#define MAXE 512
#define W 8
typedef struct { uint64_t w[W]; } BS;
static int M; static int EA[MAXE],EB[MAXE],ED[MAXE]; static int KEY[3][MAXE]; static int NKEY[3];
static BS DIST[MAXE]; static int *FM; static BS *TRI; static unsigned char *TRIM; static int USEDD;
static long long NODES, LIMIT; static int CAP, FOUND, TARGET; static int CH[MAXE], SOL[MAXE];
static int bget(const BS*b,int i){ return (b->w[i>>6]>>(i&63))&1; }
static void bset(BS*b,int i){ b->w[i>>6]|=1ULL<<(i&63); }
static void bclr(BS*b,int i){ b->w[i>>6]&=~(1ULL<<(i&63)); }
static int bcnt(const BS*b){ int c=0; for(int k=0;k<W;k++) c+=__builtin_popcountll(b->w[k]); return c; }
static void band(BS*r,const BS*a){ for(int k=0;k<W;k++) r->w[k]&=a->w[k]; }
static int bany(const BS*b){ for(int k=0;k<W;k++) if(b->w[k]) return 1; return 0; }
static int bfirst(const BS*b){ for(int k=0;k<W;k++) if(b->w[k]) return k*64+__builtin_ctzll(b->w[k]); return -1; }

static void prep_edges(void){
  /* Schluessel kompaktifizieren */
  for(int t=0;t<3;t++){ int *src=t==0?EA:(t==1?EB:ED); static int mp[65536]; static int stamp[65536]; static int st=0; st++; int n=0;
    for(int i=0;i<M;i++){ int v=src[i]; if(stamp[v]!=st){ stamp[v]=st; mp[v]=n++; } KEY[t][i]=mp[v]; } NKEY[t]=n; }
  for(int i=0;i<M;i++){ memset(&DIST[i],0,sizeof(BS)); for(int j=0;j<M;j++) if(EA[i]!=EA[j]&&EB[i]!=EB[j]&&ED[i]!=ED[j]) bset(&DIST[i],j); }
  if(USEDD){
    FM=realloc(FM,(size_t)M*M*sizeof(int));
    for(int i=0;i<M;i++) for(int j=0;j<M;j++){ FM[(size_t)i*M+j]=-1; if(ED[i]!=ED[j]){ int v=sub(ED[j],ED[i]); if(!DET[v]){ fprintf(stderr,"D-Differenz singulaer\n"); exit(2);} FM[(size_t)i*M+j]=mul(sub(EB[j],EB[i]),INV[v]); } }
    TRI=realloc(TRI,(size_t)M*M*sizeof(BS)); TRIM=realloc(TRIM,(size_t)M*M); memset(TRIM,0,(size_t)M*M);
  }
}
static const BS* tri(int i,int j){
  size_t id=(size_t)i*M+j; if(TRIM[id]) return &TRI[id];
  BS r; memset(&r,0,sizeof r); BS c=DIST[i]; band(&c,&DIST[j]);
  int fij=FM[(size_t)i*M+j];
  for(int k=0;k<M;k++) if(bget(&c,k)){ if(DET[sub(fij,FM[(size_t)i*M+k])]) bset(&r,k); }
  TRI[id]=r; TRIM[id]=1; return &TRI[id];
}
static int colorbound(const BS*cand,int e0){
  /* gierige Faerbung im Graphen k~l <=> l in tri(e0,k); Cliquen dort sind obere Schranke */
  BS rest=*cand; int col=0;
  while(bany(&rest)){ col++; BS q=rest; while(bany(&q)){ int v=bfirst(&q); bclr(&rest,v); bclr(&q,v); const BS*nb=tri(e0,v); for(int k=0;k<W;k++) q.w[k]&=~nb->w[k]; } }
  return col;
}
static void rec(int c,BS cand){
  if(FOUND||CAP) return;
  if(c>=TARGET){ FOUND=1; memcpy(SOL,CH,c*sizeof(int)); return; }
  if(++NODES>LIMIT){ CAP=1; return; }
  static int cnt[3][MAXE];
  int g[3]={0,0,0}; int bestk=-1,bestv=-1,bestc=1<<30;
  for(int t=0;t<3;t++) memset(cnt[t],0,NKEY[t]*sizeof(int));
  for(int k=0;k<W;k++){ uint64_t w=cand.w[k]; while(w){ int i=k*64+__builtin_ctzll(w); w&=w-1; for(int t=0;t<3;t++) cnt[t][KEY[t][i]]++; } }
  for(int t=0;t<3;t++) for(int v=0;v<NKEY[t];v++) if(cnt[t][v]){ g[t]++; if(cnt[t][v]<bestc){ bestc=cnt[t][v]; bestk=t; bestv=v; } }
  int mg=g[0]; if(g[1]<mg) mg=g[1]; if(g[2]<mg) mg=g[2];
  if(c+mg<TARGET) return;
  if(USEDD && c>=1){ if(c+colorbound(&cand,CH[0])<TARGET) return; }
  /* eine Kante der Gruppe waehlen */
  for(int i=0;i<M;i++) if(bget(&cand,i)&&KEY[bestk][i]==bestv){
    BS nc=cand; band(&nc,&DIST[i]);
    if(USEDD) for(int f=0;f<c;f++) band(&nc,tri(i,CH[f]));
    CH[c]=i; rec(c+1,nc); if(FOUND||CAP) return;
  }
  /* Wert auslassen */
  BS nc=cand; for(int i=0;i<M;i++) if(bget(&cand,i)&&KEY[bestk][i]==bestv) bclr(&nc,i);
  rec(c,nc);
}
static int search_forced(int target,long long limit,int e){
  /* nur Loesungen, die Kante e enthalten */
  TARGET=target; LIMIT=limit; NODES=0; CAP=0; FOUND=0; CH[0]=e; BS c=DIST[e]; rec(1,c); return FOUND;
}
static int search(int target,long long limit){
  TARGET=target; LIMIT=limit; NODES=0; CAP=0; FOUND=0; BS all; memset(&all,0,sizeof all); for(int i=0;i<M;i++) bset(&all,i);
  rec(0,all); return FOUND;
}
/* bipartites Matching (Kuhn) zwischen Schluesseln s und t */
static int madj[MAXE][MAXE]; static int mdeg[MAXE]; static int mR[MAXE]; static int mseen[MAXE];
static int aug(int x){ for(int k=0;k<mdeg[x];k++){ int y=madj[x][k]; if(mseen[y]) continue; mseen[y]=1; if(mR[y]<0||aug(mR[y])){ mR[y]=x; return 1; } } return 0; }
static int matching(int s,int t){
  for(int x=0;x<NKEY[s];x++) mdeg[x]=0;
  for(int i=0;i<M;i++){ int x=KEY[s][i],y=KEY[t][i]; int dup=0; for(int k=0;k<mdeg[x];k++) if(madj[x][k]==y) dup=1; if(!dup) madj[x][mdeg[x]++]=y; }
  for(int y=0;y<NKEY[t];y++) mR[y]=-1; int r=0;
  for(int x=0;x<NKEY[s];x++){ memset(mseen,0,NKEY[t]*sizeof(int)); r+=aug(x); }
  return r;
}
static int edges_from(const int*As,int na,const int*Bs,int nb,int needtrace){
  M=0;
  for(int i=0;i<na;i++){ int a=As[i]; for(int j=0;j<nb;j++){ int b=Bs[j]; if(DET[b]!=md(RHO*DET[a])) continue; int d=mul(INV[a],b); if(needtrace&&TRC[d]) continue;
      if(M>=MAXE){ fprintf(stderr,"zu viele Kanten\n"); exit(3);} EA[M]=a; EB[M]=b; ED[M]=d; M++; } }
  return M;
}
/* 6x6-Blockrang: Zeilen x,y,u; Spaltenbloecke [D_i; I; -B_i] */
static int blockrank_ok(int i,int j,int k){
  int m[6][6]; int ids[3]={i,j,k};
  for(int b=0;b<3;b++){ int a1,b1,c1,d1,a2,b2,c2,d2; dec(ED[ids[b]],&a1,&b1,&c1,&d1); dec(EB[ids[b]],&a2,&b2,&c2,&d2);
    int Dm[2][2]={{a1,b1},{c1,d1}}, Bm[2][2]={{a2,b2},{c2,d2}};
    for(int r=0;r<2;r++) for(int s=0;s<2;s++){ m[r][2*b+s]=Dm[r][s]; m[2+r][2*b+s]=(r==s); m[4+r][2*b+s]=md(-Bm[r][s]); } }
  int rank=0;
  for(int col=0;col<6&&rank<6;col++){ int piv=-1; for(int r=rank;r<6;r++) if(md(m[r][col])){ piv=r; break; } if(piv<0) continue;
    for(int s=0;s<6;s++){ int t=m[rank][s]; m[rank][s]=m[piv][s]; m[piv][s]=t; }
    int iv=finv(md(m[rank][col]));
    for(int r=0;r<6;r++) if(r!=rank&&md(m[r][col])){ int f=md(m[r][col]*iv); for(int s=0;s<6;s++) m[r][s]=md(m[r][s]-f*m[rank][s]); }
    rank++; }
  return rank==6;
}
static int verify_solution(int n){
  for(int x=0;x<n;x++) for(int y=x+1;y<n;y++){ int i=SOL[x],j=SOL[y]; if(EA[i]==EA[j]||EB[i]==EB[j]||ED[i]==ED[j]) return 0; if(!DET[sub(EA[i],EA[j])]||!DET[sub(EB[i],EB[j])]||!DET[sub(ED[i],ED[j])]) return 0;
    for(int z=y+1;z<n;z++) if(USEDD&&!blockrank_ok(i,j,SOL[z])) return 0; }
  for(int x=0;x<n;x++){ int i=SOL[x]; if(TRC[ED[i]]||DET[ED[i]]!=RHO) return 0; }
  return 1;
}

/* ---------------- Modi ---------------- */
static void mode_info(void){
  printf("p %d nichtquadrat n %d rho %d\n",P,NSQ,RHO);
  printf("eingebettete Koerper %d (soll p(p-1)/2=%d)\n",NF,P*(P-1)/2);
  int ok=1; for(int f=0;f<NF;f++) if(NANTI[f]!=P*P-1) ok=0; printf("Antiraum je Koerper p^2-1: %s\n",ok?"ja":"NEIN");
  /* Normformel (N): det(a+C)=det(a)+det(C) fuer a in K, C in Anti(K) */
  long long chk=0,bad=0; for(int f=0;f<NF;f++) for(int i=0;i<P*P;i++){ int a=FEL[f][i]; for(int j=0;j<NANTI[f];j++){ int C=ANTI[f][j]; chk++; if(DET[add(a,C)]!=md(DET[a]+DET[C])) bad++; } }
  printf("Normformel det(a+C)=N(a)-N(c): %lld Faelle, %lld Abweichungen\n",chk,bad);
  printf("projektive Z %d\n",NZ);
  int *seen=calloc(NN,sizeof(int)); int sizes[64],ns=0;
  for(int i=0;i<NZ;i++){ int z=ZP[i]; if(seen[z]) continue; int cnt=0; for(int u=1;u<NN;u++) if(DET[u]){ int y=proj(mul(mul(INV[u],z),u)); if(!seen[y]){ seen[y]=1; cnt++; } } sizes[ns++]=cnt; }
  for(int i=0;i<ns;i++) for(int j=i+1;j<ns;j++) if(sizes[j]<sizes[i]){ int t=sizes[i]; sizes[i]=sizes[j]; sizes[j]=t; }
  printf("projektive Konjugationsklassen %d:",ns); int tot=0; for(int i=0;i<ns;i++){ printf(" %d",sizes[i]); tot+=sizes[i]; } printf(" (Summe %d)\n",tot);
  free(seen);
}
static void mode_lemmaC(void){
  /* A=a in K0^*, B=bZ mit b in L^*, Z projektiv; Bedingungen tr D=0, det D=rho */
  int As[256],na=0; for(int i=0;i<P*P;i++) if(FEL[0][i]&&DET[FEL[0][i]]) As[na++]=FEL[0][i];
  int maxsame=0,maxdiff=0; long long settings=0; USEDD=0;
  for(int f=0;f<NF;f++) for(int zi=0;zi<NZ;zi++){ int z=ZP[zi]; int Bs[256],nb=0; for(int i=0;i<P*P;i++){ int b=FEL[f][i]; if(DET[b]) Bs[nb++]=mul(b,z); }
    edges_from(As,na,Bs,nb,1); settings++; if(M==0) continue; prep_edges();
    int best=0; for(int t=1;t<=M;t++){ if(search(t,1LL<<40)) best=t; else break; }
    if(f==0){ if(best>maxsame) maxsame=best; } else { if(best>maxdiff) maxdiff=best; } }
  printf("Lemma C exakt p=%d: Einstellungen %lld, max gleicher Koerper %d (Schranke p+1=%d), max verschiedene Koerper %d (Schranke 2(p+1)=%d)\n",P,settings,maxsame,P+1,maxdiff,2*(P+1));
}
static void mode_c1(int exact,int rez){
  int As[256],na=0; for(int i=0;i<P*P;i++) if(FEL[0][i]&&DET[FEL[0][i]]) As[na++]=FEL[0][i];
  int maxm=0,max3=0,maxA=0; long long settings=0; static long long hist[512]; USEDD=0;
  for(int f=0;f<NF;f++) for(int ci=0;ci<NANTI[f];ci++) for(int zi=0;zi<NZ;zi++){ int C=ANTI[f][ci],z=ZP[zi]; int Bs[256],nb=0;
    for(int i=0;i<P*P;i++){ int b=add(FEL[f][i],C); if(DET[b]) Bs[nb++]=rez?INV[mul(b,z)]:mul(b,z); }
    edges_from(As,na,Bs,nb,1); settings++; if(M==0){ hist[0]++; continue; } prep_edges();
    int m=matching(0,1); hist[m]++; if(m>maxm) maxm=m; if(NKEY[0]>maxA) maxA=NKEY[0];
    if(exact&&m>max3){ int best=0; for(int t=max3+1;t<=m;t++){ if(search(t,1LL<<40)) best=t; else break; } if(best>max3) max3=best; } }
  char xs[16]; snprintf(xs,sizeof xs,"%d",max3);
  printf("C1 %s p=%d: Einstellungen %lld, max Matching A/B %d, max exakte Auswahl (A,B,D verschieden) %s, max moegliche A-Werte %d, Schranke (p+1)^2/2=%d\n",rez?"reziprok-affin":"affin",P,settings,maxm,exact?xs:"nicht berechnet",maxA,(P+1)*(P+1)/2);
  printf("Histogramm Matching:"); for(int i=0;i<512;i++) if(hist[i]) printf(" %d:%lld",i,hist[i]); printf("\n");
}
static void mode_h1(int target,int var){
  /* K0 = Koerper 0, C0 = erstes Antielement; aktuelle A,B je Variante */
  int Aff[256],na=0; for(int i=0;i<P*P;i++){ int a=add(FEL[0][i],ANTI[0][0]); if(DET[a]) Aff[na++]=a; }
  int As[256]; for(int i=0;i<na;i++) As[i]=(var==1||var==3)?INV[Aff[i]]:Aff[i];
  long long settings=0,trees=0,nodes=0,caps=0,pos=0; int maxedges=0;
  USEDD=1;
  for(int f=0;f<NF;f++) for(int ci=0;ci<NANTI[f];ci++) for(int zi=0;zi<NZ;zi++){ int C=ANTI[f][ci],z=ZP[zi]; int Bs[256],nb=0;
    for(int i=0;i<P*P;i++){ int b=add(FEL[f][i],C); if(DET[b]){ int bb=mul(b,z); Bs[nb++]=(var==1||var==2)?INV[bb]:bb; } }
    edges_from(As,na,Bs,nb,1); settings++;
    if(M<target) continue;
    /* billige Vorstufe: verschiedene Werte, dann drei Matchings */
    { int seenA=0,seenB=0,seenD=0; static int sa[65536],sb[65536],sd[65536]; static int st=0; st++;
      for(int i=0;i<M;i++){ if(sa[EA[i]]!=st){sa[EA[i]]=st;seenA++;} if(sb[EB[i]]!=st){sb[EB[i]]=st;seenB++;} if(sd[ED[i]]!=st){sd[ED[i]]=st;seenD++;} }
      if(seenA<target||seenB<target||seenD<target) continue; }
    prep_edges();
    if(matching(0,1)<target||matching(0,2)<target||matching(1,2)<target) continue;
    trees++; if(M>maxedges) maxedges=M;
    int r=search(target,50000000LL); nodes+=NODES; if(CAP) caps++;
    if(r){ pos++; int v=verify_solution(target); if(!v||pos<=2) printf("TREFFER f=%d C=%d z=%d verifiziert=%d\n",f,C,z,v); }
  }
  const char*nm[4]={"affin/affin","reziprok/reziprok","affin/reziprok","reziprok/affin"};
  printf("H1/H1 %s p=%d Ziel %d: Einstellungen %lld, DD-Baeume %lld, Knoten %lld, max Kanten %d, CAP %lld, Treffer %lld\n",nm[var],P,target,settings,trees,nodes,maxedges,caps,pos);
}
static void mode_h2(int target,int all){
  /* A in Klasse(sA,dA), B in Klasse(sB,dB)*Z, Z ueber projektive Konjugationsklassen */
  static int cls[16][16][256]; static int ncls[16][16];
  for(int x=1;x<NN;x++) if(irred(TRC[x],DET[x])){ cls[TRC[x]][DET[x]][ncls[TRC[x]][DET[x]]++]=x; }
  int *seen=calloc(NN,sizeof(int)); int reps[64],nr=0;
  for(int i=0;i<NZ;i++){ int z=ZP[i]; if(seen[z]) continue; reps[nr++]=z; for(int u=1;u<NN;u++) if(DET[u]) seen[proj(mul(mul(INV[u],z),u))]=1; }
  free(seen);
  int sa[64],da[64],nt=0;
  if(all&1){ for(int s=0;s<P;s++) for(int d=1;d<P;d++) if(irred(s,d)){ sa[nt]=s; da[nt]=d; nt++; } }
  else { for(int d=1;d<P;d++) if(irred(0,d)){ sa[nt]=0; da[nt]=d; nt++; break; } for(int d=1;d<P;d++) if(irred(1,d)){ sa[nt]=1; da[nt]=d; nt++; } }
  long long settings=0,trees=0,nodes=0,caps=0,pos=0; int maxedges=0; USEDD=1;
  for(int t=0;t<nt;t++){ int *As=cls[sa[t]][da[t]]; int na=ncls[sa[t]][da[t]];
    for(int ri=0;ri<nr;ri++){ int z=reps[ri]; int dB=md(RHO*da[t]*finv(DET[z]));
      for(int sB=0;sB<P;sB++){ if(!irred(sB,dB)) continue; int Bs[256],nb=0; for(int i=0;i<ncls[sB][dB];i++) Bs[nb++]=mul(cls[sB][dB][i],z);
        edges_from(As,na,Bs,nb,1); settings++;
        if(M<target) continue; prep_edges();
        if(NKEY[0]<target||NKEY[1]<target||NKEY[2]<target) continue;
        if(matching(0,1)<target||matching(0,2)<target||matching(1,2)<target) continue;
        trees++; if(M>maxedges) maxedges=M;
        int a0,b0,c0,d0; dec(z,&a0,&b0,&c0,&d0); int r=0; long long nn=0; int nrep=0;
        if(!(all&2)&&!b0&&!c0&&a0==d0){
          /* Z skalar: Konjugation erhaelt beide Klassen; erste Kante hat A=As[0] (Klasse transitiv),
             B bis auf Konjugation mit dem Zentralisator F_p[As[0]]^* von As[0] */
          int a=As[0]; static int done[65536]; static int st=0; st++;
          for(int e=0;e<M&&!r;e++){ if(EA[e]!=a||done[EB[e]]==st) continue; nrep++;
            for(int u=1;u<NN;u++) if(DET[u]&&mul(u,a)==mul(a,u)) done[mul(mul(INV[u],EB[e]),u)]=st;
            r=search_forced(target,400000000LL,e); nn+=NODES; if(CAP) caps++; }
        } else { r=search(target,400000000LL); nn=NODES; if(CAP) caps++; }
        nodes+=nn;
        printf("  A(%d,%d) Z=%d B(%d,%d) Kanten %d erste-Kante-Vertreter %d Knoten %lld treffer %d\n",sa[t],da[t],z,sB,dB,M,nrep,nn,r); fflush(stdout);
        if(r){ pos++; printf("TREFFER verifiziert=%d\n",verify_solution(target)); } } } }
  printf("H2/H2 p=%d Ziel %d (%s%s): A-Typen %d, Z-Klassen %d, Einstellungen %lld, DD-Baeume %lld, Knoten %lld, max Kanten %d, CAP %lld, Treffer %lld\n",P,target,(all&1)?"alle Charakteristiken":"normiert",(all&2)?", ohne Erste-Kante-Reduktion":"",nt,nr,settings,trees,nodes,maxedges,caps,pos);
}
static unsigned long long rs=88172645463325252ULL; static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
static void mode_ctrl(int ntests,unsigned seed){
  /* zufaellige echte Kantenmengen (H2- und H1-Traeger), kleine Teilmengen: Suche gegen erschoepfende Aufzaehlung mit 6x6-Blockrang */
  rs^=seed*2654435761ULL; USEDD=1;
  static int cls[16][16][256]; static int ncls[16][16];
  for(int x=1;x<NN;x++) if(irred(TRC[x],DET[x])) cls[TRC[x]][DET[x]][ncls[TRC[x]][DET[x]]++]=x;
  int agree=0,posc=0,negc=0; long long rankchecks=0,symbad=0;
  for(int t=0;t<ntests;t++){
    int As[256],na=0,Bs[256],nb=0;
    if(t%2==0){ int s,d; do{ s=rnd()%P; d=1+rnd()%(P-1);}while(!irred(s,d)); for(int i=0;i<ncls[s][d];i++) As[na++]=cls[s][d][i];
      int z; do{ z=rnd()%NN; }while(!DET[z]); int dB=md(RHO*d*finv(DET[z])); int sB; do{ sB=rnd()%P; }while(!irred(sB,dB)); for(int i=0;i<ncls[sB][dB];i++) Bs[nb++]=mul(cls[sB][dB][i],z); }
    else { for(int i=0;i<P*P;i++){ int a=add(FEL[0][i],ANTI[0][0]); if(DET[a]) As[na++]=a; } int f=rnd()%NF,C=ANTI[f][rnd()%NANTI[f]],z; do{ z=rnd()%NN; }while(!DET[z]);
      for(int i=0;i<P*P;i++){ int b=add(FEL[f][i],C); if(DET[b]) Bs[nb++]=mul(b,z); } }
    edges_from(As,na,Bs,nb,1); if(M<4){ t--; continue; }
    /* zufaellige Teilmenge von hoechstens 14 Kanten */
    int keep=M<14?M:14; for(int i=0;i<keep;i++){ int j=i+rnd()%(M-i); int x; x=EA[i];EA[i]=EA[j];EA[j]=x; x=EB[i];EB[i]=EB[j];EB[j]=x; x=ED[i];ED[i]=ED[j];ED[j]=x; } M=keep; prep_edges();
    /* erschoepfend: groesste Menge mit verschiedenen A,B,D und allen Dreiern blockrangvoll */
    int best=0; for(unsigned s=1;s<(1u<<M);s++){ int n=__builtin_popcount(s); if(n<=best) continue; int id[32],k=0; for(int i=0;i<M;i++) if(s>>i&1) id[k++]=i; int ok=1;
      for(int x=0;x<k&&ok;x++) for(int y=x+1;y<k&&ok;y++){ if(EA[id[x]]==EA[id[y]]||EB[id[x]]==EB[id[y]]||ED[id[x]]==ED[id[y]]) ok=0;
        for(int z=y+1;z<k&&ok;z++){ rankchecks++; if(!blockrank_ok(id[x],id[y],id[z])) ok=0; } }
      if(ok) best=n; }
    int sbest=0; for(int tt=1;tt<=M;tt++){ if(search(tt,1LL<<40)){ sbest=tt; if(!verify_solution(tt)){ printf("Loesung nicht verifiziert\n"); exit(4);} } else break; }
    if(sbest==best) agree++; else printf("ABWEICHUNG Test %d: erschoepfend %d, Suche %d\n",t,best,sbest);
    if(best>=6) posc++; else negc++;
    /* Symmetrie der F-Formel gegen Blockrang auf allen Dreiern dieser Teilmenge */
    for(int i=0;i<M;i++) for(int j=0;j<M;j++) if(i!=j&&bget(&DIST[i],j)) for(int k=0;k<M;k++) if(k!=i&&k!=j&&bget(&DIST[i],k)&&bget(&DIST[j],k)){ int a=bget(tri(i,j),k); if(a!=blockrank_ok(i,j,k)) symbad++; }
  }
  printf("Kontrolle p=%d: %d Tests, Uebereinstimmung %d, max>=6: %d, max<6: %d, Blockrangpruefungen %lld, F-Formel gegen Blockrang abweichend %lld\n",P,ntests,agree,posc,negc,rankchecks,symbad);
}

static void mode_invar(int ntests){
  /* Invarianz der Kantenbedingung und von DD unter (A,B,D)->(UAV,UBV,V^-1DV), (gA,gB,D), Konjugation */
  static int cls[16][16][256]; static int ncls[16][16]; USEDD=1;
  for(int x=1;x<NN;x++) if(irred(TRC[x],DET[x])) cls[TRC[x]][DET[x]][ncls[TRC[x]][DET[x]]++]=x;
  long long trip=0,bad=0,edgebad=0;
  for(int t=0;t<ntests;t++){
    int s,d; do{ s=rnd()%P; d=1+rnd()%(P-1);}while(!irred(s,d)); int z; do{ z=rnd()%NN; }while(!DET[z]);
    int dB=md(RHO*d*finv(DET[z])); int sB; do{ sB=rnd()%P; }while(!irred(sB,dB));
    int As[256],na=0,Bs[256],nb=0; for(int i=0;i<ncls[s][d];i++) As[na++]=cls[s][d][i]; for(int i=0;i<ncls[sB][dB];i++) Bs[nb++]=mul(cls[sB][dB][i],z);
    edges_from(As,na,Bs,nb,1); if(M<3){ t--; continue; } prep_edges();
    int U,V,g; do{ U=rnd()%NN; }while(!DET[U]); do{ V=rnd()%NN; }while(!DET[V]); g=1+rnd()%(P-1);
    for(int r=0;r<200;r++){ int i=rnd()%M,j=rnd()%M,k=rnd()%M; if(!bget(&DIST[i],j)||!bget(&DIST[i],k)||!bget(&DIST[j],k)) continue; trip++;
      int ok0=bget(tri(i,j),k);
      int Ai[3]={EA[i],EA[j],EA[k]},Bi[3]={EB[i],EB[j],EB[k]};
      for(int mode=0;mode<3;mode++){ int A2[3],B2[3],D2[3];
        for(int x=0;x<3;x++){ if(mode==0){ A2[x]=mul(mul(U,Ai[x]),V); B2[x]=mul(mul(U,Bi[x]),V); } else if(mode==1){ A2[x]=scal(Ai[x],g); B2[x]=scal(Bi[x],g); } else { A2[x]=mul(mul(INV[U],Ai[x]),U); B2[x]=mul(mul(INV[U],Bi[x]),U); }
          D2[x]=mul(INV[A2[x]],B2[x]); if(TRC[D2[x]]!=0||DET[D2[x]]!=RHO) edgebad++; }
        /* DD direkt mit Eliminationsformel aus der Dreierbedingung */
        int v=sub(D2[1],D2[0]); int f=mul(sub(B2[1],B2[0]),INV[v]); int ok1=DET[sub(sub(B2[2],B2[0]),mul(f,sub(D2[2],D2[0])))]!=0;
        if(ok1!=ok0) bad++; } } }
  printf("Invarianz p=%d: Dreier %lld (je 3 Transformationen), Kantenbedingung verletzt %lld, DD-Status geaendert %lld\n",P,trip,edgebad,bad);
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"Aufruf siehe Kopf\n"); return 1; }
  init(atoi(argv[2])); fields(); projz();
  if(!strcmp(argv[1],"info")) mode_info();
  else if(!strcmp(argv[1],"lemmaC")) mode_lemmaC();
  else if(!strcmp(argv[1],"c1")) mode_c1(argc>3?atoi(argv[3]):1,argc>4?atoi(argv[4]):0);
  else if(!strcmp(argv[1],"h1")) mode_h1(atoi(argv[3]),atoi(argv[4]));
  else if(!strcmp(argv[1],"h2")) mode_h2(atoi(argv[3]),atoi(argv[4]));
  else if(!strcmp(argv[1],"invar")) mode_invar(atoi(argv[3]));
  else if(!strcmp(argv[1],"ctrl")) mode_ctrl(atoi(argv[3]),(unsigned)atoi(argv[4]));
  return 0;
}
