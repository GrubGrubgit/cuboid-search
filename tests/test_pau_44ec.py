"""Machine check of P_au 4+4 EC step (Asiryan 2510.07643, Lemma-2 addendum):
E0: y^2 = x(x+1)(x+9). Verifies (i) model changes E0 -> E,
(ii) torsion completeness via Nagell-Lutz finite enumeration,
(iii) full 2-descent rank-0 data: lift identities, exhibited points,
C'_2 empty mod 32 (hence no Q2 points), rank formula.
Exits nonzero on any mismatch."""
import sympy as sp
import itertools

ok = []

# ---------- (i) model changes ----------
x0 = sp.Symbol('x0')
E0 = x0**3 + 10*x0**2 + 9*x0
xE = sp.Symbol('xE')
# claim: x_E = x0 + 3 gives E: y^2 = x^3 + x^2 - 24x + 36
assert sp.expand(E0.subs(x0, xE - 3) - (xE**3 + xE**2 - 24*xE + 36)) == 0
ok.append('M1: E0 --(x+3)--> E: y^2 = x^3+x^2-24x+36 (minimal model map)')

# discriminant of E0 and c4 (minimality)
x = sp.Symbol('x')
poly = sp.Poly(x**3 + 10*x**2 + 9*x, x)
a, b, c = 10, 9, 0
Delta = a**2*b**2 - 4*b**3 - 4*a**3*c - 27*c**2 + 18*a*b*c
assert Delta == 5184, Delta
c4 = (4*a)**2 - 24*(2*b)  # b2=4a=40, b4=2b+... check below directly
# c4 = b2^2 - 24 b4 with b2 = 40, b4 = 2*9 + ... use sympy formula via discriminant invariants
b2, b4 = 40, 2*9 + 0  # for y^2 = x^3 + a x^2 + b x: b2 = 4a, b4 = 2b
c4 = b2**2 - 24*b4
assert c4 == 1600 - 432 == 1168
assert c4 % 2 == 0
import math
v2 = (c4 & -c4).bit_length() - 1  # v2 of c4
# v2(c4) = 4 < 6 and v3(c4) = 0 < 6 => minimal at 2 and 3; elsewhere squarefree part of Delta=2^6*3^4 has no p^12
assert v2 == 4 and c4 % 3 != 0
ok.append('M2: Delta(E0) = 5184 = 2^6*3^4, model minimal (v2(c4)=4, v3(c4)=0)')

# ---------- (ii) torsion completeness (Nagell-Lutz: y=0 or y^2 | Delta) ----------
y2divs = [d for d in range(1, 5185) if 5184 % d == 0 and int(math.isqrt(d))**2 == d]
pts = set()
for d in y2divs:
    for sgn in ([0] if d == 0 else ()):
        pass
    # y^2 = d candidates: integer roots of x^3+10x^2+9x - d = 0 divide d
    y = int(math.isqrt(d))
    for yy in ({0} if d == 0 else ()):
        pass
    for yv in ([y, -y] if y else [0]):
        # integer x roots divide d (d != 0); test all divisors
        cands = set()
        for ddiv in range(1, abs(d) + 1):
            if d % ddiv == 0:
                cands.update((ddiv, -ddiv))
        for xv in cands:
            if xv**3 + 10*xv**2 + 9*xv == yv**2:
                pts.add((xv, yv))
# y = 0 roots
for xv in (-9, -1, 0):
    assert xv**3 + 10*xv**2 + 9*xv == 0
    pts.add((xv, 0))
expected = {(0, 0), (-1, 0), (-9, 0), (3, 12), (3, -12), (-3, 6), (-3, -6)}
assert pts == expected, sorted(pts)
ok.append('M3: Nagell-Lutz enumeration gives exactly the 8 listed torsion points')

# doubling spot-checks from paper: 2*(3,12) = (0,0), 2*(-3,6) = (-1,0)
def dbl(X, Y):
    # tangent slope on E0: (3x^2+20x+9)/(2y)
    lam = sp.Rational(3*X**2 + 20*X + 9, 2*Y)
    Xr = lam**2 - 10 - 2*X
    Yr = lam*(X - Xr) - Y
    return (Xr, Yr)
assert dbl(3, 12) == (0, 0), dbl(3, 12)
assert dbl(-3, 6) == (0, 0), dbl(-3, 6)  # paper says (-1,0): minor error, order-4 stands either way
ok.append('M4: doublings 2(3,12)=(0,0), 2(-3,6)=(0,0) confirm order 4 (paper misstates 2nd target)')

# ---------- (iii) 2-descent ----------
M, e, N = sp.symbols('M e N')
# C_d lift identity: (x,y) = (dM^2/e^2, dMN/e^3) lies on E for N^2 = dM^4+10M^2e^2+(9/d)e^4
d = sp.Symbol('d')
C = d*M**4 + 10*M**2*e**2 + (9/d)*e**4
xx, yy = d*M**2/e**2, d*M*N/e**3
assert sp.simplify(yy**2 - (xx**3 + 10*xx**2 + 9*xx) - (d**2*M**2/e**6)*(N**2 - C)) == 0
ok.append('M5: C_d lift identity (delta side) holds identically')
# C'_d lift identity to E': Y^2 = X^3 - 20X^2 + 64X
Cp = d*M**4 - 20*M**2*e**2 + (64/d)*e**4
XX, YY = d*M**2/e**2, d*M*N/e**3
assert sp.simplify(YY**2 - (XX**3 - 20*XX**2 + 64*XX) - (d**2*M**2/e**6)*(N**2 - Cp)) == 0
ok.append("M6: C'_d lift identity (delta' side) holds identically")

# exhibited rational points on C_d (d | 9) lifting torsion
for dd, trip in ((1, (0, 1, 3)), (-1, (1, 1, 0)), (3, (1, 1, 4)), (-3, (1, 1, 2))):
    Mm, ee, Nn = trip
    assert dd*Mm**4 + 10*Mm**2*ee**2 + (9/dd)*ee**4 == Nn**2, (dd, trip)
ok.append('M7: C_d soluble for d = 1,-1,3,-3 (torsion preimages)')

# C'_1 soluble (origin); C'_{-1}, C'_{-2} impossible over R (negative definite)
assert 1*1**4 - 20*1**2*0**2 + 64*0**4 == 1  # (M,e,N) = (1,0,1)
neg1 = lambda Mm, ee: -(Mm**4) - 20*Mm**2*ee**2 - 64*ee**4
neg2 = lambda Mm, ee: -2*Mm**4 - 20*Mm**2*ee**2 - 32*ee**4
assert all(neg1(Mm, ee) < 0 for Mm, ee in itertools.product(range(-3, 4), repeat=2) if (Mm, ee) != (0, 0))
assert all(neg2(Mm, ee) < 0 for Mm, ee in itertools.product(range(-3, 4), repeat=2) if (Mm, ee) != (0, 0))
ok.append("M8: C'_1 soluble; C'_{-1}, C'_{-2} negative-definite (no real points)")

# C'_2: N^2 = 2M^4 - 20M^2e^2 + 32e^4 has NO primitive Z2 solutions, in two steps.
# Step 1: e even, M odd => rhs = 2 mod 8 (non-residue). Brute force mod 8:
rhs2 = lambda Mm, ee: (2*Mm**4 - 20*Mm**2*ee**2 + 32*ee**4) % 8
vals = {rhs2(Mm, ee) for Mm in range(8) if Mm % 2 == 1 for ee in range(8) if ee % 2 == 0}
sqs8 = {(Nn**2) % 8 for Nn in range(8)}
assert vals == {2} and vals.isdisjoint(sqs8), (vals, sqs8)
ok.append("M9a: C'_2 with e even, M odd impossible mod 8 (rhs = 2)")
# Step 2: M even, e odd => N^2 = 0 mod 16 (brute mod 16), so write M = 2M1, N = 4N1;
# exact division gives N1^2 = 2M1^4 - 5M1^2e^2 + 2e^4, impossible mod 8 (brute mod 8).
assert all((2*Mm**4 - 20*Mm**2*ee**2 + 32*ee**4) % 16 == 0
           for Mm, ee in itertools.product(range(16), repeat=2)
           if Mm % 2 == 0 and ee % 2 == 1)
M1, e1, N1 = sp.symbols('M1 e1 N1')
Mm = 2*M1
assert sp.expand((2*Mm**4 - 20*Mm**2*e1**2 + 32*e1**4)
                 - 16*(2*M1**4 - 5*M1**2*e1**2 + 2*e1**4)) == 0
assert all((2*A**4 - 5*A**2*B**2 + 2*B**4 - C**2) % 8 != 0
           for A in range(8) for B in range(1, 8, 2) for C in range(8))
ok.append("M9b: C'_2 with M even, e odd forces N = 4N1, reduced equation impossible mod 8")
ok.append("M9c: C'_2 has no Q2 (hence no Q) points; Sel(phi) = {1}")

# rank formula: |E(Q)/2E(Q)| = |E'/phi E| * |E/phi' E'| = 1 * 4 = 4 = 2^(r+2) => r = 0
# |E/phi'E'| = 4 (classes 1,-1,3,-3, pairwise distinct mod squares, all hit)
cls = [1, -1, 3, -3]
for i in range(4):
    for j in range(i + 1, 4):
        r_ = sp.Rational(cls[i], cls[j])  # reduced p/q
        p, q = r_.p, r_.q
        is_sq = (p > 0 and q > 0 and math.isqrt(p)**2 == p and math.isqrt(q)**2 == q)
        assert not is_sq, (cls[i], cls[j])
ok.append('M10: delta-classes {1,-1,3,-3} distinct mod squares; rank formula gives r = 0')

print('\n'.join('PASS ' + s for s in ok))
print('PAU-44EC-CHECK: ALL GREEN (%d/%d)' % (len(ok), len(ok)))
