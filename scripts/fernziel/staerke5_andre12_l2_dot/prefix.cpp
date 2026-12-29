#define NO_SEARCH_MAIN
#include "search.cpp"
// Complete 4+4 Baer prefix in each hidden-pair orbit; three fixed offsets
// set by a single global affine field action, not separate normalizations.
struct Pref {
 vector<int> m; int c[8]={}; U n[9]={},types[2][2]={}; bool direct;
 Pref(vector<int> a,vector<int> b,bool d):direct(d){m.insert(m.end(),a.begin(),a.begin()+4);m.insert(m.end(),b.begin(),b.begin()+4);c[2]=sub(m[2],m[0]);}
 U mask(int j){U z=0;for(int a=0;a<j;a++)for(int b=0;b<a;b++){
   int x;
   if(direct){int P=hit(m[a],c[a],m[b],c[b]);x=pointval[P][m[j]];}
   else{x=A[c[a]][M[divf(sub(m[j],m[a]),sub(m[a],m[b]))][sub(c[a],c[b])]];}
   z|=1ULL<<x;}return ALL&~z;}
 void go(int j){++n[j];U ds=mask(j);if(j==7){n[8]+=pc(ds);int a=divf(c[3],sub(m[3],m[0]))>=7;
 int v=divf(sub(c[6],assigned(m[6],m[4],c[4],m[5],c[5])),sub(m[6],m[4]));assert(v);
 int z=assigned(m[7],m[4],c[4],m[5],c[5]),scale=sub(m[7],m[4]);U pl=0;
 if(!direct)for(int t=0;t<7;t++)pl|=1ULL<<A[z][M[scale][M[t][v]]];else for(int w=0;w<49;w++){int q=divf(sub(w,z),scale);if((q%7*(v/7)-q/7*(v%7))%7==0)pl|=1ULL<<w;}
 types[a][0]+=pc(ds&pl);types[a][1]+=pc(ds&~pl);return;}for(;ds;ds&=ds-1){c[j]=low(ds);go(j+1);}}
};
int main(){init2();int ix=0;for(auto [H,o]:hidden()){vector<int>a,b;for(int m:B)if(find(H.begin(),H.end(),m)==H.end())(norm[m]==1?a:b).push_back(m);Pref p(a,b,false),q(a,b,true);p.go(3);q.go(3);for(int j=3;j<=8;j++)assert(p.n[j]==q.n[j]);cout<<"PREFIX "<<ix++<<" H="<<H[0]<<","<<H[1]<<" orbit="<<o<<" directions";for(int m:p.m)cout<<" "<<m;cout<<" counts";for(int j=3;j<=8;j++)cout<<" "<<p.n[j];cout<<" captypes";for(int a=0;a<2;a++)for(int b=0;b<2;b++){assert(p.types[a][b]==q.types[a][b]);cout<<" "<<p.types[a][b];}cout<<endl;}}
