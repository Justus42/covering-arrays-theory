#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct F{int a,b;};
F un(int x){return{x%7,x/7};}
int m7(int x){int a=x%7;return a<0?a+7:a;}
int f(int a,int b){return m7(a)+7*m7(b);}
int add(int x,int y){auto a=un(x),b=un(y);return f(a.a+b.a,a.b+b.b);}
int sub(int x,int y){auto a=un(x),b=un(y);return f(a.a-b.a,a.b-b.b);}
int mul(int x,int y){auto a=un(x),b=un(y);return f(a.a*b.a+3*a.b*b.b,a.a*b.b+a.b*b.a);}
int M[49][49],D[49][49],S[49][49];int divi[49][49];
void init(){for(int a=0;a<49;a++)for(int b=0;b<49;b++){M[a][b]=mul(a,b);D[a][b]=add(a,b);S[a][b]=sub(a,b);}
 for(int a=0;a<49;a++)for(int b=1;b<49;b++){int v=0;while(M[b][v]!=a)v++;divi[a][b]=v;}}
struct Point{int x,y;};
Point coord(int t){return t==49?Point{0,1}:Point{1,t};}
int det(Point x,Point y){return S[M[x.x][y.y]][M[x.y][y.x]];}
U bit(int a){return U(1)<<a;}
vector<U> pencils;set<U> allS;vector<int> A[2];
int project(int z,int a,int b){int n=det(coord(a),coord(z)),d=det(coord(z),coord(b));return d==0?49:divi[n][d];}
void setup(){
 // For every unordered pair of axes, partition all other 48 positions
 // into four cosets of F7* union theta*F7*. No enumeration by PGL action.
 set<int> H;for(int i=1;i<=6;i++){H.insert(i);H.insert(7*i);}
 for(int a=0;a<50;a++)for(int b=a+1;b<50;b++){
  set<int> used;
  for(int z=0;z<50;z++)if(z!=a&&z!=b&&!used.count(z)){
   int t=project(z,a,b);assert(t>0&&t<49);
   set<int> cos;for(int v:H)cos.insert(M[t][v]);
   U w=bit(a)|bit(b);
   for(int r=0;r<50;r++)if(r!=a&&r!=b&&cos.count(project(r,a,b))){w|=bit(r);used.insert(r);}
   assert(__builtin_popcountll(w)==14);allS.insert(w);
  }assert(used.size()==48);
 }
 assert(allS.size()==4900);
 for(U w:allS)if((w&bit(0))&&(w&bit(49)))pencils.push_back(w);
 assert(pencils.size()==364);
 // Independent reconstruction: the standard set F7*+theta F7* plus axes,
 // and its image by the map z -> 1/(z-1).
 U std=bit(0)|bit(49);for(int x:H)std|=bit(x);assert(allS.count(std));
 for(int z=0;z<50;z++)if(std&bit(z)){
  if(z!=49)A[0].push_back(z);
  if(z!=1)A[1].push_back(z==49?0:divi[1][S[z][1]]);
 }
 for(auto&a:A){sort(a.begin(),a.end());assert(a.size()==13);}
 cout<<"unordered axis construction "<<allS.size()<<" pencils0inf "<<pencils.size()<<"\n";
}
vector<int> X,Y;int assignv[13],kx,ky;int tx,ty,maskA[13],order[13];long long nodes=0,leaves=0;
vector<string> certs;
bool collinear(int i,int j,int k,int pos){return M[S[X[i]][X[k]]][S[Y[assignv[j]]][Y[pos]]]==M[S[X[j]][X[k]]][S[Y[assignv[i]]][Y[pos]]];}
int extcount(){
 int n=2;for(int k=0;k<13;k++){U w=bit(0)|bit(49);for(int i=0;i<13;i++)if(i!=k)w|=bit(divi[S[Y[assignv[i]]][Y[assignv[k]]]][S[X[i]][X[k]]]);n+=allS.count(w);}return n;
}
void dfs(int d,int used){
 nodes++;if(d==12){leaves++;int e=extcount();ostringstream o;o<<"LEAF "<<tx<<" "<<ty<<" "<<X[kx]<<","<<Y[ky]<<" ext "<<e<<" |";for(int i=0;i<13;i++)o<<" "<<X[i]<<","<<Y[assignv[i]];certs.push_back(o.str());return;}
 int k=order[d];int m=maskA[k]&~used;
 for(;m;m&=m-1){int pos=__builtin_ctz(m);bool ok=true;
  // literal determinant of three finite affine points, unlike first solver's
  // dynamic MRV domain calculation.
  for(int u=0;u<=d&&ok;u++){int i=u==d?kx:order[u];for(int v=0;v<u;v++){int j=v==d?kx:order[v];if(collinear(i,j,k,pos)){ok=false;break;}}}
  if(!ok)continue;assignv[k]=pos;dfs(d+1,used|(1<<pos));
 }
}
int main(){init();setup();for(tx=0;tx<2;tx++)for(ty=0;ty<2;ty++){
 X=A[tx];Y=A[ty];nodes=leaves=0;
 for(kx=0;kx<13;kx++)for(ky=0;ky<13;ky++){
  assignv[kx]=ky;
  for(U pen:pencils){
   bool ok=true;int num=0;
   for(int i=0;i<13;i++)if(i!=kx){int m=0;for(int j=0;j<13;j++)if(j!=ky&&(pen&bit(divi[S[Y[j]][Y[ky]]][S[X[i]][X[kx]]])))m|=1<<j;maskA[i]=m;if(!m){ok=false;break;}order[num++]=i;}
   if(!ok)continue;
   sort(order,order+12,[&](int i,int j){return make_pair(__builtin_popcount(maskA[i]),i)<make_pair(__builtin_popcount(maskA[j]),j);});
   dfs(0,1<<ky);
  }
 }
 cout<<"independent type "<<tx<<" "<<ty<<" nodes "<<nodes<<" leaves "<<leaves<<"\n";
 }
 sort(certs.begin(),certs.end());for(auto&s:certs)cout<<s<<"\n";assert(certs.size()==8);
}
