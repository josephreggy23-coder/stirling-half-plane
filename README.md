<!-- umbrella-banner -->
<p align="center"><img src=".github/banner-figure.png" alt="Exact Verification of the Deb-Sokal Half-Plane Conjectures up to n = 120" width="100%"></p>
<!-- /umbrella-banner -->

# Deb-Sokal half-plane conjectures for n up to 120

Exact integer verification of Conjectures 7.5 and 7.7 for 2 <= n <= 120. Both remain open in general. Not formalized in Lean.

- Paper: [paper.pdf](paper.pdf)
- Verify: `python verify_hurwitz.py 120` (Python 3.8+, standard library only); prints `7.5 and 7.7 hold exactly for 2 <= n <= 120` on success, or stops with an `AssertionError` naming the first failing `n`. The bound is optional and defaults to 120; a smaller one such as `40` gives a quick check. Do not use `python -O`, which strips the assertions the check relies on
- Collection: [lean-conjecture-notes](https://github.com/josephreggy23-coder/lean-conjecture-notes)

Not peer reviewed. Priority is not asserted; corrections are welcome through issues.
