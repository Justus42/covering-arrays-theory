#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <numeric>
#include <unordered_set>
#include <fstream>
#include <string>
using namespace std;
using M=array<int,4>; using V=array<int,4>; using L=array<V,2>;
int p,N,q,sz;
int norm(int x){x%=p;return x<0?x+p:x;}
int inv(int x){x=norm(x);assert(x);for(int y=1;y<p;y++)if(x*y%p==1)return y;abort();}
int det(M a){return norm(a[0]*a[3]-a[1]*a[2]);}
M scale(M a,int t){for(int &x:a)x=norm(x*t);return a;}
M addm(M a,M b){for(int i=0;i<4;i++)a[i]=norm(a[i]+b[i]);return a;}
M mul(M a,M b){return {norm(a[0]*b[0]+a[1]*b[2]),norm(a[0]*b[1]+a[1]*b[3]),norm(a[2]*b[0]+a[3]*b[2]),norm(a[2]*b[1]+a[3]*b[3])};}
M inverse(M a){return scale({a[3],-a[1],-a[2],a[0]},inv(det(a)));}
int id(M a){int r=0;for(int x:a)r=r*p+x;return r;}
M dec(int x){M a;for(int i=3;i>=0;i--){a[i]=x%p;x/=p;}return a;}
M I={1,0,0,1}, Z={0,0,0,0};
int fnorm(int f){return norm((f%p)*(f%p)-N*(f/p)*(f/p));}
M fm(int f,bool anti){int a=f%p,b=f/p;return {a,norm((anti?-1:1)*N*b),b,norm((anti?-1:1)*a)};}
L line(int f,bool anti){if(f==q)return {{{0,0,1,0},{0,0,0,1}}};M a=fm(f,anti);return {{{1,0,a[0],a[2]},{0,1,a[1],a[3]}}};}
vector<L> spread(set<int> sw){vector<L>S;for(int i=0;i<=q;i++)S.push_back(line(i,i<q&&sw.count(fnorm(i))));return S;}
vector<int> chart(vector<L>&S,int i,int j){vector<vector<int>> a(4,vector<int>(8));for(int r=0;r<4;r++){for(int k=0;k<4;k++)a[r][k]=(k<2?S[i][k][r]:S[j][k-2][r]);a[r][4+r]=1;}
for(int c=0;c<4;c++){int k=c;while(k<4&&!a[k][c])k++;assert(k<4);swap(a[c],a[k]);int t=inv(a[c][c]);for(int &x:a[c])x=norm(x*t);for(k=0;k<4;k++)if(k!=c){t=a[k][c];for(int h=0;h<8;h++)a[k][h]=norm(a[k][h]-t*a[c][h]);}}
vector<int> C;
for(int k=0;k<=q;k++)if(k!=i&&k!=j){M x,y;for(int u=0;u<2;u++)for(int v=0;v<2;v++){int r=0,s=0;for(int z=0;z<4;z++){r+=a[u][4+z]*S[k][v][z];s+=a[2+u][4+z]*S[k][v][z];}x[2*u+v]=norm(r);y[2*u+v]=norm(s);}assert(det(x)&&det(y));C.push_back(id(mul(y,inverse(x))));}
assert(C.size()==q-1);for(int h=0;h<(int)C.size();h++)for(int k=0;k<h;k++)assert(det(addm(dec(C[h]),scale(dec(C[k]),-1))));
return C;}
struct Cos{int size;vector<int> ids;};
int maxflow(int B[16][16]){
 // network source -> left p+1 -> right p+1 -> sink
 int n=2*(p+1)+2,src=n-2,sink=n-1, a[32][32]={};
 for(int i=0;i<=p;i++){a[src][i]=p-1;a[i+p+1][sink]=p-1;
 for(int j=0;j<=p;j++)a[i][j+p+1]=min(B[i][j],p-2);}
 int res=0;
 while(true){int pred[32];fill(pred,pred+n,-1);pred[src]=src;int que[32],l=0,r=0;que[r++]=src;while(l<r&&pred[sink]<0){int i=que[l++];for(int j=0;j<n;j++)if(a[i][j]>0&&pred[j]<0){pred[j]=i;que[r++]=j;}}
 if(pred[sink]<0)break;
 int z=1000;for(int j=sink;j!=src;j=pred[j])z=min(z,a[pred[j]][j]);
 for(int j=sink;j!=src;j=pred[j]){a[pred[j]][j]-=z;a[j][pred[j]]+=z;}res+=z;
 }return res;
}
string key(int h,const vector<int>&s){string k;k.reserve(2*(s.size()+1));k.push_back(h);k.push_back(h>>8);for(int x:s){k.push_back(x&255);k.push_back(x>>8);}return k;}
int main(int argc,char**argv){
p=atoi(argv[1]);q=p*p;sz=q*q;N=2;while(true){bool sq=false;for(int i=1;i<p;i++)sq|=(i*i%p==N);if(!sq)break;N++;}
vector<int> G;for(int i=0;i<sz;i++)if(det(dec(i)))G.push_back(i);
vector<vector<int>> Fs;
set<vector<int>> seen;
for(int i:G){M T=dec(i);if(mul(T,T)!=scale(I,N))continue;vector<int> F;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)F.push_back(id(addm(scale(I,a),scale(T,b))));sort(F.begin(),F.end());if(seen.insert(F).second)Fs.push_back(F);}
assert(Fs.size()==p*(p-1)/2);
cout<<"p "<<p<<" fields "<<Fs.size()<<" GL "<<G.size()<<endl;
// For every pair of embedded fields, partition GL into double cosets.
// Record the fixed left/right projective classes of each matrix (unique in nondegenerate cosets).
int n=Fs.size(),nn=n*n;
vector<vector<int>> cids(nn,vector<int>(sz,-1)),rids=cids,sids=cids;
vector<vector<int>> sizes(nn);
vector<vector<int>> projs(nn);
vector<vector<int>> reps(n);
for(int f=0;f<n;f++){set<int> R;for(int A:Fs[f]){M a=dec(A);int x=*find_if(a.begin(),a.end(),[](int t){return t;});R.insert(id(scale(a,inv(x))));}reps[f]=vector<int>(R.begin(),R.end());assert(reps[f].size()==p+1);}
for(int f=0;f<n;f++)for(int g=0;g<n;g++){
 int k=f*n+g;
 for(int h:G)if(cids[k][h]<0){int idx=sizes[k].size();set<int> S;
  for(int r=0;r<=p;r++)for(int s=0;s<=p;s++)for(int t=1;t<p;t++){
   int u=id(scale(mul(mul(dec(reps[f][r]),dec(h)),dec(reps[g][s])),t));
   assert(cids[k][u]==-1||cids[k][u]==idx);cids[k][u]=idx;rids[k][u]=r;sids[k][u]=s;S.insert(u);
  }
  sizes[k].push_back(S.size());projs[k].push_back(h);
  assert(S.size()==q-1||S.size()==(p-1)*(p+1)*(p+1));
 }
 assert(accumulate(sizes[k].begin(),sizes[k].end(),0)==G.size());
}
// Conjugation of all embedded fields, independent exact identification.
vector<vector<int>> conj(sz,vector<int>(n,-1));vector<int> nons(n);
for(int f=0;f<n;f++){for(int x:Fs[f]){M a=dec(x);if(a[1]||a[2]||a[0]!=a[3]){nons[f]=x;break;}}}
vector<int> which(sz,-1);
for(int f=0;f<n;f++)for(int x:Fs[f]){M a=dec(x);if(a[1]||a[2]||a[0]!=a[3]){assert(which[x]==-1);which[x]=f;}}
for(int t:G)for(int f=0;f<n;f++)conj[t][f]=which[id(mul(mul(dec(t),dec(nons[f])),inverse(dec(t))))];
vector<vector<pair<int,int>>> canon(n,vector<pair<int,int>>(n,{-1,-1}));
for(int f=0;f<n;f++)for(int g=0;g<n;g++)if(f!=g){int best=n,T=-1;for(int t:G)if(conj[t][g]==0&&conj[t][f]<best){best=conj[t][f];T=t;}assert(T>=0&&best>0);canon[f][g]={best,T};}
// Each group action HzG, right projective reps (central scalars absorbed by left).
vector<vector<vector<int>>> actions(n);
set<int> htypes;for(int f=1;f<n;f++)htypes.insert(canon[f][0].first);
for(int h:htypes){set<int> P;for(int f:Fs[h])for(int g:Fs[0])P.insert(id(mul(dec(f),dec(g))));assert(P.size()==(p-1)*(p+1)*(p+1));for(int f:Fs[h])for(int g:reps[0]){vector<int>A(sz,-1);for(int x:P)A[x]=id(mul(mul(dec(f),dec(x)),dec(g)));actions[h].push_back(move(A));}}
unordered_set<string> orbitseen;
int totalorbs=0;ofstream out(argv[2]);assert(out);
int threshold=atoi(argv[3]); assert(p==5||p==7); bool allmarks=false,simple=false;for(int k=4;k<argc;k++){allmarks|=string(argv[k])=="all";simple|=string(argv[k])=="simple";}for(int f=0;f<n;f++){out<<"F "<<f;for(int x:Fs[f])out<<" "<<x;out<<"\n";}
int prim=2;for(;prim<p;prim++){set<int>S;int x=1;for(int i=0;i<p-1;i++){S.insert(x);x=x*prim%p;}if(S.size()==p-1)break;}
vector<set<int>> types;
if(p==7){ // all 3-class sets modulo rotation AND complement, choose exact subset representatives under rotation only
 set<set<int>> done;for(int i=1;i<p;i++)for(int j=i+1;j<p;j++)for(int k=j+1;k<p;k++){
 set<int> U={i,j,k}; if(done.count(U))continue; types.push_back(U);
 for(int t=1;t<p;t++){set<int> V;for(int a:U)V.insert(norm(t*a));done.insert(V);}
 }
 assert(done.size()==20); if(any_of(argv+4,argv+argc,[](const char* s){return string(s)=="alltypes";})){types.push_back({});types.push_back({1});types.push_back({1,3});types.push_back({1,2});types.push_back({1,6});}
}else types={{},{1},{1,2},{1,4}};

for(auto sw:types){
 auto S=spread(sw);
 vector<int> first={0,q};for(int m=1;m<p;m++)for(int f=1;f<q;f++)if(fnorm(f)==m){first.push_back(f);break;}
 if(allmarks){first.resize(q+1);iota(first.begin(),first.end(),0);}
 set<vector<int>> uniques;int raw=0;long long cases=0;int mx=0,mxcap=0;map<int,long long> hist,histcap; int thisorbs=0;
 array<int,5> best{};vector<int> bestmat; 
 for(int i:first)for(int j=0;j<=q;j++)if(i!=j){
 raw++;auto C=chart(S,i,j);sort(C.begin(),C.end());if(!uniques.insert(C).second)continue;
 for(int k=0;k<nn;k++){
  int ncos=sizes[k].size();int c[64]={};for(int v:C)c[cids[k][v]]++;
  for(int z=0;z<ncos;z++)if(sizes[k][z]>q-1){
   cases++;hist[c[z]]++;if(c[z]>mx)mx=c[z];
   // Counts of actual products, with cap p-1 per projective A and B direction.
   int r[16]={},s[16]={},B[16][16]={};for(int v:C)if(cids[k][v]==z){r[rids[k][v]]++;s[sids[k][v]]++;B[rids[k][v]][sids[k][v]]++;}
   int u=0,w=0;for(int h=0;h<=p;h++){u+=min(p-1,r[h]);w+=min(p-1,s[h]);}
   int cap=min(u,w); if(!simple)cap=min(cap,maxflow(B));histcap[cap]++;if(cap>mxcap){mxcap=cap;best={i,j,k/n,k%n,projs[k][z]};bestmat=C;}
   if(cap>=threshold){
    int m=projs[k][z], h=conj[id(inverse(dec(m)))][k/n],g=k%n;assert(h!=g);
    auto [H,T]=canon[h][g];M L=mul(dec(T),inverse(dec(m))),R=inverse(dec(T));
    vector<int> P;for(int v:C)if(cids[k][v]==z)P.push_back(id(mul(mul(L,dec(v)),R)));sort(P.begin(),P.end());
    string K=key(H,P);if(!orbitseen.count(K)){
      ++thisorbs;++totalorbs;
      // register all equivalent slope lists under left/right field actions.
      for(auto&A:actions[H]){vector<int> P2;for(int x:P){assert(A[x]>=0);P2.push_back(A[x]);}sort(P2.begin(),P2.end());orbitseen.insert(key(H,P2));}
      out<<H<<" "<<cap<<" "<<P.size();for(int x:P)out<<" "<<x;out<<"\n";
    }
   }
  }
 }
 }
 cout<<"type";for(int v:sw)cout<<" "<<v;cout<<" raw_marks "<<raw<<" distinct_exact_charts "<<uniques.size()<<" cases "<<cases<<" max "<<mx<<" capmax "<<mxcap<<endl;
 cout<<"new_orbits "<<thisorbs<<" total_orbits "<<totalorbs<<" seen_keys "<<orbitseen.size()<<endl;
 cout<<"hit_hist";for(auto h:hist)cout<<" "<<h.first<<":"<<h.second;cout<<endl;
 cout<<"capacity_hist";for(auto h:histcap)cout<<" "<<h.first<<":"<<h.second;cout<<endl;
 cout<<"max_witness (axes,fields,middle)";for(auto t:best)cout<<" "<<t;cout<<endl;
 cout<<"left_field";for(int v:Fs[best[2]])cout<<" "<<v;cout<<endl;
 cout<<"right_field";for(int v:Fs[best[3]])cout<<" "<<v;cout<<endl;
 cout<<"slopes";for(int v:bestmat){int k=best[2]*n+best[3];if(cids[k][v]==cids[k][best[4]])cout<<" "<<v;}cout<<endl;
}
return 0;
}
