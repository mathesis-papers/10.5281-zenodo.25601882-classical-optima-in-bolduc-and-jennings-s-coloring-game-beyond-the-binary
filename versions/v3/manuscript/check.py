from itertools import product
from fractions import Fraction as F
from math import ceil, isqrt

def B(c,n):
    if not c:
        assert n==0
        return 0
    q,r=divmod(n,c)
    return (c-r)*q*q+r*(q+1)**2

def threshold(n,m):
    d=m-2
    L=B(m,n)-n
    if d==0:
        return F(L,n)
    a=2*n-d
    j=(a-isqrt(a*a-4*d*L)+2*d-1)//(2*d)
    assert d*j<n
    return F(L-d*j*(j-1),n-d*j)

def scores(n,m,t):
    d=m-2
    s=min(n,d*ceil(t/2))
    return (1+t)*n-B(m,n),(1+t)*s-B(d,s)

total=0
cases=0
for n in range(3,101):
    for m in range(2,n):
        d=m-2
        tau=threshold(n,m)
        assert tau==max(F(B(m,n)-B(d,k),n-k)-1 for k in range(n if d else 1))
        assert 0<tau<=F(2*(n-1),m)
        x,y=scores(n,m,tau)
        assert x==y
        cases+=1
        if n>5:
            continue
        pairs=set()
        violations=set()
        for A in product(range(m),repeat=n):
            for C in product(range(m),repeat=n):
                wins=sum(A[i]==C[i] for i in range(n))
                losses=sum(A[i]==C[j] for i in range(n) for j in range(n) if i!=j)
                pairs.add((wins,losses))
                if wins<n:
                    rest={(a,b) for a,b in zip(A,C) if a!=b}
                    if not d:
                        if wins or losses:
                            violations.add((wins,losses))
                    elif len(rest)!=1 or losses!=B(d,wins)-wins:
                        violations.add((wins,losses))
                    elif d and set(next(iter(rest))) & {a for a,b in zip(A,C) if a==b}:
                        violations.add((wins,losses))
                total+=1
        cuts=sorted({F(0),tau,*[F(2*j) for j in range(n+1)]}|
                    {F(b-v,a-u) for a,b in pairs for u,v in pairs if a>u and b>=v})
        for t in cuts+[(a+b)/2 for a,b in zip(cuts,cuts[1:])]+[cuts[-1]+1]:
            values={a*t-b for a,b in pairs}
            x,y=scores(n,m,t)
            assert {x,y}<=values and max(x,y)==max(values)
            assert (x>=y)==(t>=tau)
            if t>0:
                assert all(a*t-b<max(values) for a,b in violations)
        print(n,m,'pairs',m**(2*n),'threshold p',tau/(tau+n-1))
print(total,'table pairs and',cases,'thresholds passed')
