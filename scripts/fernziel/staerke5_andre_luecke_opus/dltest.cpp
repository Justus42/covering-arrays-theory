// Satz-DL-Test für gemischte Typtripel: A = 48er-Liste von Stern b (Typdatei abA, Vertreter),
// B = Liste von Stern a (Typdatei abB, alle Listen), Q = B A^-1 = Liste von Stern i (Typdatei q).
// Gesucht: 46 Zeilen, in jeder Koordinate injektiv, (DD*) für alle Dreier, höchstens L (=11)
// Zeilen mit A gut und B gut. Aufruf:
//   dltest <abA> <abB> <q> <pairs> <shard> <nshards> [nodecap] [L] [only:i:j:k]
// Umgebung: K1 (Standard 384, ändert nur die Laufzeit), REPS=a:b (nur A-Vertreter a..b-1, Messung).
// Stufen je Tripel: K (>= 46 Q-Werte sind Produkte): K1 zählt in Bitscheiben nur die K1 häufigsten
//   fehlenden Produktwerte (Q-Listen in Blöcken zu 4096), K2 zählt die Überlebenden exakt nach;
//   F1 (>= 46 A- und B-Indizes), W0 (>= 35 A-, B- und Q-Indizes in Zeilen mit g = 0),
//   W (Paarungen >= 46 - L aus Zeilen mit g = 0 in allen drei Projektionen),
//   H (Paarungen >= 46 in allen drei Projektionen), S (Suche wie search.hpp, Knotendeckel -> CAP).
#include <cstdint>
#include "search.hpp"
static const int CW=64; // Wörter je Block (4096 Listen, 1,2 MiB Bitscheiben)
#if defined(__AVX512F__)
#include <immintrin.h>
// Zähler 0/1/2 fehlende Werte als drei Bitebenen, 8 zmm-Register je Ebene (64 Wörter)
static void bitslice(const uint64_t*base,const vector<uint16_t>&mx,uint64_t*l0,uint64_t*l1,uint64_t*l2){
 __m512i a0[8],a1[8],a2[8];for(int v=0;v<8;v++){a0[v]=_mm512_load_si512(l0+8*v);a1[v]=_mm512_load_si512(l1+8*v);a2[v]=_mm512_load_si512(l2+8*v);}
 for(uint16_t x:mx){const uint64_t*cc=base+(size_t)x*CW;
  for(int v=0;v<8;v++){__m512i m=_mm512_loadu_si512(cc+8*v);
   a2[v]=_mm512_ternarylogic_epi64(m,a1[v],a2[v],0xCA); // m ? a1 : a2
   a1[v]=_mm512_ternarylogic_epi64(m,a0[v],a1[v],0xCA); // m ? a0 : a1
   a0[v]=_mm512_andnot_si512(m,a0[v]);}}
 for(int v=0;v<8;v++){_mm512_store_si512(l0+8*v,a0[v]);_mm512_store_si512(l1+8*v,a1[v]);_mm512_store_si512(l2+8*v,a2[v]);}}
#else
static void bitslice(const uint64_t*base,const vector<uint16_t>&mx,uint64_t*l0,uint64_t*l1,uint64_t*l2){
 for(uint16_t x:mx){const uint64_t*__restrict cc=base+(size_t)x*CW;
  for(int w=0;w<CW;w++){uint64_t m=cc[w];l2[w]=(l2[w]&~m)|(l1[w]&m);l1[w]=(l1[w]&~m)|(l0[w]&m);l0[w]&=~m;}}}
#endif
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){G.push_back(i);invok[i]=true;}
 int one=id(I);inittables(G);
 vector<bitset<2401>> fbs;{set<vector<int>>seen;for(int g:G){M T=dec(g);if(mul(T,T)!=scale(I,N))continue;vector<int>f;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)f.push_back(id(addm(scale(I,a),scale(T,b))));sort(f.begin(),f.end());if(seen.insert(f).second){bitset<2401>x;for(int y:f)x[y]=1;fbs.push_back(x);}}}
 assert(fbs.size()==21);
 auto rdl=[](const char*f,bool reps){ifstream in(f);int r,n;in>>r>>n;vector<vector<int>> R(r,vector<int>(48)),A(n,vector<int>(48));for(auto&v:R)for(int&x:v)in>>x;for(auto&v:A)for(int&x:v)in>>x;return reps?R:A;};
 auto A=rdl(argv[1],true),B=rdl(argv[2],false),Q=rdl(argv[3],false);int na=A.size(),nb=B.size(),nq=Q.size();
 ifstream pf(argv[4]);vector<vector<int>> choice(na);for(auto&v:choice){int k;pf>>k;v.resize(k);for(int&j:v)pf>>j;}
 int shard=atoi(argv[5]),nsh=atoi(argv[6]);long long lim=argc>7?atoll(argv[7]):200000;if(argc>8)GL_=atoi(argv[8]);
 int oi=-1,oj=-1,ok_=-1;if(argc>9)assert(sscanf(argv[9],"only:%d:%d:%d",&oi,&oj,&ok_)==3);
 // Gutmarkierung: der eindeutige Teilkörper mit dem größten Schnitt (24 halbiert, 32 dominant, 16 klein);
 // jeder andere Körper trifft die Liste in höchstens 14 Elementen (S3+), die Wahl ist also eindeutig.
 auto getf=[&](const vector<int>&v){bitset<2401>x;for(int a:v)x[a]=1;int w=-1;size_t best=0,second=0;
  for(int j=0;j<21;j++){size_t c=(x&fbs[j]).count();if(c==48)return 21;if(c>best){second=best;best=c;w=j;}else if(c>second)second=c;}
  assert((best==16||best==24||best==32)&&second<=14);return w;};
 // Positivkontrolle: volle Körperliste, künstlich gut = Determinante Quadrat (Index 21)
 {bitset<2401> sq;for(int x:G){int d=det(dec(x));if(d==1||d==2||d==4)sq[x]=1;}fbs.push_back(sq);}
 vector<int> af(na),bf(nb);for(int i=0;i<na;i++)af[i]=getf(A[i]);for(int i=0;i<nb;i++)bf[i]=getf(B[i]);
 for(auto&v:Q)assert(binary_search(v.begin(),v.end(),one));
 int nw=(nq+63)/64,nc=(nw+CW-1)/CW;
 vector<uint64_t> cw((size_t)nc*2401*CW,0); // Block c, Element x: CW Wörter
 for(int k=0;k<nq;k++){int w=k>>6,c=w/CW;for(int x:Q[k])cw[((size_t)c*2401+x)*CW+(w%CW)]|=1ull<<(k&63);}
 int K1=getenv("K1")?atoi(getenv("K1")):384;
 vector<int> ordG=G;{vector<int>fr(2401);for(auto&v:Q)for(int x:v)fr[x]++;stable_sort(ordG.begin(),ordG.end(),[&](int a,int b){return fr[a]>fr[b];});}
 long long st[12]={};long long nodes=0,pidx=-1;
 vector<int> cntc(2401),startc(2402);vector<pair<uint8_t,uint8_t>> prods(48*48);
 int r0=0,r1=na;if(getenv("REPS"))assert(sscanf(getenv("REPS"),"%d:%d",&r0,&r1)==2);
 for(int i=0;i<na;i++){
  if(i<r0||i>=r1){pidx+=choice[i].size();continue;}
  // Paare dieses A-Vertreters im Shard
  vector<int> js;for(int j:choice[i]){if(++pidx%nsh!=shard)continue;if(oi>=0&&(i!=oi||j!=oj))continue;js.push_back(j);}
  if(js.empty())continue;
  const auto&a=A[i];
  auto ok=[&](const vector<int>&b,int x,int y){if((a[x]==one)!=(b[y]==one))return -1;int c=Pm[a[x]][b[y]];if(c==one&&a[x]!=one)return -1;return c;};
  // fehlende Produktwerte je Paar
  // Stufe K1: nur die K1 häufigsten fehlenden Werte in Bitscheiben; K2: Überlebende exakt nachzählen
  vector<vector<uint16_t>> miss(js.size());vector<bitset<2401>> prs(js.size());
  for(size_t t=0;t<js.size();t++){const auto&b=B[js[t]];auto&pr=prs[t];for(int x=0;x<48;x++)for(int y=0;y<48;y++){int c=ok(b,x,y);if(c>=0)pr[c]=1;}
   for(int x:ordG)if(!pr[x]&&(int)miss[t].size()<K1)miss[t].push_back(x);}
  vector<vector<int>> live(js.size());
  alignas(64) uint64_t l0[CW],l1[CW],l2[CW];
  for(int c=0;c<nc;c++){const uint64_t*base=&cw[(size_t)c*2401*CW];int wn=min(CW,nw-c*CW);
   for(size_t t=0;t<js.size();t++){
    for(int w=0;w<CW;w++){l0[w]=~0ull;l1[w]=0;l2[w]=0;}
    for(int w=0;w<wn;w++){int k0=(c*CW+w)*64;if(k0+64>nq)l0[w]=nq>k0?((1ull<<(nq-k0))-1):0;}
    for(int w=wn;w<CW;w++)l0[w]=0;
    bitslice(base,miss[t],l0,l1,l2);
    for(int w=0;w<wn;w++){uint64_t m=l0[w]|l1[w]|l2[w];while(m){int k=(c*CW+w)*64+__builtin_ctzll(m);m&=m-1;
      int mi=0;for(int x:Q[k])if(!prs[t][x]&&++mi>2)break;if(mi<=2)live[t].push_back(k);}}
   }}
  for(size_t t=0;t<js.size();t++){int j=js[t];const auto&b=B[j];st[0]++;
   fill(cntc.begin(),cntc.end(),0);
   for(int x=0;x<48;x++)for(int y=0;y<48;y++){int cc=ok(b,x,y);if(cc>=0)cntc[cc]++;}
   startc[0]=0;for(int cc=0;cc<2401;cc++)startc[cc+1]=startc[cc]+cntc[cc];
   {vector<int> pos(startc.begin(),startc.end()-1);for(int x=0;x<48;x++)for(int y=0;y<48;y++){int cc=ok(b,x,y);if(cc>=0)prods[pos[cc]++]={(uint8_t)x,(uint8_t)y};}}
   if(live[t].empty())continue;st[1]++;
   const bitset<2401>&ga=fbs[af[i]],&gb=fbs[bf[j]];
   for(int k:live[t]){if(ok_>=0&&k!=ok_)continue;st[2]++;
    Search S;S.lim=lim;uint64_t ca=0,cb=0,za=0,zb=0,zq=0;
    for(int qi=0;qi<48;qi++){int c=Q[k][qi];for(int u=startc[c];u<startc[c+1];u++){auto[x,y]=prods[u];
      uint8_t g=ga[a[x]]&&gb[b[y]];S.R.push_back(Row{(uint8_t)x,(uint8_t)y,(uint8_t)qi,g,(uint16_t)a[x],(uint16_t)b[y]});ca|=1ull<<x;cb|=1ull<<y;
      if(!g){za|=1ull<<x;zb|=1ull<<y;zq|=1ull<<qi;}}}
    if(__builtin_popcountll(ca)<46||__builtin_popcountll(cb)<46)continue;st[3]++;
    int need=46-GL_;
    if(__builtin_popcountll(za)<need||__builtin_popcountll(zb)<need||__builtin_popcountll(zq)<need)continue;st[4]++;
    if(!hallW(S.R))continue;st[5]++;
    if(!hallH(S.R))continue;st[6]++;
    st[7]++;bool res=runsearch(S,one);nodes+=S.local;
    if(res){st[8]++;cout<<"PASS "<<i<<" "<<j<<" "<<k<<"\n";for(int v:S.chosen){auto&r=S.R[v];cout<<" "<<r.a<<" "<<r.b<<" "<<Pm[r.a][r.b]<<"\n";}}
    else if(S.capped){st[9]++;cout<<"CAP "<<i<<" "<<j<<" "<<k<<"\n";}
   }}
 }
 cout<<"STATS pairs "<<st[0]<<" pairs_with_Q "<<st[1]<<" triples_K "<<st[2]<<" F1 "<<st[3]<<" W0 "<<st[4]<<" W "<<st[5]<<" H "<<st[6]<<" searched "<<st[7]<<" nodes "<<nodes<<" pass "<<st[8]<<" cap "<<st[9]<<endl;
}
