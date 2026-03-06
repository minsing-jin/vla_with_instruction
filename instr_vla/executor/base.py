from __future__ import annotations

from abc import ABC, abstractmethod

from instr_vla.core.types import AtomicAction, GameSpec, Intent, Observation


class ExecutorAdapter(ABC):
    @abstractmethod
    def execute(self, intent: Intent, observation: Observation, game_spec: GameSpec) -> list[AtomicAction]:
        raise NotImplementedError
