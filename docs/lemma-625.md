# Lemma-625: lifted [0,0,1] rule — extends iff s=0 or G==0 (2026-12-07, residue-PROVEN, novelty UNVERIFIED)

Lift of lemma-125 to mod 625. Class: mod-625 Euler residues with v5-pattern
exactly [0,0,1] (one edge v5=1, two units). Let s = sum of the two unit-edge
squares, t = square of the v5=1 edge, G = s+t = total. Let
V = {25,100,150,225,275,350,400,475,525,600} = 25*(unit squares mod 25).

Findings (exhaustive: all 36000 mod-125 class triples x all 125 lifts = 4.5M
lift checks; 3300000 Euler lifts, 600000 extend; screen_625.py + analyze_625.py):
- s takes only 11 values: {0} union V. t always in V. 110 distinct keys.
- Status is a well-defined function of key (0 mixed keys).
- extends <=> s == 0 OR (s+t) % 625 == 0 (i.e. G == 0 mod 625).
  20 extend keys: (0,t) x10 + complementary (s,625-s) x10. 90 stuck keys.
- REFINES lemma-125: the 125 doc stated "extends iff s != x^2", which is loose
  (s=0 is a square and extends; V-squares with s+t==0 extend). The sharp rule at
  BOTH levels is extends <=> s=0 or G==0 mod 5^k (k=2: (25,100): G=125==0 ext;
  (25,25): G=50 stuck; k=3 verified above). The loose "s!=square" reading is
  superseded; the enumeration behind lemma-125 is unchanged.
- Note the 625 stuck set is NOT just lifts of 125-stuck keys: (25,100) extends
  mod 125 (G=125==0) but is stuck mod 625 (G=125!=0 mod 625). Lifting matters.

Evidence: tests/test_625.py EXIT 0. Human proof OPEN (residue proof by
enumeration stands). Novelty unchecked (corpus + arXiv search negative, H16).
