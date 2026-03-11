from __future__ import annotations

import json
from pathlib import Path

from instr_vla.autoresearch.loop import run_auto_improve
from instr_vla.autoresearch.policy_loop import run_policy_tuning
from instr_vla.research.discussion import publish_discussion, synthesize_discussion, write_next_plan


def run_research_cycle(
    *,
    benchmark_cases: str | Path,
    policy_cases: str | Path,
    run_dir: str | Path,
    max_config_trials: int = 6,
    max_policy_trials: int = 8,
    config_program: str | Path = "program.md",
    policy_program: str | Path = "policy_program.md",
) -> dict:
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)

    config_result = run_auto_improve(
        cases_path=benchmark_cases,
        run_dir=run_dir / "strategist",
        max_trials=max_config_trials,
        program_path=config_program,
    )
    policy_result = run_policy_tuning(
        cases_path=policy_cases,
        run_dir=run_dir / "policy",
        max_trials=max_policy_trials,
        program_path=policy_program,
    )
    messages = synthesize_discussion(config_result, policy_result)
    discussion_summary = publish_discussion(messages, run_dir / "bus")
    next_plan = write_next_plan(messages, run_dir / "next_plan.json")

    result = {
        "config_result": config_result,
        "policy_result": policy_result,
        "discussion_summary": discussion_summary,
        "next_plan": next_plan,
    }
    (run_dir / "cycle_result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return result
