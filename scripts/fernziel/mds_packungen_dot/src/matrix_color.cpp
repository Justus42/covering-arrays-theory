#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <fstream>
using namespace std;
using U=uint64_t;
struct Solve {
 vector<array<int,3>> T;
 vector<int> ts;
 int N=90;
 vector<vector<int>> nei;
 bool adj[90][90]{};
 int color[90], cnt[90][6]{}, forbidden[90]{};
 long long nodes=0;
 void clique(vector<int> z){for(int v:z)for(int w:z)if(v!=w)adj[v][w]=true;}
 Solve(int i,const vector<array<int,3>>& tt,const int C[6][35]):T(tt){
  for(int j=0;j<35;j++)if(find(T[j].begin(),T[j].end(),i)!=T[j].end())ts.push_back(j);
  assert(ts.size()==15);
  for(int k=0;k<15;k++){vector<int> z;for(int a=0;a<6;a++)z.push_back(k*6+a);clique(z);}
  for(int j=0;j<7;j++)if(j!=i)for(int a=0;a<6;a++){
   vector<int> A,B;
   for(int k=0;k<15;k++)if(find(T[ts[k]].begin(),T[ts[k]].end(),j)!=T[ts[k]].end()){
    A.push_back(k*6+a);
    for(int b=0;b<6;b++)if(C[b][ts[k]]==a)B.push_back(k*6+b);}
   assert(A.size()==5 && B.size()==5);clique(A);clique(B);
  }
  nei.resize(N);fill(color,color+N,-1);
  for(int v=0;v<N;v++)for(int w=0;w<N;w++)if(adj[v][w])nei[v].push_back(w);
  for(int a=0;a<6;a++)put(a,a);
 }
 void put(int v,int c){assert(color[v]<0 && !(forbidden[v]>>c&1));color[v]=c;for(int w:nei[v]){cnt[w][c]++;forbidden[w]|=1<<c;}}
 void rem(int v,int c){color[v]=-1;for(int w:nei[v])if(--cnt[w][c]==0)forbidden[w]^=1<<c;}
 // No limit; choose vertex by exact saturation and remaining degree.
 bool go(int left){
  nodes++;if(!left)return true;
  int v=-1,score=-1;
  for(int j=0;j<N;j++)if(color[j]<0){
   int b=__builtin_popcount((unsigned)forbidden[j]);if(b==6)return false;
   int d=0;for(int w:nei[j])d+=color[w]<0;
   int s=b*100+d;if(s>score){v=j;score=s;}
  }
  for(int c=0;c<6;c++)if(!(forbidden[v]>>c&1)){
   put(v,c);if(go(left-1))return true;rem(v,c);}
  return false;
 }
};
int main(int argc,char**argv){
 vector<array<int,3>> T;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++)T.push_back({i,j,k});
 for(int file=1;file<argc;file++){
  ifstream f(argv[file]);int C[6][35];long long nodes=0;int tested=0;vector<int> failures(8);
  U z;while(f>>z){
   for(int a=0;a<6;a++){
    fill(C[a],C[a]+35,-1);
    for(int b=0;b<6;b++){
     if(a!=0||b!=0)f>>z;
     for(int j=0;j<35;j++)if(z>>j&1){assert(C[a][j]<0);C[a][j]=b;}
    }
    for(int j=0;j<35;j++)assert(C[a][j]>=0);
   }
   for(int j=0;j<35;j++){int s=0;for(int a=0;a<6;a++)s|=1<<C[a][j];assert(s==63);}
   int fail=7;vector<vector<int>> sols;
   for(int i=0;i<7;i++){
    Solve S(i,T,C);bool ok=S.go(84);nodes+=S.nodes;
    if(ok){for(int v=0;v<90;v++)for(int w:S.nei[v])assert(S.color[v]!=S.color[w]);sols.push_back(vector<int>(S.color,S.color+90));}
    else{fail=i;break;}
   }
   if(fail==7){cout<<"PASS "<<tested<<"\n";for(int a=0;a<6;a++){for(int j=0;j<35;j++)cout<<C[a][j]<<" ";cout<<"\n";}}
   failures[fail]++;tested++;
   if(tested%1000==0)cerr<<"progress "<<file<<" "<<tested<<" pass "<<failures[7]<<" nodes "<<nodes<<"\n";
  }
  cout<<"matrices "<<tested<<" first impossible vertex (7=none)";for(auto x:failures)cout<<" "<<x;cout<<" nodes "<<nodes<<"\n";
 }
}
