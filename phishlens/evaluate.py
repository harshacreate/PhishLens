"""Print test scores for the sample link data. The script holds some examples back from
training so it can measure how the model handles new examples.
"""

import json

from phishlens.model import PhishModel


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--train-seed", type=int, default=0)
    parser.add_argument("--test-seed", type=int, default=51,
                        help="actual seed used to generate evaluation data")
    args = parser.parse_args(argv)
    if min(args.train_seed, args.test_seed) < 0:
        parser.error("seeds must be nonnegative")
    if args.train_seed == args.test_seed:
        parser.error("training and evaluation seeds must differ")
    model = PhishModel.train(seed=args.train_seed)
    result = model.evaluate(seed=args.test_seed - 50)
    print(json.dumps({"dataset": "synthetic generated URL features",
                      "train_seed": args.train_seed, "evaluation_seed": args.test_seed, **result}, indent=2))


if __name__ == "__main__":
    main()
