#include "base.h"
using R=array<int,4>;using W=array<R,4>;
int dot(R a,R b){int x=0;for(int i=0;i<4;i++)x+=a[i]*b[i];return r(x);}
W inverse4(W A){array<array<int,8>,4>B{};for(int i=0;i<4;i++){for(int j=0;j<4;j++)B[i][j]=A[i][j];B[i][4+i]=1;}
 for(int j=0;j<4;j++){int k=j;while(k<4&&!B[k][j])k++;assert(k<4);swap(B[k],B[j]);int u=1;while(r(u*B[j][j])!=1)u++;for(int i=0;i<8;i++)B[j][i]=r(B[j][i]*u);for(int k=0;k<4;k++)if(k!=j){int v=B[k][j];for(int i=0;i<8;i++)B[k][i]=r(B[k][i]-v*B[j][i]);}}
 W C;for(int i=0;i<4;i++)for(int j=0;j<4;j++)C[i][j]=B[i][4+j];return C;}
vector<int> lines,Ds,Z;map<int,int> li;int INF;vector<vector<int>> per;
array<R,2> rows(int x){if(x==INF)return {R{0,0,1,0},R{0,0,0,1}};auto[a,b,c,d]=mat[x];return {R{1,0,a,b},R{0,1,c,d}};}
bool complementary(int a,int b){if(a==INF||b==INF)return a!=b;return detv[add(a,sc(b,-1))]!=0;}
vector<pair<int,int>> labelled(int x,int y){ // ordered mark x = graph zero, y = graph infinity
 auto u=rows(x),v=rows(y);W E{u[0],u[1],v[0],v[1]},C=inverse4(E),CT=C;for(int i=0;i<4;i++)for(int j=0;j<4;j++)CT[i][j]=C[j][i];
 vector<pair<int,int>>S;
 for(int z:lines)if(complementary(x,z)&&complementary(y,z)){auto a=rows(z);R s,t;for(int i=0;i<4;i++){s[i]=dot(a[0],CT[i]);t[i]=dot(a[1],CT[i]);}int A=enc(s[0],s[1],t[0],t[1]),B=enc(s[2],s[3],t[2],t[3]);assert(detv[A]&&detv[B]);S.push_back({mul(inv[A],B),z});}
 sort(S.begin(),S.end());assert(unique(S.begin(),S.end())==S.end());return S;
}
vector<int> graphs(int x,int y){vector<int>S;for(auto [g,z]:labelled(x,y))S.push_back(g);return S;}
struct Edge2{int a,b,d;};
int subm(int a,int b){return add(a,sc(b,-1));}
bool pairOK(Edge2 a,Edge2 b){return a.a!=b.a&&a.b!=b.b&&a.d!=b.d&&detv[subm(a.a,b.a)]&&detv[subm(a.b,b.b)];}
bool tripleOK(Edge2 a,Edge2 b,Edge2 c){int v=subm(b.d,a.d);assert(detv[v]);return detv[subm(subm(c.b,a.b),mul(mul(subm(b.b,a.b),inv[v]),subm(c.d,a.d)))]!=0;}
long long nodes=0;int maxedges=0,caps=0,pos=0;
struct Tree{
 vector<Edge2>E;vector<int>chosen,ans;
 long long visits=0,limit=2000000;bool cap=false;
 bool rec(vector<vector<int>>V,int need){
  if(!need){ans=chosen;return true;}if(++visits>limit){cap=true;return false;}
  int cnt=0,sel=-1;for(int j=0;j<(int)V.size();j++)if(!V[j].empty()){cnt++;if(sel<0||V[j].size()<V[sel].size())sel=j;}
  if(cnt<need)return false;
  auto candidates=V[sel];V[sel].clear();
  for(int i:candidates){auto W=V;for(auto&v:W){vector<int>q;for(int j:v){if(!pairOK(E[i],E[j]))continue;bool ok=1;for(int k:chosen)if(!tripleOK(E[i],E[j],E[k])){ok=0;break;}if(ok)q.push_back(j);}v=move(q);}
   chosen.push_back(i);if(rec(move(W),need-1))return true;chosen.pop_back();if(cap)return false;
  }
  if(cnt>need&&rec(move(V),need))return true;return false;
 }
};
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 INF=N;lines=fields[0];for(int x:anti[0])lines.push_back(x);lines.push_back(INF);sort(lines.begin(),lines.end());for(int i=0;i<(int)lines.size();i++)li[lines[i]]=i;
 // Explicit generating permutations of union, no need to identify the full group.
 for(int x:fields[0])if(x){vector<int>P;for(int y:lines)P.push_back(li[y==INF?INF:mul(x,y)]);per.push_back(P);P.clear();for(int y:lines)P.push_back(li[y==INF?INF:mul(y,x)]);per.push_back(P);}
 int tau=anti[0][0];for(int side=0;side<2;side++){vector<int>P;for(int y:lines)P.push_back(li[y==INF?INF:side?mul(y,tau):mul(tau,y)]);per.push_back(P);}
 vector<int>P;for(int y:lines)P.push_back(li[y==INF?0:y==0?INF:inv[y]]);per.push_back(P);
 vector<pair<int,int>> marks;vector<vector<int>> GS;int n=lines.size();vector<char>seen(n*n);int total=0;
 for(int x=0;x<n;x++)for(int y=0;y<n;y++)if(complementary(lines[x],lines[y])&&!seen[x*n+y]){
  vector<int>Q{x*n+y};seen[Q[0]]=1;for(size_t i=0;i<Q.size();i++)for(auto&P:per){int a=P[Q[i]/n],b=P[Q[i]%n],k=a*n+b;if(!seen[k]){seen[k]=1;assert(complementary(lines[a],lines[b]));Q.push_back(k);}}
  marks.push_back({lines[x],lines[y]});GS.push_back(graphs(lines[x],lines[y]));total+=Q.size();
  cout<<"mark "<<marks.size()-1<<" "<<lines[x]<<" "<<lines[y]<<" orbit "<<Q.size()<<" graph union "<<GS.back().size()<<endl;
 }
 int cnt=0;for(int x:lines)for(int y:lines)cnt+=complementary(x,y);assert(cnt==total);cout<<"ordered marks "<<cnt<<endl;
 // Canonical A graph union N(K). Quotient out common N(K) multiplication
 // on left of B and right of B separately.
 vector<int>A=graphs(0,INF),normal;for(int z:A)if(proj(z)==z)normal.push_back(z);
 vector<int>L,Rr;set<int>sl,sr;
 for(int z:Z){if(!sl.count(z)){L.push_back(z);for(int a:normal)sl.insert(proj(mul(a,z)));}if(!sr.count(z)){Rr.push_back(z);for(int a:normal)sr.insert(proj(mul(z,a)));}}
 assert(sl.size()==Z.size()&&sr.size()==Z.size());
 cout<<"frame cosets "<<L.size()<<" "<<Rr.size()<<endl;
 // Relative scalar may matter for B after noncanonical marking. Include all.
 int nm=1<<(p-1);uint64_t all=nm==64?~0ull:(1ull<<nm)-1;
 vector<uint64_t> allow(N+1);allow[0]=allow[INF]=all;
 for(int k=0;k<nm;k++){for(int x:fields[0])if(x&&!(k>>(detv[x]-1)&1))allow[x]|=1ull<<k;for(int x:anti[0])if(k>>(r(-detv[x])-1)&1)allow[x]|=1ull<<k;}
 int target=p*(p-1)-1;int actualpass=0,actualcount=0;
 for(int i=0;i<(int)GS.size();i++){int mx=0,passed=0,matchpass=0;long long ntest=0;vector<int>best;map<int,long long>hist;
  auto [x,y]=marks[i];uint64_t markmask=allow[x]&allow[y];auto G=labelled(x,y);
  for(int l:L)for(int v:Rr)for(int c=1;c<p;c++){
   vector<uint64_t>B(N);for(auto[b,z]:G)B[sc(mul(mul(l,b),v),c)]=allow[z]&markmask;
   vector<int>counts(nm);for(int d:Ds){uint64_t Q=0;for(int a:A)Q|=B[mul(a,d)];while(Q){int k=__builtin_ctzll(Q);Q&=Q-1;counts[k]++;}}
   for(int k=0;k<nm;k++)if(markmask>>k&1){ntest++;int ct=counts[k];hist[ct]++;if(ct>mx){mx=ct;best={l,v,c,k};}if(ct<target)continue;passed++;
    vector<vector<int>> ad(A.size()),bd(N);for(int j=0;j<(int)A.size();j++)for(int t=0;t<(int)Ds.size();t++){int b=mul(A[j],Ds[t]);if(B[b]>>k&1){ad[j].push_back(t);bd[b].push_back(t);}}
    int q=matching(ad,Ds.size());if(q<target)continue;vector<vector<int>>B2;for(auto &u:bd)if(!u.empty())B2.push_back(u);q=min(q,matching(B2,Ds.size()));if(q<target)continue;matchpass++;
    for(int am=0;am<nm;am++){
     actualcount++;vector<vector<int>>A1(A.size()),D1(Ds.size()),B1(N);vector<Edge2>E;
     for(int j=0;j<(int)A.size();j++)if(allow[A[j]]>>am&1)for(int t=0;t<(int)Ds.size();t++){int b=mul(A[j],Ds[t]);if(B[b]>>k&1){A1[j].push_back(t);B1[b].push_back(t);D1[t].push_back(E.size());E.push_back({A[j],b,Ds[t]});}}
     int nd=0;for(auto&w:D1)nd+=!w.empty();if(nd<target)continue;
     int q=matching(A1,Ds.size());if(q<target)continue;vector<vector<int>>B2;for(auto&u:B1)if(!u.empty())B2.push_back(u);q=min(q,matching(B2,Ds.size()));if(q<target)continue;
     actualpass++;Tree T;T.E=E;maxedges=max(maxedges,(int)E.size());bool ok=T.rec(D1,target);nodes+=T.visits;caps+=T.cap;pos+=ok;
     cout<<"DD "<<i<<" "<<l<<" "<<v<<" "<<c<<" "<<k<<" "<<am<<" edges "<<E.size()<<" nodes "<<T.visits<<" cap "<<T.cap<<" positive "<<ok;for(int j:T.ans)cout<<" "<<E[j].a<<","<<E[j].b<<","<<E[j].d;cout<<endl;
    }
   }
  }
  cout<<"canonical vs mark "<<i<<" tested "<<ntest<<" maxD "<<mx<<" passed "<<passed<<" matchpass "<<matchpass<<" best";for(int t:best)cout<<" "<<t;cout<<" hist";for(auto[x,y]:hist)cout<<" "<<x<<":"<<y;cout<<endl;
 }
 cout<<"actual settings "<<actualcount<<" actual matchpasses "<<actualpass<<" DD nodes "<<nodes<<" maxedges "<<maxedges<<" CAP "<<caps<<" positive "<<pos<<endl;
}
