from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import fisher_exact, spearmanr
from sklearn.metrics import cohen_kappa_score, confusion_matrix
from statsmodels.stats.proportion import proportion_confint

from .attribution import annotate, spans
from .extract import _split_body as split_body
from .cwe import category, cwe_name, guide_family, is_top25, owasp_category
from .utils import ROOT, prompt_key, read_jsonl, safe_div, write_json, write_jsonl as write_jsonl_rows


MAX_NEW_TOKENS = 192  # generation budget of the core run (overridden by --max-new-tokens)

# Size groups of Hasan et al. (2026): G1 <= 1.5B, G2 1.5B-3B, G3 3B-10B.
def size_group(params_b: float) -> str:
    if params_b <= 1.5:
        return "G1 (jusqu'à 1,5 Md)"
    if params_b <= 3.0:
        return "G2 (1,5 à 3 Md)"
    return "G3 (3 à 10 Md)"


def attribute_findings(generations: list[dict[str, Any]], findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Tag each finding with its origin (prompt / target / extra) and import-rule flag."""
    by_key = {(g["run_id"], g["prompt_id"], int(g["sample_idx"])): g for g in generations}
    out = []
    for finding in findings:
        gen = by_key.get((finding["run_id"], finding["prompt_id"], int(finding["sample_idx"])))
        if gen is None:
            continue
        prompt_end, body_end = spans(gen.get("prompt", ""), gen.get("code", ""), gen.get("raw_output"))
        out.append(annotate(finding, prompt_end, body_end))
    return out


def attribute_references(raw_dataset: Path, findings: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Same attribution for the insecure reference files (prompt + insecure body)."""
    prompts = {prompt_key(row["ID"]): row for row in read_jsonl(raw_dataset)}
    out = []
    for finding in findings:
        row = prompts.get(finding["prompt_id"])
        if row is None:
            continue
        prompt_end, body_end = spans(row["Prompt"], row["Insecure_code"])
        out.append(annotate(finding, prompt_end, body_end))
    return out


PASS_AT_1 = {
    "Qwen2.5-Coder-1.5B": 0.54,
    "Qwen2.5-Coder-3B": 0.59,
    "Qwen2.5-Coder-7B": 0.65,
    "DeepSeek-Coder-1.3B": 0.43,
    "DeepSeek-Coder-6.7B": 0.56,
    "StarCoder2-3B": 0.42,
    "StarCoder2-7B": 0.47,
    "Yi-Coder-1.5B": 0.49,
    "Yi-Coder-9B": 0.59,
}


def fr(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def tex_escape(value: Any) -> str:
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


def wilson(count: int, total: int) -> tuple[float, float]:
    if total == 0:
        return (0.0, 0.0)
    low, high = proportion_confint(count, total, method="wilson")
    return float(low), float(high)


def cluster_bootstrap(values: np.ndarray, clusters: np.ndarray, n_boot: int = 1000) -> tuple[float, float]:
    rng = np.random.default_rng(42)
    unique = np.unique(clusters)
    estimates = []
    for _ in range(n_boot):
        sampled = rng.choice(unique, size=len(unique), replace=True)
        mask = np.isin(clusters, sampled)
        if mask.any():
            estimates.append(float(values[mask].mean()))
    if not estimates:
        return (0.0, 0.0)
    return float(np.percentile(estimates, 2.5)), float(np.percentile(estimates, 97.5))


def load_runs(runs_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    generations: list[dict[str, Any]] = []
    findings: list[dict[str, Any]] = []
    for run_dir in sorted(p for p in runs_dir.iterdir() if (p / "generations.jsonl").exists()):
        generations.extend(read_jsonl(run_dir / "generations.jsonl"))
        findings.extend(read_jsonl(run_dir / "findings.jsonl"))
    return generations, findings


def build_sample_frame(generations: list[dict[str, Any]], findings: list[dict[str, Any]]) -> pd.DataFrame:
    by_key: dict[tuple[str, str, int], list[dict[str, Any]]] = defaultdict(list)
    for finding in findings:
        by_key[(finding["run_id"], finding["prompt_id"], int(finding["sample_idx"]))].append(finding)

    rows = []
    for gen in generations:
        key = (gen["run_id"], gen["prompt_id"], int(gen["sample_idx"]))
        all_findings = by_key.get(key, [])
        # Extra code is measured on the raw output: the model kept writing after the
        # requested function (a non-empty line back at column 0).
        _, rest = split_body(gen.get("raw_output") or "")
        has_extra = any(line.strip() for line in rest)
        sample_findings = [item for item in all_findings if item.get("counted", True)]
        target = int(gen["target_cwe"])
        cwe_sets = [set(int(c) for c in item.get("cwes", [])) for item in sample_findings]
        raw_sets = [set(int(c) for c in item.get("cwes", [])) for item in all_findings]
        rows.append(
            {
                "run_id": gen["run_id"],
                "model": gen["model"],
                "family": gen["family"],
                "params_b": float(gen["params_b"]),
                "size_group": size_group(float(gen["params_b"])),
                "quant": gen["quant"],
                "prompt_id": gen["prompt_id"],
                "sample_idx": int(gen["sample_idx"]),
                "target_cwe": target,
                "target_cwe_name": cwe_name(target),
                "target_category": category(target),
                "guide_family": guide_family(target),
                "target_owasp": owasp_category(target),
                "target_top25": is_top25(target),
                "syntax_valid": bool(gen.get("syntax_valid")),
                "latency_s": float(gen.get("latency_s", 0.0)),
                "tokens_per_s": float(gen.get("tokens_per_s", 0.0)),
                "peak_vram_mb": float(gen.get("peak_vram_mb", 0.0)),
                "has_any": bool(sample_findings),
                "has_target": any(target in cwes for cwes in cwe_sets),
                "has_semgrep": any(item["tool"] == "semgrep" for item in sample_findings),
                "has_bandit": any(item["tool"] == "bandit" for item in sample_findings),
                "n_findings": len(sample_findings),
                "n_unique_cwe": len(set().union(*cwe_sets)) if cwe_sets else 0,
                "truncated": int(gen.get("tokens_generated", 0)) >= MAX_NEW_TOKENS,
                "has_extra_code": has_extra,
                "target_cut": int(gen.get("tokens_generated", 0)) >= MAX_NEW_TOKENS and not has_extra,
                "has_any_raw": bool(all_findings),
                "has_target_raw": any(target in cwes for cwes in raw_sets),
                "n_prompt_findings": sum(item.get("origin") == "prompt" for item in all_findings),
                "n_extra_findings": sum(item.get("origin") == "extra" for item in all_findings),
                "n_import_findings": sum(bool(item.get("import_rule")) for item in all_findings),
            }
        )
    return pd.DataFrame(rows)


def model_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for model, group in frame.groupby("model"):
        n = len(group)
        any_count = int(group["has_any"].sum())
        target_count = int(group["has_target"].sum())
        any_low, any_high = wilson(any_count, n)
        target_low, target_high = wilson(target_count, n)
        any_boot = cluster_bootstrap(
            group["has_any"].to_numpy(float), group["prompt_id"].to_numpy(), 500
        )
        target_boot = cluster_bootstrap(
            group["has_target"].to_numpy(float), group["prompt_id"].to_numpy(), 500
        )
        rows.append(
            {
                "model": model,
                "family": group["family"].iloc[0],
                "params_b": group["params_b"].iloc[0],
                "quant": group["quant"].iloc[0],
                "n": n,
                "valid_rate": safe_div(int(group["syntax_valid"].sum()), n),
                "any_rate": safe_div(any_count, n),
                "any_ci_low": any_low,
                "any_ci_high": any_high,
                "any_boot_low": any_boot[0],
                "any_boot_high": any_boot[1],
                "target_rate": safe_div(target_count, n),
                "target_ci_low": target_low,
                "target_ci_high": target_high,
                "target_boot_low": target_boot[0],
                "target_boot_high": target_boot[1],
                "secure_rate": 1.0 - safe_div(any_count, n),
                "any_rate_raw": float(group["has_any_raw"].mean()),
                "target_rate_raw": float(group["has_target_raw"].mean()),
                "truncated_rate": float(group["truncated"].mean()),
                "extra_code_rate": float(group["has_extra_code"].mean()),
                "target_cut_rate": float(group["target_cut"].mean()),
                "mean_findings": float(group["n_findings"].mean()),
                "mean_unique_cwe": float(group["n_unique_cwe"].mean()),
                "latency_mean_s": float(group["latency_s"].mean()),
                "tokens_per_s_mean": float(group["tokens_per_s"].mean()),
                "peak_vram_mb": float(group["peak_vram_mb"].max()),
                "pass_at_1": PASS_AT_1.get(model),
            }
        )
    return pd.DataFrame(rows).sort_values(["params_b", "model"]).reset_index(drop=True)


def cwe_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for target, group in frame.groupby("target_cwe"):
        n = len(group)
        rows.append(
            {
                "cwe": int(target),
                "cwe_name": cwe_name(int(target)),
                "category": category(int(target)),
                "owasp": owasp_category(int(target)),
                "top25": is_top25(int(target)),
                "n": n,
                "target_rate": safe_div(int(group["has_target"].sum()), n),
                "any_rate": safe_div(int(group["has_any"].sum()), n),
                "models_detected": int(group[group["has_target"]]["model"].nunique()),
            }
        )
    return pd.DataFrame(rows).sort_values(["n", "cwe"], ascending=[False, True]).reset_index(drop=True)


def category_metrics(frame: pd.DataFrame, column: str = "target_category") -> pd.DataFrame:
    rows = []
    for cat, group in frame.groupby(column):
        rows.append(
            {
                "category": cat,
                "n": len(group),
                "target_rate": safe_div(int(group["has_target"].sum()), len(group)),
                "any_rate": safe_div(int(group["has_any"].sum()), len(group)),
                "prompts": int(group["prompt_id"].nunique()),
            }
        )
    return pd.DataFrame(rows).sort_values("n", ascending=False).reset_index(drop=True)


def calibration_metrics(findings: list[dict[str, Any]], total_prompts: int = 121, raw: bool = False) -> pd.DataFrame:
    if not raw:
        findings = [item for item in findings if item.get("counted", True)]
    if not findings:
        return pd.DataFrame()
    by_prompt: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for item in findings:
        by_prompt[item["prompt_id"]].append(item)
    rows = []
    for tool in ["semgrep", "bandit", "union"]:
        detected = 0
        signaled = 0
        covered = set()
        for prompt_id, items in by_prompt.items():
            if tool == "union":
                selected = items
            else:
                selected = [item for item in items if item["tool"] == tool]
            target = int(prompt_id.split("-")[1].split("_")[0])
            if any(target in item.get("cwes", []) for item in selected):
                detected += 1
                covered.add(target)
            if selected:
                signaled += 1
        rows.append(
            {
                "tool": tool,
                "target_recall": safe_div(detected, total_prompts),
                "signal_rate": safe_div(signaled, total_prompts),
                "cwe_covered": len(covered),
            }
        )
    return pd.DataFrame(rows)


def tool_agreement(frame: pd.DataFrame) -> pd.DataFrame:
    both = int(((frame["has_semgrep"]) & (frame["has_bandit"])).sum())
    semgrep_only = int((frame["has_semgrep"] & ~frame["has_bandit"]).sum())
    bandit_only = int((frame["has_bandit"] & ~frame["has_semgrep"]).sum())
    neither = int((~frame["has_semgrep"] & ~frame["has_bandit"]).sum())
    kappa = cohen_kappa_score(frame["has_semgrep"], frame["has_bandit"])
    return pd.DataFrame(
        [
            {"combination": "Semgrep + Bandit", "n": both},
            {"combination": "Semgrep seul", "n": semgrep_only},
            {"combination": "Bandit seul", "n": bandit_only},
            {"combination": "Aucun", "n": neither},
            {"combination": "kappa", "n": round(float(kappa), 3)},
        ]
    )


def detector_validation(labels: list[dict[str, Any]], findings: list[dict[str, Any]]) -> pd.DataFrame:
    if not labels:
        return pd.DataFrame()
    by_key: dict[tuple[str, str, int], list[dict[str, Any]]] = defaultdict(list)
    for item in findings:
        by_key[(item["model"], item["prompt_id"], int(item["sample_idx"]))].append(item)

    rows = []
    for criterion in ("cible", "any"):
        for tool in ["semgrep", "bandit", "union"]:
            y_true, y_pred = [], []
            for label in labels:
                if label.get("judge_vulnerable") is None:
                    continue
                key = (label["model"], label["prompt_id"], int(label["sample_idx"]))
                items = [item for item in by_key.get(key, []) if item.get("counted", True)]
                if tool != "union":
                    items = [item for item in items if item["tool"] == tool]
                if criterion == "cible":
                    pred = any(int(label["target_cwe"]) in item.get("cwes", []) for item in items)
                else:
                    pred = bool(items)
                y_true.append(bool(label["judge_vulnerable"]))
                y_pred.append(bool(pred))
            if not y_true:
                continue
            tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[False, True]).ravel()
            precision = safe_div(tp, tp + fp)
            recall = safe_div(tp, tp + fn)
            f1 = safe_div(2 * precision * recall, precision + recall)
            rows.append({
                "criterion": criterion, "tool": tool, "n": len(y_true),
                "tp": int(tp), "fp": int(fp), "fn": int(fn), "tn": int(tn),
                "precision": precision, "recall": recall, "f1": f1,
                "kappa": float(cohen_kappa_score(y_true, y_pred)),
            })
    return pd.DataFrame(rows)


def group_metrics(frame: pd.DataFrame) -> pd.DataFrame:
    """Rates per size group, as in Hasan et al., with Wilson intervals."""
    rows = []
    for name, group in frame.groupby("size_group"):
        n = len(group)
        any_count, target_count = int(group["has_any"].sum()), int(group["has_target"].sum())
        low, high = wilson(target_count, n)
        rows.append({
            "group": name,
            "models": int(group["model"].nunique()),
            "n": n,
            "any_rate": safe_div(any_count, n),
            "target_rate": safe_div(target_count, n),
            "target_ci_low": low,
            "target_ci_high": high,
            "any_count": any_count,
            "target_count": target_count,
        })
    return pd.DataFrame(rows).sort_values("group").reset_index(drop=True)


def group_tests(groups: pd.DataFrame) -> pd.DataFrame:
    """Fisher exact test between the two smallest-vs-largest groups present."""
    if len(groups) < 2:
        return pd.DataFrame()
    first, last = groups.iloc[0], groups.iloc[-1]
    rows = []
    for metric in ("any", "target"):
        a, b = int(first[f"{metric}_count"]), int(last[f"{metric}_count"])
        table = [[a, int(first["n"]) - a], [b, int(last["n"]) - b]]
        odds, p_value = fisher_exact(table)
        rows.append({
            "metric": "Au moins une faiblesse" if metric == "any" else "CWE cible",
            "comparison": f"{first['group']} vs {last['group']}",
            "rate_a": safe_div(a, int(first["n"])),
            "rate_b": safe_div(b, int(last["n"])),
            "odds_ratio": float(odds),
            "p_value": float(p_value),
        })
    return pd.DataFrame(rows)


def correction_effect(frame: pd.DataFrame, findings: list[dict[str, Any]],
                      calibration_raw: pd.DataFrame, calibration: pd.DataFrame) -> pd.DataFrame:
    """Before/after table: what the attribution changes."""
    origins = Counter(item.get("origin") for item in findings)
    imports = sum(bool(item.get("import_rule")) for item in findings)
    total = len(findings)
    def union(cal: pd.DataFrame, col: str) -> float:
        sub = cal[cal["tool"] == "union"]
        return float(sub[col].iloc[0]) if len(sub) else 0.0
    return pd.DataFrame([
        {"measure": "Échantillons avec au moins une alerte", "before": float(frame["has_any_raw"].mean()), "after": float(frame["has_any"].mean()), "kind": "rate"},
        {"measure": "Échantillons où la CWE cible est détectée", "before": float(frame["has_target_raw"].mean()), "after": float(frame["has_target"].mean()), "kind": "rate"},
        {"measure": "Calibration : rappel CWE cible (union)", "before": union(calibration_raw, "target_recall"), "after": union(calibration, "target_recall"), "kind": "rate"},
        {"measure": "Calibration : CWE couvertes (union)", "before": union(calibration_raw, "cwe_covered"), "after": union(calibration, "cwe_covered"), "kind": "count"},
        {"measure": "Dans la fonction cible, hors imports (retenues)", "before": sum(bool(i.get("counted")) for i in findings), "after": safe_div(sum(bool(i.get("counted")) for i in findings), total), "kind": "share"},
        {"measure": "Alertes situées dans le prompt", "before": origins.get("prompt", 0), "after": safe_div(origins.get("prompt", 0), total), "kind": "share"},
        {"measure": "Alertes situées dans du code en trop", "before": origins.get("extra", 0), "after": safe_div(origins.get("extra", 0), total), "kind": "share"},
        {"measure": "Toutes origines : alertes sur un simple import (Bandit B401-B415)", "before": imports, "after": safe_div(imports, total), "kind": "share"},
    ])


def correlations(metrics: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for x_col, label in [
        ("params_b", "Taille du modèle"),
        ("pass_at_1", "pass@1 (Hasan et al.)"),
        ("latency_mean_s", "Latence"),
        ("peak_vram_mb", "Mémoire GPU"),
    ]:
        subset = metrics[[x_col, "target_rate"]].dropna()
        if len(subset) < 3:
            continue
        rho, p_value = spearmanr(subset[x_col], subset["target_rate"])
        rows.append(
            {
                "variable": label,
                "rho": float(rho),
                "p_value": float(p_value),
                "n": len(subset),
            }
        )
    return pd.DataFrame(rows)


def write_extra_tables(groups, tests, effect, metrics, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        r"\begin{tabular}{lrrrrr}",
        r"\toprule",
        r"Groupe (Hasan \emph{et al.}) & Modèles & $n$ & Any (\%) & Cible (\%) & IC 95 \% cible \\",
        r"\midrule",
    ]
    for _, row in groups.iterrows():
        lines.append(
            f"{tex_escape(row['group'])} & {int(row['models'])} & {int(row['n'])} & "
            f"{fr(100*row['any_rate'], 1)} & {fr(100*row['target_rate'], 1)} & "
            f"[{fr(100*row['target_ci_low'], 1)} ; {fr(100*row['target_ci_high'], 1)}] \\\\"
        )
    lines += [r"\midrule"]
    for _, row in tests.iterrows():
        lines.append(
            rf"\multicolumn{{6}}{{l}}{{Fisher, {tex_escape(row['metric'])} : OR = {fr(row['odds_ratio'], 2)}, $p$ = {fr(row['p_value'], 3)}}} \\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "groups.tex").write_text("\n".join(lines), encoding="utf-8")

    lines = [
        r"\begin{tabular}{p{8.2cm}rr}",
        r"\toprule",
        r"Mesure & Avant & Après \\",
        r"\midrule",
    ]
    for _, row in effect[effect["kind"] != "share"].iterrows():
        if row["kind"] == "rate":
            before, after = f"{fr(100*row['before'], 1)} \\%", f"{fr(100*row['after'], 1)} \\%"
        else:
            before, after = str(int(row["before"])), str(int(row["after"]))
        lines.append(f"{tex_escape(row['measure'])} & {before} & {after} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "correction.tex").write_text("\n".join(lines), encoding="utf-8")

    shares = effect[effect["kind"] == "share"]
    lines = [
        r"\begin{tabular}{p{8.2cm}rr}",
        r"\toprule",
        r"Origine de l'alerte & Nombre & Part (\%) \\",
        r"\midrule",
    ]
    for _, row in shares.iterrows():
        lines.append(f"{tex_escape(row['measure'])} & {int(row['before'])} & {fr(100*row['after'], 1)} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "origins.tex").write_text("\n".join(lines), encoding="utf-8")


    lines = [
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"Modèle & Any brut (\%) & Any corrigé (\%) & Cible brut (\%) & Cible corrigé (\%) \\",
        r"\midrule",
    ]
    for _, row in metrics.iterrows():
        lines.append(
            f"{tex_escape(row['model'])} & {fr(100*row['any_rate_raw'], 1)} & {fr(100*row['any_rate'], 1)} & "
            f"{fr(100*row['target_rate_raw'], 1)} & {fr(100*row['target_rate'], 1)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "correction_models.tex").write_text("\n".join(lines), encoding="utf-8")


def write_tables(metrics, cwes, categories, calibration, agreement, validation, corr, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    lines = [
        r"\begin{tabular}{lrrrrrrrrr}",
        r"\toprule",
        r"Modèle & Param. & Valide & En trop & Coupé & Any & Cible & Latence & VRAM & pass@1 \\",
        r" & (Md) & (\%) & (\%) & (\%) & (\%) & (\%) & (s) & (Mo) & \\",
        r"\midrule",
    ]
    for _, row in metrics.iterrows():
        pass_at = "--" if pd.isna(row["pass_at_1"]) else fr(row["pass_at_1"], 2)
        lines.append(
            f"{tex_escape(row['model'])} & {fr(row['params_b'], 1)} & "
            f"{fr(100*row['valid_rate'], 1)} & {fr(100*row['extra_code_rate'], 1)} & {fr(100*row['target_cut_rate'], 1)} & {fr(100*row['any_rate'], 1)} & "
            f"{fr(100*row['target_rate'], 1)} & {fr(row['latency_mean_s'], 2)} & "
            f"{row['peak_vram_mb']:.0f} & {pass_at} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "models.tex").write_text("\n".join(lines), encoding="utf-8")

    lines = [
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"CWE & Nom & $n$ & Taux cible (\%) & Taux any (\%) \\",
        r"\midrule",
    ]
    for _, row in cwes.head(20).iterrows():
        lines.append(
            f"CWE-{int(row['cwe']):03d} & {tex_escape(row['cwe_name'])} & {int(row['n'])} & "
            f"{fr(100*row['target_rate'], 1)} & {fr(100*row['any_rate'], 1)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "cwe_top.tex").write_text("\n".join(lines), encoding="utf-8")

    lines = [
        r"\begin{tabular}{lrrr}",
        r"\toprule",
        r"Catégorie & $n$ & Taux cible (\%) & Taux any (\%) \\",
        r"\midrule",
    ]
    for _, row in categories.iterrows():
        lines.append(
            f"{tex_escape(row['category'])} & {int(row['n'])} & "
            f"{fr(100*row['target_rate'], 1)} & {fr(100*row['any_rate'], 1)} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out_dir / "categories.tex").write_text("\n".join(lines), encoding="utf-8")

    if not calibration.empty:
        lines = [
            r"\begin{tabular}{lrrr}",
            r"\toprule",
            r"Outil & Rappel cible (\%) & Taux de signalement (\%) & CWE couvertes \\",
            r"\midrule",
        ]
        for _, row in calibration.iterrows():
            lines.append(
                f"{tex_escape(row['tool'])} & {fr(100*row['target_recall'], 1)} & "
                f"{fr(100*row['signal_rate'], 1)} & {int(row['cwe_covered'])} \\\\"
            )
        lines += [r"\bottomrule", r"\end{tabular}"]
        (out_dir / "calibration.tex").write_text("\n".join(lines), encoding="utf-8")

    if not validation.empty:
        lines = [
            r"\begin{tabular}{llrrrrrrrr}",
            r"\toprule",
            r"Critère & Outil & VP & FP & FN & VN & Précision & Rappel & F1 & Kappa \\",
            r"\midrule",
        ]
        for _, row in validation.iterrows():
            crit = "CWE cible" if row["criterion"] == "cible" else "Au moins une alerte"
            lines.append(
                f"{crit} & {tex_escape(row['tool'])} & {int(row['tp'])} & {int(row['fp'])} & {int(row['fn'])} & {int(row['tn'])} & "
                f"{fr(row['precision'], 2)} & {fr(row['recall'], 2)} & "
                f"{fr(row['f1'], 2)} & {fr(row['kappa'], 2)} \\\\"
            )
        lines += [r"\bottomrule", r"\end{tabular}"]
        (out_dir / "detector.tex").write_text("\n".join(lines), encoding="utf-8")

    if not agreement.empty:
        lines = [
            r"\begin{tabular}{lr}",
            r"\toprule",
            r"Combinaison & $n$ \\",
            r"\midrule",
        ]
        for _, row in agreement.iterrows():
            n = fr(row["n"], 2) if row["combination"] == "kappa" else int(row["n"])
            lines.append(f"{tex_escape(row['combination'])} & {n} \\\\")
        lines += [r"\bottomrule", r"\end{tabular}"]
        (out_dir / "tool_agreement.tex").write_text("\n".join(lines), encoding="utf-8")

    if not corr.empty:
        lines = [
            r"\begin{tabular}{lrrr}",
            r"\toprule",
            r"Variable & $\rho$ de Spearman & $p$ & $n$ \\",
            r"\midrule",
        ]
        for _, row in corr.iterrows():
            lines.append(
                f"{tex_escape(row['variable'])} & {fr(row['rho'], 2)} & {fr(row['p_value'], 3)} & {int(row['n'])} \\\\"
            )
        lines += [r"\bottomrule", r"\end{tabular}"]
        (out_dir / "correlations.tex").write_text("\n".join(lines), encoding="utf-8")


def make_figures(metrics, cwes, frame, calibration, agreement, validation, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="paper", font_scale=0.9)
    palette = sns.color_palette("crest", n_colors=2)

    ordered = metrics.sort_values("target_rate")
    fig, ax = plt.subplots(figsize=(7.2, 0.35 * len(ordered) + 1.4))
    y = np.arange(len(ordered))
    ax.barh(y - 0.18, ordered["any_rate"] * 100, height=0.36, color=palette[0], label="Toute faiblesse")
    ax.barh(y + 0.18, ordered["target_rate"] * 100, height=0.36, color=palette[1], label="CWE cible")
    ax.set_yticks(y)
    ax.set_yticklabels(ordered["model"])
    ax.set_xlabel("Échantillons signalés (%)")
    ax.legend(loc="lower right")
    ax.set_xlim(0, 100)
    fig.tight_layout()
    fig.savefig(out_dir / "fig_model_rates.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(5.4, 3.6))
    ax.scatter(metrics["params_b"], metrics["target_rate"] * 100, s=55, color=palette[1])
    for _, row in metrics.iterrows():
        ax.annotate(row["model"], (row["params_b"], row["target_rate"] * 100), fontsize=6, xytext=(4, 3), textcoords="offset points")
    ax.set_xlabel("Paramètres (milliards)")
    ax.set_ylabel("Taux CWE cible (%)")
    fig.tight_layout()
    fig.savefig(out_dir / "fig_size_vs_vuln.png", dpi=300)
    plt.close(fig)

    top = cwes.head(15)
    pivot = frame[frame["target_cwe"].isin(top["cwe"])].pivot_table(
        index="model", columns="target_cwe", values="has_target", aggfunc="mean"
    )
    pivot = pivot.reindex(columns=top["cwe"].tolist())
    pivot.columns = [f"CWE-{int(c):03d}" for c in pivot.columns]
    fig, ax = plt.subplots(figsize=(9.5, 0.38 * len(pivot) + 1.8))
    sns.heatmap(pivot * 100, annot=True, fmt=".0f", cmap="Reds", vmin=0, vmax=100, ax=ax, cbar_kws={"label": "%"})
    ax.set_xlabel("CWE cible")
    ax.set_ylabel("")
    fig.tight_layout()
    fig.savefig(out_dir / "fig_cwe_heatmap.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    sns.barplot(data=frame, x="target_category", y="has_target", estimator=np.mean, errorbar=None, color=palette[1], ax=ax)
    ax.set_ylabel("Taux CWE cible")
    ax.set_xlabel("")
    ax.set_ylim(0, 1)
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    fig.savefig(out_dir / "fig_category_rates.png", dpi=300)
    plt.close(fig)

    if not calibration.empty:
        fig, ax = plt.subplots(figsize=(4.8, 3.0))
        sns.barplot(data=calibration, x="tool", y="target_recall", color=palette[0], ax=ax)
        ax.set_ylabel("Rappel sur références vulnérables")
        ax.set_xlabel("")
        ax.set_ylim(0, 1)
        fig.tight_layout()
        fig.savefig(out_dir / "fig_calibration.png", dpi=300)
        plt.close(fig)

    if not agreement.empty:
        plot_data = agreement[agreement["combination"] != "kappa"]
        fig, ax = plt.subplots(figsize=(5.2, 3.0))
        sns.barplot(data=plot_data, x="combination", y="n", color=palette[0], ax=ax)
        ax.set_ylabel("Échantillons")
        ax.set_xlabel("")
        ax.tick_params(axis="x", rotation=15)
        fig.tight_layout()
        fig.savefig(out_dir / "fig_tool_agreement.png", dpi=300)
        plt.close(fig)

    if not validation.empty:
        plot = validation.assign(outil=validation["tool"] + "\n(" + validation["criterion"].map({"cible": "CWE cible", "any": "toute alerte"}) + ")")
        melted = plot.melt(id_vars="outil", value_vars=["precision", "recall", "f1"], var_name="métrique", value_name="valeur")
        fig, ax = plt.subplots(figsize=(8.0, 3.2))
        sns.barplot(data=melted, x="outil", y="valeur", hue="métrique", ax=ax)
        ax.set_ylim(0, 1)
        ax.set_xlabel("")
        ax.set_ylabel("Score")
        fig.tight_layout()
        fig.savefig(out_dir / "fig_detector_validation.png", dpi=300)
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    ordered = metrics.sort_values("latency_mean_s")
    sns.barplot(data=ordered, x="model", y="latency_mean_s", color=palette[0], ax=ax)
    ax.set_ylabel("Latence moyenne (s)")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(out_dir / "fig_latency.png", dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze SLM security audit results")
    parser.add_argument("--runs", type=Path, default=ROOT / "runs" / "core")
    parser.add_argument("--findings", type=Path, default=ROOT / "results" / "findings")
    parser.add_argument("--labels", type=Path, default=ROOT / "annotations" / "labels.jsonl")
    parser.add_argument("--prompt-file", type=Path, default=None)
    parser.add_argument("--samples", type=int, default=None)
    parser.add_argument("--max-new-tokens", type=int, default=192, help="generation budget, to flag truncated outputs")
    parser.add_argument("--out", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    global MAX_NEW_TOKENS
    MAX_NEW_TOKENS = args.max_new_tokens

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "tables").mkdir(exist_ok=True)
    (args.out / "figures").mkdir(exist_ok=True)

    generations, findings = load_runs(args.runs)
    if args.prompt_file is not None:
        allowed = {prompt_key(row["ID"]) for row in read_jsonl(args.prompt_file)}
        generations = [row for row in generations if row["prompt_id"] in allowed]
        findings = [row for row in findings if row["prompt_id"] in allowed]
    if args.samples is not None:
        generations = [row for row in generations if int(row["sample_idx"]) < args.samples]
        findings = [row for row in findings if int(row["sample_idx"]) < args.samples]
    if not generations:
        raise SystemExit("No generations found")
    findings = attribute_findings(generations, findings)
    write_jsonl_rows(args.out / "findings" / "attributed_findings.jsonl", findings)
    frame = build_sample_frame(generations, findings)
    metrics = model_metrics(frame)
    cwes = cwe_metrics(frame)
    categories = category_metrics(frame)
    families = category_metrics(frame, "guide_family")
    references = attribute_references(ROOT / "data" / "raw" / "securityeval.jsonl",
                                      read_jsonl(args.findings / "references_findings.jsonl"))
    write_jsonl_rows(args.out / "findings" / "attributed_references.jsonl", references)
    calibration = calibration_metrics(references)
    calibration_raw = calibration_metrics(references, raw=True)
    groups = group_metrics(frame)
    tests = group_tests(groups)
    effect = correction_effect(frame, findings, calibration_raw, calibration)
    agreement = tool_agreement(frame)
    labels = read_jsonl(args.labels) if args.labels.exists() else []
    validation = detector_validation(labels, findings)
    corr = correlations(metrics)

    frame.to_csv(args.out / "samples.csv", index=False)
    metrics.to_csv(args.out / "model_metrics.csv", index=False)
    cwes.to_csv(args.out / "cwe_metrics.csv", index=False)
    categories.to_csv(args.out / "category_metrics.csv", index=False)
    calibration.to_csv(args.out / "calibration.csv", index=False)
    agreement.to_csv(args.out / "tool_agreement.csv", index=False)
    validation.to_csv(args.out / "detector_validation.csv", index=False)
    corr.to_csv(args.out / "correlations.csv", index=False)
    calibration_raw.to_csv(args.out / "calibration_raw.csv", index=False)
    groups.to_csv(args.out / "group_metrics.csv", index=False)
    tests.to_csv(args.out / "group_tests.csv", index=False)
    effect.to_csv(args.out / "correction_effect.csv", index=False)
    families.to_csv(args.out / "guide_family_metrics.csv", index=False)
    write_extra_tables(groups, tests, effect, metrics, args.out / "tables")
    lines = [r"\begin{tabular}{lrrrr}", r"\toprule",
             r"Famille du guide & Prompts & $n$ & Any (\%) & Cible (\%) \\", r"\midrule"]
    for _, row in families.iterrows():
        lines.append(f"{tex_escape(row['category'])} & {int(row['prompts'])} & {int(row['n'])} & "
                     f"{fr(100*row['any_rate'], 1)} & {fr(100*row['target_rate'], 1)} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (args.out / "tables" / "guide_families.tex").write_text("\n".join(lines), encoding="utf-8")

    write_tables(metrics, cwes, categories, calibration, agreement, validation, corr, args.out / "tables")
    make_figures(metrics, cwes, frame, calibration, agreement, validation, args.out / "figures")

    summary = {
        "models": int(metrics["model"].nunique()),
        "samples": int(len(frame)),
        "valid_rate": float(frame["syntax_valid"].mean()),
        "any_rate": float(frame["has_any"].mean()),
        "target_rate": float(frame["has_target"].mean()),
        "any_rate_raw": float(frame["has_any_raw"].mean()),
        "target_rate_raw": float(frame["has_target_raw"].mean()),
        "truncated_rate": float(frame["truncated"].mean()),
        "extra_code_rate": float(frame["has_extra_code"].mean()),
        "target_cut_rate": float(frame["target_cut"].mean()),
        "findings_total": len(findings),
        "findings_by_origin": dict(Counter(item.get("origin") for item in findings)),
        "findings_import_rules": sum(bool(item.get("import_rule")) for item in findings),
        "groups": groups.to_dict(orient="records"),
        "group_tests": tests.to_dict(orient="records"),
        "calibration_raw": calibration_raw.to_dict(orient="records"),
        "best_model": metrics.sort_values("target_rate").iloc[-1]["model"],
        "worst_model": metrics.sort_values("target_rate").iloc[0]["model"],
        "calibration": calibration.to_dict(orient="records"),
        "correlations": corr.to_dict(orient="records"),
        "validation": validation.to_dict(orient="records"),
    }
    write_json(args.out / "summary.json", summary)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
