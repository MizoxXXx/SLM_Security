from __future__ import annotations

import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slmsec.cwe import cwe_name  # noqa: E402


def tex_escape(value: str) -> str:
    text = str(value)
    for old, new in [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]:
        text = text.replace(old, new)
    return text


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def coverage_table() -> None:
    prompts = read_jsonl(ROOT / "data" / "raw" / "securityeval.jsonl")
    targets = []
    for row in prompts:
        pid = Path(row["ID"]).stem
        targets.append(int(pid.split("-")[1].split("_")[0]))
    targets = sorted(set(targets))
    # Attributed references: only findings in the insecure body, import-only rules excluded.
    findings = [item for item in read_jsonl(ROOT / "results" / "findings" / "attributed_references.jsonl")
                if item.get("counted", True)]
    if not findings:
        findings = read_jsonl(ROOT / "results" / "findings" / "references_findings.jsonl")
    by_prompt = defaultdict(list)
    for item in findings:
        by_prompt[item["prompt_id"]].append(item)

    lines = [
        r"\begingroup\small",
        r"\begin{longtable}{l p{7.2cm} rrr}",
        r"\caption{Couverture des analyseurs sur les 69 CWE de SecurityEval.}",
        r"\label{tab:cwe_coverage}\\",
        r"\toprule",
        r"CWE & Nom & Semgrep & Bandit & Union \\",
        r"\midrule",
        r"\endfirsthead",
        r"\toprule",
        r"CWE & Nom & Semgrep & Bandit & Union \\",
        r"\midrule",
        r"\endhead",
        r"\bottomrule",
        r"\endfoot",
    ]
    counts = {"semgrep": 0, "bandit": 0, "union": 0}
    for cwe in targets:
        ids = [pid for pid in by_prompt if int(pid.split("-")[1].split("_")[0]) == cwe]
        detected = {}
        for tool in ("semgrep", "bandit"):
            detected[tool] = any(
                any(cwe in item.get("cwes", []) for item in by_prompt[pid] if item["tool"] == tool)
                for pid in ids
            )
        detected["union"] = any(
            any(cwe in item.get("cwes", []) for item in by_prompt[pid])
            for pid in ids
        )
        for tool in counts:
            counts[tool] += int(detected[tool])
        mark = lambda value: r"\checkmark" if value else "--"
        lines.append(
            f"CWE-{cwe:03d} & {tex_escape(cwe_name(cwe))} & {mark(detected['semgrep'])} & "
            f"{mark(detected['bandit'])} & {mark(detected['union'])} \\\\"
        )
    lines += [
        r"\midrule",
        f"\\multicolumn{{2}}{{l}}{{Total couvert}} & {counts['semgrep']} & {counts['bandit']} & {counts['union']} \\\\",
        r"\end{longtable}",
        r"\endgroup",
    ]
    out = ROOT / "report" / "tables" / "cwe_coverage.tex"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} ({len(targets)} CWE, {counts})")


def copy_assets() -> None:
    pairs = [
        (ROOT / "results" / "tables", ROOT / "report" / "tables"),
        (ROOT / "results" / "figures", ROOT / "report" / "figures"),
    ]
    for src, dst in pairs:
        if not src.exists():
            continue
        dst.mkdir(parents=True, exist_ok=True)
        for path in src.iterdir():
            if path.is_file():
                shutil.copy2(path, dst / path.name)
    print("copied tables and figures")


if __name__ == "__main__":
    coverage_table()
    if "--copy" in sys.argv:
        copy_assets()
