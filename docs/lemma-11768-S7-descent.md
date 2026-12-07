# S7 Galois descent -- filled in (H35)

## Status
Section 7 of arXiv 2510.11768v4 deduces Q-irreducibility of P from:
(i) P = H-H+ in K[t], gcd = 1 (Lemmas 1, 2);
(ii) both H+- irreducible in K[t] (Corollary 2);
(iii) "any Q-factorization is a subproduct of {H-,H+}; neither lies in Q[t]".
Step (iii) invokes the UFD property of K[t] without saying so. This note
writes out the step in full. Gate: tests/test_11768_descent.py EXIT 0.

## The descent lemma (no black boxes)
Let K = Q(sqrt(2)), sigma the nontrivial automorphism. Let P in Q[t] be
monic of degree 8 with P = H-H+ in K[t], where H+- are monic of degree 4,
gcd(H-,H+) = 1, each irreducible in K[t], and sigma(H-) = H+.
Then P is irreducible over Q (hence over Z by Gauss, P monic => primitive).
Proof. Suppose P = FG with F, G in Q[t] nonconstant. P monic, so scale to
F, G monic (leading coefficients multiply to 1; absorb the ratio into G).
K[t] is a UFD (K a field). Factor F into monic irreducibles in K[t]; each
divides P = H-H+, so each is associate to H- or H+ (irreducible = prime in
a UFD). Monic associates are equal, and H- != H+ (their t^2 coefficients
(3-/+2sqrt(2))Delta differ since Delta = u^2-a^2 != 0), so F is a monic
subproduct: 1, H-, H+, or P, of degrees 0, 4, 4, 8. F nonconstant proper
forces F in {H-, H+}. But H+- are not in Q[t]: their t^2 coefficients are
irrational. Contradiction. QED.

## Instantiation (all premises gated)
Lemma 1: H+-(t) = t^4 + (3-/+2sqrt(2))Delta t^2 - A0, Delta = u^2-a^2,
A0 = a^2u^2. Product: with s = t^2, (s^2+alpha s-A0)(s^2+beta s-A0) where
alpha+beta = 6Delta, alpha beta = Delta^2, giving
P(t) = t^8 + 6Delta t^6 + (Delta^2-2A0)t^4 - 6Delta A0 t^2 + A0^2 (even).
Conjugation sqrt(2)->-sqrt(2) swaps H- <-> H+ by construction (gated).
Lemma 2 (gcd = 1): a common root t0 gives s0 = t0^2 killing both
quadratics in s; subtracting gives 4sqrt(2)Delta s0 = 0, so s0 = 0, so
A0 = 0 -- impossible since A0 = a^2u^2 > 0 (gated: resultants nonzero,
s = 0 never a root).
Corollary 2 (H+- irreducible in K[t]): via Remark 3, a K-factorization of
H+-(t) would be even in t, forcing h+-(S) to split in K[S]; the excluded
structural values (Sections 5-6, now fully computed: rank-0 in H33) rule
this out. With Cor 2 in place, the descent lemma above fires and S7 holds.

## Consequence
The S7 "UFD step" is now explicit. No step of the 11768v4 chain is
terse-or-computed anymore: split (Lemma 1, gated), coprime (Lemma 2,
gated), EC rank+torsion (H33, gated), isom chain data (H36, gated),
descent (this note, gated premises).
