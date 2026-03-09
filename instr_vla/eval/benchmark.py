from __future__ import annotations

import json
import statistics
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from instr_vla.core.types import Observation
from instr_vla.executor.scripted import ScriptedAtomicExecutor
from instr_vla.session.runner import run_session_once
from instr_vla.strategist.baseline import RuleConditionedStrategist, StrategistConfig


@dataclass
class BenchmarkCase:
    case_id: str
    title: str
    genre: str
    rule_text: str
    control_text: str
    observation: dict
    human_command: str | None = None
    expected: dict | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "BenchmarkCase":
        return cls(**data)


@dataclass
class BenchmarkSummary:
    case_count: int
    success_rate: float
    actionability_rate: float
    intent_source_accuracy: float
    action_type_accuracy: float
    avg_latency_ms: float
    p95_latency_ms: float
    overall_score: float
    cases: list[dict]
    strategist_config: dict

    def to_dict(self) -> dict:
        return asdict(self)


def load_benchmark_cases(path: str | Path) -> list[BenchmarkCase]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return [BenchmarkCase.from_dict(item) for item in payload]


def _contains_match(actual: str | None, expected_fragment: str | None) -> bool:
    if expected_fragment is None:
        return True
    return expected_fragment.lower() in (actual or "").lower()


def run_benchmark(
    cases: list[BenchmarkCase] | str | Path,
    strategist_config: StrategistConfig | None = None,
) -> BenchmarkSummary:
    loaded_cases = load_benchmark_cases(cases) if isinstance(cases, (str, Path)) else cases
    config = strategist_config or StrategistConfig()
    strategist = RuleConditionedStrategist(config)
    executor = ScriptedAtomicExecutor()

    results: list[dict] = []
    latencies: list[float] = []
    successes = 0
    actionable = 0
    source_matches = 0
    action_matches = 0

    for case in loaded_cases:
        observation = Observation.from_dict(case.observation)
        start = time.perf_counter()
        bundle = run_session_once(
            title=case.title,
            genre=case.genre,
            rule_text=case.rule_text,
            control_text=case.control_text,
            human_command=case.human_command,
            observation=observation,
            resolve_executor=True,
            strategist=strategist,
        )
        actions = executor.execute(bundle.intent, bundle.observation, bundle.game_spec)
        latency_ms = (time.perf_counter() - start) * 1000.0
        latencies.append(latency_ms)

        expected = case.expected or {}
        first_action = actions[0].action_type if actions else None
        source_ok = bundle.intent.source == expected.get("intent_source", bundle.intent.source)
        objective_ok = _contains_match(bundle.intent.objective, expected.get("objective_contains"))
        action_ok = first_action == expected.get("action_type", first_action)
        command_ok = bundle.executor_command is None or bundle.executor_command.get("skill") == expected.get("executor_skill", bundle.executor_command.get("skill"))
        constraint_ok = _contains_match(" | ".join(bundle.intent.constraints), expected.get("constraint_contains"))
        case_success = all([source_ok, objective_ok, action_ok, command_ok, constraint_ok])
        results.append(
            {
                "case_id": case.case_id,
                "success": case_success,
                "latency_ms": latency_ms,
                "intent_source": bundle.intent.source,
                "objective": bundle.intent.objective,
                "action_type": first_action,
                "executor_skill": bundle.executor_command.get("skill") if bundle.executor_command else None,
            }
        )
        successes += int(case_success)
        source_matches += int(source_ok)
        action_matches += int(action_ok)
        actionable += int(first_action != "NOOP")

    success_rate = successes / len(loaded_cases)
    actionability_rate = actionable / len(loaded_cases)
    intent_source_accuracy = source_matches / len(loaded_cases)
    action_type_accuracy = action_matches / len(loaded_cases)
    avg_latency_ms = statistics.fmean(latencies)
    p95_latency_ms = max(latencies) if len(latencies) == 1 else statistics.quantiles(latencies, n=20)[-1]
    overall_score = success_rate * 100.0 + actionability_rate * 20.0 + intent_source_accuracy * 5.0 + action_type_accuracy * 5.0 - p95_latency_ms * 0.01
    return BenchmarkSummary(
        case_count=len(loaded_cases),
        success_rate=success_rate,
        actionability_rate=actionability_rate,
        intent_source_accuracy=intent_source_accuracy,
        action_type_accuracy=action_type_accuracy,
        avg_latency_ms=avg_latency_ms,
        p95_latency_ms=p95_latency_ms,
        overall_score=overall_score,
        cases=results,
        strategist_config=config.to_dict(),
    )
