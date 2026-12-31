// Vollständige 48er-Listen je Halbierungstyp (Dots Erzeugung aus typecounts.cpp, erweitert
// um die Ausgabe aller PGL2-Konjugierten, Markenflags und Inversionsabschluss).
// Aufruf: lists <typ>   typ 0 = {1,2,3}, 1 = {1,2,5}/{1,2,6}, 2 = Dickson {1,2,4} (Kontrolle),
//   3 = reguläre Spreizung (Positivkontrolle, alle Marken)
// Schreibt ab<typ>.txt, q<typ>.txt (Format wie Dots abfull.txt: nrep nall, Vertreter, alle),
// abflags<typ>.txt (je A/B-Liste: Bitmaske der Achsflag-Kombinationen der beiden Chartachsen).
#include "geom.hpp"
#include <unordered_map>
struct VH{size_t operator()(const vector<int>&v)const{size_t h=0;for(int x:v)h=h*1000003u+x;return h;}};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;int type=atoi(argv[1]);
 vector<set<int>> sels;if(type==0)sels={{1,2,3}};else if(type==1)sels={{1,2,5},{1,2,6}};else if(type==2)sels={{1,2,4}};else sels={{1,2,3,4,5,6}};
 vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 assert(G.size()==336&&GL.size()==2016);
 vector<array<int,2401>> perms;for(int g:G){array<int,2401>P{};M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 int one=id(I);
 for(int arbitrary=0;arbitrary<2;arbitrary++){
  map<vector<int>,int> base; // Liste -> Flagmaske
  for(size_t s=0;s<(arbitrary?1:sels.size());s++){
   auto sel=sels[s];set<int>U;for(int k=1;k<7;k++)if(!sel.count(k))U.insert(k);auto S=spread(U);
   vector<int>non={0,q},first={0,q};set<int>norms;
   for(int k=1;k<q;k++)if(arbitrary||sel.count(fnorm(k))){non.push_back(k);if(norms.insert(fnorm(k)).second)first.push_back(k);}
   for(int i:first)for(int y:non)if(y!=i){auto C=chart(S,i,y);map<int,int>l;int j=0;for(int k=0;k<=q;k++)if(k!=i&&k!=y)l[k]=C[j++];
    for(int z:non)if(z!=i&&z!=y){M W=inverse(dec(l[z]));vector<int>R;for(int k=0;k<=q;k++)if(k!=i&&k!=y)R.push_back(id(mul(W,dec(l[k]))));sort(R.begin(),R.end());
     assert(R.size()==48&&binary_search(R.begin(),R.end(),one));int f=((i==0||i==q)?1:0)|((y==0||y==q)?2:0);base[R]|=1<<f;}
   }
  }
  unordered_map<vector<int>,int,VH> all;vector<vector<int>> reps;vector<int> rflags;map<int,int>hist;
  vector<vector<int>> allv;vector<int> orbof;
  for(auto&[R,f]:base){
   auto it=all.find(R);if(it!=all.end()){rflags[orbof[it->second]]|=f;continue;}
   vector<vector<int>> orb;for(auto&P:perms){vector<int>W;for(int x:R)W.push_back(P[x]);sort(W.begin(),W.end());orb.push_back(W);}
   sort(orb.begin(),orb.end());orb.erase(unique(orb.begin(),orb.end()),orb.end());
   int o=reps.size();reps.push_back(orb[0]);rflags.push_back(f);hist[336/orb.size()]++;
   for(auto&W:orb){all[W]=allv.size();allv.push_back(W);orbof.push_back(o);}
  }
  // sortierte Gesamtliste
  vector<int> ord(allv.size());iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int a,int b){return allv[a]<allv[b];});
  long long invclosed=1;
  if(arbitrary){for(auto&W:allv){vector<int>V;for(int x:W)V.push_back(id(inverse(dec(x))));sort(V.begin(),V.end());if(!all.count(V))invclosed=0;}}
  int amb=0;for(int f:rflags)if(__builtin_popcount(f)>1)amb++;
  cout<<"type "<<type<<(arbitrary?" Q":" AB")<<" base "<<base.size()<<" orbits "<<reps.size()<<" all "<<allv.size()<<" stab";for(auto[k,v]:hist)cout<<" "<<k<<":"<<v;
  if(arbitrary)cout<<" inverse-closed "<<invclosed;else{map<int,int>fh;for(int f:rflags)fh[f]++;cout<<" flagmasks";for(auto[k,v]:fh)cout<<" "<<k<<":"<<v;cout<<" ambiguous "<<amb;}
  cout<<endl;
  string fn=string(arbitrary?"q":"ab")+to_string(type)+".txt";ofstream out(fn);out<<reps.size()<<" "<<allv.size()<<"\n";
  for(auto&R:reps){for(int x:R)out<<x<<" ";out<<"\n";}
  for(int k:ord){for(int x:allv[k])out<<x<<" ";out<<"\n";}
  if(!arbitrary){ofstream fl("abflags"+to_string(type)+".txt");for(int k:ord)fl<<rflags[orbof[k]]<<"\n";}
 }
}
