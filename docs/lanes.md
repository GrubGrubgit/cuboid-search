# Hypothesis ledger (L3 AI loop: propose -> machine-check -> proven/dead)
- H1 mod-7 gap == known 7-rule: PROVEN reproduction (exact biconditional).
- H2 mod-19 gap == known 19-rule: PROVEN reproduction (487/487, 0 stuck w/ edge).
- H3 mod-17 gap == known 17-rule: PROVEN reproduction (817/817 pool-explained).
- H4 mod-49 gap is new: DEAD (trivial lifting: edge 0 mod 7 -> square 0 mod 49).
- H5 mod-23/31 gaps are new rules: OPEN, weakened (zero-edge sufficiency is
  universal-trivial; 352/1080 edgeless extenders share no face-zero; no simple
  characterization found; likely no clean rule).
- H6 mod-125 gap refines 5-rule: CANDIDATE LEMMA (docs/lemma-125.md), proven at
  residue level, novelty unverified.

- H7 budgeted-Hensel retune: PROVEN (all 3 gates green after patch) + DEPLOYED.
  Evidence: factor-mod-p step 0.12-0.17s vs full classify 2-9s/instance at a~47;
  subset counts per instance across all primes: A=38, Q=84, T=60. Cap 6/prime
  (smallest-degree-first) ~2x cheaper on A, SOUND: only reducible-hit recall is
  affected, undecided stays honest, irreducible witness untouched.
  Feasibility: A amax 5000 (~7.5M instances, superlinear cost from Mignotte
  bound growth log10B=16 at a=47) infeasible by ~4 orders of magnitude -> amax
  300 (~27k instances, hours-days). Q PARKED (21s/instance already at a=5;
  coeffs carry (pq)^10, infeasible beyond tiny a; rows/data kept in
  progress/laneQ.jsonl). T kept at amax 40 (0.3s/instance at a=10, ~10k
  instances total, curve watched). Mixed budgets auditable per row: rows 1-48
  subset_cap=null, rows 49+ subset_cap=6.
