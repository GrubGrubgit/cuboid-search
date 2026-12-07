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


# H28 investigation: lemma-625 human-proof roadmap (2026-12-07, OPEN)

Key anatomy (machine: anatomy625 rerun, 3.3M lifts): all 110 pairs of
({0}+V)xV occur (10 (0,t) + 100 (s,t)); uniform 30000 lifts each;
extends = (0,t)x10 + complementary (s,625-s)x10; 90 stuck; 0 mixed.

Decomposition (verified by brute force over residues):
- t-shape is TRIVIAL: v=1 coord squared has v5=2 always; t/25 = u^2 QR.
- Mod-25 sum fact (machine): no non-complementary pair of unit-QR mod 25
  sums to a unit-QR mod 25 (checked all 100). Hence, GIVEN s/25,t/25 in
  {0}+QR_25-units, G=25(s'+t') is QR mod 625 iff s'=0 (unit QR lifts by
  Hensel) or s'+t'=25 i.e. G=0; else v5(G)=3 (s'+t'=0 mod 5) or unit
  non-QR (v5=2) -> stuck. Pure arithmetic + standard Hensel.
- REMAINING (the actual work): prove s=a^2+b^2=0 mod 25 with s/25 in
  {0}+QR_25 for every [0,0,1]-Euler lift. Not forced mod 125 (Euler there
  only forces a0^2+b0^2 QR mod 125); must come from mod-625 lift
  constraints. Lead: from a^2+25u^2=r^2, (r-a)(r+a)=25u^2 with r,a units
  -> coprime-factor analysis constrains a (likewise b), forcing the sum.
  Then s/25 QR-or-0 similarly. After that, occurrence-completeness is
  unnecessary (rule holds on whatever occurs).


# H29: HUMAN PROOF (2026-12-07) -- the rule is now proved, not just enumerated

Setting: `(a,b,c)` mod 625, Euler (all three pairwise sums of squares are QR,
0 allowed), valuations a permutation of `[0,0,1]`. WLOG `v(c)=1`, `a,b` units.
`s = a^2+b^2`, `t = c^2`, `G = s+t`. Claim: extends (`G` QR) iff `s == 0` or
`G == 0` mod 625. The 110-key occurrence table (all pairs occur, uniform
counts) and the 3.3M-lift enumeration stay as corroboration; the proof below
needs none of it (the rule holds on whatever occurs).

Lemma A (s-shape, from Euler condition #1 alone). `s` is QR mod 625. A QR
divisible by 5 is 0 mod 25 (else `y^2 = 5k`, `5 not| k`, forces `5 | y`,
hence `25 | y^2`, contradiction). So `25 | s`; write `s = 25 s'`. Then
`s = y^2` gives `5 | y`, `y = 5z`, `s' = z^2 mod 25`: `s'` is QR-or-0 mod 25.
A QR mod 25 divisible by 5 is 0 (squares of `5m` vanish mod 25), so
`s/25` is 0 or a unit-QR mod 25. (In particular the roadmap's "remaining work"
dissolves: no `(r-a)(r+a)` analysis needed. Gate F3 checks both facts over all
residues.)

Lemma B (t-shape, trivial). `v(c) = 1` gives `c = 5u`, `u` a unit, so
`t = 25u^2`, `t' = u^2` a unit-QR mod 25.

Lemma C (mod-25 sum fact). No two unit-QRs sum to a unit-QR mod 25 (all 100
pairs; gate F2). Hand-checkable form: divide by the sum `z` (a unit, QR closed
under inverse) to get `x' + y' = 1`; then `1 - x` is a non-QR for each of the
10 unit-QRs (`22,17,10,15,2,12,20,5,7,0`-complements, of which only `0`
is QR at all and it is not a unit). So for unit-QRs `s', t'`, the sum
`s'+t'` is 0 mod 25 (complementary) or a non-QR/non-unit. `-1` is QR mod 25
(`7^2 = 49`), so complementary QR pairs exist; they give `G = 0`.

Theorem. `G = 25(s'+t')` is QR mod 625 iff `s' = 0` or `s'+t' = 0 mod 25`.
Proof: `25m` is QR mod 625 iff `m` is QR-or-0 mod 25 (same `y = 5z` descent
as Lemma A, both directions; gate F3b). If `s' = 0`, `m = t'` is a unit-QR:
extends. If `s' != 0` it is a unit-QR (Lemma A), `t'` is a unit-QR (Lemma B);
`m` QR-or-0 forces `m = 0 mod 25` by Lemma C (a unit value would be a
unit-QR sum, impossible; a nonzero `0 mod 5` value is never QR-or-0 mod 25).
Conversely `m = 0 mod 25` is `G = 0`, and `0` is QR. With `s = 0` meaning
`s' = 0` and `G = 0` meaning `m = 0 mod 25`, this is exactly extends iff
`s == 0 or G == 0`. Gate F4 checks the three-way agreement on all 110 keys.

Scope note. The identical argument with `QR_5 = {1,4}` (no two sum to a
unit-QR: `2,0,3`) proves the mod-125 rule. It does NOT lift to `5^k`, `k >= 4`
as a pair-statement: e.g. 26 is QR mod 125 (`76^2`), so a hypothetical
mod-3125 key with `(s',t') = (25,1)` would extend with `s != 0`, `G != 0`.
Lemma-625/125 are exactly the levels where the quotient is mod 25 / mod 5.
Whether such keys occur at higher powers is a separate (open) question.

Status: lemma-625 HUMAN-PROVED (gate `tests/test_625_human.py` EXIT 0;
enumeration `test_625.py` retained as corroboration). Novelty still unverified.
