from __future__ import annotations

from abc import ABC, abstractmethod

from instr_vla.core.types import GameSpec, Intent, Observation


class Strategist(ABC):
    @abstractmethod
    def plan(self, game_spec: GameSpec, observation: Observation, human_command: str | None = None) -> Intent:
        raise NotImplementedError
