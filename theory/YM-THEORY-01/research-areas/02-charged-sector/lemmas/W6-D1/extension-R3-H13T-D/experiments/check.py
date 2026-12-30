#!/usr/bin/env python3
"""Exact discrete Q8 analogue and finite topology regressions; no Haar SU(2) samples."""
from fractions import Fraction
from itertools import product
from math import exp, expm1, log, sqrt
from random import Random
import json

rng = Random(20261229)
Q = [(a, b, c, d) for a,b,c,d in
     [(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),
      (0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]]
def mul(u,v):
    a,b,c,d=u; e,f,g,h=v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def inv(u): return (u[0],-u[1],-u[2],-u[3])
def good(n, edges, mask):
    adj=[[] for _ in range(n)]
    for i,(x,y,s) in enumerate(edges):
        if mask>>i&1:
            adj[x].append((y,s)); adj[y].append((x,s))
    signs=[0]*n
    for x in range(n):
        if signs[x]: continue
        signs[x]=1; todo=[x]
        while todo:
            u=todo.pop()
            for v,s in adj[u]:
                t=signs[u]*s
                if not signs[v]: signs[v]=t;todo.append(v)
                elif signs[v]!=t: return False
    return True
def brute_good(n,edges,mask):
    return any(all(not(mask>>i&1) or eta[x]*eta[y]==s
                   for i,(x,y,s) in enumerate(edges))
               for eta in product((-1,1),repeat=n))

def q8_trial(n,edges,base,flat):
    m=len(edges); size=1<<m
    U=[Q[0] if flat else rng.choice(Q) for _ in edges]
    V=[Q[0] if flat else rng.choice(Q) for _ in edges]
    W=[[0]*size for _ in range(2)]
    direct=[0,0]
    table=[{(gx,gy):mul(mul(mul(u,gy),inv(v)),inv(gx))[0]
            for gx in Q for gy in Q} for u,v in zip(U,V)]
    for g in product(Q,repeat=n):
        f=[table[i][g[x],g[y]] for i,(x,y,s) in enumerate(edges)]
        for t in range(2):
            powers=[base**(1+f[i]*(s if t else 1)) for i,(x,y,s) in enumerate(edges)]
            # Products for every active subset, DP on the least significant bit.
            vals=[1]*size
            for b in range(1,size):
                bit=b&-b; i=bit.bit_length()-1
                vals[b]=vals[b^bit]*(powers[i]-1)
            for b,v in enumerate(vals): W[t][b]+=v
            z=1
            for p in powers:z*=p
            direct[t]+=z
    assert [sum(w) for w in W]==direct
    C=[0,0]; good_count=0; bprob=0; denom=base**(2*m)
    for b in range(size):
        truth=good(n,edges,b)
        assert truth==brute_good(n,edges,b)
        if truth:
            assert W[0][b]==W[1][b]
            for t in range(2): C[t]+=W[t][b]
            good_count+=1
        else:
            bprob+=(base*base-1)**b.bit_count()
    assert C[0]==C[1]>0
    eps=Fraction(bprob,denom); a=1-eps
    for t in range(2):
        assert Fraction(direct[t]-C[t],direct[t])<=eps
    r=Fraction(direct[1],direct[0])
    assert a<=r<=1/a
    if flat: assert r<=1
    return dict(vertices=n,edges=m,base=base,flat=flat,
                states=8**n,subsets=size,good_subsets=good_count,
                periodic_scaled_sum=str(direct[0]),twisted_scaled_sum=str(direct[1]),
                bad_product_bound=str(eps),ratio=str(r))

def wheel_torus(L,A):
    # A=1: simple ring; A>=3: rectangular 2-dimensional torus.
    edge=[];cuts=[[] for _ in range(L)]
    for j in range(L):
        for y in range(A):
            x=j*A+y
            cuts[j].append(len(edge))
            edge.append((x,((j+1)%L)*A+y,-1 if j==L-1 else 1))
            if A>1:edge.append((x,j*A+(y+1)%A,1))
    return edge,cuts

def topology_trial(L,A):
    edges,cuts=wheel_torus(L,A); m=len(edges); n=L*A
    # At p=1/10, exact weighted product probability numerator.
    denom=10**m;bad_weight=0;bad_count=0
    for b in range(1<<m):
        if good(n,edges,b):continue
        assert b.bit_count()>=L
        assert all(any(b>>i&1 for i in cut) for cut in cuts)
        bad_weight+=9**(m-b.bit_count());bad_count+=1
    prob=Fraction(bad_weight,denom)
    p=Fraction(1,10);d=1 if A==1 else 2;rho=(2*d-1)*p
    cyc=Fraction(2*d*n,2*d-1)*rho**L/(1-rho)
    cut=(1-(1-p)**A)**L
    assert prob<=min(cyc,cut)
    return dict(L=L,A=A,edges=m,subsets=1<<m,bad_count=bad_count,
                probability=str(prob),cycle_bound=str(cyc),cut_bound=str(cut))

trials=[]
for n,edges in [
    (3,[(0,1,1),(1,2,1),(2,0,-1)]),
    (4,[(0,1,1),(1,2,1),(2,3,1),(3,0,-1),(0,2,1)]),
    (4,[(0,1,-1),(1,2,-1),(2,0,1),(2,3,1)])]:
    for base in [2,3]:
        for flat in [True,False]:trials.append(q8_trial(n,edges,base,flat))
top=[topology_trial(L,A) for L,A in [(3,1),(4,1),(6,1),(3,3)]]
chord=0
for a in [Fraction(i,20) for i in range(1,21)]:
    for j in range(31):
        r=a+(1/a-a)*Fraction(j,30)
        assert 1/r<=a+1/a-r
        chord+=1
    assert a+1/a-2==(1-a)**2/a
# Explicit joint-scaling illustrations, not observed physical data.
examples=[]
for L in (16,32,64):
    beta=.05;p=-expm1(-2*beta);rho=5*p;N=L**3
    e=6*N/5*rho**L/(1-rho)
    examples.append(dict(L=L,A=L**2,beta=beta,cube_cycle_upper=e))
for L in (100,10000,1000000):
    A=9;beta=log(L)/(4*A)
    examples.append(dict(L=L,A=A,beta=beta,thin_cut_log_upper=-sqrt(L),thin_cut_upper=exp(-sqrt(L)) if sqrt(L)<700 else None))
print(json.dumps(dict(scope="Exact discrete Q8 finite-state analogues and graph enumeration; no SU(2) Haar integration, no kernel verification, no experimental observations.",
    seed=20261229,q8_trials=trials,topology_trials=top,chord_cases=chord,
    examples=examples,verdict="pass"),indent=2))
