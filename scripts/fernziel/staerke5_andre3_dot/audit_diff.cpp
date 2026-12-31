// Independent canonicalisation of *sets* of product slopes.
// Does not generate any spreads, use max flow, or make DD decisions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int p,q;
using A=array<int,4>;using K=array<uint64_t,7>;
A de(int x){A a{};for(int j=3;j>=0;j--){a[j]=x%p;x/=p;}return a;}
int en(A a){int r=0;for(int v:a)r=p*r+v%p;return r;}
int mm(int X,int Y){auto a=de(X),b=de(Y);return en({a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]});}
struct Row{int h,cap;vector<int>s;};
struct Data{vector<vector<int>> F;vector<Row> R;};
Data read(const string&name){ifstream in(name);assert(in);Data d;string l;while(getline(in,l)){if(l.empty())continue;istringstream x(l);if(l[0]=='F'){string t;int i,v;x>>t>>i;assert(i==(int)d.F.size());d.F.emplace_back();while(x>>v)d.F.back().push_back(v);}else{Row r;int n; x>>r.h>>r.cap>>n; r.s.resize(n);for(int &v:r.s)x>>v;assert(is_sorted(r.s.begin(),r.s.end()));d.R.push_back(r);}}return d;}
struct Audit{
 const vector<vector<int>>&F;map<int,vector<int>> prod;map<int,vector<vector<int>>> act;
 Audit(const vector<vector<int>>&f):F(f){}
 K canon(const Row&r){
  int h=r.h;assert(h>0&&h<(int)F.size());
  if(!prod.count(h)){
   set<int>S;for(int a:F[h])for(int b:F[0])S.insert(mm(a,b));
   assert(S.size()==(p-1)*(p+1)*(p+1));prod[h]=vector<int>(S.begin(),S.end());
   // All actions, including redundant simultaneous scalars, then dedup.
   set<vector<int>> actions;
   for(int a:F[h])for(int b:F[0]){
    vector<int> v;for(int x:prod[h]){int z=mm(mm(a,x),b);auto k=lower_bound(prod[h].begin(),prod[h].end(),z);assert(k!=prod[h].end()&&*k==z);v.push_back(k-prod[h].begin());}
    actions.insert(move(v));
   }
   assert(actions.size()==S.size());act[h]=vector<vector<int>>(actions.begin(),actions.end());
  }
  vector<int> ids;for(int s:r.s){auto k=lower_bound(prod[h].begin(),prod[h].end(),s);assert(k!=prod[h].end()&&*k==s);ids.push_back(k-prod[h].begin());}
  K best;best.fill(UINT64_MAX);for(auto&a:act[h]){K m{};m[6]=h;for(int x:ids){int k=a[x];assert(k<384);m[k/64]|=1ull<<(k%64);}best=min(best,m);}
  return best;
 }
 set<K> get(Data&d){set<K> S;for(auto&r:d.R){bool new_=S.insert(canon(r)).second;assert(new_);}return S;}
};
int main(int argc,char**argv){
 p=atoi(argv[1]);q=p*p;Data a=read(argv[2]),b=read(argv[3]);assert(a.F==b.F);
 Audit A(a.F);auto S=A.get(a),T=A.get(b);assert(includes(T.begin(),T.end(),S.begin(),S.end()));
 cout<<"independent orbit subset audit p "<<p<<" "<<S.size()<<" in "<<T.size()<<endl;
 ofstream out(argv[4]);assert(out);
 for(int i=0;i<(int)b.F.size();i++){out<<"F "<<i;for(int x:b.F[i])out<<" "<<x;out<<endl;}
 int missing=0;for(auto&r:b.R)if(!S.count(A.canon(r))){missing++;out<<r.h<<" "<<r.cap<<" "<<r.s.size();for(int x:r.s)out<<" "<<x;out<<endl;}
 cout<<"unmatched raw forms "<<missing<<endl;assert(missing==(int)(T.size()-S.size()));
}
