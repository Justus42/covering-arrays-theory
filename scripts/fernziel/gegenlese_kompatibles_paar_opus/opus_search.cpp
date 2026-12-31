// Gegenlese (Opus) zu Dots "Inkompatible Sterne im Matrixprodukt: Ordnung 49".
// Unabhaengige Neuimplementierung, C++17, nur Standardbibliothek.
//  * eigene Matrixkodierung  e = a + p*b + p^2*c + p^3*d  fuer [[a,b],[c,d]]
//  * Koerper F_p[T] ueber ALLE T mit irreduziblem charakteristischem Polynom
//  * Andre-Spreizungen aus expliziter F_{p^2}-Arithmetik, Konjugation als x^p
//  * Karten durch Loesen des 4x4-Systems in eigener Basis der Achsen
//  * Doppelnebenklassen durch direkte Bahnbildung (f,g) -> f M g
//  * kanonische Form: regulaere Wirkung von H* x G0* / F_p* plus Stabilisator-
//    konjugation; Minimum ueber alle Gruppenelemente, die ein Listenelement auf I
//    schicken (unabhaengig von der Begegnungsreihenfolge)
//  * DD-Suche: Cliquensuche auf literalen 4x4-Determinanten der Differenzbloecke
//    [[A_j-A_v, A_k-A_v],[B_j-B_v, B_k-B_v]] (kein S_v-Quotient), Schranke =
//    Anzahl verschiedener Steigungen im Rest + Zeilen/Spaltenkapazitaet.
// Aufruf: opus_search p target simple|flow [all] [dotrows_file]
//  all: alle (q+1)q geordneten Markierungen statt Norm-1-Reduktion der ersten
//  nodd: nur Klassenbildung und Vergleich, keine DD-Suche
//  dd=K: DD-Suchziel K statt target (Positivkontrolle: Filter target, Suche K<target)
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <thread>
#include <atomic>
#include <mutex>
#include <vector>
#include <functional>
using namespace std;
static int p, q, SZ, NN; // NN: fester Nichtquadratrest
static inline int md(int x){ x%=p; return x<0?x+p:x; }
struct Mat{ int a,b,c,d; };
static inline int enc(const Mat&m){ return m.a + p*(m.b + p*(m.c + p*m.d)); }
static inline Mat decm(int e){ Mat m; m.a=e%p; e/=p; m.b=e%p; e/=p; m.c=e%p; e/=p; m.d=e%p; return m; }
static vector<uint16_t> MUL; static vector<int> INV, DET;
static inline int mul(int x,int y){ return MUL[(size_t)x*SZ+y]; }
static int powmod(int b,int e){ int r=1; b=md(b); while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1;} return r; }
static int invs(int x){ x=md(x); assert(x); return powmod(x,p-2); }

// ---- Koerper F_{p^2} = F_p[th], th^2 = NN, Elemente (u,v)=u+v th ----
struct Kel{ int u,v; };
static Kel kmul(Kel x,Kel y){ return { md(x.u*y.u + NN*x.v*y.v), md(x.u*y.v + x.v*y.u) }; }
static Kel kpow(Kel x,int e){ Kel r{1,0}; while(e){ if(e&1) r=kmul(r,x); x=kmul(x,x); e>>=1;} return r; }
static int knorm(Kel x){ Kel n=kmul(x,kpow(x,p)); assert(n.v==0); return n.u; }

// ---- 4x4 Rang / Loesen mod p ----
static int rank_rows(vector<vector<int>> a){
  int r=0, n=a.size(), m=a[0].size();
  for(int c=0;c<m&&r<n;c++){ int k=r; while(k<n&&!a[k][c]) k++; if(k==n) continue; swap(a[r],a[k]);
    int t=invs(a[r][c]); for(int &x:a[r]) x=x*t%p;
    for(int i=0;i<n;i++) if(i!=r&&a[i][c]){ int f=a[i][c]; for(int j=0;j<m;j++) a[i][j]=md(a[i][j]-f*a[r][j]); }
    r++; }
  return r;
}
static vector<vector<int>> inv4(vector<vector<int>> a){ // Spalten = Basisvektoren
  int n=4; vector<vector<int>> b(n,vector<int>(2*n,0));
  for(int i=0;i<n;i++){ for(int j=0;j<n;j++) b[i][j]=a[i][j]; b[i][n+i]=1; }
  for(int c=0;c<n;c++){ int k=c; while(k<n&&!b[k][c]) k++; assert(k<n); swap(b[c],b[k]); int t=invs(b[c][c]);
    for(int &x:b[c]) x=x*t%p; for(int i=0;i<n;i++) if(i!=c&&b[i][c]){ int f=b[i][c]; for(int j=0;j<2*n;j++) b[i][j]=md(b[i][j]-f*b[c][j]); } }
  vector<vector<int>> r(n,vector<int>(n)); for(int i=0;i<n;i++) for(int j=0;j<n;j++) r[i][j]=b[i][n+j]; return r;
}
typedef array<array<int,4>,2> Comp; // zwei Basisvektoren in F_p^4

int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: opus_search p target simple|flow [dotrows]\n"); return 2; }
  p=atoi(argv[1]); int target=atoi(argv[2]); bool flow=string(argv[3])=="flow"; assert(flow||string(argv[3])=="simple");
  int ddt=-1; bool allmarks=false, nodd=false; const char* dotfile=nullptr; for(int a=4;a<argc;a++){ if(string(argv[a])=="all") allmarks=true; else if(string(argv[a])=="nodd") nodd=true; else if(string(argv[a]).rfind("dd=",0)==0) ddt=atoi(argv[a]+3); else dotfile=argv[a]; } q=p*p; SZ=q*q;
  NN=0; for(int x=2;x<p;x++) if(powmod(x,(p-1)/2)==p-1){ NN=x; break; } assert(NN);
  MUL.resize((size_t)SZ*SZ); INV.assign(SZ,-1); DET.resize(SZ);
  for(int x=0;x<SZ;x++){ Mat A=decm(x); DET[x]=md(A.a*A.d-A.b*A.c); for(int y=0;y<SZ;y++){ Mat B=decm(y);
    MUL[(size_t)x*SZ+y]=enc({md(A.a*B.a+A.b*B.c),md(A.a*B.b+A.b*B.d),md(A.c*B.a+A.d*B.c),md(A.c*B.b+A.d*B.d)}); } }
  vector<int> GL; int I=enc({1,0,0,1});
  for(int x=0;x<SZ;x++) if(DET[x]){ GL.push_back(x); }
  for(int x:GL) for(int y:GL) if(mul(x,y)==I){ INV[x]=y; break; }
  printf("p %d nonsquare %d GL %zu marks %s\n",p,NN,GL.size(),allmarks?"all":"norm1-reduced");
  // ---- Koerper: F_p[T] fuer alle T mit irreduziblem char. Polynom ----
  vector<vector<int>> F; map<vector<int>,int> fidx;
  for(int t=0;t<SZ;t++){ Mat T=decm(t); int tr=md(T.a+T.d), de=md(T.a*T.d-T.b*T.c); int disc=md(tr*tr-4*de);
    if(disc==0 || powmod(disc,(p-1)/2)!=p-1) continue;
    vector<int> S; for(int u=0;u<p;u++) for(int v=0;v<p;v++) if(u||v){ Mat X={md(u+v*T.a),md(v*T.b),md(v*T.c),md(u+v*T.d)}; S.push_back(enc(X)); }
    sort(S.begin(),S.end()); if(!fidx.count(S)){ fidx[S]=F.size(); F.push_back(S); } }
  int nf=F.size(); assert(nf==p*(p-1)/2);
  for(auto&S:F){ for(int x:S) for(int y:S) assert(binary_search(S.begin(),S.end(),mul(x,y))); }
  vector<int> fieldOf(SZ,-1); // nichtskalare Elemente -> Koerper
  for(int f=0;f<nf;f++) for(int x:F[f]){ Mat X=decm(x); if(X.b||X.c||X.a!=X.d){ assert(fieldOf[x]<0); fieldOf[x]=f; } }
  auto conjF=[&](int T,int f){ int x=-1; for(int y:F[f]){ if(fieldOf[y]==f){ x=y; break; } } return fieldOf[mul(mul(T,x),INV[T])]; };
  // Satz MP numerisch: |H*G*| fuer alle Paare
  { int ok=0; for(int f=0;f<nf;f++) for(int g=0;g<nf;g++){ set<int> P; for(int x:F[f]) for(int y:F[g]) P.insert(mul(x,y));
      if(f==g) assert((int)P.size()==q-1); else assert((int)P.size()==(p-1)*(p+1)*(p+1)); ok++; }
    printf("fields %d  product sizes: equal pair q-1, distinct pair (p-1)(p+1)^2=%d, pairs %d\n",nf,(p-1)*(p+1)*(p+1),ok); }
  // projektive Vertreter je Koerper
  vector<vector<int>> prj(nf); for(int f=0;f<nf;f++){ set<int> R; for(int x:F[f]){ Mat X=decm(x); int s=X.a?X.a:(X.b?X.b:(X.c?X.c:X.d)); int t=invs(s);
      R.insert(enc({X.a*t%p,X.b*t%p,X.c*t%p,X.d*t%p})); } prj[f]=vector<int>(R.begin(),R.end()); assert((int)prj[f].size()==p+1); }
  // ---- Doppelnebenklassen je geordnetem Paar (f links, g rechts) ----
  int npair=nf*nf; vector<vector<int>> cid(npair), rowOf(npair), colOf(npair); vector<vector<int>> crep(npair), csize(npair);
  for(int f=0;f<nf;f++) for(int g=0;g<nf;g++){ int k=f*nf+g; cid[k].assign(SZ,-1); rowOf[k].assign(SZ,-1); colOf[k].assign(SZ,-1);
    for(int M:GL) if(cid[k][M]<0){ int id=crep[k].size(); crep[k].push_back(M); int cnt=0;
      for(int fx:F[f]) for(int gy:F[g]){ int Q=mul(mul(fx,M),gy); if(cid[k][Q]<0){ cid[k][Q]=id; cnt++; } else assert(cid[k][Q]==id); }
      csize[k].push_back(cnt); assert(cnt==q-1 || cnt==(p-1)*(p+1)*(p+1)); }
    for(int id=0;id<(int)crep[k].size();id++) if(csize[k][id]>q-1){ int M=crep[k][id];
      for(int r=0;r<=p;r++) for(int s=0;s<=p;s++) for(int t=1;t<p;t++){ int Q=mul(mul(prj[f][r],M),prj[g][s]); Mat X=decm(Q); Q=enc({X.a*t%p,X.b*t%p,X.c*t%p,X.d*t%p});
        assert(rowOf[k][Q]<0 || (rowOf[k][Q]==r && colOf[k][Q]==s)); rowOf[k][Q]=r; colOf[k][Q]=s; } }
  }
  // ---- Normalisierung (H,G) -> (Hrep,G0=0); alle T mit T G T^-1 = G0, T H T^-1 = Hrep ----
  map<pair<int,int>,pair<int,vector<int>>> normT;
  auto getNorm=[&](int H,int G)->pair<int,vector<int>>&{ auto key=make_pair(H,G); auto it=normT.find(key); if(it!=normT.end()) return it->second;
    int best=nf; vector<int> Ts; for(int T:GL) if(conjF(T,G)==0){ int h=conjF(T,H); if(h<best){ best=h; Ts.clear(); } if(h==best) Ts.push_back(T); }
    return normT[key]={best,Ts}; };
  // Zerlegung in H*G0*: x = h g -> (h^-1, g^-1)
  map<int,vector<pair<int,int>>> dcmp;
  auto getD=[&](int H)->vector<pair<int,int>>&{ auto it=dcmp.find(H); if(it!=dcmp.end()) return it->second; vector<pair<int,int>> D(SZ,{-1,-1});
    for(int h:F[H]) for(int g:F[0]){ int x=mul(h,g); if(D[x].first<0) D[x]={INV[h],INV[g]}; } return dcmp[H]=D; };
  auto canon=[&](int H,int G,const vector<int>&P)->vector<int>{ // P in H* G*
    auto &nt=getNorm(H,G); int hr=nt.first; auto &D=getD(hr); vector<int> best;
    for(int T:nt.second){ vector<int> PT; for(int x:P) PT.push_back(mul(mul(T,x),INV[T]));
      for(int x:PT){ auto hg=D[x]; assert(hg.first>=0); vector<int> im; for(int y:PT){ int z=mul(mul(hg.first,y),hg.second); assert(D[z].first>=0); im.push_back(z); }
        sort(im.begin(),im.end()); if(best.empty()||im<best) best=im; } }
    best.insert(best.begin(),hr); return best; };
  // ---- Spreizungen: 0, inf, y=c x (N(c) nicht in U), y=c x^p (N(c) in U) ----
  auto kv=[&](Kel x,Kel y){ return array<int,4>{x.u,x.v,y.u,y.v}; };
  int prim=0; for(int g=2;g<p;g++){ set<int>S; for(int k=0;k<p-1;k++) S.insert(powmod(g,k)); if((int)S.size()==p-1){ prim=g; break; } }
  vector<set<int>> types={{},{1}}; for(int d=1;d<=(p-1)/2;d++) types.push_back({1,powmod(prim,d)});
  // Vollstaendigkeit der Typen: jede Menge |U|<=2 ist Vielfaches (Ausgangsskalierung) eines Typs
  { int cnt=0; for(int a=0;a<p;a++) for(int b=a;b<p;b++){ set<int> U; if(a>0) U.insert(a); if(b>0&&b!=a) U.insert(b); if(a==0&&b>0) continue; cnt++;
      bool ok=false; for(int t=1;t<p;t++){ set<int> V; for(int u:U) V.insert(u*t%p); for(auto&T:types) if(T==V) ok=true; } assert(ok); }
    // a==0,b==0 -> {}, a>0,b==a -> {a}, a<b -> {a,b}
    printf("norm-class sets |U|<=2 checked %d, types %zu\n",cnt,types.size()); }
  map<vector<int>,int> orbitId; vector<vector<int>> orbits; vector<int> orbitCap;
  long long totalCharts=0, totalCases=0, totalPass=0;
  for(auto&U:types){
    vector<Comp> S; vector<Kel> cs;
    S.push_back({array<int,4>{0,0,1,0},array<int,4>{0,0,0,1}}); cs.push_back({-1,-1}); // inf
    for(int u=0;u<p;u++) for(int v=0;v<p;v++){ Kel c{u,v}; bool sw=(u||v)&&U.count(knorm(c));
      Kel e1{1,0}, e2{0,1}; Kel y1= sw? kmul(c,kpow(e1,p)) : kmul(c,e1); Kel y2= sw? kmul(c,kpow(e2,p)) : kmul(c,e2);
      S.push_back({kv(e1,y1),kv(e2,y2)}); cs.push_back(c); }
    assert((int)S.size()==q+1);
    // Spreizungstest: jeder Nichtnullvektor genau einmal
    { vector<int> hit(SZ,0); for(auto&C:S) for(int s=0;s<p;s++) for(int t=0;t<p;t++) if(s||t){ int e=0; for(int z=3;z>=0;z--) e=e*p+md(s*C[0][z]+t*C[1][z]); hit[e]++; }
      for(int e=1;e<SZ;e++) assert(hit[e]==1); }
    // Markierungen: erste Komponente 0, inf oder ein Vertreter je Normklasse (Norm-1-Skalierung), zweite beliebig
    vector<int> first; first.push_back(0); first.push_back(1); // inf=0, c=0 -> index 1
    for(int m=1;m<p;m++) for(int i=2;i<=q;i++) if(knorm(cs[i])==m){ first.push_back(i); break; }
    assert((int)first.size()==p+1);
    if(allmarks){ first.clear(); for(int i=0;i<=q;i++) first.push_back(i); }
    set<vector<int>> charts;
    for(int i:first) for(int j=0;j<=q;j++) if(j!=i){
      vector<vector<int>> B(4,vector<int>(4)); for(int r=0;r<4;r++){ B[r][0]=S[i][0][r]; B[r][1]=S[i][1][r]; B[r][2]=S[j][0][r]; B[r][3]=S[j][1][r]; }
      auto Bi=inv4(B); vector<int> C;
      for(int k=0;k<=q;k++) if(k!=i&&k!=j){ int co[2][4]; for(int v=0;v<2;v++) for(int r=0;r<4;r++){ int s=0; for(int z=0;z<4;z++) s+=Bi[r][z]*S[k][v][z]; co[v][r]=md(s); }
        int X=enc({co[0][0],co[1][0],co[0][1],co[1][1]}), Y=enc({co[0][2],co[1][2],co[0][3],co[1][3]}); assert(DET[X]&&DET[Y]); C.push_back(mul(Y,INV[X])); }
      sort(C.begin(),C.end()); for(size_t a=0;a<C.size();a++) for(size_t b=0;b<a;b++){ Mat x=decm(C[a]),y=decm(C[b]); assert(DET[enc({md(x.a-y.a),md(x.b-y.b),md(x.c-y.c),md(x.d-y.d)})]); }
      charts.insert(C); }
    long long cases=0, pass=0; int before=orbits.size();
    for(auto&C:charts) for(int f=0;f<nf;f++) for(int g=0;g<nf;g++){ int k=f*nf+g; int nc=crep[k].size();
      vector<vector<int>> hits(nc); for(int x:C) hits[cid[k][x]].push_back(x);
      for(int z=0;z<nc;z++) if(csize[k][z]>q-1){ cases++; auto &Hz=hits[z]; if((int)Hz.size()<target) continue;
        vector<int> r(p+1,0),s(p+1,0); for(int x:Hz){ r[rowOf[k][x]]++; s[colOf[k][x]]++; }
        int cr=0,cc=0; for(int t=0;t<=p;t++){ cr+=min(p-1,r[t]); cc+=min(p-1,s[t]); } int cap=min(cr,cc);
        if(flow && cap>=target){ // Zellkapazitaet p-2 (Wilson), Rand p-1: eigener Augmentierungsfluss
          vector<vector<int>> cell(p+1,vector<int>(p+1,0)); for(int x:Hz) cell[rowOf[k][x]][colOf[k][x]]++;
          int V=2*(p+1)+2, S0=V-2, T0=V-1; vector<vector<int>> c(V,vector<int>(V,0));
          for(int a=0;a<=p;a++){ c[S0][a]=p-1; c[p+1+a][T0]=p-1; for(int b=0;b<=p;b++) c[a][p+1+b]=min(cell[a][b],p-2); }
          int fl=0; for(;;){ vector<int> par(V,-1); par[S0]=S0; vector<int> st{S0}; while(!st.empty()&&par[T0]<0){ int u=st.back(); st.pop_back(); for(int w=0;w<V;w++) if(c[u][w]>0&&par[w]<0){ par[w]=u; st.push_back(w);} }
            if(par[T0]<0) break; int bn=1<<30; for(int w=T0;w!=S0;w=par[w]) bn=min(bn,c[par[w]][w]); for(int w=T0;w!=S0;w=par[w]){ c[par[w]][w]-=bn; c[w][par[w]]+=bn; } fl+=bn; }
          cap=min(cap,fl); }
        if(cap<target) continue; pass++;
        int M=crep[k][z], Mi=INV[M]; int H=conjF(Mi,f); // M^-1 F M
        if(H==g) { fprintf(stderr,"degenerate?\n"); abort(); }
        vector<int> P; for(int x:Hz) P.push_back(mul(Mi,x));
        auto key=canon(H,g,P); if(!orbitId.count(key)){ orbitId[key]=orbits.size(); orbits.push_back(key); orbitCap.push_back(cap); } } }
    printf("type"); for(int u:U) printf(" %d",u); printf(" charts %zu nondeg_cases %lld cap_pass %lld new_classes %d\n",charts.size(),cases,pass,(int)orbits.size()-before);
    totalCharts+=charts.size(); totalCases+=cases; totalPass+=pass; }
  printf("total charts %lld nondeg_cases %lld cap_pass %lld classes %zu\n",totalCharts,totalCases,totalPass,orbits.size());
  // ---- Vergleich mit Dots Zeilen (falls angegeben) ----
  set<vector<int>> dotClasses; bool haveDot=false;
  if(dotfile){ ifstream in(dotfile); assert(in); string l; vector<vector<int>> DF; set<vector<int>> got; int rows=0;
    auto fromDot=[&](int x){ int a[4]; for(int i=3;i>=0;i--){ a[i]=x%p; x/=p; } return enc({a[0],a[1],a[2],a[3]}); };
    while(getline(in,l)){ if(l.empty()) continue; istringstream ss(l); if(l[0]=='F'){ string t; int i,v; ss>>t>>i; vector<int> S; while(ss>>v) S.push_back(fromDot(v)); sort(S.begin(),S.end()); assert(fidx.count(S)); DF.push_back({fidx[S]}); continue; }
      int h,cap,n; ss>>h>>cap>>n; vector<int> P(n); for(int&x:P){ ss>>x; x=fromDot(x); } rows++;
      got.insert(canon(DF[h][0],DF[0][0],P)); }
    set<vector<int>> mine(orbits.begin(),orbits.end());
    bool sub=includes(mine.begin(),mine.end(),got.begin(),got.end());
    printf("dot rows %d -> my classes %zu ; my classes %zu ; dot subset of mine %s ; equal %s\n",rows,got.size(),mine.size(),sub?"yes":"NO",got==mine?"yes":"NO");
    dotClasses=got; haveDot=true; }
  // ---- DD-Suche ----
  if(nodd) return 0;
  int filt=target; if(ddt>0) target=ddt;
  int nO=orbits.size(); vector<int> res(nO,-1); vector<long long> nodesOf(nO,0); vector<vector<pair<int,int>>> wit(nO);
  atomic<int> next(0);
  auto work=[&](){ for(;;){ int o=next++; if(o>=nO) break; auto&key=orbits[o]; int H=key[0];
    struct Cd{int A,B,s;}; vector<Cd> cd; vector<int> slopeStart;
    for(size_t i=1;i<key.size();i++){ int s=key[i]; slopeStart.push_back(cd.size()); int cnt=0;
      for(int A:F[0]){ int B=mul(s,A); if(binary_search(F[H].begin(),F[H].end(),B)){ cd.push_back({A,B,(int)i-1}); cnt++; } } assert(cnt==p-1); }
    int n=cd.size(), W=(n+63)/64;
    auto sub=[&](int x,int y){ Mat X=decm(x),Y=decm(y); return Mat{md(X.a-Y.a),md(X.b-Y.b),md(X.c-Y.c),md(X.d-Y.d)}; };
    vector<uint64_t> pairb((size_t)n*W,0);
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) if(i!=j && cd[i].s!=cd[j].s && cd[i].A!=cd[j].A && cd[i].B!=cd[j].B) pairb[(size_t)i*W+j/64]|=1ull<<(j%64);
    // literale Tripelpruefung: 4x4-Determinante der Differenzbloecke
    vector<uint64_t> trip((size_t)n*n*W,0);
    auto det4=[&](int m[4][4]){ int a[4][4]; for(int i=0;i<4;i++) for(int j=0;j<4;j++) a[i][j]=m[i][j]; int d=1;
      for(int c=0;c<4;c++){ int k=c; while(k<4&&!a[k][c]) k++; if(k==4) return 0; if(k!=c){ for(int j=0;j<4;j++) swap(a[k][j],a[c][j]); d=md(-d);} d=d*a[c][c]%p; int t=invs(a[c][c]);
        for(int i=c+1;i<4;i++) if(a[i][c]){ int f=a[i][c]*t%p; for(int j=c;j<4;j++) a[i][j]=md(a[i][j]-f*a[c][j]); } } return d; };
    for(int v=0;v<n;v++) for(int j=0;j<n;j++) if(j!=v && (pairb[(size_t)v*W+j/64]>>(j%64)&1)) for(int k=j+1;k<n;k++) if(k!=v && (pairb[(size_t)v*W+k/64]>>(k%64)&1) && (pairb[(size_t)j*W+k/64]>>(k%64)&1)){
      if(v>j) continue; // nur v<j<k berechnen, dann symmetrisch eintragen
      Mat a1=sub(cd[j].A,cd[v].A), a2=sub(cd[k].A,cd[v].A), b1=sub(cd[j].B,cd[v].B), b2=sub(cd[k].B,cd[v].B);
      int m[4][4]={{a1.a,a1.b,a2.a,a2.b},{a1.c,a1.d,a2.c,a2.d},{b1.a,b1.b,b2.a,b2.b},{b1.c,b1.d,b2.c,b2.d}};
      if(det4(m)){ int t3[3]={v,j,k}; for(int x=0;x<3;x++) for(int y=0;y<3;y++) if(x!=y){ int z=3-x-y; trip[((size_t)t3[x]*n+t3[y])*W+t3[z]/64]|=1ull<<(t3[z]%64); } } }
    long long nodes=0; vector<int> chosen; bool found=false; vector<int> wbest;
    // P: zulaessige Fortsetzungen (alle Paare/Tripel mit chosen geprueft), nur Steigungen > letzte
    function<void(vector<uint64_t>&)> rec=[&](vector<uint64_t>&P){ nodes++; if(found) return;
      if((int)chosen.size()==target){ found=true; wbest=chosen; return; }
      // Schranke: verschiedene Steigungen und Zeilen-/Spaltenkapazitaet im Rest
      vector<char> sl(key.size(),0); int ds=0; for(int w=0;w<W;w++){ uint64_t x=P[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int i=w*64+b; if(!sl[cd[i].s]){ sl[cd[i].s]=1; ds++; } } }
      if((int)chosen.size()+ds<target) return;
      for(int w=0;w<W;w++){ uint64_t x=P[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; int v=w*64+b;
          vector<uint64_t> P2(W); bool any=false; for(int u=0;u<W;u++){ P2[u]=P[u]&pairb[(size_t)v*W+u]; }
          for(int c:chosen) for(int u=0;u<W;u++) P2[u]&=trip[((size_t)c*n+v)*W+u];
          // nur groessere Steigungen
          int st=cd[v].s+1<(int)slopeStart.size()?slopeStart[cd[v].s+1]:n; for(int u=0;u<W;u++){ int lo=u*64; if(lo+64<=st) P2[u]=0; else if(lo<st) P2[u]&=~((1ull<<(st-lo))-1); if(P2[u]) any=true; }
          chosen.push_back(v); if(any||(int)chosen.size()==target) rec(P2); chosen.pop_back(); if(found) return; } } };
    for(int s0=0;s0+target<=(int)slopeStart.size() && !found;s0++){ int v=slopeStart[s0]; // erste Hebung fest (gemeinsame Skalierung)
      vector<uint64_t> P(W,0); int st=s0+1<(int)slopeStart.size()?slopeStart[s0+1]:n; for(int i=st;i<n;i++) if(pairb[(size_t)v*W+i/64]>>(i%64)&1) P[i/64]|=1ull<<(i%64);
      chosen={v}; rec(P); }
    nodesOf[o]=nodes; res[o]=found; if(found){ for(int i:wbest) wit[o].push_back({cd[i].A,cd[i].B}); } } };
  unsigned nt=max(1u,min(4u,thread::hardware_concurrency())); vector<thread> th; for(unsigned t=0;t<nt;t++) th.emplace_back(work); for(auto&t:th) t.join();
  long long nodes=0; int surv=0; for(int o=0;o<nO;o++){ nodes+=nodesOf[o]; if(res[o]) surv++; }
  printf("DD p %d filter %d target %d capacity %s classes %d survivors %d nodes %lld\n",p,filt,target,flow?"flow":"simple",nO,surv,nodes);
  // Ueberlebende: literaler 6x6-Rang aller Tripel inklusive der drei Achsen
  for(int o=0;o<nO;o++) if(res[o]){ vector<array<int,12>> sp; // L = Spalten (A x, B x, x)
      auto addAxis=[&](int r){ array<int,12> v{}; v[r]=1; v[6+r+1]=1; sp.push_back(v); };
      addAxis(0); addAxis(2); addAxis(4);
      for(auto&ab:wit[o]){ Mat A=decm(ab.first),B=decm(ab.second); sp.push_back({A.a,A.c,B.a,B.c,1,0, A.b,A.d,B.b,B.d,0,1}); }
      int n=sp.size(), bad=0, tot=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) for(int k=j+1;k<n;k++){ vector<vector<int>> R; for(int t:{i,j,k}){ R.push_back(vector<int>(sp[t].begin(),sp[t].begin()+6)); R.push_back(vector<int>(sp[t].begin()+6,sp[t].end())); }
        tot++; if(rank_rows(R)!=6) bad++; }
      printf("survivor class %d H %d slopes %zu in_dot_rows %s: literal spaces %d, triples %d, non-direct %d, witness",o,orbits[o][0],orbits[o].size()-1,haveDot?(dotClasses.count(orbits[o])?"yes":"NO"):"-",n,tot,bad);
      for(auto&ab:wit[o]) printf(" (%d,%d)",ab.first,ab.second); printf("\n"); }
  return 0;
}
