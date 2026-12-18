# Kurkov's row identity from Bacher and Reutenauer's recurrences and weighted Dyck paths

**Authors:** Haobo Ma, Wenlin Zhang

Kurkov's conjecture that the nth row polynomial of Hanna's triangle equals P(n+1,n) for every n ≥ 0 (OEIS A102086, revision 19, FORMULA, 3 July 2026) follows by signed evaluation and a reversal of the lattice recurrence in Bacher and Reutenauer (2013, §11). We give a weighted Dyck path proof for arbitrary diagonal weights over a commutative ring. A cut at the last return to zero gives the matrix-square recurrence. A cut at the first step below zero gives the column generating function. The path weights also explain Kurkov's in-place column algorithm.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25314810](https://doi.org/10.5281/zenodo.25314810)
- Concept DOI: [https://doi.org/10.5281/zenodo.25314809](https://doi.org/10.5281/zenodo.25314809)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a102086-row-polynomial](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a102086-row-polynomial?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Kurkov's row identity from Bacher and Reutenauer's recurrences and weighted Dyck paths. Mathesis, version 2. https://doi.org/10.5281/zenodo.25314810

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0395ab13b1ade40d8fa0391cede20a842f3ad912/D5/S1/Recurrence/Algebraic/KurkovA102086RowPolynomial.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0395ab13b1ade40d8fa0391cede20a842f3ad912/D5/S1/Recurrence/Algebraic/KurkovA102086RowPolynomial.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0395ab13b1ade40d8fa0391cede20a842f3ad912/D5/S1/Recurrence/Algebraic/KurkovA102086RowPolynomial.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0395ab13b1ade40d8fa0391cede20a842f3ad912/D5/S1/Recurrence/Algebraic/KurkovA102086RowPolynomial.lean) | No public receipt |
| Proposition (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0395ab13b1ade40d8fa0391cede20a842f3ad912/D5/S1/Recurrence/Algebraic/KurkovA102086RowPolynomial.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
