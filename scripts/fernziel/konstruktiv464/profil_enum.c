/* profil_enum.c -- KONSTRUKTIV-464, Familie 2.
 * Zaehlt alle 6-Multimengen (R_1..R_6) von Unterraeumen R_i <= GF(2)^d mit dim R_i <= 2,
 * bei denen je 4 davon GF(2)^d aufspannen (= jede Viererprojektion von U injektiv),
 * und gibt je verschiedenem Rohprofil f(T) = dim(sum_{i in T} R_i), T <= {0..5},
 * ein Beispiel aus. Ausgabe: "f_1 ... f_63 | i1 .. i6" (Indizes in die Liste der Unterraeume,
 * Unterraum = 2^d-Bitmaske seiner Elemente, vorher als Liste ausgegeben).
 * Aufruf: ./profil_enum d   (d = 2, 3, 4)            std-only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int d, n;            /* n = 2^d */
static uint32_t sub[100]; static int nsub = 0, dimof[100];
static int sumt[100][100];
static int find(uint32_t m){for(int i=0;i<nsub;i++) if(sub[i]==m) return i; return -1;}
static uint32_t closure(uint32_t m){ /* span of set m */
  uint32_t s=1; for(int v=0;v<n;v++) if(m>>v&1){uint32_t t=s; for(int w=0;w<n;w++) if(s>>w&1) t|=1u<<(w^v); s=t;} return s;}
/* hash set of keys (3 x uint64) */
#define HS (1u<<24)
static uint64_t *H; static int *Hex; static int nkeys=0; static int ex[1<<20][6];
int main(int argc,char**argv){
  d=atoi(argv[1]); n=1<<d;
  /* all subspaces */
  for(uint32_t a=0;a<(uint32_t)(1u<<n) && n<=16; a++){ if(!(a&1)) continue; }
  /* generate by closures of pairs/triples/quads of vectors */
  { int cap=0; uint32_t todo[2000]; todo[cap++]=1;
    for(int qi=0;qi<cap;qi++){ uint32_t s=todo[qi]; if(find(s)<0){ sub[nsub++]=s; }
      for(int v=0;v<n;v++) if(!(s>>v&1)){ uint32_t t=closure(s|(1u<<v)); int seen=0; for(int j=0;j<cap;j++) if(todo[j]==t){seen=1;break;} if(!seen) todo[cap++]=t; } } }
  for(int i=0;i<nsub;i++){ dimof[i]=__builtin_ctz(__builtin_popcount(sub[i])); }
  for(int i=0;i<nsub;i++) for(int j=0;j<nsub;j++) sumt[i][j]=find(closure(sub[i]|sub[j]));
  int cand[100], nc=0; for(int i=0;i<nsub;i++) if(dimof[i]<=2) cand[nc++]=i;
  fprintf(stderr,"d=%d subspaces=%d candidates=%d\n",d,nsub,nc);
  printf("SUB"); for(int i=0;i<nsub;i++) printf(" %u",sub[i]); printf("\n");
  H=calloc((size_t)HS*3,8); Hex=malloc(sizeof(int)*HS); memset(Hex,-1,sizeof(int)*HS);
  int full=find((n==32?0xffffffffu:((1u<<n)-1)));
  int idx[6]; long cnt=0, ok=0;
  int f[64];
  int zero=find(1);
  for(idx[0]=0;idx[0]<nc;idx[0]++) for(idx[1]=idx[0];idx[1]<nc;idx[1]++) for(idx[2]=idx[1];idx[2]<nc;idx[2]++)
  for(idx[3]=idx[2];idx[3]<nc;idx[3]++){
    int s4=sumt[sumt[cand[idx[0]]][cand[idx[1]]]][sumt[cand[idx[2]]][cand[idx[3]]]]; if(s4!=full) continue;
    for(idx[4]=idx[3];idx[4]<nc;idx[4]++) for(idx[5]=idx[4];idx[5]<nc;idx[5]++){
      cnt++;
      f[0]=zero; int good=1;
      for(int T=1;T<64;T++){ int low=__builtin_ctz(T); f[T]=sumt[f[T&(T-1)]][cand[idx[low]]]; }
      for(int T=1;T<64;T++) if(__builtin_popcount(T)==4 && f[T]!=full){good=0;break;}
      if(!good) continue; ok++;
      uint64_t k[3]={0,0,0};
      for(int T=1;T<64;T++){ uint64_t v=dimof[f[T]]; int b=(T-1)*3; k[b/64]|=v<<(b%64); if(b%64>61) k[b/64+1]|=v>>(64-b%64); }
      uint64_t h=(k[0]*0x9E3779B97F4A7C15ull)^(k[1]*0xC2B2AE3D27D4EB4Full)^(k[2]*0x165667B19E3779F9ull);
      uint32_t p=(uint32_t)(h>>40)&(HS-1);
      while(Hex[p]>=0){ if(H[3*p]==k[0]&&H[3*p+1]==k[1]&&H[3*p+2]==k[2]) break; p=(p+1)&(HS-1);}
      if(Hex[p]<0){ H[3*p]=k[0];H[3*p+1]=k[1];H[3*p+2]=k[2]; Hex[p]=nkeys;
        for(int j=0;j<6;j++) ex[nkeys][j]=cand[idx[j]];
        printf("P"); for(int T=1;T<64;T++) printf(" %d",dimof[f[T]]); printf(" |"); for(int j=0;j<6;j++) printf(" %d",cand[idx[j]]); printf("\n");
        nkeys++; if(nkeys>=(1<<20)){fprintf(stderr,"too many\n");return 1;} }
    }
  }
  fprintf(stderr,"multisets(first4 span)=%ld valid=%ld rawprofiles=%d\n",cnt,ok,nkeys);
  return 0;
}
