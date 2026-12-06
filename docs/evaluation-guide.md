# Separating training and evaluation data

How sensitive is the link classifier to the generated data used for training and testing?

## Run the check

Use the repository's setup instructions to install its dependencies, then run from the repository root.

```sh
python -m phishlens.evaluate --train-seed 3 --test-seed 107 > evaluation.json
```

## Read the result

Repeat with several different training and test seeds and retain each JSON result. The test seed is the actual data-generator seed. The command rejects equal seeds to avoid evaluating on its training data. Compare false positives as well as attack detection.

## Record the experiment

Keep the commit ID, Python version, dependency versions, command, input data source, and output together. Record failed runs too. Report measured results with their test conditions.

## Explain the work

Be ready to explain the research question, the implementation you worked on, one failure caught by a test, and what the evidence cannot establish.

## Limits

Different random seeds remain samples from the same synthetic generator. Use the existing public-data evaluation separately when discussing external performance.
