#include <bitset>
// Normalized maps and scaling orbits as in ../mds_prim_unbedingt/orbit.cpp.
// Additional parallel classes need not respect the symmetry of the first four.
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;

template<int P> struct Search {
    using Map = array<int, P>;
    vector<Map> maps;
    set<Map> pending;
    long long count[3][4]{};
    static constexpr int target = P==7 ? 1 : P-8;

    bool linear(const Map& f) {
        for (int x=2; x<P; ++x)
            if (f[x] != x*f[1]%P) return false;
        return true;
    }

    void generate(Map& f, int x, int values, int differences) {
        if (x==P) {
            maps.push_back(f);
            pending.insert(f);
            return;
        }
        for (int y=1; y<P; ++y) {
            int v=1<<y, d=1<<((P+y-x)%P);
            if ((values & v) || (differences & d)) continue;
            f[x]=y;
            generate(f, x+1, values|v, differences|d);
        }
    }

    bool edge(const Map& f, const Map& g) {
        int seen=1;
        for (int x=1; x<P; ++x) {
            int bit=1<<((P+f[x]-g[x])%P);
            if (seen & bit) return false;
            seen |= bit;
        }
        return true;
    }

    using Bits=bitset<400>;
    vector<Bits> meet;
    vector<vector<Bits>> once,none;
    vector<int> chosen;
    int base_type=0;
    int mult=0;

    // Choose one parallel through each (0,b), keeping the graphs disjoint.
    bool pack(const array<Bits,P>& allowed, int used){
        if(used==(1<<P)-1) return true;
        int b=0;
        for(int y=1;y<P;++y) if(!(used>>y&1) && (!b || allowed[y].count()<allowed[b].count())) b=y;
        for(int i=allowed[b]._Find_first();i<400;i=allowed[b]._Find_next(i)){
            auto rest=allowed;
            bool ok=true;
            for(int y=1;y<P;++y) if(!(used>>y&1) && y!=b){
                rest[y]&=none[(P+y-b)%P][i];
                if(rest[y].none()){ok=false;break;}
            }
            if(ok && pack(rest,used|(1<<b)))return true;
        }
        return false;
    }
    // Test the classes separately, without constraints between new parallels.
    bool extend(){
        for(int i:chosen){
            array<Bits,P> rows;
            for(int b=1;b<P;++b){
                rows[b]=none[b][i];
                for(int j:chosen)if(i!=j)rows[b]&=once[b][j];
            }
            if(!pack(rows,1))return false;
        }
        return true;
    }
    bool possible(int b){
        for(int i:chosen){
            Bits options=none[b][i];
            for(int j:chosen) if(i!=j) options&=once[b][j];
            if(options.none())return false;
        }
        return true;
    }
    void clique(Bits pool, bool nonlinear) {
        if(chosen.size()==target){
            auto& stats=count[nonlinear ? base_type : 2];
            stats[1]+=mult;
            for(int y=1;y<P;++y) if(!possible(y))return;
            stats[2]+=mult;
            if(extend())stats[3]+=mult;
            return;
        }
        while(chosen.size()+pool.count()>=target){
            int i=pool._Find_first();
            pool.reset(i);
            chosen.push_back(i);
            clique(pool & meet[i],nonlinear || !linear(base[i]));
            chosen.pop_back();
        }
    }
    vector<Map> base;
    void visit(const vector<Map>& pool, bool twisted, int weight) {
        base_type=twisted;
        mult=weight;
        count[twisted][0]+=mult;
        base=pool;
        int n=pool.size();
        assert(n<400);
        meet.assign(n,Bits{});
        once.assign(P,vector<Bits>(n));
        none=once;
        Bits all;
        for(int i=0;i<n;++i){
            all.set(i);
            for(int j=0;j<n;++j){
                int freq[P]{};
                for(int x=0;x<P;++x) ++freq[(P+pool[i][x]-pool[j][x])%P];
                if(freq[0]==1)meet[i].set(j);
                for(int b=1;b<P;++b){
                    if(freq[b]==1)once[b][i].set(j);
                    if(freq[b]==0)none[b][i].set(j);
                }
            }
        }
        clique(all,twisted);
    }

    void run() {
        Map f{};
        generate(f,1,1,1);
        int reps=0;
        while (!pending.empty()) {
            f=*pending.begin();
            ++reps;
            int weight=0;
            for (int u=1; u<P; ++u) {
                // Input translations would move the pencil.
                Map g{};
                for (int x=0; x<P; ++x)
                    g[(u*x)%P]=(u*f[x])%P;
                weight+=pending.erase(g);
            }
            assert(weight>0);
            vector<Map> pool;
            for (const auto& g: maps) if (edge(f,g)) pool.push_back(g);
            visit(pool,!linear(f),weight);
        }
        cout<<"orbits p="<<P<<" reps="<<reps<<endl;
        for(int t=0;t<3;++t){
            cout<<"check p="<<P<<" k="<<target+4<<" case="<<t;
            for(auto v:count[t]) cout<<" "<<v;
            cout<<endl;
        }
    }
};

int main(){
    Search<7>().run();
    Search<11>().run();
    Search<13>().run();
}
