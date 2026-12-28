// Gegenlese Opus zu STAERKE5_NACHBAR_STRUKTUR_DOT §2.1/§3 (eigener Code, std-only).
// Fuer jede der 1347 Katalogspreizungen von PG(3,7): maximaler Schnitt mit einer
// regulaeren Spreizung, also delta_min = 50 - max |S cap S0|.
// Methode (unabhaengig von Dots lokaler Klassifikation): Fuer jedes ungeordnete
// Linienpaar (l1,l2) von S wird auf l1 -> x=0, l2 -> y=0 umkoordinatisiert. Die
// regulaeren Spreizungen durch x=0, y=0 sind genau {x=0,y=0} u {y = x k g : k in K*}
// mit K einem der 21 Teilkoerper F_7[J] = F_49 von M_2(F_7) und g in GL_2(F_7);
// der Schnitt ist 2 + (Zahl der 48 Graphmatrizen in einer Linksnebenklasse K* g).
// Jede regulaere Spreizung mit >= 2 gemeinsamen Linien wird so erfasst.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
static int md(int x){x%=7;return x<0?x+7:x;}
static int inv7(int x){for(int y=1;y<7;y++)if(md(x*y)==1)return y;assert(0);return 0;}
using M2=array<int,4>; // [a b; c d] row-major
static int enc(const M2&a){return ((a[0]*7+a[1])*7+a[2])*7+a[3];}
static M2 dec(int k){M2 a;for(int i=3;i>=0;i--){a[i]=k%7;k/=7;}return a;}
static M2 mul(const M2&a,const M2&b){return {md(a[0]*b[0]+a[1]*b[2]),md(a[0]*b[1]+a[1]*b[3]),md(a[2]*b[0]+a[3]*b[2]),md(a[2]*b[1]+a[3]*b[3])};}
static int det(const M2&a){return md(a[0]*a[3]-a[1]*a[2]);}
// 4x4 Gauss-Inverse ueber F_7
static bool inv4(array<array<int,4>,4> A,array<array<int,4>,4>&R){
 array<array<int,8>,4> W;for(int i=0;i<4;i++)for(int j=0;j<8;j++)W[i][j]=j<4?md(A[i][j]):(j-4==i);
 for(int c=0;c<4;c++){int p=c;while(p<4&&!W[p][c])p++;if(p==4)return false;swap(W[p],W[c]);int z=inv7(W[c][c]);for(int j=0;j<8;j++)W[c][j]=md(W[c][j]*z);
  for(int r=0;r<4;r++)if(r!=c&&W[r][c]){int f=W[r][c];for(int j=0;j<8;j++)W[r][j]=md(W[r][j]-f*W[c][j]);}}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)R[i][j]=W[i][j+4];return true;}
using L=array<array<int,4>,2>; // Zeilenbasis einer Linie
int main(int argc,char**argv){
 const char*fn=argc>1?argv[1]:"catalogue49.txt";
 // 21 Teilkoerper: K = {aI+bJ}, J mit irreduziblem char. Polynom
 set<vector<int>> fields;
 for(int j=0;j<2401;j++){M2 J=dec(j);int t=md(J[0]+J[3]),d=det(J);bool irr=true;for(int x=0;x<7;x++)if(md(x*x-t*x+d)==0)irr=false;if(!irr)continue;
  vector<int> K;for(int a=0;a<7;a++)for(int b=0;b<7;b++){M2 m={md(a+b*J[0]),md(b*J[1]),md(b*J[2]),md(a+b*J[3])};if(a||b)K.push_back(enc(m));}
  sort(K.begin(),K.end());assert(K.size()==48);fields.insert(K);}
 assert(fields.size()==21);
 // Nebenklassen-ID: kleinste Kodierung in K* A
 vector<array<int,2401>> cid;
 for(auto&K:fields){array<int,2401> t;t.fill(-1);for(int a=0;a<2401;a++){if(!det(dec(a)))continue;int mn=1<<30;for(int k:K)mn=min(mn,enc(mul(dec(k),dec(a))));t[a]=mn;}cid.push_back(t);}
 // Kontrolle: Koerper sind multiplikativ abgeschlossen
 for(auto&K:fields){set<int> s(K.begin(),K.end());for(int a:K)for(int b:K)assert(s.count(enc(mul(dec(a),dec(b)))));}
 static int ctr[2401]={};
 ifstream f(fn);assert(f);string line;map<int,int> hist;int nsp=0;
 while(getline(f,line)){istringstream s(line);string id;s>>id;vector<L> lines;
  lines.push_back({{{0,0,1,0},{0,0,0,1}}}); // x=0
  lines.push_back({{{1,0,0,0},{0,1,0,0}}}); // y=0
  string tok;int cnt=0;while(s>>tok){assert(tok.size()==4);M2 A;for(int i=0;i<4;i++)A[i]=tok[i]-'0';assert(det(A));
   lines.push_back({{{1,0,A[0],A[1]},{0,1,A[2],A[3]}}});cnt++;}
  assert(cnt==48);
  int best=0;
  for(int i=0;i<50;i++)for(int j=i+1;j<50;j++){
   // Basis: Zeilen von l_j (neues y=0, also x-Teil) dann l_i (neues x=0)
   array<array<int,4>,4> P,Pi;for(int c=0;c<4;c++){P[0][c]=lines[j][0][c];P[1][c]=lines[j][1][c];P[2][c]=lines[i][0][c];P[3][c]=lines[i][1][c];}
   bool ok=inv4(P,Pi);assert(ok);
   vector<int> g;g.reserve(48);
   for(int k=0;k<50;k++){if(k==i||k==j)continue;
    int R[2][4];for(int r=0;r<2;r++)for(int c=0;c<4;c++){int v=0;for(int t=0;t<4;t++)v+=lines[k][r][t]*Pi[t][c];R[r][c]=md(v);}
    M2 X={R[0][0],R[0][1],R[1][0],R[1][1]},Y={R[0][2],R[0][3],R[1][2],R[1][3]};int dX=det(X);assert(dX);int z=inv7(dX);
    M2 Xi={md(z*X[3]),md(-z*X[1]),md(-z*X[2]),md(z*X[0])};M2 A=mul(Xi,Y);assert(det(A));g.push_back(enc(A));}
   for(auto&t:cid){for(int a:g){int v=++ctr[t[a]];if(v>best)best=v;}for(int a:g)ctr[t[a]]=0;}
  }
  int ov=2+best;int delta=50-ov;hist[delta]++;nsp++;
  printf("%s %d\n",id.c_str(),delta);
 }
 fprintf(stderr,"spreads %d\n",nsp);
 for(auto&h:hist)fprintf(stderr,"delta_min %d : %d\n",h.first,h.second);
}
