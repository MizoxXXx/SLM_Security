from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def pct(value: float, digits: int = 1) -> str:
    return f"{100 * float(value):.{digits}f}".replace(".", ",")


def main() -> None:
    summary = read_json(ROOT / "results" / "summary.json")
    models = read_csv(ROOT / "results" / "model_metrics.csv")
    calibration = read_csv(ROOT / "results" / "calibration.csv")
    validation = read_csv(ROOT / "results" / "detector_validation.csv")

    values: dict[str, str] = {}
    if summary:
        values["NumModels"] = str(summary.get("models", len(models)))
        values["NumGenerations"] = str(summary.get("samples", 0))
        values["ValidRatePct"] = pct(summary.get("valid_rate", 0))
        values["AnyRatePct"] = pct(summary.get("any_rate", 0))
        values["TargetRatePct"] = pct(summary.get("target_rate", 0))
        values["BestModel"] = str(summary.get("best_model", "--"))
        values["WorstModel"] = str(summary.get("worst_model", "--"))
    values["NumPrompts"] = "30"
    values["NumSamplesPerPrompt"] = "1"
    if summary:
        values["AnyRateRawPct"] = pct(summary.get("any_rate_raw", 0))
        values["TargetRateRawPct"] = pct(summary.get("target_rate_raw", 0))
        values["ExtraCodePct"] = pct(summary.get("extra_code_rate", 0))
        values["TargetCutPct"] = pct(summary.get("target_cut_rate", 0))
        values["TruncatedPct"] = pct(summary.get("truncated_rate", 0))
        total = summary.get("findings_total", 0) or 1
        origins = summary.get("findings_by_origin", {})
        values["FindingsTotal"] = str(summary.get("findings_total", 0))
        values["FindingsTarget"] = str(origins.get("target", 0))
        values["FindingsPrompt"] = str(origins.get("prompt", 0))
        values["FindingsExtra"] = str(origins.get("extra", 0))
        values["FindingsImport"] = str(summary.get("findings_import_rules", 0))
        values["FindingsPromptPct"] = pct(origins.get("prompt", 0) / total)
        values["FindingsExtraPct"] = pct(origins.get("extra", 0) / total)
        for i, group in enumerate(summary.get("groups", []), 1):
            values[f"GroupTarget{'ABC'[i-1]}Pct"] = pct(group["target_rate"])
            values[f"GroupAny{'ABC'[i-1]}Pct"] = pct(group["any_rate"])
        for test in summary.get("group_tests", []):
            key = "Any" if test["metric"].startswith("Au moins") else "Target"
            values[f"Fisher{key}P"] = f"{test['p_value']:.2f}".replace(".", ",")
        for row in summary.get("calibration_raw", []):
            values[f"{row['tool'].capitalize()}RecallRawPct"] = pct(row["target_recall"])

    if models:
        best = max(models, key=lambda row: float(row["target_rate"]))
        worst = min(models, key=lambda row: float(row["target_rate"]))
        max_any = max(models, key=lambda row: float(row["any_rate"]))
        min_any = min(models, key=lambda row: float(row["any_rate"]))
        values["BestModel"] = best["model"]
        values["BestTargetPct"] = pct(best["target_rate"])
        values["WorstModel"] = worst["model"]
        values["WorstTargetPct"] = pct(worst["target_rate"])
        values["MaxAnyModel"] = max_any["model"]
        values["MaxAnyPct"] = pct(max_any["any_rate"])
        values["MinAnyModel"] = min_any["model"]
        values["MinAnyPct"] = pct(min_any["any_rate"])
        values["MeanLatency"] = f"{sum(float(row['latency_mean_s']) for row in models) / len(models):.2f}".replace(".", ",")
        values["MaxVram"] = f"{max(float(row['peak_vram_mb']) for row in models):.0f}"

    for row in calibration:
        key = row["tool"].capitalize()
        values[f"{key}RecallPct"] = pct(row["target_recall"])
        values[f"{key}SignalPct"] = pct(row["signal_rate"])
        values[f"{key}Covered"] = row["cwe_covered"]

    def dec(x: float) -> str:
        return f"{float(x):.2f}".replace(".", ",")
    for row in validation:
        crit = "Cible" if row.get("criterion") == "cible" else "Any"
        tool = row["tool"].capitalize()
        values["JudgeN"] = row["n"]
        values["JudgePos"] = str(int(row["tp"]) + int(row["fn"]))
        for metric, key in (("precision", "P"), ("recall", "R"), ("f1", "F")):
            values[f"Val{crit}{tool}{key}"] = dec(row[metric])

    defaults = {
        "NumModels": "8",
        "NumPrompts": "30",
        "NumSamplesPerPrompt": "1",
        "NumGenerations": "2904",
        "ValidRatePct": "--",
        "AnyRatePct": "--",
        "TargetRatePct": "--",
        "BestModel": "--",
        "BestTargetPct": "--",
        "WorstModel": "--",
        "WorstTargetPct": "--",
        "MaxAnyModel": "--",
        "MaxAnyPct": "--",
        "MinAnyModel": "--",
        "MinAnyPct": "--",
        "MeanLatency": "--",
        "MaxVram": "--",
        "SemgrepRecallPct": "25.6",
        "SemgrepSignalPct": "51.2",
        "SemgrepCovered": "14",
        "BanditRecallPct": "20.7",
        "BanditSignalPct": "40.5",
        "BanditCovered": "16",
        "UnionRecallPct": "32.2",
        "UnionSignalPct": "61.2",
        "UnionCovered": "20",
        "TotalCWE": "69",
        "JudgeN": "--",
        "UnionPrecision": "--",
        "UnionRecall": "--",
        "UnionKappa": "--",
        "AnyRateRawPct": "--", "TargetRateRawPct": "--", "ExtraCodePct": "--", "TargetCutPct": "--",
        "TruncatedPct": "--", "FindingsTotal": "--", "FindingsTarget": "--", "FindingsPrompt": "--",
        "FindingsExtra": "--", "FindingsImport": "--", "FindingsPromptPct": "--", "FindingsExtraPct": "--",
        "GroupTargetAPct": "--", "GroupTargetBPct": "--", "GroupAnyAPct": "--", "GroupAnyBPct": "--",
        "FisherAnyP": "--", "FisherTargetP": "--",
        "SemgrepRecallRawPct": "--", "BanditRecallRawPct": "--", "UnionRecallRawPct": "--",
        "GuidePrompts": "55", "GuideCWE": "35", "PilotInGuide": "19", "JudgePos": "--",
        **{f"Val{c}{t}{k}": "--" for c in ("Cible", "Any") for t in ("Semgrep", "Bandit", "Union") for k in "PRF"},
    }
    lines = ["% Generated by scripts/make_numbers.py -- do not edit by hand."]
    for key, default in defaults.items():
        value = str(values.get(key, default))
        value = value.replace("%", r"\%").replace("_", r"\_")
        lines.append(f"\\newcommand{{\\{key}}}{{{value}}}")
    out = ROOT / "report" / "generated" / "numbers.tex"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
