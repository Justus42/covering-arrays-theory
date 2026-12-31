#define main marks_main
#include "marks.cpp"
#undef main
int main(int argc,char**argv){
 p=atoi(argv[1]);q=p*p;sz=q*q;N=2;while(true){bool sq=false;for(int i=1;i<p;i++)sq|=(i*i%p==N);if(!sq)break;N++;}
 vector<int> G;for(int i=0;i<sz;i++)if(det(dec(i)))G.push_back(i);
 vector<vector<int>> Fs;set<vector<int>> seen;
 for(int i:G){M T=dec(i);if(mul(T,T)!=scale(I,N))continue;vector<int> F;for(int a=0;a<p;a++)for(int b=0;b<p;b++)if(a||b)F.push_back(id(addm(scale(I,a),scale(T,b))));sort(F.begin(),F.end());if(seen.insert(F).second)Fs.push_back(F);}
 assert(Fs.size()==p*(p-1)/2);
 vector<vector<int>> cls;vector<int> sizes;
 for(auto F:Fs){vector<int>C(sz,-1);int idx=0;for(int x:G)if(C[x]<0){for(int y:F){int z=id(mul(dec(x),dec(y)));assert(C[z]==-1);C[z]=idx;}idx++;}cls.push_back(C);sizes.push_back(idx);}
 vector<set<int>> types={{},{1},{1,2},{1,p-1}};
 if(p==7)types={{},{1},{1,3},{1,2},{1,6},{1,2,3},{1,2,4},{1,2,5},{1,2,6}};
 for(auto U:types){
 auto S=spread(U);vector<bool> r(q+1),s(q+1);
 for(int i=0;i<=q;i++){bool ax=i==q||i==0;r[i]=ax||!U.count(fnorm(i));s[i]=ax||U.count(fnorm(i));}
 int mx=0;array<int,4>wit{};long long tests=0;
 for(int a=0;a<=q;a++)for(int b=a+1;b<=q;b++){
  auto C=chart(S,a,b);
  for(int f=0;f<(int)Fs.size();f++){
   vector<array<int,3>> counts(sizes[f]);for(auto& t:counts)t={2,int(r[a])+int(r[b]),int(s[a])+int(s[b])};
   int j=0;for(int i=0;i<=q;i++)if(i!=a&&i!=b){auto &T=counts[cls[f][C[j++]]];T[0]++;T[1]+=r[i];T[2]+=s[i];}
   for(int c=0;c<sizes[f];c++){auto t=counts[c];if(t[1]>p+1||(!U.empty()&&t[2]>p+1))continue;tests++;
    if(t[0]>mx){mx=t[0];wit={a,b,f,c};}}
  }
 }
 cout<<"third p "<<p<<" U";for(int u:U)cout<<" "<<u;cout<<" max "<<mx<<" cases "<<tests<<" witness";for(int w:wit)cout<<" "<<w;cout<<endl;
 }
}
