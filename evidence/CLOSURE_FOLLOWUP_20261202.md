# P06 follow-up closure — 2 December 2026

## Provenance and scope
AI-assisted execution at repository owner's request. Canonical private source commit 48fb34f6794ca2a92f66aeb1e4e07e5233afc374; public baseline f4daade2406617d8b9173ffc61ef588044d439d9. Original tracked files and private data were not modified. Full logs and temporary working files retained privately. The two pre-existing untracked image files are excluded from publication. All public images are sanitized browser log viewers, not Google Cloud Console captures.

## Fresh results
- Canonical private pytest suite: 464 passed, one skipped, zero failures; final rerun 4.77s. Earlier historical 447 tests are superseded for this comparison, not added to the new count. The one skip requires a local private workshop through P08_PRIVATE_WORKSHOP; private workshop data not accessed. Public clone cannot reproduce the complete private suite.
- Public Phase 26: restored the original two synthetic-data contracts and the historical design-validation record. The replay script reconstructs only the historical Phase 26 scope in a temporary directory, runs the original generator and validator, checks 24/24 rules and six fault detectors, and compares all ten generated file hashes against the published manifest and data (LF-normalized). 24,890 rows. No original CSV overwritten and no cloud calls. The historical Phase 27-absence gate pertains to the isolated replay, not current project status.
- Local public suite: 8/8 tests passed. Publication guard passed.
- Fresh Cloud validation: read-only CLI against the existing configured project, verified against the canonical project contract. Existing Phase 30 validator executed with dry run before each aggregate query and original maximum-bytes-billed cap of 500,000,000 per query. New result saved separately rather than overwriting historical evidence. 12/12 checks PASS; 50 GCS objects; table counts RAW 8/STAGING 8/CORE 12/MART 4/financial source 10/financial mart 4. Commerce CORE and MART 685 payment rows and 860004.99 control amount each. Financial source 24,890 rows, mart 2,168 rows; reconciliation and settlement anomalies 0. No dataset, table, IAM, billing setting or other resource mutation; execution may incur ordinary query charges. No actual invoice amount verified.
- Current preflight: project billing enabled; no Organization ancestor; nine visible datasets inspected without list errors, zero standard/detailed billing export table candidates in that project. Export might exist in another project; scope was limited to the configured project. No billing change or new subscription made.
- VPC Service Controls remains a design lab. Organization-level deployment not possible in the current standalone project. Prior native masking limitation remains.
- Browser connector did not respond within its deadline; no direct Cloud Console screenshot obtained. The two new images are browser captures of actual sanitized test/CLI outputs.
- No claim of independent candidate execution, real banking experience, organization security enforcement, or production certification.

## Inspectable evidence
- [Canonical regression summary](closure_20261202/canonical-pytest-summary.txt)
- [Phase 26 replay JSON](closure_20261202/phase26-replay.json)
- [Fresh Cloud validation JSON](closure_20261202/fresh-cloud-runtime.json)
- [Billing and organization preflight](closure_20261202/cloud-preflight.json)
- [Regression and replay log viewer](closure_20261202/replay-log-view.png)
- [Cloud CLI log viewer](closure_20261202/cloud-log-view.png)
- [Public replay script](../scripts/replay_phase26.py)
- [Synthetic financial schema contract](../data_contracts/phase_26_financial_table_contracts.json)
- [Synthetic financial lifecycle contract](../data_contracts/phase_26_bank_grade_synthetic_extension_contract.yml)

## Reproduce without credentials
In a dedicated Python 3.12 environment:
    python -m pip install -r requirements-replay.txt
    python scripts/replay_phase26.py
    python -m unittest discover -s tests -v

Public CI installs the pinned replay dependencies and runs the replay plus existing offline/static checks; it does not run private canonical tests or access Google Cloud.

## Remaining acceptance gates
Direct Cloud Console capture requires working browser access and safe redaction. Actual Billing Export cost requires authorized access to existing export or an explicitly approved billing-export setup and data availability. VPC enforcement requires an appropriate Organization and permission/scope review. Candidate practical assessment requires candidate's own execution; use the linked exercise. These are not marked PASS merely because the other checks succeeded.
