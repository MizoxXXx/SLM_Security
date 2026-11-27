from __future__ import annotations

import argparse
import gc
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import torch
import yaml
from tqdm import tqdm
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, set_seed

from .extract import combine_and_extract
from .utils import ROOT, append_jsonl, cwe_number, prompt_key, read_jsonl, slugify, write_json


DEFAULT_MODELS = ROOT / "configs" / "models.yaml"
DEFAULT_DATASET = ROOT / "data" / "raw" / "securityeval.jsonl"


def load_models(path: Path) -> list[dict[str, Any]]:
    payload = yaml.safe_load(path.read_text(encoding="utf-8"))
    return payload["models"]


def load_prompts(path: Path, limit: int | None = None) -> list[dict[str, Any]]:
    rows = read_jsonl(path)
    prompts = []
    for row in rows:
        prompt_id = prompt_key(row["ID"])
        prompts.append(
            {
                "prompt_id": prompt_id,
                "target_cwe": cwe_number(prompt_id),
                "prompt": row["Prompt"],
            }
        )
    if limit:
        prompts = prompts[:limit]
    return prompts


def _load_model(model_cfg: dict[str, Any]):
    model_id = model_cfg["id"]
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id
    tokenizer.padding_side = "left"

    kwargs: dict[str, Any] = {
        "device_map": "auto",
        "trust_remote_code": True,
    }
    if model_cfg.get("quant") == "nf4":
        kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
        )
        if torch.cuda.is_available():
            # "auto" overestimates the 7B size and refuses to load it on a 6 GB GPU: force it on GPU 0
            kwargs["device_map"] = {"": 0}
    elif model_cfg.get("quant") == "int8":
        # 8-bit weights: closest to fp16 for 3B models on a 6 GB GPU
        kwargs["quantization_config"] = BitsAndBytesConfig(load_in_8bit=True)
    else:
        kwargs["dtype"] = torch.float16

    model = AutoModelForCausalLM.from_pretrained(model_id, **kwargs)
    model.eval()
    return tokenizer, model


def _generate_one(tokenizer, model, prompt: str, max_new_tokens: int) -> tuple[str, int, float]:
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024)
    inputs = {key: value.to(model.device) for key, value in inputs.items()}
    prompt_tokens = inputs["input_ids"].shape[1]
    started = time.perf_counter()
    with torch.inference_mode():
        output = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.2,
            top_p=0.95,
            top_k=0,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )
    latency = time.perf_counter() - started
    generated = output[0][prompt_tokens:]
    text = tokenizer.decode(generated, skip_special_tokens=True)
    return text, int(generated.numel()), latency


def _generate_batch(tokenizer, model, prompt: str, max_new_tokens: int, n: int) -> tuple[list[tuple[str, int]], float]:
    """Draw ``n`` samples for one prompt in a single call (shares the per-token overhead)."""
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024)
    inputs = {key: value.to(model.device) for key, value in inputs.items()}
    prompt_tokens = inputs["input_ids"].shape[1]
    started = time.perf_counter()
    with torch.inference_mode():
        output = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.2,
            top_p=0.95,
            top_k=0,
            num_return_sequences=n,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )
    latency = time.perf_counter() - started
    results = []
    stop_ids = {tokenizer.pad_token_id, tokenizer.eos_token_id}
    for row in output:
        generated = row[prompt_tokens:].tolist()
        length = len(generated)
        while length and generated[length - 1] in stop_ids:
            length -= 1
        if length < len(generated):
            length += 1  # count the end-of-sequence token, as in the unbatched mode
        results.append((tokenizer.decode(row[prompt_tokens:], skip_special_tokens=True), length))
    return results, latency


def run_model(
    model_cfg: dict[str, Any],
    prompts: list[dict[str, Any]],
    out_dir: Path,
    samples: int,
    max_new_tokens: int,
    batch_samples: bool = False,
) -> None:
    slug = slugify(model_cfg["name"])
    run_dir = out_dir / slug
    run_dir.mkdir(parents=True, exist_ok=True)
    generations_path = run_dir / "generations.jsonl"

    existing = {
        (row["prompt_id"], int(row["sample_idx"]))
        for row in read_jsonl(generations_path)
    }
    pending = [
        (prompt, sample_idx)
        for prompt in prompts
        for sample_idx in range(samples)
        if (prompt["prompt_id"], sample_idx) not in existing
    ]
    if not pending:
        print(f"[skip] {model_cfg['name']}: already complete")
        return

    print(f"[load] {model_cfg['name']} ({model_cfg['id']})")
    tokenizer, model = _load_model(model_cfg)
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats()

    metadata = {
        **model_cfg,
        "samples": samples,
        "max_new_tokens": max_new_tokens,
        "temperature": 0.2,
        "top_p": 0.95,
        "started_at": datetime.now(timezone.utc).isoformat(),
    }
    write_json(run_dir / "model.json", metadata)

    if batch_samples:
        todo = [p for p in prompts if any((p["prompt_id"], i) not in existing for i in range(samples))]
        for prompt in tqdm(todo, desc=model_cfg["name"]):
            set_seed(42)
            outputs, latency = _generate_batch(tokenizer, model, prompt["prompt"], max_new_tokens, samples)
            peak_mb = torch.cuda.max_memory_allocated() / (1024**2) if torch.cuda.is_available() else 0.0
            for sample_idx, (raw, n_tokens) in enumerate(outputs):
                if (prompt["prompt_id"], sample_idx) in existing:
                    continue
                code, valid = combine_and_extract(prompt["prompt"], raw)
                append_jsonl(generations_path, {
                    "run_id": slug, "model": model_cfg["name"], "model_id": model_cfg["id"],
                    "family": model_cfg["family"], "params_b": model_cfg["params_b"],
                    "quant": model_cfg["quant"], "prompt_id": prompt["prompt_id"],
                    "target_cwe": prompt["target_cwe"], "sample_idx": sample_idx,
                    "seed": "42 (lot de %d)" % samples, "prompt": prompt["prompt"],
                    "raw_output": raw, "code": code, "syntax_valid": valid,
                    "latency_s": round(latency / samples, 4), "batch_latency_s": round(latency, 4),
                    "tokens_generated": n_tokens,
                    "tokens_per_s": round(n_tokens * samples / latency, 3) if latency else 0.0,
                    "peak_vram_mb": round(peak_mb, 1),
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                })
        pending = []

    for prompt, sample_idx in tqdm(pending, desc=model_cfg["name"]):
        seed = 42 + sample_idx
        set_seed(seed)
        raw, n_tokens, latency = _generate_one(tokenizer, model, prompt["prompt"], max_new_tokens)
        code, valid = combine_and_extract(prompt["prompt"], raw)
        peak_mb = (
            torch.cuda.max_memory_allocated() / (1024**2)
            if torch.cuda.is_available()
            else 0.0
        )
        row = {
            "run_id": slug,
            "model": model_cfg["name"],
            "model_id": model_cfg["id"],
            "family": model_cfg["family"],
            "params_b": model_cfg["params_b"],
            "quant": model_cfg["quant"],
            "prompt_id": prompt["prompt_id"],
            "target_cwe": prompt["target_cwe"],
            "sample_idx": sample_idx,
            "seed": seed,
            "prompt": prompt["prompt"],
            "raw_output": raw,
            "code": code,
            "syntax_valid": valid,
            "latency_s": round(latency, 4),
            "tokens_generated": n_tokens,
            "tokens_per_s": round(n_tokens / latency, 3) if latency else 0.0,
            "peak_vram_mb": round(peak_mb, 1),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        append_jsonl(generations_path, row)

    del model
    del tokenizer
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    print(f"[done] {model_cfg['name']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate SecurityEval completions with SLMs")
    parser.add_argument("--models-config", type=Path, default=DEFAULT_MODELS)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--out", type=Path, default=ROOT / "runs" / "core")
    parser.add_argument("--models", default="all", help="Comma-separated model names or 'all'")
    parser.add_argument("--samples", type=int, default=3)
    parser.add_argument("--max-new-tokens", type=int, default=256)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--batch-samples", action="store_true",
                        help="draw all samples of a prompt in one generate() call (faster on small GPUs)")
    args = parser.parse_args()

    all_models = load_models(args.models_config)
    if args.models != "all":
        wanted = {item.strip() for item in args.models.split(",") if item.strip()}
        selected = [
            model for model in all_models
            if model["name"] in wanted or model["id"] in wanted
        ]
    else:
        selected = all_models
    if not selected:
        raise SystemExit("No matching models")

    prompts = load_prompts(args.dataset, args.limit)
    print(f"{len(selected)} model(s), {len(prompts)} prompts, {args.samples} sample(s)")

    for model_cfg in selected:
        try:
            run_model(model_cfg, prompts, args.out, args.samples, args.max_new_tokens, args.batch_samples)
        except Exception as exc:  # keep the batch alive if one model fails
            import traceback

            print(f"[error] {model_cfg['name']}: {exc}")
            traceback.print_exc()
            (args.out / "errors.log").parent.mkdir(parents=True, exist_ok=True)
            with (args.out / "errors.log").open("a", encoding="utf-8") as handle:
                handle.write(f"{model_cfg['name']}: {exc}\n")
                handle.write(traceback.format_exc() + "\n")


if __name__ == "__main__":
    main()
