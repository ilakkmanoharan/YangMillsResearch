"""WSB-01 deterministic exact rational finite-law tests; not Wilson samples."""
from fractions import Fraction as F
from random import Random
import json
from itertools import product
r=Random(20270101)
def prob(n):
    x=[r.randint(1,30) for _ in range(n)]; return [F(y,sum(x)) for y in x]
def l2(p,q):
    return sum(x*x/y for x,y in zip(p,q) if x)
cnt=dict(interval_moment=0,sharp_two_atom=0,ground_bridge_identity=0,endpoint_first_marginals=0,survival_bridge_mixture=0,squared_path_identity=0,weighted_exception_budget=0,opposed_thinned_residual=0)
for _ in range(8000):
    n=r.randint(2,7); w=prob(n); l=F(r.randint(1,20),10); u=l+F(r.randint(1,40),10)
    x=[l+(u-l)*F(r.randint(0,20),20) for _ in w]
    m=sum(p*t for p,t in zip(w,x)); s=sum(p*t*t for p,t in zip(w,x))
    assert s/m**2<=(l+u)**2/(4*l*u)
    assert all(t*t<=(l+u)*t-l*u for t in x)
    cnt['interval_moment']+=1
    p=u/(l+u) # mass at l, u/(l+u); mass at u, l/(l+u)
    m=p*l+(1-p)*u; s=p*l*l+(1-p)*u*u
    assert s/m**2==(l+u)**2/(4*l*u)
    cnt['sharp_two_atom']+=1
# Exact reversible Markov matrices obtained from symmetric stationary flow.
def chain():
    h=[F(r.randint(2,8)) for _ in range(3)]
    F0=[[F(0) for _ in h] for _ in h]
    for i in range(3):
      for j in range(i+1,3):F0[i][j]=F0[j][i]=F(r.randint(1,5),10)
    for i in range(3):F0[i][i]=h[i]**2-sum(F0[i])
    P=[[F0[i][j]/h[i]**2 for j in range(3)] for i in range(3)]
    T=[[F0[i][j]/(h[i]*h[j]) for j in range(3)] for i in range(3)]
    assert all(sum(row)==1 for row in P)
    return h,P,T
for _ in range(1600):
    h,P,T=chain(); x,z=r.randrange(3),r.randrange(3)
    for y in range(3):
      assert P[x][y]*P[y][z]==T[x][y]*T[y][z]*h[z]/h[x]
      cnt['ground_bridge_identity']+=1
    # Exact two-step endpoint laws, then bridge conditional rows.
    def endpoint(x):return [sum(P[x][i]*P[i][z] for i in range(3)) for z in range(3)]
    f,g=endpoint(x),endpoint(z)
    rho=F(r.randint(1,9),10)
    c=[rho*min(a,b) for a,b in zip(f,g)]; a=1-sum(c)
    q=[[ (f[i]-c[i])*(g[j]-c[j])/a for j in range(3)] for i in range(3)]
    bf=[[P[x][k]*P[k][i]/f[i] for k in range(3)] for i in range(3)]
    bg=[[P[z][k]*P[k][i]/g[i] for k in range(3)] for i in range(3)]
    # Each endpoint-coupled bridge has its exact original marginal path.
    assert all(c[i]+sum(q[i])==f[i] for i in range(3))
    assert all(c[j]+sum(q[i][j] for i in range(3))==g[j] for j in range(3))
    for i,k in product(range(3),repeat=2):
      assert (c[i]+sum(q[i]))*bf[i][k]==P[x][k]*P[k][i]
      assert (c[i]+sum(q[j][i] for j in range(3)))*bg[i][k]==P[z][k]*P[k][i]
    cnt['endpoint_first_marginals']+=1
    U=[sum((q[i][j]+(c[i] if i==j else 0))*bf[i][k]*bg[j][l] for i,j in product(range(3),repeat=2)) for k,l in product(range(3),repeat=2)]
    S=[sum(q[i][j]/a*bf[i][k]*bg[j][l] for i,j in product(range(3),repeat=2)) for k,l in product(range(3),repeat=2)]
    assert sum(U)==sum(S)==1
    # Identical bridge kernels given the endpoint pair, even after tag selection.
    # The selected output is a mixture, reference includes both tags.
    assert all(u>=a*s for u,s in zip(U,S))
    assert l2(S,U)<=1/a
    cnt['survival_bridge_mixture']+=1
# Two-stage squared Doob path law with zero remaining-survival prefixes.
for _ in range(4000):
    n=3; f=prob(n); g=prob(n)
    l=[v*F(r.randint(0,5),5) for v in f]
    F1=[prob(n) for _ in range(n)]; G1=[prob(n) for _ in range(n)]
    L1=[[v*F(r.randint(0,5),5) for v in row] for row in F1]
    h=[sum(row) for row in L1]; p=sum(x*y for x,y in zip(l,h))
    if not p:continue
    s0=[l[i]**2*h[i]**2/(p*p*g[i]) for i in range(n)]
    R0=sum(s0)
    R1=[sum(v*v/q for v,q in zip(row,grow))/u**2 if u else F(0) for row,grow,u in zip(L1,G1,h)]
    actual=sum(l[i]**2*L1[i][j]**2/(p*p*g[i]*G1[i][j]) for i,j in product(range(n),repeat=2))
    assert actual==sum(s0[i]*R1[i] for i in range(n))
    assert actual==R0*sum(s0[i]/R0*R1[i] for i in range(n))
    assert all(s0[i]==0 for i in range(n) if not h[i])
    assert actual<=R0*max(R1)
    cnt['squared_path_identity']+=1
    M=F(r.randint(1,10)); e=[max(F(0),u-M) for u in R1]; K=sum(s0[i]/R0*e[i] for i in range(n))
    assert actual<=R0*(M+K)
    cnt['weighted_exception_budget']+=1
for _ in range(2000):
    q=F(r.randint(2,100),101); f=[q,1-q]; g=f[::-1];rho=F(r.randint(1,9),10);d=1-rho
    # Each selected pair has identical marginal fields. Residual tag is d*f⊗f vs d*g⊗g.
    L=[d*a*b for a,b in product(f,repeat=2)]
    G=[d*a*b for a,b in product(g,repeat=2)]
    h0=sum(L); assert h0==d
    lhs=l2(L,G)/h0**2
    assert lhs==l2(f,g)**2/d
    cnt['opposed_thinned_residual']+=1
print(json.dumps(dict(seed=20270101,counts=cnt,total=sum(cnt.values()),status="PASS",scope="exact rational surrogate transfer/bridge and weighted likelihood proofs; no physical Wilson samples"),indent=2))
