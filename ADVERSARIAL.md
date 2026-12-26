# Adversarial self-audit — #964 (depth 2/2, no independent reviewer)

- Off-by-one: ratio is τ(n+1)/τ(n), n≥1; n=1 gives 2/1 (table: 2,1,1).
  Sieve covers m≤N+1 so τ(N+1) is exact; scan is increasing, so first
  record is least n. Verifier recomputes minimality for p,q≤12 by a
  different algorithm (segmented factorisation vs divisor increments).
- Reduction: p/q stored reduced via gcd(τ(n+1),τ(n)); verifier
  re-derives (p,q) from factored τ values for all 929 witnesses.
- Overflow: τ(m)≤1536 for m≤10^8+1 « 65535 (uint16). Claim range is
  exactly the run N=10^8; larger N would need rechecking this bound.
- Missing ratios (e.g. 11/13 by 10^8) are reported as absent-by-10^8
  only; Eberhard guarantees eventual occurrence. No density or
  unattainability claim is made.
- Novelty: dated searches 2026-12-26 only (OEIS by description,
  Zenodo/DataCite by problem number, erdosproblemaday page). A table
  in Eberhard's paper or elsewhere not indexed by those searches
  would reduce this to independent confirmation; wording says so.
- Headline depends on the 11/7 witness n=12,813,632 being first;
  that is inside the independently recomputed range.
