# Sovereign Map Grafana v3

Role-based dashboards for the full Map metric surface. Provisioned by the `Sovereign Map v3 Dashboards` provider in [`dashboards.yml`](../dashboards.yml) into the folder `Sovereign Map / v3` (Grafana provisioning treats the folder as one title; the slash is part of the name).

Datasource: the `datasource` template variable (Prometheus, UID `prometheus` by default). A `job` variable filters the `up` panel only; other panels are cluster-wide. Windows are fixed (`5m` rates, p95 where a histogram exists) so every query stays static and checkable by `scripts/check_dashboard_queries.py`.

## Coverage

| Dashboard | Panels | Required metrics | Covered | Missing |
| --- | ---: | ---: | ---: | --- |
| Sovereign Map v3 — Mission Control | 19 | 12 | 12 | 0 |
| Sovereign Map v3 — FL Convergence | 23 | 22 | 22 | 0 |
| Sovereign Map v3 — BFT & Aggregation | 13 | 13 | 13 | 0 |
| Sovereign Map v3 — Security, TPM, PQC | 37 | 32 | 32 | 0 |
| Sovereign Map v3 — Hardware Acceleration | 17 | 11 | 11 | 0 |
| Sovereign Map v3 — Tokenomics | 27 | 30 | 30 | 0 |
| Sovereign Map v3 — SLO & Latency | 12 | 8 | 8 | 0 |
| **Total** | **148** | **128** | **128** | **0** |

`Required` is the v3 coverage list from the sync brief. Every row is checked by the generator that produced this file; a missing metric would show here rather than silently disappear.

## Panel → metric index

### Sovereign Map v3 — Mission Control

| Panel | Metrics |
| --- | --- |
| Active nodes | `sovereignmap_active_nodes` |
| Consensus active nodes | `sovereign_consensus_active_nodes` |
| Consensus quorum size | `sovereign_consensus_quorum_size` |
| FL round | `sovereignmap_fl_round` |
| FL accuracy | `sovereignmap_fl_accuracy` |
| FL loss | `sovereignmap_fl_loss` |
| Verification ratio | `sovereign_fl_verification_ratio` |
| Tokenomics verification ratio | `tokenomics_fl_verification_ratio` |
| Attack success rate | `sovereign_ops_attack_success_rate_pct` |
| Detection precision | `sovereign_ops_detection_precision_pct` |
| Privacy epsilon (cumulative) | `sovereign_ops_privacy_cumulative_epsilon` |
| Privacy epsilon target | `sovereign_ops_privacy_epsilon_target` |
| FL accuracy over time | `sovereignmap_fl_accuracy` |
| FL loss over time | `sovereignmap_fl_loss` |
| Round rate | `sovereignmap_fl_rounds_total` |
| Privacy epsilon vs target | `sovereign_ops_privacy_cumulative_epsilon`, `sovereign_ops_privacy_epsilon_target` |
| Scrape targets up | `up` |

### Sovereign Map v3 — FL Convergence

| Panel | Metrics |
| --- | --- |
| Accuracy | `sovereignmap_fl_accuracy` |
| Loss | `sovereignmap_fl_loss` |
| Round | `sovereignmap_fl_round` |
| Round rate | `sovereignmap_fl_rounds_total` |
| Round duration (p50 / p95) | `sovereignmap_fl_round_duration_seconds_bucket` |
| Client error rate | `sovereignmap_fl_client_error_total` |
| LLM policy updates | `sovereignmap_llm_policy_valid_updates_total`, `sovereignmap_llm_policy_rejected_updates_total` |
| Mobile gradient verification rate | `sovereignmap_mobile_gradient_verify_total` |
| Model persistence latency p95 | `sovereignmap_model_persistence_latency_seconds_bucket` |
| Model registry writes | `sovereignmap_model_registry_writes_total` |
| Rounds verified | `sovereign_fl_rounds_verified` |
| Rounds failed | `sovereign_fl_rounds_failed` |
| Average confidence (bps) | `sovereign_fl_avg_confidence_bps`, `tokenomics_fl_average_confidence_bps` |
| Compression ratio | `fl_compression_ratio` |
| Quantization bits | `fl_quantization_bits` |
| DP noise multiplier | `fl_dp_noise_multiplier` |
| Aggregation path rate | `fl_aggregation_path_total` |
| Self-healing events | `fl_self_healing_events_total` |
| Aggregator throttles | `fl_aggregator_throttles_total` |
| Straggler rate | `sovereign_ops_fl_straggler_rate_pct` |

### Sovereign Map v3 — BFT & Aggregation

| Panel | Metrics |
| --- | --- |
| Active nodes | `sovereign_consensus_active_nodes` |
| Quorum size | `sovereign_consensus_quorum_size` |
| Open rounds | `sovereign_consensus_open_rounds` |
| Async aggregation rounds | `sovereign_aggregation_async_rounds_total` |
| Churn (joins / leaves) | `sovereign_aggregation_churn_joins_total`, `sovereign_aggregation_churn_leaves_total` |
| Stale drops | `sovereign_aggregation_stale_drops_total` |
| Average staleness | `sovereign_aggregation_staleness_avg_seconds` |
| Attack success rate | `sovereign_ops_attack_success_rate_pct` |
| Detection precision | `sovereign_ops_detection_precision_pct` |
| Validator attestation series | `sovereign_validators_stale_attestation_total`, `sovereign_validators_missing_attestation_total`, `sovereign_validators_attestation_failures_total` |

### Sovereign Map v3 — Security, TPM, PQC

| Panel | Metrics |
| --- | --- |
| Certificates | `tpm_certificates_total` |
| Verified | `tpm_certificates_verified_total` |
| Revoked | `tpm_certificates_revoked_total` |
| CA certificate valid | `tpm_ca_certificate_valid` |
| CRL size | `tpm_crl_size` |
| Trust verification p95 | `tpm_trust_verification_duration_seconds_bucket` |
| Trust verification failures | `tpm_trust_verification_failures_total` |
| Trust cache hit/miss rate | `tpm_trust_cache_hits_total`, `tpm_trust_cache_misses_total` |
| Message verification p95 | `tpm_message_verification_duration_seconds_bucket` |
| Attestation events | `tpm_node_attestation_events_total` |
| Attestation latency | `tpm_node_attestation_latency_ms` |
| Attestation events | `tpm_node_attestation_events_total` |
| Attestation timestamp age | `tpm_node_last_attestation_timestamp_seconds` |
| Message events | `tpm_message_events_total` |
| Cache events | `mohawk_tpm_cache_events_total` |
| Lock wait p95 | `mohawk_tpm_lock_wait_seconds_bucket` |
| Nonce events (rejections + cleanups) | `mohawk_tpm_nonce_cleanup_removed_total`, `mohawk_tpm_nonce_replay_rejections_total` |
| Nonce cleanup | `mohawk_tpm_nonce_cleanup_removed_total`, `mohawk_tpm_nonce_cleanup_runs_total` |
| Prewarmed nodes | `mohawk_tpm_prewarm_warmed_nodes_total` |
| Ops lock wait p95 (5m) | `sovereign_ops_tpm_lock_wait_p95_seconds_5m` |
| Ops cache events/s (5m) | `sovereign_ops_tpm_cache_events_per_second_5m` |
| Ops nonce events/s (5m) | `sovereign_ops_tpm_nonce_events_per_second_5m` |
| Attestation latency | `sovereign_ops_attestation_latency_ms` |
| TEE EPC utilization | `sovereign_ops_tee_epc_utilization_pct` |
| TEE attestation failures | `fl_tee_attestation_failures_total` |
| Proof verifications | `mohawk_proof_verifications_total` |
| Proof verification latency p95 | `mohawk_proof_verification_latency_seconds_bucket` |
| Ledger entries | `mohawk_ledger_entries` |
| Ledger events | `mohawk_ledger_events_total` |
| Privacy epsilon (cumulative) | `sovereign_ops_privacy_cumulative_epsilon` |
| Privacy epsilon target | `sovereign_ops_privacy_epsilon_target` |
| Privacy epsilon vs target | `sovereign_ops_privacy_cumulative_epsilon`, `sovereign_ops_privacy_epsilon_target` |

### Sovereign Map v3 — Hardware Acceleration

| Panel | Metrics |
| --- | --- |
| GPU memory | `fl_gpu_memory_usage_bytes` |
| GPU utilization | `fl_gpu_utilization_percent` |
| NPU memory | `fl_npu_memory_usage_bytes` |
| NPU utilization | `fl_npu_utilization_percent` |
| GPU / NPU utilization | `fl_gpu_utilization_percent` |
| GPU / NPU memory | `fl_gpu_memory_usage_bytes` |
| NPU utilization | `fl_npu_utilization_percent` |
| NPU memory | `fl_npu_memory_usage_bytes` |
| NPU temp | `sovereign_ops_npu_temp_c` |
| TPM temp | `sovereign_ops_tpm_temp_c` |
| CXL utilization / throughput | `sovereign_ops_cxl_utilization_pct`, `sovereign_ops_cxl_throughput_gbps` |
| Process CPU | `process_cpu_seconds_total` |
| Process resident memory | `process_resident_memory_bytes` |
| Node CPU | `node_cpu_seconds_total` |

### Sovereign Map v3 — Tokenomics

| Panel | Metrics |
| --- | --- |
| Token supply | `tokenomics_token_supply_total`, `tokenomics_token_supply_minted` |
| Mint rate | `tokenomics_mint_rate_per_min` |
| Chain height | `tokenomics_chain_height` |
| Validators | `tokenomics_validator_count` |
| Bridge flow | `tokenomics_bridge_inflow_per_min`, `tokenomics_bridge_outflow_per_min`, `tokenomics_bridge_net_flow_per_min` |
| Bridge escrow | `tokenomics_bridge_escrow_total` |
| Bridge ratios | `tokenomics_bridge_collateral_ratio_percent`, `tokenomics_bridge_settlement_share_percent` |
| 24h volume | `tokenomics_bridge_volume_24h` |
| Transfers | `tokenomics_bridge_transfers_total` |
| Active routes | `tokenomics_bridge_routes_active` |
| FL verification ratio | `tokenomics_fl_verification_ratio` |
| Average confidence (bps) | `tokenomics_fl_average_confidence_bps` |
| Stake participation | `tokenomics_stake_participation_ratio` |
| Staked collateral | `tokenomics_staked_collateral` |
| Concentration | `tokenomics_stake_concentration_gini`, `tokenomics_top_10_holder_concentration` |
| Wallets | `tokenomics_unique_wallets_count`, `tokenomics_wallet_average_balance` |
| Balance buckets | `tokenomics_wallets_by_balance_bucket_large`, `tokenomics_wallets_by_balance_bucket_medium`, `tokenomics_wallets_by_balance_bucket_small` |
| Wallet liquidity ratio | `tokenomics_wallet_liquidity_ratio` |
| Governance total stake | `sovereign_ops_governance_total_stake` |
| Governance stake concentration | `sovereign_ops_governance_stake_concentration_pct` |
| Governance reward APY | `sovereign_ops_governance_reward_apy_pct` |
| Governance slashing events | `sovereign_ops_governance_slashing_events_total` |

### Sovereign Map v3 — SLO & Latency

| Panel | Metrics |
| --- | --- |
| HTTP p95 (5m) | `sovereign_ops_http_request_p95_ms_5m` |
| Flask request rate | `flask_http_request_total` |
| Flask request duration p95 | `flask_http_request_duration_seconds_bucket` |
| Control actions | `sovereign_ops_control_actions_total` |
| Control action rate | `sovereign_ops_control_actions_total` |
| Control actions/s (5m) | `sovereign_ops_control_actions_per_second_5m` |
| Control actions per second | `sovereign_ops_control_actions_per_second_5m` |
| Prometheus requests | `prometheus_http_requests_total` |
| Prometheus request duration | `prometheus_http_request_duration_seconds_count`, `prometheus_http_request_duration_seconds_sum` |

## Metric provenance

| Metric / group | Source |
| --- | --- |
| `sovereign_ops_http_request_p95_ms_5m`, `sovereign_ops_control_actions_per_second_5m`, `sovereign_ops_tpm_lock_wait_p95_seconds_5m`, `sovereign_ops_tpm_cache_events_per_second_5m`, `sovereign_ops_tpm_nonce_events_per_second_5m` | Recording rules in [`monitoring/prometheus/alerts/v3_dashboard_rules.yml`](../../../../monitoring/prometheus/alerts/v3_dashboard_rules.yml), derived from exported histograms/counters |
| `sovereignmap_fl_round_duration_seconds_*`, `sovereignmap_model_persistence_latency_seconds_*`, `tpm_*_duration_seconds_*`, `mohawk_proof_verification_latency_seconds_bucket`, `mohawk_tpm_lock_wait_seconds_bucket` | Histogram buckets exported by the backend, TPM exporter, or Go metrics |
| `sovereignmap_model_registry_writes_total` | Counter in `sovereignmap_production_backend_v2.py` |
| `mohawk_tpm_nonce_events_per_second_5m` | Recording rule sums replay rejections + cleanup removals; the repo has no single nonce-event counter |
| `tokenomics_wallet_balance`, `tokenomics_contributions_total` | **Not used.** Absent from every in-repo exporter; allowlist entries are commented out (see below) |

## Validation

```bash
python3 scripts/check_dashboard_queries.py   # allowlist + v3 subdir
docker run --rm -v "$PWD":/workspace -w /workspace prom/prometheus:v2.48.0 \
  check rules monitoring/prometheus/alerts/v3_dashboard_rules.yml
```

The first command passed on 2026-12-04, including the v3 directory. The promtool command was not run in this environment (Docker daemon unavailable); CI's alert-rules job runs it on the PR.

## Known gaps / notes

- No live Prometheus or Grafana was available in this environment. Panels were validated for JSON structure, unique panel IDs, 24-column layout, and allowlist membership, but not rendered. Regenerate `docs/screenshots/grafana-*.png` after deploy.
- `tokenomics_wallet_balance` and `tokenomics_contributions_total` were in the old allowlist but are not exported by any in-repo exporter. They are commented out in `scripts/known_metrics_allowlist.txt` and have no panel. If an external exporter defines them, re-enable with the exporter reference.
- `sovereign_ops_tpm_nonce_events_per_second_5m` is a derived recording rule, not a sensor. Its definition is in the rules file and is intentionally explicit.
