from vlm_eval_mini import EvalSample, evaluate


def main() -> None:
    samples = [
        EvalSample(sample_id="t1", question="What color is the car?", answer="blue", modality="image"),
        EvalSample(sample_id="t2", question="Count the objects in the image", answer="2", modality="image"),
        EvalSample(sample_id="t3", question="Summarize the caption", answer="unknown", modality="text"),
    ]
    results = evaluate(samples)
    acc = sum(r.correct for r in results) / len(results)
    print(f"accuracy={acc:.2%}")
    for r in results:
        print(r)


if __name__ == "__main__":
    main()
