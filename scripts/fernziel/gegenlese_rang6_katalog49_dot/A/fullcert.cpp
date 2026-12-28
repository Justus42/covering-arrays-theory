#include <bits/stdc++.h>
using namespace std;
using A=array<int,11>; using K=uint64_t;
const int p=11; int iv[11];
int md(int a){a%=11;return a<0?a+11:a;}
K key(const A&a){K k=0;for(int i=0;i<11;i++)k|=K(a[i])<<(4*i);return k;}
A unhex(K k){A a{};for(int i=0;i<11;i++)a[i]=(k>>(5*i))&31;return a;}
A norm(A a,int i=0,int j=1){int c=a[i],m=iv[md(a[j]-c)];assert(m);for(int&x:a)x=md((x-c)*m);return a;}
int dot(A const&a,A const&b){int s=0;for(int i=0;i<11;i++)s+=a[i]*b[i];return s%11;}
bool perm(A const&a){unsigned m=0;for(int x:a)m|=1u<<x;return m==2047;}
K sig(A const&a){A v{};int j=0;for(int t=1;t<=5;t++)v[j++]=md(a[(3+t)%11]+a[(3-t+11)%11]-2*a[3]);for(int x:v)if(x){for(int&y:v)y=y*iv[x]%11;break;}return key(v);}
vector<A> ps; unordered_map<K,int> idx; vector<int> par,orb;
int root(int a){return par[a]==a?a:par[a]=root(par[a]);}
void join(int a,int b){a=root(a);b=root(b);if(a>b)swap(a,b);par[b]=a;}
int rel(int i,int j){A a{};for(int t=0;t<11;t++)a[ps[i][t]]=ps[j][t];return orb[idx.at(key(a))];}
bool ok(int i,int j,int k){return dot(ps[i],ps[j])==0||rel(i,j)>=k;}
vector<A> basis(vector<A> v){int r=0;for(int c=0;c<11;c++){int i=r;while(i<(int)v.size()&&!v[i][c])i++;if(i==(int)v.size())continue;swap(v[r],v[i]);int m=iv[v[r][c]];for(int&x:v[r])x=x*m%11;for(i=0;i<(int)v.size();i++)if(i!=r){int l=v[i][c];for(int j=0;j<11;j++)v[i][j]=md(v[i][j]-l*v[r][j]);}r++;}v.resize(r);return v;}
bool contains(vector<A> const&b,A const&v){auto c=b;c.push_back(v);return basis(c).size()==b.size();}

// Alternative independent proof: a pair is deleted if one G target has no
// surviving distinct unordered supporting pair; explore a shallow proof tree.
K pack5(const A&a){K k=0;for(int j=0;j<11;j++)k|=K(a[j])<<(5*j);return k;}
K ones=0,hi=0;
K add5(K a,K b){K s=a+b;return s-11*(((s+5*ones)&hi)>>4);}
K mul5(K a,int c){K b=0;for(;c;c>>=1,a=add5(a,a))if(c&1)b=add5(b,a);return b;}
bool bij5(K a){int mask=0;for(int j=0;j<11;j++)mask|=1<<((a>>(5*j))&31);return mask==2047;}
struct GData{vector<K> U,V,negU;unordered_map<K,int> findV;};
struct Proof{
 vector<int>C;int k;vector<tuple<int,int,int>>opts;
 vector<unique_ptr<GData>>cache;
 unordered_map<uint64_t,int>dead;
 int n;vector<int8_t> good;long long calls=0;
 Proof(vector<int>cc,int kk):C(move(cc)),k(kk),n(C.size()),good(size_t(C.size())*C.size(),-1){
  for(int a=0;a<11;a++)for(int b=a+1;b<11;b++)for(int t=2;t<=6;t++)opts.emplace_back(a,b,t);
  cache.resize(opts.size());
 }
 bool allowed(int i,int j){if(i==j)return false; if(i>j)swap(i,j);auto &v=good[size_t(i)*n+j];if(v<0)v=ok(C[i],C[j],k);return v;}
 GData& get(int q){
  if(cache[q])return *cache[q];auto z=make_unique<GData>();auto[a,b,t]=opts[q];
  z->findV.reserve(n*2);
  for(int i=0;i<n;i++){K w=pack5(norm(ps[C[i]],a,b));z->U.push_back(mul5(w,md(1-t)));z->V.push_back(mul5(w,t));z->negU.push_back(mul5(w,md(t-1)));z->findV[z->V.back()]=i;}
  cache[q]=move(z);return *cache[q];
 }
 uint64_t edge(int i,int j){if(i>j)swap(i,j);return uint64_t(i)*n+j;}
 // return alternatives (only distinct unordered pairs, with live upper set)
 vector<pair<int,int>> supports(int i,int j,int q,bool reverse,int limit){
  auto&z=get(q);if(reverse)swap(i,j);K w=add5(z.U[i],z.V[j]);
  if(bij5(w))return {{-1,-1}};
  vector<pair<int,int>>p;
  for(int h=0;h<n;h++){auto it=z.findV.find(add5(w,z.negU[h]));if(it==z.findV.end())continue;int l=it->second;
   if(edge(h,l)==edge(i,j)||!allowed(h,l))continue;
   if(dead.count(edge(h,l)))continue;
   if(h>l)p.emplace_back(l,h);else p.emplace_back(h,l);
   if((int)p.size()>=limit)break;
  }return p;
 }
 bool kill(int i,int j,int depth){
  if(dead.count(edge(i,j)))return true;calls++;
  // Depth zero: find a single unsatisfied G constraint using all currently allowed edges.
  for(int q=0;q<int(opts.size());q++)for(int o=0;o<2;o++){
   if(o&&std::get<2>(opts[q])==6)continue;
   auto sup=supports(i,j,q,o,1);if(sup.empty()){dead[edge(i,j)]=q;return true;}
  }
  if(depth==0)return false;
  // Try the constraints with the smallest number of alternative edges first.
  vector<tuple<int,int,vector<pair<int,int>>>> candidates;
  for(int q=0;q<int(opts.size());q++)for(int o=0;o<2;o++){
   if(o&&std::get<2>(opts[q])==6)continue;
   auto su=supports(i,j,q,o,5);if(!su.empty()&&su[0].first<0)continue;
   if(su.size()>=5)continue;
   candidates.emplace_back(q,o,move(su));
  }
  stable_sort(candidates.begin(),candidates.end(),[](auto const&a,auto const&b){return std::get<2>(a).size()<std::get<2>(b).size();});
  for(auto &[q,o,su]:candidates){bool all=true;for(auto [a,b]:su){if(!kill(a,b,depth-1)){all=false;break;}}if(all){dead[edge(i,j)]=q;return true;}}
  return false;
 }
 bool full(int i,int j){
  vector<pair<int,int>> E;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(!dead.count(edge(a,b))&&allowed(a,b))E.emplace_back(a,b);
  bool changed=true;int rounds=0;
  while(changed){changed=false;rounds++;
   for(int qi=0;qi<(int)opts.size();qi++){
    auto &z=get(qi);int t=std::get<2>(opts[qi]);
    unordered_map<K,int> cnt;cnt.reserve(E.size()*2);
    vector<array<K,2>> imgs;imgs.reserve(E.size());
    for(auto[a,b]:E){K w=add5(z.U[a],z.V[b]),v=add5(z.U[b],z.V[a]);
     if(bij5(w))w=0;if(bij5(v))v=0;imgs.push_back({w,v});if(w)cnt[w]++;if(v)cnt[v]++;
    }
    int need=t==6?3:2;size_t m=0;
    for(size_t h=0;h<E.size();h++){
     auto [a,b]=E[h];auto [w,v]=imgs[h];bool keep=(!w||cnt.at(w)>=need)&&(!v||cnt.at(v)>=need);
     if(!keep&&edge(a,b)==edge(i,j))return true;
     if(keep)E[m++]=E[h];
    }
    changed|=m!=E.size();E.resize(m);
   }
  }
  return false;
 }

};
int main(int argc,char**argv){
 for(int i=1;i<11;i++)for(int j=1;j<11;j++)if(i*j%11==1)iv[i]=j;for(int i=0;i<11;i++)ones|=K(1)<<(5*i);hi=ones<<4;
 A a{};iota(a.begin(),a.end(),0);do{idx[key(a)]=ps.size();ps.push_back(a);}while(next_permutation(a.begin()+2,a.end()));
 par.resize(ps.size());iota(par.begin(),par.end(),0);
 for(int i=0;i<(int)ps.size();i++){auto a=ps[i];A b{};
 for(int t=0;t<11;t++)b[t]=a[(t+1)%11];join(i,idx.at(key(norm(b))));
 for(int t=0;t<11;t++)b[t]=a[2*t%11];join(i,idx.at(key(norm(b))));
 for(int t=0;t<11;t++)b[a[t]]=t;join(i,idx.at(key(norm(b))));}
 orb.resize(ps.size());int nr=0,no=0;vector<int>rep;
 for(int i=0;i<(int)ps.size();i++)if(root(i)==i){orb[i]=nr++;rep.push_back(i);no+=dot(ps[0],ps[i])!=0;}
 for(int i=0;i<(int)ps.size();i++)orb[i]=orb[root(i)];
 cout<<"Permutationsrichtungen "<<ps.size()<<", Bahnen "<<nr<<", nichtorthogonal "<<no<<"\n";
 assert(nr==1837&&no==1664);
 // The original log must enumerate exactly the independently reconstructed nonorthogonal orbits.
 set<int> want;for(int k=1;k<nr;k++)if(dot(ps[0],ps[rep[k]]))want.insert(k);
 map<int,set<int>> got;map<int,array<long long,7>> totals;
 ifstream af("anchor-summary.txt");string l;
 regex re("^Anker +([0-9]+): Rang ([56]),.*?Rahmen ([0-9]+) \\(symmetrisch uebersprungen ([0-9]+), 4 nichtorth\\. Paare: ([0-9]+)\\), sofort tot ([0-9]+), Geraden ([0-9]+), Endstufen ([0-9]+), Gruppen voll ([0-9]+), Hyperebenen voll ([0-9]+), Kandidatenraeume ([0-9]+) \\(verschieden ([0-9]+)\\) .*UEBERLEBEND ([0-9]+)$");
 while(getline(af,l)){smatch m;assert(regex_match(l,m,re));int k=stoi(m[1]),r=stoi(m[2]);assert(got[r].insert(k).second);auto&t=totals[r];t[0]+=stoll(m[3]);t[1]+=stoll(m[4]);t[2]+=stoll(m[6]);t[3]+=stoll(m[9]);t[4]+=stoll(m[10]);t[5]+=stoll(m[11]);t[6]+=stoll(m[12]);assert(stoll(m[13])==0);}
 for(int r:{5,6}){assert(got[r]==want);auto t=totals[r];assert(t[3]==0);cout<<"Log Rang "<<r<<": Anker "<<got[r].size()<<", Rahmen "<<t[0]<<", Symmetrie "<<t[1]<<", tot "<<t[2]<<", volle Gruppe "<<t[3]<<", volle Hyperebene "<<t[4]<<", Funde "<<t[5]<<", verschieden "<<t[6]<<", ueberlebend 0\n";}
 map<K,vector<int>> groups;for(int i=0;i<(int)ps.size();i++)groups[sig(ps[i])].push_back(i);
 vector<A> odd;for(int t=1;t<=5;t++){A b{};b[(3+t)%11]=1;b[(3-t+11)%11]=10;int z=b[0];for(int&x:b)x=md(x-z);odd.push_back(b);}odd=basis(odd);
 assert(odd.size()==5&&groups[0].size()==384);
 cout<<"Uodd Rang "<<odd.size()<<", Permutationen "<<groups[0].size()<<", nichtleere Quotientenfasern "<<groups.size()-1<<"\n";
 string line;ifstream f("rooms.txt");map<int,int> counts,pass,fail;map<int,set<K>> unique;
 int n=0,checked=0;bool all=argc>1;int part=argc>2?atoi(argv[2]):0, npart=argc>3?atoi(argv[3]):1;
 while(getline(f,line)){
 istringstream s(line);string tmp,us,vs;int k,np,ne,y;s>>tmp>>k>>tmp>>us>>vs>>tmp>>np>>tmp>>ne>>tmp>>y>>tmp;
 int u=stoi(us.substr(1)),v=stoi(vs);vector<A>b;while(s>>tmp){if(tmp=="Anker")break; b.push_back(unhex(stoull(tmp,nullptr,16)));}
 int r=b.size();auto base=basis(b);assert(r==(int)base.size()&&(r==5||r==6));
 for(auto v:odd)assert(contains(base,v));assert(contains(base,ps[u])&&contains(base,ps[v])&&contains(base,ps[y])&&contains(base,ps[0]));
 K q=0;for(auto a:b){K q1=sig(a);if(q1){assert(q==0||q==q1);q=q1;}}
 vector<int>full=groups.at(0);if(q){auto&g=groups.at(q);full.insert(full.end(),g.begin(),g.end());}
 assert((int)full.size()==np);assert(rep.at(k)==y);counts[r*100+k]++;assert(unique[r*100+k].insert(q).second);
 n++;
 // choose all rank5, all anchor5 and deterministic evenly spaced rank6 anchor3
 bool sample=r==5||k==5||counts[r*100+k]<=3||counts[r*100+k]%100==0;
 if((!sample&&!all)||(n-1)%npart!=part)continue;
 vector<int> C;for(int i:full)if(i==0||i==y||(ok(0,i,k)&&ok(y,i,k)))C.push_back(i);assert((int)C.size()==ne);
 int ix=find(C.begin(),C.end(),0)-C.begin(), iy=find(C.begin(),C.end(),y)-C.begin();
 Proof pr(C,k);bool found=false;int da=k==3?2:1,db=k==3?3:6,tt=k==3?6:4,cc=0;K targetkey=0;
 int qi=0;while(pr.opts[qi]!=make_tuple(da,db,tt))qi++;
 int o=0;
 for(o=0;o<2&&!found;o++){
  auto su=pr.supports(ix,iy,qi,o,10000);if(!su.empty()&&su[0].first<0)continue;
  bool all=true;for(auto [a,b]:su){if(!pr.kill(a,b,1)){all=false;break;}}
  found=all;cc=su.size();
 }
 bool shallow=found;if(!found)found=pr.full(ix,iy);
 cout<<(shallow?"Kurzzeugnis":"G-Fixpunkt")<<" Knoten "<<pr.calls<<", gestrichen "<<pr.dead.size()<<" ";
 if(found)pass[r*100+k]++;else fail[r*100+k]++;
 checked++;
 if(all||sample||!found)cout<<"G "<<r<<" "<<k<<" "<<counts[r*100+k]<<" q="<<hex<<q<<dec<<" P="<<np<<" E="<<ne<<" "<<(found?"faellt":"bleibt")<<" D="<<da<<","<<db<<" t="<<tt<<" Anzahl="<<cc<<" Ziel="<<hex<<targetkey<<dec<<"\n";
 }
 for(auto [k,c]:counts)cout<<"Register "<<k<<" "<<c<<" verschiedene, G faellt "<<pass[k]<<", G bleibt "<<fail[k]<<"\n";
 cout<<"Register gesamt "<<n<<", G geprüft "<<checked<<"\n";
}
