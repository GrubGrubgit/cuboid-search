"""Lemma-625 HUMAN-PROOF gate (H29): verifies every computation the hand proof needs.

The proof (docs/lemma-625.md, H29 section) derives the rule from four facts;
this gate recomputes each from scratch (no dependence on the 3.3M-lift
enumeration in test_625.py, which now serves as corroboration only):
  F1  QR_25 units = {1,4,6,9,11,14,16,19,21,24} (10 values).
  F2  Sum fact: no two unit-QRs sum to a unit-QR mod 25 (all 100 pairs).
      Equivalent hand-checkable form: no unit-QR pair sums to 1 (10 checks).
  F3  v5 lemmas over all residues mod 625: (a) a QR divisible by 5 is 0 mod 25;
      (b) 25m is QR mod 625 iff m is QR-or-0 mod 25.
  F4  Key core: on all 110 keys of ({0}+V)xV, proof-prediction
      (extends iff s'==0 or (s'+t')%25==0) coincides with the rule
      (extends iff s==0 or G==0) and with actual QR-ness of G.
Exits nonzero on any deviation. Runtime: instant.
"""
import sys

M = 625
SQ = set((x * x) % M for x in range(M))

# F1
QR25 = sorted(set((u * u) % 25 for u in range(25) if u % 5 != 0))
assert QR25 == [1, 4, 6, 9, 11, 14, 16, 19, 21, 24], QR25
S = set(QR25)

# F2 (both forms)
bad = [(x, y) for x in QR25 for y in QR25 if (x + y) % 25 in S]
assert not bad, bad[:5]
bad1 = [(x, (1 - x) % 25) for x in QR25 if (1 - x) % 25 in S]
assert not bad1, bad1


def v5(x):
    if x == 0:
        return 9
    v = 0
    while x % 5 == 0 and v < 9:
        x //= 5
        v += 1
    return v


# F3a
assert all(x % 25 == 0 for y in range(M) for x in [(y * y) % M] if x % 5 == 0)
# F3b
for m in range(25):
    assert SQ.__contains__((25 * m) % M) == (m == 0 or m in S), m

# F4
V = sorted((25 * q) % M for q in QR25)
assert V == [25, 100, 150, 225, 275, 350, 400, 475, 525, 600], V
keys = [(0, t) for t in V] + [(s, t) for s in V for t in V]
assert len(keys) == 110
nmis = 0
for (s, t) in keys:
    G = (s + t) % M
    rule = 'ext' if (s == 0 or G == 0) else 'stuck'
    proof = 'ext' if (s // 25 == 0 or (s // 25 + t // 25) % 25 == 0) else 'stuck'
    actual = 'ext' if G in SQ else 'stuck'
    assert rule == proof == actual, (s, t, G, rule, proof, actual)
    nmis += 0

# mod-5 analogue (125 level uses the same shape with QR_5 = {1,4})
S5 = {1, 4}
assert not [(x, y) for x in S5 for y in S5 if (x + y) % 5 in S5]

print('PASS lemma-625-human (F1..F4 + mod-5 analogue, 110 keys agree)')
sys.exit(0)
