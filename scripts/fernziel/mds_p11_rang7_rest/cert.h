#pragma once
#include "common.h"
// Rangzuwachs der Ankerspalte mit Zertifikat ueber Q.
// Spalten: 0/1-Vektoren der Laenge 330 mit genau 55 Einsen (Zeilenindizes).
// Elimination modulo p = 2^31-1; jede abhaengige Vorgaengerspalte wird durch
// eine rational rekonstruierte, ganzzahlig nachgepruefte Relation belegt.
// Rueckgabe: 1 = Ankerspalte nachweislich ausserhalb des Q-Spanns,
//            0 = Ankerspalte im Spann modulo p (kein Ausschluss),
//           -1 = kein Zertifikat (kein Ausschluss).
static const int64_t CP = 2147483647LL;
static inline int64_t cmul(int64_t a, int64_t b){ return (int64_t)((__int128)a*b%CP); }
static int64_t cinv(int64_t a){ int64_t r=1,e=CP-2; a%=CP; if(a<0)a+=CP; while(e){ if(e&1) r=cmul(r,a); a=cmul(a,a); e>>=1;} return r; }
static bool ratrec(int64_t u, int64_t &num, int64_t &den){ // u mod CP -> num/den, |num|,den <= 46340
  int64_t r0=CP, r1=u, s0=0, s1=1; const int64_t B=46340;
  while(r1>B){ int64_t q=r0/r1; int64_t t=r0-q*r1; r0=r1; r1=t; t=s0-q*s1; s0=s1; s1=t; }
  if(s1==0 || llabs(s1)>B) return false; num=r1; den=s1; if(den<0){num=-num;den=-den;} return true; }
static int64_t gcdl(int64_t a,int64_t b){ a=llabs(a); b=llabs(b); while(b){ int64_t t=a%b; a=b; b=t;} return a; }
static int anchor_cert(const vector<const uint16_t*> &others, const uint16_t *anchor){
  int n=others.size();
  int W=330+n+1;
  vector<vector<int64_t>> piv(330); // pivot row -> reduced vector (normalized pivot 1)
  vector<int64_t> v(W);
  for(int k=0;k<=n;k++){
    fill(v.begin(),v.end(),0);
    const uint16_t *c = k<n ? others[k] : anchor;
    for(int j=0;j<55;j++) v[c[j]]=1;
    v[330+k]=1;
    int prow=-1;
    for(int i=0;i<330;i++) if(v[i]){
      if(piv[i].empty()){ prow=i; break; }
      int64_t f=CP-v[i]; auto &p=piv[i];
      for(int j=i;j<W;j++) if(p[j]) v[j]=(v[j]+cmul(f,p[j]))%CP;
    }
    if(prow>=0){
      if(k==n) return 1;
      int64_t iv=cinv(v[prow]); for(int j=prow;j<W;j++) v[j]=cmul(v[j],iv);
      piv[prow]=v; continue;
    }
    if(k==n) return 0;
    // Relation sum_{i<=k} v[330+i] col_i = 0 (mod p), v[330+k] = 1
    vector<int64_t> nu(k+1), de(k+1); int64_t L=1;
    for(int i=0;i<=k;i++){ int64_t u=v[330+i]; if(!u){nu[i]=0;de[i]=1;continue;}
      if(!ratrec(u,nu[i],de[i])) return -1; L=L/gcdl(L,de[i])*de[i]; if(L>1000000000LL) return -1; }
    vector<int64_t> s(330,0);
    for(int i=0;i<=k;i++) if(nu[i]){ int64_t m=nu[i]*(L/de[i]); const uint16_t *ci = i<n? others[i]:anchor; for(int j=0;j<55;j++) s[ci[j]]+=m; }
    for(int j=0;j<330;j++) if(s[j]) return -1;
  }
  return 0;
}
