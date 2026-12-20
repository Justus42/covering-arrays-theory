#!/usr/bin/env python3
"""Erzeugt audit-nine.c aus Dots ca-dedup-nine.c (patch auf enum686.c, Blob 0ef6f6b5...).
Audit der Beschneidung blind_proves: Die Schranke wird an jedem Knoten berechnet, aber NICHT
zum Schneiden benutzt. An jedem lochfreien Blatt wird der echte Zielwert
  v = 10(I-5A) + 9S - 135k   (S = L - 168k)
aus der Punktliste berechnet (eigene Zaehlung, nicht Dots blindScore) und mit dem groessten
Schrankenwert aller Vorfahren verglichen.  unsound > 0 hiesse: die Schranke ist keine untere
Schranke.  wouldprune zaehlt Blaetter unter einem Knoten, den blind_proves geschnitten haette."""
import sys
src = open(sys.argv[1]).read()
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old, src.count(old))
    src = src.replace(old, new)

# 1) blind_proves -> blind_lb (Wert base - 135k), blind_proves bleibt fuer den Originalpfad
rep("static int blind_proves(const St *s,int j) {\n if(q!=6 || getenv(\"NOBLIND\"))return 0;",
    "static long blind_lb(const St *s,int j) {")
rep(" return base>=135L*k;\n}", " return base-135L*k;\n}\n"
    "static int blind_proves(const St *s,int j){(void)s;(void)j;return 0;}\n")
# 2) Knotenwerte mitfuehren
rep("        if (lb2(&s2, rem_after[i]) > M2 || blind_proves(&s2,rem_after[i])) { nprune_v++; continue; }\n        pick[i] = *p; dfs(i + 1, wsum + p->w, &s2);",
    "        if (lb2(&s2, rem_after[i]) > M2 || blind_proves(&s2,rem_after[i])) { nprune_v++; continue; }\n"
    "        { long b = blind_lb(&s2, rem_after[i]); curLB[i] = b > curLB[i-1] ? b : curLB[i-1]; }\n"
    "        pick[i] = *p; dfs(i + 1, wsum + p->w, &s2);")
rep("        if (lb2(&s, rem_after[0]) > M2 || blind_proves(&s,rem_after[0])) { nprune_v++; continue; }\n        pick[0] = *p1;",
    "        if (lb2(&s, rem_after[0]) > M2 || blind_proves(&s,rem_after[0])) { nprune_v++; continue; }\n"
    "        curLB[0] = blind_lb(&s, rem_after[0]);\n        pick[0] = *p1;")
# 3) eigene Zielwertberechnung am Blatt (direkt nach der Lochpruefung, vor dem W-Filter)
own = r'''
static long curLB[9]; static long long unsound, wouldprune, audited, wouldprune_under; static long minslack=1L<<60;
static long own_target(void) {
  /* unabhaengig von blindScore: punktweise ueber w und die drei Ebenen durch w */
  unsigned char P[6][6][6]; memset(P,0,sizeof P);
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)P[x][y][z]=(pick[x].row[y]>>z)&1;
  int lx[6][6]={{0}},ly[6][6]={{0}},lz[6][6]={{0}};
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++)if(P[x][y][z]){lx[y][z]++;ly[x][z]++;lz[x][y]++;}
  int gd[3][6];
  for(int d=0;d<3;d++)for(int v=0;v<q;v++){int ua=0,ub=0,n=0;
    for(int s=0;s<q;s++)for(int t=0;t<q;t++){int on=d==0?P[v][s][t]:d==1?P[s][v][t]:P[s][t][v]; if(on){n++;ua|=1<<s;ub|=1<<t;}}
    gd[d][v]= n>=2 && n<=q-1 && __builtin_popcount(ua)==n && __builtin_popcount(ub)==n;}
  long Z=0,r=0,T=0,A=0,I=0;
  for(int d=0;d<3;d++)for(int v=0;v<q;v++){int ua=0,ub=0,n=0;
    for(int s=0;s<q;s++)for(int t=0;t<q;t++){int on=d==0?P[v][s][t]:d==1?P[s][v][t]:P[s][t][v]; if(on){n++;ua|=1<<s;ub|=1<<t;}}
    Z+=(q+1)*n-q-__builtin_popcount(ua)*__builtin_popcount(ub);}
  for(int s=0;s<q;s++)for(int t=0;t<q;t++){if(lx[s][t]>1)r+=lx[s][t]-1; if(ly[s][t]>1)r+=ly[s][t]-1; if(lz[s][t]>1)r+=lz[s][t]-1;}
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++){ if(P[x][y][z])continue;
    int ox=lx[y][z]>0,oy=ly[x][z]>0,oz=lz[x][y]>0,D=ox+oy+oz,any=0; if(D==3)T++;
    if(gd[0][x]&&!oy&&!oz){any=1;if(ox)A++;}
    if(gd[1][y]&&!ox&&!oz){any=1;if(oy)A++;}
    if(gd[2][z]&&!ox&&!oy){any=1;if(oz)A++;}
    if(any&&D==0)I++; }
  long S=28*Z+63*T-48*r-168L*k;
  return 10*(I-5*A)+9*S-135L*k;
}
'''
rep("static void leaf(void) {", own + "static void leaf(void) {")
rep("    nfull++;\n",
    "    nfull++;\n    { long v = own_target(); audited++; if (v < curLB[q-1]) unsound++;\n"
    "      if (curLB[q-1] >= 0) { wouldprune++; } if (v - curLB[q-1] < minslack) minslack = v - curLB[q-1]; }\n")
# wouldprune_under: Blaetter unter der L-Schwelle, die geschnitten worden waeren
rep("    if (L2 <= M2) { blindScore(L2/2-H*q*k, full);",
    "    if (L2 <= M2 && curLB[q-1] >= 0) wouldprune_under++;\n    if (L2 <= M2) { blindScore(L2/2-H*q*k, full);")
rep("blindMin=1L<<60;blindBad=blindEq=0;parts(0, mm, mm);",
    "blindMin=1L<<60;blindBad=blindEq=0;unsound=wouldprune=audited=wouldprune_under=0;minslack=1L<<60;parts(0, mm, mm);\n"
    " printf(\"AUDIT k=%d audited=%lld unsound=%lld wouldprune=%lld wouldprune_under=%lld min(v-LB)=%ld\\n\",k,audited,unsound,wouldprune,wouldprune_under,minslack);")
if len(sys.argv) > 3 and sys.argv[3] == "--kaputt":
    # Negativkontrolle: den Abzug -50A (ueber A <= V1) vergessen, d. h. 126 statt 76 je V1-Punkt.
    # Diese Schranke ist zu stark; der Audit muss das als unsound > 0 melden.
    rep("int inside=76*s->l0[c]+189*s->l2[c], outside=76*s->l1[c]+10*s->blind0[c];",
        "int inside=126*s->l0[c]+189*s->l2[c], outside=126*s->l1[c]+10*s->blind0[c];")
open(sys.argv[2], 'w').write(src)
