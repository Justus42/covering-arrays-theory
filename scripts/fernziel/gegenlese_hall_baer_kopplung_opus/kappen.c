/* Gegenlese Opus: unabhaengige Nachrechnung von Dot §9.1/§9.2 (s = 7).
   Eigene F49-Arithmetik: F7[i]/(i^2+1), theta := 2i (theta^2 = 3, Nichtquadrat).
   Element u + w*theta  <->  Index (u + 7*(2w mod 7)) im Modell a + b i.
   Kappentest geometrisch (Punktvielfachheiten), Normalform: Spaltenstufenform
   unter GL2(F7), Bahnen unter z -> g z, z -> g z^7 (alle 96 Abbildungen).
   Aufruf: kappen h [threads] [modus]   modus: rank (Standard) | count */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define P 7
#define Q 49
static int fadd[Q][Q], fmul[Q][Q], fneg[Q], finv[Q];
static int md(int x){x%=P;return x<0?x+P:x;}
static void field(void){
  for(int x=0;x<Q;x++)for(int y=0;y<Q;y++){
    int a=x%P,b=x/P,c=y%P,d=y/P;               /* (a+bi)(c+di) = ac-bd + (ad+bc) i */
    fadd[x][y]=md(a+c)+P*md(b+d);
    fmul[x][y]=md(a*c-b*d)+P*md(a*d+b*c);
  }
  for(int x=0;x<Q;x++)for(int y=0;y<Q;y++){if(fadd[x][y]==0)fneg[x]=y;if(fmul[x][y]==1)finv[x]=y;}
}
/* Koordinaten bzgl. (1,theta), theta = 2i:  u + w*theta = u + 2w i */
static int elt(int u,int w){return md(u)+P*md(2*w);}
static int Re(int x){return x%P;}
static int Im(int x){return md((x/P)*4);}        /* b = 2w  ->  w = 4b (4 = 2^{-1} mod 7) */
/* Richtung t=0..6: l_t(w) = Im w - t Re w ; t=7: l(w) = Re w */
static int ell(int t,int x){return t==7?Re(x):md(Im(x)-t*Re(x));}
/* Kosettenpunkte, Index x*Q+y */
static void coset(int t,int a0,int a1,int *out){
  int k=0;for(int u=0;u<P;u++)for(int v=0;v<P;v++){
    int x,y; if(t==7){x=elt(a0,u);y=elt(a1,v);} else {x=elt(u,t*u+a0);y=elt(v,t*v+a1);}
    out[k++]=x*Q+y;}
}
typedef struct{int r,L[8],a[8][2];}Cap;  /* a[i] = Offset der i-ten Richtung L[i] */
/* Ankernormierung: Translation, sodass Offsets von L[0],L[1] null sind */
static void anchor(Cap*c){
  for(int k=0;k<2;k++){
    /* finde u (Re,Im) mit l_{L0}(u)=a0k, l_{L1}(u)=a1k; Brute force ueber 49 */
    int found=0;
    for(int z=0;z<Q&&!found;z++) if(ell(c->L[0],z)==c->a[0][k]&&ell(c->L[1],z)==c->a[1][k]){
      for(int i=0;i<c->r;i++)c->a[i][k]=md(c->a[i][k]-ell(c->L[i],z));found=1;}
    if(!found){fprintf(stderr,"anchor\n");exit(1);}
  }
}
/* Spaltenstufenform unter GL2 links; gibt 0 bei Rang < 2 */
static int canon(Cap*c){
  int d=c->r-2,j1=-1,j2=-1;
  for(int j=0;j<d;j++){int x=c->a[j+2][0],y=c->a[j+2][1];
    if(j1<0){if(x||y)j1=j;}
    else if(md(c->a[j1+2][0]*y-c->a[j1+2][1]*x)){j2=j;break;}}
  if(j2<0)return 0;
  int A=c->a[j1+2][0],B=c->a[j2+2][0],C=c->a[j1+2][1],D=c->a[j2+2][1]; /* M = [[A,B],[C,D]] Spalten */
  int det=md(A*D-B*C),id=1;while(md(id*det)!=1)id++;
  int m00=md(D*id),m01=md(-B*id),m10=md(-C*id),m11=md(A*id);
  for(int j=0;j<d;j++){int x=c->a[j+2][0],y=c->a[j+2][1];c->a[j+2][0]=md(m00*x+m01*y);c->a[j+2][1]=md(m10*x+m11*y);}
  return 1;
}
static uint64_t key(const Cap*c){uint64_t k=0;int m=0;for(int i=0;i<c->r;i++)m|=1<<c->L[i];k=m;
  for(int i=2;i<c->r;i++){k=k*P+c->a[i][0];k=k*P+c->a[i][1];}return k;}
static unsigned char mult[Q*Q];
static int iscap(const Cap*c){
  static int pts[49];memset(mult,0,sizeof mult);int ok=1;
  for(int i=0;i<c->r;i++){coset(c->L[i],c->a[i][0],c->a[i][1],pts);for(int k=0;k<49;k++)if(++mult[pts[k]]>2)ok=0;}
  return ok;
}
/* Gruppenwirkung: z -> g*z bzw. g*z^7, geometrisch ueber zwei Punkte der Kosette */
static int frob(int x){int r=x;for(int k=1;k<7;k++)r=fmul[r][x];return r;}
static void act(const Cap*c,int g,int cj,Cap*o){
  int pts[49];int tmp[8][3];
  for(int i=0;i<c->r;i++){
    coset(c->L[i],c->a[i][0],c->a[i][1],pts);
    /* drei affin unabhaengige Punkte (k=0,1,7) bestimmen die Bild-Kosette */
    int X[3],Y[3],sel[3]={0,1,7};
    for(int s=0;s<3;s++){int x=pts[sel[s]]/Q,y=pts[sel[s]]%Q;if(cj){x=frob(x);y=frob(y);}X[s]=fmul[g][x];Y[s]=fmul[g][y];}
    /* Richtung: t mit l_t konstant auf X und Y */
    int tt=-1;for(int t=0;t<8&&tt<0;t++){int ok=1;for(int k=1;k<3&&ok;k++)if(ell(t,X[k])!=ell(t,X[0])||ell(t,Y[k])!=ell(t,Y[0]))ok=0;if(ok)tt=t;}
    if(tt<0){fprintf(stderr,"act\n");exit(1);}
    tmp[i][0]=tt;tmp[i][1]=ell(tt,X[0]);tmp[i][2]=ell(tt,Y[0]);
  }
  /* sortieren nach Richtung */
  o->r=c->r;int k=0;for(int t=0;t<8;t++)for(int i=0;i<c->r;i++)if(tmp[i][0]==t){o->L[k]=t;o->a[k][0]=tmp[i][1];o->a[k][1]=tmp[i][2];k++;}
  anchor(o);if(!canon(o)){fprintf(stderr,"rank\n");exit(1);}
}
/* ---- Rangtest ---- */
static int D,C,TARGET;static int (*mons)[2];
static void evalrow(int x,int y,unsigned char*row){
  int xp[40],yp[40];xp[0]=yp[0]=1;for(int k=1;k<40;k++){xp[k]=fmul[xp[k-1]][x];yp[k]=fmul[yp[k-1]][y];}
  int b=fadd[fmul[xp[7]][y]][fneg[fmul[x][yp[7]]]];b=fmul[b][b];
  int j=0;for(int i=0;i<D;i++)for(int k=0;i+k<D;k++)row[j++]=fmul[xp[i]][yp[k]];
  for(int i=0;i<=D-16;i++)row[j++]=fmul[b][fmul[xp[i]][yp[D-16-i]]];
}
static int rankcap(const Cap*c,int target){
  static __thread unsigned char M[400][400];static __thread unsigned char cnt[Q*Q];
  int pts[49];memset(cnt,0,sizeof cnt);
  for(int i=0;i<c->r;i++){coset(c->L[i],c->a[i][0],c->a[i][1],pts);for(int k=0;k<49;k++)cnt[pts[k]]++;}
  int n=0;for(int z=0;z<Q*Q;z++)if(cnt[z]==1)evalrow(z/Q,z%Q,M[n++]);
  if(n!=c->r*(Q-c->r+1)){fprintf(stderr,"UA\n");exit(1);}
  int r=0;
  for(int j=0;j<C&&r<n;j++){
    int k=r;while(k<n&&!M[k][j])k++;if(k==n)continue;
    if(k!=r)for(int h=j;h<C;h++){unsigned char t=M[k][h];M[k][h]=M[r][h];M[r][h]=t;}
    int f=finv[M[r][j]];for(int h=j;h<C;h++)M[r][h]=fmul[f][M[r][h]];
    for(int k2=r+1;k2<n;k2++){int e=M[k2][j];if(!e)continue;int ne=fneg[e];
      for(int h=j;h<C;h++)M[k2][h]=fadd[M[k2][h]][fmul[ne][M[r][h]]];}
    r++;if(r>=target)return r;
  }
  return r;
}
/* ---- Hash-Menge ---- */
typedef struct{uint64_t*k;size_t n,cap;}Set;
static void sinit(Set*s,size_t cap){s->cap=cap;s->n=0;s->k=calloc(cap,8);}
static uint64_t hsh(uint64_t x){x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;return x;}
static int sadd(Set*s,uint64_t k){k+=1;size_t i=hsh(k)%s->cap;while(s->k[i]){if(s->k[i]==k)return 0;i=(i+1)%s->cap;}s->k[i]=k;s->n++;return 1;}
static int shas(Set*s,uint64_t k){k+=1;size_t i=hsh(k)%s->cap;while(s->k[i]){if(s->k[i]==k)return 1;i=(i+1)%s->cap;}return 0;}
int main(int argc,char**argv){
  field();int h=atoi(argv[1]);int r=6+h;const char*mode=argc>3?argv[3]:"rank";
  if(!strcmp(mode,"canon")){ /* Dot-Zeilen 'maske zeile0 zeile1' -> eigene Bahnnormalform 'maske spalten' */
    int mask;char z0[16],z1[16];
    while(scanf("%d %15s %15s",&mask,z0,z1)==3){Cap c;c.r=0;for(int t=0;t<8;t++)if(mask>>t&1)c.L[c.r++]=t;
      c.a[0][0]=c.a[0][1]=c.a[1][0]=c.a[1][1]=0;for(int j=0;j<c.r-2;j++){c.a[j+2][0]=z0[j]-'0';c.a[j+2][1]=z1[j]-'0';}
      if(!iscap(&c)||!canon(&c)){printf("FEHLER\n");continue;}
      Cap best=c;uint64_t bk=key(&c);for(int g=1;g<Q;g++)for(int cj=0;cj<2;cj++){Cap o;act(&c,g,cj,&o);if(key(&o)<bk){bk=key(&o);best=o;}}
      printf("%d",mask==0?0:({int m=0;for(int j=0;j<best.r;j++)m|=1<<best.L[j];m;}));for(int j=2;j<best.r;j++)printf(" %d%d",best.a[j][0],best.a[j][1]);printf("\n");}
    return 0;}
  if(!strcmp(mode,"brute")){ /* Gegenprobe ohne Normalform: alle 2 x (r-2)-Matrizen fuer die erste Maske */
    int L[8],k=0,mask=(1<<r)-1;for(int t=0;t<8;t++)if(mask>>t&1)L[k++]=t;int d=r-2;long long tot=1,c2=0,c1=0;for(int z=0;z<2*d;z++)tot*=P;
    for(long long v=0;v<tot;v++){Cap c;c.r=r;memcpy(c.L,L,sizeof L);c.a[0][0]=c.a[0][1]=c.a[1][0]=c.a[1][1]=0;long long z=v;
      for(int j=0;j<d;j++){c.a[j+2][0]=z%P;z/=P;c.a[j+2][1]=z%P;z/=P;}
      if(!iscap(&c))continue;Cap e=c;if(canon(&e))c2++;else c1++;}
    printf("brute maske %d: kappen rang2 %lld (= %lld * 2016 ? %s), rang<=1 (eben) %lld\n",mask,c2,c2/2016,c2%2016?"nein":"ja",c1);return 0;}
  /* alle kanonischen nichtebenen Kappen: Spaltenstufenformen direkt erzeugen */
  Cap*caps=malloc(sizeof(Cap)*2100000);size_t nc=0;long long raw=0;
  for(int mask=0;mask<256;mask++){if(__builtin_popcount(mask)!=r)continue;
    int L[8],k=0;for(int t=0;t<8;t++)if(mask>>t&1)L[k++]=t;int d=r-2;long long cm=0;
    /* Spaltenvektoren 0..48; erzeuge alle 2 x d Matrizen in Spaltenstufenform */
    for(int j1=0;j1<d;j1++)for(int j2=j1+1;j2<d;j2++){
      int nfree=(j2-j1-1)+2*(d-j2-1);long long tot=1;for(int z=0;z<nfree;z++)tot*=P;
      for(long long v=0;v<tot;v++){Cap c;c.r=r;memcpy(c.L,L,sizeof L);c.a[0][0]=c.a[0][1]=c.a[1][0]=c.a[1][1]=0;long long z=v;
        for(int j=0;j<d;j++){int x=0,y=0;
          if(j==j1){x=1;} else if(j>j1&&j<j2){x=z%P;z/=P;} else if(j==j2){y=1;} else if(j>j2){x=z%P;z/=P;y=z%P;z/=P;}
          c.a[j+2][0]=x;c.a[j+2][1]=y;}
        raw++;if(!iscap(&c))continue;caps[nc++]=c;cm++;}
    }
    printf("maske %d kanonische_nichtebene_kappen %lld\n",mask,cm);
  }
  printf("h=%d roh %lld kappen %zu\n",h,raw,nc);
  /* Bahnen unter 96 Abbildungen */
  Set all;sinit(&all,nc*3+7);for(size_t i=0;i<nc;i++)sadd(&all,key(&caps[i]));
  Set seen;sinit(&seen,nc*3+7);Cap*reps=malloc(sizeof(Cap)*nc);size_t nr=0;long long osum=0;
  for(size_t i=0;i<nc;i++){if(shas(&seen,key(&caps[i])))continue;
    Cap best=caps[i];uint64_t bk=key(&best);int os=0;
    for(int g=1;g<Q;g++)for(int cj=0;cj<2;cj++){Cap o;act(&caps[i],g,cj,&o);uint64_t k=key(&o);
      if(!shas(&all,k)){fprintf(stderr,"Bild keine Kappe\n");return 1;}
      if(sadd(&seen,k))os++;if(k<bk){bk=k;best=o;}}
    osum+=os;reps[nr++]=best;}
  printf("h=%d bahnen %zu bahnsumme %lld\n",h,nr,osum);
  if(!strcmp(mode,"count"))return 0;
  D=2*(P+1+h)+5;C=(D+1)*D/2+(D-16+1);TARGET=C-21+2*r+1;
  int threads=argc>2?atoi(argv[2]):1;int *rk=malloc(sizeof(int)*nr);
  #pragma omp parallel for schedule(dynamic,16) num_threads(threads)
  for(size_t i=0;i<nr;i++)rk[i]=rankcap(&reps[i],TARGET);
  long long rest=0;
  for(size_t i=0;i<nr;i++)if(rk[i]<TARGET){rest++;Cap*c=&reps[i];int m=0;for(int j=0;j<r;j++)m|=1<<c->L[j];printf("REST h=%d rang=%d | %d",h,rk[i],m);
      for(int j=2;j<r;j++)printf(" %d%d",c->a[j][0],c->a[j][1]);printf("\n");}
  printf("h=%d D=%d C=%d schwelle=%d vertreter=%zu rest=%lld\n",h,D,C,TARGET,nr,rest);
  return 0;
}
