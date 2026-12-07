"""25319v2 audit gate: curve data + bridge identity (no Magma).
C: y^2=f(z), C0 model, disc, h factorization, C(F3), C(Q) points,
P_s endpoint values, identity (26). Rank bound + Coleman integrals
remain Magma-certified (see docs/audit-25319v2.md); lane Q stays parked.
"""
import sympy as sp

ok = []
def check(name, cond):
    assert cond, "FAILED " + name
    ok.append(name)

z, t = sp.symbols("z t")
f = -16 * z**5 + 48 * z**4 - 48 * z**3 + 16 * z**2 + z
g = t**5 + 21 * t**4 + 26 * t**3 + 10 * t**2 + 5 * t + 1
check("C->C0 model iso", sp.cancel((t + 1)**6 * f.subs(z, 1 / (t + 1)) - g) == 0)
check("disc(f) = -2^16*43", sp.discriminant(f, z) == -(2**16) * 43)
h = 1 - f
check("h factorization", sp.expand(h - (1 - z) * (1 - 2 * z)**2 * (1 + 4 * z - 4 * z**2)) == 0)

pts = sorted((zz, yy) for zz in range(3) for yy in range(3)
             if (yy * yy - int(f.subs(z, zz))) % 3 == 0)
check("C(F3) affine pts", pts == [(0, 0), (1, 1), (1, 2), (2, 1), (2, 2)])
for yy, vv in [(0, 0), (1, 1), (1, -1),
               (sp.Rational(1, 2), 1), (sp.Rational(1, 2), -1)]:
    check("C(Q) pt (%s,%s)" % (yy, vv), vv**2 == f.subs(z, yy))

s, x = sp.symbols("s x")
Ps = (x**5 + (2 + s) * (3 - 2 * s) * x**4
      + (1 + 10 * s + 4 * s**2 - 14 * s**3 + s**4) * x**3
      - s * (1 - 14 * s + 4 * s**2 + 10 * s**3 + s**4) * x**2
      - s**3 * (1 + 2 * s) * (-2 + 3 * s) * x - s**5)
check("Ps(0) = -s^5", sp.expand(Ps.subs(x, 0) + s**5) == 0)
check("Ps(-1) = 4(s-1)^4(s+1)", sp.expand(Ps.subs(x, -1) - 4 * (s - 1)**4 * (s + 1)) == 0)

Rs = -x**5 / s**5 * Ps.subs(x, s**2 / x)
Ds = (x + 1) * (x + s**2)
Zs = x * (s - 1)**2 / Ds
vs = (s - 1) / (s + 1)
LHS = (s + 1)**2 * Ds**5 * (f.subs(z, Zs) - vs**2)
RHS = -(s - 1)**2 * Ps * Rs
check("identity (26)", sp.cancel((LHS - RHS) * s**5) == 0)

print("PASS 25319v2 curve+bridge data (%d checks)" % len(ok))
