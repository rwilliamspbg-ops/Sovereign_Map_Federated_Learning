# Claim Hygiene — Map Workflow

This directory holds Map's claim-hygiene surface: how Map says what it has proved, what it has modelled, and what it has only measured. It adapts the Sovereign Mohawk Proto workflow (`docs/CLAIM_HYGIENE_METHOD.md` @ `96fec0e44db4dca156510a98d2af1ab1752b448f`) to Map's release cadence.

## Index

| Document | Purpose |
|---|---|
| [FORMAL_CLAIM_BOUNDARY_MAP.md](FORMAL_CLAIM_BOUNDARY_MAP.md) | The 49-row classification, headline rows, the Multi-Krum negative result, and Map's before/after claim ledger |
| [README.md](README.md) | This file: method, transition log, gates, ownership |

## 1. Source of truth

The authoritative formal record is in the Proto repository:

- `proofs/FORMAL_TRACEABILITY_MATRIX.md` — one row per claim, with `Status` and `Notes`
- `proofs/theorem_claims.json` — claim taxonomy (7 records)
- `docs/FORMAL_CLAIM_BOUNDARY.md` — generated one-pager (do not hand-edit in Proto)
- `docs/NEGATIVE_RESULT_HIERARCHICAL_KRUM.md` — the machine-checked disproof of deterministic hierarchical composition

Map documents **adapt and link**; they do not restate the matrix as if it were Map's own proof. Every adaptation carries the Proto commit SHA it was read from.

## 2. The three labels Map uses

| Label | Meaning | Example |
|---|---|---|
| **Machine-checked** | A Lean theorem/bound/identity exists in the named module, under the row's stated hypotheses | Single-tier 5/9 arithmetic guard; count-based hierarchical composition |
| **Model-verified** | The result is proved or measured for an explicit model, not the deployed system | Chernoff repair under i.i.d. Bernoulli committee assignment |
| **Empirically verified** | Cross-language agreement by pinned vectors, trace replay, or a statistical sanity run | Multi-Krum spec ↔ Go; RDP ledger ↔ Go |
| **Design target** | A parameter in a theorem statement or a future milestone | 10M nodes |
| **Not claimed** | Explicitly out of scope | Groth16/q-SDH knowledge soundness; end-to-end Go proof |

A claim that mixes labels must be split. “Formally verified end-to-end” is not a label Map uses.

## 3. Workflow

1. **Change the matrix row first** in Proto, with the honest `Status` and the caveat in `Notes`. Do not edit a README to “improve” a claim.
2. **Run the Proto gates** in the Proto checkout:
   ```bash
   python3 scripts/ci/lint_formal_proof_claims.py
   python3 scripts/ci/check_claim_counts.py
   python3 scripts/ci/check_claim_transitions.py
   ```
3. **Record a transition** in `proofs/CLAIM_TRANSITIONS.md` (Proto) with a new dated entry, old → new, rationale, and PR number.
4. **Adapt only the affected summary** in this directory, and update [SYNC.md](../../SYNC.md) with the new Proto SHA.
5. **Cite or mark.** If a number or reference is not in the tree, write `TODO(citation)` or “not in this checkout” rather than inventing it.

Historical `CHANGELOG.md` entries, `docs/archive/**`, and `results/**` snapshots are period records, not live claims. They may be linked as history; they must not be used as current validation evidence without a run reference.

## 4. Transition log — Map claims

Newest first. Each entry is a claim change, not a feature note.

### 2026-12-04 — Map README tagline and badges
`“formally verified … scales to 10 million nodes”` → `operator-facing stack; 10M is a theorem parameter/design target; 40/49 rows carry a machine-checked core`
Rationale: the old sentence asserted end-to-end verification of a 10M deployment. Proto's own README marks 10M as a Lean theorem parameter and the Go↔Lean correspondence as empirical. Replaced with the reconciled boundary in `FORMAL_CLAIM_BOUNDARY_MAP.md`.
PR: this PR.

### 2026-12-04 — `results/README.md` evidence inventory
Referenced `100k/500k/10m_nodes_results.json`, benchmark CSVs, and `results/analysis/EXTREME_SCALE_10M_RESULTS.md` etc. None exist in the checkout. Replaced with a verified inventory pointing at the artifacts that do exist (20-node and 10k-node BFT reports, `SCALE_REPORT_2026-03-17.md`, `100M_THEORETICAL_TEST_RESULTS.md`).
Rationale: the file cited a 10M “breakthrough” that is not in the repository.
PR: this PR.

### 2026-12-04 — BFT / Proof Verify badges
`BFT Safety-validated 2026-04-15` and `Proof Verify-validated 2026-04-15` → `Claim audit 2026-12-04`, `Lean 40/49 rows machine-checked`, `BFT 200-node evidence`.
Rationale: the old badges encoded a date, not a result, and pointed at `results/README.md`, whose cited artifacts are absent.
PR: this PR.

## 5. Gates Map runs on this surface

| Gate | Where | What it catches |
|---|---|---|
| Dashboard query allowlist | `scripts/check_dashboard_queries.py` (CI: Observability CI) | Panels referencing metrics outside `scripts/known_metrics_allowlist.txt` or recording rules |
| Docs links / markdown lint | `docs-link-check.yml`, `docs-markdownlint.yml`, Docs Quality | Broken claim-doc links and formatting drift |
| Full validation PR gate | `.github/workflows/full-validation-pr-gate.yml` | Claim/status changes that skip the wider suite |

There is no Map-side Lean build. Map consumes Proto's classification; if a future Map PR needs to re-run Lean, it must build Proto at the pinned SHA and record the result in [SYNC.md](../../SYNC.md).