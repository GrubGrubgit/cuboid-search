"""H35 gate: S7-descent premises for 2510.11768v4 (no Magma).
Lemma 1 explicit split H_pm(t) = t^4 + (3-/+2sqrt2)Dt^2 - A0:
product identity, conjugacy, distinctness, non-rationality;
Lemma 2 coprimeness (resultants nonzero, s=0 never a root).
Exact sympy arithmetic at sample parameters (a,u)=(1,2),(2,3).
"""
import sympy as sp

ok = []
def check(name, cond):
    assert cond, "FAILED " + name
    ok.append(name)

s = sp.sqrt(2)
t = sp.Symbol("t")
S = sp.Symbol("S")
for a, u in [(1, 2), (2, 3)]:
    tag = "(a,u)=(%d,%d)" % (a, u)
    D = u * u - a * a
    A0 = a * a * u * u
    assert D != 0 and A0 != 0
    Hm = t**4 + (3 - 2 * s) * D * t**2 - A0
    Hp = t**4 + (3 + 2 * s) * D * t**2 - A0
    P = sp.expand(Hm * Hp)
    expect = t**8 + 6 * D * t**6 + (D**2 - 2 * A0) * t**4 - 6 * D * A0 * t**2 + A0**2
    check("product identity " + tag, sp.expand(P - expect) == 0)
    check("P even " + tag, all(P.coeff(t, k) == 0 for k in (1, 3, 5, 7)))
    check("conjugacy s->-s swaps " + tag, sp.expand(Hm.xreplace({s: -s}) - Hp) == 0)
    check("distinct " + tag, sp.expand(Hm - Hp) != 0)
    check("H- not in Q[t] " + tag, not sp.expand(Hm).coeff(t, 2).is_rational)
    check("H+ not in Q[t] " + tag, not sp.expand(Hp).coeff(t, 2).is_rational)
    hm = S**2 + (3 - 2 * s) * D * S - A0
    hp = S**2 + (3 + 2 * s) * D * S - A0
    check("resultant(h-,h+)!=0 " + tag, sp.resultant(hm, hp, S) != 0)
    check("resultant(H-,H+)!=0 " + tag, sp.resultant(Hm, Hp, t) != 0)
    check("s=0 never root " + tag, hm.subs(S, 0) != 0)
print("PASS S7-descent premises (%d checks)" % len(ok))
