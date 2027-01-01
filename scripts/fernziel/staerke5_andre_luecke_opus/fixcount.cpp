// Fixpunktzahlen der PGL2(7)-Konjugation auf einer Listenfamilie (alle Listen einer ab/q-Datei).
// Aufruf: fixcount <listfile>  -> eine Zeile: n_listen, dann 336 Fixpunktzahlen (Gruppenelemente in
// fester Reihenfolge wie lists.cpp: normierte Matrizen, erste Nichtnull-Komponente 1).
// Burnside: gerichtete simultane Paarbahnen von X x Y = (1/336) * sum_g fix_X(g) fix_Y(g).
#include "geom.hpp"
#include <unordered_set>
struct VH{size_t operator()(const vector<int>&v)const{size_t h=0;for(int x:v)h=h*1000003u+x;return h;}};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;
 vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 assert(G.size()==336);
 vector<array<int,2401>> perms;for(int g:G){array<int,2401>P{};M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 ifstream in(argv[1]);int r,n;in>>r>>n;vector<int> tmp(48);for(int t=0;t<r;t++)for(int&x:tmp)in>>x;
 vector<vector<int>> L(n,vector<int>(48));for(auto&v:L)for(int&x:v)in>>x;
 vector<long long> fix(336,0);
 for(auto&v:L){vector<char> mem(2401,0);for(int x:v)mem[x]=1;
  for(int g=0;g<336;g++){bool ok=true;for(int x:v)if(!mem[perms[g][x]]){ok=false;break;}fix[g]+=ok;}}
 cout<<n;for(auto f:fix)cout<<" "<<f;cout<<"\n";
}
