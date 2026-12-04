# Sync Record — Sovereign Map ↔ Sovereign Mohawk Proto

Last synced: **2026-12-04**
Source of truth: [`96fec0e44db4dca156510a98d2af1ab1752b448f`](https://github.com/rwilliamspbg-ops/Sovereign-Mohawk-Proto/commit/96fec0e44db4dca156510a98d2af1ab1752b448f) — `docs(audit): mark evidence-audit P1/P2 as delivered` (2026-12-04)
Map commit at sync start: `095e62f5a5f31bee54f73a7d8360c385e898a37b` — `fix(deps): bump the pip-root-updates group with 3 updates (#269)` (2026-12-01)
Map PR: this pull request.

This file is the durable record of what was ported, what was verified, and what was deliberately not ported. If a claim in the README or a dashboard disagrees with this file, this file and the Proto matrix win.

## 1. Sync scope for this pass

| Area | Proto artifact | Map change | Evidence |
|---|---|---|---|
| Claim boundary | `docs/FORMAL_CLAIM_BOUNDARY.md` (generated) | `Documentation/ClaimHygiene/FORMAL_CLAIM_BOUNDARY_MAP.md` — classifications, row lists, headline rows, negative result, Map reconciliation | Lint + count gates pass in Proto checkout |
| Claim-hygiene method | `docs/CLAIM_HYGIENE_METHOD.md` | `Documentation/ClaimHygiene/README.md` — Map workflow and transition log | Method ported; Map gates listed |
| Negative result | `docs/NEGATIVE_RESULT_HIERARCHICAL_KRUM.md` | Summary + counterexample table in the claim-boundary doc | Matrix rows 1 and 17 |
| Public claims | Proto README “Scale, honestly stated” | Map README tagline, badges, “Claim boundary at a glance”, next milestones | Diff in this PR |
| Stale evidence claims | — | `results/README.md` inventory: referenced 100k/500k/10M artifacts do not exist in the checkout | `find`/`test` over every referenced path |
| Docs index / roadmap | — | New ClaimHygiene entries and a 2026-12-04 roadmap section | Link check |

Not in this pass (reserved for the runtime/protocol PR): hierarchical aggregation wiring, nonce ledger, NoiseNormBound binding, PQC rotation drills, TPM/XMSS reward weighting. See §6.

## 2. Verified locally (2026-12-04)

| Check | Command (Proto checkout) | Result |
|---|---|---|
| Formal claim lint | `python3 scripts/ci/lint_formal_proof_claims.py` | passed — 89 Lean files, 7 protected docs |
| Matrix counts | `python3 scripts/ci/check_claim_counts.py` | passed — 49 matrix rows, 4 standing assumptions |
| Claim transitions | `python3 scripts/ci/check_claim_transitions.py` | passed (run as part of the lint set; no new transitions in this pass) |
| Boundary regeneration | `python3 scripts/ci/generate_formal_claim_boundary.py --output /tmp/fcb.md` | succeeded; parsed 40 proved / 32 assumed / 7 only-tested rows |

Map side:

| Check | Command | Result |
|---|---|---|
| Dashboard query allowlist | `python3 scripts/check_dashboard_queries.py` | passed (baseline, before the v3 PR) |
| New claim docs | link check over changed markdown | all internal links resolve |

Not verified: a fresh Lean build (`lake build LeanFormalization`) was not re-run for this sync. The classifications above are read from the matrix and the generator's output, which is the same source the generator uses. Re-run the build before any release that quotes the 40/49 figure as freshly built.

## 3. Claim reconciliation (before → after)

| Map surface | Before | After | Why |
|---|---|---|---|
| README tagline | “A formally verified federated learning runtime that scales to 10 million nodes” | Operator-facing stack; formal status is research-grade; 10M is a theorem parameter/design target | “Formally verified … 10M” reads as end-to-end proof of a 10M deployment; neither is supported |
| README badges | `BFT Safety-validated 2026-04-15`, `Proof Verify-validated 2026-04-15` | `Claim audit 2026-12-04`, `Lean 40/49 rows machine-checked`, `BFT 200-node evidence` | Old badges conflated a date with a proof; 200-node BFT is the actual in-repo artifact |
| README “Why It Matters” | Implied verification at scale | Names what is modeled, what is implemented, what is absent | Honesty requirement |
| Next milestones | “Full 10M-node hardware-backed validation run” as a milestone | Scale-test program with labeled synthetic stages; no 10M claim until a run exists | A milestone is not evidence |
| `results/README.md` | Documents 100k/500k/10M JSON, CSVs, and analysis files | Explicit inventory: those paths are **not present**; only 20-node and 10k-node BFT reports plus the 2026-03-17 scale report exist | The README cited evidence that was never committed |

## 4. What “40/49” means here

- **40** matrix rows carry a machine-checked core: a Lean theorem, a proved bound, a derived identity, or a closed refinement.
- **32** of the 49 rows also rest on a named hypothesis or model assumption that the proof consumes rather than discharges. A machine-checked row is not an unconditional row.
- **7** rows are justified by empirical testing or by definition/inspection correspondence only: 12, 13, 14, 16, 19, 20, 42.
- **0** rows are an end-to-end proof of the Go binary. The Go↔Lean correspondence is by definition, pinned vectors, or trace replay, and is labelled as such.

## 5. Map-specific claim ledger

| Claim | Current Map status | Source of truth |
|---|---|---|
| Byzantine resilience | Single-tier 5/9 guard and Chernoff repair are formalized under stated models; deterministic hierarchical composition is **disproved** | Proto rows 1, 17; negative-result note |
| ZK weight proofs | Circuit relation modeled; Groth16/q-SDH knowledge soundness **not** formalized | Proto rows 21, 22, 49 |
| DP / RDP | RDP composition and Gaussian derivation formalized for the modeled scope; deployed accounting is runtime telemetry, not a proof | Proto rows 2, 34–39; Map `sovereign_ops_privacy_*` metrics |
| TPM / XMSS | Attestation and trust surfaces implemented; no end-to-end attestation proof | Proto hardware/TPM notes; Map TPM exporter |
| PQC | Hybrid `x25519-mlkem768` transport path exists; rotation drills are operational, not formal | Map quantum-kex scripts |
| Scale | 10M is a Lean theorem parameter. Reproducible evidence is smaller and labelled: 200-node BFT runs, 1k-node simulator, 500-node scale report | `results/SCALE_REPORT_2026-03-17.md`, `results/analysis/*` |

## 6. Residual gaps (deliberately not closed)

1. **No Lean rebuild in this sync.** The matrix is the source; the build is not re-run here.
2. **No runtime port yet.** Map still re-implements aggregation rather than importing Proto core. Behaviour is ported only in documentation until the runtime PR.
3. **The 100k/500k/10M evidence set is absent.** It is not reconstructed here; fabricating artifacts would repeat the original defect.
4. **DP/RDP deployment accounting** is not tied to the formal accountant by a test in this pass.
5. **Metric provenance is being fixed in the follow-up Grafana PR** (`known_metrics_allowlist.txt` vs. actually exported names), not in this docs PR.

## 7. Next sync

Trigger a new sync when any of these changes: a Proto matrix row status changes, a new Lean file lands, a Map exporter starts/retires a metric, or a release claims a validation date. Update this file with the new Proto SHA, the Map commit, the gates run, and any new residual gap. Never edit this file to soften a claim — add a dated entry.

## 8. Grafana v3 sync (2026-12-04, PR #271)

- Seven dashboards, 148 panel objects (124 data panels, 24 section rows), **128/128 required metrics covered**.
- `scripts/check_dashboard_queries.py` now scans `v3/` as well as the legacy root.
- Allowlist gained `sovereignmap_model_registry_writes_total` (exported by the backend) and commented out `tokenomics_wallet_balance` and `tokenomics_contributions_total`, which are absent from every in-repo exporter and unused by any panel.
- Five 5m aggregates are recording rules in `monitoring/prometheus/alerts/v3_dashboard_rules.yml`; the nonce-events rule is explicitly a documented sum of replay rejections and cleanup removals.
- Not verified: no live Prometheus/Grafana, so panels were not rendered; `promtool` was not run locally (Docker daemon unavailable) and is left to CI's alert-rules job. Screenshots need regeneration after deploy.
