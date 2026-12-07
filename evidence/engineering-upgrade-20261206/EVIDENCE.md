# P06 engineering upgrade (6-7 December 2026)

Baseline: c3c4f2d. Public synthetic Phase 26 only. Existing cloud evidence and SQL/dbt/Terraform architecture retained.

- Python 3.12 replay locked with uv; dbt environment unchanged.
- Seven original Python ASTs matched after formatting, before intentional validator changes. Ruff E7/E9/F: 20 findings to zero, no scoped exceptions remaining.
- Nine added actual-validator tests: five failed before fixes, all nine passed after. Settlement deductions now reconcile to source refunds/reversals by transaction; settlement items must be SETTLED. Email-pattern scan covers all rows and column dtypes. This is not comprehensive PII detection.
- Local tests: 8 to 17, all passing. Isolated historical Phase 26 replay unchanged: 24/24 checks, 24,890 rows, ten table hashes match, six original failure detectors, zero cloud calls. Terraform formatting passed; no fresh infrastructure validation or deployment.
- Red test log retains failure evidence with local path prefixes redacted; text logs normalized to UTF-8/LF.

![Before: actual local log viewer](before-log-view.png)
![After: actual local log viewer](after-log-view.png)

No new native BigQuery UI capture or cloud execution. Billing, organization enforcement, Secret Manager and workload identity federation remain unverified. Existing Phase 24 Pub/Sub/Dataflow runtime and Phase 21 IAM evidence reviewed below. No comparative performance or production-banking claim. Hosted CI passed both jobs on c777100; see run 47781486850 below.

## Hosted CI and existing capability review

[Run 47781486850](https://github.com/bodinkc30-Pete/bigquery-enterprise-data-platform/actions/runs/47781486850): publication-safety and terraform-static passed. Two Node.js 20 action deprecation warnings; action-version maintenance deferred. No fresh cloud calls.

![Native GitHub Actions run page](github-actions-pilot.png)

- [Historical Phase 24 streaming](../phase_24_streaming_runtime_final.json): 18/18 checks, 11 distinct events, 23 output rows, 12 duplicate extra rows, one dead-letter and corrected recovery. At-least-once, not exactly-once; resources torn down.
- [Historical Terraform teardown](../phase_24_terraform_zero_drift.json): 18/18 checks, zero drift.
- [Historical Phase 21 IAM](../phase_21_security_runtime.json): 16/16 checks, three keyless identities and zero user-managed keys. Native dynamic masking required organization; SQL masked projection fallback. Phase 24 project-level subscriber scope merits least-privilege review before redeployment.
- dbt uses OAuth and environment project configuration. No Secret Manager or workload identity federation deployment verified. Billing, organization enforcement and fresh native console evidence remain deferred.

## SHA-256 (committed evidence bytes)
- after-format-replay.txt: eadab67189d1f96db159788ea2d3fe47a4c75228ec2b5899515cb69779c41f56
- after-format-tests.txt: b8ec86c3e20e7a3ec8c9dde4347ab327768e926ad8e3234a92a1f4b75724f083
- after-lint.txt: b2a588b384f6be753eae1fb893b49b0d33c4931e8a39c6576453bcf908d6e1ed
- after-log-view.png: 8a5b307cbea33b605a015644e50179ec6605269e5682a3172748c0024707e451
- after-replay.txt: eadab67189d1f96db159788ea2d3fe47a4c75228ec2b5899515cb69779c41f56
- after-tests.txt: a2caabbbfa20e1bb5fed2677aeebda4841af157f31a21854d6b1a725f7865b86
- before-lint.txt: 180102a7842d80b84af12e82569b9149b3cd406680aa797728cae4f5715d84e0
- before-log-view.png: e8dd4e06a262a9c449b13e95f1e9a0746712e98df65a4a1ed7e378b8a326400f
- before-replay.txt: eadab67189d1f96db159788ea2d3fe47a4c75228ec2b5899515cb69779c41f56
- before-tests.txt: 93ba6dfce2da64934d787b89f1ada5ffd773f609221c0704c276d40406a41473
- github-actions-pilot.png: 1852761607d520bb3752e860e5cb9eedc8b6f22e1df100d50937399d6cc6ddb1
- new-contract-before.txt: a503cf6ed056fc43d121f8ec337bda68388f8161d3d1db99713cfda7082d6469
