# 2510.11768v4 rank claim -- reproduced WITHOUT Magma (H33)

## Status
Proposition 1 of arXiv 2510.11768v4 says its elliptic curve has
`rank(E(Q)) = 0` (plus torsion exactly 8 points), citing Magma.
The torsion half was already reproduced by Nagell-Lutz
(`tests/test_11768_torsion.py`, EXIT 0). This note reproduces the
**rank half** by a from-scratch full 2-descent -- same machinery as our
H27 close of Lemma 2 (`docs/lemma2-2adic-close.md`). No Magma, no Sage,
no tables: every computation below is re-checked by
`tests/test_11768_rank0.py` (plain integer arithmetic + sympy).

## The curve
`E: y^2 = x^3 + a x^2 + b x` with `a = -17`, `b = 72`,
i.e. `y^2 = x(x-8)(x-9)`. Full rational 2-torsion: `(0,0), (8,0), (9,0)`.
Torsion is exactly `Z/2 x Z/4` (8 points: `O`, the three above,
`(6,+-6)`, `(12,+-12)`), per the Nagell-Lutz gate; doubling confirms
`2(6,6) = 2(12,12) = (9,0)`, so the last four have order 4.

## Descent setup (Silverman, AEC, Ch. X section 4, descent via 2-isogeny)
Dual curve `E': Y^2 = X^3 - 2aX^2 + (a^2-4b)X = X^3 + 34X^2 + X`,
since `a^2 - 4b = 289 - 288 = 1`. Write `B = a^2-4b = 1`.
The `x`-mod-squares maps
`alpha: E(Q) -> Q*/Q*^2` (`O|->1`, `(0,0)|->b`, else `x mod squares`) and
`alpha': E'(Q) -> Q*/Q*^2` (`O|->1`, `(0,0)|->B`, else `X mod squares`)
are homomorphisms with kernels `phihat(E'(Q))`, `phi(E(Q))`, and
`Im(alpha)` is contained in `<-1, primes dividing b>`,
`Im(alpha')` in `<-1, primes dividing B>`.
Exact sequence:
`0 -> E'(Q)/phi(E(Q)) -> E(Q)/2E(Q) -> E(Q)/phihat(E'(Q)) -> 0`.

## E' side: image is trivial
`B = 1`, so `Im(alpha')` is contained in `{+-1}`. The homogeneous space
for `d' = -1` is `C'_-1: N^2 = -M^4 + 34M^2e^2 - e^4`.
Mod 3 (`34 == 1`): `-M^4 + M^2e^2 - e^4` is `2 mod 3` (a non-square)
unless `3 | M` and `3 | e`. A rational point would clear to coprime
integers `M, e` (divide out `gcd^4`/`gcd^2`), contradiction. Hence no
rational point, `-1` not in `Im(alpha')`, and
`|E'(Q)/phi(E(Q))| = |Im(alpha')| = 1`.

## E side: image is exactly {1,2,3,6}
`b = 72 = 2^3*3^2`, so squarefree `d | b` are `1,2,3,6`; with signs,
`Im(alpha)` is contained in `{+-1,+-2,+-3,+-6}`. For `d` in this set
the homogeneous space is `C_d: N^2 = dM^4 - 17M^2e^2 + (72/d)e^4`
(checked: `x = dM^2/e^2`, `y = dMN/e^3` satisfies `E` iff this holds).
- Negatives `d` in `{-1,-2,-3,-6}`: all three coefficients are strictly
  negative (`d < 0`, `-17 < 0`, `72/d` in `{-72,-36,-24,-12}`), so
  `N^2 < 0` for every `(M,e) != (0,0)` -- no real, hence no rational, point.
- Positives all occur, with exact quartic values:
  `d=1`: `O` (and `(9,0)`, `x=9=1*3^2`, `N=0`);
  `d=2`: `(0,0) |-> b=72 == 2` (and `(8,0)`, `x=8=2*2^2`, `N=0`);
  `d=3`: `(12,12)`, `x=12=3*2^2`, `N^2=48-68+24=4`, `y=3*2*2=12`;
  `d=6`: `(6,6)`, `x=6=6*1^2`, `N^2=6-17+12=1`, `y=6*1*1=6`.
`{1,2,3,6}` is a subgroup of `Q*/Q*^2` (squarefree kernels of products
stay inside), so `|Im(alpha)| = |E(Q)/phihat(E'(Q))| = 4`.

## Rank zero
The exact sequence gives `|E(Q)/2E(Q)| = 1*4 = 4`.
But `E(Q) ~= Z^r x T` with `T = Z/2 x Z/4`, so
`E(Q)/2E(Q) ~= (Z/2)^r x T/2T` and `|T/2T| = |T[2]| = 4`
(full rational 2-torsion). Hence `2^r * 4 = 4`, i.e. **`r = 0`**.
So `E(Q) = T` has order 8: rank 0 AND torsion 8, both without Magma.

## What this means for the audit
The only Magma-dependent link in the 11768v4 chain (its Prop 1 rank
computation) is now human- and machine-verified. Combined with the
already-reproduced torsion-8, the paper's `C(Q)` input is fully
independent. The rest of the chain (explicit `C<->E` maps, K-descent,
evenness Remark 3, S7 UFD step) is algebra, checkable by hand.
Lane A keeps running as insurance regardless.
