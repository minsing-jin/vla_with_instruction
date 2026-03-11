from __future__ import annotations

import argparse
import json
from pathlib import Path

from instr_vla.agents.roles import default_roles
from instr_vla.autoresearch.cycle import run_research_cycle
from instr_vla.autoresearch.loop import run_auto_improve
from instr_vla.autoresearch.policy_loop import run_policy_tuning
from instr_vla.core.types import AtomicAction, GameSpec, Observation
from instr_vla.desktop.fixture import FixtureDesktopObserver
from instr_vla.desktop.local import LocalDesktopObserver
from instr_vla.eval.benchmark import run_benchmark
from instr_vla.executor.scripted import ScriptedAtomicExecutor
from instr_vla.executor.tiny_vla_adapter import TinyVLAExecutorAdapter, resolve_tiny_vla
from instr_vla.inject.dry_run import DryRunActionInjector
from instr_vla.inject.local import LocalActionInjector
from instr_vla.policy.model import PolicyRecipeConfig
from instr_vla.policy.train import train_policy_from_cases
from instr_vla.research.experiment import ExperimentRecord, ExperimentRegistry
from instr_vla.session.logging import persist_session_bundle
from instr_vla.session.runner import run_session_once
from instr_vla.specs.compiler import compile_game_spec, load_text
from instr_vla.strategist.baseline import RuleConditionedStrategist, StrategistConfig


def _parse_cursor(raw: str) -> tuple[int, int]:
    left, right = raw.split(",", 1)
    return int(left.strip()), int(right.strip())


def _write_or_print(payload: dict, out_path: str | None) -> None:
    rendered = json.dumps(payload, indent=2, ensure_ascii=False)
    if out_path:
        Path(out_path).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)


def _load_strategist_config(path: str | None) -> StrategistConfig:
    if not path:
        return StrategistConfig()
    return StrategistConfig.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def _load_policy_recipe(path: str | None) -> PolicyRecipeConfig:
    if not path:
        return PolicyRecipeConfig()
    return PolicyRecipeConfig.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def cmd_agent_roles(_: argparse.Namespace) -> None:
    print(json.dumps([role.to_dict() for role in default_roles()], indent=2))


def cmd_resolve_tiny_vla(args: argparse.Namespace) -> None:
    print(json.dumps(resolve_tiny_vla(args.path).__dict__, indent=2))


def cmd_compile_game_spec(args: argparse.Namespace) -> None:
    rule_text = load_text(args.rule_text, args.rule_text_file)
    control_text = load_text(args.control_text, args.control_text_file)
    spec = compile_game_spec(
        title=args.title,
        genre=args.genre,
        rule_text=rule_text,
        control_text=control_text,
        game_id=args.game_id,
    )
    _write_or_print(spec.to_dict(), args.out)


def cmd_capture_observation(args: argparse.Namespace) -> None:
    if args.backend == "fixture":
        observer = FixtureDesktopObserver(
            args.image_path,
            cursor=_parse_cursor(args.cursor),
            metadata={"capture_mode": "offline-fixture"},
        )
    else:
        observer = LocalDesktopObserver()
    observation = observer.capture_observation(
        args.out_dir,
        text_summary=args.summary,
        ui_elements=args.ui_element,
    )
    print(json.dumps(observation.to_dict(), indent=2, ensure_ascii=False))


def cmd_session_once(args: argparse.Namespace) -> None:
    rule_text = load_text(args.rule_text, args.rule_text_file)
    control_text = load_text(args.control_text, args.control_text_file)
    observation = None
    if args.observation_json:
        observation = Observation.from_dict(json.loads(Path(args.observation_json).read_text(encoding="utf-8")))
    effective_out_dir = args.run_dir or args.out_dir
    bundle = run_session_once(
        title=args.title,
        genre=args.genre,
        rule_text=rule_text,
        control_text=control_text,
        human_command=args.human_command,
        observation=observation,
        capture_backend=args.capture_backend,
        out_dir=effective_out_dir,
        image_path=args.image_path,
        cursor=_parse_cursor(args.cursor),
        summary=args.summary,
        ui_elements=args.ui_element,
        game_id=args.game_id,
        resolve_executor=args.resolve_executor,
        tiny_vla_path=args.tiny_vla_path,
        strategist=RuleConditionedStrategist(_load_strategist_config(args.strategist_config)),
    )
    if args.run_dir:
        persist_session_bundle(bundle, args.run_dir)
    _write_or_print(bundle.to_dict(), args.out)


def cmd_session_actions(args: argparse.Namespace) -> None:
    rule_text = load_text(args.rule_text, args.rule_text_file)
    control_text = load_text(args.control_text, args.control_text_file)
    observation = None
    if args.observation_json:
        observation = Observation.from_dict(json.loads(Path(args.observation_json).read_text(encoding="utf-8")))
    bundle = run_session_once(
        title=args.title,
        genre=args.genre,
        rule_text=rule_text,
        control_text=control_text,
        human_command=args.human_command,
        observation=observation,
        capture_backend=args.capture_backend,
        out_dir=args.out_dir,
        image_path=args.image_path,
        cursor=_parse_cursor(args.cursor),
        summary=args.summary,
        ui_elements=args.ui_element,
        game_id=args.game_id,
        resolve_executor=True,
        strategist=RuleConditionedStrategist(_load_strategist_config(args.strategist_config)),
    )
    actions = [action.to_dict() for action in ScriptedAtomicExecutor().execute(bundle.intent, bundle.observation, bundle.game_spec)]
    _write_or_print({"actions": actions, "intent": bundle.intent.to_dict()}, args.out)


def cmd_inject_actions(args: argparse.Namespace) -> None:
    payload = json.loads(Path(args.actions_file).read_text(encoding="utf-8"))
    items = payload.get("actions", payload) if isinstance(payload, dict) else payload
    actions = [AtomicAction.from_dict(item) for item in items]
    if args.backend == "dry-run":
        summary = DryRunActionInjector(args.log_path).inject(actions)
    else:
        summary = LocalActionInjector().inject(actions)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def cmd_benchmark(args: argparse.Namespace) -> None:
    summary = run_benchmark(args.cases, strategist_config=_load_strategist_config(args.strategist_config))
    _write_or_print(summary.to_dict(), args.out)


def cmd_train_policy(args: argparse.Namespace) -> None:
    result = train_policy_from_cases(cases_path=args.cases, out_dir=args.out_dir, recipe=_load_policy_recipe(args.recipe_config))
    _write_or_print(result, args.out)


def cmd_tune_policy(args: argparse.Namespace) -> None:
    result = run_policy_tuning(cases_path=args.cases, run_dir=args.run_dir, max_trials=args.max_trials, program_path=args.program)
    _write_or_print(result, args.out)


def cmd_research_cycle(args: argparse.Namespace) -> None:
    result = run_research_cycle(
        benchmark_cases=args.benchmark_cases,
        policy_cases=args.policy_cases,
        run_dir=args.run_dir,
        max_config_trials=args.max_config_trials,
        max_policy_trials=args.max_policy_trials,
        config_program=args.config_program,
        policy_program=args.policy_program,
    )
    _write_or_print(result, args.out)


def cmd_auto_improve(args: argparse.Namespace) -> None:
    result = run_auto_improve(
        cases_path=args.cases,
        run_dir=args.run_dir,
        max_trials=args.max_trials,
        program_path=args.program,
    )
    _write_or_print(result, args.out)


def cmd_baseline_intent(args: argparse.Namespace) -> None:
    game_spec = GameSpec.from_dict(json.loads(Path(args.game_spec).read_text(encoding="utf-8")))
    observation = Observation.from_dict(json.loads(Path(args.observation).read_text(encoding="utf-8")))
    intent = RuleConditionedStrategist(_load_strategist_config(args.strategist_config)).plan(game_spec, observation, args.human_command)
    payload = intent.to_dict()
    if args.resolve_executor:
        payload["executor_command"] = TinyVLAExecutorAdapter(args.tiny_vla_path).intent_to_command(intent, game_spec)
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def cmd_experiment_log(args: argparse.Namespace) -> None:
    registry = ExperimentRegistry(args.registry)
    record = ExperimentRecord(
        experiment_id=args.experiment_id,
        hypothesis=args.hypothesis,
        papers=args.paper,
        metric_name=args.metric,
        metric_value=args.value,
        notes=args.notes,
    )
    registry.append(record)
    print(json.dumps(record.to_dict(), indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ivla")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_roles = sub.add_parser("agent-roles")
    p_roles.set_defaults(func=cmd_agent_roles)

    p_resolve = sub.add_parser("resolve-tiny-vla")
    p_resolve.add_argument("--path", default=None)
    p_resolve.set_defaults(func=cmd_resolve_tiny_vla)

    p_compile = sub.add_parser("compile-game-spec")
    p_compile.add_argument("--title", required=True)
    p_compile.add_argument("--genre", default="desktop")
    p_compile.add_argument("--game-id", default=None)
    p_compile.add_argument("--rule-text", default=None)
    p_compile.add_argument("--rule-text-file", default=None)
    p_compile.add_argument("--control-text", default=None)
    p_compile.add_argument("--control-text-file", default=None)
    p_compile.add_argument("--out", default=None)
    p_compile.set_defaults(func=cmd_compile_game_spec)

    p_capture = sub.add_parser("capture-observation")
    p_capture.add_argument("--backend", choices=["local", "fixture"], default="local")
    p_capture.add_argument("--out-dir", required=True)
    p_capture.add_argument("--image-path", default=None)
    p_capture.add_argument("--summary", default="")
    p_capture.add_argument("--ui-element", action="append", default=[])
    p_capture.add_argument("--cursor", default="0,0")
    p_capture.set_defaults(func=cmd_capture_observation)

    p_session = sub.add_parser("session-once")
    p_session.add_argument("--title", required=True)
    p_session.add_argument("--genre", default="desktop")
    p_session.add_argument("--game-id", default=None)
    p_session.add_argument("--rule-text", default=None)
    p_session.add_argument("--rule-text-file", default=None)
    p_session.add_argument("--control-text", default=None)
    p_session.add_argument("--control-text-file", default=None)
    p_session.add_argument("--observation-json", default=None)
    p_session.add_argument("--capture-backend", choices=["local", "fixture"], default="fixture")
    p_session.add_argument("--image-path", default=None)
    p_session.add_argument("--out-dir", default="/tmp/ivla_session")
    p_session.add_argument("--run-dir", default=None)
    p_session.add_argument("--summary", default="")
    p_session.add_argument("--ui-element", action="append", default=[])
    p_session.add_argument("--cursor", default="0,0")
    p_session.add_argument("--human-command", default=None)
    p_session.add_argument("--resolve-executor", action="store_true")
    p_session.add_argument("--tiny-vla-path", default=None)
    p_session.add_argument("--strategist-config", default=None)
    p_session.add_argument("--out", default=None)
    p_session.set_defaults(func=cmd_session_once)

    p_actions = sub.add_parser("session-actions")
    p_actions.add_argument("--title", required=True)
    p_actions.add_argument("--genre", default="desktop")
    p_actions.add_argument("--game-id", default=None)
    p_actions.add_argument("--rule-text", default=None)
    p_actions.add_argument("--rule-text-file", default=None)
    p_actions.add_argument("--control-text", default=None)
    p_actions.add_argument("--control-text-file", default=None)
    p_actions.add_argument("--observation-json", default=None)
    p_actions.add_argument("--capture-backend", choices=["local", "fixture"], default="fixture")
    p_actions.add_argument("--image-path", default=None)
    p_actions.add_argument("--out-dir", default="/tmp/ivla_session")
    p_actions.add_argument("--summary", default="")
    p_actions.add_argument("--ui-element", action="append", default=[])
    p_actions.add_argument("--cursor", default="0,0")
    p_actions.add_argument("--human-command", default=None)
    p_actions.add_argument("--strategist-config", default=None)
    p_actions.add_argument("--out", default=None)
    p_actions.set_defaults(func=cmd_session_actions)

    p_inject = sub.add_parser("inject-actions")
    p_inject.add_argument("--backend", choices=["dry-run", "local"], default="dry-run")
    p_inject.add_argument("--actions-file", required=True)
    p_inject.add_argument("--log-path", default=None)
    p_inject.set_defaults(func=cmd_inject_actions)

    p_bench = sub.add_parser("benchmark")
    p_bench.add_argument("--cases", required=True)
    p_bench.add_argument("--strategist-config", default=None)
    p_bench.add_argument("--out", default=None)
    p_bench.set_defaults(func=cmd_benchmark)

    p_train = sub.add_parser("train-policy")
    p_train.add_argument("--cases", required=True)
    p_train.add_argument("--out-dir", required=True)
    p_train.add_argument("--recipe-config", default=None)
    p_train.add_argument("--out", default=None)
    p_train.set_defaults(func=cmd_train_policy)

    p_tune = sub.add_parser("tune-policy")
    p_tune.add_argument("--cases", required=True)
    p_tune.add_argument("--run-dir", required=True)
    p_tune.add_argument("--max-trials", type=int, default=8)
    p_tune.add_argument("--program", default="policy_program.md")
    p_tune.add_argument("--out", default=None)
    p_tune.set_defaults(func=cmd_tune_policy)

    p_cycle = sub.add_parser("research-cycle")
    p_cycle.add_argument("--benchmark-cases", required=True)
    p_cycle.add_argument("--policy-cases", required=True)
    p_cycle.add_argument("--run-dir", required=True)
    p_cycle.add_argument("--max-config-trials", type=int, default=6)
    p_cycle.add_argument("--max-policy-trials", type=int, default=8)
    p_cycle.add_argument("--config-program", default="program.md")
    p_cycle.add_argument("--policy-program", default="policy_program.md")
    p_cycle.add_argument("--out", default=None)
    p_cycle.set_defaults(func=cmd_research_cycle)

    p_improve = sub.add_parser("auto-improve")
    p_improve.add_argument("--cases", required=True)
    p_improve.add_argument("--run-dir", required=True)
    p_improve.add_argument("--max-trials", type=int, default=8)
    p_improve.add_argument("--program", default="program.md")
    p_improve.add_argument("--out", default=None)
    p_improve.set_defaults(func=cmd_auto_improve)

    p_intent = sub.add_parser("baseline-intent")
    p_intent.add_argument("--game-spec", required=True)
    p_intent.add_argument("--observation", required=True)
    p_intent.add_argument("--human-command", default=None)
    p_intent.add_argument("--resolve-executor", action="store_true")
    p_intent.add_argument("--tiny-vla-path", default=None)
    p_intent.add_argument("--strategist-config", default=None)
    p_intent.set_defaults(func=cmd_baseline_intent)

    p_log = sub.add_parser("experiment-log")
    p_log.add_argument("--registry", required=True)
    p_log.add_argument("--experiment-id", default="exp-001")
    p_log.add_argument("--hypothesis", required=True)
    p_log.add_argument("--paper", action="append", default=[])
    p_log.add_argument("--metric", required=True)
    p_log.add_argument("--value", type=float, required=True)
    p_log.add_argument("--notes", default="")
    p_log.set_defaults(func=cmd_experiment_log)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
