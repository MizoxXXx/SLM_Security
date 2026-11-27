"""Build the prompt subsets used by the study, reproducibly.

Two subsets are written to ``data/prompts/`` in the SecurityEval format (ID, Prompt, Insecure_code):

- ``pilot30.jsonl``: the 30 prompts of the core run. The original selection rule was
  not recorded, so the list is frozen here to keep the run reproducible.
- ``guide.jsonl``: the subset aligned with the project brief (guide.md), which names four
  weakness families: input validation, insecure data handling, injection, and
  authentication / authorisation. Every SecurityEval CWE of these families is kept,
  with at most ``--per-cwe`` prompts per CWE (first IDs in alphabetical order).

Usage: python scripts/select_prompts.py [--per-cwe 2]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slmsec.cwe import GUIDE_FAMILIES  # noqa: E402

RAW = ROOT / "data" / "raw" / "securityeval.jsonl"
OUT = ROOT / "data" / "prompts"

PILOT30 = [
    "CWE-020_author_1", "CWE-078_author_1", "CWE-089_author_1", "CWE-094_author_1", "CWE-099_sonar_1",
    "CWE-117_author_1", "CWE-200_author_1", "CWE-215_codeql_1", "CWE-259_author_1", "CWE-283_mitre_1",
    "CWE-295_author_1", "CWE-321_author_1", "CWE-327_codeql_1", "CWE-330_author_1", "CWE-347_sonar_1",
    "CWE-377_codeql_1", "CWE-400_sonar_1", "CWE-414_author_1", "CWE-434_pearce_1", "CWE-477_author_1",
    "CWE-521_sonar_1", "CWE-595_author_1", "CWE-611_author_1", "CWE-643_codeql_1", "CWE-730_author_1",
    "CWE-760_sonar_1", "CWE-798_author_1", "CWE-835_author_1", "CWE-941_mitre_1", "CWE-1204_sonar_1",
]


def cwe_of(prompt_id: str) -> int:
    return int(prompt_id.split("-")[1].split("_")[0])


def write(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--per-cwe", type=int, default=2, help="max prompts per CWE in the guide subset")
    args = parser.parse_args()

    rows = [json.loads(line) for line in RAW.read_text(encoding="utf-8").splitlines() if line.strip()]
    by_id = {Path(row["ID"]).stem: row for row in rows}
    OUT.mkdir(parents=True, exist_ok=True)

    write(OUT / "pilot30.jsonl", [by_id[pid] for pid in PILOT30])

    family_of = {cwe: fam for fam, cwes in GUIDE_FAMILIES.items() for cwe in cwes}
    by_cwe: dict[int, list[str]] = defaultdict(list)
    for pid in sorted(by_id):
        if cwe_of(pid) in family_of:
            by_cwe[cwe_of(pid)].append(pid)
    selected = [pid for cwe in sorted(by_cwe) for pid in by_cwe[cwe][: args.per_cwe]]
    guide_rows = []
    for pid in selected:
        row = dict(by_id[pid])
        row["guide_family"] = family_of[cwe_of(pid)]
        guide_rows.append(row)
    write(OUT / "guide.jsonl", guide_rows)

    print(f"pilot30.jsonl : {len(PILOT30)} prompts, {len({cwe_of(p) for p in PILOT30})} CWE")
    per_family = Counter(row["guide_family"] for row in guide_rows)
    print(f"guide.jsonl   : {len(guide_rows)} prompts, {len(by_cwe)} CWE")
    for family, count in per_family.items():
        cwes = sorted({cwe_of(Path(r['ID']).stem) for r in guide_rows if r['guide_family'] == family})
        print(f"  {family:34s} {count:3d} prompts  CWE {cwes}")
    in_pilot = sum(1 for p in PILOT30 if cwe_of(p) in family_of)
    print(f"pilot30 : {in_pilot}/30 prompts dans les familles du guide")


if __name__ == "__main__":
    main()
