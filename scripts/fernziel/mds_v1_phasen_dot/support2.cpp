#include <bits/stdc++.h>
using namespace std;
constexpr int p=11;
int pw[11],inv[p],coeff[p][p];
int norm4(int x){int pow=1,u=x,a=0;while(u){a=u%p;u/=p;pow*=p;}if(!a)return 0;int t=inv[a],r=0;for(int j=0;j<4;j++){r+=(x%p)*t%p*pw[j];x/=p;}return r;}
int sum4(int x,int y,int t){int r=0;for(int j=0;j<4;j++){r+=((x%p+t*(y%p))%p)*pw[j];x/=p;y/=p;}return norm4(r);}
int rank4(vector<int> v){int b[4]={},r=0;for(int x:v){for(int j=3;j>=0;j--){int t=x/pw[j]%p;if(!t)continue;if(!b[j]){b[j]=norm4(x);r++;break;}int y=b[j],z=0;for(int k=0;k<4;k++){z+=((x%p+p-t*(y%p)%p)%p)*pw[k];x/=p;y/=p;}x=z;}}return r;}
struct Result{int rank; int cl;};
Result test(vector<int> P){
 int n=P.size(); vector<char> in(pw[4]);for(int x:P)in[x]=1;vector<int> cnt(pw[4]);vector<pair<int,int>> pairs;vector<array<int,10>> sec; // zero means allowed point
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){pairs.emplace_back(i,j);array<int,10> a{};for(int t=1;t<p;t++){int x=sum4(P[i],P[j],t);if(!in[x]){a[t-1]=x;cnt[x]++;}}sec.push_back(a);}
 vector<int> live(pairs.size());iota(live.begin(),live.end(),0);
 while(1){vector<int> next,drop;for(int e:live){bool ok=true;for(int x:sec[e])if(x&&cnt[x]<2){ok=false;break;}(ok?next:drop).push_back(e);}if(drop.empty())break;for(int e:drop)for(int x:sec[e])if(x)cnt[x]--;live.swap(next);}
 vector<vector<char>>adj(n,vector<char>(n));for(int e:live){auto [i,j]=pairs[e];adj[i][j]=adj[j][i]=1;}
 int cl=0;for(int i=1;i<n;i++)if(adj[0][i])for(int j=i+1;j<n;j++)if(adj[0][j]&&adj[i][j])for(int k=j+1;k<n;k++)if(adj[0][k]&&adj[i][k]&&adj[j][k]&&rank4({P[0],P[i],P[j],P[k]})==4)cl++;
 return {rank4(P),cl};
}

int main(){
 pw[0]=1;for(int j=1;j<=4;j++)pw[j]=p*pw[j-1];for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1)inv[a]=b;
 vector<int>P;int x;while(cin>>x)P.push_back(x);int n=P.size();assert(n<=25);
 vector<int> idx(pw[4],-1);for(int i=0;i<n;i++)idx[P[i]]=i;
 vector<vector<unsigned>> E(pw[4]);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int t=1;t<p;t++)E[sum4(P[i],P[j],t)].push_back((1u<<i)|(1u<<j));
 vector<pair<int,vector<unsigned>>> checks;for(int a=1;a<pw[4];a++)if(!E[a].empty())checks.emplace_back(a,E[a]);
 sort(checks.begin(),checks.end(),[&](auto &a,auto &b){return make_pair(idx[a.first]>=0,a.second.size())<make_pair(idx[b.first]>=0,b.second.size());});
 map<int,long long>hist;
 for(unsigned mask=1;mask<(1u<<n);mask+=2){bool ok=true;for(auto &[a,es]:checks){if(idx[a]>=0 && ((mask>>idx[a])&1))continue;int n=0;for(unsigned e:es)if((mask&e)==e&&++n==2)break;if(n==1){ok=false;break;}}if(ok){vector<int>v;for(int i=0;i<n;i++)if(mask>>i&1)v.push_back(P[i]);hist[rank4(v)]++;}}
 cout<<"direct subsets "<<(1u<<(n-1))<<" ranks ";for(auto [k,v]:hist)cout<<k<<":"<<v<<" ";cout<<"\n";
}
