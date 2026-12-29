/* Gegenlese Opus zu STAERKE5_HALL_S9_DOT.md: eigene Nachrechnung mit eigener F81-Arithmetik (f81.h).
   Modi: field | enum | final | dh7 <datei> | sample <schritt>
   Konvention fuer Kosetten wie im Bericht (§3, §5): Richtung t in F9 u {inf}, l_t(w) = Im w - t Re w,
   l_inf(w) = Re w, bezogen auf w = Re + Theta Im; Kosette {(x,y): (l_t(x), l_t(y)) = (a1,a2)}.
   Dots Kodierungen (F9: a+3b mit i^2=2; F81: u+9v mit theta^2=1+i) werden explizit eingebettet. */
#include "f81.h"
#include <omp.h>
#define NP 6561
static int ISS[81], SL[9], SIDX[81];      /* Teilkoerper S=F9: Mitglieder, Liste, Index */
static int PHI9[9], PHI81[81], TH, II;    /* Einbettung von Dots F9/F81 */
static int RE[81], IM[81];
static int U[10];                         /* Richtung t -> Element von S (t<9) */
static int ell(int t,int w){return t==9?RE[w]:fsub(IM[w],fmul(U[t],RE[w]));}
static int SOL[10][9];                    /* ein w mit ell(t,w)=SL[c] */
static void setup(void){
  f81_init();
  int n=0;for(int w=0;w<81;w++){ISS[w]=(fpow(w,9)==w);if(ISS[w]){SIDX[w]=n;SL[n++]=w;}}
  if(n!=9){fprintf(stderr,"S\n");exit(1);}
  int m1=FN[1];II=-1;for(int i=0;i<9;i++)if(fmul(SL[i],SL[i])==m1){II=SL[i];break;}
  for(int a=0;a<9;a++){int r=0;for(int k=0;k<a%3;k++)r=fadd(r,1);int b=0;for(int k=0;k<a/3;k++)b=fadd(b,II);PHI9[a]=fadd(r,b);}
  int tgt=fadd(1,II);TH=-1;for(int w=0;w<81;w++)if(fmul(w,w)==tgt){TH=w;break;}
  if(TH<0||ISS[TH]){fprintf(stderr,"theta\n");exit(1);}
  for(int d=0;d<81;d++)PHI81[d]=fadd(PHI9[d%9],fmul(TH,PHI9[d/9]));
  for(int r=0;r<9;r++)for(int m=0;m<9;m++){int w=fadd(SL[r],fmul(TH,SL[m]));RE[w]=SL[r];IM[w]=SL[m];}
  for(int t=0;t<9;t++)U[t]=PHI9[t];
  U[9]=-1;
  for(int t=0;t<10;t++)for(int c=0;c<9;c++){SOL[t][c]=-1;for(int w=0;w<81;w++)if(ell(t,w)==SL[c]){SOL[t][c]=w;break;}}
}
/* Kosette als Punktliste (p = x*81+y) */
static void coset(int t,int a1,int a2,int*out){int k=0;for(int x=0;x<81;x++)if(ell(t,x)==a1)for(int y=0;y<81;y++)if(ell(t,y)==a2)out[k++]=x*81+y;if(k!=81){fprintf(stderr,"coset\n");exit(1);}}
/* Punkte auf genau einer der b Kosetten; Rueckgabe Anzahl, -1 falls Dreierpunkt */
static int uniq(int b,const int*t,const int*a1,const int*a2,int*pts){
  unsigned char cnt[NP];memset(cnt,0,NP);int c[81]; /* lokal: wird in OpenMP-Schleifen aufgerufen */
  for(int i=0;i<b;i++){coset(t[i],a1[i],a2[i],c);for(int k=0;k<81;k++)cnt[c[k]]++;}
  int n=0;for(int p=0;p<NP;p++){if(cnt[p]>2)return -1;if(cnt[p]==1)pts[n++]=p;}return n;}
/* Auswertungsmatrix auf Q_D und Rang */
static int ncols(int D){return (D+1)*D/2+(D-19);}
static void evalmat(int n,const int*pts,int D,unsigned char*M){
  int C=ncols(D);
  for(int r=0;r<n;r++){int x=pts[r]/81,y=pts[r]%81;int px[64],py[64];px[0]=py[0]=1;
    for(int i=1;i<=D;i++){px[i]=fmul(px[i-1],x);py[i]=fmul(py[i-1],y);}
    int B=fsub(fmul(px[9],y),fmul(x,py[9]));B=fmul(B,B);
    int c=0;unsigned char*row=M+(size_t)r*C;
    for(int i=0;i<D;i++)for(int j=0;i+j<D;j++)row[c++]=fmul(px[i],py[j]);
    for(int i=0;i<=D-20;i++)row[c++]=fmul(B,fmul(px[i],py[D-20-i]));
    if(c!=C){fprintf(stderr,"cols\n");exit(1);}}
}
static int rank(int n,int C,unsigned char*M){
  int r=0;
  for(int c=0;c<C&&r<n;c++){
    int p=-1;for(int i=r;i<n;i++)if(M[(size_t)i*C+c]){p=i;break;}
    if(p<0)continue;
    if(p!=r)for(int j=0;j<C;j++){unsigned char t=M[(size_t)p*C+j];M[(size_t)p*C+j]=M[(size_t)r*C+j];M[(size_t)r*C+j]=t;}
    unsigned char*P=M+(size_t)r*C;int iv=FI[P[c]];
    for(int i=r+1;i<n;i++){unsigned char*R=M+(size_t)i*C;if(!R[c])continue;
      const int*mf=FM[FN[fmul(R[c],iv)]];
      for(int j=c;j<C;j++)if(P[j])R[j]=FA[R[j]][mf[P[j]]];}
    r++;}
  return r;}
static int rankpts(int n,const int*pts,int D){int C=ncols(D);unsigned char*M=malloc((size_t)n*C);evalmat(n,pts,D,M);int r=rank(n,C,M);free(M);return r;}

/* ---------- Kegelschnittfilter (CB): ebener Sechserblock auf Kegelschnitt durch E ---------- */
static int det2(int a,int b,int c,int d){return fsub(fmul(a,d),fmul(b,c));}
static int srank(int nr,int nc,int*A){ /* Rang ueber S (Elemente aus S, Arithmetik in F81) */
  int r=0;for(int c=0;c<nc&&r<nr;c++){int p=-1;for(int i=r;i<nr;i++)if(A[i*nc+c]){p=i;break;}if(p<0)continue;
    for(int j=0;j<nc;j++){int t=A[p*nc+j];A[p*nc+j]=A[r*nc+j];A[r*nc+j]=t;}
    int iv=FI[A[r*nc+c]];for(int i=r+1;i<nr;i++){int f=fmul(A[i*nc+c],iv);if(!f)continue;for(int j=c;j<nc;j++)A[i*nc+j]=fsub(A[i*nc+j],fmul(f,A[r*nc+j]));}r++;}
  return r;}
static int point_of(int t1,int a1,int b1,int t2,int a2,int b2){int c1[81],c2[81];coset(t1,a1,b1,c1);coset(t2,a2,b2,c2);
  for(int i=0;i<81;i++)for(int j=0;j<81;j++)if(c1[i]==c2[j])return c1[i];
  return -1;}
static int lvec(int t,int k){ /* Koeffizienten von l_t bzgl. (Re,Im) */ if(t==9)return k==0?1:0;return k==0?FN[U[t]]:1;}
static int conic6(const int*t,const int*a1,const int*a2){
  int p=point_of(t[0],a1[0],a2[0],t[1],a1[1],a2[1]);int x=p/81,y=p%81;
  int o1[6],o2[6];for(int i=0;i<6;i++){o1[i]=fsub(a1[i],ell(t[i],x));o2[i]=fsub(a2[i],ell(t[i],y));}
  int v1=-1,v2=-1;for(int i=2;i<6;i++){if(o1[i]||o2[i]){if(v1<0){v1=o1[i];v2=o2[i];}else if(det2(v1,v2,o1[i],o2[i]))return 0;}}
  if(v1<0)return 0;
  int A[6*5];for(int i=0;i<6;i++){int f;if(v1)f=fmul(o1[i],FI[v1]);else f=fmul(o2[i],FI[v2]);
    int l1=lvec(t[i],0),l2=lvec(t[i],1);
    A[i*5+0]=fmul(l1,l1);A[i*5+1]=fmul(l1,l2);A[i*5+2]=fmul(l2,l2);A[i*5+3]=fmul(f,l1);A[i*5+4]=fmul(f,l2);}
  return srank(6,5,A)<5;}
static int cb_filter(int b,const int*t,const int*a1,const int*a2){
  int idx[6];for(idx[0]=0;idx[0]<b;idx[0]++)for(idx[1]=idx[0]+1;idx[1]<b;idx[1]++)for(idx[2]=idx[1]+1;idx[2]<b;idx[2]++)
  for(idx[3]=idx[2]+1;idx[3]<b;idx[3]++)for(idx[4]=idx[3]+1;idx[4]<b;idx[4]++)for(idx[5]=idx[4]+1;idx[5]<b;idx[5]++){
    int tt[6],x1[6],x2[6];for(int k=0;k<6;k++){tt[k]=t[idx[k]];x1[k]=a1[idx[k]];x2[k]=a2[idx[k]];}
    if(conic6(tt,x1,x2))return 1;}
  return 0;}

/* ---------- Siebenerkappe aus Dots Normalform (Zeilen r1, r2 fuer Richtungen 2..6) ---------- */
static void dotcap(const char*r1,const char*r2,int*t,int*a1,int*a2){
  for(int i=0;i<7;i++)t[i]=i;
  a1[0]=a2[0]=a1[1]=a2[1]=0;
  for(int j=0;j<5;j++){a1[j+2]=PHI9[r1[j]-'0'];a2[j+2]=PHI9[r2[j]-'0'];}}

static void mode_field(void){
  printf("FIELD f = X^4 + %d X^3 + %d X^2 + %d X + %d (primitiv)\n",fpoly[3],fpoly[2],fpoly[1],fpoly[0]);
  /* Einbettung ist Ringhomomorphismus: pruefe alle Paare gegen Dots Multiplikationsregel */
  int bad=0;
  for(int a=0;a<81;a++)for(int b=0;b<81;b++){
    int A=a%9,B=a/9,C=b%9,D=b/9; /* Dot: (A+thB)(C+thD) = AC+(1+i)BD + th(AD+BC) in Dots F9 */
    int lhs=fmul(PHI81[a],PHI81[b]);
    int re=fadd(fmul(PHI9[A],PHI9[C]),fmul(fadd(1,II),fmul(PHI9[B],PHI9[D])));
    int im=fadd(fmul(PHI9[A],PHI9[D]),fmul(PHI9[B],PHI9[C]));
    if(lhs!=fadd(re,fmul(TH,im)))bad++;
    if(PHI81[fadd(0,0)]!=0)bad++;}
  int inj[81]={0};for(int d=0;d<81;d++)inj[PHI81[d]]++;for(int w=0;w<81;w++)if(inj[w]!=1)bad++;
  printf("FIELD Einbettung bijektiv und multiplikativ vertraeglich: %s; theta^9 = -theta: %s\n",bad?"NEIN":"ja",fpow(TH,9)==FN[TH]?"ja":"nein");
}

/* ---------- Zaehlung der Siebenerkappen auf Richtungen 0..6 ---------- */
static int INTER[7][7][81][81];          /* Schnittpunkt der Kosetten (t1,o1),(t2,o2) */
static int OFF[10][NP];                  /* Offsetindex des Punktes p in Richtung t */
static int oidx(int a1,int a2){return SIDX[a1]*9+SIDX[a2];}
static void init_inter(void){
  for(int t=0;t<10;t++)for(int p=0;p<NP;p++)OFF[t][p]=oidx(ell(t,p/81),ell(t,p%81));
  for(int t1=0;t1<7;t1++)for(int t2=t1+1;t2<7;t2++){for(int i=0;i<81;i++)for(int j=0;j<81;j++)INTER[t1][t2][i][j]=-1;
    for(int p=0;p<NP;p++){int*e=&INTER[t1][t2][OFF[t1][p]][OFF[t2][p]];if(*e>=0){fprintf(stderr,"inter\n");exit(1);}*e=p;}}
}
static int orank(int n,const int*o){ /* Rang der Offsetspalten */
  int v=-1;for(int i=0;i<n;i++){if(o[i]==0)continue;if(v<0){v=o[i];continue;}
    if(det2(SL[v/9],SL[v%9],SL[o[i]/9],SL[o[i]%9]))return 2;}return v<0?0:1;}
static long long RAW[3];
static void raw_dfs(int d,int*o){ /* o[0..6] Offsetindizes, Anker o0=o1=0 */
  if(d==7){RAW[orank(5,o+2)]++;return;}
  unsigned char forb[81]={0};
  for(int i=0;i<d;i++)for(int j=i+1;j<d;j++){int p=INTER[i][j][o[i]][o[j]];forb[OFF[d][p]]=1;}
  if(d==6&&orank(4,o+2)==2){int c=0;for(int v=0;v<81;v++)c+=!forb[v];RAW[2]+=c;return;}
  for(int v=0;v<81;v++)if(!forb[v]){o[d]=v;raw_dfs(d+1,o);}
}
/* Spaltennormalform unter GL2(S): erste Nichtnullspalte -> e1, erste unabhaengige -> e2 */
static void normal5(int*o){
  int i0=-1,j0=-1;for(int k=0;k<5;k++)if(o[k]){i0=k;break;}
  for(int k=i0+1;k<5;k++)if(det2(SL[o[i0]/9],SL[o[i0]%9],SL[o[k]/9],SL[o[k]%9])){j0=k;break;}
  int c1=SL[o[i0]/9],c2=SL[o[i0]%9],d1,d2;
  if(j0>=0){d1=SL[o[j0]/9];d2=SL[o[j0]%9];}else{ if(c1){d1=0;d2=1;}else{d1=1;d2=0;} }
  int dt=det2(c1,d1,c2,d2),id=FI[dt]; /* M=[c d], M^-1 = 1/dt [d2 -d1; -c2 c1] */
  for(int k=0;k<5;k++){int x=SL[o[k]/9],y=SL[o[k]%9];
    int nx=fmul(id,fsub(fmul(d2,x),fmul(d1,y))),ny=fmul(id,fsub(fmul(c1,y),fmul(c2,x)));o[k]=oidx(nx,ny);}
}
typedef struct{unsigned char o[5];unsigned char rk;}Cls;
static Cls*CL;static long long NCL;
static void cls_dfs(int d,int*o,int st){ /* st: 0 noch alles null, 1 erste Spalte e1 gesetzt, 2 e2 gesetzt */
  if(d==7){Cls c;for(int k=0;k<5;k++)c.o[k]=o[k+2];c.rk=st;CL[NCL++]=c;return;}
  unsigned char forb[81]={0};
  for(int i=0;i<d;i++)for(int j=i+1;j<d;j++){int p=INTER[i][j][o[i]][o[j]];forb[OFF[d][p]]=1;}
  int e1=oidx(1,0),e2=oidx(0,1);
  if(st==0){if(!forb[e1]){o[d]=e1;cls_dfs(d+1,o,1);} if(!forb[0]){o[d]=0;cls_dfs(d+1,o,0);} return;}
  if(st==1){for(int l=0;l<9;l++){int v=oidx(SL[l],0);if(!forb[v]){o[d]=v;cls_dfs(d+1,o,1);}} if(!forb[e2]){o[d]=e2;cls_dfs(d+1,o,2);} return;}
  for(int v=0;v<81;v++)if(!forb[v]){o[d]=v;cls_dfs(d+1,o,2);}
}
/* Diedergruppe: z -> g z bzw. g z^9 auf beiden Koordinaten */
static int sig_apply(int g,int cj,int w){return fmul(g,cj?fpow(w,9):w);}
static int sig_dir(int g,int cj,int t){ int w=-1;for(int z=1;z<81;z++)if(ell(t,z)==0){w=z;break;}
  int v=sig_apply(g,cj,w);for(int u=0;u<10;u++)if(ell(u,v)==0)return u;return -1;}
static int cmp5(const void*a,const void*b){return memcmp(((const Cls*)a)->o,((const Cls*)b)->o,5);}
static void act(int g,int cj,const int*o7,int*res){ /* Bild der Kappe (Richtungen 0..6) normiert */
  int b1[10],b2[10];
  for(int t=0;t<7;t++){int a1=SL[o7[t]/9],a2=SL[o7[t]%9];int x0=SOL[t][SIDX[a1]],y0=SOL[t][SIDX[a2]];
    int u=sig_dir(g,cj,t);int X=sig_apply(g,cj,x0),Y=sig_apply(g,cj,y0);b1[u]=ell(u,X);b2[u]=ell(u,Y);}
  int p=INTER[0][1][oidx(b1[0],b2[0])][oidx(b1[1],b2[1])];int x=p/81,y=p%81;
  int o[7];for(int t=0;t<7;t++)o[t]=oidx(fsub(b1[t],ell(t,x)),fsub(b2[t],ell(t,y)));
  if(o[0]||o[1]){fprintf(stderr,"anchor\n");exit(1);}
  normal5(o+2);for(int k=0;k<5;k++)res[k]=o[k+2];
}
static int SG=-1,SCJ=-1;
static void find_stab(int verbose){
  int seen[20][10],ns=0;
  for(int g=1;g<81;g++)for(int cj=0;cj<2;cj++){int pm[10];for(int t=0;t<10;t++)pm[t]=sig_dir(g,cj,t);
    int dup=0;for(int k=0;k<ns;k++)if(!memcmp(seen[k],pm,sizeof pm))dup=1;if(dup)continue;memcpy(seen[ns++],pm,sizeof pm);
    int in=1;for(int t=0;t<7;t++)if(pm[t]>6)in=0;
    if(in){int id=1;for(int t=0;t<10;t++)if(pm[t]!=t)id=0;
      if(verbose){printf("STAB Element %s: Richtungen 0..9 -> ",id?"Identitaet":"nichttrivial");for(int t=0;t<10;t++)printf("%d%s",pm[t],t<9?",":"\n");}
      if(!id){SG=g;SCJ=cj;}}}
  if(verbose)printf("GRUPPE verschiedene Richtungspermutationen: %d\n",ns);
}
static void mode_enum(void){
  init_inter();find_stab(1);
  int o[7]={0};RAW[0]=RAW[1]=RAW[2]=0;raw_dfs(2,o);
  printf("ROH Kappen (Anker 0 bei Richtung 0,1; alle 81^5 Offsets): Rang1 %lld, Rang2 %lld\n",RAW[1],RAW[2]);
  printf("ROH /80 = %lld Rest %lld; /5760 = %lld Rest %lld\n",RAW[1]/80,RAW[1]%80,RAW[2]/5760,RAW[2]%5760);
  CL=malloc(sizeof(Cls)*600000);NCL=0;o[0]=o[1]=0;cls_dfs(2,o,0);
  long long n1=0,n2=0;for(long long i=0;i<NCL;i++){if(CL[i].rk==1)n1++;else n2++;}
  printf("KLASSEN Spaltennormalform: Rang1 %lld, Rang2 %lld, zusammen %lld\n",n1,n2,NCL);
  qsort(CL,NCL,sizeof(Cls),cmp5);
  long long fix[3]={0},orb[3]={0};
  for(long long i=0;i<NCL;i++){int o7[7]={0,0};for(int k=0;k<5;k++)o7[k+2]=CL[i].o[k];int r[5];act(SG,SCJ,o7,r);
    Cls key;for(int k=0;k<5;k++)key.o[k]=r[k];
    Cls*f=bsearch(&key,CL,NCL,sizeof(Cls),cmp5);if(!f){fprintf(stderr,"Bild keine Kappe\n");exit(1);}
    if(f==&CL[i])fix[CL[i].rk]++;
    if(memcmp(key.o,CL[i].o,5)>=0)orb[CL[i].rk]++;   /* Vertreter = kleineres Element */
  }
  for(int r=1;r<=2;r++)printf("BAHNEN Rang%d: Fixklassen %lld, Burnside (N+Fix)/2 = %lld, gezaehlte Vertreter %lld\n",r,fix[r],((r==1?n1:n2)+fix[r])/2,orb[r]);
  printf("BAHNEN zusammen %lld\n",orb[1]+orb[2]);
}
static void mode_final(void){
  int t[10],a1[10],a2[10];dotcap("10615","01462",t,a1,a2);
  t[7]=7;a1[7]=PHI9[6];a2[7]=PHI9[3];t[8]=8;a1[8]=PHI9[6];a2[8]=PHI9[8];
  static int pts[NP];
  for(int b=7;b<=9;b++){int n=uniq(b,t,a1,a2,pts);printf("FINAL b=%d Kappe %s, Punkte auf genau einer Kosette %d\n",b,n<0?"NEIN":"ja",n);
    if(n<0)continue;
    for(int D=31;D<=32;D++){int r=rankpts(n,pts,D);printf("FINAL b=%d D=%d Spalten %d Rang %d\n",b,D,ncols(D),r);}}
  printf("FINAL Kegelschnitt-Sechserblock im Neuner: %d\n",cb_filter(9,t,a1,a2));
  /* gegen alle Zehner-Offsets in Richtung inf: nur zur Kenntnis, wie viele Kappen-Ergaenzungen es gibt */
  int c=0;for(int x=0;x<9;x++)for(int y=0;y<9;y++){t[9]=9;a1[9]=SL[x];a2[9]=SL[y];int tt[10],b1[10],b2[10];memcpy(tt,t,9*sizeof(int));memcpy(b1,a1,9*sizeof(int));memcpy(b2,a2,9*sizeof(int));tt[9]=t[9];b1[9]=a1[9];b2[9]=a2[9];
    if(uniq(10,tt,b1,b2,pts)>=0)c++;}
  printf("FINAL kappenvertraegliche Zehner-Offsets in Richtung inf: %d\n",c);
}
/* dh: Liste DH7-Zeilen; Rang D=31, CB, Ergaenzungen in 7,8,inf mit vollem Achterrang */
static void mode_dh7(const char*fn,int doext){
  FILE*f=fopen(fn,"r");char line[512];int nlist=0;static char R1[64][6],R2[64][6];int ID[64],DR[64];
  while(fgets(line,sizeof line,f)){char a[16],b[16];int id,dr;if(sscanf(line,"DH7 %d %5s %5s rank=%d",&id,a,b,&dr)==4){ID[nlist]=id;DR[nlist]=dr;memcpy(R1[nlist],a,6);memcpy(R2[nlist],b,6);nlist++;}}
  fclose(f);
  int surv=0,cbn=0;long long ext=0,low=0,planar=0;
  for(int k=0;k<nlist;k++){
    int t[8],a1[8],a2[8];dotcap(R1[k],R2[k],t,a1,a2);static int pts[NP];
    int n=uniq(7,t,a1,a2,pts);int r=rankpts(n,pts,31);int cb=cb_filter(7,t,a1,a2);cbn+=cb;
    int rk1=(R2[k][0]=='0'&&!strcmp(R2[k],"00000"));
    printf("DH7 %d %s %s Rang %d (Dot %d) %s CB=%d\n",ID[k],R1[k],R2[k],r,DR[k],r<482?"<482":">=482",cb);
    if(cb||!doext)continue;
    surv++;
    int cnt[3]={0},lo[3]={0},pl[3]={0};
    for(int di=0;di<3;di++){int d=7+di;
      int cand[81][2],nc=0;
      if(rk1){cand[nc][0]=0;cand[nc][1]=1;nc++;for(int l=1;l<9;l++){cand[nc][0]=l;cand[nc][1]=0;nc++;}}
      else for(int x=0;x<9;x++)for(int y=0;y<9;y++){cand[nc][0]=x;cand[nc][1]=y;nc++;}
      int res[81];
      #pragma omp parallel for schedule(dynamic)
      for(int c=0;c<nc;c++){int tt[8],b1[8],b2[8];memcpy(tt,t,7*sizeof(int));memcpy(b1,a1,7*sizeof(int));memcpy(b2,a2,7*sizeof(int));
        tt[7]=d;b1[7]=SL[cand[c][0]];b2[7]=SL[cand[c][1]];int*pp=malloc(NP*sizeof(int));int nn=uniq(8,tt,b1,b2,pp);
        if(nn<0)res[c]=-1;else if(rk1&&cand[c][1]==0)res[c]=-2;else res[c]=rankpts(nn,pp,31);free(pp);}
      for(int c=0;c<nc;c++){if(res[c]==-1)continue;if(res[c]==-2){pl[di]++;continue;}cnt[di]++;if(res[c]<478)lo[di]++;}
    }
    printf("  Ergaenzung (Richtung 7/8/inf): Kappen %d/%d/%d, davon Rang<478: %d/%d/%d; ebene Achter (Rang 1, nach §8): %d/%d/%d\n",cnt[0],cnt[1],cnt[2],lo[0],lo[1],lo[2],pl[0],pl[1],pl[2]);
    ext+=cnt[0]+cnt[1]+cnt[2];low+=lo[0]+lo[1]+lo[2];planar+=pl[0]+pl[1]+pl[2];fflush(stdout);
  }
  printf("DH7 SUMME Liste %d, CB %d, uebrig %d%s\n",nlist,cbn,nlist-cbn,doext?"":" (ohne Ergaenzung)");
  if(doext)printf("DH8 SUMME geprueft %lld Achter (nichteben), Rang<478: %lld; ebene Achter %lld\n",ext,low,planar);
}
/* Stichprobe: jeder k-te Bahnvertreter (eigene Normalform), Rang D=31 */
static void mode_sample(int step){
  init_inter();find_stab(0);
  CL=malloc(sizeof(Cls)*600000);NCL=0;int o[7]={0};cls_dfs(2,o,0);qsort(CL,NCL,sizeof(Cls),cmp5);
  static long long idx[200000];long long nr=0;
  for(long long i=0;i<NCL;i++){int o7[7]={0,0};for(int k=0;k<5;k++)o7[k+2]=CL[i].o[k];int r[5];act(SG,SCJ,o7,r);
    Cls key;for(int k=0;k<5;k++)key.o[k]=r[k];if(memcmp(key.o,CL[i].o,5)>=0)idx[nr++]=i;}
  int ns=0;for(long long i=0;i<nr;i+=step)ns++;
  int*rk=malloc(ns*sizeof(int));
  #pragma omp parallel for schedule(dynamic)
  for(int s=0;s<ns;s++){Cls c=CL[idx[(long long)s*step]];int t[7],a1[7],a2[7];for(int k=0;k<7;k++){t[k]=k;int v=k<2?0:c.o[k-2];a1[k]=SL[v/9];a2[k]=SL[v%9];}
    int*pp=malloc(NP*sizeof(int));int n=uniq(7,t,a1,a2,pp);rk[s]=rankpts(n,pp,31);free(pp);}
  int hist[600]={0};for(int s=0;s<ns;s++)hist[rk[s]]++;
  printf("STICHPROBE jeder %d. von %lld Vertretern: %d Kappen; Rangverteilung D=31:",step,nr,ns);
  for(int r=0;r<600;r++)if(hist[r])printf(" %d:%d",r,hist[r]);printf("\n");
}

/* kanonischer Schluessel einer Siebenerkappe: eigene Spaltennormalform, kleineres Element der Stabilisatorbahn */
static void canon_key(const int*a1,const int*a2,int*key){ /* Anker muessen 0 sein */
  int o[7];for(int k=0;k<7;k++)o[k]=oidx(a1[k],a2[k]);normal5(o+2);int r[5];act(SG,SCJ,o,r);
  int lt=0;for(int k=0;k<5;k++){if(r[k]!=o[k+2]){lt=r[k]<o[k+2];break;}}
  for(int k=0;k<5;k++)key[k]=lt?r[k]:o[k+2];}
static void print_key(const int*key){for(int k=0;k<5;k++)printf("%s%02d",k?"-":"",key[k]);}
/* Ergaenzung eines dh-Siebeners in Richtung 7, 8, inf mit vollem Achterrang D=31 (Schwelle 478) */
static void dh_ext(const int*t,const int*a1,const int*a2,int rk1,int*cnt,int*lo,int*pl){
  for(int di=0;di<3;di++){int d=7+di;cnt[di]=lo[di]=pl[di]=0;
    int cand[81][2],nc=0;
    if(rk1){cand[nc][0]=0;cand[nc][1]=1;nc++;for(int l=1;l<9;l++){cand[nc][0]=l;cand[nc][1]=0;nc++;}}
    else for(int x=0;x<9;x++)for(int y=0;y<9;y++){cand[nc][0]=x;cand[nc][1]=y;nc++;}
    int res[81];
    #pragma omp parallel for schedule(dynamic)
    for(int c=0;c<nc;c++){int tt[8],b1[8],b2[8];memcpy(tt,t,7*sizeof(int));memcpy(b1,a1,7*sizeof(int));memcpy(b2,a2,7*sizeof(int));
      tt[7]=d;b1[7]=SL[cand[c][0]];b2[7]=SL[cand[c][1]];int*pp=malloc(NP*sizeof(int));int nn=uniq(8,tt,b1,b2,pp);
      if(nn<0)res[c]=-1;else if(rk1&&cand[c][1]==0)res[c]=-2;else res[c]=rankpts(nn,pp,31);free(pp);}
    for(int c=0;c<nc;c++){if(res[c]==-1)continue;if(res[c]==-2){pl[di]++;continue;}cnt[di]++;if(res[c]<478)lo[di]++;}
  }}
static void mode_dhfull(void){
  init_inter();find_stab(0);
  CL=malloc(sizeof(Cls)*600000);NCL=0;int o[7]={0};cls_dfs(2,o,0);qsort(CL,NCL,sizeof(Cls),cmp5);
  static long long idx[200000];long long nr=0;
  for(long long i=0;i<NCL;i++){int o7[7]={0,0};for(int k=0;k<5;k++)o7[k+2]=CL[i].o[k];int r[5];act(SG,SCJ,o7,r);
    Cls key;for(int k=0;k<5;k++)key.o[k]=r[k];if(memcmp(key.o,CL[i].o,5)>=0)idx[nr++]=i;}
  int*rk=malloc(nr*sizeof(int));long long done=0;
  #pragma omp parallel for schedule(dynamic,64)
  for(long long s=0;s<nr;s++){Cls c=CL[idx[s]];int t[7],a1[7],a2[7];for(int k=0;k<7;k++){t[k]=k;int v=k<2?0:c.o[k-2];a1[k]=SL[v/9];a2[k]=SL[v%9];}
    int*pp=malloc(NP*sizeof(int));int n=uniq(7,t,a1,a2,pp);rk[s]=rankpts(n,pp,31);free(pp);
    long long d;
    #pragma omp atomic capture
    d=++done;
    if(d%20000==0){fprintf(stderr,"%lld/%lld\n",d,nr);}}
  int hist[600]={0};for(long long s=0;s<nr;s++)hist[rk[s]]++;
  printf("DHFULL Vertreter %lld; Rangverteilung D=31:",nr);for(int r=0;r<600;r++)if(hist[r])printf(" %d:%d",r,hist[r]);printf("\n");
  int nlow=0,ncb=0;long long ext=0,low=0,pl=0;
  for(long long s=0;s<nr;s++){if(rk[s]>=482)continue;nlow++;Cls c=CL[idx[s]];int t[7],a1[7],a2[7],key[5];
    for(int k=0;k<7;k++){t[k]=k;int v=k<2?0:c.o[k-2];a1[k]=SL[v/9];a2[k]=SL[v%9];}
    canon_key(a1,a2,key);int cb=cb_filter(7,t,a1,a2);ncb+=cb;
    printf("DHLOW ");print_key(key);printf(" Rang %d Offsetrang %d CB=%d",rk[s],c.rk,cb);
    if(!cb){int cn[3],lo[3],p3[3];dh_ext(t,a1,a2,c.rk==1,cn,lo,p3);
      printf(" Ergaenzung 7/8/inf: Kappen %d/%d/%d Rang<478 %d/%d/%d eben %d/%d/%d",cn[0],cn[1],cn[2],lo[0],lo[1],lo[2],p3[0],p3[1],p3[2]);
      ext+=cn[0]+cn[1]+cn[2];low+=lo[0]+lo[1]+lo[2];pl+=p3[0]+p3[1]+p3[2];}
    printf("\n");fflush(stdout);}
  printf("DHFULL Rang<482: %d, davon CB %d, uebrig %d; Achter-Ergaenzungen %lld, Rang<478: %lld; ebene Achter %lld\n",nlow,ncb,nlow-ncb,ext,low,pl);
}
/* Dots DH7-Liste in eigene Schluessel umrechnen */
static void mode_dotkeys(const char*fn){
  init_inter();find_stab(0);FILE*f=fopen(fn,"r");char line[512];
  while(fgets(line,sizeof line,f)){char a[16],b[16];int id,dr;if(sscanf(line,"DH7 %d %5s %5s rank=%d",&id,a,b,&dr)!=4)continue;
    int t[7],a1[7],a2[7],key[5];dotcap(a,b,t,a1,a2);canon_key(a1,a2,key);printf("DOTKEY ");print_key(key);printf(" Dot-ID %d Dot-Rang %d\n",id,dr);}
  fclose(f);}

/* Normierung (Q) fuer einen ebenen Block von b>=6 Kosetten auf Kegelschnitt: explizit ausfuehren und pruefen.
   Rueckgabe: 1 = (Q) erreicht und Kurve (C) auf allen Blockpunkten mit x!=0, 0 = nicht konisch/nicht eben, -1 = Fehler */
static int curveF(int x,int y){int u=fpow(x,8);return fsub(fmul(TH,fmul(fadd(1,u),fsub(fmul(u,y),fpow(y,9)))),fmul(fsub(1,u),fsub(1,u)));}
static int normq(int b,const int*t,const int*a1,const int*a2,int verbose){
  int p=point_of(t[0],a1[0],a2[0],t[1],a1[1],a2[1]);
  int o1[10],o2[10];for(int i=0;i<b;i++){o1[i]=fsub(a1[i],ell(t[i],p/81));o2[i]=fsub(a2[i],ell(t[i],p%81));}
  int v1=-1,v2=-1;for(int i=2;i<b;i++)if(o1[i]||o2[i]){if(v1<0){v1=o1[i];v2=o2[i];}else if(det2(v1,v2,o1[i],o2[i]))return 0;}
  /* Kegelschnitt durch E und die b Punkte: Kern der bx5-Matrix */
  int A[10*5],f[10];for(int i=0;i<b;i++){f[i]=v1?fmul(o1[i],FI[v1]):fmul(o2[i],FI[v2]);int l1=lvec(t[i],0),l2=lvec(t[i],1);
    A[i*5+0]=fmul(l1,l1);A[i*5+1]=fmul(l1,l2);A[i*5+2]=fmul(l2,l2);A[i*5+3]=fmul(f[i],l1);A[i*5+4]=fmul(f[i],l2);}
  int Bm[50];memcpy(Bm,A,sizeof(int)*b*5);if(srank(b,5,Bm)!=4)return 0;
  int sol[5]={0},found=0; /* Kernvektor durch Suche ueber S^5 waere teuer: loese per Elimination */
  { int M[10*5];memcpy(M,A,sizeof(int)*b*5);int piv[5],r=0;for(int c=0;c<5&&r<b;c++){int pr=-1;for(int i=r;i<b;i++)if(M[i*5+c]){pr=i;break;}if(pr<0){piv[c]=-1;continue;}
      for(int j=0;j<5;j++){int tt=M[pr*5+j];M[pr*5+j]=M[r*5+j];M[r*5+j]=tt;}int iv=FI[M[r*5+c]];for(int j=0;j<5;j++)M[r*5+j]=fmul(M[r*5+j],iv);
      for(int i=0;i<b;i++)if(i!=r&&M[i*5+c]){int ff=M[i*5+c];for(int j=0;j<5;j++)M[i*5+j]=fsub(M[i*5+j],fmul(ff,M[r*5+j]));}piv[c]=r++;}
    int fc=-1;for(int c=0;c<5;c++)if(piv[c]<0){fc=c;break;}
    sol[fc]=1;for(int c=0;c<5;c++)if(piv[c]>=0)sol[c]=FN[M[piv[c]*5+fc]];found=1;}
  if(!found)return -1;
  /* Tangente in E: l1*L1 + l2*L2 = 0, Richtung (L1,L2) ~ (l2,-l1) */
  int L1=sol[4],L2=FN[sol[3]];int ts;if(L2==0)ts=9;else{int u=fmul(FN[L1],FI[L2]);ts=-1;for(int k=0;k<9;k++)if(U[k]==u)ts=k;}
  for(int i=0;i<b;i++)if(t[i]==ts)return -1; /* Tangentenrichtung darf nicht im Block liegen */
  int g=-1;for(int z=1;z<81;z++)if(sig_dir(z,0,ts)==9){g=z;break;}
  /* GL2(S) auf V: v -> (0,1); dann z -> g z (beide Koordinaten) */
  int m11,m12,m21,m22; /* M (v1,v2)^T = (0,1)^T */
  if(v1){m11=v2;m12=FN[v1];int dt=det2(v1,0,v2,1);(void)dt; /* zweite Zeile: (1/v1, 0) falls v1!=0 */ m21=FI[v1];m22=0;}
  else{m11=1;m12=0;m21=0;m22=FI[v2];}
  /* pruefe M invertierbar und M v = (0,1) */
  if(fadd(fmul(m11,v1),fmul(m12,v2))!=0||fadd(fmul(m21,v1),fmul(m22,v2))!=1)return -1;
  if(det2(m11,m12,m21,m22)==0)return -1;
  int nu[10],nf1[10],nf2[10];int cs[81];
  for(int i=0;i<b;i++){coset(t[i],a1[i],a2[i],cs);
    int dir=-1,c1=-1,c2=-1;
    for(int k=0;k<81;k++){int x=fsub(cs[k]/81,p/81),y=fsub(cs[k]%81,p%81); /* Translation */
      int X=fadd(fmul(m11,x),fmul(m12,y)),Y=fadd(fmul(m21,x),fmul(m22,y)); /* GL2(S) */
      X=fmul(g,X);Y=fmul(g,Y);
      if(k==0){dir=sig_dir(g,0,t[i]);c1=ell(dir,X);c2=ell(dir,Y);}
      else if(ell(dir,X)!=c1||ell(dir,Y)!=c2)return -1;}
    nu[i]=dir;nf1[i]=c1;nf2[i]=c2;if(dir==9||c1!=0)return -1;}
  /* f_u quadratisch in u: aus drei Bloecken bestimmen, an den uebrigen pruefen */
  int V[3*4];for(int i=0;i<3;i++){int u=U[nu[i]];V[i*4+0]=1;V[i*4+1]=u;V[i*4+2]=fmul(u,u);V[i*4+3]=nf2[i];}
  for(int c=0;c<3;c++){int pr=-1;for(int i=c;i<3;i++)if(V[i*4+c]){pr=i;break;}if(pr<0)return -1;for(int j=0;j<4;j++){int tt=V[pr*4+j];V[pr*4+j]=V[c*4+j];V[c*4+j]=tt;}
    int iv=FI[V[c*4+c]];for(int j=0;j<4;j++)V[c*4+j]=fmul(V[c*4+j],iv);for(int i=0;i<3;i++)if(i!=c&&V[i*4+c]){int ff=V[i*4+c];for(int j=0;j<4;j++)V[i*4+j]=fsub(V[i*4+j],fmul(ff,V[c*4+j]));}}
  int al=V[3],be=V[7],ga=V[11];int fit=1;
  for(int i=0;i<b;i++){int u=U[nu[i]];if(fadd(fadd(al,fmul(be,u)),fmul(ga,fmul(u,u)))!=nf2[i])fit=0;}
  if(!fit||ga==0){if(verbose)printf("  (Q) Quadratik %s, gamma %s\n",fit?"ja":"NEIN",ga?"!=0":"=0");return -1;}
  /* y -> (y + y0)/gamma mit Im y0 - u Re y0 = -(al+be u): Re y0 = be, Im y0 = -al */
  int y0=fadd(be,fmul(TH,FN[al]));int ig=FI[ga];
  int npts=0,bad=0;
  for(int i=0;i<b;i++){coset(t[i],a1[i],a2[i],cs);int u=U[nu[i]];
    for(int k=0;k<81;k++){int x=fsub(cs[k]/81,p/81),y=fsub(cs[k]%81,p%81);
      int X=fmul(g,fadd(fmul(m11,x),fmul(m12,y))),Y=fmul(g,fadd(fmul(m21,x),fmul(m22,y)));
      Y=fmul(ig,fadd(Y,y0));
      if(fsub(IM[X],fmul(u,RE[X]))!=0||fsub(IM[Y],fmul(u,RE[Y]))!=fmul(u,u))bad++;
      if(X){npts++;if(curveF(X,Y))bad++;}}}
  if(verbose)printf("  (Q) Tangentenrichtung %d -> inf, Blockrichtungen nach Normierung:",ts);
  if(verbose){for(int i=0;i<b;i++)printf(" %d",nu[i]);printf("; Quadratik f_u=a+bu+cu^2 an %d Kosetten ja, c!=0; Punkte x!=0 auf (C): %d, Fehler %d\n",b,npts,bad);}
  return bad?-1:1;}
static void mode_normq(const char*fn){
  FILE*f=fopen(fn,"r");char line[512];int ok=0,tot=0;
  while(fgets(line,sizeof line,f)){char a[16],bb[16];int id,dr;if(sscanf(line,"DH7 %d %5s %5s rank=%d",&id,a,bb,&dr)!=4)continue;
    int t[7],a1[7],a2[7];dotcap(a,bb,t,a1,a2);
    /* ganzer Siebener, falls eben und konisch; sonst erster konische Sechser */
    int r7=normq(7,t,a1,a2,0);
    if(r7==1){printf("NORMQ Dot-ID %d: ebener Siebener auf Kegelschnitt\n",id);normq(7,t,a1,a2,1);ok++;tot++;continue;}
    int idx[6],done=0;
    for(idx[0]=0;idx[0]<7&&!done;idx[0]++)for(idx[1]=idx[0]+1;idx[1]<7&&!done;idx[1]++)for(idx[2]=idx[1]+1;idx[2]<7&&!done;idx[2]++)
    for(idx[3]=idx[2]+1;idx[3]<7&&!done;idx[3]++)for(idx[4]=idx[3]+1;idx[4]<7&&!done;idx[4]++)for(idx[5]=idx[4]+1;idx[5]<7&&!done;idx[5]++){
      int tt[6],x1[6],x2[6];for(int k=0;k<6;k++){tt[k]=t[idx[k]];x1[k]=a1[idx[k]];x2[k]=a2[idx[k]];}
      if(!conic6(tt,x1,x2))continue;done=1;tot++;printf("NORMQ Dot-ID %d: konischer Sechser aus Richtungen",id);for(int k=0;k<6;k++)printf(" %d",tt[k]);printf("\n");
      if(normq(6,tt,x1,x2,1)==1)ok++;}
  }
  fclose(f);printf("NORMQ erfolgreich %d von %d konischen Bloecken\n",ok,tot);
  /* Kurve (C) auf allen neun Normalform-Kosetten */
  int n=0,bad=0;for(int k=0;k<9;k++){int u=SL[k];for(int x=1;x<81;x++)if(fsub(IM[x],fmul(u,RE[x]))==0)for(int y=0;y<81;y++)if(fsub(IM[y],fmul(u,RE[y]))==fmul(u,u)){n++;if(curveF(x,y))bad++;}}
  printf("KURVE (C) auf (Q)-Kosetten u in F9, x!=0: %d Punkte, Fehler %d\n",n,bad);
}

/* hh-Stichprobe Stufe 1: Achterergaenzungen in Richtung 7 (D=31, Schwelle 505) gegen Dots HH8-Zeilen */

static void hh8_one(const char*r1,const char*r2,char*out){ /* Liste der Offsets (Dot-Kodierung) mit Rang<505 */
  int t[8],a1[8],a2[8];dotcap(r1,r2,t,a1,a2);int rk1=!strcmp(r2,"00000");
  int cand[81][2],nc=0;
  if(rk1){cand[0][0]=0;cand[0][1]=1;nc=1;}else for(int x=0;x<9;x++)for(int y=0;y<9;y++){cand[nc][0]=x;cand[nc][1]=y;nc++;}
  int res[81];
  #pragma omp parallel for schedule(dynamic)
  for(int c=0;c<nc;c++){int tt[8],b1[8],b2[8];memcpy(tt,t,7*sizeof(int));memcpy(b1,a1,7*sizeof(int));memcpy(b2,a2,7*sizeof(int));
    tt[7]=7;b1[7]=PHI9[cand[c][0]];b2[7]=PHI9[cand[c][1]];int*pp=malloc(NP*sizeof(int));int nn=uniq(8,tt,b1,b2,pp);
    res[c]=nn<0?-1:rankpts(nn,pp,31);free(pp);}
  out[0]=0;for(int c=0;c<nc;c++)if(res[c]>=0&&res[c]<505){char b[8];sprintf(b,"%d%d,",cand[c][0],cand[c][1]);strcat(out,b);}
}
static void mode_hh8(const char*fn,int step){
  FILE*f=fopen(fn,"r");char line[4096];int k=0,n=0,ok=0;
  while(fgets(line,sizeof line,f)){char a[16],b[16],e[2048];int id,r7;if(sscanf(line,"HH8 %d %5s %5s rank7=%d ext=%2047s",&id,a,b,&r7,e)!=5)continue;
    if(k++%step)continue;char out[2048];hh8_one(a,b,out);n++;int m=!strcmp(out,e);ok+=m;
    printf("HH8 Dot-ID %d %s %s: eigene Liste %s %s Dot %s\n",id,a,b,out,m?"=":"!=",e);fflush(stdout);}
  fclose(f);printf("HH8 STICHPROBE %d Siebener, Ergaenzungslisten identisch: %d\n",n,ok);
}

static void mode_one8(const char*r1,const char*r2,int d,int x,int y){
  int t[8],a1[8],a2[8];dotcap(r1,r2,t,a1,a2);t[7]=d;a1[7]=PHI9[x];a2[7]=PHI9[y];static int pp[NP];int nn=uniq(8,t,a1,a2,pp);
  printf("ONE8 %s %s Richtung %d Offset %d%d: Punkte %d",r1,r2,d,x,y,nn);
  if(nn>0)printf(" Rang D=31 %d, D=32 %d, CB %d",rankpts(nn,pp,31),rankpts(nn,pp,32),cb_filter(8,t,a1,a2));printf("\n");}

/* hh Stufe 2 fuer alle Achter aus einer Dot-run1-Datei: CB, Rang D=32 (Schwelle 529), Neuner in Richtung 8 mit D=31 (500), Rest D=32 (524) */
typedef struct{int id;char a[6],b[6];int ex,ey;}E8;
static void mode_stage2blk(const char*fn){
  FILE*f=fopen(fn,"r");static char line[8192];int n=0,cap=4096;E8*L=malloc(cap*sizeof(E8));
  while(fgets(line,sizeof line,f)){char a[16],b[16],e[4096];int id,r7;if(sscanf(line,"HH8 %d %5s %5s rank7=%d ext=%4095s",&id,a,b,&r7,e)!=5)continue;
    for(int j=0;e[j]&&e[j+1];j+=3){if(n==cap){cap*=2;L=realloc(L,cap*sizeof(E8));}L[n].id=id;memcpy(L[n].a,a,6);memcpy(L[n].b,b,6);L[n].ex=e[j]-'0';L[n].ey=e[j+1]-'0';n++;}}
  fclose(f);
  long long conic=0,dead=0,ext=0,pass9=0,dead9=0;char*out=calloc((size_t)n,200);
  #pragma omp parallel for schedule(dynamic) reduction(+:conic,dead,ext,pass9,dead9)
  for(int i=0;i<n;i++){int t[9],a1[9],a2[9];dotcap(L[i].a,L[i].b,t,a1,a2);t[7]=7;a1[7]=PHI9[L[i].ex];a2[7]=PHI9[L[i].ey];
    if(cb_filter(8,t,a1,a2)){conic++;continue;}
    int*pp=malloc(NP*sizeof(int));int nn=uniq(8,t,a1,a2,pp);if(nn<0){fprintf(stderr,"keine Kappe\n");exit(1);}
    if(rankpts(nn,pp,32)>=529){dead++;free(pp);continue;}
    for(int x=0;x<9;x++)for(int y=0;y<9;y++){t[8]=8;a1[8]=PHI9[x];a2[8]=PHI9[y];int m=uniq(9,t,a1,a2,pp);if(m<0)continue;ext++;
      int r31=rankpts(m,pp,31);if(r31>=500)continue;pass9++;int r32=rankpts(m,pp,32);if(r32>=524)dead9++;
      sprintf(out+(size_t)i*200,"NEUNER Dot-ID %d %s %s %d%d %d%d Rang D=31 %d (<500), D=32 %d (Schwelle 524)\n",L[i].id,L[i].a,L[i].b,L[i].ex,L[i].ey,x,y,r31,r32);}
    free(pp);}
  for(int i=0;i<n;i++)if(out[(size_t)i*200])printf("%s",out+(size_t)i*200);
  printf("STUFE2 Achter %d, CB %lld, Rang32>=529 %lld, Neuner-Kandidaten (Kappen) %lld, Neuner Rang31<500 %lld, davon Rang32>=524 %lld\n",n,conic,dead,ext,pass9,dead9);
}
int main(int argc,char**argv){
  setup();
  if(argc<2){fprintf(stderr,"Modus fehlt\n");return 2;}
  if(!strcmp(argv[1],"field"))mode_field();
  else if(!strcmp(argv[1],"enum"))mode_enum();
  else if(!strcmp(argv[1],"final"))mode_final();
  else if(!strcmp(argv[1],"dh7"))mode_dh7(argv[2],argc>3?atoi(argv[3]):1);
  else if(!strcmp(argv[1],"dhfull"))mode_dhfull();
  else if(!strcmp(argv[1],"dotkeys"))mode_dotkeys(argv[2]);
  else if(!strcmp(argv[1],"normq"))mode_normq(argv[2]);
  else if(!strcmp(argv[1],"hh8"))mode_hh8(argv[2],atoi(argv[3]));
  else if(!strcmp(argv[1],"one8"))mode_one8(argv[2],argv[3],atoi(argv[4]),atoi(argv[5]),atoi(argv[6]));
  else if(!strcmp(argv[1],"stage2blk"))mode_stage2blk(argv[2]);
  else if(!strcmp(argv[1],"sample"))mode_sample(atoi(argv[2]));
  else return 2;
  return 0;}
