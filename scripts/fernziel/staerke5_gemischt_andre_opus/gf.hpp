// F_49 = F_7[t], t^2 = 3; element a+7b <-> a + b t.  PG(1,49): 0..48 finite, 49 = infinity.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
static int ADD[49][49], MUL[49][49], NEG[49], INV[49], CONJ[49], NORM[49];
static inline int mk(int a,int b){return ((a%7+7)%7)+7*((b%7+7)%7);}
static void gf_init(){
  for(int x=0;x<49;x++){int a=x%7,b=x/7;
    NEG[x]=mk(-a,-b); CONJ[x]=mk(a,-b); NORM[x]=((a*a-3*b*b)%7+7)%7;
    for(int y=0;y<49;y++){int c=y%7,d=y/7;
      ADD[x][y]=mk(a+c,b+d); MUL[x][y]=mk(a*c+3*b*d,a*d+b*c);}}
  for(int x=1;x<49;x++)for(int y=1;y<49;y++)if(MUL[x][y]==1)INV[x]=y;
}
static inline int sub(int x,int y){return ADD[x][NEG[y]];}
// homogeneous point (x0:x1); value x0/x1, infinity when x1==0
struct H{int u,v;};
static inline int idx(H h){ if(h.v==0){ if(h.u==0){fprintf(stderr,"zero vector\n");exit(2);} return 49;} return MUL[h.u][INV[h.v]]; }
static inline H hom(int p){ return p==49?H{1,0}:H{p,1}; }
struct M2{int a,b,c,d;}; // x -> (a x + b)/(c x + d)
static inline H app(const M2&m,H h){ return H{ADD[MUL[m.a][h.u]][MUL[m.b][h.v]], ADD[MUL[m.c][h.u]][MUL[m.d][h.v]]}; }
static inline int appi(const M2&m,int p){ return idx(app(m,hom(p))); }
static inline int det(const M2&m){ return sub(MUL[m.a][m.d],MUL[m.b][m.c]); }
static inline M2 inv(const M2&m){ return M2{m.d,NEG[m.b],NEG[m.c],m.a}; }
// projectivity with A->0, B->1, C->infinity
static M2 frame(int A,int B,int C){
  H a=hom(A),b=hom(B),c=hom(C);
  // N = [lam*c | mu*a] maps (1:0)->c, (0:1)->a ; need lam*c+mu*a = b
  int D=sub(MUL[c.u][a.v],MUL[a.u][c.v]); if(!D){fprintf(stderr,"frame degenerate\n");exit(2);}
  int Di=INV[D];
  int lam=MUL[sub(MUL[b.u][a.v],MUL[a.u][b.v])][Di];
  int mu =MUL[sub(MUL[c.u][b.v],MUL[b.u][c.v])][Di];
  M2 N{MUL[lam][c.u],MUL[mu][a.u],MUL[lam][c.v],MUL[mu][a.v]};
  if(!det(N)){fprintf(stderr,"frame singular\n");exit(2);}
  return inv(N);
}
