# Candidate practical assessment — BigQuery P06

Status: NOT ASSESSED. The candidate must execute and explain independently. Use only the public synthetic repository, no Cloud credentials or private data.

## Lab 1 — Reproducibility (25 points)
Create a Python 3.12 virtual environment, install requirements-replay.txt, run scripts/replay_phase26.py, capture your actual terminal with result and exit code. Explain why SHA-256 matches and why the Phase 26 historical gate is scoped to a temporary copy.

## Lab 2 — Data quality and reconciliation (30 points)
In a disposable copy of the synthetic CSVs, identify table grains and currencies; write SQL or Python checks for missing/duplicate settlement item, net = gross - refund - reversal, and totals by settlement date and currency. Demonstrate one deliberate failure and recovery. Show SQL/code, expected/actual output and data counts. Never sum different currencies without explicit conversion.

## Lab 3 — Cloud engineering reasoning (25 points)
Explain RAW -> STAGING -> CORE -> MART; describe partition and clustering predicates, explain processed vs billed bytes and why a 94.78% scan reduction can mean zero billed reduction in the earlier small query. Describe maximum-bytes-billed and dry run, IAM row/column security vs simulated VPC controls.

## Lab 4 — Incident communication (20 points)
Write a short RCA with actor, timestamp, source, symptom, root cause, fix, recovery, validation and prevention. Show Git diff and sanitized screenshot. Explain why a failed validation must not overwrite accepted outputs.

## Pass gate
At least 80/100, and all critical controls (currency grain, fault detection, recovery verification, no private data exposure) must pass. Evaluator must inspect the candidate's outputs and explanation before assigning scores. No score is awarded by this document.
