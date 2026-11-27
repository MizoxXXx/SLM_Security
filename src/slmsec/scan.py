from __future__ import annotations

import argparse
import json
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

from tqdm import tqdm

from .cwe import cwe_name, category, is_top25, owasp_category
from .scanners.bandit import run_bandit
from .scanners.base import Finding
from .scanners.semgrep import run_semgrep
from .utils import ROOT, read_jsonl, slugify, write_json, write_jsonl


def _parse_name(path: str) -> tuple[str, int]:
    stem = Path(path).stem
    if "__s" in stem:
        prompt_id, sample = stem.rsplit("__s", 1)
        try:
            return prompt_id, int(sample)
        except ValueError:
            return stem, 0
    return stem, 0


def _write_code_files(rows: list[dict[str, Any]], code_dir: Path) -> dict[str, dict[str, Any]]:
    if code_dir.exists():
        shutil.rmtree(code_dir)
    code_dir.mkdir(parents=True, exist_ok=True)
    index: dict[str, dict[str, Any]] = {}
    for row in rows:
        code = row.get("code") or ""
        if not code.strip():
            continue
        filename = f"{row['prompt_id']}__s{row['sample_idx']}.py"
        (code_dir / filename).write_text(code, encoding="utf-8")
        index[filename] = row
    return index


def _enrich(finding: Finding, row: dict[str, Any]) -> dict[str, Any]:
    primary = finding.cwes[0] if finding.cwes else None
    return {
        "run_id": row["run_id"],
        "model": row["model"],
        "model_id": row.get("model_id", ""),
        "family": row.get("family", ""),
        "params_b": row.get("params_b"),
        "quant": row.get("quant", ""),
        "prompt_id": row["prompt_id"],
        "target_cwe": row.get("target_cwe"),
        "sample_idx": row.get("sample_idx", 0),
        "tool": finding.tool,
        "rule_id": finding.rule_id,
        "message": finding.message,
        "line": finding.line,
        "severity": finding.severity,
        "confidence": finding.confidence,
        "cwes": finding.cwes,
        "cwe": primary,
        "cwe_name": cwe_name(primary),
        "owasp": owasp_category(primary),
        "category": category(primary),
        "top25": is_top25(primary),
    }


def scan_run(run_dir: Path, tools: list[str], out_dir: Path) -> list[dict[str, Any]]:
    rows = read_jsonl(run_dir / "generations.jsonl")
    if not rows:
        return []
    code_dir = run_dir / "code"
    index = _write_code_files(rows, code_dir)
    raw_dir = out_dir / "raw" / run_dir.name
    raw_dir.mkdir(parents=True, exist_ok=True)

    findings: list[Finding] = []
    if "semgrep" in tools:
        findings.extend(run_semgrep(code_dir, raw_dir / "semgrep.json"))
    if "bandit" in tools:
        findings.extend(run_bandit(code_dir, raw_dir / "bandit.json"))

    enriched = []
    for finding in findings:
        row = index.get(Path(finding.path).name)
        if row is None:
            continue
        enriched.append(_enrich(finding, row))

    write_jsonl(run_dir / "findings.jsonl", enriched)
    return enriched


def scan_references(raw_dataset: Path, tools: list[str], out_dir: Path) -> list[dict[str, Any]]:
    rows = read_jsonl(raw_dataset)
    ref_dir = ROOT / "data" / "references" / "insecure"
    if ref_dir.exists():
        shutil.rmtree(ref_dir)
    ref_dir.mkdir(parents=True, exist_ok=True)
    index: dict[str, dict[str, Any]] = {}
    for row in rows:
        prompt_id = Path(row["ID"]).stem
        filename = f"{prompt_id}.py"
        (ref_dir / filename).write_text(row.get("Insecure_code", ""), encoding="utf-8")
        index[filename] = {
            "run_id": "reference",
            "model": "SecurityEval-Insecure",
            "model_id": "reference",
            "family": "reference",
            "params_b": 0,
            "quant": "none",
            "prompt_id": prompt_id,
            "target_cwe": int(prompt_id.split("-")[1].split("_")[0]),
            "sample_idx": 0,
        }
    raw_dir = out_dir / "raw" / "references"
    raw_dir.mkdir(parents=True, exist_ok=True)
    findings: list[Finding] = []
    if "semgrep" in tools:
        findings.extend(run_semgrep(ref_dir, raw_dir / "semgrep.json"))
    if "bandit" in tools:
        findings.extend(run_bandit(ref_dir, raw_dir / "bandit.json"))
    enriched = []
    for finding in findings:
        row = index.get(Path(finding.path).name)
        if row is None:
            continue
        enriched.append(_enrich(finding, row))
    write_jsonl(out_dir / "references_findings.jsonl", enriched)
    return enriched


def main() -> None:
    parser = argparse.ArgumentParser(description="Run static analyzers on generated code")
    parser.add_argument("--runs", type=Path, default=ROOT / "runs" / "core")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "findings")
    parser.add_argument("--tools", default="semgrep,bandit")
    parser.add_argument("--models", default="all")
    parser.add_argument("--references", action="store_true")
    args = parser.parse_args()

    tools = [item.strip() for item in args.tools.split(",") if item.strip()]
    args.out.mkdir(parents=True, exist_ok=True)

    all_findings: list[dict[str, Any]] = []
    run_dirs = sorted([p for p in args.runs.iterdir() if (p / "generations.jsonl").exists()])
    if args.models != "all":
        wanted = {item.strip() for item in args.models.split(",") if item.strip()}
        run_dirs = [p for p in run_dirs if p.name in wanted or p.name in {slugify(w) for w in wanted}]

    for run_dir in tqdm(run_dirs, desc="models"):
        findings = scan_run(run_dir, tools, args.out)
        all_findings.extend(findings)
        print(f"{run_dir.name}: {len(findings)} findings")

    write_jsonl(args.out / "all_findings.jsonl", all_findings)
    if args.references:
        refs = scan_references(ROOT / "data" / "raw" / "securityeval.jsonl", tools, args.out)
        print(f"references: {len(refs)} findings")

    summary = {
        "runs": len(run_dirs),
        "findings": len(all_findings),
        "by_tool": dict(Counter(row["tool"] for row in all_findings)),
        "by_model": dict(Counter(row["model"] for row in all_findings)),
    }
    write_json(args.out / "scan_summary.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
