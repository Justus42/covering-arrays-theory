#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
int mod(int a){return (a%17+17)%17;}
int powm(int a,int e){int r=1;while(e--)r=r*a%17;return r;}
struct C{U m;int s[50];};vector<C> cs;
int mrank(const vector<int>& ids,int z){int r=0,n=ids.size(),M[50][22]{};for(int a=0;a<n;a++){auto &c=cs[ids[a]];for(int m=0;m<50;m++)if(c.m>>m&1)M[m][a]=powm(z,c.s[m]);}
 for(int j=0;j<n;j++){int i=r;while(i<50&&!M[i][j])i++;if(i==50)continue;for(int k=j;k<n;k++)swap(M[i][k],M[r][k]);int v=powm(M[r][j],15);for(int k=j;k<n;k++)M[r][k]=M[r][k]*v%17;for(i=r+1;i<50;i++)if(M[i][j]){int t=M[i][j];for(int k=j;k<n;k++)M[i][k]=mod(M[i][k]-t*M[r][k]);}r++;}return r;
}
int main(){ifstream f("circles7.txt");string l;getline(f,l);int i;U m;while(f>>i>>m){C c{};c.m=m;for(int j=0;j<8;j++){int x,s;f>>x>>s;c.s[x]=s;}cs.push_back(c);}ifstream in("sup28.txt");map<tuple<int,int,int>,int> counts;long long impossible=0,nochar=0,single=0;set<vector<int>> seen;ofstream allow("fourier-allowed.txt");int roots[]={16,4,2};
 while(getline(in,l)){istringstream s(l);int u,k; s>>u;vector<int> ids;while(s>>k)ids.push_back(k);sort(ids.begin(),ids.end());assert(seen.insert(ids).second);int mask=0;for(int i=0;i<3;i++)if(mrank(ids,roots[i])<(int)ids.size())mask|=1<<i;bool nest=1;for(int m=0;m<50;m++){int t=0;for(int a:ids)t+=(cs[a].m>>m)&1;if(t&&t!=2)nest=0;}counts[{u,nest,mask}]++;if(!mask){impossible++;nochar++;}else if(__builtin_popcount(mask)==1&&!nest){impossible++;single++;}else{for(unsigned q=0;q<ids.size();q++)allow<<ids[q]<<(q+1==ids.size()?"\n":" ");}}
 for(auto [k,v]:counts){auto [u,n,mask]=k;cout<<"delta "<<u<<" nest "<<n<<" ordersmask "<<mask<<" count "<<v<<'\n';}cout<<"total "<<seen.size()<<" excluded by Fourier "<<impossible<<" (no character "<<nochar<<", single order non-nest "<<single<<")\n";
}
