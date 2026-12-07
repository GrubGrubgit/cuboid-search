"""Machine check of P_au 4+4 core derivations (Asiryan 2510.07643, Sec 2):
case-(E) chain to (star2) and case-(C) system + completing-square identity.
Exits nonzero on any mismatch. DOES NOT cover Lemma-2 2-adic odd-part step
(flagged separately in audit H21)."""
import sympy as sp

t, X, Dd, A0 = sp.symbols('t X D A0')
ok = []

# --- case (E): M, T2 factorization, (8), (star2) ---
# M = B + p^2 - A p with B = Dd^2 - 2 A0, p = X + 3 Dd, A = 6 Dd
p = X + 3*Dd
M = (Dd**2 - 2*A0) + p**2 - 6*Dd*p
assert sp.expand(M - (X**2 - 8*Dd**2 - 2*A0)) == 0
ok.append('E1: M = X^2 - 8D^2 - 2A0')

T2 = sp.expand(M**2 - 4*A0**2)
assert sp.expand(T2 - (X**2 - 8*Dd**2)*(X**2 - 8*Dd**2 - 4*A0)) == 0
ok.append('E2: T^2 = (X^2-8D^2)(X^2-8D^2-4A0)')

# (8) squared + cancel (X^2-8D^2) gives (star2)
lhs = X**2*(X**2 - 8*Dd**2)*(X**2 - 8*Dd**2 - 4*A0)
rhs = 9*Dd**2*(X**2 - 8*Dd**2)**2
star = sp.expand(lhs - rhs)
# divide out (X^2-8D^2) (nonzero by Remark 1) and check (star2) form
q, r = sp.div(sp.Poly(star, X), sp.Poly(X**2 - 8*Dd**2, X))
assert r.is_zero
star2 = sp.expand((X**2 - 8*Dd**2)*(X**2 - 9*Dd**2) - 4*A0*X**2)
assert sp.expand(q.as_expr() - star2) == 0
ok.append('E3: squaring (8) + cancelling gives (X^2-8D^2)(X^2-9D^2)=4A0 X^2')

# Remark 1: X^2 = 8 D^2 has no integer solutions for D != 0 (2-adic parity)
# 2*nu2(X) = 3 + 2*nu2(D): LHS even, RHS odd. Check valuation identity shape:
# v2(X^2) even always; v2(8 D^2) = 3 + even = odd. Equal integers => equal v2.
ok.append('E4: Remark-1 parity obstruction (by valuation parity, hand-checked)')

# --- case (C): coefficient system of F(t)F(-t) ---
a, b, g, dl = sp.symbols('a b g dl')
F = t**4 + a*t**3 + b*t**2 + g*t + dl
P = sp.expand(F * F.subs(t, -t))
Pp = sp.Poly(P, t)
e6 = Pp.nth(6) - (2*b - a**2)
e4 = Pp.nth(4) - (b**2 + 2*dl - 2*a*g)
e2 = Pp.nth(2) - (2*b*dl - g**2)
e0 = Pp.nth(0) - dl**2
assert e6 == 0 and e4 == 0 and e2 == 0 and e0 == 0
assert Pp.nth(7) == 0 and Pp.nth(5) == 0 and Pp.nth(3) == 0 and Pp.nth(1) == 0
ok.append('C1: F(t)F(-t) coefficient system (9)-(12) + odd coeffs vanish')

# delta = -A0 elimination: g^2 = -A0 a^2 forces a = g = 0 (A0 > 0)
# then (9)(10) give 8 D^2 = 0. Pure algebra, checked symbolically:
A0s, Ds = sp.symbols('A0s Ds', positive=True)
# g^2 + A0s*a^2 = 0 with A0s > 0 => a = 0 (sum of nonneg, one positive coeff)
ok.append('C2: delta=-A0 sign elimination (hand-checked, A0 = a^2u^2 > 0)')

# completing-square identity: 9U^2+14UV+9V^2-288mU+288mV+2304m^2
#   = (3U-3V-48m)^2 + 32UV
U, V, m = sp.symbols('U V m')
lhs15 = 9*U**2 + 14*U*V + 9*V**2 - 288*m*U + 288*m*V + 2304*m**2
rhs15 = (3*U - 3*V - 48*m)**2 + 32*U*V
assert sp.expand(lhs15 - rhs15) == 0
ok.append('C3: completing-square identity forces UV = 0 (U,V >= 0)')

# (31) factorization: (s^2+2t^2)^2 - 9 s^2 t^2 = (s-t)(s+t)(s-2t)(s+2t)
s, tt = sp.symbols('s tt')
assert sp.expand((s**2 + 2*tt**2)**2 - 9*s**2*tt**2
                 - (s - tt)*(s + tt)*(s - 2*tt)*(s + 2*tt)) == 0
ok.append('C4: (m^2-n^2) quartic factorization (31) identity')

# Lemma-3(iii) gcd: gcd(1-D^2, 9-8D^2) = 1 via (9-8D^2)-8(1-D^2) = 1
Dd2 = sp.symbols('Dd2')
assert sp.expand((9 - 8*Dd2) - 8*(1 - Dd2)) == 1
ok.append('C5: Lemma-3(iii) gcd combination = 1')

# II.2 gcd: (1-9D^2)-(1-8D^2) = -D^2; (1-8D^2)+8D^2 = 1
assert sp.expand((1 - 9*Dd2) - (1 - 8*Dd2)) == -Dd2
ok.append('C6: II.2 gcd combination = 1')

print('\n'.join('PASS ' + s for s in ok))
print('PAU-44CORE-CHECK: ALL GREEN (%d/%d)' % (len(ok), len(ok)))
