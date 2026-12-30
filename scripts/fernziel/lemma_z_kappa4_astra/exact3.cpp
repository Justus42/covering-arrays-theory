// q=3: three disjoint partial Latin squares. Bit i encodes a ternary triple.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;

struct Slice { int words, pairs, balls, size; };
vector<Slice> slices;
int one[27], two[27], near_ball[27];

void enumerate(int i, int words, int singles, int pairs, int balls) {
    if (i == 27) {
        if (singles == 511)
            slices.push_back({words, pairs, balls, __builtin_popcount(unsigned(words))});
        return;
    }
    enumerate(i+1, words, singles, pairs, balls);
    if (!(two[i] & pairs))
        enumerate(i+1, words | (1<<i), singles | one[i], pairs | two[i], balls | near_ball[i]);
}

// Close under adjacent transpositions of symbols and coordinates.
void mark(int w, set<int>& seen) {
    if (!seen.insert(w).second) return;
    for (int k=0; k<8; ++k) {
        int v = 0;
        for (int i=0; i<27; ++i) if ((w>>i)&1) {
            int a[] = {i/9, i/3%3, i%3};
            if (k<6) {
                int& x = a[k/2];
                if (x==k%2) ++x;
                else if (x==k%2+1) --x;
            } else swap(a[k-6],a[k-5]);
            v |= 1<<(9*a[0]+3*a[1]+a[2]);
        }
        mark(v,seen);
    }
}

int main() {
    for (int i=0; i<27; ++i) {
        int a=i/9,b=i/3%3,c=i%3;
        one[i]=(1<<a)|(1<<(3+b))|(1<<(6+c));
        two[i]=(1<<(3*a+b))|(1<<(9+3*a+c))|(1<<(18+3*b+c));
        for (int j=0; j<27; ++j)
            if ((a==j/9)+(b==j/3%3)+(c==j%3)>=2) near_ball[i] |= 1<<j;
    }
    enumerate(0,0,0,0,0);
    assert(slices.size()==7158);
    set<int> seen;
    long long tested=0, valid=0;
    int reps=0, best=0, excess=1, witness[3]={};
    for (auto x:slices) {
        if (seen.count(x.words)) continue;
        mark(x.words,seen);
        ++reps;
        vector<Slice> rest;
        for (auto y:slices) if (y.size>=x.size && !(x.words&y.words)) rest.push_back(y);
        for (size_t j=0; j<rest.size(); ++j) {
            auto y=rest[j];
            for (size_t k=j+1; k<rest.size(); ++k) {
                auto z=rest[k];
                ++tested;
                if ((y.words&z.words) || (x.pairs|y.pairs|z.pairs)!=(1<<27)-1) continue;
                ++valid;
                int n=x.size+y.size+z.size, w=x.words|y.words|z.words;
                int d=9*n;
                for (auto s:{x,y,z}) d-=__builtin_popcount(unsigned(s.balls|w));
                if (n==9) assert(!d);
                if (d*excess>best*(n-9)) {
                    best=d; excess=n-9;
                    witness[0]=x.words; witness[1]=y.words; witness[2]=z.words;
                }
            }
        }
    }
    assert(seen.size()==slices.size());
    cout<<"slices="<<slices.size()<<" first="<<reps<<" tested="<<tested<<" valid="<<valid<<"\n";
    cout<<3<<" "<<excess<<" "<<best;
    for (int l=0; l<3; ++l)
        for (int i=0; i<27; ++i) if ((witness[l]>>i)&1) cout<<" "<<27*l+i;
    cout<<"\n";
}
