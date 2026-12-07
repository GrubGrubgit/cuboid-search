# Lemma-2 p=2, x<d branch -- CLOSED (H27)

## Status
The H21 REAL GAP (paper's "odd part of (31) equals ±9Δ1²" unjustified --
3 straddles, patterns not exhausted) is CLOSED by repair scaffold v2 +
elliptic-curve rank-0 proof. Gate: `tests/test_lemma2_2adic.py` EXIT 0 (40/40).

## Repair v2 (replaces paper Step 5)
From (28) `m²−n² = 2^{2d−2}Δ1²` (m,n odd, coprime, d≥3):
`U=(m−n)/2, V=(m+n)/2` are coprime of opposite parity with
`UV = 2^{2d−4}Δ1²`, forcing `{U,V} = {r², 2^{2d−4}s′²}` (r,s′ odd).
Then (29) becomes `k² = r⁴+34r²W+W²` in both orders, with
`W = 2^{2d−4}s′² = c²` a square (`c = 2^{d−2}s′` even).

## Elliptic-curve close
`k² = r⁴+34r²c²+c⁴`, gcd(r,c)=1, r odd, c even has NO solutions:
- Quartic `C: Y² = X⁴+34X²+1` ↔ `E1: y² = x³+40x²+144x` (exact maps,
  verified by substitution; disc `2^18·3^4`).
- 2-descent via isogeny: Selmer killed by `mod 16` (E1 d∈{±2,±6}),
  `mod 3` (E1′ d=2), sum-of-squares (E1′ d∈{−1,−2} negative-definite).
  `|im α|=1, |im α′|=4` → rank 0. Torsion exactly the 8 known points
  (`#E1(F5)=8`, 5∤disc).
- Preimages: non-torsion E1 points pull back to `(±1,±6)`; `ỹ=0` forces
  `X=0`. So `X = r/c ∈ {0,±1}`: `r=0` excluded, `r=±c` gives `r=c=1`
  (coprime), contradicting c even. ∎

## Also gated (same test)
- Steps 1-3 setup (x=1, normalization, ε=+1, d≥3): exact identities + mod 8.
- p=2 (B),(C),x=d+1,x=d valuations; p≥3 d>x,d=x valuations.
- p=3,d<x patch: x≥d+2,x≠2d+1 mismatch; x=d+1 impossible;
  x=2d+1 via h-clearing + coprime A3′,B3′ + mod-9 kills both signs.
  (Paper's addendum assumed p≥5; p=3 was unhandled -- now closed.)

## Consequence
Lemma 2 (`gcd(X,Δ)=1` for X satisfying (⋆2)) HOLDS in all cases.
The P_au 4+4 repair is COMPLETE and fully machine-checked: lane A sweeps
a fully-verified irreducibility argument. (Paper as printed still has the
gap; our v2 + EC close replaces its Step 5.)
