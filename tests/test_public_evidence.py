"""Offline public evidence and synthetic data checks; no Google Cloud calls."""

import csv, hashlib, json, unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/financial_ops_synth"


def evidence(n):
    return json.loads((ROOT / "evidence" / n).read_text(encoding="utf-8-sig"))


def rows(n):
    with (DATA / (n + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def settle(items, batches, transactions):
    tx = {r["transaction_id"]: r for r in transactions}
    ids = [r["transaction_id"] for r in items]
    if len(ids) != len(set(ids)) or set(ids) != {
        k for k, r in tx.items() if r["status"] == "COMPLETED"
    }:
        return False
    agg = defaultdict(lambda: [0, 0, 0, 0, 0])
    fields = [
        "gross_amount_minor",
        "refund_amount_minor",
        "reversal_amount_minor",
        "net_amount_minor",
    ]
    for r in items:
        g, f, v, n = map(lambda k: int(r[k]), fields)
        if (
            n != g - f - v
            or n < 0
            or g != int(tx[r["transaction_id"]]["transaction_amount_minor"])
            or r["currency"] != tx[r["transaction_id"]]["currency"]
        ):
            return False
        a = agg[(r["settlement_batch_id"], r["settlement_date"], r["currency"])]
        for i, x in enumerate([1, g, f, v, n]):
            a[i] += x
    return dict(agg) == {
        (r["settlement_batch_id"], r["settlement_date"], r["currency"]): [
            int(r[k]) for k in ["item_count"] + fields
        ]
        for r in batches
    }


class PublicChecks(unittest.TestCase):
    def test_manifest_rows(self):
        m = json.loads((DATA / "phase_26_manifest.json").read_text(encoding="utf-8-sig"))
        self.assertEqual(m["generation_mode"], "FULLY_SYNTHETIC_NO_COMPANY_SOURCE")
        self.assertEqual(len(m["tables"]), 10)
        self.assertEqual(sum(len(rows(t["table"])) for t in m["tables"]), 24890)
        for t in m["tables"]:
            self.assertEqual(len(rows(t["table"])), t["rows"])
            # Git line-ending conversion is not content drift.
            normalized = (DATA / (t["table"] + ".csv")).read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(normalized).hexdigest(), t["sha256"])

    def test_keys_currency(self):
        tx = rows("transactions")
        ac = {r["account_id"]: r for r in rows("accounts")}
        self.assertEqual(len({r["transaction_id"] for r in tx}), len(tx))
        self.assertEqual(len({r["idempotency_key"] for r in tx}), len(tx))
        self.assertTrue(all(ac[r["account_id"]]["currency"] == r["currency"] for r in tx))

    def test_settlement(self):
        self.assertTrue(
            settle(rows("settlement_items"), rows("settlement_batches"), rows("transactions"))
        )

    def test_fault_recovery(self):
        items = rows("settlement_items")
        b = rows("settlement_batches")
        t = rows("transactions")
        self.assertFalse(settle(items[1:], b, t))
        self.assertFalse(settle(items + items[:1], b, t))
        self.assertTrue(settle(items, b, t))

    def test_runtime_record(self):
        e = evidence("phase_30_live_runtime_validation.json")
        self.assertEqual((e["passed"], e["check_count"]), (12, 12))
        self.assertEqual(
            (e["financial_source_total_rows"], e["financial_mart_total_rows"]), (24890, 2168)
        )
        self.assertEqual(
            e["financial_reconciliation_anomalies"] + e["financial_settlement_anomalies"], 0
        )
        self.assertFalse(e["cloud_mutation_performed"])

    def test_cost_record(self):
        e = evidence("phase_18_cost_runtime.json")
        a = e["actual_jobs"]
        self.assertEqual(a["wide"]["billed"], a["narrow"]["billed"])
        self.assertAlmostEqual(
            (1 - a["narrow"]["processed"] / a["wide"]["processed"]) * 100, 94.78, places=2
        )
        self.assertEqual(a["guard_reject"]["billed"], 0)

    def test_security_boundary(self):
        e = evidence("phase_21_security_runtime.json")
        self.assertEqual(e["native_dynamic_masking"]["reason"], "ORGANIZATION_REQUIRED")
        self.assertTrue(e["masking_fallback"]["analyst_masked_access"])
        self.assertFalse(evidence("phase_22_policy_simulation.json")["cloud_mutation"])

    def test_incident_record(self):
        e = evidence("phase_23_failure_runtime.json")
        self.assertEqual(
            (e["incident_count"], e["live_bounded_count"], e["local_deterministic_count"]),
            (20, 5, 15),
        )
        self.assertTrue(all(r["detected"] and r["recovered"] for r in e["incidents"]))
