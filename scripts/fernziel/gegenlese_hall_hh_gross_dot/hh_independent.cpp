#include <array>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;
// F_25 = F_5[w]/(w^2-2), no imported tables.
int mod(int x){return (x%5+5)%5;}
int sub(int x,int y){return mod(x%5-y%5)+5*mod(x/5-y/5);}
int mul(int x,int y){return mod(x%5*(y%5)+2*(x/5)*(y/5))+5*mod(x%5*(y/5)+(x/5)*(y%5));}
int sum(int x,int y){return mod(x%5+y%5)+5*mod(x/5+y/5);}
int inv[25], slope[20];
uint32_t compat[20][25][20];
int bad[20][25][20][25][20];
uint64_t nodes=0;
array<int,20> value;
bool check(const vector<int>& ids){
 for(int i:ids) for(int j:ids) if(i<j){
   if(!(compat[i][value[i]][j]>>value[j]&1u)) return false;
   for(int l:ids) if(l>j)
      if(mul(sub(slope[j],slope[i]),sub(value[l],value[i]))==mul(sub(slope[l],slope[i]),sub(value[j],value[i]))) return false;
 }
 return true;
}
bool dfs(const vector<int>& ids, const array<uint32_t,20>& d,int dep){
 ++nodes;
 if(dep==(int)ids.size()){assert(check(ids));return true;}
 int b=-1, bc=26;
 for(int i:ids)if(value[i]<0){int c=__builtin_popcount(d[i]);if(c<bc){bc=c;b=i;}}
 if(!bc)return false;
 uint32_t todo=d[b]; if(dep==0) todo &=3; // scaling fixes any first nonzero to 1; keep zero branch.
 while(todo){
  int v=__builtin_ctz(todo);todo&=todo-1;
  auto dd=d;
  value[b]=v;bool ok=true;
  for(int j:ids) if(value[j]<0){
   dd[j]&=compat[b][v][j];
   for(int i:ids) if(i!=b && value[i]>=0)dd[j]&=~(1u<<bad[b][v][i][value[i]][j]);
   if(!dd[j]){ok=false;break;}
  }
  if(ok&&dfs(ids,dd,dep+1)) return true;
  value[b]=-1;
 }
 return false;
}
bool solve(vector<int> ids){
 value.fill(-1); array<uint32_t,20> d;d.fill((1u<<25)-1);return dfs(ids,d,0);
}
int main(){
 for(int i=1;i<25;i++){for(int j=1;j<25;j++)if(mul(i,j)==1)inv[i]=j;assert(inv[i]);}
 for(int i=0;i<20;i++)slope[i]=5+i;
 for(int i=0;i<20;i++)for(int j=0;j<20;j++)if(i!=j)
  for(int a=0;a<25;a++)for(int b=0;b<25;b++){
   // Avoid each B=(r,0) and the horizontal infinity point, by determinant directly.
   bool ok=a!=b;
   for(int r=0;r<5;r++) if(mul(a,sub(slope[j],r))==mul(b,sub(slope[i],r)))ok=false;
   if(ok)compat[i][a][j]|=1u<<b;
   for(int l=0;l<20;l++)if(l!=i&&l!=j)
    bad[i][a][j][b][l]=sum(a,mul(mul(sub(b,a),sub(slope[l],slope[i])),inv[sub(slope[j],slope[i])]));
  }
 unsigned counts[3]={};uint64_t n0=nodes;
 for(int h=0;h<=2;h++){
  for(int i=-1;i<20;i++)for(int j=-1;j<20;j++){
   if(h==0&&(i!=-1||j!=-1))continue;
   if(h==1&&(i<0||j!=-1))continue;
   if(h==2&&(i<0||j<=i))continue;
   vector<int> ids;for(int l=0;l<20;l++)if(l!=i&&l!=j)ids.push_back(l);
   if(solve(ids)){cerr<<"UNEXPECTED solution "<<h<<" "<<i<<" "<<j<<"\n";return 1;}
   counts[h]++;
  }
  cout<<"h="<<h<<" sets="<<counts[h]<<" solutions=0 nodes="<<nodes-n0<<"\n";n0=nodes;
 }
 // positive control: choose a conic parabola subset; simple search on first 8 slopes.
 vector<int> c={0,1,2,3,4,5,6,7};assert(solve(c));cout<<"positive 8 slopes:";for(int i:c)cout<<" "<<value[i];cout<<"\n";
}
