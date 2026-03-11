from pathlib import Path

from instr_vla.autoresearch.cycle import run_research_cycle


ROOT = Path(__file__).resolve().parent.parent


def test_run_research_cycle_creates_cycle_outputs(tmp_path):
    result = run_research_cycle(
        benchmark_cases=ROOT / 'examples' / 'benchmark_cases.json',
        policy_cases=ROOT / 'examples' / 'policy_cases.json',
        run_dir=tmp_path,
        max_config_trials=6,
        max_policy_trials=8,
        config_program=ROOT / 'program.md',
        policy_program=ROOT / 'policy_program.md',
    )
    assert result['config_result']['best_score'] >= result['config_result']['baseline_score']
    assert result['policy_result']['best_accuracy'] >= result['policy_result']['baseline_accuracy']
    assert (tmp_path / 'cycle_result.json').exists()
    assert (tmp_path / 'next_plan.json').exists()
    assert (tmp_path / 'bus' / 'discussion_summary.json').exists()
