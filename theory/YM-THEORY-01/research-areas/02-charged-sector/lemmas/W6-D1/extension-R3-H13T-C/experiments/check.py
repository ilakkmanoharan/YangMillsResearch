"""Deterministic geometry/rotation checks, not Gibbs samples or partition integration."""
import itertools,json,math
import numpy as np
rng=np.random.default_rng(20261229)
def mult(a,b):
    return np.r_[a[0]*b[0]-np.dot(a[1:],b[1:]),a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def rot(angle):
    return np.array([math.cos(angle),math.sin(angle),0.,0.])
def graph(shape):
    vs=list(itertools.product(*(range(n) for n in shape)))
    idx={x:i for i,x in enumerate(vs)}
    es=[]
    for x in vs:
        for a,n in enumerate(shape):
            y=list(x); y[a]=(y[a]+1)%n
            es.append((idx[x],idx[tuple(y)],a,-1 if a==0 and x[0]==n-1 else 1))
    return vs,es
def energy(v,es,twisted):
    return sum((s if twisted else 1)*float(v[i]@v[j]) for i,j,a,s in es)
eigcases=0
for L in range(3,51):
    S=np.zeros((L,L));S[np.arange(L-1),np.arange(1,L)]=1;S[-1,0]=-1
    assert abs(np.linalg.eigvalsh((S+S.T)/2)[-1]-math.cos(math.pi/L))<1e-12
    eigcases+=1
geometry=rotations=scalar=0
max_residual=0.
for shape in [(3,3,3),(4,3,3),(5,4,3),(7,3,4),(8,4,4)]:
    L=shape[0];vs,es=graph(shape);A=len(vs)//L;E=len(es)
    delta=A*L*(1-math.cos(math.pi/L)); alpha=math.pi/L
    equality=np.array([rot(alpha*x[0]) for x in vs])
    assert abs(energy(equality,es,True)-(E-delta))<1e-10
    assert abs(energy(np.tile([1.,0,0,0],(len(vs),1)),es,False)-E)<1e-10
    geometry+=1
    for _ in range(20):
        w=rng.normal(size=(len(vs),4)); w/=np.linalg.norm(w,axis=1)[:,None]
        assert energy(w,es,True)<=E-delta+1e-10
        eplus=energy(w,es,False)
        ep=[energy(np.array([mult(rot(sign*alpha*x[0]),v) for x,v in zip(vs,w)]),es,True) for sign in (-1,1)]
        expected=eplus-(1-math.cos(alpha))*sum(float(w[i]@w[j]) for i,j,a,s in es if a==0)
        residual=abs(sum(ep)/2-expected);max_residual=max(max_residual,residual)
        assert residual<1e-10
        assert expected>=eplus-delta-1e-10
        rotations+=1
    d=math.sqrt(delta/(4*E))
    p=(d-math.sin(2*d)/2)/math.pi
    assert p>=8*d**3/(3*math.pi**3)-1e-15
    assert E*(1-math.cos(2*d))<=delta/2+1e-10
    scalar+=1
print(json.dumps({"scope":"deterministic floating geometry and rotation checks only; no Gibbs or kernel checker","eigenvalue_cases":eigcases,"exact_configuration_float_cases":geometry,"random_quaternion_identity_cases":rotations,"haar_ball_scalar_cases":scalar,"max_rotation_residual":max_residual,"seed":20261229},indent=2))
