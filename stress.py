"""Audit-only tests for v3. Python 3.10+. No dependencies or external calls."""

from math import comb
from collections import Counter

def totals(m):
    # Enumerate the two incidence bitmasks, no assumption on union sizes
    # beyond existence of distinct representatives. Normalize by subtracting 2**m.
    answers=set()
    for a in range(1,1<<m):
        for b in range(a,1<<m):
            if (a|b).bit_count()<2: continue
            s=(1<<(m-a.bit_count()))+(1<<(m-b.bit_count()))
            answers.update((s,s+(1<<(m-(a|b).bit_count()))))
    return answers

def check():
    tests=Counter()
    for m in range(2,10):
        A=totals(m)
        assert min(A)==2 and all(t*t>2 for t in A)
        tests['positive L, zero hits']+=1
        for i in range(1,m):
            for u in range(3,12):
                C=1<<(m-i)
                right=1+sum(max(0,m-i-u-d) for d in range(i+1))
                assert sum(abs(t-C)*(1<<u)<C for t in A)==right
                tests['rank one']+=1
        for B in range(m+4):
            l=m-B
            M=2*l-m
            H=0 if M<=0 else (comb(M,3)-(M-1)**2//4)//2
            right=0 if l<=1 else l-1+comb(l,2)+comb(l,3)-H
            assert sum((t<<B)<(1<<m) for t in A)==right
            tests['rank two']+=1
        # y in (0,1/2) vs y in (1/2,1), opposite side of rank-1 boundary.
        assert sum(2*t < (1<<m) for t in A)==len(A)-(2*m-3)-3
        assert sum((1<<m)<2*t<(2<<m) for t in A)==2*m-3
        tests['one-sided boundary']+=1
    return dict(tests)
if __name__=='__main__':
    if not __debug__: raise SystemExit("Assertions must be enabled")
    print(check())
