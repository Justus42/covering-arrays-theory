#define main saved_main
#include "familysearch.cpp"
#undef main
int blockrank(Edge a,Edge b,Edge c){int X[6][6]={};Edge ar[3]={a,b,c};for(int l=0;l<3;l++){M z=mat[Ds[ar[l].d]],w=mat[ar[l].b];int v=2*l;X[0][v]=z.a;X[0][v+1]=z.b;X[1][v]=z.c;X[1][v+1]=z.d;X[2][v]=1;X[3][v+1]=1;X[4][v]=r(-w.a);X[4][v+1]=r(-w.b);X[5][v]=r(-w.c);X[5][v+1]=r(-w.d);}
 int k=0;for(int j=0;j<6;j++){int i=k;while(i<6&&!X[i][j])i++;if(i==6)continue;for(int v=0;v<6;v++)swap(X[k][v],X[i][v]);int u=1;while(r(u*X[k][j])!=1)u++;for(int v=j;v<6;v++)X[k][v]=r(X[k][v]*u);for(int i=k+1;i<6;i++){int u=X[i][j];for(int v=j;v<6;v++)X[i][v]=r(X[i][v]-u*X[k][v]);}k++;if(k==6)break;}return k;
}
long long directnodes=0,ranktests=0;
bool brute(const Dom&V,int k,int need,W P,vector<Edge>&chosen){if(!need)return 1;if(k==42)return 0;directnodes++;int n=0;for(int i=k;i<42;i++)n+=!!V[i];if(n<need)return 0;U m=V[k];while(m){int a=bit(m);m&=m-1;W P1=P&allow[a];if(!P1)continue;Edge e{k,a,mul(A[a],Ds[k])};bool ok=1;
 for(auto q:chosen)if(!detv[sub(A[e.a],A[q.a])]||!detv[sub(e.b,q.b)]){ok=0;break;}if(!ok)continue;
 for(int i=0;i<(int)chosen.size()&&ok;i++)for(int j=0;j<i;j++){ranktests++;if(blockrank(e,chosen[i],chosen[j])<6){ok=0;break;}}
 if(!ok)continue;chosen.push_back(e);if(brute(V,k+1,need-1,P1,chosen))return 1;chosen.pop_back();}
 return brute(V,k+1,need,P,chosen);
}
int main(){init(7);for(int d=1;d<N;d++)if(tr(d)==0&&detv[d]==2)Ds.push_back(d);assert(Ds.size()==42);
 subtable.resize(N*N);addtable.resize(N*N);vector<int>neg(N);for(int x=0;x<N;x++)neg[x]=sc(x,-1);for(int x=0;x<N;x++)for(int y=0;y<N;y++){subtable[x*N+y]=add(x,neg[y]);addtable[x*N+y]=add(x,y);}
 bad.resize(N);ifstream f("families7.txt");int id,k;f>>id>>k;vector<vector<int>>V(k,vector<int>(48));for(auto&v:V)for(int&x:v)f>>x;set<int>S;for(auto&v:V)S.insert(v.begin(),v.end());A.assign(S.begin(),S.end());models.assign(k,0);allow.assign(A.size(),0);for(int m=0;m<k;m++)for(int a:V[m]){int i=lower_bound(A.begin(),A.end(),a)-A.begin();models[m]|=U(1)<<i;allow[i]|=1ull<<m;}
 for(int x=0;x<N;x++)for(int j=0;j<(int)A.size();j++)if(!detv[sub(A[j],x)])bad[x]|=U(1)<<j;
 mt19937 rng(1739);int positive=0,negative=0;
 for(int trial=0;trial<160;trial++){Dom T{};vector<int>d(42);iota(d.begin(),d.end(),0);shuffle(d.begin(),d.end(),rng);int n=4+rng()%3,need=3+rng()%(n-2);
  W P=0;for(int i=0;i<3;i++)P|=1ull<<(rng()%k);for(int i=0;i<n;i++)for(int j=0;j<3+(int)(rng()%4);j++)T[d[i]]|=U(1)<<(rng()%A.size());for(U&v:T)v&=pool(P);
  Tree Q;Q.limit=1000000;bool x=Q.rec(T,need,P);assert(!Q.cap);vector<Edge>e;bool y=brute(T,0,need,P,e);assert(x==y);positive+=x;negative+=!x;
 }
 assert(positive&&negative);cout<<"family small direct controls 160 positive "<<positive<<" negative "<<negative<<" direct nodes "<<directnodes<<" block rank tests "<<ranktests<<endl;
}
