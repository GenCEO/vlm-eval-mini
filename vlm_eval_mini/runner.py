from .schema import EvalSample, EvalResult


def mock_model_predict(question: str, modality: str) -> str:
    q = question.lower()
    if "color" in q:
        return "blue"
    if modality == "image" and "count" in q:
        return "2"
    return "unknown"


def evaluate(samples: list[EvalSample]) -> list[EvalResult]:
    results: list[EvalResult] = []
    for sample in samples:
        pred = mock_model_predict(sample.question, sample.modality)
        results.append(
            EvalResult(
                sample_id=sample.sample_id,
                prediction=pred,
                gold=sample.answer,
                correct=(pred.strip().lower() == sample.answer.strip().lower()),
            )
        )
    return results
