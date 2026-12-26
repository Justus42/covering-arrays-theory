#include <bits/stdc++.h>
using namespace std;
const int p=11;
using Vec=vector<int>;
vector<Vec> words;
set<Vec> seen;
void gen(Vec&w,int m,int s,bool shift){if(w.size()==p){if(s%p||seen.count(w))return;words.push_back(w);for(int a=1;a<p;a++)for(int b=0;b<(shift?p:1);b++){auto v=w;for(int &x:v)x=(a*x+b)%p;sort(v.begin(),v.end());seen.insert(v);}return;}for(int x=m;x<p;x++){w.push_back(x);gen(w,x,s+x,shift);w.pop_back();}}
struct DP{
 Vec w,c,step,tot;int states,den;vector<array<int,p>> f;
 DP(Vec a){
  for(int x:a){if(w.empty()||x!=w.back()){w.push_back(x);c.push_back(1);}else c.back()++;}
  states=1;for(int x:c){step.push_back(states);states*=x+1;}
  tot.resize(states);for(int m=0;m<states;m++){for(int k=0;k<c.size();k++)tot[m]+=m/step[k]%(c[k]+1);}
  den=1;for(int i=1;i<=p;i++)den*=i;for(int x:c)for(int j=2;j<=x;j++)den/=j; f.resize(states);
 }
 int calc(const Vec &l){
  for(auto &x:f)x.fill(0);f[0][0]=1;
  for(int m=0;m<states-1;m++){int L=l[tot[m]];for(int k=0;k<c.size();k++){if(m/step[k]%(c[k]+1)==c[k])continue;auto &g=f[m+step[k]];int t=L*w[k]%p;for(int a=0;a<p;a++)g[(a+t)%p]+=f[m][a];}}
  return f.back()[0];
 }
};
int main(int argc,char**argv){
 bool shift=argc>1&&string(argv[1])=="shift";Vec v; if(argc>1 && string(argv[1])=="selected"){ifstream wr("words.txt");while(wr>>v.emplace_back()){for(int i=1;i<p;i++){int x;wr>>x;v.push_back(x);}words.push_back(v);v.clear();}v.clear();}else gen(v,0,0,shift);
 vector<Vec> ls;ifstream in("freq.txt");while(in>>v.emplace_back()){for(int i=1;i<p;i++){int x;in>>x;v.push_back(x);}if(!shift||accumulate(v.begin(),v.end(),0)%p==0)ls.push_back(v);v.clear();}
 // prepend permutation
 Vec perm(p);iota(perm.begin(),perm.end(),0);ls.insert(ls.begin(),perm);
 // print data: den and zero dot counts, with row and col labels
 cout<<words.size()<<" "<<ls.size()<<"\n";for(auto l:ls){for(int x:l)cout<<x<<" ";cout<<"\n";}
 sort(words.begin(),words.end(),[](auto a,auto b){return make_pair(count(a.begin(),a.end(),0)*-1,a)<make_pair(count(b.begin(),b.end(),0)*-1,b);});
 for(auto w:words){DP d(w);for(int x:w)cout<<x<<" ";cout<<d.den<<" ";for(auto l:ls)cout<<d.calc(l)<<" ";cout<<"\n";}
}
