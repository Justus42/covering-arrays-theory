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
