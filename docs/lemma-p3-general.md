

# H31: GENERAL p^3 THEOREM (2026-12-07) -- H29 and H30 are one theorem

Setting: odd prime `p`, `(a,b,c)` mod `p^3` Euler (pairwise sums of squares QR,
0 allowed), valuations a permutation of `[0,0,1]` mod `p^2`. WLOG `v_p(c) = 1`,
`a,b` units. `s = a^2+b^2`, `t = c^2`, `G = s+t`.

Theorem. `t = p^2 t'` with `t'` a unit QR mod `p`, always. `s` is QR mod `p^3`,
so either `p^2 not| s` (unit case) or `s = p^2 s'` with `s'` QR-or-0 mod `p`
(same `y = pz` descent as H29/H30). If `p^2 not| s`, the lift extends (unit
Hensel: `G = s mod p^2` is a unit QR, lifts to mod `p^3`). If `p^2 | s`,
`G = p^2 (s'+t')` extends iff `s'+t'` is QR-or-0 mod `p`; with `s' = 0`
extending and otherwise `r = s'/t'` a unit QR with `s'+t' = t'(r+1)`:
**stuck iff `r+1` is a unit non-QR mod `p`** (`r+1 = 0` gives `G = 0`, extends).

Nothing about `p` was used except oddness. H29 is the `p = 5` case at the
`5^3 = 125` level (with `QR_5 = {1,4}`: `4+1 = 0` extends, `1+1 = 2` stuck --
exactly the 125 rule); H30 is `p = 13`.

Corollary (dichotomy). `s == 0 mod p` with `a,b` units needs `(a/b)^2 == -1`,
feasible iff `-1` is QR iff `p == 1 mod 4`. Hence:
- `p == 3 mod 4`: `s` is always a unit, so **every** `[0,0,1]`-lift extends,
  occurrence-free. This explains H23 (all `p^2` screens universal for
  `p >= 7`) and H24 (`p^3` universal for 7, 11) -- no new computation needed.
- `p == 1 mod 4`: structured, with stuck ratios `{r QR : r+1 non-QR}`:
  5: {1}; 13: {1,4,10}; 17: {2,4,9,13}; 29: {1,7,9,13,16,20,25}.
  Stuck keys occur iff lifts with `p^2 | s` occur (witnessed: 13 with 18 keys;
  5 at level 125). Prediction: a `17^3` screen would show the `{2,4,9,13}`
  pattern (screen not run -- few hours on this device; the rule itself needs
  no enumeration).

Scope. As with H29/H30, the pair-statement need not lift to `p^4` (the mod-`p`
quotient becomes mod-`p^2`, where the sum fact fails). The `p == 2` case is
excluded (Hensel needs `2y` a unit).

Status: THEOREM PROVED (gate `tests/test_p3_general.py` EXIT 0: 7 primes,
dichotomy, r+1 tables, 18-key witness; instant). H29/H30 are corollaries;
their enumerations stay as occurrence corroboration. Novelty unverified.

# 17^3 CONFIRMATION (2026-12-07) -- prediction verified

Targeted screen `scratch/screen_plift3_17.py` (kept in workspace; resume-safe):
scanned all 289^3 base triples (1,357,824 Euler [0,0,1]-class, of which 26,112
with s == 0 mod 289); lifted every s==0 base fully (17^3 lifts each =
67,917,312 Euler lifts); spot-sampled 3,000 other bases (14,739,000 lifts).
Result: stuck keys exactly 32 = 8 t'-values x {2,4,9,13}; stuck ratios
exactly {2,4,9,13} ("match"); 0 violations of the H31 rule anywhere; 0 stuck
keys in the spot sample (all extend, as predicted); uniform key weights.
Artifact: session-home plift3_17.json. The predicted 17^3 pattern is real.

## 19^3 confirmation (2026-12-07, H38)
p = 19 == 3 mod 4 predicts universal extension -- stronger: the S0 base
class is EMPTY (2,807,136 Euler base triples mod 361 scanned, zero with
s == 0). 20.6M spot-sample lifts, 0 stuck, 0 violations. The p == 3 mod 4
branch of the theorem holds with room to spare.

## 23^3 confirmation (2026-12-07, H39)
Same shape as 19^3: 7,680,800 Euler base triples mod 529, S0 empty,
36.5M spot lifts, 0 stuck, 0 violations. Third empirical confirmation
(17 exact-pattern, 19 + 23 universal).
