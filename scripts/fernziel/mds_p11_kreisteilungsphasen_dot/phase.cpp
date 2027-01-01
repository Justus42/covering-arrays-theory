#include <bits/stdc++.h>
using namespace std;
using V=array<int,11>;
using E=pair<V,V>;
using R=bitset<256>;
using B=bitset<330>;
const int p=11;
int mod(int a){a%=11;return a<0?a+11:a;}
int inv(int a){assert(a);for(int i=1;i<11;i++)if(i*a%11==1)return i;abort();}
V scale(V a,int t){for(int &x:a)x=mod(x*t);return a;}
V norm0(V a){int z=a[0];for(int &x:a)x=mod(x-z);return a;}
V add(V a,const V &b,int t=1){for(int i=0;i<11;i++)a[i]=mod(a[i]+t*b[i]);return a;}
int dot(const V&a,const V&b){int z=0;for(int i=0;i<11;i++)z+=a[i]*b[i];return mod(z);}
V ray(V a){a=norm0(a);assert(a[1]);return scale(a,inv(a[1]));}
V normw(V a){a=norm0(a);for(int x:a)if(x)return scale(a,inv(x));return a;}
V sw(V a,int i,int j){swap(a[i],a[j]);return norm0(a);}
string show(V a){string s;for(int x:a)s+="0123456789A"[x];return s;}
V parse(string s){assert(s.size()==11);V a;for(int i=0;i<11;i++)a[i]=(s[i]=='A'?10:s[i]-'0');return a;}
bool perm(const V&a){int m=0;for(int x:a)m|=1<<x;return m==2047;}
int chi(int x){assert(x);return (x!=1&&x!=3&&x!=4&&x!=5&&x!=9);}
B col(V a,V b){B c;int j0=0;for(int i=0;i<11;i++)for(int j=0;j<i;j++){int d=mod(a[i]-a[j]-b[i]+b[j]);c.set(j0+min(d,11-d));j0+=6;}return c;}
struct Space{
 vector<V> h;
 map<V,vector<E>> cache;
 int calls=0;
 bool contains(const V&a){for(auto b:h)if(dot(a,b))return false;return true;}
 const vector<E>& split(V w){
  w=normw(w);
  auto it=cache.find(w);if(it!=cache.end())return it->second;
  calls++;
  vector<E> out;V x{},y{};array<int,10> pos{};
  iota(pos.begin(),pos.end(),1);
  // Most constrained positions first by multiplicity in w.
  int m[11]={};for(int a:w)m[a]++;
  stable_sort(pos.begin(),pos.end(),[&](int i,int j){return m[w[i]]>m[w[j]];});
  auto dfs=[&](auto&&self,int k,int ux,int uy)->void{
   if(k==10){if(x<y&&contains(x))out.push_back({x,y});return;}
   int i=pos[k];
   for(int a=1;a<11;a++)if(!(ux>>a&1)){int b=mod(w[i]-a);if(uy>>b&1)continue;x[i]=a;y[i]=b;self(self,k+1,ux|1<<a,uy|1<<b);}
  };
  dfs(dfs,0,1,1);
  // y in U follows w,x in U.
  for(auto &e:out)assert(contains(e.second)&&perm(e.first)&&perm(e.second));
  sort(out.begin(),out.end());
  return cache.emplace(w,move(out)).first->second;
 }
 // Orbit sums have full column rank mod 251, certifying rank over Q.
 map<tuple<V,int,int>,bool> transcache;
 bool anti(V w,int i,int j){
  w=normw(w);auto key=make_tuple(w,i,j);auto old=transcache.find(key);if(old!=transcache.end())return old->second;
  assert(w==sw(w,i,j)&&dot(w,w)!=0);
  const auto &cs=split(w);
  vector<array<int,330>> piv(330);
  bitset<330> has;
  int ninv[251]={};for(int x=1;x<251;x++)for(int z=1;z<251;z++)if(x*z%251==1){ninv[x]=z;break;}
  bool good=true;
  for(auto e:cs){
   E f=minmax(sw(e.first,i,j),sw(e.second,i,j));
   if(e>f)continue;
   assert(binary_search(cs.begin(),cs.end(),f));
   B b=col(e.first,e.second),d=col(f.first,f.second);
   array<int,330> a{};for(int k=0;k<330;k++)a[k]=b[k]+d[k];
   bool newp=false;
   for(int k=0;k<330;k++)if(a[k]){
    if(!has[k]){int z=ninv[a[k]];for(int l=k;l<330;l++)a[l]=a[l]*z%251;piv[k]=a;has.set(k);newp=true;break;}
    int z=a[k];for(int l=k;l<330;l++)a[l]=(a[l]+251*251-z*piv[k][l])%251;
   }
   if(!newp){good=false;break;}
  }
  transcache[key]=good;return good;
 }

 // A rational witness that the designated product need not vanish in
 // the individual linear system: obtain a modular dependency and lift
 // it to an exactly checked integer vector.
 bool witness(V x,V y) {
  V w=add(x,y);V nw=normw(w);
  int f=0;for(int i=1;i<11;i++)if(nw[i]){f=mod(w[i]*inv(nw[i]));break;}
  E target=minmax(scale(x,inv(f)),scale(y,inv(f)));
  const auto& C=split(w);int n=C.size(),ix=lower_bound(C.begin(),C.end(),target)-C.begin();
  assert(ix<n&&C[ix]==target);
  vector<B> cs;for(E e:C)cs.push_back(col(e.first,e.second));
  vector<vector<int>> U(330);vector<bool> has(330);
  int iv[251]={};for(int a=1;a<251;a++)for(int b=1;b<251;b++)if(a*b%251==1){iv[a]=b;break;}
  for(int z=0;z<n;z++){
   int j=(z==n-1?ix:z<ix?z:z+1);
   vector<int> v(330+n);for(int k=0;k<330;k++)v[k]=cs[j][k];v[330+j]=1;
   bool found=false;
   for(int k=0;k<330;k++)if(v[k]){
    if(!has[k]){int t=iv[v[k]];for(int l=k;l<330+n;l++)v[l]=v[l]*t%251;U[k]=v;has[k]=1;found=true;break;}
    int t=v[k];for(int l=k;l<330+n;l++)v[l]=(v[l]+251*251-t*U[k][l])%251;
   }
   if(z==n-1){
    if(found)return false;
    assert(v[330+ix]==1);
    for(int t=1;t<251;t++){
     array<int,330> a{};
     for(int i=0;i<n;i++){int z0=(v[330+i]*t+125)%251-125;if(z0)for(int k=0;k<330;k++)if(cs[i][k])a[k]+=z0;}
     if(all_of(a.begin(),a.end(),[](int a){return a==0;}))return true;
    }
    return false;
   }
  }
  abort();
 }

 // Leading-coefficient diagonal test at w=2a.  We use F_11 rank, not C.
 pair<bool,int> minbad(V a) {
    V w=scale(a,2);const auto &C=split(w);
    vector<array<int,330>> piv(330);bitset<330> has;
    auto insert=[&](B b){
      array<int,330> a{};for(int k=0;k<330;k++)a[k]=b[k];
      for(int k=0;k<330;k++)if(a[k]){
        if(!has[k]){int z=inv(a[k]);for(int l=k;l<330;l++)a[l]=mod(a[l]*z);piv[k]=a;has.set(k);return true;}
        int z=a[k];for(int l=k;l<330;l++)a[l]=mod(a[l]-z*piv[k][l]);
      }
      return false;
    };
    for(E e:C)insert(col(e.first,e.second));
    return {insert(col(a,a)),(int)C.size()};
 }
 vector<pair<int,int>> syms(){
  vector<pair<int,int>> out;
  for(int i=0;i<11;i++)for(int j=i+1;j<11;j++){bool ok=true;for(auto a:h)if(a[i]!=a[j])ok=false;if(ok)out.emplace_back(i,j);}
  return out;
 }
};
struct Solve{
 Space &S;
 vector<V> active; map<V,int> idx;
 vector<R> piv=vector<R>(254); vector<array<V,4>> eqs;
 int nr=0,eq=0,forced=0,tests=0,only2=0,ones=0,sign=0,direct=0;
 bool cap=false,tworows=false,signon=true,stop=false;
 int get(V x){V r=ray(x);auto it=idx.find(r);if(it!=idx.end())return it->second;if(active.size()>=60){cap=true;return -1;}int i=active.size();active.push_back(r);idx[r]=i;forced++;return i;}
 bool push(R r){for(int k=0;k<254;k++)if(r[k]){if(piv[k].none()){piv[k]=r;nr++;return true;}r^=piv[k];}if(r[254]){sign++;stop=true;return false;}return true;}
 void equation(V x,V y,V z,V t,bool anti=true){
  array<V,4> vs={x,y,z,t};
  R v,s;
  for(V a:vs){int i=get(a);if(i<0){cap=true;return;}v.flip(2*i+1);s.flip(2*i);if(chi(a[1]))s.flip(2*i+1);}
  if(anti)s.set(254);
  eq++; eqs.push_back(vs);
  if(signon){if(!push(v))return;push(s);}
 }
 void pairtest(V x,V y){
  if(dot(x,y)==0)return;
  // Transpositions: each accepted orbit test forces the image pair active.
  for(auto [i,j]:S.syms()){
   if(tests>=180){cap=true;return;}
   int a=mod(x[i]-x[j]),b=mod(y[i]-y[j]),t=mod(-a*inv(b));
   V ty=scale(y,t),w=add(x,ty);
   tests++;
   if(S.anti(w,i,j)){
    V sx=sw(x,i,j),sy=sw(ty,i,j);
    if(minmax(x,ty)==minmax(sx,sy)){direct++;stop=true;return;}
    equation(x,ty,sx,sy);
    if(stop||cap)return;
   }
  }
  if(!tworows)return;
  for(int t=1;t<=10;t++){
   if(tests>=180){cap=true;return;}
   V ty=scale(y,t),w=add(x,ty),nw=normw(w);
   int scaleup=0;for(int i=1;i<11;i++)if(nw[i]){scaleup=mod(w[i]*inv(nw[i]));break;}
   assert(scaleup);tests++;
   const auto &C=S.split(w);
   V xx=scale(x,inv(scaleup)),yy=scale(ty,inv(scaleup));
   E target=minmax(xx,yy);assert(binary_search(C.begin(),C.end(),target));
   B tb=col(xx,yy);
   vector<int> cnt(330),oth(330,-1);
   for(int j=0;j<(int)C.size();j++)if(C[j]!=target){
     B b=col(C[j].first,C[j].second)&tb;
     for(int k=0;k<330;k++)if(b[k]){cnt[k]++;oth[k]=j;}
   }
   for(int k=0;k<330;k++)if(tb[k]){
    if(cnt[k]==0){ones++;stop=true;return;}
    if(cnt[k]==1){
      E e=C[oth[k]];only2++;
      equation(x,ty,scale(e.first,scaleup),scale(e.second,scaleup));
      if(stop||cap)return;
    }
   }
  }
 }
 void run(V a,V b){
  get(a);get(b);
  for(unsigned j=1;j<active.size();j++){
   for(unsigned i=0;i<j;i++){pairtest(active[i],active[j]);if(stop||cap)return;}
  }
 }
};
int main(int argc,char**argv){




 if(argc>1&&string(argv[1])=="verifydfs"){
   for(auto [h,g,w]:{tuple<string,string,string>{"06AAA784092","904893A3A37","0123456789A"},{"740615556A6","","0123456789A"}}){
    Space S;S.h={parse(h)};if(!g.empty())S.h.push_back(parse(g));
    V z=parse(w);
    if(!S.contains(z)){ // use an independently found admissible normalized ray
      do{if(S.contains(z))break;}while(next_permutation(z.begin()+2,z.end()));
      assert(S.contains(z));
    }
    V sum=normw(scale(z,2));const auto&C=S.split(sum);
    vector<E> direct;V x=parse("0123456789A");
    do{if(!S.contains(x))continue;V y=add(sum,x,10);if(x<y&&perm(y))direct.push_back({x,y});}while(next_permutation(x.begin()+1,x.end()));
    sort(direct.begin(),direct.end());assert(direct==C);
    cout<<"DFS independent brute scan "<<h<<" "<<show(sum)<<" "<<C.size()<<endl;
   }
   return 0;
 }
 if(argc>1&&string(argv[1])=="pencil"){
   V h=parse("06AAA784092"),g=parse("904893A3A37"),k=parse("61355AA8A53");
   V a=parse("0123456789A"),b=parse("012345687A9");
   assert(!dot(h,a)&&!dot(g,a)&&!dot(k,a)&&!dot(h,b)&&!dot(g,b)&&!dot(k,b));
   for(int t=argc>2?stoi(argv[2]):0;t<=11;t++){
    Space S;S.h={h,t==11?k:add(g,k,t)};V x=a;vector<V> pp;
    do{if(S.contains(x))pp.push_back(x);}while(next_permutation(x.begin()+2,x.end()));
    int bad=0,count=0,lo=INT_MAX,hi=0;
    for(V z:pp){auto [kill,n]=S.minbad(z);bad+=kill;count++;lo=min(lo,n);hi=max(hi,n);if(!kill)break;}
    cout<<"PENCIL "<<t<<" "<<show(S.h[1])<<" "<<pp.size()<<" "<<count<<" "<<bad<<" paircols "<<lo<<" "<<hi<<endl;
   }
   return 0;
 }
 if(argc>1&&(string(argv[1])=="min"||string(argv[1])=="minfull")){
   bool full=string(argv[1])=="minfull";
   vector<vector<string>> hh={{"00000000119"},{"00000000128"},{"000000011AA"},{"0000000129A"},{"0000000138A"},{"0123456789A"},{"06AAA784092","904893A3A37"},{"028336016A5","A1336360968"}};
   for(auto hs:hh){
    if(full&&hs.size()!=2)continue;
    Space S;for(auto h:hs)S.h.push_back(parse(h));
    V x=parse("0123456789A");vector<V> pp;
    do{if(S.contains(x))pp.push_back(x);}while(next_permutation(x.begin()+2,x.end()));
    if(pp.empty())continue;
    int bad=0,count=0,lo=INT_MAX,hi=0;
    int step=full?1:max(1,(int)pp.size()/50);
    for(int q=0;q<(int)pp.size();q+=step){
      auto [kill,n]=S.minbad(pp[q]);bad+=kill;count++;lo=min(lo,n);hi=max(hi,n);
    }
    cout<<"MIN ";for(auto h:hs)cout<<h<<" ";cout<<pp.size()<<" "<<count<<" "<<bad<<" paircols "<<lo<<" "<<hi<<endl;
   }
   return 0;
 }
 if(argc>1&&string(argv[1])=="fresh"){
  for(string hh: {"00000000119","00000000128","000000011AA","0000000129A","0000000138A","0123456789A"}){
   Space S;S.h={parse(hh)};V x=parse("0123456789A");vector<V> pp;
   do{if(S.contains(x))pp.push_back(x);}while(next_permutation(x.begin()+2,x.end()));
   // projective rays normalized x[1]=1; deterministic indices, not a random exhaustion
   cout<<"FRESH "<<hh<<" rays "<<pp.size()<<" syms "<<S.syms().size()<<endl;
   if(pp.empty())continue;
   x=pp.front();if(all_of(pp.begin(),pp.end(),[&](V y){return dot(x,y)==0;})){auto it=find_if(pp.begin(),pp.end(),[&](V v){return any_of(pp.begin(),pp.end(),[&](V y){return dot(v,y)!=0;});});if(it==pp.end())continue;x=*it;}
   int dd=0;
   for(auto [i,j]:S.syms())if(S.anti(add(x,sw(x,i,j)),i,j))dd++;
   cout<<"FRESH_DIRECT "<<hh<<" "<<show(x)<<" "<<dd<<endl;
   uint64_t z=17;int tested=0;
   while(tested<6){
     z=z*6364136223846793005ULL+1;V y=pp[(z>>32)%pp.size()];if(!dot(x,y))continue;
     Solve Z{S};Z.run(x,y);
     cout<<"FRESH_PAIR "<<hh<<" "<<show(y)<<" "<<Z.active.size()<<","<<Z.tests<<","<<Z.eq<<","<<Z.sign<<","<<Z.direct<<","<<Z.cap<<endl;
     tested++;
   }
  }
  return 0;
 }
 if(argc>1&&string(argv[1])=="dump"){
  ifstream f("triangles_sample.txt");int ix;string hs,as,bs,cs;
  while(f>>ix>>hs>>as>>bs>>cs)if(ix==7||ix==72){
   Space S;S.h={parse(hs)};V a=ray(parse(as)),b=ray(parse(bs));
   for(int t=1;t<=10;t++){V y=scale(b,t),w=add(a,y),nw=normw(w);int z=0;for(int i=1;i<11;i++)if(nw[i]){z=mod(w[i]*inv(nw[i]));break;}
    E target=minmax(scale(a,inv(z)),scale(y,inv(z)));const auto& C=S.split(w);
    const int k=lower_bound(C.begin(),C.end(),target)-C.begin();assert(k<(int)C.size()&&C[k]==target);
    cout<<"MATRIX "<<ix<<" "<<t<<" "<<C.size()<<" "<<k<<"\n";
    for(E e:C){B b=col(e.first,e.second);for(int i=0;i<330;i++)cout<<b[i];cout<<"\n";}
   }
  }
  return 0;
 }

 ifstream in("triangles_sample.txt");int ix;string hs,as,bs,cs;
 while(in>>ix>>hs>>as>>bs>>cs){
   Space S;S.h={parse(hs)};
   V a=parse(as),b=parse(bs),c=parse(cs);
   assert(S.contains(a)&&S.contains(b)&&S.contains(c));
   int closure=0,kill=0;
   for(V x:{a,b,c})if(S.anti(add(x,sw(x,5,7)),5,7))kill++;
   int check=0;
   for(auto [x,y]:{E{a,b},E{a,c},E{b,c}}){
     V w=add(x,y,10);
     assert(dot(w,w)&&S.anti(w,5,7));check++;
     // The new closure rule: at least one endpoint has its own transposed pair forbidden.
     if(S.anti(add(x,sw(x,5,7)),5,7)||S.anti(add(y,sw(y,5,7)),5,7))closure++;
   }
   Solve D{S};D.run(a,b);
   Solve F{S};F.tworows=true;if(ix<20) F.run(a,b);
   cout<<"R8 "<<ix<<" directvertices "<<kill<<" collapsing "<<closure<<"/"<<check<<" closure "<<D.active.size()<<","<<D.tests<<","<<D.eq<<","<<D.sign<<","<<D.direct<<","<<D.cap<<" mixed "<<F.active.size()<<","<<F.tests<<","<<F.eq<<","<<F.only2<<","<<F.ones<<","<<F.sign<<","<<F.direct<<","<<F.cap<<" targets "<<S.calls<<"\n";
   int extra=0,esig=0,edir=0,ecap=0;for(auto [x,y]:{E{a,c},E{b,c}}){Solve Z{S};Z.run(x,y);esig+=Z.sign;edir+=Z.direct;ecap+=Z.cap;extra+=Z.stop;}cout<<"EXTRA "<<ix<<" "<<extra<<","<<esig<<","<<edir<<","<<ecap<<"\n";
   if(D.sign){Solve X{S};X.signon=false;X.run(a,b);int wit=0;for(int t=1;t<=10;t++)wit+=S.witness(ray(a),scale(ray(b),t));cout<<"SIGNCONTROL "<<ix<<" closure_without_sign "<<X.active.size()<<","<<X.tests<<","<<X.direct<<","<<X.cap<<" kernel_witnesses "<<wit<<"/10\n";cout<<"CERT "<<ix<<" "<<hs<<" "<<D.eqs.size()<<"\n";for(auto es:D.eqs){for(auto x:es)cout<<show(x)<<" ";cout<<"\n";}}
 }
 for(auto [h,g]:{pair<string,string>{"06AAA784092","904893A3A37"},{"028336016A5","A1336360968"}}){
   Space S;S.h={parse(h),parse(g)};V a=parse("0123456789A"),b=parse("012345687A9");
   assert(S.contains(a)&&S.contains(b));
   Solve F{S};F.tworows=true;F.run(a,b);
   cout<<"R7 "<<h<<" "<<g<<" mixed "<<F.active.size()<<","<<F.tests<<","<<F.eq<<","<<F.only2<<","<<F.ones<<","<<F.sign<<","<<F.direct<<","<<F.cap<<" targets "<<S.calls<<"\n";
 }
}
