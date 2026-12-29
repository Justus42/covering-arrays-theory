// Independent enumeration in the conjugated coordinate u=x^7. No imports
// from the staged search or field tables. Fixed direction order, not MRV.
#include <array>
#include <functional>
#include <vector>
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <algorithm>
#include <cassert>
#include <map>
#include <cstdint>
using namespace std;using U=uint64_t;constexpr U ALL=(1ULL<<49)-1;
int ad[49][49],su[49][49],mu[49][49],iv[49],fr[49];
int add0(int x,int y){return (x%7+y%7)%7+7*((x/7+y/7)%7);}int neg0(int x){return (7-x%7)%7+7*((7-x/7)%7);}int mul0(int x,int y){int a=x%7,b=x/7,c=y%7,d=y/7;return (a*c+3*b*d)%7+7*((a*d+b*c)%7);}
int norm0(int x){return mu[x][fr[x]];}int div0(int x,int y){assert(y);return mu[x][iv[y]];}
vector<int>B,J;int jind[50];
void init(){for(int x=0;x<49;x++){fr[x]=x%7+7*((7-x/7)%7);for(int y=0;y<49;y++){ad[x][y]=add0(x,y);su[x][y]=add0(x,neg0(y));mu[x][y]=mul0(x,y);if(mu[x][y]==1)iv[x]=y;}}for(int m=0;m<50;m++){if(m!=49&&(norm0(m)==1||norm0(m)==2))B.push_back(m);else{jind[m]=J.size();J.push_back(m);}}}
struct L{int m,c;};
pair<int,int> intersect(L a,L b){int u=div0(su[b.c][a.c],su[a.m][b.m]),y=ad[mu[a.m][u]][a.c];return {u,y};}
int off(int m,int u,int y){return su[y][mu[m][u]];}
int offo(int m,int u,int y){int x=fr[u];return m==49?x:su[y][mu[m][x]];}
// Independent plane test via actual PG(3,7) coordinates in the two-row
// pencil chart. Inspect all 400 plane normals.
int planes(vector<L> Ls){int m0=Ls[0].m,m1=Ls[1].m,m2=Ls[2].m;
 int scale=div0(su[m1][m2],su[m2][m0]);assert(scale);
 vector<array<int,4>> p;for(auto a:Ls){if(a.m==m0){int c=mu[scale][a.c];p.push_back({1,0,c%7,c/7});}else{int b=div0(su[a.m][m0],su[m1][m0]);int v=div0(div0(su[m1][a.m],su[a.m][m0]),scale);assert(v<7);int c=div0(a.c,b);p.push_back({v,1,c%7,c/7});}}
 int best=0;for(int z=1;z<2401;z++){int a[4]={z%7,z/7%7,z/49%7,z/343};int j=0;while(!a[j])j++;if(a[j]!=1)continue;int n=0;for(auto v:p){int dot=0;for(int i=0;i<4;i++)dot+=a[i]*v[i];n+=dot%7==0;}best=max(best,n);}return best;
}
struct Data{array<U,50> dm;array<L,14> l;int n=0;Data(){dm.fill(ALL);}};
bool add(Data &d,L l,const vector<int>&R){if(!(d.dm[l.m]>>l.c&1))return false;for(int i=0;i<d.n;i++){auto [u,y]=intersect(l,d.l[i]);for(int m:R)if(d.dm[m])d.dm[m]&=~(1ULL<<((m==49|| (norm0(m)!=1&&norm0(m)!=2))?offo(m,u,y):off(m,u,y)));}d.l[d.n++]=l;d.dm[l.m]=0;return true;}
int main(int argc,char**argv){init();assert(argc==2);ifstream f(argv[1]);string ln;while(getline(f,ln)){if(ln.find("PREFIX_JOB ")!=0)continue;istringstream ss(ln);string key,id,x;ss>>key>>id>>x;int mark=stoi(id.substr(0,id.find(':')));int H2[9]={3,4,6,9,12,14,21,22,27};int h=H2[mark];vector<int> bdir,R;for(int fam:{1,2})for(int m:B)if(m!=1&&m!=h&&norm0(m)==fam)bdir.push_back(m);R=bdir;R.insert(R.end(),J.begin(),J.end());Data d;d.dm[1]=d.dm[h]=0;vector<int>fixed;while(ss>>x)if(x.find(':')!=string::npos){int m=stoi(x.substr(0,x.find(':'))),c=stoi(x.substr(x.find(':')+1));assert(add(d,{m,c},R));fixed.push_back(m);}
 assert(d.n>=8&&d.n<=14);assert(fixed[0]==bdir[0]&&fixed[1]==bdir[1]&&fixed[2]==bdir[2]&&d.l[0].c==0&&d.l[1].c==0&&d.l[2].c==su[d.l[2].m][d.l[0].m]);vector<L> first;for(int i=0;i<d.n;i++)if(norm0(d.l[i].m)==1)first.push_back(d.l[i]);int firstmax=planes(first);vector<int> rem;for(int m:bdir)if(find(fixed.begin(),fixed.end(),m)==fixed.end())rem.push_back(m);
 U nodes[15]={},geom=0,live=0,outside=0;function<void(Data,int)>rec=[&](Data a,int k){++nodes[a.n];if(k==(int)rem.size()){++geom;for(int m:J)if(!a.dm[m])return;++live;if(firstmax>=5){vector<L> v;for(int i=0;i<a.n;i++)if(norm0(a.l[i].m)==2)v.push_back(a.l[i]);if(firstmax+planes(v)>11)++outside;}return;}int m=rem[k];for(U v=a.dm[m];v;v&=v-1){Data z=a;assert(add(z,{m,__builtin_ctzll(v)},R));rec(z,k+1);}};rec(d,0);
 cout<<"RAW "<<id<<" firstmax="<<firstmax<<" geometry="<<geom<<" nonempty="<<live<<" as11="<<outside<<" rest="<<live-outside<<" nodes";for(int i=d.n;i<=14;i++)cout<<" "<<i<<":"<<nodes[i];cout<<endl;}}
