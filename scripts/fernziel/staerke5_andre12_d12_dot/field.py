#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
from math import comb
# independent field arithmetic in F7[i], i^2=3
def add(a,b):return ((a%7+b%7)%7)+7*((a//7+b//7)%7)
def neg(a):return (-a%7)%7+7*((-(a//7))%7)
def mul(a,b):return ((a%7)*(b%7)+3*(a//7)*(b//7))%7+7*(((a%7)*(b//7)+(a//7)*(b%7))%7)
A=[[add(a,b) for b in range(49)] for a in range(49)];M=[[mul(a,b) for b in range(49)] for a in range(49)];N=[neg(a) for a in range(49)]
def sub(a,b):return A[a][N[b]]
I=[0]+[next(b for b in range(49)if M[a][b]==1) for a in range(1,49)]
def power(a,n):
 x=1
 for _ in range(n):x=M[a][x]
 return x
norm=[power(a,8) for a in range(49)]
fam={c:tuple(a for a in range(49)if norm[a]==c)for c in (1,2)}
B=sorted(fam[1]+fam[2])
def hit(m,c,j,d):
 u=M[sub(d,c)][I[sub(m,j)]]
 return u,A[M[m][u]][c]
def val(m,P):return sub(P[1],M[m][P[0]])
def typ(P,Q):
 u=sub(P[0],Q[0]);y=sub(P[1],Q[1]);assert u or y
 if u==0:return 0
 n=norm[M[y][I[u]]]
 return n if n in (1,2)else 0
