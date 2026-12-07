"""Lemma-2197 HUMAN-PROOF gate (H30): verifies every computation the hand proof needs.

The proof (docs/lemma-2197.md, H30 section) derives the rule from four facts;
this gate recomputes each from scratch (no dependence on the 654.9M-lift
enumeration in test_2197.py + plift3d_13.json, which now serve as
corroboration only):
  F1  QR_13 units = {1,3,4,9,10,12} (6 values).
  F2  Ratio fact: for r in QR_13, r+1 is QR-or-0 iff r in {3,9,12}
      (extends), else r in {1,4,10} with r+1 a unit non-QR (stuck). 6 checks.
  F3  v13 lemmas over all residues mod 2197: (a) a QR divisible by 13 is 0 mod
      169; (b) 169m is QR mod 2197 iff m is QR-or-0 mod 13; (c) unit Hensel:
      every unit whose mod-13 reduction is QR is QR (all 2028 units).
  F4  Key agreement: the 18 stuck keys (s,t) all satisfy 169|s, ratio
      (s/169)(t/169)^-1 in {1,4,10}, G non-QR, (s'+t') non-QR.
Exits nonzero on any deviation. Runtime: seconds (2197-residue loops).
"""
import sys

P = 13
M = 2197
SQ = set((x * x) % M for x in range(M))

# F1
QR = sorted(set((u * u) % P for u in range(P) if u % P != 0))
assert QR == [1, 3, 4, 9, 10, 12], QR
S = set(QR)

# F2
ext = sorted(r for r in QR if (r + 1) % P == 0 or (r + 1) % P in S)
stk = sorted(r for r in QR if r not in ext)
assert ext == [3, 9, 12], ext
assert stk == [1, 4, 10], stk
assert sorted((r + 1) % P for r in stk) == [2, 5, 11]

# F3a
assert all(x % 169 == 0 for y in range(M) for x in [(y * y) % M] if x % P == 0)
# F3b
for m in range(P):
    assert SQ.__contains__((169 * m) % M) == (m == 0 or m in S), m
# F3c (unit Hensel over all 2028 units)
n = 0
for w in range(M):
    if w % P == 0:
        continue
    n += 1
    assert SQ.__contains__(w) == (w % P in S), w
assert n == 2028, n

# F4 (18 stuck keys from H26 harvest)


def inv(a, p):
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    raise AssertionError(a)


stuck = [(1690, 169), (676, 169), (169, 169), (507, 676), (676, 676),
         (169, 676), (1690, 1521), (2028, 1521), (1521, 1521), (507, 507),
         (676, 507), (2028, 507), (507, 2028), (2028, 2028), (1521, 2028),
         (1690, 1690), (169, 1690), (1521, 1690)]
assert len(stuck) == 18
for (s, t) in stuck:
    assert s % 169 == 0, (s, t)
    sp, tp = (s // 169) % P, (t // 169) % P
    assert sp in S and tp in S, (s, t, sp, tp)
    assert (sp * inv(tp, P)) % P in (1, 4, 10), (s, t)
    assert (s + t) % M not in SQ, (s, t)
    assert (sp + tp) % P not in S, (s, t)

print('PASS lemma-2197-human (F1..F4, 18 keys agree, 2028-unit Hensel)')
sys.exit(0)
