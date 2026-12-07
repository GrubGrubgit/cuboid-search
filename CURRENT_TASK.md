# cuboid-search — 24/7 AI-guided hunt around the perfect cuboid problem

## Goal in one line
- Use unlimited 24/7 concurrent AI + phone CPU to chip at the perfect cuboid problem; every claimed result machine-verified; live progress page later.

## Done (with proof refs)
- 2026-12-07 L0 recon DONE (docs/L0-recon.md): problem open, bounds cited from
  Wikipedia rev 1363084020, phone bench 200k checks/0.17s (~1.2M/s), 16G free.
  Lanes chosen: A=reducible-instance hunt on cuboid conjectures 1-3 (one hit
  disproves a conjecture), B=parametric almost-perfect families, C=new modular
  obstructions. Direct exhaustive scan ruled OUT (bounds 5e11-9e15 unreachable).
- 2026-12-07 repo seeded (this commit). Constitution copied byte-exact from
  6cyb8gl8ow/CONSTITUTION.md (same text adopted 2026-12-07).

## Next
- L1 verified kernel (pure-stdlib Python): cuboid checker + polynomial
  irreducibility tester (rational-root + mod-p Berlekamp), validated on known
  instances incl. Euler brick (240,252,275). No sweep until kernel gate green.

## Blockers
- None.

## Key decisions
- 2026-12-07 user delegated the pick ("you are the ai agent that will be doing
  this"): agent chose perfect cuboid over dead-language workbench (verifiable
  wins, phone-feasible lanes, no crank risk) and Lean formalization (heavy,
  slow). User retains veto + map approval (constitution 7); proceeding on
  delegated authority, will stop on objection.
- 2026-12-07 project folder cuboid-search (no generator yet; dashboard generator
  comes at L4). 6cyb8gl8ow stays parked.
