from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Finding:
    tool: str
    rule_id: str
    message: str
    path: str
    line: int
    severity: str = "unknown"
    confidence: str = "unknown"
    cwes: list[int] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "tool": self.tool,
            "rule_id": self.rule_id,
            "message": self.message,
            "path": self.path,
            "line": self.line,
            "severity": self.severity,
            "confidence": self.confidence,
            "cwes": self.cwes,
            "metadata": self.metadata,
        }


def find_tool(name: str) -> str:
    """Return the path of a scanner, also looking next to the running Python (venv not activated)."""
    import shutil
    import sys
    from pathlib import Path

    local = Path(sys.executable).parent / name
    if local.exists():
        return str(local)
    return shutil.which(name) or name
