# Local growth laws for independent-set spectra

**Research preprint (v3.0 + audit, 1 January 2027).** AI-assisted research, maintained by hnap. The manuscript has undergone targeted AI-assisted mathematical and literature checks; it has not undergone independent human peer review or formal proof verification. This repository makes the draft and reproducibility materials available for scrutiny. No claim of established priority is made.

## Main question

For graphs on exactly n vertices with fixed maximum matching number k and minimum vertex-cover size t, normalize the independent-set count by 3^k · 2^(n−2k). Consider the closure of these values as n varies. The manuscript proposes a link between the Cantor–Bendixson rank j of a point and the number of distinct values in a small neighborhood, with growth degree 2^j−1. In the shrinking-window regime the relevant scale is L = log₂(Bₙ ε), with L → ∞. The same results are asserted separately for comparability graphs, connecting the question to finite T₀ topologies.

## Read the paper and audit together

- [Manuscript (PDF)](local.pdf) and [LaTeX source](local.tex): unchanged v3.0.
- [Final audit and editorial corrections](audit.md): explicit uniformity constants, endpoint caveats, and a positive-L counterexample. This appendix qualifies the main paper.
- [Mathematical review](math-review.md): proof checks and limitations.
- [Literature review](literature.md): specific comparisons with prior results.

The matching bound, no-increasing-sequence property, conditioning identity and Presburger counting machinery have precedents. The exact fixed-stratum rank-to-counting-degree relation and uniform shrinking-window estimate are candidate contributions, not certified novel results. The literature review is targeted, not exhaustive.

## Reproduce the numerical checks

Python 3.10 or newer; no external packages. Run with assertions enabled.

```sh
python3 local.py
python3 pressure.py
python3 stress.py
```

Expected outputs are in [pressure.txt](pressure.txt) and [stress.txt](stress.txt). The checks cover 3,066 integer identities, 416 independent window/scale/boundary checks, and 10,386 labelled cover encodings (not distinct isomorphism classes). These are finite checks, not proofs of asymptotic theorems.

## Review status

AI-assisted drafting and targeted adversarial review used ChatGPT Work (Astra), with orchestration by bri. A human expert's mathematical and bibliographic review is still needed. Corrections and references to earlier work are welcome.
