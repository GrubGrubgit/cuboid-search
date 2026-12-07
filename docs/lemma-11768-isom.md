# C <-> E chain data -- verified (H36)

## Status
Section 3 of arXiv 2510.11768v4 builds Jac(C) = E0 and passes to the
convenient model E; Proposition 2 then identifies C-bar(Q) with E(Q) = 8
points. The map phi itself is abstract (Jacobian adjunction, Cassels-cited
-- standard, not re-proved here). Everything COMPUTABLE in the chain is
verified below. Gate: tests/test_11768_isom.py EXIT 0.

## Checked
With F(Y) = 16Y^4+136Y^2+1, i.e. (a,b,c,d,e) = (16,0,136,0,1):
- I = 12ae-3bd+c^2 = 192+18496 = 18688 (paper's value).
- J = 72ace+9bcd-27ad^2-27eb^2-2c^3 = 156672-5030912 = -4874240.
- E0: Y^2 = X^3-27IX-27J = X^3-504576X+131604480 (27*18688, 27*4874240).
- Linear change x = 144X-816, y = 1728Y turns E0 into
  E: Y^2 = X^3-17X^2+72X exactly (substitution identity, gated).
  (Scale-by-12 + translation; inverse X = (x+816)/144, Y = y/1728.)
- Curve discriminants: Delta(E) = 82944 = 16*5184 (16x the cubic's 5184),
  Delta(E0) = 12^12*Delta(E) (12-scaling law, gated).
- j(E0) = j(E) = 1556068/81 (gated both sides from the equations).
- The six affine points of Prop 2 -- (0,+-1), (+-1/2,+-6) -- all satisfy
  v^2 = 16y^4+136y^2+1: 1 = 1 and 36 = 1+34+1 (gated).
- Count: 2 points at infinity + 6 affine = 8 = |E(Q)| from H33, consistent
  with an isomorphism (which sends infinity to O).

## What remains abstract (by design)
The existence of phi: C-bar -> E over Q via the Jacobian construction.
This is textbook (Cassels Ch. 1-2, cited by the paper), not a computation;
re-proving adjunction theory is out of scope. Every number the paper
computes along the way now recomputes cleanly.
