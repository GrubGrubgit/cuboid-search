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

- H8 prime-power extension scan: OPEN (launched 2026-12-07). laneC.py --mods
  81,169,243,343 (3^4, 13^2, 3^5, 7^3) in background (logs/laneC-pp.log). Rationale:
  lemma-125 came from 5^3; the (0,0,1)-style 5-adic analysis may generalize to
  other prime powers. 125-run is the calibration (must reproduce the 12000-key gap).
  343^3 = 40M triples is the heavy one (~10-20 min est.); rest are minutes.
  Results to be classified into lanes.md on completion (proven/dead per mod).

- H8 scan RESULTS (logs/laneC-pp.log, 2026-12-07):
  m=81 (3^4): euler 70713 = perfect 70713. NO gap. DEAD.
  m=243 (3^5): euler 1684719 = perfect 1684719. NO gap. DEAD.
  m=169 (13^2): euler 620737, perfect 426049, STUCK 194688 -- ALL in valuation
    pattern (0,0,0) (no edge divisible by 13); every 13-divisible pattern extends
    fully (stuck=0). Single-div key spaces pure-extend. Analysis: stage-1 done
    (analyzer ~/analyze169.py); the (0,0,0) coprime-class structure is the open
    question (no distinguished divisible edge; needs a symmetric key).
  m=343 (7^3): euler 8166487, perfect 5334679, STUCK 2831808. CANDIDATE.
    Stage-1 report:
m=343 euler=8166487 stuck=2831808 (78.6s)
== euler by valuation-pattern (top 12) ==
  pat=(0, 0, 1) euler=3704526 stuck=0
  pat=(0, 0, 0) euler=2910895 stuck=2823576
  pat=(0, 0, 2) euler=529218 stuck=0
  pat=(0, 1, 1) euler=520380 stuck=0
  pat=(0, 1, 2) euler=446040 stuck=0
  pat=(0, 2, 2) euler=31860 stuck=0
  pat=(1, 1, 2) euler=10584 stuck=0
  pat=(1, 1, 1) euler=8232 stuck=8232
  pat=(1, 2, 2) euler=4536 stuck=0
  pat=(2, 2, 2) euler=216 stuck=0
== stuck patterns (top 12) ==
  pat=(0, 0, 0) stuck=2823576 euler=2910895
  pat=(1, 1, 1) stuck=8232 euler=8232
pat=(0, 0, 1) keys=444 pure_ext=444 pure_stuck=0 MIXED=0
    s=0 x2=49 ext=42 stuck=0 s==x2?False
    s=0 x2=196 ext=42 stuck=0 s==x2?False
    s=0 x2=98 ext=42 stuck=0 s==x2?False
    s=1 x2=49 ext=8400 stuck=0 s==x2?False
    s=1 x2=196 ext=8400 stuck=0 s==x2?False
    s=1 x2=98 ext=8400 stuck=0 s==x2?False
    s=4 x2=49 ext=8400 stuck=0 s==x2?False
    s=4 x2=196 ext=8400 stuck=0 s==x2?False
    s=4 x2=98 ext=8400 stuck=0 s==x2?False
    s=9 x2=49 ext=8400 stuck=0 s==x2?False
pat=(0, 0, 2) keys=148 pure_ext=148 pure_stuck=0 MIXED=0
    s=0 x2=0 ext=18 stuck=0 s==x2?True
    s=1 x2=0 ext=3600 stuck=0 s==x2?False
    s=4 x2=0 ext=3600 stuck=0 s==x2?False
    s=9 x2=0 ext=3600 stuck=0 s==x2?False
    s=16 x2=0 ext=3600 stuck=0 s==x2?False
    s=25 x2=0 ext=3600 stuck=0 s==x2?False
    s=36 x2=0 ext=3600 stuck=0 s==x2?False
    s=64 x2=0 ext=3600 stuck=0 s==x2?False
    s=81 x2=0 ext=3600 stuck=0 s==x2?False
    s=100 x2=0 ext=3600 stuck=0 s==x2?False
- H9 val(0) bug + cleanup (2026-12-07, HONEST RETRACTION of contaminated numbers):
  analyzers used val(0)==0, so residue 0 was misclassified as a unit and
  zero-containing triples polluted the (0,0,0) counts. The 343 '87319 extenders'
  were PHANTOMS (zero-edge triples extend by the universal-trivial zero-edge rule).
  (1,1,1) counts were always clean (val(0)=0 never equals 1). test_125.py had the
  same latent v5 bug (FIXED: v5(0)=9, gate re-run PASS, key sets IDENTICAL).
  169 zero-containing Euler triples: 409825 (0 stuck) -- the contamination, now excised.
  125 clean population: n=36000 extend=24000 stuck=12000 (was: n=48060 with zero pollution).
  CLEAN verdicts: 343 true-coprime euler=2823576 extend=0 stuck=2823576 (descent theorem holds);
  169 true-coprime euler=210912 extend=16224 stuck=194688 (G0mod13 split: u==0 extends).
  mod-7 nonzero-squares cube: euler=3 stuck=3 (all-equal-squares proof confirmed by exhaustion).

- H10 two prime-power lemmas PROVEN at residue level (2026-12-07, gates green):
  (a) lemma-343-(1,1,1): 8232/8232 stuck, WITH human reduction proof (mod-7
  all-equal-squares). (b) lemma-169-coprime: 210912 Euler all G==0 mod 13,
  16224 extend exactly the G==0 mod 169 ones (mod-13 fact residue-proven, human
  proof open). Both novelty-UNVERIFIED. The val(0) bug is fixed everywhere that
  mattered; zero-edge triples all extend (universal-trivial, 169: 409825/409825).

- H11 lane-T amax 40 -> 20 (2026-12-07): row cost doubling per a (a=13: 349s/78 =
  4.5s/inst; a=14: 603s/69 = 8.7s/inst; was 2.0s at a=10). Extrapolated 15..40 needs
  weeks (Mignotte superlinear on degree-12 triples); 15..20 needs ~40h. Cut documented,
  reversible (rows append; extend later if curve bends). Restarted --amax 20, cap 6,
  resumed at next_a=15; rows 1-14 kept.
- H12 lemma-169 HUMAN PROOF found (2026-12-07): mod-13 nonzero squares {1,3,4,9,10,12};
  pair-sum table (each value has exactly 3 square-sum partners); x4 is a 6-cycle
  automorphism of the partner graph (scaling by a square preserves everything), so WLOG
  A=1: partners {3,9,12}; C must partner both 1 and B: B=3->C=9, B=9->C=3, B=12->none.
  Hence every mod-13 square-Euler triple is a permutation of (1,3,9) (single orbit:
  scalings give (4,10,12)), total 13 = 0 mod 13. The 12-case exhaustion is now
  human-checkable (~10 min by hand). Lemma-169 fully proved (residue + human).

- H13 literature situation (2026-12-07, Asiryan program catalogued from arXiv au:Asiryan):
  P_au claimed FULLY irreducible (2510.07643, Oct 2025: 4+4 via (*)+2/3-adic+EC closure,
  2+6 via divisor/discriminant, regrouping; audit ONGOING -- deep paper, honest about hard
  branches). Q_pq claimed FULLY irreducible (2610.25319, Oct 2026, rank-one Chabauty;
  certificates specified for reproduction; Magma-dependent). P_abu PARTIAL (2611.10012,
  Nov 2026): 54/76 patterns excluded (37 evenness + 17 arithmetic), 22 REMAIN, full
  irreducibility EXPLICITLY OPEN -- lane T hunts exactly the open space. Yelle 2602.00239
  is exploratory (disclaims proof in its own intro; out of scope). Paulsen-West rank gap
  fixed by Asiryan (unconditional); finiteness-in-square-classes explicitly not nonexistence.
  DECISION: lanes keep running (cheap insurance + independent verification); A/Q retire
  only if audits confirm the proofs. Lane T is now the primary hit-hunt lane (22 open
  patterns -- read 2611.10012 for the exact survivor list next).

- H14 half-degree prefilter DEPLOYED (2026-12-07, sound unconditionally): every lane
  poly is even, P(t)=F(t^2); sweep tries classify(F) first (quartic/quintic/sextic,
  cheap), and only a reducible verdict propagates (lifted factors verified by
  multiplication; x^4+4 trap respected: F-irreducible never promotes). Fallback to
  full classify preserves recall exactly. Gate test_l2 green after patch.
  Strategic note (Asiryan 2611.10012 normal form, PENDING audit): their normal form
  gives P-reducible ⟺ F-reducible for P_abu (every factorization has an even piece;
  if P factors, F gets a proper factor). If the audit confirms, full degree-12
  classify can be REPLACED by the sextic check (10-50x cheaper) -- lane T would
  deepen enormously. Same shape may hold for A/Q via their papers.

- H15 P_au audit: 2+6 CORE VERIFIED, CONCLUSION HAS COMPLETENESS GAP (2026-12-07):
  Sec 6 Steps 1-2 (Lemma 4 even-quadratic criterion + discriminant 32D^2q^2 with odd
  2-adic valuation => nonsquare => no integer A0) verified by hand AND sympy
  (form-OK, disc-OK). Step 0 (non-even quadratic regroups to 4+4) sound modulo a
  one-line gcd justification the paper omits (common root of Q2,Q2(-t) forces c=0,
  contradicting D = a^4u^4 > 0). BUT Sec 7/8 overclaim completeness: Prop 3 lists
  only 2+2+4, 2^4, 3+3+2; MISSING (A) every linear-factor pattern (1+7, 1+1+6,
  1+3+4, ...) and (B) 5+3, which does NOT regroup to 2+6 by mere grouping.
  Both repairable with the paper's own tools: (A) (t-c)|P with c!=0 gives
  (t^2-c^2)|P, contradicting Lemma 4 + Cor 3 for all nonzero q; c=0 contradicts
  D>0. (B) 5+3: after (A) the cubic factor is irreducible, and the tau-dichotomy
  forces a 3+3+2 pattern (Prop 3c) or an even cubic (impossible). DECISION: lane A
  keeps running (P_au irreducibility unproven as written); retire A only if a
  repaired version is confirmed. No HITs anywhere; all sweeps undecided-so-far.

- H16 lemma-novelty search (2026-12-07): no prior art found. Local corpus grep for
  169/343/125/obstruction/Hensel: only hit is Sharipov's mod-primes SEARCH SIEVE
  (bit tables mod 11..541 for Q_pq solvability -- a hunt accelerator, not a proved
  prime-power obstruction). Wiki results are all first-degree DIVISIBILITY type
  (edges divisible by 3/4/5/7/11/19; edge-or-diagonal by 13/17/29/37) -- ours are
  prime-power RESIDUE/LIFT obstructions (125/343/169), a different kind of claim.
  arXiv API: "Euler brick"+169 -> 0 hits; "perfect cuboid"+(343|"prime power") -> 0;
  "Euler brick"+(125|Hensel) -> 1 false positive (parametric generator mentioning
  diagonal 125). Status stays novelty-UNVERIFIED (a negative can't be proven), with
  no conflicts found. Note: Q_pq paper's Cor 1/2 (no linear/quadratic factor) shows
  complete irreducibility proofs MUST handle linear patterns -- corroborates H15 gap.

- H17 F-complete for lane T: AUDIT GREEN + MEASURED + IMPLEMENTED (2026-12-07):
  P_abu normal form fully audited (valuations/quadratics/reflection lemmas,
  real-root identity+derivative verified, 2-adic local alternative in all three
  cases incl. gapvals/nonsplit/Wnorm derivations, obligatory factor,
  globalization; sympy-verified: special values, unitcoeffs, Q/RB/H/T ids).
  Consequence P-reducible <=> F-reducible proved from the theorem; holds on the
  lane-T domain (positive pairwise-distinct integers; guards gate-tested).
  MEASUREMENT killed the 10-50x hope: F-cost ~= P-cost (0.9-1.5x; the subset-cap
  search dominates, not degree). But F is MORE decisive (small-a: 6/30 F-decisive
  vs 0/30 P; (15,28,30): F-irreducible in 58s where full-P undecided in 61s).
  Implemented fallback-preserving mapping (F-red => lift+HIT verified by pmul;
  F-irr => P-irr; F-und => full P classify): recall-dominant, cost ~1-2x/row.
  New gate tests/test_fcomplete.py green (agreement zero-contradiction, lift
  round-trips, domain guards, smoke); test_l1/test_l2 still green. Lane T
  restarted on new code (partial row-15 lost, rows 1-14 kept via jsonl).
  H14 strategic note corrected: F-complete value is decisiveness, not speed.

- H18 lemma-625 PROVEN + GATED (2026-12-07): mod-625 [0,0,1]-class lifts cleanly.
  s in {0}+V (11 values) always; extends <=> s==0 or G==0 mod 625 (20 extend
  keys, 90 stuck, 0 mixed, 0 rule-mismatches; tests/test_625.py EXIT 0 over
  ~3.3M Euler lifts). Also SHARPENS lemma-125 (doc refinement appended;
  dashboard statement updated). Stuck set is not just lifts of 125-stuck keys
  ((25,100) flips by level: G=125==0 mod 125 extends, !=0 mod 625 stuck).
  p-concentration scan recorded (13 unique in full concentration). Novelty open.

- H19 P_au candidate REPAIR (2026-12-07, unreviewed, ours not the author's):
  closes the H15 gap with only the paper's own tools.
  (A) Linear factors impossible: (t-c)|P, c!=0 => P(-c)=P(c)=0, so the distinct
  monic primes (t-c),(t+c) both divide P, giving (t^2-c^2)|P -- an even
  quadratic divisor with q=-c^2!=0, contradicting Lemma 4 + Cor 3. c=0 gives
  t|P, contradicting P(0)=D=a^4u^4>0. Hence every irreducible factor has even
  degree >= 2. (Step-0 gcd line: a common root r of non-even monic Q2,Q2(-t)
  forces r=0 hence c=0, but c|D!=0; so Q2(-t)|H6 as claimed.)
  (B) 5+3 impossible: P=F3*G5 monic. By (A) F3 is irreducible; tau(F3) is an
  irreducible cubic dividing tau(P)=P, so tau(F3)|F3 or |G5 (UFD primality).
  Equality tau(F3)=F3 forces F3 odd, i.e. t|F3, contradicting (A). So
  G5=tau(F3)*Q2 (monic division), and P=F3*tau(F3)*Q2 is 3+3+2, excluded by
  Prop 3(c)+Thm 7. (If G5 reducible: linear factor contra (A); quadratic factor
  gives 3+3+2 directly.) With (A)+(B) the pattern inventory is complete and the
  irreducibility conclusion follows. Lane A keeps running; retire only on a
  confirmed repaired version. arXiv 625-novelty query: 0 hits (recorded).
- H20 P_au repair REVIEWED + MACHINE-VERIFIED (2026-12-07, reviewer: agent):
  H19(B) wording CORRECTED: tau(F3)=F3 forces F3 EVEN (not "odd" as written);
  contradiction is degree-parity (an even cubic is impossible: t^3 coefficient
  1 never vanishes). Substance all SOUND: (A) distinct monic prime linears
  multiply (UFD lemma) to t^2-c^2, killed by Lemma 4 + Cor 3 (paper's own,
  H15-verified); c=0 killed by P(0)=D>0 (Remark 3); monic/Gauss + even/monic/
  primitive premises are the paper's own setup (p.1). (B) tau-automorphism +
  primality in Z[t] + monic division all check; G5-reducible sub-case complete
  (no linears => 2+3 split => 3+3+2); G5-irreducible sub-case forces
  tau(F3)|F3, impossible. Step-0 gcd line verified (common root forces r=0,
  c=0, contra c|D!=0). Post-(A) inventory machine-enumerated complete
  (2+6, 5+3, 4+4, 4+2+2, 3+3+2, 2^4 + [8] goal). New gate
  tests/test_pau_repair.py 7/7 PASS EXIT 0 (generic-coefficient sympy).
  STATUS: repair correct modulo the 4+4 core (Thm 3 + (star2) 2-/3-adic
  analysis, audit still ONGOING per H13) -- lane A KEEPS RUNNING; retire only
  on a confirmed repaired version from the author or a completed 4+4 audit.
- H21 P_au 4+4 audit: CORE VERIFIED, ONE REAL GAP (2026-12-07, reviewer: agent).
  Machine-verified (sympy, generic coefficients + finite residue brute force):
  (E) full chain M -> T2-factorization -> (8) -> (star2) (tests/test_pau_44core.py
  E1-E3); Remark-1 cancellation legitimacy (E4, valuation parity); case-(C)
  coefficient system (9)-(12) incl. odd coeffs vanishing (C1), delta=-A0 sign
  elimination (C2), completing-square identity forcing st=0 (C3), (31)
  factorization identity (C4), Lemma-3(iii) + II.2 gcd combinations (C5-C6).
  EC step: E0->E model map x_E = x0+3 EXPLICITLY verified (M1; paper gives no map);
  Delta(E0) = 5184, minimality (M2); torsion EXACTLY the 8 listed points via
  Nagell-Lutz finite enumeration y^2|5184, no Mazur needed (M3); FULL 2-DESCENT
  replacing the paper's Cremona/LMFDB citation: lift identities (M5-M6),
  C_d soluble for d = 1,-1,3,-3 (M7), C'_{-1},C'_{-2} negative-definite (M8),
  C'_2 empty over Q2 in two steps (M9a-c: e-even fails mod 8; M-even forces
  N = 4N1 with reduced equation failing mod 8), rank formula gives r = 0 (M10).
  tests/test_pau_44ec.py 12/12 PASS. MINOR PAPER ERROR: 2(-3,6) = (0,0), not
  (-1,0) as printed (order-4 conclusion unaffected). TRIVIAL PATCH: p=3,d<x
  addendum needs the x=d+1 exclusion line (valuation count kills it).
  REAL GAP: Lemma 2, p=2, x<d branch (lines ~709-742): the "odd part of (31)
  equals +-9D1^2" step is unjustified -- (s-t)(s+t) can carry odd primes (e.g.
  s=5,t=1 gives 24), and the 9/-sign/square distributions across the coprime
  factors are not exhausted (misses 9-swapped and both-negative patterns).
  REPAIR SCAFFOLD (ours, v2 -- v1 withdrawn: the (F-k)(F+k) = 3W^2 split was
  mis-computed, and naive triple-square endgames FAIL because 3 can straddle
  (c,E2), e.g. s=7,t=1 gives gcd(c,E2) = 3 -- this also kills the paper's
  odd-part claim): from (28), U=(m-n)/2,V=(m+n)/2 are coprime of opposite
  parity with UV = 2^{2d-4}D1^2, forcing {U,V} = {r^2, 2^{2d-4}s'^2} (odd part
  is a square; coprimality neutralizes 3 here) and (29) becomes
  k^2 = r^4+34r^2W+W^2 with r odd, W = 2^{2d-4}s'^2. Separately the primitive
  triple (n, 2^{d-1}D1, m) forces D1 = (st)^2 (clean necessary condition).
  Open: close k^2 = r^4+34r^2W+W^2 (found so far: mod-5 forces W/r^2 in {0,1}
  when 5 not dividing rW; sandwich needs W = 1). Concrete finite target. STATUS: 4+4 NOT fully verified as written;
  lane A KEEPS RUNNING. Gates: test_pau_44core 10/10, test_pau_44ec 12/12 green.
# H22 p-inventory (fresh screen 2026-12-07; SUPERSEDES vague lore lines):
# precise defs: Euler triple = all three face sums QR mod m; G = a^2+b^2+c^2;
# extendable[G] = count with G also QR; coprime = not all coords 0 mod m.
# Findings: no prime-level lemma-shaped concentration (every QR occurs as an
# Euler G for all 10 moduli; the "never" lists are exactly occurring non-QR,
# hence automatic). euler-coprime = euler_total - 1 everywhere (only (0,0,0)
# is non-coprime). Real lemma-hunt remains p^2 lifts of (0,0,0)-type classes
# (125/169/625 pattern). Old lore ("3,5,11 coprime-Euler EMPTY", "13 unique
# full concentration at 0", "7,19,31 zero=0") irreproducible under natural
# definitions -- WITHDRAWN, replaced by the table below.
- H23 p^2 [0,0,1]-lift screen: UNIVERSAL EXTENSION (2026-12-07, agent).
  Generalized the 625 screen to p in {7,11,13,17,19,29,31,37}:
  base = mod-p Euler triples with two units + one 0; all p^3 lifts to mod p^2
  kept iff Euler; extension = G a QR mod p^2. Result in EVERY case: stuck = 0,
  mixed = 0 -- every Euler lift extends (p=29: 24.7M lifts; p=31: 37.5M; p=37: 87.8M).
  So the 625 stuck-structure is SPECIAL to p = 5 (not a general p^2
  phenomenon); the 625-rule fails maximally elsewhere (rule-viol = all lifts,
  since its s==0/G==0 condition never fires). No new prime-power lemma from
  this family for p >= 7. Screen script scratch/screen_plift.py (kept in
  workspace; device copy ~/screen_plift.py).
- Row-15 milestone (F-complete validation, 2026-12-07): lane-T row a=15 on new
  code: tested=92, irreducible=8, undecided=84, hits=0 in 3898s. FIRST EVER
  half-degree-irreducible verdicts (old code: 0 decisives in small-a trials);
  confirms H17 measurement live (F-irr fires where P-und). L4 dashboard
  re-synced (T 15 rows/479 tested/8 irr) + screenshot verified.
  Full table (base mod-p Euler [0,0,1] triples / Euler lifts mod p^2 /
  extend / extkeys; stuck = mixed = 0 throughout):
  7: 36 / 12348 / 12348 / 168; 11: 120 / 159720 / 159720 / 1265;
  13: 216 / 328536 / 328536 / 2185; 17: 384 / 1442688 / 1442688 / 7209;
  19: 432 / 2963088 / 2963088 / 13167; 29: 1176 / 24725400 / 24725400 / 71457;
  31: 1260 / 37536660 / 37536660 / 101370;
  37: 1944 / 87824088 / 87824088 / 198469.
- H24 F-complete keeps delivering + p^3 universal extension (2026-12-07).
  Lane-T row a=16: tested=91, irreducible=6, undecided=85, hits=0 (5665s);
  cumulative F-irr = 14/570. Dashboard re-synced (2026-12-07T07:56:58Z:
  A 73 rows/1660, T 16/570/14irr) + shot verified. p^3 [0,0,1]-lifts:
  p=7: base 10584 mod-49 triples -> 3.63M Euler lifts mod 343, ALL extend;
  p=11: base 145200 mod-121 triples -> 193.3M Euler lifts mod 1331, ALL
  extend (stuck=mixed=0). Universal extension persists at p^3 for 7,11;
  p=13 screen running (base 303264 mod-169 triples, ~666M lift iterations).
  p=5 remains the SOLE structured case (125/625). i5-key artifact verified
  behaviorally inert: fixed-key reruns reproduce all p^2 tallies exactly.
- H25 NEW prime-power obstruction CANDIDATE at mod 2197 (2026-12-07).
  plift3 p=13: base 303264 mod-169 [0,0,1] Euler triples -> 654.9M Euler
  lifts mod 2197: extend 649.2M, STUCK KEYS = 18, MIXED = 0. First
  non-universal [0,0,1]-lift outside p = 5: keys perfectly separate
  extend/stuck (no mixing), but the 625-rule (extends iff s==0 or G==0)
  does NOT fit here (645M viol). Key-capture rerun launched
  (~/screen_plift3b.py -> plift3b_13.json, ~45 min) to dump the 18 stuck
  keys and fit the true biconditional; gate to follow. If the rule is clean,
  this becomes lemma-2197 (computationally proven, novelty open).
  p = 5 remains special at level 2; p = 13 is the first structured case
  at level 3 (7, 11 universal at level 3: 3.63M / 193.3M lifts, all extend).
- H26 lemma-2197 GATED (mod-2197 [0,0,1]-lift obstruction, p=13; 2026-12-07).
- Harvest `screen_plift3d.py`: 303264 mod-169 [0,0,1] base -> 654.9M Euler
  lifts mod 2197: extend 649.2M, exactly 18 stuck keys, mixed 0
  (artifact `plift3d_13.json`, md5 326bce035fdbedc940006ebeb8b6fca9). All 18 keys surfaced in first
  20k base triples (heavy keys appear early).
- Stuck keys (s,t): (1690,169),(676,169),(169,169),(507,676),(676,676),
  (169,676),(1690,1521),(2028,1521),(1521,1521),(507,507),(676,507),
  (2028,507),(507,2028),(2028,2028),(1521,2028),(1690,1690),(169,1690),
  (1521,1690).
- Rule (biconditional): t=169t' always (v=1 coord); stuck IFF 169|s AND
  (s/169)(t/169)^-1 mod 13 in {1,4,10}. s',t' range over all nonzero QR mod 13,
  3 s'-values per t', ratio set identical in all 6 groups; G/169 always non-QR.
- Gate `tests/test_2197.py plift3d_13.json` EXIT 0 (counts + set equality +
  ratio rule + independent in-test re-enumeration of every 503rd base triple,
  ~1.3M lifts, both directions). Doc `docs/lemma-2197.md`.
- Human proof OPEN. p=13 = first structured case at level 3 (7, 11 universal;
  p=5 special at level 2). Cubic-character explanation suspected (13 = 1 mod 3).
- H27 Lemma-2 2-adic gap CLOSED, P_au 4+4 repair COMPLETE (2026-12-07).
  Repair v2 replaces paper Step 5: (28) -> U,V coprime split ->
  k^2=r^4+34r^2W+W^2 (W square). Quartic <-> E1: y^2=x^3+40x^2+144x
  (exact model, disc 2^18*3^4). Full 2-descent: Selmer killed mod 16
  (E1 d=±2,±6), mod 3 (E1' d=2), sum-of-squares (E1' d=-1,-2 neg-def);
  rank 0, torsion exactly 8 (#E1(F5)=8). Preimages force quartic X in
  {0,±1}, contradicting r odd / c even. Gate tests/test_lemma2_2adic.py
  EXIT 0 (40/40): also covers Steps 1-3, p=2 (B),(C),x=d+1,x=d, p>=3
  d>x,d=x, and the p=3,d<x patch (x=2d+1 via h-clearing + mod-9 both
  signs; paper assumed p>=5). Small search r<=3000 odd, c<=3000 even:
  no solutions (corroboration). Lemma 2 HOLDS all cases; P_au 4+4 fully
  machine-checked (paper as printed still has the gap; ours is repaired).
  Human proofs of lemma-625/343-coprime/2197 remain open.
- H29 lemma-625 HUMAN-PROVED (2026-12-07): the roadmap's "remaining work"
  dissolves. s-shape comes from Euler condition #1 alone (s QR -> 25|s by v5
  parity, s/25 QR-or-0 by y=5z descent); t-shape is trivial (v=1 -> t=25u^2);
  mod-25 sum fact (no two unit-QRs sum to a unit-QR; hand form: divide by z to
  get x'+y'=1, 10 checks) plus Hensel descent (25m QR iff m QR-or-0) yields
  extends iff s==0 or G==0 on all 110 keys. Same shape re-proves mod-125 via
  QR_5. Scoped: pair-statement need not hold at 5^k k>=4 (26 is QR mod 125).
  Proof in docs/lemma-625.md (H29 section); gate tests/test_625_human.py
  EXIT 0 (instant, F1..F4 + mod-5 analogue); test_625.py enumeration retained
  as corroboration. Novelty still unverified.
- H30 lemma-2197 HUMAN-PROVED (2026-12-07): same shape as H29. s-shape from
  Euler #1 alone (s QR -> 169|s or s=169s' with s' QR-or-0); t-shape trivial;
  169-not|s case extends by unit Hensel (G=s mod 169, all 2028 units checked);
  169|s case reduces to r+1 QR-ness with r=s'/t' in QR_13 (6 values):
  {3->4, 9->10, 12->0} extend, {1->2, 4->5, 10->11} stuck -- the "magic set"
  {1,4,10} is just {r QR : r+1 non-QR}, no cubic character involved (H26
  sign-choice/cube numerology was coincidence). Proof in docs/lemma-2197.md
  (H30 section); gate tests/test_2197_human.py EXIT 0 (F1..F4, 2028-unit
  Hensel, 18 keys agree); test_2197.py enumeration retained as corroboration.
  Novelty still unverified. All prime-power residue lemmas (125/625,
  343-(1,1,1), 169-coprime, 2197) now have human proofs.
- Ops (2026-12-07): all device procs found dead incl both sweepers (only sshd/bridge left; likely app-level kill). No data lost: jsonl intact, resume logic restarted row A-78 and row T-18 fresh. Relaunched detached (A pid 28671, T pid 28690, PPID 1, logs appended).
- Ops cont: second wipe killed both relaunched sweepers after row A-78 (no traceback; memguard log shows swap distress but only STOP/CONT of other agents heavy procs, never kill; likely LMK/app kill). jsonl intact (verified parse). Relaunched again detached (A pid 18580, T pid 18595, PPID 1). Rows still accumulate across kills; T row 18 keeps restarting (~8h recompute at risk each wipe).
- H31 GENERAL p^3 THEOREM (2026-12-07): H29 and H30 are one theorem. For odd p,
  [0,0,1]-lifts mod p^3: t = p^2 t' always; p^2-not|s extends by unit Hensel;
  p^2|s reduces to r+1 QR-ness with r = s'/t'. Dichotomy: p == 3 mod 4 gives
  universal extension occurrence-free (s == 0 mod p needs -1 QR) -- explains
  H23/H24 with no new computation; p == 1 mod 4 structured with stuck sets
  5:{1}, 13:{1,4,10}, 17:{2,4,9,13}, 29:{1,7,9,13,16,20,25} (conditional on
  p^2|s occurrence; witnessed for 5, 13). Predicts 17^3 pattern (screen not
  run). Proof in docs/lemma-p3-general.md; gate tests/test_p3_general.py
  EXIT 0 (7 primes, dichotomy, tables, 18-key witness; instant). Pair-statement
  need not lift to p^4. Novelty unverified.
- H32 17^3 prediction CONFIRMED (2026-12-07): targeted screen (all 289^3 base
  triples scanned; 26112 s==0 bases fully lifted = 67.9M Euler lifts; 3000 NS
  bases spot-sampled = 14.7M lifts, 0 stuck). Stuck keys exactly 32
  (8 t'-values x predicted ratios {2,4,9,13}); ratios match; 0 violations;
  uniform key weights. Script scratch/screen_plift3_17.py (resume-safe, kept
  in workspace); artifact session-home plift3_17.json. H31's predicted pattern
  confirmed; the rule itself needed no enumeration.
- Novelty sweep #2 (2026-12-07, arXiv API): "perfect cuboid"+Hensel/prime-power
  = 0 hits; "Euler brick"+residue/Hensel/obstruction = 2 hits, both Peschmann
  (elliptic-quotient and exponent-one-blocker machinery -- different kind of
  obstruction, no overlap). Asiryan 12 entries reviewed: 2510.07643v2 abstract
  unchanged (our gap/repair standing); NEW 2510.11768v4 (Nov 2026) claims full
  P_au irreducibility via Q(sqrt2) + rank-0 EC (independent route, see audit);
  2609.38650v2 (Dec 2026) finiteness/density (no overlap). Novelty still clean.
- 11768v4 mini-audit (2026-12-07): K-irreducibility chain complete modulo Magma
  computations (discriminant -> C(Q) rank-0/torsion-8 + evenness Remark 3);
  S7 UFD step terse but fillable (degree x K-split case analysis all die in
  1-2 lines given monicity, gcd=1, H+- not in Q[t]). Verdict: plausibly
  complete, Magma-dependent rank claim unreproduced by us -- lane A KEEPS
  RUNNING (cheap insurance). Retire A only after independent EC recomputation.

- H33 (2026-12-07): 11768v4 rank-0 REPRODUCED without Magma -- full 2-descent
  (docs/lemma-11768-rank0.md): B=1 kills E' side (C'_-1 dead mod 3), negatives
  die over R, {1,2,3,6} exhibited via (9,0),(8,0),(12,12),(6,6); rank formula
  gives r=0. Gate tests/test_11768_rank0.py EXIT 0 (15 checks) + torsion gate
  re-green. Last black-box link gone; lane A still RUNNING (insurance kept).

- H34 (2026-12-07): lane A RETIRED by user order. Trigger condition met (H33:
  11768v4 chain fully independent + own 4+4 repair complete), so the insurance
  sweep ends at row 88 (2368 tested, 0 irr, 0 hits). Final state preserved in
  progress/laneA.jsonl + laneA.state; sweeper SIGKILLed, lane T continues.

- H35+H36 (2026-12-07): 11768v4 audit CLOSED. H35 fills the S7 UFD step
  (docs/lemma-11768-S7-descent.md: monic-subproduct descent lemma, Lemma 1
  product/conjugacy/non-rationality + Lemma 2 resultants; gate 18 checks).
  H36 verifies every computable number in the C->E chain
  (docs/lemma-11768-isom.md: I, J, E0, linear change, discriminants,
  j = 1556068/81 both sides, six C(Q) points, 2+6 = 8 count; gate 17
  checks). Only phi's abstract existence (textbook adjunction) is cited.

- H37 (2026-12-07): 25319v2 audit MAPPED (docs/audit-25319v2.md). Gated:
  C->C0 iso, disc, h factor, C(F3), C(Q) points, P_s values, identity (26);
  gate 12 checks green. Rank bound + Coleman integrals stay Magma-certified.
  Lane Q NOT retired -- keeps sweeping.

- H38 (2026-12-07): 19^3 prediction CONFIRMED (universal, p == 3 mod 4).
  2.8M base triples mod 361 scanned: S0 class EMPTY (no [0,0,1]-Euler base
  with s == 0 mod 361 exists at all); 3000-base NS spot sample, 20.6M lifts,
  0 stuck, 0 viol, ratio_status no-occurrence. Artifact session-home
  plift3_19.json; script scratch/screen_plift3_19.py.

- H39 (2026-12-07): 23^3 universal CONFIRMED (same shape as 19^3).
  7.7M base triples mod 529 scanned: S0 class EMPTY; 3000-base NS sample,
  36.5M lifts, 0 stuck, 0 viol, ratio_status no-occurrence.
  Artifact session-home plift3_23.json; script screen_plift3_23.py (workspace scratch/).

- H40 (2026-12-07): unified lift-rules note (docs/lift-rules.md): 625 +
  2197 + p^3 theorem + dichotomy + confirmations + novelty assessment
  (arXiv/keyword sweeps + full-text scans of 2 closest papers: no prior
  art found; caveats noted). Plausibly new; publication needs human.
