#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
#include <cstdint>
using namespace std;
int A[49][49],M[49][49],N[49],I[49],F[49],norm[49];
int sub(int x,int y){return A[x][N[y]];}int divf(int x,int y){assert(y);return M[x][I[y]];}
void init(){for(int x=0;x<49;x++){N[x]=((7-x%7)%7)+7*((7-x/7)%7);F[x]=x%7+7*((7-x/7)%7);for(int y=0;y<49;y++){A[x][y]=(x%7+y%7)%7+7*((x/7+y/7)%7);M[x][y]=(x%7*(y%7)+3*(x/7)*(y/7))%7+7*((x%7*(y/7)+x/7*(y%7))%7);if(M[x][y]==1)I[x]=y;}}for(int x=0;x<49;x++)norm[x]=M[x][F[x]];}
struct Family{vector<int> m,k,c;vector<uint64_t> cnt,flat,near;vector<vector<int>> small;bool collect=false; int n;Family(vector<int>s):m(s),n(s.size()){
 k.resize(n);c.resize(n);cnt.resize(n+1);flat.resize(n+1);near.resize(n+1);
 // k(m_0)=k(m_1)=unused; scaling divides by (m-m0), which turns
 // (m-m1)/(m-m0) into one fixed F7 direction for a given norm circle.
 for(int j=2;j<n;j++){k[j]=sub(m[j],m[0]);assert(divf(divf(sub(m[j],m[1]),k[j]),divf(sub(m[2],m[1]),k[2]))<7);}c[2]=k[2];}
 bool valid(int j,int x){for(int i=0;i<j;i++)for(int l=0;l<i;l++){int z=A[c[i]][M[divf(sub(m[j],m[i]),sub(m[i],m[l]))][sub(c[i],c[l])]];if(z==x)return false;}return true;}
 // independent direct parameter recursion, no row-space normal form.
 void raw(int j){++cnt[j];bool isflat=true;for(int u=2;u<j;u++)isflat&=(divf(c[u],k[u])<7);flat[j]+=isflat;
 if(j==n)return;
 // Independent raw enumerator: materialize every old intersection in the
 // conjugated (u,y) plane and project it onto the new direction.
 uint64_t bad=0;for(int a=0;a<j;a++)for(int b=0;b<a;b++){
 int u=divf(sub(c[b],c[a]),sub(m[a],m[b]));int y=A[M[m[a]][u]][c[a]];
 bad|=1ULL<<sub(y,M[m[j]][u]);}
 for(uint64_t ds=((1ULL<<49)-1)&~bad;ds;ds&=ds-1){c[j]=__builtin_ctzll(ds);raw(j+1);}}
 // quotient by GL_2(F7) fixing 1; first non-real normalized offset set to i.
 void orbit(int j,bool sat){++cnt[j];flat[j]+=!sat;
 if(j==n){if(collect)small.push_back(c);return;}
 for(int q=0;q<49;q++){if(!sat&&q>=7&&q!=7)continue;int x=M[k[j]][q];if(valid(j,x)){c[j]=x;orbit(j+1,sat||q>=7);}}}
};
vector<int> fam(int c){vector<int>v;for(int x=1;x<49;x++)if(norm[x]==c)v.push_back(x);return v;}
int main(){init();for(int co=1;co<=2;co++){auto v=fam(co);for(int h=0;h<=2;h++){for(int i=-1;i<8;i++){if((h==0)!=(i==-1))continue;for(int j=-1;j<8;j++){if(h<2&&j!=-1)continue;if(h==2&&j<=i)continue;vector<int>s;for(int l=0;l<8;l++)if(l!=i&&l!=j)s.push_back(v[l]);Family f(s),g(s);f.orbit(3,false);g.raw(3);for(int d=3;d<=f.n;d++){assert(f.flat[d]==g.flat[d]);assert(g.cnt[d]==f.flat[d]+42*(f.cnt[d]-f.flat[d]));}cout<<co<<" "<<h<<" "<<i<<" "<<j<<" orbit "<<f.cnt[f.n]<<" flat "<<f.flat[f.n]<<" raw "<<g.cnt[g.n]<<" stages";for(int d=3;d<=f.n;d++)cout<<" "<<f.cnt[d]<<":"<<f.flat[d];cout<<endl;}}}}return 0;}
