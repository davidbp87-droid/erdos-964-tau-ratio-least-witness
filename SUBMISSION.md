# Submission — Erdős problem #964

- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-26
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-964-tau-ratio-least-witness
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

Finite computational partial result for Erdős problem #964 (is
τ(n+1)/τ(n) dense in (0,∞)? — proved by Eberhard, 2025, who showed
every positive rational occurs). This package does **not** solve the
problem and claims no prize; it gives least witnesses.

## Claim

Exhaustive sieve to n ≤ 10^8 (`results964.csv`):

- For all 91 reduced ratios p/q with 1 ≤ p,q ≤ 12, the least n with
  τ(n+1)/τ(n) = p/q is tabulated; the largest such least n is
  12,813,632, at p/q = 11/7. So every reduced ratio with p,q ≤ 12
  occurs by n ≤ 12,813,632.
- Census for reduced p,q ≤ 100 by n ≤ 10^8: 929 of 6,087 ratios
  occur (K=16: 157/159, missing only 11/13 and 13/11; K=20: 228/255;
  K=30: 378/555). Absence by 10^8 is not unattainability.

## How to check

    ./run.sh          # compile, rerun sieve to 10^8, verify
    python3 verify.py # factor-check 929 witnesses + independent
                      # segmented-factorisation recomputation of all
                      # 91 first occurrences (p,q<=12), negative control

Novelty check 2026-12-26: erdosproblemaday #964 proved (Lean), no
submission shown; no OEIS least-witness sequence for this ratio and
no December-2026 Zenodo/DataCite record for #964 located in dated
searches that day — a dated search, not a priority proof. Strict
"untouched" does not hold (Eberhard 2025); only the table is claimed.
