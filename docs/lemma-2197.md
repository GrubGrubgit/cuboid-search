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


# H30: HUMAN PROOF (2026-12-07) -- same shape as lemma-625, cubic a red herring

Setting: `(a,b,c)` mod 2197, Euler (pairwise sums of squares QR, 0 allowed),
valuations a permutation of `[0,0,1]` mod 169. WLOG `v13(c) = 1`, `a,b` units.
`s = a^2+b^2`, `t = c^2`, `G = s+t`. Claim: stuck (`G` non-QR) iff `169 | s`
and `(s/169)(t/169)^{-1} mod 13 in {1,4,10}`. The 654.9M-lift enumeration and
the 18-key harvest stay as corroboration; the proof needs none of it.

Lemma A (s-shape, from Euler condition #1 alone). `s` is QR mod 2197. A QR
divisible by 13 is 0 mod 169 (else `y^2 = 13k`, `13 not| k`, forces `13 | y`,
hence `169 | y^2`, contradiction). So either `169 not| s` (unit case) or
`s = 169 s'` with `y = 13z`, `s' = z^2 mod 13`: `s'` QR-or-0 mod 13.
(Gate F3a/F3b check both over all residues.)

Lemma B (t-shape, trivial). `v13(c) = 1` gives `c = 13u`, `u` a unit, so
`t = 169u^2`, `t' = u^2 mod 13` a unit-QR (`QR_13 = {1,3,4,9,10,12}`).

Case 1 (`169 not| s`): `s` is a unit-QR, `t = 0 mod 169`, so `G = s+t` is a
unit with `G = s mod 169`. Hence `G mod 13 = s mod 13`, a unit-QR, and unit
Hensel (`2y` a unit for odd `p`, gate F3c over all 2028 units) lifts it:
`G` is QR mod 2197. Every `169 not| s` lift extends.

Case 2 (`169 | s`): `G = 169(s'+t')`, QR iff `s'+t'` QR-or-0 mod 13
(Lemma-A descent, both directions). `s'` is QR-or-0, `t'` a unit-QR. If
`s' = 0`, the sum is `t'`, QR: extends. Else `r = s'/t'` is a unit-QR (6
values) and `s'+t' = t'(r+1)`: QR-or-0 iff `r+1` is. Direct check (gate F2):
`r = 3 -> 4`, `9 -> 10`, `12 -> 0` (extend: `G = 0` in the last case);
`r = 1 -> 2`, `4 -> 5`, `10 -> 11` (unit non-QRs: stuck). Hence stuck iff
`r in {1,4,10}`. The "magic set" is just `{r QR : r+1 non-QR}`; the H26
sign-choice/cube numerology was coincidence, and no cubic character is
involved. `G/169 = t'(r+1)` is automatically non-QR on stuck lifts.

Scope note. The argument uses only: odd `p`, quotient modulus `p`, unit
Hensel, and the `r+1` table. It would prove an analogous rule at any `p^3`
wherever the `r+1` split is clean; at `p = 13` it gives exactly the observed
18 keys (6 `t'`-values x 3 ratios). Whether `s' = 0` keys occur is irrelevant
(they extend either way).

Status: lemma-2197 HUMAN-PROVED (gate `tests/test_2197_human.py` EXIT 0;
enumeration `test_2197.py` + artifact retained as corroboration). Novelty
still unverified. With H29, every prime-power residue lemma on the board
(125/625, 343-(1,1,1), 169-coprime, 2197) now has a human proof.
