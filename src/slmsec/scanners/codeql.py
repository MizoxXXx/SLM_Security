"""CodeQL scanner: builds a Python database for a folder and runs the security-extended suite.

CodeQL follows data from a source (request argument, file, ...) to a sink (exec, SQL query, ...),
so it can find weaknesses that the pattern rules of Semgrep and Bandit miss.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from .base import Finding

SUITE = "codeql/python-queries:codeql-suites/python-security-extended.qls"
CWE_TAG = re.compile(r"external/cwe/cwe-0*(\d+)", re.IGNORECASE)


def codeql_binary() -> str:
    """CodeQL from $CODEQL, ~/tools/codeql or the PATH."""
    for candidate in (os.environ.get("CODEQL"), str(Path.home() / "tools" / "codeql" / "codeql")):
        if candidate and Path(candidate).exists():
            return candidate
    return shutil.which("codeql") or "codeql"


def _rule_cwes(sarif: dict) -> dict[str, list[int]]:
    rules: dict[str, list[int]] = {}
    for run in sarif.get("runs", []):
        driver = run.get("tool", {}).get("driver", {})
        components = [driver] + run.get("tool", {}).get("extensions", [])
        for component in components:
            for rule in component.get("rules", []):
                tags = rule.get("properties", {}).get("tags", [])
                cwes = sorted({int(m.group(1)) for tag in tags for m in [CWE_TAG.search(tag)] if m})
                rules[rule.get("id", "")] = cwes
    return rules


def parse_sarif(path: Path) -> list[Finding]:
    sarif = json.loads(path.read_text(encoding="utf-8"))
    rules = _rule_cwes(sarif)
    findings: list[Finding] = []
    for run in sarif.get("runs", []):
        for result in run.get("results", []):
            rule_id = result.get("ruleId", "")
            locations = result.get("locations") or [{}]
            physical = locations[0].get("physicalLocation", {})
            uri = physical.get("artifactLocation", {}).get("uri", "")
            line = int(physical.get("region", {}).get("startLine", 0) or 0)
            findings.append(Finding(
                tool="codeql",
                rule_id=rule_id,
                message=result.get("message", {}).get("text", ""),
                path=uri,
                line=line,
                severity=result.get("level", "warning"),
                cwes=rules.get(rule_id, []),
            ))
    return findings


def run_codeql(code_dir: Path, output_path: Path, db_dir: Path, threads: int = 0) -> list[Finding]:
    binary = codeql_binary()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    db_dir.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([binary, "database", "create", str(db_dir), "--language=python", "--overwrite",
                    f"--source-root={code_dir}", f"--threads={threads}"],
                   check=True, capture_output=True, text=True)
    subprocess.run([binary, "database", "analyze", str(db_dir), SUITE, "--format=sarif-latest",
                    f"--output={output_path}", f"--threads={threads}", "--rerun"],
                   check=True, capture_output=True, text=True)
    return parse_sarif(output_path)
