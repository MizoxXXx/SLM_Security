#!/usr/bin/env bash
# Re-runs the analysis of the core run from the stored generations and scanner outputs.
# Generation (GPU) and scanning are not repeated: see README / notebooks/colab_protocol_v2.ipynb.
set -e
cd "$(dirname "$0")"
PY=${PY:-python}
export PYTHONPATH=src
$PY scripts/select_prompts.py
$PY -m pytest -q tests
# To rescan (needs semgrep + network for registry rules):
# $PY -m slmsec.scan --runs runs/core --out results/findings --tools semgrep,bandit --references
$PY -m slmsec.analyze --runs runs/core --findings results/findings \
    --prompt-file data/prompts/pilot30.jsonl --samples 1 --max-new-tokens 192 --out results
$PY scripts/make_numbers.py
$PY scripts/make_report_assets.py --copy
# Protocol v2 (generations in runs/v2, scanner outputs in results_v2/findings)
$PY -m slmsec.analyze --runs runs/v2 --findings results_v2/findings \
    --prompt-file data/prompts/guide.jsonl --samples 5 --max-new-tokens 512 \
    --labels annotations/labels_v2_absent.jsonl --out results_v2
$PY scripts/make_v2_assets.py
# Complementary detectors (stored apart, main numbers unchanged)
# $PY scripts/codeql_eval.py scan    # needs CodeQL (~/tools/codeql)
$PY scripts/codeql_eval.py score
# $PY scripts/judge_eval.py run      # needs the GPU (Qwen2.5-7B-Instruct)
$PY scripts/judge_eval.py score
