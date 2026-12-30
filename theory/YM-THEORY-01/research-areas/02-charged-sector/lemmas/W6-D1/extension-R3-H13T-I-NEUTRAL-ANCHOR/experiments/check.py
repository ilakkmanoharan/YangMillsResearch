"""Exact signed-lattice construction and seeded geometric numerical regression."""
import itertools, json, math, random
from pathlib import Path
rng=random.Random(20261230)
def shift(x,mu,k,L):
    y=list(x); y[mu]=(y[mu]+k)%L;return tuple(y)
def oriented(x,steps,L,links):
    h=1
    for mu,k in steps:
        y=shift(x,mu,k,L)
        h*=links.get((x if k==1 else y,mu),1)
        x=y
    return x,h
lattices=[]
for d,L in itertools.product((2,3,4),(4,5,6)):
    x=(0,)*d; y=shift(x,0,1,L)
    bad={(shift(x,nu,k,L),0):-1 for nu in range(1,d) for k in (-1,1)}
    assert len(bad)==2*(d-1)
    paths=[[(nu,k),(0,1),(nu,-k)] for nu in range(1,d) for k in (-1,1)]
    P=[(1,1),(1,1),(0,1),(1,-1),(1,-1)]
    for links,sign in [( {},1),(bad,-1)]:
        assert oriented(x,P,L,links)==(y,1)
        for p in paths: assert oriented(x,p,L,links)==(y,sign)
    # exact plaquette signs and number of terms touching support
    touched=0; negative=0
    for z in itertools.product(range(L),repeat=d):
        for i,j in itertools.combinations(range(d),2):
            es=[(z,i),(shift(z,i,1,L),j),(shift(z,j,1,L),i),(z,j)]
            if any(e in bad for e in es):touched+=1
            if math.prod(bad.get(e,1) for e in es)==-1:negative+=1
    assert 0<negative<=touched<=len(bad)*2*(d-1)
    lattices.append(dict(d=d,L=L,staples=len(paths),negative_plaquettes=negative,touched_plaquettes=touched,anchor_sign=1,axis_chord=2))
def norm(a):return math.sqrt(sum(x*x for x in a))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def unit(a):return scale(a,1/norm(a))
def near(p,t):
    q=unit([rng.gauss(0,1) for _ in range(4)])
    return unit([x+t*y for x,y in zip(p,q)])
cases=0
for m in (2,4,6):
    for eps in (.001,.02,.1,.4,.8):
        for _ in range(120):
            p=unit([rng.gauss(0,1) for _ in range(4)])
            axes=[]; defects=[]
            for side in range(2):
                s=[near(p,eps) for _ in range(m)]
                E=sum(norm(sub(q,p))**2 for q in s)/m
                v=[sum(q[i] for q in s)/m for i in range(4)]
                assert norm(v)+1e-12>=1-E/2
                assert norm(sub(v,p))<=math.sqrt(E)+1e-12
                a=unit(v); assert norm(sub(a,p))<=2*math.sqrt(E)+1e-12
                axes.append(a);defects.append(E)
            assert norm(sub(*axes))<=2*sum(map(math.sqrt,defects))+1e-12
            cases+=1
print(json.dumps(dict(exact_signed_lattices=lattices,geometric_float_regressions=cases,scope="deterministic finite signed configurations and floating-point geometry; not Gibbs sampling or kernel proof"),indent=2,sort_keys=True))
