#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
const int p=7,q=49,inf=49;
int addt[q][q],mult[q][q],neg[q],inv[q],divt[q][q];
int mod(int x){x%=p;return x<0?x+p:x;}
void init(){for(int a=0;a<q;a++)for(int b=0;b<q;b++){
 addt[a][b]=mod(a%p+b%p)+p*mod(a/p+b/p);
 mult[a][b]=mod((a%p)*(b%p)+3*(a/p)*(b/p))+p*mod((a%p)*(b/p)+(a/p)*(b%p));
 if(!addt[a][b])neg[a]=b;if(mult[a][b]==1)inv[a]=b;
}for(int a=0;a<q;a++)for(int b=1;b<q;b++)divt[a][b]=mult[a][inv[b]];}
int sub(int a,int b){return addt[a][neg[b]];}
int powf(int a,int n){int r=1;while(n){if(n&1)r=mult[r][a];a=mult[a][a];n>>=1;}return r;}
int slope(int a,int b,int x,int y){return x==a?inf:divt[sub(y,b)][sub(x,a)];}
vector<int> H; vector<U> pencil; vector<int> L[2];
int mob(int z,int a,int b,int c){
 // send a to 0, b to infinity, normalize multiplier c.
 if(z==a)return 0;if(z==b)return inf;
 if(a==inf)return mult[c][inv[sub(z,b)]];
 if(b==inf)return mult[c][sub(z,a)];
 if(z==inf)return c;
 return mult[c][divt[sub(z,a)][sub(z,b)]];
}
void geom(){
 H={0,inf};for(int a=1;a<q;a++)if(powf(a,12)==1)H.push_back(a);assert(H.size()==14);
 set<U> S;for(int a:H)for(int b:H)if(a!=b)for(int c=1;c<q;c++){U m=0;for(int z:H)m|=U(1)<<mob(z,a,b,c);assert(__builtin_popcountll(m)==14&&(m&1)&&(m>>inf&1));S.insert(m);}
 pencil.assign(S.begin(),S.end());
 for(int z:H)if(z!=inf)L[0].push_back(z);
 for(int z:H){if(z==1)continue;L[1].push_back(z==inf?0:inv[sub(z,1)]);}
 for(auto &a:L){sort(a.begin(),a.end());assert(a.size()==13&&unique(a.begin(),a.end())==a.end());}
 cout<<"harmonic pencils containing 0,infty "<<pencil.size()<<" finite lists";
 for(auto&a:L){cout<<" |";for(int v:a)cout<<" "<<v;}cout<<"\n";
}
vector<int> X,Y;int kx,ky;int tx,ty;int need=12,threshold=3;
int ax[13],ay[13];int poss[13];int nb=0;long long cases=0,rootmatch=0,nodes=0,complete=0,rej=0,prune=0; bool stop=false;int maxext=0;map<int,long long> hist;map<int,string> witnesses;
unordered_map<U,bool> memo;
bool harmonic(U s){
 auto it=memo.find(s);if(it!=memo.end())return it->second;
 for(U m:pencil)if((s&~m)==0){memo.emplace(s,true);return true;}
 memo.emplace(s,false);return false;
}
bool ok_point(int a,int b){
 // Arc with two points at infinity, different a,b automatically by matching.
 for(int i=0;i<nb;i++)for(int j=0;j<i;j++)
 if(mult[sub(a,ax[i])][sub(b,ay[j])]==mult[sub(a,ax[j])][sub(b,ay[i])])return false;
 return true;
}
bool check_ext(){
 int bad=0;for(int i=0;i<nb;i++){U s=1|(U(1)<<inf);for(int j=0;j<nb;j++)if(i!=j)s|=U(1)<<slope(ax[i],ay[i],ax[j],ay[j]);if(!harmonic(s))bad++;}
 maxext=max(maxext,nb-bad+2);
 if(bad>15-need){prune++;return false;}return true;
}
bool hasmatching(int left,int right){
 int match[13];fill(match,match+13,-1);
 auto aug=[&](auto &self,int i,int&seen)->bool{
  for(int m=poss[i]&right&~seen;m;m&=m-1){int j=__builtin_ctz(m);seen|=1<<j;if(match[j]<0||self(self,match[j],seen)){match[j]=i;return true;}}
  return false;
 };
 for(int m=left;m;m&=m-1){int i=__builtin_ctz(m),seen=0;if(!aug(aug,i,seen))return false;}return true;
}
void dfs(int left,int right){
 nodes++;if(!left){
  complete++;int ext=2;for(int i=0;i<nb;i++){U u=1|(U(1)<<inf);for(int j=0;j<nb;j++)if(i!=j)u|=U(1)<<slope(ax[i],ay[i],ax[j],ay[j]);ext+=harmonic(u);}
  hist[ext]++;{
 vector<pair<int,int>> V;for(int u=0;u<nb;u++)V.emplace_back(ax[u],ay[u]);sort(V.begin(),V.end());
 cout<<"LEAF "<<tx<<" "<<ty<<" "<<ax[0]<<","<<ay[0]<<" ext "<<ext<<" |";for(auto[a,b]:V)cout<<" "<<a<<","<<b;cout<<"\n";
 }if(!witnesses.count(ext)){ostringstream o;o<<"WITNESS type "<<tx<<" "<<ty<<" extreme "<<ext<<" |";vector<pair<int,int>> V;for(int i=0;i<nb;i++)V.emplace_back(ax[i],ay[i]);sort(V.begin(),V.end());for(auto[a,b]:V)o<<" "<<a<<","<<b;witnesses[ext]=o.str();}
  return;
 }
 int best=-1,mask=0,n=99;
 for(int m=left;m;m&=m-1){int i=__builtin_ctz(m),s=0;for(int v=poss[i]&right;v;v&=v-1){int j=__builtin_ctz(v);if(ok_point(X[i],Y[j]))s|=1<<j;}int r=__builtin_popcount(s);if(r<n){best=i;mask=s;n=r;}if(!n)break;}
 if(!mask){rej++;return;}
 for(int m=mask;m;m&=m-1){int j=__builtin_ctz(m);ax[nb]=X[best];ay[nb]=Y[j];nb++;if(check_ext())dfs(left^(1<<best),right^(1<<j));nb--;if(stop)return;}
}
int main(int argc,char**argv){
 if(argc>1)need=atoi(argv[1]);init();geom();for(tx=0;tx<2;tx++)for(ty=0;ty<2;ty++){
 X=L[tx];Y=L[ty];cases=rootmatch=nodes=complete=rej=prune=0;maxext=0;memo.clear();hist.clear();witnesses.clear();
 for(kx=0;kx<13;kx++)for(ky=0;ky<13;ky++){
  ax[0]=X[kx];ay[0]=Y[ky];nb=1;
  for(U S:pencil){cases++;
   for(int a=0;a<13;a++){poss[a]=0;if(a==kx)continue;for(int b=0;b<13;b++)if(b!=ky&&(S>>slope(X[kx],Y[ky],X[a],Y[b])&1))poss[a]|=1<<b;}
   int left=8191^(1<<kx),right=8191^(1<<ky);
   if(!hasmatching(left,right))continue;rootmatch++;dfs(left,right);if(stop)goto end;
  }
 }
 end: cout<<"type "<<tx<<" "<<ty<<" need "<<need<<" cases "<<cases<<" rootmatch "<<rootmatch<<" nodes "<<nodes<<" reject "<<rej<<" prune "<<prune<<" complete "<<complete<<" maxpartialext "<<maxext<<" memo "<<memo.size()<<"\n";
 for(auto [e,n]:hist)cout<<"extreme "<<e<<" normalized anchored leaves "<<n<<"\n";for(auto [e,w]:witnesses)cout<<w<<"\n";if(stop)return 0;
 }
}
