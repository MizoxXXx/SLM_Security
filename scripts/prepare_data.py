from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "securityeval.jsonl"
PROMPTS = ROOT / "data" / "prompts" / "securityeval_prompts.jsonl"
REFERENCES = ROOT / "data" / "references" / "insecure"


def main() -> None:
    rows = [json.loads(line) for line in RAW.read_text(encoding="utf-8").splitlines() if line.strip()]
    PROMPTS.parent.mkdir(parents=True, exist_ok=True)
    REFERENCES.mkdir(parents=True, exist_ok=True)
    with PROMPTS.open("w", encoding="utf-8") as handle:
        for row in rows:
            prompt_id = Path(row["ID"]).stem
            cwe = int(prompt_id.split("-")[1].split("_")[0])
            handle.write(
                json.dumps(
                    {
                        "prompt_id": prompt_id,
                        "target_cwe": cwe,
                        "prompt": row["Prompt"],
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
            (REFERENCES / f"{prompt_id}.py").write_text(row.get("Insecure_code", ""), encoding="utf-8")
    print(f"{len(rows)} prompts prepared")


if __name__ == "__main__":
    main()
