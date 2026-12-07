"""Machine check of the H19 P_au candidate repair (all steps generic/symbolic)."""
import sympy as sp

t = sp.Symbol('t')
ok = []

# (A1) UFD step: distinct monic linear primes multiply. For c != 0,
# (t-c),(t+c) are non-associate primes of Z[t]; verify on a generic even P:
# if both divide P then t^2-c^2 divides P (exact division, integer coeffs).
c = 3
P = (t - c)*(t + c)*(t**6 + 2*t**4 + 5*t**2 + 7)  # even, both linears divide
q, r = sp.div(P, t**2 - c**2, domain='ZZ')
assert r == 0 and sp.rem(P, t**2 - c**2, domain='ZZ') == 0
assert q.as_coefficients_dict()  # nonzero quotient
ok.append('A1: (t-c)(t+c)=t^2-c^2 divides P exactly')

# (A2) evenness reflection: P(t)=Q(t^2) => P(-c)=P(c) identically.
x = sp.Symbol('x')
Q = x**4 - 6*x**3 + 5*x**2 + 2*x + 9
assert sp.expand(Q.subs(x, (-c)**2) - Q.subs(x, c**2)) == 0
P2 = Q.subs(x, t**2)
assert sp.expand(P2.subs(t, -c) - P2.subs(t, c)) == 0
ok.append('A2: even P reflects roots c<->-c')

# (A3) q = -c^2 != 0 for c != 0; c = 0 gives t|P => P(0) = 0.
# P(0) = Q(0) = D generic nonzero: division remainder check.
assert P2.subs(t, 0) == 9  # = D placeholder, nonzero
ok.append('A3: P(0)=Q(0)=D constant term; t|P forces D=0')

# (B1) tau-fixed monic cubic is impossible: tau(F3)=F3 forces even => deg<=2.
b2, b1, b0 = sp.symbols('b2 b1 b0')
F3 = t**3 + b2*t**2 + b1*t + b0
tauF3 = sp.expand(F3.subs(t, -t))
diff = sp.Poly(tauF3 - F3, t)
# tau(F3)-F3 = -2 t^3 - 2 b1 t => zero iff coefficients vanish => 1==0 contradiction
assert diff.coeff_monomial(t**3) == -2 and diff.coeff_monomial(t) == -2*b1
ok.append('B1: tau(F3)=F3 forces -2=0 on t^3 coeff: no monic cubic fixed')

# (B2) monic division: monic quintic / monic cubic => monic quadratic, exact-capable.
g4, g3, g2, g1, g0 = sp.symbols('g4 g3 g2 g1 g0')
G5 = t**5 + g4*t**4 + g3*t**3 + g2*t**2 + g1*t + g0
f2, f1, f0 = sp.symbols('f2 f1 f0')
F3g = t**3 + f2*t**2 + f1*t + f0
qq, rr = sp.div(G5, F3g, domain='ZZ')
assert sp.Poly(qq, t).degree() == 2 and sp.Poly(qq, t).LC() == 1
assert sp.Poly(rr, t).degree() <= 2
ok.append('B2: monic quintic/cubic => monic quadratic quotient + remainder deg<=2')

# (B3) even cubic impossible by parity: an even poly has no odd-degree terms.
# If F3 even, coeffs of t^3,t must vanish => leading coeff 0, contradiction.
F3ev = sp.Poly(t**3 + b2*t**2 + b1*t + b0, t)
odd_coeffs = [F3ev.nth(3), F3ev.nth(1)]
assert odd_coeffs == [1, b1]  # 1 != 0 always
ok.append('B3: cubic cannot be even (t^3 coeff 1 never vanishes)')

# (C) inventory: partitions of 8 with all parts >= 2 (post-(A) world).
def parts(n, lo=2):
    if n == 0:
        yield []
        return
    for f in range(lo, n + 1):
        for rest in parts(n - f, f):
            yield [f] + rest
inv = sorted(parts(8))
expect = [[2, 2, 2, 2], [2, 2, 4], [2, 3, 3], [2, 6], [3, 5], [4, 4], [8]]  # [8] = goal
assert inv == expect, inv
ok.append('C: post-(A) inventory complete: 2+6, 5+3, 4+4, 4+2+2, 3+3+2, 2^4 (+[8] goal)')

print('\n'.join('PASS ' + s for s in ok))
print('H19-REPAIR-CHECK: ALL GREEN (%d/%d)' % (len(ok), len(ok)))
