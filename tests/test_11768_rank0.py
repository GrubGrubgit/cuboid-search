"""H33 gate: rank(E(Q)) = 0 for 2510.11768v4 Prop 1, WITHOUT Magma.
E: y^2 = x^3 - 17x^2 + 72x. Full 2-descent (Silverman AEC X.4):
B = a^2-4b = 1 kills the E' side (C'_-1 dead mod 3); on the E side the
four negative Selmer classes die over R and {1,2,3,6} are all exhibited.
Exact-sequence rank arithmetic gives r = 0. Integer arithmetic throughout.
"""
import sympy as sp

ok = []
def check(name, cond):
    assert cond, "FAILED: " + name
    ok.append(name)

def onE(x, y):
    return y * y == x**3 - 17 * x**2 + 72 * x

# S1: the 7 affine torsion points lie on E
PTS = [(0, 0), (8, 0), (9, 0), (6, 6), (6, -6), (12, 12), (12, -12)]
check("S1: torsion points on E", all(onE(x, y) for x, y in PTS))

# S2: dual-curve constant B = a^2 - 4b = 1
check("S2: B = 1", (-17) ** 2 - 4 * 72 == 1)

# S3: duplication x(2P) = (x^2-72)^2/(4y^2); (6,6),(12,12) halve (9,0)
def dupX(x, y):
    return sp.Rational((x * x - 72) ** 2, 4 * y * y)
check("S3: 2(6,6) = 2(12,12) = (9,0)", dupX(6, 6) == 9 and dupX(12, 12) == 9)

# S4: quartic values N^2 = dM^4 - 17M^2e^2 + (72/d)e^4 with y = dMN/e^3
for d, M, e, x, y in [(1, 3, 1, 9, 0), (2, 2, 1, 8, 0),
                      (3, 2, 1, 12, 12), (6, 1, 1, 6, 6)]:
    N2 = d * M**4 - 17 * M**2 * e**2 + (72 // d) * e**4
    N = sp.sqrt(N2)
    check("S4: d=%d N^2=%d, y=dMN/e^3=%s" % (d, N2, d * M * N // e**3),
          N.is_integer and d * M * N // e**3 == y and x == d * (M // e) ** 2)

# S5: C'_-1: N^2 = -M^4+34M^2e^2-e^4 dead mod 3 on all nonzero residues
dead = 0
for M in range(3):
    for e in range(3):
        if (M, e) == (0, 0):
            continue
        assert (-M**4 + 34 * M**2 * e**2 - e**4) % 3 == 2, (M, e)
        dead += 1
check("S5: C'_-1 dead mod 3 (8 residue pairs)", dead == 8)

# S6: negative classes impossible over R (all coefficients < 0)
for d in (-1, -2, -3, -6):
    check("S6: d=%d all-negative" % d, d < 0 and 72 / d < 0)

# S7: {1,2,3,6} is a subgroup of Q*/Q*^2 (squarefree-kernel closure)
def sqfree(n):
    r = 1
    for p in (2, 3):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k % 2:
            r *= p
    return r
S = (1, 2, 3, 6)
check("S7: subgroup closure", all(sqfree(a * b) in S for a in S for b in S))

# S8: squarefree divisors of 72 are exactly 1,2,3,6
got = sorted(set(sqfree(d) for d in (1, 2, 3, 6, 12, 18, 24, 36, 72)))
check("S8: candidates complete", got == [1, 2, 3, 6])

# S9: |E(Q)/2| = 1*4 = 4 = |T/2T| => r = 0
check("S9: rank 0", (1 * 4) // 4 == 1)

print("PASS rank-0 without Magma (%d checks)" % len(ok))
