"""Python 3.9+; exact integer checks. No external dependencies."""
from math import comb
import sys
if not __debug__:sys.exit("Run with assertions enabled")

def tails(m):
    # Exactly m outside vertices. Return distinct I - 2^m.
    out=set()
    for p in range(1,m+1):
        for q in range(p,m+1):
            for s in range(max(q,2),min(p+q,m)+1):
                z=(1<<(m-p))+(1<<(m-q))
                out.update([z,z+(1<<(m-s))])
    return out

def top(m,b):
    L=m-b
    if L<1:return 0
    M=2*L-m
    invalid=0 if M<=0 else (comb(M,3)-(M-1)**2//4)//2
    return L-1+comb(L,2)+comb(L,3)-invalid

def rankone(m,i,u):
    return 1+sum(max(0,m-i-u-d) for d in range(i+1))

tests=0
for m in range(2,63):
    A=tails(m)
    assert min(A)==2
    for b in range(m+1):
        assert sum(a<1<<(m-b) for a in A)==top(m,b)
        tests+=1
    for i in range(1,min(m,7)):
        for u in (3,4,5):
            hits=sum(abs(a-(1<<(m-i)))*(1<<(i+u))<1<<m for a in A)
            assert hits==rankone(m,i,u)
            tests+=1
    if m in (6,10,16,24,40,62):
        print('n, total, rank 2 b=3, rank 1 i=2 u=3, boundary x=5/9 eps=1/9:',
              m+2,len(A),top(m,3),rankone(m,2,3),sum(a<1<<(m-1) for a in A))
print(tests,'local identities passed')
