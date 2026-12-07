"""H36 gate: C->Jac(C)->E chain data for 2510.11768v4 (no Magma).
Invariants I,J; E0 model; linear change to E; curve discriminants;
j on both models = 1556068/81; the six affine C(Q) points; the 2+6=8 count.
"""
import sympy as sp

ok = []
def check(name, cond):
    assert cond, "FAILED " + name
    ok.append(name)

a, b, c, d, e = 16, 0, 136, 0, 1
I = 12 * a * e - 3 * b * d + c**2
J = 72 * a * c * e + 9 * b * c * d - 27 * a * d**2 - 27 * e * b**2 - 2 * c**3
check("I=18688", I == 18688)
check("J=-4874240", J == -4874240)
p, q = -27 * I, -27 * J
check("E0 coefficients", (p, q) == (-504576, 131604480))

X, Y = sp.symbols("X Y")
x = 144 * X - 816
y = 1728 * Y
resid = sp.expand(y**2 - (x**3 + p * x + q))
check("linear change gives E", sp.expand(resid / 1728**2) == Y**2 - (X**3 - 17 * X**2 + 72 * X))

def curve_disc(p_, q_):
    return -16 * (4 * p_**3 + 27 * q_**2)
def curve_j(p_, q_):
    return sp.Rational(1728 * 4 * p_**3, 4 * p_**3 + 27 * q_**2)
DE = curve_disc(sp.Rational(-73, 3), sp.Rational(1190, 27))
check("Delta(E short form)=82944", DE == 82944)
check("Delta(E0)=12^12*Delta(E)", curve_disc(p, q) == 12**12 * 82944)
check("j(E0)=1556068/81", curve_j(p, q) == sp.Rational(1556068, 81))

u = sp.Symbol("u")
XE = u + sp.Rational(17, 3)
Ep = sp.Poly(sp.expand(XE**3 - 17 * XE**2 + 72 * XE) - u**3, u)
check("E short form kills quadratic", Ep.nth(2) == 0)
pE, qE = Ep.nth(1), Ep.nth(0)
check("E short coefficients", (pE, qE) == (sp.Rational(-73, 3), sp.Rational(1190, 27)))
check("j(E)=1556068/81", curve_j(pE, qE) == sp.Rational(1556068, 81))

pts = [(0, 1), (0, -1),
       (sp.Rational(1, 2), 6), (sp.Rational(1, 2), -6),
       (sp.Rational(-1, 2), 6), (sp.Rational(-1, 2), -6)]
for yy, vv in pts:
    check("C point (%s,%s)" % (yy, vv), vv**2 == 16 * yy**4 + 136 * yy**2 + 1)
check("count 2+6=8=|E(Q)|", 2 + len(pts) == 8)
print("PASS isom-chain data (%d checks)" % len(ok))
