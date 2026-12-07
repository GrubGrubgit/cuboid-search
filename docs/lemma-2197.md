# lemma-2197 (mod-2197 [0,0,1]-lift obstruction, p = 13) -- GATED (H26)

## Statement

Let `(a,b,c)` mod 169 be an Euler triple (all three pairwise sums of squares
are quadratic residues mod 169) whose 13-adic valuations are `[0,0,1]` in some
order. Consider its Euler lifts mod 2197 = 13^3. For a lift write the key
`(s,t)` where `t` is the square of the valuation-1 coordinate and `s` is the
sum of the squares of the two valuation-0 coordinates (all mod 2197), and
`G = s+t mod 2197`.

Then the lift is **stuck** (`G` a non-residue mod 2197) **iff** `169 | s` and
`(s/169)·(t/169)^{-1} mod 13 ∈ {1, 4, 10}`.

## Structural facts (feed the statement)

- `t = 169·t'` **always**: the distinguished coordinate has exact valuation 1,
  so its square is `0 mod 169`; moreover `t' ≡ m² mod 13` (nonzero QR).
- All 18 stuck keys have `s', t'` in `QR_13 = {1,3,4,9,10,12}` (every nonzero
  QR mod 13), grouped 3-per-`t'` with `s'/t' ∈ {1,4,10}` in each group.
- Corollary: `G/169 = s'+t'` is always a non-QR mod 13 on stuck lifts.
- Every lift with `169 ∤ s` extends (no other stuck keys exist; `mixed = 0`).

## Evidence (machine)

Full enumeration (`screen_plift3d.py`): 303264 mod-169 `[0,0,1]` base triples
-> 654.9M Euler lifts mod 2197, 649.2M extend, exactly 18 stuck keys, 0 mixed
(artifact `plift3d_13.json`, md5 recorded in lanes H26).

## Gate

`tests/test_2197.py [plift3d_13.json]`: asserts base/mixed/stuckkeys counts,
stuck-set equality with the 18 predicted pairs, the ratio rule on each, plus
an independent in-test re-enumeration of every 503rd base triple (~1.3M lifts)
whose outcome must match the rule in both directions. EXIT 0.

## Human proof

OPEN (as with lemma-625). The ratio set `{1,4,10}` and the all-QR shapes of
`s',t'` invite a cubic-character explanation (13 ≡ 1 mod 3).
