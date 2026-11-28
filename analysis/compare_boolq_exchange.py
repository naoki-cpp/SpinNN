"""Compare paired BoolQ choice scores from the same trained carry adapter."""

import argparse
import json
import math
import statistics
from pathlib import Path


def sample_index(run):
    samples = run["samples"]["boolq"]
    index = {sample["doc_id"]: sample for sample in samples}
    if len(index) != len(samples):
        raise ValueError("Duplicate BoolQ document ID")
    return index


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("on", type=Path)
    parser.add_argument("off", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    on, off = (json.loads(path.read_text(encoding="utf-8")) for path in (args.on, args.off))
    on_meta, off_meta = on["orbit_eval"], off["orbit_eval"]
    for key in (
        "adapter", "mode", "dtype", "gpu", "torch", "cuda", "precision_policy",
        "limit_per_leaf", "max_length", "num_fewshot_override", "chat_template",
    ):
        if on_meta[key] != off_meta[key]:
            raise ValueError(f"Evaluation settings differ: {key}")
    if (on_meta["mode"] != "carry" or not on_meta["adapter"]
            or on_meta["llg_exchange"] == 0 or off_meta["llg_exchange"] != 0
            or on_meta["training"] is not None or off_meta["training"] is not None):
        raise ValueError("Expected a fixed trained carry adapter with exchange toggled")
    a, b = sample_index(on), sample_index(off)
    if a.keys() != b.keys() or len(a) != on_meta["limit_per_leaf"]:
        raise ValueError("Evaluation examples differ or are incomplete")
    rows = []
    for doc_id, on_sample in sorted(a.items()):
        off_sample = b[doc_id]
        for key in ("doc_hash", "prompt_hash", "target_hash", "arguments", "target"):
            if on_sample[key] != off_sample[key]:
                raise ValueError(f"Document {doc_id} differs: {key}")
        target = int(on_sample["target"])
        on_scores, off_scores = (
            [choice[0] for choice in sample["filtered_resps"]] for sample in (on_sample, off_sample)
        )
        if (target not in (0, 1) or len(on_scores) != 2 or len(off_scores) != 2
                or not all(map(math.isfinite, on_scores + off_scores))):
            raise ValueError(f"Invalid BoolQ choice scores: {doc_id}")
        on_correct, off_correct = (int(sample["acc"]) for sample in (on_sample, off_sample))
        for scores, correct in ((on_scores, on_correct), (off_scores, off_correct)):
            if int(max(range(2), key=scores.__getitem__) == target) != correct:
                raise ValueError(f"Score-derived correctness disagrees: {doc_id}")
        on_margin = on_scores[target] - on_scores[1 - target]
        off_margin = off_scores[target] - off_scores[1 - target]
        rows.append({
            "doc_id": doc_id, "question": on_sample["doc"]["question"],
            "choices": [item[1] for item in on_sample["arguments"]],
            "target": target, "on_scores": on_scores, "off_scores": off_scores,
            "on_correct": on_correct, "off_correct": off_correct,
            "on_margin": on_margin, "off_margin": off_margin,
            "margin_change_on_minus_off": on_margin - off_margin,
        })
    result = {
        "on": on_meta, "off": off_meta, "n": len(rows),
        "on_correct": sum(row["on_correct"] for row in rows),
        "off_correct": sum(row["off_correct"] for row in rows),
        "on_only": sum(row["on_correct"] > row["off_correct"] for row in rows),
        "off_only": sum(row["off_correct"] > row["on_correct"] for row in rows),
        "median_margin_change": statistics.median(row["margin_change_on_minus_off"] for row in rows),
        "rows": rows,
    }
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
