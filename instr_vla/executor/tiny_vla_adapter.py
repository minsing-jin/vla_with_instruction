from __future__ import annotations

import importlib
import os
import sys
from dataclasses import dataclass
from pathlib import Path

from instr_vla.core.types import AtomicAction, GameSpec, Intent, Observation
from instr_vla.executor.base import ExecutorAdapter


@dataclass
class TinyVLAResolution:
    available: bool
    reason: str
    module_path: str | None = None


def _import_from_path(candidate: str) -> TinyVLAResolution:
    path = Path(candidate)
    if not path.exists():
        return TinyVLAResolution(False, f"tiny_vla path not found: {candidate}")

    sys.path.insert(0, str(path))
    try:
        module = importlib.import_module("vla")
        return TinyVLAResolution(True, "imported from optional path", getattr(module, "__file__", None))
    except Exception as exc:
        return TinyVLAResolution(False, f"failed to import optional tiny_vla: {exc}")


def resolve_tiny_vla(explicit_path: str | None = None) -> TinyVLAResolution:
    if explicit_path is not None:
        return _import_from_path(explicit_path)

    try:
        module = importlib.import_module("vla")
        return TinyVLAResolution(True, "imported from environment", getattr(module, "__file__", None))
    except Exception:
        pass

    candidate = os.getenv("TINY_VLA_PATH") or "/Users/jinminseong/Desktop/tiny_vla"
    return _import_from_path(candidate)


class TinyVLAExecutorAdapter(ExecutorAdapter):
    def __init__(self, explicit_path: str | None = None) -> None:
        self.resolution = resolve_tiny_vla(explicit_path)

    def intent_to_command(self, intent: Intent, game_spec: GameSpec) -> dict:
        objective = intent.objective.lower()
        if "type" in objective:
            skill = "TYPE_TEXT"
        elif "hotkey" in objective:
            skill = "PRESS_HOTKEY"
        elif "press" in objective or "key" in objective:
            skill = "PRESS_KEY"
        else:
            skill = "CLICK_UI"
        return {
            "cmd_id": intent.intent_id,
            "skill": skill,
            "hint": {"text": intent.objective},
            "constraints": {"game_id": game_spec.game_id},
            "guard": {"type": "NOOP"},
            "budget": {"max_steps": 16, "max_seconds": 2.0, "max_retries": 1},
        }

    def execute(self, intent: Intent, observation: Observation, game_spec: GameSpec) -> list[AtomicAction]:
        command = self.intent_to_command(intent, game_spec)
        return [AtomicAction(action_type="COMMAND", payload=command, timestamp=observation.timestamp)]
