#include <bits/stdc++.h>
using namespace std;
struct M{int a,b,c,d;};int p,N,I;vector<M>mat;vector<uint16_t>mt,st;vector<int>inv,detv;
int r(int x){x%=p;return x<0?x+p:x;}
int enc(int a,int b,int c,int d){return ((r(a)*p+r(b))*p+r(c))*p+r(d);}
int mul(int a,int b){return mt[a*N+b];}int add(int a,int b){auto [w,x,y,z]=mat[a];auto [v,t,s,u]=mat[b];return enc(w+v,x+t,y+s,z+u);}
int sc(int a,int b){auto[w,x,y,z]=mat[a];return enc(b*w,b*x,b*y,b*z);}
int tr(int a){return r(mat[a].a+mat[a].d);}
void init(int prime){p=prime;N=p*p*p*p;for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++)for(int d=0;d<p;d++)mat.push_back({a,b,c,d});I=enc(1,0,0,1);mt.resize(N*N);inv.resize(N);detv.resize(N);
 for(int x=0;x<N;x++){auto[a,b,c,d]=mat[x];detv[x]=r(a*d-b*c);if(detv[x]){int k=1;while(k*detv[x]%p!=1)k++;inv[x]=enc(k*d,-k*b,-k*c,k*a);}for(int y=0;y<N;y++){auto[e,f,g,h]=mat[y];mt[x*N+y]=enc(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h);}}
}
int proj(int x){int a=x;for(int k=2;k<p;k++)a=min(a,sc(x,k));return a;}
