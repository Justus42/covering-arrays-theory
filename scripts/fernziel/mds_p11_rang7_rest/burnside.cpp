// Groesse der Restklasse je Ankerbahn: Zahl der Siebenerraeume U ⊇ L = <a,b>
// (gleich Zahl der Zweierraeume in L^⊥, dim 7) und Zahl ihrer Bahnen unter
// Stab({a,b}) (Burnside). Fuer Anker mit Zentrum c zusaetzlich die Raeume
// U ⊇ O(c) (Teil (a), Nr. 438), Zweierraeume in O(c)^⊥ (dim 4).
// Kontrolle: Fixpunktformel gegen direkte Zaehlung aller 16 226 Zweierraeume
// von O(c)^⊥ fuer jedes Gruppenelement.
#include "common.h"
typedef vector<vector<int>> Mat;
static int rankm(Mat A){ int r=0, n=A.size(), m=n?A[0].size():0; for(int c=0;c<m&&r<n;c++){ int p=-1; for(int i=r;i<n;i++) if(A[i][c]){p=i;break;} if(p<0) continue; swap(A[p],A[r]); int iv=INV[A[r][c]]; for(int j=0;j<m;j++) A[r][j]=A[r][j]*iv%11; for(int i=0;i<n;i++) if(i!=r && A[i][c]){ int f=A[i][c]; for(int j=0;j<m;j++) A[i][j]=md(A[i][j]-f*A[r][j]); } r++; } return r; }
static Mat mul(const Mat&A,const Mat&B){ int n=A.size(); Mat C(n,vector<int>(n,0)); for(int i=0;i<n;i++) for(int k=0;k<n;k++) if(A[i][k]) for(int j=0;j<n;j++) C[i][j]=(C[i][j]+A[i][k]*B[k][j])%11; return C; }
typedef unsigned __int128 u128;
static u128 Gi(int m,int j){ u128 num=1,den=1; for(int i=0;i<j;i++){ u128 a=1; for(int e=0;e<m-i;e++) a*=11; num*=a-1; u128 b=1; for(int e=0;e<i+1;e++) b*=11; den*=b-1; } return num/den; }
static u128 p11(int e){ u128 a=1; while(e--) a*=11; return a; }
// Zahl der T-invarianten Zweierraeume (T halbeinfach, Ordnung teilerfremd zu 11)
static u128 fix2(const Mat &M){ int n=M.size(); vector<int> ml(11,0);
  for(int l=1;l<11;l++){ Mat A=M; for(int i=0;i<n;i++) A[i][i]=md(A[i][i]-l); ml[l]=n-rankm(A); }
  u128 f=0; for(int l=1;l<11;l++) f+=Gi(ml[l],2);
  for(int l=1;l<11;l++) for(int m=l+1;m<11;m++) f+=Gi(ml[l],1)*Gi(ml[m],1);
  for(int p=0;p<11;p++) for(int q=1;q<11;q++){ bool irr=true; for(int x=0;x<11;x++) if((x*x+p*x+q)%11==0) irr=false; if(!irr) continue;
    Mat A=mul(M,M); for(int i=0;i<n;i++) for(int j=0;j<n;j++) A[i][j]=(A[i][j]+p*M[i][j]+(i==j?q:0))%11; int k=n-rankm(A); assert(k%2==0); f+=(p11(2*(k/2))-1)/120; }
  return f; }
static string s128(u128 x){ if(!x) return "0"; string s; while(x){ s+=char('0'+x%10); x/=10;} reverse(s.begin(),s.end()); return s; }
// W-Koordinaten: x mit x0=0, Summe 0; Koordinaten x1..x9
static V canon(const V&x){ V y; for(int i=0;i<11;i++) y[i]=md(x[i]-x[0]); return y; }
// Basis des Orthogonalraums von gens in W (als 11-Vektoren mit x0=0, Summe 0)
static vector<V> perp(const vector<V>&gens){ // Unbekannte x1..x10, Gleichungen: Summe, gens
  Mat A; { vector<int> r(10,1); A.push_back(r);} for(auto&g:gens){ vector<int> r(10); for(int i=1;i<11;i++) r[i-1]=g[i]; A.push_back(r);} // g.x = sum g_i x_i (x0=0)
  // Kern berechnen
  int n=A.size(), m=10; vector<int> pc; int r=0; for(int c=0;c<m&&r<n;c++){ int p=-1; for(int i=r;i<n;i++) if(A[i][c]){p=i;break;} if(p<0) continue; swap(A[p],A[r]); int iv=INV[A[r][c]]; for(int j=0;j<m;j++) A[r][j]=A[r][j]*iv%11; for(int i=0;i<n;i++) if(i!=r&&A[i][c]){int f=A[i][c]; for(int j=0;j<m;j++) A[i][j]=md(A[i][j]-f*A[r][j]);} pc.push_back(c); r++; }
  vector<V> B; for(int c=0;c<m;c++){ if(find(pc.begin(),pc.end(),c)!=pc.end()) continue; V x{}; x[c+1]=1; for(int i=0;i<r;i++) x[pc[i]+1]=md(-A[i][c]); B.push_back(x);} return B; }
// Matrix der Wirkung x -> x∘s^{-1} auf dem Raum mit Basis B (Koordinaten durch Loesen)
static Mat action(const vector<V>&B, const int *s){ int d=B.size(); Mat M(d,vector<int>(d,0));
  for(int j=0;j<d;j++){ V y; for(int i=0;i<11;i++) y[s[i]]=B[j][i]; y=canon(y);
    // loese y = sum c_i B_i (ueberbestimmt, exakt loesbar)
    Mat A(11,vector<int>(d+1)); for(int i=0;i<11;i++){ for(int k=0;k<d;k++) A[i][k]=B[k][i]; A[i][d]=y[i]; }
    int r=0; vector<int> pc; for(int c=0;c<d;c++){ int p=-1; for(int i=r;i<11;i++) if(A[i][c]){p=i;break;} assert(p>=0); swap(A[p],A[r]); int iv=INV[A[r][c]]; for(int q=0;q<=d;q++) A[r][q]=A[r][q]*iv%11; for(int i=0;i<11;i++) if(i!=r&&A[i][c]){int f=A[i][c]; for(int q=0;q<=d;q++) A[i][q]=md(A[i][q]-f*A[r][q]);} r++; }
    for(int i=d;i<11;i++) assert(A[i][d]==0);
    for(int i=0;i<d;i++) M[i][j]=A[i][d]; }
  return M; }
static bool sameproj(const V&x,const V&y){ return pnorm(x)==pnorm(y); }
int main(){ init_inv(); init_orbits(); V a; for(int i=0;i<11;i++) a[i]=i;
  printf("Restklasse je nichtorthogonaler Ankerbahn: k b Zentrum |Stab| Raeume(U⊇L) Bahnen(U⊇L) Raeume(U⊇O) Bahnen(U⊇O) Rest-Raeume Rest-Bahnen\n");
  u128 TR=0, TB=0, TO=0, TOB=0; int checks=0, ord11=0;
  for(size_t k=1;k<ORBREP.size();k++){ if(ORBORTH[k]) continue; V b=ORBREP[k]; int c=center(b);
    // Stabilisator: s mit {a∘s, b∘s} = {a, b} projektiv; s in AGL(1,11) oder s = affines Bild von b
    vector<array<int,11>> St;
    for(int al=1;al<11;al++) for(int be=0;be<11;be++) for(int cs=0;cs<2;cs++){ array<int,11> s; V as,bs; for(int i=0;i<11;i++) s[i]= cs==0 ? (al*i+be)%11 : (al*b[i]+be)%11; 
      for(int i=0;i<11;i++){ as[i]=a[s[i]]; bs[i]=b[s[i]]; }
      if((sameproj(as,a)&&sameproj(bs,b))||(sameproj(as,b)&&sameproj(bs,a))) St.push_back(s); }
    // Ordnung pruefen (teilerfremd zu 11)
    for(auto &s:St){ int o=1; array<int,11> p=s; while(true){ bool id=true; for(int i=0;i<11;i++) if(p[i]!=i) id=false; if(id) break; array<int,11> q; for(int i=0;i<11;i++) q[i]=s[p[i]]; p=q; o++; } if(o%11==0) ord11++; }
    vector<V> BL=perp({a,b}); assert(BL.size()==7);
    u128 sumL=0; for(auto&s:St) sumL+=fix2(action(BL,s.data()));
    assert(sumL%St.size()==0);
    u128 nL=Gi(7,2), oL=sumL/St.size(), nO=0, oO=0;
    if(c>=0){ // O(c)-Raum: Basis aus Definition; O^⊥ = gerade Formen
      vector<V> gensO; // O = {x: x_{c+i}+x_{c-i}=2x_c}; O^⊥ in W: Orthogonalraum von O
      // Basis von O: Loesungsraum; wir nehmen perp der geraden Erzeuger
      vector<V> ev; for(int i=1;i<=5;i++){ V h{}; h[(c+i)%11]=1; h[(c+11-i)%11]=1; h[c]=md(-2); ev.push_back(h);} // x.h = x_{c+i}+x_{c-i}-2x_c
      vector<V> BO=perp(ev); assert(BO.size()==5); // O selbst (in W)
      assert(dot(a,a)==0); for(auto &v:BO){} 
      vector<V> BOp=perp(BO); assert(BOp.size()==4);
      // a,b in O pruefen
      for(auto &h:ev){ assert(dot(a,h)==0 && dot(b,h)==0); }
      u128 sumO=0; for(auto&s:St){ Mat M=action(BOp,s.data()); u128 f=fix2(M); sumO+=f;
        // direkte Kontrolle: alle Zweierraeume von F^4 (Basis BOp) auf Invarianz pruefen
        long long cnt=0; for(int i=1;i<14641;i++){ int u[4]={i/1331,i/121%11,i/11%11,i%11}; int lu=0; while(!u[lu]) lu++; if(u[lu]!=1) continue;
          for(int j=1;j<14641;j++){ int v[4]={j/1331,j/121%11,j/11%11,j%11}; int lv=0; while(!v[lv]) lv++; if(v[lv]!=1||lv<=lu||u[lv]) continue; // RREF: Pivots lu<lv, u[lv]=0
            // Invarianz: M u, M v in <u,v>
            bool inv=true; for(int w=0;w<2&&inv;w++){ int *x= w?v:u; int y[4]; for(int r=0;r<4;r++){ y[r]=0; for(int q=0;q<4;q++) y[r]+=M[r][q]*x[q]; y[r]%=11; }
              int cu=y[lu], cv=md(y[lv]-cu*u[lv]); for(int r=0;r<4;r++) if(md(y[r]-cu*u[r]-cv*v[r])) inv=false; }
            if(inv) cnt++; } }
        assert((u128)cnt==f); checks++; }
      assert(sumO%St.size()==0); nO=Gi(4,2); oO=sumO/St.size(); }
    TR+=nL-nO; TB+=oL-oO; TO+=nO; TOB+=oO;
    printf("%zu %s %d %zu %s %s %s %s %s %s\n",k,str(b).c_str(),c,St.size(),s128(nL).c_str(),s128(oL).c_str(),s128(nO).c_str(),s128(oO).c_str(),s128(nL-nO).c_str(),s128(oL-oO).c_str());
  }
  printf("Summe: Rest-Raeume %s Rest-Bahnen %s; durch (a) erledigt: Raeume %s Bahnen %s\n",s128(TR).c_str(),s128(TB).c_str(),s128(TO).c_str(),s128(TOB).c_str());
  printf("Kontrolle Fixpunktformel gegen direkte Zaehlung in O^perp: %d Gruppenelemente gleich; Elemente mit 11 | Ordnung: %d\n",checks,ord11);
}
