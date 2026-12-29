// Independent point-incidence enumeration, no row elimination for the cap test.
#include <array>
#include <algorithm>
#include <vector>
#include <iostream>
#include <cassert>
using namespace std;
using A=array<int,7>;
int a9(int a,int b){return (a%3+b%3)%3+3*((a/3+b/3)%3);}int n9(int a){return (3-a%3)%3+3*((3-a/3)%3);}int m9(int a,int b){return ((a%3)*(b%3)+2*(a/3)*(b/3))%3+3*(((a%3)*(b/3)+(a/3)*(b%3))%3);}
int off[7][6561],point[7][7][81][81];
long long counts[8][3],raw[3];
bool good(A &v,int n,int w){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(off[n][point[i][j][v[i]][v[j]]]==w)return false;return true;}
void dfs(A&v,int n,int r){counts[n][r]++;if(n==7)return;vector<int>options;if(r==0)options={0,1};else if(r==1){for(int i=0;i<9;i++)options.push_back(i);options.push_back(9);}else for(int i=0;i<81;i++)options.push_back(i);for(int w:options){if(!good(v,n,w))continue;v[n]=w;dfs(v,n+1,(r==0&&w==1)?1:(r==1&&w==9)?2:r);}}
int det(int a,int b){return a9(m9(a%9,b/9),n9(m9(a/9,b%9)));}
void brute(A&v,int n){if(n==5){int a=0,r=0;for(int i=2;i<5;i++)if(v[i]){if(!a){a=v[i];r=1;}else if(det(a,v[i]))r=2;}raw[r]++;return;}for(int w=0;w<81;w++)if(good(v,n,w)){v[n]=w;brute(v,n+1);}}
int main(){for(int x=0;x<81;x++)for(int y=0;y<81;y++){int z=x*81+y;for(int t=0;t<7;t++)off[t][z]=a9(x/9,n9(m9(t,x%9)))+9*a9(y/9,n9(m9(t,y%9)));}for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){bool seen[81][81]={};for(int z=0;z<6561;z++){int a=off[i][z],b=off[j][z];assert(!seen[a][b]);seen[a][b]=true;point[i][j][a][b]=z;}}
 A v{};dfs(v,2,0);for(int n=3;n<=7;n++)cout<<"DFS n="<<n<<" rank0="<<counts[n][0]<<" rank1="<<counts[n][1]<<" rank2="<<counts[n][2]<<"\n";
 brute(v,2);cout<<"RAW5 rank0="<<raw[0]<<" rank1="<<raw[1]<<" rank2="<<raw[2]<<"\n";assert(raw[1]==counts[5][1]*80);assert(raw[2]==counts[5][2]*5760);assert(counts[7][1]==9&&counts[7][2]==385317);
 // Raw seven-point fibre: fix a 5-prefix, enumerate all 81^2 next offsets without a symmetry test.
 // Independent test uses point membership, then compare to direct determinant formulation in audit.py.
 v={0,0,1,9,37,0,0};long long n=0;if(good(v,2,v[2])&&good(v,3,v[3])&&good(v,4,v[4]))for(int a=0;a<81;a++)if(good(v,5,a)){v[5]=a;for(int b=0;b<81;b++)if(good(v,6,b)){v[6]=b;n++;}}
 cout<<"RAW7 prefix=0,0,1,9,37 extensions="<<n<<"\n";
}
