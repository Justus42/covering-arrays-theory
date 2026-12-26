// Find one colour class. Each unassigned edge has a ten-bit domain.
// A high bit marks assigned and padding lanes. Constraints only clear low bits.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
#if defined(__AVX512BITALG__) && defined(__AVX512BW__)
#include <immintrin.h>
#endif
using namespace std;

using Domains = array<uint16_t,64>;
using Row = array<int,2048>;
Domains keep[45][10];
int choice[45], mode;
long long nodes;

inline int select_edge(const Domains &m) {
#if defined(__AVX512BITALG__) && defined(__AVX512BW__)
    // SIMD version of the scalar minimum below.
    auto weight = [](const uint16_t *p) {
        auto x = _mm512_loadu_si512(p);
        return _mm512_add_epi16(_mm512_popcnt_epi16(x),_mm512_srli_epi16(x,11));
    };
    auto a=weight(m.data()), b=weight(m.data()+32);
    for (int j=0; j<=10; ++j) {
        auto v=_mm512_set1_epi16(j);
        unsigned lo=_mm512_cmpeq_epi16_mask(a,v), hi=_mm512_cmpeq_epi16_mask(b,v);
        if (lo || hi) return lo ? countr_zero(lo) : 32+countr_zero(hi);
    }
    throw logic_error("no edge");
#else
    int best=11, index=-1;
    for (int j=0; j<45; ++j) if (m[j]<1024 && popcount(m[j])<best) {
        index=j;
        best=popcount(m[j]);
        if (!best) break;
    }
    return index;
#endif
}

bool solve(int h, Domains m) {
    ++nodes;
    if (h==45) return true;
    int k=select_edge(m);
    unsigned allowed=m[k];
    m[k]=65535;
    for (; allowed; allowed&=allowed-1) {
        int s=countr_zero(allowed);
        Domains child;
        for (int j=0; j<64; ++j) child[j]=m[j]&keep[k][s][j];
        if (solve(h+1,child)) {
            choice[k]=s;
            return true;
        }
    }
    return false;
}

int mul(int a, int b) {
    return (10+a+((mode && a%2) ? -b : b))%10;
}
int shift(int d) {
    return (mode==2 && d%2) ? 7*d%10 : d;
}

vector<int> triples;
string link(const Row &d, int u) {
    vector<int> edges;
    for (int x : triples) if (x>>u&1) edges.push_back(x);
    Domains m;
    m.fill(65535);
    for (int i=0; i<45; ++i) {
        m[i]=1023;
        for (int s=0; s<10; ++s) {
            auto &mask=keep[i][s];
            mask.fill(65535);
            int t=mul(s,shift(d[edges[i]]));
            for (int j=0; j<45; ++j) if (edges[i]&edges[j]&~(1<<u)) {
                int v=shift(d[edges[j]]);
                int other=mul(t,mode && v%2 ? v : (10-v)%10);
                mask[j]=~((1<<s)|(1<<other));
            }
        }
    }
    m[0]=1; // simultaneous left translation
    if (!solve(0,m)) return {};
    string result;
    for (int s : choice) result+=char('0'+s);
    return result;
}

// Canonical key for the restriction to triples containing 10.
string key(const Row &d) {
    string best(45,':');
    for (int a : {1,3,7,9}) for (int b=0;b<5;++b) for (int f=0;f<2;++f) {
        int base=0;
        string s;
        for (int x : triples) if (x&1024) {
            int y=1024;
            for (unsigned z=x&1023; z; z&=z-1) {
                int i=countr_zero(z);
                y |= 1<<(2*((i/2*a+b*(i%2))%5)+((i%2)^f));
            }
            int v=d[y]*a*a*a%10;
            if (x==1027) base=v;
            s+=char('0'+(10+v-base)%10);
        }
        best=min(best,s);
    }
    return best;
}

int main(int argc, char **argv) {
    if (argc!=2) return 1;
    mode=stoi(argv[1]);
    for (unsigned x=0;x<2048;++x) if (popcount(x)==3) triples.push_back(x);
    map<string,bool> cache;
    string s;
    int n=0, fixed=0, first=0, both=0;
    while (cin>>s) {
        if (s.size()!=165) return 2;
        Row d{};
        int j=0;
        for (int x : triples) d[x]=s.at(j++)-'0';
        ++n;
        auto k=key(d);
        if (!cache.count(k)) cache[k]=!link(d,10).empty();
        if (!cache.at(k)) continue;
        ++fixed;
        string a=link(d,0);
        if (a.empty()) continue;
        ++first;
        string b=link(d,1);
        if (b.empty()) continue;
        ++both;
        string c=link(d,10);
        if (c.empty()) throw logic_error("cache");
        cout<<s<<" "<<a<<" "<<b<<" "<<c<<endl;
    }
    cout<<"mode "<<mode<<" rows "<<n<<" keys "<<cache.size()<<" pass 10/0/1 "
        <<fixed<<" "<<first<<" "<<both<<" nodes "<<nodes<<endl;
}
