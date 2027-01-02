#!/usr/bin/env python3
"""Exact finite surrogate checks; no Monte Carlo Wilson samples."""
from fractions import Fraction as F
import random, json
from pathlib import Path
rng=random.Random(20270101)
def pmf(n): 
    xs=[rng.randint(1,50) for _ in range(n)]; st=sum(xs)
    return [F(x,st) for x in xs]
def mix(weights, kernels):
    return [sum(w*k[i] for w,k in zip(weights,kernels)) for i in range(len(kernels[0]))]
def ratio(p,q):
    return sum(a*a/b for a,b in zip(p,q))
def push(p,labels):
    return [sum(a for a,b in zip(p,labels) if b==i) for i in sorted(set(labels))]
perspective=0
for _ in range(10000):
    a,b,c,d=[F(rng.randint(1,50),rng.randint(1,50)) for _ in range(4)]
    t=F(rng.randint(0,32),32)
    g=(t*a*a/c+(1-t)*b*b/d)*(t*c+(1-t)*d)-(t*a+(1-t)*b)**2
    assert g*c*d==t*(1-t)*(a*d-b*c)**2 and g>=0
    perspective+=1
mixtures=0; projections=0
for _ in range(8000):
    k=rng.randint(2,5); n=rng.randint(2,7)
    kernels=[pmf(n) for _ in range(k)]
    p=mix(pmf(k),kernels); q=mix(pmf(k),kernels)
    bound=max(ratio(a,b) for a in kernels for b in kernels)
    assert ratio(p,q)<=bound
    labels=[rng.randrange(3) for _ in range(n)]
    assert ratio(push(p,labels),push(q,labels))<=ratio(p,q)
    mixtures+=1;projections+=1
paths=0
for _ in range(4000):
    p1=pmf(3);q1=pmf(3);p2=[pmf(4) for _ in range(3)];q2=[pmf(4) for _ in range(3)]
    p=[p1[i]*p2[i][j] for i in range(3) for j in range(4)]
    q=[q1[i]*q2[i][j] for i in range(3) for j in range(4)]
    assert ratio(p,q)<=ratio(p1,q1)*max(ratio(a,b) for a,b in zip(p2,q2))
    paths+=1
shell=0
for _ in range(10000):
    B=F(rng.randint(2,1000)); r=B*F(rng.randint(75,100),100); s=B*F(rng.randint(75,100),100)
    delta=F(rng.randint(0,400),100)
    # Squared inequality for w <= 2r-s+2B*delta, all nonnegative.
    assert (2*r-s)**2+2*r*s*delta <= (2*r-s+2*B*delta)**2
    assert (2*r-s)>=B/2
    shell+=1
adversarial=0
for n in range(2,1002):
    # reference mixture mass can be rare; distinct nearly disjoint outputs
    a=[1-F(1,n*n),F(1,n*n)]
    b=list(reversed(a))
    eps=F(1,n)
    q=mix([eps,1-eps],[a,b])
    assert ratio(a,q)>=a[0]**2/q[0]
    assert q[0] <= 2*eps
    assert ratio(a,q)>=n*a[0]**2/2
    adversarial+=1
data={"seed":20270101,"two_point_perspective":perspective,"mixture_bound":mixtures,"projection_bound":projections,"path_bound":paths,"shell_squared_drift":shell,"rare_selection_obstruction":adversarial,"total":perspective+mixtures+projections+paths+shell+adversarial,"status":"PASS","scope":"exact finite rational surrogate checks; no actual Wilson joint-history samples"}
Path(__file__).resolve().parents[1].joinpath("evidence/regression.json").write_text(json.dumps(data,indent=2)+"\n")
print(json.dumps(data,indent=2))
