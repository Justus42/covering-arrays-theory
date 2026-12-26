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
 int A[7]{},B[7]{},e[15][2]{},cols[6][15]{};
 using Big=unsigned __int128; vector<Big> classes; vector<int> cont[90]; long long nodes=0,covernodes=0;
 Solve(int i,const vector<array<int,3>>& tt,const int C[6][35]):T(tt){
  for(int j=0;j<35;j++)if(find(T[j].begin(),T[j].end(),i)!=T[j].end())ts.push_back(j);
  assert(ts.size()==15);
  for(int k=0;k<15;k++){int r=0;for(int u:T[ts[k]])if(u!=i)e[k][r++]=u;assert(r==2);for(int a=0;a<6;a++)cols[a][k]=C[a][ts[k]];}
 }
 int opts(int k){int x=e[k][0],y=e[k][1];int m=0;for(int a=0;a<6;a++)if(!((A[x]|A[y])>>a&1) && !((B[x]|B[y])>>cols[a][k]&1))m|=1<<a;return m;}
 void build(int left,Big used){
  nodes++;if(!left){classes.push_back(used);return;}
  int k=-1,mask=0,best=7;for(int j=0;j<15;j++)if(left>>j&1){int m=opts(j),b=__builtin_popcount((unsigned)m);if(b==0)return;if(b<best){best=b;k=j;mask=m;}}
  int x=e[k][0],y=e[k][1];
  for(int a=0;a<6;a++)if(mask>>a&1){int b=cols[a][k];A[x]^=1<<a;A[y]^=1<<a;B[x]^=1<<b;B[y]^=1<<b;
   build(left^(1<<k),used|((Big)1<<(6*k+a)));
   A[x]^=1<<a;A[y]^=1<<a;B[x]^=1<<b;B[y]^=1<<b;}
 }
 bool cover(Big left){
  covernodes++;if(!left)return true;
  int best=1<<30;vector<int> options;
  for(int v=0;v<90;v++)if(left>>v&1){
   vector<int> q;for(int m:cont[v])if((classes[m]&left)==classes[m])q.push_back(m);
   if(q.empty())return false;
   if((int)q.size()<best){best=q.size();options=move(q);if(best==1)break;}
  }
  for(int m:options)if(cover(left^classes[m]))return true;
  return false;
 }
 bool go(int left){
  build(left,0);
  for(int i=0;i<(int)classes.size();i++)for(int j=0;j<90;j++)if(classes[i]>>j&1)cont[j].push_back(i);
  return cover(((Big)1<<90)-1);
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
   int fail=7;
   for(int i=0;i<7;i++){
    Solve S(i,T,C);bool ok=S.go(32767);nodes+=S.nodes+S.covernodes;
    if(!ok){fail=i;break;}
   }
   if(fail==7){cout<<"PASS "<<tested<<"\n";for(int a=0;a<6;a++){for(int j=0;j<35;j++)cout<<C[a][j]<<" ";cout<<"\n";}}
   failures[fail]++;tested++;
  }
  cout<<"matrices "<<tested<<" first impossible vertex (7=none)";for(auto x:failures)cout<<" "<<x;cout<<" nodes "<<nodes<<"\n";
 }
}
