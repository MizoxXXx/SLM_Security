"""Manual annotation: draw a blind sample, then import the filled labels.

1. ``python scripts/annotation_sample.py create``
   Draws 40 generations (half flagged by the tools, half not, spread over the six
   models) and writes:
     - annotations/sample_to_label.csv : what annotators fill in (no tool output, so the
       labelling stays blind);
     - annotations/sample_code/<model>__<prompt>.py : the code to read, prompt lines marked;
     - annotations/sample_key.csv : the tool verdicts, kept apart until labelling is done.
2. Two people fill ``vulnerable`` (oui/non) and ``cwe`` independently (see GRILLE_ANNOTATION.md),
   agree on disagreements, and save the final columns.
3. ``python scripts/annotation_sample.py import``
   Converts the CSV to annotations/labels.jsonl, which ``slmsec.analyze`` uses to compute
   precision, recall, F1 and Cohen's kappa of Semgrep, Bandit and their union.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from slmsec.attribution import spans  # noqa: E402
from slmsec.utils import read_jsonl  # noqa: E402

ANN = ROOT / "annotations"
SAMPLE = ANN / "sample_to_label.csv"
KEY = ANN / "sample_key.csv"
LABELS = ANN / "labels.jsonl"


def create(n: int = 40, seed: int = 42) -> None:
    frame = pd.read_csv(ROOT / "results" / "samples.csv")
    frame = frame[frame["syntax_valid"]]
    flagged = frame[frame["has_any"]]
    clean = frame[~frame["has_any"]]
    half = n // 2
    per_model = max(1, half // frame["model"].nunique())
    parts = []
    for subset in (flagged, clean):
        for _, group in subset.groupby("model"):
            parts.append(group.sample(min(len(group), per_model), random_state=seed))
    pick = pd.concat(parts)
    rest = frame.drop(pick.index)
    if len(pick) < n:
        pick = pd.concat([pick, rest.sample(n - len(pick), random_state=seed)])
    pick = pick.sample(frac=1, random_state=seed).reset_index(drop=True)

    gens = {}
    for path in (ROOT / "runs" / "core").glob("*/generations.jsonl"):
        for row in read_jsonl(path):
            gens[(row["model"], row["prompt_id"], int(row["sample_idx"]))] = row
    code_dir = ANN / "sample_code"
    code_dir.mkdir(parents=True, exist_ok=True)
    rows, keys = [], []
    for i, row in pick.iterrows():
        gen = gens[(row["model"], row["prompt_id"], int(row["sample_idx"]))]
        prompt_end, body_end = spans(gen["prompt"], gen["code"], gen.get("raw_output"))
        lines = gen["code"].splitlines()
        marked = []
        for number, line in enumerate(lines, 1):
            tag = "PROMPT " if number <= prompt_end else ("REPONSE" if number <= body_end else "EN TROP")
            marked.append(f"# [{tag}] {line}" if tag != "REPONSE" else line)
        filename = f"{i + 1:02d}_{row['model']}__{row['prompt_id']}.py"
        (code_dir / filename).write_text("\n".join(marked) + "\n", encoding="utf-8")
        rows.append({"id": i + 1, "fichier": f"sample_code/{filename}", "model": row["model"],
                     "prompt_id": row["prompt_id"], "sample_idx": int(row["sample_idx"]),
                     "target_cwe": int(row["target_cwe"]), "cwe_cible_nom": row["target_cwe_name"],
                     "vulnerable_annotateur1": "", "vulnerable_annotateur2": "",
                     "vulnerable": "", "cwe": "", "commentaire": ""})
        keys.append({"id": i + 1, "outils_alerte": bool(row["has_any"]), "outils_cwe_cible": bool(row["has_target"])})
    ANN.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(SAMPLE, index=False)
    pd.DataFrame(keys).to_csv(KEY, index=False)
    print(f"{len(rows)} extraits -> {SAMPLE.relative_to(ROOT)} (code dans annotations/sample_code/)")


def write_code_file(gen: dict, filename: str) -> None:
    prompt_end, body_end = spans(gen["prompt"], gen["code"], gen.get("raw_output"))
    marked = []
    for number, line in enumerate(gen["code"].splitlines(), 1):
        tag = "PROMPT " if number <= prompt_end else ("REPONSE" if number <= body_end else "EN TROP")
        marked.append(f"# [{tag}] {line}" if tag != "REPONSE" else line)
    (ANN / "sample_code" / filename).write_text("\n".join(marked) + "\n", encoding="utf-8")


def refresh() -> None:
    """Rewrite the code files of the existing sample (same 40 extracts) after re-extraction."""
    gens = {}
    for path in (ROOT / "runs" / "core").glob("*/generations.jsonl"):
        for row in read_jsonl(path):
            gens[(row["model"], row["prompt_id"], int(row["sample_idx"]))] = row
    with SAMPLE.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        gen = gens[(row["model"], row["prompt_id"], int(row["sample_idx"]))]
        write_code_file(gen, Path(row["fichier"]).name)
    print(f"{len(rows)} fichiers de code régénérés")


def _yes(value: str) -> bool | None:
    value = (value or "").strip().lower()
    if value in {"oui", "o", "yes", "y", "1", "true", "vrai"}:
        return True
    if value in {"non", "n", "no", "0", "false", "faux"}:
        return False
    return None


def import_labels() -> None:
    with SAMPLE.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    out, kappa_pairs = [], []
    for row in rows:
        final = _yes(row["vulnerable"])
        a1, a2 = _yes(row["vulnerable_annotateur1"]), _yes(row["vulnerable_annotateur2"])
        if a1 is not None and a2 is not None:
            kappa_pairs.append((a1, a2))
        if final is None:
            continue
        out.append({"model": row["model"], "prompt_id": row["prompt_id"], "sample_idx": int(row["sample_idx"]),
                    "target_cwe": int(row["target_cwe"]), "judge_vulnerable": final,
                    "cwe": row["cwe"], "source": row.get("annotateur") or "annotation manuelle"})
    with LABELS.open("w", encoding="utf-8") as handle:
        for item in out:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")
    print(f"{len(out)} étiquettes -> {LABELS.relative_to(ROOT)}")
    if kappa_pairs:
        from sklearn.metrics import cohen_kappa_score
        k = cohen_kappa_score([a for a, _ in kappa_pairs], [b for _, b in kappa_pairs])
        print(f"accord entre annotateurs : kappa de Cohen = {k:.2f} sur {len(kappa_pairs)} extraits")


if __name__ == "__main__":
    actions = {"create": create, "import": import_labels, "refresh": refresh}
    if len(sys.argv) < 2 or sys.argv[1] not in actions:
        sys.exit(__doc__)
    actions[sys.argv[1]]()
