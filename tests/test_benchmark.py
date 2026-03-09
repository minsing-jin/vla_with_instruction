from pathlib import Path

from instr_vla.eval.benchmark import run_benchmark
from instr_vla.strategist.baseline import StrategistConfig


CASES = Path(__file__).resolve().parent.parent / "examples" / "benchmark_cases.json"


def test_win_first_config_scores_better_than_default():
    default_summary = run_benchmark(CASES)
    tuned_summary = run_benchmark(
        CASES,
        StrategistConfig(objective_preference=("win_condition", "ui_element", "safe_progress")),
    )
    assert tuned_summary.overall_score > default_summary.overall_score
    assert tuned_summary.success_rate >= default_summary.success_rate


def test_benchmark_summary_has_expected_fields():
    summary = run_benchmark(CASES)
    payload = summary.to_dict()
    assert payload["case_count"] == 3
    assert "overall_score" in payload
    assert len(payload["cases"]) == 3
