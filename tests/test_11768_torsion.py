"""Independent torsion check for 2510.11768v4 Prop 1 (Nagell-Lutz, no Magma).
E: Y^2 = X^3 - 17 X^2 + 72 X. disc = 5184 = 2^6*3^4.
Torsion (x,y): integers, y=0 or y^2 | disc. Brute force, then verify group.
"""
import sympy as sp

X = sp.Symbol("X")
f = X**3 - 17 * X**2 + 72 * X
print("disc:", sp.discriminant(f, X))
divs = set()
for d in range(1, 73):
    if 72 % d == 0:
        divs.add(d)
        divs.add(-d)
pts = [(None, None)]  # O
# y == 0: x(x-8)(x-9) == 0
for x in (0, 8, 9):
    assert x**3 - 17 * x**2 + 72 * x == 0
    pts.append((x, 0))
for y in divs:
    rhs_const = -y * y
    # x | y^2
    cand = set()
    for d in range(1, abs(y * y) + 1):
        if (y * y) % d == 0:
            cand.add(d)
            cand.add(-d)
    for x in cand:
        if x**3 - 17 * x**2 + 72 * x == y * y:
            pts.append((x, y))
print("affine torsion count:", len(pts) - 1, "total incl O:", len(pts))
print(sorted(pts[1:]))
# doubling check: every non-2-torsion point must double to a 2-torsion point
two_tors = [(0, 0), (8, 0), (9, 0)]
order = {}
for (px, py) in pts[1:]:
    if py == 0:
        order[(px, py)] = 2
        continue
    lam = sp.Rational(3 * px * px - 34 * px + 72, 2 * py)
    nx = lam * lam + 17 - 2 * px
    ny = lam * (px - nx) - py
    assert (nx, ny) in two_tors, ((px, py), (nx, ny))
    order[(px, py)] = 4
print("orders:", order)
assert len(pts) == 8, "torsion count is not 8"
print("PASS torsion-8 (Nagell-Lutz, independent of Magma)")
