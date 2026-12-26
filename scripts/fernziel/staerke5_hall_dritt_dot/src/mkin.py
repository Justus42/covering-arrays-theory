import sys
p=int(sys.argv[1]);mode=int(sys.argv[2]);case=sys.argv[3]
M=[(a,b)for a in range(p)for b in range(1,p)]
if case=='K25':
 assert p==5
 # probes.py uses positions in normalized pair 0,1 list, i.e. original indices plus 2.
 indices=[5,11,2,9,4,10,17,6,1,8,15]
 M=[M[j+2]for j in indices]
elif case=='K25minus':
 assert p==5
 indices=[11,2,9,4,10,17,6,1,8,15];M=[M[j+2]for j in indices]
elif case=='hh':M=M[2:]
elif case=='dh':M=M[1:]
elif case=='dd':pass
elif case=='pilot12':M=M[:12]
elif case=='short3':M=M[:3]
elif case=='short4':M=M[:4]
elif case=='short5':M=M[:5]
else:raise ValueError(case)
print(p,mode,len(M));print('\n'.join(f'{a} {b}'for a,b in M))
