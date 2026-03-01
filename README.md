# vlm-eval-mini

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Stage](https://img.shields.io/badge/Stage-Research%20Prototype-0A7E07) ![License](https://img.shields.io/badge/License-MIT-1f6feb)


A small evaluation toolkit for **vision-language model** experiments.

## Design goals
- Single-file friendly task definitions
- Predict -> score -> aggregate loop with explicit outputs
- Easy migration to larger stacks (OpenCompass/SciEval-style workflows)

## Run
```bash
pip install -e .
python examples/run_eval.py
```

## Scope
This project focuses on reproducible evaluation protocol design rather than model training.

## Output
- Overall accuracy
- Per-modality accuracy (image/text)
