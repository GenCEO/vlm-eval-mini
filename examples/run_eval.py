from vlm_eval_mini import EvalSample, evaluate
from vlm_eval_mini.io import load_jsonl
from vlm_eval_mini.report import summarize


def main() -> None:
    samples = load_jsonl("tasks/demo.jsonl")
    results = evaluate(samples)
    metrics = summarize(results)
    print(metrics)
    for r in results:
        print(r)


if __name__ == "__main__":
    main()
