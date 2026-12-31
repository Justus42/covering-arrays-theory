// Explizite Aufzählung der simultanen PGL2-Paarbahnen (A,B) und der exakt ungeordneten Bahnen
// unter dem Ankertausch (A,B) -> (B,A) (Q wird dabei invertiert). Unabhängig von Dots
// Burnside-Zählung (orbitcount.cpp). Aufruf: pairs <abfile> <outpairs>
// Ausgabe-Format wie Dots full-pairs.txt: je A-Vertreter eine Zeile "k j1 ... jk".
#include "geom.hpp"
#include <unordered_map>
struct VH{size_t operator()(const vector<int>&v)const{size_t h=0;for(int x:v)h=h*1000003u+x;return h;}};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;
 vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 int n=G.size();assert(n==336);
 vector<array<int,2401>> perms;for(int g:G){array<int,2401>P{};M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 ifstream in(argv[1]);int na,nb;in>>na>>nb;vector<vector<int>>R(na,vector<int>(48)),A(nb,vector<int>(48));for(auto&v:R)for(int&x:v)in>>x;for(auto&v:A)for(int&x:v)in>>x;
 unordered_map<vector<int>,int,VH> idx;for(int i=0;i<nb;i++)idx[A[i]]=i;
 // Konjugationsaktion auf Listenindizes
 vector<vector<int>> act(n,vector<int>(nb));
 for(int g=0;g<n;g++)for(int i=0;i<nb;i++){vector<int>W;for(int x:A[i])W.push_back(perms[g][x]);sort(W.begin(),W.end());auto it=idx.find(W);assert(it!=idx.end());act[g][i]=it->second;}
 vector<int> repidx(na);for(int r=0;r<na;r++){assert(idx.count(R[r]));repidx[r]=idx[R[r]];}
 // Bahn jeder Liste: Vertreter r und ein g mit act[g][liste]=repidx[r]
 vector<int> orb(nb,-1),tog(nb,-1);vector<vector<int>> stab(na);
 vector<int> invg(n);for(int g=0;g<n;g++){for(int h=0;h<n;h++){bool ok=true;for(int x:{id(I),id({1,1,0,1}),id({1,0,1,1})})if(perms[h][perms[g][x]]!=x){ok=false;break;}if(ok){invg[g]=h;break;}}}
 for(int r=0;r<na;r++)for(int g=0;g<n;g++){int j=act[g][repidx[r]];if(j==repidx[r])stab[r].push_back(g);if(orb[j]<0){orb[j]=r;tog[j]=invg[g];}else assert(orb[j]==r);}
 for(int j=0;j<nb;j++){assert(orb[j]>=0&&act[tog[j]][j]==repidx[orb[j]]);}
 // kanonischer B-Index unter Stab(A_r): Minimum der Stabilisatorbahn
 auto canon=[&](int r,int j){int m=j;for(int g:stab[r])m=min(m,act[g][j]);return m;};
 long long directed=0,symmetric=0,unordered=0;map<int,int>sh;
 ofstream out(argv[2]);
 for(int r=0;r<na;r++){
  sh[stab[r].size()]++;vector<int>keep;
  for(int j=0;j<nb;j++){if(canon(r,j)!=j)continue;directed++;
   // Tausch: (A_r, B_j) -> (B_j, A_r) -> konjugiert mit tog[j]: (Vertreter orb[j], act[tog[j]][A_r])
   int r2=orb[j],j2=canon(r2,act[tog[j]][repidx[r]]);
   if(r2==r&&j2==j){symmetric++;keep.push_back(j);}
   else if(make_pair(r,j)<make_pair(r2,j2))keep.push_back(j);
  }
  unordered+=keep.size();out<<keep.size();for(int j:keep)out<<" "<<j;out<<"\n";
 }
 cout<<"pairs "<<argv[1]<<" reps "<<na<<" lists "<<nb<<" stab";for(auto[k,v]:sh)cout<<" "<<k<<":"<<v;
 cout<<" directed "<<directed<<" swap-fixed "<<symmetric<<" unordered "<<unordered<<" check "<<((directed+symmetric)/2==unordered?"ok":"FAIL")<<endl;
 assert((directed+symmetric)==2*unordered);
}
