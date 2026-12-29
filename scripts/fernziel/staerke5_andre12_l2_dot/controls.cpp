#define NO_SEARCH_MAIN
#include "search.cpp"
#include <random>
int main(){init2();auto hs=hidden();auto H=hs[0].first;vector<int> bdir;for(int m:B)if(find(H.begin(),H.end(),m)==H.end())bdir.push_back(m);vector<int>R=bdir;R.insert(R.end(),J.begin(),J.end());
 // Regular positive control, same hidden slopes and same 34 inherited slopes.
 // All 48 affine lines are ordinary and lie on the hyperbolic dual conic.
 int oldkind[50];copy(kind,kind+50,oldkind);int oldsl[50][49];memcpy(oldsl,slope,sizeof slope);int oldval[2401][50];memcpy(oldval,pointval,sizeof pointval);int oldinv[50][50][49];memcpy(oldinv,slopeinv,sizeof slopeinv);
 for(int m=0;m<49;m++)for(int x=0;x<49;x++)slope[m][x]=M[m][x];
 for(int z=0;z<2401;z++)for(int m=0;m<49;m++)pointval[z][m]=sub(z%49,slope[m][z/49]);
 for(int m=0;m<49;m++)for(int j=0;j<49;j++)if(m!=j)for(int x=0;x<49;x++)slopeinv[m][j][sub(slope[m][x],slope[j][x])]=x;
 auto ofs=[&](int m){return m==49?0:I[sub(m,H[0])];};
 State all;for(int m:bdir)assert(addline(all,m,ofs(m),R));for(int m:J)assert(addline(all,m,ofs(m),R));assert(rawcheck(all));
 for(int b:{7,10,12,13,14}){State s;for(int m=0;m<b;m++)assert(addline(s,bdir[m],ofs(bdir[m]),R));for(int m:J){assert(addline(s,m,ofs(m),R));assert(gauss(s,b,true)==0);}cout<<"POS regular b="<<b<<" d="<<16-b<<" ordinary="<<34<<" code=0"<<endl;}
 memcpy(slope,oldsl,sizeof slope);memcpy(pointval,oldval,sizeof pointval);memcpy(slopeinv,oldinv,sizeof slopeinv);copy(oldkind,oldkind+50,kind);
 mt19937 gen(822026); bool lin=false,split=false;for(int tr=0;tr<20000&&(!lin||!split);tr++){State s;for(int h:H)s.dom[h]=0;bool ok=true;for(int m:bdir){U dm=s.dom[m];if(!dm){ok=false;break;}int g=gen()%pc(dm);while(g--)dm&=dm-1;assert(addline(s,m,low(dm),R));}if(!ok)continue;assert(rawcheck(s));
 vector<int>jlist=J;shuffle(jlist.begin(),jlist.end(),gen);for(int m:jlist){U dm=s.dom[m];if(!dm)continue;int g=gen()%pc(dm);while(g--)dm&=dm-1;assert(addline(s,m,low(dm),R));int code0=gauss(s,14,false),code=gauss(s,14,true);if(code0==1&&!lin){assert(rawcheck(s));dump(s,14,"NEG_LINEAR");lin=true;}if(code==2&&!split){assert(rawcheck(s));dump(s,14,"NEG_SPLIT");split=true;}if(lin&&split)break;}}
 assert(lin&&split);return 0;}
