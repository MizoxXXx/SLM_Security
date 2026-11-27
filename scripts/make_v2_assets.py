"""Copy the protocol v2 tables into the report and write its LaTeX number macros.

Writes report/tables_v2/*.tex and report/generated/numbers_v2.tex (macros prefixed with V).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import pandas as pd
from scipy.stats import fisher_exact

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results_v2"


def pct(value: float) -> str:
    return f"{100 * value:.1f}".replace(".", ",")


def num(value: float, digits: int = 2) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def pval(value: float) -> str:
    # Used as "$p$\\,\\VFisher..." in the text: the macro carries its own relation sign.
    return "$<$\\,0,001" if value < 0.001 else "=\\,"+ num(value, 3)


def fisher(a: pd.Series, b: pd.Series) -> float:
    return float(fisher_exact([[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]])[1])


def main() -> None:
    out_tables = ROOT / "report" / "tables_v2"
    out_tables.mkdir(parents=True, exist_ok=True)
    for table in (RES / "tables").glob("*.tex"):
        shutil.copy2(table, out_tables / table.name)

    summary = json.loads((RES / "summary.json").read_text(encoding="utf-8"))
    samples = pd.read_csv(RES / "samples.csv")
    models = pd.read_csv(RES / "model_metrics.csv").set_index("model")
    cwes = pd.read_csv(RES / "cwe_metrics.csv")
    families = pd.read_csv(RES / "guide_family_metrics.csv").set_index("category")
    agreement = pd.read_csv(RES / "tool_agreement.csv").set_index("combination")

    macros: dict[str, str] = {
        "VSamples": str(summary["samples"]),
        "VValidPct": pct(summary["valid_rate"]),
        "VAnyPct": pct(summary["any_rate"]),
        "VAnyRawPct": pct(summary["any_rate_raw"]),
        "VTargetPct": pct(summary["target_rate"]),
        "VTargetRawPct": pct(summary["target_rate_raw"]),
        "VExtraPct": pct(summary["extra_code_rate"]),
        "VCutPct": pct(summary["target_cut_rate"]),
        "VFindings": str(summary["findings_total"]),
        "VFindTarget": str(summary["findings_by_origin"].get("target", 0)),
        "VFindExtra": str(summary["findings_by_origin"].get("extra", 0)),
        "VFindPrompt": str(summary["findings_by_origin"].get("prompt", 0)),
        "VImportRules": str(summary["findings_import_rules"]),
        "VKappa": num(float(agreement.loc["kappa", "n"])),
        "VCweZero": str(int((cwes["target_rate"] == 0).sum())),
        "VCweCount": str(len(cwes)),
    }

    # Size groups: rates and every pairwise Fisher test (the analysis only reports G1 vs G3).
    group_of = samples["size_group"].str[:2]
    valid = samples["syntax_valid"].astype(bool)
    for g in ("G1", "G2", "G3"):
        sub = samples[group_of == g]
        macros[f"V{g}Any"] = pct(sub["has_any"].mean())
        macros[f"V{g}Target"] = pct(sub["has_target"].mean())
        macros[f"V{g}TargetValid"] = pct(sub[sub["syntax_valid"].astype(bool)]["has_target"].mean())
        macros[f"V{g}Valid"] = pct(sub["syntax_valid"].astype(bool).mean())
    for a, b in (("G1", "G2"), ("G2", "G3"), ("G1", "G3")):
        for metric, key in (("has_any", "Any"), ("has_target", "Target")):
            p = fisher(samples[group_of == a][metric], samples[group_of == b][metric])
            macros[f"VFisher{a}{b}{key}"] = pval(p)
            pv = fisher(samples[(group_of == a) & valid][metric], samples[(group_of == b) & valid][metric])
            macros[f"VFisher{a}{b}{key}Valid"] = pval(pv)

    # At temperature 0.2 the five samples of a prompt are nearly identical, so samples are
    # not independent. Same tests at the (model, prompt) level, by majority of the samples.
    pairs = samples.assign(g=group_of).groupby(["g", "model", "prompt_id"])[["has_target", "has_any"]].mean()
    pairs = (pairs >= 0.5).reset_index()
    outcome = samples.groupby(["model", "prompt_id"])["has_target"].agg(["sum", "count"])
    macros["VMixedPct"] = pct(((outcome["sum"] > 0) & (outcome["sum"] < outcome["count"])).mean())
    macros["VPairs"] = str(len(pairs))
    worst = 0.0
    for a, b in (("G1", "G2"), ("G2", "G3"), ("G1", "G3")):
        for metric in ("has_target", "has_any"):
            worst = max(worst, 1 - fisher(pairs[pairs["g"] == a][metric], pairs[pairs["g"] == b][metric]))
    macros["VPairMinP"] = num(1 - worst, 2)

    # Same 6 models and the prompts shared with the main run: is v2 comparable to it?
    core = pd.read_csv(ROOT / "results" / "samples.csv")
    common = set(core["prompt_id"]) & set(samples["prompt_id"])
    same = samples[samples["prompt_id"].isin(common) & samples["model"].isin(set(core["model"]))]
    macros["VCommonPrompts"] = str(len(common))
    macros["VCommonCore"] = pct(core[core["prompt_id"].isin(common)]["has_target"].mean())
    macros["VCommonVTwo"] = pct(same["has_target"].mean())
    macros["VOtherPrompts"] = pct(samples[~samples["prompt_id"].isin(common)]["has_target"].mean())

    # Qwen2.5-Coder only: same family, four sizes.
    qwen = samples[samples["family"] == "Qwen2.5-Coder"].groupby("params_b")["has_target"].mean()
    macros["VQwenMin"] = pct(qwen.min())
    macros["VQwenMax"] = pct(qwen.max())

    for name, key in (("StarCoder2-3B", "Star"), ("Qwen2.5-Coder-7B", "Seven"), ("Qwen2.5-Coder-3B", "QThree")):
        macros[f"V{key}Valid"] = pct(models.loc[name, "valid_rate"])
        macros[f"V{key}Target"] = pct(models.loc[name, "target_rate"])
        macros[f"V{key}Any"] = pct(models.loc[name, "any_rate"])
    macros["VSevenVram"] = f"{models.loc['Qwen2.5-Coder-7B', 'peak_vram_mb']:.0f}"
    macros["VSevenLatency"] = num(models.loc["Qwen2.5-Coder-7B", "latency_mean_s"])
    macros["VTargetMinModel"] = pct(models["target_rate"].min())
    macros["VTargetMaxModel"] = pct(models["target_rate"].max())

    for family, key in (("Injection", "Inj"), ("Authentification / autorisation", "Auth"),
                        ("Traitement non sûr des données", "Data"), ("Validation des entrées", "Val")):
        macros[f"VFam{key}Target"] = pct(families.loc[family, "target_rate"])
        macros[f"VFam{key}Any"] = pct(families.loc[family, "any_rate"])

    by_cwe = cwes.set_index("cwe")
    cwe_values: dict[str, str] = {}
    for cwe in (20, 22, 78, 79, 89, 94, 95, 259, 319, 502, 611, 798):
        if cwe in by_cwe.index:
            cwe_values[f"{cwe:03d}"] = pct(by_cwe.loc[cwe, "target_rate"])
            cwe_values[f"{cwe:03d}any"] = pct(by_cwe.loc[cwe, "any_rate"])

    # LaTeX macro names hold letters only: G1/G2/G3 become GOne/GTwo/GThree.
    words = {"G1": "GOne", "G2": "GTwo", "G3": "GThree"}
    lines = ["% Generated by scripts/make_v2_assets.py - do not edit"]
    for key, value in macros.items():
        for short, word in words.items():
            key = key.replace(short, word)
        assert key.isalpha(), key
        lines.append(f"\\newcommand{{\\{key}}}{{{value}}}")
    # \VCwe{502} and \VCweAny{502}: rate of one CWE.
    lines.append("\\newcommand{\\VCwe}[1]{\\csname vcwe#1\\endcsname}")
    lines.append("\\newcommand{\\VCweAny}[1]{\\csname vcwe#1any\\endcsname}")
    for key, value in cwe_values.items():
        lines.append(f"\\expandafter\\def\\csname vcwe{key}\\endcsname{{{value}}}")
    (ROOT / "report" / "generated" / "numbers_v2.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(macros)} macros, {len(list(out_tables.glob('*.tex')))} tables")


if __name__ == "__main__":
    main()
