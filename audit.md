# Final stress test of Local growth laws, version 3.0

1 January 2027 • Internal, AI-assisted mathematical audit • No publication or priority claim

**Decision.** Retain both stated theorems under the exact hypotheses in the manuscript. Tighten the wording below. This is an independent appendix to the preserved version, not a new extension. Line numbers refer to the included local.tex. The two AI reviewers had the preceding discussion available. Neither report is blind peer review or formal verification.

## Uniformity certificate for Theorem 1

Fix the graph class, k,t and x in the closure, and its exact rank j. At positive rank choose a fixed closed interval of radius at most one avoiding the next derivative. At rank zero require in addition that it meets the closed spectrum only at x. In line 76 take D = 2k at the terminal level. Else choose D once using the displayed compact separation. Let T count the finitely many labeled templates so obtained, including the possible orderings of the deleted vertices. Set d = 2^j − 1.

For L ≥ 1, the modulo argument gives at most T(ceil(L)+3)^d ≤ T(5L)^d distinct integers. Collisions within or across templates can only decrease this upper bound. The length of the interval in integer units is 2^(L+1), strictly smaller than the modulus. This does not require its midpoint to be integral.

For j > 0 fix one finite residual witness H and write w for its order. Let q be the number of integers in [L/(8d), L/(4d)]. For L ≥ 16d one has q ≥ L/(16d). Further require q ≥ 2 binom(d,2), 3L/4 ≥ w+j+1 and 2^(3L/4) > d I(H). All hold above one fixed threshold. Since n ≥ L, at least one vertex remains for the full type, including when j=1. That type is invisible to every nonempty selected set. Thus exact order n poses no divisibility or subsequence condition.

For each exponent tie, fixing all but one coordinate with a nonzero coefficient leaves at most one possible remaining coordinate. The union of the tie sets therefore removes at most binom(d,2) q^(d−1) choices. Binary digits after division by I(H) give fibers of size at most d! on the remainder. Hence a lower constant is 1/[2 d! (16d)^d]. The upper and lower constants are independent of n and the radius. Rank zero uses padding of an isolated attained value. This certifies a large-L law, without asserting optimality of the threshold.

## Endpoint and scale corrections

- Section 4 takes the maximum rank on the closure of the attained values inside the open interval. Include the left endpoint exactly if it is an accumulation point. Never include the right endpoint. The proof excludes increasing sequences also when the endpoint is absent from S. This asymmetry is essential.
- At (k,t)=(2,2) and x=5/9, the excluded left endpoint 4/9 has rank two. The radius 1/9 gives cubic growth. The smaller radius 1/72 gives linear growth. In particular a ball disjoint from the next derivative need not suffice unless its closure also avoids that derivative.
- Replace the final inference on line 150 with the following. At (2,2) and x=4/9 the minimum positive distance is 2/B_n for every n≥4, by the two-bit model (both centers adjacent to all outside vertices and to each other attain it). The open radius 3/(2B_n) gives zero hits even though L=log₂(3/2)>0. Radius 2/B_n gives zero by strictness. Radius 5/(2B_n) gives one. The star example at L=0 is correct but does not test a strictly positive scale. Large L is a sufficient regime, not a necessary condition for every possible sequence.

## Evidence and disposition

The original local.py and local.tex were read from the v3 Space page and compared by SHA-256. Run Python 3.10 or later without optimization. Run python3 pressure.py and python3 stress.py and compare with pressure.txt and stress.txt respectively. The former reruns the manuscript checks and verifies whole sets of counts directly by subsets for 10,386 labeled cover encodings, including duplicates up to isomorphism, at orders 4 through 8. The latter independently uses incidence masks. These tests do not prove asymptotics.

Read math-review.md and literature.md alongside this appendix. Attribute the order property and the partial-join identity explicitly. The strongest candidate remains the link between rank and the uniform finite-order shrinking-window count in the fixed strata. The interval rule is useful but short once the order property and local theorem are known. No broad claim of novelty is warranted. Stop this internal review here.
