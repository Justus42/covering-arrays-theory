// Satz-DL-Test für drei Sterne eines Halbierungstyps: vollständige 48er-Listen A (Stern b),
// B (Stern a), Q = B A^-1 (Stern i), je zwei beliebige Auslassungen, (DD*) für alle Dreier,
// höchstens 11 gleichzeitig A- und B-gute Zeilen (C <= 12).
// Aufruf: typtest <abfile> <qfile> <pairsfile> <shard> <nshards> [nodecap] [nofilter|filter] [ph|noph] [L] [only:i:j:k]
// only:i:j:k: nur dieses Tripel (Nachrechnung gedeckelter Fälle mit höherem Knotendeckel).
// L: Grenze für gute Zeilen (Standard 11, d.h. C <= 12). Positivkontrolle: reguläre Listen (Typ 3),
// dort ist "gut" künstlich = Determinante Quadrat (Index-2-Untergruppe des Körpers).
// ph: projektiven Hall-Test messen (sonst PH = 0 ausgegeben). nofilter: H und W nur zählen, alle F1-Tripel durchsuchen (Kontrolle der Filter).
// Stufen je Tripel (A,B,Q):
//   K  Abdeckung: mindestens 46 der 48 Q-Werte sind Produkte B_b A_a^-1 (wie Dot, Bitscheibenzähler)
//   F1 mindestens 46 verschiedene A- und B-Indizes in den Zeilen (Dots Gradfilter)
//   PH projektiver gewichteter Hall-Test (Dots Vorschlag §5.3): A-Index -> Klasse in PGL2 mit Kapazität
//      = Q-Vielfachheit der Klasse, Fluss >= 46 (nur gezählt; folgt aus H)
//   H  exakter Hall-Test: maximale Paarungen in den Projektionen A-B, A-Q, B-Q jeweils >= 46
//   W  gewichteter Hall-Test: in jeder Projektion Paarung aus Zeilen mit g=0 (ohne I-Zeile) >= 35,
//      sonst mehr als 11 gute Zeilen erzwungen
//   S  vollständige Verzweigung mit (DD*), Auslassungsbilanz und Gutpreis; Knotendeckel -> CAP
#include <bitset>
#include <climits>
#include <cstdint>
#include "search.hpp"
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){G.push_back(i);invok[i]=true;}
 for(int x:G){M a=dec(x);int t=*find_if(a.begin(),a.end(),[](int y){return y!=0;});pcls[x]=id(scale(a,inv(t)));}
 int one=id(I);
 inittables(G);
 vector<bitset<2401>> fbs;{set<vector<int>>seen;for(int g:G){M T=dec(g);if(mul(T,T)!=scale(I,N))continue;vector<int>f;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)f.push_back(id(addm(scale(I,a),scale(T,b))));sort(f.begin(),f.end());if(seen.insert(f).second){bitset<2401>x;for(int y:f)x[y]=1;fbs.push_back(x);}}}
 assert(fbs.size()==21);
 ifstream in(argv[1]);int na,nb;in>>na>>nb;vector<vector<int>>A(na,vector<int>(48)),B(nb,vector<int>(48));for(auto&v:A)for(int&x:v)in>>x;for(auto&v:B)for(int&x:v)in>>x;
 ifstream qf(argv[2]);int nq0,nq;qf>>nq0>>nq;vector<vector<int>>Q(nq,vector<int>(48));{int xx;for(int a=0;a<nq0*48;a++)qf>>xx;}for(auto&v:Q)for(int&x:v)qf>>x;
 ifstream pf(argv[3]);vector<vector<int>> choice(na);for(auto&v:choice){int k;pf>>k;v.resize(k);for(int&j:v)pf>>j;}
 int shard=atoi(argv[4]),nsh=atoi(argv[5]);long long lim=argc>6?atoll(argv[6]):200000;bool nofilter=argc>7&&string(argv[7])=="nofilter";bool measph=argc>8&&string(argv[8])=="ph";if(argc>9)GL_=atoi(argv[9]);int oi=-1,oj=-1,ok_=-1;if(argc>10)assert(sscanf(argv[10],"only:%d:%d:%d",&oi,&oj,&ok_)==3);
 {bitset<2401> sq;for(int x:G)if(det(dec(x))==1||det(dec(x))==2||det(dec(x))==4)sq[x]=1;fbs.push_back(sq);}
 auto getf=[&](const vector<int>&v){bitset<2401>x;for(int a:v)x[a]=1;int w=-1;for(int j=0;j<21;j++){size_t c=(x&fbs[j]).count();if(c==48)return 21;if(c==24){assert(w<0);w=j;}}assert(w>=0);return w;};
 vector<int> af(na),bf(nb);for(int i=0;i<na;i++)af[i]=getf(A[i]);for(int i=0;i<nb;i++)bf[i]=getf(B[i]);
 int nw=(nq+63)/64;vector<uint64_t> cw((size_t)nw*2401,0);
 for(int k=0;k<nq;k++){assert(binary_search(Q[k].begin(),Q[k].end(),one));for(int x:Q[k])cw[(size_t)x*nw+(k>>6)]|=1ull<<(k&63);}
 vector<uint64_t> L0(nw),L1(nw),L2(nw);
 long long st[12]={};long long nodes=0;
 // 0 Paare 1 Paare mit Q 2 Tripel(K) 3 F1 4 PH 5 H 6 W 7 gesucht 8 PASS 9 CAP
 long long pidx=-1;
 vector<int> cntc(2401),startc(2402);vector<pair<uint8_t,uint8_t>> prods(48*48);
 for(int i=0;i<na;i++)for(int j:choice[i]){
  if(++pidx%nsh!=shard)continue;if(oi>=0&&(i!=oi||j!=oj))continue;st[0]++;
  const auto&a=A[i];const auto&b=B[j];
  fill(cntc.begin(),cntc.end(),0);
  auto ok=[&](int x,int y){if((a[x]==one)!=(b[y]==one))return -1;int c=Pm[a[x]][b[y]];if(c==one&&a[x]!=one)return -1;return c;};
  for(int x=0;x<48;x++)for(int y=0;y<48;y++){int c=ok(x,y);if(c>=0)cntc[c]++;}
  startc[0]=0;for(int c=0;c<2401;c++)startc[c+1]=startc[c]+cntc[c];
  {vector<int> pos(startc.begin(),startc.end()-1);for(int x=0;x<48;x++)for(int y=0;y<48;y++){int c=ok(x,y);if(c>=0)prods[pos[c]++]={(uint8_t)x,(uint8_t)y};}}
  // Bitscheibenzähler: L0/L1/L2 = Q-Listen mit 0/1/2 Werten außerhalb der Produktmenge
  fill(L0.begin(),L0.end(),~0ull);if(nq%64)L0[nw-1]=(1ull<<(nq%64))-1;fill(L1.begin(),L1.end(),0);fill(L2.begin(),L2.end(),0);
  {uint64_t*__restrict l0=L0.data();uint64_t*__restrict l1=L1.data();uint64_t*__restrict l2=L2.data();
   for(int x:G)if(!cntc[x]){const uint64_t*__restrict c=&cw[(size_t)x*nw];
    for(int w=0;w<nw;w++){uint64_t cc=c[w];l2[w]=(l2[w]&~cc)|(l1[w]&cc);l1[w]=(l1[w]&~cc)|(l0[w]&cc);l0[w]&=~cc;}}}
  vector<int> live;
  for(int w=0;w<nw;w++){uint64_t m=L0[w]|L1[w]|L2[w];while(m){live.push_back(w*64+__builtin_ctzll(m));m&=m-1;}}
  if(live.empty())continue;st[1]++;
  bitset<2401> ga=fbs[af[i]],gb=fbs[bf[j]];
  for(int k:live){if(ok_>=0&&k!=ok_)continue;st[2]++;
   Search S;S.lim=lim;uint64_t ca=0,cb=0;
   for(int qi=0;qi<48;qi++){int c=Q[k][qi];for(int t=startc[c];t<startc[c+1];t++){auto[x,y]=prods[t];
     Row r{x,y,(uint8_t)qi,(uint8_t)(ga[a[x]]&&gb[b[y]]),(uint16_t)a[x],(uint16_t)b[y]};S.R.push_back(r);ca|=1ull<<x;cb|=1ull<<y;}}
   if(__builtin_popcountll(ca)<46||__builtin_popcountll(cb)<46)continue;st[3]++;
   // projektiver Hall-Test (Messung)
   if(measph){static CF cf;cf.nc=0;static int seen[2401],sst=0;sst++;
    for(int x:Q[k]){int c=pcls[x];if(seen[c]!=sst){seen[c]=sst;pcx[c]=cf.nc;cf.cap[cf.nc++]=0;}cf.cap[pcx[c]]++;}
    for(auto&u:cf.adjc)for(auto&w:u)w=0;
    for(auto&r:S.R){int c=pcls[Pm[r.a][r.b]];assert(seen[c]==sst);int t=pcx[c];cf.adjc[r.ai][t>>6]|=1ull<<(t&63);}
    if(cf.run()>=46)st[4]++;}
   bool h=hallH(S.R);
   if(!h&&!nofilter)continue;if(h)st[5]++;
   bool wok=hallW(S.R);
   if(!wok&&!nofilter)continue;if(h&&wok)st[6]++;
   st[7]++;
   bool res=runsearch(S,one);nodes+=S.local;
   if(res&&!(h&&wok)){cout<<"FILTERBUG "<<i<<" "<<j<<" "<<k<<"\n";}
   if(res){st[8]++;cout<<"PASS "<<i<<" "<<j<<" "<<k<<"\n";for(int v:S.chosen){auto&r=S.R[v];cout<<" "<<r.a<<" "<<r.b<<" "<<Pm[r.a][r.b]<<"\n";}}
   else if(S.capped){st[9]++;cout<<"CAP "<<i<<" "<<j<<" "<<k<<"\n";}
  }
 }
 cout<<"STATS pairs "<<st[0]<<" pairs_with_Q "<<st[1]<<" triples_K "<<st[2]<<" F1 "<<st[3]<<" PH "<<st[4]<<" H "<<st[5]<<" W "<<st[6]<<" searched "<<st[7]<<" nodes "<<nodes<<" pass "<<st[8]<<" cap "<<st[9]<<endl;
}
