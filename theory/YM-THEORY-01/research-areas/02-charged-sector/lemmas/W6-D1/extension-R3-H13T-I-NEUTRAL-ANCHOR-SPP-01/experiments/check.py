#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction as F
import json, random
from pathlib import Path

def moments(rows):
    # rows: (defect value, integer total weight, integer survival weight)
    groups = defaultdict(lambda: [0,0])
    U = sum(u for _,u,s in rows)
    V = sum(s for _,u,s in rows)
    assert U > 0 and V > 0 and all(0 <= s <= u for _,u,s in rows)
    for x,u,s in rows:
        groups[x][0] += u
        groups[x][1] += s
    p = F(V,U)
    mean = sum(F(x*u,U) for x,u,s in rows)
    selected = sum(F(x*s,V) for x,u,s in rows)
    variance = sum(F(u,U)*(x-mean)**2 for x,u,s in rows)
    w = sum(F(u,U)*(F(s,u)-p)**2 for u,s in groups.values() if u)
    w_fine = sum(F(u,U)*(F(s,u)-p)**2 for x,u,s in rows if u)
    covariance = sum(F(u,U)*(x-mean)*(F(s,u)-p) for x,(u,s) in groups.items() if u)
    assert selected-mean == covariance/p
    assert (selected-mean)**2*p*p <= variance*w
    assert w <= w_fine <= p*(1-p)
    L = max(F(s,u)/p for u,s in groups.values() if u)
    assert selected <= L*mean
    assert w <= (L-1)*p*p
    return p, mean, selected, variance, w

rng=random.Random(20261231)
trials=0
for _ in range(30000):
    rows=[]
    for j in range(rng.randint(2,12)):
        x=rng.randint(0,9); u=rng.randint(1,50); s=rng.randint(0,u)
        rows.append((x,u,s))
    if not sum(t[2] for t in rows):
        continue
    moments(rows); trials+=1
sharp=0
for n in range(2,1002):
    p,mu,sel,var,w=moments([(0,n*n-1,0),(n,1,1)])
    assert p==F(1,n*n) and mu==F(1,n) and sel==n
    assert var==1-F(1,n*n) and (sel-mu)**2*p*p==var*w
    sharp+=1
independent=0
for n in range(2,1002):
    p,mu,sel,var,w=moments([(0,3*n,3),(7,2*n,2)])
    assert p==F(1,n) and sel==mu and w==0
    independent+=1
report={"seed":20261231,"random_exact_laws":trials,"sharp_two_atom_laws":sharp,"rare_independent_laws":independent,"total":trials+sharp+independent,"status":"PASS","scope":"synthetic exact rational conditional propensity identities; no Wilson samples or Lean kernel check"}
out=Path(__file__).resolve().parents[1]/"evidence"/"regression.json"
out.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
