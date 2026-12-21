// Count cliques with a marked nonlinear member, modulo affine input changes.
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
    long long marked[P+2][P+2]{};

    bool linear(const Map& f) {
        for (int x=2; x<P; ++x)
            if (f[x] != x*f[1]%P) return false;
        return true;
    }

    void generate(Map& f, int x, int values, int differences) {
        if (x==P) {
            maps.push_back(f);
            if (!linear(f)) pending.insert(f);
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

    void visit(const vector<Map>& pool, int k, int nonlinear, int weight) {
        assert(k<=P+1 && nonlinear<=k);
        marked[k][nonlinear]+=weight;
        for (size_t i=0; i<pool.size(); ++i) {
            vector<Map> next;
            for (size_t j=0; j<i; ++j)
                if (edge(pool[i],pool[j])) next.push_back(pool[j]);
            visit(next, k+1, nonlinear+!linear(pool[i]), weight);
        }
    }

    void run() {
        Map f{};
        generate(f,1,1,1);
        int reps=0;
        while (!pending.empty()) {
            f=*pending.begin();
            ++reps;
            int weight=0;
            for (int u=1; u<P; ++u) for (int b=0; b<P; ++b) {
                Map g{};
                for (int x=0; x<P; ++x)
                    g[(u*x)%P]=(u*(P+f[(x+b)%P]-f[b]))%P;
                weight+=pending.erase(g);
            }
            assert(weight>0);
            vector<Map> pool;
            for (const auto& g: maps) if (edge(f,g)) pool.push_back(g);
            visit(pool,4,1,weight);
        }
        cout<<"p="<<P<<" candidates="<<maps.size()<<" nonlinear_orbits="<<reps<<'\n';
        for (int k=4; k<=P+1; ++k) {
            long long total=0;
            for (int h=1; h<=k-3; ++h) {
                assert(marked[k][h]%h==0);
                total+=marked[k][h]/h;
            }
            cout<<"k="<<k<<" nonlinear="<<total<<'\n';
        }
    }
};

int main() {
    Search<5>().run();
    Search<7>().run();
    Search<11>().run();
    Search<13>().run();
}
