// C++20. Triples and pairs are eleven-bit masks, colours are in Z/10.
#include <algorithm>
#include <bit>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int rotate2(int x) {
    return ((x << 2) & 1023) | ((x >> 8) & 3) | (x & 1024);
}

vector<int> triples, reps;
int d[2048], used[2048], degree[11][10];
long long rows, canonical;

bool minimal() {
    // Precompose by the coordinate change, undo the multiplier and
    // translate the value at {0,1,2} back to zero.
    for (int a : {1,3,7,9}) for (int b=0; b<5; ++b) for (int f=0; f<2; ++f) {
        int base = 0;
        for (int x : triples) {
            int y = x & 1024;
            for (unsigned z=x&1023; z; z&=z-1) {
                int i = countr_zero(z);
                int j = (a*(i/2) + b*(i%2)) % 5;
                y |= 1 << (2*j + ((i%2)^f));
            }
            int value = d[y]*a*a*a % 10;
            if (x==7) base = value;
            value = (10 + value - base) % 10;
            if (value < d[x]) return false;
            if (value > d[x]) break;
        }
    }
    return true;
}

void toggle(int x, int c, int delta) {
    for (unsigned z=x; z; z&=z-1) {
        int i = countr_zero(z);
        used[x^(1<<i)] ^= 1<<c;
        degree[i][c] += delta;
    }
}

void search(int h) {
    if (h==33) {
        for (auto &row : degree) for (int n : row) if (n<4) return;
        ++rows;
        if (minimal()) {
            ++canonical;
            for (int x : triples) cout << d[x];
            cout << '\n';
        }
        return;
    }
    int best=11, index=-1, mask=0;
    for (int j=h; j<33; ++j) {
        int x=reps[j], allowed=1023;
        for (int z=x; z; z&=z-1) allowed &= ~used[x^(z&-z)];
        int n=popcount(unsigned(allowed));
        if (!n) return;
        if (n<best) {
            best=n;
            index=j;
            mask=allowed;
        }
    }
    swap(reps[h],reps[index]);
    if (h==0) mask &= 1;
    for (; mask; mask&=mask-1) {
        int c=countr_zero(unsigned(mask)), x=reps[h], j=0;
        for (; j<5; ++j, x=rotate2(x)) {
            int v=(c+2*j)%10;
            int conflict=0;
            for (int z=x; z; z&=z-1) conflict |= used[x^(z&-z)];
            if (conflict & (1<<v)) break;
            toggle(x,v,1);
            d[x]=v;
        }
        if (j==5) search(h+1);
        x=reps[h];
        for (int k=0; k<j; ++k, x=rotate2(x)) toggle(x,d[x],-1);
    }
    swap(reps[h],reps[index]);
}

int main() {
    for (unsigned x=0; x<2048; ++x) if (popcount(x)==3) {
        triples.push_back(x);
        unsigned y=rotate2(x);
        while (y>x) y=rotate2(y);
        if (x==y) reps.push_back(x);
    }
    if (reps.size()!=33 || reps.front()!=7) return 1;
    search(0);
    cerr << "partitions " << rows << " representatives " << canonical << '\n';
}
