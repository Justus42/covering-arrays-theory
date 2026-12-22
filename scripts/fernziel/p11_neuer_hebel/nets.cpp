// Nets invariant under a simultaneous permutation with cycles 1,h,h.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;

using Bits = uint64_t;
using Grid = __uint128_t;
int pc(Bits b){return __builtin_popcountll(b);}
int first(Bits b){return __builtin_ctzll(b);}
bool single(Grid b){return b && !(b&(b-1));}

template<int P,int K> struct Search{
    static constexpr int H=(P-1)/2, R=K-2, M=2*H*H;
    using Perm=array<int,P>;
    using Pencil=array<int,R>;
    struct Line{
        Grid images[H];
    };
    struct Block{
        int mask;
        vector<Line> lines;
    };
    struct Pair{Block *a,*b;};
    using Pool=vector<Pair>;
    int step=P==11?3:2, second=P==11?2:3;
    int bit[P][P]{}, full=0, zero[M]{};
    Perm id{},alpha{};
    vector<Perm> equiv;
    vector<Block> blocks;
    vector<int> index;
    vector<Pool> pools;
    long long edges=0,solutions=0,weighted=0,weight=0,nodes=0;
    array<const Line*,2*R> chosen{};
    array<int,2*R> masks{};

    Perm compose(Perm a,Perm b){
        Perm c;
        for(int i=0;i<P;++i)c[i]=a[b[i]];
        return c;
    }
    Perm inv(Perm a){
        Perm b;
        for(int i=0;i<P;++i)b[a[i]]=i;
        return b;
    }
    void setup(){
        iota(id.begin(),id.end(),0);
        for(int x=0;x<P;++x)alpha[x]=x*step%P;
        for(int x=0;x<P;++x)for(int y=0;y<P;++y)if((x||y)&&!bit[x][y]){
            int a=x,b=y, v=full+1;
            for(int j=0;j<H;++j){
                bit[a][b]=v;
                a=alpha[a]; b=alpha[b];
            }
            full|=v;
        }
        assert(pc(full)==2*(P+1));
        for(int a=1;a<P;++a)for(int b=1;b<P;++b){
            Perm f{};
            int x=1,y=second,s=a,t=b;
            for(int j=0;j<H;++j){
                f[x]=s;f[y]=t;
                x=alpha[x];y=alpha[y];s=alpha[s];t=alpha[t];
            }
            auto test=f;
            sort(test.begin(),test.end());
            if(test==id)equiv.push_back(f);
        }
        assert(equiv.size()==M && equiv[0]==id);
        for(int j=0;j<M;++j)
            zero[j]=bit[1][equiv[j][1]]|bit[second][equiv[j][second]];
    }
    void generate(set<Pencil>& all,Pencil& c,int pos,int start,int used){
        if(pos==R){all.insert(c);return;}
        for(int i=start;i<M;++i)if(!(zero[i]&used)){
            c[pos]=i;
            generate(all,c,pos+1,i+1,used|zero[i]);
        }
    }
    // Normalize any one member to the identity after swapping axes
    // and simultaneously conjugating by a normalizer permutation.
    map<Pencil,int> representatives(){
        set<Pencil> all;
        Pencil c{};
        generate(all,c,1,1,zero[0]);
        cout<<"p="<<P<<" k="<<K<<" pencils="<<all.size();
        vector<array<int,M>> action;
        for(int d=1;d<H;++d){
            Perm u{};
            for(int a:{1,second}){
                int x=a,z=a;
                for(int j=0;j<H;++j){
                    u[x]=z;x=alpha[x];
                    for(int l=0;l<d;++l)z=alpha[z];
                }
            }
            for(auto v:equiv){
                auto g=compose(v,u);
                array<int,M> act;
                for(int i=0;i<M;++i){
                    auto f=compose(g,compose(equiv[i],inv(g)));
                    act[i]=find(equiv.begin(),equiv.end(),f)-equiv.begin();
                    assert(act[i]<M);
                }
                action.push_back(act);
            }
        }
        map<Pencil,int> reps;
        while(!all.empty()){
            c=*all.begin();
            int number=0;
            for(int flip:{0,1})for(int pivot:c){
                Pencil a{};
                for(int j=0;j<R;++j){
                    auto f=flip?compose(equiv[pivot],inv(equiv[c[j]])):
                                compose(inv(equiv[pivot]),equiv[c[j]]);
                    a[j]=find(equiv.begin(),equiv.end(),f)-equiv.begin();
                    assert(a[j]<M);
                }
                for(auto& act:action){
                    Pencil b{};
                    for(int j=0;j<R;++j)b[j]=act[a[j]];
                    sort(b.begin(),b.end());
                    number+=all.erase(b);
                }
            }
            assert(number);
            reps[c]=number;
        }
        cout<<" representatives="<<reps.size()<<endl;
        return reps;
    }
    // An orbit of noncentral lines has a unique member through (0,1)
    // or (0,second). Its P cells must have pairwise distinct orbit bits.
    void transversals(){
        index.assign(full+1,-1);
        long long count=0;
        for(int a:{1,second}){
            Perm f=id;
            swap(f[0],f[a]);
            sort(f.begin()+1,f.end());
            do{
                int m=0;
                for(int x=0;x<P;++x)m|=bit[x][f[x]];
                if(pc(m)!=P)continue;
                if(index[m]<0){
                    index[m]=blocks.size();
                    blocks.push_back({m,{}});
                }
                auto& group=blocks[index[m]].lines;
                Line l{};
                for(int x=0;x<P;++x){
                    int y=f[x],z=x;
                    for(int j=0;j<H;++j){
                        l.images[j]|=Grid(1)<<(P*z+y);
                        z=alpha[z]; y=alpha[y];
                    }
                }
                group.push_back(l);++count;
                assert(group.size()<64);
            }while(next_permutation(f.begin()+1,f.end()));
        }
        cout<<"line_orbits="<<count<<" masks="<<blocks.size()<<endl;
    }
    bool cross(const Line& a,const Line& b){
        for(int i=0;i<H;++i)if(!single(a.images[0]&b.images[i]))return false;
        return true;
    }
    Bits compatible(const Line& a,const Block* b){
        Bits ok=0;
        for(size_t j=0;j<b->lines.size();++j)
            if(cross(a,b->lines[j]))ok|=Bits(1)<<j;
        return ok;
    }
    // At depth d the first d classes and both axes have been fixed.
    void rest(int d){
        ++nodes;
        if(d==R){++solutions;weighted+=weight;return;}
        for(auto pair:pools[d]){
            bool ok=true;
            for(int i=0;i<2*d;++i)if(pc(pair.a->mask&masks[i])!=H){ok=false;break;}
            if(!ok)continue;
            Bits u=0,v=0;
            for(auto b:{pair.a,pair.b}){
                Bits w=0;
                for(size_t j=0;j<b->lines.size();++j){
                    int i=0;
                    while(i<2*d && cross(*chosen[i],b->lines[j]))++i;
                    if(i==2*d)w|=Bits(1)<<j;
                }
                if(!w)break;
                if(b==pair.a)u=w;else v=w;
            }
            masks[2*d]=pair.a->mask;masks[2*d+1]=pair.b->mask;
            for(;u && v;u&=u-1)for(Bits w=v;w;w&=w-1){
                chosen[2*d]=&pair.a->lines[first(u)];
                chosen[2*d+1]=&pair.b->lines[first(w)];
                rest(d+1);
            }
        }
    }
    // Match two whole classes via the four bipartite compatibility tests.
    void start(){
        for(auto [a,b]:pools[0])for(auto [c,d]:pools[1]){
            if(pc(a->mask&c->mask)!=H)continue;
            masks[0]=a->mask;masks[1]=b->mask;masks[2]=c->mask;masks[3]=d->mask;
            Bits bc[64],bd[64];
            for(size_t j=0;j<b->lines.size();++j){
                bc[j]=compatible(b->lines[j],c);bd[j]=compatible(b->lines[j],d);
            }
            for(auto& x:a->lines){
                Bits ac=compatible(x,c);
                if(!ac)continue;
                Bits ad=compatible(x,d);
                if(!ad)continue;
                for(size_t j=0;j<b->lines.size();++j){
                    Bits u=ac&bc[j],v=ad&bd[j];
                    if(!u||!v)continue;
                    chosen[0]=&x;chosen[1]=&b->lines[j];
                    for(;u;u&=u-1)for(Bits w=v;w;w&=w-1){
                        ++edges;
                        chosen[2]=&c->lines[first(u)];chosen[3]=&d->lines[first(w)];
                        rest(2);
                    }
                }
            }
        }
    }
    // The mate of a block must cover exactly the orbits left by this
    // block and the central line. Every combination within the pair works.
    void solve(Pencil pencil){
        pools.assign(R,{});
        for(auto& b:blocks)if(b.mask&bit[0][1]){
            int miss=-1;
            bool ok=true;
            for(int i=0;i<R;++i){
                int n=pc(b.mask&zero[pencil[i]]);
                if(n==2 || (n==0&&miss!=-1)){ok=false;break;}
                if(!n)miss=i;
            }
            if(ok&&miss!=-1){
                int j=index[full^zero[pencil[miss]]^b.mask];
                if(j>=0)pools[miss].push_back({&b,&blocks[j]});
            }
        }
        auto size=[](const Pool& p){
            long long s=0;
            for(auto [a,b]:p)s+=a->lines.size()*b->lines.size();
            return s;
        };
        stable_sort(pools.begin(),pools.end(),[&](auto& a,auto& b){return size(a)<size(b);});
        if(!pools[0].empty())start();
    }
    void run(){
        setup();
        auto reps=representatives();
        transversals();
        int n=0;
        for(auto& [c,w]:reps){
            weight=w;
            solve(c);
            ++n;
        }
        cout<<"processed="<<n<<" pairs="<<edges<<" nodes="<<nodes
            <<" solutions="<<solutions<<" weighted="<<weighted<<endl;
    }
};
int main(){
    Search<7,4>().run();
    Search<7,5>().run();
    Search<11,8>().run();
    Search<11,7>().run();
}
