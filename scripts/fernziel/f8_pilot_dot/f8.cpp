#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Match {
 vector<U> at[36];
 unordered_set<U> no;
 bool test(U left) {
  if(!left)return true;
  if(no.count(left))return false;
  vector<U> best;
  size_t opt=SIZE_MAX;
  for(U z=left;z;z&=z-1) {
   int x=__builtin_ctzll(z);
   vector<U> v;
   for(U e:at[x])if((e&left)==e){v.push_back(e);if(v.size()>=opt)break;}
   if(v.empty()){no.insert(left);return false;}
   if(v.size()<opt){opt=v.size();best=move(v);if(opt==1)break;}
  }
  for(U e:best)if(test(left^e))return true;
  no.insert(left);return false;
 }
};
int main(){
 vector<array<int,3>> triples;
 vector<array<int,2>> pairs;
 for(int a=0;a<6;++a)for(int b=a+1;b<6;++b){
  pairs.push_back({a,b});for(int c=b+1;c<6;++c)triples.push_back({a,b,c});
 }
 string label;int emb;
 while(cin>>label>>emb){
  vector<array<int,6>> X(81);
  for(auto&w:X)for(int&x:w){if(!(cin>>x)||x<0||x>=9)return 2;}
  bool hit[20][729]={};
  for(int t=0;t<20;++t){
   auto [a,b,c]=triples[t];
   for(auto&w:X)hit[t][81*w[a]+9*w[b]+w[c]]=true;
  }
  for(auto [a,b]:pairs){
   bool seen[81]={};
   for(auto&w:X){int z=9*w[a]+w[b];if(seen[z])return 3;seen[z]=true;}
  }
  vector<array<int,6>> C;
  for(int k=0;k<531441;++k){
   int b=k;array<int,6>w{};
   for(int&i:w){i=b%9;b/=9;}
   bool ok=true;
   for(int t=0;t<20;++t){auto[a,b,c]=triples[t];if(hit[t][81*w[a]+9*w[b]+w[c]]){ok=false;break;}}
   if(ok)C.push_back(w);
  }
  int failures=0;string first="-";int lo=99999,hi=0;
  for(auto [a,b]:pairs){
   array<vector<U>,81>E;
   for(auto&w:C){
    U e=0;int t=0;
    for(int j=0;j<6;++j)if(j!=a&&j!=b)e|=U(1)<<(9*t+++w[j]);
    E[9*w[a]+w[b]].push_back(e);
   }
   for(int i=0;i<81;++i){
    const auto &p=X[i];const auto &edges=E[9*p[a]+p[b]];
    lo=min(lo,int(edges.size()));hi=max(hi,int(edges.size()));
    U missing=0;int t=0;
    for(int j=0;j<6;++j)if(j!=a&&j!=b)missing|=U(1)<<(9*t+++p[j]);
    U target=((U(1)<<36)-1)^missing;
    Match M;
    for(U e:edges){
      if(e&missing)return 4;
      for(U z=e;z;z&=z-1)M.at[__builtin_ctzll(z)].push_back(e);
    }
    if(!M.test(target)){
      ++failures;
      if(first=="-")first=to_string(a)+":"+to_string(b)+":"+to_string(i)+":"+to_string(edges.size());
    }
   }
  }
  cout<<label<<" "<<emb<<" "<<C.size()<<" "<<failures<<" "<<lo<<" "<<hi<<" "<<first<<endl;
 }
}
