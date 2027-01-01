// Simultane PGL2-Paarbahnen (A,B) mit A aus Typdatei 1 (Vertreter), B aus Typdatei 2 (alle Listen).
// Gleiche Datei: zusätzlich Ankertausch (wie pairs.cpp). Aufruf: mpairs <abA> <abB> <out>
#include "geom.hpp"
#include <unordered_map>
struct VH{size_t operator()(const vector<int>&v)const{size_t h=0;for(int x:v)h=h*1000003u+x;return h;}};
int main(int argc,char**argv){
 p=7;q=49;sz=q*q;N=3;
 vector<int>G,GL;for(int i=0;i<sz;i++)if(det(dec(i))){GL.push_back(i);M a=dec(i);if(*find_if(a.begin(),a.end(),[](int x){return x!=0;})==1)G.push_back(i);}
 int n=G.size();assert(n==336);
 vector<array<int,2401>> perms;for(int g:G){array<int,2401>P{};M a=dec(g),b=inverse(a);for(int x:GL)P[x]=id(mul(mul(a,dec(x)),b));perms.push_back(P);}
 auto rd=[](const char*f,vector<vector<int>>&R,vector<vector<int>>&A){ifstream in(f);int na,nb;in>>na>>nb;R.assign(na,vector<int>(48));A.assign(nb,vector<int>(48));for(auto&v:R)for(int&x:v)in>>x;for(auto&v:A)for(int&x:v)in>>x;};
 vector<vector<int>> RA,AA,RB,AB;rd(argv[1],RA,AA);rd(argv[2],RB,AB);bool same=string(argv[1])==string(argv[2]);
 int na=RA.size(),nA=AA.size(),nB=AB.size();
 auto mkidx=[](vector<vector<int>>&L){unordered_map<vector<int>,int,VH> m;for(size_t i=0;i<L.size();i++)m[L[i]]=i;return m;};
 auto iA=mkidx(AA),iB=mkidx(AB);
 auto mkact=[&](vector<vector<int>>&L,unordered_map<vector<int>,int,VH>&ix){vector<vector<int>> act(n,vector<int>(L.size()));for(int g=0;g<n;g++)for(size_t i=0;i<L.size();i++){vector<int>W;for(int x:L[i])W.push_back(perms[g][x]);sort(W.begin(),W.end());auto it=ix.find(W);assert(it!=ix.end());act[g][i]=it->second;}return act;};
 auto actA=mkact(AA,iA),actB=mkact(AB,iB);
 vector<int> rep(na);for(int r=0;r<na;r++){assert(iA.count(RA[r]));rep[r]=iA[RA[r]];}
 vector<vector<int>> stab(na);for(int r=0;r<na;r++)for(int g=0;g<n;g++)if(actA[g][rep[r]]==rep[r])stab[r].push_back(g);
 // Bahnen der B-Typ-Listen (für den Tausch bei gleicher Datei)
 vector<int> orbB(nB,-1),togB(nB,-1);vector<int> invg(n);
 for(int g=0;g<n;g++)for(int h=0;h<n;h++){bool ok=true;for(int x:{id(I),id({1,1,0,1}),id({1,0,1,1})})if(perms[h][perms[g][x]]!=x){ok=false;break;}if(ok){invg[g]=h;break;}}
 if(same){for(int r=0;r<na;r++)for(int g=0;g<n;g++){int j=actA[g][rep[r]];if(orbB[j]<0){orbB[j]=r;togB[j]=invg[g];}}}
 auto canon=[&](int r,int j){int m=j;for(int g:stab[r])m=min(m,actB[g][j]);return m;};
 long long directed=0,sym=0,kept=0;ofstream out(argv[3]);
 for(int r=0;r<na;r++){vector<int>keep;
  for(int j=0;j<nB;j++){if(canon(r,j)!=j)continue;directed++;
   if(!same){keep.push_back(j);continue;}
   int r2=orbB[j],j2=canon(r2,actA[togB[j]][rep[r]]);
   if(r2==r&&j2==j){sym++;keep.push_back(j);}else if(make_pair(r,j)<make_pair(r2,j2))keep.push_back(j);}
  kept+=keep.size();out<<keep.size();for(int j:keep)out<<" "<<j;out<<"\n";}
 cout<<"mpairs "<<argv[1]<<" "<<argv[2]<<" repsA "<<na<<" listsB "<<nB<<" directed "<<directed<<" swap-fixed "<<sym<<" kept "<<kept<<endl;
}
