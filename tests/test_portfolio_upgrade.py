import json
from phishlens.evaluate import main

def test_cli_records_actual_seeds(capsys):
    main(["--train-seed", "3", "--test-seed", "107"])
    result = json.loads(capsys.readouterr().out)
    assert result["train_seed"] == 3
    assert result["evaluation_seed"] == 107
