#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct C{U m; int s[50];}; vector<C> cs;vector<int> by[50];vector<int> cur; set<vector<int>> seen[30]; long long nodes[30]={}, valid[30]={};int cap=23,R=7;int cnt[50]={};
// 350 indices need 9 bits, 7*9=63
vector<int> key(){auto x=cur;sort(x.begin(),x.end());return x;}
void dfs(U un){int n=cur.size(); if(!seen[n].insert(key()).second)return; nodes[n]++;int own=0;for(int i=0;i<50;i++)own+=cnt[i]==1;
 if(own==0){valid[n]++;cout<<__builtin_popcountll(un);for(int i:cur)cout<<' '<<i;cout<<'\n';}
 if(n==R)return; if(own>2*n*(R-n))return; // each additional circle intersects each existing one at <=2
 int bp=-1;vector<int> best;
 for(int j=0;j<50;j++)if(cnt[j]==1){vector<int> tmp;for(int a:by[j])if(find(cur.begin(),cur.end(),a)==cur.end() && __builtin_popcountll(un|cs[a].m)<=cap)tmp.push_back(a);if(bp<0||tmp.size()<best.size()){bp=j;best=move(tmp);if(best.empty())return;}}
 if(bp<0){for(int a=0;a<(int)cs.size();a++)if(find(cur.begin(),cur.end(),a)==cur.end()&&__builtin_popcountll(un|cs[a].m)<=cap)best.push_back(a);}
 for(int a:best){cur.push_back(a);U m=cs[a].m;while(m){int i=__builtin_ctzll(m);m&=m-1;cnt[i]++;}dfs(un|cs[a].m);m=cs[a].m;while(m){int i=__builtin_ctzll(m);m&=m-1;cnt[i]--;}cur.pop_back();}
}
int main(int argc,char**argv){if(argc>1)cap=atoi(argv[1]);R=3*cap/(32-cap);string line;getline(cin,line);int idx;U m;while(cin>>idx>>m){C c{};c.m=m;for(int z=0;z<8;z++){int i,s;cin>>i>>s;c.s[i]=s;by[i].push_back(idx);}cs.push_back(c);}for(int a=1;a<350;a++){// all circles through 0, infinity: 8 total; normalized R1 index 0
 if((cs[a].m&1)==0||!(cs[a].m>>49&1))continue;if(__builtin_popcountll(cs[a].m&cs[0].m)!=2)continue;
 cur={0,a};for(int i=0;i<50;i++)cnt[i]=((cs[0].m>>i)&1)+((cs[a].m>>i)&1);dfs(cs[0].m|cs[a].m);
 }for(int i=0;i<=R;i++)cerr<<i<<" nodes "<<nodes[i]<<" closed "<<valid[i]<<'\n';}
