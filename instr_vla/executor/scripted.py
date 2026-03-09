from __future__ import annotations

from dataclasses import dataclass

from instr_vla.core.types import AtomicAction, GameSpec, Intent, Observation
from instr_vla.executor.base import ExecutorAdapter


@dataclass(frozen=True)
class ScriptedExecutorConfig:
    default_button: str = "LEFT"


class ScriptedAtomicExecutor(ExecutorAdapter):
    def __init__(self, config: ScriptedExecutorConfig | None = None) -> None:
        self.config = config or ScriptedExecutorConfig()

    def execute(self, intent: Intent, observation: Observation, game_spec: GameSpec) -> list[AtomicAction]:
        objective = intent.objective.strip()
        lowered = objective.lower()
        if lowered.startswith("click "):
            x, y = observation.cursor
            return [
                AtomicAction("MOVE_TO", {"x": x, "y": y}, observation.timestamp),
                AtomicAction(
                    "CLICK",
                    {"x": x, "y": y, "button": self.config.default_button, "target": intent.target or objective[6:]},
                    observation.timestamp,
                ),
            ]
        if lowered.startswith("press "):
            key = objective.split(maxsplit=1)[1].split()[0].upper()
            return [AtomicAction("KEY", {"key": key}, observation.timestamp)]
        if lowered.startswith("type "):
            return [AtomicAction("TYPE_TEXT", {"text": objective[5:]}, observation.timestamp)]
        return [AtomicAction("NOOP", {"objective": intent.objective}, observation.timestamp)]
