#define main s9_main
#include "s9.cpp"
#undef main
// A real projective conic containing the offset cap plane section and E.
int rank_small(vector<array<int,5>> R){int k=0;for(int j=0;j<5;j++){int i=k;while(i<(int)R.size()&&!R[i][j])i++;if(i==(int)R.size())continue;swap(R[i],R[k]);int f=iv9[R[k][j]];for(int a=j;a<5;a++)R[k][a]=mu9[f][R[k][a]];for(i=k+1;i<(int)R.size();i++){f=R[i][j];for(int a=j;a<5;a++)R[i][a]=sub9(R[i][a],mu9[f][R[k][a]]);}k++;}return k;}
bool conic6(const Off&A,int mask){for(int b=mask;b;b=(b-1)&mask){if(__builtin_popcount((unsigned)b)!=6)continue;vector<int>ts;for(int j=0;j<10;j++)if(b>>j&1)ts.push_back(j);Off B=A;normalize(B,ts);A2 w{};bool planar=true;for(int t:ts){if(w[0]||w[1]){if(det(w,B[t])){planar=false;break;}}else w=B[t];}if(!planar||(!w[0]&&!w[1]))continue;int i=w[0]?0:1,v=iv9[w[i]];vector<array<int,5>>R;for(int t:ts){int a=ell(t)[0],b=ell(t)[1],f=mu9[B[t][i]][v];R.push_back({mu9[a][a],mu9[a][b],mu9[b][b],mu9[a][f],mu9[b][f]});}if(rank_small(R)<5)return true;}return false;}
Space parseZ(string a,string b){Space z{};for(int i=0;i<5;i++){z[0][i]=a[i]-'0';z[1][i]=b[i]-'0';}return z;}
Task readTask(string a,string b){Space z=parseZ(a,b);bool rk2=false;for(int i=0;i<5;i++)if(z[1][i])rk2=true;return {z,rk2?2:1};}
