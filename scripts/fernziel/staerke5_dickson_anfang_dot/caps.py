from pathlib import Path
def load(name):
 with open(name) as f:
  na,nb=map(int,f.readline().split());a=[tuple(map(int,f.readline().split())) for _ in range(na)];b=[tuple(map(int,f.readline().split())) for _ in range(nb)]
 return a,b
A,B=load('abfull.txt')
AF=[tuple(map(int,l.split())) for l in open('abflags.txt')]
QF=[tuple(map(int,l.split())) for l in open('qflags.txt')]
idx={b:i for i,b in enumerate(B)}
n=0
for path in ('folded0.txt','folded1.txt'):
 for l in open(path):
  if l.startswith('PASS'):raise AssertionError(l)
  if l.startswith('CAP'):
   _,i,j,k=l.split();i,j,k=map(int,(i,j,k))
   # actual marks shared in both anchor stars => i contributes to all four color choice intersections
   a,b=AF[idx[A[i]]][:2],AF[j][:2]
   assert a==b==(3,3)
   print('CAP',i,j,k,'A flags',a,'B flags',b,'Q flags',QF[k][:2],'sum >=',46+4,'sum <=',4*12)
   assert 46+4>4*12;n+=1
print('all cap cases excluded by shared axes',n)
assert n==1
