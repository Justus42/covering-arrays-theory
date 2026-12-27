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
  cerr<<"mark "<<marks.size()-1<<" "<<lines[x]<<" "<<lines[y]<<" orbit "<<Q.size()<<" graph union "<<GS.back().size()<<endl;
 }
 int cnt=0;for(int x:lines)for(int y:lines)cnt+=complementary(x,y);assert(cnt==total);cerr<<"ordered marks "<<cnt<<endl;
 int nm=1<<(p-1);uint64_t all=nm==64?~0ull:(1ull<<nm)-1;
 vector<uint64_t> allow(N+1);allow[0]=allow[INF]=all;
 for(int k=0;k<nm;k++){for(int x:fields[0])if(x&&!(k>>(detv[x]-1)&1))allow[x]|=1ull<<k;for(int x:anti[0])if(k>>(r(-detv[x])-1)&1)allow[x]|=1ull<<k;}
 vector<int>Gd;int d0=Ds[0];for(int g:Z){int d=mul(mul(inv[g],d0),g);if(d==d0||d==sc(d0,-1))Gd.push_back(g);}assert(Gd.size()==2*(p+1));
 using FAM=vector<vector<int>>;map<FAM,int> known;vector<FAM>families;long long origins=0;map<int,set<int>>markids;
 ofstream cert("family-cert.txt");
 for(int i=0;i<(int)marks.size();i++){auto[x,y]=marks[i];auto GR=labelled(x,y);uint64_t masks=allow[x]&allow[y];
  vector<vector<int>>sets(nm);for(auto[b,z]:GR)for(int k=0;k<nm;k++)if((masks&allow[z])>>k&1)sets[k].push_back(b);
  for(auto[a0,z]:GR){uint64_t m=masks&allow[z];if(!m)continue;origins++;FAM best;int bg=-1;
   for(int g:Gd){FAM F;for(int k=0;k<nm;k++)if(m>>k&1){vector<int>S;for(int b:sets[k])S.push_back(mul(mul(inv[g],mul(inv[a0],b)),g));sort(S.begin(),S.end());assert(S.size()==p*p-1&&binary_search(S.begin(),S.end(),I));F.push_back(S);}
    sort(F.begin(),F.end());F.erase(unique(F.begin(),F.end()),F.end());if(bg<0||F<best){best=F;bg=g;}
   }
   int j;auto it=known.find(best);if(it==known.end()){j=families.size();known[best]=j;families.push_back(best);}else j=it->second;markids[i].insert(j);cert<<i<<" "<<a0<<" "<<bg<<" "<<j<<" "<<best.size()<<endl;
  }
 }
 cerr<<"origins "<<origins<<" families "<<families.size()<<" by mark";for(auto[k,v]:markids)cerr<<" "<<k<<":"<<v.size();cerr<<endl;
 for(int j=0;j<(int)families.size();j++){cout<<j<<" "<<families[j].size();for(auto&v:families[j])for(int x:v)cout<<" "<<x;cout<<endl;}
}
