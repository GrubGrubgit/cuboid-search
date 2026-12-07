
# Lemma-169-coprime: G == 0 mod 13; extends iff G == 0 mod 169 (2026-12-07, residue-PROVEN, novelty UNVERIFIED)
Every mod-169 Euler residue with all edges coprime to 13 has g^2 == 0 mod 13,
and extends iff g^2 == 0 mod 169 (i.e. valuation >= 2; v(g^2)=1 never occurs here).
Evidence: tests/test_169_coprime.py EXIT 0 (mod-13 cube: all Euler have total 0;
169 cube: 210912 Euler, all G==0 mod 13, 16224 extend exactly the G==0 mod 169 ones).
Human proof of the mod-13 combinatorial fact is OPEN (residue proof by 216-case
exhaustion stands). The extend<=G==0 direction is valuation-triviality.
Status: proven at residue level. Novelty unchecked.

## Human proof of the mod-13 fact (2026-12-07)
Nonzero squares mod 13: {1,3,4,9,10,12}. Pair-sum table (A -> partners B with
A+B a square incl. 0): 1->{3,9,12}, 3->{1,9,10}, 4->{9,10,12}, 9->{1,3,4},
10->{3,4,12}, 12->{1,4,10} (36 sums, hand-checkable). Scaling by 4 permutes the
six values as the 6-cycle (1 4 3 12 9 10) and preserves square-ness of sums, so the
partner graph is vertex-transitive: assume A=1. Then B in {3,9,12} and C must
partner both 1 and B: B=3 gives C=9 (1+9=10, 3+9=12 both squares); B=9 gives C=3;
B=12 gives nothing ({3,9,12} cap {1,4,10} is empty). So (A,B,C) permutes (1,3,9),
total 1+3+9=13 = 0. The 12 Euler triples are this orbit under square-scalings
(x4 gives (4,10,12)) and permutations. QED.
