# Future directions (recorded 2026-12-07)

Three new hunt-style projects, proposed by the assistant and accepted by the
user. All follow the house pattern: 24/7 background sweeps, machine-gated
claims (a test in the repo recomputes every number), a live dashboard, and a
public GitHub mirror. Status (2026-12-07): ALL THREE ACTIVE. #1 isomer-census, #2
genetic-code-optimality, #3 hp-protein-folding (this doc stays as the
original proposal record).

## 1. Isomer census (ACTIVE -- own repo: isomer-census)

Enumerate all structural isomers of alkanes C(n)H(2n+2) by generating carbon
skeleton graphs (trees, max degree <= 4) up to isomorphism, and check the
counts against OEIS A000598 (1,1,1,2,3,5,9,18,35,75,159,355,802,1858,...).

- Method: generate all free trees on n nodes (networkx), keep max-degree<=4,
  count; hydrogens forced (4-deg per carbon, sums to 2n+2 on any tree).
- Oracle: OEIS A000598 values for n <= 12+; any mismatch fails loudly.
- Milestones: (a) n <= 12 reproduced; (b) faster degree-constrained generator
  for n >= 13 (13:802, 14:1858, 15:4347); (c) heteroatom extensions --
  alcohols/ethers (O substitution classes), amines, halides; each with its
  own OEIS oracle where one exists.
- Longer term: canonical SMILES output per isomer so the census doubles as
  a lookup table; dashboard lane with a live isomer counter.

## 2. Genetic code optimality (PARKED)

Reproduce Freeland-Hurst: sample millions of random genetic codes, score each
by translation-error cost (polar-requirement scale), show the canonical code
beats ~all of them ("one in a million" claim, test how robust it is).
Embarrassingly parallel -- ideal background-sweep material. Dashboard: live
histogram of random-code costs with the canonical code marked. Follow-ups:
mitochondrial variants, alternative cost functions, codon-usage bias.

## 3. Lattice protein folding, HP model (ACTIVE -- own repo: hp-protein-folding)

Exhaustive 2D/3D hydrophobic-polar lattice folding: enumerate compact
conformations for small N, find sequences with unique ground states
("designable structures"). Killer feature: folds can be DRAWN -- the
dashboard gets pictures of proteins, not just numbers. Phone-friendly at
small N; enumeration-counting flavor matches the cuboid project.
