"""Deterministic exact arithmetic illustration; not Haar or Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from random import Random
import json

rng = Random(20261230)
counts = dict(neutral_plaquettes=0, winding_characters=0, reconstruction=0,
              fiber_tables=0, conditional_prefixes=0, inverse_identities=0,
              telescopes=0, rare_tail=0)
for d in (2,3):
  for n in (2,3,4):
    vertices = list(product(range(n), repeat=d))
    bits = list(product((0,1), repeat=d))
    def step(x,i):
      y=list(x); y[i]=(y[i]+1)%n; return tuple(y)
    def plaq(u,x,i,j):
      return u[x,i]*u[step(x,i),j]*u[step(x,j),i]*u[x,j]
    def wind(u,i):
      return __import__('math').prod(u[tuple(t if j==i else 0 for j in range(d)),i] for t in range(n))
    def twist(u,g):
      return {(x,i):v*(-1 if g[i] and x[i]==n-1 else 1) for (x,i),v in u.items()}
    for _ in range(5):
      u={(x,i):rng.choice((-1,1)) for x in vertices for i in range(d)}
      t=tuple(int(wind(u,i)<0) for i in range(d))
      rep=twist(u,t)
      assert all(wind(rep,i)==1 for i in range(d))
      for g in bits:
        ug=twist(u,g)
        tg=tuple(int(wind(ug,i)<0) for i in range(d))
        assert tg==tuple(a^b for a,b in zip(g,t))
        counts['winding_characters']+=d
        assert twist(ug,tg)==rep and twist(rep,tg)==ug
        counts['reconstruction']+=1
        for x in vertices:
          for i in range(d):
            for j in range(i+1,d):
              assert plaq(u,x,i,j)==plaq(ug,x,i,j)
              counts['neutral_plaquettes']+=1
for r in (1,2,3,4):
  ts=list(product((0,1),repeat=r))
  for _ in range(20):
    weights={t:rng.randint(1,100) for t in ts}
    z=sum(weights.values()); K=F(max(weights.values()),min(weights.values()))
    for g in ts:
      probs={t:F(weights[tuple(a^b for a,b in zip(t,g))],z) for t in ts}
      counts['fiber_tables']+=1
      def mass(w):return sum((p for t,p in probs.items() if t[:len(w)]==w),F(0))
      for j in range(r):
        for w in product((0,1),repeat=j):
          a,b=mass(w+(0,)),mass(w+(1,))
          assert a<=K*b and b<=K*a
          x,y=2*a/(a+b),2*b/(a+b)
          assert 2/(1+K)<=x<=2*K/(1+K) and 2/(1+K)<=y<=2*K/(1+K)
          assert (1/x+1/y)/2-1==(a-b)**2/(4*a*b)
          counts['conditional_prefixes']+=1; counts['inverse_identities']+=1
      for t in ts:
        l=F(1)
        for j in range(r): l*=2*mass(t[:j+1])/mass(t[:j])
        assert l==2**r*probs[t]
        counts['telescopes']+=1
rare=[]
for n in (2,4,8,16,32,64,128,256):
    w,p=F(1,n*n),F(1,n)
    cond=1/(4*p)+1/(4*(1-p)); global_m=1-w+w*cond
    assert 0<=global_m-1<=F(1,n) and cond>=F(n,4)
    rare.append({'n':n,'conditional_inverse':str(cond),'global_inverse':str(global_m),'odds':n-1})
    counts['rare_tail']+=1
print(json.dumps({'scope':'exact finite center-valued link and rational probability examples; not SU(2) Haar/Wilson data or proof of physical uniformity','counts':counts,'rare_tail':rare},indent=2,sort_keys=True))
