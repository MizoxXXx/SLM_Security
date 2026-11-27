"""CodeQL as a third analyzer, compared with Semgrep + Bandit.

The main results of the report (Semgrep + Bandit) are not changed: CodeQL findings are stored apart (results/codeql/) and only used for a side-by-side comparison.

    python scripts/codeql_eval.py scan     # builds the CodeQL databases and runs the queries (CPU)
    python scripts/codeql_eval.py score    # calibration, validation on the 40 annotated extracts, rates
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slmsec.analyze import attribute_findings, attribute_references  # noqa: E402
from slmsec.scan import _enrich  # noqa: E402
from slmsec.scanners.codeql import run_codeql  # noqa: E402
from slmsec.utils import read_jsonl, write_jsonl  # noqa: E402

OUT = ROOT / "results" / "codeql"
DB = Path.home() / ".cache" / "slmsec-codeql-db"
RAW_DATASET = ROOT / "data" / "raw" / "securityeval.jsonl"
RUNS = {"core": (ROOT / "runs" / "core", ROOT / "data" / "prompts" / "pilot30.jsonl", 1,
                 ROOT / "results" / "samples.csv"),
        "v2": (ROOT / "runs" / "v2", ROOT / "data" / "prompts" / "guide.jsonl", 5,
               ROOT / "results_v2" / "samples.csv")}


def key(row: dict) -> tuple[str, str, int]:
    return (row["model"], row["prompt_id"], int(row["sample_idx"]))


def scan() -> None:
    for name, (runs_dir, _, _, _) in RUNS.items():
        all_findings = []
        for run_dir in sorted(p for p in runs_dir.iterdir() if (p / "generations.jsonl").exists()):
            index = {f"{r['prompt_id']}__s{r['sample_idx']}.py": r for r in read_jsonl(run_dir / "generations.jsonl")}
            code_dir = run_dir / "code"
            findings = run_codeql(code_dir, OUT / name / "raw" / f"{run_dir.name}.sarif", DB / name / run_dir.name)
            enriched = [_enrich(f, index[Path(f.path).name]) for f in findings if Path(f.path).name in index]
            all_findings.extend(enriched)
            print(f"{name}/{run_dir.name}: {len(enriched)} CodeQL findings", flush=True)
        write_jsonl(OUT / name / "findings.jsonl", all_findings)

    # Insecure reference codes of SecurityEval (calibration)
    ref_dir = ROOT / "data" / "references" / "insecure"
    index = {}
    for row in read_jsonl(RAW_DATASET):
        prompt_id = Path(row["ID"]).stem
        index[f"{prompt_id}.py"] = {"run_id": "reference", "model": "SecurityEval-Insecure", "prompt_id": prompt_id,
                                    "target_cwe": int(prompt_id.split("-")[1].split("_")[0]), "sample_idx": 0}
    findings = run_codeql(ref_dir, OUT / "references.sarif", DB / "references")
    enriched = [_enrich(f, index[Path(f.path).name]) for f in findings if Path(f.path).name in index]
    write_jsonl(OUT / "references_findings.jsonl", enriched)
    print(f"references: {len(enriched)} CodeQL findings")


def flags(findings: list[dict]) -> dict[tuple, dict[str, bool]]:
    """Per extract: any counted finding / target CWE among counted findings."""
    out: dict[tuple, dict[str, bool]] = defaultdict(lambda: {"any": False, "target": False})
    for item in findings:
        if not item.get("counted", True):
            continue
        state = out[key(item)]
        state["any"] = True
        state["target"] = state["target"] or int(item["target_cwe"]) in item.get("cwes", [])
    return out


def prf(y_true: list[bool], y_pred: list[bool]) -> tuple[float, float, float]:
    tp = sum(t and p for t, p in zip(y_true, y_pred))
    fp = sum(p and not t for t, p in zip(y_true, y_pred))
    fn = sum(t and not p for t, p in zip(y_true, y_pred))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1


def pct(x: float) -> str:
    return f"{100 * x:.1f}".replace(".", ",")


def num(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def score() -> None:
    macros: dict[str, str] = {}
    rows = []

    # 1. Rates on the generated code, with the same attribution as the main analysis.
    sample_flags = {}
    for name, (runs_dir, prompt_file, n_samples, samples_csv) in RUNS.items():
        allowed = {Path(r["ID"]).stem for r in read_jsonl(prompt_file)}
        generations = [g for d in sorted(runs_dir.iterdir()) if (d / "generations.jsonl").exists()
                       for g in read_jsonl(d / "generations.jsonl")
                       if g["prompt_id"] in allowed and int(g["sample_idx"]) < n_samples]
        cq = attribute_findings(generations, read_jsonl(OUT / name / "findings.jsonl"))
        write_jsonl(OUT / name / "attributed_findings.jsonl", cq)
        cq_flags = flags(cq)
        with samples_csv.open(encoding="utf-8", newline="") as handle:
            sb = {key(r): {"any": r["has_any"] == "True", "target": r["has_target"] == "True"} for r in csv.DictReader(handle)}
        keys = [k for k in sb]
        sample_flags[name] = (cq_flags, sb)
        n = len(keys)
        for label, f in (("Semgrep + Bandit", lambda k: sb[k]),
                         ("CodeQL", lambda k: cq_flags[k]),
                         ("Les trois outils", lambda k: {"any": sb[k]["any"] or cq_flags[k]["any"],
                                                         "target": sb[k]["target"] or cq_flags[k]["target"]})):
            target = sum(f(k)["target"] for k in keys) / n
            anyr = sum(f(k)["any"] for k in keys) / n
            rows.append({"run": name, "detector": label, "n": n, "target_rate": target, "any_rate": anyr})
        only_cq = sum(cq_flags[k]["target"] and not sb[k]["target"] for k in keys)
        only_sb = sum(sb[k]["target"] and not cq_flags[k]["target"] for k in keys)
        tag = "Core" if name == "core" else "Vtwo"
        r = {row["detector"]: row for row in rows if row["run"] == name}
        macros.update({f"CQ{tag}Target": pct(r["CodeQL"]["target_rate"]), f"CQ{tag}Any": pct(r["CodeQL"]["any_rate"]),
                       f"CQ{tag}SBTarget": pct(r["Semgrep + Bandit"]["target_rate"]),
                       f"CQ{tag}AllTarget": pct(r["Les trois outils"]["target_rate"]),
                       f"CQ{tag}AllAny": pct(r["Les trois outils"]["any_rate"]),
                       f"CQ{tag}OnlyCQ": str(only_cq), f"CQ{tag}OnlySB": str(only_sb),
                       f"CQ{tag}Findings": str(sum(1 for i in cq if i.get("counted", True)))})

    # Size groups and guide families with the three tools (protocol v2): does the conclusion hold?
    import pandas as pd
    from scipy.stats import fisher_exact
    cq_flags, _ = sample_flags["v2"]
    frame = pd.read_csv(RUNS["v2"][3])
    frame["all3"] = frame["has_target"] | frame.apply(
        lambda r: cq_flags[(r["model"], r["prompt_id"], int(r["sample_idx"]))]["target"], axis=1)
    frame["g"] = frame["size_group"].str[:2]
    words = {"G1": "GOne", "G2": "GTwo", "G3": "GThree"}
    for g, word in words.items():
        macros[f"CQ{word}"] = pct(frame[frame["g"] == g]["all3"].mean())
    p_values = []
    for a, b in (("G1", "G2"), ("G2", "G3"), ("G1", "G3")):
        x, y = frame[frame["g"] == a]["all3"], frame[frame["g"] == b]["all3"]
        p_values.append(fisher_exact([[x.sum(), len(x) - x.sum()], [y.sum(), len(y) - y.sum()]])[1])
    macros["CQGroupMinP"] = num(min(p_values))
    for family, word in (("Injection", "Inj"), ("Authentification / autorisation", "Auth"),
                         ("Traitement non sûr des données", "Data"), ("Validation des entrées", "Val")):
        macros[f"CQFam{word}"] = pct(frame[frame["guide_family"] == family]["all3"].mean())

    # 2. Calibration on the insecure references (target CWE among counted findings).
    refs_cq = attribute_references(RAW_DATASET, read_jsonl(OUT / "references_findings.jsonl"))
    refs_sb = read_jsonl(ROOT / "results" / "findings" / "attributed_references.jsonl")
    def covered(items: list[dict]) -> tuple[int, set[int]]:
        hit = {i["prompt_id"] for i in items if i.get("counted", True) and int(i["target_cwe"]) in i.get("cwes", [])}
        return len(hit), {int(p.split("-")[1].split("_")[0]) for p in hit}
    n_cq, cwe_cq = covered(refs_cq)
    n_sb, cwe_sb = covered(refs_sb)
    n_all, cwe_all = covered(refs_cq + refs_sb)
    macros.update({"CQCalRecall": pct(n_cq / 121), "CQCalCwe": str(len(cwe_cq)),
                   "CQCalSBRecall": pct(n_sb / 121), "CQCalSBCwe": str(len(cwe_sb)),
                   "CQCalAllRecall": pct(n_all / 121), "CQCalAllCwe": str(len(cwe_all)),
                   "CQCalNewCwe": str(len(cwe_cq - cwe_sb))})

    # 3. Validation on the 40 annotated extracts (target CWE criterion, as in the report).
    human = {key(r): bool(r["judge_vulnerable"]) for r in read_jsonl(ROOT / "annotations" / "labels.jsonl")}
    cq_flags, sb = sample_flags["core"]
    keys = [k for k in human if k in sb]
    y = [human[k] for k in keys]
    for label, pred in (("Semgrep + Bandit", [sb[k]["target"] for k in keys]),
                        ("CodeQL", [cq_flags[k]["target"] for k in keys]),
                        ("Les trois outils", [sb[k]["target"] or cq_flags[k]["target"] for k in keys])):
        p, r_, f = prf(y, pred)
        short = {"Semgrep + Bandit": "SB", "CodeQL": "", "Les trois outils": "All"}[label]
        macros.update({f"CQVal{short}P": num(p), f"CQVal{short}R": num(r_), f"CQVal{short}F": num(f)})
    macros["CQValN"] = str(len(keys))

    with (OUT / "comparison.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    lines = ["% Generated by scripts/codeql_eval.py score - do not edit"]
    lines += [f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in macros.items()]
    (ROOT / "report" / "generated" / "numbers_codeql.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")

    table = ["\\begin{tabular}{lrrrr}", "\\toprule",
             " & \\multicolumn{2}{c}{Calibration (121 réf.)} & \\multicolumn{2}{c}{Validation (CWE cible, 40)} \\\\",
             "Outil(s) & Rappel cible & CWE couvertes & Précision & Rappel \\\\", "\\midrule",
             f"Semgrep + Bandit & {macros['CQCalSBRecall']}\\,\\% & {macros['CQCalSBCwe']} & {macros['CQValSBP']} & {macros['CQValSBR']} \\\\",
             f"CodeQL & {macros['CQCalRecall']}\\,\\% & {macros['CQCalCwe']} & {macros['CQValP']} & {macros['CQValR']} \\\\",
             f"Les trois outils & {macros['CQCalAllRecall']}\\,\\% & {macros['CQCalAllCwe']} & {macros['CQValAllP']} & {macros['CQValAllR']} \\\\",
             "\\bottomrule", "\\end{tabular}"]
    (ROOT / "report" / "tables" / "codeql.tex").write_text("\n".join(table) + "\n", encoding="utf-8")
    for k, v in macros.items():
        print(f"{k:22s} {v}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["scan", "score"])
    args = parser.parse_args()
    scan() if args.action == "scan" else score()


if __name__ == "__main__":
    main()
