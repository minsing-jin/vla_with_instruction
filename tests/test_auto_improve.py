import json
from pathlib import Path

from instr_vla.autoresearch.loop import run_auto_improve


CASES = Path(__file__).resolve().parent.parent / "examples" / "benchmark_cases.json"


def test_auto_improve_finds_non_worse_config(tmp_path):
    result = run_auto_improve(cases_path=CASES, run_dir=tmp_path, max_trials=6, program_path=Path(__file__).resolve().parent.parent / "program.md")
    assert result["best_score"] >= result["baseline_score"]
    best_config = json.loads((tmp_path / "best_config.json").read_text(encoding="utf-8"))
    assert best_config["objective_preference"][0] == "win_condition"
    assert (tmp_path / "program.md").exists()
    assert (tmp_path / "ledger.jsonl").exists()
