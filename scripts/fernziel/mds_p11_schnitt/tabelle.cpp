// tabelle.cpp – Tabelle fuer den W-Fixpunkt: je nichtorthogonaler Paarbahn m (Paar a = id,
// b = Bahnvertreter) und Ziel a + t b alle Fremdspalten (x, y) mit der Maske der Ankerzeilen
// (Bit D gesetzt, wenn die Spalte die Ankerzeile zu D trifft) und den Bahnen der fuenf
// Teilpaare (x,y),(a,x),(a,y),(b,x),(b,y) (0xFFFF = orthogonal oder gleich). Ausgabe: Binaerdatei.
#include "decomp.h"
int main(int argc,char**argv){ (void)argc; init_inv(); init_orbits();
  int NO=ORBREP.size(); FILE*f=fopen(argv[1],"wb"); long long totc=0, totm=0;
  V a; for(int i=0;i<11;i++) a[i]=i;
  for(int m=1;m<NO;m++){ if(ORBORTH[m]) continue;
    V b=ORBREP[m]; fwrite(&m,4,1,f);
    for(int t=1;t<=10;t++){ V w; for(int i=0;i<11;i++) w[i]=(a[i]+t*b[i])%11; auto d=decompose(w);
      uint16_t ar[55]; bool ha=false; vector<array<uint16_t,55>> R; vector<array<uint16_t,5>> O;
      for(auto&p:d){ const V&x=p.first,&y=p.second; array<uint16_t,55> r; colrows(x,y,r.data());
        bool isA=(pnorm(x)==a&&pnorm(y)==pnorm(b))||(pnorm(y)==a&&pnorm(x)==pnorm(b));
        if(isA){memcpy(ar,r.data(),sizeof ar); ha=true; continue;}
        array<uint16_t,5> o; V xx[5][2]={{x,y},{a,x},{a,y},{b,x},{b,y}};
        for(int q=0;q<5;q++){ const V&u=xx[q][0],&v=xx[q][1]; if(pnorm(u)==pnorm(v)){o[q]=0xFFFF;continue;} int l=pairorb(u,v); o[q]=(l==0||ORBORTH[l])?0xFFFF:l; }
        R.push_back(r); O.push_back(o); }
      assert(ha); vector<uint64_t> M; vector<array<uint16_t,5>> OO;
      for(size_t i=0;i<R.size();i++){ uint64_t mk=0; for(int j=0;j<55;j++) if(R[i][j]==ar[j]) mk|=1ULL<<j; if(mk){M.push_back(mk);OO.push_back(O[i]);} }
      int n=M.size(); fwrite(&n,4,1,f); for(int i=0;i<n;i++){ fwrite(&M[i],8,1,f); fwrite(OO[i].data(),2,5,f);} totc+=R.size(); totm+=n; }
  }
  fclose(f); printf("spalten %lld mit_maske %lld\n",totc,totm); }
