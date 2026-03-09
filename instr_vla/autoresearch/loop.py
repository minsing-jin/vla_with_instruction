from __future__ import annotations

import json
import shutil
from itertools import product
from pathlib import Path

from instr_vla.eval.benchmark import run_benchmark
from instr_vla.research.experiment import ExperimentRecord, ExperimentRegistry
from instr_vla.strategist.baseline import StrategistConfig


def candidate_configs() -> list[StrategistConfig]:
    objective_options = [
        ("ui_element", "win_condition", "safe_progress"),
        ("win_condition", "ui_element", "safe_progress"),
        ("win_condition", "safe_progress", "ui_element"),
    ]
    baseline = StrategistConfig()
    others = []
    for objective_preference, include_lose_constraints, target_policy, rationale_mode in product(
        objective_options,
        (True, False),
        ("ui_element", "none"),
        ("summary_first", "rule_first"),
    ):
        config = StrategistConfig(
            objective_preference=objective_preference,
            include_lose_constraints=include_lose_constraints,
            target_policy=target_policy,
            rationale_mode=rationale_mode,
        )
        if config != baseline:
            others.append(config)
    others.sort(
        key=lambda config: (
            config.objective_preference[0] != "win_condition",
            config.target_policy != "ui_element",
            not config.include_lose_constraints,
            config.rationale_mode != "summary_first",
            config.objective_preference,
        )
    )
    return [baseline] + others


def run_auto_improve(
    *,
    cases_path: str | Path,
    run_dir: str | Path,
    max_trials: int = 8,
    program_path: str | Path | None = None,
) -> dict:
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    registry = ExperimentRegistry(run_dir / "experiment_registry.jsonl")
    ledger_path = run_dir / "ledger.jsonl"

    candidates = candidate_configs()
    baseline_config = candidates[0]
    selected_candidates = candidates[: max(1, max_trials)]

    best_summary = None
    best_config = None
    baseline_score = None

    with ledger_path.open("w", encoding="utf-8") as ledger:
        for idx, config in enumerate(selected_candidates):
            summary = run_benchmark(cases_path, strategist_config=config)
            record = {
                "trial_id": f"trial-{idx:03d}",
                "strategist_config": config.to_dict(),
                "summary": summary.to_dict(),
            }
            ledger.write(json.dumps(record, ensure_ascii=False) + "\n")
            registry.append(
                ExperimentRecord(
                    experiment_id=record["trial_id"],
                    hypothesis="Structured strategist config search improves benchmark score.",
                    papers=["https://github.com/karpathy/autoresearch"],
                    metric_name="overall_score",
                    metric_value=summary.overall_score,
                    notes=json.dumps(config.to_dict(), ensure_ascii=False),
                )
            )
            if config == baseline_config:
                baseline_score = summary.overall_score
            if best_summary is None or summary.overall_score > best_summary.overall_score:
                best_summary = summary
                best_config = config

    assert best_summary is not None and best_config is not None
    (run_dir / "best_config.json").write_text(json.dumps(best_config.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (run_dir / "best_summary.json").write_text(json.dumps(best_summary.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if program_path and Path(program_path).exists():
        shutil.copy2(program_path, run_dir / "program.md")

    result = {
        "baseline_score": baseline_score,
        "best_score": best_summary.overall_score,
        "improvement": best_summary.overall_score - float(baseline_score or 0.0),
        "best_config": best_config.to_dict(),
        "best_summary_path": str(run_dir / "best_summary.json"),
        "best_config_path": str(run_dir / "best_config.json"),
        "ledger_path": str(ledger_path),
    }
    (run_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return result
