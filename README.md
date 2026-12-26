# Erdős #964 — least n with τ(n+1)/τ(n) = p/q, complete for p,q ≤ 12

Finite computational partial result for Erdős problem #964: is
τ(n+1)/τ(n) (τ = divisor count) everywhere dense in (0,∞)? Eberhard
(2025) proved yes, and in fact that every positive rational occurs as
such a ratio. This package does **not** solve the problem (already
solved) and claims no prize; it tabulates least witnesses.

## Results (exact; exhaustive sieve to n ≤ 10^8)

For every reduced p/q with 1 ≤ p,q ≤ 12 (91 ratios), the least n ≥ 1
with τ(n+1)/τ(n) = p/q is in `results964.csv`. The largest least
witness in this range is n = 12,813,632 for 11/7; next are 7/11 at
n = 4,742,144 and 11/10 at n = 2,149,375. Hence every reduced ratio with p,q ≤ 12 already
occurs by n ≤ 12,813,632.

Wider census in the same run (reduced p,q ≤ 100, n ≤ 10^8): 929 of
6,087 ratios occur; by max(p,q) ≤ K: K=13: 113/115 (missing 11/13,
13/11), K=16: 157/159 (same two missing), K=20: 228/255, K=30:
378/555, K=50: 598/1,547, K=100: 929/6,087. A ratio absent by 10^8 is
**not** claimed unattainable — Eberhard's theorem says each occurs
eventually. The obstruction is visible: τ(m) divisible by a prime
r ≥ 11 forces an exponent ≥ r−1 in m, so ratios whose reduced
numerator and denominator both have a large prime factor need very
large n.

## Method

`solve964.c` sieves τ(m) for all m ≤ N+1 by divisor increments
(uint16; τ(m) < 1536 for m ≤ 10^8+1), scans n increasing, reduces
τ(n+1)/τ(n), and records the first n for each reduced p/q with
p,q ≤ 100. Full run: `./solve964 100000000 100` (~10 s).

## Verification

`python3 verify.py` (needs numpy, ~40 s): factors every one of the
929 claimed witnesses by trial division and checks the ratio; then
independently recomputes τ by segmented prime factorisation up to
12,813,633 and confirms all 91 first occurrences for p,q ≤ 12,
including minimality; negative control included.

## Novelty check (2026-12-26)

erdosproblemaday.com/problem/964 lists the problem as proved (Lean),
no submission shown; searches that day located no OEIS sequence for
least n with τ(n+1)/τ(n)=p/q (OEIS searched by the ratio/first-
occurrence description; A000005 is τ itself) and no Zenodo/DataCite
record for #964. This is a dated search, not a priority proof. The
problem is not untouched: it is proved (Eberhard 2025) and
Lean-formalised; only the least-witness table/census is claimed.
