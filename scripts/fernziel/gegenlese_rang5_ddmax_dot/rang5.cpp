#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <numeric>
#include <string>
using namespace std;
using P=array<int,11>; using U=uint64_t;
int inv[11]; int mod(int a){a%=11;return a<0?a+11:a;}
U pack(const P& x){U z=0;for(int a:x)z=z*11+a;return z;}
P normal(P v,int a=0,int b=1){int s=inv[mod(v[b]-v[a])],c=v[a];assert(s);for(int& x:v)x=mod((x-c)*s);return v;}
P invert(const P& x){P y;for(int i=0;i<11;i++)y[x[i]]=i;return y;}
P compose(const P& x,const P& y){P z;for(int i=0;i<11;i++)z[i]=x[y[i]];return z;}
int dot(const P& x,const P& y){int s=0;for(int i=0;i<11;i++)s+=x[i]*y[i];return mod(s);}
P comb(const P& x,const P& y,int a,int b){P z;for(int i=0;i<11;i++)z[i]=mod(a*x[i]+b*y[i]);return z;}
P proj(P x){int c=x[0];for(int& v:x)v=mod(v-c);int s=0;for(int v:x)if(v){s=inv[v];break;}assert(s);for(int& v:x)v=mod(v*s);return x;}
using Edge=pair<int,int>;
int main(int argc,char**argv){
for(int a=1;a<11;a++)for(int b=1;b<11;b++)if(mod(a*b)==1)inv[a]=b;
P id; iota(id.begin(),id.end(),0);
unordered_map<U,int> orbits;vector<P> reps;
P g=id;
do {
 if(orbits.count(pack(g)))continue;
 int i=reps.size();reps.push_back(g);
 for(P h:{g,invert(g)})for(int a=1;a<11;a++)for(int b=0;b<11;b++){
  P z;for(int j=0;j<11;j++)z[j]=h[(a*j+b)%11];z=normal(z);
  auto [it,ok]=orbits.emplace(pack(z),i);assert(ok||it->second==i);
 }
}while(next_permutation(g.begin()+2,g.end()));
int ort=0;for(auto& x:reps)ort+=dot(id,x)==0;
cout<<"orbits "<<reps.size()-1<<" orth "<<ort-1<<" nonorth "<<reps.size()-ort<<" points "<<orbits.size()<<"\n";
assert(orbits.size()==362880&&reps.size()==1837&&ort==173);
if(argc>1&&string(argv[1])=="anchors"){for(size_t k=1;k<reps.size();k++)if(dot(id,reps[k]))cout<<k<<endl;return 0;}
P y={0,1,2,3,4,5,6,8,7,10,9};assert(reps[3]==y);
vector<P> full;unordered_set<U> fullset;
vector<int> perm={1,2,3,4,5};
do{for(int mask=0;mask<32;mask++){
  P z{};z[3]=0;for(int j=1;j<=5;j++){int t=perm[j-1];if(mask>>(j-1)&1)t=11-t;z[(3+j)%11]=t;z[(3-j+11)%11]=mod(-t);}
  z=normal(z);if(fullset.insert(pack(z)).second)full.push_back(z);
}}while(next_permutation(perm.begin(),perm.end()));
sort(full.begin(),full.end());assert(full.size()==384);
if(argc>1&&string(argv[1])=="codes"){int k=0;P z=id;do{if(fullset.count(pack(z)))cout<<k<<"\n";k++;}while(next_permutation(z.begin()+2,z.end()));return 0;}
auto ok=[&](const P& a,const P& b){return dot(a,b)==0||orbits.at(pack(compose(b,invert(a))))>=3;};
vector<P> A;for(auto& x:full)if(x==id||x==y||(ok(id,x)&&ok(y,x)))A.push_back(x);
assert(A.size()==374);
int ix=find(A.begin(),A.end(),id)-A.begin(),iy=find(A.begin(),A.end(),y)-A.begin();
Edge anchor={min(ix,iy),max(ix,iy)};
vector<Edge> edges;for(int i=0;i<(int)A.size();i++)for(int j=i+1;j<(int)A.size();j++)if(ok(A[i],A[j]))edges.push_back({i,j});
cout<<"odd space permutations "<<full.size()<<" candidates "<<A.size()<<" initial edges "<<edges.size()<<"\n";
for(char rule: {'D','G','S'}){
 auto E=edges;int rounds=0;bool lost=false;
 while(true){
  size_t prev=E.size();rounds++;
  if(rule=='S'){
   unordered_map<U,int> count;
   for(auto [i,j]:E)for(int t=1;t<11;t++)++count[pack(proj(comb(A[i],A[j],1,t)))];
   vector<Edge> next;
   for(auto e:E){auto [i,j]=e;bool keep=true;for(int t=1;t<11;t++){U z=pack(proj(comb(A[i],A[j],1,t)));if(!fullset.count(z)&&count[z]<2)keep=false;}if(keep)next.push_back(e);}
   E.swap(next);
  }else{
   for(int a=0;a<11&&!E.empty();a++)for(int b=a+1;b<11&&!E.empty();b++){
    vector<P> Z;for(auto x:A)Z.push_back(normal(x,a,b));
    unordered_set<U> PZ;for(auto x:full)PZ.insert(pack(normal(x,a,b)));
    for(int t=rule=='D'?1:2;t<=(rule=='D'?1:10);t++){
     unordered_map<U,int> count;vector<array<U,2>> im;im.reserve(E.size());
     for(auto [i,j]:E){
      U u=pack(rule=='D'?comb(Z[i],Z[j],1,-1):comb(Z[i],Z[j],1-t,t));
      U v=pack(rule=='D'?comb(Z[j],Z[i],1,-1):comb(Z[j],Z[i],1-t,t));
      ++count[u];++count[v];im.push_back({u,v});
     }
     int need=rule=='G'&&2*t%11==1?3:2;
     vector<Edge> next;
     for(size_t h=0;h<E.size();h++){bool keep=true;for(U u:im[h])if((rule=='D'||!PZ.count(u))&&count[u]<need)keep=false;if(keep)next.push_back(E[h]);}
     E.swap(next);
    }
   }
  }
  lost=find(E.begin(),E.end(),anchor)==E.end();
  cout<<"rule "<<rule<<" round "<<rounds<<" edges "<<E.size()<<" anchor "<<(lost?"absent":"present")<<"\n";
  if(lost||E.size()==prev)break;
 }
 // No degree filter, no other rule in this loop.
}
}
