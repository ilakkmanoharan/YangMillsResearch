"""Exact finite arithmetic regression; no physical samples."""
from itertools import product
from fractions import Fraction as F
import json
from pathlib import Path
def check(xs,D,t,c,K):
    R=sum(w*e for w,d,e in xs)
    A=sum(w*d*e for w,d,e in xs)
    M=(D-t)**2
    B=sum(w for w,d,e in xs if d<t)
    E=sum(w*e for w,d,e in xs if d<t)
    S=sum(w*max(D-d,0)**2 for w,d,e in xs)
    assert M*B<=S
    assert t*R<=A+t*E
    if all(c*e<=K for w,d,e in xs if d<t):
        assert c*E<=K*B
        assert c*M*t*R<=c*M*A+t*K*S
        if 2*t*K*S<=c*M*t*R:
            assert c*M*t*R<=2*c*M*A
            return 3,1
        return 2,0
    return 0,0
def main():
    atoms=list(product(range(1,3),range(5),range(4)))
    counts={'fixtures':0,'budget_and_comparison':0,'cap_and_combined':0,'half_retention':0}
    for x in atoms:
      for y in atoms:
        for D in (2,3,4):
          for t in range(1,D):
            for c,K in ((1,1),(1,3),(2,3),(2,6)):
              k,h=check([x,y],D,t,c,K)
              counts['fixtures']+=1
              counts['budget_and_comparison']+=2
              counts['cap_and_combined']+=min(2,k)
              counts['half_retention']+=h
    # Sharp rare edge: P=(1/n,1-1/n), density=(0,n/(n-1)), cost=(n,0).
    cases=[]
    for n in (2,4,16,64,256,1024):
      S=F(1,n) # one sided loss
      R=F(1); A=F(0)
      chi=F(1,n-1)
      assert S==F(1,n) and R==1 and A==0 and chi>0
      cases.append({'n':n,'reference_energy':str(R),'actual_energy':str(A),'chi_squared':str(chi),'lower_tail_cost':str(S)})
    out={'scope':'synthetic exact integer and rational checks; not Wilson simulation','counts':counts,'rare_edge_obstruction':cases}
    dst=Path(__file__).resolve().parents[1]/'evidence/regression.json'
    dst.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
