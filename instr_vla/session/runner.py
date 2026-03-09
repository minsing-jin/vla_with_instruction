from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from instr_vla.core.types import GameSpec, Intent, Observation
from instr_vla.desktop.fixture import FixtureDesktopObserver
from instr_vla.desktop.local import LocalDesktopObserver
from instr_vla.executor.tiny_vla_adapter import TinyVLAExecutorAdapter
from instr_vla.specs.compiler import compile_game_spec
from instr_vla.strategist.baseline import RuleConditionedStrategist


@dataclass
class SessionBundle:
    game_spec: GameSpec
    observation: Observation
    intent: Intent
    executor_command: dict | None = None

    def to_dict(self) -> dict:
        payload = {
            "game_spec": self.game_spec.to_dict(),
            "observation": self.observation.to_dict(),
            "intent": self.intent.to_dict(),
        }
        if self.executor_command is not None:
            payload["executor_command"] = self.executor_command
        return payload


def _capture_observation(
    *,
    capture_backend: str,
    out_dir: str | Path,
    image_path: str | None,
    cursor: tuple[int, int],
    summary: str,
    ui_elements: list[str],
) -> Observation:
    if capture_backend == "fixture":
        observer = FixtureDesktopObserver(image_path or "", cursor=cursor, metadata={"capture_mode": "offline-fixture"})
    elif capture_backend == "local":
        observer = LocalDesktopObserver()
    else:
        raise ValueError(f"unsupported capture_backend: {capture_backend}")
    return observer.capture_observation(out_dir, text_summary=summary, ui_elements=ui_elements)


def run_session_once(
    *,
    title: str,
    genre: str,
    rule_text: str,
    control_text: str,
    human_command: str | None = None,
    observation: Observation | None = None,
    capture_backend: str = "fixture",
    out_dir: str | Path = "/tmp/ivla_session",
    image_path: str | None = None,
    cursor: tuple[int, int] = (0, 0),
    summary: str = "",
    ui_elements: list[str] | None = None,
    game_id: str | None = None,
    resolve_executor: bool = False,
    tiny_vla_path: str | None = None,
    strategist: RuleConditionedStrategist | None = None,
) -> SessionBundle:
    spec = compile_game_spec(
        title=title,
        genre=genre,
        rule_text=rule_text,
        control_text=control_text,
        game_id=game_id,
    )
    if observation is None:
        observation = _capture_observation(
            capture_backend=capture_backend,
            out_dir=out_dir,
            image_path=image_path,
            cursor=cursor,
            summary=summary,
            ui_elements=ui_elements or [],
        )
    strategist_impl = strategist or RuleConditionedStrategist()
    intent = strategist_impl.plan(spec, observation, human_command)
    executor_command = None
    if resolve_executor:
        executor_command = TinyVLAExecutorAdapter(tiny_vla_path).intent_to_command(intent, spec)
    return SessionBundle(
        game_spec=spec,
        observation=observation,
        intent=intent,
        executor_command=executor_command,
    )
