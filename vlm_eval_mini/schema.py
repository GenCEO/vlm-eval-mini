from dataclasses import dataclass


@dataclass
class EvalSample:
    sample_id: str
    question: str
    answer: str
    modality: str = "text"


@dataclass
class EvalResult:
    sample_id: str
    prediction: str
    gold: str
    correct: bool
