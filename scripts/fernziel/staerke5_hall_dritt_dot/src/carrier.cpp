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
int main(int argc,char**argv){init(atoi(argv[1]));set<vector<int>> seen;vector<vector<int>> fields,dirs;vector<int> reps;
 for(int x=1;x<N;x++){if(proj(x)==proj(I))continue;int disc=r(tr(x)*tr(x)-4*detv[x]);if(!disc)continue;bool sq=false;for(int y=1;y<p;y++)if(y*y%p==disc)sq=true;if(sq)continue;
 vector<int>F;for(int a=0;a<p;a++)for(int b=0;b<p;b++)F.push_back(add(sc(I,a),sc(x,b)));sort(F.begin(),F.end());if(seen.insert(F).second){fields.push_back(F);reps.push_back(x);vector<int>D;for(int y:F)if(y&&proj(y)==y)D.push_back(y);assert(D.size()==p+1);dirs.push_back(D);}}
 vector<int>Z;for(int z=1;z<N;z++)if(detv[z]&&proj(z)==z)Z.push_back(z);
 int K=fields.size(), maxrank2=0,maxequal=0,maxrank1upper=0;long long count[3]={},assertions=0;
 for(int a=0;a<K;a++)for(int b=0;b<K;b++)for(int z:Z){
  // Trace of adj(A) B Z is bilinear; adj(A) is a bijection on K.
  int P[2]={I,reps[a]},Q[2]={I,reps[b]},L[4];for(int i=0;i<2;i++)for(int j=0;j<2;j++)L[2*i+j]=tr(mul(mul(P[i],Q[j]),z)); // adj permutes all of K, rank unchanged
  int rk=r(L[0]*L[3]-L[1]*L[2])?2:(L[0]||L[1]||L[2]||L[3])?1:0;count[rk]++;
  if(a!=b)assert(rk!=0);
  if(rk==1&&a!=b){int exceptional=0;set<int> Bdir;for(int x:dirs[a]){vector<int>Y;for(int y:dirs[b])if(!tr(mul(mul(inv[x],y),z)))Y.push_back(y);if(Y.size()==p+1)exceptional++;else{assert(Y.size()==1);Bdir.insert(Y[0]);}}assert(exceptional==1&&Bdir.size()==1);maxrank1upper=max(maxrank1upper,2*(p-1));}
  if(rk==2||a==b){
   vector<set<int>>R(p);
   for(int x:dirs[a])for(int y:dirs[b]){int d=mul(inv[x],y);if(tr(mul(d,z)))continue;for(int k=1;k<p;k++){int e=sc(d,k);R[detv[e]].insert(e);}}
   for(int c=1;c<p;c++){if(a==b){assert(R[c].size()<=p+1);maxequal=max(maxequal,(int)R[c].size());}else if(rk==2){assert(R[c].size()<=2*(p+1));maxrank2=max(maxrank2,(int)R[c].size());}assertions++;}
  }
 }
 cout<<"p "<<p<<" fields "<<K<<" projective Z "<<Z.size()<<" bilinear ranks "<<count[0]<<" "<<count[1]<<" "<<count[2]<<" max rank2-distinct "<<maxrank2<<" same-field "<<maxequal<<" rank1-matching-upper "<<maxrank1upper<<" exact counts "<<assertions<<"\n";
 // independent Hall matrix carrier count for all inherited slopes
 int ns=2;while(1){int s=1;for(int j=0;j<(p-1)/2;j++)s=s*ns%p;if(s==p-1)break;ns++;}
 vector<int>D;for(int a=0;a<p;a++)for(int b=1;b<p;b++){int ib=1;while((ib*b*ns)%p!=1)ib++;int x=enc(a*ib,a*a*ib-b,-ib,-a*ib);assert(!tr(x)&&detv[x]&&r(detv[x]*ns)==p-1);D.push_back(x);}
 set<int>u(D.begin(),D.end());assert(u.size()==p*(p-1));
 for(int x:D)for(int y:D)if(x!=y)assert(detv[add(x,sc(y,p-1))]);
 cout<<"Hall traceless constant determinant matrices "<<D.size()<<" pairwise invertible differences "<<D.size()*(D.size()-1)/2<<"\n";
}
