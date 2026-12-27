#include "base.h"
using R=array<int,4>;using W=array<R,4>;
int dot(R a,R b){int x=0;for(int i=0;i<4;i++)x+=a[i]*b[i];return r(x);}
W inverse4(W A){array<array<int,8>,4>B{};for(int i=0;i<4;i++){for(int j=0;j<4;j++)B[i][j]=A[i][j];B[i][4+i]=1;}
 for(int j=0;j<4;j++){int k=j;while(k<4&&!B[k][j])k++;assert(k<4);swap(B[k],B[j]);int u=1;while(r(u*B[j][j])!=1)u++;for(int i=0;i<8;i++)B[j][i]=r(B[j][i]*u);for(int k=0;k<4;k++)if(k!=j){int v=B[k][j];for(int i=0;i<8;i++)B[k][i]=r(B[k][i]-v*B[j][i]);}}
 W C;for(int i=0;i<4;i++)for(int j=0;j<4;j++)C[i][j]=B[i][4+j];return C;}
vector<int> lines,Ds,Z;map<int,int> li;int INF;vector<vector<int>> per;
array<R,2> rows(int x){if(x==INF)return {R{0,0,1,0},R{0,0,0,1}};auto[a,b,c,d]=mat[x];return {R{1,0,a,b},R{0,1,c,d}};}
bool complementary(int a,int b){if(a==INF||b==INF)return a!=b;return detv[add(a,sc(b,-1))]!=0;}
vector<int> graphs(int x,int y){ // ordered mark x = graph zero, y = graph infinity
 auto u=rows(x),v=rows(y);W E{u[0],u[1],v[0],v[1]},C=inverse4(E),CT=C;for(int i=0;i<4;i++)for(int j=0;j<4;j++)CT[i][j]=C[j][i];
 vector<int>S;
 for(int z:lines)if(complementary(x,z)&&complementary(y,z)){auto a=rows(z);R s,t;for(int i=0;i<4;i++){s[i]=dot(a[0],CT[i]);t[i]=dot(a[1],CT[i]);}int A=enc(s[0],s[1],t[0],t[1]),B=enc(s[2],s[3],t[2],t[3]);assert(detv[A]&&detv[B]);S.push_back(mul(inv[A],B));}
 sort(S.begin(),S.end());assert(unique(S.begin(),S.end())==S.end());return S;
}
int main(int argc,char**argv){
 init(atoi(argv[1]));getfields();int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 int rho=0;while(r(rho*ns)!=p-1)rho++;
 for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==rho)Ds.push_back(d);
 for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 INF=N;int ii=enc(0,1,-1,0),jj=enc(3,2,2,-3),kk=mul(ii,jj);
 int h=sc(add(add(I,ii),add(jj,kk)),4),z=sc(add(ii,jj),5); // inverse sqrt(2)=5 (3^2=2)
 vector<int>G{I};set<int>group{I};for(size_t i=0;i<G.size();i++)for(int x:{ii,jj,h,z}){int y=mul(G[i],x);if(group.insert(y).second)G.push_back(y);}
 assert(G.size()==48);for(int x:G){assert(detv[x]==1);if(x!=I)assert(detv[add(x,sc(I,-1))]);}
 // Verify all products and non-metacyclicity: no cyclic normal subgroup with cyclic quotient.
 for(int x:G)for(int y:G)assert(group.count(mul(x,y)));
 bool metacyclic=false;for(int x:G){set<int>H{I};int a=x;while(H.insert(a).second)a=mul(a,x);bool normal=1;for(int g:G)if(!H.count(mul(mul(inv[g],x),g)))normal=0;if(!normal)continue;
 for(int y:G){set<int>C=H;int v=y;while(!C.count(v)){for(int h:H)C.insert(mul(v,h));v=mul(v,y);}if(C.size()==G.size())metacyclic=true;}}
 assert(!metacyclic);cerr<<"exceptional fixed-point-free group |G| "<<G.size()<<" nonmetacyclic "<<!metacyclic<<" generators "<<ii<<" "<<jj<<" "<<h<<" "<<z<<endl;
 lines=G;lines.push_back(0);lines.push_back(INF);sort(lines.begin(),lines.end());for(int i=0;i<(int)lines.size();i++)li[lines[i]]=i;
 for(int x:G){vector<int>P;for(int y:lines)P.push_back(li[y==INF?INF:mul(x,y)]);per.push_back(P);P.clear();for(int y:lines)P.push_back(li[y==INF?INF:mul(y,x)]);per.push_back(P);}
 vector<int>P;for(int y:lines)P.push_back(li[y==INF?0:y==0?INF:inv[y]]);per.push_back(P);
 int n=lines.size(),nm=1;vector<vector<char>>inc(1,vector<char>(n,1));map<vector<char>,int>idx;idx[inc[0]]=0;
 vector<vector<int>> next(per.size(),vector<int>(nm));for(int g=0;g<(int)per.size();g++)for(int k=0;k<nm;k++){auto v=inc[k];fill(v.begin(),v.end(),0);for(int x=0;x<n;x++)v[per[g][x]]=inc[k][x];next[g][k]=idx.at(v);}
 vector<char>seen(nm*n*n);int total=0,id=0;map<int,int>hc;
 for(int k=0;k<nm;k++)for(int x=0;x<n;x++)if(inc[k][x])for(int y=0;y<n;y++)if(x!=y&&inc[k][y]&&!seen[(k*n+x)*n+y]){
  vector<int>Q{(k*n+x)*n+y};seen[Q[0]]=1;for(size_t i=0;i<Q.size();i++){int z=Q[i],s=z/(n*n),a=z/n%n,b=z%n;for(int g=0;g<(int)per.size();g++){int m=next[g][s],v=per[g][a],w=per[g][b],j=(m*n+v)*n+w;if(!seen[j]){seen[j]=1;assert(inc[m][v]&&inc[m][w]&&v!=w);Q.push_back(j);}}}
  // Actual marked graph spread, not the union of normalizers.
  int a=lines[x],b=lines[y];auto u=rows(a),v=rows(b);W E{u[0],u[1],v[0],v[1]},C=inverse4(E),CT=C;for(int i=0;i<4;i++)for(int j=0;j<4;j++)CT[i][j]=C[j][i];
  vector<int>S;for(int z=0;z<n;z++)if(inc[k][z]&&z!=x&&z!=y){assert(complementary(a,lines[z])&&complementary(b,lines[z]));auto w=rows(lines[z]);R s,t;for(int i=0;i<4;i++){s[i]=dot(w[0],CT[i]);t[i]=dot(w[1],CT[i]);}int A=enc(s[0],s[1],t[0],t[1]),B=enc(s[2],s[3],t[2],t[3]);assert(detv[A]&&detv[B]);S.push_back(mul(inv[A],B));}
  sort(S.begin(),S.end());assert(S.size()==p*p-1&&unique(S.begin(),S.end())==S.end());for(int i=0;i<(int)S.size();i++)for(int j=0;j<i;j++)assert(detv[add(S[i],sc(S[j],-1))]);
  cout<<id++<<" "<<k<<" "<<a<<" "<<b<<" "<<Q.size();for(int x:S)cout<<" "<<x;cout<<endl;total+=Q.size();hc[k]++;
 }
 assert(total==nm*(p*p+1)*p*p);cerr<<"marked settings "<<total<<" representatives "<<id<<" by mask";for(auto[k,v]:hc)cerr<<" "<<k<<":"<<v;cerr<<endl;
}
