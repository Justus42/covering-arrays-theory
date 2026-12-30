// Fixed-length annealing. Insertion evicts all distance-one conflicts.
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <random>
#include <vector>
using namespace std;

struct Search {
    int q, m, D=0, n=0, holes;
    mt19937 rng;
    vector<int> ball[625];
    array<int,6> face[625];
    int h[625]={}, count[150]={};
    bool used[625]={};
    int best=0, excess=1;
    vector<int> witness;
    explicit Search(int q): q(q),m(q*q*q*q),holes(6*q*q),rng(448+q) {
        for (int i=0;i<m;++i) {
            ball[i].push_back(i);
            int k=0;
            for (int a=1;a<m;a*=q) {
                for (int b=1;b<a;b*=q) {
                    face[i][k]=k*q*q+i/a%q*q+i/b%q;
                    ++k;
                }
                for (int j=0;j<q;++j) if (j!=i/a%q)
                    ball[i].push_back(i+(j-i/a%q)*a);
            }
        }
    }
    void toggle(int i) {
        int s=used[i]?-1:1;
        used[i]=!used[i];
        n+=s;
        for (int j:face[i]) {
            holes-=count[j]==0;
            count[j]+=s;
            holes+=count[j]==0;
        }
        for (int j:ball[i]) {
            if (s>0) D+=h[j]++>0;
            else D-=--h[j]>0;
        }
    }
    void run() {
        for (int i=0;i<m;++i)
            if ((i/q/q/q+i/q/q%q+i/q%q+i%q)%q==0) toggle(i);
        assert(!holes && D==3*q*(n-q*q));
        for (int epoch=0;epoch<100;++epoch) {
            double cost=q*(3.05+0.15*(epoch%5)), penalty=q*(1.1+0.35*(epoch/5%5));
            for (int t=0;t<200000;++t) {
                int i=rng()%m, oldD=D, oldn=n, oldholes=holes;
                int out[4], r=0;
                if (!used[i] && h[i]) {
                    for (int j:ball[i]) if (used[j]) out[r++]=j;
                    for (int j=0;j<r;++j) toggle(out[j]);
                }
                toggle(i);
                double gain=D-oldD-cost*(n-oldn)-penalty*(holes-oldholes);
                double temp=q*(0.012+0.58*(1-t/200000.0));
                if (!holes && n>q*q && D*excess>best*(n-q*q)) {
                    best=D; excess=n-q*q;
                    witness.clear();
                    for (int j=0;j<m;++j) if (used[j]) witness.push_back(j);
                }
                if (gain<0 && rng()/4294967296.0>=exp(gain/temp)) {
                    toggle(i);
                    for (int j=0;j<r;++j) toggle(out[j]);
                }
            }
        }
        cout<<q<<" "<<excess<<" "<<best;
        for (int i:witness) cout<<" "<<i;
        cout<<endl;
    }
};
int main() { for (int q:{4,5}) Search(q).run(); }
