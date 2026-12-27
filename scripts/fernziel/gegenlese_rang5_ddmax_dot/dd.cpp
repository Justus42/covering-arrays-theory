#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
#include <cstdint>
using namespace std;
using U=uint64_t;
struct M{int a,b,c,d;};
int mod(int x){x%=7;return x<0?x+7:x;}
int enc(M m){return ((m.a*7+m.b)*7+m.c)*7+m.d;}
M dec(int x){return{x/343,x/49%7,x/7%7,x%7};}
int det(int x){auto m=dec(x);return mod(m.a*m.d-m.b*m.c);}
int mul0(int x,int y){auto a=dec(x),b=dec(y);return enc({mod(a.a*b.a+a.b*b.c),mod(a.a*b.b+a.b*b.d),mod(a.c*b.a+a.d*b.c),mod(a.c*b.b+a.d*b.d)});}
int add0(int x,int y){auto a=dec(x),b=dec(y);return enc({mod(a.a+b.a),mod(a.b+b.b),mod(a.c+b.c),mod(a.d+b.d)});}
int neg(int x){auto a=dec(x);return enc({mod(-a.a),mod(-a.b),mod(-a.c),mod(-a.d)});}
const int n=2401;
vector<uint16_t> mm(n*n),ss(n*n);
int mul(int x,int y){return mm[x*n+y];}
int sub(int x,int y){return ss[x*n+y];}
int add(int x,int y){return sub(x,neg(y));}
int invm[n];int id=enc({1,0,0,1});
vector<int>A,D; int B[42][48],DI[42],difInv[42][42];
U bad[n],pairOK[42][48][42];
long long nodes=0; vector<pair<int,int>> selected;
int target=41; vector<int> witness;
int pop(U x){return __builtin_popcountll(x);}
bool recurse(array<U,42> dom,int open,int depth){
 ++nodes;
 if(depth==target){return true;}
 int nonempty=0;U unionA=0;int d=-1,small=49;
 for(int k=0;k<42;k++)if(dom[k]){
  nonempty++;unionA|=dom[k];
  if(pop(dom[k])<small){d=k;small=pop(dom[k]);}
 }
 if(depth+nonempty<target||depth+pop(unionA)<target)return false;
 assert(d>=0);
 U v=dom[d];dom[d]=0;
 for(;v;v&=v-1){
  int a=__builtin_ctzll(v);auto next=dom;
  for(int k=0;k<42;k++)if(next[k])next[k]&=pairOK[d][a][k];
  // DD with all previously chosen edges; target remains one globally common selection.
  bool possible=true;
  for(auto [i,b]:selected){
   int F=mul(sub(B[d][a],B[i][b]),difInv[d][i]),E=sub(B[i][b],mul(F,D[i]));
   int count=0;
   for(int k=0;k<42;k++)if(next[k]){
    int T=add(F,mul(E,DI[k]));
    next[k]&=~bad[T];
    if(next[k])count++;
   }
   if(depth+1+count<target){possible=false;break;}
  }
  if(!possible)continue;
  selected.push_back({d,a});
  if(recurse(next,open-1,depth+1))return true;
  selected.pop_back();
 }
 if(depth+nonempty-1>=target&&recurse(dom,open-1,depth))return true;
 return false;
}
int main(int argc,char**argv){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){mm[i*n+j]=mul0(i,j);ss[i*n+j]=add0(i,neg(j));}
 for(int i=0;i<n;i++)if(det(i)){
  auto m=dec(i);int q=1;while(mod(q*det(i))!=1)++q;
  invm[i]=enc({mod(q*m.d),mod(-q*m.b),mod(-q*m.c),mod(q*m.a)});assert(mul(i,invm[i])==id);
 }
 // F49 = F7[t]/(t^2-5), multiply row coordinates, switch precisely norm squares.
 for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(a||b){
  int z=enc({a,b,mod(5*b),a});int norm=det(z);
  if(norm==1||norm==2||norm==4)z=mul(enc({1,0,0,6}),z);
  A.push_back(z);
 }
 sort(A.begin(),A.end());assert(A.size()==48);
 for(int i=0;i<48;i++){assert(det(A[i]));for(int j=0;j<i;j++)assert(det(sub(A[i],A[j])));}
 for(int x=0;x<n;x++){auto a=dec(x);if(!mod(a.a+a.d)&&det(x)==2)D.push_back(x);}
 assert(D.size()==42);
 for(int i=0;i<42;i++){
  DI[i]=invm[D[i]];assert(mul(D[i],D[i])==enc({5,0,0,5}));
  for(int j=0;j<42;j++)if(i!=j){int k=sub(D[i],D[j]);assert(det(k));difInv[i][j]=invm[k];}
  for(int a=0;a<48;a++)B[i][a]=mul(A[a],D[i]);
 }
 for(int T=0;T<n;T++)for(int a=0;a<48;a++)if(!det(sub(A[a],T)))bad[T]|=1ULL<<a;
 for(int i=0;i<42;i++)for(int a=0;a<48;a++)for(int j=0;j<42;j++)if(i!=j)
  for(int b=0;b<48;b++)if(a!=b&&det(sub(B[i][a],B[j][b])))pairOK[i][a][j]|=1ULL<<b;
 // Fixed axes, no normalization of selected pairs. Optional exact block test.
 array<U,42> dom{};if(argc>1&&string(argv[1])=="block"){
  int start=argc>2?atoi(argv[2]):0;
  for(int i=start;i<min(start+12,42);i++)dom[i]=(1ULL<<48)-1;
  target=min(12,42-start)-1;
 }else {for(auto &d:dom)d=(1ULL<<48)-1;if(argc>1)target=atoi(argv[1]);}
 cout<<"Dickson graph matrices "<<A.size()<<" D "<<D.size()<<" target "<<target<<"\n";
 bool yes=recurse(dom,42,0);
 cout<<"nodes "<<nodes<<" result "<<(yes?"YES":"NO")<<"\n";
 if(yes){
 assert((int)selected.size()==target);
 for(int i=0;i<target;i++)for(int j=i+1;j<target;j++){
  auto [d,a]=selected[i];auto [e,b]=selected[j];assert(d!=e&&a!=b&&det(sub(B[d][a],B[e][b])));
  for(int k=j+1;k<target;k++){
   auto [f,c]=selected[k];
   assert(det(sub(mul(sub(B[f][c],B[d][a]),difInv[f][d]),mul(sub(B[e][b],B[d][a]),difInv[e][d]))));
  }
 }
 for(auto [d,a]:selected)cout<<D[d]<<"/"<<A[a]<<" ";cout<<"\n";
}
}
