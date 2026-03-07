from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from instr_vla.core.types import Observation


class DesktopCaptureError(RuntimeError):
    pass


class DesktopObserver(ABC):
    @abstractmethod
    def capture_observation(
        self,
        out_dir: str | Path,
        *,
        text_summary: str = "",
        ui_elements: list[str] | None = None,
    ) -> Observation:
        raise NotImplementedError
