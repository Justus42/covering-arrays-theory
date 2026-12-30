#pragma once
#include "common.h"
// Koordinaten von W/L mit L = <a,b>: W = {x: x0=0, sum=0} ~ F^10 Koordinaten x1..x10
// (sum = 0 als Bedingung). Wir reduzieren x gegen a,b an zwei Pivotstellen und
// nehmen dann eine feste Basis des Restes: Abbildung phi: W -> F^7.
struct Quot {
  V a, b; int p1, p2; V ra, rb; // reduzierte Basis von L: ra[p1]=1, ra[p2]=0, rb[p2]=1, rb[p1]=0
  int keep[8]; // 7 freie Stellen unter 1..10 ohne p1,p2 und ohne Stelle 10 (durch Summe bestimmt)
  void init(const V &A, const V &B){ a=A; b=B; 
    V u=a; p1=1; while(!u[p1]) p1++; int f=INV[u[p1]]; for(int i=0;i<11;i++) u[i]=u[i]*f%11;
    V v=b; int g=v[p1]; for(int i=0;i<11;i++) v[i]=md(v[i]-g*u[i]);
    p2=1; while(p2<11 && !v[p2]) p2++; assert(p2<11); f=INV[v[p2]]; for(int i=0;i<11;i++) v[i]=v[i]*f%11;
    g=u[p2]; for(int i=0;i<11;i++) u[i]=md(u[i]-g*v[i]); ra=u; rb=v;
    // freie Koordinaten: Stellen 1..10 ohne p1,p2, eine davon wird durch die Summe bestimmt -> lasse die groesste weg
    int n=0; vector<int> fr; for(int i=1;i<=10;i++) if(i!=p1&&i!=p2) fr.push_back(i); fr.pop_back(); for(int i:fr) keep[n++]=i; assert(n==7); }
  // x mit x0 beliebig (wird abgezogen)
  void phi(const V &x0, int *out) const { V x; for(int i=0;i<11;i++) x[i]=md(x0[i]-x0[0]);
    int c1=x[p1], c2=x[p2]; for(int i=0;i<11;i++) x[i]=md(x[i]-c1*ra[i]-c2*rb[i]);
    for(int j=0;j<7;j++) out[j]=x[keep[j]]; }
};
// projektiver Punkt in F^7 als Zahl (normiert: erste Nichtnull = 1), Basis 11
static inline uint32_t pkey(const int *v, int n){ int j=0; while(j<n && !v[j]) j++; if(j==n) return 0; int f=INV[v[j]]; uint32_t k=0; for(int i=0;i<n;i++) k=k*11+v[i]*f%11; return k; }
