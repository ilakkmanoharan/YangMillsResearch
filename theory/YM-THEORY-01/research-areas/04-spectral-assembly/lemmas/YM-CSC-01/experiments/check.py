from fractions import Fraction as F
from itertools import product
from random import Random
r=Random(20261231)
count=0
def check(b):
    global count
    assert b
    count+=1
grid=[F(k,16) for k in range(17)]
for x,n in product(grid,range(32)):
    check(x**n*(x-F(1,2))<=max(x-F(1,2),0))
    check(0<=x*(1-x)<=F(1,4))
for q,r0,s,x,n in product(grid[1:-2],grid[2:-1],grid[3:],grid,range(6)):
    if 0<q<r0<=x<=s<1:
        check(r0**n*(1-s)<=x**n*(1-x))
for _ in range(2000):
    atoms=[(r.choice(grid),F(r.randrange(1,16),16)) for _ in range(r.randrange(1,10))]
    M=sum(w for x,w in atoms)
    eta=sum(w*x*(1-x) for x,w in atoms)
    d=r.choice(grid[1:8])
    mass=sum(w for x,w in atoms if d<=x<=1-d)
    check(mass>=4*(eta-d*M))
    leak=sum(w*max(x-F(1,2),0) for x,w in atoms)
    n=r.randrange(1,17)
    check(sum(w*x**(n+1) for x,w in atoms)<=F(1,2)*sum(w*x**n for x,w in atoms)+leak)
    q=r.choice(grid[1:-1])
    nu=[(x,w) for x,w in atoms if x<=q or x==1]
    check(sum(w*x**n for x,w in nu if 0<x<1)<=sum(w for x,w in nu)*q**n)
for j in range(2,102):
    x=F(1,j)
    check(x*(1-x)==(1-x)*x)
    check(0<x*(1-x)<=x)
    q,r0=F(1,2),F(3,4)
    w=(q/r0)**j
    for n in range(j+1):
        check(w*r0**n<=q**n)
    check(w*r0**(j+1)>q**(j+1))
print(f'PASS: {count:,} exact rational inequalities and counterexample checks; seed 20261231.')
print('Scope: finite discrete measures only; no Lean, Wilson physical or continuum theorem check.')
