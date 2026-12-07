"""Offline fault injection against the actual Phase 26 validator."""

import unittest

import pandas as pd

from src.validation import phase26_financial_synth_validator as validator


class EngineeringContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = validator.load_tables()

    def fixture(self):
        return {name: df.copy(deep=True) for name, df in self.original.items()}

    def test_original_settlement(self):
        self.assertTrue(validator._settlement_valid(self.original))

    def test_missing_settlement_item(self):
        t = self.fixture()
        t["settlement_items"] = t["settlement_items"].iloc[1:]
        self.assertFalse(validator._settlement_valid(t))

    def test_duplicate_settlement_item(self):
        t = self.fixture()
        items = t["settlement_items"]
        t["settlement_items"] = pd.concat([items, items.iloc[:1]], ignore_index=True)
        self.assertFalse(validator._settlement_valid(t))

    def altered_deduction(self, column):
        t = self.fixture()
        items = t["settlement_items"]
        idx = items.index[items[column].gt(0)][0]
        batch_id = items.at[idx, "settlement_batch_id"]
        items.at[idx, column] -= 1
        items.at[idx, "net_amount_minor"] += 1
        batches = t["settlement_batches"]
        mask = batches["settlement_batch_id"].eq(batch_id)
        batches.loc[mask, column] -= 1
        batches.loc[mask, "net_amount_minor"] += 1
        return t

    def test_balanced_but_wrong_refund(self):
        self.assertFalse(validator._settlement_valid(self.altered_deduction("refund_amount_minor")))

    def test_balanced_but_wrong_reversal(self):
        self.assertFalse(
            validator._settlement_valid(self.altered_deduction("reversal_amount_minor"))
        )

    def test_invalid_item_status(self):
        t = self.fixture()
        t["settlement_items"].at[0, "status"] = "PENDING"
        self.assertFalse(validator._settlement_valid(t))

    def test_privacy_clean_synthetic(self):
        self.assertTrue(validator._privacy_clean(self.original))

    def test_privacy_string_dtype(self):
        t = {
            "fixture": pd.DataFrame(
                {"note": pd.Series(["synthetic" + "@example.invalid"], dtype="string")}
            )
        }
        self.assertFalse(validator._privacy_clean(t))

    def test_privacy_after_row_10000(self):
        values = ["safe"] * 10000 + ["synthetic" + "@example.invalid"]
        t = {"fixture": pd.DataFrame({"note": pd.Series(values, dtype="object")})}
        self.assertFalse(validator._privacy_clean(t))
