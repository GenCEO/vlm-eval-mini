from vlm_eval_mini.report import summarize
from vlm_eval_mini.schema import EvalResult


def test_summarize() -> None:
    rows = [
        EvalResult(sample_id="img-1", prediction="a", gold="a", correct=True),
        EvalResult(sample_id="txt-1", prediction="a", gold="b", correct=False),
    ]
    out = summarize(rows)
    assert out["overall_accuracy"] == 0.5
    assert out["image_accuracy"] == 1.0
