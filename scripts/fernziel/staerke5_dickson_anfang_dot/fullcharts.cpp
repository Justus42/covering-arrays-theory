#include "geom.hpp"
#include <bitset>
#include <chrono>
#include <sstream>
struct Chart {vector<int> v;vector<int> good;int f;};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;
 vector<int> G;for(int i=0;i<sz;i++)if(det(dec(i)))G.push_back(i);
 int one=id(I);vector<int>F;for(int i=1;i<q;i++)F.push_back(id(fm(i,false)));sort(F.begin(),F.end());
 bool arbitrary=argc>1; vector<int> non={0,q};for(int i=1;i<q;i++)if(arbitrary||fnorm(i)==1||fnorm(i)==2||fnorm(i)==4)non.push_back(i);
 set<int> U={3,5,6};auto S=spread(U);
 set<vector<int>> base,all;
 for(int first:{0,1})for(int y:non)if(y!=first){
  auto C=chart(S,first,y);map<int,int> l;int j=0;for(int k=0;k<=q;k++)if(k!=first&&k!=y)l[k]=C[j++];
  for(int z:non)if(z!=first&&z!=y){
   M Q=inverse(dec(l[z]));vector<int>R;for(int k=0;k<=q;k++)if(k!=first&&k!=y)R.push_back(id(mul(Q,dec(l[k]))));sort(R.begin(),R.end());assert(R.size()==48&&binary_search(R.begin(),R.end(),one));base.insert(R);
  }
 }
 cout<<"base "<<base.size()<<endl;
 set<vector<int>> can;
 vector<int> normG;
 vector<array<int,2401>> perms;
 for(int g:G){M gg=dec(g),gi=inverse(gg);vector<int>W;array<int,2401>P;for(int x:G)P[x]=id(mul(mul(gg,dec(x)),gi));for(int x:F)W.push_back(P[x]);sort(W.begin(),W.end());if(W==F)normG.push_back(g);perms.push_back(P);}
 cout<<"normalizer "<<normG.size()<<endl;
 for(auto&R:base){
  vector<int> mn=R;
  for(int g:normG){auto&P=perms[lower_bound(G.begin(),G.end(),g)-G.begin()];vector<int>W;for(int x:R)W.push_back(P[x]);sort(W.begin(),W.end());mn=min(mn,W);}
  can.insert(mn);
  for(auto&P:perms){vector<int>W;for(int x:R)W.push_back(P[x]);sort(W.begin(),W.end());all.insert(W);}
 }
 cout<<"base orbits "<<can.size()<<" all "<<all.size()<<endl;
 ofstream out(arbitrary?"qfull.txt":"abfull.txt");out<<can.size()<<" "<<all.size()<<"\n";
 for(auto&R:can){for(int x:R)out<<x<<" ";out<<"\n";}
 for(auto&R:all){for(int x:R)out<<x<<" ";out<<"\n";}
}
