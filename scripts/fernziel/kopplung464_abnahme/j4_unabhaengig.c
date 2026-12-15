/* Unabhängige Nachrechnung von (J4) für k = 1..5, eigener Code.
   Reduktion: x-Ebenen absteigend nach Größe (x-Umbenennung), erste Ebene ein
   Bahnvertreter unter S4 x S4 (Bahnen per Union-Find, nicht per Minimum). */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int perms[24][4]; static int np=0;
static void genperm(int *a,int k){ if(k==4){memcpy(perms[np++],a,4*sizeof(int));return;}
  for(int i=k;i<4;i++){int t=a[k];a[k]=a[i];a[i]=t;genperm(a,k+1);t=a[k];a[k]=a[i];a[i]=t;} }
static int par[65536]; static int fnd(int x){while(par[x]!=x)x=par[x]=par[par[x]];return x;}
static int pc16(int x){return __builtin_popcount(x);}
static int lst[7][9000], nl[7], rep[7][200], nr[7];
static long long cnt[6]; static int best[6]; static u64 wit[6];
static int pt(int x,int y,int z){return 16*x+4*y+z;}
static void score(u64 s,int k){
  int occ[64]; for(int i=0;i<64;i++) occ[i]=(s>>i)&1;
  /* Ebenen nichtleer */
  for(int d=0;d<3;d++) for(int v=0;v<4;v++){int c=0;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++){int x,y,z; if(d==0){x=v;y=a;z=b;}else if(d==1){x=a;y=v;z=b;}else{x=a;y=b;z=v;} c+=occ[pt(x,y,z)];}
    if(!c) return; }
  int Z=0;
  for(int d=0;d<3;d++) for(int v=0;v<4;v++){int m=0,A=0,B=0;
    for(int a=0;a<4;a++){int ra=0; for(int b=0;b<4;b++){int x,y,z; if(d==0){x=v;y=a;z=b;}else if(d==1){x=a;y=v;z=b;}else{x=a;y=b;z=v;} if(occ[pt(x,y,z)]){m++;ra=1;}} A+=ra;}
    for(int b=0;b<4;b++){int rb=0; for(int a=0;a<4;a++){int x,y,z; if(d==0){x=v;y=a;z=b;}else if(d==1){x=a;y=v;z=b;}else{x=a;y=b;z=v;} if(occ[pt(x,y,z)]) rb=1;} B+=rb;}
    Z+=5*m-4-A*B; }
  /* Linien */
  int lx[4][4]={{0}},ly[4][4]={{0}},lz[4][4]={{0}}; /* lx[y][z]: Punkte auf x-Linie */
  for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int z=0;z<4;z++) if(occ[pt(x,y,z)]){lx[y][z]++;ly[x][z]++;lz[x][y]++;}
  int r=0; for(int a=0;a<4;a++)for(int b=0;b<4;b++){ if(lx[a][b]>1)r+=lx[a][b]-1; if(ly[a][b]>1)r+=ly[a][b]-1; if(lz[a][b]>1)r+=lz[a][b]-1; }
  int T=0; for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int z=0;z<4;z++) if(!occ[pt(x,y,z)] && lx[y][z]&&ly[x][z]&&lz[x][y]) T++;
  int sc=5*Z+10*T-8*r; cnt[k]++; if(sc<best[k]){best[k]=sc;wit[k]=s;}
}
static void run(int a,int b,int c,int d){int k=a+b+c+d-4;
  for(int i=0;i<nr[a];i++) for(int j=0;j<nl[b];j++) for(int l=0;l<nl[c];l++) for(int m=0;m<nl[d];m++)
    score((u64)rep[a][i] | ((u64)lst[b][j]<<16) | ((u64)lst[c][l]<<32) | ((u64)lst[d][m]<<48), k); }
int main(){ int a[4]={0,1,2,3}; genperm(a,0);
  for(int i=0;i<65536;i++) par[i]=i;
  for(int s=1;s<65536;s++) for(int p=0;p<24;p++) for(int q=0;q<24;q++){ int t=0;
     for(int i=0;i<16;i++) if(s>>i&1) t|=1<<(4*perms[p][i/4]+perms[q][i%4]);
     int A=fnd(s),B=fnd(t); if(A!=B) par[A]=B; }
  static char seen[65536];
  for(int s=1;s<65536;s++){int m=pc16(s); if(m>6)continue; lst[m][nl[m]++]=s; int R=fnd(s); if(!seen[R]){seen[R]=1; rep[m][nr[m]++]=s;}}
  for(int m=1;m<=6;m++) printf("m=%d masks=%d orbits=%d\n",m,nl[m],nr[m]);
  for(int k=0;k<6;k++) best[k]=1<<30;
  int P[][4]={{2,1,1,1},{3,1,1,1},{2,2,1,1},{4,1,1,1},{3,2,1,1},{2,2,2,1},{5,1,1,1},{4,2,1,1},{3,3,1,1},{3,2,2,1},{2,2,2,2},
              {6,1,1,1},{5,2,1,1},{4,3,1,1},{4,2,2,1},{3,3,2,1},{3,2,2,2}};
  for(int i=0;i<17;i++) run(P[i][0],P[i][1],P[i][2],P[i][3]);
  for(int k=1;k<=5;k++) printf("k=%d count=%lld min=%d soll=%d %s witness=%llu\n",k,cnt[k],best[k],20*k,best[k]>=20*k?"OK":"VERLETZT",(unsigned long long)wit[k]);
}
