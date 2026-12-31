#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
#include <functional>
using namespace std;
using M=array<int,4>;
using Vec=vector<int>;
using Matrix=vector<Vec>;
int P,Q,D;
int mod(int a){a%=P;return a<0?a+P:a;}
int fmul(int a,int b){return mod((a%P)*(b%P)+D*(a/P)*(b/P))+P*mod((a%P)*(b/P)+(a/P)*(b%P));}
int fadd(int a,int b){return mod(a%P+b%P)+P*mod(a/P+b/P);}
int fpow(int a,int n){int r=1;while(n){if(n&1)r=fmul(r,a);a=fmul(a,a);n>>=1;}return r;}
int inv(int a){a=mod(a);assert(a);for(int b=1;b<P;b++)if(mod(a*b)==1)return b;abort();}
int norm(int a){return fpow(a,P+1);}
int mpow(int a,int n){assert(n>=0);int r=1;for(int j=0;j<n;j++)r=mod(r*a);return r;}
int det(M a){return mod(a[0]*a[3]-a[1]*a[2]);}
M mm(M a,M b){return {mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])};}
M mi(M a){int h=inv(det(a));return {mod(h*a[3]),mod(-h*a[1]),mod(-h*a[2]),mod(h*a[0])};}
int fieldid(M A){if(A[1]==0&&A[2]==0&&A[0]==A[3])return 0;
 int tr=mod(A[0]+A[3]),de=det(A);
 for(int x=0;x<P;x++)if(mod(x*x-tr*x+de)==0)return -1;
 int a=mod(A[0]-tr*inv(2)),b=A[1],c=A[2];
 int h=inv(a?a:(b?b:c));
 return 1+mod(a*h)+P*mod(b*h)+P*P*mod(c*h);
}
int rref(Matrix &a,int ncols){int n=a.size(),r=0,m=a[0].size();
 for(int j=0;j<ncols&&r<n;j++){
 int k=r;while(k<n&&!a[k][j])k++;if(k==n)continue;
 swap(a[k],a[r]);int u=inv(a[r][j]);for(int l=j;l<m;l++)a[r][l]=mod(a[r][l]*u);
 for(k=0;k<n;k++)if(k!=r){int u=a[k][j];if(u)for(int l=j;l<m;l++)a[k][l]=mod(a[k][l]-u*a[r][l]);}
 r++;
 }return r;
}
Matrix invmat(const Matrix &a){int n=a.size();Matrix b(n,Vec(2*n));for(int i=0;i<n;i++){for(int j=0;j<n;j++)b[i][j]=a[i][j];b[i][n+i]=1;}int r=rref(b,n);assert(r==n);Matrix c(n,Vec(n));for(int i=0;i<n;i++)for(int j=0;j<n;j++)c[i][j]=b[i][n+j];return c;}
Matrix matmul(const Matrix&a,const Matrix&b){Matrix c(a.size(),Vec(b[0].size()));for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b[0].size();j++){int s=0;for(int k=0;k<(int)b.size();k++)s+=a[i][k]*b[k][j];c[i][j]=mod(s);}return c;}
Matrix cols(const vector<Matrix>&U,const vector<int>&ids){int n=U[0].size();Matrix a(n,Vec(2*ids.size()));for(int h=0;h<(int)ids.size();h++)for(int i=0;i<n;i++)for(int j=0;j<2;j++)a[i][2*h+j]=U[ids[h]][i][j];return a;}
M block(const Matrix&U,int r){return {U[2*r][0],U[2*r][1],U[2*r+1][0],U[2*r+1][1]};}
Matrix point(int t,int k,int eta){Matrix u(2*k,Vec(2));for(int j=0;j<2;j++){int x=j?P:1;int cf=fadd(x,fpow(fmul(fmul(eta,fpow(t,k)),x),P));u[0][j]=cf%P;u[1][j]=cf/P;
 for(int r=1;r<k;r++){cf=fmul(fpow(t,r),x);u[2*r][j]=cf%P;u[2*r+1][j]=cf/P;}}
 return u;
}
long long directall(const vector<Matrix>&U,int k){long long c=0;vector<int>idx;function<void(int)>rec=[&](int a){if((int)idx.size()==k){auto W=cols(U,idx);assert(rref(W,2*k)==2*k);c++;return;}
 for(int j=a;j<=(int)U.size()-(k-(int)idx.size());j++){idx.push_back(j);rec(j+1);idx.pop_back();}
 };rec(0);return c;}
pair<int,long long> maxblock(const vector<Matrix>&U){int n=U.size(),best=4;long long frames=0;
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){
   auto V=invmat(cols(U,{a,b,c}));
   vector<array<M,3>> X(n);
   for(int j=0;j<n;j++){auto Z=matmul(V,U[j]);for(int r=0;r<3;r++)X[j][r]=block(Z,r);}
   for(int d=c+1;d<n;d++){
    frames++;array<M,3> G;for(int r=0;r<3;r++)G[r]=mi(X[d][r]);
    int wild=0,ct[400]={0},high=0;
    for(int j=0;j<n;j++)if(j!=a&&j!=b&&j!=c&&j!=d){
     M z=mi(mm(G[0],X[j][0]));
     M A=mm(mm(G[1],X[j][1]),z),B=mm(mm(G[2],X[j][2]),z);
     int u=fieldid(A),v=fieldid(B);
     if(u==0&&v==0){wild++;continue;}
     if(u<0||v<0||(u&&v&&u!=v))continue;
     int id=u?u:v;assert(id<400);high=max(high,++ct[id]);
    }
    best=max(best,4+wild+high);
   }
 }return {best,frames};
}
Matrix hermite_point(int t,int k){
 Matrix U(2*k,Vec(2));
 if(t==-1){U[2*k-2][0]=1;U[2*k-1][1]=1;return U;}
 for(int j=0;j<2*k;j++){
  if(t<P){U[j][0]=mpow(t,j); U[j][1]=j?mod(j*mpow(t,j-1)):0;}
  else {int x=fpow(t,j);U[j][0]=x%P;U[j][1]=x/P;}
 }return U;
}
void hermite(){
 vector<int>A;for(int t=P;t<Q;t++)if(t<fpow(t,P))A.push_back(t);
 int a=A[0],b=A[1],c=A[2];
 for(int t=0;t<P;t++)A.push_back(t);A.push_back(-1);
 vector<Matrix>U;for(int t:A)U.push_back(hermite_point(t,5));
 cout<<"Hermite p="<<P<<" length "<<A.size()<<" MR all direct5 "<<directall(U,5)<<"\n";
 for(auto T:vector<pair<int,int>>{{a,b},{a,c},{b,c}}){
  vector<Matrix>W;for(int t:A)if(t!=T.first&&t!=T.second)W.push_back(hermite_point(t,3));
  auto dd=directall(W,3);auto [big,frames]=maxblock(W);
  cout<<" Hermite short pair "<<T.first<<","<<T.second<<" n "<<W.size()<<" DD "<<dd<<" frames "<<frames<<" max K-block "<<big<<"\n";
 }
}
int main(){for(int p:{5,7}){P=p;Q=p*p;D=2;while(mpow(D,(P-1)/2)!=P-1)D++;
 vector<int>A={0};for(int t=1;t<Q;t++)if(mpow(norm(t),(P-1)/2)==1)A.push_back(t);
 int eta=1;while(mpow(norm(eta),(P-1)/2)!=P-1)eta++;
 vector<Matrix>U;for(int t:A)U.push_back(point(t,5,eta));
 cout<<"twisted p="<<P<<" length "<<A.size()<<" eta "<<eta<<" MR all direct5 "<<directall(U,5)<<"\n";
 // choose three nonzero anchors; each shortening has a nonzero twist
 for(int r=1;r<=3;r++){vector<int>T;for(int i=1;i<=3;i++)if(i!=r)T.push_back(A[i]);
 int xi=fmul(eta,fpow(fmul(T[0],T[1]),P));
 vector<Matrix>W;for(int t:A)if(t!=T[0]&&t!=T[1])W.push_back(point(t,3,xi));
 auto dd=directall(W,3);auto [b,frames]=maxblock(W);
 cout<<" short pair "<<T[0]<<","<<T[1]<<" n "<<W.size()<<" DD "<<dd<<" frames "<<frames<<" max K-block "<<b<<"\n";
 }
 hermite();
 }}
