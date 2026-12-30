from fractions import Fraction as F
from itertools import product
from math import exp, log
import json
def row(m):
    t=(1-F(1,m)-F(1,m*m))/2
    return [t,t,F(1,m*m),F(1,m)]
def step(q,x,y): return q[x^y]
def endpoint(q,b,x,y):
    s=[F(int(x==j)) for j in range(4)]
    for _ in range(b):
        s=[sum(s[i]*step(q,i,j) for i in range(4)) for j in range(4)]
    return s[y]
counts=dict(rows=0, moment_bounds=0, projection=0, bennett_numeric=0)
for m in [2,3,5,9,16,32,64]:
    q=row(m)
    assert sum(q)==1 and min(q)>0
    r=[q[y^1]/q[y] for y in range(4)]
    assert sum(q[y]*r[y] for y in range(4))==1
    u=sum(q[y]*(r[y]-1)**2 for y in range(4))
    assert u<1+F(1,m)
    counts['rows']+=1
    for p in [2,3,4]:
        actual=sum(q[y]*((1+r[y])/2)**(p+1) for y in range(4))
        assert actual>=F(m**(p-1),2**(p+1))
        counts['moment_bounds']+=1
    for b in [1,2,3,4]:
        for x in range(4):
            numerator=[F(0)]*4
            for path in product(range(4),repeat=b):
                prev=x; prob=F(1); scores=[]
                for y in path:
                    prob*=step(q,prev,y)
                    scores.append(step(q,prev,y^1)/step(q,prev,y))
                    prev=y
                numerator[prev]+=prob*sum(scores)/b
            for y in range(4):
                assert numerator[y]==endpoint(q,b,x,y^1)
                counts['projection']+=1
            rb=[endpoint(q,b,x,y^1)/endpoint(q,b,x,y) for y in range(4)]
            B=m-1
            for t in [0.01,0.1,0.5,1.0]:
                actual=log(sum(float(endpoint(q,b,x,y))*exp(t*float(rb[y]-1)) for y in range(4)))
                z=t*B/b
                bound=b*float(u)/(B*B)*(exp(z)-1-z)
                assert actual<=bound+1e-12
                counts['bennett_numeric']+=1
print(json.dumps({"counts":counts,"scope":"Exact Fraction checks for row mean, variance, inverse moment and projection; floating-point log-MGF comparisons at explicit finite synthetic points. Not Wilson data, formal proof, or uniform physical validation."},sort_keys=True,indent=2))
