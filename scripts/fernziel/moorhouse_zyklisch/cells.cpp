// Second enumeration, no orbit reduction. A line is a set of grid cells.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;

template<int p, int r> struct Grid {
    using Function = array<int,p>;
    using Cells = bitset<p*p>;
    using Set = bitset<384>;
    vector<Function> maps;
    vector<array<Cells,p>> lines;
    vector<array<Set,p>> disjoint, single;
    array<int,r> pencil;
    vector<bool> straight;
    long long stats[3][4]{};
    int type;

    // Assign the preimages of 1,...,p-1, checking the differences y-x.
    void assign(Function& f, int y, int used) {
        if (y==p) { maps.push_back(f); return; }
        for (int x=1; x<p; ++x) {
            int mask=1<<((p+y-x)%p);
            if (f[x] || (mask & used)) continue;
            f[x]=y;
            assign(f,y+1,used|mask);
            f[x]=0;
        }
    }

    bool affine(const Function& h) {
        for (int i=1;i<p;++i) if ((h[i-1]+h[1])%p!=h[i]) return false;
        return true;
    }

    // Fill the vertical fibers in increasing order of the intercept.
    using Choices = array<Set,p>;
    bool cover(const Choices& choices, int b, Cells filled) {
        if (b==p) return filled.all();
        for (size_t j=choices[b]._Find_first(); j<choices[b].size(); j=choices[b]._Find_next(j)) {
            const Cells& row=lines[j][b];
            if ((row & filled).none() && cover(choices,b+1,filled|row)) return true;
        }
        return false;
    }

    void evaluate(bool bent) {
        auto& counts=stats[bent ? type : 2];
        ++counts[1];
        array<Choices,r> allowed;
        for (int b=1;b<p;++b) for (int a=0;a<r;++a) {
            Set& s=allowed[a][b];
            s=disjoint[pencil[a]][b];
            for (int c=0;c<r;++c) if (a!=c) s &= single[pencil[c]][b];
            if (s.none()) return;
        }
        ++counts[2];
        for (int a=0;a<r;++a)
            if (!cover(allowed[a],1,lines[pencil[a]][0])) return;
        ++counts[3];
    }

    void choose(int depth, const vector<int>& options, bool bent) {
        if (depth==r) { evaluate(bent); return; }
        for (int i=int(options.size())-1; i>=r-depth-1; --i) {
            int a=options[i];
            pencil[depth]=a;
            vector<int> next;
            if (depth+1<r)
                for (int j=0;j<i;++j)
                    if (single[a][0][options[j]]) next.push_back(options[j]);
            choose(depth+1,next,bent || !straight[a]);
        }
    }

    void process(const Function& f, const vector<int>& candidates) {
        type=!affine(f);
        ++stats[type][0];
        int n=candidates.size();
        if (n<r) return;
        assert(n<=384);
        lines.assign(n,{});
        disjoint.assign(n,{});
        single.assign(n,{});
        straight.clear();
        vector<int> ids;
        for (int i=0;i<n;++i) {
            const auto& g=maps[candidates[i]];
            ids.push_back(i);
            straight.push_back(affine(g));
            for (int b=0;b<p;++b) for (int x=0;x<p;++x)
                lines[i][b].set(x*p+(g[x]+b)%p);
        }
        for (int i=0;i<n;++i) for (int j=0;j<n;++j) for (int b=0;b<p;++b) {
            auto m=(lines[i][0]&lines[j][b]).count();
            if (!m) disjoint[i][b].set(j);
            if (m==1) single[i][b].set(j);
        }
        choose(0,ids,type);
    }

    void run() {
        Function f{};
        assign(f,1,1);
        // Equal differences on any pair of inputs forbid a transversal.
        using Word=uint64_t;
        int blocks=(maps.size()+63)/64;
        vector<vector<Word>> index(p*p*p,vector<Word>(blocks));
        auto keys=[](const Function& h) {
            array<int,p*(p-1)/2> a{};
            int j=0;
            for (int x=0;x<p;++x) for (int y=0;y<x;++y)
                a[j++]=(x*p+y)*p+(p+h[x]-h[y])%p;
            return a;
        };
        for (size_t i=0;i<maps.size();++i)
            for (int key:keys(maps[i])) index[key][i/64]|=Word(1)<<(i%64);
        for (const auto& h:maps) {
            vector<Word> forbidden(blocks);
            for (int key:keys(h))
                for (int j=0;j<blocks;++j) forbidden[j]|=index[key][j];
            vector<int> candidates;
            for (int j=0;j<blocks;++j)
                for (Word w=~forbidden[j];w;w&=w-1) {
                    size_t id=64*j+__builtin_ctzll(w);
                    if (id<maps.size()) candidates.push_back(id);
                }
            process(h,candidates);
        }
        for (int t=0;t<3;++t) {
            cout<<"check p="<<p<<" k="<<r+4<<" case="<<t;
            for (auto v:stats[t]) cout<<" "<<v;
            cout<<endl;
        }
    }
};

int main() {
    Grid<7,1>().run();
    Grid<11,3>().run();
    Grid<13,5>().run();
}
