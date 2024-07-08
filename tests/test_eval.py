from vlm_eval_mini import EvalSample, evaluate


def test_eval_pipeline() -> None:
    samples = [EvalSample(sample_id="a", question="What color is it?", answer="blue", modality="image")]
    out = evaluate(samples)
    assert len(out) == 1
    assert out[0].correct is True
