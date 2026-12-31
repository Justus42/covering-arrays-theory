#include "geom.hpp"
int swp(int f){return ((f&1)<<1)|((f&2)>>1);}
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;bool arbitrary=argc>1;
 string fn=arbitrary?"qfull.txt":"abfull.txt";ifstream in(fn);int na,nb;in>>na>>nb;vector<vector<int>> A(na,vector<int>(48)),B(nb,vector<int>(48));for(auto&v:A)for(int &x:v)in>>x;for(auto&v:B)for(int &x:v)in>>x;map<vector<int>,int>idx;for(int i=0;i<nb;i++)idx[B[i]]=i;
 vector<vector<int>> flags(nb);vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 assert(G.size()==336);
 vector<array<int,2401>> perms;for(int g:G){array<int,2401>P;M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 set<int> U={3,5,6};auto S=spread(U);vector<int>non={0,q};for(int i=1;i<q;i++)if(arbitrary||!U.count(fnorm(i)))non.push_back(i);
 auto flag=[&](int k){return k==0||k==q?3:U.count(fnorm(k))?2:1;};
 int changes=0,amb=0;
 for(int first:{0,1})for(int y:non)if(y!=first){auto C=chart(S,first,y);map<int,int>l;int j=0;for(int k=0;k<=q;k++)if(k!=first&&k!=y)l[k]=C[j++];
  for(int z:non)if(z!=first&&z!=y){M M0=inverse(dec(l[z]));vector<pair<int,int>> R;for(int k=0;k<=q;k++)if(k!=first&&k!=y)R.push_back({id(mul(M0,dec(l[k]))),flag(k)});
   for(auto&P:perms){vector<pair<int,int>>V;for(auto[x,f]:R)V.push_back({P[x],f});sort(V.begin(),V.end());vector<int>W,T={flag(first),flag(y)};for(auto[x,f]:V){W.push_back(x);T.push_back(f);}assert(idx.count(W));int k=idx[W];if(arbitrary){auto TT=T;for(int &f:TT)f=swp(f);T=min(T,TT);}
    if(flags[k].empty()){flags[k]=T;changes++;}else if(flags[k]!=T)amb++;
   }
  }
 }
 assert(changes==nb);cout<<fn<<" metadata "<<changes<<" ambiguity "<<amb<<endl;
 assert(!amb);
 ofstream out(arbitrary?"qflags.txt":"abflags.txt");for(auto&T:flags){for(int f:T)out<<f<<" ";out<<"\n";}
}
