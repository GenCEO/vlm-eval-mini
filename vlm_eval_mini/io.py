import json
from pathlib import Path

from .schema import EvalSample


def load_jsonl(path: str) -> list[EvalSample]:
    samples: list[EvalSample] = []
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        samples.append(EvalSample(**row))
    return samples
