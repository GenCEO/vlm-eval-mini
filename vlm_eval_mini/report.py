from collections import defaultdict

from .schema import EvalResult


def summarize(results: list[EvalResult]) -> dict[str, float]:
    total = len(results)
    acc = sum(r.correct for r in results) / total if total else 0.0
    by_modality = defaultdict(list)
    for r in results:
        key = "image" if r.sample_id.startswith("img") else "text"
        by_modality[key].append(r.correct)
    out = {"overall_accuracy": round(acc, 4)}
    for k, vals in by_modality.items():
        out[f"{k}_accuracy"] = round(sum(vals) / len(vals), 4)
    return out
