from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Any

from .base import Finding, find_tool


CUSTOM_RULES = Path(__file__).resolve().parents[3] / "configs" / "custom_rules.yaml"

SEMGREP_CONFIGS = [
    "p/python",
    "p/security-audit",
    "p/secrets",
    "p/cwe-top-25",
    "p/owasp-top-ten",
]


def _cwe_numbers(value: Any) -> list[int]:
    if value is None:
        return []
    if isinstance(value, str):
        values = [value]
    elif isinstance(value, (list, tuple)):
        values = list(value)
    else:
        values = [str(value)]
    import re

    numbers = []
    for item in values:
        for match in re.finditer(r"CWE-(\d+)", str(item), re.IGNORECASE):
            numbers.append(int(match.group(1)))
    return sorted(set(numbers))


def run_semgrep(code_dir: Path, output_path: Path) -> list[Finding]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    command = [
        find_tool("semgrep"),
        "scan",
        "--json",
        "--metrics",
        "off",
        "--disable-version-check",
        "--jobs",
        "1",
        "--output",
        str(output_path),
    ]
    for config in SEMGREP_CONFIGS:
        command.extend(["--config", config])
    if CUSTOM_RULES.exists():
        command.extend(["--config", str(CUSTOM_RULES)])
    command.append(str(code_dir))

    env = os.environ.copy()
    env["SEMGREP_SEND_METRICS"] = "off"
    env["SEMGREP_ENABLE_VERSION_CHECK"] = "0"
    result = subprocess.run(command, capture_output=True, text=True, env=env)
    if result.returncode not in (0, 1):
        raise RuntimeError(f"semgrep failed ({result.returncode}): {result.stderr[-2000:]}")

    payload = json.loads(output_path.read_text(encoding="utf-8"))
    findings: list[Finding] = []
    for item in payload.get("results", []):
        extra = item.get("extra", {}) or {}
        metadata = extra.get("metadata", {}) or {}
        findings.append(
            Finding(
                tool="semgrep",
                rule_id=item.get("check_id", "unknown"),
                message=extra.get("message", ""),
                path=item.get("path", ""),
                line=int((item.get("start", {}) or {}).get("line", 0) or 0),
                severity=str(extra.get("severity", "unknown")).lower(),
                confidence=str(metadata.get("confidence", "unknown")).lower(),
                cwes=_cwe_numbers(metadata.get("cwe")),
                metadata={
                    "owasp": metadata.get("owasp", []),
                    "references": metadata.get("references", [])[:3],
                },
            )
        )
    return findings
