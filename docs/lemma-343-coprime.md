
# Lemma-343-coprime: all stuck (2026-12-07, residue-PROVEN + human proof, novelty UNVERIFIED)
Every mod-343 Euler residue with all edges coprime to 7 is stuck (2823576/2823576).
Proof: coordinates are units mod 343, so a^2,b^2,c^2 in {1,2,4} mod 7. Faces are
units (a sum of two of {1,2,4} is never 0 mod 7) and QR mod 343, hence QR mod 7 by
descent. So the reduction is a mod-7 nonzero-square Euler triple, which forces
A=B=C (pair sums 1+1=2, 2+2=4, 4+4=1 are the only square-pair-sums) with total in
{3,6,5}, none a square mod 7. Hence g^2 is a non-square mod 7, so a non-square mod
343. No coprime triple extends. (Same mod-7 engine as lemma-343-(1,1,1).)
Evidence: tests/test_343_coprime.py EXIT 0 (mod-7 cube 3/3; 343 cube 2823576/2823576).
Status: proven at residue level + human reduction proof. Novelty unchecked.
