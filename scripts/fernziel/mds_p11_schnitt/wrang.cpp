// wrang.cpp – W-Rangtest je Ankerbahn k (Schwelle k, Nr. 429): Liegt fuer ein t die Ankerspalte
// ausserhalb des Q-Spanns aller zulaessigen Fremdspalten in W, so ist k in keinem Rang
// minimaler Anker. Schritt 1: Vortest modulo 2^31-1 (Abbruch bei Rang 276 = 330 - 54).
// Schritt 2: Q-Zertifikat mit cert.h (nur ein belegter Ausschluss zaehlt).
#include "decomp.h"
#include "cert.h"
static int K; static V A_,B_;
static inline bool okl(int l){ return l==0 || ORBORTH[l] || l>=K; }
// schneller Vortest: 1 = Anker ausserhalb des Spanns modulo CP
static int quick(const vector<array<uint16_t,55>>&cols, const uint16_t*anc){
  vector<vector<int64_t>> piv(330); int rank=0; vector<int64_t> v(330);
  auto reduce=[&](void)->int{ for(int i=0;i<330;i++) if(v[i]){ if(piv[i].empty()) return i; int64_t f=CP-v[i]; auto&p=piv[i]; for(int j=i;j<330;j++) if(p[j]) v[j]=(v[j]+cmul(f,p[j]))%CP; } return -1; };
  for(auto&c:cols){ fill(v.begin(),v.end(),0); for(int j=0;j<55;j++) v[c[j]]=1; int r=reduce(); if(r<0) continue;
    int64_t iv=cinv(v[r]); for(int j=r;j<330;j++) v[j]=cmul(v[j],iv); piv[r]=v; if(++rank>=276) return 0; }
  fill(v.begin(),v.end(),0); for(int j=0;j<55;j++) v[anc[j]]=1; return reduce()>=0; }
int main(int argc,char**argv){ init_inv(); init_orbits(); for(int i=0;i<11;i++) A_[i]=i;
  for(int ai=1;ai<argc;ai++){ K=atoi(argv[ai]); B_=ORBREP[K]; int res=0, tk=-1; string st;
    for(int t=1;t<=10 && !res;t++){ V w; for(int i=0;i<11;i++) w[i]=(A_[i]+t*B_[i])%11; auto d=decompose(w);
      array<uint16_t,55> ar; bool ha=false; vector<array<uint16_t,55>> cols;
      for(auto&p:d){ const V&x=p.first,&y=p.second; array<uint16_t,55> r; colrows(x,y,r.data());
        bool isA=(pnorm(x)==A_&&pnorm(y)==pnorm(B_))||(pnorm(y)==A_&&pnorm(x)==pnorm(B_));
        if(isA){ar=r;ha=true;continue;}
        if(!(okl(pairorb(A_,x))&&okl(pairorb(A_,y))&&okl(pairorb(B_,x))&&okl(pairorb(B_,y))&&okl(pairorb(x,y)))) continue;
        cols.push_back(r); }
      assert(ha);
      if(quick(cols,ar.data())){ vector<const uint16_t*> oth; for(auto&c:cols) oth.push_back(c.data()); int c=anchor_cert(oth,ar.data());
        if(c==1){ res=1; tk=t; st="zertifikat"; } else if(c==-1){ st+="t"+to_string(t)+":ohnezert "; } else st+="t"+to_string(t)+":Qspann ";
        if(!res) continue; printf("k %d faellt t=%d spalten %zu (%s)\n",K,tk,cols.size(),st.c_str()); }
    }
    if(!res) printf("k %d bleibt %s\n",K,st.c_str()); fflush(stdout); }
}
