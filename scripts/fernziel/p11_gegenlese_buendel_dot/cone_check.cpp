#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <set>
#include <cassert>
#include <numeric>
#include <map>
using namespace std;
using Row=vector<int>;
const int p=11;
vector<Row> AS={{0,1,1,2},{1,0,2,1},{1,1,3,3},{1,2,10,7},{1,3,6,4},{1,4,5,2},{1,5,7,0},{1,6,9,5},{1,7,8,6},{1,8,4,9},{1,9,0,8},{1,10,1,10}};
vector<Row> BS={{0,1,7,7},{1,0,1,4},{1,1,8,0},{1,2,4,7},{1,3,0,3},{1,4,3,2},{1,5,6,10},{1,6,7,5},{1,7,2,6},{1,8,10,9},{1,9,9,1},{1,10,5,8}};
vector<Row> APS(){auto a=AS;int x[]={2,2,4,5,7,6,1,8,10,3,9,0};for(int i=0;i<12;i++)a[i].push_back(x[i]);return a;}
vector<Row> words(vector<Row> S){set<Row>a;for(auto v:S)for(int t=0;t<p;t++)for(int l=0;l<p;l++){Row r={t};for(int x:v)r.push_back((t+l*x)%p);a.insert(r);}return {a.begin(),a.end()};}
bool cyclic(const array<array<int,p>,p>& L){array<int,p> inv;for(int y=0;y<p;y++)inv[L[0][y]]=y;set<array<int,p>> rs;for(auto r:L){array<int,p>x;for(int j=0;j<p;j++)x[j]=r[inv[j]];rs.insert(x);}assert(rs.size()==p);array<int,p> one,g; iota(one.begin(),one.end(),0);for(auto r:rs)if(r!=one){g=r;break;}set<array<int,p>> generated;auto x=one;for(int k=0;k<p;k++){generated.insert(x);for(int j=0;j<p;j++)x[j]=g[x[j]];}return generated==rs;}
void checkOA(const vector<Row>& C){int n=C[0].size();assert(C.size()==1331);for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){vector<int> hits(1331);for(auto& x:C)hits[121*x[a]+11*x[b]+x[c]]++;assert(all_of(hits.begin(),hits.end(),[](int h){return h==1;}));}int cyc=0,total=0;for(int i=0;i<n;i++)for(int v=0;v<p;v++)for(int a=0;a<n;a++)if(a!=i)for(int b=a+1;b<n;b++)if(b!=i)for(int c=b+1;c<n;c++)if(c!=i){array<array<int,p>,p> L;for(auto& r:L)r.fill(-1);for(auto& r:C)if(r[i]==v){assert(L[r[a]][r[b]]==-1);L[r[a]][r[b]]=r[c];}for(auto r:L)assert(find(r.begin(),r.end(),-1)==r.end());cyc+=cyclic(L);total++;}cout<<"n "<<n<<" OA yes, cyclic "<<cyc<<"/"<<total<<endl;assert(!cyc);}
// All possible new-symbol fibres are exact covers of pair-value items.
struct DLX{vector<int> l,r,u,d,col,row,size;int m;vector<int> sel;vector<vector<int>> ans;long long nodes=0;
 DLX(int m):m(m){l.resize(m+1);r.resize(m+1);u.resize(m+1);d.resize(m+1);col.resize(m+1);row.resize(m+1,-1);size.resize(m+1);for(int i=0;i<=m;i++){l[i]=(i?i-1:m);r[i]=(i==m?0:i+1);u[i]=d[i]=i;col[i]=i;}}
 void add(int v,const vector<int>& a){int first=-1,last=-1;for(int z:a){int c=z+1,i=l.size();l.push_back(i);r.push_back(i);u.push_back(u[c]);d.push_back(c);col.push_back(c);row.push_back(v);d[u[c]]=i;u[c]=i;size[c]++;if(first==-1)first=i;else{r[last]=i;l[i]=last;r[i]=first;l[first]=i;}last=i;}}
 void cover(int c){r[l[c]]=r[c];l[r[c]]=l[c];for(int i=d[c];i!=c;i=d[i])for(int j=r[i];j!=i;j=r[j]){u[d[j]]=u[j];d[u[j]]=d[j];size[col[j]]--;}}
 void unc(int c){for(int i=u[c];i!=c;i=u[i])for(int j=l[i];j!=i;j=l[j]){size[col[j]]++;u[d[j]]=j;d[u[j]]=j;}r[l[c]]=c;l[r[c]]=c;}
 void solve(){nodes++;if(r[0]==0){auto a=sel;sort(a.begin(),a.end());ans.push_back(move(a));return;}int c=r[0];for(int j=r[c];j;j=r[j])if(size[j]<size[c])c=j;if(!size[c])return;cover(c);for(int i=d[c];i!=c;i=d[i]){sel.push_back(row[i]);for(int j=r[i];j!=i;j=r[j])cover(col[j]);solve();for(int j=l[i];j!=i;j=l[j])unc(col[j]);sel.pop_back();}unc(c);}
};
void extend(const vector<Row>& C){int n=C[0].size(),k=n*(n-1)/2;DLX X(121*k);for(int i=0;i<(int)C.size();i++){vector<int> a;int j=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++,j++)a.push_back(j*121+C[i][u]*11+C[i][v]);X.add(i,a);}X.solve();for(auto& a:X.ans)assert(a.size()==121);sort(X.ans.begin(),X.ans.end());assert(adjacent_find(X.ans.begin(),X.ans.end())==X.ans.end());DLX Y(C.size());map<int,int> h;vector<int> frequency(C.size());for(int i=0;i<(int)X.ans.size();i++){Y.add(i,X.ans[i]);for(int j:X.ans[i])frequency[j]++;}for(int x:frequency)h[x]++;Y.solve();cout<<"net fibres="<<X.ans.size()<<" nodes="<<X.nodes<<" covers="<<Y.ans.size()<<" zero-word fibres="<<frequency[0]<<" word1 fibres="<<frequency[1]<<" histogram:";for(auto [x,y]:h)cout<<" "<<x<<":"<<y;cout<<endl;}
int main(){for(auto a:{AS,BS,APS()}){auto C=words(a);checkOA(C);extend(C);}}

