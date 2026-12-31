// Positivkontrolle für Abdeckung, Hall-Tests und (DD*)-Suche aus search.hpp:
// Kegelschnitt (t, t^2, 1) in PG(2,49) liefert 46 echte gekoppelte Zeilen (A,B,Q=BA^-1) mit
// A=B=Q=F49* (Standardkörper). Künstliche Gutmarkierung: Determinante Quadrat. Die Suche
// erhält die Kegelschnittzeilen plus 300 pseudozufällige Störzeilen des vollen Tripels.
#include "search.hpp"
int main(){
 p=7;q=49;sz=q*q;N=3;vector<int>G;for(int i=0;i<sz;i++)if(det(dec(i))){G.push_back(i);invok[i]=true;}
 inittables(G);int one=id(I);
 vector<int> F;for(int f=1;f<q;f++)F.push_back(id(fm(f,false)));sort(F.begin(),F.end());
 auto fe=[&](int f){return fm(f,false);};
 auto d3=[&](array<M,3>a,array<M,3>b,array<M,3>c){auto t=[&](M x,M y,M z,M w){return addm(mul(x,y),scale(mul(z,w),-1));};
  return addm(addm(mul(a[0],t(b[1],c[2],b[2],c[1])),scale(mul(a[1],t(b[0],c[2],b[2],c[0])),-1)),mul(a[2],t(b[0],c[1],b[1],c[0])));};
 vector<array<M,3>> P;for(int f=0;f<q;f++){M t=fe(f);P.push_back({t,mul(t,t),I});}
 int ai=0,bi=1,ii=7,ji=2;auto A0=P[ai],B0=P[bi],C0=P[ii];
 auto coords=[&](array<M,3>v){M z=d3(A0,B0,v);assert(det(z));M zi=inverse(z);return make_pair(mul(d3(v,B0,C0),zi),mul(d3(A0,v,C0),zi));};
 auto [a0,b0]=coords(P[ji]);M a0i=inverse(a0),b0i=inverse(b0);
 vector<pair<int,int>> conic;for(int k=0;k<q;k++){if(k==ai||k==bi||k==ii)continue;auto [x,y]=coords(P[k]);conic.push_back({id(mul(x,a0i)),id(mul(y,b0i))});}
 assert(conic.size()==46);
 bitset<2401> good;for(int x:G){int d=det(dec(x));if(d==1||d==2||d==4)good[x]=1;}
 auto pos=[&](int x){auto it=lower_bound(F.begin(),F.end(),x);assert(it!=F.end()&&*it==x);return int(it-F.begin());};
 // volles Zeilensystem des Tripels (F*,F*,F*) wie in typtest.cpp
 vector<Row> full;map<array<int,2>,int> at;
 for(int x=0;x<48;x++)for(int y=0;y<48;y++){int a=F[x],b=F[y];if((a==one)!=(b==one))continue;int c=Pm[a][b];if(c==one&&a!=one)continue;
  auto it=lower_bound(F.begin(),F.end(),c);if(it==F.end()||*it!=c)continue;at[{x,y}]=full.size();full.push_back({(uint8_t)x,(uint8_t)y,(uint8_t)pos(c),(uint8_t)(good[a]&&good[b]),(uint16_t)a,(uint16_t)b});}
 vector<Row> cr;int gstar=0;set<int> sa,sb,sc;
 for(auto[a,b]:conic){assert(at.count({pos(a),pos(b)}));Row r=full[at[{pos(a),pos(b)}]];cr.push_back(r);gstar+=r.g;sa.insert(a);sb.insert(b);sc.insert(Pm[a][b]);}
 assert(sa.size()==46&&sb.size()==46&&sc.size()==46&&sa.count(one));
 Search T;long long ddok=0,ddall=0;for(int x=0;x<46;x++)for(int y=x+1;y<46;y++)for(int z=y+1;z<46;z++){ddall++;ddok+=T.dd(cr[x],cr[y],cr[z]);}
 cout<<"conic rows 46 full rows "<<full.size()<<" DD* "<<ddok<<"/"<<ddall<<" good rows "<<gstar<<"\n";assert(ddok==ddall);
 GL_=gstar;cout<<"H(full) "<<hallH(full)<<" H(conic) "<<hallH(cr)<<" W(conic,L=g*) "<<hallW(cr);
 int lmin=47;for(int L=47;L>=0;L--){GL_=L;if(hallW(cr))lmin=L;}cout<<" smallest L with W(conic) "<<lmin<<"\n";assert(lmin<=gstar&&hallH(cr));
 // Suche: Kegelschnittzeilen + 300 Störzeilen
 vector<Row> R=cr;unsigned s=12345;set<int> inc;for(auto[a,b]:conic)inc.insert(at[{pos(a),pos(b)}]);
 while(R.size()<46+300){s=s*1103515245u+12345u;int t=(s>>8)%full.size();if(inc.insert(t).second)R.push_back(full[t]);}
 for(int L:{47,gstar,gstar-1}){Search S;S.lim=2000000;S.R=R;GL_=L;bool res=runsearch(S,one);int g=0;set<int>xa,xb,xc;
  if(res){for(int v:S.chosen){g+=S.R[v].g;xa.insert(S.R[v].ai);xb.insert(S.R[v].bi);xc.insert(S.R[v].qi);}
   long long bad=0;for(size_t x=0;x<46;x++)for(size_t y=x+1;y<46;y++)for(size_t z=y+1;z<46;z++)bad+=!T.dd(S.R[S.chosen[x]],S.R[S.chosen[y]],S.R[S.chosen[z]]);
   assert(xa.size()==46&&xb.size()==46&&xc.size()==46&&bad==0&&g<=L);}
  cout<<"search conic+300 L="<<L<<" result "<<(res?"PASS":(S.capped?"CAP":"none"))<<" good "<<g<<" nodes "<<S.local<<"\n";
  if(L>=gstar)assert(res);}
}
