"""Deterministic numerical quadrature of radial normalizer/cap and the analytic envelope.
Not a sampled Gibbs history or Lean proof."""
import math,json
from scipy.integrate import quad
def z(r):
    return quad(lambda v: (2/math.pi)*v*v*math.sqrt(max(0,1-v*v/4))*math.exp(-r*v*v/2),0,2,epsabs=1e-15,epsrel=1e-11)[0]
def mass(t):
    return quad(lambda v: (2/math.pi)*v*v*math.sqrt(max(0,1-v*v/4)),0,t,epsabs=1e-15)[0]
c=math.sqrt(3)/(3*math.pi); C=math.sqrt(2/math.pi)
checks=0; worst=1e9
for R in [1,2,5,10,25,100,400,1000]:
    m=mass(R**-.5)
    assert m>=c*R**-1.5*(1-1e-10);checks+=1
    for lam in [.125,.25,.5,1]:
        r=lam*R
        assert z(r)<=C*r**-1.5*(1+1e-10);checks+=1
        if r>=1: assert z(r)>=math.exp(-.5)*c*r**-1.5*(1-1e-10);checks+=1
        for L in [0,.25,1,2]:
            # pointwise worst exponents on cap; conservative integral, not actual TV.
            actual_bound=m*min(math.exp(-.5)/z(R),math.exp(-lam*(1+L)**2/2)/z(r))
            target=(c/C)*lam**1.5*math.exp(-(1+L)**2/2)
            assert actual_bound>=target*(1-1e-10)
            worst=min(worst,actual_bound/target);checks+=1
for R in [1,2,5,20,100,400]:
    for d in [.25,.5,1,2]:
        tail=quad(lambda t: (2/math.pi)*t*t*math.sqrt(max(0,1-t*t/4))*math.exp(-R*t*t/2),d/2,2,epsabs=1e-15)[0]/z(R)
        upper=2**1.5*C/c*math.exp(.5-R*d*d/16)
        assert tail<=upper*(1+1e-8)+1e-12;checks+=1
print(json.dumps(dict(scope="synthetic radial quadrature only; neither physical histories nor kernel verification",checks=checks,min_ratio=worst,passed=True),sort_keys=True,indent=2))
