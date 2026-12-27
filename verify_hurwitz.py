"""Exact integer Routh-Hurwitz check of Deb-Sokal Conjectures 7.5 and 7.7. usage: python verify_hurwitz.py [N] (default 120). Standard library only."""
import sys
from math import gcd, comb
def polys(r,N,cyc):
    # T(m,k): perms/partitions of [m] into k blocks of size>=r: T(m+1,k) = a*T(m,k) + C(m,r-1)*w*T(m+1-r,k-1), with a=m, w=(r-1)! for cycles and a=k, w=1 for subsets
    M=N*r+5; K=N; T=[[0]*(K+2) for _ in range(M+1)]; T[0][0]=1
    f=1
    for i in range(2,r): f*=i
    for m in range(M):
        for k in range(0,min(K,(m+1)//r)+1):
            v=(m if cyc else k)*T[m][k]
            if k and m+1>=r: v+=comb(m,r-1)*(f if cyc else 1)*T[m+1-r][k-1]
            T[m+1][k]=v
    return lambda n:[T[n+(r-1)*k][k] if n+(r-1)*k<=M else 0 for k in range(n+1)]
def hurwitz(c):
    # c: integer coefficients, lowest degree first. Strips the zero roots, then runs the Routh array, dividing each row by its positive gcd (signs are unchanged)
    c=c[next(i for i,a in enumerate(c) if a):][::-1]; a,b=c[0::2],c[1::2]
    if not all(t>0 for t in c): return False
    while b:
        if b[0]<=0: return False
        n=[b[0]*a[i+1]-a[0]*(b[i+1] if i+1<len(b) else 0) for i in range(len(a)-1)]
        g=0
        for t in n: g=gcd(g,t)
        if g>1: n=[t//g for t in n]
        a,b=b,n
    return True
N=int(sys.argv[1]) if len(sys.argv)>1 else 120
C,S=polys(3,N,1),polys(3,N,0)
for n in range(2,N+1):
    assert hurwitz(C(n)) and hurwitz(S(n)), n
print('7.5 and 7.7 hold exactly for 2 <= n <=',N)
