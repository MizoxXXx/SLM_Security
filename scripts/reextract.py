"""Re-run code extraction on stored generations with the fixed extractor.

The raw model outputs are untouched; only ``code`` and ``syntax_valid`` are recomputed.
The previous values are kept in ``code_v1`` / ``syntax_valid_v1`` and the original file
is backed up as ``generations_v1.jsonl``.

Usage: python scripts/reextract.py runs/core
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slmsec.extract import combine_and_extract  # noqa: E402


def main() -> None:
    runs = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "runs" / "core"
    for path in sorted(runs.glob("*/generations.jsonl")):
        backup = path.with_name("generations_v1.jsonl")
        if not backup.exists():
            shutil.copy2(path, backup)
        rows = [json.loads(line) for line in backup.read_text(encoding="utf-8").splitlines() if line.strip()]
        changed = 0
        with path.open("w", encoding="utf-8") as handle:
            for row in rows:
                code, valid = combine_and_extract(row["prompt"], row["raw_output"])
                row.setdefault("code_v1", row["code"])
                row.setdefault("syntax_valid_v1", row["syntax_valid"])
                changed += code != row["code_v1"]
                row["code"], row["syntax_valid"] = code, valid
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"{path.parent.name}: {len(rows)} generations, {changed} re-extracted differently")


if __name__ == "__main__":
    main()
