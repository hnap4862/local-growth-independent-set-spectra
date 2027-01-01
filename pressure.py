"""Python 3.9+. Run in the same directory as the unchanged v3 local.py."""
from pathlib import Path
from itertools import product
import runpy,sys
if not __debug__:sys.exit('Assertions must be enabled')
v=runpy.run_path(str(Path(__file__).with_name('local.py')))
for m in range(2,7):
    observed=set()
    cases=0
    for T in product(range(4),repeat=m):
        if not any(i!=j and T[i]&1 and T[j]&2 for i in range(m) for j in range(m)): continue
        for e in [0,1]:
            edges=[(1<<i)|(1<<(j+2)) for i in range(2) for j,t in enumerate(T) if t>>i&1]
            if e:edges.append(3)
            I=sum(all(s&mask!=mask for mask in edges) for s in range(1<<(m+2)))
            observed.add(I-(1<<m));cases+=1
    assert observed==v['tails'](m)
    print('m, valid labelled cover encodings, distinct counts',m,cases,len(observed))
# Integer units at the rank-two endpoint. Radius 3/2 has positive log scale.
for m in range(2,63):
    a=v['tails'](m)
    assert not any(2*i<3 for i in a)
    assert not any(i<2 for i in a)
    assert sum(2*i<5 for i in a)==1
    # right boundary y=1/2 is excluded; top(.,1) counts the open ball
    assert sum(2*i<(1<<m) for i in a)==v['top'](m,1)
    assert (1<<(m-1)) in a
print('Strict endpoints and radii 3/2, 2, 5/2 in integer units passed.')
