# Negative result: deterministic hierarchical Multi-Krum composition is false

**Status:** documented negative result, machine-checked in Lean 4. This is a reported failure of a proposed theorem, not a limitation discovered in deployment.

**Source:** Sovereign Mohawk Proto @ `96fec0e44db4dca156510a98d2af1ab1752b448f`, [`docs/NEGATIVE_RESULT_HIERARCHICAL_KRUM.md`](https://github.com/rwilliamspbg-ops/Sovereign-Mohawk-Proto/blob/96fec0e44db4dca156510a98d2af1ab1752b448f/docs/NEGATIVE_RESULT_HIERARCHICAL_KRUM.md) and matrix rows 1 and 17. This page is a Map-facing summary; the matrix is authoritative.

## 1. The statement that was disproved

The proposed claim was deterministic: *if every tier of a hierarchical Multi-Krum tree passes its local honest-majority guard, then the global Byzantine fraction is bounded strictly below one half* (the profile historically quoted as 5/9 ≈ 55.5%).

The refutation is the machine-checked theorem `hierarchical_composition_counterexample` in `proofs/LeanFormalization/Theorem1BFT.lean`, recorded in matrix row 1. It is a concrete finite tree, not an asymptotic or probabilistic argument.

Two related claims in row 1 were also corrected: an earlier unconditional existential (`∃ f_global ≥ 555/1000`) held for any input regardless of the system and proved nothing; the surviving single-tier results are explicitly guard-dependent (`9f < 5n` or `2f < n`) for a given tier configuration.

## 2. The counterexample tree

```text
Root = node [ A, B ]
  A   = node [ honest, honest, Byzantine ]   (3 leaves, 1 Byzantine)
  B   = node [ Byzantine, Byzantine ]        (2 leaves, 2 Byzantine)
```

The predicates are `HTree.totalLeaves`, `HTree.byzantineLeaves`, `HTree.safeLeafWeight` and `HTree.safe` in the same file. The machine computation gives:

| Subtree | Total leaves | Byzantine leaves | Credited weight (`safeLeafWeight`) | Locally `safe`? |
| --: | --: | --: | --: | -- |
| `A` | 3 | 1 | 2 | yes (`2*2 = 4 > 3`) |
| `B` | 2 | 2 | 0 | no (`0 > 2` is false) |
| `Root` | 5 | 3 | 3 (all of `A`, none of `B`) | yes (`2*3 = 6 > 5`) |

Theorems `hierarchical_counterexample_A_safe`, `hierarchical_counterexample_B_not_safe`, `hierarchical_counterexample_Root_safe` and `hierarchical_composition_counterexample` establish each row and the final contradiction: `Root.safe` holds while `¬ (2 * Root.byzantineLeaves < Root.totalLeaves)` — 3 of 5 leaves, i.e. 60%, are Byzantine.

## 3. Why local guards do not compose: full-weight credit to gate-passing committees

`HTree.safeLeafWeightList` credits a child that passes its local majority check with its **full** leaf count, and credits a child that fails with zero. That is the entire mechanism of the failure, and it is stated in row 17's Notes column:

> `HTree.safe` credits a child that passes its local guard its FULL leaf weight regardless of how close to 50% Byzantine it is internally — that is the mechanism that breaks composition.

In the tree, `A` passes locally with two honest leaves out of three but is credited all three at `Root`, so its one Byzantine leaf is laundered into "honest" weight. `B` fails locally and is credited nothing, so its two Byzantine leaves vanish from the accounting entirely. The root is then 3/5 "safe" by credited weight while being 3/5 Byzantine by actual count.

No choice of per-tier threshold fixes this, because the credited-weight rule discards the child's internal Byzantine count before aggregating. The failure is structural, not a tuning problem.

## 4. What replaces it

Row 17 supplies the corrected deterministic composition:

- `HTree.fractionSafe` is stated about actual counts (`2 * byzantineLeaves < totalLeaves`), and `fractionSafe_node_of_forall` proves it composes over children because strict inequalities sum.
- `hierarchical_counterexample_safeButFractionUnsafe` restates the same tree for the corrected predicate: it is not fraction-safe.
- The probabilistic side attaches the Chernoff bound to the runtime's actual `n > 2f+2` precondition (`guardThreshold c = (c-1)/2`, `guardThreshold_correct`), giving `multikrum_guard_failure_deployment_scale <= 400/10^1000` at 200 committees × 50,000 nodes and a 10% Byzantine rate.
- The development is axiom-free (`#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound`), and the deployment-scale check uses exponent reduction, not `native_decide`.

## 5. What this does not mean

- It does **not** disprove single-tier 5/9 or `2f < n` guards; those remain guard-dependent arithmetic results.
- It does **not** disprove the probabilistic Chernoff repair under its stated i.i.d. Bernoulli committee model. The model is an assumption; the deployed path has no committee assignment (the only in-tree assignment is a seeded test shuffle).
- It does **not** say the runtime is unsafe. It says the specific compositional claim used to justify a global 55.5% guarantee is false, and that the corrected result is count-based and narrower.
- It is not a production attack result: the counterexample is a proof object over a model, not a deployment measurement.

## 6. Map position

Map's README now states that deterministic hierarchical Multi-Krum composition is disproved and points here. Map's runtime keeps Byzantine-robust aggregation, but any operator-facing claim must use the corrected count-based composition or the probabilistic bound, not the old 5/9 global-fraction claim.

See [the claim boundary map](../ClaimHygiene/FORMAL_CLAIM_BOUNDARY_MAP.md) for the 49-row classification and [SYNC.md](../../SYNC.md) for the source SHA and residual gaps.