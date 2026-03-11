import json
from pathlib import Path

from instr_vla.policy.train import load_policy_model, train_policy_from_cases


CASES = Path(__file__).resolve().parent.parent / "examples" / "policy_cases.json"


def test_train_policy_writes_model_and_metrics(tmp_path):
    result = train_policy_from_cases(cases_path=CASES, out_dir=tmp_path)
    assert Path(result["model_path"]).exists()
    assert result["train_metrics"]["accuracy"] >= 0.0
    assert result["val_metrics"]["accuracy"] >= 0.0
    model = load_policy_model(result["model_path"])
    payload = json.loads(Path(result["model_path"]).read_text(encoding="utf-8"))
    assert payload["recipe"]["include_summary"] is True
    assert model.recipe.include_summary is True
