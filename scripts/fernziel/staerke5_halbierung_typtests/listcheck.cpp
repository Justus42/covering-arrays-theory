// Unabhängige Kontrolle der Listen aus lists.cpp: eigene Matrixarithmetik, Chartformel aus
// Dots control.py (ohne 4x4-Gauss), ALLE Normmengen des Typs (alle Rotationen), BEIDE Träger,
// alle geordneten Markentripel ohne Erstmarkenreduktion. Prüft: jede Rohliste liegt in der
// Gesamtliste, jede PGL2-Bahn wird getroffen, die Trägerbilder liegen in genau einem
// F49-Teilkörper, der die Liste in genau 24 Elementen trifft.
// Aufruf: listcheck <typ>  (liest ab<typ>.txt, q<typ>.txt)
#include <bits/stdc++.h>
using namespace std;
const int P=7;
typedef array<int,4> Mx;
int md(int x){x%=P;return x<0?x+P:x;}
int enc(const Mx&a){return ((a[0]*P+a[1])*P+a[2])*P+a[3];}
Mx mm(const Mx&a,const Mx&b){return {md(a[0]*b[0]+a[1]*b[2]),md(a[0]*b[1]+a[1]*b[3]),md(a[2]*b[0]+a[3]*b[2]),md(a[2]*b[1]+a[3]*b[3])};}
int dt(const Mx&a){return md(a[0]*a[3]-a[1]*a[2]);}
int iv(int x){for(int y=1;y<P;y++)if(md(x*y)==1)return y;abort();}
Mx mi(const Mx&a){int d=iv(dt(a));return {md(a[3]*d),md(-a[1]*d),md(-a[2]*d),md(a[0]*d)};}
Mx ms(const Mx&a,const Mx&b){return {md(a[0]-b[0]),md(a[1]-b[1]),md(a[2]-b[2]),md(a[3]-b[3])};}
int nrm(int f){int a=f%P,b=f/P;return md(a*a-3*b*b);}
struct VH{size_t operator()(const vector<int>&v)const{size_t h=0;for(int x:v)h=h*1000003u+x;return h;}};
pair<vector<vector<int>>,vector<vector<int>>> load(string fn){ifstream f(fn);int a,b;f>>a>>b;vector<vector<int>>R(a,vector<int>(48)),A(b,vector<int>(48));for(auto&v:R)for(int&x:v)f>>x;for(auto&v:A)for(int&x:v)f>>x;return {R,A};}
int main(int argc,char**argv){
 int type=atoi(argv[1]);const Mx I={1,0,0,1};
 // Typklassen aller 20 Dreiermengen: Rotation (Normskalierung) und Komplement (Trägertausch)
 auto rot=[&](set<int> s,int d){set<int>t;for(int x:s)t.insert(md(x*d));return t;};
 auto comp=[&](set<int> s){set<int>t;for(int k=1;k<P;k++)if(!s.count(k))t.insert(k);return t;};
 vector<set<int>> subs;for(int a=1;a<P;a++)for(int b=a+1;b<P;b++)for(int c=b+1;c<P;c++)subs.push_back({a,b,c});
 auto cls=[&](set<int> s){set<int> best=s;for(int d=1;d<P;d++){best=min(best,rot(s,d));best=min(best,rot(comp(s),d));}return best;};
 map<set<int>,int> cc;for(auto&s:subs)cc[cls(s)]++;
 cout<<"classes of 3-subsets under rotation+complement:";for(auto&[s,n]:cc){cout<<" {";for(int x:s)cout<<x;cout<<"}:"<<n;}cout<<"\n";
 set<int> tsel=type==0?set<int>{1,2,3}:type==1?set<int>{1,2,5}:set<int>{1,2,4};
 vector<set<int>> sels;for(auto&s:subs)if(cls(s)==cls(tsel))sels.push_back(s);
 // Komponenten: 0..48 Graphen, 49 = Ferngerade (kein Graph)
 auto comps=[&](const set<int>&sel){vector<Mx> S(49);for(int f=0;f<49;f++){int a=f%P,b=f/P;bool anti=f>0&&!sel.count(nrm(f));int s=anti?-1:1;S[f]={a,md(3*b),b,a};if(anti)S[f]={a,md(-3*b),b,md(-a)};}return S;};
 auto chart=[&](const vector<Mx>&S,int u,int v){map<int,Mx> out;for(int k=0;k<50;k++){if(k==u||k==v)continue;Mx r;
   if(u==49)r=mi(ms(S[k],S[v]));else if(v==49)r=ms(S[k],S[u]);else if(k==49)r={P-1,0,0,P-1};
   else{Mx a=S[u],b=S[v],t=S[k];Mx x=mm(mi(ms(a,b)),ms(t,b)),y=mm(mi(ms(b,a)),ms(t,a));r=mm(y,mi(x));}
   assert(dt(r));out[k]=r;}return out;};
 // Teilkörper F49 in M2(F7): F7[T], T^2=3I
 vector<set<int>> fields;{set<set<int>>fs;for(int c=0;c<2401;c++){Mx T={c/343,c/49%7,c/7%7,c%7};if(mm(T,T)==Mx{3,0,0,3}){set<int>f;for(int a=0;a<P;a++)for(int b=0;b<P;b++)if(a||b)f.insert(enc({md(a+b*T[0]),md(b*T[1]),md(b*T[2]),md(a+b*T[3])}));fs.insert(f);}}fields.assign(fs.begin(),fs.end());}
 assert(fields.size()==21);
 // PGL2-Vertreter (erste Nichtnull = 1) und Bahnen der Gesamtlisten
 vector<Mx> pg;for(int c=0;c<2401;c++){Mx g={c/343,c/49%7,c/7%7,c%7};if(!dt(g))continue;int f=0;while(!g[f])f++;if(g[f]==1)pg.push_back(g);}
 assert(pg.size()==336);
 vector<array<int,2401>> cj;for(auto&g:pg){array<int,2401>t{};Mx gi=mi(g);for(int c=0;c<2401;c++){Mx x={c/343,c/49%7,c/7%7,c%7};if(dt(x))t[c]=enc(mm(mm(g,x),gi));}cj.push_back(t);}
 for(int qmode=0;qmode<2;qmode++){
  auto [R,A]=load(string(qmode?"q":"ab")+to_string(type)+".txt");
  unordered_map<vector<int>,int,VH> orb;
  for(size_t r=0;r<R.size();r++)for(auto&t:cj){vector<int>W;for(int x:R[r])W.push_back(t[x]);sort(W.begin(),W.end());auto it=orb.find(W);if(it==orb.end())orb[W]=r;else assert(it->second==(int)r);}
  assert(orb.size()==A.size());for(auto&v:A)assert(orb.count(v));
  vector<char> hit(R.size());long long raw=0;unordered_set<vector<int>,VH> distinct;long long fieldok=0;
  for(auto&sel:sels){auto S=comps(sel);
   for(int carrier=0;carrier<(qmode?1:2);carrier++){
    vector<int> K;for(int k=0;k<50;k++){bool axis=(k==0||k==49);bool lin=k<49&&k>0&&sel.count(nrm(k));if(qmode||axis||(carrier==0?lin:!lin))K.push_back(k);}
    if(!qmode)assert(K.size()==26);
    for(int u:K)for(int v:K)if(v!=u){auto C=chart(S,u,v);for(int w:K)if(w!=u&&w!=v){Mx Dn=mi(C[w]);vector<int>L;for(auto&[k,m]:C)L.push_back(enc(mm(Dn,m)));sort(L.begin(),L.end());
      assert(L.size()==48);raw++;auto it=orb.find(L);assert(it!=orb.end());hit[it->second]=1;distinct.insert(L);
      if(!qmode){set<int> img;for(int k:K)if(k!=u&&k!=v)img.insert(enc(mm(Dn,C[k])));assert(img.size()==24);
       int which=-1,n24=0;for(int j=0;j<21;j++){int h=0;for(int x:L)h+=fields[j].count(x);if(h==24)n24++;bool all=true;for(int x:img)all&=fields[j].count(x)>0;if(all){assert(which<0);which=j;}}
       assert(which>=0&&n24==1);int h=0;for(int x:L)h+=fields[which].count(x);assert(h==24);fieldok++;}}}
   }
  }
  int nh=0;for(char c:hit)nh+=c;
  cout<<"type "<<type<<(qmode?" Q":" AB")<<" normsets "<<sels.size()<<" raw charts "<<raw<<" distinct "<<distinct.size()<<" orbits hit "<<nh<<"/"<<R.size()<<" all "<<A.size();
  if(!qmode)cout<<" carrier-field unique "<<fieldok;cout<<"\n";assert(nh==(int)R.size());
 }
}
