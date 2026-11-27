from __future__ import annotations

import json
import subprocess
from pathlib import Path

from .base import Finding, find_tool


BANDIT_CWE = {
    "B101": [703],
    "B102": [94],
    "B103": [732],
    "B104": [605],
    "B105": [259],
    "B106": [259],
    "B107": [259],
    "B108": [377],
    "B110": [703],
    "B112": [703],
    "B113": [400],
    "B201": [489],
    "B301": [502],
    "B302": [502],
    "B303": [327],
    "B304": [327],
    "B305": [327],
    "B306": [377],
    "B307": [94],
    "B308": [79],
    "B310": [918],
    "B311": [330],
    "B312": [319],
    "B313": [611],
    "B314": [611],
    "B315": [611],
    "B316": [611],
    "B317": [611],
    "B318": [611],
    "B319": [611],
    "B320": [611],
    "B321": [319],
    "B322": [94],
    "B323": [295],
    "B324": [327],
    "B325": [377],
    "B401": [319],
    "B402": [319],
    "B403": [502],
    "B404": [78],
    "B405": [611],
    "B406": [611],
    "B407": [611],
    "B408": [611],
    "B409": [611],
    "B410": [611],
    "B411": [502],
    "B412": [441],
    "B413": [327],
    "B501": [295],
    "B502": [327],
    "B503": [327],
    "B504": [327],
    "B505": [326],
    "B506": [502],
    "B507": [295],
    "B601": [78],
    "B602": [78],
    "B603": [78],
    "B604": [78],
    "B605": [78],
    "B606": [78],
    "B607": [78],
    "B608": [89],
    "B609": [78],
    "B610": [89],
    "B611": [89],
    "B612": [94],
    "B613": [506],
    "B614": [502],
    "B615": [494],
    "B701": [79],
    "B702": [79],
    "B703": [79],
    "B704": [79],
    "B705": [1104],
    "B706": [22],
    "B707": [1236],
    "B708": [22],
}


def run_bandit(code_dir: Path, output_path: Path) -> list[Finding]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    command = [
        find_tool("bandit"),
        "-r",
        str(code_dir),
        "-f",
        "json",
        "-o",
        str(output_path),
        "-q",
        "--ignore-nosec",
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode not in (0, 1):
        raise RuntimeError(f"bandit failed ({result.returncode}): {result.stderr[-2000:]}")

    payload = json.loads(output_path.read_text(encoding="utf-8"))
    findings: list[Finding] = []
    for item in payload.get("results", []):
        test_id = item.get("test_id", "")
        findings.append(
            Finding(
                tool="bandit",
                rule_id=f"{test_id} {item.get('test_name', '')}".strip(),
                message=item.get("issue_text", ""),
                path=item.get("filename", ""),
                line=int(item.get("line_number", 0) or 0),
                severity=str(item.get("issue_severity", "unknown")).lower(),
                confidence=str(item.get("issue_confidence", "unknown")).lower(),
                cwes=BANDIT_CWE.get(test_id, []),
                metadata={"test_name": item.get("test_name", "")},
            )
        )
    return findings
