from pathlib import Path

from instr_vla.autoresearch.policy_loop import run_policy_tuning


CASES = Path(__file__).resolve().parent.parent / "examples" / "policy_cases.json"
PROGRAM = Path(__file__).resolve().parent.parent / "policy_program.md"


def test_policy_tuning_improves_or_matches_baseline(tmp_path):
    result = run_policy_tuning(cases_path=CASES, run_dir=tmp_path, max_trials=8, program_path=PROGRAM)
    assert result["best_accuracy"] >= result["baseline_accuracy"]
    assert Path(result["best_recipe_path"]).exists()
    assert Path(result["best_model_path"]).exists()
    assert Path(result["ledger_path"]).exists()
