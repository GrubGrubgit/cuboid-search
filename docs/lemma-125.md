# Candidate lemma: a 125-level refinement of the 5-rule (2026-12-07)

## Status: computationally proven at residue level; NOVELTY UNVERIFIED
Do not publish or claim novelty until checked against Rathbun/Roberts/Sh Spohn literature.

## Statement (residue level, proven by exhaustion in tests/test_125.py)
Let (a,b,c) be residues mod 125 with exact 5-adic pattern (0,0,1) (exactly one
edge divisible by 5, not by 25) satisfying the three Euler face conditions
(each pairwise sum of squares is a quadratic residue mod 125).
Let x be the 5-divisible edge and s the sum of squares of the other two.
Then: the triple extends to a perfect residue (a^2+b^2+c^2 a square mod 125)
IF AND ONLY IF s != x^2 (mod 125).
The stuck keys are exactly (s,x^2) = (25,25) and (100,100): 12000 residues;
104 extend keys cover the other 36060. Zero mixed keys (n = 48060).

## Human-readable half (stuck direction)
s, x^2 in {25, 100} with s = x^2 gives g^2 = s + x^2 in {50, 75} mod 125,
both of 5-adic valuation exactly 1 (odd) -- hence quadratic non-residues.
No Euler triple reducing to a stuck key can be perfect.

## Integer corollary
Any Euler brick with 5-adic pattern (0,0,1) whose mod-125 reduction has
s == x^2 (mod 125) is not a perfect cuboid. Rules out 25% of the (0,0,1)
residue class (12000/48060).


## Novelty check 2026-12-07 (surveyed, NOT exhaustive)
Searched: Wikipedia Euler-brick/perfect-cuboid refs; arXiv ti:cuboid (141 titles,
skimmed); Sharipov program (23 papers, 2 full texts: 1108.5348 irreducibility,
1601.00636 mod-primes sieve). The sieve runs over PRIMES 11..541 testing single
equation solvability mod r -- prime-power relational conditions (125, s vs x^2)
are outside its scope. The classical modular list is all single-divisor rules.
Not individually checked: Korec I/II, Spohn, Roberts, Stoll-Testa, Butler search,
Kraitchik tables, Rathbun full text. Verdict: NOT FOUND in surveyed literature;
novelty still unproven. Next: check Rathbun table text + Stoll-Testa if reachable.

## Evidence
- tests/test_125.py EXIT 0 (this file is the proof; rerun it).
- Discovery trail: laneC scans (docs) -> mod-125 gap 12000 -> valuation split
  -> key separation 104/2/0 -> valuation argument.
- Calibration: the same machinery reproduces the 7-rule (mod 7, exact), the
  19-rule (mod 19, exact), the 17-rule (mod 17, pool incl. face/g^2, exact),
  and the trivial universal lemma (zero edge mod m always extends, since
  g^2 then equals a required-square face diagonal).

## Novelty check 2026-12-07, round 2 (still NOT exhaustive; novelty unproven)
- Rathbun "The Integer Cuboid Table" (arXiv:1705.05929, full ar5iv text read):
  ruled OUT as a source -- it is a computational table paper (Py/F/G tables);
  the single "modulo" occurrence is search-pruning, no residue lemmas of any kind.
- Stoll-Testa "The surface parametrizing cuboids" (arXiv:1009.0388, full ar5iv
  text read): ruled OUT -- K3 surfaces, Picard lattices, Brauer-Manin
  obstruction; no prime-power residue analysis anywhere (no "125", no modular
  obstruction content; only "modulo 2" of a canonical class and "modulo Aut(S)").
- Sharipov program title survey (au:Sharipov AND ti:cuboid, 23 titles): no
  prime-power or relational-modular titles; the only modular-sieve entry is
  1601.00636 (primes 11-541, already surveyed as out-of-scope: single-equation
  solvability mod r, not prime-power relational conditions).
- Wikipedia perfect-cuboid constraint list (the complete documented classical
  list): EVERY item is a single-divisor/parity condition (3, 4, 9, 5, 7, 11, 13,
  17, 19, 29, 37, 16-parity, Korec prime-power/semiprime + 1-mod-4 on the space
  diagonal). None conditions on 125; none is relational (s vs x^2). Our lemma is
  outside this entire list's shape: a prime-power (5^3) relational refinement.
- Still unpulled: Korec full text (bounds papers, different topic), Spohn tables,
  Roberts 2010 Gazette note (3pp; guessed austms URL 404s; scope suggests it is
  subsumed by the classical list above).
- Verdict unchanged: NOT FOUND anywhere surveyed; novelty still unproven.

### Correction 2026-12-07 (val(0) bug fixed)
The discovery-time counts (n=48060, 104 extend keys) included zero-containing
triples via a val(0)==0 misclassification. Clean population (true (0,0,1), v5(0)=9):
n=36000, extend=24000, stuck=12000; extend keys: 4; stuck keys: exactly {(25,25),(100,100)};
zero mixed keys. tests/test_125.py (fixed) is the proof; rerun it. The lemma stands,
sharper than first reported.

## Refinement (2026-12-07, via lemma-625 analysis)
The "iff s != x^2" above is loose: s=0 (a square) extends, and V-squares
with s+t==0 mod 125 extend. Sharp rule at both levels: extends <=> s==0
or G==0 mod 5^k. See docs/lemma-625.md. Enumeration behind this doc unchanged.
