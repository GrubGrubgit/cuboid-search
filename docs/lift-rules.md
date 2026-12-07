# Lift rules for Euler triples at prime cubes (unified note, H40)

## 1. What this is
A self-contained account of three proved obstruction rules from the
cuboid-search project: the mod-625 rule (5^4), the mod-2197 rule (13^3),
and the general p^3 theorem unifying all odd primes at level 3, with its
mod-4 dichotomy. Every proof below is human-readable and machine-gated;
empirical confirmations follow in section 6. Novelty assessment in
section 7.

## 2. Setup
An Euler triple (a,b,c) mod m has a^2+b^2, b^2+c^2, c^2+a^2 all quadratic
residues (0 allowed). We study valuations a permutation of [0,0,1]:
WLOG v(c) = 1 (mod p^2), a,b units. Write s for the sum of the two
unit-edge squares, t for the square of the valuation-1 edge, G = s+t.
The lift "extends" if G is again a square mod the next power, else it is
"stuck". A stuck lift can never grow into a perfect cuboid edge triple,
so each rule permanently prunes a family of candidates.

## 3. General p^3 theorem (odd prime p)
t = p^2 t' with t' a unit QR mod p, always (c = p u, u a unit).
s is QR mod p^3, so either p^2 does not divide s (unit case) or
s = p^2 s' with s' QR-or-0 mod p (y = p z descent: y^2 divisible by p
forces p | y for odd p, hence p^2 | y^2; both directions gated).
If p^2 does not divide s, the lift extends: G = s mod p^2 is a unit QR
and unit Hensel (2y a unit for odd p) lifts it to mod p^3.
If p^2 | s, G = p^2 (s'+t') extends iff s'+t' is QR-or-0 mod p; with
s' = 0 extending, otherwise r = s'/t' is a unit QR and s'+t' = t'(r+1):
stuck iff r+1 is a unit non-QR mod p (r+1 = 0 gives G = 0, extends).
Nothing about p was used except oddness. Gate: test_p3_general.py
(7 primes, dichotomy, r+1 tables, 18-key witness; instant).

Corollary (mod-4 dichotomy). s == 0 mod p with a,b units needs
(a/b)^2 == -1, feasible iff -1 is QR iff p == 1 mod 4. Hence:
- p == 3 mod 4: s is always a unit, so EVERY [0,0,1]-lift extends.
- p == 1 mod 4: structured, stuck ratios {r QR : r+1 non-QR}:
  5: {1}; 13: {1,4,10}; 17: {2,4,9,13}; 29: {1,7,9,13,16,20,25}.
  Stuck keys occur iff lifts with p^2 | s occur.

## 4. Worked corollary: 2197 = 13^3
QR_13 = {1,3,4,9,10,12}. Case 169 not| s: G = s mod 169 is a unit QR,
lifts by unit Hensel (2028 units gated) -- extends. Case 169 | s:
r = s'/t' runs over 6 unit QRs; r = 3 -> 4, 9 -> 10, 12 -> 0 extend
(G = 0 in the last case); r = 1 -> 2, 4 -> 5, 10 -> 11 are unit
non-QRs: stuck. Hence stuck iff r in {1,4,10}: exactly the 18 observed
keys (6 t'-values x 3 ratios). The "magic set" is just
{r QR : r+1 non-QR}; no cubic character is involved (an early
sign-choice/cube numerology was coincidence). Gate:
tests/test_2197_human.py EXIT 0; enumeration test_2197.py retained
(654.9M lifts) as occurrence corroboration.

## 5. The deeper level: 625 = 5^4
Mod 625 with valuations [0,0,1]: s = 25 s', t = 25 t', G = 25(s'+t'),
and 25m is QR mod 625 iff m is QR-or-0 mod 25 (y = 5z descent, both
directions). s' is QR-or-0 mod 25 (Lemma A: a QR divisible by 5 is 0
mod 25), t' a unit QR. The mod-25 sum fact: no two unit-QRs sum to a
unit-QR mod 25 (100 pairs gated; hand form: divide by the sum to get
x'+y' = 1, then 1-x is non-QR for each of the 10 unit QRs). Hence
s'+t' QR-or-0 forces s' = 0 or s'+t' = 0 mod 25, i.e. extends iff
s == 0 or G == 0 mod 625 (20 extend keys, 90 stuck, 0 mixed of 3.3M
lifts). The identical argument with QR_5 = {1,4} proves the mod-125
rule. It does NOT lift to 5^5: 26 is QR mod 125 (76^2), so the
pair-statement breaks going up (quotient becomes mod 25, where the sum
fact fails). Gate: tests/test_625_human.py EXIT 0.

## 6. Empirical confirmations
- 17^3 (H32): all 289^3 base triples scanned; every s == 0 base fully
  lifted (67.9M lifts) + 14.7M-lift NS sample; stuck keys exactly the
  predicted 32, ratios exactly {2,4,9,13}, 0 violations.
- 19^3 (H38): 2.8M bases, S0 class EMPTY, 20.6M lifts, 0 stuck.
- 23^3 (H39): 7.7M bases, S0 empty, 36.5M lifts, 0 stuck.
The p == 3 mod 4 branch holds with room to spare (empty base class).

## 7. Novelty (checked 2026-12-07)
arXiv keyword sweeps (cuboid+Hensel: 2 hits; perfect-cuboid+modular:
1 hit; Euler-brick+lifting: 2 known hits; cuboid+polynomial: 36
reviewed) plus full-text scans of the two closest papers (2611.10012:
Hensel only over Q_2, its "r+1" an unrelated valuation index;
2604.28072: no Hensel/lifting at all) found no prior art for these
rules. Caveats: arXiv/keyword search is not exhaustive (journal and
non-English literature, e.g. Sharipov's Ufa papers, not fully covered);
the Euler-triple framework is the project's own, so a collision is
unlikely but not disproven. Status: plausibly new; needs a proper
literature pass before any publication claim.

## 8. Files and gates
Proofs: docs/lemma-625.md, docs/lemma-2197.md, docs/lemma-p3-general.md
(this note unifies them). Gates (all EXIT 0): tests/test_625_human.py,
tests/test_2197_human.py, tests/test_p3_general.py; enumerations
test_625.py, test_2197.py and screen scripts scratch/screen_plift3_*.py
retained as corroboration.
