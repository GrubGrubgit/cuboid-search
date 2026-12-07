# cuboid-search — 24/7 AI-guided hunt around the perfect cuboid problem

## Goal in one line
- Use unlimited 24/7 concurrent AI + phone CPU to chip at the perfect cuboid problem; every claimed result machine-verified; live progress page later.

## Done (with proof refs)
- 2026-12-07 L0 recon DONE (docs/L0-recon.md): problem open, bounds cited from
  Wikipedia rev 1363084020, phone bench 200k checks/0.17s (~1.2M/s), 16G free.
  Lanes chosen: A=reducible-instance hunt on cuboid conjectures 1-3 (one hit
  disproves a conjecture), B=parametric almost-perfect families, C=new modular
  obstructions. Direct exhaustive scan ruled OUT (bounds 5e11-9e15 unreachable).
- 2026-12-07 repo seeded (this commit). Constitution copied byte-exact from
  6cyb8gl8ow/CONSTITUTION.md (same text adopted 2026-12-07).

## Next
- L1 verified kernel (pure-stdlib Python): cuboid checker + polynomial
  irreducibility tester (rational-root + mod-p Berlekamp), validated on known
  instances incl. Euler brick (240,252,275). No sweep until kernel gate green.

## Blockers
- None.

## Key decisions
- 2026-12-07 user delegated the pick ("you are the ai agent that will be doing
  this"): agent chose perfect cuboid over dead-language workbench (verifiable
  wins, phone-feasible lanes, no crank risk) and Lean formalization (heavy,
  slow). User retains veto + map approval (constitution 7); proceeding on
  delegated authority, will stop on objection.
- 2026-12-07 project folder cuboid-search (no generator yet; dashboard generator
  comes at L4). 6cyb8gl8ow stays parked.

## L1 DONE 2026-12-07 (proven, commit d876272)
- Kernel: src/kernel/cuboid.py (checks + known obstructions) + poly.py
  (Fp arithmetic, Cantor-Zassenhaus, symmetric Hensel lift, classify).
- Gate tests/test_l1.py: 17/17 PASS, EXIT 0 (docs/L1-evidence.log). Bugs found
  and fixed by the gate: zero-derivative mod p, gcd(0,b), DDF zero-gcd,
  Hensel correction formula ((E-AG)/H, not (E-AH)/G).
- Sweep throughput: ~225 instances/s (degree-8, 4 primes) on this phone.
- Next: L2 checkpointed 24/7 sweep harness.

## L2 DONE 2026-12-07 (proven)
- Sweep src/sweep.py: resume-safe by construction (done-set reloaded from
  jsonl, single write+fsync per row, state display-only).
- Gate tests/test_l2.py: SIGKILL mid-run -> rerun -> rows 1..14 exactly once,
  64/64 coverage, state next_a=15. EXIT 0.
- Lane A live: P_au coprime a<u<=2a. Reducible HITs print loudly + full proof.

## L3 first blood 2026-12-07 (proven at residue level, novelty unverified)
- Lane C reproduced the 7/19/17 rules exactly (calibration) and killed two
  false discoveries (49 = trivial lifting; 23/31 = universal zero-edge lemma).
- Candidate lemma-125: (0,0,1) residues extend iff s != x^2 mod 125; stuck keys
  exactly (25,25),(100,100) with v5(g^2)=1. Gate tests/test_125.py EXIT 0.
  Docs: docs/lemma-125.md + docs/lanes.md. Literature check still open.
- Lane A sweep still running (PID 18680); no reducible hits so far.

## L2 extended 2026-12-07 (proven)
- sweep.py generalized: lanes A (P_au), Q (Q_pq), T (P_abu, parked: triples).
- Gate 12/12 incl. lane-Q smoke + resume-no-dup (tests/test_l2.py EXIT 0).
- Lane A live (12 primes); lane Q launching (8 primes, cheaper per instance).
- Lane A note: ~1.6 s/instance at a~40, slowing as coeffs grow; amax 5000 is a
  multi-week run at this curve -- acceptable for 24/7, will retune if needed.

## L2 all lanes green 2026-12-07 (proven, 16/16 incl. lane T)
- Lane T (P_abu triples, conjecture 3) smoke: 4 rows, 9 triples exact coverage.
- Live: A (12 primes), Q (8 primes), T launching (6 primes, amax 40).

## L4 DONE 2026-12-07 (proven: 3 cards render, snapshot timestamp live, shot verified)
- Dashboard generator live in workspace (6cyb8gl8ow index.html + src/data/summary.json).
- Sync path: src/summary.py -> ~/cuboid-summary.json -> __tdBox.read (base64) ->
  execute_js worker (atob, workspace fs) -> src/data/summary.json. Manual per sync;
  page shows snapshot age honestly. Re-sync: rerun summary.py, cp, bridge, refresh.
- Shot: workspace scratch/shots/dashboard.png (3 cards, no errors).

## Retune 2026-12-07 (proven, deployed, committed)
- Kernel: poly.classify gains max_subsets (budgeted Hensel, smallest-degree
  first); sweep.py gains --max-subsets, records subset_cap per row.
  Gates: test_l1 17/17, test_l2 16/16, test_125 all EXIT 0 after patch.
- Lane A: amax 5000 -> 300 (feasibility math above), cap 6, resumed at a=49.
- Lane Q: PARKED (kill-safe, data kept). Lane T: restarted amax 40 cap 6.

## Lemmas 2026-12-07: 343-(1,1,1) stuck (8232/8232 + human proof), 169-coprime (210912, G==0 mod 13; human proof open). Gates green. Novelty open.

## H11/H12 2026-12-07: T amax->20 (doubling curve); lemma-169 HUMAN PROOF (orbit argument).

## H12b/H13 2026-12-07: lemma-343-coprime doc; Asiryan program catalogued; lanes stand.

## H14 2026-12-07: half-degree prefilter deployed (gate green); F-complete path pending audit.
