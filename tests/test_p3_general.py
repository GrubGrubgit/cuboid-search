"""General p^3 [0,0,1]-lift theorem gate (H31): verifies the residue facts behind
the unified rule, per prime, plus the mod-4 dichotomy. No lift enumeration:
the rule holds on whatever occurs (occurrence data stays in test_625.py /
test_2197.py as corroboration). Exits nonzero on any deviation. Instant.
"""
import sys

PRIMES = [3, 5, 7, 11, 13, 17, 19]
# stuck ratios r in QR_p with r+1 a unit non-QR (r+1 == 0 extends via G == 0)
EXPECTED_STUCK = {
    3: [1], 5: [1], 7: [2, 4], 11: [1, 5, 9], 13: [1, 4, 10],
    17: [2, 4, 9, 13], 19: [1, 7, 9, 11, 17],
}

for p in PRIMES:
    M = p ** 3
    SQ = set((x * x) % M for x in range(M))
    QR = sorted(set((u * u) % p for u in range(p) if u % p != 0))
    assert len(QR) == (p - 1) // 2, p
    S = set(QR)
    # -1 is QR iff p == 1 mod 4 (Euler criterion, rechecked by enumeration)
    assert ((p - 1) in S) == (p % 4 == 1), p
    # complementary unit-QR pairs exist iff -1 is QR (s == 0 mod p feasible)
    pairs = [(x, y) for x in QR for y in QR if (x + y) % p == 0]
    assert len(pairs) == ((p - 1) // 2 if p % 4 == 1 else 0), (p, pairs)
    # r+1 table
    stk = sorted(r for r in QR if (r + 1) % p != 0 and (r + 1) % p not in S)
    assert stk == EXPECTED_STUCK[p], (p, stk)
    # v_p lemmas over all residues mod p^3
    for y in range(M):
        x = (y * y) % M
        if x % p == 0:
            assert x % (p * p) == 0, (p, x)
    for m in range(p):
        assert SQ.__contains__((p * p * m) % M) == (m == 0 or m in S), (p, m)
    # unit Hensel over all units mod p^3
    n = 0
    for w in range(M):
        if w % p == 0:
            continue
        n += 1
        assert SQ.__contains__(w) == (w % p in S), (p, w)
    assert n == M - M // p, (p, n)

# 13's 18 stuck keys satisfy the rule (occurrence witness for p == 1 mod 4)


def inv(a, p):
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    raise AssertionError(a)


stuck13 = [(1690, 169), (676, 169), (169, 169), (507, 676), (676, 676),
           (169, 676), (1690, 1521), (2028, 1521), (1521, 1521), (507, 507),
           (676, 507), (2028, 507), (507, 2028), (2028, 2028), (1521, 2028),
           (1690, 1690), (169, 1690), (1521, 1690)]
SQ13 = set((x * x) % 2197 for x in range(2197))
S13 = set((u * u) % 13 for u in range(13) if u % 13 != 0)
assert len(stuck13) == 18
for (s, t) in stuck13:
    assert s % 169 == 0, (s, t)
    sp, tp = (s // 169) % 13, (t // 169) % 13
    assert (sp * inv(tp, 13)) % 13 in (1, 4, 10), (s, t)
    assert (s + t) % 2197 not in SQ13, (s, t)
    assert (sp + tp) % 13 not in S13, (s, t)

print('PASS p3-general (7 primes, dichotomy, r+1 tables, 18-key witness)')
sys.exit(0)
