"""Exact synthetic checks. No Wilson sampling or continuum verification."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def powers(P,n):
    I=[[F(i==j) for j in range(len(P))] for i in range(len(P))]
    out=[I]
    for _ in range(n): out.append(mul(out[-1],P))
    return out
counts=dict(row_projection=0,conditional_orthogonality=0,weighted_bounds=0,stationary_bounds=0,coarse_inverse=0,minorization=0,abstract_obstruction=0)
def check(P,pi,R):
    N=len(P); K=powers(P,6)
    assert all(sum(row)==1 for row in P)
    assert all(pi[x]*P[x][y]==pi[y]*P[y][x] and P[x][y]==P[R[x]][R[y]] for x,y in product(range(N),repeat=2))
    def r(l,x,y):return K[l][x][R[y]]/K[l][x][y]
    U={l:[sum(K[l][x][y]*(r(l,x,y)-1)**2 for y in range(N)) for x in range(N)] for l in range(1,7)}
    u={l:max(row) for l,row in U.items()}
    v={l:sum(p*z for p,z in zip(pi,row)) for l,row in U.items()}
    def weights(budgets):
        if 0 in budgets:return [F(i==budgets.index(0)) for i in range(len(budgets))]
        total=sum(1/z for z in budgets)
        return [1/z/total for z in budgets]
    for lengths in [(1,1),(1,1,1),(2,1),(1,2,1),(1,3),(2,2),(3,2),(2,3,1),(1,1,1,1,1,1)]:
        b=sum(lengths); n=len(lengths)
        w=weights([u[l] for l in lengths]); wv=weights([v[l] for l in lengths])
        for x in range(N):
            projected=[[F(0) for _ in range(N)] for _ in lengths]
            cross={(i,j):F(0) for i in range(n) for j in range(i+1,n)}
            vari=F(0); expected=[F(0)]*n
            for tail in product(range(N),repeat=n):
                path=(x,)+tail
                prob=F(1); ss=[]
                for i,l in enumerate(lengths):
                    prob*=K[l][path[i]][path[i+1]]
                    ss.append(r(l,path[i],path[i+1])-1)
                for i in range(n):
                    projected[i][tail[-1]]+=prob*(1+ss[i])
                    expected[i]+=prob*ss[i]
                for i,j in cross:cross[i,j]+=prob*ss[i]*ss[j]
                vari+=prob*sum(a*z for a,z in zip(w,ss))**2
            for i in range(n):
                assert expected[i]==0
                for y in range(N):
                    assert projected[i][y]==K[b][x][R[y]]
                    counts['row_projection']+=1
            for z in cross.values():
                assert z==0;counts['conditional_orthogonality']+=1
            assert U[b][x]<=vari<=sum(a*a*u[l] for a,l in zip(w,lengths))
            counts['weighted_bounds']+=1
        assert v[b]<=sum(a*a*v[l] for a,l in zip(wv,lengths))
        counts['stationary_bounds']+=1
    eps=min(P[x][y]/pi[y] for x,y in product(range(N),repeat=2)); M=max(P[x][y]/pi[y] for x,y in product(range(N),repeat=2)); q=1-eps
    for l in U:
        for x in range(N):
            assert all(K[l][x][y]/pi[y]>=1-q**l for y in range(N))
            if q:assert U[l][x]<=M*q**(2*(l-1))*U[1][x]/(1-q**l)
            else:assert U[l][x]==0
            counts['minorization']+=1
            for g in (0,1):
                base=[K[l][x][R[y] if g else y] for y in range(N)]
                mix=[(K[l][x][y]+K[l][x][R[y]])/2 for y in range(N)]
                inv=sum(m*m/p for m,p in zip(mix,base))
                assert inv<=1+u[l]/2
                counts['coarse_inverse']+=1
for eta in [F(1,10),F(1,4),F(1,2),F(4,5)]:
    check([[1-eta,eta],[eta,1-eta]],[F(1,2)]*2,[1,0])
# Nonuniform reversible chain: construct symmetric stationary flows.
pi=[F(1,4),F(1,4),F(1,2)]
for a,c in [(F(1,40),F(1,20)),(F(1,16),F(1,32)),(F(1,12),F(1,24))]:
    C=[[pi[0]-a-c,a,c],[a,pi[1]-a-c,c],[c,c,pi[2]-2*c]]
    check([[z/pi[i] for z in row] for i,row in enumerate(C)],pi,[1,0,2])
for n in [5,10,20,50,100]:
    rho=1-F(2,n*n); val=4*rho**(2*n)/(1-rho**(2*n))
    assert val>=n-4;counts['abstract_obstruction']+=1
print(json.dumps({'status':'PASS','scope':'exact rational synthetic Markov models; not Wilson or Lean','models':7,'counts':counts},indent=2,sort_keys=True))
