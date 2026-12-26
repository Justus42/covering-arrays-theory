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
 pw[0]=1;for(int j=1;j<=9;j++)if(j<9)pw[j]=p*pw[j-1];for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1)inv[a]=b;
 // degree j coefficient of delta at t: delta_t(X)=1-(X-t)^10
 // compute expansion directly, no interpolation assumptions; degree10 cancels for every permutation
 for(int t=0;t<p;t++){vector<int>a{1};for(int m=0;m<10;m++){vector<int>b(a.size()+1);for(int j=0;j<(int)a.size();j++){b[j]=(b[j]+(p-t)*a[j])%p;b[j+1]=(b[j+1]+a[j])%p;}a=b;}for(int j=0;j<=10;j++)coeff[t][j]=(p+(j==0)-a[j])%p;}
 vector<int>Plo; map<int,vector<int>> groups;array<int,p>v{};iota(v.begin(),v.end(),0);int num=0, low6=0;
 do{num++;int a[11]={};for(int j=1;j<=10;j++){for(int t=0;t<p;t++)a[j]+=coeff[t][j]*v[t];a[j]%=p;}assert(!a[10]);if(!a[7]&&!a[8]&&!a[9])low6++;int j=9;while(j>3&&!a[j])--j;if(j<=3){int x=0;for(int k=1;k<=3;k++)x+=a[k]*pw[k-1];Plo.push_back(norm4(x));continue;}int z=inv[a[j]],key=0,x=pw[3];for(int k=4;k<=9;k++)key+=a[k]*z%p*pw[k-4];for(int k=1;k<=3;k++)x+=a[k]*z%p*pw[k-1];groups[key].push_back(x);
 }while(next_permutation(v.begin()+2,v.end()));
 sort(Plo.begin(),Plo.end());assert(Plo[0]==1);assert(set<int>(Plo.begin(),Plo.end()).size()==Plo.size());
 assert(low6==276);cout<<"independent degree<=6 "<<low6<<"\n";cout<<"permutation rays "<<num<<" lower "<<Plo.size()<<" groups "<<groups.size()<<"\n";
 map<int,int>hist;int pass=0,maxg=0;vector<int> survivor; long long cl=0;
 for(auto &[key,g]:groups){hist[g.size()]++;maxg=max(maxg,(int)g.size());vector<int> P=Plo;P.insert(P.end(),g.begin(),g.end());assert(set<int>(P.begin(),P.end()).size()==P.size());auto r=test(P);if(r.cl){pass++;cl+=r.cl;survivor.push_back(key); cerr<<key<<" "<<g.size()<<" "<<r.cl; for(int a:P)cerr<<" "<<a; cerr<<"\n";}}
 cout<<"sizes ";for(auto [k,v]:hist)cout<<k<<":"<<v<<" ";cout<<"\n";
 cout<<"surviving groups "<<pass<<" rank4 cliques "<<cl<<" max extra "<<maxg<<"\n";
 for(int i=0;i<min(10,(int)survivor.size());i++)cout<<survivor[i]<<" ";cout<<"\n";
}
