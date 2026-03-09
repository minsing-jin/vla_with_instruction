from __future__ import annotations

from abc import ABC, abstractmethod

from instr_vla.core.types import AtomicAction


class ActionInjectionError(RuntimeError):
    pass


class ActionInjector(ABC):
    @abstractmethod
    def inject(self, actions: list[AtomicAction]) -> dict:
        raise NotImplementedError
