# D2 counting, with at most 3 nonmatching in b=15.
for t in range(12,16):
 X=[x for x in range(t+1) if 2*t+8*x<=34]
 print('b15 matching',t,'high max',max(X),'low alt min',t-max(X))
for b in range(16,20):
 L=[l for l in range(b+1) if (b-l)*(25-b)+l*max(0,17-b)<=49-b]
 print('block',b,'minimum matched low alternates',min(L))
