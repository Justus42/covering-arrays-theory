// r7plus.cpp – rang7.cpp (../mds_p11_rang7_rest) mit Lemma R+ und Schwellenwahl, nur fuer Messungen.
// Aenderungen gegenueber rang7.cpp:
//   THR (Umgebung, Standard k): Zulaessigkeit "Bahn >= THR" statt ">= k" (THR = 1: alle Paare zulaessig).
//   EXTRA (Umgebung, Bitmaske, Standard 0 = rang7.cpp):
//     1  Zeilen der Paare (a,x),(a,y),(b,x),(b,y) fuer jedes Rahmenpaar (x,y)  (Lemma Z+, Ziel keine Permutation)
//     2  Zeilen der Kreuzpaare zwischen Rahmenpunkten verschiedener Stufen
//     4  neue Rahmenzeilen nur mit Spalten, die gegen alle bekannten aktiven Punkte zulaessig sind
//     8  vorhandene Zeilen nach jedem Rahmenschritt gegen die neuen Punkte nachfiltern
//   Ziele w, die selbst Permutationen sind, werden in allen Zeilenlisten uebersprungen (Lemma Z+ braucht w inaktiv).
// Ausschlussgueltigkeit wie rang7.cpp; die Zusatzzeilen sind notwendige Bedingungen (Lemma Z+, R+).
// rang7.cpp – Rang 7 im Halbkreuzproblem bei p = 11, Restklasse ohne Zentrum.
// Fuer einen nichtorthogonalen Anker k (Paar a = id, b = Bahnvertreter, L = <a,b>)
// werden alle Siebenerraeume U ⊇ L aufgezaehlt, in denen jede der 550 Zeilen
// (t = 1..10, D) des Systems Mz = 0 (Nr. 429) zur Zielsumme a + t b neben der
// Ankerspalte eine zulaessige Spalte in U hat (sonst z_Anker = 0, Widerspruch).
// Zulaessig: alle fuenf Teilpaare orthogonal oder von Bahn >= k (Bahnminimalitaet).
// Rahmenstufe (Tiefe < FR): Verzweigung ueber die Spalten der seltensten Zeile;
//   die Zeilensumme 0 erzwingt eine weitere Spalte mit z != 0, also ein aktives
//   Paar (x,y) in U; dessen eigene 550 Zeilen (Ziele x + s y) gelten dann ebenfalls.
// Danach exakte Partition ueber Bilder modulo R; bei dim R = 4 Schnitt in PG(2,11).
// Jeder gefundene Raum: Rangtest der Ankerspalte fuer t = 1..10 mit Q-Zertifikat.
// Rahmenstufe: Ueberdeckung, keine Partition (ein Raum kann mehrfach erreicht werden).
// Modi:  lauf k FR | schaetz k FR proben | kontrolle k FR [anzahl] | beispiel k FR h g
#include "decomp.h"
#include "quot.h"
#include "cert.h"
#include <unordered_map>
#include <map>
#include <bitset>
typedef array<int8_t,7> P7;
struct ColT { array<uint16_t,55> r; int pid; V x,y; };
static int K; static V A_, B_; static Quot Q;
static vector<P7> PTS; static unordered_map<uint32_t,int> PID;
static vector<ColT> COLS[11]; static array<uint16_t,55> AR[11];
struct Row { vector<int> pool; vector<pair<V,V>> cols; vector<int> colpid; };
static vector<Row> ROWS;
static long long NODES=0, LEAVES=0, KILLED=0, SURV=0, UNH=0, NOCERT=0, FRAMES=0;
static int FR=2, PROBE=0; static double WEIGHT=1, EST[6], ESTF=0, ESTL=0;
static unsigned long long RNG=88172645463325252ULL;
static unsigned rnd(){ RNG^=RNG<<13; RNG^=RNG>>7; RNG^=RNG<<17; return (unsigned)RNG; }
static map<long long,long long> KILLT; static vector<string> SURVL;
static int THR=-1; static inline bool okl(int l){ return l==0 || ORBORTH[l] || l>=THR; }
static int pidof(const V &x){ int q[7]; Q.phi(x,q); uint32_t key=pkey(q,7); if(!key) return -1; auto it=PID.find(key);
  if(it!=PID.end()) return it->second; P7 v; int j=0; while(!q[j]) j++; int f=INV[q[j]]; for(int i=0;i<7;i++) v[i]=q[i]*f%11;
  PID[key]=PTS.size(); PTS.push_back(v); return PTS.size()-1; }
struct Sub { int d=0; int8_t row[5][7]; int pc[5]; bool ispc[7]={0,0,0,0,0,0,0}; };
static inline void reduce(const Sub &S, int8_t *v){ for(int i=0;i<S.d;i++){ int c=v[S.pc[i]]; if(c){ for(int j=0;j<7;j++) v[j]=md(v[j]-c*S.row[i][j]); } } }
static bool addvec(Sub &S, const int8_t *v0){ int8_t v[7]; memcpy(v,v0,7); reduce(S,v); int p=0; while(p<7 && !v[p]) p++; if(p==7) return false;
  int f=INV[v[p]]; for(int j=0;j<7;j++) v[j]=v[j]*f%11;
  for(int i=0;i<S.d;i++){ int c=S.row[i][p]; if(c) for(int j=0;j<7;j++) S.row[i][j]=md(S.row[i][j]-c*v[j]); }
  memcpy(S.row[S.d],v,7); S.pc[S.d]=p; S.ispc[p]=true; S.d++; return true; }
static inline uint32_t rkey(const Sub &S, const int8_t *v0){ int8_t v[7]; memcpy(v,v0,7); reduce(S,v); int c[7],n=0; for(int j=0;j<7;j++) if(!S.ispc[j]) c[n++]=v[j]; return pkey(c,n); }
static bool TGT=false; static Sub P0;   // Zielmodus fuer Kontrollen: nur Aeste innerhalb P0
static bool inP0(const int8_t *v0){ int8_t v[7]; memcpy(v,v0,7); reduce(P0,v); for(int j=0;j<7;j++) if(v[j]) return false; return true; }
static vector<V> KNOWN; static int EXTRA=0;
static bool okknown(const V&u){ for(auto&k:KNOWN){ if(pnorm(k)==pnorm(u)) continue; if(!okl(pairorb(k,u))) return false;} return true; }
static inline uint64_t vkey(const V&n){ uint64_t k=0; for(int i=0;i<11;i++) k=k*11+n[i]; return k; }
static unordered_map<uint64_t,char> OKAB;                 // Zulaessigkeit gegen a, b (fest je Lauf)
static bool okAB(const V&n){ uint64_t k=vkey(n); auto it=OKAB.find(k); if(it!=OKAB.end()) return it->second;
  bool g=okl(pairorb(A_,n))&&okl(pairorb(B_,n)); OKAB[k]=g; return g; }
static int KGEN=0; static unordered_map<uint64_t,pair<int,char>> OKK;   // Zulaessigkeit gegen KNOWN (je Generation)
static bool okknownc(const V&n){ uint64_t k=vkey(n); auto it=OKK.find(k); if(it!=OKK.end() && it->second.first==KGEN) return it->second.second;
  bool g=okknown(n); OKK[k]={KGEN,(char)g}; return g; }
struct CC{ array<uint16_t,55> r; V u,v; int pid; };
static void pair_rows(const V &x, const V &y, vector<int> &out){
  V xn=pnorm(x), yn=pnorm(y);
  for(int s=1;s<=10;s++){ V w; for(int i=0;i<11;i++) w[i]=md(x[i]-x[0]+s*(y[i]-y[0])); if(isperm(w)) continue; auto d=decompose(w);
    array<uint16_t,55> ar; bool ha=false; vector<CC> cs;
    for(auto &p:d){ const V&u=p.first,&v=p.second; V un=pnorm(u), vn=pnorm(v);
      if((un==xn && vn==yn)||(un==yn&&vn==xn)){ colrows(u,v,ar.data()); ha=true; continue; }
      if(!okAB(un)||!okAB(vn)) continue;
      if(!(okl(pairorb(u,v))&&okl(pairorb(x,u))&&okl(pairorb(x,v))&&okl(pairorb(y,u))&&okl(pairorb(y,v)))) continue;
      if((EXTRA&4)&&!(okknownc(un)&&okknownc(vn))) continue;
      CC c; colrows(u,v,c.r.data()); c.u=u; c.v=v; c.pid=pidof(u); cs.push_back(c); }
    assert(ha);
    for(int j=0;j<55;j++){ Row R; bool autoc=false;
      for(auto &c:cs) if(c.r[j]==ar[j]){ if(c.pid<0){autoc=true;break;} R.pool.push_back(c.pid); R.cols.push_back({c.u,c.v}); R.colpid.push_back(c.pid);}
      if(autoc) continue;
      sort(R.pool.begin(),R.pool.end()); R.pool.erase(unique(R.pool.begin(),R.pool.end()),R.pool.end());
      out.push_back(ROWS.size()); ROWS.push_back(R); }
  }
}
static int leaf_test(const Sub &S){
  for(int t=1;t<=10;t++){
    vector<const uint16_t*> oth;
    for(auto &c:COLS[t]){ int8_t v[7]; memcpy(v,PTS[c.pid].data(),7); reduce(S,v); bool z=true; for(int j=0;j<7;j++) if(v[j]) {z=false;break;} if(z) oth.push_back(c.r.data()); }
    int cnt[330]={}; for(auto p:oth) for(int j=0;j<55;j++) cnt[p[j]]++;
    bool single=false; for(int j=0;j<55;j++) if(!cnt[AR[t][j]]) single=true;
    if(single){ KILLT[t*1000]++; return 1; }
    int r=anchor_cert(oth,AR[t].data());
    if(r==1){ KILLT[t]++; return 1; }
    if(r==-1) NOCERT++;
  }
  return 0;
}
static string subs(const Sub &S){ string s; for(int i=0;i<S.d;i++){ for(int j=0;j<7;j++) s+="0123456789A"[S.row[i][j]]; s+=i+1<S.d?",":""; } return s; }
static void leaf(const Sub &S){ LEAVES++; if(PROBE){ ESTL+=WEIGHT; return; } if(leaf_test(S)) KILLED++; else { SURV++; SURVL.push_back(subs(S)); } }
static vector<uint32_t> RK; static vector<int> RKG; static int GEN=0;
static inline bool bysize(int a,int b){ size_t sa=ROWS[a].pool.size(), sb=ROWS[b].pool.size(); return sa<sb || (sa==sb && a<b); }
static void search(const Sub &S, vector<P7> forb, const vector<int> &L, int depth){
  NODES++; if(PROBE) EST[S.d]+=WEIGHT;
  for(auto &f:forb) if(!rkey(S,f.data())) return;           // R enthaelt einen verbotenen Punkt
  int gen=++GEN; if(RK.size()<PTS.size()){ RK.resize(PTS.size()); RKG.resize(PTS.size(),0); }
  auto key=[&](int pid)->uint32_t{ if(RKG[pid]==gen) return RK[pid]; RKG[pid]=gen; return RK[pid]=rkey(S,PTS[pid].data()); };
  vector<uint32_t> fk; for(auto &f:forb) fk.push_back(rkey(S,f.data())); sort(fk.begin(),fk.end());
  auto isforb=[&](uint32_t k){ return binary_search(fk.begin(),fk.end(),k); };
  if(S.d==4){
    static int idx[1331]; static bool init=false; static vector<uint32_t> keys;
    if(!init){ init=true; for(int i=0;i<1331;i++) idx[i]=-1; for(int x=0;x<1331;x++){ int c[3]={x/121,x/11%11,x%11}; uint32_t k=pkey(c,3); if(k && idx[k]<0){ idx[k]=keys.size(); keys.push_back(k);} } assert(keys.size()==133); }
    bitset<133> all; all.set(); for(uint32_t f:fk) if(f) all.reset(idx[f]);
    for(int r:L){ bitset<133> b; bool cov=false; for(int p:ROWS[r].pool){ uint32_t k=key(p); if(!k){cov=true;break;} b.set(idx[k]); } if(cov) continue; all&=b; if(all.none()) return; }
    for(int i=0;i<133;i++) if(all[i]){ uint32_t k=keys[i]; int c[3]={(int)(k/121),(int)(k/11%11),(int)(k%11)};
      int8_t v[7]={0,0,0,0,0,0,0}; int n=0; for(int j=0;j<7;j++) if(!S.ispc[j]) v[j]=c[n++];
      if(TGT && !inP0(v)) continue;
      Sub T=S; bool ok=addvec(T,v); assert(ok); leaf(T); }
    return;
  }
  // Zeilen nach Poolgroesse; Abbruch, sobald keine Zeile weniger Bilder haben kann
  vector<int> NL; NL.reserve(L.size()); int best=-1; size_t bs=SIZE_MAX, i=0; vector<uint32_t> seen;
  for(;i<L.size();i++){ int r=L[i]; if(ROWS[r].pool.size()>=bs) break;
    seen.clear(); bool cov=false; for(int p:ROWS[r].pool){ uint32_t k=key(p); if(!k){cov=true;break;} if(!isforb(k)) seen.push_back(k);} if(cov) continue;
    sort(seen.begin(),seen.end()); size_t c=unique(seen.begin(),seen.end())-seen.begin(); if(c==0) return;
    if(c<bs){ bs=c; best=r; } NL.push_back(r); }
  for(;i<L.size();i++) NL.push_back(L[i]);
  if(best<0){                                                // alle Zeilen schon durch R gedeckt
    if(TGT){ for(auto &f:forb) if(inP0(f.data())) return; leaf(P0); return; }   // Kontrolle: einziger Raum ist P0
    UNH++; printf("  UNHANDLED d=%d %s\n",S.d,subs(S).c_str()); return; }
  if(depth<FR){
    Row R=ROWS[best];
    vector<size_t> ch; for(size_t j=0;j<R.cols.size();j++){ uint32_t k=key(R.colpid[j]); if(k && !isforb(k) && (!TGT || inP0(PTS[R.colpid[j]].data()))) ch.push_back(j);}
    double w0=WEIGHT; size_t nch=ch.size();
    if(PROBE){ if(ch.empty()) return; size_t j=ch[rnd()%ch.size()]; ch.assign(1,j); }
    for(size_t j:ch){ FRAMES++; if(PROBE){ WEIGHT=w0*nch; ESTF+=w0*nch; }
      Sub T=S; bool ok=addvec(T,PTS[R.colpid[j]].data()); assert(ok);
      size_t before=ROWS.size(); vector<int> add; const V&fx=R.cols[j].first,&fy=R.cols[j].second;
      size_t kb=KNOWN.size();
      if(EXTRA){ vector<V> prev=KNOWN; KNOWN.push_back(fx); KNOWN.push_back(fy); KGEN++; pair_rows(fx,fy,add);
        for(size_t qi=0;qi<prev.size();qi++){ if(qi>=2 && !(EXTRA&2)) continue; if(qi<2 && !(EXTRA&1)) continue; pair_rows(prev[qi],fx,add); pair_rows(prev[qi],fy,add);} }
      else pair_rows(fx,fy,add);
      vector<int> NLF=NL;
      if(EXTRA&8){ // alle vorhandenen Zeilen gegen die neuen aktiven Punkte fx, fy filtern
        unordered_map<uint64_t,char> cache; auto keyv=[](const V&u){ V n=pnorm(u); uint64_t k=0; for(int i=0;i<11;i++) k=k*11+n[i]; return k; };
        auto good=[&](const V&u)->bool{ uint64_t kk=keyv(u); auto it=cache.find(kk); if(it!=cache.end()) return it->second;
          bool g=okl(pairorb(fx,u))&&okl(pairorb(fy,u)); cache[kk]=g; return g; };
        for(auto &r:NLF){ const Row &R0=ROWS[r]; Row Rn; bool ch=false;
          for(size_t c=0;c<R0.cols.size();c++){ if(good(R0.cols[c].first)&&good(R0.cols[c].second)){ Rn.cols.push_back(R0.cols[c]); Rn.colpid.push_back(R0.colpid[c]); } else ch=true; }
          if(!ch) continue; Rn.pool=Rn.colpid; sort(Rn.pool.begin(),Rn.pool.end()); Rn.pool.erase(unique(Rn.pool.begin(),Rn.pool.end()),Rn.pool.end());
          r=ROWS.size(); ROWS.push_back(Rn); }
        sort(NLF.begin(),NLF.end(),bysize); }
      sort(add.begin(),add.end(),bysize); vector<int> M(NLF.size()+add.size()); merge(NLF.begin(),NLF.end(),add.begin(),add.end(),M.begin(),bysize);
      search(T,forb,M,depth+1); ROWS.resize(before); KNOWN.resize(kb); KGEN++; }
    WEIGHT=w0; return;
  }
  map<uint32_t,int> m; for(int p:ROWS[best].pool){ uint32_t k=key(p); if(!isforb(k)) m.emplace(k,p);}
  if(PROBE){ vector<int> rep; for(auto&e:m) rep.push_back(e.second); size_t j=rnd()%rep.size(); for(size_t q=0;q<j;q++) forb.push_back(PTS[rep[q]]);
    double w0=WEIGHT; WEIGHT*=rep.size(); Sub T=S; addvec(T,PTS[rep[j]].data()); search(T,forb,NL,depth+1); WEIGHT=w0; return; }
  for(auto &e:m){ if(!TGT || inP0(PTS[e.second].data())){ Sub T=S; bool ok=addvec(T,PTS[e.second].data()); assert(ok); search(T,forb,NL,depth+1);} forb.push_back(PTS[e.second]); }
}
static void build(){
  for(int i=0;i<11;i++) A_[i]=i; B_=ORBREP[K]; assert(!ORBORTH[K]); Q.init(A_,B_);
  for(int t=1;t<=10;t++){ V w; for(int i=0;i<11;i++) w[i]=(A_[i]+t*B_[i])%11; auto d=decompose(w); bool ha=false;
    for(auto &p:d){ const V&x=p.first,&y=p.second; ColT c; colrows(x,y,c.r.data()); c.x=x; c.y=y;
      bool isA = (pnorm(x)==A_ && pnorm(y)==pnorm(B_)) || (pnorm(y)==A_ && pnorm(x)==pnorm(B_));
      if(isA){ AR[t]=c.r; ha=true; continue;}
      if(!(okl(pairorb(A_,x))&&okl(pairorb(A_,y))&&okl(pairorb(B_,x))&&okl(pairorb(B_,y))&&okl(pairorb(x,y)))) continue;
      c.pid=pidof(x); assert(c.pid>=0); COLS[t].push_back(c); }
    assert(ha);
    for(int j=0;j<55;j++){ Row R; for(auto &c:COLS[t]) if(c.r[j]==AR[t][j]){ R.pool.push_back(c.pid); R.cols.push_back({c.x,c.y}); R.colpid.push_back(c.pid);}
      sort(R.pool.begin(),R.pool.end()); R.pool.erase(unique(R.pool.begin(),R.pool.end()),R.pool.end()); ROWS.push_back(R); }
  }
}
static vector<int> rootrows(){ vector<int> u; for(size_t i=0;i<ROWS.size();i++) u.push_back(i); sort(u.begin(),u.end(),bysize); return u; }
static int minpool(){ int mn=1<<30; for(auto &r:ROWS) mn=min(mn,(int)r.pool.size()); return mn; }
// Basis von gens^perp in W (Vertreter x0 = 0, Summe 0)
static vector<V> perpW(const vector<V>&gens){
  vector<vector<int>> A; { vector<int> r(10,1); A.push_back(r);} for(auto&g:gens){ vector<int> r(10); for(int i=1;i<11;i++) r[i-1]=g[i]; A.push_back(r);}
  int n=A.size(), m=10; vector<int> pc; int r=0;
  for(int c=0;c<m&&r<n;c++){ int p=-1; for(int i=r;i<n;i++) if(A[i][c]){p=i;break;} if(p<0) continue; swap(A[p],A[r]); int iv=INV[A[r][c]]; for(int j=0;j<m;j++) A[r][j]=A[r][j]*iv%11;
    for(int i=0;i<n;i++) if(i!=r&&A[i][c]){int f=A[i][c]; for(int j=0;j<m;j++) A[i][j]=md(A[i][j]-f*A[r][j]);} pc.push_back(c); r++; }
  vector<V> B; for(int c=0;c<m;c++){ if(find(pc.begin(),pc.end(),c)!=pc.end()) continue; V x{}; x[c+1]=1; for(int i=0;i<r;i++) x[pc[i]+1]=md(-A[i][c]); B.push_back(x);} return B; }
static bool setP0(const vector<V>&normals){ vector<V> B=perpW(normals); P0=Sub(); for(auto&x:B){ int q[7]; Q.phi(x,q); int8_t v[7]; for(int j=0;j<7;j++) v[j]=q[j]; addvec(P0,v);} return P0.d==5; }
static int direct_uncovered(){ int nc=0; for(int t=1;t<=10;t++) for(int j=0;j<55;j++){ bool cov=false; for(auto&c:COLS[t]) if(c.r[j]==AR[t][j] && inP0(PTS[c.pid].data())){cov=true;break;} if(!cov) nc++; } return nc; }
int main(int argc,char**argv){ init_inv(); init_orbits();
  string mode=argv[1]; K=atoi(argv[2]); FR=argc>3?atoi(argv[3]):2;
  THR = getenv("THR")? atoi(getenv("THR")) : K; EXTRA=getenv("EXTRA")?atoi(getenv("EXTRA")):0; build(); KNOWN.push_back(A_); KNOWN.push_back(B_);
  if(mode=="schaetz"){ PROBE=atoi(argv[4]); if(minpool()>0) for(int p=0;p<PROBE;p++){ WEIGHT=1; Sub S; search(S,{},rootrows(),0); }
    double tot=0; printf("schaetz %d FR %d proben %d tiefe:",K,FR,PROBE); for(int d=0;d<5;d++){ printf(" %.3g",EST[d]/PROBE); tot+=EST[d]/PROBE;} printf(" knoten %.3g rahmen %.3g raeume %.3g\n",tot,ESTF/PROBE,ESTL/PROBE); return 0; }
  if(mode=="lauf"){ int mn=minpool(); if(mn>0){ Sub S; search(S,{},rootrows(),0); }
    printf("anker %d b %s zentrum %d minpool %d knoten %lld rahmen %lld raeume %lld faellt %lld bleibt %lld unbehandelt %lld ohnezert %lld\n",K,str(B_).c_str(),center(B_),mn,NODES,FRAMES,LEAVES,KILLED,SURV,UNH,NOCERT);
    for(auto &e:KILLT) printf("  faellt t=%lld %s: %lld\n",e.first%1000?e.first:e.first/1000,e.first%1000?"rang":"einzelzeile",e.second);
    for(auto &s:SURVL) printf("  bleibt %s\n",s.c_str());
    return 0; }
  if(mode=="kontrolle"){ int c=center(B_); assert(c>=0); long long LIM=argc>4?atoll(argv[4]):0;   // LIM > 0: nur die ersten LIM Raeume
    vector<V> ev; for(int i=1;i<=5;i++){ V h{}; h[(c+i)%11]=1; h[(c+11-i)%11]=1; h[c]=9; ev.push_back(h);}
    vector<V> BO=perpW(ev); assert(BO.size()==5); vector<V> E=perpW(BO); assert(E.size()==4);
    long long tot=0, cov=0, found=0, kil=0, sur=0, fcov=0; vector<int> u0=rootrows();
    for(int i=1;i<14641;i++){ int u[4]={i/1331,i/121%11,i/11%11,i%11}; int lu=0; while(!u[lu]) lu++; if(u[lu]!=1) continue;
      for(int j=1;j<14641;j++){ int v[4]={j/1331,j/121%11,j/11%11,j%11}; int lv=0; while(!v[lv]) lv++; if(v[lv]!=1||lv<=lu||u[lv]) continue;
        V h{},g{}; for(int q=0;q<4;q++) for(int p=0;p<11;p++){ h[p]=(h[p]+u[q]*E[q][p])%11; g[p]=(g[p]+v[q]*E[q][p])%11; }
        if(LIM && tot>=LIM) continue; bool ok=setP0({h,g}); assert(ok); tot++; bool dc=direct_uncovered()==0; if(dc) cov++;
        TGT=true; LEAVES=KILLED=SURV=0; Sub S; search(S,{},u0,0); assert(FR>0 || LEAVES<=1); if(LEAVES){ found++; if(!dc) fcov++; } kil+=KILLED>0; sur+=(LEAVES>0 && KILLED==0); } }
    printf("kontrolle anker %d FR %d zentrum %d: raeume %lld direkt_deckend %lld gefunden %lld (davon nicht deckend %lld) faellt %lld bleibt %lld\n",K,FR,c,tot,cov,found,fcov,kil,sur);
    return 0; }
  if(mode=="beispiel"){ bool ok=setP0({parse(argv[4]),parse(argv[5])}); assert(ok); int nc=direct_uncovered(); TGT=true; Sub S; search(S,{},rootrows(),0);
    printf("beispiel anker %d FR %d h=%s g=%s: ungedeckt %d gefunden %lld faellt %lld bleibt %lld\n",K,FR,argv[4],argv[5],nc,LEAVES,KILLED,SURV); return 0; }
  return 1;
}
