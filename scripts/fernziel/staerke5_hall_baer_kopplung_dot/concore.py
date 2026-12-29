from envcore import *
def evcon(pts,D):
 xy=np.array(pts);px=[np.ones(len(pts),dtype=int)];py=[px[0]]
 for i in range(D):px.append(mul[px[-1],xy[:,0]]);py.append(mul[py[-1],xy[:,1]])
 base=mul[add[mul[px[p],py[1]],neg[mul[px[1],py[p]]]],add[mul[px[p],py[1]],neg[mul[px[1],py[p]]]]]
 return np.array([mul[px[i],py[j]] for i in range(D) for j in range(D-i)]+[mul[base,mul[px[i],py[D-2*(p+1)-i]]] for i in range(D-2*(p+1)+1)]).T
