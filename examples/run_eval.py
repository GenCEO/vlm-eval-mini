from vlm_eval_mini import EvalSample, evaluate
from vlm_eval_mini.io import load_jsonl


def main() -> None:
    samples = load_jsonl("tasks/demo.jsonl")
    results = evaluate(samples)
    acc = sum(r.correct for r in results) / len(results)
    print(f"accuracy={acc:.2%}")
    for r in results:
        print(r)


if __name__ == "__main__":
    main()
