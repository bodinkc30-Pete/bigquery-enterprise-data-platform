"""Reproduce Phase 26 in an isolated historical-scope synthetic lab."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "src/generators/phase26_financial_synth_generator.py",
    "src/validation/phase26_financial_synth_validator.py",
    "data_contracts/phase_26_financial_table_contracts.json",
    "data_contracts/phase_26_bank_grade_synthetic_extension_contract.yml",
    "evidence/phase_26_design_validation.json",
)


def main():
    with tempfile.TemporaryDirectory(prefix="p06-phase26-") as tmp:
        lab = Path(tmp)
        for rel in FILES:
            target = lab / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, target)
        # Reconstruct the historical phase scope; never rewrite public datasets.
        for rel in FILES[:2]:
            subprocess.run(
                [sys.executable, str(lab / rel)], cwd=lab, capture_output=True, check=True
            )
        result = json.loads((lab / "evidence/phase_26_generator_validation.json").read_text())
        assert result["status"] == "PASS"
        manifest = json.loads(
            (ROOT / "data/financial_ops_synth/phase_26_manifest.json").read_text(
                encoding="utf-8-sig"
            )
        )
        for entry in manifest["tables"]:
            name = entry["table"] + ".csv"
            new = (lab / "data/financial_ops_synth" / name).read_bytes()
            old = (ROOT / "data/financial_ops_synth" / name).read_bytes().replace(b"\r\n", b"\n")
            assert (
                hashlib.sha256(new).hexdigest()
                == entry["sha256"]
                == hashlib.sha256(old).hexdigest()
            ), name
        print(
            json.dumps(
                {
                    "mode": "ISOLATED_HISTORICAL_PHASE26_REPLAY",
                    "status": result["status"],
                    "passed": result["passed"],
                    "checks": result["check_count"],
                    "rows": result["total_rows"],
                    "tables": result["table_count"],
                    "published_hashes_matched": len(manifest["tables"]),
                    "failure_detectors": sum(result["controlled_failure_detection"].values()),
                    "cloud_calls": 0,
                },
                indent=2,
            )
        )


if __name__ == "__main__":
    main()
